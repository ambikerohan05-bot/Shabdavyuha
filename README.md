<p align="center"><img src="logo.png" alt="Shabdavyuh logo" width="200"></p>

# Shabdavyuh (शब्दव्यूह)

*A formation of words.* Rohan Ambike's translation, editing and writing desk.

**Version 1.0.1**, the directory edition (December 2026). See `CHANGELOG.md`.

## Install

**From Anthropic's directory (once listed):** find Shabdavyuh in the directory on Claude's Customize page (web, desktop or Cowork) and add it.

**In Claude Code, from GitHub:**

```
/plugin install shabdavyuh --marketplace ambikerohan05-bot/Shabdavyuha
```

## Skills

| Skill | Use it for |
|---|---|
| book-translation | English → Marathi nonfiction, chapter by chapter, publishable quality |
| legal-govt-translation | FIRs, panchnamas, court orders, affidavits, police and government forms; exact layout |
| technical-doc-translation | Manuals, software help, SOPs, release notes; code, UI labels and placeholders protected |
| report-translation | Long reports, GRs, circulars, tenders, policy papers; sections, tables, annexures, footnotes |
| marathi-editing | Proofing or refining Marathi, with project rules like "no hyphens" |
| translation-qa | Checking a Marathi translation against its English source before delivery |
| marathi-glossary | Looking up, deciding and saving consistent term renderings |
| strategic-affairs-writing | Op-eds, commentaries, policy briefs, research papers, book chapters (EN or MR) |
| book-promotion | LinkedIn/X/WhatsApp posts, blurbs and bios for Rohan's books and translations |

## Layout-preserving Word translation

`references/word-layout.md` sets out how every skill handles a Word file: work on a copy,
change the text in place across the body, tables, text boxes, headers, footers, footnotes and
endnotes, and never rebuild tables, numbering, styles, images or fields, so the layout stays
identical. Devanagari text gets Nirmala UI; code fonts are kept. The translation-qa skill's
checklist (`skills/translation-qa/references/qa-checklist.md`) covers numbers, names, leftover
English, hyphens, glossary terms and marks before delivery.

## Rohan's default brief

`references/default-brief.md` holds the standing rules every skill follows: Devanagari numerals,
no hyphens, Devanagari acronyms, paragraphs may be split or merged, familiar loanwords, lively
idioms, पाक only where the English says Pak, quiet source fixes listed at the end, loaded words
neutralised and flagged, newspaper-column register, Word output with layout preserved, and a
catchy Marathi headline. Its hard exceptions protect identifiers, code, form structure and
official titles. A `translation-brief.md` in the working folder overrides it.

## Project files (optional, kept in your working folder)

- `translation-brief.md`: per-book or per-client differences from the default brief (numerals, hyphens, paragraph rule,
  UI-label policy, output format).
- `marathi-glossary.md`: your own term list; overrides the starter glossaries.

## Licence

Apache License 2.0. See `LICENSE`. Copyright 2026 Rohan Ambike.

The name "Shabdavyuh", "शब्दव्यूह" and the logo identify this project. Section 6 of the licence
does not grant permission to use them, except to describe where the work comes from, so forks
and modified versions should use a different name and logo.
