import { el, button, select, field, attempt } from './ui.js';
import { gradesIn, colorOf } from './wordbank.js';
import { defOf, ordinal, shortDate, slugOf } from './vocab.js';

const TYPES = { imagine: 'Imagine It', fits: 'Which Word Fits? (Retired)', name: 'Name the Word (Retired)', synant: 'Synonym or Antonym (Retired)', odd: 'Odd One Out (Retired)' };
const FRAMES = { life: 'In Your Life', fiction: 'Imagine If' };
const STATUS = { draft: 'Waiting for Review', vetted: 'Approved', rejected: 'Rejected' };

export function challenges(body, ctx) {
  const { store, data, canEdit } = ctx;
  let editing = null;
  const word = (id) => data.words.find((w) => w.slug === id);
  const status = select([['', 'All'], ...Object.entries(STATUS)], canEdit ? 'draft' : '', () => list());
  const grade = select([['', 'All Grades'], ...gradesIn(data).map((g) => [g, ordinal(g)])], '', () => list());
  status.setAttribute('aria-label', 'Status'); grade.setAttribute('aria-label', 'Grade');
  const count = el('span', { class: 'muted', role: 'status' }), rows = el('div', { class: 'grid big' });

  /** What the answer slide says. The two retired word types quote the word's live definition. */
  function answer(c) {
    if (c.type === 'imagine') return c.model && c.include ? `One strong answer: ${c.model} Strong answers include: ${c.include}` : '';
    if (c.type === 'fits' || c.type === 'name') { const w = word(c.words[0]); return w && defOf(w) ? `The answer is “${w.word}.” It means: ${defOf(w)}` : ''; }
    return c.explanation;
  }
  const save = (btn, c, patch, done) => attempt(btn, async () => {
    const { teacher_id, updated_at, ...row } = { ...c, ...patch };
    const next = await store.saveChallenge(row);
    data.challenges = [...data.challenges.filter((x) => x.id !== next.id), next];
    editing = null; list();
  }, done);

  function list() {
    const shown = data.challenges.filter((c) => (!status.value || c.status === status.value) && (!grade.value || c.grade === Number(grade.value)))
      .sort((a, b) => (a.grade || 0) - (b.grade || 0) || b.created_at.localeCompare(a.created_at));
    count.textContent = `${shown.length} of ${data.challenges.length} Questions`;
    rows.replaceChildren(...(editing === 'new' ? [form(null)] : []), ...shown.map((c) => editing === c.id ? form(c) : card(c)));
    if (!shown.length && editing !== 'new') rows.append(el('p', { class: 'muted' }, 'No questions here.'));
  }

  function card(c) {
    const a = answer(c);
    return el('article', { class: 'card stack ' + colorOf(data, c.grade) },
      el('p', { class: 'muted' }, el('span', { class: 'pill ' + c.status }, STATUS[c.status]), ' ',
        [TYPES[c.type], FRAMES[c.frame], c.grade !== null && ordinal(c.grade), c.unit, c.words.length && 'Words: ' + c.words.map((id) => word(id)?.word || id).join(', '), c.last_used && 'Last used ' + shortDate(c.last_used)].filter(Boolean).join(' · ')),
      el('p', { class: 'prompt grow' }, c.prompt),
      c.choices.length ? el('ul', { class: 'choices' }, c.choices.map((x) => el('li', {}, x))) : null,
      a ? el('p', { class: 'def mine' }, el('b', {}, 'Answer Slide'), a) : el('p', { class: 'error' }, 'This needs an answer before it can be approved.'),
      c.note && el('p', { class: 'muted' }, 'Note: ' + c.note),
      canEdit && el('div', { class: 'acts' },
        c.status !== 'vetted' && button('Approve', (e) => save(e.target, c, { status: 'vetted' }, 'Approved.'), 'primary', { disabled: !a }),
        button('Edit', () => { editing = c.id; list(); }),
        c.status !== 'rejected' && button('Reject', (e) => save(e.target, c, { status: 'rejected' }, 'Rejected.')),
        c.status !== 'draft' && button('Back to Review', (e) => save(e.target, c, { status: 'draft' }, 'Moved back to review.'))));
  }

  function form(c) {
    const x = c || { type: 'imagine', frame: 'life', grade: gradesIn(data)[0] ?? null, unit: '', words: [], prompt: '', model: '', include: '', choices: [], explanation: '' };
    const im = x.type === 'imagine', area = (value) => el('textarea', { value, rows: 2 });
    const prompt = area(x.prompt), model = area(x.model), include = area(x.include), explanation = area(x.explanation);
    prompt.required = true;
    const choices = el('input', { type: 'text', value: x.choices.join('; ') });
    const frame = select(Object.entries(FRAMES), x.frame || 'life');
    const gr = select([['', 'No Grade'], ...gradesIn(data).map((g) => [g, ordinal(g)])], x.grade ?? '');
    const unit = el('input', { type: 'text', value: x.unit });
    const used = el('input', { type: 'text', value: x.words.map((id) => word(id)?.word || id).join('; ') });
    return el('form', { class: 'card stack wide', onsubmit: (e) => {
      e.preventDefault();
      const patch = { prompt: prompt.value.trim(), unit: unit.value.trim(), grade: gr.value === '' ? null : Number(gr.value), words: used.value.split(';').map(slugOf).filter(Boolean) };
      if (im) Object.assign(patch, { frame: frame.value, model: model.value.trim(), include: include.value.trim() });
      else Object.assign(patch, { choices: choices.value.split(';').map((s) => s.trim()).filter(Boolean), explanation: explanation.value.trim() });
      // An approved question that loses its answer goes back to review.
      const next = { ...x, ...patch };
      if (!answer(next)) patch.status = 'draft';
      save(e.submitter, c || { id: crypto.randomUUID(), type: 'imagine', status: 'draft' , choices: [], answer: '', explanation: '', note: '', last_used: null }, patch, 'Question saved.');
    } }, el('h2', {}, c ? 'Edit Question' : 'New Question'), field('Question', prompt),
    el('div', { class: 'cols' }, im && field('Kind', frame), field('Grade', gr), field('Unit', unit), field('Words Used', used, 'Separate words with a semicolon')),
    im ? [field('One Strong Answer', model), field('Strong Answers Include', include)] : [field('Choices', choices, 'Separate choices with a semicolon'), field('Answer Slide Explanation', explanation)],
    el('div', { class: 'acts' }, el('button', { class: 'btn primary' }, 'Save'), button('Cancel', () => { editing = null; list(); })));
  }

  body.append(el('div', { class: 'toolbar' }, status, grade, count, canEdit && button('New Question', () => { editing = 'new'; list(); })), rows);
  list();
}
