/* ============================================================
   MaffsGames escape rooms — teacher page renderer
   ------------------------------------------------------------
   Reads the same room.js the game reads, so the answers and the
   hint ladder here can never drift from the ones on screen.

   Each lock draws one set of numbers per play, so this page has
   to show the set actually in play — not a fixed example. The
   game mirrors its draw into localStorage under
   mfg_escape_vars_<slug>; this page reads that, and listens for
   the storage event so that when the class hits "play again" in
   the other tab, these answers change with them.

   With no game on this device the page cannot know the set, so a lock
   with two or more sets gets no single answer: its figures are given
   per set, by the letter on the students' lock screen (rating.js).

   The page adds what the game has no use for: topic labels,
   per-lock timings, curriculum lines, which clue feeds which
   lock, and the whole library so a teacher can see the range.
   ============================================================ */
(function () {
  'use strict';
  var R = window.ROOM, T = window.TEACH || {};
  var meta = T.lockMeta || [];
  var VARS_KEY = 'mfg_escape_vars_' + R.slug;
  var live = null;      // {vars, at, done} from the game tab, or null

  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

  function readLive() {
    try {
      var raw = localStorage.getItem(VARS_KEY);
      live = raw ? JSON.parse(raw) : null;
    } catch (e) { live = null; }
  }

  // Set codes come from rating.js (one mapping for both pages). A lock with two or more sets has a code; a
  // single-set lock has none and is shown as before.
  function multi(l) { return (l.variants || []).length > 1; }
  function codeOf(i) { var M = window.MaffsEscapeRating; return M && M.setCode ? M.setCode(i) : ''; }
  // With no game on this device the page cannot know the set, so a multi-set lock never gets a single answer.
  function undecided(l) { return !live && multi(l); }
  var BY_SET = 'By set, see below';
  function tag(l) { return multi(l) && live ? ' (Set ' + codeOf(indexOf(l)) + ')' : ''; }

  function indexOf(l) {
    if (live && live.vars && live.vars[l.id] !== undefined) return live.vars[l.id];
    return 0;
  }
  function variantOf(l) { return (l.variants || [{}])[indexOf(l)] || {}; }

  function tokens() {
    var t = {};
    R.locks.forEach(function (l) {
      var v = variantOf(l);
      for (var k in v) t[(l.key || l.id) + '.' + k] = v[k];
    });
    return t;
  }
  // Tokens print through the shared rule in rating.js (TRUE-MINUS): a negative value shows U+2212. Display only.
  function fill(s) {
    if (s === null || s === undefined) return s;
    var t = tokens();
    return String(s).replace(/\{\{([\w.-]+)\}\}/g, function (m, key) {
      return t[key] !== undefined ? window.MaffsEscapeRating.formatToken(t[key]) : m;
    });
  }

  // The same rating as the start screen (rating.js); "Suits a top set" on a ★★★ teacher page only.
  // The room's credit and the shared invitation (rating.js, contract ROOM-CREDIT v2), when it has one.
  function creditNote() {
    var M = window.MaffsEscapeRating, c = M && M.credit ? M.credit(R) : '';
    return c ? '<p class="lede credit">' + c + '</p>' : '';
  }

  // A room's own notes for the teacher (R.teacherNotes, plain sentences), shown once under the banner.
  function notes() {
    var list = Array.isArray(R.teacherNotes) ? R.teacherNotes : [];
    return list.length ? '<div class="unlisted"><b>Good to know.</b> ' + list.map(esc).join(' ') + '</div>' : '';
  }

  function ratingLabel() {
    var M = window.MaffsEscapeRating, r = M && M.rating(R);
    if (!r) return '';
    // A labelled room (STARTER-LABEL): the label, "for <labelFor>", then the derived stars chip as for any room.
    var lead = R.label ? M.html(r, R) + (R.labelFor ? ', for ' + esc(R.labelFor) : '') + ' &middot; ' : '';
    return ' &middot; ' + lead + M.html(r) + (r.stars === 3 ? ' &middot; <span class="topset">Suits a top set</span>' : '');
  }

  // A keypad lock with `format: 'coordinates'` (COORD-KEYPAD) shows its two-digit value as (x, y).
  function coords(n, ins) {
    var s = String(n);
    while (s.length < ins.digits) s = '0' + s;
    return '(' + s.charAt(0) + ', ' + s.charAt(1) + ')';
  }

  function ansOf(l, v) {
    v = v || variantOf(l);
    var a = v.answer !== undefined ? v.answer : l.answer;
    if (Array.isArray(a)) return a.join(' and ');
    if (l.instrument.format === 'coordinates') return coords(a, l.instrument);
    return a + (l.instrument.unit ? ' ' + l.instrument.unit : '');
  }
  function missOf(l, v) {
    v = v || variantOf(l);
    var m = v.miss !== undefined ? v.miss : l.miss;
    if (m === undefined || m === null) return '&mdash;';
    return [m].concat(missesOf(l, v).map(function (x) { return x.value; })).map(function (x) {
      if (l.instrument.format === 'coordinates') return coords(x, l.instrument);
      return Array.isArray(x) ? x.join(' and ') : String(x);
    }).join(' or ');
  }
  // A lock's further misconceptions (engine.js `misses`, contract COMPASS-ROSE): a variant's list replaces the lock's.
  function missesOf(l, v) {
    var list = v.misses !== undefined ? v.misses : l.misses;
    return Array.isArray(list) ? list : [];
  }
  // Each further misconception's line once, in the order first listed, with the sets it belongs to.
  function otherMisses(l) {
    var seen = [], lib = l.variants && l.variants.length ? l.variants : [{}];
    lib.forEach(function (v, i) {
      missesOf(l, v).forEach(function (x) {
        var key = (x.title || '') + '|' + (x.says || '');
        var e = seen.filter(function (s) { return s.key === key; })[0];
        if (!e) seen.push(e = { key: key, says: x.says || '', sets: [], vals: [] });
        if (e.sets.indexOf(i) < 0) e.sets.push(i);
        if (i === indexOf(l)) e.vals.push(x.value);
      });
    });
    return seen;
  }

  function whenText() {
    if (!live) return null;
    var mins = Math.round((Date.now() - live.at) / 60000);
    if (live.done) return 'that game has finished';
    if (mins < 1) return 'started just now';
    return 'started ' + mins + ' minute' + (mins === 1 ? '' : 's') + ' ago';
  }

  function render() {
    var totalTime = meta.reduce(function (a, m) { return a + (m.minutes || 0); }, 0);
    var when = whenText();
    // The engine shows the failure picture beside a misconception only for a
    // lock that sets missArt, so the page only says so when one does.
    // A room with no `art` yet shows no failure picture at all (engine.js, HAS_ART).
    var midGameArt = !!R.art && R.locks.some(function (l) { return l.missArt; });

    var banner = live
      ? '<div class="unlisted" id="liveBox"><b>These are the numbers in play right now</b> &mdash; ' + when +
        ' on this device. Every answer, hint and worked solution below is the set the students are looking at. ' +
        'If they start again, this page updates itself.</div>'
      : '<div class="unlisted" id="liveBox"><b>No game running on this device.</b> Each lock draws its numbers ' +
        'fresh when a room is started, so this page cannot know which set a group has. Ask each group for the set ' +
        'letter at the top of its lock screen (&ldquo;Set C&rdquo;) and read that lock&rsquo;s row in the table ' +
        'below it. Open the room in another tab on this device and this page will follow the numbers in play instead.</div>';

    var html = '' +
      '<div class="card">' +
        '<h1><span class="sub">Teacher page' + ratingLabel() + '</span>' + esc(R.title) + '</h1>' +
        '<p class="lede">' + fill(R.brief) + '</p>' +
        creditNote() +
        banner +
        notes() +
        '<div class="unlisted"><b>At a glance.</b> ' + R.locks.length + ' locks, ' +
          (totalTime ? totalTime + ' minutes of puzzle for a group of three or four, ' : '') +
          'on a ' + R.minutes + '-minute clock. A wrong setting costs ' + (R.penalty || 45) + ' seconds. ' +
          'Hints are free and unlimited, three levels per lock, and every one taken is counted on the results ' +
          'screen. Each lock has a library of ' +
          R.locks.map(function (l) { return (l.variants || []).length; }).join('/') +
          ' number sets, so the room can be replayed without repeating itself.</div>' +

        '<h2>The locks</h2>' +
        '<div class="tt-scroll" tabindex="0" role="region" aria-label="The locks, with answers and wrong answers to expect"><table class="tt"><thead><tr><th>Lock</th><th>Topic</th><th>Instrument</th><th>Answer</th>' +
        '<th>Wrong answer to expect</th><th>Time</th></tr></thead><tbody>' +
        R.locks.map(function (l, i) {
          var m = meta[i] || {}, ins = l.instrument;
          var insDesc = ins.kind === 'keypad' ? (ins.maxDigits ? 'keypad, up to ' + ins.maxDigits + ' digits' : ins.digits + '-digit keypad')
            : ins.kind === 'pair' ? 'two dials'
            : ins.kind + ', ' + ins.min + '&ndash;' + ins.max + (ins.step !== 1 ? ' in ' + ins.step + 's' : '');
          return '<tr data-lock="' + esc(l.id) + '"><td><b>' + esc(l.name) + '</b><br><code>' + esc(l.id) + '</code></td>' +
            '<td>' + esc(m.topic || '') + '</td>' +
            '<td>' + insDesc + '</td>' +
            '<td class="ans">' + (undecided(l) ? BY_SET : ansOf(l) + tag(l)) + '</td>' +
            '<td class="wrongans">' + (undecided(l) ? BY_SET : missOf(l)) + '</td>' +
            '<td>' + (m.minutes ? m.minutes + ' min' : '&mdash;') + '</td></tr>';
        }).join('') +
        '</tbody></table></div>' +

        '<h2>Where the clues are, and what they say this time</h2>' +
        '<p class="lede">Students are told: Not every note will help you. Part of the puzzle is working out which ones do.</p>' +
        (live ? '' : '<p class="print-note">With no game on this device, a clue below shows each lock&rsquo;s Set A figures, as an example.</p>') +
        '<p class="lede">The room deliberately does not tell students which note belongs to which lock &mdash; that ' +
          'is the first real piece of thinking, and it is where the difficulty lives. This table is for you.</p>' +
        '<div class="tt-scroll" tabindex="0" role="region" aria-label="The objects in the room and what each one feeds"><table class="tt"><thead><tr><th>Object</th><th>Where</th><th>Feeds</th><th>What it says</th></tr></thead><tbody>' +
        R.objects.map(function (o) {
          var feeds = (T.clueMap && T.clueMap[o.id]) || (o.clue ? '' : 'nothing &mdash; a blank');
          return '<tr><td><b>' + esc(o.name) + '</b></td><td>' + esc(o.where) + '</td><td>' + feeds + '</td>' +
                 '<td>' + (o.clue ? fill(o.clue) : '<i>' + fill(o.flavour || '') + '</i>') + '</td></tr>';
        }).join('') +
        '</tbody></table></div>' +

        '<h2>Answers, method and the hint ladder</h2>' +
        R.locks.map(function (l, i) {
          var m = meta[i] || {};
          return '<div class="panel" data-lock="' + esc(l.id) + '" style="margin-bottom:14px">' +
            '<h3>' + esc(l.name) + ' &mdash; ' + (undecided(l) ? '<span class="ans">answer depends on the set</span>'
              : 'answer <span class="ans">' + ansOf(l) + tag(l) + '</span>') + '</h3>' +
            (undecided(l) ? '<p class="print-note">Worked for Set A, as an example. The method is the same for every set; the figures are in the table below.</p>' : '') +
            '<p style="margin-bottom:8px">' + fill(l.solve) + '</p>' +
            (m.curriculum ? '<p class="print-note">Curriculum: ' + m.curriculum + '</p>' : '') +
            '<p style="margin-top:10px"><b>The misconception it is built around</b> &mdash; ' +
              '<span class="wrongans">' + (undecided(l) ? 'for your set, see the table below' : missOf(l)) + '</span>. ' + fill(l.missSays || '') + '</p>' +
            otherMisses(l).map(function (e) {
              var here = undecided(l) ? 'for your set, see the table below'
                : e.vals.length ? e.vals.join(' or ') : 'not in this set';
              return '<p style="margin-top:10px"><b>A second misconception</b>' +
                (multi(l) ? ' (sets ' + e.sets.map(codeOf).join(', ') + ')' : '') + ' &mdash; ' +
                '<span class="wrongans">' + here + '</span>. ' + fill(e.says) + '</p>';
            }).join('') +
            '<p style="margin-top:10px"><b>Hint ladder</b>' + (undecided(l) ? ' (worked for Set A, as an example)' : '') + ' (students see these one at a time):</p>' +
            '<ol class="ladder">' + l.hints.map(function (h, k) {
              return '<li><b>' + ['Nudge', 'Method', 'Answer'][k] + ':</b> ' + fill(h) + '</li>';
            }).join('') + '</ol>' +
            (l.variants && l.variants.length > 1 ? libraryTable(l) : '') +
          '</div>';
        }).join('') +

        '<h2>If they run out of time</h2>' +
        '<div class="stakes">' + fill(R.stakes) + '</div>' +
        (midGameArt ? '<p class="lede">The failure picture is also shown mid-game, but only when a group enters the one specific ' +
          'wrong answer the room is built around. It is meant to be the funniest thing in the room, not a ' +
          'telling-off.</p>' : '') +

        (T.notes ? '<h2>Running it</h2>' + T.notes : '') +

        '<div class="btn-row">' +
          '<a class="btn" href="./">Play the room</a>' +
          '<a class="btn ghost" href="../">All escape rooms</a>' +
          '<button class="btn ghost" onclick="window.print()">Print</button>' +
        '</div>' +
      '</div>';

    document.getElementById('app').innerHTML = html;
  }

  // The whole library for one lock, with the set in play marked.
  function libraryTable(l) {
    var here = indexOf(l);
    return '<p style="margin-top:12px"><b>This lock’s library</b> — every set that can come up, by the letter on the lock screen:</p>' +
      '<div class="tt-scroll" tabindex="0" role="region" aria-label="This lock\u2019s library of number sets"><table class="tt"><thead><tr><th>Set</th><th>Answer</th><th>Wrong answer</th></tr></thead><tbody>' +
      l.variants.map(function (v, i) {
        var mark = live && i === here;
        return '<tr data-set="' + codeOf(i) + '"' + (mark ? ' style="outline:2px solid var(--accent);outline-offset:-2px"' : '') + '>' +
          '<td><b>' + codeOf(i) + '</b>' + (mark ? ' <b>&larr; in play</b>' : '') + '</td>' +
          '<td class="ans">' + ansOf(l, v) + '</td>' +
          '<td class="wrongans">' + missOf(l, v) + '</td></tr>';
      }).join('') +
      '</tbody></table></div>';
  }

  // ---- go, and keep up with the other tab ----
  readLive();
  render();
  document.title = R.title + ' — teacher page — MaffsGames';

  window.addEventListener('storage', function (e) {
    if (e.key === VARS_KEY) { readLive(); render(); }
  });

  window.toggleAa = function () {
    document.body.classList.toggle('accessible');
    document.querySelector('.a11y-toggle').classList.toggle('active');
  };
})();
