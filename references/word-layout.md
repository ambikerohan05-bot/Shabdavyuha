# Translating or editing a Word file with its layout intact

Every Shabdavyuh skill that returns a Word file follows this method, so tables, merged cells,
numbering, styles, text boxes, headers, footers, footnotes, links and images come back exactly
as they were. Use whatever Word tools the session offers (the docx skill, for example).

## Ground rules

1. Copy the user's file into the working folder and work only on the copy. Never write over
   the original.
2. Change the text inside the existing document. Never rebuild paragraphs, tables, lists or
   the document itself, because rebuilding loses numbering, merged cells and styles.
3. Reach every place that holds text: body paragraphs, table cells (nested tables too, and a
   merged cell only once), text boxes, headers, footers, footnotes and endnotes.

## Inside a paragraph

- A paragraph often mixes formatting: a bold label followed by normal text, an italic title,
  a link, a word in a code font. Treat each differently formatted stretch as its own piece and
  keep every piece exactly once in the Marathi. The pieces may change order to follow Marathi
  word order.
- Leave untouched: fields (page numbers, contents page, cross references), footnote and
  endnote marks, link targets, images and anything in a code font (character for character).
- Set the font of Devanagari text to Nirmala UI, in the complex script font setting as well,
  so Marathi displays the same on every computer. Keep code fonts as they are.
- Text that is only an identifier or a number that stays unchanged can be left alone.

## Long files

- Work through the file in batches of about 80 paragraphs or cells. Keep a running list of
  each piece and its Marathi, so a correction can be applied again without redoing the rest.
- Translate every batch before writing the Marathi into the copy, then write it all at once.

## Before delivering

1. Check that every piece of text was replaced and that no formatted stretch, link or mark
   went missing or appears twice.
2. Turn the result into a PDF and look at the first page, one table page and the last page
   beside the source.
3. If the file has a contents page or cross references, tell the user to open it in Word,
   select all (Ctrl+A) and press F9 so those fields show the Marathi headings.
