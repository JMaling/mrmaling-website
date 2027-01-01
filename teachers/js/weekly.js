import { el, button, select, field, attempt, download, toast, ask, flipCard } from './ui.js';
import { gradesIn, colorOf, className, wordBack } from './wordbank.js';
import * as v from './vocab.js';

export function weekly(body, ctx) {
  const { store, data, canEdit, memory } = ctx;
  const grades = gradesIn(data);
  if (!grades.length) { body.append(el('p', { class: 'muted' }, canEdit ? 'Add a class in the Classes tab first.' : 'No classes yet.')); return; }
  const courseName = (g) => className(data, g);
  const saved = Number(memory.get('wb-grade'));
  const grade = select(grades.map((g) => [g, courseName(g)]), grades.includes(saved) ? saved : grades[0], () => { memory.set('wb-grade', grade.value); fillUnits(); draw(); });
  const date = el('input', { type: 'date', value: v.planningWeek(new Date()), onchange: () => { if (date.value) { date.value = v.weekOf(date.value); draw(); } } });
  const unit = el('select', { onchange: () => draw() });
  const area = el('div', { class: 'stack' });
  let week = date.value;

  const fillUnits = () => {
    const units = [...new Set(data.words.filter((w) => w.grades.includes(Number(grade.value))).flatMap((w) => w.units))].sort();
    unit.replaceChildren(new Option('All Units', ''), ...units.map((u) => new Option(u, u)));
  };
  const opts = (exclude) => ({ words: data.words, sets: data.sets, grade: Number(grade.value), week, unit: unit.value, exclude });
  const current = () => data.sets.find((s) => s.grade === Number(grade.value) && s.week_of === week);

  // Saves run one at a time, in order, so an older edit can't overwrite a newer one.
  let queue = Promise.resolve();
  const save = (set, done) => {
    data.sets = [...data.sets.filter((s) => s.grade !== set.grade || s.week_of !== set.week_of), set];
    const copy = structuredClone({ grade: set.grade, week_of: set.week_of, unit: set.unit, words: set.words, questions: set.questions });
    queue = queue.then(() => attempt(null, () => store.saveSet(copy), done));
    return queue;
  };

  function draw() {
    if (date.value) week = date.value;
    const g = Number(grade.value), set = current();
    const { pool, fresh } = v.candidates(opts());
    const history = data.sets.filter((s) => s.grade === g).sort((a, b) => b.week_of.localeCompare(a.week_of));
    area.replaceChildren(
      el('div', { class: 'part stack' },
        el('p', {}, `By this week, ${fresh.length} words have not been in a set, and ${pool.length - fresh.length} others can come back as review. A set has 10 words, and 7 or 8 of them are new.`),
        canEdit && el('div', { class: 'acts' }, button(set ? 'Pull a New Set' : 'Pull 10 Words', async (e) => {
          if (set && !await ask('Replace this week’s set and its questions?', 'Replace')) return;
          const words = v.buildSet(opts());
          e.target.disabled = true;
          save({ grade: g, week_of: week, unit: unit.value, words, questions: v.questionsFor(words) }, 'Weekly set saved.');
          draw();
        }, 'primary', { disabled: !pool.length })),
        history.length ? el('div', { class: 'acts' }, el('span', { class: 'muted' }, 'Saved Sets:'), history.map((s) =>
          button(v.shortDate(s.week_of), () => { date.value = s.week_of; draw(); }, 'small', { 'aria-current': s === set ? 'true' : null }))) : null),
      ...(set ? [wordList(set), questions(set)] : [el('p', { class: 'muted' }, 'No set for this week yet.')]));
  }

  const title = (set) => `${courseName(set.grade)}, week of ${v.longDate(set.week_of)}`;
  const fileName = (set) => `${v.ordinal(set.grade)} Grade Vocab - Week of ${set.week_of}`;

  function wordList(set) {
    const change = (words) => { save({ ...set, words, questions: v.questionsFor(words, set.questions) }); draw(); };
    const text = () => title(set) + '\n\n' + set.words.map((w, i) => `${i + 1}. ${w.word}${w.pos ? ` (${w.pos})` : ''}: ${w.def}`).join('\n');
    return el('section', { class: 'part stack' }, el('h2', { class: 'hl ' + colorOf(data, set.grade) }, title(set)),
      el('div', { class: 'grid' }, set.words.map((w, i) => flipCard(w.word, colorOf(data, set.grade), [
        el('div', {}, el('h3', {}, `${i + 1}. ${w.word}`), el('p', { class: 'muted' }, w.pos && w.pos + ' ', el('span', { class: 'pill ' + w.kind }, w.kind === 'review' ? 'Review' : 'New'))),
        el('p', { class: 'grow' }, w.def),
        canEdit && el('div', { class: 'acts' },
          button('Swap', () => {
            const next = v.pickOne(opts(new Set(set.words.map((x) => x.id))), w.kind);
            if (!next) return toast('There are no other words to swap in.');
            change(set.words.map((x, k) => k === i ? next : x));
          }, 'small', { 'aria-label': 'Swap ' + w.word }),
          button('Remove', () => change(set.words.filter((x) => x !== w)), 'small', { 'aria-label': 'Remove ' + w.word }))],
      wordBack(data, set.grade, data.words.find((x) => x.slug === w.id)?.units || [], w.taught)))),
      el('div', { class: 'acts' },
        button('Copy List', async () => { try { await navigator.clipboard.writeText(text()); toast('Copied.'); } catch { toast('Copying is blocked here. Download the list instead.', true); } }),
        button('Download List (.csv)', () => download(fileName(set) + '.csv', v.csv([['#', 'Word', 'Part of Speech', 'Definition', 'Definition Source', 'New or Review', 'Week Taught'],
          ...set.words.map((w, i) => [i + 1, w.word, w.pos, w.def, w.defSource, w.kind === 'review' ? 'Review' : 'New', w.taught])]), 'text/csv')),
        button('Print List', () => {
          document.getElementById('print').replaceChildren(el('h1', {}, 'Vocabulary'), el('p', {}, title(set)),
            el('ol', {}, set.words.map((w) => el('li', {}, el('b', {}, w.word), `${w.pos ? ` (${w.pos})` : ''}: ${w.def}`))));
          window.print();
        })));
  }

  function questions(set) {
    const changed = () => save(set);
    const counter = (input, max) => {
      const c = el('span', { class: 'hint' });
      const upd = () => { c.textContent = `${input.value.length}/${max}`; c.classList.toggle('error', input.value.length > max); };
      input.addEventListener('input', upd); upd();
      return c;
    };
    const card = (q, i) => {
      const w = set.words[i];
      const text = el('textarea', { value: q.question, rows: 2, readonly: !canEdit, 'aria-label': `Question ${i + 1}`, onchange: () => { q.question = text.value; changed(); } });
      const time = select(v.TIMES.map((t) => [t, t + ' sec']), q.time, () => { q.time = Number(time.value); changed(); });
      time.disabled = !canEdit; time.setAttribute('aria-label', `Time limit for question ${i + 1}`);
      const answers = q.answers.map((a, k) => {
        const input = el('input', { type: 'text', value: a, readonly: !canEdit, 'aria-label': `Answer ${k + 1}`, onchange: () => { q.answers[k] = input.value; changed(); } });
        const right = el('input', { type: 'radio', name: `right-${w.id}`, checked: q.correct === k + 1, disabled: !canEdit, 'aria-label': `Answer ${k + 1} is correct`,
          onchange: () => { q.correct = k + 1; changed(); } });
        return el('div', { class: 'answer' }, right, input, counter(input, 75));
      });
      return el('li', { class: 'card stack' }, el('div', { class: 'qhead' }, el('h3', {}, `${i + 1}. ${w.word}`), time), text, counter(text, 120), el('div', { class: 'answers' }, answers));
    };
    return el('section', { class: 'part stack' }, el('h2', { class: 'hl c-purple' }, 'Kahoot Questions'),
      el('p', { class: 'muted' }, 'The marked answer is correct. ' + (canEdit ? 'Changes save when you leave a field. ' : '') + 'In Kahoot, choose Add question, then Import spreadsheet.'),
      el('div', { class: 'acts' }, button('Download Kahoot File (.xlsx)', async (e) => {
        const { blank, long } = v.questionProblems(set.questions);
        if (blank) return toast(`${blank === 1 ? '1 question is' : blank + ' questions are'} incomplete. Each one needs its text, two answers and a correct answer.`, true);
        if (long && !await ask(`${long === 1 ? '1 question is' : long + ' questions are'} longer than Kahoot allows, so Kahoot may cut the text off. Download anyway?`, 'Download')) return;
        e.target.disabled = true;
        try {
          await loadXlsx();
          const X = window.XLSX, sheet = X.utils.aoa_to_sheet(v.kahootRows(set.questions)), wb = X.utils.book_new();
          sheet['!cols'] = [4, 60, 28, 28, 28, 28, 14, 14].map((wch) => ({ wch }));
          X.utils.book_append_sheet(wb, sheet, 'Sheet1');
          download(`Kahoot - ${fileName(set)}.xlsx`, X.write(wb, { bookType: 'xlsx', type: 'array' }), 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
        } catch (err) { console.error(err); toast('The file could not be made. Reload and try again.', true); }
        e.target.disabled = false;
      })),
      el('ol', { class: 'grid big' }, set.questions.map(card)));
  }

  body.append(el('div', { class: 'cols part' }, field('Class', grade), field('Week Of', date), field('Unit', unit)), area);
  fillUnits(); draw();
}

let xlsx;
function loadXlsx() {
  xlsx ||= new Promise((ok, no) => {
    const s = el('script', { src: 'vendor/xlsx-0.18.5.mini.min.js', onload: ok, onerror: () => { xlsx = null; no(new Error('xlsx did not load')); } });
    document.head.append(s);
  });
  return xlsx;
}
