// Word Bank rules with no page or database code, so they can be tested.
// Ported from the Social Studies Word Bank artifact.

export const SET_SIZE = 10;
export const NEW_MIN = 7, NEW_MAX = 8, NEW_TARGET = 7;
export const TIMES = [5, 10, 20, 30, 60, 90, 120, 240], MAX_TIME = 240;

export const slugOf = (w) => w.trim().toLowerCase().replace(/['’]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
export const defOf = (d) => (d.mine || '').trim() || (d.mw || '').trim();
export const ordinal = (n) => { n = Number(n); return n === 0 ? 'K' : n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'); };

/* ---- weeks ---- */
export const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const fromIso = (s) => { const [y, m, d] = String(s).slice(0, 10).split('-').map(Number); return new Date(y, m - 1, d); };
/** The Monday of a date's school week. Saturday and Sunday count toward the next week. */
export const monday = (dt) => {
  const d = new Date(dt.getFullYear(), dt.getMonth(), dt.getDate()), day = d.getDay();
  d.setDate(d.getDate() + (day === 0 ? 1 : day === 6 ? 2 : 1 - day));
  return d;
};
export const weekOf = (s) => iso(monday(fromIso(s)));
/** This week Monday to Wednesday, and next week from Thursday on, for planning ahead. */
export const planningWeek = (now) => {
  const d = new Date(now.getFullYear(), now.getMonth(), now.getDate()), day = d.getDay();
  if (day === 4 || day === 5) d.setDate(d.getDate() + 8 - day);
  return iso(monday(d));
};
/** The first and last Monday of a week filter: 'this', 'next', 'last2', 'last4' or one Monday's date. */
export const weekSpan = (choice, now) => {
  const at = (weeks) => { const d = monday(now); d.setDate(d.getDate() + 7 * weeks); return iso(d); };
  return { this: [at(0), at(0)], next: [at(1), at(1)], last2: [at(-1), at(0)], last4: [at(-3), at(0)] }[choice] || [choice, choice];
};
export const longDate = (s) => fromIso(s).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' });
export const shortDate = (s) => fromIso(s).toLocaleDateString('en-US', { month: 'short', day: 'numeric' });

/* ---- picking a weekly set ---- */
export const shuffle = (a, rnd = Math.random) => {
  a = a.slice();
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};
/** The Monday a word was taught to a grade, or the day it was added. */
export const taughtFor = (d, g) => (d.taught || {})[String(g)] || String(d.added_at || '').slice(0, 10);

const lastUsed = (sets, g, exceptWeek) => {
  const m = {};
  for (const s of sets) {
    if (s.grade !== Number(g) || s.week_of === exceptWeek) continue;
    for (const w of s.words) if (!m[w.id] || s.week_of > m[w.id]) m[w.id] = s.week_of;
  }
  return m;
};

/** Words taught by this week, and the ones among them that no other set has used. */
export function candidates({ words, sets, grade, week, unit = '', exclude = new Set(), rnd = Math.random }) {
  const g = Number(grade), last = lastUsed(sets, g, week);
  const pool = words.filter((d) => {
    if (!d.grades.includes(g) || !defOf(d) || exclude.has(d.slug)) return false;
    const t = taughtFor(d, g);
    return !t || t <= week;
  });
  const fresh = shuffle(pool.filter((d) => !last[d.slug] && (!unit || d.units.includes(unit))), rnd)
    .sort((a, b) => taughtFor(b, g).localeCompare(taughtFor(a, g)));
  return { last, pool, fresh };
}

/** Review words spread from the oldest week to the newest, taking the one reviewed longest ago in each. */
function spreadPick(list, n, g, last, rnd) {
  const weeks = {};
  for (const d of shuffle(list, rnd)) (weeks[taughtFor(d, g) || '0000'] ||= []).push(d);
  const keys = Object.keys(weeks).sort();
  for (const k of keys) weeks[k].sort((a, b) => (last[a.slug] || '').localeCompare(last[b.slug] || ''));
  let order = n >= keys.length ? keys
    : Array.from({ length: n }, (_, k) => keys[Math.round(k * (keys.length - 1) / Math.max(n - 1, 1))]);
  const out = [];
  while (out.length < n) {
    let added = false;
    for (const k of order) {
      if (out.length >= n) break;
      const d = weeks[k].shift();
      if (d) { out.push(d); added = true; }
    }
    if (!added) { if (keys.every((k) => !weeks[k].length)) break; order = keys; }
  }
  return out;
}

export const setWord = (d, kind, g) => ({
  id: d.slug, word: d.word, pos: d.pos || '', def: defOf(d),
  defSource: (d.mine || '').trim() ? 'Teacher' : 'Merriam-Webster Intermediate', kind, taught: taughtFor(d, g)
});

/** 7 or 8 new words, filled to 10 with review words from across the year. */
export function buildSet(o) {
  const rnd = o.rnd || Math.random, g = Number(o.grade);
  const { last, pool, fresh } = candidates(o);
  const newest = fresh.slice(0, NEW_MAX), ids = new Set(newest.map((d) => d.slug));
  const older = pool.filter((d) => !ids.has(d.slug));
  let nReview = Math.min(older.length, SET_SIZE - Math.min(NEW_TARGET, newest.length));
  const nNew = Math.min(newest.length, SET_SIZE - nReview);
  if (nNew < NEW_MIN) nReview = Math.min(older.length, SET_SIZE - nNew);
  return [...newest.slice(0, nNew).map((d) => setWord(d, 'new', g)),
    ...spreadPick(older, nReview, g, last, rnd).map((d) => setWord(d, 'review', g))];
}

export function pickOne(o, kind) {
  const rnd = o.rnd || Math.random, g = Number(o.grade);
  const { last, pool, fresh } = candidates(o);
  if (kind === 'new' && fresh.length) return setWord(fresh[0], 'new', g);
  const newest = new Set(fresh.slice(0, NEW_MAX).map((d) => d.slug));
  const [d] = spreadPick(pool.filter((x) => !newest.has(x.slug)), 1, g, last, rnd);
  if (d) return setWord(d, 'review', g);
  return fresh[0] ? setWord(fresh[0], 'new', g) : null;
}

/* ---- Kahoot questions ---- */
function shorten(s, max) {
  if (s.length <= max) return s;
  const first = s.split('; ')[0];
  if (first.length <= max && first.length > 12) return first;
  const cut = s.slice(0, max - 1);
  return cut.slice(0, cut.lastIndexOf(' ')).replace(/[,;]$/, '') + '…';
}
/** The meaning is the question; the choices are words from the set. */
export function draftQuestion(w, words, rnd = Math.random) {
  const others = shuffle(words.filter((x) => x.id !== w.id), rnd);
  const same = others.filter((x) => x.pos && x.pos === w.pos);
  const answers = [...same, ...others.filter((x) => !same.includes(x))].slice(0, 3).map((x) => x.word);
  const slot = Math.floor(rnd() * (answers.length + 1));
  answers.splice(slot, 0, w.word);
  while (answers.length < 4) answers.push('');
  const frame = (d) => `Which word means "${d}"?`;
  return { wordId: w.id, question: frame(shorten(w.def.replace(/\s+:\s+/g, '; ').trim(), 120 - frame('').length)), answers, correct: slot + 1, time: MAX_TIME };
}
/** One question per word, in word order; keeps the questions that already exist. */
export const questionsFor = (words, questions = [], rnd = Math.random) =>
  words.map((w) => questions.find((q) => q.wordId === w.id) || draftQuestion(w, words, rnd));

export const questionProblems = (qs) => ({
  blank: qs.filter((q) => !q.question.trim() || q.answers.filter((a) => a.trim()).length < 2 || !(q.answers[q.correct - 1] || '').trim()).length,
  long: qs.filter((q) => q.question.length > 120 || q.answers.some((a) => a.length > 75)).length
});

/** Kahoot's spreadsheet layout: headings on row 8, questions from row 9. */
export const kahootRows = (qs) => [
  [], ['', 'Quiz template'],
  ['', 'Add questions, at least two answer alternatives, time limit and choose correct answers (at least one). Have fun creating your awesome quiz!'],
  ['', 'Remember: questions have a limit of 120 characters and answers can have 75 characters max. Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are correct, separate them with a comma.'],
  [], [], [],
  ['', 'Question - max 120 characters', 'Answer 1 - max 75 characters', 'Answer 2 - max 75 characters', 'Answer 3 - max 75 characters', 'Answer 4 - max 75 characters', 'Time limit (sec) – 5, 10, 20, 30, 60, 90, 120, or 240 secs', 'Correct answer(s) - choose at least one'],
  ...qs.map((q, i) => [i + 1, q.question, ...[0, 1, 2, 3].map((k) => q.answers[k] || ''), q.time || MAX_TIME, q.correct])
];

/** Quotes every cell, and defuses text a spreadsheet would run as a formula. */
export const csv = (rows) => '\ufeff' + rows.map((r) => r.map((v) =>
  `"${(typeof v === 'string' && /^[=+\-@\t\r]/.test(v) ? "'" + v : String(v)).replace(/"/g, '""')}"`).join(',')).join('\r\n');
