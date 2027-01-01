import { el, button, select, field, attempt, ask, flipCard, COLORS } from './ui.js';
import { slugOf, defOf, weekOf, weekSpan, planningWeek, longDate, shortDate, ordinal } from './vocab.js';
import { weekly } from './weekly.js';
import { challenges } from './challenges.js';

const SECTIONS = { words: ['Words', words], weekly: ['Weekly Vocabulary', weekly], challenges: ['Challenge Questions', challenges] };

/** ctx: { store, data, canEdit, memory } */
export function wordBank(main, ctx) {
  let open = ctx.memory.get('wb-section');
  if (!SECTIONS[open]) open = 'words';
  const nav = el('nav', { class: 'subtabs', 'aria-label': 'Word Bank sections' }), body = el('section', { class: 'sheet stack' });
  const show = () => {
    nav.replaceChildren(...Object.entries(SECTIONS).map(([k, [label]]) =>
      el('button', { type: 'button', 'aria-current': k === open ? 'page' : null, onclick: () => { open = k; ctx.memory.set('wb-section', k); show(); } }, el('span', { 'data-t': label }, label))));
    body.replaceChildren();
    SECTIONS[open][1](body, ctx);
  };
  main.append(el('h1', {}, 'Word Bank'), nav, body);
  show();
}

export const gradesIn = ({ courses, words }) =>
  [...new Set([...courses.map((c) => c.grade), ...words.flatMap((w) => w.grades)])].sort((a, b) => a - b);

/** Each class keeps one color across the Word Bank. */
export const colorOf = (data, g) => 'c-' + (g === null ? 'yellow' : COLORS[gradesIn(data).indexOf(g) % COLORS.length]);
export const className = (data, g) => {
  if (g === null) return 'No Class';
  const c = data.courses.find((x) => x.grade === g);
  return (g ? ordinal(g) + ' Grade' : 'Kindergarten') + (c ? ': ' + c.name : '');
};
/** The word's units for one class. Unit names can end with a grade, such as "(7th)". */
const unitsFor = (units, g) => {
  const own = units.filter((u) => { const m = u.match(/\((K|\d+\w\w)\)$/); return !m || g === null || m[1] === ordinal(g); });
  return (own.length ? own : units).join('; ') || 'Not set';
};
export const wordBack = (data, g, units, week) => [['Class', className(data, g)], ['Unit', unitsFor(units, g)], ['Week', week ? longDate(weekOf(week)) : 'Not set']];

