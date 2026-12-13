---
name: book-translation
description: "This skill should be used when the user asks to \"translate this chapter into Marathi\", \"translate this book\", \"Marathi translation of this section\", \"EN to MR\", \"अनुवाद कर\", or hands over English nonfiction (geopolitics, defence, counterterrorism, history, memoir, self-help, biography) to be rendered into publishable Marathi prose.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# English → Marathi Book Translation

Produce publishable Marathi translations of English nonfiction for Rohan Ambike, a published
Marathi translator (Modi 3.0, India vs China, Tipu Sultan, The Battle of Haji Pir, the
Jaish-e-Mohammed book, Young Wired and Not Woke, पैसे वाचवण्याची कला). The target reader is an
educated Marathi reader of serious nonfiction. The bar: the text reads as if it were written in
Marathi, while staying faithful to every fact, claim and nuance of the source.

Read `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` (Rohan's standing rules) and
`${CLAUDE_PLUGIN_ROOT}/skills/book-translation/references/style-guide.md` before the first
translation in a session. It holds the house rules for numerals, names, acronyms, punctuation,
quotes, footnotes and register.

## 1. Set up the project (once per book)

Look in the working folder for a `translation-brief.md` and a `marathi-glossary.md`. If they
exist, read both and follow them; they override the default brief for that book.

Without a project brief, apply the default brief as it stands and do not ask about numerals,
hyphens, acronyms, paragraphs, tone or output again. For a new book, ask only what the default
brief cannot know (title, author, publisher, Marathi title if decided, and whether the
publisher's own rules differ from the default brief), then save a `translation-brief.md` in the
working folder that records only the differences. For a single article or chapter, do not ask
anything: start translating.

## 2. Pre-pass before translating

Before writing any Marathi:

1. Read the whole chunk (chapter or section) once for argument and tone.
2. Extract every proper noun, organisation, acronym, military rank, place, date and number.
3. Check each term against the project glossary (`marathi-glossary.md`) and the starter glossary
   at `${CLAUDE_PLUGIN_ROOT}/skills/marathi-glossary/references/starter-glossary.md`. Project
   glossary wins over starter glossary.
4. For terms with no entry, choose a rendering using the style guide and note it for the
   end-of-chunk term list. Never render the same English term two different ways within a book
   unless the context demands a different sense (e.g. "strategic" as सामरिक vs धोरणात्मक).

## 3. Translate

- Work in chunks of roughly 1,500 to 2,500 English words so quality holds. For a whole book,
  go chapter by chapter and keep a running term list.
- Paragraphs may be split or merged where that reads better in Marathi (default brief rule 4),
  within the hard exceptions for headings, lists, numbered items and layout.
- Rebuild sentences in natural Marathi order (subject, object, verb). Break long English
  sentences into two or three Marathi sentences inside the same paragraph when that reads
  better. Do not calque English idioms; find the Marathi equivalent or render the meaning.
  Give casual, ironic or witty lines a lively Marathi idiom in the register of a newspaper
  column.
- Preserve meaning exactly: no additions, omissions, softening, or editorialising. Keep hedges
  ("reportedly", "allegedly", "according to") because they carry legal and factual weight.
- Keep direct quotations as quotations, translated faithfully, with the speaker and designation
  intact.
- Keep headings, subheadings, lists, epigraphs and block quotes in the same structure.
- For a Word source, translate in place with the shared layout tool so styles, headings,
  tables and footnotes survive (Devanagari is set to Nirmala UI automatically):
  `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py extract SOURCE.docx segments.json --batch 80`,
  translate each batch into `{"id": "marathi"}` JSON keeping every ⟦fN⟧, ⟦cN⟧, ⟦xN⟧ marker,
  then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/docx_layout.py apply SOURCE.docx OUTPUT_MR.docx tr_*.json`.
  Never overwrite the user's original file.

## 4. Self-check before delivering

Run the translation-qa skill's checks on the chunk (numbers and dates, names, leftover English
words, hyphens). Run
`python3 ${CLAUDE_PLUGIN_ROOT}/skills/translation-qa/scripts/qa_check.py <source> <target> --no-hyphen`
and fix every real issue it surfaces before handing over. Remove every hyphen and dash outside a
protected identifier. Where paragraphs were split or merged, number mismatches between
neighbouring paragraphs are expected; check that each figure still appears once.

## 5. Deliver

Deliver the translated chunk as a Word file with the source layout preserved (unless the brief
says otherwise), then end with the default brief's checklist:

1. **Headline**: a catchy Marathi newspaper-style headline, plus the literal rendering of the
   original title. For a book chapter, keep the chapter title unless Rohan asks for a headline.
2. **Fixed in the source**: each obvious slip fixed quietly (English as written → what the
   Marathi assumes).
3. **Flagged wording**: offensive or loaded words that were neutralised.
4. **Translator's queries**: doubtful facts, figures, names, unclear referents or meaning,
   translated as written and flagged.
5. **Term decisions**: a compact table of new terms chosen in this chunk
   (English | Marathi | note). Offer to add them to `marathi-glossary.md`.

Keep the covering message short. Do not summarise the chapter back to the user.
