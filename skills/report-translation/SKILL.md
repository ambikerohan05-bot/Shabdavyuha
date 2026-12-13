---
name: report-translation
description: "This skill should be used when the user asks to \"translate this report into Marathi\", \"translate this government circular / GR / notification / tender / policy paper / annual report / research report\", \"translate this long document\", \"अहवालाचा अनुवाद\", \"शासन निर्णयाचा अनुवाद\", or hands over a long structured document with sections, tables, annexures, footnotes or a table of contents for Marathi translation.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Reports & Official Papers Translation (EN → MR)

File paths below are relative to this skill's folder.

Translate long, structured documents (research and annual reports, policy papers, government
circulars and resolutions, notifications, tenders) into Marathi while keeping their full
architecture: numbered sections, tables, figures, annexures, footnotes, cross-references and
contents page. Conventions are in
`references/official-paper-conventions.md`.
Apply Rohan's default brief at `../../references/default-brief.md` with its hard exceptions
(numbered paragraphs, tables and official titles never change shape). For administrative terms use the legal glossary at
`../legal-govt-translation/references/legal-glossary.md`. For policy and security terms use
the starter glossary at `../marathi-glossary/references/starter-glossary.md`. The project
glossary in the working folder overrides both.

## 1. Map the document first

Before translating:

1. Read the Word file's text in batches of about 80 paragraphs or cells, following
   `../../references/word-layout.md`. For a PDF, ask for the Word original first; if there is
   none, read the PDF with the pdf-reading skill and rebuild its structure in a Word file with
   the docx skill.
2. Build a short document map: sections and their numbering, tables, figures, annexures,
   footnote count, list of abbreviations, recurring names and terms.
3. Draft a term sheet of every recurring term, name, designation and abbreviation with its
   Marathi rendering. Show it to the user and get it confirmed before translating more than the
   first batch; a long document is only consistent if its terms are fixed early.

## 2. Translate batch by batch

- Translate each batch, keeping every differently formatted stretch, cross reference field,
  footnote mark and page field exactly once.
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

1. Write all batches into a copy of the source at once, and check that no piece of text,
   formatted stretch or mark went missing.
2. Go through the checklist at `../translation-qa/references/qa-checklist.md`
   with the project glossary and read every flagged paragraph; then read a sample of unflagged
   paragraphs from each section for meaning.
3. Render to PDF and compare the first page, one table page and the last page with the source.
4. Tell the user that the contents page and cross-reference numbers are Word fields: open the
   file in Word, select all (Ctrl+A) and press F9 to update them, so the contents page shows
   the Marathi headings.
5. Deliver the Marathi Word file, and a PDF if asked, with the default brief's checklist. Write
   a catchy headline only for a report meant for publication; official titles of GRs,
   notifications and tenders stay as they are. Add the confirmed term sheet, offer to save it
   to the project glossary, and list any spots marked as अस्पष्ट.