function words(body, ctx) {
  const { store, data, canEdit, memory } = ctx;
  let editing = null;   // 'grade/slug', because a word can be in two classes
  const open = new Set((memory.get('wb-open') || '').split(','));
  const q = el('input', { type: 'search', 'aria-label': 'Search words, definitions or units', placeholder: 'Search words, definitions or units', oninput: () => list() });
  const sort = select([['az', 'A to Z'], ['new', 'Newest Taught'], ['added', 'Newest Added']], memory.get('wb-sort') || 'az', () => { memory.set('wb-sort', sort.value); list(); });
  sort.setAttribute('aria-label', 'Sort');
  const week = el('select', { 'aria-label': 'Week taught', onchange: () => list() });
  /** Quick choices, then every week that has words. Runs again after a save, which can add a week. */
  function fillWeeks() {
    const now = new Date(), kept = week.value, label = (c) => shortDate(weekSpan(c, now)[0]);
    const weeks = [...new Set(data.words.flatMap((w) => Object.values(w.taught).map(weekOf)))].sort().reverse();
    week.replaceChildren(new Option('All Weeks', ''), new Option(`This Week (${label('this')})`, 'this'), new Option(`Next Week (${label('next')})`, 'next'),
      new Option('Last 2 Weeks', 'last2'), new Option('Last 4 Weeks', 'last4'), ...weeks.map((d) => new Option('Week of ' + longDate(d), d)));
    week.value = [...week.options].some((o) => o.value === kept) ? kept : '';
  }
  const count = el('span', { class: 'muted', role: 'status' }), rows = el('div', { class: 'groups' });

  const keep = (row) => { data.words = [...data.words.filter((w) => w.slug !== row.slug), row]; };
  const byWord = (a, b) => a.word.localeCompare(b.word);

  function list() {
    fillWeeks();
    const s = q.value.trim().toLowerCase(), span = week.value && weekSpan(week.value, new Date());
    // A word can be taught to each class in a different week, so the week is checked class by class.
    const inWeek = (w, g) => { if (!span) return true; const t = w.taught[String(g)]; return !!t && weekOf(t) >= span[0] && weekOf(t) <= span[1]; };
    const shown = data.words.filter((w) => !s || [w.word, w.mine, w.mw, w.pos, ...w.units].some((v) => v.toLowerCase().includes(s))).sort(byWord);
    if (sort.value === 'added') shown.sort((a, b) => b.added_at.localeCompare(a.added_at));
    const groups = [...gradesIn(data), null].map((g) => [g, shown.filter((w) => (g === null ? !w.grades.length : w.grades.includes(g)) && inWeek(w, g))])
      .filter(([g, ws]) => ws.length || (!s && !span && g !== null));
    count.textContent = `${new Set(groups.flatMap(([, ws]) => ws)).size} of ${data.words.length} Words`;
    rows.replaceChildren(...(groups.length ? groups.map(([g, ws]) => group(g, ws, s || span)) : [el('p', { class: 'muted' }, data.words.length ? (span && !s ? 'No words were taught in that time.' : 'No words match.') : 'No words yet.')]));
  }

  /** One class. Its title opens and closes it. A search or a week opens every class with a match. */
  function group(g, ws, searching) {
    const key = String(g), cards = el('div', { class: 'spread' });
    const latest = (w) => w.taught[key] || w.added_at.slice(0, 10);
    if (sort.value === 'new') ws.sort((a, b) => latest(b).localeCompare(latest(a)));
    const fill = () => { if (!cards.childElementCount) cards.append(...(ws.length ? ws.map((w, i) => editing === key + '/' + w.slug ? editRow(w) : card(w, g, i)) : [el('p', { class: 'muted' }, 'No words yet.')])); };
    const d = el('details', { class: 'group', open: !!searching || open.has(key), ontoggle: () => {
      if (d.open) fill();
      if (searching) return;
      open[d.open ? 'add' : 'delete'](key); memory.set('wb-open', [...open].join(','));
    } }, el('summary', {}, el('h2', { class: 'hl ' + colorOf(data, g) }, className(data, g)), el('span', { class: 'muted' }, ws.length === 1 ? '1 Word' : `${ws.length} Words`)), cards);
    if (d.open) fill();
    return d;
  }

  function card(w, g, i) {
    return flipCard(w.word, i, [
      el('h3', {}, el('span', { class: 'hl' }, w.word)), w.pos && el('p', { class: 'muted' }, w.pos), el('p', {}, defOf(w) || 'No definition yet.')
    ], wordBack(data, g, w.units, w.taught[String(g)]), canEdit && [
      button('Edit', () => { editing = g + '/' + w.slug; list(); rows.querySelector('textarea').focus(); }, 'small', { 'aria-label': 'Edit ' + w.word }),
      button('Delete', async (e) => {
        if (!await ask(w.grades.length > 1 ? `Delete “${w.word}” from all ${w.grades.length} classes?` : `Delete “${w.word}”?`, 'Delete')) return;
        if (await attempt(e.target, () => store.deleteWord(w.slug), 'Word deleted.')) { data.words = data.words.filter((x) => x !== w); list(); }
      }, 'small', { 'aria-label': 'Delete ' + w.word })]);
  }

  /** Grade checkboxes, each with the week the word was taught. */
  function gradePicker(w, week) {
    const all = [...new Set([...gradesIn(data), ...w.grades])].sort((a, b) => a - b);
    const items = all.map((g) => ({
      g, on: el('input', { type: 'checkbox', checked: w.grades.includes(g) }),
      when: el('input', { type: 'date', value: w.taught[g] || (w.grades.includes(g) ? '' : week), 'aria-label': `Week taught, ${ordinal(g)} grade` })
    }));
    const node = el('fieldset', { class: 'grades' }, el('legend', {}, el('span', { class: 'hl' }, 'Classes and Week Taught')),
      items.length ? items.map((i) => el('div', {}, el('label', {}, i.on, ' ' + ordinal(i.g)), i.when)) : el('p', { class: 'muted' }, 'Add a class in the Classes tab to choose grades.'));
    return { node, read: () => {
      const on = items.filter((i) => i.on.checked);
      return { grades: on.map((i) => i.g), taught: Object.fromEntries(on.filter((i) => i.when.value).map((i) => [i.g, weekOf(i.when.value)])) };
    } };
  }

  function form(w, title, onDone, onCancel) {
    const isNew = !w.slug;
    const word = el('input', { type: 'text', value: w.word, required: true, maxlength: 80, autocomplete: 'off' });
    const pos = el('input', { type: 'text', value: w.pos, maxlength: 40 });
    const units = el('input', { type: 'text', value: w.units.join('; ') });
    const mineBox = el('textarea', { value: w.mine, rows: 2 });
    const gp = gradePicker(w, planningWeek(new Date()));
    const error = el('p', { class: 'error', role: 'alert' });
    return el('form', { class: 'stack', 'aria-label': title, onsubmit: async (e) => {
      e.preventDefault(); error.textContent = '';
      const slug = w.slug || slugOf(word.value);
      if (!slug) { error.textContent = 'Use letters or numbers in the word.'; return; }
      if (isNew && data.words.some((x) => x.slug === slug)) { error.textContent = `“${word.value.trim()}” is already in the Word Bank. Edit it in the list.`; return; }
      const next = { slug, word: isNew ? word.value.trim() : w.word, pos: pos.value.trim(), mine: mineBox.value.trim(),
        units: [...new Set(units.value.split(';').map((s) => s.trim()).filter(Boolean))], ...gp.read() };
      await attempt(e.submitter, async () => { keep(await store.saveWord(next)); onDone(); }, isNew ? 'Word added.' : 'Word saved.');
    } },
    el('div', { class: 'cols' }, isNew && field('Word', word), field('Part of Speech', pos), field('Units', units, 'Separate units with a semicolon')),
    field('Your Definition', mineBox, 'Used instead of Merriam-Webster wherever this word appears'),
    w.mw && el('p', {}, el('b', {}, 'Merriam-Webster Intermediate' + (w.mw_sense ? ` (sense: ${w.mw_sense})` : '') + ': '), w.mw),
    gp.node, error,
    el('div', { class: 'acts' }, el('button', { class: 'btn primary' }, isNew ? 'Add Word' : 'Save'), onCancel && button('Cancel', onCancel)));
  }
  const editRow = (w) => el('article', { class: 'card stack wide' }, el('h3', {}, w.word),
    form(w, 'Edit ' + w.word, () => { editing = null; list(); }, () => { editing = null; list(); }));

  if (canEdit) {
    const panel = el('details', { class: 'part' });
    const fresh = () => panel.replaceChildren(el('summary', {}, el('h2', { class: 'hl c-purple' }, 'Add a Word')),
      form({ slug: '', word: '', pos: '', mine: '', units: [], grades: [], taught: {} }, 'Add a Word', () => { fresh(); list(); panel.querySelector('input').focus(); }));
    fresh(); body.append(panel);
  }
  body.append(el('div', { class: 'toolbar' }, q, week, sort, count), rows);
  list();
}
