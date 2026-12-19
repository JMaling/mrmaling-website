/* Keeps a single word from sitting alone on the last line of body text.
   For each text block of four or more words, the space before the last word becomes a non-breaking space,
   so the last two words always wrap together. Runs again when the game adds new text. */
(function () {
  var SEL = 'p,li,dd,figcaption,small,blockquote,.lead,.note,.prompt,.clue,.fc,.resource-list-desc';
  var NB = '\u00a0', done = new WeakSet(), queued = false, pending = [];
  function lastText(el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, last = null;
    while ((n = w.nextNode())) if (/\S/.test(n.data)) last = n;
    return last;
  }
  function fix(el) {
    if (done.has(el) || el.closest('pre,code,script,style')) return;
    if (el.querySelector('p,ul,ol,li,div,table,h1,h2,h3,h4')) return;   // only blocks that hold text directly
    var words = (el.textContent.match(/\S+/g) || []);
    if (words.length < 4) return;
    var n = lastText(el); if (!n) return;
    var m = /^([\s\S]*\S)\s+(\S+)(\s*)$/.exec(n.data);
    if (!m) return;                                           // the last word shares its text node with nothing before it
    if (m[2].length + words[words.length - 2].length > 24) return;   // never glue long words (web addresses)
    n.data = m[1] + NB + m[2] + m[3];
    done.add(el);
  }
  function run(root) {
    if (root.nodeType !== 1) return;
    if (root.matches(SEL)) fix(root);
    var all = root.querySelectorAll(SEL);
    for (var i = 0; i < all.length; i++) fix(all[i]);
  }
  function flush() { queued = false; var p = pending; pending = []; p.forEach(run); }
  function start() {
    run(document.body);
    new MutationObserver(function (list) {
      list.forEach(function (r) {
        r.addedNodes.forEach(function (n) { if (n.nodeType === 1) pending.push(n); else if (n.parentElement) pending.push(n.parentElement); });
        if (r.type === 'characterData' && r.target.parentElement) pending.push(r.target.parentElement);
      });
      if (!queued) { queued = true; requestAnimationFrame(flush); }
    }).observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
