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

  /* ---------- Venn Diagrams AGAIN? (contract VENN-DIAGRAMS-AGAIN-REBUILD, Jon, 2 Dec 2026: one source, canon 8.2.1) ----------
     The game's seven stages, 48 items each, by prime-factor Venn diagrams. Separate from STAGES and bank(): The 6 P's reads
     only those, so its questions are unchanged. MaffsHcfLcm.venn(n) returns stage n's 48 items, fixed seed, the same every load.

     Two kinds of pair. No pair of numbers comes twice in a stage, and no number has more than five prime factors (counted
     with repeats), so a region of the diagram never needs more than its slots.
       small    two numbers 12-100 over 2, 3, 5, 7, each with at least three prime factors (counted with repeats), sharing
                at least one prime, neither dividing the other, LCM at most 360; at least 24 of a stage's 48 share a prime
                at different powers (2^3 against 2^2). Done without a calculator.
       bigger   two numbers 12-150 over 2, 3, 5, 7, 11, LCM at most 1000, neither dividing the other; at most 4 pairs a
                stage share nothing (HCF 1). Done with a calculator.

       1 Fill the Venn                    small: each number's primes (fact) and its index form (powers), and the regions
       2 Read it off                      small: a filled Venn, HCF then LCM; 24 with the tiles listed, 24 as powers
       3 Read it off, bigger numbers      bigger: as 2; exactly 4 share nothing
       4 From scratch                     small: the ladder first, then the Venn, then HCF and LCM
       5 From scratch, bigger numbers     bigger: as 4; every pair shares a prime
       6 Which one?                       small: word problems, 24 HCF and 24 LCM interleaved, six of each context, each
                                          pair inside its context's own range; the choice, then the value of the one asked
       7 Higher: pick the powers          index form over 2, 3, 5, 7, 11, powers 1 to 4: 32 with two numbers (16 HCF, 16 LCM)
                                          and 16 with three (8 HCF, 8 LCM); every pair or triple shares a prime at different
                                          powers; every answer at most 999,999,999 (a calculator shows it exactly)

     An item's regions are prime lists; a region's product is its value. Slips map a named wrong answer to its value; a slip
     equal to the answer or to an earlier slip is dropped, so a value never names two slips. Stage 7's slips are the values
     of the named wrong picks: for an HCF, the higher power of each shared prime (higher_power) and every prime in any of
     the numbers at its lowest power there (unshared_prime); for an LCM, every prime at its lowest power (lower_power) and
     only the primes in all of the numbers, at their highest power (prime_left_out). Every HCF, LCM and slip here is also
     recomputed by scripts/verify-venn-diagrams-again.py with separate code. */
  var VENN_STAGES = [
    { n: 1, name: 'Fill the Venn', size: 48 },
    { n: 2, name: 'Read it off', size: 48 },
    { n: 3, name: 'Read it off, bigger numbers', size: 48 },
    { n: 4, name: 'From scratch', size: 48 },
    { n: 5, name: 'From scratch, bigger numbers', size: 48 },
    { n: 6, name: 'Which one?', size: 48 },
    { n: 7, name: 'Higher: pick the powers', size: 48 }
  ];
  var VENN_SEED = 20261202;
  var V_PRIMES = [2, 3, 5, 7, 11];
  var V_SMALL = { lo: 12, hi: 100, primes: [2, 3, 5, 7], minFactors: 3, lcmMax: 360 };
  var V_BIGGER = { lo: 12, hi: 150, primes: V_PRIMES, minFactors: 2, lcmMax: 1000 };
  var V_MAX_FACTORS = 5, V_VALUE_MAX = 999999999;

  function vRand(rng, n) { return Math.floor(rng() * n); }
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
  // Every number of a kind (V_SMALL, V_BIGGER) with its prime factors: { n: [primes] }.
  function vNumbers(kind) {
    var out = {};
    for (var n = kind.lo; n <= kind.hi; n++) {
      var f = vFactor(n);
      if (f.length >= kind.minFactors && f.length <= V_MAX_FACTORS && f.every(function (p) { return kind.primes.indexOf(p) >= 0; })) out[n] = f;
    }
    return out;
  }
  // count pairs from the pool, enumerated then shuffled: wantRepeat of them at least sharing a prime at different powers,
  // no number more than cap times, none already in taken. o.coprime: only pairs that share nothing (else none do).
  function vPickPairs(rng, pool, count, wantRepeat, used, o) {
    var nums = Object.keys(pool).map(Number).sort(vNum), cand = [];
    for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) {
      var a = nums[i], b = nums[j], g = gcd(a, b);
      if (!!o.coprime !== (g === 1)) continue;
      if (g === a || g === b) continue;
      if (vLcm(a, b) > o.lcmMax) continue;
      cand.push([a, b]);
    }
    cand = shuffle(rng, cand);
    var rep = cand.filter(function (p) { return vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var oth = cand.filter(function (p) { return !vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var chosen = [], key = o.taken;
    function take(src, k) {
      var n = 0;
      for (var s = 0; s < src.length; s++) {
        var p = src[s];
        if (n >= k || chosen.length >= count) break;
        if (key[p] || (used[p[0]] || 0) >= o.cap || (used[p[1]] || 0) >= o.cap) continue;
        chosen.push(p); key[p] = 1;
        used[p[0]] = (used[p[0]] || 0) + 1; used[p[1]] = (used[p[1]] || 0) + 1;
        n++;
      }
      return n;
    }
    if (take(rep, wantRepeat) < wantRepeat) vFail('too few pairs at different powers');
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
  function vId(stage, n) { return 's' + stage + '-' + ('0' + (n + 1)).slice(-2); }
  // One two-number item: the numbers, each one's primes and index form, the regions, HCF, LCM and both sets of slips.
  function vTwoItem(id, stage, a, b, fa, fb) {
    var reg = vRegions2(fa, fb), hl = vCheckTwo(id, a, b, reg);
    return { id: id, stage: stage, nums: [a, b], fact: [fa, fb], powers: [vCount(fa), vCount(fb)], regions: reg,
             repeat_diff: vRepeatDiff(fa, fb), hcf: hl[0], lcm: hl[1],
             slips_hcf: vTwoSlips(a, b, hl[0], hl[1], reg.both, 'hcf'), slips_lcm: vTwoSlips(a, b, hl[0], hl[1], reg.both, 'lcm') };
  }
  function vTwoStage(stage, pool, pairs) {
    return pairs.sort(vEasiest(pool)).map(function (p, n) { return vTwoItem(vId(stage, n), stage, p[0], p[1], pool[p[0]], pool[p[1]]); });
  }
  function vSmallStage(rng, stage) {
    var pool = vNumbers(V_SMALL);
    var items = vTwoStage(stage, pool, vPickPairs(rng, pool, 48, 24, {}, { cap: 5, lcmMax: V_SMALL.lcmMax, taken: {} }));
    if (items.filter(function (i) { return i.repeat_diff; }).length < 24) vFail('s' + stage + ': fewer than 24 pairs at different powers');
    return items;
  }
  function vBiggerStage(rng, stage, coprime) {
    var pool = vNumbers(V_BIGGER), used = {}, taken = {};
    // the pairs that share nothing first, so the cap on each number cannot starve them
    var pairs = (coprime ? vPickPairs(rng, pool, coprime, 0, used, { coprime: true, cap: 3, lcmMax: V_BIGGER.lcmMax, taken: taken }) : [])
      .concat(vPickPairs(rng, pool, 48 - coprime, 16, used, { cap: 3, lcmMax: V_BIGGER.lcmMax, taken: taken }));
    var items = vTwoStage(stage, pool, pairs);
    if (items.filter(function (i) { return i.hcf === 1; }).length !== coprime) vFail('s' + stage + ': want exactly ' + coprime + ' with HCF 1');
    return items;
  }
  // Stages 2 and 3 show the filled diagram two ways in turn: every tile listed, or each prime once with its power.
  function vShow(items) { items.forEach(function (it, n) { it.show = n % 2 === 0 ? 'list' : 'powers'; }); return items; }
  function vStage1(rng) { return vSmallStage(rng, 1); }
  function vStage2(rng) { return vShow(vSmallStage(rng, 2)); }
  function vStage3(rng) { return vShow(vBiggerStage(rng, 3, 4)); }
  function vStage4(rng) { return vSmallStage(rng, 4); }
  function vStage5(rng) { return vBiggerStage(rng, 5, 0); }

  // [key, the measure, the context's own range, the question, the answer's unit]
  var VENN_CONTEXTS = [
    ['packs', 'hcf', 12, 90, function (a, b) { return a + ' red and ' + b + ' blue pens are shared into identical packs, none left over. What is the greatest number of packs?'; }, 'packs'],
    ['ribbon', 'hcf', 24, 150, function (a, b) { return 'Ribbons of ' + a + ' cm and ' + b + ' cm are cut into equal pieces, none left over. What is the longest a piece can be?'; }, 'cm'],
    ['tiles', 'hcf', 40, 150, function (a, b) { return 'A floor ' + a + ' cm by ' + b + ' cm is covered with identical square tiles, none cut. What is the largest side the tiles can have?'; }, 'cm'],
    ['teams', 'hcf', 12, 60, function (a, b) { return a + ' boys and ' + b + ' girls are split into identical teams, nobody left out. What is the greatest number of teams?'; }, 'teams'],
    ['buses', 'lcm', 6, 30, function (a, b) { return 'Buses leave every ' + a + ' minutes and every ' + b + ' minutes, both at 9:00. How many minutes until they next leave together?'; }, 'minutes'],
    ['hotdogs', 'lcm', 4, 24, function (a, b) { return 'Hot dogs come in packs of ' + a + ' and buns in packs of ' + b + '. What is the fewest hot dogs you can buy with exactly as many buns?'; }, 'hot dogs'],
    ['lights', 'lcm', 6, 40, function (a, b) { return 'Two lighthouses flash every ' + a + ' seconds and every ' + b + ' seconds, together now. How long until they next flash together?'; }, 'seconds'],
    ['laps', 'lcm', 40, 100, function (a, b) { return 'Two runners lap a track in ' + a + ' seconds and ' + b + ' seconds, starting together. When are they next on the line together?'; }, 'seconds']
  ];
  function vStage6(rng) {
    var pool = vNumbers(V_SMALL), nums = Object.keys(pool).map(Number).sort(vNum), items = [], seen = {};
    // The contexts with the fewest pairs to choose from first, so an earlier context cannot take the pairs a later one needs.
    var order = VENN_CONTEXTS.map(function (c) {
      var cand = [];
      for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) {
        var a = nums[i], b = nums[j], g = gcd(a, b);
        if (a < c[2] || b > c[3] || g === 1 || g === a || g === b || vLcm(a, b) > V_SMALL.lcmMax) continue;
        cand.push([a, b]);
      }
      return [c, cand];
    }).sort(function (x, y) { return x[1].length - y[1].length; });
    order.forEach(function (oc) {
      var c = oc[0], cand = shuffle(rng, oc[1]), got = [];
      function take(want, k) {
        cand.forEach(function (p) {
          if (got.length >= k || seen[p] || (want !== null && vRepeatDiff(pool[p[0]], pool[p[1]]) !== want)) return;
          seen[p] = 1; got.push(p);
        });
      }
      take(true, 3);                 // three of each context at different powers: 24 of the stage's 48 at least
      take(null, 6);
      if (got.length !== 6) vFail('s6 ' + c[0] + ': only ' + got.length);
      got.forEach(function (p) {
        var q = rng() < 0.5 ? [p[1], p[0]] : p, it = vTwoItem('', 6, q[0], q[1], pool[q[0]], pool[q[1]]);
        it.context = c[0]; it.want = c[1]; it.text = c[4](q[0], q[1]); it.unit = c[5];
        it.answer = c[1] === 'hcf' ? it.hcf : it.lcm;
        it.slips = vSlips(it.answer, [['wrong_operation', c[1] === 'hcf' ? it.lcm : it.hcf], ['product', q[0] * q[1]]]);
        delete it.slips_hcf; delete it.slips_lcm;
        items.push(it);
      });
    });
    if (items.filter(function (i) { return i.repeat_diff; }).length < 24) vFail('s6: fewer than 24 pairs at different powers');
    function bySize(i, j) { return Math.max(i.nums[0], i.nums[1]) - Math.max(j.nums[0], j.nums[1]) || Math.min(i.nums[0], i.nums[1]) - Math.min(j.nums[0], j.nums[1]); }
    var hc = items.filter(function (i) { return i.want === 'hcf'; }).sort(bySize);
    var lc = items.filter(function (i) { return i.want === 'lcm'; }).sort(bySize);
    var out = [];
    hc.forEach(function (x, k) { out = out.concat(rng() < 0.5 ? [x, lc[k]] : [lc[k], x]); });
    out.forEach(function (it, n) { it.id = vId(6, n); });
    return out;
  }

  // Stage 7. A number is its powers, { prime: power }, powers 1 to 4; a prime it does not have is not in the object.
  function vPowValue(pw) { var v = 1; Object.keys(pw).forEach(function (p) { v *= Math.pow(Number(p), pw[p]); }); return v; }
  function vMeasures(list) {
    var all = {}, any = {}, hcf = {}, lcm = {}, hiShared = {}, loAny = {};
    list.forEach(function (pw) { Object.keys(pw).forEach(function (p) { any[p] = 1; }); });
    Object.keys(any).forEach(function (p) {
      var es = list.map(function (pw) { return pw[p] || 0; }), has = es.filter(Boolean);
      lcm[p] = Math.max.apply(null, es);
      loAny[p] = Math.min.apply(null, has);
      if (has.length === list.length) { all[p] = 1; hcf[p] = Math.min.apply(null, es); hiShared[p] = lcm[p]; }
    });
    return { hcf: hcf, lcm: lcm, hiShared: hiShared, loAny: loAny };
  }
  function vPickPowers(rng, howMany, count, want, seen, first) {
    var out = [], tries = 0;
    while (out.length < count && tries++ < 20000) {          // bounded: tries advances on every pass, whatever is drawn
      var ps = shuffle(rng, V_PRIMES).slice(0, 3 + vRand(rng, 2)).sort(vNum);
      var list = [];
      for (var n = 0; n < howMany; n++) {
        var pw = {};
        ps.forEach(function (p) { var e = vRand(rng, 5); if (e) pw[p] = e; });
        list.push(pw);
      }
      if (list.some(function (pw) { return Object.keys(pw).length < 2; })) continue;
      if (!ps.every(function (p) { return list.some(function (pw) { return pw[p]; }); })) continue;
      // a prime in every number, not at the same power in all of them
      if (!ps.some(function (p) { var es = list.map(function (pw) { return pw[p] || 0; }); return es.every(Boolean) && Math.min.apply(null, es) !== Math.max.apply(null, es); })) continue;
      var m = vMeasures(list), ans = want === 'hcf' ? m.hcf : m.lcm, value = vPowValue(ans);
      if (vPowValue(m.lcm) > V_VALUE_MAX) continue;           // so every number, and each slip, is exact too
      // no number is the answer itself (it would be read off, not worked out)
      if (list.some(function (pw) { return vPowValue(pw) === value; })) continue;
      var key = JSON.stringify(list.map(function (pw) { return JSON.stringify(pw); }).sort());
      if (seen[key]) continue;
      seen[key] = 1;
      var slips = want === 'hcf'
        ? vSlips(value, [['higher_power', vPowValue(m.hiShared)], ['unshared_prime', vPowValue(m.loAny)]])
        : vSlips(value, [['lower_power', vPowValue(m.loAny)], ['prime_left_out', vPowValue(m.hiShared)]]);
      var it = { id: vId(7, first + out.length), stage: 7, kind: howMany === 2 ? 'two' : 'three', want: want, powers: list,
                 nums: list.map(vPowValue), answer_powers: ans, answer: value, slips: slips };
      if (howMany === 2) {
        var fs = list.map(function (pw) { return vElems(pw); });
        it.regions = vRegions2(fs[0], fs[1]);
        if (vProd(it.regions.both) !== vPowValue(m.hcf) || vProd(it.regions.a.concat(it.regions.both, it.regions.b)) !== vPowValue(m.lcm)) vFail(it.id + ': Venn and powers disagree');
      }
      out.push(it);
    }
    if (out.length < count) vFail('s7: only ' + out.length + ' of ' + count + ' (' + howMany + ' numbers, ' + want + ')');
    return out;
  }
  function vStage7(rng) {
    var seen = {}, items = [];
    [[2, 16, 'hcf'], [2, 16, 'lcm'], [3, 8, 'hcf'], [3, 8, 'lcm']].forEach(function (g) {
      items = items.concat(vPickPowers(rng, g[0], g[1], g[2], seen, items.length));
    });
    return items;
  }

  var VENN_BUILD = { 1: vStage1, 2: vStage2, 3: vStage3, 4: vStage4, 5: vStage5, 6: vStage6, 7: vStage7 }, vCache = {};
  function venn(stage) {
    if (!VENN_BUILD[stage]) throw new Error('MaffsHcfLcm.venn: no stage ' + stage);
    if (!vCache[stage]) vCache[stage] = VENN_BUILD[stage](makeRng(VENN_SEED + stage * 7919));
    return vCache[stage];
  }

  root.MaffsHcfLcm = { STAGES: STAGES, makeRng: makeRng, bank: bank, gcd: gcd, lcm: lcm, VENN_STAGES: VENN_STAGES, venn: venn };
})(typeof window !== 'undefined' ? window : globalThis);
