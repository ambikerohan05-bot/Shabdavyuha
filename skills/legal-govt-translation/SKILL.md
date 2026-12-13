---
name: legal-govt-translation
description: "This skill should be used when the user asks to \"translate this FIR into Marathi\", \"translate this panchnama / inquest report / affidavit / court order / police form\", \"translate this legal document\", \"BNS / BNSS document in Marathi\", \"government form in Marathi\", \"शासकीय कागदपत्राचा अनुवाद\", or hands over an official, police, court or government document whose Marathi version must match the original exactly.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Legal & Government Document Translation (EN → MR)

Translate official legal and government documents into Marathi so that the result is
indistinguishable in structure and tone from an authentic Marathi government document. Fidelity
and layout are the whole job: a reader must be able to put the Marathi beside the English and
find every line, cell and signature block in the same place.

Apply Rohan's default brief at `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md`, including its hard exceptions for
official documents, then read `${CLAUDE_PLUGIN_ROOT}/skills/legal-govt-translation/references/legal-glossary.md`
before translating. A `marathi-glossary.md` in the working folder overrides it.

## Non-negotiable rules

1. **Nothing added, removed or paraphrased.** Translate every word, including printed form
   labels, stamps, footers, serial numbers and blank-line captions. Keep repeated text repeated.
2. **Mirror the original layout.** Paragraphs stay paragraphs, numbered items stay numbered,
   indented sub-points stay indented, and tables appear only where the source has tables, with
   the same rows, columns and merges. Never introduce a table, grid, heading or bullet list the
   source does not have.
3. **Keep legal abbreviations as abbreviations, written in Devanagari** (default brief rule 3):
   बीएनएस, बीएनएसएस, बीएसए, आयपीसी, सीआरपीसी, एफआयआर, एसआयपी, पीसी, पीएसआय, एपीआय, आयपीएस,
   आयएएस, सीसीटीएनएस and similar. Expand only if the source expands them.
4. **Transliterate proper nouns** (names of people, villages, police stations, offices,
   companies) into Devanagari by pronunciation. Never translate a name's meaning.
5. **Devanagari numerals** for dates, times, ages, amounts, section numbers and serial
   numbers, unless the brief says otherwise. Keep registration numbers, vehicle numbers,
   mobile numbers, case/crime numbers, Aadhaar-style IDs and other identifiers exactly as
   written in the source script, because officials match them against records.
6. **Section references**: "Section 103(1) of BNS" → "बीएनएसचे कलम १०३(१)". Keep sub-clause
   brackets exactly.
6a. **No hyphens** in the Marathi text (default brief rule 2), except inside identifiers copied
   from the source (vehicle, case, registration and similar numbers keep their hyphens).
7. **Illegible or handwritten parts**: write [अस्पष्ट] where text cannot be read, and never
   guess. Render signatures as सही/- and seals as [शिक्का] in the same position.
8. **Register**: formal administrative Marathi as used in Maharashtra police and court
   documents (मयत, फिर्यादी, पंचनामा, दखलपात्र), not literary Marathi. Lively idioms (default
   brief rule 6) apply only where the source itself is casual, such as a witness's own words.
9. **Slips**: fix only obvious typing slips quietly and list them (default brief rule 8); never
   change a name, number, date, section or amount. Neutralise and flag loaded wording (rule 9).
   Keep printed form and document titles as they are (no catchy headline).

## Workflow

### Word file (.docx) source: translate in place

Use the shared layout tool so tables, merged cells, bold labels, headers, footers and
footnotes stay untouched:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py extract SOURCE.docx segments.json
# translate each segment's "text" into Marathi, write {"id": "marathi", ...} to tr.json
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py apply SOURCE.docx OUTPUT_MR.docx tr.json
```

- Copy the user's file to the working directory first; never write over the original.
- Keep every marker in each segment: ⟦fN⟧…⟦/fN⟧ (different formatting such as a bold label),
  ⟦cN⟧…⟦/cN⟧ (a link or form field) and ⟦xN⟧ (a fixed object such as a page-number field or
  footnote mark). Markers may move to follow Marathi word order; each must appear exactly once.
- Segments that are only identifiers or numbers that stay unchanged can be left out of
  tr.json.
- If apply exits with code 2, fix the listed segments (usually a dropped marker) and rerun.
- Devanagari text is set to Nirmala UI automatically.

### PDF or scanned source

Prefer the original Word file if the user has one; ask once. Otherwise extract text with the
pdf-reading skill (OCR for scans), view each page image to see the real layout, then build a
.docx with the docx skill that reproduces the page structure: same order of blocks, same
table shapes, same numbering, same label/value pairs. Mark anything unreadable as [अस्पष्ट].
Show page 1 to the user before doing the rest when the document is long.

### Pasted text

Return plain text with the same line breaks and numbering. If the user wants it for Word,
also offer a tab-separated version of any tabular part so it converts cleanly with Word's
"Convert Text to Table".

## Check and deliver

1. Run the QA check against the source:
   `python3 ${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/scripts/qa_check.py SOURCE OUTPUT_MR.docx --glossary <glossary> --no-hyphen`
   (hyphens it reports inside copied identifiers are expected and stay)
   then read every flagged item. Numbers, dates, section numbers and names must match exactly.
2. Render the result to PDF (`soffice --headless --convert-to pdf`) and look at the pages
   beside the source pages to confirm the layout matches.
3. Deliver the Marathi .docx (and a PDF if asked), followed by a short list of: any [अस्पष्ट]
   spots, the slips fixed quietly, any flagged wording, any term choices not already in the
   glossary, and any doubtful names, numbers or facts (translated as written, flagged).

Expect feedback rounds. Apply each correction everywhere it recurs in the document, and offer to
add confirmed terms to the glossary.
