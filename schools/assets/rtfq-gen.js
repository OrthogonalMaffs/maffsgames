/* RTFQ: Read The Full Question: the question bank (docs/history/contracts/2026-12-29-rtfq.md, PR 1; 29 Dec 2026).
 *
 * One module, no DOM, fixed seed. scripts/verify-rtfq.py recomputes every right and misread answer from the numbers
 * PRINTED in the item's own question, with separate code.
 *
 *   MaffsRTFQ.STAGES                four stages (name, mode)
 *   MaffsRTFQ.bank(stage)           the items of a stage (48 each); names are still {N} and {S}
 *   MaffsRTFQ.session(stage, seed)  8 items for a run: easiest first, no two of one template, no name twice
 *   MaffsRTFQ.LINES                 the game's voice, Friday's lines, word for word as Jon approved them (RTFQ-FRIDAY)
 *
 * In a question, [[ ]] marks a tappable phrase; item.trap is the one that changes the answer. {N} is the person in the
 * question and {S} the student whose working is marked. Stages 1, 2 and 4: answer, misread, working (the right
 * method), student (the misreader's lines, arithmetic correct). Stage 3: lines, wrong (the first wrong line, 0 based),
 * fix (that line put right), answer, misread (what the working ends on).
 * kind: 'number' | 'money' | 'fraction' | 'simplest' (form matters) | 'pi' | 'roots' | 'point' (two values).
 */
