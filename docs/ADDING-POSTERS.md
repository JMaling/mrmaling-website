# Grammar posters

Every poster is drawn from one file, [`tools/posters/content.js`](../tools/posters/content.js).
It holds the words, the shelf and slot names, the letter on the book's spine,
and the search words. Colors and fonts come from `public/brand.json`.

This repository is public. Anything committed here can be seen before it is
published, even on a branch.

## Change or add a poster

1. Edit or add the topic in `content.js`. The top of the file explains the
   marks for bold, highlights, underlines, circles and labels. `by` says whose
   words the definition is. Definitions marked `new` were not written by
   Mr. Maling, so check them with him.
2. Run these, in order (needs Playwright with Chromium, Poppler and
   ImageMagick):

   ```bash
   node tools/posters/build.js nouns verbs   # only these ids; leave out for all
   node tools/posters/pages.js
   node tools/hand/build.js
   ```

   `build.js` draws `poster.pdf` (24 × 36 in), `poster.webp` and `thumb.webp`.
   It prints FIX when text does not fit: shorten the words.
   `pages.js` writes the poster's page, its shelf, the list on Home and the
   search entry. `hand/build.js` redraws the books.
3. Look at `poster.webp`, then raise the `site-index.js?v=` number in
   `public/search/index.html`.
4. Check it: `cd public && python3 -m http.server 8000`. Open the shelf, the
   poster, Download PDF and Print (it prints `poster.pdf`), and search for the topic.
5. Open a pull request. Merging to `main` publishes to mrmaling.com.

To remove a poster, delete its topic from `content.js` and its folder under
`public/reference/`, then run the last two commands.

## A new shelf

Add the strand to `public/brand.json`, `scripts/sync-brand.js` and the
category hooks in `tokens.css`, add its intro to `INTRO` in `pages.js` and its
color to `PAL` in `tools/hand/build.js`, then add the shelf to `content.js`.

## Poster rules

- One idea per poster. The definition is one or two short sentences.
- Rules and examples are short enough for a 6th grader to read from a seat.
  Examples are general history facts.
- Ink outlines, boxes and the highlighter are hand-drawn, like the site.
- Text is never smaller than 80 px on the 2400 px poster (0.8 in).
- Every poster uses the same sizes and spaces: title 240 px, text 144 px on a
  172 px line, lines with labels 264 px, and gaps of 16, 48, 64, 80 or 176 px.
  When words do not fit, shorten the words and leave the spacing alone.
- No orphans. Keep an example on one line when it fits. When it needs two, break
  it into even parts. `build.js` prints FIX when a last line is too short.
- Say a sentence "is a complete thought". It never "has" or "contains" one.
- Say "and FANBOYS", as in "Use a comma and FANBOYS."
- On the site, the hand-drawn outline (`frame.svg`) sits over the poster's
  edges, so the color bar meets the line. The outline is not part of the PDF.
