# mrmaling.com

Mr. Maling's class website — links and resources for students. Static
HTML/CSS/JS, no build step. The look matches the Fifty States Challenge game:
a blue header band, cream page, coral and sunshine-yellow accents, large
Atkinson Hyperlegible text and Lilita One headings (both from Google Fonts).

## Local development

No build step, no server required for a static preview:

```bash
cd public && python3 -m http.server 8000
```

Then open http://127.0.0.1:8000.

If/when this site starts talking to Supabase (auth, forms, stored data),
copy `public/assets/js/supabase-config.example.js` to
`public/assets/js/supabase-config.js` (gitignored) and fill in a project's
`SUPABASE_URL` and **anon** key. See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).

## Structure

- `public/` — everything actually served to visitors, deployed as-is by
  Wrangler (`wrangler.jsonc` points at this directory).
  - `index.html` — the site's entry point.
  - `assets/css/fonts.css` — loads the two fonts from Google Fonts.
  - `assets/css/shared.css` — colour tokens and shared UI primitives
    (buttons, badges, tables, forms, tabs).
  - `assets/css/site.css` — the header band, page scaffold and cards used
    on every page.
  - `assets/css/resources.css` — resource-library page parts (resource
    cards, "Did you know?" fact notes).
  - `resources/live-tree-or-die/` — Live Tree or Die debate resources.
  - `resources/fifty-states/` — the Fifty States Challenge map game
    (`index.html`), its sources page, and shared state data (`data.js`).
  - `_headers` — Cloudflare cache-control rules.
- `wrangler.jsonc` — tells Cloudflare's Workers/Wrangler deploy which
  directory (`public/`) to serve as static assets.
- `scripts/build-supabase-config.js` — generates the browser Supabase config
  from environment variables at Cloudflare build time.
- `supabase/` — Supabase CLI project config, for when this site needs a backend.

## Deployment

See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for the full runbook: GitHub →
Cloudflare Workers/Pages → mrmaling.com domain (via Namecheap DNS) → Supabase.