(function (root) {
  'use strict';

  var SEED = 20261229;
  var NAMES = ['Aisha', 'Ben', 'Chloe', 'Dan', 'Ella', 'Femi', 'Grace', 'Harvey', 'Imran', 'Jade', 'Kai', 'Lauren',
    'Musa', 'Nadia', 'Owen', 'Priya', 'Reece', 'Sana', 'Tyler', 'Yusuf'];
  var STAGES = [
    { name: 'Find the words', mode: 'stage-1' },
    { name: 'What did they do wrong?', mode: 'stage-2' },
    { name: 'Which line went wrong?', mode: 'stage-3' },
    { name: 'Higher', mode: 'stage-4' }
  ];

  /* ---------- helpers ---------- */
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
  function int(r, lo, hi) { return lo + Math.floor(r() * (hi - lo + 1)); }
  function pick(r, a) { return a[int(r, 0, a.length - 1)]; }
  function shuffle(r, a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
  function frac(n, d) { var g = gcd(n, d); if (d < 0) g = -g; n /= g; d /= g; return d === 1 ? String(n) : n + '/' + d; }
  // where a working ends on a fraction: as the answer is stored, so 10/15 is followed by 2/3
  function ends(n, d) { var s = n + '/' + d; return frac(n, d) === s ? s : s + ' = ' + frac(n, d); }
  // a decimal without floating-point tails
  function dec(x) { return String(Math.round(x * 1e6) / 1e6); }
  // money from pence: £12, £6.95
  function gbp(p) { return '£' + (p % 100 === 0 ? String(p / 100) : (p / 100).toFixed(2)); }
  function money(p) { return p % 100 === 0 ? String(p / 100) : (p / 100).toFixed(2); }
  function signed(n) { return n < 0 ? '−' + (-n) : String(n); }
  function plus(n) { return n < 0 ? ' − ' + (-n) : ' + ' + n; }

  /* ---------- Stages 1 and 2: the sixteen misreadings, easiest first ----------
   * gen(r) -> numbers; text[0..2] are Stage 1's three contexts, text[3..5] Stage 2's. */
  var READ = [
    { t: 'how-many-more', trap: 'How many more', kind: 'number',
      gen: function (r) { var b = int(r, 13, 45); return { a: b + int(r, 8, 30), b: b }; },
      text: [
        function (v) { return 'At a show there are [[' + v.a + ' adults]] and [[' + v.b + ' children]]. [[How many more]] adults than children [[are there]]?'; },
        function (v) { return 'A café sells [[' + v.a + ' teas]] and [[' + v.b + ' coffees]]. [[How many more]] teas than coffees [[does it sell]]?'; },
        function (v) { return '{N} has [[' + v.a + ' stickers]] and a friend has [[' + v.b + ' stickers]]. [[How many more]] stickers [[does {N} have]]?'; },
        function (v) { return 'A car park holds [[' + v.a + ' cars]] and [[' + v.b + ' vans]]. [[How many more]] cars than vans [[are there]]?'; },
        function (v) { return 'A club has [[' + v.a + ' seniors]] and [[' + v.b + ' juniors]]. [[How many more]] seniors than juniors [[are in the club]]?'; },
        function (v) { return 'A library lends [[' + v.a + ' novels]] and [[' + v.b + ' comics]]. [[How many more]] novels than comics [[does it lend]]?'; }
      ],
      right: function (v) { return String(v.a - v.b); }, wrong: function (v) { return String(v.a + v.b); },
      working: function (v) { return [v.a + ' − ' + v.b + ' = ' + (v.a - v.b)]; },
      student: function (v) { return [v.a + ' + ' + v.b + ' = ' + (v.a + v.b)]; },
      says: function (v) { return (v.a + v.b) + ' is how many altogether. The question asks how many MORE.'; },
      why: 'How many more means the difference, so subtract.' },

    { t: 'change', trap: 'change', kind: 'money',
      gen: function (r) { var n = int(r, 2, 4), p = 5 * int(r, 25, 99); var note = n * p < 1000 ? 1000 : 2000; return n * p < note && 2 * n * p !== note ? { n: n, p: p, note: note } : null; },
      text: [
        function (v) { return '{N} buys [[' + v.n + ' notebooks]] at [[' + gbp(v.p) + ' each]] and pays with a [[' + gbp(v.note) + ' note]]. How much [[change]] does {N} get?'; },
        function (v) { return '{N} orders [[' + v.n + ' sandwiches]] at [[' + gbp(v.p) + ' each]] and hands over a [[' + gbp(v.note) + ' note]]. How much [[change]] is due?'; },
        function (v) { return 'Tickets cost [[' + gbp(v.p) + ' each]]. {N} buys [[' + v.n + ' tickets]] with a [[' + gbp(v.note) + ' note]]. How much [[change]] does {N} get?'; },
        function (v) { return '{N} buys [[' + v.n + ' magazines]] at [[' + gbp(v.p) + ' each]] and pays with a [[' + gbp(v.note) + ' note]]. How much [[change]] does {N} get?'; },
        function (v) { return '{N} gets [[' + v.n + ' smoothies]] at [[' + gbp(v.p) + ' each]] and gives the till a [[' + gbp(v.note) + ' note]]. What [[change]] comes back?'; },
        function (v) { return 'Plants cost [[' + gbp(v.p) + ' each]]. {N} takes [[' + v.n + ' plants]] and pays with a [[' + gbp(v.note) + ' note]]. How much [[change]] is there?'; }
      ],
      right: function (v) { return money(v.note - v.n * v.p); }, wrong: function (v) { return money(v.n * v.p); },
      working: function (v) { return [v.n + ' × ' + money(v.p) + ' = ' + money(v.n * v.p), money(v.note) + ' − ' + money(v.n * v.p) + ' = ' + money(v.note - v.n * v.p)]; },
      student: function (v) { return [v.n + ' × ' + money(v.p) + ' = ' + money(v.n * v.p)]; },
      says: function (v) { return gbp(v.n * v.p) + ' is the cost. The question asks for the CHANGE.'; },
      why: 'Change is what is left from the note after paying.' },

    { t: 'there-and-back', trap: 'each way', kind: 'number',
      gen: function (r) { return { m: int(r, 6, 48), d: int(r, 3, 6) }; },
      text: [
        function (v) { return '{N} drives [[' + v.m + ' miles]] [[each way]] to work on [[' + v.d + ' days]] a week. How many miles is that [[in a week]]?'; },
        function (v) { return '{N} cycles [[' + v.m + ' km]] [[each way]] to college on [[' + v.d + ' days]] a week. How many kilometres is that [[in a week]]?'; },
        function (v) { return 'A bus route is [[' + v.m + ' miles]] [[each way]]. {N} rides it to a job on [[' + v.d + ' days]] a week. How many miles is that [[in a week]]?'; },
        function (v) { return 'A ferry crossing is [[' + v.m + ' km]] [[each way]]. {N} goes to work on it [[' + v.d + ' days]] a week. How many kilometres is that [[in a week]]?'; },
        function (v) { return '{N} skates [[' + v.m + ' km]] [[each way]] to a rink on [[' + v.d + ' days]] a week. How many kilometres is that [[in a week]]?'; },
        function (v) { return 'A courier travels [[' + v.m + ' miles]] [[each way]] to a depot on [[' + v.d + ' days]] a week. How many miles is that [[in a week]]?'; }
      ],
      right: function (v) { return String(2 * v.m * v.d); }, wrong: function (v) { return String(v.m * v.d); },
      working: function (v) { return ['2 × ' + v.m + ' = ' + (2 * v.m), (2 * v.m) + ' × ' + v.d + ' = ' + (2 * v.m * v.d)]; },
      student: function (v) { return [v.m + ' × ' + v.d + ' = ' + (v.m * v.d)]; },
      says: function (v) { return (v.m * v.d) + ' counts one way only. EACH WAY means there and back.'; },
      why: 'Each way means the distance is travelled twice a day.' },

    { t: 'perimeter', trap: 'perimeter', kind: 'number',
      gen: function (r) { var w = int(r, 3, 9), l = w + int(r, 2, 9); return l * w !== 2 * (l + w) ? { l: l, w: w } : null; },
      text: [
        function (v) { return 'A [[rectangle]] is [[' + v.l + ' cm]] long and [[' + v.w + ' cm]] wide. Work out its [[perimeter]] in cm.'; },
        function (v) { return 'A [[photo frame]] is [[' + v.l + ' inches]] long and [[' + v.w + ' inches]] wide. Work out its [[perimeter]] in inches.'; },
        function (v) { return 'A [[garden]] is a rectangle [[' + v.l + ' m]] by [[' + v.w + ' m]]. Find the [[perimeter]] in metres.'; },
        function (v) { return 'A [[pitch]] for training is [[' + v.l + ' m]] long and [[' + v.w + ' m]] wide. Find its [[perimeter]] in metres.'; },
        function (v) { return 'A [[poster]] is a rectangle [[' + v.l + ' cm]] by [[' + v.w + ' cm]]. Work out the [[perimeter]] in cm.'; },
        function (v) { return 'A [[dog run]] is [[' + v.l + ' m]] long and [[' + v.w + ' m]] wide. What is its [[perimeter]] in metres?'; }
      ],
      right: function (v) { return String(2 * (v.l + v.w)); }, wrong: function (v) { return String(v.l * v.w); },
      working: function (v) { return [v.l + ' + ' + v.w + ' + ' + v.l + ' + ' + v.w + ' = ' + (2 * (v.l + v.w))]; },
      student: function (v) { return [v.l + ' × ' + v.w + ' = ' + (v.l * v.w)]; },
      says: function (v) { return (v.l * v.w) + ' is the area. The question asks for the PERIMETER.'; },
      why: 'The perimeter is the distance all the way round, so add the four sides.' },

    { t: 'fixed-charge', trap: 'for the whole order', kind: 'money',
      gen: function (r) { return { n: int(r, 3, 8), p: 100 * int(r, 4, 14), f: 100 * int(r, 2, 6) }; },
      text: [
        function (v) { return '{N} orders [[' + v.n + ' tickets]] at [[' + gbp(v.p) + ' each]], plus one booking fee of [[' + gbp(v.f) + ']] [[for the whole order]]. What is the total in pounds?'; },
        function (v) { return '{N} buys [[' + v.n + ' shirts]] at [[' + gbp(v.p) + ' each]]. Delivery is [[' + gbp(v.f) + ']] [[for the whole order]]. What is the total in pounds?'; },
        function (v) { return '{N} orders [[' + v.n + ' pizzas]] at [[' + gbp(v.p) + ' each]]. There is a delivery charge of [[' + gbp(v.f) + ']] [[for the whole order]]. What is the total in pounds?'; },
        function (v) { return '{N} books [[' + v.n + ' places]] on a trip at [[' + gbp(v.p) + ' each]], with a card fee of [[' + gbp(v.f) + ']] [[for the whole order]]. What is the total in pounds?'; },
        function (v) { return '{N} orders [[' + v.n + ' cakes]] at [[' + gbp(v.p) + ' each]] and pays [[' + gbp(v.f) + ']] postage [[for the whole order]]. What is the total in pounds?'; },
        function (v) { return '{N} hires [[' + v.n + ' costumes]] at [[' + gbp(v.p) + ' each]], with a cleaning charge of [[' + gbp(v.f) + ']] [[for the whole order]]. What is the total in pounds?'; }
      ],
      right: function (v) { return money(v.n * v.p + v.f); }, wrong: function (v) { return money(v.n * (v.p + v.f)); },
      working: function (v) { return [v.n + ' × ' + money(v.p) + ' = ' + money(v.n * v.p), money(v.n * v.p) + ' + ' + money(v.f) + ' = ' + money(v.n * v.p + v.f)]; },
      student: function (v) { return [money(v.p) + ' + ' + money(v.f) + ' = ' + money(v.p + v.f), v.n + ' × ' + money(v.p + v.f) + ' = ' + money(v.n * (v.p + v.f))]; },
      says: function (v) { return 'The ' + gbp(v.f) + ' is paid once, FOR THE WHOLE ORDER, not once for each.'; },
      why: 'Multiply the price by the number, then add the charge once.' },

    { t: 'each-twice', trap: 'boxes', kind: 'number',
      gen: function (r) { return { b: int(r, 3, 6), rows: int(r, 3, 8), per: int(r, 3, 9) }; },
      text: [
        function (v) { return 'There are [[' + v.b + ' boxes]]. Each box has [[' + v.rows + ' rows]], with [[' + v.per + ' chocolates]] in every row. How many chocolates are there [[altogether]]?'; },
        function (v) { return 'A hall has [[' + v.b + ' blocks]] of seats. Each block has [[' + v.rows + ' rows]], with [[' + v.per + ' seats]] in every row. How many seats are there [[altogether]]?'; },
        function (v) { return 'A shop has [[' + v.b + ' trays]] of seedlings. Each tray has [[' + v.rows + ' rows]], with [[' + v.per + ' plants]] in every row. How many plants are there [[altogether]]?'; },
        function (v) { return '{N} packs [[' + v.b + ' crates]]. Each crate has [[' + v.rows + ' layers]], with [[' + v.per + ' tins]] in every layer. How many tins are there [[altogether]]?'; },
        function (v) { return 'A car park has [[' + v.b + ' floors]]. Each floor has [[' + v.rows + ' rows]], with [[' + v.per + ' spaces]] in every row. How many spaces are there [[altogether]]?'; },
        function (v) { return 'An office has [[' + v.b + ' cabinets]]. Each cabinet has [[' + v.rows + ' drawers]], with [[' + v.per + ' files]] in every drawer. How many files are there [[altogether]]?'; }
      ],
      trapFor: function (i, v) { return v.b + ' ' + ['boxes', 'blocks', 'trays', 'crates', 'floors', 'cabinets'][i]; },
      right: function (v) { return String(v.b * v.rows * v.per); }, wrong: function (v) { return String(v.rows * v.per); },
      working: function (v) { return [v.rows + ' × ' + v.per + ' = ' + (v.rows * v.per), (v.rows * v.per) + ' × ' + v.b + ' = ' + (v.b * v.rows * v.per)]; },
      student: function (v) { return [v.rows + ' × ' + v.per + ' = ' + (v.rows * v.per)]; },
      says: function (v, trap) { return (v.rows * v.per) + ' is for one of the ' + trap.replace(/^\d+ /, '') + ' only. There are ' + v.b + ' of them.'; },
      why: 'Find one group, then multiply by the number of groups.' },

    { t: 'increase', trap: 'the increase', kind: 'money',
      gen: function (r) { return { p: 2000 * int(r, 2, 12), pc: pick(r, [5, 10, 15, 20, 25, 30]) }; },
      text: [
        function (v) { return 'A coat costs [[' + gbp(v.p) + ']]. The price [[goes up]] by [[' + v.pc + '%]]. Find [[the increase]] in pounds.'; },
        function (v) { return 'A phone costs [[' + gbp(v.p) + ']]. Its price [[rises]] by [[' + v.pc + '%]]. Find [[the increase]] in pounds.'; },
        function (v) { return 'A bike was [[' + gbp(v.p) + ']] and its price [[goes up]] by [[' + v.pc + '%]]. What is [[the increase]] in pounds?'; },
        function (v) { return 'A season ticket is [[' + gbp(v.p) + ']]. It [[goes up]] by [[' + v.pc + '%]]. Work out [[the increase]] in pounds.'; },
        function (v) { return 'The rent for a stall is [[' + gbp(v.p) + ']]. It [[rises]] by [[' + v.pc + '%]]. Find [[the increase]] in pounds.'; },
        function (v) { return 'A sofa is priced at [[' + gbp(v.p) + ']]. The shop [[raises]] the price by [[' + v.pc + '%]]. What is [[the increase]] in pounds?'; }
      ],
      right: function (v) { return money(v.p * v.pc / 100); }, wrong: function (v) { return money(v.p + v.p * v.pc / 100); },
      working: function (v) { return [v.pc + '% of ' + money(v.p) + ' = ' + money(v.p * v.pc / 100)]; },
      student: function (v) { return [v.pc + '% of ' + money(v.p) + ' = ' + money(v.p * v.pc / 100), money(v.p) + ' + ' + money(v.p * v.pc / 100) + ' = ' + money(v.p + v.p * v.pc / 100)]; },
      says: function (v) { return gbp(v.p + v.p * v.pc / 100) + ' is the new price. The question asks for THE INCREASE.'; },
      why: 'The increase is only the extra amount.' },

    { t: 'whole-ones', trap: 'so that everyone has a place', kind: 'number',
      gen: function (r) { var c = pick(r, [12, 16]), k = int(r, 2, 6), x = int(r, 2, c - 2); return { c: c, people: c * k + x }; },
      text: [
        function (v) { return '[[' + v.people + ' people]] are going on a trip. Each [[minibus]] holds [[' + v.c + ']]. How many minibuses must be booked [[so that everyone has a place]]?'; },
        function (v) { return '[[' + v.people + ' guests]] are coming to a meal. Each [[table]] seats [[' + v.c + ']]. How many tables are needed [[so that everyone has a place]]?'; },
        function (v) { return '[[' + v.people + ' fans]] queue for the ride up a hill. Each [[cable car]] carries [[' + v.c + ']]. How many cable car trips are needed [[so that everyone has a place]]?'; },
        function (v) { return '[[' + v.people + ' pupils]] go to a play. Each [[row]] has [[' + v.c + ' seats]]. How many rows must be saved [[so that everyone has a place]]?'; },
        function (v) { return '[[' + v.people + ' visitors]] want the river tour. Each [[boat]] takes [[' + v.c + ']]. How many boats are needed [[so that everyone has a place]]?'; },
        function (v) { return '[[' + v.people + ' runners]] need to get to the top floor. Each [[lift]] carries [[' + v.c + ']]. How many lift trips are needed [[so that everyone has a place]]?'; }
      ],
      right: function (v) { return String(Math.ceil(v.people / v.c)); }, wrong: function (v) { return String(Math.floor(v.people / v.c)); },
      working: function (v) { var k = Math.floor(v.people / v.c), x = v.people - k * v.c; return [v.people + ' ÷ ' + v.c + ' = ' + k + ' remainder ' + x, k + ' + 1 = ' + (k + 1)]; },
      student: function (v) { var k = Math.floor(v.people / v.c), x = v.people - k * v.c; return [v.people + ' ÷ ' + v.c + ' = ' + k + ' remainder ' + x, 'Answer: ' + k]; },
      says: function (v) { return (v.people % v.c) + ' people would be left behind. EVERYONE needs a place, so round up.'; },
      why: 'A part-full one is still needed, so round up.' },

    { t: 'difference-ratio', trap: 'How much more', kind: 'money',
      gen: function (r) { var a = int(r, 1, 5), b = a + int(r, 1, 4), k = int(r, 3, 12); return gcd(a, b) === 1 ? { a: a, b: b, T: 100 * k * (a + b) } : null; },
      text: [
        function (v) { return '[[' + gbp(v.T) + ']] is shared [[between]] {N} and a friend in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] does the friend get than {N}, in pounds?'; },
        function (v) { return 'A prize of [[' + gbp(v.T) + ']] is split [[between]] two teams in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] does the second team get than the first, in pounds?'; },
        function (v) { return 'Tips of [[' + gbp(v.T) + ']] are shared [[between]] {N} and a chef in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] does the chef get than {N}, in pounds?'; },
        function (v) { return 'A budget of [[' + gbp(v.T) + ']] is divided [[between]] food and drink in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] is spent on drink than on food, in pounds?'; },
        function (v) { return 'Winnings of [[' + gbp(v.T) + ']] are shared [[between]] {N} and a neighbour in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] does the neighbour get than {N}, in pounds?'; },
        function (v) { return 'A grant of [[' + gbp(v.T) + ']] is split [[between]] two clubs in the [[ratio ' + v.a + ' : ' + v.b + ']]. [[How much more]] does the second club get than the first, in pounds?'; }
      ],
      right: function (v) { return money(v.T / (v.a + v.b) * (v.b - v.a)); }, wrong: function (v) { return money(v.T / (v.a + v.b) * v.b); },
      working: function (v) { var one = v.T / (v.a + v.b); return [money(v.T) + ' ÷ ' + (v.a + v.b) + ' = ' + money(one), (v.b - v.a) + ' × ' + money(one) + ' = ' + money(one * (v.b - v.a))]; },
      student: function (v) { var one = v.T / (v.a + v.b); return [money(v.T) + ' ÷ ' + (v.a + v.b) + ' = ' + money(one), v.b + ' × ' + money(one) + ' = ' + money(one * v.b)]; },
      says: function (v) { return gbp(v.T / (v.a + v.b) * v.b) + ' is the bigger share. The question asks how much MORE.'; },
      why: 'Find both shares, or the parts between them, and take the difference.' },

    { t: 'mixed-units', trap: 'm', kind: 'number',
      gen: function (r) { return { m: int(r, 2, 6), cm: 5 * int(r, 4, 18) }; },
      text: [
        function (v) { return 'A shelf is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] wide. Work out its [[area]] [[in cm²]].'; },
        function (v) { return 'A table runner is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] wide. Work out its [[area]] [[in cm²]].'; },
        function (v) { return 'A strip of carpet is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] wide. Find its [[area]] [[in cm²]].'; },
        function (v) { return 'A banner is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] high. Work out its [[area]] [[in cm²]].'; },
        function (v) { return 'A worktop is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] deep. Find its [[area]] [[in cm²]].'; },
        function (v) { return 'A path is [[' + v.m + ' m]] long and [[' + v.cm + ' cm]] wide. What is its [[area]] [[in cm²]]?'; }
      ],
      trapFor: function (i, v) { return v.m + ' m'; },
      right: function (v) { return String(v.m * 100 * v.cm); }, wrong: function (v) { return String(v.m * v.cm); },
      working: function (v) { return [v.m + ' × 100 = ' + (v.m * 100), (v.m * 100) + ' × ' + v.cm + ' = ' + (v.m * 100 * v.cm)]; },
      student: function (v) { return [v.m + ' × ' + v.cm + ' = ' + (v.m * v.cm)]; },
      says: function (v) { return v.m + ' m is in metres. Change it to ' + (v.m * 100) + ' cm first.'; },
      why: 'Both lengths must be in the same unit before multiplying.' },

    { t: 'not', trap: 'not', kind: 'fraction',
      gen: function (r) { var a = int(r, 2, 7), b = int(r, 2, 7), c = int(r, 2, 7); return a !== b + c ? { a: a, b: b, c: c } : null; },
      text: [
        function (v) { return 'A bag has [[' + v.a + ' red]], [[' + v.b + ' blue]] and ' + v.c + ' green counters. One is taken [[at random]]. What is the probability that it is [[not]] red?'; },
        function (v) { return 'A box has [[' + v.a + ' plain]], [[' + v.b + ' mint]] and ' + v.c + ' orange chocolates. One is picked [[at random]]. What is the probability that it is [[not]] plain?'; },
        function (v) { return 'A drawer has [[' + v.a + ' black]], [[' + v.b + ' white]] and ' + v.c + ' grey socks. One is pulled out [[at random]]. What is the probability that it is [[not]] black?'; },
        function (v) { return 'A jar has [[' + v.a + ' lemon]], [[' + v.b + ' lime]] and ' + v.c + ' cherry sweets. One is taken [[at random]]. What is the probability that it is [[not]] lemon?'; },
        function (v) { return 'A tray has [[' + v.a + ' ham]], [[' + v.b + ' egg]] and ' + v.c + ' cheese rolls. One is picked [[at random]]. What is the probability that it is [[not]] ham?'; },
        function (v) { return 'A pot has [[' + v.a + ' yellow]], [[' + v.b + ' purple]] and ' + v.c + ' pink pegs. One is taken [[at random]]. What is the probability that it is [[not]] yellow?'; }
      ],
      right: function (v) { return frac(v.b + v.c, v.a + v.b + v.c); }, wrong: function (v) { return frac(v.a, v.a + v.b + v.c); },
      working: function (v) { var t = v.a + v.b + v.c; return [v.b + ' + ' + v.c + ' = ' + (v.b + v.c), v.a + ' + ' + v.b + ' + ' + v.c + ' = ' + t, 'Probability = ' + ends(v.b + v.c, t)]; },
      student: function (v) { var t = v.a + v.b + v.c; return [v.a + ' + ' + v.b + ' + ' + v.c + ' = ' + t, 'Probability = ' + v.a + '/' + t]; },
      says: function (v) { return 'That is the chance of the colour or kind named. The question says NOT.'; },
      why: 'Count everything except the one named, over the total.' },

    { t: 'fraction-left', trap: 'is left', kind: 'fraction',
      gen: function (r) {
        var d1 = int(r, 3, 6), d2 = int(r, 3, 8), n1 = int(r, 1, d1 - 1), n2 = int(r, 1, d2 - 1);
        var top = n1 * d2 + n2 * d1, bot = d1 * d2;
        return d1 !== d2 && gcd(n1, d1) === 1 && gcd(n2, d2) === 1 && bot / gcd(d1, d2) <= 24 && top < bot && 2 * top !== bot ? { n1: n1, d1: d1, n2: n2, d2: d2 } : null;
      },
      text: [
        function (v) { return '{N} [[spends ' + v.n1 + '/' + v.d1 + ']] of some birthday money and [[saves ' + v.n2 + '/' + v.d2 + ']] of it. What [[fraction]] of the money [[is left]]?'; },
        function (v) { return 'A farmer [[plants ' + v.n1 + '/' + v.d1 + ']] of a field with wheat and [[sows ' + v.n2 + '/' + v.d2 + ']] of it with oats. What [[fraction]] of the field [[is left]]?'; },
        function (v) { return '{N} [[reads ' + v.n1 + '/' + v.d1 + ']] of a book on Monday and [[reads ' + v.n2 + '/' + v.d2 + ']] of it on Tuesday. What [[fraction]] of the book [[is left]]?'; },
        function (v) { return 'A café [[sells ' + v.n1 + '/' + v.d1 + ']] of its cakes in the morning and [[sells ' + v.n2 + '/' + v.d2 + ']] of them in the afternoon. What [[fraction]] of the cakes [[is left]]?'; },
        function (v) { return '{N} [[paints ' + v.n1 + '/' + v.d1 + ']] of a fence on Saturday and [[paints ' + v.n2 + '/' + v.d2 + ']] of it on Sunday. What [[fraction]] of the fence [[is left]] to paint?'; },
        function (v) { return 'A driver [[covers ' + v.n1 + '/' + v.d1 + ']] of a journey before lunch and [[covers ' + v.n2 + '/' + v.d2 + ']] of it after lunch. What [[fraction]] of the journey [[is left]]?'; }
      ],
      right: function (v) { var top = v.n1 * v.d2 + v.n2 * v.d1, bot = v.d1 * v.d2; return frac(bot - top, bot); },
      wrong: function (v) { return frac(v.n1 * v.d2 + v.n2 * v.d1, v.d1 * v.d2); },
      working: function (v) { var top = v.n1 * v.d2 + v.n2 * v.d1, bot = v.d1 * v.d2; return [v.n1 + '/' + v.d1 + ' + ' + v.n2 + '/' + v.d2 + ' = ' + top + '/' + bot, '1 − ' + top + '/' + bot + ' = ' + ends(bot - top, bot)]; },
      student: function (v) { var top = v.n1 * v.d2 + v.n2 * v.d1, bot = v.d1 * v.d2; return [v.n1 + '/' + v.d1 + ' + ' + v.n2 + '/' + v.d2 + ' = ' + top + '/' + bot]; },
      says: function (v) { return 'That is the part used. The question asks what IS LEFT.'; },
      why: 'Add the two parts, then take them from one whole.' },

    { t: 'simplest-form', trap: 'simplest form', kind: 'simplest',
      gen: function (r) { var d = int(r, 3, 8), n = int(r, 1, d - 1), k = int(r, 3, 8); return gcd(n, d) === 1 ? { a: n * k, b: d * k } : null; },
      text: [
        function (v) { return '[[' + v.a + ']] of the [[' + v.b + ']] pupils in a class [[walk]] to school. What fraction walk? Give it in its [[simplest form]].'; },
        function (v) { return '[[' + v.a + ']] of the [[' + v.b + ']] cars in a car park are [[silver]]. What fraction are silver? Give it in its [[simplest form]].'; },
        function (v) { return '{N} scores [[' + v.a + ']] out of [[' + v.b + ']] in a [[quiz]]. Write the score as a fraction in its [[simplest form]].'; },
        function (v) { return '[[' + v.a + ']] of the [[' + v.b + ']] seats on a bus are [[taken]]. What fraction are taken? Give it in its [[simplest form]].'; },
        function (v) { return '{N} saves [[' + v.a + ']] penalties out of [[' + v.b + ']] in [[training]]. Write this as a fraction in its [[simplest form]].'; },
        function (v) { return '[[' + v.a + ']] of the [[' + v.b + ']] eggs in a crate are [[brown]]. What fraction are brown? Give it in its [[simplest form]].'; }
      ],
      right: function (v) { return frac(v.a, v.b); }, wrong: function (v) { return v.a + '/' + v.b; },
      working: function (v) { var g = gcd(v.a, v.b); return ['Fraction = ' + v.a + '/' + v.b, 'Divide the top and bottom by ' + g + ': ' + frac(v.a, v.b)]; },
      student: function (v) { return ['Fraction = ' + v.a + '/' + v.b]; },
      says: function (v) { return v.a + '/' + v.b + ' is the right size but not in its SIMPLEST FORM.'; },
      why: 'Simplest form means the top and bottom share no factor.' },

    { t: 'significant-figures', trap: 'significant figures', kind: 'number',
      gen: function (r) {
        // 0.0dddd: two significant figures is three decimal places, two decimal places is not
        var x = int(r, 1100, 9899);
        return x % 10 !== 0 && x % 100 !== 50 && x % 1000 !== 500 && Math.round(x / 100) % 10 !== 0 ? { s: '0.0' + x } : null;
      },
      text: [
        function (v) { return 'Write [[' + v.s + ']] [[correct to]] [[2]] [[significant figures]].'; },
        function (v) { return 'A dose of medicine is [[' + v.s + ' g]]. Write it [[correct to]] [[2]] [[significant figures]].'; },
        function (v) { return 'A hair is [[' + v.s + ' cm]] thick. Write this [[correct to]] [[2]] [[significant figures]].'; },
        function (v) { return 'Round [[' + v.s + ']] so that it is [[correct to]] [[2]] [[significant figures]].'; },
        function (v) { return 'A grain of sand has a mass of [[' + v.s + ' g]]. Give this [[correct to]] [[2]] [[significant figures]].'; },
        function (v) { return 'A meter reads [[' + v.s + ' A]]. Write the reading [[correct to]] [[2]] [[significant figures]].'; }
      ],
      right: function (v) { var x = Number(v.s.slice(3)); return dec(Math.round(x / 100) / 1000); },
      wrong: function (v) { var x = Number(v.s.slice(3)); return dec(Math.round(x / 1000) / 100); },
      working: function (v) { var x = Number(v.s.slice(3)); return ['The first significant figure is ' + v.s.charAt(3), 'Keep two: ' + dec(Math.round(x / 100) / 1000)]; },
      student: function (v) { var x = Number(v.s.slice(3)); return ['Keep two decimal places: ' + dec(Math.round(x / 1000) / 100)]; },
      says: function (v) { return 'That is 2 decimal places. The question asks for 2 SIGNIFICANT FIGURES.'; },
      why: 'Significant figures are counted from the first digit that is not zero.' },

    { t: 'diameter', trap: 'diameter', kind: 'number',
      gen: function (r) { return { d: 2 * int(r, 2, 15) }; },
      text: [
        function (v) { return 'A circle has [[diameter]] [[' + v.d + ' cm]]. Work out its [[area]] in cm². Use [[π = 3.14]].'; },
        function (v) { return 'A round plate has a [[diameter]] of [[' + v.d + ' cm]]. Find its [[area]] in cm². Use [[π = 3.14]].'; },
        function (v) { return 'A circular pond has [[diameter]] [[' + v.d + ' m]]. Find the [[area]] of its surface in m². Use [[π = 3.14]].'; },
        function (v) { return 'A pizza has a [[diameter]] of [[' + v.d + ' inches]]. Work out its [[area]] in square inches. Use [[π = 3.14]].'; },
        function (v) { return 'A circular rug has [[diameter]] [[' + v.d + ' ft]]. Find its [[area]] in square feet. Use [[π = 3.14]].'; },
        function (v) { return 'The lid of a tin has a [[diameter]] of [[' + v.d + ' cm]]. Work out its [[area]] in cm². Use [[π = 3.14]].'; }
      ],
      right: function (v) { return dec(3.14 * (v.d / 2) * (v.d / 2)); }, wrong: function (v) { return dec(3.14 * v.d * v.d); },
      working: function (v) { var rad = v.d / 2; return [v.d + ' ÷ 2 = ' + rad, '3.14 × ' + rad + ' × ' + rad + ' = ' + dec(3.14 * rad * rad)]; },
      student: function (v) { return ['3.14 × ' + v.d + ' × ' + v.d + ' = ' + dec(3.14 * v.d * v.d)]; },
      says: function (v) { return v.d + ' is the DIAMETER. The area uses the radius, which is half of it.'; },
      why: 'Halve the diameter first, then use π r².' },

    { t: 'joins-later', trap: 'One more', kind: 'number',
      gen: function (r) { var n = int(r, 3, 7), m = int(r, 4, 12), k = int(r, 1, 3); return { n: n, m: m, x: m + k * (n + 1) }; },
      text: [
        function (v) { return '[[' + v.n + ' friends]] have a [[mean score of ' + v.m + ']]. [[One more]] person joins and [[scores ' + v.x + ']]. What is the mean score now?'; },
        function (v) { return '[[' + v.n + ' players]] have a [[mean of ' + v.m + ' goals]]. [[One more]] player joins with [[' + v.x + ' goals]]. What is the mean now?'; },
        function (v) { return '[[' + v.n + ' parcels]] have a [[mean mass of ' + v.m + ' kg]]. [[One more]] parcel of [[' + v.x + ' kg]] is added. What is the mean mass in kg now?'; },
        function (v) { return '[[' + v.n + ' boxes]] hold a [[mean of ' + v.m + ' pens]]. [[One more]] box with [[' + v.x + ' pens]] arrives. What is the mean number of pens now?'; },
        function (v) { return '[[' + v.n + ' tests]] have a [[mean mark of ' + v.m + ']]. [[One more]] test is marked at [[' + v.x + ']]. What is the mean mark now?'; },
        function (v) { return '[[' + v.n + ' days]] have a [[mean of ' + v.m + ' sales]]. [[One more]] day brings [[' + v.x + ' sales]]. What is the mean now?'; }
      ],
      right: function (v) { return String((v.n * v.m + v.x) / (v.n + 1)); }, wrong: function (v) { return String(v.m); },
      working: function (v) { var t = v.n * v.m + v.x; return [v.n + ' × ' + v.m + ' = ' + (v.n * v.m), (v.n * v.m) + ' + ' + v.x + ' = ' + t, t + ' ÷ ' + (v.n + 1) + ' = ' + (t / (v.n + 1))]; },
      student: function (v) { return [v.n + ' × ' + v.m + ' = ' + (v.n * v.m), (v.n * v.m) + ' ÷ ' + v.n + ' = ' + v.m]; },
      says: function (v) { return v.m + ' was the mean before. ONE MORE joins, so the total and the count both change.'; },
      why: 'Add the new value to the total and divide by one more.' }
  ];

  /* ---------- Stage 4: the eight Higher misreadings, six items each ---------- */
  var HIGHER = [
    { t: 'original-price', kind: 'money',
      gen: function (r) { var pc = pick(r, [10, 20, 25, 30, 40]), was = 2000 * int(r, 2, 10); return { pc: pc, now: was * (100 - pc) / 100 }; },
      trap: function (v) { return 'before the sale'; },
      text: [
        function (v) { return 'A [[jacket]] costs [[' + gbp(v.now) + ']] after [[' + v.pc + '% off]]. What was its price [[before the sale]], in pounds?'; },
        function (v) { return 'A [[tent]] is [[' + gbp(v.now) + ']] in a sale with [[' + v.pc + '% off]]. Find the price [[before the sale]], in pounds.'; },
        function (v) { return '{N} pays [[' + gbp(v.now) + ']] for [[headphones]] after [[' + v.pc + '% off]]. What did they cost [[before the sale]], in pounds?'; },
        function (v) { return 'A [[desk]] is reduced by [[' + v.pc + '%]] to [[' + gbp(v.now) + ']]. What was the price [[before the sale]], in pounds?'; },
        function (v) { return 'A [[camera]] now costs [[' + gbp(v.now) + ']], which is [[' + v.pc + '% less]] than [[before the sale]]. Find the old price in pounds.'; },
        function (v) { return 'After a cut of [[' + v.pc + '%]], a [[guitar]] sells for [[' + gbp(v.now) + ']]. What was the price [[before the sale]], in pounds?'; }
      ],
      right: function (v) { return money(v.now * 100 / (100 - v.pc)); }, wrong: function (v) { return money(v.now * (100 + v.pc) / 100); },
      working: function (v) { return [money(v.now) + ' ÷ ' + dec((100 - v.pc) / 100) + ' = ' + money(v.now * 100 / (100 - v.pc))]; },
      student: function (v) { return [money(v.now) + ' × ' + dec((100 + v.pc) / 100) + ' = ' + money(v.now * (100 + v.pc) / 100)]; },
      says: function (v) { return 'The ' + v.pc + '% was taken from the price BEFORE THE SALE, not from ' + gbp(v.now) + '.'; },
      why: 'The sale price is a percentage of the old price, so divide to go back.' },

    { t: 'without-replacement', kind: 'fraction',
      gen: function (r) { var n = int(r, 6, 12), k = int(r, 3, n - 2); return { r: k, n: n }; },
      trap: function (v, phrases) { return phrases.filter(function (p) { return p.indexOf('and ke') === 0; })[0]; },
      text: [
        function (v) { return 'A bag has [[' + v.r + ' red]] counters out of [[' + v.n + ' counters]]. Two are taken, one after the other, [[and kept]]. What is the probability that [[both are red]]?'; },
        function (v) { return 'A box has [[' + v.r + ' mint]] chocolates out of [[' + v.n + ' chocolates]]. {N} takes two [[and keeps]] both out of the box. What is the probability that [[both are mint]]?'; },
        function (v) { return 'A drawer has [[' + v.r + ' black]] socks out of [[' + v.n + ' socks]]. Two are pulled out [[and kept]] out. What is the probability that [[both are black]]?'; },
        function (v) { return 'A team has [[' + v.r + ' girls]] out of [[' + v.n + ' players]]. Two names are drawn from a hat [[and kept]] out. What is the probability that [[both are girls]]?'; },
        function (v) { return 'A jar has [[' + v.r + ' lemon]] sweets out of [[' + v.n + ' sweets]]. {N} takes two [[and keeps]] them. What is the probability that [[both are lemon]]?'; },
        function (v) { return 'A pack has [[' + v.r + ' gold]] cards out of [[' + v.n + ' cards]]. Two are dealt [[and kept]] out of the pack. What is the probability that [[both are gold]]?'; }
      ],
      right: function (v) { return frac(v.r * (v.r - 1), v.n * (v.n - 1)); }, wrong: function (v) { return frac(v.r * v.r, v.n * v.n); },
      working: function (v) { return [v.r + '/' + v.n + ' × ' + (v.r - 1) + '/' + (v.n - 1) + ' = ' + frac(v.r * (v.r - 1), v.n * (v.n - 1))]; },
      student: function (v) { return [v.r + '/' + v.n + ' × ' + v.r + '/' + v.n + ' = ' + frac(v.r * v.r, v.n * v.n)]; },
      says: function (v) { return 'The first one is KEPT, so there is one fewer for the second pick.'; },
      why: 'With one already taken, both numbers on the second pick go down by one.' },

    { t: 'percentage-change', kind: 'number',
      items: [{ a: 200, b: 250 }, { a: 80, b: 100 }, { a: 250, b: 200 }, { a: 40, b: 100 }, { a: 160, b: 100 }, { a: 50, b: 80 }],
      trap: function (v, phrases) { return phrases.filter(function (p) { return p.indexOf('from ') === 0; })[0]; },
      text: [
        function (v) { return 'A [[club]] [[grows]] [[from ' + v.a + ' members]] to [[' + v.b + ' members]]. Find the [[percentage]] change.'; },
        function (v) { return 'The [[crowd]] at a match [[rises]] [[from ' + v.a + ']] to [[' + v.b + ']]. Find the [[percentage]] change.'; },
        function (v) { return 'The [[price]] of a season pass [[falls]] [[from £' + v.a + ']] to [[£' + v.b + ']]. Find the [[percentage]] decrease.'; },
        function (v) { return 'A [[plant]] [[grows]] [[from ' + v.a + ' mm]] to [[' + v.b + ' mm]]. Find the [[percentage]] change.'; },
        function (v) { return 'A [[shop]] sees weekly sales [[fall]] [[from ' + v.a + ']] to [[' + v.b + ']]. Find the [[percentage]] decrease.'; },
        function (v) { return 'A [[video]] [[climbs]] [[from ' + v.a + ' views]] to [[' + v.b + ' views]]. Find the [[percentage]] change.'; }
      ],
      right: function (v) { return dec(Math.abs(v.b - v.a) * 100 / v.a); }, wrong: function (v) { return dec(Math.abs(v.b - v.a) * 100 / v.b); },
      working: function (v) { var d = Math.abs(v.b - v.a); return [Math.max(v.a, v.b) + ' − ' + Math.min(v.a, v.b) + ' = ' + d, d + ' ÷ ' + v.a + ' × 100 = ' + dec(d * 100 / v.a)]; },
      student: function (v) { var d = Math.abs(v.b - v.a); return [Math.max(v.a, v.b) + ' − ' + Math.min(v.a, v.b) + ' = ' + d, d + ' ÷ ' + v.b + ' × 100 = ' + dec(d * 100 / v.b)]; },
      says: function (v) { return 'A PERCENTAGE change is measured against the starting value, ' + v.a + ', not the end one.'; },
      why: 'Divide the change by the original, then multiply by 100.' },

    { t: 'both-solutions', kind: 'roots',
      gen: function (r) { var p = int(r, 3, 9), q = -int(r, 1, p - 1); return { b: p + q, c: -p * q, p: p, q: q }; },
      trap: function (v) { return 'all the solutions'; },
      text: [
        function (v) { return '[[Solve]] the [[equation]] [[x² = ' + bx(v.b) + ' + ' + v.c + ']]. Give [[all the solutions]].'; },
        function (v) { return '[[Find]] [[x]] when [[x² = ' + bx(v.b) + ' + ' + v.c + ']]. Give [[all the solutions]].'; },
        function (v) { return '{N} is asked to [[solve]] [[x² = ' + bx(v.b) + ' + ' + v.c + ']] for [[x]] and to give [[all the solutions]]. What are they?'; },
        function (v) { return 'Here is an [[equation]]: [[x² = ' + bx(v.b) + ' + ' + v.c + ']]. [[Write down]] [[all the solutions]].'; },
        function (v) { return 'For which values of [[x]] is [[x² = ' + bx(v.b) + ' + ' + v.c + ']] [[true]]? Give [[all the solutions]].'; },
        function (v) { return '[[Work out]] [[all the solutions]] of the [[equation]] [[x² = ' + bx(v.b) + ' + ' + v.c + ']].'; }
      ],
      right: function (v) { return [String(v.p), String(v.q)]; }, wrong: function (v) { return [String(v.p)]; },
      working: function (v) { return ['x² − ' + bx(v.b) + ' − ' + v.c + ' = 0', '(x − ' + v.p + ')(x + ' + (-v.q) + ') = 0', 'x = ' + v.p + ' or x = ' + signed(v.q)]; },
      student: function (v) { return ['x = ' + v.p + ' works: ' + (v.p * v.p) + ' = ' + (v.b * v.p) + ' + ' + v.c, 'x = ' + v.p]; },
      says: function (v) { return 'x = ' + v.p + ' is one of them. A quadratic can have two, and the question asks for ALL.'; },
      why: 'Make one side zero, factorise, and take a solution from each bracket.' },

    { t: 'in-terms-of-pi', kind: 'pi',
      gen: function (r) { return { r: int(r, 3, 15) }; },
      trap: function (v) { return 'in terms of π'; },
      text: [
        function (v) { return 'A [[circle]] has [[radius ' + v.r + ' cm]]. Find its [[area]] in cm², [[in terms of π]].'; },
        function (v) { return 'A circular [[badge]] has [[radius ' + v.r + ' mm]]. Give its [[area]] in mm² [[in terms of π]].'; },
        function (v) { return 'A circular [[lawn]] has [[radius ' + v.r + ' m]]. Find the [[area]] in m², leaving the answer [[in terms of π]].'; },
        function (v) { return 'The face of a [[clock]] has [[radius ' + v.r + ' cm]]. Work out its [[area]] in cm² [[in terms of π]].'; },
        function (v) { return 'A [[pond]] is a circle of [[radius ' + v.r + ' ft]]. Write its [[area]] in square feet [[in terms of π]].'; },
        function (v) { return 'A [[coaster]] is a circle with [[radius ' + v.r + ' cm]]. What is its [[area]] in cm² [[in terms of π]]?'; }
      ],
      right: function (v) { return (v.r * v.r) + 'π'; }, wrong: function (v) { return (Math.round(Math.PI * v.r * v.r * 10) / 10).toFixed(1); },
      working: function (v) { return ['Area = π × ' + v.r + '²', 'Area = ' + (v.r * v.r) + 'π']; },
      student: function (v) { return ['Area = π × ' + v.r + '²', 'Area = ' + (Math.round(Math.PI * v.r * v.r * 10) / 10).toFixed(1) + ' (to 1 decimal place)']; },
      says: function (v) { return 'That is a rounded decimal. IN TERMS OF π means leave π in the answer.'; },
      why: 'Square the radius and keep π as a symbol.' },

    { t: 'bound', kind: 'number',
      gen: function (r) { var w = int(r, 3, 12), l = w + int(r, 2, 15); return { l: l, w: w }; },
      trap: function (v) { return 'greatest possible'; },
      text: [
        function (v) { return 'A rectangle is [[' + v.l + ' cm]] by [[' + v.w + ' cm]], each measured [[to the nearest cm]]. Find the [[greatest possible]] area in cm².'; },
        function (v) { return 'A field is [[' + v.l + ' m]] by [[' + v.w + ' m]], each measured [[to the nearest metre]]. Find the [[greatest possible]] area in m².'; },
        function (v) { return 'A tile is [[' + v.l + ' cm]] by [[' + v.w + ' cm]], each correct [[to the nearest cm]]. What is its [[greatest possible]] area in cm²?'; },
        function (v) { return 'A room is [[' + v.l + ' ft]] by [[' + v.w + ' ft]], each measured [[to the nearest foot]]. Work out the [[greatest possible]] area in square feet.'; },
        function (v) { return 'A label is [[' + v.l + ' mm]] by [[' + v.w + ' mm]], each measured [[to the nearest mm]]. Find the [[greatest possible]] area in mm².'; },
        function (v) { return 'A screen is [[' + v.l + ' inches]] by [[' + v.w + ' inches]], each measured [[to the nearest inch]]. Find the [[greatest possible]] area in square inches.'; }
      ],
      right: function (v) { return dec((v.l + 0.5) * (v.w + 0.5)); }, wrong: function (v) { return String(v.l * v.w); },
      working: function (v) { return [dec(v.l + 0.5) + ' × ' + dec(v.w + 0.5) + ' = ' + dec((v.l + 0.5) * (v.w + 0.5))]; },
      student: function (v) { return [v.l + ' × ' + v.w + ' = ' + (v.l * v.w)]; },
      says: function (v) { return 'That uses the rounded lengths. GREATEST POSSIBLE needs the upper bounds.'; },
      why: 'Add half a unit to each length before multiplying.' },

    { t: 'coordinates', kind: 'point',
      gen: function (r) {
        var x = int(r, 2, 7), m1 = int(r, 2, 5), m2 = int(r, 1, m1 - 1), c1 = int(r, -4, 5), c2 = c1 + (m1 - m2) * x;
        return c1 !== 0 && c2 > 0 && c2 <= 25 ? { x: x, m1: m1, c1: c1, m2: m2, c2: c2 } : null;
      },
      trap: function (v) { return 'coordinates'; },
      text: [
        function (v) { return 'The lines [[y = ' + line(v.m1, v.c1) + ']] and [[y = ' + line(v.m2, v.c2) + ']] [[cross]] once. Find the [[coordinates]] of that point.'; },
        function (v) { return 'Find the [[coordinates]] of the point where [[y = ' + line(v.m1, v.c1) + ']] [[meets]] [[y = ' + line(v.m2, v.c2) + ']].'; },
        function (v) { return '{N} draws [[y = ' + line(v.m1, v.c1) + ']] and [[y = ' + line(v.m2, v.c2) + ']] on [[one grid]]. Give the [[coordinates]] where they cross.'; },
        function (v) { return 'Where does the line [[y = ' + line(v.m1, v.c1) + ']] [[cross]] the line [[y = ' + line(v.m2, v.c2) + ']]? Give the [[coordinates]].'; },
        function (v) { return 'Give the [[coordinates]] of the [[one point]] that lies on both [[y = ' + line(v.m1, v.c1) + ']] and [[y = ' + line(v.m2, v.c2) + ']].'; },
        function (v) { return 'Two lines are [[y = ' + line(v.m1, v.c1) + ']] and [[y = ' + line(v.m2, v.c2) + ']]. [[Find]] the [[coordinates]] of their intersection.'; }
      ],
      right: function (v) { return [String(v.x), String(v.m1 * v.x + v.c1)]; }, wrong: function (v) { return [String(v.x)]; },
      working: function (v) { return [line(v.m1, v.c1) + ' = ' + line(v.m2, v.c2), 'x = ' + v.x, 'y = ' + v.m1 + ' × ' + v.x + plus(v.c1) + ' = ' + (v.m1 * v.x + v.c1)]; },
      student: function (v) { return [line(v.m1, v.c1) + ' = ' + line(v.m2, v.c2), 'x = ' + v.x]; },
      says: function (v) { return 'x = ' + v.x + ' is only half of it. COORDINATES need both x and y.'; },
      why: 'Put x back into either line to find y.' },

    { t: 'area-scale-factor', kind: 'number',
      gen: function (r) { var a = int(r, 2, 4), b = a + int(r, 1, 3), k = int(r, 2, 9); return gcd(a, b) === 1 ? { a: a, b: b, small: k * a * a } : null; },
      trap: function (v) { return 'lengths'; },
      text: [
        function (v) { return 'Two similar shapes have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[small one]] has area [[' + v.small + ' cm²]]. Find the area of the large one in cm².'; },
        function (v) { return 'Two similar logos have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[smaller logo]] has area [[' + v.small + ' mm²]]. Find the area of the larger one in mm².'; },
        function (v) { return 'Two similar rugs have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[smaller rug]] has area [[' + v.small + ' square feet]]. Find the area of the larger rug.'; },
        function (v) { return 'Two similar flags have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[little flag]] has area [[' + v.small + ' m²]]. Find the area of the big flag in m².'; },
        function (v) { return 'Two similar photos have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[small print]] has area [[' + v.small + ' cm²]]. Find the area of the large print in cm².'; },
        function (v) { return 'Two similar windows have [[lengths]] in the ratio [[' + v.a + ' : ' + v.b + ']]. The [[small window]] has area [[' + v.small + ' square inches]]. Find the area of the large window.'; }
      ],
      right: function (v) { return dec(v.small * v.b * v.b / (v.a * v.a)); }, wrong: function (v) { return dec(v.small * v.b / v.a); },
      working: function (v) { var big = v.small * v.b * v.b / (v.a * v.a); return [v.small + ' ÷ ' + (v.a * v.a) + ' = ' + (v.small / (v.a * v.a)), (v.small / (v.a * v.a)) + ' × ' + (v.b * v.b) + ' = ' + dec(big)]; },
      student: function (v) { return [v.small + ' × ' + v.b + ' ÷ ' + v.a + ' = ' + dec(v.small * v.b / v.a)]; },
      says: function (v) { return 'The ratio is for LENGTHS. Areas use the squares: ' + (v.a * v.a) + ' : ' + (v.b * v.b) + '.'; },
      why: 'Square the length ratio to get the area ratio.' }
  ];
  function bx(b) { return b === 1 ? 'x' : b + 'x'; }
  function line(m, c) { return (m === 1 ? 'x' : m + 'x') + plus(c); }

  /* ---------- Stage 3: twelve slips, four items each ----------
   * type 'value': every line is an expression equal to the question's value until the wrong one.
   * type 'equation': every line is an equation true of the answer until the wrong one. */
  var SLIPS = [
    { t: 'add-before-multiply', type: 'value', says: 'Multiply before you add.',
      items: [
        ['Work out 7 + 3 × 4.', ['= 7 + 3 × 4', '= 10 × 4', '= 40'], 1, '= 7 + 12'],
        ['Work out 20 − (2 + 4) + 3 × 5.', ['= 20 − 6 + 3 × 5', '= 14 + 3 × 5', '= 17 × 5', '= 85'], 2, '= 14 + 15'],
        ['Work out 5 + 2 × (9 − 3).', ['= 5 + 2 × 6', '= 7 × 6', '= 42'], 1, '= 5 + 12'],
        ['Work out 36 ÷ 4 + 6 × 2.', ['= 9 + 6 × 2', '= 15 × 2', '= 30'], 1, '= 9 + 12']
      ] },
    { t: 'negative-subtract', type: 'value', says: 'Taking away from a negative goes further below zero.',
      items: [
        ['Work out 6 × 2 − 15 − 5.', ['= 12 − 15 − 5', '= −3 − 5', '= 2'], 2, '= −8'],
        ['Work out 4 − 7 − 6.', ['= 4 − 7 − 6', '= −3 − 6', '= 3'], 2, '= −9'],
        ['Work out 2 × 3 − 10 − 2 × 4.', ['= 6 − 10 − 8', '= −4 − 8', '= 4'], 2, '= −12'],
        ['Work out 5 − 3 × 4 − 1.', ['= 5 − 12 − 1', '= −7 − 1', '= 6'], 2, '= −8']
      ] },
    { t: 'negative-square', type: 'value', says: 'A negative number squared is positive.',
      items: [
        ['Work out x² + 3x when x = −4.', ['= (−4)² + 3 × (−4)', '= −16 + 3 × (−4)', '= −16 − 12', '= −28'], 1, '= 16 + 3 × (−4)'],
        ['Work out 2x² when x = −5.', ['= 2 × (−5)²', '= 2 × (−25)', '= −50'], 1, '= 2 × 25'],
        ['Work out 30 − x² when x = −3.', ['= 30 − (−3)²', '= 30 − (−9)', '= 30 + 9', '= 39'], 1, '= 30 − 9'],
        ['Work out x² − 5x when x = −2.', ['= (−2)² − 5 × (−2)', '= −4 + 10', '= 6'], 1, '= 4 + 10']
      ] },
    { t: 'adding-bottoms', type: 'value', says: 'Bottoms are never added: make them the same first.',
      items: [
        ['Work out 1/2 × 2/3 + 1/4.', ['= 2/6 + 1/4', '= 1/3 + 1/4', '= 2/7'], 2, '= 7/12'],
        ['Work out 2 × 1/5 + 1/2.', ['= 2 × 1/5 + 1/2', '= 2/5 + 1/2', '= 3/7'], 2, '= 9/10'],
        ['Work out 2/3 × 3/5 + 1/2.', ['= 6/15 + 1/2', '= 2/5 + 1/2', '= 3/7'], 2, '= 9/10'],
        ['Work out 3/4 − 1/2 + 1/3.', ['= 3/4 − 1/2 + 1/3', '= 1/4 + 1/3', '= 2/7'], 2, '= 7/12']
      ] },
    { t: 'expand-first-only', type: 'equation', says: 'Multiply every term inside the bracket.',
      items: [
        ['Solve 2(x + 6) = 22.', ['2x + 6 = 22', '2x = 16', 'x = 8'], 0, '2x + 12 = 22'],
        ['Solve 3(x + 4) + 2 = 26.', ['3(x + 4) = 24', '3x + 4 = 24', '3x = 20', 'x = 20/3'], 1, '3x + 12 = 24'],
        ['Solve 5(x − 2) = 30.', ['5x − 2 = 30', '5x = 32', 'x = 32/5'], 0, '5x − 10 = 30'],
        ['Solve 4(x + 3) − 5 = 27.', ['4(x + 3) = 32', '4x + 3 = 32', '4x = 29', 'x = 29/4'], 1, '4x + 12 = 32']
      ] },
    { t: 'sign-when-moving', type: 'equation', says: 'Do the same to both sides: a term changes sign when it moves across.',
      items: [
        ['Solve 5x − 10 = 30.', ['5x = 30 − 10', '5x = 20', 'x = 4'], 0, '5x = 30 + 10'],
        ['Solve 7x − 10 = 2x + 30.', ['5x − 10 = 30', '5x = 30 − 10', '5x = 20', 'x = 4'], 1, '5x = 30 + 10'],
        ['Solve 3x + 8 = 29.', ['3x = 29 + 8', '3x = 37', 'x = 37/3'], 0, '3x = 29 − 8'],
        ['Solve 9x + 4 = 5x + 32.', ['4x + 4 = 32', '4x = 32 + 4', '4x = 36', 'x = 9'], 1, '4x = 32 − 4']
      ] },
    { t: 'five-percent', type: 'value', says: '5% is 0.05, not 0.5.',
      items: [
        ['A £240 bike goes up by 5%. Work out the new price in pounds.', ['= 240 + 5% of 240', '= 240 + 0.5 × 240', '= 240 + 120', '= 360'], 1, '= 240 + 0.05 × 240'],
        ['Work out 5% of £60 in pounds.', ['= 5% of 60', '= 0.5 × 60', '= 30'], 1, '= 0.05 × 60'],
        ['A coat costs £80 and is reduced by 5%. Work out the sale price in pounds.', ['= 80 − 5% of 80', '= 80 − 0.5 × 80', '= 80 − 40', '= 40'], 1, '= 80 − 0.05 × 80'],
        ['A £300 fee has 5% added. Work out the total in pounds.', ['= 300 + 5% of 300', '= 300 + 0.5 × 300', '= 450'], 1, '= 300 + 0.05 × 300']
      ] },
    { t: 'triangle-half', type: 'value', says: 'A triangle is half of its rectangle: keep the ½.',
      items: [
        ['A triangle has height 8 cm. Its base is made of two parts, 3 cm and 6 cm. Work out its area in cm².', ['= ½ × (3 + 6) × 8', '= ½ × 9 × 8', '= 9 × 8', '= 72'], 2, '= 9 × 4'],
        ['A triangle has height 7 cm. Its base is made of two parts, 6 cm and 4 cm. Work out its area in cm².', ['= (6 + 4) × 7', '= 10 × 7', '= 70'], 0, '= ½ × (6 + 4) × 7'],
        ['A triangle has base 12 m and height 5 m. Turf costs £3 a square metre. Work out the cost in pounds.', ['= 3 × (½ × 12 × 5)', '= 3 × (12 × 5)', '= 3 × 60', '= 180'], 1, '= 3 × (6 × 5)'],
        ['Two triangles each have base 6 cm and height 9 cm. Work out their total area in cm².', ['= 2 × (½ × 6 × 9)', '= 2 × (6 × 9)', '= 2 × 54', '= 108'], 1, '= 2 × (3 × 9)']
      ] },
    { t: 'mean-count', type: 'value', says: 'Divide by how many numbers there are.',
      items: [
        ['Find the mean of 4, 7, 9 and 12.', ['= (4 + 7 + 9 + 12) ÷ 4', '= 32 ÷ 3', '= 32/3'], 1, '= 32 ÷ 4'],
        ['Find the mean of 6, 0, 11, 3 and 10.', ['= (6 + 0 + 11 + 3 + 10) ÷ 4', '= 30 ÷ 4', '= 15/2'], 0, '= (6 + 0 + 11 + 3 + 10) ÷ 5'],
        ['Find the mean of 15, 21 and 24.', ['= (15 + 21 + 24) ÷ 3', '= 60 ÷ 2', '= 30'], 1, '= 60 ÷ 3'],
        ['Find the mean of 8, 8, 13, 5, 2 and 6.', ['= (8 + 8 + 13 + 5 + 2 + 6) ÷ 6', '= 42 ÷ 5', '= 42/5'], 1, '= 42 ÷ 6']
      ] },
    { t: 'hours-and-minutes', type: 'value', says: '30 minutes is half an hour, 0.5, not 0.3.',
      items: [
        ['A film lasts 1 h 30 min and is shown 4 times. How many hours is that?', ['= 4 × 1 h 30 min', '= 4 × 1.3', '= 5.2'], 1, '= 4 × 1.5'],
        ['A shift lasts 7 h 15 min. How many hours are 4 shifts?', ['= 4 × 7 h 15 min', '= 4 × 7.15', '= 28.6'], 1, '= 4 × 7.25'],
        ['A match and its break last 1 h 45 min. How many hours are 3 matches?', ['= 3 × 1 h 45 min', '= 3 × 1.45', '= 4.35'], 1, '= 3 × 1.75'],
        ['A lesson lasts 1 h 12 min. How many hours are 5 lessons?', ['= 5 × 1 h 12 min', '= 5 × 1.12', '= 5.6'], 1, '= 5 × 1.2']
      ] },
    { t: 'angles-360', type: 'equation', says: 'The angles in a triangle add up to 180°.',
      items: [
        ['Two angles of a triangle are 55° and 65°. Find the third angle, x.', ['55 + 65 = 120', 'x = 360 − 120', 'x = 240'], 1, 'x = 180 − 120'],
        ['A triangle has angles of 90°, 35° and x. Find x.', ['x + 90 + 35 = 360', 'x + 125 = 360', 'x = 235'], 0, 'x + 90 + 35 = 180'],
        ['A triangle has one angle of 40° and two equal angles, x. Find x.', ['2x + 40 = 360', '2x = 320', 'x = 160'], 0, '2x + 40 = 180'],
        ['A triangle has angles of x, 2x and 3x. Find x.', ['x + 2x + 3x = 6x', '6x = 360', 'x = 60'], 1, '6x = 180']
      ] },
    { t: 'ratio-one-part', type: 'value', says: 'Divide by the total number of parts, not by one side of the ratio.',
      items: [
        ['Share £60 in the ratio 2 : 3. Work out the larger share in pounds.', ['= 3 × (60 ÷ (2 + 3))', '= 3 × (60 ÷ 2)', '= 3 × 30', '= 90'], 1, '= 3 × (60 ÷ 5)'],
        ['Share £84 in the ratio 3 : 4. Work out the smaller share in pounds.', ['= 3 × (84 ÷ 3)', '= 3 × 28', '= 84'], 0, '= 3 × (84 ÷ 7)'],
        ['Share 72 sweets in the ratio 5 : 4 : 3. How many is the first share?', ['= 5 × (72 ÷ (5 + 4 + 3))', '= 5 × (72 ÷ 3)', '= 5 × 24', '= 120'], 1, '= 5 × (72 ÷ 12)'],
        ['Share £90 in the ratio 4 : 5. Work out the larger share in pounds.', ['= 5 × (90 ÷ 5)', '= 5 × 18', '= 90'], 0, '= 5 × (90 ÷ 9)']
      ] }
  ];
  // The value and solution each Stage 3 question has (kept beside its item; the verifier works them out again).
  var SLIP_ANSWERS = {
    'add-before-multiply': ['19', '29', '17', '21'], 'negative-subtract': ['-8', '-9', '-12', '-8'],
    'negative-square': ['4', '50', '21', '14'], 'adding-bottoms': ['7/12', '9/10', '9/10', '7/12'],
    'expand-first-only': ['5', '4', '8', '5'], 'sign-when-moving': ['8', '8', '7', '7'],
    'five-percent': ['252', '3', '76', '315'], 'triangle-half': ['36', '35', '90', '54'],
    'mean-count': ['8', '6', '20', '7'], 'hours-and-minutes': ['6', '29', '5.25', '6'],
    'angles-360': ['60', '55', '70', '30'], 'ratio-one-part': ['36', '36', '30', '50']
  };

  /* ---------- building ---------- */
  function phrasesOf(q) { var out = [], re = /\[\[(.+?)\]\]/g, m; while ((m = re.exec(q))) out.push(m[1]); return out; }

  function drawn(r, spec, seen) {
    for (var tries = 0; tries < 500; tries++) {
      var v = spec.gen(r);
      if (!v) continue;
      var k = JSON.stringify(v);
      if (seen[k]) continue;
      seen[k] = 1;
      return v;
    }
    throw new Error('rtfq-gen: no new numbers for ' + spec.t);
  }

  function readItem(spec, rank, i, v, stage) {
    var q = spec.text[i](v);
    var trap = spec.trapFor ? spec.trapFor(i, v) : spec.trap;
    var item = { key: 's' + stage + '-' + spec.t + '-' + (i % 3 + 1), stage: stage, t: spec.t, rank: rank, q: q, trap: trap,
      phrases: phrasesOf(q), kind: spec.kind, answer: spec.right(v), misread: spec.wrong(v), working: spec.working(v),
      says: spec.says(v, trap), why: spec.why };
    if (stage !== 1) item.student = spec.student(v);
    return item;
  }

  var cache = {};
  function bank(stage) {
    if (cache[stage]) return cache[stage];
    var out = [], r = makeRng(SEED + stage);
    if (stage === 1 || stage === 2) {
      READ.forEach(function (spec, rank) {
        // one stream of numbers per template, shared by the two stages, so Stage 2's numbers are new
        var rr = makeRng(SEED + 100 + rank), seen = {}, all = [];
        for (var i = 0; i < 6; i++) all.push(drawn(rr, spec, seen));
        var from = stage === 1 ? 0 : 3;
        for (var j = from; j < from + 3; j++) {
          var item = readItem(spec, rank, j, all[j], stage);
          if (stage === 2) item.choices = fourOf(r, item);
          out.push(item);
        }
      });
    } else if (stage === 3) {
      SLIPS.forEach(function (slip, rank) {
        slip.items.forEach(function (d, i) {
          // d: question, the student's lines, the first wrong line (0 based), that line put right
          var lines = d[1];
          out.push({ key: 's3-' + slip.t + '-' + (i + 1), stage: 3, t: slip.t, rank: rank, q: d[0], type: slip.type,
            lines: lines, wrong: d[2], fix: d[3], kind: SLIP_ANSWERS[slip.t][i].indexOf('/') > 0 ? 'fraction' : 'number',
            answer: SLIP_ANSWERS[slip.t][i], misread: lines[lines.length - 1].replace(/^(x )?= /, '').replace('−', '-'), says: slip.says });
        });
      });
    } else if (stage === 4) {
      HIGHER.forEach(function (spec, rank) {
        var rr = makeRng(SEED + 400 + rank), seen = {};
        for (var i = 0; i < 6; i++) {
          var v = spec.items ? spec.items[i] : drawn(rr, spec, seen);
          var q = spec.text[i](v);
          var item = { key: 's4-' + spec.t + '-' + (i + 1), stage: 4, t: spec.t, rank: rank, q: q, trap: spec.trap(v, phrasesOf(q)),
            phrases: phrasesOf(q), kind: spec.kind, answer: spec.right(v), misread: spec.wrong(v), working: spec.working(v),
            student: spec.student(v), says: spec.says(v), why: spec.why };
          item.choices = fourOf(r, item);
          out.push(item);
        }
      });
    }
    cache[stage] = out;
    return out;
  }

  // Step 1 of Stages 2 and 4: the trap and three other phrases from the same question
  function fourOf(r, item) {
    var others = item.phrases.filter(function (p) { return p !== item.trap; });
    return shuffle(r, shuffle(r, others).slice(0, 3).concat(item.trap));
  }

  function session(stage, seed, count) {
    var r = makeRng(seed), byT = {};
    bank(stage).forEach(function (it) { (byT[it.t] = byT[it.t] || []).push(it); });
    var ts = shuffle(r, Object.keys(byT)).slice(0, count || 8);
    var items = ts.map(function (t) { return byT[t][int(r, 0, byT[t].length - 1)]; });
    items.sort(function (a, b) { return a.rank - b.rank; });
    var names = shuffle(r, NAMES), n = 0;
    return items.map(function (it) {
      var who = names[n++], student = names[n++];
      var copy = JSON.parse(JSON.stringify(it));
      function fill(s) { return s.replace(/\{N\}/g, who).replace(/\{S\}/g, student); }
      copy.q = fill(copy.q);
      if (copy.phrases) copy.phrases = copy.phrases.map(fill);
      if (copy.choices) copy.choices = copy.choices.map(fill);
      if (copy.trap) copy.trap = fill(copy.trap);
      copy.who = who; copy.studentName = student;
      return copy;
    });
  }

  /* RTFQ-FRIDAY: the page decides when each may be said (games/rtfq/index.html). */
  var LINES = {
    start: 'I\'ve read the title. How hard can it be?',
    the: 'I think THE is the most important word here.',
    and: 'I\'ve circled AND. Twice.',
    of: 'OF. It\'s always OF.',
    stop: 'I\'ve circled the full stop. They did say read the FULL question.',
    qmark: 'I\'ve circled the question mark. That\'s the bit they\'re asking.',
    equals: 'I\'ve circled the equals sign. It looked lonely.',
    lastline: 'I only check the last line. It\'s nearest the pen.',
    zero: 'Reading between the lines, I think we should multiply both sides by zero.',
    gap: 'Reading between the lines, there\'s a gap. I\'ve left mine blank to match.',
    horse: 'Reading between the lines, I think it\'s the horse again.',
    right1: 'You read ALL of it? There were loads of words.',
    right2: 'I\'d have got that, if I\'d read it.',
    wrong1: 'That\'s what I put. I\'d worry about that.',
    wrong2: 'I had my answer before I saw the question. Saves time.',
    resAll: 'Every one right. Did you get a different question to me?',
    resHalf: '"Some right, some wrong." I stopped reading after "some right".',
    resUnder: 'Try reading them again. I\'m told it\'s different the second time.'
  };

  root.MaffsRTFQ = { STAGES: STAGES, NAMES: NAMES, LINES: LINES, bank: bank, session: session };
})(typeof window !== 'undefined' ? window : this);
