# Fifty States Challenge: build tools

The game's source lives here. The built pages live in
`public/resources/fifty-states/` (index.html, library.html, sources.html,
data.js), which is what gets deployed. Edit the source, then rebuild.

| File | What it is |
|---|---|
| `template.html` | The game: styles, map code, unlock engine, state data. Becomes `index.html` and `data.js` |
| `library.template.html`, `sources.template.html` | The fact library and sources pages. `build.py` fills in the favicon, stylesheet links and site header from `template.html` |
| `facts/out/*.json` | The 500 checked facts, by group of states (A to G). Each fact has its source URL and the exact supporting quote |
| `facts/BRIEF.md` | The rules the fact research followed |
| `paths.json` | The map shapes |
| `merge.py` | Copies the facts from `facts/out` into `template.html`. Facts with a second source link live only in `template.html`, and `merge.py` keeps them |
| `build.py` | Builds the pages into `public/resources/fifty-states/` |

## Rebuild

```bash
cd tools/fifty-states
python3 merge.py   # only after editing a facts/out/*.json file (needs node)
python3 build.py
```

When the source matches the live pages, a rebuild changes nothing: `git status public/` stays clean.
If you edit the state data, also change `DATA_V` in `build.py` so browsers fetch the new `data.js`.
Never edit the built pages by hand, because the next rebuild would undo it. That includes shared ink colors
and the favicon: change them in the source here and in `../world-countries/style.css`, then rebuild both games.

The hand-drawn look comes from `public/assets/css/games.css`, and the library's cards from `public/assets/js/fact-library.js`. `public/assets/js/game-fit.js` sizes the map and the card to the window. Both games load them, and no build makes them.

World Countries copies its site header, favicon and library styles from these built pages, so rebuild this game first.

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
