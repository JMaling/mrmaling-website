// The Print button on a poster page prints the poster's PDF, not the web page.
// The PDF loads in a hidden frame and the browser's print window opens on it.
// Phones, tablets, and browsers that can't show a PDF inside a page open the
// PDF itself, where the browser's own print command works.
(function () {
  var btn = document.querySelector('[data-print]');
  if (!btn) return;
  var pdf = btn.getAttribute('data-print'), frame;
  var touchApple = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1);

  function send() {
    try { frame.contentWindow.focus(); frame.contentWindow.print(); }
    catch (e) { location.href = pdf; }
  }

  btn.addEventListener('click', function () {
    if (touchApple || navigator.pdfViewerEnabled === false) { location.href = pdf; return; }
    if (frame) { if (frame.ready) send(); return; }
    frame = document.createElement('iframe');
    frame.title = 'Poster PDF for printing';
    frame.tabIndex = -1;
    frame.setAttribute('aria-hidden', 'true');
    // kept on the page at 1px: some browsers print a blank sheet from a frame with no size
    frame.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0;pointer-events:none';
    // the load event can come just before the PDF viewer is ready
    frame.onload = function () { setTimeout(function () { frame.ready = true; send(); }, 400); };
    frame.src = pdf;
    document.body.appendChild(frame);
  });
})();
