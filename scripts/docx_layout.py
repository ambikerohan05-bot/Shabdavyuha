#!/usr/bin/env python3
"""Translate a .docx in place without touching its layout.

  extract  SOURCE.docx SEGMENTS.json [--batch N]
      Writes every text-bearing paragraph (body, tables, text boxes, headers,
      footers, footnotes, endnotes) as a segment: {"id", "text", "ctx"}.
      With --batch N, also writes SEGMENTS_001.json, _002 … of N segments each
      for translating long documents in chunks.

  apply    SOURCE.docx OUTPUT.docx TRANSLATIONS.json [MORE.json …] [--font "Nirmala UI"]
      Each translations file is {"<id>": "<translated text>", ...} (several
      batch files are merged). Segments not listed stay as they are. Writes a
      new file; SOURCE is never modified. Exit code 2 if any segment was
      rejected (missing or broken markers); those paragraphs stay in English.

Markers inside segment text (translator must keep them, may move them):
  ⟦f1⟧…⟦/f1⟧   text in a different character format (bold, italic, colour,
                superscript …) from the paragraph's main format. f0 is the
                main format and is never written.
  ⟦c1⟧…⟦/c1⟧   text inside a hyperlink / content control / tracked insertion.
  ⟦x1⟧          a fixed object inside the text (field such as a page number
                or cross-reference, footnote mark, image, bookmark). Keep it
                exactly once.
Tabs and line breaks inside a paragraph appear as \t and \n.

Everything else (tables, merged cells, numbering, styles, spacing, section
layout, images, headers/footers) is untouched because only text runs change.
"""
import argparse
import copy
import json
import re
import sys

from docx import Document
from docx.opc.part import XmlPart
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"


def q(tag):
    return "{%s}%s" % (W, tag)


TEXT_PARTS = re.compile(r"^/word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$")
CONTAINERS = {q("hyperlink"), q("sdt"), q("ins"), q("smartTag"), q("customXml"), q("moveTo")}
DROP = {q("proofErr")}
OBJECT_IN_RUN = {q("drawing"), q("pict"), q("object"), q("fldChar"), q("instrText"),
                 q("footnoteReference"), q("endnoteReference"), q("sym"), q("delText"),
                 q("footnoteRef"), q("endnoteRef"), q("separator"), q("continuationSeparator")}
TEXT_IN_RUN = {q("t"), q("tab"), q("br"), q("cr"), q("noBreakHyphen"), q("softHyphen")}
# rPr children ignored when deciding whether two runs share a format
FMT_IGNORE = {q("lang"), q("noProof"), q("rtl"), q("cs"), q("bCs"), q("iCs"),
              q("szCs"), q("webHidden"), q("specVanish"), q("eastAsianLayout")}
DEVANAGARI = re.compile(r"[ऀ-ॿ]")
MARK = re.compile(r"⟦(/?)([fcx])(\d+)⟧")


# ---------------------------------------------------------------- analysis
def nearest_p(el):
    for a in el.iterancestors(q("p")):
        return a
    return None


def run_kind(r):
    has_obj = any(ch.tag in OBJECT_IN_RUN for ch in r)
    has_txt = any(ch.tag in TEXT_IN_RUN for ch in r)
    if has_obj:
        return "object"
    return "text" if has_txt else "empty"


def run_text(r):
    out = []
    for ch in r:
        if ch.tag == q("t"):
            out.append(ch.text or "")
        elif ch.tag == q("tab"):
            out.append("\t")
        elif ch.tag in (q("br"), q("cr")):
            out.append("\n")
        elif ch.tag == q("noBreakHyphen"):
            out.append("‑")
    return "".join(out)


def fmt_key(r):
    rpr = r.find(q("rPr"))
    if rpr is None:
        return ""
    parts = []
    for ch in rpr:
        if ch.tag in FMT_IGNORE:
            continue
        if ch.tag == q("rFonts"):
            # only the Latin font matters (keeps code fonts like Consolas distinct)
            parts.append("rFonts:%s|%s" % (ch.get(q("ascii")) or ch.get(q("asciiTheme")),
                                            ch.get(q("hAnsi")) or ch.get(q("hAnsiTheme"))))
            continue
        parts.append(etree.tostring(ch, method="c14n").decode())
    return "".join(sorted(parts))


def text_runs_in(container, p):
    return [r for r in container.iter(q("r")) if nearest_p(r) is p and run_kind(r) == "text"]


