---
name: technical-doc-translation
description: "This skill should be used when the user asks to \"translate this manual into Marathi\", \"translate the user guide / help file / SOP / installation guide / release notes\", \"localize this documentation\", \"Marathi version of these instructions\", \"तांत्रिक दस्तऐवजाचा अनुवाद\", or hands over software, product, engineering or process documentation to be put into Marathi.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Technical Documentation Translation (EN → MR)

Translate manuals, software help, SOPs, installation guides and release notes into clear
Marathi that a user can follow step by step without the English beside them. Accuracy of
actions, values and warnings matters more than elegance. Conventions are in
`${CLAUDE_PLUGIN_ROOT}/skills/technical-doc-translation/references/tech-conventions.md`.

## 1. Settle the localisation brief (once per product)

Apply Rohan's default brief at `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` (Devanagari numerals, no hyphens,
Devanagari acronyms, loanwords, quiet slip fixes, Word output) together with its hard
exceptions for technical protected text. Look for `translation-brief.md` and
`marathi-glossary.md` in the working folder. If there is no brief, ask in one short round only
the product questions below (skip anything already known) and save the answers to
`translation-brief.md`:

- **Is the product's interface itself in Marathi?** If yes, get the Marathi UI string list and
  use those strings exactly. If no (most common), keep UI labels in English, in bold, as the
  user will see them on screen.
- **Numerals**: Devanagari in running text (default brief). Values, version numbers, codes
  and anything that must match the screen stay exactly as in the source.
- **Audience**: end users, technicians or engineers (sets how much jargon stays in English).
- **Do-not-translate list**: product names, module names, brand terms.

## 2. Protect what must not change

Never translate or alter: code, commands, file names and paths, URLs, e-mail addresses,
variables and placeholders ({0}, {user}, %s), keyboard keys (Ctrl+S), error codes, version
numbers, part numbers, units and values, parameter names, API names, and anything in a code
font. Keep UI labels exactly as they appear on screen (see brief).

## 3. Translate

- **Word files**: use the shared layout tool so styles, numbered steps, tables, code
  formatting, callout boxes and links survive:
  ```bash
  python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py extract SOURCE.docx segments.json --batch 80
  # translate segments_001.json, _002 … into {"id": "marathi"} files
  python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py apply SOURCE.docx OUTPUT_MR.docx tr_*.json
  ```
  Keep every ⟦fN⟧, ⟦cN⟧ and ⟦xN⟧ marker. Text in a code font arrives inside its own ⟦fN⟧ and
  must stay character for character. Devanagari gets Nirmala UI; code fonts are kept.
- **Markdown, HTML, XML help files**: translate only human-readable text; leave tags,
  attributes, front matter keys, links and code blocks untouched. Edit a copy of the file.
- **PDF**: extract with the pdf-reading skill; deliver as a Word file mirroring the structure,
  unless the user asks otherwise.
- **Steps**: one action per step as in the source, polite imperative (क्लिक करा, निवडा,
  प्रविष्ट करा), in the same order. Do not merge or split steps (paragraph merging and
  splitting applies only to running prose).
- **Hyphens**: none in the Marathi prose (rewrite or use a space); hyphens inside protected
  text (commands, file names, part numbers, UI labels) stay.
- **Safety notes**: translate warnings, cautions and notes completely, with the standard
  labels from the conventions file. Never shorten a warning.
- **Screenshots and diagrams**: do not edit images unless asked. List each callout or label
  text with its Marathi rendering in a table at the end so a designer can update the image.

## 4. Check and deliver

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/scripts/qa_check.py SOURCE OUTPUT
   --glossary marathi-glossary.md --no-hyphen` (hyphens inside protected text are expected). The "Links, code, placeholders and markers" section must
   come back clean; every number must match.
2. Render Word output to PDF and look at a few pages beside the source.
3. Deliver the translated file plus the default brief's checklist (headline for a published
   piece only; never rename a product or document title), the screenshot-label table if any.
