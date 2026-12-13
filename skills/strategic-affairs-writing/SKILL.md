---
name: strategic-affairs-writing
description: "This skill should be used when the user asks to \"write an op-ed\", \"draft a commentary\", \"write a research paper\", \"write a policy brief\", \"draft a book chapter\", \"write an article on India-Israel / Iran / counterterrorism / Pakistan / West Asia / Indo-Pacific\", \"मराठी लेख लिही\", or wants analytical writing on geopolitics, defence, counterterrorism or India's foreign policy, in English or Marathi.\n"
metadata:
  version: "1.0.0"
  author: "Rohan Ambike"
---

# Strategic-Affairs Writing

Draft analytical writing for Rohan Ambike: author of *Toward Armageddon* and *The Shadow War*,
researcher on counterterrorism, India-Israel relations and West Asia, writing for think tanks,
journals, newspapers (English and Marathi) and his own books. Formats and conventions are in
`${CLAUDE_PLUGIN_ROOT}/skills/strategic-affairs-writing/references/formats.md`.

## 1. Pin down the brief

Establish (from the request, or with one short question round if missing):

- **Format**: op-ed, expert commentary, policy brief, research paper, book chapter, newspaper
  column (Marathi), or interview questions.
- **Outlet** and its word limit and citation style, if known.
- **Language**: English or Marathi (for Marathi, apply Rohan's default brief at
  `${CLAUDE_PLUGIN_ROOT}/references/default-brief.md` and the book-translation style guide at
  `${CLAUDE_PLUGIN_ROOT}/skills/book-translation/references/style-guide.md` and the glossary).
- **Argument**: the one claim the piece makes. If the user has not given one, propose two or
  three candidate theses and let them choose before drafting.
- **Co-author**, if any, and how sections are split.

## 2. Research

- Search the web for every current fact: who holds a post now, latest agreements, figures,
  dates, casualty numbers, exercise names, statements. Prefer primary sources (MEA, PIB,
  ministry sites, UN documents, official transcripts) and established outlets and think tanks.
- Keep a source list as research proceeds: claim, source title, outlet, date, URL.
- Use expert voices in Rohan's established way: institutionally anchored retired military
  officers and strategic-affairs scholars, cited with full rank or designation and affiliation.
  Quote only what the expert actually said in a findable source, or what Rohan supplies from his
  own interviews and correspondence. Never invent or "reconstruct" a quote. Mark any quote Rohan
  still needs to confirm with [confirm with source].
- Present contested points (casualty counts, attribution of attacks, legal status of
  territories) with the disagreement and the sources, rather than settling them silently.

## 3. Draft

- Lead with the argument, not background. Op-eds and commentaries make their claim in the
  first two paragraphs.
- Write from an Indian strategic vantage point: what this means for India's interests,
  options and risks, ending in concrete implications or recommendations where the format allows.
- Keep prose tight and specific: names, dates, numbers, places. Avoid filler phrases
  ("in today's complex world", "it is pertinent to note").
- Cite inline or in footnotes per the outlet's style (default: numbered footnotes with
  author, title, outlet, date, URL).
- Respect the word limit within ±5%.

## 4. Deliver

- Deliver the piece as a Docs artifact by default; produce a Word file only if the user or
  outlet asks for .docx.
- Follow it with: word count, the source list, any [confirm with source] items, and a
  suggested headline plus two alternates.
- For a Marathi piece, lead with a catchy Marathi newspaper headline, and run a final check
  for hyphens and dashes (none allowed outside identifiers).
- For a Marathi version of an English piece, translate it with the book-translation skill
  rather than writing a looser parallel text, unless the user asks for an adapted column.
