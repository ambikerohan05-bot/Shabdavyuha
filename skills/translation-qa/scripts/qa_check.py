#!/usr/bin/env python3
"""Mechanical QA for an English source and its Marathi translation.

Usage:
  python3 qa_check.py SOURCE TARGET [--glossary marathi-glossary.md] [--no-hyphen]

SOURCE and TARGET may be .txt, .md or .docx. Prints a Markdown report.
The script only finds candidates; a human (or Claude) must judge each one.
"""
import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
NUM_RE = re.compile(r"[0-9०-९]+(?:[.,:/][0-9०-९]+)*")
LATIN_WORD_RE = re.compile(r"[A-Za-z][A-Za-z.'&]*")
PROTECTED = re.compile(
    r"https?://[^\s)\]>\u27e6]+"           # URLs
    r"|[\w.+-]+@[\w-]+\.[\w.]+"              # e-mail
    r"|\{[^{}\s]{1,40}\}"                    # {placeholder}
    r"|%[0-9.]*[sdif]"                         # printf placeholders
    r"|`[^`]+`"                                # `code`
    r"|</?[A-Za-z][\w:-]*[^<>]*>"             # <tags>
    r"|\u27e6/?[fcx]\d+\u27e7"                 # Word-layout markers
)
HYPHENS = ["-", "‐", "‑", "‒", "–", "—", "―"]


def read_paragraphs(path):
    p = Path(path)
    if p.suffix.lower() == ".docx":
        # Prefer the plugin's layout tool: same order as its extract (body, tables,
        # text boxes, headers, footers, footnotes, endnotes).
        tool = Path(__file__).resolve().parents[3] / "scripts"
        if (tool / "docx_layout.py").exists():
            sys.path.insert(0, str(tool))
            try:
                import docx_layout
                from docx import Document
                return [para.plain().strip() for _, para, _ in docx_layout.walk(Document(str(p)))]
            except ImportError:
                pass
        try:
            import docx  # python-docx
        except ImportError:
            sys.exit("python-docx is needed for .docx files: pip install python-docx")
        d = docx.Document(str(p))
        paras = [para.text.strip() for para in d.paragraphs]
        # include table cell paragraphs in reading order after body text
        for table in d.tables:
            for row in table.rows:
                seen = set()
                for cell in row.cells:
                    if id(cell._tc) in seen:
                        continue
                    seen.add(id(cell._tc))
                    paras.extend(cp.text.strip() for cp in cell.paragraphs)
        return [x for x in paras if x]
    text = p.read_text(encoding="utf-8")
    text = text.replace("\r\n", "\n")
    if re.search(r"\n\s*\n", text):
        blocks = re.split(r"\n\s*\n", text)
    else:
        blocks = text.split("\n")
    return [b.strip() for b in blocks if b.strip()]


def numbers(s):
    out = []
    for m in NUM_RE.findall(s):
        n = m.translate(DEV_DIGITS).replace(",", "")
        out.append(n)
    return Counter(out)


def load_glossary(path):
    """Read a Markdown table whose first two columns are English | Marathi."""
    pairs = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[0] or set(cells[0]) <= set("-: "):
            continue
        if cells[0].lower() in ("english", "term", "english term"):
            continue
        variants = [v.strip() for v in re.split(r"\s*/\s*|\s*;\s*", cells[1]) if v.strip()]
        for en in re.split(r"\s*/\s*", cells[0]):
            if en:
                pairs.append((en, variants))
    return pairs


