---
name: marathi-glossary
description: "This skill should be used when the user asks \"what's the Marathi for X\", \"how should I translate this term\", \"add this to my glossary\", \"update the glossary\", \"show my glossary\", \"export the glossary\", \"शब्दकोश\", or when a translation needs a consistent English-to-Marathi rendering of a defence, counterterrorism, legal or geopolitical term.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# English–Marathi Term Glossary

Keep Rohan's term choices consistent across books and articles. Two layers exist:

1. **Project glossary**: `marathi-glossary.md` in the working folder (or the folder for the
   current book). This is Rohan's own list and always wins.
2. **Starter glossary**: `${CLAUDE_PLUGIN_ROOT}/skills/marathi-glossary/references/starter-glossary.md`,
   a seed list of defence, counterterrorism, geopolitics and West Asia names, plus
   `${CLAUDE_PLUGIN_ROOT}/skills/legal-govt-translation/references/legal-glossary.md` (police,
   court, form labels) and the conventions files of the technical-doc-translation and
   report-translation skills. These are read-only inside the plugin; never try to edit them.

Rohan's default brief (`${CLAUDE_PLUGIN_ROOT}/references/default-brief.md`) bans hyphens and writes acronyms in Devanagari: when a starter
entry has a hyphenated or Roman form, use its no-hyphen, Devanagari alternative, and save
new entries in that form.

## Glossary file format

Keep `marathi-glossary.md` as Markdown tables so both people and the QA checklist can read it:

```markdown
# Marathi glossary — <book or "general">

| English | Marathi | Note |
|---|---|---|
| counterterrorism | दहशतवादविरोधी कारवाई | chosen for The Shadow War |
```

Use " / " between alternatives in the Marathi column, default first. Group rows under headings
(Security, Military, Diplomacy, Names, Legal, Book-specific) and keep each table sorted
alphabetically by the English term.

## Tasks

**Look up a term.** Check the project glossary, then the starter glossary. If found, give the
rendering and any note. If not found, propose one to three options with a one-line reason
each (register, frequency in Marathi print, precision), recommend one, and offer to add it.
Verify unfamiliar proper-noun spellings with a quick web search of Marathi news usage before
recommending.

**Add or change terms.** When the user confirms a term (or accepts the "Term decisions" table
from the book-translation skill), add it to `marathi-glossary.md` in the working folder,
creating the file with the format above if it does not exist. When changing an existing term,
keep the old rendering in the note ("earlier: …") so past chapters can be fixed. Report which
rows were added or changed in one line.

**Review a glossary.** Flag duplicates, one English term with two unexplained renderings, and
entries that break the project's rules (hyphens in a no-hyphen project, Western numerals in a
Devanagari project).

**Export.** On request, produce the glossary as a Sheets artifact or an .xlsx (for publishers
and co-translators) or as a plain two-column list.

**Start a book glossary.** For a new book, scan the first chapters or the index for recurring
names, ranks, organisations and concepts; draft rows for each with proposed renderings, and
ask Rohan to confirm before saving.
