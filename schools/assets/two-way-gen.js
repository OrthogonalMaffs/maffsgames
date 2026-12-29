/* "But What If He Walked ON the Bus?": the question banks (spec docs/history/contracts/2026-12-29-walked-on-the-bus.md, Project Claude, 28 Dec 2026).
 *
 * One module, no DOM. games/walked-on-the-bus/ imports it; scripts/verify-two-way.py recomputes every item with separate
 * code, from the item's own cells, never from this file's answers.
 *
 *   MaffsTwoWay.STAGES                       four stages: name, mode (stage-1 to stage-4)
 *   MaffsTwoWay.bank(stage)                  the whole bank of a stage (1 to 4): 48 items, a fixed seed, no repeats
 *   MaffsTwoWay.session(stage, seed, count)  8 items of the bank by default, easiest first, no repeats; a Stage 1 run
 *                                            always opens with the walk, bus and car table
 *   MaffsTwoWay.entries(item)                every entry of a table (cells, row totals, column totals, grand total)
 *   MaffsTwoWay.lines(item)                  the sums every table obeys: parts add to a total
 *   MaffsTwoWay.fillable(item, known, key)   the line that works out entry `key` from the entries in `known`, or null
 *
 * A table is { rows: [{label, noun, one}], cols: [{label, ph, past, ph3}], cells: [[n, ...], ...], rowTot, colTot, grand }.
 * An entry key is 'c:r:c' (a cell), 'r:r' (a row total), 'k:c' (a column total) or 'g' (the grand total).
 * Every item holds its own numbers and its answer computed from them; wrong answers are named slips (SR-36).
 * No marking lives here: the page marks an answer by comparing it with item.answer and the slips by value.
 */
