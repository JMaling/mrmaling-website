#!/usr/bin/env node
// Draws the grammar posters (24 x 36 in) from content.js.
//
//   node tools/posters/build.js            every poster
//   node tools/posters/build.js nouns ...  only these ids
//
// For each topic it writes poster.pdf, poster.webp and thumb.webp to
// public/reference/SHELF/SLOT/, and stops if text runs past the bottom margin
// or off the side, or if a last line is left nearly empty. Needs Playwright with Chromium, Poppler and ImageMagick.
// Then run node tools/posters/pages.js for the pages, shelves and search.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const K = require('../hand/kit.js');
const ROOT = path.join(__dirname, '..', '..'), PUB = path.join(ROOT, 'public');
const brand = JSON.parse(fs.readFileSync(path.join(PUB, 'brand.json'), 'utf8'));
const INK = brand.text.ink.classroom, YEL = brand.highlighter.color.classroom;
const font = n => 'data:font/woff2;base64,' + fs.readFileSync(path.join(PUB, 'assets/fonts', n)).toString('base64');
const FONTS = [['B', '200 800', 'bricolage-grotesque-latin.woff2'], ['A', 400, 'atkinson-hyperlegible-400-latin.woff2'], ['A', 700, 'atkinson-hyperlegible-700-latin.woff2']]
  .map(([f, w, n]) => `@font-face{font-family:${f};font-weight:${w};src:url(${font(n)})}`).join('');