def short(s, n=70):
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("target")
    ap.add_argument("--glossary")
    ap.add_argument("--no-hyphen", action="store_true", help="treat any hyphen or dash as an error")
    a = ap.parse_args()

    src = read_paragraphs(a.source)
    tgt = read_paragraphs(a.target)
    r = ["# Translation QA report", ""]
    r.append(f"- Source paragraphs: **{len(src)}**  |  Target paragraphs: **{len(tgt)}**")
    if len(src) != len(tgt):
        r.append("- ⚠️ Paragraph counts differ. Alignment below is by position, so issues after "
                 "the first mismatch may be shifted. Find the merge/split first.")
    r.append("")

    n = min(len(src), len(tgt))

    # numbers
    num_issues = []
    for i in range(n):
        ns, nt = numbers(src[i]), numbers(tgt[i])
        if ns != nt:
            missing = ns - nt
            extra = nt - ns
            num_issues.append((i + 1, dict(missing), dict(extra), src[i]))
    r.append(f"## Numbers and dates ({len(num_issues)} paragraphs to check)")
    if not num_issues:
        r.append("All figures match paragraph by paragraph.")
    for idx, miss, extra, s in num_issues:
        r.append(f"- ¶{idx}: missing in Marathi {miss or '—'}; extra in Marathi {extra or '—'}  "
                 f"_({short(s)})_")
    r.append("")

    # protected tokens (links, code, placeholders, layout markers)
    prot = []
    for i in range(n):
        ps, pt = Counter(PROTECTED.findall(src[i])), Counter(PROTECTED.findall(tgt[i]))
        if ps != pt:
            prot.append((i + 1, dict(ps - pt), dict(pt - ps)))
    r.append(f"## Links, code, placeholders and markers ({len(prot)} paragraphs to check)")
    if not prot:
        r.append("All protected tokens carried over unchanged.")
    for idx, miss, extra in prot:
        r.append(f"- ¶{idx}: missing {miss or '—'}; extra {extra or '—'}")
    r.append("")

    # length ratio outliers
    ratios = []
    for i in range(n):
        if len(src[i]) >= 40:
            ratios.append((i + 1, len(tgt[i]) / max(len(src[i]), 1)))
    r.append("## Length outliers (possible omission or addition)")
    if len(ratios) >= 5:
        med = statistics.median(x for _, x in ratios)
        flagged = [(i, x) for i, x in ratios if x < med * 0.6 or x > med * 1.6]
        r.append(f"Median Marathi/English length ratio: {med:.2f}.")
        if not flagged:
            r.append("No outliers.")
        for i, x in flagged:
            kind = "short: check for omission" if x < med else "long: check for addition"
            r.append(f"- ¶{i}: ratio {x:.2f} ({kind})  _({short(src[i-1])})_")
    else:
        r.append("Too few paragraphs for a ratio check.")
    r.append("")

    # leftover Latin script
    latin = Counter()
    where = {}
    for i, t in enumerate(tgt):
        for w in LATIN_WORD_RE.findall(t):
            w = w.strip(".'")
            if not w:
                continue
            latin[w] += 1
            where.setdefault(w, i + 1)
    r.append(f"## Roman-script words left in Marathi ({len(latin)} distinct)")
    if not latin:
        r.append("None.")
    else:
        r.append("Acronyms and bibliography entries may be intentional; everything else should "
                 "be translated or transliterated.")
        for w, c in latin.most_common(60):
            r.append(f"- `{w}` ×{c} (first at ¶{where[w]})")
    r.append("")

    # hyphens / dashes
    hy = [(i + 1, ch) for i, t in enumerate(tgt) for ch in t if ch in HYPHENS]
    label = "errors (no-hyphen project)" if a.no_hyphen else "for review"
    r.append(f"## Hyphens and dashes: {len(hy)} {label}")
    if hy:
        paras = sorted({i for i, _ in hy})
        r.append("Paragraphs: " + ", ".join(f"¶{i}" for i in paras[:80]))
    r.append("")

    # numeral consistency and quotes
    joined = "\n".join(tgt)
    has_ascii = bool(re.search(r"[0-9]", joined))
    has_dev = bool(re.search(r"[०-९]", joined))
    r.append("## Consistency")
    if has_ascii and has_dev:
        r.append("- ⚠️ Both Western (0-9) and Devanagari (०-९) numerals appear. Pick one per the brief.")
    else:
        r.append("- Numerals: consistent.")
    lo, rc = joined.count("“"), joined.count("”")
    if lo != rc:
        r.append(f"- ⚠️ Curly double quotes unbalanced: “ ×{lo} vs ” ×{rc}.")
    if joined.count('"') % 2:
        r.append('- ⚠️ Odd number of straight double quotes (").')
    if "।" in joined:
        r.append("- ⚠️ Danda (।) found; modern Marathi prose uses the full stop.")
    r.append("")

    # glossary
    if a.glossary:
        pairs = load_glossary(a.glossary)
        misses = []
        for i in range(n):
            s_low = src[i].lower()
            for en, mr_variants in pairs:
                if re.search(r"(?<!\w)" + re.escape(en.lower()) + r"(?!\w)", s_low):
                    if not any(v in tgt[i] for v in mr_variants):
                        misses.append((i + 1, en, " / ".join(mr_variants)))
        r.append(f"## Glossary adherence ({len(pairs)} terms loaded, {len(misses)} possible misses)")
        for i, en, mr in misses[:150]:
            r.append(f"- ¶{i}: “{en}” → expected {mr}")
        r.append("")

    print("\n".join(r))


if __name__ == "__main__":
    main()
