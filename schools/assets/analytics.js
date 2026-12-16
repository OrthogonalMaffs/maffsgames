// ============================================================
//  MaffsGames Dual Analytics — GA4 + Google Sheets
// ============================================================
//  Include in every game via:
//    <script src="../../schools/assets/analytics.js"></script>
//
//  Usage:
//    mfg('game_started', { game_slug: 'fermi-lab', level: 'gcse' });
//    mfg('question_answered', { game_slug: 'fermi-lab', level: 'gcse', correct: true, question_index: 3 });
//
//  Sends to both GA4 (gtag) and Google Sheets (fetch POST).
//  Sheets endpoint URL set below — update after deploying Apps Script.

(function() {
  'use strict';

  // ── CONFIGURE ──
  // Replace with your deployed Apps Script Web App URL
  var ANALYTICS_ENDPOINT = 'https://script.google.com/macros/s/AKfycbzKUxT4TpL2kgFNFBzVEw0ALv3A7qHndNjgIdBoSedtl8T17O2KV7TLrtuVCrYmAkVR/exec';
  var SHEETS_ENABLED = true;

  // ── STATE ──
  window._mfgCompleted = false;   // set by game_completed, guards abandon
  window._mfgActive = false;      // true only between game_started and game_completed
  window._mfgAbandonSent = false; // abandon is once-per-session, not once-per-tab-away
  window._mfgLeaving = false;     // true only while the page is being left (beforeunload / pagehide)
  window._mfgQuestionIndex = 0;
  var _seq = 0;                   // monotonic, breaks ties when events race

  // ── GA4 TAG: loaded here, on the live site only (GA4-LIVE-ONLY, 12 Oct 2026) ──
  // Every page used to carry its own copy of the gtag snippet in <head>, with no hostname check, so a test run,
  // a local server or a preview sent a page view and a session to GA4 (the property showed 112 users at 800x600,
  // headless Chrome's default, with 2 s engagement and no key events). The tag now comes from this one shared
  // file, behind the same hostname gate as mfg() below, with the configuration the old snippet used.
  // dataLayer and gtag are defined before anything can call mfg(), so an early event is queued, not lost.
  var GA_ID = 'G-992JLHLP2D';
  var LIVE = location.hostname === 'maffsgames.co.uk' || location.hostname === 'www.maffsgames.co.uk';
  if (LIVE) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function() { window.dataLayer.push(arguments); };   // must push `arguments`, as Google's snippet does
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { send_page_view: true, storage: 'none', anonymize_ip: true });
    var _gtagScript = document.createElement('script');
    _gtagScript.async = true;
    _gtagScript.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    (document.head || document.documentElement).appendChild(_gtagScript);
  }

  // ── WHICH QUESTION (QUESTION-ID, Jon, 3 Nov 2026; canon §1.3) ──
  // question_index is a position in a shuffled round, not a question, so the data could not name a hard question.
  // A game may now say which question it asked, in one of two ways:
  //   question_id    its own stable id; sent as it is, cut to 40 characters
  //   question_text  the prompt as shown, from the game's own bank (never anything a student typed); sent as
  //                  question_id = "h" + the 8-hex-digit FNV-1a hash of its normalised text. The text is never sent.
  // Neither given: the event is unchanged. scripts/decode-question-ids.py turns an id back into its question;
  // it repeats questionHash() below exactly (NFC, whitespace runs to one space, trimmed, UTF-8, FNV-1a 32-bit).
  function questionHash(text) {
    var s = String(text);
    if (s.normalize) s = s.normalize('NFC');
    s = s.replace(/[ \t\n\r\f\v\u00a0]+/g, ' ').replace(/^ | $/g, '');
    var bytes;
    try { bytes = unescape(encodeURIComponent(s)); } catch (e) { return ''; }   // UTF-8; a lone surrogate sends no id
    var h = 0x811c9dc5;
    for (var i = 0; i < bytes.length; i++) {
      h ^= bytes.charCodeAt(i);
      h = Math.imul(h, 0x01000193);
    }
    return 'h' + ('0000000' + (h >>> 0).toString(16)).slice(-8);
  }

  // A copy of params with question_text removed and question_id set (or left out if no id can be made).
  function withQuestionId(params) {
    var out = {};
    for (var k in params) {
      if (Object.prototype.hasOwnProperty.call(params, k) && k !== 'question_text' && k !== 'question_id') out[k] = params[k];
    }
    var id = params.question_id != null ? String(params.question_id).slice(0, 40) : questionHash(params.question_text);
    if (id) out.question_id = id;
    return out;
  }
  window.mfgQuestionHash = questionHash;   // read by scripts/check-question-id.py, which compares it with the decoder's

  // ── IS THE Aa FONT ON (AA-USAGE, Jon, 22 Nov 2026; privacy page, "The data we collect") ──
  // game_started carries aa: true when the dyslexia-friendly font is on, false when the page has an Aa toggle and it
  // is off, and no aa at all on a page with no toggle (so it never counts as "off"). Read from the page as the
  // student sees it, the body class the toggle switches, never from storage. Games use three class names; a fourth
  // fails scripts/check-aa-flag.py, which also proves AA_TOGGLE finds every toggle on the site and nothing else.
  var AA_CLASSES = ['accessible', 'accessible-mode', 'dyslexia'];
  var AA_TOGGLE = '#a11yToggle, #aaBtn, .a11y-toggle';
  function aaState() {
    var b = document.body;
    if (!b || !document.querySelector(AA_TOGGLE)) return undefined;
    for (var i = 0; i < AA_CLASSES.length; i++) {
      if (b.classList.contains(AA_CLASSES[i])) return true;
    }
    return false;
  }

  // ── MAIN FUNCTION ──
  window.mfg = function(eventName, params) {
    params = params || {};

    // ── A right answer clears the calculator (CALC-CLEAR-ON-RIGHT; Jon, 20 Nov and 14 Dec 2026) ──
    // Every answer announces itself to the page, here, BEFORE the production gate below, so it fires locally and in
    // tests too. calculator.js listens: on correct it clears, so the next question starts on a blank display; a wrong
    // answer never clears. `more: true` says a later part of the SAME question is still to come (Growth and Decay's
    // sub-questions), so the working it needs stays; the question's last part, sent without it, clears. `more` is
    // read here and never sent anywhere: no new field is collected.
    if (eventName === 'question_answered') {
      var more = params.more === true;
      if (params.more !== undefined) { params = Object.assign({}, params); delete params.more; }
      try { window.dispatchEvent(new CustomEvent('maffs:answered', { detail: { correct: !!params.correct, more: more } })); } catch (e) {}
    }

    // ── Production only ──────────────────────────────────────────────
    // Local test runs (python -m http.server on 127.0.0.1) load this same
    // file and wrote straight into the production GA4 property and Events
    // sheet. serve-stubbed.py was the only defence and has been missed twice,
    // so the gate lives here, where every event already passes.
    var host = location.hostname;
    if (host !== 'maffsgames.co.uk' && host !== 'www.maffsgames.co.uk') return;

    // ── Abandon hygiene ──────────────────────────────────────────────
    // Games register their own visibilitychange/beforeunload handlers on top
    // of the one below, so a single tab-away can fire this two or three times.
    // mfg() is the only shared choke point, so the rules live here rather than
    // in 94 game files. Drop the event outright when it is not real:
    //   - the page is not being left: a tab or app switch that comes back is not an abandon
    //     (Jon, 11 Oct 2026, contract ESCAPE-ANALYTICS; canon §1.3). Many games still call this
    //     from their own visibilitychange handlers; this is where those calls stop.
    //   - no game ever started (portal page, or player left before pressing Start)
    //   - the game was already completed
    //   - an abandon was already recorded for this session
    if (eventName === 'game_abandoned') {
      if (!window._mfgLeaving || !window._mfgActive || window._mfgCompleted || window._mfgAbandonSent) return;
      window._mfgAbandonSent = true;
      window._mfgActive = false;
      // Backfill context if the caller omitted it
      if (!params.game_slug) params.game_slug = window._mfgSlug || '';
      if (!params.level) params.level = window._mfgLevel || '';
      if (!params.question_index) params.question_index = window._mfgQuestionIndex || 0;
      // Time to quit (QUIT-TIME, Jon, 21 Nov 2026): whole seconds since this visit's real start, so the
      // Dashboard can tell a bounce from a student stuck on a question. Set here, the one point every abandon
      // passes through, never in a game file. No start known: left unset, never 0.
      if (params.elapsed_s == null && typeof window._mfgStartMs === 'number') {
        params.elapsed_s = Math.round((Date.now() - window._mfgStartMs) / 1000);
      }
    }

    // ── Browsing is not starting ─────────────────────────────────────
    // Some games (e.g. estimation-golf) call startGame() straight from their
    // level buttons, so clicking through tiers logs a start per click and
    // craters the completion rate. Re-starting the SAME game with nothing
    // played in between is a switch or a restart, not a new session.
    // The slug check matters: a start for a different game is always real.
    if (eventName === 'game_started' && window._mfgActive &&
        !window._mfgQuestionIndex &&
        (params.game_slug || '') === (window._mfgSlug || '')) {
      eventName = (params.level || '') !== (window._mfgLevel || '')
        ? 'level_selected'
        : 'game_restarted';
    }

    // Aa: on a real start only (a start renamed above is not one), before both sends, so GA4 and the Sheet agree.
    if (eventName === 'game_started') {
      var aa = aaState();
      if (aa !== undefined) params = Object.assign({}, params, { aa: aa });
    }

    // First answer (FIRST-ANSWER, Jon, 4 Dec 2026): a run is "tried" once a question is answered, not when the page
    // shows a board or Start is pressed. The first question_answered of each run carries first_answer: true, set here
    // before both sends so GA4 and the Sheet agree, and on no other event or later answer. A run is what the abandon
    // rules already track: it begins at a real game_started (eventName is final here, so a start renamed above to
    // level_selected or game_restarted is not one and keeps the record) and the record is cleared where that start
    // resets the run, below. An escape room's resumed visit is a real start, so each visit's first answer is flagged.
    // An answer with no active run (none started, or after game_completed or an abandon) is not flagged.
    if (eventName === 'question_answered' && window._mfgActive && !window._mfgFirstAnswered) {
      params = Object.assign({}, params, { first_answer: true });
      window._mfgFirstAnswered = true;
    }

    // Which question: before both sends, so GA4 and the Sheet get the same question_id and neither gets the text.
    if (params.question_id != null || params.question_text != null) params = withQuestionId(params);

    // Send to GA4 (if gtag exists)
    if (typeof gtag === 'function') {
      gtag('event', eventName, params);
    }

    // Send to Google Sheets
    if (SHEETS_ENABLED && ANALYTICS_ENDPOINT) {
      // Events are fire-and-forget over the network and regularly arrive out of
      // order, but the sheet timestamps on arrival — so a completion can land
      // before the answer that caused it. Stamp the event client-side and carry
      // a sequence number so true order is always recoverable by sorting.
      var payload = Object.assign({
        event: eventName,
        client_ts: new Date().toISOString(),
        seq: ++_seq
      }, params);
      try {
        // Use sendBeacon for abandon events (more reliable on page close)
        if (eventName === 'game_abandoned' && navigator.sendBeacon) {
          navigator.sendBeacon(ANALYTICS_ENDPOINT, JSON.stringify(payload));
        } else {
          fetch(ANALYTICS_ENDPOINT, {
            method: 'POST',
            mode: 'no-cors',
            body: JSON.stringify(payload),
            keepalive: true  // survives page navigation
          }).catch(function() {}); // silent fail — analytics should never break the game
        }
      } catch (e) {
        // Silent fail
      }
    }

    // Auto-capture slug/level from game_started for abandon tracking
    // eventName is final here: a switch or re-click was renamed by "Browsing is not starting" above, so only a
    // real new start (an escape room's resumed visit included) sets the clock that elapsed_s counts from.
    if (eventName === 'game_started') {
      window._mfgStartMs = Date.now();
      window._mfgSlug = params.game_slug || '';
      window._mfgLevel = params.level || '';
      window._mfgCompleted = false;
      window._mfgActive = true;
      window._mfgAbandonSent = false;
      window._mfgQuestionIndex = 0;
      window._mfgFirstAnswered = false;   // FIRST-ANSWER: this run's first answer is still to come
    }

    // Track level on a switch too, so a later abandon reports the right tier
    if (eventName === 'level_selected' && params.level) {
      window._mfgLevel = params.level;
    }

    // Track question index for abandon context
    if (eventName === 'question_answered' && params.question_index) {
      window._mfgQuestionIndex = params.question_index;
    }

    // Track completion state for abandon guard
    if (eventName === 'game_completed') {
      window._mfgCompleted = true;
      window._mfgActive = false;
    }
  };

  // ── ABANDON TRACKING ──
  // An abandon is a started game whose page is left unfinished (Jon, 11 Oct 2026, contract
  // ESCAPE-ANALYTICS): pagehide, or beforeunload just before it, never a tab switch that comes back.
  // Until then this listened for visibilitychange, so every tab or app switch mid-game logged an
  // abandon, and a game later finished was counted both abandoned and completed. The cost, recorded
  // in canon §1.3: a phone tab put in the background and later killed by the OS sends nothing.
  // This file loads in the page head, so this beforeunload listener runs before any game's own,
  // and a game's beforeunload call to mfg('game_abandoned') finds _mfgLeaving already set.
  // The guards in mfg() decide whether this is a real abandon — do not duplicate those checks
  // here, or the two will drift apart.
  window.addEventListener('beforeunload', function() { window._mfgLeaving = true; });
  window.addEventListener('pagehide', function() {
    window._mfgLeaving = true;
    mfg('game_abandoned', {
      game_slug: window._mfgSlug || '',
      level: window._mfgLevel || '',
      question_index: window._mfgQuestionIndex || 0
    });
  });
  // Back from the back-forward cache: the page was not left after all.
  window.addEventListener('pageshow', function(e) { if (e.persisted) window._mfgLeaving = false; });

  // ── SECTION CLICKS (1 Oct 2026) ──
  // One listener for every labelled feature section, on any page that loads this file.
  // To track a section, label it in the markup; there is no per-section code:
  //   <div data-mfg-section="escape-rooms">                   the section
  //     <a data-mfg-item="hamster-heist" href="...">            each element to count
  //     <button data-mfg-item="show-all" aria-expanded="false">  a show/hide toggle
  //     <button data-mfg-item="csv-data" data-mfg-download>     a button that starts a download
  // A click on a labelled item fires section_clicked: section, item, position (1-based
  // among the section's labelled items) and action. A link is "open-link", or "download"
  // when it has a download attribute (DOWNLOAD-COUNTS, 20 Nov 2026: GA4's own file_download
  // is blocked by ad-blockers and many school networks, so the Sheet counts downloads here;
  // scripts/check-download-labels.py fails any download link left unlabelled); a toggle
  // (aria-expanded) is "toggle-open" and fires only when opening, as fact_expanded does.
  // Any other element with data-mfg-download (a button whose handler builds a file in the
  // browser, e.g. UghStats.download()) is "download" too (UGH-STATS-BUTTON-DOWNLOADS, 21 Nov
  // 2026). The temporary <a download> such a handler clicks carries no data-mfg-item and sits
  // outside every section, so it is never counted: one click, one event.
  // Capture phase, so the toggle is read before the page's own handler flips it.
  // Never preventDefault or delay: mfg() posts with keepalive, so the event survives
  // the navigation. The Sheet keeps a fixed column list, so the fields ride in columns
  // it already has: item -> game_slug, section -> filter_type, and
  // "v1|pos=N;action=X" -> filter_value (the portal's existing v1| format).
  // game_card_clicked and the fact_* events are separate and unchanged.
  document.addEventListener('click', function(e) {
    var el = e.target && e.target.closest ? e.target.closest('[data-mfg-item]') : null;
    if (!el) return;
    var sec = el.closest('[data-mfg-section]');
    if (!sec) return;
    var action;
    if (el.hasAttribute('aria-expanded')) {
      if (el.getAttribute('aria-expanded') === 'true') return;   // closing: not counted
      action = 'toggle-open';
    } else if (el.tagName === 'A' && el.getAttribute('href')) {
      action = el.hasAttribute('download') ? 'download' : 'open-link';
    } else if (el.tagName !== 'A' && el.hasAttribute('data-mfg-download')) {
      action = 'download';
    } else {
      return;
    }
    var items = sec.querySelectorAll('[data-mfg-item]');
    var position = Array.prototype.indexOf.call(items, el) + 1;
    var section = sec.getAttribute('data-mfg-section');
    var item = el.getAttribute('data-mfg-item');
    mfg('section_clicked', {
      section: section,
      item: item,
      position: position,
      action: action,
      game_slug: item,
      filter_type: section,
      filter_value: 'v1|pos=' + position + ';action=' + action
    });
  }, true);

})();
