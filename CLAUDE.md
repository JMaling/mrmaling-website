# CLAUDE.md

## Brand

Shared fonts and colors live in brand.json. Change them there first, then update tokens.css. Do not settle anything listed in openDecisions without asking Jack.

- brand.json is at `public/brand.json` (served at `/brand.json`).
- To update tokens.css, run `node scripts/sync-brand.js`. It rewrites only the `brand:start` / `brand:end` block. `node scripts/sync-brand.js --check` reports drift.
