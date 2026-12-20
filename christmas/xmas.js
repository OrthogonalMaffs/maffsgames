/* Jon's Christmas card (contract XMAS-CARD, 20 Dec 2026): on the home page, and /christmas/, until 1 January by the
   UK date. Needs schools/assets/uk-day.js first. XMAS-REMOVE (docs/todo.md) deletes all of it in January 2027. */
(function () {
  'use strict';
  var UNTIL = '2027-01-01';
  window.MaffsXmas = { live: MaffsDay.ukDate() < UNTIL };
})();
