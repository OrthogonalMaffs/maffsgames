/* MaffsSpeak: the site's one read-aloud voice (MN-CORE PR 3, 17 Dec 2026; extracted unchanged from Sums in Disguise
   and Some Thingies, which kept identical copies).

   The rules, as they were:
   - Only a voice whose localService is true is ever used: it is made on the device, and nothing is sent or stored.
   - Preference: en-GB first, then any English, then any local voice.
   - The voice is picked again when the browser reports voiceschanged.
   - Speech is hushed on pagehide.
   - With no speechSynthesis, or no local voice, the speaker button is not shown.

   API (no dependencies):
     MaffsSpeak.init({button})  hides or shows the button by whether a voice exists, and keeps it right when voices arrive
     MaffsSpeak.available()     true when a local voice is picked
     MaffsSpeak.onChange(fn)    fn(available) is called when the answer to available() changes
     MaffsSpeak.say(text, opts) speaks text (cancelling anything already spoken); does nothing without a local voice.
                                opts is optional: {pitch, rate} set that utterance's pitch and rate (a character voice),
                                and {queue: true} adds it after what is being spoken instead of cancelling it.
                                {onEnd: fn} runs fn once when that line has been said, by a recording or the device
                                voice (BEAD-NUDGE, 20 Dec 2026); with nothing to say it runs on the next tick, and it
                                never runs for a line hushed or replaced before it finished.
                                With no opts the call is exactly as before.
     MaffsSpeak.hush()          stops speaking
     MaffsSpeak.speaking()      true while anything MaffsSpeak itself is saying or is about to say: a recording playing or
                                loading, a line waiting in the queue, a device-voice line it handed over and has not seen end,
                                or within 300 ms of a line being handed to either (BEAD-NUDGE-TIMING, 21 Dec 2026). It never
                                reads the browser's global speechSynthesis.speaking or pending (NUDGE-PHONE, 22 Dec 2026):
                                Chrome on Android leaves them true after the speech has ended. Every state it does own is
                                cleared by an event and, if the event never comes, by a timer: a recording by its duration
                                plus 1 s (20 s when the duration is not known), a device-voice line by a cap from its text
                                length (at most 15 s). An end event that arrives sooner than the line could have been said
                                (some engines report it before the voice has begun) is believed only once the engine says
                                it is idle or the cap has passed.
     ?voice-debug on a page's address shows a small line at the foot of the screen with speaking(), the recording, the queue,
                                the device-voice count and the engine's own flags, to see which one sticks. Nothing is sent or stored.
     MaffsSpeak.whenQuiet(ms, fn) runs fn once, when speaking() has been false for ms in a row, and returns a function
                                that cancels it. Anything said in the meantime starts the count again. It is how a page
                                waits "5 s after the speech" without relying on onEnd.

   Recorded files (VOICE-FILES, 19 Dec 2026), only for a page that passes init({manifest: url}):
     The manifest is {files: {mood: {exact text: file name}}}; the files sit beside it. They are plain files served with
     the page, so nothing is sent from the device. Once the manifest has loaded, available() is true.
     say(text, {mood}) plays that mood's file for the text; {parts: [..]} names files played one after another in place
     of one for the whole text. A missing or failed file uses the device voice for that line, silently. queue and hush
     apply to files as to speech. Without a manifest nothing here changes anything.
*/
(function (root) {
  'use strict';
  var synth = (typeof root.speechSynthesis === 'object' && root.speechSynthesis !== null && typeof root.SpeechSynthesisUtterance === 'function') ? root.speechSynthesis : null;
  var voice = null, button = null, listeners = [], started = false, last = false;

  function pickVoice() {
    voice = null;
    try {
      var all = synth.getVoices() || [], local = [];
      for (var i = 0; i < all.length; i++) if (all[i] && all[i].localService === true) local.push(all[i]);
      var pref = local.filter(function (v) { return /^en[-_]GB/i.test(v.lang || ''); })
        .concat(local.filter(function (v) { return /^en/i.test(v.lang || ''); }), local);
      voice = pref[0] || null;
    } catch (e) { voice = null; }
    if (button) button.hidden = !voice && !files;
    announce();
  }

  var files = null, base = '', player = null, pending = [], playing = false, turn = 0, grace = 0, clipTimer = null;
  var devBusy = 0, devUntil = 0;    // device-voice lines handed over and not yet over, and the latest time any may still be speaking
  function now() { return root.Date.now(); }
  function rateOf(opts) { return (opts && typeof opts.rate === 'number' && opts.rate > 0.3) ? opts.rate : 1; }
  // How long a line may take at most (a cap against an engine that never ends it), and how soon it could not have ended.
  function capMs(text, opts) { return Math.min(15000, Math.round((6000 + String(text).length * 100) / rateOf(opts))); }
  function floorMs(text, opts) { return Math.round(String(text).length * 35 / rateOf(opts)); }
  function stopClipTimer() { if (clipTimer !== null) { root.clearTimeout(clipTimer); clipTimer = null; } }
  // A line has just been handed over: the engine may not report speaking() for a moment, so count it as under way.
  function handed() { grace = now() + 300; }

  function hush() {
    turn++; pending = []; playing = false; devBusy = 0; devUntil = 0; stopClipTimer();
    try { if (player) player.pause(); } catch (e) {}
    try { if (synth) synth.cancel(); } catch (e2) {}
  }

  function announce() {
    var now = !!voice || !!files;
    if (now !== last) {
      last = now;
      for (var j = 0; j < listeners.length; j++) { try { listeners[j](now); } catch (e) {} }
    }
  }

  function load(url) {
    if (typeof root.XMLHttpRequest !== 'function' || typeof root.Audio !== 'function') return;
    try {
      var x = new root.XMLHttpRequest();
      x.open('GET', url);
      x.onload = function () {
        var m = null;
        try { if (x.status === 200) m = JSON.parse(x.responseText); } catch (e) {}
        if (!m || !m.files) return;
        files = m.files;
        base = url.slice(0, url.lastIndexOf('/') + 1);
        player = new root.Audio();
        announce();
      };
      x.send();
    } catch (e) {}
  }

  // One line, by the device voice; done() runs when it has been said (at once when there is no voice).
  function device(text, opts, done) {
    if (!synth || !voice || voice.localService !== true) { if (done) done(); return; }
    var u = new root.SpeechSynthesisUtterance(text);
    u.voice = voice;
    u.lang = voice.lang;
    if (opts && typeof opts.pitch === 'number') u.pitch = opts.pitch;
    if (opts && typeof opts.rate === 'number') u.rate = opts.rate;
    // This line is MaffsSpeak's own work until it is over: counted by speaking(), released by its end or error, or by its cap.
    var t0 = now(), cap = capMs(text, opts), least = floorMs(text, opts), mine = turn, over = false;
    devBusy++;
    devUntil = Math.max(devUntil, t0) + cap;
    var release = function () { if (over) return; over = true; if (mine === turn && devBusy > 0) devBusy--; if (done) done(); };
    // Some engines (Android Chrome among them) report the end before the voice has finished, or begun. An end that comes sooner
    // than the line could have been said is believed only when the engine says it is idle (and nothing is queued behind this
    // line), or when the cap has passed; a later end is believed as it is, whatever the engine's flags say.
    var early = null;
    var settle = function () {
      if (over) return;
      if (early === null) early = (now() - t0) < least;    // judged once, when the end is first reported
      var busy = false;
      try { busy = !!(synth.speaking && !synth.pending); } catch (e) {}
      if (early && busy && now() - t0 < cap) { root.setTimeout(settle, 100); return; }
      release();
    };
    u.onend = settle;
    u.onerror = release;
    // An engine that never reports the end at all: the cap ends the line.
    root.setTimeout(function () { if (mine === turn) release(); }, cap + 200);
    handed();
    synth.speak(u);
  }

  function next() {
    var job = pending.shift();
    if (!job) { playing = false; return; }
    playing = true;
    var mine = turn, settled = false;
    function over() { if (mine !== turn) return; if (job.onEnd) job.onEnd(); next(); }
    function done() { if (mine === turn && !settled) { settled = true; stopClipTimer(); over(); } }
    function failed() { if (mine === turn && !settled) { settled = true; stopClipTimer(); device(job.text, job.opts, over); } }
    // A recording that never reports its end must not hold playing for ever: its duration plus 1 s ends it (20 s when the
    // duration is not known yet; the browser's loadedmetadata sets it again).
    function watch() {
      if (mine !== turn || settled) return;
      stopClipTimer();
      var d = player.duration;
      clipTimer = root.setTimeout(done, (typeof d === 'number' && isFinite(d) && d > 0) ? Math.round(d * 1000) + 1000 : 20000);
    }
    if (!job.file) { failed(); return; }
    player.onended = done;
    player.onpause = function () { if (!player.ended) done(); };   // a pause not made by hush: the browser stopped it. At the end, pause comes first: ended follows.
    player.onerror = failed;
    player.onloadedmetadata = watch;
    player.src = base + job.file;
    var p = player.play();
    if (p && p.catch) p.catch(failed);
    watch();
  }

  function record(text, opts) {
    var by = files[(opts && opts.mood) || ''] || {};
    var parts = (opts && opts.parts) || [text];
    var all = parts.every(function (t) { return Object.prototype.hasOwnProperty.call(by, t); });
    var onEnd = (opts && typeof opts.onEnd === 'function') ? opts.onEnd : null;
    handed();
    if (all) parts.forEach(function (t, i) { pending.push({ text: t, opts: opts, file: by[t], onEnd: i === parts.length - 1 ? onEnd : null }); });
    else pending.push({ text: text, opts: opts, file: null, onEnd: onEnd });
    if (!playing) next();
  }

  function say(text, opts) {
    var onEnd = (opts && typeof opts.onEnd === 'function') ? opts.onEnd : null;
    var queue = !!(opts && opts.queue === true);
    // Nothing will be spoken (no text, or no voice and no recordings): onEnd still runs, on the next tick.
    if (!text || (!files && (!synth || !voice || voice.localService !== true))) {
      if (onEnd) root.setTimeout(onEnd, 0);
      return;
    }
    if (!queue) hush();
    if (files) { record(text, opts); return; }
    var mine = turn;
    device(text, opts, onEnd ? function () { if (mine === turn) onEnd(); } : null);
  }

  function speaking() {
    if (playing || pending.length) return true;
    if (devBusy > 0 && now() < devUntil) return true;
    return now() < grace;
  }

  function whenQuiet(ms, fn) {
    var since = speaking() ? null : now(), id = null;
    id = root.setInterval(function () {
      if (speaking()) { since = null; return; }
      if (since === null) { since = now(); return; }
      if (now() - since >= ms) { root.clearInterval(id); id = null; fn(); }
    }, 100);
    return function () { if (id !== null) { root.clearInterval(id); id = null; } };
  }

  // ?voice-debug: one line of the voice state at the foot of the screen. Nothing is sent or stored.
  function debugLine() {
    var q = ''; try { q = String(root.location.search || ''); } catch (e) {}
    if (!/[?&]voice-debug(=|&|$)/.test(q)) return;
    var el = null;
    root.setInterval(function () {
      var doc = root.document;
      if (!el) {
        if (!doc || !doc.body) return;
        el = doc.createElement('div');
        el.id = 'maffs-voice-debug';
        el.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:99999;background:#000;color:#7CFC00;font:11px/1.3 monospace;padding:2px 6px;white-space:pre-wrap;pointer-events:none';
        doc.body.appendChild(el);
      }
      var eng = 'none';
      try { if (synth) eng = (synth.speaking ? 'speaking' : 'idle') + (synth.pending ? '+pending' : ''); } catch (e) {}
      el.textContent = 'speaking() ' + speaking() + ' | recording ' + playing + ' | queued ' + pending.length + ' | device lines ' + devBusy + ' | engine ' + eng + ' | files ' + (files ? 'yes' : 'no');
    }, 250);
  }

  function start() {
    if (started) return;
    started = true;
    debugLine();
    if (synth) {
      pickVoice();
      try { synth.addEventListener('voiceschanged', pickVoice); } catch (e) {}
    }
    root.addEventListener('pagehide', hush);
  }

  root.MaffsSpeak = {
    init: function (opts) {
      button = (opts && opts.button) || null;
      if (button) button.hidden = true;
      start();
      if (synth) pickVoice();
      if (opts && opts.manifest) load(opts.manifest);
    },
    available: function () { return !!voice || !!files; },
    onChange: function (fn) { if (typeof fn === 'function') listeners.push(fn); },
    say: say,
    hush: hush,
    speaking: speaking,
    whenQuiet: whenQuiet
  };
})(window);
