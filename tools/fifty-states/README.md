# Fifty States Challenge: build tools

The game's source lives here. The built pages live in
`public/resources/fifty-states/` (index.html, library.html, sources.html,
data.js), which is what gets deployed. Edit the source, then rebuild.

| File | What it is |
|---|---|
| `template.html` | The game: styles, map code, unlock engine, state data |
| `facts/out/*.json` | The 500 checked facts, by group of states (A to G). Each fact has its source URL and the exact supporting quote |
| `facts/BRIEF.md` | The rules the fact research followed |
| `paths.json` | The map shapes |
| `merge.py` | Copies the facts from `facts/out` into `template.html` |
| `build.py` | Builds the pages into `public/resources/fifty-states/` (and a copy in `out/artifact/`) |

## Rebuild

```bash
cd tools/fifty-states
python3 merge.py   # only after editing a facts/out/*.json file (needs node)
python3 build.py
```

## Preview locally

```bash
python3 -m http.server 8787 --directory public
# then open http://localhost:8787
```

## Deploy

```bash
npx wrangler deploy
```

Progress in the game is stored only in the student's browser (localStorage).
Nothing about a student is sent anywhere.
