/* MaffsSearch: the one rule that decides which game cards a search shows (contract SEARCH-KEYWORDS, Jon, 4 Nov 2026;
   made forgiving by NEW-LOOK-A3, Jon, 10 Dec 2026). Every page that searches cards calls it: the portal's
   applyFilters() and MaffsCardFilter (card-filter.js, /essentials/).

   MaffsSearch.filter(cards, query) -> { cards: [...], fuzzy: true|false }
     The exact pass over the cards; only if it finds none, the fuzzy pass. fuzzy is true when the cards returned are
     close matches rather than exact ones, and the page then says "Did you mean one of these?".

   MaffsSearch.match(card, query) -> boolean, the exact pass:
     - the haystack is the card's text plus its data-keywords (written from data/games.json by scripts/apply-meta.py and
       held there by scripts/check-meta.py);
     - query and haystack are tidied the same way: lower case, no accents, "%" read as "percent", "&" as "and", other
       punctuation as a space, and -ize, -izing, -ization, -ized read as -ise, -ising, -isation, -ised;
     - every query word must be found. A word of 3 letters or fewer must be a whole word, or that word plus "s", "e" or
       "es" ("sin" finds "sine", not "using"). A longer word may sit inside another, and one ending in "s" also matches
       without it ("circles" finds "circle");
     - a word or phrase in SYNONYMS is also found by any other name in its group;
     - an empty query matches every card. No ranking.

   The fuzzy pass: a word of 5 to 7 letters may be 1 edit from a word on the card, one of 8 or more 2 edits (a letter
   added, dropped or changed, or two neighbours swapped). Shorter words stay exact.
   Plain script, no dependencies: load it before the code that filters. */
(function () {
  'use strict';

  var SYNONYMS = [
    ['pythag', 'pythagoras'],
    ['sim eqns', 'simultaneous equations', 'simultaneous'],
    ['percent', 'percentage', 'percentages'],
    ['maths', 'math'],
    ['times tables', 'times table', 'multiplication'],
    ['trig', 'trigonometry', 'sohcahtoa'],
    ['sin', 'sine'],
    ['cos', 'cosine'],
    ['tan', 'tangent'],
    ['diff', 'differentiation', 'differentiate', 'derivative'],
    ['hcf', 'highest common factor'],
    ['lcm', 'lowest common multiple'],
    ['averages', 'average', 'mean', 'median', 'mode'],
    ['bidmas', 'bodmas', 'order of operations'],
    ['standard form', 'scientific notation'],
    ['indices', 'index', 'powers'],
    ['graph', 'graf'],
    ['y mx c', 'straight line', 'gradient'],
    ['nth term', 'sequence']
  ];

  function tokens(text) {
    return String(text || '').toLowerCase()
      .normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/%/g, ' percent ').replace(/&/g, ' and ')
      .split(/[^\p{L}\p{N}]+/u)
      .filter(Boolean)
      .map(function (w) { return w.replace(/iz(e|ing|ation|ed)$/, 'is$1'); });
  }

  function haystack(card) {
    var kw = (card.getAttribute && card.getAttribute('data-keywords')) || '';
    var words = tokens((card.textContent || '') + ' ' + kw);
    return { words: words, text: ' ' + words.join(' ') + ' ' };
  }

  function found(hay, word) {
    if (word.length <= 3) {
      return [word, word + 's', word + 'e', word + 'es'].some(function (w) { return hay.words.indexOf(w) !== -1; });
    }
    if (hay.text.indexOf(word) !== -1) return true;
    return word.charAt(word.length - 1) === 's' && hay.text.indexOf(word.slice(0, -1)) !== -1;
  }

  // Another name from a group: one word is found like a typed word, a phrase must be there as a phrase.
  function foundName(hay, name) {
    if (name.length === 1) return found(hay, name[0]);
    var phrase = ' ' + name.join(' ');
    return hay.text.indexOf(phrase + ' ') !== -1 || hay.text.indexOf(phrase + 's ') !== -1;
  }

  // The query as units: a name from SYNONYMS (the longest that fits) with its other names, or a single word.
  function parse(query) {
    var words = tokens(query), units = [], i = 0;
    var groups = SYNONYMS.map(function (g) { return g.map(tokens); });
    while (i < words.length) {
      var best = null;
      groups.forEach(function (g) {
        g.forEach(function (name) {
          var fits = name.every(function (w, k) { return words[i + k] === w; });
          if (fits && (!best || name.length > best.name.length)) {
            best = { name: name, others: g.filter(function (o) { return o !== name; }) };
          }
        });
      });
      var n = best ? best.name.length : 1;
      units.push({ words: words.slice(i, i + n), others: best ? best.others : [] });
      i += n;
    }
    return units;
  }

  // Edits between two words, a swap of neighbours counting as one; anything over max comes back as max + 1.
  function distance(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var two = null, one = [], row, i, j;
    for (j = 0; j <= b.length; j++) one.push(j);
    for (i = 1; i <= a.length; i++) {
      row = [i];
      for (j = 1; j <= b.length; j++) {
        var cost = a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1;
        var d = Math.min(one[j] + 1, row[j - 1] + 1, one[j - 1] + cost);
        if (i > 1 && j > 1 && a.charAt(i - 1) === b.charAt(j - 2) && a.charAt(i - 2) === b.charAt(j - 1)) {
          d = Math.min(d, two[j - 2] + 1);
        }
        row.push(d);
      }
      two = one;
      one = row;
    }
    return Math.min(one[b.length], max + 1);
  }

  function near(hay, word) {
    var max = word.length >= 8 ? 2 : word.length >= 5 ? 1 : 0;
    if (!max) return false;
    return hay.words.some(function (w) { return distance(word, w, max) <= max; });
  }

  function exactUnit(hay, unit) {
    return unit.words.every(function (w) { return found(hay, w); }) ||
      unit.others.some(function (name) { return foundName(hay, name); });
  }

  function match(card, query) {
    var units = parse(query);
    if (!units.length) return true;
    var hay = haystack(card);
    return units.every(function (u) { return exactUnit(hay, u); });
  }

  function closeMatch(card, units) {
    var hay = haystack(card);
    return units.every(function (u) {
      return exactUnit(hay, u) || u.words.every(function (w) { return found(hay, w) || near(hay, w); });
    });
  }

  function filter(cards, query) {
    var list = Array.prototype.slice.call(cards);
    var units = parse(query);
    var exact = list.filter(function (c) { return match(c, query); });
    if (exact.length || !units.length) return { cards: exact, fuzzy: false };
    var close = list.filter(function (c) { return closeMatch(c, units); });
    return { cards: close, fuzzy: close.length > 0 };
  }

  window.MaffsSearch = { match: match, filter: filter };
})();
