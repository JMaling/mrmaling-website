# World Countries Challenge: build tools

The game's pages live in `public/resources/world-countries/` (what gets deployed).
Everything on a country card comes from a published source; nothing is typed by hand
except the short display names and accepted spellings in `build_facts.py`.

| File | What it does |
|---|---|
| `inputs/` | Downloaded source data: UN member list, ISO/UN-M49 country-codes CSV, Natural Earth 1:50m shapes, CIA World Factbook JSON |
| `fetch_territories.py` | Adds the Factbook entries for the 33 territories to `inputs/` (already run) |
| `build_facts.py` | Reads `inputs/` and writes `facts.json` (capital, population, area, government, independence, currency, continent) |
| `build_maps.py` | Projects the shapes per continent and writes `maps.json` |
| `build_globe.py` | Writes the globe outlines (`public/resources/world-countries/globe/coarse.js` and `fine.js`); `globe.js` is the globe renderer, inlined into the page by `build_pages.py`. It draws the map on a hidden 2D canvas (only pieces on screen), then WebGL 2 adds terrain, ocean depth, and the ball shading; without WebGL 2 the plain 2D globe is shown |
| `build_relief.py` | Shrinks two public-domain Natural Earth rasters into `globe/relief.jpg` and `globe/depth.jpg` (terrain and ocean depth). The download steps are at the top of the file |
| `build_econ.py` | Writes `econ.json`: each place's GDP (current U.S. dollars, World Bank checked against the IMF or Factbook) and its biggest city (Factbook and GeoNames, with Wikipedia as tie-breaker). Runs offline from `inputs/econ_extract.json`; `--refresh` downloads again. `write_site.py` merges it into `data.js` |
| `write_site.py` | Writes `data.js` and `maps/*.js` into `public/resources/world-countries/`. The close-up shapes go in `maps/closeups.js`, which the game loads after the map |
| `style.css`, `game.js` | The game's styles and code |
| `build_pages.py` | Builds `index.html` and `sources.html` from the two files above |

## Rebuild

```bash
cd tools/world-countries
python3 build_facts.py && python3 build_maps.py && python3 write_site.py && python3 build_pages.py
```

Edit `game.js` or `style.css` (not the built HTML), then run `build_pages.py`.
The site header, favicon and library page styles come from the built Fifty States pages, so rebuild that game first if they changed.

## Adding more facts later

Add the field in `build_facts.py` from a source, pass it through `write_site.py`, and show it in `cardTop()` in `game.js`.
Add the source to the `SRC` list in `write_site.py`.

## Known limits

- Palestine: the Factbook has no capital, government type, or independence date for it, so the card says "Not listed".
- "Independence" is the Factbook's first entry for that field; for older countries it is a founding date.
- Territories: 33 dependent territories with their own Factbook entry and Natural Earth shape. Uninhabited ones, and ones with disputed status (Taiwan, Kosovo, Western Sahara), are left gray. Add more in `TERRITORIES` in `build_facts.py`.
- Currency is the ISO 4217 name, so some countries list two.
