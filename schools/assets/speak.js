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
     MaffsSpeak.speaking()      true while anything is being said or is about to be: a recording playing or loading, a line
                                waiting in the queue, the device voice speaking or with a line pending, or within 300 ms of
                                a line being handed to either (BEAD-NUDGE-TIMING, 21 Dec 2026). The browser's own
                                end event is not trusted for this: some engines report it before the voice has begun.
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

  var files = null, base = '', player = null, pending = [], playing = false, turn = 0, grace = 0;
  function now() { return root.Date.now(); }
  // A line has just been handed over: the engine may not report speaking() for a moment, so count it as under way.
  function handed() { grace = now() + 300; }

  function hush() {
    turn++; pending = []; playing = false;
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
    if (done) {
      // Some engines (Android Chrome among them) report the end before the voice has finished, or begun. While the engine
      // still says it is speaking, with nothing queued behind this line, the line is not over; give up after 15 s.
      var finished = false;
      var settle = function (n) {
        if (finished) return;
        var busy = false;
        try { busy = !!(synth.speaking && !synth.pending); } catch (e) {}
        if (busy && n < 150) { root.setTimeout(function () { settle(n + 1); }, 100); return; }
        finished = true; done();
      };
      u.onend = function () { settle(0); };
      u.onerror = function () { settle(0); };
    }
    handed();
    synth.speak(u);
  }

  function next() {
    var job = pending.shift();
    if (!job) { playing = false; return; }
    playing = true;
    var mine = turn, settled = false;
    function over() { if (mine !== turn) return; if (job.onEnd) job.onEnd(); next(); }
    function done() { if (mine === turn && !settled) { settled = true; over(); } }
    function failed() { if (mine === turn && !settled) { settled = true; device(job.text, job.opts, over); } }
    if (!job.file) { failed(); return; }
    player.onended = done;
    player.onerror = failed;
    player.src = base + job.file;
    var p = player.play();
    if (p && p.catch) p.catch(failed);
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
    try { if (synth && (synth.speaking || synth.pending)) return true; } catch (e) {}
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

  function start() {
    if (started) return;
    started = true;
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
