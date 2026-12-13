---
name: translation-qa
description: "This skill should be used when the user asks to \"QA this translation\", \"check the Marathi against the English\", \"compare source and translation\", \"find omissions\", \"check numbers and names\", \"is anything missing in the translation\", \"तपासणी कर\", or wants a final quality check on a Marathi translation before sending it to a publisher or client.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Translation QA (English source vs Marathi target)

Find every place where the Marathi does not faithfully carry the English: omissions,
additions, wrong figures, inconsistent names or terms, leftover English and rule violations.
Report findings; do not rewrite the translation unless asked. Check against Rohan's default
brief at `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` (plus any project brief): it bans hyphens, wants Devanagari numerals and acronyms,
and allows paragraphs to be split or merged.

## 1. Gather inputs

- The English source and the Marathi target (.docx, .txt, .md, or pasted text).
- `translation-brief.md` and `marathi-glossary.md` from the working folder, if present.

## 2. Run the mechanical check

Go through the checklist at `${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/references/qa-checklist.md`:
paragraph counts, numbers per paragraph (१२३ and 123 count as equal), length outliers that hint
at omissions, Roman-script words left in the Marathi, hyphens and dashes, mixed numerals,
unbalanced quotes, danda use, glossary misses, and links, code, placeholders and marks.

Check hyphens by default (the default brief bans them); skip that check only when a project
brief allows hyphens. Hyphens inside protected identifiers are expected. When paragraphs were
split or merged, a paragraph-count difference and number mismatches between neighbouring
paragraphs are expected: check that each figure still appears somewhere nearby. Use the
project glossary when one exists. Every item is a candidate; verify each one by reading the
paragraph pair before reporting it.

## 3. Read for meaning

The checklist cannot judge meaning. Read the pair paragraph by paragraph (for very long texts,
read all flagged paragraphs plus a sample of at least one in five others) and check:

- **Omissions**: a clause, qualifier, hedge ("reportedly", "allegedly"), list item or quote
  missing in Marathi.
- **Additions**: explanation or emphasis not in the source.
- **Sense errors**: negation flipped, subject/object swapped, tense or modality changed
  (may vs will, could vs did), wrong referent for a pronoun.
- **Names and ranks**: same person spelled the same way throughout; ranks and designations
  correct; (निवृत्त) kept for (Retd).
- **Terms**: one English term rendered one way across the text, matching the glossary.
- **Quotes and attributions**: quoted speech still attributed to the same person.

## 4. Report

Deliver a short report, most serious first:

| ¶ | Issue type | English | Marathi now | Suggested fix |
|---|---|---|---|---|

Group trivial items (spacing, punctuation) into a single count line. End with a one-line
verdict: ready to send, ready after the listed fixes, or needs another pass. Offer to apply the
fixes (via the marathi-editing skill) rather than applying them unasked.