class Para:
    """Analysis of one paragraph: an ordered list of items."""

    def __init__(self, p):
        self.p = p
        self.items = []          # (kind, payload)
        self.formats = {}        # key -> fN index
        self.format_rpr = {}     # fN -> rPr element (or None)
        self._analyse()

    def _fmt_id(self, r):
        k = fmt_key(r)
        if k not in self.formats:
            self.formats[k] = len(self.formats)
            rpr = r.find(q("rPr"))
            self.format_rpr[self.formats[k]] = rpr
        return self.formats[k]

    def _analyse(self):
        children = [c for c in self.p if c.tag != q("pPr")]
        field_depth = 0
        field_group = None
        raw = []
        for c in children:
            if c.tag in DROP:
                continue
            if c.tag == q("r"):
                fcs = [x.get(q("fldCharType")) for x in c.iter(q("fldChar"))]
                if field_depth or "begin" in fcs:
                    if field_group is None:
                        field_group = []
                    field_group.append(c)
                    for t in fcs:
                        field_depth += 1 if t == "begin" else (-1 if t == "end" else 0)
                    if field_depth <= 0:
                        raw.append(("object", field_group))
                        field_group, field_depth = None, 0
                    continue
                k = run_kind(c)
                if k == "text":
                    raw.append(("text", c))
                elif k == "object":
                    raw.append(("object", [c]))
                # empty runs are kept in place as anchors
                else:
                    raw.append(("anchor", c))
                continue
            if field_depth:
                field_group.append(c)
                continue
            if c.tag in CONTAINERS and text_runs_in(c, self.p):
                raw.append(("container", c))
            else:
                raw.append(("anchor", c))
        if field_group:
            raw.append(("object", field_group))
        # leading / trailing non-text items stay fixed; interior ones become ⟦xN⟧
        idx = [i for i, (k, _) in enumerate(raw) if k in ("text", "container")]
        if not idx:
            self.items = []
            return
        first, last = idx[0], idx[-1]
        self.lead = raw[:first]
        self.trail = raw[last + 1:]
        self.items = raw[first:last + 1]

    def has_text(self):
        return any(k in ("text", "container") for k, _ in self.items) and self.plain().strip()

    def plain(self):
        s = []
        for k, v in self.items:
            if k == "text":
                s.append(run_text(v))
            elif k == "container":
                s.extend(run_text(r) for r in text_runs_in(v, self.p))
        return "".join(s)

    def tagged(self):
        """Return the segment text with markers, and register formats."""
        # main format = format carrying most characters
        weight = {}
        for k, v in self.items:
            runs = [v] if k == "text" else (text_runs_in(v, self.p) if k == "container" else [])
            for r in runs:
                fid = self._fmt_id(r)
                weight[fid] = weight.get(fid, 0) + len(run_text(r))
        self.main = max(weight, key=weight.get) if weight else 0
        out = []
        self.objects = {}
        self.containers = {}
        xn = cn = 0

        def emit_runs(runs):
            cur, buf = None, []
            for r in runs:
                fid = self._fmt_id(r)
                if fid != cur and buf:
                    out.append(wrap(cur, "".join(buf)))
                    buf = []
                cur = fid
                buf.append(run_text(r))
            if buf:
                out.append(wrap(cur, "".join(buf)))

        def wrap(fid, s):
            return s if fid == self.main else "⟦f%d⟧%s⟦/f%d⟧" % (fid, s, fid)

        pending = []
        for k, v in self.items:
            if k == "text":
                pending.append(v)
                continue
            emit_runs(pending)
            pending = []
            if k == "container":
                cn += 1
                self.containers[cn] = v
                out.append("⟦c%d⟧" % cn)
                emit_runs(text_runs_in(v, self.p))
                out.append("⟦/c%d⟧" % cn)
            else:  # object or interior anchor
                xn += 1
                self.objects[xn] = v if k == "object" else [v]
                out.append("⟦x%d⟧" % xn)
        emit_runs(pending)
        return "".join(out)


def text_parts(doc):
    for part in doc.part.package.iter_parts():
        name = str(part.partname)
        m = TEXT_PARTS.match(name)
        if not m:
            continue
        if isinstance(part, XmlPart):
            yield m.group(1), part, part.element, None
        else:
            root = etree.fromstring(part.blob)
            yield m.group(1), part, root, "blob"


def context(p):
    ctx = []
    ppr = p.find(q("pPr"))
    if ppr is not None:
        st = ppr.find(q("pStyle"))
        if st is not None:
            ctx.append("style=" + st.get(q("val")))
        if ppr.find(q("numPr")) is not None:
            ctx.append("list")
    if next(p.iterancestors(q("tc")), None) is not None:
        ctx.append("table")
    if next(p.iterancestors("{*}txbxContent"), None) is not None:
        ctx.append("textbox")
    return ",".join(ctx)


