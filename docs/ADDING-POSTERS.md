# Adding a poster to a grammar shelf

You need the finished poster as a one-page PDF. Example below: the "CER: Claim"
slot on the Writing shelf, so SHELF is `writing` and SLOT is `cer-claim` (the
slot's `id` in `public/reference/writing/index.html`).

This repository is public. Anything committed here can be seen before it is
published, even on a branch.

1. **Make the folder** `public/reference/SHELF/SLOT/` and put the PDF in it as
   `poster.pdf`.
2. **Make the two pictures** in that folder (needs Poppler and ImageMagick):

   ```bash
   pdftoppm -r 150 -png -singlefile poster.pdf /tmp/poster
   convert /tmp/poster.png -resize 2400x -quality 85 poster.webp
   convert /tmp/poster.png -resize 400x -quality 80 thumb.webp
   ```

3. **Make the page.** Copy `docs/poster-page-template.html` to `index.html` in
   that folder. Replace every `TOPIC`, `SHELF NAME`, `SHELF`, `SLOT` and
   `COLOR` (sentences blue, punctuation red, parts-of-speech green,
   usage-and-capitals purple, writing orange). Replace `POSTER WORDS` with the
   poster's own words. They sit in the picture's `alt` text, so screen readers
   read them but they do not show on the page. Write any `"` as `&quot;`.
   If the poster is not 24 × 36 in, set the image's `width` and `height` to the
   real size of `poster.webp`.
4. **Fill the slot** in `public/reference/SHELF/index.html`. Keep the
   `<article>` tag as it is and replace what is inside it (use the real size of
   `thumb.webp`):

   ```html
   <div class="stand"><a href="/reference/writing/cer-claim/" tabindex="-1" aria-hidden="true"><img src="/reference/writing/cer-claim/thumb.webp" width="400" height="600" alt=""></a></div><div class="shelf"></div><h2><a href="/reference/writing/cer-claim/"><span class="mk">CER: Claim</span></a></h2><p><a href="/reference/writing/cer-claim/">Open Poster</a></p>
   ```

   On Home (`public/index.html`), point the topic's link in the Writing list at
   `/reference/writing/cer-claim/`, then run `node tools/hand/build.js` so its
   book opens the poster too.

5. **Update search** in `public/assets/js/site-index.js`. The topic already has
   an entry. Point its `u` at the new page, and add `k` with other words a
   student might type:

   ```js
   {
    "t": "CER: Claim",
    "w": "References › Writing",
    "u": "/reference/writing/cer-claim/",
    "c": "orange",
    "k": "poster"
   },
   ```

   Then raise the `site-index.js?v=` number in `public/search/index.html`.
6. **Check it**: `cd public && python3 -m http.server 8000`. Open the shelf,
   the poster, Download PDF and Print (one page), and search for the topic.
7. Open a pull request. Merging to `main` publishes to mrmaling.com.