const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const tagged = (cls, inner, tag) => tag ? `<span class="t"><span class="${cls}">${inner}</span><span class="tag">${tag}</span></span>` : `<span class="${cls}">${inner}</span>`;
function md(t) {
  return esc(t).replace(/~/g, '&nbsp;')
    .replace(/&lt;&lt;(.+?)(?:\|([^|]*?))?&gt;&gt;/g, (_, a, g) => tagged('dbl', a, g))
    .replace(/\{\{(.+?)(?:\|([^|]*?))?\}\}/g, (_, a, g) => tagged('und', a, g))
    .replace(/\[\[((?:<span.*?<\/span>|.)+?)(?:\|([^|\]]*?))?\]\]/g, (_, a, g) => tagged('hl', a, g))
    .replace(/\(\((.+?)(?:\|([^|]*?))?\)\)/g, (_, a, g) => `<span class="t c${/[?!]/.test(a) ? ' hi' : ''}"><span class="cir">${a}</span>${g ? `<span class="tag">${g}</span>` : ''}</span>`)
    .replace(/\*\*(-.+?)\*\*/g, '<b class="nb">$1</b>').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    // closing punctuation stays on the same line as the marked word before it
    .replace(/(<span class="(?:t|hl|und|dbl)(?: c)?">(?:(?!<span class="t).)*?<\/span>(?:<\/span>)?)([.,!?;”]+)/g, '$1$2');
}
const body = (b, one) => [
  b.lines && `<div class="lines${/\|[^\]})>]+(\]\]|\}\}|\)\)|>>)/.test(b.lines.join()) ? ' tg' : ''}">${b.lines.map(l => `<p>${md(l)}</p>`).join('')}</div>`,
  b.steps && `<div class="steps">${b.steps.map(([n, t, on]) => `<div class="step"><i class="${on ? 'on' : ''}">${n}</i><div>${[].concat(t).map(x => `<p>${md(x)}</p>`).join('')}</div></div>`).join('')}</div>`,
  b.stack && `<div class="stack">${b.stack.map(([t, g]) => `<div><p>${md(/\[\[/.test(t) ? t : `[[${t}]]`)}</p><span class="tag">${g}</span></div>`).join('')}</div>`,
  b.chips && `<div class="chips">${b.chips.map(c => `<span>${c}</span>`).join('')}</div>`,
  b.rows && `<table class="n${b.rows[0].length}">${b.rows.map(r => `<tr>${r.map((c, i) => i ? `<td>${md(c)}</td>` : `<th>${md(c)}</th>`).join('')}</tr>`).join('')}</table>`,
].filter(Boolean).join('');
const block = b => b.small ? `<p class="src">${b.label}: ${b.lines[0]}</p>`
  : `<section class="card${b.tint ? ' tint' : ''}"><h2>${b.mark ? '<s></s>' : ''}${b.label}</h2>${body(b)}</section>`;

// Jack's background shapes from the Anchor Charts designs.
const BLOBS = ['<path transform="translate(-300 -100) scale(2.5)" d="M1255.3 40.0 C1259.1 105.2 1207.5 199.3 1139.4 246.9 C1071.4 294.5 931.2 341.6 847.2 325.7 C763.3 309.9 671.6 218.1 635.7 151.6 C599.9 85.2 595.5 -11.1 632.0 -73.1 C668.5 -135.0 773.9 -208.3 854.6 -220.1 C935.4 -232.0 1049.5 -187.4 1116.3 -144.0 C1183.1 -100.7 1251.4 -25.2 1255.3 40.0Z"/>',
  '<path transform="translate(0 1500) scale(3)" d="M199.9 560.0 C193.5 599.3 164.7 635.3 129.7 658.7 C94.6 682.0 30.7 707.3 -10.5 700.2 C-51.7 693.1 -100.7 648.4 -117.6 616.1 C-134.4 583.8 -129.3 539.0 -111.5 506.2 C-93.7 473.4 -57.2 433.4 -10.6 419.5 C36.0 405.7 133.2 399.7 168.3 423.1 C203.4 446.5 206.4 520.7 199.9 560.0Z"/>'].join('');

function html(shelf, t) {
  const c = brand.strands[shelf.strand].classroom;
  return `<!doctype html><html lang="en"><meta charset="utf-8"><title>${esc(t.title).replace(/~/g, ' ')}</title><style>${FONTS}
@page{size:24in 36in;margin:0}*{box-sizing:border-box;margin:0}
/* One system for every poster. Space comes from five steps: 16, 48, 64, 80, 176.
   Reading text is 144px on a 172px line. A line that carries labels is 264px
   (172 + 92 for the label), and every line of that sentence gets the same. */
:root{--line:172px;--label:92px}
body{width:2400px;height:3600px;position:relative;overflow:hidden;background:#fffdf8;color:${INK};font:400 144px/var(--line) A;padding:176px 128px 128px;display:flex;flex-direction:column;gap:80px;-webkit-print-color-adjust:exact}
b,th{font-weight:700}svg{position:absolute;left:0;top:0;width:2400px;height:3600px}header,main{position:relative;z-index:1;display:flex;flex-direction:column}header{gap:48px}main{gap:64px}
p{text-wrap:balance}.nb{white-space:nowrap}
.eye,h2{font:600 96px/112px B;letter-spacing:10px;text-transform:uppercase;color:${c.deep}}h1{font:800 240px/252px B;letter-spacing:-4px;color:${c.base};text-wrap:balance}
h2{display:flex;align-items:center;gap:48px}s{width:88px;height:88px;flex:none}
.card{padding:64px 80px;display:flex;flex-direction:column;gap:48px}
.lines,.steps,.stack{display:flex;flex-direction:column;gap:48px}
.tg p{line-height:calc(var(--line) + var(--label));margin-top:calc(var(--label) / -2);padding-bottom:calc(var(--label) / 2)}
.t{display:inline-block;position:relative;line-height:var(--line);vertical-align:baseline;white-space:nowrap}.hl{position:relative;z-index:1}
.tag{display:block;font:600 80px/80px B;color:${c.deep};white-space:nowrap}.t .tag{position:absolute;left:50%;top:calc(50% + 86px);width:0;display:flex;justify-content:center}
.stack .tag{height:var(--label);padding-top:4px}
.c{width:.62em;margin:0 .1em 0 .04em;text-align:center}.c.hi{margin-left:.17em}.cir{font-weight:700;white-space:nowrap}
.step{display:flex;gap:64px;align-items:flex-start}.step>div{flex:1}
i{flex:none;width:160px;height:160px;margin:6px 0;font:800 120px/160px B;text-align:center;color:${c.deep}}i.on{color:#fff}
.chips{display:flex;flex-wrap:wrap;gap:48px}.chips span{font:400 128px/128px A;padding:16px 64px 28px}
table{width:100%;border-collapse:collapse;font-size:128px;line-height:140px}th{text-align:left}th,td{padding:20px 0;vertical-align:top}.n3 th{width:31.2%}.n3 td{width:34.4%}.n2 th{width:33%}
.src{font-size:88px;line-height:112px;color:${brand.text.inkSoft.classroom}}
</style><body><svg id="under"></svg><header><p class="eye">${esc(shelf.label)}</p><h1>${esc(t.title).replace(/~/g, '&nbsp;')}</h1>${t.def ? `<p>${md(t.def)}</p>` : ''}</header><main>${t.blocks.map(block).join('')}</main><svg id="over"></svg></body></html>`;
}

// Shapes are drawn on a grid five times smaller than the poster, so the pen
// wobbles by the same amount, next to the letters, as it does on the site.
const S = 5, d = n => n / S;
function art(m, c, tid) {
  let u = `<g fill="${c.tint}">${BLOBS}</g>`, o = '', n = 0;
  for (const q of tid) n = (n * 31 + q.charCodeAt(0)) % 9000;
  const next = () => (n += 17);
  K.seed(next());
  u += `<path fill="${c.base}" d="M0 0H2400V${74 + K.rnd() * 12}L1180 ${78 + K.rnd() * 10}L0 ${70 + K.rnd() * 14}Z"/><g transform="scale(${S})">`;
  for (const b of m.cards) u += K.box(d(b.x), d(b.y), d(b.w), d(b.h), 11, 2.3, b.tint ? c.tint : '#fffdf8', next(), '', 1);
  for (const b of m.chips) u += K.box(d(b.x), d(b.y), d(b.w), d(b.h), Math.min(d(b.h) / 2 - 1, 15), 1.9, '#fffdf8', next(), '', .7);
  for (const b of m.rounds) { K.seed(next()); const p = K.blob(d(b.x + b.w / 2), d(b.y + b.h / 2), d(b.w / 2 - 6), d(b.h / 2 - 6), 22, .03); u += K.pth(K.curve(p, true), b.on ? c.base : '#fffdf8') + K.brush([...p, p[0]], 2); }
  for (const b of m.rules) { K.seed(next()); u += K.line(d(b.x), d(b.y), d(b.x + b.w), d(b.y), .9, .5, c.deep); }
  // highlighter: two overlapping strokes, each with its own uneven ends
  for (const b of m.hl) {
    const over = b.partL ? 1 : 4.5, overR = b.partR ? 1 : b.stop ? 2 : 4.5, h = d(b.h);
    [[over, overR, .0, 1, 1], [over - 3, overR - 2.5, .16, .8, .55]].forEach(([l, r, dy, k, op], i) => {
      K.seed(next()); const x = d(b.x) - Math.max(l, 0), w = d(b.w) + Math.max(l, 0) + Math.max(r, 0), y = d(b.y) + h * dy, hh = h * k, j = () => (K.rnd() - .5) * 1.8;
      const p = [[x + 2.5, y + 1 + j()], [x + w * .33, y + j() * .6], [x + w * .7, y + .6 + j() * .6], [x + w - 2, y + .8 + j()], [x + w + 1 + j(), y + hh * .3], [x + w + j(), y + hh * .72], [x + w - 3, y + hh + j()], [x + w * .6, y + hh + j() * .6], [x + w * .25, y + hh - .4 + j() * .6], [x + 1.5, y + hh + j()], [x - .6 + j(), y + hh * .7], [x + j() * .8, y + hh * .28]];
      u += K.pth(K.curve(p, true), i ? '#FFDD45' : YEL, i ? ' fill-opacity=".38"' : '');
    });
  }
  for (const b of m.und) { K.seed(next()); const y = d(b.y + b.h); o += K.line(d(b.x), y, d(b.x + b.w), y, 2, .5, c.base); if (b.dbl) o += K.line(d(b.x) + .6, y + 4, d(b.x + b.w) - .4, y + 4, 2, .5, c.base); }
  for (const b of m.cir) { K.seed(next()); const cx = d(b.x), cy = d(b.y), a = K.blob(cx, cy, d(b.rx), d(b.ry), 20, .05); o += K.brush([...a, a[0], [a[1][0] + .6, a[1][1] + .8]], 1.9, c.base); }
  for (const b of m.marks) { K.seed(next()); const x = d(b.x), y = d(b.y), w = d(b.w);
    o += b.x1 ? K.line(x + 2, y + 2, x + w - 2, y + w - 2, 3, .6, c.base) + K.line(x + w - 2, y + 2, x + 2, y + w - 2, 3, .6, c.base)
      : K.brush([[x + 1, y + w * .55], [x + w * .2, y + w * .72], [x + w * .38, y + w * .9], [x + w * .55, y + w * .62], [x + w * .75, y + w * .32], [x + w, y + w * .05]], 3.2, c.base); }
  return [u + '</g>', `<g transform="scale(${S})">${o}</g>`];
}

function measure() {
  const R = e => { const r = e.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; }, $ = q => [...document.querySelectorAll(q)];
  const T = e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; };
  const lines = e => { const out = []; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n; while (n = w.nextNode()) { const g = document.createRange(); g.selectNodeContents(n); for (const r of g.getClientRects()) { const l = out.find(a => Math.abs(a.y - r.y) < 20); if (l) { const x2 = Math.max(l.x + l.w, r.right); l.x = Math.min(l.x, r.x); l.w = x2 - l.x; } else if (r.width > 2) out.push({ x: r.x, y: r.y, w: r.width, h: r.height }); } } return out; };
  // a marked word keeps its letters and punctuation with it: a line never starts with a comma
  $('p,td').forEach(e => {
    let run = [];
    const flush = () => { if (run.length > 1 && run.some(n => n.nodeType === 1 && n.matches('.t'))) { const s = document.createElement('span'); s.className = 'nb'; run[0].before(s); s.append(...run); } run = []; };
    [...e.childNodes].forEach(n => {
      if (n.nodeType !== 3) return run.push(n);
      const bits = n.data.split(/([ \n]+)/).filter(Boolean).map(t => document.createTextNode(t)); n.replaceWith(...bits);
      bits.forEach(b => /^[ \n]/.test(b.data) ? flush() : run.push(b));
    });
    flush(); e.normalize();
  });
  // a tag may be wider than its word: keep it inside the card
  $('.t .tag').forEach(e => { e.style.transform = ''; const r = T(e), c = e.closest('.card').getBoundingClientRect(), dx = Math.max(0, c.x + 72 - r.x) - Math.max(0, r.x + r.w - c.right + 72); if (dx) e.style.transform = `translateX(${dx}px)`; });
  const letter = s => /[A-Za-z0-9’-]/.test(s || '');
  const side = (e, k) => { let n = e.closest('.t') || e; n = n[k]; return !!n && n.nodeType === 3 && letter(k === 'previousSibling' ? n.data.slice(-1) : n.data[0]); };
  const hl = $('.hl').flatMap(e => lines(e).map((r, i, a) => { const em = parseFloat(getComputedStyle(e).fontSize); return { x: r.x, w: r.w, y: r.y + r.h / 2 - em * .5, h: em * 1.06, partL: i === 0 && side(e, 'previousSibling'), partR: i === a.length - 1 && side(e, 'nextSibling'), stop: i === a.length - 1 && /^[.,!?]/.test(((e.closest('.t') || e).nextSibling || {}).data || '') }; }));
  const und = $('.und,.dbl').flatMap(e => lines(e).map(r => ({ x: r.x, w: r.w, y: r.y + r.h / 2, h: 144 * .5, dbl: e.classList.contains('dbl') })));
  const cir = $('.cir').map(e => { const r = lines(e)[0], t = e.textContent, hi = /[?!]/.test(t), dots = t.length > 1; return { x: r.x + r.w / 2, y: r.y + r.h / 2 + (hi ? 4 : t === ';' ? 20 : t === ',' ? 46 : 36), rx: dots ? 92 : hi ? 58 : t === ';' ? 50 : 46, ry: hi ? 82 : t === ';' ? 66 : 46 }; });
  const over = $('h1,h2,p,.tag,td,th,.chips span').filter(e => { const r = e.matches('.t .tag') ? (q => ({ right: q.x + q.w }))(T(e)) : e.getBoundingClientRect(), p = (e.closest('.card') || document.body).getBoundingClientRect(), m = e.closest('.card') ? 50 : 120; return r.right > p.right - m + 2 || !e.matches('.tag') && !e.querySelector('.tag') && e.scrollWidth > e.clientWidth + 4 && e.clientWidth; }).map(e => e.textContent);
  const tags = $('.tag').map(T), hit = []; tags.forEach((a, i) => tags.slice(i + 1).forEach(b => { if (Math.abs(a.y - b.y) < 60 && a.x < b.x + b.w + 20 && b.x < a.x + a.w + 20) hit.push(1); }));
  // a last line under a third of the one above it, or an example that runs on when it could be one line
  const orphan = $('p,h1,td').filter(e => { const l = lines(e).filter(r => r.h > 100 || e.closest('table')).sort((a, b) => a.y - b.y); return l.length > 1 && l[l.length - 1].w < l[l.length - 2].w / 3; }).map(e => e.textContent);
  const wraps = $('.card .lines p').filter(e => lines(e).filter(r => r.h > 100).length > 1).map(e => e.textContent);
  const last = Math.max(...$('main>*').map(e => e.getBoundingClientRect().bottom));
  return { cards: $('.card').map(e => ({ ...R(e), tint: e.classList.contains('tint') })), chips: $('.chips span').map(R), rounds: $('i').map(e => ({ ...R(e), on: e.className === 'on' })), rules: $('tr').map(R), hl, und, cir, marks: $('s').map(e => ({ ...R(e), x1: /not/i.test(e.parentNode.textContent) })), over, hit: hit.length, last, orphan, wraps };
}

(async () => {
  const want = process.argv.slice(2), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 2400, height: 3600 } });
  let bad = 0;
  for (const shelf of require('./content.js')) for (const t of shelf.topics) {
    if (want.length && !want.includes(t.id)) continue;
    await pg.setContent(html(shelf, t)); await pg.evaluate(() => document.fonts.ready);
    const m = await pg.evaluate(measure);
    const [u, o] = art(m, brand.strands[shelf.strand].classroom, t.id);
    await pg.evaluate(([u, o]) => { document.querySelector('#under').innerHTML = u; document.querySelector('#over').innerHTML = o; }, [u, o]);
    const err = [m.last > 3472 && 'ends at ' + Math.round(m.last), m.over.length && 'too wide: ' + m.over.join(' / '), m.orphan.length && 'orphan: ' + m.orphan.join(' / '), m.hit && m.hit + ' tags touch'].filter(Boolean);
    if (err.length) { bad++; console.error('FIX', t.id, err.join('; ')); } else console.log('ok ', t.id, Math.round(m.last), m.wraps.length ? '2 lines: ' + m.wraps.join(' / ') : '');
    const dir = path.join(PUB, 'reference', shelf.slug, t.id); fs.mkdirSync(dir, { recursive: true });
    await pg.pdf({ path: dir + '/poster.pdf', width: '24in', height: '36in', scale: .96, printBackground: true, pageRanges: '1', tagged: true });
    execFileSync('pdftoppm', ['-r', '100', '-png', '-singlefile', dir + '/poster.pdf', '/tmp/poster-' + process.pid]);
    execFileSync('convert', ['/tmp/poster-' + process.pid + '.png', '-resize', '2400x3600!', '-quality', '85', dir + '/poster.webp']);
    execFileSync('convert', ['/tmp/poster-' + process.pid + '.png', '-resize', '400x600!', '-quality', '80', dir + '/thumb.webp']);
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
