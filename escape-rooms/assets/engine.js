/* ============================================================
   MaffsGames escape-room engine
   ------------------------------------------------------------
   One engine, many rooms. A room page defines window.ROOM and
   includes this file; everything below builds the whole game.

   The design rules this implements (docs/escape-rooms-concept.md):
     §3  the maths is the action — every lock is an instrument you
         set, never a question box
     §5c the cost of failing lives in the fiction, and the named
         misconception gets its own response
     §6  progress survives a refresh, hints are a three-step ladder
         and free, and every instrument has a typed fallback
   ============================================================ */
(function () {
  'use strict';

  var R = window.ROOM;
  var SAVE_KEY = 'mfg_escape_' + R.slug;
  var SAVE_V = 1;
  var ART = '../../docs/art/';

  // A room can be built, or win art added, before the picture exists. An image
  // that 404s either falls back to the one named in data-fallback or takes its
  // frame with it — never a broken-image box in the middle of a room.
  window.mfgArtFallback = function (img) {
    var next = img.getAttribute('data-fallback');
    if (next) { img.removeAttribute('data-fallback'); img.src = next; }
    else if (img.parentNode) { img.parentNode.remove(); }
  };

  // A room with no `art` field has no pictures yet (art comes after the room is
  // settled), so it requests none: no scene, fail or win frame, exactly as a lock
  // with no `art` has no instrument picture (canon §11.3). The 404 fallback above
  // is only for a room that names its art but is missing a file.
  var HAS_ART = !!R.art;

  var TOTAL = (R.minutes || 15) * 60;
  var PENALTY = R.penalty || 45;

  var st = null;      // game state, see freshState()
  var activeLock = null;
  var timerId = null;
  var pending = {};   // lockId -> current instrument value(s), not saved

  function freshState() {
    return { v: SAVE_V, found: {}, open: {}, hints: {}, wrongs: 0, left: TOTAL, played: 0, openAt: {}, done: null, vars: pickVariants(), order: shuffledIds() };
  }

  function shuffledIds() {
    var ids = R.objects.map(function (o) { return o.id; });
    for (var i = ids.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = ids[i]; ids[i] = ids[j]; ids[j] = tmp;
    }
    return ids;
  }
  function orderedObjects() {
    return st.order.map(function (id) {
      return R.objects.filter(function (o) { return o.id === id; })[0];
    });
  }

  // ---------- variants ----------
  // Every lock carries a library of number sets. One is drawn per play, so the
  // scenario, the maths and the misconception stay put while the figures
  // change — a room can be replayed without being the same room.
  // The choice is saved, so a refresh mid-game does not reshuffle it, and it
  // is mirrored to VARS_KEY so the teacher page (a separate tab, same origin)
  // can show the numbers actually in play.
  var VARS_KEY = 'mfg_escape_vars_' + R.slug;

  // Drawing at random on its own lets a lock hand back the numbers it gave
  // last time, which is the one repeat a student actually notices. So every
  // lock draws from its library *minus* the set it just used: play again and
  // every figure in the room is one you have not just worked out. Only a
  // one-set lock can repeat, and then there is nothing else to give.
  //
  // The room is drawn as a whole, not lock by lock, because independent draws
  // collide: a figure printed in two locks' clues, one lock's answer printed in
  // another's clue, or one lock's misconception equal to another's answer. A
  // draw is VALID when, across its locks:
  //   a. no clue figure is printed in the clues of more than one lock
  //   b. no lock's answer is printed in another lock's clues
  //   c. no lock's answer equals another lock's misconception
  //   d. no two locks share an answer
  //   e. no herring figure equals any answer, misconception or clue figure
  // A clue figure is any number the student reads in a clue, token or numeral,
  // and a clue belongs to the lock whose tokens it uses. Rules (a) and (b)
  // ignore figures of 2 or less; (c), (d) and (e) apply at every size.
  // scripts/check-escape-rooms.py applies the same rules and fails a room with
  // fewer than 20 VALID draws — change the two together.
  //
  // Every VALID draw that repeats no lock's last set is equally likely. If none
  // exists, the no-repeat rule is relaxed for the fewest locks that allows one.
  // An invalid draw is never served.
  var CLUE_EXEMPT = 2;

  function numbersIn(x) {
    if (x === null || x === undefined) return [];
    if (Array.isArray(x)) return x.reduce(function (a, v) { return a.concat(numbersIn(v)); }, []);
    return (String(x).match(/\d+(?:\.\d+)?/g) || []).map(Number);
  }
  function shares(a, b) {
    for (var i = 0; i < a.length; i++) if (b.indexOf(a[i]) >= 0) return true;
    return false;
  }

  function pickVariants() {
    var prev = {};
    try {
      var saved = JSON.parse(localStorage.getItem(VARS_KEY) || 'null');
      if (saved && saved.vars) prev = saved.vars;
    } catch (e) { /* private mode, or nothing stored yet */ }

    // Per lock, per variant: the clue figures, the answer and the misconception.
    var locks = R.locks.map(function (l) {
      var key = l.key || l.id;
      var lib = l.variants && l.variants.length ? l.variants : [{}];
      var clues = R.objects.filter(function (o) {
        if (!o.clue) return false;
        var owners = {};
        String(o.clue).replace(/\{\{([\w-]+)\./g, function (m, k) { owners[k] = 1; return m; });
        var ks = Object.keys(owners);
        return ks.length === 1 && ks[0] === key;
      }).map(function (o) { return String(o.clue); });
      var last = prev[l.id];
      return {
        id: l.id,
        n: lib.length,
        last: (typeof last === 'number' && last >= 0 && last < lib.length) ? last : -1,
        figs: lib.map(function (v) {
          var out = [];
          clues.forEach(function (c) {
            var seen = c.replace(/\{\{([\w-]+)\.([\w-]+)\}\}/g, function (m, k, t) {
                         return k === key && v[t] !== undefined ? String(formatToken(v[t])) : m;
                       })
                        .replace(/<[^>]*>|&[#\w]+;/g, ' ');
            numbersIn(seen).forEach(function (f) { out.push(f); });
          });
          return out;
        }),
        ans: lib.map(function (v) { return numbersIn(v.answer !== undefined ? v.answer : l.answer); }),
        miss: lib.map(function (v) {
          return numbersIn(v.miss !== undefined ? v.miss : l.miss)
            .concat(numbersIn(missesOf(l, v).map(function (m) { return m.value; })));
        })
      };
    });

    var herrings = R.objects.filter(function (o) { return !o.clue && o.flavour; });
    function valid(pick) {
      var drawn = {};
      locks.forEach(function (l, i) {
        var source = R.locks[i], variant = (source.variants && source.variants[pick[i]]) || {};
        for (var token in variant) drawn[(source.key || source.id) + '.' + token] = variant[token];
      });
      var herringFigs = [];
      herrings.forEach(function (o) {
        var printed = String(o.flavour).replace(/\{\{([\w.-]+)\}\}/g, function (m, key) {
          return drawn[key] !== undefined ? String(formatToken(drawn[key])) : m;
        }).replace(/<[^>]*>|&[#\w]+;/g, ' ');
        herringFigs = herringFigs.concat(numbersIn(printed));
      });
      for (var i = 0; i < locks.length; i++) {
        if (shares(herringFigs, locks[i].ans[pick[i]]) || shares(herringFigs, locks[i].miss[pick[i]]) ||
            shares(herringFigs, locks[i].figs[pick[i]])) return false;
        for (var j = 0; j < locks.length; j++) {
          if (i === j) continue;
          var a = locks[i], b = locks[j], p = pick[i], q = pick[j];
          if (i < j && (shares(a.figs[p].filter(function (f) { return f > CLUE_EXEMPT; }),
                                b.figs[q].filter(function (f) { return f > CLUE_EXEMPT; })) ||
                        shares(a.ans[p], b.ans[q]))) return false;
          if (shares(a.ans[p], b.figs[q].filter(function (f) { return f > CLUE_EXEMPT; })) ||
              shares(a.ans[p], b.miss[q])) return false;
        }
      }
      return true;
    }

    // Walk every combination, keeping the VALID ones that repeat the fewest locks.
    var best = null, fewest = Infinity, pick = [];
    (function walk(i, repeats) {
      if (repeats > fewest) return;
      if (i === locks.length) {
        if (!valid(pick)) return;
        if (repeats < fewest) { fewest = repeats; best = []; }
        best.push(pick.slice());
        return;
      }
      for (var k = 0; k < locks[i].n; k++) {
        pick[i] = k;
        walk(i + 1, repeats + (locks[i].n > 1 && k === locks[i].last ? 1 : 0));
      }
    })(0, 0);

    var chosen = best ? best[Math.floor(Math.random() * best.length)] : null;
    if (!chosen) {
      // Unreachable while check-escape-rooms.py passes: it fails any room with
      // fewer than 20 VALID draws.
      if (window.console) console.error('[escape] no VALID variant draw for ' + R.slug);
      chosen = locks.map(function () { return 0; });
    }
    var v = {};
    locks.forEach(function (l, i) { v[l.id] = chosen[i]; });
    return v;
  }
  function variantOf(l) {
    if (!l.variants) return {};
    var i = (st && st.vars && st.vars[l.id]) || 0;
    return l.variants[i] || l.variants[0];
  }
  function answerOf(l) { var v = variantOf(l); return v.answer !== undefined ? v.answer : l.answer; }
  function missOf(l) { var v = variantOf(l); return v.miss !== undefined ? v.miss : l.miss; }
  // A lock, or one of its variants, may name further misconceptions beside `miss` (contract COMPASS-ROSE,
  // 3 Dec 2026): `misses`, a list of { value, title, says }. A variant's list replaces the lock's. `miss`,
  // `missTitle` and `missSays` are read first and unchanged, so a lock without `misses` marks, shows and sends
  // exactly as before. The draw rules above count these values as misconceptions too.
  function missesOf(l, v) {
    v = v || variantOf(l);
    var list = v.misses !== undefined ? v.misses : l.misses;
    return Array.isArray(list) ? list : [];
  }

  // {{lock.key}} in any authored string is replaced by that lock's drawn value.
  function tokens() {
    var t = {};
    R.locks.forEach(function (l) {
      var v = variantOf(l);
      for (var k in v) t[(l.key || l.id) + '.' + k] = v[k];
    });
    return t;
  }
  // Tokens print through the shared rule in rating.js (TRUE-MINUS): a negative value shows U+2212. Display only.
  function formatToken(v) { return window.MaffsEscapeRating.formatToken(v); }
  function fill(s) {
    if (s === null || s === undefined) return s;
    var t = tokens();
    return String(s).replace(/\{\{([\w.-]+)\}\}/g, function (m, key) {
      return t[key] !== undefined ? formatToken(t[key]) : m;
    });
  }
  function publishVars() {
    try {
      localStorage.setItem(VARS_KEY, JSON.stringify({ vars: st.vars, at: Date.now(), done: st.done }));
    } catch (e) {}
  }

  // ---------- helpers ----------
  function el(id) { return document.getElementById(id); }
  // The room's difficulty from its locks' grades (rating.js, contract ESCAPE-DIFFICULTY), then a separator.
  // A room with a `label` (STARTER-LABEL) shows the label here, never the stars.
  // The room's credit and the shared invitation (rating.js, contract ROOM-CREDIT v2), when it has one.
  function creditNote() {
    var M = window.MaffsEscapeRating, c = M && M.credit ? M.credit(R) : '';
    return c ? '<p class="print-note credit">' + c + '</p>' : '';
  }

  function ratingLabel() {
    var M = window.MaffsEscapeRating, r = M && M.rating(R);
    return r ? M.html(r, R) + ' &middot; ' : '';
  }

  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function mmss(s) {
    if (s < 0) s = 0;
    var m = Math.floor(s / 60), r = s % 60;
    return m + ':' + (r < 10 ? '0' : '') + r;
  }
  function dp(v, d) { return d ? Number(v).toFixed(d) : String(Math.round(v)); }
  function track(name, extra) {
    var p = { game_slug: R.slug, level: R.level };
    for (var k in extra) p[k] = extra[k];
    if (window.mfg) window.mfg(name, p);
  }

  // A lock's answer is one number, or a pair. Compare at the
  // instrument's own precision so 3.0 and 3 are the same setting.
  function sameValue(a, b, d) {
    if (a === null || a === undefined || a === '') return false;
    return Math.abs(Number(a) - Number(b)) < (d ? 0.5 / Math.pow(10, d) : 0.5) * 0.999;
  }
  function lockById(id) {
    for (var i = 0; i < R.locks.length; i++) if (R.locks[i].id === id) return R.locks[i];
    return null;
  }

  // ---------- page shell ----------
  function build() {
    el('app').innerHTML =
      screenBrief() + screenPlay() + screenEnd() +
      '<div class="penalty-flash" id="penaltyFlash" role="status"></div>';
    bindStatic();
  }

  function screenBrief() {
    return '' +
      '<section class="screen active" id="scrBrief">' +
        '<div class="card">' +
          '<h1><span class="sub">' + ratingLabel() + 'escape room &middot; ' + R.minutes + ' minutes</span>' + esc(R.title) + '</h1>' +
          (HAS_ART ? '<div class="artframe"><img onerror="mfgArtFallback(this)" src="' + ART + R.art + '-scene.webp" alt="' + esc(R.sceneAlt) + '" loading="eager"></div>' : '') +
          '<div class="story">' + R.hook + '</div>' +
          '<p class="lede">' + R.brief + '</p>' +
          '<div class="stakes"><b>If you get it wrong.</b> ' + R.stakes + '</div>' +
          '<h2>How it works</h2>' +
          '<p class="lede">Search the room first. The notes you find do not say which lock they belong to &mdash; ' +
            'working that out is most of the puzzle. Then set each instrument to the value the room tells you. ' +
            'A wrong setting costs you <b>' + PENALTY + ' seconds</b>, so be sure before you commit. ' +
            'Hints are free and there are three levels of them.</p>' +
          '<div class="btn-row">' +
            '<button class="btn" id="startBtn">Start &mdash; ' + R.minutes + ':00 on the clock</button>' +
            '<button class="btn ghost" id="resumeBtn" style="display:none">Resume</button>' +
            '<a class="btn ghost" href="teacher.html" target="_blank" rel="noopener">Teacher page</a>' +
          '</div>' +
          creditNote() +
        '</div>' +
      '</section>';
  }

  function screenPlay() {
    return '' +
      '<section class="screen" id="scrPlay">' +
        '<div class="hud">' +
          '<div class="clock-box" id="clock" role="timer" aria-live="off">' + R.minutes + ':00</div>' +
          '<div class="hud-meta" id="hudTitle">' + esc(R.title) + '</div>' +
          '<div class="pips" id="pips"></div>' +
        '</div>' +
        '<div class="cols">' +
          '<div class="panel">' +
            '<div class="panel-head"><h2>The room</h2><span class="count" id="searchCount"></span></div>' +
            '<p class="lede">Not every note will help you. Part of the puzzle is working out which ones do.</p>' +
            '<div class="objects" id="objects"></div>' +
            '<div class="search-out" id="searchOut" role="status"></div>' +
            '<div class="panel-head" style="margin-top:18px"><h2>What you have found</h2></div>' +
            '<div class="notebook" id="notebook"></div>' +
          '</div>' +
          '<div class="panel">' +
            '<div class="panel-head"><h2>The locks</h2><span class="count" id="lockCount"></span></div>' +
            '<div class="locks" id="lockBtns"></div>' +
            '<div id="lockPanel"></div>' +
          '</div>' +
        '</div>' +
      '</section>';
  }

  function screenEnd() {
    return '' +
      '<section class="screen" id="scrEnd">' +
        '<div class="card" id="endCard"></div>' +
      '</section>';
  }

  function bindStatic() {
    el('startBtn').onclick = function () { begin(freshState()); };
    el('resumeBtn').onclick = function () {
      var s = load();
      if (s) begin(s, true); else begin(freshState());
    };
  }

  function show(id) {
    ['scrBrief', 'scrPlay', 'scrEnd'].forEach(function (s) {
      el(s).classList.toggle('active', s === id);
    });
  }

  // ---------- save / load ----------
  function save() {
    if (st && !st.done) {
      try { localStorage.setItem(SAVE_KEY, JSON.stringify(st)); } catch (e) {}
    }
  }
  function load() {
    try {
      var raw = localStorage.getItem(SAVE_KEY);
      if (!raw) return null;
      var s = JSON.parse(raw);
      if (!s || s.v !== SAVE_V || s.done) return null;
      if (!Array.isArray(s.order)) {
        s.order = shuffledIds();
        try { localStorage.setItem(SAVE_KEY, JSON.stringify(s)); } catch (e) {}
      }
      // A save from before ROOM-TIMES has no clock record: it resumes from nought rather than being thrown away
      // (SAVE_V unchanged), so that one game's played and lock times start at the resume.
      if (typeof s.played !== 'number') s.played = 0;
      if (!s.openAt || typeof s.openAt !== 'object') s.openAt = {};
      return s;
    } catch (e) { return null; }
  }
  function clearSave() { try { localStorage.removeItem(SAVE_KEY); } catch (e) {} }

  // ---------- the room ----------
  function renderRoom() {
    var searched = R.objects.filter(function (o) { return st.found[o.id]; }).length;
    el('searchCount').textContent = searched + ' of ' + R.objects.length + ' searched';
    el('objects').innerHTML = orderedObjects().map(function (o) {
      var done = st.found[o.id];
      var cls = 'obj' + (done ? ' done' : '');
      return '<button class="' + cls + '" data-obj="' + o.id + '">' +
        '<span class="obj-n">' + esc(o.name) + '</span>' +
        '<span class="obj-w">' + esc(done ? 'found something' : o.where) + '</span>' +
        '</button>';
    }).join('');
    Array.prototype.forEach.call(el('objects').querySelectorAll('[data-obj]'), function (b) {
      b.onclick = function () { searchObj(b.getAttribute('data-obj')); };
    });
    renderNotebook();
  }

  function searchObj(id) {
    var o = R.objects.filter(function (x) { return x.id === id; })[0];
    if (!o) return;
    st.found[o.id] = true;
    var out = el('searchOut');
    out.className = 'search-out show got';
    out.innerHTML = '<b>' + esc(o.name) + '</b>' + fill(o.clue || o.flavour || '');
    // Searching sends no event: question_answered is a lock attempt only, numbered 1 to 3 (Jon, 11 Oct
    // 2026, contract ESCAPE-ANALYTICS). Until then the first search of each object was logged as a
    // correct answer at question_index 0.
    renderRoom();
    save();
  }

  function renderNotebook() {
    var clues = orderedObjects().filter(function (o) { return st.found[o.id] && (o.clue || o.flavour); });
    el('notebook').innerHTML = clues.length
      ? clues.map(function (o) {
          return '<div class="clue"><span class="clue-src">' + esc(o.name) + '</span>' + fill(o.clue || o.flavour) + '</div>';
        }).join('')
      : '<p class="empty-note">Nothing yet. Search the room &mdash; the notes do not say which lock they are for.</p>';
  }

  // ---------- locks ----------
  function renderLockBtns() {
    var opened = R.locks.filter(function (l) { return st.open[l.id]; }).length;
    el('lockCount').textContent = opened + ' of ' + R.locks.length + ' open';
    el('lockBtns').innerHTML = R.locks.map(function (l, i) {
      var cls = 'lockbtn' + (st.open[l.id] ? ' open' : '') + (activeLock === i ? ' sel' : '');
      return '<button class="' + cls + '" data-lock="' + i + '">' + (st.open[l.id] ? '&#10003; ' : '') + esc(l.name) + '</button>';
    }).join('');
    Array.prototype.forEach.call(el('lockBtns').querySelectorAll('[data-lock]'), function (b) {
      b.onclick = function () { pickLock(Number(b.getAttribute('data-lock'))); };
    });
    el('pips').innerHTML = R.locks.map(function (l) {
      return '<div class="pip' + (st.open[l.id] ? ' done' : '') + '">' + (st.open[l.id] ? '&#10003;' : '&#183;') + '</div>';
    }).join('');
  }

  function pickLock(i) {
    activeLock = i;
    renderLockBtns();
    renderLockPanel();
    showLockPanel();
  }

  // On a phone the lock panel sits far below the buttons (contract DIAL-SCALE, 24 Oct 2026): bring it up so its
  // instrument is on screen the moment a lock opens. The panel's top (its art, if any, and the brief) goes just
  // under the sticky clock; if the instrument still falls below the fold, the brief's start goes there instead.
  function showLockPanel() {
    if (!window.matchMedia || !window.matchMedia('(max-width:860px)').matches) return;
    var hud = document.querySelector('.hud');
    var top = (hud ? hud.offsetHeight : 0) + 16;
    function to(node) {
      if (node) window.scrollTo(0, Math.max(0, node.getBoundingClientRect().top + window.pageYOffset - top));
    }
    var host = el('lockPanel'), ctl = host.querySelector('.instrument .dial, .instrument .keypad, .instrument input[type=range], .instrument .pair-grid');
    to(host.firstElementChild);
    if (ctl && ctl.getBoundingClientRect().top > window.innerHeight - 100) to(host.querySelector('.lock-brief'));
  }

  function renderLockPanel() {
    var host = el('lockPanel');
    if (activeLock === null) {
      host.innerHTML = '<p class="pick-prompt">Pick a lock to look at it.</p>';
      return;
    }
    var l = R.locks[activeLock];
    var open = !!st.open[l.id];
    host.innerHTML = setTag(l) +
      (l.art ? '<div class="artframe"><img onerror="mfgArtFallback(this)" src="' + ART + l.art +
               '.webp" alt="' + esc(l.artAlt) + '" loading="lazy"></div>' : '') +
      '<div class="lock-brief">' + fill(l.brief) + '</div>' +
      '<div class="feedback" id="fb" role="status"></div>' +
      (open ? openedBody(l) : instrumentBody(l)) +
      (open ? '' : hintsBody(l));
    if (!open) wireInstrument(l);
  }

  // "Set C": which of the lock's number sets was drawn (rating.js owns the letters). Shown only when the lock
  // has two or more sets, open or not, and derived from st.vars each time, so it needs no save field.
  function setTag(l) {
    var M = window.MaffsEscapeRating, n = (l.variants || []).length;
    if (!M || !M.setCode || n < 2) return '';
    var c = M.setCode(Math.min((st && st.vars && st.vars[l.id]) || 0, n - 1));
    return c ? '<div class="set-code">Set ' + c + '</div>' : '';
  }

  function openedBody(l) {
    return '<div class="feedback good show"><b>Open.</b>' + fill(l.onOpen) + '</div>' +
      '<div class="lock-brief"><b>How it went:</b> ' + fill(l.solve) + '</div>';
  }

  // ---------- instruments ----------
  function instrumentBody(l) {
    var ins = l.instrument;
    var body;
    if (ins.kind === 'keypad') body = keypadHTML(l, ins);
    else if (ins.kind === 'pair') body = pairHTML(l, ins);
    else body = singleHTML(l, ins, '');
    return '<div class="instrument">' +
      '<div class="instrument-label">' + esc(ins.label) + '</div>' + body +
      '</div>' +
      '<div class="btn-row"><button class="btn" id="setBtn">' + esc(ins.verb || 'Set it') + '</button></div>';
  }

  function singleHTML(l, ins, suffix) {
    var id = 'ctl' + suffix;
    var start = ins.start !== undefined ? ins.start : ins.min;
    pending[l.id + suffix] = start;
    var dial = ins.kind === 'dial'
      ? '<div class="dial-wrap">' + dialSVG(id, ins) + '</div><p class="dial-hint">Drag the needle, or use the slider &mdash; both set the same value.</p>'
      : '';
    return dial +
      '<div class="readout" id="ro' + suffix + '" aria-hidden="true">' + dp(start, ins.decimals) +
        (ins.unit ? '<span class="unit">' + esc(ins.unit) + '</span>' : '') + '</div>' +
      '<input type="range" id="' + id + '" min="' + ins.min + '" max="' + ins.max + '" step="' + ins.step +
        '" value="' + start + '" aria-label="' + esc(ins.label) + (ins.unit ? ' in ' + esc(ins.unit) : '') + '">' +
      '<div class="range-row"><span>' + dp(ins.min, ins.decimals) + '</span><span>' + dp(ins.max, ins.decimals) + '</span></div>' +
      '<div class="fallback">' +
        '<label for="num' + suffix + '">Or type the setting</label>' +
        '<div class="fallback-row">' +
          '<input class="numin" type="number" id="num' + suffix + '" min="' + ins.min + '" max="' + ins.max +
            '" step="' + ins.step + '" value="' + dp(start, ins.decimals) + '">' +
          '<span class="count">' + esc(ins.unit || '') + '</span>' +
        '</div>' +
      '</div>';
  }

  function pairHTML(l, ins) {
    return '<div class="pair-grid">' +
      '<div><div class="instrument-label">' + esc(ins.a.label) + '</div>' + singleHTML(l, ins.a, 'A') + '</div>' +
      '<div><div class="instrument-label">' + esc(ins.b.label) + '</div>' + singleHTML(l, ins.b, 'B') + '</div>' +
      '</div>';
  }

  // A keypad is fixed-length (`digits: N`: exactly N digits, empty slots shown, 060 for 60) or, with
  // `maxDigits: N` instead (contract KEYPAD-VARIABLE, 10 Oct 2026), "up to N digits, Set to submit": the
  // display shows only what has been typed, Set submits 1 to N digits (nothing typed does nothing), and a
  // leading zero is never kept. A keypad with `digits` behaves exactly as it did before maxDigits existed.
  function keyLen(ins) { return ins.maxDigits || ins.digits; }

  // A keypad may also carry `format: 'coordinates'` (contract COORD-KEYPAD, 17 Oct 2026; with `digits: 2` only): a
  // display-only format. The display reads "( – , – )", then "( 3 , – )", then "( 3 , 7 )"; the typed value, the
  // stored value, Set and the check are still the two digits. The typed fallback also takes "(3, 7)" and "3,7"
  // (its existing non-digit stripping), so its box is wider. A keypad without `format` is unchanged.
  function isCoords(ins) { return ins.format === 'coordinates'; }
  function coordsText(c) {
    function slot(i) { return i < c.length ? c[i] : '<span class="blank">&ndash;</span>'; }
    return '( ' + slot(0) + ' , ' + slot(1) + ' )';
  }

  // The one rule the keys and the typed fallback share in maxDigits mode: digits only, no leading zero, at most N.
  function upTo(ins, c) {
    return c.replace(/[^0-9]/g, '').replace(/^0+(?=\d)/, '').slice(0, ins.maxDigits);
  }

  function keypadHTML(l, ins) {
    pending[l.id] = '';
    var keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'clr', '0', 'del'];
    return '<div class="code-display" id="codeDisp" aria-live="polite"></div>' +
      '<div class="keypad">' + keys.map(function (k) {
        if (k === 'clr') return '<button class="wide" data-key="clr" aria-label="Clear">CLR</button>';
        if (k === 'del') return '<button class="wide" data-key="del" aria-label="Delete last digit">DEL</button>';
        return '<button data-key="' + k + '">' + k + '</button>';
      }).join('') + '</div>' +
      '<div class="fallback">' +
        '<label for="numK">Or type the ' + (isCoords(ins) ? 'coordinates' : 'code') + '</label>' +
        '<div class="fallback-row">' +
          '<input class="numin" type="text" inputmode="numeric" id="numK" maxlength="' + (isCoords(ins) ? 12 : keyLen(ins)) + '" value="">' +
          '<span class="count">' + (ins.maxDigits ? 'up to ' + ins.maxDigits : ins.digits) + ' digits</span>' +
        '</div>' +
      '</div>';
  }

  // The dial scale (contract DIAL-SCALE, 24 Oct 2026): every tick and label is drawn from the instrument's own
  // min/max/step/sweep, at dialAngle(ins, value), so a value sits exactly on its tick and the dead quarter of a
  // 270-degree dial is blank. Minor ticks fall on multiples of an interval t that is itself a multiple of the step
  // (anchored at zero, so 0-100 ticks at 0, 5, 10 ...), plus the two ends; t is the first of 1, 2, 5, 10 ... steps
  // that gives 8 to 40 ticks. Labels fall on a major interval m (a multiple of t) plus the two ends, the smallest m
  // that gives at most 11 labels no closer than 24 degrees of dial.
  var DIAL_K = [1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000];
  var DIAL_NICE = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
  function dialPlan(ins) {
    var d = ins.decimals || 0, step = ins.step, n = Math.round((ins.max - ins.min) / step);
    function val(i) { return Number((ins.min + i * step).toFixed(d + 3)); }
    function on(v, w) { var q = v / w; return Math.abs(q - Math.round(q)) < 1e-9; }
    function pick(w) {                       // grid indices that sit on a multiple of w, plus both ends
      var out = [];
      for (var i = 0; i <= n; i++) if (i === 0 || i === n || on(val(i), w)) out.push(i);
      return out;
    }
    var k, t = step, ticks = pick(t);
    for (k = 0; k < DIAL_K.length; k++) {
      var w = DIAL_K[k] * step, c = pick(w);
      t = w; ticks = c;
      if (c.length >= 8 && c.length <= 40) break;
      if (c.length < 8 && k === 0) break;     // a very short range keeps every step
    }
    var full = ins.sweep === 360;
    function ang(i) { return dialAngle(ins, val(i)); }
    var cands = [];
    DIAL_NICE.forEach(function (m) { if (m >= t && on(m, t)) cands.push(m); });
    DIAL_K.forEach(function (kk) { if (kk <= 20) cands.push(kk * t); });
    cands.sort(function (a, b) { return a - b; });
    // a degree dial prefers right angles (45, 90, 180) to its tick interval where its ticks allow
    if (isDegrees(ins)) cands = [45, 90, 180].filter(function (m) { return on(m, t); }).concat(cands);
    var labels = [0, n], seam = false;
    for (var ci = 0; ci < cands.length; ci++) {
      var idx = pick(cands[ci]);
      // a full circle has one top: its first and last ends share it, so they share one label
      var s = full && n > 0 && Math.abs(ang(n) - ang(0) - 360) < 1e-6;
      if (s) idx = idx.slice(0, -1);
      // a degree dial's minimum can sit within a label's width of the top, where the maximum (360) is: the top keeps 360
      if (isDegrees(ins) && !s && idx.length > 1 && 360 - (ang(idx[idx.length - 1]) - ang(idx[0])) < 24) idx = idx.slice(1);
      var ok = idx.length <= 11 && idx.length >= 4;
      for (var j = 1; ok && j < idx.length; j++) if (ang(idx[j]) - ang(idx[j - 1]) < 24) ok = false;
      if (ok && s && 360 - (ang(idx[idx.length - 1]) - ang(idx[0])) < 24) ok = false;
      if (ok) { labels = idx; seam = s; break; }
    }
    return { n: n, val: val, ang: ang, ticks: ticks, labels: labels, seam: seam, t: t };
  }

  function dialSVG(id, ins) {
    var P = dialPlan(ins), d = ins.decimals || 0, ticks = '', labels = '';
    function xy(deg, r) {
      var rad = (deg - 90) * Math.PI / 180;
      return [(90 + r * Math.cos(rad)).toFixed(1), (90 + r * Math.sin(rad)).toFixed(1)];
    }
    P.ticks.forEach(function (i) {
      if (P.seam && i === P.n) return;           // the top tick is drawn once
      var major = P.labels.indexOf(i) >= 0 || (P.seam && i === 0), a = P.ang(i);
      var p1 = xy(a, major ? 66 : 71), p2 = xy(a, 78);
      ticks += '<line class="tick' + (major ? ' major' : '') + '" data-v="' + P.val(i) + '" x1="' + p1[0] + '" y1="' + p1[1] +
        '" x2="' + p2[0] + '" y2="' + p2[1] + '"/>';
    });
    P.labels.forEach(function (i) {
      var p = xy(P.ang(i), 52), v = P.val(i);
      var text = (P.seam && i === 0) ? dp(v, d) + '/' + dp(ins.max, d) : dp(v, d);
      labels += '<text class="lbl" data-v="' + v + '" x="' + p[0] + '" y="' + p[1] + '" text-anchor="middle" dominant-baseline="central">' + text + '</text>';
    });
    return '<svg class="dial" id="dial_' + id + '" viewBox="0 0 180 180" aria-hidden="true">' +
      '<circle class="face" cx="90" cy="90" r="84"/>' + ticks +
      '<path class="wedge" id="wedge_' + id + '"></path>' +
      '<line class="needle" id="needle_' + id + '" x1="90" y1="90" x2="90" y2="22"/>' +
      '<circle class="boss" cx="90" cy="90" r="7"/>' + labels +      // numbers last: the needle never hides one
      '</svg>';
  }

  function wireInstrument(l) {
    var ins = l.instrument;
    if (ins.kind === 'keypad') { wireKeypad(l, ins); }
    else if (ins.kind === 'pair') { wireSingle(l, ins.a, 'A'); wireSingle(l, ins.b, 'B'); }
    else { wireSingle(l, ins, ''); }
    el('setBtn').onclick = function () { attempt(l); };
  }

  function wireSingle(l, ins, suffix) {
    var range = el('ctl' + suffix), num = el('num' + suffix), ro = el('ro' + suffix);

    function paint(v, fromNum) {
      pending[l.id + suffix] = v;
      ro.innerHTML = dp(v, ins.decimals) + (ins.unit ? '<span class="unit">' + esc(ins.unit) + '</span>' : '');
      if (range.value != v) range.value = v;
      if (!fromNum && num.value !== dp(v, ins.decimals)) num.value = dp(v, ins.decimals);
      if (ins.kind === 'dial') paintDial(ins, suffix, v);
    }

    range.oninput = function () { paint(Number(range.value), false); };
    num.oninput = function () {
      var v = Number(num.value);
      if (num.value === '' || isNaN(v)) { pending[l.id + suffix] = null; return; }
      v = Math.min(ins.max, Math.max(ins.min, v));
      paint(v, true);
    };
    if (ins.kind === 'dial') wireDial(l, ins, suffix, paint);
    paint(ins.start !== undefined ? ins.start : ins.min, false);
  }

  // A full-circle dial in degrees (`sweep: 360, unit: '°'`) points at its true angle: the value, 0 at the top, clockwise
  // (contract DIAL-MAPPING, 24 Oct 2026). Any other full-circle dial keeps the fraction of its range.
  function isDegrees(ins) { return ins.sweep === 360 && ins.unit === '°'; }

  function dialAngle(ins, v) {
    if (isDegrees(ins)) return v;
    // Full-circle instruments read their own angle; everything else
    // sweeps 270 degrees so the ends of the range are distinguishable.
    if (ins.sweep === 360) return (v - ins.min) / (ins.max - ins.min) * 360;
    return -135 + (v - ins.min) / (ins.max - ins.min) * 270;
  }

  function paintDial(ins, suffix, v) {
    var deg = dialAngle(ins, v), rad = (deg - 90) * Math.PI / 180;
    var n = el('needle_ctl' + suffix);
    if (!n) return;
    n.setAttribute('x2', (90 + 68 * Math.cos(rad)).toFixed(2));
    n.setAttribute('y2', (90 + 68 * Math.sin(rad)).toFixed(2));
    var w = el('wedge_ctl' + suffix);
    if (w) {
      if (!ins.wedge) { w.setAttribute('d', ''); return; }
      var end = (deg - 90) * Math.PI / 180, r = 68;
      var large = deg > 180 ? 1 : 0;
      if (deg >= 360) { w.setAttribute('d', 'M 90 ' + (90 - r) + ' A ' + r + ' ' + r + ' 0 1 1 90 ' + (90 + r) + ' A ' + r + ' ' + r + ' 0 1 1 90 ' + (90 - r) + ' Z'); return; }
      w.setAttribute('d', deg <= 0 ? '' :
        'M 90 90 L 90 ' + (90 - r) + ' A ' + r + ' ' + r + ' 0 ' + large + ' 1 ' +
        (90 + r * Math.cos(end)).toFixed(2) + ' ' + (90 + r * Math.sin(end)).toFixed(2) + ' Z');
    }
  }

  function wireDial(l, ins, suffix, paint) {
    var svg = el('dial_ctl' + suffix);
    if (!svg) return;
    var dragging = false;

    function fromPoint(e) {
      var b = svg.getBoundingClientRect();
      var x = e.clientX - (b.left + b.width / 2);
      var y = e.clientY - (b.top + b.height / 2);
      var deg = Math.atan2(y, x) * 180 / Math.PI + 90;   // 0 at the top, clockwise
      if (deg < 0) deg += 360;
      var raw;
      if (isDegrees(ins)) {
        raw = deg;                                        // the value is the angle; below the minimum clamps to it
      } else if (ins.sweep === 360) {
        raw = ins.min + deg / 360 * (ins.max - ins.min);
      } else {
        if (deg > 180) deg -= 360;                        // -180 .. 180: the dead quarter goes to the nearer end
        raw = ins.min + (Math.min(135, Math.max(-135, deg)) + 135) / 270 * (ins.max - ins.min);
      }
      var snapped = Math.round((raw - ins.min) / ins.step) * ins.step + ins.min;
      snapped = Math.min(ins.max, Math.max(ins.min, snapped));
      return Number(snapped.toFixed(ins.decimals || 0));
    }

    svg.style.cursor = 'grab';
    svg.addEventListener('pointerdown', function (e) {
      dragging = true; svg.setPointerCapture(e.pointerId); paint(fromPoint(e), false); e.preventDefault();
    });
    svg.addEventListener('pointermove', function (e) { if (dragging) paint(fromPoint(e), false); });
    svg.addEventListener('pointerup', function (e) { dragging = false; try { svg.releasePointerCapture(e.pointerId); } catch (x) {} });
    svg.addEventListener('pointercancel', function () { dragging = false; });
  }

  function wireKeypad(l, ins) {
    var disp = el('codeDisp'), num = el('numK');
    function paint() {
      var c = pending[l.id] || '';
      var out = '';
      if (ins.maxDigits) out = c;
      else if (isCoords(ins)) out = coordsText(c);
      else for (var i = 0; i < ins.digits; i++) out += i < c.length ? c[i] : '<span class="blank">&ndash;</span>';
      disp.innerHTML = out;
      // A coordinates box may hold "(3, 7)" for the digits "37": leave what was typed when its digits are the value.
      if ((isCoords(ins) ? num.value.replace(/[^0-9]/g, '').slice(0, ins.digits) : num.value) !== c) num.value = c;
    }
    Array.prototype.forEach.call(document.querySelectorAll('.keypad [data-key]'), function (b) {
      b.onclick = function () {
        var k = b.getAttribute('data-key'), c = pending[l.id] || '';
        if (k === 'clr') c = '';
        else if (k === 'del') c = c.slice(0, -1);
        else if (ins.maxDigits) c = upTo(ins, c + k);
        else if (c.length < ins.digits) c += k;
        pending[l.id] = c;
        paint();
      };
    });
    num.oninput = function () {
      pending[l.id] = ins.maxDigits ? upTo(ins, num.value) : num.value.replace(/[^0-9]/g, '').slice(0, ins.digits);
      paint();
    };
    paint();
  }

  // ---------- attempts ----------
  function attempt(l) {
    var ins = l.instrument, ok, value;
    if (ins.kind === 'keypad') {
      value = pending[l.id] || '';
      if (ins.maxDigits && !value) return;
      if (!ins.maxDigits && value.length < ins.digits) { feedback('bad', 'Not enough digits.', 'The keypad wants all ' + ins.digits + ' of them.'); return; }
      ok = Number(value) === Number(answerOf(l));
    } else if (ins.kind === 'pair') {
      var a = pending[l.id + 'A'], b = pending[l.id + 'B'];
      value = a + ' / ' + b;
      var ans = answerOf(l);
      ok = sameValue(a, ans[0], ins.a.decimals) && sameValue(b, ans[1], ins.b.decimals);
    } else {
      value = pending[l.id + ''];
      ok = sameValue(value, answerOf(l), ins.decimals);
    }

    if (ok) {
      st.open[l.id] = true;
      st.openAt[l.id] = st.played;
      track('question_answered', { correct: true, question_index: R.locks.indexOf(l) + 1, question_id: l.id, detail: l.id });
      renderLockBtns();
      renderLockPanel();
      save();
      if (R.locks.every(function (x) { return st.open[x.id]; })) setTimeout(function () { finish(true); }, 900);
      return;
    }

    st.wrongs++;
    st.left -= PENALTY;
    track('question_answered', { correct: false, question_index: R.locks.indexOf(l) + 1, question_id: l.id, detail: l.id });
    flashPenalty();
    paintClock();
    save();

    var other = null;
    if (isMisconception(l, value)) {
      feedback('near', fill(l.missTitle || 'That is the mistake the room is waiting for.'), fill(l.missSays), !!l.missArt);
    } else if ((other = otherMiss(l, value))) {
      feedback('near', fill(other.title || 'That is the mistake the room is waiting for.'), fill(other.says), !!l.missArt);
    } else {
      var wl = wrongLine();
      feedback('bad', fill(wl.head), fill(wl.body));
    }
    if (st.left <= 0) finish(false);
  }

  // The wrong-entry line escalates with the number of wrong settings made in
  // this play, not with which lock was attempted -- locks are solved in any
  // order, so the escalation belongs to the room. st.wrongs has already been
  // incremented by the time this runs, so index 0 is the first mistake. Past
  // the end of the array the last line repeats for the rest of the game: both
  // written rooms depend on that, the terminal line repeating being the joke.
  //
  // A room with no wrongLines gets the original fixed string unchanged, which
  // is what the six unconverted rooms run on.
  //
  // DECIDED 2026-09-08, so it reads as a decision rather than an oversight: a
  // misconception hit consumes an index without printing a line. The escalation
  // is the cost of getting things wrong, and a misconception is getting
  // something wrong -- the player was handed a better and more specific
  // response instead. The lines are texture, not plot; a skipped beat is one
  // nobody can perceive, because the player has no idea what they did not hear.
  // Keeping a separate count would mean new state and a SAVE_V bump, which
  // invalidates every in-progress save to buy an improvement no player can see.
  function wrongLine() {
    var lines = R.wrongLines;
    if (!lines || !lines.length) {
      return { head: 'Nothing moves.',
               body: 'That is not the setting. ' + PENALTY + ' seconds gone.' };
    }
    var e = lines[Math.max(0, Math.min(st.wrongs - 1, lines.length - 1))];
    return typeof e === 'string' ? { head: 'Nothing moves.', body: e } : e;
  }

  function isMisconception(l, value) { return isSetting(l, value, missOf(l)); }
  // The first entry of the lock's `misses` whose value is the setting made, or null.
  function otherMiss(l, value) {
    var list = missesOf(l);
    for (var i = 0; i < list.length; i++) if (list[i] && isSetting(l, value, list[i].value)) return list[i];
    return null;
  }
  function isSetting(l, value, m) {
    if (m === undefined || m === null) return false;
    if (l.instrument.kind === 'keypad') return String(Number(value)) === String(Number(m));
    if (l.instrument.kind === 'pair') {
      return sameValue(pending[l.id + 'A'], m[0], l.instrument.a.decimals) &&
             sameValue(pending[l.id + 'B'], m[1], l.instrument.b.decimals);
    }
    return sameValue(value, m, l.instrument.decimals);
  }

  // `head` and `body` are both authored prose and may carry markup — a lock's
  // missTitle earns its emphasis (&pound;1728, "1.2 is <i>when</i>").
  function feedback(kind, head, body, withArt) {
    var f = el('fb');
    if (!f) return;
    f.className = 'feedback show ' + kind;
    f.innerHTML = '<b>' + head + '</b>' + body +
      (withArt && HAS_ART ? '<div class="failthumb"><img onerror="mfgArtFallback(this)" src="' + ART + R.art + '-fail.webp" alt="' + esc(R.failAlt) + '" loading="lazy"></div>' : '');
  }

  function flashPenalty() {
    var p = el('penaltyFlash');
    p.textContent = '−' + PENALTY + ' seconds';
    p.classList.add('show');
    setTimeout(function () { p.classList.remove('show'); }, 1100);
  }

  // ---------- hints ----------
  function hintsBody(l) {
    var used = st.hints[l.id] || 0;
    var names = ['Nudge', 'Method', 'Answer'];
    var out = '<div class="hints">';
    for (var i = 0; i < used && i < l.hints.length; i++) {
      out += '<div class="hint"><span class="hint-k">' + names[i] + '</span>' + fill(l.hints[i]) + '</div>';
    }
    if (used < l.hints.length) {
      out += '<button class="btn ghost small" id="hintBtn">' +
        (used === 0 ? 'Stuck? Take a nudge' : 'Still stuck &mdash; ' + names[used].toLowerCase()) +
        '</button> <span class="count">free, but the teacher page lists them</span>';
    } else {
      out += '<p class="empty-note">That is every hint for this lock.</p>';
    }
    return out + '</div>';
  }

  function takeHint() {
    var l = R.locks[activeLock];
    st.hints[l.id] = (st.hints[l.id] || 0) + 1;
    track('hint_used', { question_index: activeLock + 1, detail: l.id + ':' + st.hints[l.id] });
    save();
    renderLockPanel();
  }

  // Hint button is rebuilt on every render, so bind by delegation.
  document.addEventListener('click', function (e) {
    if (e.target && e.target.id === 'hintBtn') takeHint();
  });

  // ---------- clock ----------
  function paintClock() {
    var c = el('clock');
    c.textContent = mmss(st.left);
    c.classList.toggle('low', st.left <= 120);
  }
  // st.played counts the seconds the room's clock has actually run (one a tick); st.left also loses each
  // wrong setting's penalty, so the clock's time used minus st.played is the penalty time (canon §1.3).
  function tick() {
    st.played++;
    st.left--;
    paintClock();
    if (st.left % 10 === 0) save();
    if (st.left <= 0) finish(false);
  }

  // ---------- start / finish ----------
  function begin(state, resumed) {
    st = state;
    activeLock = null;
    show('scrPlay');
    renderRoom();
    renderLockBtns();
    renderLockPanel();
    paintClock();
    save();
    if (timerId) clearInterval(timerId);
    timerId = setInterval(tick, 1000);
    publishVars();
    track('game_started', { detail: resumed ? 'resumed' : 'fresh' });
    window._mfgAbandoned = true;
    if (!window._escUnload) {
      window._escUnload = true;
      window.addEventListener('beforeunload', function () {
        if (window._mfgAbandoned && window.mfg) {
          window.mfg('game_abandoned', { game_slug: R.slug, level: R.level });
        }
      });
    }
  }

  function finish(win) {
    if (st.done) return;
    st.done = win ? 'win' : 'fail';
    if (timerId) clearInterval(timerId);
    window._mfgAbandoned = false;
    clearSave();
    publishVars();

    var used = TOTAL - Math.max(0, st.left);
    var hintCount = 0;
    for (var k in st.hints) hintCount += st.hints[k];
    var opened = R.locks.filter(function (l) { return st.open[l.id]; }).length;

    track('game_completed', {
      score: opened, questions_answered: R.locks.length, questions_correct: opened,
      detail: (win ? 'escaped' : 'timeout') + ' wrongs:' + st.wrongs + ' hints:' + hintCount +
              ' used:' + used + ' played:' + st.played + ' locks:' +
              R.locks.map(function (l) { return st.openAt[l.id] === undefined ? '-' : st.openAt[l.id]; }).join(',')
    });

    el('endCard').innerHTML =
      '<h1><span class="sub">' + (win ? 'Out, with time to spare' : 'The clock beat you') + '</span>' + esc(R.title) + '</h1>' +
      (HAS_ART ? '<div class="artframe"><img onerror="mfgArtFallback(this)"' +
        (win && R.winAlt ? ' data-fallback="' + ART + R.art + '-scene.webp"' : '') +
        ' src="' + ART + R.art + (win ? (R.winAlt ? '-win' : '-scene') : '-fail') + '.webp" alt="' +
        esc(win ? (R.winAlt || R.sceneAlt) : R.failAlt) + '"></div>' : '') +
      (win ? '<div class="story">' + R.win + '</div>'
           : '<div class="stakes"><b>And so:</b> ' + R.stakes + '</div>') +
      '<div class="end-grid">' +
        '<div class="end-card"><div class="label">Locks opened</div><div class="value">' + opened + ' / ' + R.locks.length + '</div></div>' +
        '<div class="end-card"><div class="label">Time taken</div><div class="value">' + mmss(used) + '</div></div>' +
        '<div class="end-card"><div class="label">Wrong settings</div><div class="value">' + st.wrongs + '</div></div>' +
        '<div class="end-card"><div class="label">Hints taken</div><div class="value">' + hintCount + '</div></div>' +
      '</div>' +
      '<h2>What each lock wanted</h2>' +
      R.locks.map(function (l) {
        return '<div class="lock-brief"><b>' + esc(l.name) + '</b> &mdash; ' + fill(l.solve) + '</div>';
      }).join('') +
      '<div class="btn-row">' +
        '<button class="btn" id="againBtn">Play again</button>' +
        '<a class="btn ghost" href="../">Other rooms</a>' +
        '<a class="btn ghost" href="teacher.html" target="_blank" rel="noopener">Teacher page</a>' +
      '</div>' +
      '<p id="teacherInvite"></p>';
    // The teacher feedback line (schools/assets/teacher-invite.js) on the end card, after its buttons, for
    // both outcomes; mounted here because the card is rebuilt each time. Its game value is the room's
    // directory name: R.slug is 'escape-' + that name.
    if (window.MaffsInvite) window.MaffsInvite.mount(el('teacherInvite'), R.slug.replace(/^escape-/, ''));
    el('againBtn').onclick = function () { begin(freshState()); };
    show('scrEnd');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // ---------- accessibility toggle ----------
  window.toggleAa = function () {
    document.body.classList.toggle('accessible');
    document.querySelector('.a11y-toggle').classList.toggle('active');
  };

  // ---------- go ----------
  build();
  if (load()) el('resumeBtn').style.display = '';
})();
