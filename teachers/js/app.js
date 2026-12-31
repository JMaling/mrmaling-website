import { config } from './config.js';
import { el, button, select, field, toast, attempt, ask } from './ui.js';
import { wordBank } from './wordbank.js';
import { ordinal } from './vocab.js';

const $ = (id) => document.getElementById(id);
const memory = { get: (k) => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private window */ } } };

let store, me, people = [], viewing, data, tab, loadNo = 0;
const mine = () => viewing === me.id;

const TABS = {
  words: { label: 'Word Bank', show: (main) => wordBank(main, { store, data, canEdit: mine(), memory }) },
  scans: { label: 'Scan Desk', show: scanDesk },
  classes: { label: 'Classes', show: classes },
  teachers: { label: 'Teachers', admin: true, show: teachers }
};

function screen(title, text, ...more) {
  $('main').replaceChildren(el('section', { class: 'panel lone' }, el('h1', {}, title), el('p', {}, text), ...more));
}

function render() {
  const t = TABS[tab] && (!TABS[tab].admin || (me.is_admin && mine())) ? tab : 'words';
  tab = t;
  $('tabs').replaceChildren(...Object.entries(TABS).filter(([, x]) => !x.admin || (me.is_admin && mine())).map(([k, x]) => {
    const waiting = k === 'teachers' ? people.filter((p) => p.status === 'pending').length : 0;
    return el('button', { type: 'button', 'aria-current': k === t ? 'page' : null, onclick: () => { tab = k; memory.set('tab', k); render(); } },
      x.label, waiting ? el('span', { class: 'count' }, `${waiting} waiting`) : null);
  }));
  const who = people.find((p) => p.id === viewing);
  $('notice').replaceChildren(
    ...(store.sample ? [el('p', { class: 'bar sample' }, 'Sample data. The teachers and words are made up, and nothing you change is saved.')] : []),
    ...(mine() ? [] : [el('p', { class: 'bar' }, `You are viewing ${who.display_name}. View only. `, button('Back to mine', () => view(me.id), 'small'))]));
  $('main').replaceChildren();
  TABS[t].show($('main'));
}

function account() {
  const others = people.filter((p) => p.id !== me.id && p.status === 'approved' && (!me.school_id || p.school_id === me.school_id));
  const pick = select([[me.id, 'My Classes'], ...others.map((p) => [p.id, p.display_name])], viewing, (e) => view(e.target.value));
  pick.setAttribute('aria-label', 'Whose classes to view');
  $('account').replaceChildren(el('span', { 'aria-hidden': 'true' }, 'Viewing'), pick,
    ...(store.sample ? [] : [button('Sign out', signOut, 'small')]));
}

async function view(id) {
  const n = ++loadNo;
  try {
    const next = await store.load(id);
    if (n !== loadNo) return;               // a later choice already won
    viewing = id; data = next;
  } catch (e) { console.error(e); if (n === loadNo) toast('Could not open that teacher. Try again in a moment.', true); if (!data) throw e; }
  account(); render();
}

async function signOut() { try { await store.signOut(); } finally { location.reload(); } }

/* ---- tabs that live here ---- */
function scanDesk(main) {
  main.append(el('section', { class: 'panel' }, el('h1', {}, 'Scan Desk'),
    el('p', {}, 'The Scan Desk is not here yet. Keep using the current one.'),
    el('p', { class: 'muted' }, 'It will move after the school agrees to student work being stored here.')));
}

