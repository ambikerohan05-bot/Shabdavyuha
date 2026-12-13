---
name: marathi-editing
description: "This skill should be used when the user asks to \"proofread this Marathi\", \"edit my Marathi translation\", \"refine this translation\", \"polish the Marathi\", \"make this Marathi simpler\", \"check spellings\", \"शुद्धलेखन तपास\", \"हे मराठी सुधार\", or hands over an existing Marathi text (with or without its English source) to be corrected, refined or made publish-ready.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Marathi Editing & Proofing

Edit existing Marathi text, usually a translation, so it is correct, fluent and publish-ready,
without changing what it says. Apply Rohan's default brief at `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` and the house rules in
`${CLAUDE_PLUGIN_ROOT}/skills/book-translation/references/style-guide.md`, and any
`translation-brief.md` or `marathi-glossary.md` in the working folder (those win).

## 1. Pick the edit level

Infer the level from the request; ask only if it is genuinely unclear.

| Level | What changes | What never changes |
|---|---|---|
| **Proof** | Spelling, anusvara, punctuation, typos, spacing, numeral consistency | Wording, sentence structure |
| **Refine** | Plus awkward or literal phrasing, word order, unclear sentences, register | Meaning, paragraph structure |
| **Against source** | Plus mistranslations, omissions, additions found by comparing to the English | Anything the source supports |

"Simple and engaging language" requests mean Refine level with a bias toward shorter
sentences and everyday words, still without dropping content.

## 2. Apply project constraints

Check for and enforce any constraint the user or brief sets. Common ones:

Rohan's default brief already bans hyphens and allows paragraph splitting and merging; apply
those unless a project brief or the user says otherwise.

- **No hyphens** (default): remove every hyphen by rephrasing (भारत आणि इस्रायल यांच्यातील) or by using
  the standard spaced form. Search the final text for "-", "‐", "–" and "—" to confirm none
  remain.
- **Paragraphs**: splitting or merging is allowed where it reads better (default). If a
  project brief or publisher requires the same paragraphs, keep count and order exactly.
- **Acronyms and numerals**: Devanagari acronyms (बीएनपी, जेएफ १७) and Devanagari numerals,
  except inside protected identifiers.
- **Slips and loaded words**: fix obvious slips quietly and list them; neutralise loaded
  wording and flag it.
- **Glossary terms**: replace any off-glossary renderings with the glossary form.

## 3. Edit

- Change only what improves correctness or readability at the chosen level. Do not rewrite a
  sentence that already works just to put a personal stamp on it.
- Keep names, figures, dates, quotes and attributions exactly as they are, unless the source
  shows they are wrong (Against source level); then flag the change.
- For Word files, work on a copy with the shared layout tool so bold, italics, styles, tables
  and footnotes survive: `extract` the Marathi file, edit only the segments that change
  (keeping every ⟦fN⟧, ⟦cN⟧, ⟦xN⟧ marker), and `apply` just those segments:
  `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py extract IN.docx segs.json` then
  `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py apply IN.docx OUT.docx edits.json`.

## 4. Deliver

Return:

1. The edited text (or the edited Word file), in the same format as the input.
2. A **change log** for anything beyond Proof level: a table of
   original | revised | reason, limited to substantive changes (skip routine spelling fixes;
   give a one-line count of those instead, e.g. "४२ spelling and punctuation fixes").
3. **Queries**: places where the source or intent is unclear and the editor chose not to guess.

For a Word file, offer a version with tracked changes if the user or publisher needs to see
every edit; build it with the docx skill when asked.

## 5. Final check

Before handing over, confirm: paragraph count unchanged (if required), no banned characters,
glossary terms consistent, no English words left unintentionally, numerals consistent with the
brief. For long texts with an English source, run
`python3 ${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/scripts/qa_check.py <source> <edited> --no-hyphen`.
