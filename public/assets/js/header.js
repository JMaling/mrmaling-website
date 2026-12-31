/* On small screens the search field is folded into a magnifying glass at the
   end of the tabs. A tap opens it over the tabs; Escape or a tap elsewhere
   closes it. On wide screens the field is always open and this does nothing. */
(function () {
  var form = document.querySelector('.find'); if (!form) return;
  var button = form.querySelector('button'), input = form.querySelector('input');
  var small = matchMedia('(max-width:860px)');
  function isOpen() { return form.classList.contains('open'); }
  function set(open) {
    form.classList.toggle('open', open);
    if (small.matches) button.setAttribute('aria-expanded', open); else button.removeAttribute('aria-expanded');
  }
  form.addEventListener('submit', function (e) { if (!input.value.trim()) e.preventDefault(); });
  button.addEventListener('click', function (e) {
    if (!small.matches) return;
    if (!isOpen()) { e.preventDefault(); set(true); input.focus(); }
    else if (!input.value.trim()) { e.preventDefault(); set(false); }
  });
  form.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) { set(false); button.focus(); } });
  document.addEventListener('pointerdown', function (e) { if (isOpen() && !form.contains(e.target)) set(false); });
  small.addEventListener('change', function () { set(false); });
  set(false);
})();
