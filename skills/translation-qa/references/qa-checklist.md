# Mechanical QA checklist (English source vs Marathi target)

Run these checks on every pair before reading for meaning. Each finding is only a candidate:
read the paragraph pair before reporting it. For long texts, go paragraph by paragraph and keep
a list of findings with the paragraph number.

1. **Paragraph count.** Compare the counts. A difference is expected where the brief allows
   paragraphs to be split or merged; then match paragraphs by content instead of position.
2. **Numbers.** Every number, date, percentage, section number and amount in the English
   appears in the matching Marathi paragraph. Treat १२३ and 123 as the same number. Where
   paragraphs were split or merged, check that each figure still appears once nearby.
3. **Length.** A Marathi paragraph far shorter or longer than its neighbours suggest, compared
   with its English paragraph, may hide an omission or an addition. Read it.
4. **Leftover English.** Words in Roman script left in the Marathi. Names of publications,
   bibliographic references, code and protected identifiers may stay; anything else is a miss.
5. **Hyphens and dashes.** Any hyphen, en dash or em dash in the Marathi prose when the brief
   bans them. Hyphens inside protected identifiers (commands, file names, part numbers, case
   numbers, UI labels) are expected.
6. **Numerals.** Devanagari and Western digits mixed in running text, against the brief.
7. **Quotes and brackets.** Opening and closing quotation marks and brackets balance.
8. **Danda.** A danda (।) used as a full stop in Marathi prose; Marathi prose uses the full
   stop.
9. **Glossary.** For each English term in the project glossary (`marathi-glossary.md`, any
   Markdown table with English | Marathi in the first two columns) that occurs in a
   paragraph, its approved Marathi rendering appears in the matching Marathi paragraph.
10. **Links, code, placeholders and marks.** Placeholders ({0}, {user}, %s), keyboard keys,
    error codes, version numbers, link targets, footnote marks and code font text are
    identical in count and content.