def walk(doc):
    """Yield (id, Para, part_info) in a stable order."""
    for pname, part, root, mode in text_parts(doc):
        n = 0
        for p in root.iter(q("p")):
            para = Para(p)
            if not para.has_text():
                continue
            n += 1
            yield "%s:%d" % (pname, n), para, (part, root, mode)


# ---------------------------------------------------------------- extract
def cmd_extract(a):
    doc = Document(a.source)
    segs = []
    for sid, para, _ in walk(doc):
        segs.append({"id": sid, "text": para.tagged(), "ctx": context(para.p)})
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"source": a.source, "segments": segs}, f, ensure_ascii=False, indent=1)
    if a.batch:
        stem = a.out[:-5] if a.out.endswith(".json") else a.out
        for i in range(0, len(segs), a.batch):
            name = "%s_%03d.json" % (stem, i // a.batch + 1)
            with open(name, "w", encoding="utf-8") as f:
                json.dump({"source": a.source, "segments": segs[i:i + a.batch]}, f,
                          ensure_ascii=False, indent=1)
        print("Wrote %d batch files of up to %d segments" % (-(-len(segs) // a.batch), a.batch))
    parts = {}
    for s in segs:
        parts[s["id"].split(":")[0]] = parts.get(s["id"].split(":")[0], 0) + 1
    print("Extracted %d segments %s -> %s" % (len(segs), parts, a.out))


# ---------------------------------------------------------------- apply
RPR_ORDER = ["rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike",
             "dstrike", "outline", "shadow", "emboss", "imprint", "noProof", "snapToGrid",
             "vanish", "webHidden", "color", "spacing", "w", "kern", "position", "sz", "szCs",
             "highlight", "u", "effect", "bdr", "shd", "fitText", "vertAlign", "rtl", "cs", "em",
             "lang", "eastAsianLayout", "specVanish", "oMath", "rPrChange"]
RPR_RANK = {q(t): i for i, t in enumerate(RPR_ORDER)}


def order_rpr(rpr):
    kids = list(rpr)
    kids.sort(key=lambda e: RPR_RANK.get(e.tag, len(RPR_ORDER)))
    for k in kids:
        rpr.remove(k)
    for k in kids:
        rpr.append(k)


def make_run(text, rpr, font):
    r = etree.Element(q("r"))
    if rpr is not None:
        new = copy.deepcopy(rpr)
    else:
        new = etree.Element(q("rPr"))
    if font and DEVANAGARI.search(text):
        rf = new.find(q("rFonts"))
        if rf is None:
            rf = etree.SubElement(new, q("rFonts"))
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rf.set(q(attr), font)
        for theme in ("asciiTheme", "hAnsiTheme", "cstheme", "eastAsiaTheme"):
            rf.attrib.pop(q(theme), None)
        # complex-script twins so bold/italic/size also apply to Devanagari
        for base, cs in (("b", "bCs"), ("i", "iCs")):
            el = new.find(q(base))
            if el is not None and new.find(q(cs)) is None:
                twin = copy.deepcopy(el)
                twin.tag = q(cs)
                el.addnext(twin)
        sz = new.find(q("sz"))
        if sz is not None and new.find(q("szCs")) is None:
            twin = etree.Element(q("szCs"))
            twin.set(q("val"), sz.get(q("val")))
            sz.addnext(twin)
        lang = new.find(q("lang"))
        if lang is None:
            lang = etree.SubElement(new, q("lang"))
        lang.set(q("bidi"), "mr-IN")
    order_rpr(new)
    if len(new):
        r.append(new)
    for i, piece in enumerate(re.split(r"(\t|\n)", text)):
        if piece == "\t":
            etree.SubElement(r, q("tab"))
        elif piece == "\n":
            etree.SubElement(r, q("br"))
        elif piece:
            t = etree.SubElement(r, q("t"))
            t.text = piece
            t.set("{%s}space" % XML_NS, "preserve")
    return r


def parse_segment(text):
    """-> list of tokens: ('text', str, fid|None), ('x', n), ('c+', n), ('c-', n)."""
    toks, fstack, pos = [], [], 0
    for m in MARK.finditer(text):
        if m.start() > pos:
            toks.append(("text", text[pos:m.start()], fstack[-1] if fstack else None))
        close, kind, n = m.group(1) == "/", m.group(2), int(m.group(3))
        if kind == "f":
            if close:
                if not fstack or fstack[-1] != n:
                    raise ValueError("unbalanced ⟦/f%d⟧" % n)
                fstack.pop()
            else:
                fstack.append(n)
        elif kind == "c":
            toks.append(("c-" if close else "c+", n))
        else:
            if close:
                raise ValueError("⟦/x%d⟧ is not a valid marker" % n)
            toks.append(("x", n))
        pos = m.end()
    if pos < len(text):
        toks.append(("text", text[pos:], fstack[-1] if fstack else None))
    if fstack:
        raise ValueError("unclosed ⟦f%d⟧" % fstack[-1])
    return toks


def apply_para(para, text, font):
    src_tagged = para.tagged()
    toks = parse_segment(text)
    want_x = set(para.objects)
    want_c = set(para.containers)
    got_x = [t[1] for t in toks if t[0] == "x"]
    got_c = [t[1] for t in toks if t[0] == "c+"]
    problems = []
    if sorted(got_x) != sorted(want_x):
        problems.append("objects expected %s got %s" % (sorted(want_x), sorted(got_x)))
    if sorted(got_c) != sorted(want_c):
        problems.append("links/containers expected %s got %s" % (sorted(want_c), sorted(got_c)))
    if [t for t in toks if t[0] == "text" and t[2] is not None and t[2] not in para.format_rpr]:
        problems.append("unknown format marker")
    if problems:
        return problems
    p = para.p
    # anchor point: insert new content right after the last leading item (or pPr)
    for k, v in para.items:
        if k == "text":
            p.remove(v)
        elif k == "container":
            for r in text_runs_in(v, p):
                r.getparent().remove(r)
            p.remove(v)
        else:
            for el in v:
                if el.getparent() is not None:
                    el.getparent().remove(el)
    if para.lead:
        last = para.lead[-1][1]
        anchor = last[-1] if isinstance(last, list) else last
    else:
        anchor = p.find(q("pPr"))
    seq = []
    current_container = None
    for t in toks:
        if t[0] == "text":
            rpr = para.format_rpr.get(t[2] if t[2] is not None else para.main)
            run = make_run(t[1], rpr, font)
            if current_container is not None:
                current_container.append(run)
            else:
                seq.append(run)
        elif t[0] == "x":
            seq.extend(para.objects[t[1]])
        elif t[0] == "c+":
            c = para.containers[t[1]]
            # find where runs live inside the container (e.g. sdtContent)
            inner = c.find(q("sdtContent")) if c.tag == q("sdt") else c
            current_container = inner if inner is not None else c
            seq.append(c)
        elif t[0] == "c-":
            current_container = None
    if anchor is None:
        for i, el in enumerate(seq):
            p.insert(i, el)
    else:
        for el in seq:
            anchor.addnext(el)
            anchor = el
    return []


def cmd_apply(a):
    tr = {}
    for path in a.translations:
        with open(path, encoding="utf-8") as f:
            part = json.load(f)
        if isinstance(part, dict) and "segments" in part:
            part = {s["id"]: s["text"] for s in part["segments"]}
        tr.update(part)
    doc = Document(a.source)
    done, skipped, errors = 0, 0, []
    blob_parts = {}
    seen = set()
    for sid, para, (part, root, mode) in list(walk(doc)):
        seen.add(sid)
        if sid not in tr:
            skipped += 1
            continue
        probs = apply_para(para, tr[sid], a.font)
        if probs:
            errors.append((sid, probs))
        else:
            done += 1
            if mode == "blob":
                blob_parts[id(part)] = (part, root)
    for part, root in blob_parts.values():
        part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    doc.save(a.out)
    unknown = [k for k in tr if k not in seen]
    print("Applied %d segments, left %d untranslated -> %s" % (done, skipped, a.out))
    if unknown:
        print("WARNING: %d ids not found in the document: %s" % (len(unknown), unknown[:10]))
    for sid, probs in errors:
        print("NOT APPLIED %s: %s" % (sid, "; ".join(probs)))
    if errors:
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract")
    e.add_argument("source")
    e.add_argument("out")
    e.add_argument("--batch", type=int, default=0)
    e.set_defaults(fn=cmd_extract)
    p = sub.add_parser("apply")
    p.add_argument("source")
    p.add_argument("out")
    p.add_argument("translations", nargs="+")
    p.add_argument("--font", default="Nirmala UI", help='font for Devanagari text ("" to keep fonts)')
    p.set_defaults(fn=cmd_apply)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
