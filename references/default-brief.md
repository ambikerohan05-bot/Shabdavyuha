# Rohan's default brief (applies to every Shabdavyuh skill)

These are Rohan's standing rules for all Marathi output: translations of any kind, editing,
QA, Marathi writing and promotional copy. They replace the older defaults in the individual
skills and the style guide. A `translation-brief.md` in the working folder (for one book,
client or publisher) overrides this file, and so does anything the user says in the request.
When a brief already exists in the working folder, still apply every rule below that it does
not mention.

## The rules

| # | Rule | Default |
|---|---|---|
| 1 | Numerals | Devanagari (२०२६, १५ ऑगस्ट १९४७, ३०० किलोमीटर) |
| 2 | Hyphens | Banned. Rephrase (पाक आणि बांगलादेश यांच्यातील) or use a plain space where the compound is standard (हिंद प्रशांत क्षेत्र, जेएफ १७, जैश ए मोहम्मद). En and em dashes are banned too; use commas or restructure |
| 3 | Acronyms and model names | Devanagari (बीएनपी, आयएसआय, जेएफ १७, बीएनएस, एफआयआर) |
| 4 | Paragraphs | Splitting or merging is allowed where it reads better in Marathi |
| 5 | Loanwords | Prefer the familiar English word in Devanagari (कॉरिडॉर, सिम्युलेटर, स्टाफ, ड्रोन) over a rarer Marathi coinage |
| 6 | Tone | Render casual, ironic or witty lines with lively Marathi idioms rather than flat literal phrasing |
| 7 | "Pak" | Use पाक only where the English says "Pak"; write पाकिस्तान where it says "Pakistan" |
| 8 | Slips in the English source | Fix obvious slips quietly in the Marathi (typos such as "Dakha", stray fragments such as "Wh", accidental duplicated sentences, broken grammar) and list every fix at the end under "Fixed in the source". Doubtful facts, figures, names or claims are not slips: translate them as written and flag them as queries |
| 9 | Offensive or loaded wording | Use the neutral form (for example पाकिस्तानी for "Paki") and flag it at the end |
| 10 | Register | Readable, punchy Marathi of a quality newspaper column (for example Maharashtra Times) |
| 11 | Output | A Word file with the source layout preserved (method in `${CLAUDE_PLUGIN_ROOT}/references/word-layout.md`) |
| 12 | Title | Write a catchy Marathi newspaper-style headline instead of a literal title translation, and give the literal rendering in the covering note so Rohan can choose |

## Hard exceptions (correctness, not style)

These never change, whatever the rules above say, because changing them would corrupt data or
break the document:

- **Identifiers keep their exact characters**, hyphens and Roman letters included: vehicle,
  registration, case or crime, mobile, Aadhaar style and part numbers (MH-12-AB-1234), ISBNs,
  URLs, e-mail addresses, file names, version numbers, error codes, bibliographic entries.
- **Technical protected text** stays character for character: code, commands, placeholders
  ({0}, %s), keyboard keys, parameter and API names, UI labels the user sees on an English
  screen, and values that must match a screen or a record.
- **Formatting, fields and marks inside a paragraph** (a bold label, a link, a page number field,
  a footnote mark) and the structure of tables, forms and numbered items:
  numbered steps, numbered paragraphs (cross-referenced as "para 3.2") and form fields are never
  split, merged or renumbered. Rule 4 applies only to running prose. In a Word file, a split
  becomes a line break inside the same paragraph, and a merge moves the text into the earlier
  paragraph and leaves the later one empty only when that paragraph has no special formatting.
- **Official documents** (FIRs, panchnamas, court orders, affidavits, forms, GRs, notifications):
  rule 8 covers only obvious typing slips, never names, numbers, dates, sections or amounts.
  Rule 6 applies only where the source itself is casual (for example, a witness's own words);
  official wording stays in formal administrative Marathi. Rule 12 does not rename a printed form
  or document title; keep the official title and offer a catchy headline only if the
  translation is for publication.
- **Book chapters** keep their chapter titles; rule 12 applies to articles, columns and
  stand-alone pieces unless Rohan asks for a headline on a chapter.
- **Quotes from laws, treaties and official statements** are translated faithfully without
  idioms.

## End-of-delivery checklist

Every translation or edit ends with these sections (skip any that are empty):

1. **Headline**: the catchy Marathi headline plus the literal rendering.
2. **Fixed in the source**: each quiet fix (English as written → what the Marathi assumes).
3. **Flagged wording**: loaded or offensive words that were neutralised.
4. **Queries**: doubtful facts, names or meaning left as written.
5. **Term decisions**: new terms (English | Marathi | note), offering to add them to the glossary.

Before delivering, search the Marathi for "-", "‐", "‑", "–" and "—" and remove every one that is
not inside a protected identifier, and run the hyphen check in the translation-qa checklist.
