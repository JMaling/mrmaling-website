const { test } = require('node:test');
const assert = require('node:assert/strict');
const load = () => import('../js/vocab.js');

const word = (i, taught, extra) => ({ slug: 'w' + i, word: 'w' + i, pos: i % 2 ? 'noun' : 'verb', mine: '', mw: 'meaning of number ' + i, units: ['U' + (i % 2)], grades: [7], taught: { 7: taught }, added_at: '2026-09-01', ...extra });
const WEEKS = ['2026-09-07', '2026-09-14', '2026-09-21', '2026-09-28'];
const words = Array.from({ length: 40 }, (_, i) => word(i, WEEKS[Math.floor(i / 10)]));

test('weeks belong to a Monday, and weekends roll forward', async () => {
  const v = await load();
  assert.equal(v.weekOf('2026-11-18'), '2026-11-16');
  assert.equal(v.weekOf('2026-11-21'), '2026-11-23');
  assert.equal(v.weekOf('2026-11-22'), '2026-11-23');
  assert.equal(v.planningWeek(new Date(2026, 10, 18)), '2026-11-16');
  assert.equal(v.planningWeek(new Date(2026, 10, 19)), '2026-11-23');
});

test('a set has 10 different words: 7 new and 3 review', async () => {
  const v = await load();
  const sets = [{ grade: 7, week_of: WEEKS[2], words: words.slice(0, 30).map((w) => ({ id: w.slug })) }];
  const set = v.buildSet({ words, sets, grade: 7, week: WEEKS[3] });
  assert.equal(new Set(set.map((w) => w.id)).size, 10);
  assert.equal(set.filter((w) => w.kind === 'new').length, 7);
  assert.ok(set.filter((w) => w.kind === 'new').every((w) => w.taught === WEEKS[3]));
  assert.deepEqual([...new Set(set.filter((w) => w.kind === 'review').map((w) => w.taught))].length, 3);
});

test('words planned for later, other grades or without a meaning are left out', async () => {
  const v = await load();
  const list = [word(1, '2026-10-05'), word(2, WEEKS[0], { grades: [6] }), word(3, WEEKS[0], { mw: '' }), word(4, WEEKS[0])];
  assert.deepEqual(v.buildSet({ words: list, sets: [], grade: 7, week: WEEKS[3] }).map((w) => w.id), ['w4']);
});

test('swapping never repeats a word already in the set', async () => {
  const v = await load();
  const exclude = new Set(words.slice(0, 39).map((w) => w.slug));
  assert.equal(v.pickOne({ words, sets: [], grade: 7, week: WEEKS[3], exclude }, 'review').id, 'w39');
  exclude.add('w39');
  assert.equal(v.pickOne({ words, sets: [], grade: 7, week: WEEKS[3], exclude }, 'new'), null);
});

test('questions fit Kahoot and mark the right answer', async () => {
  const v = await load();
  const set = v.buildSet({ words: words.map((w) => ({ ...w, mw: 'a very long meaning '.repeat(12) })), sets: [], grade: 7, week: WEEKS[3] });
  const qs = v.questionsFor(set);
  assert.deepEqual(v.questionProblems(qs), { blank: 0, long: 0 });
  qs.forEach((q, i) => { assert.equal(q.answers[q.correct - 1], set[i].word); assert.equal(new Set(q.answers).size, 4); });
  const rows = v.kahootRows(qs);
  assert.equal(rows.length, 18);
  assert.equal(rows[8][0], 1);
  assert.equal(v.questionsFor(set.slice(1), qs)[0], qs[1]);
});

test('spreadsheet cells cannot run as formulas', async () => {
  const v = await load();
  assert.equal(v.csv([['=1+1', 'a "b"']]), '\ufeff"\'=1+1","a ""b"""');
});