function classes(main) {
  const list = el('ul', { class: 'rows' });
  data.courses.sort((a, b) => a.grade - b.grade).forEach((c) => list.append(el('li', {},
    el('b', {}, ordinal(c.grade)), el('span', { class: 'grow' }, c.name),
    mine() && button('Remove', async (e) => {
      if (!await ask(`Remove ${c.name}? Its words and weekly sets stay saved.`, 'Remove')) return;
      if (await attempt(e.target, () => store.deleteCourse(c.grade), 'Class removed.')) { data.courses = data.courses.filter((x) => x !== c); render(); }
    }, 'small'))));
  main.append(el('section', { class: 'panel' }, el('h1', {}, 'Classes'),
    data.courses.length ? list : el('p', { class: 'muted' }, 'No classes yet.'),
    mine() && courseForm()));
}
function courseForm() {
  const grade = select(Array.from({ length: 13 }, (_, g) => [g, g ? ordinal(g) + ' grade' : 'Kindergarten']), 6);
  const name = el('input', { type: 'text', required: true, maxlength: 80 });
  return el('form', { class: 'inline', onsubmit: async (e) => {
    e.preventDefault();
    const row = { grade: Number(grade.value), name: name.value.trim() };
    if (!row.name) return;
    if (await attempt(e.submitter, () => store.saveCourse(row), 'Class saved.')) {
      data.courses = [...data.courses.filter((c) => c.grade !== row.grade), row]; render();
    }
  } }, field('Grade', grade), field('Class name', name), el('button', { class: 'btn primary' }, 'Save class'),
  el('p', { class: 'hint' }, 'One class per grade. Saving a grade again renames it.'));
}

function teachers(main) {
  const LABEL = { pending: 'Waiting for approval', approved: 'Approved', removed: 'No access' };
  const change = (p, status, done) => async (e) => {
    if (status === 'removed' && !await ask(`Remove access for ${p.display_name}? Their data stays saved.`, 'Remove access')) return;
    if (await attempt(e.target, () => store.setStatus(p.id, status), done)) { p.status = status; account(); render(); }
  };
  const order = ['pending', 'approved', 'removed'];
  main.append(el('section', { class: 'panel' }, el('h1', {}, 'Teachers'),
    el('p', { class: 'muted' }, 'Approved teachers can see everything their colleagues at the same school have here, including yours. They can change only their own.'),
    el('ul', { class: 'rows' }, people.slice().sort((a, b) => order.indexOf(a.status) - order.indexOf(b.status)).map((p) => el('li', {},
      el('span', { class: 'grow' }, el('b', {}, p.display_name), el('br'), el('span', { class: 'muted' }, p.email)),
      el('span', { class: 'pill ' + p.status }, LABEL[p.status]),
      p.id === me.id ? el('span', { class: 'muted' }, 'You') : [
        p.status !== 'approved' && button('Approve', change(p, 'approved', 'Approved.'), 'small primary'),
        p.status !== 'removed' && button(p.status === 'pending' ? 'Decline' : 'Remove access', change(p, 'removed', 'Access removed.'), 'small')])))));
}

/* ---- start ---- */
async function start() {
  if (config.mode === 'sample') store = (await import('./sample.js')).sampleStore();
  else store = await (await import('./store.js')).supabaseStore(config);

  const back = new URLSearchParams(location.search + '&' + location.hash.slice(1));
  const refused = back.get('error_description');
  if (refused) history.replaceState(null, '', location.pathname);
  me = await store.me();
  if (!me) {
    return screen('Sign in', 'Use your school Google account. New teachers are approved by hand.',
      refused && el('p', { class: 'error', role: 'alert' }, 'That account could not sign in. Only accounts from listed schools can.'),
      button('Sign in with Google', async (e) => { e.target.disabled = true; try { await store.signIn(); } catch { e.target.disabled = false; toast('Google sign-in did not open. Try again.', true); } }, 'primary'));
  }
  if (me.status !== 'approved') {
    return screen(me.status === 'pending' ? 'Waiting for approval' : 'No access',
      me.status === 'pending' ? `You are signed in as ${me.email}. Your account needs to be approved before you can use the site.` : `${me.email} does not have access.`,
      me.status === 'pending' && button('Check again', () => location.reload()), button('Sign out', signOut));
  }
  people = await store.teachers();
  tab = memory.get('tab');
  await view(me.id);
}
start().catch((e) => { console.error(e); screen('The page did not load', 'Check your connection, then reload.', button('Reload', () => location.reload())); });
