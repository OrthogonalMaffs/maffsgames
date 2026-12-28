/* MaffsSay: one shared screen-reader announcer (SR-ANNOUNCE, Project Claude, 28 Dec 2026; canon 7.6.3).

   WHY. A page that has already written its marking feedback sometimes needs a screen reader to hear it again, or to
   hear a line that is not on screen (the mark and its reason after Check). Five pages of one SCREEN-READER batch each
   wrote the same few lines, so the announcer lives here once.

   HOW. A page loads it: <script src="/schools/assets/announce.js"></script>, then calls MaffsSay(text). The region is
   made when the page is ready (at once if the document has loaded, else on DOMContentLoaded), so it is already on the
   page before its first text changes, which a screen reader needs; MaffsSay makes it as a fallback. It is one visually
   hidden polite live region (role="status") at the end of <body>. Each call empties it and writes the
   text a moment later, so the same words are read again. It adds no sound of its own, changes nothing on screen, and
   marks and advances nothing. check-screen-reader.py counts a page that loads this file as having its polite live
   region (rule a), and fails a page that calls MaffsSay without loading it. */
(function (root) {
  'use strict';

  var DELAY = 50;          // ms between emptying the region and writing the text, so an unchanged text is read again
  var region = null;

  function make() {
    if (region && region.isConnected) return region;
    region = document.createElement('div');
    region.setAttribute('role', 'status');
    region.setAttribute('data-maffs-say', '');
    region.style.cssText = 'position:absolute;width:1px;height:1px;margin:-1px;padding:0;border:0;overflow:hidden;' +
      'clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap';
    (document.body || document.documentElement).appendChild(region);
    return region;
  }

  function say(text) {
    var r = make();
    r.textContent = '';
    setTimeout(function () { r.textContent = String(text == null ? '' : text); }, DELAY);   // lock-ok: repeats a line to a screen reader; marks and advances nothing
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', make);
  else make();

  root.MaffsSay = say;
})(window);
