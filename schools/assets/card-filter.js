/* MaffsCardFilter: filters any container of cards by data attributes (contract ESSENTIALS-FILTER, Jon, 29 Oct 2026).
   Essentials is the first consumer; the portal migrates onto it later (after 9 Nov), not before.

   MaffsCardFilter.init({
     page: 'essentials',                      // goes on every event
     mount: '[data-card-filter]',             // where the bar goes
     cards: 'a.card',                         // each filterable card
     sections: 'section.topic',               // each group of cards; hidden when none of its cards shows
     groups: [{ param: 'topic', attr: 'data-topic', label: 'Topic',
                options: [{ key: 'number', label: 'Number' }, ...] }],   // chip rows; 'all' is added first
                // an option may carry values: [...] to accept several attribute values (data-calc both counts as either)
     search: true                             // a box over the cards; MaffsSearch.filter (search.js) decides a match
   });

   One reader of filter state: getState(). The bar, the URL (?topic=..&q=..), the count, the analytics and the
   card clicks all read it. The URL is read on load and written with replaceState (no reload, no history entry).
   A card whose attribute is missing is shown under All only. Events (the portal's shapes, mfg() in analytics.js):
   filter_applied, and game_card_clicked carrying the state. The Sheet keeps a fixed column list and drops unknown
   keys, so page and the whole state ride in filter_value ("v1|page=essentials;topic=..;su=..;sl=..;q=..;n=..").
   A second group (the calculator row on Essentials) is one more entry in `groups`. */
