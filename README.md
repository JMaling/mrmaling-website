# mrmaling.com

Mr. Maling's class website: a games area and a library of grammar reference
posters for students in grades 6-8 (and for them to come back to later).
Static HTML/CSS/JS, no build step. The look is a class binder: warm paper,
warm black ink, one highlighter color per reference category on staggered
divider tabs. Fonts (Atkinson Hyperlegible, Bricolage Grotesque) are
self-hosted.

## Local development

No build step, no server required for a static preview:

```bash
cd public && python3 -m http.server 8000
```

Then open http://127.0.0.1:8000.

The student site does not use Supabase. If it ever does, copy `public/assets/js/supabase-config.example.js` to
`public/assets/js/supabase-config.js` (gitignored) and fill in a project's
`SUPABASE_URL` and **anon** key. See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).

## Structure

- `public/` - everything actually served, deployed as-is by Wrangler.
  - `index.html` - home: the games, six shelves of books, class assignments.
  - `reference/<category>/index.html` - one page per category (Sentences,
    Punctuation, Parts of Speech, Usage & Capitals, Writing, Word Parts) with a
    poster per topic. To change or add one, follow [`docs/ADDING-POSTERS.md`](docs/ADDING-POSTERS.md).
  - `404.html` - shown for any address that doesn't exist (`not_found_handling`
    in `wrangler.jsonc`).
  - `search/index.html` + `assets/js/site-index.js` - site search. Poster
    entries come from `tools/posters/`. Add a line for any other new page.
  - `resources/fifty-states/` - the Fifty States Challenge game, its fact
    library, and its sources page (shared data in `data.js`).
  - `resources/live-tree-or-die/` - the Live Tree or Die assignment resources.
  - `brand.json` - shared fonts and colors for the site and classroom materials
    (public at `/brand.json`). Change shared values here first.
  - `assets/css/tokens.css` - colors, type, shape, motion. Its brand block is
    copied from `brand.json` by `node scripts/sync-brand.js`. How to use them:
    [`docs/STYLE.md`](docs/STYLE.md).
  - `assets/css/site.css` - base styles, header, footer, print.
  - `assets/css/hand.css` - the hand-drawn look for the site pages.
  - `assets/css/games.css` - the same look for both map games.
  - `assets/hand/` - the drawn outlines and pictures. Made by
    `node tools/hand/build.js`, which also redraws the books in the pages.
  - `assets/js/header.js` - the search icon on small screens.
  - `assets/js/fact-library.js` - the piles of cards in both fact libraries.
  - `assets/css/fonts.css` and `assets/fonts/` - self-hosted fonts.
- `_headers` — Cloudflare cache-control rules.
- `wrangler.jsonc` — tells Cloudflare's Workers/Wrangler deploy which
  directory (`public/`) to serve as static assets.
- `scripts/sync-brand.js` — copies brand.json's web fonts and colors into
  tokens.css (`--check` reports drift).
- `scripts/build-supabase-config.js` — generates the browser Supabase config
  from environment variables at Cloudflare build time.
- `supabase/` — Supabase CLI project config, for when this site needs a backend.

- `teachers/` - the teacher site (sign-in, Word Bank), a separate Worker from
  the student site. `node scripts/build-teacher-site.js --sample` builds it into
  `teachers-dist/` with made-up data; then run
  `python3 -m http.server 8001 -d teachers-dist`.
- `supabase/migrations/` - its tables and access rules. Test the rules with
  `scripts/test-database.sh` (needs Postgres installed), and the Word Bank's
  rules with `node --test teachers/test/*.cjs`.

## Deployment

See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for the full runbook: GitHub →
Cloudflare Workers/Pages → mrmaling.com domain (via Namecheap DNS) → Supabase.
