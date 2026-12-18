# Brief: verified state facts for a middle school geography game

You're researching facts for the Fifty States Challenge, a game that middle
school social studies students (ages about 11–14) play to learn the U.S.
states. Students unlock facts as they play and collect them in a "fact
library". The teacher requires every fact to be accurate, cited and
appropriate for this age.

## Your job

Your input file lists your states. Each state has some existing facts,
with the source they were claimed to come from. For each state:

1. **Check every existing fact against a live source.** Open a page
   that supports it and confirm the fact. Many existing facts cite
   Britannica, which can't be opened from here: find the fact on one of
   the allowed sites below instead and cite that page.
   - Confirmed: keep the fact. Fix the wording if the source says it
     slightly differently (for example a different number).
   - Not confirmed after a reasonable search (the claimed page plus one or
     two other authoritative pages): drop it and say why.
2. **Add new facts until the state has exactly 10.** Spread them across
   categories: history, people, geography, nature, government, culture,
   economy, science. Mix famous facts with surprising ones that a
   12-year-old would find interesting.
3. **Order the 10 facts** so the two best "starter" facts come first.
   These two are shown free to every student, so they should be
   well-known, foundational and engaging. The other 8 are unlocked as
   rewards, so they can be more surprising.

## Rules for every fact

- **One clear sentence**, or two short ones, at most about 35 words.
  Write at a 6th–8th grade reading level, in plain words, with no jargon.
  End with a period.
- **Verified.** You must have opened a page that supports it, and you
  quote the exact supporting words from that page in `quote` (under 40
  words, copied exactly). No quote, no fact.
- **A wide range of reliable sources.** Use the most authoritative source
  for each fact, for example:
  - U.S. Census Bureau, USGS, NOAA/National Weather Service, NASA
  - National Park Service (nps.gov), National Archives, Library of
    Congress, Smithsonian
  - USDA National Agricultural Statistics Service
  - USAFacts (usafacts.org): a nonpartisan nonprofit that republishes
    government data. Use it for statistics (population, people, economy,
    education, land). In `publisher` write "USAFacts", and add the
    government agency behind the number in `data_from` (for example
    "U.S. Census Bureau"). Give the year the number describes in the text
    ("In 2023, …").
  - Aim for at least 2 USAFacts "by the numbers" facts per state, and at
    least 4 different publishers per state overall.
  - Don't use Wikipedia, blogs, tourism marketing copy or AI-generated
    sites.
- **Appropriate for middle school.**
  - Nothing graphic, gory or frightening, and no sexual content, drugs or
    alcohol.
  - Hard history (slavery, removal of Native nations, internment, civil
    rights violence) may be included, but stated factually and
    respectfully, without graphic detail.
  - No current partisan politics, and nothing that mocks any group.
  - Use current, respectful names for peoples and places.
- **Not time-sensitive.** Avoid "currently", rankings that change yearly
  or living people's records, unless the source states a fixed date
  ("in 2020…").
- **Avoid naming the "Gulf of Mexico" or "Gulf of America".** Its official
  U.S. name changed in 2025, so write around it ("the Gulf coast" is
  fine).
- **No duplicates:** nothing that repeats another fact in the same state.
- **Don't give away the state too easily for blanked clues:** avoid facts
  whose only content is the state's own name or nickname (the game blanks
  the state's name out of facts to use them as clues).

## Output

Write a JSON file to
`/tmp/claude-0/s/902412922424/scratchpad/facts/out/<GROUP>.json` (your
group letter). It's an array with one object per state:

```json
{
  "state": "Maine",
  "facts": [
    {
      "text": "…",
      "category": "history|people|geography|nature|government|culture|economy|science",
      "publisher": "National Park Service",
      "title": "Acadia National Park: Cadillac Mountain",
      "url": "https://www.nps.gov/acad/…",
      "data_from": "only for USAFacts: the government agency, else omit",
      "quote": "exact words from the page that support the fact",
      "origin": "existing|new"
    }
  ],
  "dropped": [ { "text": "…", "reason": "…" } ]
}
```

Use the most specific URL you opened (the actual page, not a site's
homepage). `title` is the page's own title. Check the JSON parses before
you finish: run `python3 -m json.tool <file> > /dev/null`.

In your final reply, say in a few lines:
- how many facts per state you wrote
- what you dropped and why
- any states where you couldn't reach 10 verified facts

## Which sites you can open

This session's network allows only these hosts (plus package registries):
www.nps.gov, usafacts.org, www.census.gov, www.usgs.gov,
pubs.usgs.gov, www.loc.gov, www.archives.gov, www.nass.usda.gov,
www.noaa.gov, www.weather.gov, www.nasa.gov. www.britannica.com and
www.si.edu refuse automated readers, so don't use them. Other hosts are
blocked: don't try them.

Fetch pages with WebFetch. If WebFetch can't reach an allowed host, use
curl through the proxy instead, for example:
`curl -sL --max-time 30 -A 'Mozilla/5.0' URL | python3 -c "import sys,re,html;t=sys.stdin.read();t=re.sub(r'(?s)<(script|style).*?</\1>','',t);print(html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))[:20000])"`
To find pages, use WebSearch restricted to these sites (for example
`site:nps.gov`), then open the result.

If pages can't be fetched at all, stop and say so. Don't write facts from
memory.
