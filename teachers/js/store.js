// Reads and writes for the signed-in teacher, through Supabase.
// The database decides who may see and change each row (supabase/migrations);
// hiding buttons in the page is only a courtesy.
// sample.js has the same functions, with made-up data in memory.

import { openGoogle, takeGoogleReply } from './google.js';

function loadScript(src) {
  return new Promise((ok, no) => {
    const s = document.createElement('script');
    s.src = src; s.onload = ok; s.onerror = () => no(new Error('Could not load ' + src));
    document.head.append(s);
  });
}

const unwrap = ({ data, error }) => { if (error) throw error; return data; };

export async function supabaseStore({ url, key, googleClientId }) {
  await loadScript('vendor/supabase-2.121.0.js');
  const sb = window.supabase.createClient(url, key, { auth: { detectSessionInUrl: false } });
  let myId = null;

  // Supabase returns at most 1,000 rows at a time.
  async function all(table, teacher, order) {
    const out = [];
    for (let from = 0; ; from += 1000) {
      let q = sb.from(table).select('*').eq('teacher_id', teacher);
      for (const col of order) q = q.order(col);
      const rows = unwrap(await q.range(from, from + 999));
      out.push(...rows);
      if (rows.length < 1000) return out;
    }
  }
  const save = async (table, row, onConflict) =>
    unwrap(await sb.from(table).upsert({ ...row, teacher_id: myId }, { onConflict }).select().single());
  const remove = async (table, match) => { unwrap(await sb.from(table).delete().match({ ...match, teacher_id: myId })); };

  return {
    sample: false,
    /** Finishes a sign-in when Google has just sent the teacher back.
        Returns '' or why it failed: 'cancelled', 'refused' or 'failed'. */
    async finishSignIn() {
      const reply = takeGoogleReply();
      if (!reply) return '';
      if (reply.error) return reply.error === 'access_denied' ? 'cancelled' : 'failed';
      const { error } = await sb.auth.signInWithIdToken({ provider: 'google', token: reply.token, nonce: reply.nonce });
      if (!error) return '';
      console.error(error);
      return error.status === 403 ? 'refused' : 'failed';
    },
    /** The signed-in teacher's row, or null when signed out. */
    async me() {
      const { session } = unwrap(await sb.auth.getSession());
      if (!session) return null;
      myId = session.user.id;
      return unwrap(await sb.from('teachers').select('*').eq('id', myId).maybeSingle());
    },
    async signIn() {
      await openGoogle(googleClientId);
    },
    async signOut() { unwrap(await sb.auth.signOut({ scope: 'local' })); },
    async teachers() { return unwrap(await sb.from('teachers').select('*').order('display_name')); },
    async setStatus(teacher, status) { unwrap(await sb.rpc('set_teacher_status', { teacher, new_status: status })); },
    async load(teacher) {
      const [courses, words, sets, challenges] = await Promise.all([
        all('courses', teacher, ['grade']), all('words', teacher, ['slug']),
        all('weekly_sets', teacher, ['grade', 'week_of']), all('challenges', teacher, ['id'])]);
      return { courses, words, sets, challenges };
    },
    saveWord: (w) => save('words', w, 'teacher_id,slug'),
    deleteWord: (slug) => remove('words', { slug }),
    saveSet: (s) => save('weekly_sets', s, 'teacher_id,grade,week_of'),
    saveChallenge: (c) => save('challenges', c, 'teacher_id,id'),
    saveCourse: (c) => save('courses', c, 'teacher_id,grade'),
    deleteCourse: (grade) => remove('courses', { grade })
  };
}
