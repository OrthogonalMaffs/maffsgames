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
                                With no opts the call is exactly as before.
     MaffsSpeak.hush()          stops speaking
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
    if (button) button.hidden = !voice;
    var now = !!voice;
    if (now !== last) {
      last = now;
      for (var j = 0; j < listeners.length; j++) { try { listeners[j](now); } catch (e2) {} }
    }
  }

  function hush() { try { if (synth) synth.cancel(); } catch (e) {} }

  function say(text, opts) {
    if (!synth || !voice || voice.localService !== true || !text) return;
    if (!(opts && opts.queue === true)) hush();
    var u = new root.SpeechSynthesisUtterance(text);
    u.voice = voice;
    u.lang = voice.lang;
    if (opts && typeof opts.pitch === 'number') u.pitch = opts.pitch;
    if (opts && typeof opts.rate === 'number') u.rate = opts.rate;
    synth.speak(u);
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
    },
    available: function () { return !!voice; },
    onChange: function (fn) { if (typeof fn === 'function') listeners.push(fn); },
    say: say,
    hush: hush
  };
})(window);
