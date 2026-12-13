---
name: report-translation
description: "This skill should be used when the user asks to \"translate this report into Marathi\", \"translate this government circular / GR / notification / tender / policy paper / annual report / research report\", \"translate this long document\", \"अहवालाचा अनुवाद\", \"शासन निर्णयाचा अनुवाद\", or hands over a long structured document with sections, tables, annexures, footnotes or a table of contents for Marathi translation.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Reports & Official Papers Translation (EN → MR)

Translate long, structured documents (research and annual reports, policy papers, government
circulars and resolutions, notifications, tenders) into Marathi while keeping their full
architecture: numbered sections, tables, figures, annexures, footnotes, cross-references and
contents page. Conventions are in
`${CLAUDE_PLUGIN_ROOT}/skills/report-translation/references/official-paper-conventions.md`.
Apply Rohan's default brief at `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` with its hard exceptions
(numbered paragraphs, tables and official titles never change shape). Use the legal glossary (`${CLAUDE_PLUGIN_ROOT}/skills/legal-govt-translation/references/legal-glossary.md`)
for administrative terms and the starter glossary
(`${CLAUDE_PLUGIN_ROOT}/skills/marathi-glossary/references/starter-glossary.md`) for policy and
security terms; the project `marathi-glossary.md` overrides both.

## 1. Map the document first

Before translating:

1. Extract segments: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py extract SOURCE.docx segments.json --batch 80`
   (for PDFs, get the Word original if one exists; otherwise extract with the pdf-reading skill
   and rebuild the structure in a .docx with the docx skill).
2. Build a short document map: sections and their numbering, tables, figures, annexures,
   footnote count, list of abbreviations, recurring names and terms.
3. Draft a term sheet of every recurring term, name, designation and abbreviation with its
   Marathi rendering. Show it to the user and get it confirmed before translating more than the
   first batch; a long document is only consistent if its terms are fixed early.

## 2. Translate batch by batch

- Translate each batch file into `{"id": "marathi"}` JSON, keeping every ⟦fN⟧, ⟦cN⟧ and
  ⟦xN⟧ marker exactly once (cross-reference fields, footnote marks and page fields are ⟦xN⟧).
- Section numbers in Devanagari (१.२.३) unless the brief says otherwise. Keep the heading
  hierarchy and every numbered paragraph identical to the source; unnumbered prose may be split
  or merged where it reads better.
- No hyphens in the Marathi (rewrite or use a space), except inside identifiers and references.
- Tables: translate header and text cells; keep numbers, units and totals exactly. Captions:
  तक्ता for Table, आकृती for Figure, परिशिष्ट for Annexure/Appendix.
- Cross-references in running text ("see Table 4", "as stated in para 3.2") are translated with
  the same numbers: तक्ता ४ पाहा, परिच्छेद ३.२ मध्ये नमूद केल्याप्रमाणे.
- Footnotes: translate the note text; keep bibliographic references in Roman script.
- Quoted legislation or official titles: use the official Marathi title if one exists; if
  unsure, transliterate and keep the English in brackets on first use, and flag it.
- Keep a running list of new term decisions while working, and apply them to later batches.

## 3. Assemble, check, deliver

1. Apply all batches at once:
   `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py apply SOURCE.docx OUTPUT_MR.docx tr_*.json`
   Fix and rerun any segment it rejects.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/scripts/qa_check.py SOURCE.docx
   OUTPUT_MR.docx --glossary marathi-glossary.md --no-hyphen` and read every flagged paragraph; then read a
   sample of unflagged paragraphs from each section for meaning.
3. Render to PDF and compare the first page, one table page and the last page with the source.
4. Tell the user that the contents page and cross-reference numbers are Word fields: open the
   file in Word, select all (Ctrl+A) and press F9 to update them, so the contents page shows
   the Marathi headings.
5. Deliver the Marathi .docx (and PDF if asked) with the default brief's checklist (a catchy
   headline only for a report meant for publication; official titles of GRs, notifications and
   tenders stay as they are), the confirmed term sheet (offer to save it to
   `marathi-glossary.md`), and any spots marked [अस्पष्ट].
