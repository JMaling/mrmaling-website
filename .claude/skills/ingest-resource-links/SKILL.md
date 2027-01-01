---
name: ingest-resource-links
description: Review resource links on this site's student assignment resource pages (public/resources/<topic>/index.html, such as live-tree-or-die) for a recurring mistake — a link's own description tells students to use only part of the target page (a specific reading, section, or map) while the href points at the whole page, so students land on the wrong scope and risk hitting content the assignment wants them to avoid. Use this whenever adding new resource links to an assignment page, when asked to "ingest" or "add" new material/links/sources to the site, or when auditing an existing page for this problem. Also trigger on phrases like "review the resource links," "check these links," or "does this page have the Reading-1 problem."
---

# Reviewing resource links for partial-page mismatches

The page this covers today is `public/resources/live-tree-or-die/index.html`
(Class Assignments). The map games under `public/resources/` are built from
`tools/` and have their own source lists, so leave their pages alone.

On an assignment page, each link is an `<article>` in the sources list: an
`<h2>` holding the link, `<p class="from">` for the publisher, `<p class="desc">`
for the description, and sometimes `<p class="note">`. Copy an existing one when
adding a link, and check the publisher's name and the description against the
real page.

## The mistake this catches

A resource card links to an external page (nps.gov, si.edu, a museum site, etc.)
with its own short description of what to look for. Sometimes that description
actually names a *specific part* of the target page — "Use Reading 1 only,"
"use the map," "stop before the section on missionization" — while the `href`
points at the entire page, which might also contain a second reading, several
unrelated maps, or later/off-topic history the assignment explicitly wants
students to avoid. The student then has to go hunting for the right part, and
may read content the card was trying to keep them away from.

The fix is always one of two things: point straight at the specific image, or
pull the specific text onto this site as a cited excerpt. Never leave a link
pointing at a whole page while the description says "only" part of it applies.

## Step 1 — Find the flagged links

Run this from the repository root:

```bash
grep -noiE '<p class="(desc|note)">.*(only|section on|sections on|stop before|skip the|the section).*</p>' public/resources/live-tree-or-die/index.html
```

Also check for the same `href` reused across two or more different topic
cards with a different "focus on X" instruction each time — that reuse is
itself a strong signal the source is a multi-topic hub page, even if the
wording above doesn't happen to match:

```bash
grep -oE 'href="https[^"]*"' public/resources/<topic>/index.html | sort | uniq -c | sort -rn | awk '$1>1'
```

Not every hit is a real problem. A link used once, for one card, with general
reading guidance ("use the sections on kivas" in an FAQ organized by topic)
is usually fine — it's the combination of **(a) an "only/skip/stop before"
instruction** and often **(b) the same URL serving multiple different cards**
that means the page is a hub and the current link is pointing at too much of
it. When in doubt, actually fetch the page (next step) and look.

## Step 2 — Fetch the real source, precisely

Don't rely on `WebFetch`'s summary for this — it's a small model and it
guesses at image URLs and paraphrases text instead of quoting it exactly.
Pull the raw page and read it directly instead:

```bash
curl -s -A "Mozilla/5.0" "<source-url>" -o /tmp/source.html --max-time 20
```

Then find the actual structure: `grep -n "<h2\|<h3\|<h4"` for headings,
`grep -n "Reading\|Map\|section"` for numbered/named parts, and
`grep -oE 'src="[^"]*\.(png|jpg|jpeg)"'` or `grep -n "og:image"` for image
URLs. For the actual prose, isolate the chunk between two headings and strip
tags:

```bash
python3 -c "
import re
html = open('/tmp/source.html').read()
start = html.find('<the heading text that starts the part you want>')
end = html.find('<the heading text that starts the next part>')
text = re.sub(r'<br\s*/?>', '\n', html[start:end])
text = re.sub(r'</p>', '\n\n', text)
text = re.sub(r'<[^>]+>', '', text)
print(text.strip())
"
```

Confirm whether the source is a U.S. government site (nps.gov, si.edu, a
state/federal agency) — that content is public domain and safe to quote at
length with attribution. For anything else, keep the excerpt substantially
shorter than the original and lean toward paraphrase.

## Step 3 — Decide: direct image link, or standalone excerpt page

**The flagged part is a standalone image** (a map, photo, diagram with its
own stable URL): just change the resource's `href` straight to that image
URL. Keep `target="_blank" rel="noopener noreferrer"` since it's still an
external asset. No new page needed.

**The flagged part is a segment of text** (a numbered reading, a subsection
under a heading, an FAQ answer): pull that text out into a new page on this
site under a `sources/` folder next to the page that cites it, e.g.
`public/resources/<topic>/sources/<slug>/index.html`, and point the resource link
at that instead.

## Step 4 — Build the excerpt page

No excerpt page exists on the site right now, so start from the assignment page
that will link to it. Copy `public/resources/live-tree-or-die/index.html`: keep
its `<head>` (fonts, `tokens.css`, `site.css` and the other stylesheets, with the
same `?v=` versions), its header, its footer, and its scripts. Then replace what
is inside `<main>`:

- The `<h1>` is the reading's own title, not the title of the page it came from.
- Under it, one line says what is included. For a partial excerpt it also says
  what was left out and why, such as "This is Reading 1 only. The source page
  also has Reading 2, which covers later history." This line replaces the
  "only" or "skip" instruction on the card.
- Then the text, with an `<h2>` for each subsection it has.
- At the end, the source: publisher, page title, which part this is, and a link
  to the full page with `target="_blank" rel="noopener noreferrer"`.
- A link back to the assignment page.

Read `docs/STYLE.md` before adding any styling, and use the colors and fonts in
`tokens.css`. Write the line under the title with the humanizer skill.

Add the page to `public/assets/js/site-index.js` if students should find it in
search. If you change a shared stylesheet or script, raise its `?v=` on every
page that loads it.

## Step 5 — Update the citing resource card

On the page(s) that linked to the original hub URL, change the `href` to the
new local page (drop `target="_blank"` — it's an internal
link now) or the direct image URL (external, keep `target="_blank"`). Rewrite
the link label and description so they no longer need "only" / "skip" /
"stop before" language — the link itself now points at exactly the right
scope, so the instruction that used to compensate for a bad link isn't
needed anymore. If several cards on the same page cited the same hub URL
for different reasons, it's fine for all of them to
point at the same one excerpt page — don't fragment a single cohesive
reading into several near-duplicate pages just to give each card its own
target.

## Step 6 — Verify locally before calling it done

```bash
cd public && python3 -m http.server 8000
```

Load the changed assignment page and click through to each new/changed link.
Confirm: the new page has the same header and look as the rest of the site, the
source at the end links to the original, and the card shows the cleaned-up
label/description. Stop the server when done.

## Dead links

To find links that no longer work anywhere on the site, run
`python3 tools/common/check_links.py`, or start the "Check links" workflow on
GitHub. Open the ones it calls "unsure" by hand.

## Scope — don't over-apply this

Most resource links on this site are fine as-is: a dedicated, single-topic
page that one card points to needs no changes. Only apply this treatment
when there's an actual mismatch — the description names a specific part of
the target, but the link points at more than that. If a resource's
description just describes what a whole, single-topic page is about, leave
it alone.
