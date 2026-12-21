/* Calculator Skills page: model, topic, walkthrough (MaffsCalcSim) and practice (contract CALC-SKILLS).
 * Standard events only: question_answered and game_completed with game_slug 'calculator-skills',
 * mode = model + topic, question_id from the item. Nothing a student types is sent. */
(function () {
  'use strict';
  var D = window.MaffsCalcData, SLUG = 'calculator-skills', ROUND = 10;
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function send(name, p) { p.game_slug = SLUG; if (window.mfg) window.mfg(name, p); }
  var model = null, topic = null, sim = null, round = null;

  function show(id) { ['vModels', 'vTopics', 'vTopic'].forEach(function (v) { $(v).hidden = v !== id; }); }
  function modelsView() {
    var box = $('modelList'); box.textContent = '';
    D.MODELS.forEach(function (m) {
      var b = el('button', 'cs-choice', m.name); b.type = 'button';
      b.appendChild(el('small', '', 'Same keys on both. Walkthroughs and practice.'));
      b.addEventListener('click', function () { model = m; topicsView(); });
      box.appendChild(b);
    });
    show('vModels');
  }
  function topicsView() {
    $('modelName').textContent = model.name;
    var box = $('topicList'); box.textContent = '';
    model.topics.forEach(function (t) {
      var b = el('button', 'cs-choice', D.TOPICS[t].title); b.type = 'button';
      b.appendChild(el('small', '', D.TOPICS[t].blurb));
      b.addEventListener('click', function () { topic = t; topicView(); });
      box.appendChild(b);
    });
    var p = $('guideP'); p.textContent = 'Casio\u2019s own guide for this calculator: ';
    var a = el('a', '', 'open it on Casio\u2019s website'); a.href = model.guide; a.rel = 'noopener'; a.target = '_blank';
    p.appendChild(a); p.appendChild(document.createTextNode('.'));
    show('vTopics');
  }
  function topicView() {
    $('topicName').textContent = D.TOPICS[topic].title;
    var list = $('walkList'); list.textContent = '';
    var ws = Object.keys(D.WALKTHROUGHS).map(function (k) { return D.WALKTHROUGHS[k]; }).filter(function (w) { return w.model === model.id && w.topic === topic; });
    ws.forEach(function (w, n) {
      var b = el('button', 'cs-btn cs-tab', w.title); b.type = 'button'; b.setAttribute('aria-pressed', n === 0 ? 'true' : 'false');
      b.addEventListener('click', function () { Array.prototype.forEach.call(list.children, function (c) { c.setAttribute('aria-pressed', 'false'); }); b.setAttribute('aria-pressed', 'true'); sim.load(w); });
      list.appendChild(b);
    });
    sim = window.MaffsCalcSim.mount($('simRoot'), {});
    sim.load(ws[0]);
    tab('walk');
    show('vTopic');
  }
  function tab(which) {
    $('paneWalk').hidden = which !== 'walk'; $('panePractice').hidden = which !== 'practice';
    $('tabWalk').setAttribute('aria-pressed', which === 'walk' ? 'true' : 'false');
    $('tabPractice').setAttribute('aria-pressed', which === 'practice' ? 'true' : 'false');
    if (which === 'practice') startRound();
  }

  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function startRound() {
    round = { items: shuffle(D.bank(topic)).slice(0, ROUND), n: 0, right: 0, answered: false, sent: false };
    ask();
  }
  function ask() {
    var it = round.items[round.n]; round.answered = false;
    $('pCount').textContent = 'Question ' + (round.n + 1) + ' of ' + ROUND;
    $('pQ').textContent = it.q; $('pFb').textContent = ''; $('pFb').className = 'cs-fb'; $('pNext').hidden = true;
    var box = $('pAnswer'); box.textContent = '';
    if (it.type === 'mc') {
      it.opts.forEach(function (o) {
        var b = el('button', 'cs-choice', o); b.type = 'button';
        b.addEventListener('click', function () { mark(it, o === it.answer, null); });
        box.appendChild(b);
      });
    } else {
      var inp = el('input', 'cs-in'); inp.type = 'text'; inp.inputMode = 'decimal'; inp.autocomplete = 'off'; inp.setAttribute('aria-label', 'Your answer');
      var go = el('button', 'cs-btn', 'Check'); go.type = 'button'; go.style.marginLeft = '.5rem';
      function check() {
        if (round.answered) return;
        var res = it.dp ? window.MaffsAnswer.decimal(inp.value, it.answer, it.dp) : window.MaffsAnswer.exact(inp.value, it.answer);
        if (res === 'format' || res === 'unreadable') { $('pFb').textContent = window.MaffsAnswer.message(res, inp.value); $('pFb').className = 'cs-fb no'; return; }
        mark(it, res === 'correct', inp);
      }
      go.addEventListener('click', check);
      inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') check(); });
      box.appendChild(inp); box.appendChild(go);
    }
  }
  function mark(it, ok, inp) {
    if (round.answered) return; round.answered = true;
    if (ok) round.right++;
    send('question_answered', { mode: model.id + '-' + topic, question_id: it.id, correct: ok, question_index: round.n + 1 });
    $('pFb').textContent = (ok ? 'Right. ' : 'Not quite. ') + it.explain; $('pFb').className = 'cs-fb ' + (ok ? 'ok' : 'no');
    Array.prototype.forEach.call($('pAnswer').querySelectorAll('button,input'), function (c) { c.disabled = true; });
    var nx = $('pNext'); nx.hidden = false; nx.textContent = round.n + 1 >= ROUND ? 'See your score' : 'Next'; nx.focus();
  }
  function next() {
    round.n++;
    if (round.n >= ROUND) {
      if (!round.sent) { round.sent = true; send('game_completed', { mode: model.id + '-' + topic, score: round.right, questions_answered: ROUND, questions_correct: round.right }); }
      $('pCount').textContent = 'Round finished'; $('pQ').textContent = 'You got ' + round.right + ' out of ' + ROUND + '.';
      $('pAnswer').textContent = ''; $('pFb').textContent = ''; $('pFb').className = 'cs-fb';
      var nx = $('pNext'); nx.hidden = false; nx.textContent = 'Another round'; round.finished = true;
      return;
    }
    ask();
  }

  $('backModels').addEventListener('click', function (e) { e.preventDefault(); modelsView(); });
  $('backTopics').addEventListener('click', function (e) { e.preventDefault(); topicsView(); });
  $('tabWalk').addEventListener('click', function () { tab('walk'); });
  $('tabPractice').addEventListener('click', function () { tab('practice'); });
  $('pNext').addEventListener('click', function () { if (round && round.finished) startRound(); else next(); });
  window.MaffsCalcSkills = { sim: function () { return sim; }, round: function () { return round; } };
  modelsView();
})();