(function (root) {
  'use strict';

  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
  function makeRng(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function ri(rng, lo, hi) { return lo + Math.floor(rng() * (hi - lo + 1)); }
  function pick(rng, arr) { return arr[Math.floor(rng() * arr.length)]; }
  function shuffle(rng, arr) {
    var a = arr.slice(), i, j, t;
    for (i = a.length - 1; i > 0; i--) { j = Math.floor(rng() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function an(word) { return (/^[aeiou]/i.test(word) ? 'an ' : 'a ') + word; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  /* ---------- the contexts ----------
     rows: label (at most 9 letters), noun (plural, "girls"), one (singular, "girl").
     cols: label (at most 9 letters), ph ("take the bus": what the group does, plural), past ("took the bus"), ph3 ("takes the bus"). */
  var CONTEXTS = [
    { id: 'travel', pop: 'students', ask: 'were asked how they travel to college', rel: 'who',
      rows: [{ label: 'Girls', noun: 'girls', one: 'girl' }, { label: 'Boys', noun: 'boys', one: 'boy' }, { label: 'Staff', noun: 'members of staff', one: 'member of staff' }],
      cols: [{ label: 'Walk', ph: 'walk', past: 'walked', ph3: 'walks' }, { label: 'Bus', ph: 'take the bus', past: 'took the bus', ph3: 'takes the bus' },
             { label: 'Car', ph: 'come by car', past: 'came by car', ph3: 'comes by car' }, { label: 'Cycle', ph: 'cycle', past: 'cycled', ph3: 'cycles' }] },
    { id: 'lunch', pop: 'students', ask: 'were asked about lunch', rel: 'who',
      rows: [{ label: 'Full-time', noun: 'full-time students', one: 'full-time student' }, { label: 'Part-time', noun: 'part-time students', one: 'part-time student' }, { label: 'Staff', noun: 'members of staff', one: 'member of staff' }],
      cols: [{ label: 'Canteen', ph: 'eat in the canteen', past: 'ate in the canteen', ph3: 'eats in the canteen' },
             { label: 'Packed', ph: 'bring a packed lunch', past: 'brought a packed lunch', ph3: 'brings a packed lunch' },
             { label: 'No lunch', ph: 'skip lunch', past: 'skipped lunch', ph3: 'skips lunch' }] },
    { id: 'phone', pop: 'people', ask: 'were asked about their phone', rel: 'who',
      rows: [{ label: 'Teens', noun: 'teenagers', one: 'teenager' }, { label: 'Adults', noun: 'adults', one: 'adult' }, { label: 'Over 65', noun: 'people over 65', one: 'person over 65' }],
      cols: [{ label: 'iPhone', ph: 'have an iPhone', past: 'had an iPhone', ph3: 'has an iPhone' },
             { label: 'Android', ph: 'have an Android phone', past: 'had an Android phone', ph3: 'has an Android phone' },
             { label: 'Other', ph: 'have another phone', past: 'had another phone', ph3: 'has another phone' }] },
    { id: 'sport', pop: 'students', ask: 'were asked which sport they play', rel: 'who',
      rows: [{ label: 'Girls', noun: 'girls', one: 'girl' }, { label: 'Boys', noun: 'boys', one: 'boy' }, { label: 'Staff', noun: 'members of staff', one: 'member of staff' }],
      cols: [{ label: 'Football', ph: 'play football', past: 'played football', ph3: 'plays football' }, { label: 'Rugby', ph: 'play rugby', past: 'played rugby', ph3: 'plays rugby' },
             { label: 'Hockey', ph: 'play hockey', past: 'played hockey', ph3: 'plays hockey' }] },
    { id: 'pets', pop: 'people', ask: 'were asked about pets', rel: 'who',
      rows: [{ label: 'Adults', noun: 'adults', one: 'adult' }, { label: 'Children', noun: 'children', one: 'child' }, { label: 'Teens', noun: 'teenagers', one: 'teenager' }],
      cols: [{ label: 'Dog', ph: 'have a dog', past: 'had a dog', ph3: 'has a dog' }, { label: 'Cat', ph: 'have a cat', past: 'had a cat', ph3: 'has a cat' },
             { label: 'No pet', ph: 'have no pet', past: 'had no pet', ph3: 'has no pet' }] },
    { id: 'tickets', pop: 'people at the match', ask: 'were asked how they got their ticket', rel: 'who',
      rows: [{ label: 'Adults', noun: 'adults', one: 'adult' }, { label: 'Children', noun: 'children', one: 'child' }, { label: 'Over 65', noun: 'people over 65', one: 'person over 65' }],
      cols: [{ label: 'Online', ph: 'bought online', past: 'bought online', ph3: 'bought online' }, { label: 'At door', ph: 'paid at the door', past: 'paid at the door', ph3: 'paid at the door' },
             { label: 'Voucher', ph: 'used a voucher', past: 'used a voucher', ph3: 'used a voucher' }] },
    { id: 'trains', pop: 'trains', ask: 'were checked', rel: 'that',
      rows: [{ label: 'Morning', noun: 'morning trains', one: 'morning train' }, { label: 'Evening', noun: 'evening trains', one: 'evening train' }, { label: 'Weekend', noun: 'weekend trains', one: 'weekend train' }],
      cols: [{ label: 'On time', ph: 'ran on time', past: 'ran on time', ph3: 'ran on time' }, { label: 'Late', ph: 'ran late', past: 'ran late', ph3: 'ran late' },
             { label: 'Cancelled', ph: 'were cancelled', past: 'were cancelled', ph3: 'was cancelled' }] },
    { id: 'course', pop: 'students', ask: 'were asked which course they take', rel: 'who',
      rows: [{ label: 'Under 25', noun: 'students under 25', one: 'student under 25' }, { label: '25 plus', noun: 'students aged 25 or over', one: 'student aged 25 or over' }],
      cols: [{ label: 'Day', ph: 'take the day course', past: 'took the day course', ph3: 'takes the day course' }, { label: 'Evening', ph: 'take the evening course', past: 'took the evening course', ph3: 'takes the evening course' }] }
  ];

  /* ---------- tables ---------- */
  function ctx(id) { return CONTEXTS.filter(function (c) { return c.id === id; })[0]; }
  function makeTable(c, nr, nc, cells) {
    var rows = c.rows.slice(0, nr), cols = c.cols.slice(0, nc), rowTot = [], colTot = [], grand = 0, i, j;
    for (i = 0; i < nr; i++) { rowTot[i] = 0; }
    for (j = 0; j < nc; j++) { colTot[j] = 0; }
    for (i = 0; i < nr; i++) for (j = 0; j < nc; j++) { rowTot[i] += cells[i][j]; colTot[j] += cells[i][j]; grand += cells[i][j]; }
    return { rows: rows, cols: cols, cells: cells, rowTot: rowTot, colTot: colTot, grand: grand };
  }
  function randomCells(rng, nr, nc, lo, hi) {
    var cells = [], i, j;
    for (i = 0; i < nr; i++) { cells[i] = []; for (j = 0; j < nc; j++) cells[i][j] = ri(rng, lo, hi); }
    return cells;
  }
  function distinct(arr) { var s = {}, i; for (i = 0; i < arr.length; i++) { if (s[arr[i]]) return false; s[arr[i]] = 1; } return true; }
  // all the numbers a student could confuse with one another are different: the cells, the totals
  function cleanTable(t) {
    var all = [], i, j;
    for (i = 0; i < t.cells.length; i++) for (j = 0; j < t.cells[i].length; j++) all.push(t.cells[i][j]);
    return distinct(all.concat(t.rowTot, t.colTot, [t.grand]));
  }

  /* ---------- the sums a table obeys, and working out one entry from the others ---------- */
  function ckey(i, j) { return 'c:' + i + ':' + j; }
  function entries(item) {
    var t = item.table, out = [], i, j;
    for (i = 0; i < t.rows.length; i++) for (j = 0; j < t.cols.length; j++) out.push(ckey(i, j));
    for (i = 0; i < t.rows.length; i++) out.push('r:' + i);
    for (j = 0; j < t.cols.length; j++) out.push('k:' + j);
    out.push('g');
    return out;
  }
  function valueOf(t, key) {
    var p = key.split(':');
    return p[0] === 'c' ? t.cells[+p[1]][+p[2]] : p[0] === 'r' ? t.rowTot[+p[1]] : p[0] === 'k' ? t.colTot[+p[1]] : t.grand;
  }
  // each line: { name, total: key, parts: [keys] }: the parts add up to the total
  function lines(item) {
    var t = item.table, out = [], i, j, ps;
    for (i = 0; i < t.rows.length; i++) { ps = []; for (j = 0; j < t.cols.length; j++) ps.push(ckey(i, j)); out.push({ name: 'row ' + i, total: 'r:' + i, parts: ps }); }
    for (j = 0; j < t.cols.length; j++) { ps = []; for (i = 0; i < t.rows.length; i++) ps.push(ckey(i, j)); out.push({ name: 'column ' + j, total: 'k:' + j, parts: ps }); }
    ps = []; for (i = 0; i < t.rows.length; i++) ps.push('r:' + i); out.push({ name: 'the row totals', total: 'g', parts: ps });
    ps = []; for (j = 0; j < t.cols.length; j++) ps.push('k:' + j); out.push({ name: 'the column totals', total: 'g', parts: ps });
    return out;
  }
  // The first line (row, column, then the totals) in which every entry but `key` is known, or null.
  function fillable(item, known, key) {
    var ls = lines(item), i, k, all, unknown;
    for (i = 0; i < ls.length; i++) {
      all = ls[i].parts.concat([ls[i].total]);
      if (all.indexOf(key) < 0) continue;
      unknown = all.filter(function (e) { return !known[e]; });
      if (unknown.length === 1 && unknown[0] === key) return ls[i];
    }
    return null;
  }
  // The order in which a set of gaps can be filled, one step at a time; null if some gap can never be worked out.
  function route(item, gaps) {
    var known = {}, e = entries(item), left = gaps.slice(), order = [], i, progressed, ln;
    e.forEach(function (k) { known[k] = gaps.indexOf(k) < 0; });
    do {
      progressed = false;
      for (i = 0; i < left.length; i++) {
        ln = fillable(item, known, left[i]);
        if (ln) { order.push({ key: left[i], line: ln.name }); known[left[i]] = true; left.splice(i, 1); progressed = true; break; }
      }
    } while (progressed && left.length);
    return left.length ? null : order;
  }

  /* ---------- the words ---------- */
  function rowN(t, i) { return t.rows[i].noun; }
  function qCell(c, t, i, j) { return 'How many ' + rowN(t, i) + ' ' + t.cols[j].ph + '?'; }
  function qRow(c, t, i) { return 'How many ' + rowN(t, i) + ' were asked?'; }
  function qCol(c, t, j) { return 'How many ' + (c.pop === 'trains' ? 'trains' : 'people') + ' ' + t.cols[j].ph + '?'; }
  function qGrand(c) { return 'How many ' + c.pop + ' were asked altogether?'; }
  function intro(c) { return 'Some ' + c.pop + ' ' + c.ask + '.'; }

  /* ---------- Stage 1: read it ---------- */
  function stage1Slips(t, kind, i, j, ans) {
    var out = [], oi = (i + 1) % t.rows.length, oj = (j + 1) % t.cols.length;
    function add(value, why) { if (value !== ans && !out.some(function (s) { return s.value === value; })) out.push({ value: value, why: why }); }
    if (kind === 'cell') {
      add(t.rowTot[i], 'That is the total for ' + rowN(t, i) + ', all of them. The question asks about the ones who ' + t.cols[j].past + ': read the cell where the row and the column meet.');
      add(t.colTot[j], 'That is the total for the whole column. The question asks about ' + rowN(t, i) + ' only: read the cell in their row.');
      add(t.cells[oi][j], 'That is the right column but the wrong row: it is for ' + rowN(t, oi) + ', not ' + rowN(t, i) + '.');
    } else if (kind === 'rowTotal') {
      add(t.cells[i][0], 'That is one cell of the row. The question asks for all ' + rowN(t, i) + ': read the Total at the end of their row.');
      add(t.rowTot[oi], 'That is the total of the other row, ' + rowN(t, oi) + '.');
      add(t.grand, 'That is the grand total, everyone. The question asks for ' + rowN(t, i) + ' only.');
    } else if (kind === 'colTotal') {
      add(t.cells[0][j], 'That is one cell of the column. The question asks for everyone in the column: read the Total at the foot of it.');
      add(t.colTot[oj], 'That is the total of another column.');
      add(t.grand, 'That is the grand total. The question asks for one column only.');
    } else {
      add(t.rowTot[0], 'That is the total of one row. The question asks for everyone: read the grand total, bottom right.');
      add(t.colTot[0], 'That is the total of one column. The question asks for everyone: read the grand total, bottom right.');
      add(t.grand - t.rowTot[0], 'That leaves out one row. The grand total counts every row.');
    }
    return out;
  }
  function stage1Items() {
    var items = [], seen = {}, rng = makeRng(7101), plan = [], k;
    // kind, how many: cells first (easiest), then the totals, then the grand total
    [['cell', 24], ['rowTotal', 8], ['colTotal', 8], ['grand', 8]].forEach(function (p) { for (k = 0; k < p[1]; k++) plan.push(p[0]); });
    var shapes = [[2, 2], [2, 3], [2, 3], [3, 3]], n = 0, tries = 0;
    while (items.length < plan.length && tries < 20000) {
      tries++;
      var kind = plan[items.length], c = CONTEXTS[(items.length * 3 + tries) % CONTEXTS.length], sh = pick(rng, shapes);
      var nr = Math.min(sh[0], c.rows.length), nc = Math.min(sh[1], c.cols.length);
      var t = makeTable(c, nr, nc, randomCells(rng, nr, nc, 2, 40));
      if (!cleanTable(t)) continue;
      var i = ri(rng, 0, nr - 1), j = ri(rng, 0, nc - 1), ans, q, key;
      if (kind === 'cell') { ans = t.cells[i][j]; q = qCell(c, t, i, j); key = 'c' + i + j; }
      else if (kind === 'rowTotal') { j = 0; ans = t.rowTot[i]; q = qRow(c, t, i); key = 'r' + i; }
      else if (kind === 'colTotal') { i = 0; ans = t.colTot[j]; q = qCol(c, t, j); key = 'k' + j; }
      else { i = 0; j = 0; ans = t.grand; q = qGrand(c); key = 'g'; }
      var id = c.id + ':' + nr + 'x' + nc + ':' + t.cells.join('|') + ':' + kind + ':' + key;
      if (seen[id]) continue;
      var slips = stage1Slips(t, kind, i, j, ans);
      if (slips.length < 2) continue;
      seen[id] = 1;
      items.push({ key: 's1:' + id, stage: 1, kind: kind, bucket: ['cell', 'rowTotal', 'colTotal', 'grand'].indexOf(kind), d: nr * nc + (kind === 'cell' ? 0 : 1),
                   ctx: c.id, intro: intro(c), table: t, row: i, col: j, text: q, answer: ans, slips: slips });
      n++;
    }
    return items;
  }

  /* ---------- Stage 2: fill the gaps ---------- */
  // How a gap's wrong answers are made, from the true table: one line through the gap, as if every other entry on it were known.
  function gapSlips(item, key, lineName) {
    var t = item.table, ls = lines(item), ln = ls.filter(function (l) { return l.name === lineName; })[0], ans = valueOf(t, key), out = [];
    function add(value, why) { if (value !== ans && value > 0 && !out.some(function (s) { return s.value === value; })) out.push({ value: value, why: why }); }
    var all = ln.parts.concat([ln.total]), others = all.filter(function (e) { return e !== key; });
    var tot = valueOf(t, ln.total), isTotal = key === ln.total, partsSum = ln.parts.filter(function (e) { return e !== key; }).reduce(function (a, e) { return a + valueOf(t, e); }, 0);
    if (!isTotal) {
      add(tot + partsSum, 'The total was added in with the parts. A total is the parts added up, so a missing part is the total take away the parts you have.');
      add(partsSum, 'The parts you have were added up, but the missing one is the total take away those parts, not their sum.');
    } else {
      var vals = ln.parts.map(function (e) { return valueOf(t, e); }), big = Math.max.apply(null, vals), small = Math.min.apply(null, vals);
      add(Math.abs(big - (partsSum + ans - big)), 'The parts were taken away from each other. A total is every part added together.');
      add(ans - small, 'One part was left out. A total is every part added together.');
    }
    // row and column mixed: this line's total with the parts of the line that crosses it
    var px = key.split(':'), cross = null;
    if (px[0] === 'c') cross = ls.filter(function (l) { return l.name === (lineName.indexOf('row') === 0 ? 'column ' + px[2] : 'row ' + px[1]); })[0];
    if (cross) {
      var cs = cross.parts.filter(function (e) { return e !== key; }).reduce(function (a, e) { return a + valueOf(t, e); }, 0);
      add(Math.abs(tot - cs), 'A row and a column were mixed: the total of one line was used with the parts of the line that crosses it.');
    }
    if (out.length < 2 && others.length) add(ans + valueOf(t, others[0]), 'The wrong numbers were added: use only the parts of this one row or column and its total.');
    return out;
  }
  function stage2Items() {
    var items = [], seen = {}, rng = makeRng(7202), tries = 0, plan = [], k;
    [[2, 2, 3, 16], [2, 3, 4, 16], [3, 3, 5, 16]].forEach(function (p) { for (k = 0; k < p[3]; k++) plan.push(p); });
    while (items.length < plan.length && tries < 30000) {
      tries++;
      var p = plan[items.length], c = pick(rng, CONTEXTS), nr = Math.min(p[0], c.rows.length), nc = Math.min(p[1], c.cols.length);
      if (nr !== p[0] || nc !== p[1]) continue;
      var t = makeTable(c, nr, nc, randomCells(rng, nr, nc, 2, 36));
      if (!cleanTable(t)) continue;
      var item = { key: '', stage: 2, kind: 'gaps', bucket: p[2] - 3, d: nr * nc, ctx: c.id, intro: intro(c), table: t };
      var all = entries(item), want = p[2], chosen = shuffle(rng, all).slice(0, want), ord = route(item, chosen);
      if (!ord) continue;
      // one step at a time, and the first gap to fill can be worked out at once
      var id = c.id + ':' + nr + 'x' + nc + ':' + t.cells.join('|') + ':' + chosen.slice().sort().join(',');
      if (seen[id]) continue;
      item.gaps = chosen.slice().sort();
      item.route = ord;
      item.answers = {};
      var okSlips = true;
      item.slips = {};
      ord.forEach(function (o) { item.answers[o.key] = valueOf(t, o.key); });
      item.gaps.forEach(function (g) {
        var perLine = {};
        lines(item).forEach(function (l) { if (l.parts.concat([l.total]).indexOf(g) >= 0) { var s = gapSlips(item, g, l.name); perLine[l.name] = s; if (s.length < 2) okSlips = false; } });
        item.slips[g] = perLine;
      });
      if (!okSlips) continue;
      seen[id] = 1;
      item.key = 's2:' + id;
      item.answer = item.answers;
      items.push(item);
    }
    return items;
  }

  /* ---------- Stage 3: build it from words ---------- */
  var FRACS = [[1, 2, 'Half'], [1, 4, 'A quarter'], [3, 4, 'Three quarters'], [1, 3, 'A third'], [2, 3, 'Two thirds'], [1, 5, 'A fifth']];
  var PCTS = [10, 20, 25, 50, 75];
  function sentence(c, t, key, value, refs, rng, wantFrac) {
    var p = key.split(':'), form = 'number', text, n = value, ref = null, how = null, k, f, pc;
    if (p[0] === 'g') return { key: key, value: value, form: 'number', text: value + ' ' + c.pop + ' ' + c.ask + '.' };
    if (p[0] === 'r') {
      if (wantFrac && refs.g) {
        for (k = 0; k < 12 && !how; k++) { f = pick(rng, FRACS); if ((refs.g * f[0]) % f[1] === 0 && refs.g * f[0] / f[1] === value) how = { word: f[2], num: f[0], den: f[1] }; }
        for (k = 0; k < 12 && !how; k++) { pc = pick(rng, PCTS); if ((refs.g * pc) % 100 === 0 && refs.g * pc / 100 === value) how = { pct: pc }; }
      }
      if (how) return { key: key, value: value, form: how.pct ? 'percent' : 'fraction', how: how, ref: 'g', text: (how.pct ? how.pct + '%' : how.word) + ' of the ' + refs.g + ' ' + c.pop + ' were ' + t.rows[+p[1]].noun + '.' };
      return { key: key, value: value, form: 'number', text: value + ' of them were ' + t.rows[+p[1]].noun + '.' };
    }
    if (p[0] === 'k') {
      if (wantFrac && refs.g) {
        for (k = 0; k < 12 && !how; k++) { f = pick(rng, FRACS); if ((refs.g * f[0]) % f[1] === 0 && refs.g * f[0] / f[1] === value) how = { word: f[2], num: f[0], den: f[1] }; }
        for (k = 0; k < 12 && !how; k++) { pc = pick(rng, PCTS); if ((refs.g * pc) % 100 === 0 && refs.g * pc / 100 === value) how = { pct: pc }; }
      }
      if (how) return { key: key, value: value, form: how.pct ? 'percent' : 'fraction', how: how, ref: 'g', text: (how.pct ? how.pct + '%' : how.word) + ' of the ' + refs.g + ' ' + c.pop + ' ' + t.cols[+p[1]].past + '.' };
      return { key: key, value: value, form: 'number', text: value + ' of them ' + t.cols[+p[1]].past + '.' };
    }
    var rt = refs['r:' + p[1]];
    if (wantFrac && rt) {
      for (k = 0; k < 12 && !how; k++) { f = pick(rng, FRACS); if ((rt * f[0]) % f[1] === 0 && rt * f[0] / f[1] === value) how = { word: f[2], num: f[0], den: f[1] }; }
      for (k = 0; k < 12 && !how; k++) { pc = pick(rng, PCTS); if ((rt * pc) % 100 === 0 && rt * pc / 100 === value) how = { pct: pc }; }
    }
    if (how) return { key: key, value: value, form: how.pct ? 'percent' : 'fraction', how: how, ref: 'r:' + p[1], text: (how.pct ? how.pct + '%' : how.word) + ' of the ' + rt + ' ' + t.rows[+p[1]].noun + ' ' + t.cols[+p[2]].past + '.' };
    return { key: key, value: value, form: 'number', text: value + ' ' + t.rows[+p[1]].noun + ' ' + t.cols[+p[2]].past + '.' };
  }
  function stage3Items() {
    var items = [], seen = {}, rng = makeRng(7303), tries = 0, plan = [], k;
    for (k = 0; k < 48; k++) plan.push({ nc: k % 3 === 0 ? 2 : 3, givens: k % 3 === 0 ? 5 + (k % 2) : 6, frac: k % 4 === 1 || k % 4 === 3 });
    while (items.length < plan.length && tries < 40000) {
      tries++;
      var p = plan[items.length], c = pick(rng, CONTEXTS), nr = 2, nc = Math.min(p.nc, c.cols.length);
      if (nc !== p.nc) continue;
      var t = makeTable(c, nr, nc, randomCells(rng, nr, nc, 3, 30));
      if (!cleanTable(t)) continue;
      var item = { stage: 3, kind: 'build', ctx: c.id, intro: intro(c), table: t }, all = entries(item);
      // the grand total is always given first: the other sentences are "of them", or a fraction of it
      var rest = shuffle(rng, all.filter(function (e) { return e !== 'g'; })), givens = ['g'].concat(rest.slice(0, p.givens - 1)), gaps = all.filter(function (e) { return givens.indexOf(e) < 0; });
      var ord = route(item, gaps);
      if (!ord) continue;
      // totals first, so a fraction can name the total it is a fraction of
      givens.sort(function (a, b) { var rank = function (e) { return e === 'g' ? 0 : e.charAt(0) === 'r' || e.charAt(0) === 'k' ? 1 : 2; }; return rank(a) - rank(b); });
      var refs = { g: t.grand }, sents = [], wantFrac = p.frac, fracCount = 0, ok = true;
      t.rowTot.forEach(function (v, i) { refs['r:' + i] = givens.indexOf('r:' + i) >= 0 ? v : null; });
      givens.forEach(function (g) {
        var sn = sentence(c, t, g, valueOf(t, g), refs, rng, wantFrac && g !== 'g');
        if (sn.form !== 'number') fracCount++;
        sents.push(sn);
      });
      if (p.frac && fracCount < 1) continue;
      var id = c.id + ':' + nr + 'x' + nc + ':' + t.cells.join('|') + ':' + givens.join(',');
      if (seen[id]) continue;
      // each number goes in its own cell: the wrong-row and wrong-kind cells are named for the slips
      sents.forEach(function (sn) {
        var q = sn.key.split(':'), wrong = null;
        if (q[0] === 'c') wrong = ckey((+q[1] + 1) % nr, +q[2]);
        else if (q[0] === 'r') wrong = 'r:' + ((+q[1] + 1) % nr);
        else if (q[0] === 'k') wrong = 'k:' + ((+q[1] + 1) % nc);
        sn.wrongRow = wrong;
      });
      var item2 = { key: 's3:' + id, stage: 3, kind: 'build', bucket: p.frac ? 1 : 0, d: nr * nc + (p.givens === 5 ? 0 : 1), ctx: c.id, intro: intro(c), table: t,
                    sentences: sents, givens: givens, gaps: gaps.slice().sort(), route: ord, answers: {}, slips: {} };
      var okSlips = true;
      ord.forEach(function (o) { item2.answers[o.key] = valueOf(t, o.key); });
      item2.gaps.forEach(function (g) {
        var perLine = {};
        lines(item2).forEach(function (l) { if (l.parts.concat([l.total]).indexOf(g) >= 0) { var sl = gapSlips(item2, g, l.name); perLine[l.name] = sl; if (sl.length < 2) okSlips = false; } });
        item2.slips[g] = perLine;
      });
      if (!okSlips) continue;
      seen[id] = 1;
      item2.answer = item2.answers;
      items.push(item2);
    }
    return items;
  }

  /* ---------- Stage 4: use it ---------- */
  function reduce(n, d) { var g = gcd(n, d); return [n / g, d / g]; }
  function stage4Items() {
    var items = [], seen = {}, rng = makeRng(7404), tries = 0, plan = [], k;
    // 24 "picked at random" (the grand total), 24 "what fraction of ..." (row or column; 12 of them as percentages)
    for (k = 0; k < 48; k++) plan.push(k % 2 === 0 ? 'prob' : (k % 4 === 1 ? (k % 8 === 1 ? 'rowFrac' : 'colFrac') : (k % 8 === 3 ? 'rowPct' : 'colPct')));
    while (items.length < plan.length && tries < 40000) {
      tries++;
      var kind = plan[items.length], c = pick(rng, CONTEXTS), sh = pick(rng, [[2, 2], [2, 3], [3, 3]]);
      var nr = Math.min(sh[0], c.rows.length), nc = Math.min(sh[1], c.cols.length);
      var t = makeTable(c, nr, nc, randomCells(rng, nr, nc, 3, 32));
      if (!cleanTable(t)) continue;
      var i = ri(rng, 0, nr - 1), j = ri(rng, 0, nc - 1), num = t.cells[i][j], den, tot, text, says, pct = kind.indexOf('Pct') > 0, byRow = kind.indexOf('row') === 0;
      var noun = c.pop === 'trains' ? 'trains' : 'people';
      if (kind === 'prob') { den = t.grand; tot = 'g'; says = 'one is picked at random from everyone asked'; text = 'One of the ' + c.pop + ' is picked at random. What is the probability that this one is ' + an(t.rows[i].one) + ' ' + c.rel + ' ' + t.cols[j].ph3 + '?'; }
      else if (byRow) { den = t.rowTot[i]; tot = 'r:' + i; says = 'of the ' + t.rows[i].noun; text = (pct ? 'What percentage' : 'What fraction') + ' of the ' + t.rows[i].noun + ' ' + t.cols[j].ph + '?'; }
      else { den = t.colTot[j]; tot = 'k:' + j; says = 'of the ' + noun + ' ' + c.rel + ' ' + t.cols[j].past; text = (pct ? 'What percentage' : 'What fraction') + ' of the ' + noun + ' ' + c.rel + ' ' + t.cols[j].past + ' ' + (c.rel === 'that' ? 'were' : 'were') + ' ' + t.rows[i].noun + '?'; }
      var frac = reduce(num, den), answer, slips = [], wrongTotal = {};
      function addSlip(v, why) { var key = pct ? String(v) : v[0] + '/' + v[1]; if (!slips.some(function (s) { return s.key === key; }) && key !== (pct ? String(answer) : frac[0] + '/' + frac[1])) slips.push({ key: key, value: v, why: why }); }
      if (pct) {
        if ((100 * num) % den !== 0) continue;
        answer = 100 * num / den;
      } else answer = frac;
      var vals = { g: t.grand, r: t.rowTot[i], k: t.colTot[j] };
      if (kind === 'prob') {
        if (pct) continue;
        var f1 = reduce(num, t.rowTot[i]), f2 = reduce(num, t.colTot[j]);
        addSlip(f1, 'The row was used as the whole group. The question picks one from everyone, so it is out of the grand total, ' + t.grand + '.');
        addSlip(f2, 'The column was used as the whole group. The question picks one from everyone, so it is out of the grand total, ' + t.grand + '.');
        addSlip(reduce(t.grand, num), 'The fraction is upside down: the ones we want go on top, everyone goes underneath.');
      } else {
        var og = reduce(num, t.grand);
        if (pct) {
          if ((100 * num) % t.grand === 0) addSlip(100 * num / t.grand, 'The grand total was used, but the question says "' + says + '", so it is out of ' + den + ', not ' + t.grand + '.');
          if (den % num === 0 || (100 * den) % num === 0) addSlip(100 * den / num, 'The percentage is upside down: the ones we want are on top.');
          addSlip(num, 'The number was given as it is. A percentage is the fraction out of 100: work out ' + num + ' out of ' + den + '.');
        } else {
          addSlip(og, 'The grand total was used, but the question says "' + says + '", so it is out of ' + den + ', not ' + t.grand + '.');
          addSlip(reduce(den, num), 'The fraction is upside down: the ones we want go on top.');
          var other = byRow ? reduce(num, t.colTot[j]) : reduce(num, t.rowTot[i]);
          addSlip(other, 'The wrong total was used underneath: the question says "' + says + '".');
        }
      }
      if (slips.length < 2) continue;
      var id = c.id + ':' + nr + 'x' + nc + ':' + t.cells.join('|') + ':' + kind + ':' + i + j;
      if (seen[id]) continue;
      seen[id] = 1;
      var totalSlips = {};
      var which = { g: 'the grand total', r: 'the total for the ' + t.rows[i].noun, k: 'the total for those who ' + t.cols[j].past };
      var item = { key: 's4:' + id, stage: 4, kind: kind, bucket: kind === 'prob' ? 0 : pct ? 2 : 1, d: nr * nc, ctx: c.id, intro: intro(c), table: t, row: i, col: j, text: text,
                   says: says, total: tot, totalValue: den, totals: [{ key: 'r:' + i, label: cap(t.rows[i].noun) + ': ' + t.rowTot[i], value: t.rowTot[i] }, { key: 'k:' + j, label: 'All who ' + t.cols[j].past + ': ' + t.colTot[j], value: t.colTot[j] },
                   { key: 'g', label: 'Everyone: ' + t.grand, value: t.grand }], num: num, percent: pct, answer: answer, slips: slips };
      void vals; void wrongTotal; void totalSlips; void which;
      items.push(item);
    }
    return items;
  }

  /* ---------- the bank and its sessions ---------- */
  var STAGES = {
    1: { name: 'Read it', mode: 'stage-1' }, 2: { name: 'Fill the gaps', mode: 'stage-2' },
    3: { name: 'Build it from words', mode: 'stage-3' }, 4: { name: 'Use it', mode: 'stage-4' }
  };
  var cache = {};
  function bank(stage) {
    if (cache[stage]) return cache[stage];
    var items = stage === 1 ? stage1Items() : stage === 2 ? stage2Items() : stage === 3 ? stage3Items() : stage4Items();
    cache[stage] = items;
    return items;
  }
  function session(stage, seed, count) {
    count = count || 8;
    var b = bank(stage), rng = makeRng(seed), buckets = {}, out = [], used = {};
    b.forEach(function (it) { (buckets[it.bucket] = buckets[it.bucket] || []).push(it); });
    var ks = Object.keys(buckets).sort(), bi = 0;
    // the first item of every Stage 1 run is walk, bus and car
    if (stage === 1) {
      var first = shuffle(rng, b.filter(function (it) { return it.kind === 'cell' && it.table.cols.length === 3 && it.ctx === 'travel'; }))[0];
      if (first) { out.push(first); used[first.key] = 1; }
    }
    while (out.length < count) {
      var pool = shuffle(rng, buckets[ks[bi % ks.length]].filter(function (it) { return !used[it.key]; }));
      bi++;
      if (pool.length) { out.push(pool[0]); used[pool[0].key] = 1; }
      if (bi > 500) break;
    }
    var head = stage === 1 && out.length ? [out[0]] : [], rest = out.slice(head.length);
    rest.sort(function (x, y) { return x.bucket - y.bucket || x.d - y.d; });
    return head.concat(rest);
  }

  root.MaffsTwoWay = { STAGES: STAGES, bank: bank, session: session, entries: entries, lines: lines, fillable: fillable, route: route, makeRng: makeRng, CONTEXTS: CONTEXTS, valueOf: valueOf, gapSlips: gapSlips };
})(typeof window !== 'undefined' ? window : this);
