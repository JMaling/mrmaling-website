// Google sign-in that comes straight back to this site, so Google's screen
// names mrmaling.com instead of the Supabase project's address.
// Google returns a signed ID token in the address (after the #), and Supabase
// checks it: signature, client ID, and the nonce made here for each attempt.

const KEY = 'google-sign-in';
const random = () => Array.from(crypto.getRandomValues(new Uint8Array(32)), (b) => b.toString(16).padStart(2, '0')).join('');
const sha256 = async (text) => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text))), (b) => b.toString(16).padStart(2, '0')).join('');

/** Must match an "Authorized redirect URI" of the Google client exactly. */
const returnTo = () => location.origin + '/';

export async function openGoogle(clientId) {
  const attempt = { state: random(), nonce: random() };
  sessionStorage.setItem(KEY, JSON.stringify(attempt));
  location.assign('https://accounts.google.com/o/oauth2/v2/auth?' + new URLSearchParams({
    client_id: clientId, redirect_uri: returnTo(), response_type: 'id_token', scope: 'openid email profile',
    state: attempt.state, nonce: await sha256(attempt.nonce), prompt: 'select_account'
  }));
}

/** What Google sent back: null, { error }, or { token, nonce }. Clears it from the address. */
export function takeGoogleReply() {
  const reply = new URLSearchParams(location.hash.slice(1));
  if (!reply.has('id_token') && !(reply.has('error') && reply.has('state'))) return null;
  history.replaceState(null, '', location.pathname);
  const attempt = JSON.parse(sessionStorage.getItem(KEY) || 'null');
  sessionStorage.removeItem(KEY);
  // A reply this tab did not ask for could sign someone in to another account.
  if (!attempt || reply.get('state') !== attempt.state) return { error: 'state' };
  if (reply.has('error')) return { error: reply.get('error') };
  return { token: reply.get('id_token'), nonce: attempt.nonce };
}
