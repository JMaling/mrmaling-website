// Made-up teachers and words, kept in memory. Reloading the page starts over.
// Nothing here is sent anywhere or saved.
import { monday, iso } from './vocab.js';

const week = (back) => { const d = monday(new Date()); d.setDate(d.getDate() - 7 * back); return iso(d); };
const W = (word, pos, mine, unit, back) => ({ word, pos, mine, unit, back });
const SEVEN = [
  W('colony', 'noun', 'a place settled and ruled by people from another country', 'Colonies', 8),
  W('charter', 'noun', 'a written document that gives a group the right to do something', 'Colonies', 8),
  W('settler', 'noun', 'a person who moves to a new place to live there', 'Colonies', 8),
  W('voyage', 'noun', 'a long trip, usually by ship', 'Colonies', 7),
  W('harvest', 'noun', 'the crops gathered at the end of a growing season', 'Colonies', 7),
  W('import', 'verb', 'to bring goods into a country to sell', 'Trade', 6),
  W('export', 'verb', 'to send goods to another country to sell', 'Trade', 6),
  W('merchant', 'noun', 'a person who buys and sells goods', 'Trade', 5),
  W('tax', 'noun', 'money that people must pay to a government', 'Road to Revolution', 4),
  W('boycott', 'verb', 'to refuse to buy something as a protest', 'Road to Revolution', 3),
  W('protest', 'verb', 'to show publicly that you disagree with something', 'Road to Revolution', 2),
  W('repeal', 'verb', 'to officially end a law', 'Road to Revolution', 1),
  W('loyal', 'adjective', 'faithful to a person, group or country', 'Road to Revolution', 1),
  W('militia', 'noun', 'ordinary people trained to fight in an emergency', 'Road to Revolution', 1),
  W('liberty', 'noun', 'the freedom to live and act as you choose', 'Road to Revolution', 0),
  W('petition', 'noun', 'a written request that many people sign', 'Road to Revolution', 0),
  W('independence', 'noun', 'freedom from being ruled by someone else', 'Road to Revolution', 0)
];
const SIX = [
  W('river valley', 'noun', 'low land that a river runs through', 'First Farmers', 3),
  W('irrigation', 'noun', 'a way of bringing water to crops', 'First Farmers', 2),
  W('surplus', 'noun', 'more of something than you need', 'First Farmers', 1),
  W('artisan', 'noun', 'a person who makes things skillfully by hand', 'First Farmers', 0)
];
const words = (list, grade) => list.map((w) => ({
  slug: w.word.replace(/ /g, '-'), word: w.word, pos: w.pos, mine: w.mine, mw: '', mw_sense: '',
  units: [w.unit], grades: [grade], taught: { [grade]: week(w.back) }, added_at: week(w.back) + 'T12:00:00Z'
}));
const challenge = (id, status, prompt, model, include, w) => ({
  id, type: 'imagine', frame: 'life', grade: 7, unit: 'Trade', words: w, prompt, choices: [], answer: '', explanation: '',
  model, include, note: '', status, last_used: null, created_at: week(1) + 'T12:00:00Z'
});

export function sampleStore() {
  const T = (id, display_name, status, is_admin = false) => ({ id, display_name, email: id + '@school.example', status, is_admin });
  const teachers = [T('you', 'You', 'approved', true), T('sample-a', 'Sample Teacher A', 'approved'), T('sample-b', 'Sample Teacher B', 'pending')];
  const data = {
    you: {
      courses: [{ grade: 6, name: 'Ancient Civilizations' }, { grade: 7, name: 'Early U.S. History' }],
      words: [...words(SEVEN, 7), ...words(SIX, 6)], sets: [],
      challenges: [
        challenge('c1', 'draft', 'Your class starts a snack shop. What would you import, and why?', 'I would import oranges because they do not grow near our school.', 'Strong answers name something that comes from far away and give a reason.', ['import']),
        challenge('c2', 'vetted', 'Describe a time when a group you know might boycott something.', 'Students might boycott a game if its rules became unfair.', 'Strong answers name what people stop buying or using and what they want to change.', ['boycott'])]
    },
    'sample-a': {
      courses: [{ grade: 5, name: 'New Hampshire History' }],
      words: words([W('mill', 'noun', 'a building where machines make cloth, flour or paper', 'Mill Towns', 1), W('canal', 'noun', 'a waterway that people dig for boats or water power', 'Mill Towns', 0)], 5), sets: [], challenges: []
    },
    'sample-b': { courses: [], words: [], sets: [], challenges: [] }
  };
  const mine = data.you, copy = (x) => structuredClone(x);
  const put = (list, row, same) => {
    const i = list.findIndex(same), full = { ...(i < 0 ? {} : list[i]), ...copy(row) };
    if (i < 0) list.push(full); else list[i] = full;
    return copy(full);
  };
  const drop = (key, keep) => { mine[key] = mine[key].filter(keep); };
  return {
    sample: true,
    me: async () => copy(teachers[0]),
    finishSignIn: async () => '', signIn: async () => {}, signOut: async () => {},
    teachers: async () => copy(teachers),
    setStatus: async (id, status) => { teachers.find((t) => t.id === id).status = status; },
    load: async (id) => copy(data[id]),
    saveWord: async (w) => put(mine.words, { added_at: new Date().toISOString(), ...w }, (x) => x.slug === w.slug),
    deleteWord: async (slug) => drop('words', (w) => w.slug !== slug),
    saveSet: async (s) => put(mine.sets, s, (x) => x.grade === s.grade && x.week_of === s.week_of),
    saveChallenge: async (c) => put(mine.challenges, { created_at: new Date().toISOString(), ...c }, (x) => x.id === c.id),
    saveCourse: async (c) => put(mine.courses, c, (x) => x.grade === c.grade),
    deleteCourse: async (grade) => drop('courses', (c) => c.grade !== grade)
  };
}