(function () {
  'use strict';

  var API = {};

  API.init = function (cfg) {
    var mount = document.querySelector(cfg.mount);
    var cards = Array.prototype.slice.call(document.querySelectorAll(cfg.cards));
    var sections = Array.prototype.slice.call(document.querySelectorAll(cfg.sections || ''));
    if (!mount || !cards.length) return null;

    var state = { q: '' };
    cfg.groups.forEach(function (g) { state[g.param] = 'all'; });
    var ready = false;                       // load-time setup is not a user action: no event
    var els = { chips: {}, input: null, count: null, empty: null, msg: null, meant: null, offer: null };
    var exactCount = 0;                      // what result_count reports: close matches count 0

    function validKey(g, v) {
      return v === 'all' || g.options.some(function (o) { return o.key === v; });
    }

    // ── URL ──
    function readUrl() {
      var p = new URLSearchParams(location.search);
      cfg.groups.forEach(function (g) {
        var v = (p.get(g.param) || '').toLowerCase();
        state[g.param] = validKey(g, v) ? v : 'all';
      });
      state.q = (p.get('q') || '').slice(0, 80);
    }
    function writeUrl() {
      var p = new URLSearchParams(location.search);
      cfg.groups.forEach(function (g) {
        if (state[g.param] === 'all') p.delete(g.param); else p.set(g.param, state[g.param]);
      });
      var q = state.q.trim();
      if (q) p.set('q', q); else p.delete('q');
      var s = p.toString();
      try { history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + location.hash); } catch (e) { /* sandbox */ }
    }

    // ── filtering ──
    function matches(card) {
      for (var i = 0; i < cfg.groups.length; i++) {
        var g = cfg.groups[i];
        if (state[g.param] === 'all') continue;
        var opt = g.options.filter(function (o) { return o.key === state[g.param]; })[0];
        var accepts = (opt && opt.values) || [state[g.param]];   // an option may accept several attribute values
        if (accepts.indexOf(card.getAttribute(g.attr)) === -1) return false;
      }
      return true;
    }
    // Shows the cards in the order search.js returned them: within each section, and the section holding the first
    // result first. With no search every card comes back in the page's own order, which puts the page back.
    var arranged = false;
    function arrange(results) {
      if (!state.q.trim() && !arranged) return;
      arranged = !!state.q.trim();
      var order = results.concat(cards.filter(function (c) { return results.indexOf(c) === -1; }));
      order.forEach(function (c) { c.parentNode.appendChild(c); });
      var rank = function (s) {
        for (var i = 0; i < order.length; i++) if (s.contains(order[i])) return i;
        return order.length;
      };
      sections.slice().sort(function (a, b) { return rank(a) - rank(b); })
        .forEach(function (s) { s.parentNode.appendChild(s); });
    }
    function apply() {
      var n = 0;
      var q = state.q.trim();
      var found = window.MaffsSearch.filter(cards, q);   // the one search rule, schools/assets/search.js
      cards.forEach(function (c) {
        var show = found.cards.indexOf(c) !== -1 && matches(c);
        c.classList.toggle('cf-hidden', !show);
        if (show) n++;
      });
      sections.forEach(function (s) {
        s.classList.toggle('cf-hidden', !s.querySelector(cfg.cards + ':not(.cf-hidden)'));
      });
      arrange(found.cards);
      els.count.textContent = n + (n === 1 ? ' game' : ' games');
      els.empty.hidden = n !== 0;
      // SEARCH-DEMAND: the words alone match games and a pressed chip hides them all: one click clears the chips, keeps the words.
      var chipped = cfg.groups.some(function (g) { return state[g.param] !== 'all'; });
      window.MaffsSearch.offerWithoutFilters(els.offer, {
        query: q, count: n === 0 && chipped && q ? found.cards.length : 0,
        onClear: function () {
          cfg.groups.forEach(function (g) { state[g.param] = 'all'; });
          apply();
          report('clear');
          showResults();
        }
      });
      var fuzzy = found.fuzzy && n > 0;
      exactCount = fuzzy ? 0 : n;
      // The typed words go in as text, never as HTML.
      els.meant.hidden = !fuzzy;
      els.meant.textContent = fuzzy ? 'Nothing matched "' + q + '" exactly. Did you mean one of these?' : '';
      els.msg.textContent = q && n === 0 && chipped && found.cards.length ? 'No games match "' + q + '" with these filters.'
                          : q ? 'No games match "' + q + '". Try fewer words.'
                              : 'No games match. Try fewer words, or clear the filters.';
      cfg.groups.forEach(function (g) {
        Object.keys(els.chips[g.param]).forEach(function (k) {
          var on = k === state[g.param];
          els.chips[g.param][k].setAttribute('aria-pressed', on ? 'true' : 'false');
          els.chips[g.param][k].classList.toggle('cf-on', on);
        });
      });
      if (els.input.value !== state.q) els.input.value = state.q;
      writeUrl();
      return n;
    }

    // ── the only reader of filter state ──
    function getState() {
      var q = state.q.trim().toLowerCase();
      var out = { search_used: q.length > 0, search_length: q.length, search_query: q.slice(0, 40),
                  result_count: exactCount };
      cfg.groups.forEach(function (g) { out[g.param] = state[g.param]; });
      return out;
    }
    function filterValue(st) {
      var v = 'v1|page=' + cfg.page;
      cfg.groups.forEach(function (g) { v += ';' + g.param + '=' + st[g.param]; });
      return v + ';su=' + (st.search_used ? 1 : 0) + ';sl=' + st.search_length +
             ';q=' + String(st.search_query).replace(/[;=|]/g, '') + ';n=' + st.result_count;
    }
    function report(trigger) {
      if (!ready || typeof window.mfg !== 'function') return;
      var st = getState();
      var p = { page: cfg.page, trigger: trigger, filter_type: trigger, filter_value: filterValue(st) };
      Object.keys(st).forEach(function (k) { p[k] = st[k]; });
      window.mfg('filter_applied', p);
    }

    // ── bar ──
    function el(tag, cls, text) {
      var e = document.createElement(tag);
      if (cls) e.className = cls;
      if (text) e.textContent = text;
      return e;
    }
    var bar = el('div', 'cf-bar');
    bar.setAttribute('role', 'search');
    cfg.groups.forEach(function (g) {
      var row = el('div', 'cf-chips');
      row.setAttribute('role', 'group');
      row.setAttribute('aria-label', g.label);
      els.chips[g.param] = {};
      [{ key: 'all', label: 'All' }].concat(g.options).forEach(function (o) {
        var b = el('button', 'cf-chip', o.label);
        b.type = 'button';
        b.setAttribute('data-cf-group', g.param);
        b.setAttribute('data-cf-key', o.key);
        els.chips[g.param][o.key] = b;
        row.appendChild(b);
      });
      bar.appendChild(row);
    });
    var line = el('div', 'cf-searchline');
    var input = el('input', 'cf-search');
    input.type = 'search';
    input.setAttribute('aria-label', 'Search games');
    input.placeholder = 'Search games';
    input.autocomplete = 'off';
    input.maxLength = 80;
    els.input = input;
    els.count = el('span', 'cf-count');
    els.count.setAttribute('aria-live', 'polite');
    line.appendChild(input);
    line.appendChild(els.count);
    bar.appendChild(line);
    var empty = el('div', 'cf-empty');
    empty.hidden = true;
    var msg = el('p', 'cf-empty-msg', 'No games match. Try fewer words, or clear the filters.');
    var clear = el('button', 'cf-clear', 'Clear filters');
    clear.type = 'button';
    var offer = el('div', 'cf-offer');
    offer.hidden = true;
    els.offer = offer;
    empty.appendChild(msg);
    empty.appendChild(offer);
    empty.appendChild(clear);
    els.empty = empty;
    els.msg = msg;
    msg.style.overflowWrap = 'anywhere';
    var meant = el('p', 'cf-fuzzy cf-empty-msg');
    meant.setAttribute('role', 'status');
    meant.style.overflowWrap = 'anywhere';
    meant.hidden = true;
    els.meant = meant;
    mount.appendChild(bar);
    mount.appendChild(meant);
    mount.appendChild(empty);

    // After a change the results start just under the sticky bar (the page may have got shorter under the reader).
    function sizeBar() { document.documentElement.style.setProperty('--cf-bar-h', bar.offsetHeight + 'px'); }
    function showResults() {
      sizeBar();
      // The first on the page as it stands now: a search reorders sections and cards.
      var first = null, card = null;
      var onPage = sections.length ? document.querySelectorAll(cfg.sections) : [];
      for (var i = 0; i < onPage.length && !first; i++) if (!onPage[i].classList.contains('cf-hidden')) first = onPage[i];
      var inOrder = document.querySelectorAll(cfg.cards);
      for (var j = 0; j < inOrder.length && !card; j++) if (!inOrder[j].classList.contains('cf-hidden')) card = inOrder[j];
      var target = first || empty, barH = bar.offsetHeight;
      // The section's heading under the bar when it and the first card both fit; otherwise the first card itself, so its
      // Play target is whole on screen (a section with a note and a long card does not fit a short phone).
      if (card && first) {
        var fit = card.getBoundingClientRect().bottom - first.getBoundingClientRect().top + barH + 8 <= window.innerHeight;
        if (!fit) target = card;
      }
      if (!els.meant.hidden) target = els.meant;     // "Did you mean" sits above the close matches
      var y = target.getBoundingClientRect().top + window.pageYOffset - barH - 8;
      // window.scroll, not scrollTo: this places filter results under the bar; it is not feedback or Next (MaffsScroll's job).
      if (Math.abs(window.pageYOffset - y) > 4) window.scroll(0, Math.max(0, y));
    }

    // ── events ──
    bar.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('.cf-chip') : null;
      if (!b) return;
      state[b.getAttribute('data-cf-group')] = b.getAttribute('data-cf-key');
      apply();
      report(b.getAttribute('data-cf-group'));
      showResults();
    });
    clear.addEventListener('click', function () {
      cfg.groups.forEach(function (g) { state[g.param] = 'all'; });
      state.q = '';
      apply();
      report('clear');
      showResults();
    });
    var timer = null, lastSent = '';
    els.input.addEventListener('input', function () {
      state.q = els.input.value;
      apply();
      clearTimeout(timer);
      timer = setTimeout(function () {                 // once typing stops, and only when the query moved
        var q = state.q.trim().toLowerCase();
        if (q === lastSent) return;
        lastSent = q;
        report('search');
        showResults();
      }, 1000);
    });
    // Card clicks carry the state (one delegated listener, as on the portal). Never preventDefault or delay.
    document.addEventListener('click', function (e) {
      var card = e.target && e.target.closest ? e.target.closest(cfg.cards) : null;
      if (!card || cards.indexOf(card) === -1 || typeof window.mfg !== 'function') return;
      var st = getState();
      var topic = card.getAttribute('data-topic') || '';
      var p = { page: cfg.page, game_slug: card.getAttribute('data-slug') || '', section: topic,
                filter_type: topic, filter_value: filterValue(st) };
      Object.keys(st).forEach(function (k) { p[k] = st[k]; });
      window.mfg('game_card_clicked', p);
    }, true);
    window.addEventListener('resize', sizeBar);

    readUrl();
    apply();
    sizeBar();
    var filtered = cfg.groups.some(function (g) { return state[g.param] !== 'all'; }) || state.q.trim();
    ready = true;
    // A link that opens the page pre-filtered lands on the bar, so the results are what the reader sees.
    if (filtered) setTimeout(function () { window.scroll(0, Math.max(0, bar.getBoundingClientRect().top + window.pageYOffset)); }, 0);
    API.getState = getState;
    return API;
  };

  window.MaffsCardFilter = API;
})();
