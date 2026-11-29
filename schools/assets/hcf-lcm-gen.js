/* HCF and LCM: the question bank (contract SIX-PS-BANKS batch 9, Jon, 21 Nov 2026; bank-first, canon 8.2.1).

   Pure data, no DOM. The 6 P's bank is generated from this file by scripts/gen-six-ps.py (topic hcf-lcm), and a future
   game loads this same file: the bank is its output, never a copy. The module computes every HCF and LCM itself;
   gen-six-ps.py recomputes each answer from the numbers in the stem with Python's math.gcd and math.lcm, and each named
   slip by its own rule (scripts/six_ps_rules.py, hcf_slips), separate code paths from this one.

     MaffsHcfLcm.STAGES          five stages, easiest first: { n, name, ask, band, size }
     MaffsHcfLcm.makeRng(seed)   mulberry32, as hc-factor-gen.js
     MaffsHcfLcm.bank(stage)     the stage's 12 questions, fixed seed, the same every load
                                 (bank(stage, seed) for another seed)

   Every candidate is enumerated first, then the seeded generator shuffles and picks: no draw is repeated until it fits.
     1 HCF of two numbers      a, b from 6 to 60, a ≠ b, HCF at least 2; at most 4 items where one divides the other
     2 LCM of two numbers      a, b from 2 to 15, a ≠ b, LCM at most 120; at least half with HCF above 1
     3 From prime factors      a and b over 2, 3, 5, 7 in index form (powers 0 to 3, each at most 500, at least two primes),
                               sharing a prime at different powers and each with a prime the other lacks; 6 HCF then 6 LCM
     4 HCF in context          packs of counters, rows of plants, boxes of pens: x, y from 12 to 90, HCF at least 3
     5 LCM in context          buses, flashing lights, bells: a, b from 4 to 30, LCM at most 120

   A question: { stage, index, key, ask: 'hcf' | 'lcm', nums: [a, b] (stage 3: the exponents too, as pf), stem, unit,
                 answer: { value }, slips: [{ kind, answer: { value }, line }], worked: [lines], band }.
   Maths is between \( and \); words never are.
*/
(function (root) {
  'use strict';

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
  function shuffle(rng, a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rng() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function lcm(a, b) { return a / gcd(a, b) * b; }
  function factors(n) { var out = []; for (var i = 1; i <= n; i++) if (n % i === 0) out.push(i); return out; }
  function multiplesTo(n, upTo) { var out = []; for (var m = n; m <= upTo; m += n) out.push(m); return out; }
  function tex(s) { return '\\(' + s + '\\)'; }
  function list(a) { return tex(a.join(', ')); }
  function divides(a, b) { return b % a === 0 || a % b === 0; }

  var STAGES = [
    { n: 1, name: 'HCF of two numbers', ask: 'hcf', band: 2, size: 12 },
    { n: 2, name: 'LCM of two numbers', ask: 'lcm', band: 2, size: 12 },
    { n: 3, name: 'From prime factors', ask: 'both', band: 4, size: 12 },
    { n: 4, name: 'HCF in context', ask: 'hcf', band: 3, size: 12 },
    { n: 5, name: 'LCM in context', ask: 'lcm', band: 3, size: 12 }
  ];
  var SEED = 20261121;

  /* ---------- the working ---------- */
  function hcfWorking(a, b, h) {
    return ['Factors of ' + a + ': ' + list(factors(a)) + '.',
            'Factors of ' + b + ': ' + list(factors(b)) + '.',
            'The highest number in both lists is ' + tex(String(h)) + '.'];
  }
  function lcmWorking(a, b, l) {
    var big = Math.max(a, b), small = Math.min(a, b);
    return ['Count up in ' + big + 's: ' + list(multiplesTo(big, l)) + '.',
            tex(l + ' \\div ' + small + ' = ' + (l / small)) + ', so ' + small + ' goes into ' + l + ': it is the first number in both times tables.',
            'The lowest common multiple is ' + tex(String(l)) + '.'];
  }

  /* ---------- the slips, each kept only if it differs from the answer and the slips before it ---------- */
  function keep(answer, slips) {
    var seen = [answer], out = [];
    slips.forEach(function (s) {
      if (s && seen.indexOf(s.answer.value) === -1) { seen.push(s.answer.value); out.push(s); }
    });
    return out;
  }
  function slip(kind, value, line) { return { kind: kind, answer: { value: value }, line: line }; }

  /* ---------- stage 1 ---------- */
  function stage1(rng) {
    var cands = [];
    for (var a = 6; a <= 60; a++) for (var b = a + 1; b <= 60; b++) if (gcd(a, b) >= 2) cands.push([a, b]);
    var out = [], div = 0;
    shuffle(rng, cands).forEach(function (p) {
      if (out.length >= 12) return;
      var d = divides(p[0], p[1]);
      if (d && div >= 4) return;
      if (d) div++;
      out.push(rng() < 0.5 ? p : [p[1], p[0]]);
    });
    return out.map(function (p) {
      var a = p[0], b = p[1], h = gcd(a, b), l = lcm(a, b);
      var smaller = factors(h).filter(function (f) { return f > 1 && f < h; }).pop();
      return {
        ask: 'hcf', nums: [a, b], key: 'hcf:' + Math.min(a, b) + ',' + Math.max(a, b),
        stem: 'Find the highest common factor (HCF) of ' + a + ' and ' + b + '.',
        answer: h,
        slips: [
          slip('lcm', l, "That's the lowest common multiple. The HCF is the biggest number that goes into both."),
          smaller ? slip('smaller_factor', smaller, "That goes into both, but it isn't the highest.") : null,
          slip('product', a * b, "That's the two numbers multiplied together. The HCF goes into both, so it can't be bigger than either.")
        ],
        worked: hcfWorking(a, b, h)
      };
    });
  }

  /* ---------- stage 2 ---------- */
  function stage2(rng) {
    var shared = [], coprime = [];
    for (var a = 2; a <= 15; a++) for (var b = a + 1; b <= 15; b++) {
      if (lcm(a, b) > 120) continue;
      (gcd(a, b) > 1 ? shared : coprime).push([a, b]);
    }
    var first = shuffle(rng, shared).slice(0, 6);
    var rest = shuffle(rng, shared.slice().filter(function (p) { return first.indexOf(p) === -1; }).concat(coprime)).slice(0, 6);
    return shuffle(rng, first.concat(rest)).map(function (p) {
      var x = rng() < 0.5 ? p : [p[1], p[0]], a = x[0], b = x[1], h = gcd(a, b), l = lcm(a, b);
      var big = Math.max(a, b), small = Math.min(a, b);
      return {
        ask: 'lcm', nums: [a, b], key: 'lcm:' + small + ',' + big,
        stem: 'Find the lowest common multiple (LCM) of ' + a + ' and ' + b + '.',
        answer: l,
        slips: [
          h > 1 ? slip('product', a * b, tex(a + ' \\times ' + b + ' = ' + (a * b)) + ' is a common multiple, but not the lowest.') : null,
          slip('hcf', h, "That's the highest common factor. The LCM is the smallest number that both go into."),
          divides(a, b) ? null : slip('one_number', big, "That's a multiple of " + big + ', but ' + small + " doesn't go into it.")
        ],
        worked: lcmWorking(a, b, l)
      };
    });
  }

  /* ---------- stage 3 ---------- */
  var PRIMES = [2, 3, 5, 7];
  function value(pf) { var v = 1; for (var i = 0; i < 4; i++) v *= Math.pow(PRIMES[i], pf[i]); return v; }
  function pfTex(pf) {
    var parts = [];
    for (var i = 0; i < 4; i++) if (pf[i]) parts.push(PRIMES[i] + (pf[i] > 1 ? '^' + pf[i] : ''));
    return parts.join(' \\times ');
  }
  function powTex(p, e) { return p + (e > 1 ? '^' + e : ''); }
  function stage3(rng) {
    var nums = [];
    for (var i = 0; i < 256; i++) {
      var pf = [i & 3, (i >> 2) & 3, (i >> 4) & 3, (i >> 6) & 3];
      if (pf.filter(Boolean).length >= 2 && value(pf) <= 500) nums.push(pf);
    }
    var pairs = [];
    for (var x = 0; x < nums.length; x++) for (var y = x + 1; y < nums.length; y++) {
      var A = nums[x], B = nums[y], sharedDiff = false, onlyOne = false;
      for (var k = 0; k < 4; k++) {
        if (A[k] && B[k] && A[k] !== B[k]) sharedDiff = true;
        if (!A[k] !== !B[k]) onlyOne = true;
      }
      if (sharedDiff && onlyOne && lcm(value(A), value(B)) <= 2000) pairs.push([A, B]);
    }
    return shuffle(rng, pairs).slice(0, 12).map(function (p, idx) {
      var A = rng() < 0.5 ? p[0] : p[1], B = A === p[0] ? p[1] : p[0];
      var a = value(A), b = value(B), h = gcd(a, b), l = lcm(a, b), ask = idx < 6 ? 'hcf' : 'lcm';
      var low = [], high = [], highShared = 1;
      for (var k = 0; k < 4; k++) {
        if (A[k] && B[k]) { low.push(powTex(PRIMES[k], Math.min(A[k], B[k]))); highShared *= Math.pow(PRIMES[k], Math.max(A[k], B[k])); }
        if (A[k] || B[k]) high.push(powTex(PRIMES[k], Math.max(A[k], B[k])));
      }
      var stem = tex('A = ' + pfTex(A)) + ' and ' + tex('B = ' + pfTex(B)) + '. Find the ' +
        (ask === 'hcf' ? 'highest common factor (HCF)' : 'lowest common multiple (LCM)') + ' of ' + tex('A') + ' and ' + tex('B') + '.';
      var worked = ask === 'hcf'
        ? ['The HCF takes each prime that is in both, at the lower of its two powers.',
           'The primes in both: ' + tex(low.join(', ')) + '. A prime in only one number is left out.',
           tex(low.join(' \\times ') + ' = ' + h) + '.']
        : ['The LCM takes every prime in either number, at the higher of its two powers.',
           'Every prime at its higher power: ' + tex(high.join(', ')) + '.',
           tex(high.join(' \\times ') + ' = ' + l) + '.'];
      return {
        ask: ask, nums: [a, b], pf: [A, B], key: ask + ':' + Math.min(a, b) + ',' + Math.max(a, b),
        stem: stem,
        answer: ask === 'hcf' ? h : l,
        slips: ask === 'hcf'
          ? [slip('lcm', l, "That's the LCM. The HCF takes the lower power of each prime the two numbers share."),
             slip('highest_powers', highShared, 'You took the higher power of each shared prime. The HCF takes the lower one.')]
          : [slip('hcf', h, "That's the HCF. The LCM takes the higher power of every prime in either number."),
             slip('product', a * b, 'That multiplies everything in both numbers together. The LCM takes each prime once, at its higher power.')],
        worked: worked
      };
    });
  }

  /* ---------- stage 4 ---------- */
  var HCF_CONTEXTS = [
    { things: ['red counters', 'blue counters'], group: 'packs', verb: 'put into identical packs', total: 'counters' },
    { things: ['tomato plants', 'pepper plants'], group: 'rows', verb: 'planted in identical rows', total: 'plants' },
    { things: ['black pens', 'blue pens'], group: 'boxes', verb: 'packed into identical boxes', total: 'pens' }
  ];
  function stage4(rng) {
    var cands = [];
    for (var x = 12; x <= 90; x++) for (var y = x + 1; y <= 90; y++) {
      if (gcd(x, y) >= 3 && x + y !== lcm(x, y)) cands.push([x, y]);
    }
    var picked = shuffle(rng, cands).slice(0, 12);
    return picked.map(function (p, idx) {
      var c = HCF_CONTEXTS[idx % 3], q = rng() < 0.5 ? p : [p[1], p[0]], x = q[0], y = q[1];
      var h = gcd(x, y), l = lcm(x, y);
      return {
        ask: 'hcf', nums: [x, y], key: 'hcf:' + Math.min(x, y) + ',' + Math.max(x, y), unit: c.group,
        stem: x + ' ' + c.things[0] + ' and ' + y + ' ' + c.things[1] + ' are ' + c.verb + ', with none left over. What is the greatest number of ' + c.group + '?',
        answer: h,
        slips: [
          slip('lcm', l, "That's the lowest common multiple. The number of " + c.group + ' has to go into both numbers exactly, so it is a common factor.'),
          slip('sum', x + y, "That's the total number of " + c.total + ', not the number of ' + c.group + '.')
        ],
        worked: ['The number of ' + c.group + ' must go into both ' + x + ' and ' + y + ' exactly: the greatest is the HCF.']
          .concat(hcfWorking(x, y, h).slice(0, 2), ['The greatest number of ' + c.group + ' is ' + tex(String(h)) + '.'])
      };
    });
  }

  /* ---------- stage 5 ---------- */
  var LCM_CONTEXTS = [
    { unit: 'minutes', stem: function (a, b) { return 'Two buses leave the station together. One leaves every ' + a + ' minutes, the other every ' + b + ' minutes. How many minutes until they next leave together?'; }, together: 'leave together' },
    { unit: 'seconds', stem: function (a, b) { return 'Two lights flash together. One flashes every ' + a + ' seconds, the other every ' + b + ' seconds. How many seconds until they next flash together?'; }, together: 'flash together' },
    { unit: 'minutes', stem: function (a, b) { return 'Two bells ring together. One rings every ' + a + ' minutes, the other every ' + b + ' minutes. How many minutes until they next ring together?'; }, together: 'ring together' }
  ];
  function stage5(rng) {
    var cands = [];
    for (var a = 4; a <= 30; a++) for (var b = a + 1; b <= 30; b++) if (lcm(a, b) <= 120) cands.push([a, b]);
    return shuffle(rng, cands).slice(0, 12).map(function (p, idx) {
      var c = LCM_CONTEXTS[idx % 3], q = rng() < 0.5 ? p : [p[1], p[0]], a = q[0], b = q[1];
      var h = gcd(a, b), l = lcm(a, b);
      return {
        ask: 'lcm', nums: [a, b], key: 'lcm:' + Math.min(a, b) + ',' + Math.max(a, b), unit: c.unit,
        stem: c.stem(a, b),
        answer: l,
        slips: [
          h > 1 ? slip('product', a * b, tex(a + ' \\times ' + b + ' = ' + (a * b)) + ' is a time they ' + c.together + ', but not the first.') : null,
          slip('hcf', h, "That's the highest common factor. They next " + c.together + ' after a time both numbers go into: a common multiple.'),
          slip('sum', a + b, 'Adding the two times does not give a time both numbers go into.')
        ],
        worked: ['They next ' + c.together + ' after the first time in both times tables: the LCM.']
          .concat(lcmWorking(a, b, l).slice(0, 2), ['They next ' + c.together + ' after ' + tex(String(l)) + ' ' + c.unit + '.'])
      };
    });
  }

  /* ---------- the banks ---------- */
  var BUILD = { 1: stage1, 2: stage2, 3: stage3, 4: stage4, 5: stage5 }, cache = {};
  function bank(stage, seed) {
    var useSeed = seed === undefined ? SEED + stage * 7919 : seed, ck = stage + ':' + useSeed;
    if (cache[ck]) return cache[ck];
    var st = STAGES[stage - 1];
    var out = BUILD[stage](makeRng(useSeed)).map(function (q, i) {
      return { stage: stage, index: i, key: q.key, ask: q.ask, nums: q.nums, pf: q.pf || null, stem: q.stem, unit: q.unit || null,
               answer: { value: q.answer }, slips: keep(q.answer, q.slips), worked: q.worked, band: st.band };
    });
    cache[ck] = out;
    return out;
  }

  /* ---------- Venn Diagrams AGAIN? (contract VENN-DIAGRAMS-AGAIN-BUILD, Jon, 29 Nov 2026: one source, canon 8.2.1) ----------
     The game's five stages, 48 items each, by prime-factor Venn diagrams. Separate from STAGES and bank(): The 6 P's reads
     only those, so its questions are unchanged. MaffsHcfLcm.venn(n) returns stage n's 48 items, fixed seed, the same every load.
       1 Fill the Venn     two numbers 12-200 over 2, 3, 5, 7, 11, as prime tiles: 24 with the shared tiles linked, 24 without
                           (at least 12 of those 24 share a prime at different powers, 2^3 v 2^2)
       2 Read it off       a filled Venn: HCF then LCM (LCM at most 1000); 24 tiles listed, 24 as powers; 4 share nothing, 2 nest
       3 From scratch      two numbers 12-150 over 2, 3, 5, 7 (the ladder's primes), LCM at most 1000; at least 24 repeat cases
       4 Which one?        word problems, 24 HCF and 24 LCM (LCM at most 400), interleaved; the choice, then the number
       5 Advanced          16 three numbers (8 with the centre given), 8 find the other number, 8 missing powers, 16 index form
     An item's regions are prime lists; a region's product is its value. Slips map a named wrong answer to its value; a slip
     equal to the answer or to an earlier slip is dropped, so a typed value never names two slips. Every HCF and LCM here is
     also recomputed by scripts/verify-venn-diagrams-again.py with separate code. */
  var VENN_STAGES = [
    { n: 1, name: 'Fill the Venn', size: 48 },
    { n: 2, name: 'Read it off', size: 48 },
    { n: 3, name: 'From scratch', size: 48 },
    { n: 4, name: 'Which one?', size: 48 },
    { n: 5, name: 'Advanced', size: 48 }
  ];
  var VENN_SEED = 20261129;
  var V_PRIMES = [2, 3, 5, 7, 11];

  function vRand(rng, n) { return Math.floor(rng() * n); }
  function vChoice(rng, a) { return a[vRand(rng, a.length)]; }
  function vSample(rng, a, k) { return shuffle(rng, a).slice(0, k); }
  function vInt(rng, lo, hi) { return lo + vRand(rng, hi - lo + 1); }
  function vProd(xs) { var p = 1; for (var i = 0; i < xs.length; i++) p *= xs[i]; return p; }
  function vLcm(a, b) { return a / gcd(a, b) * b; }
  function vNum(a, b) { return a - b; }
  function vFactor(n) {
    var out = [], d = 2;
    while (d * d <= n) { while (n % d === 0) { out.push(d); n /= d; } d++; }
    if (n > 1) out.push(n);
    return out;
  }
  function vCount(xs) { var c = {}; xs.forEach(function (p) { c[p] = (c[p] || 0) + 1; }); return c; }
  function vElems(c) {
    var out = [];
    Object.keys(c).map(Number).sort(vNum).forEach(function (p) { for (var i = 0; i < c[p]; i++) out.push(p); });
    return out;
  }
  function vRegions2(fa, fb) {
    var ca = vCount(fa), cb = vCount(fb), both = {}, oa = {}, ob = {};
    Object.keys(ca).forEach(function (p) { if (cb[p]) both[p] = Math.min(ca[p], cb[p]); });
    Object.keys(ca).forEach(function (p) { var r = ca[p] - (both[p] || 0); if (r) oa[p] = r; });
    Object.keys(cb).forEach(function (p) { var r = cb[p] - (both[p] || 0); if (r) ob[p] = r; });
    return { a: vElems(oa), both: vElems(both), b: vElems(ob) };
  }
  function vRegions3(fs) {
    var cs = fs.map(vCount), reg = { a: {}, b: {}, c: {}, ab: {}, ac: {}, bc: {}, abc: {} }, primes = {};
    cs.forEach(function (c) { Object.keys(c).forEach(function (p) { primes[p] = 1; }); });
    Object.keys(primes).forEach(function (p) {
      var n = cs.map(function (c) { return c[p] || 0; }), m = Math.min(n[0], n[1], n[2]), r = n.map(function (x) { return x - m; });
      if (m) reg.abc[p] = m;
      [[0, 1, 'ab'], [0, 2, 'ac'], [1, 2, 'bc']].forEach(function (t) {
        var k = Math.min(r[t[0]], r[t[1]]);
        if (k) { reg[t[2]][p] = k; r[t[0]] -= k; r[t[1]] -= k; }
      });
      ['a', 'b', 'c'].forEach(function (key, i) { if (r[i]) reg[key][p] = r[i]; });
    });
    var out = {};
    ['a', 'b', 'c', 'ab', 'ac', 'bc', 'abc'].forEach(function (k) { out[k] = vElems(reg[k]); });
    return out;
  }
  function vRepeatDiff(fa, fb) {
    var ca = vCount(fa), cb = vCount(fb);
    return Object.keys(ca).some(function (p) { return cb[p] && ca[p] !== cb[p]; });
  }
  function vSlips(answer, cands) {
    var out = {}, vals = [];
    cands.forEach(function (c) {
      if (c[1] === null || c[1] === answer || vals.indexOf(c[1]) >= 0) return;
      out[c[0]] = c[1]; vals.push(c[1]);
    });
    return out;
  }
  function vFail(msg) { throw new Error('MaffsHcfLcm.venn: ' + msg); }
  function vCheckTwo(id, a, b, reg) {
    if (vProd(reg.a.concat(reg.both)) !== a || vProd(reg.b.concat(reg.both)) !== b) vFail(id + ': the Venn does not rebuild ' + a + ' and ' + b);
    var h = vProd(reg.both), l = vProd(reg.a.concat(reg.both, reg.b));
    if (h !== gcd(a, b) || l !== vLcm(a, b)) vFail(id + ': Venn and gcd/lcm disagree');
    return [h, l];
  }
  function vTwoSlips(a, b, h, l, both, want) {
    if (want === 'hcf') {
      var shared = both.length ? Math.max.apply(null, both) : null;
      return vSlips(h, [['swapped', l], ['hcf_one', both.length ? 1 : null], ['largest_shared_only', shared], ['product', a * b]]);
    }
    return vSlips(l, [['swapped', h], ['product', a * b], ['larger_number', Math.max(a, b)]]);
  }
  function vNumbers(lo, hi, primes) {
    var out = {};
    for (var n = lo; n <= hi; n++) {
      var f = vFactor(n);
      if (f.length >= 2 && f.length <= 5 && f.every(function (p) { return primes.indexOf(p) >= 0; })) out[n] = f;
    }
    return out;
  }
  function vPickPairs(rng, pool, count, wantRepeat, used, o) {
    o = o || {};
    var cap = o.cap || 2, nums = Object.keys(pool).map(Number).sort(vNum), cand = [];
    for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) {
      var a = nums[i], b = nums[j], g = gcd(a, b);
      if (!!o.coprime !== (g === 1)) continue;
      if ((g === a || g === b) !== !!o.nest) continue;
      if (o.lcmMax && vLcm(a, b) > o.lcmMax) continue;
      cand.push([a, b]);
    }
    cand = shuffle(rng, cand);
    var rep = cand.filter(function (p) { return vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var oth = cand.filter(function (p) { return !vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var chosen = [], key = o.taken || {};     // o.taken: shared by one stage's calls, so no pair repeats in a stage
    function take(src, k) {
      var n = 0;
      for (var s = 0; s < src.length; s++) {
        var p = src[s];
        if (n >= k || chosen.length >= count) break;
        if (key[p] || (used[p[0]] || 0) >= cap || (used[p[1]] || 0) >= cap) continue;
        chosen.push(p); key[p] = 1;
        used[p[0]] = (used[p[0]] || 0) + 1; used[p[1]] = (used[p[1]] || 0) + 1;
        n++;
      }
      return n;
    }
    if (take(rep, wantRepeat) < wantRepeat) vFail('too few repeat pairs');
    take(oth, count - chosen.length);
    take(rep, count - chosen.length);
    if (chosen.length < count) vFail('only ' + chosen.length + ' of ' + count + ' pairs');
    return chosen.map(function (p) { return rng() < 0.5 ? p : [p[1], p[0]]; });
  }
  function vEasiest(pool) {
    return function (p, q) {
      return (pool[p[0]].length + pool[p[1]].length) - (pool[q[0]].length + pool[q[1]].length) ||
             Math.max(p[0], p[1]) - Math.max(q[0], q[1]);
    };
  }

  function vStage1(rng) {
    var pool = vNumbers(12, 200, V_PRIMES), used = {}, taken = {}, items = [];
    var halves = [[true, vPickPairs(rng, pool, 24, 6, used, { taken: taken })],
                  [false, vPickPairs(rng, pool, 24, 12, used, { taken: taken })]];
    halves.forEach(function (h) {
      h[1].sort(vEasiest(pool)).forEach(function (p) {
        var a = p[0], b = p[1], reg = vRegions2(pool[a], pool[b]), id = 's1-' + ('0' + (items.length + 1)).slice(-2);
        var hl = vCheckTwo(id, a, b, reg);
        items.push({ id: id, stage: 1, nums: [a, b], fact: [pool[a], pool[b]], linked: h[0], regions: reg,
                     repeat_diff: vRepeatDiff(pool[a], pool[b]), hcf: hl[0], lcm: hl[1] });
      });
    });
    if (items.slice(24).filter(function (i) { return i.repeat_diff; }).length < 12) vFail('s1: fewer than 12 repeat cases unlinked');
    return items;
  }
  function vTwoStage(rng, stage, pool, pairs, extra) {
    return pairs.sort(vEasiest(pool)).map(function (p, n) {
      var a = p[0], b = p[1], reg = vRegions2(pool[a], pool[b]), id = 's' + stage + '-' + ('0' + (n + 1)).slice(-2);
      var hl = vCheckTwo(id, a, b, reg), it = { id: id, stage: stage, nums: [a, b] };
      extra(it, n, pool[a], pool[b]);
      it.regions = reg; it.hcf = hl[0]; it.lcm = hl[1];
      it.slips_hcf = vTwoSlips(a, b, hl[0], hl[1], reg.both, 'hcf');
      it.slips_lcm = vTwoSlips(a, b, hl[0], hl[1], reg.both, 'lcm');
      return it;
    });
  }
  function vStage2(rng) {
    var pool = vNumbers(12, 200, V_PRIMES), used = {}, taken = {};
    // the scarce kinds first (nothing shared, one divides the other), so the cap on each number cannot starve them
    var pairs = vPickPairs(rng, pool, 4, 0, used, { coprime: true, lcmMax: 1000, taken: taken })
      .concat(vPickPairs(rng, pool, 2, 0, used, { nest: true, lcmMax: 1000, taken: taken }))
      .concat(vPickPairs(rng, pool, 42, 14, used, { lcmMax: 1000, taken: taken }));
    var items = vTwoStage(rng, 2, pool, pairs, function (it, n) { it.show = n % 2 === 0 ? 'list' : 'powers'; });
    if (items.filter(function (i) { return i.hcf === 1; }).length !== 4) vFail('s2: want exactly 4 with HCF 1');
    return items;
  }
  function vStage3(rng) {
    var pool = vNumbers(12, 150, [2, 3, 5, 7]), used = {};
    var pairs = vPickPairs(rng, pool, 48, 24, used, { cap: 3, lcmMax: 1000 });
    var items = vTwoStage(rng, 3, pool, pairs, function (it, n, fa, fb) { it.fact = [fa, fb]; it.repeat_diff = vRepeatDiff(fa, fb); });
    if (items.filter(function (i) { return i.repeat_diff; }).length < 24) vFail('s3: fewer than 24 repeat cases');
    return items;
  }

  var VENN_CONTEXTS = [
    ['packs', 'hcf', 12, 90, function (a, b) { return a + ' red pens and ' + b + ' blue pens are shared into identical packs, with none left over. What is the greatest number of packs?'; }, 'packs'],
    ['ribbon', 'hcf', 24, 150, function (a, b) { return 'Two ribbons, ' + a + ' cm and ' + b + ' cm long, are cut into pieces all the same length, with nothing left over. What is the longest each piece can be?'; }, 'cm'],
    ['tiles', 'hcf', 40, 150, function (a, b) { return 'A floor ' + a + ' cm by ' + b + ' cm is covered with identical square tiles, none of them cut. What is the largest side length the tiles can have?'; }, 'cm'],
    ['teams', 'hcf', 12, 60, function (a, b) { return a + ' boys and ' + b + ' girls are split into teams, each team with the same number of boys and the same number of girls, and nobody left out. What is the greatest number of teams?'; }, 'teams'],
    ['buses', 'lcm', 6, 30, function (a, b) { return 'One bus leaves the station every ' + a + ' minutes and another every ' + b + ' minutes. They both leave at 9:00. How many minutes later do they next leave together?'; }, 'minutes'],
    ['hotdogs', 'lcm', 4, 24, function (a, b) { return 'Hot dogs come in packs of ' + a + ' and buns in packs of ' + b + '. What is the smallest number of hot dogs you can buy and have exactly the same number of buns?'; }, 'hot dogs'],
    ['lights', 'lcm', 6, 40, function (a, b) { return 'Two lighthouses flash every ' + a + ' seconds and every ' + b + ' seconds. They flash together now. How many seconds until they next flash together?'; }, 'seconds'],
    ['laps', 'lcm', 40, 100, function (a, b) { return 'Two runners take ' + a + ' seconds and ' + b + ' seconds to lap a track. They start together on the line. After how many seconds are they next on the line together?'; }, 'seconds']
  ];
  function vStage4(rng) {
    var items = [], seen = {};
    VENN_CONTEXTS.forEach(function (c) {
      var key = c[0], want = c[1], cand = [];
      for (var a = c[2]; a <= c[3]; a++) for (var b = a + 1; b <= c[3]; b++) {
        var g = gcd(a, b);
        if (g < 2 || g === a || g === b) continue;
        if (vFactor(a).concat(vFactor(b)).some(function (p) { return p > 7; })) continue;
        if (want === 'lcm' && vLcm(a, b) > 400) continue;
        cand.push([a, b]);
      }
      var got = 0;
      shuffle(rng, cand).forEach(function (p) {
        if (got === 6 || seen[p]) return;
        seen[p] = 1; got++;
        var q = rng() < 0.5 ? [p[1], p[0]] : p, x = q[0], y = q[1], reg = vRegions2(vFactor(x), vFactor(y));
        var hl = vCheckTwo('s4-' + key + '-' + x + '-' + y, x, y, reg), ans = want === 'hcf' ? hl[0] : hl[1];
        items.push({ id: '', stage: 4, context: key, want: want, nums: [x, y], text: c[4](x, y), unit: c[5], regions: reg,
                     hcf: hl[0], lcm: hl[1], answer: ans,
                     slips: vSlips(ans, [['wrong_operation', want === 'hcf' ? hl[1] : hl[0]], ['product', x * y]]) });
      });
      if (got !== 6) vFail('s4 ' + key + ': only ' + got);
    });
    function bySize(i, j) { return Math.max(i.nums[0], i.nums[1]) - Math.max(j.nums[0], j.nums[1]); }
    var hc = items.filter(function (i) { return i.want === 'hcf'; }).sort(bySize);
    var lc = items.filter(function (i) { return i.want === 'lcm'; }).sort(bySize);
    var out = [];
    hc.forEach(function (x, k) { out = out.concat(rng() < 0.5 ? [x, lc[k]] : [lc[k], x]); });
    out.forEach(function (it, n) { it.id = 's4-' + ('0' + (n + 1)).slice(-2); });
    return out;
  }

  function vPowers(ps, e, keepZero) {
    var o = {};
    ps.forEach(function (p) { if (keepZero || e[p]) o[p] = e[p]; });
    return o;
  }
  function vFromPowers(ps, e) { return vProd(ps.map(function (p) { return Math.pow(p, e[p]); })); }
  function vStage5(rng) {
    var items = [];
    // 5a three numbers
    var pool = vNumbers(12, 200, [2, 3, 5, 7]), nums = Object.keys(pool).map(Number).sort(vNum), trip = [];
    for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) for (var k = j + 1; k < nums.length; k++) {
      var a = nums[i], b = nums[j], c = nums[k];
      if (gcd(gcd(a, b), c) < 2 || vLcm(vLcm(a, b), c) > 2000) continue;
      if (b % a === 0 || c % a === 0 || c % b === 0) continue;
      var r3 = vRegions3([pool[a], pool[b], pool[c]]);
      if (!r3.ab.length && !r3.ac.length && !r3.bc.length) continue;
      trip.push([a, b, c]);
    }
    var used = {}, chosen = [];
    shuffle(rng, trip).forEach(function (t) {
      if (chosen.length === 16 || t.some(function (x) { return (used[x] || 0) >= 2; })) return;
      chosen.push(t); t.forEach(function (x) { used[x] = (used[x] || 0) + 1; });
    });
    if (chosen.length !== 16) vFail('s5 three: only ' + chosen.length);
    chosen.sort(function (p, q) { return Math.max.apply(null, p) - Math.max.apply(null, q); }).forEach(function (t, n) {
      var fs = [pool[t[0]], pool[t[1]], pool[t[2]]], reg = vRegions3(fs);
      ['a', 'b', 'c'].forEach(function (key, idx) {
        var inside = Object.keys(reg).filter(function (r) { return r.indexOf(key) >= 0; });
        if (vProd([].concat.apply([], inside.map(function (r) { return reg[r]; }))) !== t[idx]) vFail('s5 three ' + n + ': rebuild ' + key);
      });
      var h = vProd(reg.abc), l = vProd([].concat.apply([], Object.keys(reg).map(function (r) { return reg[r]; })));
      if (h !== gcd(gcd(t[0], t[1]), t[2]) || l !== vLcm(vLcm(t[0], t[1]), t[2])) vFail('s5 three ' + n + ': Venn and gcd/lcm disagree');
      items.push({ id: '', stage: 5, kind: 'three', nums: t, fact: fs, centre_given: n % 2 === 0, regions: reg, hcf: h, lcm: l,
                   slips_hcf: vSlips(h, [['swapped', l], ['pair_hcf', gcd(t[0], t[1])], ['hcf_one', 1]]),
                   slips_lcm: vSlips(l, [['swapped', h], ['product', t[0] * t[1] * t[2]], ['pair_lcm', vLcm(t[0], t[1])]]) });
    });
    // 5b find the other number
    var cand = [];
    for (i = 0; i < nums.length; i++) for (j = i + 1; j < nums.length; j++) {
      var g = gcd(nums[i], nums[j]);
      if (g >= 2 && g !== nums[i] && g !== nums[j]) cand.push([nums[i], nums[j]]);
    }
    var got = 0, seenN = {};
    shuffle(rng, cand).forEach(function (p) {
      if (got === 8 || seenN[p[0]] || seenN[p[1]]) return;
      seenN[p[0]] = seenN[p[1]] = 1;
      var a = p[0], b = p[1], h = gcd(a, b), l = vLcm(a, b);
      if (h * l / a !== b) vFail('backwards ' + a + ' ' + b);
      for (var x = 1; x <= l; x++) if (x !== b && l % x === 0 && gcd(a, x) === h && vLcm(a, x) === l) vFail('backwards ' + a + ' ' + b + ': not unique');
      items.push({ id: '', stage: 5, kind: 'other_number', given: a, hcf: h, lcm: l, answer: b,
                   slips: vSlips(b, [['h_times_l', h * l], ['l_over_h', l / h], ['l_over_a_only', l / a]]) });
      got++;
    });
    if (got !== 8) vFail('s5 other number: only ' + got);
    // 5b missing powers: a's power of one prime and b's power of another, from the HCF and LCM in index form
    var seenP = {}, tries = 0;
    got = 0;
    while (got < 8 && tries++ < 5000) {
      var ps = vSample(rng, [2, 3, 5, 7], 3), ea = {}, eb = {};
      ps.forEach(function (q) { ea[q] = vInt(rng, 0, 3); });
      ps.forEach(function (q) { eb[q] = vInt(rng, 0, 3); });
      if (!ps.every(function (q) { return ea[q] || eb[q]; })) continue;
      if (!ea[ps[0]] || !eb[ps[1]]) continue;
      if (ps.every(function (q) { return ea[q] === eb[q]; })) continue;          // the two numbers must differ
      var hp = {}, lp = {};
      ps.forEach(function (q) { hp[q] = Math.min(ea[q], eb[q]); lp[q] = Math.max(ea[q], eb[q]); });
      var sols = [];
      for (var x = 0; x <= 6; x++) for (var y = 0; y <= 6; y++) {
        var ta = Object.assign({}, ea), tb = Object.assign({}, eb);
        ta[ps[0]] = x; tb[ps[1]] = y;
        if (ps.every(function (q) { return Math.min(ta[q], tb[q]) === hp[q] && Math.max(ta[q], tb[q]) === lp[q]; })) sols.push([x, y]);
      }
      if (sols.length !== 1) continue;
      var av = vFromPowers(ps, ea), bv = vFromPowers(ps, eb);
      if (av > 5000 || bv > 5000) continue;
      var pk = JSON.stringify([vPowers(ps, ea, true), vPowers(ps, eb, true)]);
      if (seenP[pk]) continue;
      seenP[pk] = 1;
      if (vFromPowers(ps, hp) !== gcd(av, bv) || vFromPowers(ps, lp) !== vLcm(av, bv)) vFail('missing powers: gcd/lcm disagree');
      items.push({ id: '', stage: 5, kind: 'missing_powers', a_powers: vPowers(ps, ea, true), b_powers: vPowers(ps, eb, true),
                   hidden: [['a', ps[0]], ['b', ps[1]]], hcf_powers: vPowers(ps, hp, true), lcm_powers: vPowers(ps, lp, true),
                   answer: [ea[ps[0]], eb[ps[1]]] });
      got++;
    }
    if (got !== 8) vFail('s5 missing powers: only ' + got);
    // 5c index form only: always a shared prime at different powers
    got = 0;
    while (got < 16) {
      ps = vSample(rng, V_PRIMES, vChoice(rng, [3, 3, 4])).sort(vNum);
      ea = {}; eb = {};
      ps.forEach(function (q) { ea[q] = vInt(rng, 0, 4); });
      ps.forEach(function (q) { eb[q] = vInt(rng, 0, 4); });
      if (!ps.every(function (q) { return ea[q] || eb[q]; })) continue;
      if (!ps.some(function (q) { return ea[q] && eb[q] && ea[q] !== eb[q]; })) continue;
      var sa = 0, sb = 0;
      ps.forEach(function (q) { sa += ea[q]; sb += eb[q]; });
      if (sa < 3 || sb < 3) continue;
      pk = JSON.stringify([vPowers(ps, ea, true), vPowers(ps, eb, true)]);
      if (seenP[pk]) continue;
      seenP[pk] = 1;
      hp = {}; lp = {};
      ps.forEach(function (q) { hp[q] = Math.min(ea[q], eb[q]); lp[q] = Math.max(ea[q], eb[q]); });
      items.push({ id: '', stage: 5, kind: 'index_form', a_powers: vPowers(ps, ea), b_powers: vPowers(ps, eb),
                   hcf_powers: vPowers(ps, hp), lcm_powers: vPowers(ps, lp) });
      got++;
    }
    items.forEach(function (it, n) { it.id = 's5-' + ('0' + (n + 1)).slice(-2); });
    return items;
  }

  var VENN_BUILD = { 1: vStage1, 2: vStage2, 3: vStage3, 4: vStage4, 5: vStage5 }, vCache = {};
  function venn(stage) {
    if (!VENN_BUILD[stage]) throw new Error('MaffsHcfLcm.venn: no stage ' + stage);
    if (!vCache[stage]) vCache[stage] = VENN_BUILD[stage](makeRng(VENN_SEED + stage * 7919));
    return vCache[stage];
  }

  root.MaffsHcfLcm = { STAGES: STAGES, makeRng: makeRng, bank: bank, gcd: gcd, lcm: lcm, VENN_STAGES: VENN_STAGES, venn: venn };
})(typeof window !== 'undefined' ? window : globalThis);
