# Implementation Plan: World Countries round 2 (six changes)

Scope: World Countries Challenge only (`tools/world-countries/*`, built into `public/resources/world-countries/`). Fifty States has no pop-ups and is untouched.
Build: `cd tools/world-countries && python3 build_pages.py` (game.js / style.css / globe.js changes). Data changes also need `write_site.py`.

## Findings that shaped the order
- Message text lives in `checkSpell()` (spell) and `ask()/handle click` (find/clue); `toast()` already covers the pop-up, and in "Limit Popups" mode `toast()` itself writes to `#fb`, so only the *extra* `#fb` writes go.
- The close-up outline (`z` in maps.json) is projected with the continent's Albers map (World uses Equal Earth) and includes every overseas piece, so proportions are off and the country shrinks. The shaded-relief pictures (`zr/`) are baked to match, so any projection change means re-baking them, which needs the Natural Earth SR_50M raster (not in the repo) plus Pillow/numpy. This is the one risky item, so it goes first as a feasibility check.
- `tiles()` (Wordle colours + help text) and `checkSpell()` are the same code region as the message removal, so those two go back to back.
- Capital/city text is built in `build_facts.py` / `build_econ.py` and merged by `write_site.py`; display is `cardTop()` in game.js.

## Task order
1. T6 Close-ups: spike (is the raster obtainable and does the bake run?)  [risk first]
2. T1 Remove "N tries left" style messages in the card
3. T3 Spell It: blank letter spots + exact-position letters only, no help text
4. T2 Best-score box: 500 ms click guard
5. T4 Round size chooser (min 5, up to all)
6. T5 Capital / biggest-city text: no long parentheticals, <= 3 lines, footnotes for disputed/dual capitals only
7. T6 Close-ups: build (main landmass only, per-country Albers, re-bake relief)
8. Final checkpoint: axe, smoke test, Lighthouse spot check

## Risks
| Risk | Impact | Mitigation |
|---|---|---|
| SR_50M download / numpy not available | High (close-up terrain) | Spike first; fall back to baking from `globe/relief.jpg` (lower resolution) or hiding terrain in close-ups |
| "Territories" meaning is ambiguous | Med | Interpreted as overseas/outlying pieces of a country inside its close-up; stated in summary |
| Capital dispute list is a judgment call | Med | Footnote only the standard cases (Israel/Palestine Jerusalem, dual capitals); list shown in summary for review |
