/** el('p', { class: 'x', onclick: f }, 'text', node): text is always set as text, never as HTML. */
export function el(tag, props = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (v === undefined || v === null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'class') e.className = v;
    else if (k === 'value' || k === 'checked') e[k] = v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  e.append(...kids.flat().filter((k) => k !== null && k !== undefined && k !== false));
  return e;
}

/** A page title with one white sheet under it (docs/STYLE.md). */
export const page = (title, ...inside) => [el('h1', {}, title), el('section', { class: 'sheet' }, ...inside)];

export const button = (label, onclick, cls = '', props = {}) => el('button', { type: 'button', class: 'btn ' + cls, onclick, ...props }, label);

let n = 0;
/** A labeled field. `control` is an input, select or textarea. A hint shows inside it while it is empty. */
export function field(label, control, hint) {
  control.id ||= 'f' + ++n;
  if (hint) { control.placeholder = hint; control.setAttribute('aria-description', hint); }
  return el('div', { class: 'field' }, el('label', { for: control.id }, el('span', { class: 'hl' }, label)), control);
}

export const COLORS = ['blue', 'green', 'orange', 'purple', 'red', 'yellow'];
/** A card that turns over when pressed. The front sets its size. `back` is a list of [label, text],
    `acts` are buttons for the back, and `i` is the card's place, so neighbors differ in color. */
export function flipCard(name, i, front, back, acts) {
  let over = false;
  const turn = () => { over = !over; show(); (over ? b : a).querySelector('.flip').focus({ preventScroll: true }); };
  const a = el('div', { class: 'face' }, el('button', { type: 'button', class: 'flip', 'aria-label': `Show class, unit and week for ${name}`, onclick: turn }), front);
  const b = el('div', { class: 'face back' }, el('button', { type: 'button', class: 'flip', 'aria-label': `Show definition of ${name}`, onclick: turn }),
    el('dl', {}, back.map(([k, v]) => el('div', {}, el('dt', {}, k), ' ', el('dd', {}, v)))), acts && el('div', { class: 'acts' }, acts));
  const card = el('article', { class: 'turn c-' + COLORS[i % COLORS.length] }, el('div', { class: 'inner' }, a, b));
  const show = () => { card.classList.toggle('over', over); a.inert = over; b.inert = !over; };
  show();
  return card;
}
export const select = (options, value, onchange) => {
  const s = el('select', { onchange });
  for (const [v, text] of options) s.append(new Option(text, v));
  s.value = String(value);
  return s;
};

let timer;
export function toast(text, bad = false) {
  const t = document.getElementById('toast');
  t.textContent = text; t.className = 'toast' + (bad ? ' bad' : ''); t.hidden = false;
  clearTimeout(timer); timer = setTimeout(() => { t.hidden = true; }, bad ? 9000 : 4000);
}

/** Runs a save, keeps its button from being pressed twice, and says when it fails. */
export async function attempt(btn, fn, done) {
  if (btn) btn.disabled = true;
  try { await fn(); if (done) toast(done); return true; }
  catch (e) { console.error(e); toast('Not saved. ' + (navigator.onLine ? 'Try again in a moment.' : 'You are offline.'), true); return false; }
  finally { if (btn) btn.disabled = false; }
}

export function download(name, data, type) {
  const a = el('a', { href: URL.createObjectURL(new Blob([data], { type })), download: name });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 10000);
}

/** Asks before something that is hard to undo. Resolves true or false. */
export function ask(text, yes) {
  return new Promise((done) => {
    const d = el('dialog', { 'aria-label': text, onclose: () => { d.remove(); done(d.returnValue === 'yes'); } },
      el('form', { method: 'dialog', class: 'stack' }, el('p', {}, text),
        el('div', { class: 'acts' }, el('button', { class: 'btn primary', value: 'yes' }, yes), el('button', { class: 'btn', value: 'no', autofocus: true }, 'Cancel'))));
    document.body.append(d); d.showModal();
  });
}
