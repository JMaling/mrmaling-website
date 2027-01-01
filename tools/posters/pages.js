#!/usr/bin/env node
// Puts the posters in content.js on the site:
//   1. a page for each poster, from docs/poster-page-template.html
//   2. the slots on each shelf page
//   3. the topic lists on Home
//   4. the search entries
// Run after node tools/posters/build.js, then run node tools/hand/build.js to
// redraw the books, which this empties.
const fs = require('fs'), path = require('path');
const shelves = require('./content.js');
const ROOT = path.join(__dirname, '..', '..') + '/', PUB = ROOT + 'public/';
const rd = f => fs.readFileSync(f, 'utf8');
const wr = (f, s) => { if (!fs.existsSync(f) || rd(f) !== s) { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s); } };
const h = t => t.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
// Every mark pair becomes plain words; a tag goes in parentheses for screen readers.
const plain = t => t.replace(/~/g, ' ').replace(/\*\*/g, '')
  .replace(/<<(.+?)(?:\|.*?)?>>/g, '$1').replace(/\{\{([^{}|]+)(?:\|[^}]*)?\}\}/g, '$1').replace(/\[\[([^\]|]+)(?:\|[^\]]*)?\]\]/g, '$1').replace(/\(\((.+?)(?:\|[^)]*)?\)\)/g, '$1').replace(/\s+/g, ' ');
const stop = t => /[.?!”]$/.test(t) ? t : t + '.';
const words = b => b.small ? `${b.label}: ${b.lines[0]}.` : `${b.label}: ` + [
  ...(b.lines || []).map(l => stop(plain(l))),
  ...(b.steps || []).map(([n, t]) => (/\w/.test(n) ? n + ': ' : '') + [].concat(t).map(x => stop(plain(x))).join(' ')),
  ...(b.stack || []).map(([t, g]) => `${g[0].toUpperCase() + g.slice(1)}: ${stop(plain(t))}`),
  ...(b.chips ? [b.chips.join(', ') + '.'] : []),
  ...(b.rows || []).map(r => stop(r.map(plain).join(', '))),
].join(' ');

const INTRO = {
  sentences: 'Sentence parts, sentence types, and how to fix common mistakes.',
  punctuation: 'Commas, apostrophes, quotation marks, and other marks.',
  'parts-of-speech': 'Nouns, verbs, and the other kinds of words.',
  'usage-and-capitals': 'Words people mix up, capital letters, verbs, and pronouns.',
  writing: 'CER paragraphs, counterarguments, editing, and revising.',
  'word-parts': 'Roots, prefixes, and suffixes.',
};
const url = (s, t) => `/reference/${s.slug}/${t.id}/`;
const tpl = rd(ROOT + 'docs/poster-page-template.html');
const shelfTpl = rd(PUB + 'reference/writing/index.html');

for (const s of shelves) {
  for (const t of s.topics) {
    const alt = [t.def && plain(t.def), ...t.blocks.map(words)].filter(Boolean).join(' ');
    const v = { 'POSTER WORDS': h(alt), 'SHELF NAME': h(s.label), TOPIC: h(t.name), SHELF: s.slug, SLOT: t.id, COLOR: s.color };
    wr(PUB + url(s, t).slice(1) + 'index.html', tpl.replace(/POSTER WORDS|SHELF NAME|TOPIC|SHELF|SLOT|COLOR/g, k => v[k]));
  }
  const slots = s.topics.map(t => `<article class="post" id="${t.id}"><div class="stand"><a href="${url(s, t)}" tabindex="-1" aria-hidden="true"><img src="${url(s, t)}thumb.webp" width="400" height="600" alt="" loading="lazy"></a></div><div class="shelf"></div><h2><a href="${url(s, t)}"><span class="mk">${h(t.name)}</span></a></h2><p><a href="${url(s, t)}">Open Poster</a></p></article>`).join('\n');
  const others = shelves.filter(o => o !== s).map(o => `<div class="c-${o.color}"><!-- books:${o.slug} --><!-- /books --><span class="shelf"></span><a href="/reference/${o.slug}/"><span class="mk">${h(o.label)}</span></a></div>`).join('');
  const f = PUB + `reference/${s.slug}/index.html`;
  wr(f, shelfTpl.replace(/<title>.*?<\/title>/, `<title>${h(s.label)} | Mr. Maling&#x27;s Website</title>`)
    .replace(/(<meta name="description" content=").*?"/, `$1${h(s.label)} reference posters. ${h(INTRO[s.slug])}"`)
    .replace(/<div class="wrap c-\w+">/, `<div class="wrap c-${s.color}">`)
    .replace(/<span aria-current="page">.*?<\/span>/, `<span aria-current="page">${h(s.label)}</span>`)
    .replace(/<h1>.*?<\/h1><p>.*?<\/p>/, `<h1><span class="mk">${h(s.label)}</span></h1><p>${h(INTRO[s.slug])}</p>`)
    .replace(/<div class="wall">[\s\S]*?<section class="others">[\s\S]*?<\/section>/, () => `<div class="wall">${slots}</div></div>\n<section class="others"><h2>Other Shelves</h2><div>${others}</div></section>`));
}

const strands = shelves.map(s => `<section class="strand c-${s.color}"><!-- books:${s.slug} --><!-- /books --><div class="shelf"></div><h3><a href="/reference/${s.slug}/"><span class="mk">${h(s.label)}</span></a></h3><ul>${s.topics.map(t => `<li><a href="${url(s, t)}"><span class="mk">${h(t.name)}</span></a></li>`).join('')}</ul></section>`).join('\n');
wr(PUB + 'index.html', rd(PUB + 'index.html').replace(/<div class="strands">[\s\S]*?<\/section><\/div>/, () => `<div class="strands">${strands}</div>`));

const sf = PUB + 'assets/js/site-index.js', src = rd(sf), at = src.indexOf('window.SITE_INDEX = ');
const list = JSON.parse(src.slice(src.indexOf('[', at), src.lastIndexOf(']') + 1)).filter(x => !x.u.startsWith('/reference/'));
for (const s of shelves) {
  list.push({ t: s.label, w: 'References', u: `/reference/${s.slug}/`, c: s.color, k: INTRO[s.slug] + ' Grammar posters.' });
  for (const t of s.topics) list.push({ t: t.name, w: `References › ${s.label}`, u: url(s, t), c: s.color, k: t.k });
}
wr(sf, src.slice(0, at) + 'window.SITE_INDEX = ' + JSON.stringify(list, null, 1) + ';\n');
console.log('posters: ' + shelves.reduce((n, s) => n + s.topics.length, 0) + ' pages on ' + shelves.length + ' shelves. Now run node tools/hand/build.js');
