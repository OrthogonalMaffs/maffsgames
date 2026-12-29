/* MaffsSearch: the one rule that decides which game cards a search shows (contract SEARCH-KEYWORDS, Jon, 4 Nov 2026;
   made forgiving by NEW-LOOK-A3, Jon, 10 Dec 2026). Every page that searches cards calls it: the portal's
   applyFilters() and MaffsCardFilter (card-filter.js, /essentials/).

   MaffsSearch.filter(cards, query) -> { cards: [...], fuzzy: true|false }
     The exact pass over the cards; only if it finds none, the fuzzy pass. fuzzy is true when the cards returned are
     close matches rather than exact ones, and the page then says "Did you mean one of these?".
     Order: cards whose title (.card-title, or .card-name on /essentials/) has a query word or another name for it come
     first, then the rest, each part in the order given. In the fuzzy pass a near-word in the title counts too, and so
     do the names of a group the typed word is a near-miss for ("pythagerus" lifts "Just Pythag It, Bruv").

   MaffsSearch.match(card, query) -> boolean, the exact pass:
     - the haystack is the card's text plus its data-keywords (written from data/games.json by scripts/apply-meta.py and
       held there by scripts/check-meta.py);
     - query and haystack are tidied the same way: lower case, no accents, "%" read as "percent", "&" as "and", other
       punctuation as a space, and -ize, -izing, -ization, -ized read as -ise, -ising, -isation, -ised;
     - every query word must be found. A word of 3 letters or fewer must be a whole word, or that word plus "s", "e" or
       "es" ("sin" finds "sine", not "using"). A longer word may sit inside another, and one ending in "s" also matches
       without it ("circles" finds "circle");
     - a word or phrase in SYNONYMS is also found by any other name in its group, as a whole word (or that word plus
       "s" or "es"): "mode" does not find "model";
     - an empty query matches every card.

   The fuzzy pass: a word of 5 to 7 letters may be 1 edit from a word on the card, one of 8 or more 2 edits (a letter
   added, dropped or changed, or two neighbours swapped). Shorter words stay exact.

   MaffsSearch.offerWithoutFilters(host, {query, count, onClear})
     The one way out of an empty result the filters caused (SEARCH-DEMAND, Jon, 27 Nov 2026). When the typed words alone match
     `count` games but the pressed filters hide every one, `host` gets a button, "Clear the filters to see 2 games for
     "circle"", that calls onClear; with nothing to offer (count 0, or no words) host is hidden. Both pages use it, each
     passing its own clear (the portal's chips, MaffsCardFilter's groups), so the wording, the 44 px button and the rule
     are in this one place. The typed words go in as text, never as HTML.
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
    ['diff', 'differentiation', 'differentiate', 'derivative'],
    ['hcf', 'highest common factor'],
    ['lcm', 'lowest common multiple'],
    ['averages', 'average', 'mean', 'median', 'mode'],
    ['bidmas', 'bodmas', 'order of operations'],
    ['standard form', 'scientific notation'],
    ['indices', 'index', 'powers'],
    ['graph', 'graf'],
    ['y mx c', 'gradient', 'straight line graph'],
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

  // Another name from a group: one word must be a whole word (or plus "s" or "es"), a phrase must be there as a phrase.
  function foundName(hay, name) {
    if (name.length === 1) {
      return [name[0], name[0] + 's', name[0] + 'es'].some(function (w) { return hay.words.indexOf(w) !== -1; });
    }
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

  function allowed(word) {
    return word.length >= 8 ? 2 : word.length >= 5 ? 1 : 0;
  }

  function near(hay, word) {
    var max = allowed(word);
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

  // The names of every group with a one-word name the typed word is a near-miss for.
  function meantNames(word) {
    var max = allowed(word), names = [];
    if (!max) return names;
    SYNONYMS.map(function (g) { return g.map(tokens); }).forEach(function (g) {
      if (g.some(function (n) { return n.length === 1 && distance(word, n[0], max) <= max; })) names = names.concat(g);
    });
    return names;
  }

  function titleFirst(cards, units, fuzzy) {
    var first = [], rest = [];
    cards.forEach(function (card) {
      var el = card.querySelector('.card-title, .card-name');
      var words = tokens(el ? el.textContent : '');
      var title = { words: words, text: ' ' + words.join(' ') + ' ' };
      var named = function (name) { return foundName(title, name); };
      var inTitle = units.some(function (u) {
        return u.words.some(function (w) { return found(title, w); }) || u.others.some(named) ||
          (fuzzy && u.words.some(function (w) { return near(title, w) || meantNames(w).some(named); }));
      });
      (inTitle ? first : rest).push(card);
    });
    return first.concat(rest);
  }

  function filter(cards, query) {
    var list = Array.prototype.slice.call(cards);
    var units = parse(query);
    var exact = list.filter(function (c) { return match(c, query); });
    if (exact.length || !units.length) return { cards: titleFirst(exact, units, false), fuzzy: false };
    var close = list.filter(function (c) { return closeMatch(c, units); });
    return { cards: titleFirst(close, units, true), fuzzy: close.length > 0 };
  }

  var offerStyled = false;
  function offerWithoutFilters(host, opts) {
    if (!host) return;
    var count = opts && opts.count, query = opts && String(opts.query || '').trim();
    var button = host.querySelector('[data-without-filters]');
    if (!count || !query) { host.hidden = true; return; }
    if (!offerStyled) {
      offerStyled = true;
      var st = document.createElement('style');
      st.textContent = '.search-without-filters{min-height:44px;max-width:100%;padding:8px 18px;border:2px solid var(--ink,#111);' +
        'border-radius:999px;background:var(--yellow,#ffd84d);color:var(--ink,#111);font:inherit;font-weight:700;cursor:pointer;overflow-wrap:anywhere;}';
      document.head.appendChild(st);
    }
    if (!button) {
      button = document.createElement('button');
      button.type = 'button';
      button.className = 'search-without-filters';
      button.setAttribute('data-without-filters', '');
      button.addEventListener('click', function () { if (typeof host._onClear === 'function') host._onClear(); });
      host.appendChild(button);
    }
    host._onClear = opts.onClear;
    button.textContent = 'Clear the filters to see ' + count + (count === 1 ? ' game' : ' games') + ' for "' + query + '"';
    host.hidden = false;
  }

  window.MaffsSearch = { match: match, filter: filter, offerWithoutFilters: offerWithoutFilters };
})();
