import { config } from './config.js';
import { el, button, select, field, toast, attempt, ask, page } from './ui.js';
import { wordBank, colorOf } from './wordbank.js';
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
  $('main').replaceChildren(el('div', { class: 'lone' }, ...page(title, el('p', {}, text), ...more)));
}

function render() {
  const t = TABS[tab] && (!TABS[tab].admin || (me.is_admin && mine())) ? tab : 'words';
  tab = t;
  $('tabs').replaceChildren(...Object.entries(TABS).filter(([, x]) => !x.admin || (me.is_admin && mine())).map(([k, x]) => {
    const waiting = k === 'teachers' ? people.filter((p) => p.status === 'pending').length : 0;
    return el('button', { type: 'button', 'aria-current': k === t ? 'page' : null, onclick: () => { tab = k; memory.set('tab', k); render(); } },
      el('span', { 'data-t': x.label }, x.label), waiting ? el('span', { class: 'count', title: `${waiting} waiting for approval` }, String(waiting), el('span', { class: 'sr' }, ' waiting for approval')) : null);
  }));
  const who = people.find((p) => p.id === viewing);
  $('notice').replaceChildren(
    ...(store.sample ? [el('p', { class: 'bar sample' }, 'These teachers and words are made up, and nothing you change is saved.')] : []),
    ...(mine() ? [] : [el('p', { class: 'bar' }, `You are viewing ${who.display_name}. You can look at everything but not change it. `, button('Back to Mine', () => view(me.id), 'small'))]));
  $('main').replaceChildren();
  TABS[t].show($('main'));
}

function account() {
  const others = people.filter((p) => p.id !== me.id && p.status === 'approved' && (!me.school_id || p.school_id === me.school_id));
  const pick = select([[me.id, 'My Classes'], ...others.map((p) => [p.id, p.display_name])], viewing, (e) => view(e.target.value));
  pick.setAttribute('aria-label', 'Whose classes to view');
  $('account').replaceChildren(el('span', { class: 'viewing', 'aria-hidden': 'true' }, 'Viewing'), pick,
    ...(store.sample ? [] : [button('Sign Out', signOut, 'small')]));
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
  main.append(...page('Scan Desk',
    el('p', {}, 'Keep using the current Scan Desk for now.'),
    el('p', { class: 'muted' }, 'It will move here once the school agrees to storing student work on this site.')));
}

function classes(main) {
  const list = el('ul', { class: 'grid rows' });
  data.courses.sort((a, b) => a.grade - b.grade).forEach((c) => list.append(el('li', { class: 'card ' + colorOf(data, c.grade) },
    el('b', {}, ordinal(c.grade)), el('span', { class: 'grow' }, c.name),
    mine() && button('Remove', async (e) => {
      if (!await ask(`Remove ${c.name}? Its words and weekly sets stay saved.`, 'Remove')) return;
      if (await attempt(e.target, () => store.deleteCourse(c.grade), 'Class removed.')) { data.courses = data.courses.filter((x) => x !== c); render(); }
    }, 'small'))));
  main.append(...page('Classes',
    data.courses.length ? list : el('p', { class: 'muted' }, 'No classes yet.'),
    mine() && courseForm()));
}
function courseForm() {
  const grade = select(Array.from({ length: 13 }, (_, g) => [g, g ? ordinal(g) + ' Grade' : 'Kindergarten']), 6);
  const name = el('input', { type: 'text', required: true, maxlength: 80 });
  return el('form', { class: 'inline', onsubmit: async (e) => {
    e.preventDefault();
    const row = { grade: Number(grade.value), name: name.value.trim() };
    if (!row.name) return;
    if (await attempt(e.submitter, () => store.saveCourse(row), 'Class saved.')) {
      data.courses = [...data.courses.filter((c) => c.grade !== row.grade), row]; render();
    }
  } }, field('Grade', grade), field('Class Name', name, 'Saving a grade again renames it'), el('button', { class: 'btn primary' }, 'Save Class'));
}

function teachers(main) {
  const LABEL = { pending: 'Waiting for Approval', approved: 'Approved', removed: 'No Access' };
  const change = (p, status, done) => async (e) => {
    if (status === 'removed' && !await ask(`Remove access for ${p.display_name}? Their data stays saved.`, 'Remove Access')) return;
    if (await attempt(e.target, () => store.setStatus(p.id, status), done)) { p.status = status; account(); render(); }
  };
  const order = ['pending', 'approved', 'removed'];
  main.append(...page('Teachers',
    el('p', { class: 'muted' }, 'Approved teachers can see everything their colleagues at the same school have here, including yours. Only you can change yours.'),
    el('ul', { class: 'grid rows one' }, people.slice().sort((a, b) => order.indexOf(a.status) - order.indexOf(b.status)).map((p) => el('li', { class: 'card' },
      el('span', { class: 'grow' }, el('b', {}, p.display_name), el('br'), el('span', { class: 'muted' }, p.email)),
      el('span', { class: 'pill ' + p.status }, LABEL[p.status]),
      p.id === me.id ? el('span', { class: 'muted' }, 'You') : [
        p.status !== 'approved' && button('Approve', change(p, 'approved', 'Approved.'), 'small primary'),
        p.status !== 'removed' && button(p.status === 'pending' ? 'Decline' : 'Remove Access', change(p, 'removed', 'Access removed.'), 'small')])))));
}

/* ---- start ---- */
async function start() {
  if (config.mode === 'sample') store = (await import('./sample.js')).sampleStore();
  else store = await (await import('./store.js')).supabaseStore(config);

  const problem = {
    refused: 'That account could not sign in. Use an account from a school on our list.',
    failed: 'Sign-in did not finish. Try again.'
  }[await store.finishSignIn()];
  me = await store.me();
  if (!me) {
    return screen('Sign In', 'Use your school Google account. An admin approves each new teacher.',
      problem && el('p', { class: 'error', role: 'alert' }, problem),
      button('Sign In with Google', async (e) => { e.target.disabled = true; try { await store.signIn(); } catch { e.target.disabled = false; toast('Google sign-in did not open. Try again.', true); } }, 'primary'));
  }
  if (me.status !== 'approved') {
    return screen(me.status === 'pending' ? 'Waiting for Approval' : 'No Access',
      me.status === 'pending' ? `You are signed in as ${me.email}. An admin needs to approve your account before you can use the site.` : `${me.email} does not have access.`,
      me.status === 'pending' && button('Check Again', () => location.reload()), button('Sign Out', signOut));
  }
  people = await store.teachers();
  tab = memory.get('tab');
  await view(me.id);
}
start().catch((e) => { console.error(e); screen('The Page Did Not Load', 'Check your connection, then reload.', button('Reload', () => location.reload())); });
