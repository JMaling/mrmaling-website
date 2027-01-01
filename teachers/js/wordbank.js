import { el, button, select, field, attempt, ask } from './ui.js';
import { slugOf, defOf, weekOf, planningWeek, shortDate, ordinal } from './vocab.js';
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

function words(body, ctx) {
  const { store, data, canEdit, memory } = ctx;
  let editing = null;
  const q = el('input', { type: 'search', 'aria-label': 'Search words, definitions or units', placeholder: 'Search words, definitions or units', oninput: () => list() });
  const grade = select([['', 'All Grades'], ...gradesIn(data).map((g) => [g, ordinal(g)])], '', () => list());
  grade.setAttribute('aria-label', 'Grade');
  const sort = select([['az', 'A to Z'], ['new', 'Newest Taught'], ['added', 'Newest Added']], memory.get('wb-sort') || 'az', () => { memory.set('wb-sort', sort.value); list(); });
  sort.setAttribute('aria-label', 'Sort');
  const count = el('span', { class: 'muted', role: 'status' }), rows = el('div', { class: 'words' });

  const keep = (row) => { data.words = [...data.words.filter((w) => w.slug !== row.slug), row]; };
  const latest = (w) => Object.values(w.taught).sort().pop() || w.added_at.slice(0, 10);
  const byWord = (a, b) => a.word.localeCompare(b.word);

  function list() {
    const s = q.value.trim().toLowerCase();
    const shown = data.words.filter((w) => (!grade.value || w.grades.includes(Number(grade.value)))
      && (!s || [w.word, w.mine, w.mw, w.pos, ...w.units].some((v) => v.toLowerCase().includes(s)))).sort(byWord);
    if (sort.value === 'new') shown.sort((a, b) => latest(b).localeCompare(latest(a)));
    if (sort.value === 'added') shown.sort((a, b) => b.added_at.localeCompare(a.added_at));
    count.textContent = `${shown.length} of ${data.words.length} words`;
    rows.replaceChildren(...(shown.length ? shown.map((w) => editing === w.slug ? editRow(w) : row(w))
      : [el('p', { class: 'muted' }, data.words.length ? 'No words match.' : 'No words yet.')]));
  }

  function row(w) {
    const dates = Object.keys(w.taught).sort().map((g) => `${ordinal(g)}: week of ${shortDate(w.taught[g])}`);
    return el('article', { class: 'word' },
      el('div', {}, el('h2', {}, w.word), el('p', { class: 'muted' }, [w.pos, w.units.join('; ')].filter(Boolean).join(' · ')),
        dates.length ? el('p', { class: 'muted' }, dates.join(', ')) : null),
      el('div', {},
        w.mine && el('p', { class: 'def mine' }, el('b', {}, 'Teacher’s Definition'), w.mine),
        w.mw && el('p', { class: 'def' + (w.mine ? ' unused' : '') }, el('b', {}, 'Merriam-Webster Intermediate' + (w.mw_sense ? ' · ' + w.mw_sense : '')), w.mw),
        !defOf(w) && el('p', { class: 'muted' }, 'No definition yet.'),
        canEdit && el('div', { class: 'acts' },
          button('Edit', () => { editing = w.slug; list(); rows.querySelector('textarea').focus(); }, 'small', { 'aria-label': 'Edit ' + w.word }),
          button('Delete', async (e) => {
            if (!await ask(`Delete “${w.word}”?`, 'Delete')) return;
            if (await attempt(e.target, () => store.deleteWord(w.slug), 'Word deleted.')) { data.words = data.words.filter((x) => x !== w); list(); }
          }, 'small', { 'aria-label': 'Delete ' + w.word }))));
  }

  /** Grade checkboxes, each with the week the word was taught. */
  function gradePicker(w, week) {
    const all = [...new Set([...gradesIn(data), ...w.grades])].sort((a, b) => a - b);
    const items = all.map((g) => ({
      g, on: el('input', { type: 'checkbox', checked: w.grades.includes(g) }),
      when: el('input', { type: 'date', value: w.taught[g] || (w.grades.includes(g) ? '' : week), 'aria-label': `Week taught, ${ordinal(g)} grade` })
    }));
    const node = el('fieldset', { class: 'grades' }, el('legend', {}, 'Grades and Week Taught'),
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
    el('div', { class: 'cols' }, isNew && field('Word', word), field('Part of Speech', pos), field('Units', units, 'Separate units with a semicolon.')),
    field('Your Definition', mineBox, 'Used instead of Merriam-Webster wherever this word appears.'),
    gp.node, error,
    el('div', { class: 'acts' }, el('button', { class: 'btn primary' }, isNew ? 'Add Word' : 'Save'), onCancel && button('Cancel', onCancel)));
  }
  const editRow = (w) => el('article', { class: 'word editing' }, el('h2', {}, w.word),
    form(w, 'Edit ' + w.word, () => { editing = null; list(); }, () => { editing = null; list(); }));

  if (canEdit) {
    const panel = el('details', { class: 'part' });
    const fresh = () => panel.replaceChildren(el('summary', {}, 'Add a Word'),
      form({ slug: '', word: '', pos: '', mine: '', units: [], grades: [], taught: {} }, 'Add a Word', () => { fresh(); list(); panel.querySelector('input').focus(); }));
    fresh(); body.append(panel);
  }
  body.append(el('div', { class: 'toolbar' }, q, grade, sort, count), rows);
  list();
}
