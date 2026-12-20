#!/usr/bin/env python3
# ci-line: Fermi Lab (every chain multiplies to its key, Brilliant in Chromium; every stored figure sourced and green at its step) |  && --selftest
"""Independent verification of Fermi Lab's chains and its stored real-world figures.

Until Oct 2026, 19 of Fermi Lab's 65 items had a model chain that did not multiply to the item's own key: a
step changed unit (400 W x 8,760 h is 3,504,000 Wh, keyed 3,500 kWh) or a subtotal was multiplied in, so a
student who entered every reference exactly was rated Poor. Four real-world figures, typed in by hand with no
source, marked a true answer down (coach fuel, UK energy per person, packed lunches, SMS a day), and hints
stated wrong figures (docs/audits/quoted-statistics-2026-10.md).

The page is loaded in Chromium and its QUESTIONS and FIG read back, then:
  - CHAINS: every item's model chain (each step's reference, multiplied or divided as the step says) is
    recomputed with exact fractions and must rate Brilliant against acceptedAnswer (within a factor of 2,
    the game's getFinalRating). Every reference and key is a positive number.
  - FIGURES: every FIG entry has a value, a source text, a source URL and the source's figures. A step that
    names a figure (fig, figScale) has reference = value x figScale, and each source figure x figScale scores
    green at that step (the game's withinFactor with the step's green band); an item whose answer is a figure
    (answerFig, answerFigScale) rates Brilliant for each source figure. Every FIG entry is read by some item.
  - READABLE (FERMI-NO-HINTS, 19 Dec 2026): no scored step's reference is written in its label or the question, or is
    the product of two numbers there (or their quotient, in a label). CONVERSION: no scored step is a unit conversion
    (a label "<unit> in a/an/1 ..." or "<unit> per <unit>" with a conversion constant, or one carrying the working), and every convert entry is
    a known constant. NO HINTS: no step in any tier has a hint.
  - BUILT WORDS: an item that names a figure states it in its note (as the value, the scaled value, a
    percentage or "1 in N"), and the item's line in the page source never types it: the words are built
    from FIG, so changing the figure changes the words.
  - IN CHROMIUM: every item is played on the page: each reference typed into its step and locked (every light
    green), then Calculate Estimate, and the cascade must read Brilliant. Each step that names a figure is then
    played again with each source figure typed in: its light must be green.

  - CORE FOLLOW-UPS (contract FERMI-CORE, 13 Dec 2026): every Core item has a followUp (a step of the chain, a
    new value, a prompt that states it, and three explanations: right, vague, offtopic) and no item keeps the old
    eval_question or eval_answer. The direction is computed, never stored: a bigger value at a multiply step (or
    step 0) makes the estimate larger, at a divide step smaller; right must open with that word ("Larger," or
    "Smaller,"), and neither vague nor offtopic says larger or smaller. A Core key is a whole number (at most two
    decimal places where a step is in pounds), and, as everywhere, within 5/4 of its chain. In Chromium, for every
    Core item after its Brilliant play: Follow-up opens, the computed direction is tapped (feedback opens "Correct."),
    the right explanation is tapped, and the item's score rises by 10; for one item a wrong direction and the vague
    explanation score nothing, the right explanation is marked, and continuing loads the next question.
  - RAW ESCAPES (contract FERMI-ARROW, 13 Dec 2026): on every screen it plays (game, results, follow-up step 1 and
    step 2, end) the visible text must hold no backslash-u-and-four-hex-digits: a \\u2192 written in HTML markup shows
    as those six characters (the follow-up's Continue button did).
  - FOLD (Amendment 1, 13 Dec 2026): the follow-up is two steps, direction then explanation (Continue opens step 2 in
    place of step 1). For every Core item at 320x568, 375x667 and 390x844, after a wrong answer on each step (a
    wrong direction; the vague explanation), the step's feedback and its continue button both end within the
    viewport less the 40 px footer, in page coordinates (rect + scrollY), the page at the top, nothing scrolling
    sideways, every button at least 44 px tall. The worst item and its bottom are printed for each step and size.
    Amendment 2 (13 Dec 2026): at 600 px and under the follow-up's own score bar is hidden and, once an explanation
    is chosen, the spare ones are; at 320x568 all three explanations are visible before the tap, exactly two after
    a wrong one (the chosen and the right) and exactly one after the right one.

    python scripts/verify-fermi-lab.py [--file PATH] [--selftest]

--file checks another copy of the page (served in place of the real one). --selftest plants faults in a copy
(a chain that changes unit, a note that types its figure, a figure its source no longer supports, a follow-up
whose right explanation contradicts its direction, a vague one that says "larger", a Core key of 112.5, an
eval_question left in, both follow-up steps forced onto one view, an explanation hidden before the tap, a raw \\u2192 in a button) and requires each to be caught.
"""
import argparse
import math
import os
import re
import sys
import tempfile
from collections import defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'fermi-lab'
PAGE = os.path.join(bc.GAMES_DIR, SLUG, 'index.html')

READ = """() => {
  const out = {fig: FIG, items: []};
  for (const tier in QUESTIONS) for (const q of QUESTIONS[tier]) out.items.push(Object.assign({tier: tier}, q));
  return out;
}"""

# The follow-up's fold (contract FERMI-CORE Amendment 1): after a wrong answer on each step, its feedback and its
# continue button end within the viewport less the 40 px footer, in page coordinates (rect + scrollY, as
# measure-phone-fit.py does), the page left at the top of the step.
FOLD_SIZES = [(320, 568), (375, 667), (390, 844)]
FOLD_FOOTER = 40
FOLD_STEP = """([step]) => {
  const bot = id => { const r = document.getElementById(id).getBoundingClientRect(); return Math.round(r.bottom + scrollY); };
  const wrongDir = want => (want === 'larger' ? 'smaller' : 'larger');
  const out = {};
  document.getElementById('nextBtn').click();
  const want = followDirection(currentQ).answer;
  document.querySelector('#fuDirBtns [data-val="' + wrongDir(want) + '"]').click();
  if (step === 1) {
    out.feedback = bot('fuDirFb'); out.button = bot('fuContBtn');
    out.minH = Math.min(...Array.from(document.querySelectorAll('#fuDirBtns .fu-btn, #fuContBtn')).map(x => x.getBoundingClientRect().height));
  } else {
    document.getElementById('fuContBtn').click();
    const shown = () => Array.from(document.querySelectorAll('#fuExpBtns .fu-btn')).filter(b => b.getClientRects().length > 0).length;
    out.shownBefore = shown();
    document.querySelector('#fuExpBtns [data-val="' + (step === 3 ? 'right' : 'vague') + '"]').click();
    out.shownAfter = shown();
    out.feedback = bot('fuExpFb'); out.button = bot('fuNextBtn');
    out.minH = Math.min(...Array.from(document.querySelectorAll('#fuExpBtns .fu-btn, #fuNextBtn')).filter(x => x.getClientRects().length > 0).map(x => x.getBoundingClientRect().height));
  }
  out.scrollY = Math.round(scrollY);
  out.sideways = document.documentElement.scrollWidth > innerWidth;
  return out;
}"""

# A raw escape shown to a student (contract FERMI-ARROW, 13 Dec 2026): a \\uXXXX written in HTML markup is not
# translated, so the button read "Continue \\u2192". window.__raw(screen) reads what the screen shows and records a hit.
RAWJS = r"""() => {
  window.__rawHits = [];
  window.__raw = screen => {
    const m = document.body.innerText.match(/\\u[0-9a-fA-F]{4}/g);
    if (m) window.__rawHits.push({screen: screen, found: m, text: document.body.innerText.slice(0, 200)});
  };
}"""

PLAY = """async ([tier, id, values]) => {
  currentTier = tier;
  startGame(0);
  const q = QUESTIONS[tier].find(x => x.id === id);
  sessionQuestions = [q]; sessionLength = 1; qIndex = 0;
  loadQuestion();
  window.__raw('game');
  const lights = [];
  for (let i = 0; i < values.length; i++) {
    if (q.chain[i].given) { lights.push('given'); continue; }   // FERMI-GIVENS: a locked Given row has no box to type in
    const input = document.getElementById('input-' + i);
    input.value = values[i];
    document.getElementById('submitBtn-' + i).click();
    lights.push(document.getElementById('light-' + i).className.replace('step-light', '').trim());
  }
  const btn = document.getElementById('chainSubmitBtn');
  if (btn.disabled) return {lights: lights, rating: null};
  btn.click();
  window.__raw('results');
  return {lights: lights, rating: document.getElementById('cascadeRating').textContent};
}"""

# After a Core item is marked: the follow-up. `want` is the direction this script computed; `wrong` taps a wrong
# direction and the vague explanation, in a two-question session so that continuing has a next question to load.
FOLLOW = """([want, wrong, nextId]) => {
  const out = {};
  if (wrong) {
    const q2 = QUESTIONS.core.find(x => x.id === nextId);
    sessionQuestions = [currentQ, q2]; sessionLength = 2;
  }
  const before = totalScore;
  out.nextLabel = document.getElementById('nextBtn').textContent;
  document.getElementById('nextBtn').click();
  out.opened = document.getElementById('followScreen').classList.contains('active');
  out.prompt = document.getElementById('fuPrompt').textContent;
  out.hasQuestion = document.getElementById('fuQuestion').textContent === currentQ.question;
  out.dirButtons = Array.from(document.querySelectorAll('#fuDirBtns [data-val]')).map(b => b.dataset.val);
  const tap = wrong ? (want === 'larger' ? 'smaller' : 'larger') : want;
  document.querySelector('#fuDirBtns [data-val="' + tap + '"]').click();
  window.__raw('follow-up step 1');
  out.dirFb = document.getElementById('fuDirFb').textContent;
  out.dirRightMarked = document.querySelector('#fuDirBtns [data-val="' + want + '"]').classList.contains('fu-right');
  out.contShown = document.getElementById('fuContBtn').style.display !== 'none';
  document.getElementById('fuContBtn').click();
  window.__raw('follow-up step 2');
  out.step1Hidden = document.getElementById('fuStep1').style.display === 'none';
  out.expVisible = document.getElementById('fuStep2').style.display !== 'none';
  out.expValues = Array.from(document.querySelectorAll('#fuExpBtns [data-val]')).map(b => b.dataset.val).sort();
  const pick = wrong ? 'vague' : 'right';
  document.querySelector('#fuExpBtns [data-val="' + pick + '"]').click();
  window.__raw('follow-up step 2, answered');
  out.expFb = document.getElementById('fuExpFb').textContent;
  out.expRightMarked = document.querySelector('#fuExpBtns [data-val="right"]').classList.contains('fu-right');
  out.gain = totalScore - before;
  out.line = document.getElementById('fuScore').textContent;
  out.nextShown = document.getElementById('fuNextBtn').style.display !== 'none';
  if (wrong) {
    document.getElementById('fuNextBtn').click();
    out.continued = document.getElementById('gameScreen').classList.contains('active') && currentQ === sessionQuestions[1] && qIndex === 1;
  }
  return out;
}"""


# The key follows the chain (Jon's ruling, 13 Oct 2026, Part 2 #6; fermi-lab-s1-003). Brilliant is a factor of 2,
# which let piano-tuners-london key 140 against a chain of 82 (factor 1.7). The widest item today is 1.12.
KEY_PIN = F(5, 4)


def frac(x):
    return F(repr(float(x))) if not isinstance(x, int) else F(x)


def within(player, ref, factor):
    r = frac(player) / frac(ref)
    return F(1) / frac(factor) <= r <= frac(factor)


def model_product(q):
    m = frac(q['chain'][0]['reference'])
    for s in q['chain'][1:]:
        m = m / frac(s['reference']) if s.get('operation') == 'divide' else m * frac(s['reference'])
    for c in q.get('convert', []):
        m = m / frac(c['by']) if c['op'] == 'divide' else m * frac(c['by'])
    return m


def factor_of(a, b):
    return max(a / b, b / a)


def js_num(x):
    """How a student would type the value: plain digits, or e-notation for very large and small numbers."""
    x = float(x)
    if x != 0 and (abs(x) >= 1e15 or abs(x) < 1e-4):
        return f'{x:.6e}'.replace('e+', 'e')
    s = f'{x:.10f}'.rstrip('0').rstrip('.')
    return s


def fig_text(v):
    """The page's figText: thousands separated by commas, decimals as JavaScript's String() writes them."""
    v = float(v)
    s = str(int(v)) if v == int(v) else repr(round(v, 12))
    whole, dot, frac_part = s.partition('.')
    return re.sub(r'\B(?=(\d{3})+(?!\d))', ',', whole) + dot + frac_part


def direction(q):
    """The follow-up's answer, computed as the page does and as the contract states it (never stored)."""
    f = q['followUp']
    s = q['chain'][f['step']]
    up = f['value'] > s['reference']
    divides = f['step'] != 0 and s.get('operation') == 'divide'
    return 'larger' if up != divides else 'smaller'


def prompt_states(value, prompt):
    """The prompt writes the value as a number (commas allowed, so 2 may read 2.00 in pounds) or, under 1, a percentage."""
    for m in re.finditer(r'(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(%?)', prompt):
        n = float(m.group(1).replace(',', '') + (m.group(2) or ''))
        if m.group(3):
            if value < 1 and abs(n / 100 - value) < 1e-9:
                return True
        elif abs(n - value) < 1e-9:
            return True
    return False


def check_followups(data, rep):
    for q in data['items']:
        iid = q['id']
        for k in ('eval_question', 'eval_answer'):
            if k in q:
                rep[('followup', iid)].append(f'{k} is still on the item (it is replaced by followUp)')
        if q['tier'] != 'core':
            if 'followUp' in q:
                rep[('followup', iid)].append('only Core items carry a followUp')
            continue
        key = q.get('acceptedAnswer')
        pounds = any(str(s.get('unit', '')).startswith('\u00a3') for s in q['chain'])
        if isinstance(key, (int, float)):
            if pounds:
                if round(key, 2) != key:
                    rep[('core key', iid)].append(f'key {key} has more than two decimal places')
            elif key != int(key):
                rep[('core key', iid)].append(f'key {key} is not a whole number: an estimate is a whole number, never a decimal')
        f = q.get('followUp')
        if not isinstance(f, dict):
            rep[('followup', iid)].append('no followUp')
            continue
        if not isinstance(f.get('step'), int) or not 0 <= f['step'] < len(q['chain']):
            rep[('followup', iid)].append(f'step {f.get("step")!r} does not index the chain')
            continue
        if not isinstance(f.get('value'), (int, float)) or f['value'] <= 0 or f['value'] == q['chain'][f['step']]['reference']:
            rep[('followup', iid)].append(f'value {f.get("value")!r} is not a positive number different from the step\'s reference')
            continue
        for k in ('prompt', 'right', 'vague', 'offtopic'):
            if not isinstance(f.get(k), str) or not f[k].strip():
                rep[('followup', iid)].append(f'no {k} text')
        if rep.get(('followup', iid)):
            continue
        want = direction(q)
        first = f['right'].split(' ')[0]
        if first != want.capitalize() + ',':
            rep[('followup', iid)].append(f'the direction is {want} but right opens {first!r}')
        for k in ('vague', 'offtopic'):
            if re.search(r'\b(larger|smaller)\b', f[k], re.I):
                rep[('followup', iid)].append(f'{k} says larger or smaller: it must not give the direction away')
        if not prompt_states(f['value'], f['prompt']):
            rep[('followup', iid)].append(f'the prompt does not state the value {f["value"]}')


def item_line(src, iid):
    m = re.search(r'^\{id:"' + re.escape(iid) + r'",.*$', src, re.M)
    return m.group(0) if m else ''


def check_givens(data, rep):
    """FERMI-GIVENS (15 Dec 2026): a question may give ONE starting number, shown as a locked Given row first in the chain
    (no tolerance, no input). In a Core item the Given's value is in the question's own words."""
    for q in data['items']:
        iid, chain = q['id'], q['chain']
        gs = [i for i, s in enumerate(chain) if s.get('given')]
        if len(gs) > 1:
            rep[('given', iid)].append(f'{len(gs)} Given rows (at most one)')
        if gs and gs[0] != 0:
            rep[('given', iid)].append('the Given row is not first in the chain')
        for i, s in enumerate(chain):
            if s.get('given'):
                if 'tolerance' in s:
                    rep[('given', iid)].append(f'step {i}: a Given carries no tolerance')
                if q['tier'] == 'core' and not prompt_states(s['reference'], q['question']):
                    rep[('given', iid)].append(f'step {i}: the Given value {s["reference"]} is not in the question text')


# FERMI-NO-HINTS (19 Dec 2026): no scored step's answer can be read off the screen, in any tier.
NUMBER = re.compile(r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?')
# A label that names a conversion: "<unit> in a/an/1 ..." or "<unit> per <unit>" (Project Claude, 19 Dec 20:00). A real
# estimate that only happens to equal a constant ("Years a dog lives") is not one.
UNITS = r'(?:second|minute|hour|day|week|month|year|gram|kilogram|millilitre|litre|metre|kilometre)s?'
UNIT_WORD = re.compile(r'(?i)^' + UNITS + r' (?:in (?:a|an|1)\b|per ' + UNITS + r'\b)')
CONSTANTS = (7, 12, 24, 52, 60, 365, 1000, 3600, 8760, 86400, 525600, 31536000)


def numbers_in(text):
    """The numbers written in the text (commas allowed; × and ÷ separate them), and every ordered pair of them."""
    ns = [frac(float(n.replace(',', ''))) for n in NUMBER.findall(text)]
    pairs = [(x, y) for i, x in enumerate(ns) for j, y in enumerate(ns) if i != j]
    return ns, pairs


def check_readable(data, rep):
    for q in data['items']:
        for i, s in enumerate(q['chain']):
            if s.get('given'):
                continue
            v = frac(s['reference'])
            ns, pairs = numbers_in(s['label'])
            if v in ns or any(x * y == v or (y and x / y == v) for x, y in pairs):
                rep[('readable', q['id'])].append(f'step {i} ({s["label"]}): {s["reference"]} can be read off the label')
            ns, pairs = numbers_in(q['question'])
            if v in ns or any(x * y == v for x, y in pairs):
                rep[('readable', q['id'])].append(f'step {i} ({s["label"]}): {s["reference"]} can be read off the question')


def check_conversions(data, rep):
    for q in data['items']:
        for i, s in enumerate(q['chain']):
            if s.get('given'):
                continue
            label = s['label']
            if UNIT_WORD.match(label) and s['reference'] in CONSTANTS:
                rep[('conversion', q['id'])].append(f'step {i} ({label}): a unit conversion is a scored step')
            if 'Convert' in label or '÷' in label or '×' in label:
                rep[('conversion', q['id'])].append(f'step {i} ({label}): the label carries the working')
        for c in q.get('convert', []):
            if c.get('op') not in ('multiply', 'divide') or c.get('by') not in CONSTANTS or ' to ' not in c.get('label', ''):
                rep[('conversion', q['id'])].append(f'convert entry {c} is not a known unit conversion')


def check_no_hints(data, rep):
    for q in data['items']:
        for i, s in enumerate(q['chain']):
            if 'hint' in s:
                rep[('hint', q['id'])].append(f'step {i} ({s["label"]}) has a hint')


def check_data(data, src, rep):
    fig = data['fig']
    used = set()
    for name, f in fig.items():
        s = f.get('source') if isinstance(f.get('source'), dict) else {}
        if not isinstance(f.get('value'), (int, float)) or f['value'] <= 0:
            rep[('figure', name)].append('no positive value')
        if not s.get('text') or not re.match(r'https?://', s.get('url', '')):
            rep[('figure', name)].append('no source text or URL')
        if not s.get('figures') or not all(isinstance(v, (int, float)) and v > 0 for v in s['figures']):
            rep[('figure', name)].append("no source figures")
    for q in data['items']:
        iid = q['id']
        if not q['chain'] or not all(isinstance(s.get('reference'), (int, float)) and s['reference'] > 0 for s in q['chain']):
            rep[('chain', iid)].append('a step has no positive reference')
            continue
        if not isinstance(q.get('acceptedAnswer'), (int, float)) or q['acceptedAnswer'] <= 0:
            rep[('chain', iid)].append('no positive acceptedAnswer')
            continue
        m = model_product(q)
        k = frac(q['acceptedAnswer'])
        if factor_of(m, k) > KEY_PIN:
            rep[('chain', iid)].append(f'model chain gives {float(m):.6g}, key {float(k):.6g}: factor '
                                        f'{float(factor_of(m, k)):.3g}; the key follows the chain (within {KEY_PIN}), '
                                        f'which the Brilliant band (factor 2) alone does not pin (fermi-lab-s1-003: key 140, chain 82)')
        if factor_of(m, k) > 2:
            rep[('chain', iid)].append(f'model chain gives {float(m):.6g}, key {float(k):.6g}: factor '
                                        f'{float(factor_of(m, k)):.3g}, not Brilliant')
        named = []
        for i, s in enumerate(q['chain']):
            if 'fig' not in s:
                continue
            name, scale = s['fig'], s.get('figScale', 1)
            named.append((name, scale))
            if name not in fig:
                rep[('figure use', iid)].append(f'step {i} names unknown figure {name}')
                continue
            used.add(name)
            want = frac(fig[name]['value']) * frac(scale)
            if abs(frac(s['reference']) - want) > want * F(1, 10**9):
                rep[('figure use', iid)].append(f'step {i} reference {s["reference"]} is not {name} x {scale}')
            for v in fig[name]['source']['figures']:
                if not within(frac(v) * frac(scale), s['reference'], s['tolerance']['green']):
                    rep[('source figure', iid)].append(f'step {i}: the source figure {v} ({name}) is not green '
                                                       f'against {s["reference"]} (band {s["tolerance"]["green"]})')
        if 'answerFig' in q:
            name, scale = q['answerFig'], q.get('answerFigScale', 1)
            named.append((name, scale))
            if name not in fig:
                rep[('figure use', iid)].append(f'answer names unknown figure {name}')
            else:
                used.add(name)
                for v in fig[name]['source']['figures']:
                    if factor_of(frac(v) * frac(scale), k) > 2:
                        rep[('source figure', iid)].append(f'the source figure {v} ({name}) is not Brilliant '
                                                           f'against the key {q["acceptedAnswer"]}')
        # built words: stated in the note, never typed on the item's line
        words = q.get('answerNote', '')
        line = item_line(src, iid)
        for name, scale in named:
            if name not in fig:
                continue
            v = fig[name]['value']
            forms = {fig_text(v), fig_text(v * scale)}
            if v < 1:
                forms |= {str(round(v * 100)) + '%', '1 in ' + str(round(1 / v))}
            for x in (v, v * scale):
                if x >= 1e9:
                    forms.add(fig_text(x / 1e9) + ' billion')
                elif x >= 1e6:
                    forms.add(fig_text(x / 1e6) + ' million')
            if not any(f in words for f in forms):
                rep[('built words', iid)].append(f'the note does not state {name} ({sorted(forms)})')
            for f in forms:
                if re.search(r'(?<![\d.,])' + re.escape(f) + r'(?![\d,]|\.\d)', line):
                    rep[('built words', iid)].append(f'the page types "{f}" ({name}) instead of building it from FIG')
    for name in fig:
        if name not in used and not re.search(r'FIG\.' + re.escape(name) + r'\b', src.split('// ─── QUESTION BANK ───', 1)[-1]):
            rep[('figure', name)].append('no item reads it')


def play(page, data, rep, counts):
    fig = data['fig']
    for q in data['items']:
        values = [js_num(s['reference']) for s in q['chain']]
        r = page.evaluate(PLAY, [q['tier'], q['id'], values])
        counts['played'] += 1
        if any(l not in ('green', 'given') for l in r['lights']):
            rep[('chromium', q['id'])].append(f'references typed in: lights {r["lights"]}')
        if not r['rating'] or not r['rating'].startswith('Brilliant'):
            rep[('chromium', q['id'])].append(f'references typed in: rated {r["rating"]!r}, not Brilliant')
        for i, s in enumerate(q['chain']):
            if 'fig' not in s or s['fig'] not in fig:
                continue
            for v in fig[s['fig']]['source']['figures']:
                vals = list(values)
                vals[i] = js_num(float(frac(v) * frac(s.get('figScale', 1))))
                r2 = page.evaluate(PLAY, [q['tier'], q['id'], vals])
                counts['source figures played'] += 1
                if r2['lights'][i] != 'green':
                    rep[('chromium', q['id'])].append(f'step {i}: the source figure {vals[i]} lights {r2["lights"][i]!r}')
    core = [q for q in data['items'] if q['tier'] == 'core' and isinstance(q.get('followUp'), dict)]
    for n, q in enumerate(core):
        want = direction(q)
        values = [js_num(s['reference']) for s in q['chain']]
        page.evaluate(PLAY, [q['tier'], q['id'], values])
        r = page.evaluate(FOLLOW, [want, False, ''])
        counts['follow-ups played'] += 1
        if n == 0:   # the end screen, once: the continue button of a one-question session
            page.evaluate("() => { document.getElementById('fuNextBtn').click(); window.__raw('end'); }")
        where = ('chromium follow-up', q['id'])
        if r['nextLabel'] != 'Follow-up \u2192':
            rep[where].append(f'the results button reads {r["nextLabel"]!r}, not "Follow-up \u2192"')
        if not r['opened'] or r['prompt'] != q['followUp']['prompt'] or not r['hasQuestion']:
            rep[where].append('the follow-up did not open with the question and its prompt')
        if sorted(r['dirButtons']) != ['larger', 'smaller', 'unchanged']:
            rep[where].append(f'direction buttons {r["dirButtons"]}')
        if not r['dirFb'].startswith('Correct.') or not r['dirRightMarked']:
            rep[where].append(f'tapping {want} gave {r["dirFb"]!r}, not "Correct."')
        if not r['contShown'] or not r['step1Hidden'] or not r['expVisible'] or r['expValues'] != ['offtopic', 'right', 'vague']:
            rep[where].append(f'Continue did not replace step 1 with the three explanations ({r["expValues"]})')
        if not r['expFb'].startswith('That earns the mark') or not r['expRightMarked']:
            rep[where].append(f'the right explanation gave {r["expFb"]!r}')
        if r['gain'] != 10 or r['line'] != 'Follow-up: +5 +5' or not r['nextShown']:
            rep[where].append(f'score rose by {r["gain"]} ({r["line"]!r}), not 10 (+5 +5), or no continue button')
        if n == 0:
            page.evaluate(PLAY, [q['tier'], q['id'], values])
            w = page.evaluate(FOLLOW, [want, True, core[1]['id']])
            counts['wrong follow-ups played'] += 1
            if not w['dirFb'].startswith('Not quite.') or not w['dirRightMarked']:
                rep[where].append(f'a wrong direction gave {w["dirFb"]!r}, or the right one was not marked')
            if w['gain'] != 0 or w['line'] != 'Follow-up: +0 +0':
                rep[where].append(f'wrong answers scored {w["gain"]} ({w["line"]!r}), not 0')
            if not w['expFb'].startswith('No mark.') or not w['expRightMarked']:
                rep[where].append(f'the vague explanation gave {w["expFb"]!r}, or the right one was not marked')
            if not w.get('continued'):
                rep[where].append('continuing after a wrong follow-up did not load the next question')
    collect_raw(page, rep)


def collect_raw(page, rep):
    seen = set()
    for hit in page.evaluate('() => window.__rawHits.splice(0)'):
        k = (hit['screen'], tuple(hit['found']))
        if k not in seen:
            seen.add(k)
            rep[('raw escape', hit['screen'])].append(f'{hit["found"]} shown to a student: {hit["text"]!r}')


def probe_raw(page, data, rep):
    """The raw-escape scan on one Core item's screens, for the self-test (no full play)."""
    q = next(x for x in data['items'] if x['tier'] == 'core' and isinstance(x.get('followUp'), dict))
    page.evaluate(PLAY, [q['tier'], q['id'], [js_num(s['reference']) for s in q['chain']]])
    page.evaluate(FOLLOW, [direction(q), False, ''])
    page.evaluate("() => { document.getElementById('fuNextBtn').click(); window.__raw('end'); }")
    collect_raw(page, rep)


# FERMI-RESULTS-FOLD (Jon, 1 Oct 2026; built 15 Dec 2026): on the results screen, Next ends above the fold at each phone size
# whatever the chain's length, with the estimate and the "within factor" rating still on the screen.
RESULTS_NEXT = """() => { const r = e => Math.round(e.getBoundingClientRect().bottom + scrollY);
  return {next: r(document.getElementById('nextBtn')), rating: document.getElementById('cascadeRating').textContent,
          estimate: document.getElementById('cascadeEstimate').textContent, vis: getComputedStyle(document.getElementById('cascadeFinal')).opacity}; }"""


def results_fold(page, data, rep, counts, limit=None):
    items = data['items'][:limit] if limit else data['items']
    worst = {}
    for (w, h) in FOLD_SIZES:
        page.set_viewport_size({'width': w, 'height': h})
        for q in items:
            page.evaluate(PLAY, [q['tier'], q['id'], [js_num(s['reference']) for s in q['chain']]])
            r = page.evaluate(RESULTS_NEXT)
            counts['results fold readings'] += 1
            if r['next'] > worst.get((w, h), (0, ''))[0]:
                worst[(w, h)] = (r['next'], q['id'])
            where = ('chromium results fold', q['id'])
            if r['next'] > h - FOLD_FOOTER:
                rep[where].append(f'results Next ends at {r["next"]} at {w}x{h}; the fold is {h - FOLD_FOOTER}')
            if not r['rating'].startswith('Brilliant') or 'within factor of' not in r['rating'] or not r['estimate'].startswith('Your estimate') or r['vis'] != '1':
                rep[where].append(f'at {w}x{h} the estimate or the within-factor rating is missing: {r}')
    page.set_viewport_size({'width': 1280, 'height': 800})
    for (w, h), (b, iid) in sorted(worst.items()):
        print(f'  results Next worst at {w}x{h}: {iid} ends {b} (fold {h - FOLD_FOOTER})')


def fold(page, data, rep, counts, limit=None):
    """FOLD: every Core item, each step, each phone size, after a wrong answer. Prints the worst bottoms."""
    core = [q for q in data['items'] if q['tier'] == 'core' and isinstance(q.get('followUp'), dict)][:limit]
    worst = {}
    for (w, h) in FOLD_SIZES:
        page.set_viewport_size({'width': w, 'height': h})
        for q in core:
            values = [js_num(s['reference']) for s in q['chain']]
            for step in ((1, 2, 3) if w == 320 else (1, 2)):
                page.evaluate(PLAY, [q['tier'], q['id'], values])
                r = page.evaluate(FOLD_STEP, [step])
                counts['fold readings'] += 1
                if step >= 2 and w == 320:
                    want_after = 1 if step == 3 else 2
                    if r['shownBefore'] != 3 or r['shownAfter'] != want_after:
                        rep[('chromium fold', q['id'])].append(
                            f'the explanations shown: {r["shownBefore"]} before the tap (3), {r["shownAfter"]} after '
                            f'a {"right" if step == 3 else "wrong"} one ({want_after})')
                bottom = max(r['feedback'], r['button'])
                if step < 3 and bottom > worst.get((w, h, step), (0, ''))[0]:
                    worst[(w, h, step)] = (bottom, q['id'])
                where = ('chromium fold', q['id'])
                if bottom > h - FOLD_FOOTER and step < 3:
                    rep[where].append(f'step {step} at {w}x{h}: feedback ends {r["feedback"]}, button {r["button"]}; the fold is {h - FOLD_FOOTER}')
                if r['scrollY'] != 0:
                    rep[where].append(f'step {step} at {w}x{h}: the page is scrolled {r["scrollY"]} px, not at the top of the step')
                if r['sideways']:
                    rep[where].append(f'step {step} at {w}x{h}: the page scrolls sideways')
                if r['minH'] < 44:
                    rep[where].append(f'step {step} at {w}x{h}: a button is {r["minH"]:.0f} px tall (44 px minimum)')
    page.set_viewport_size({'width': 1280, 'height': 800})
    for (w, h, step), (b, iid) in sorted(worst.items()):
        print(f'  fold worst, step {step} at {w}x{h}: {iid} ends {b} (fold {h - FOLD_FOOTER})')


# DAILY-FERMI: the day's question, the board number and the first-attempt rule. A date picks a Core question; the number
# ranks a closer estimate, then more follow-up marks, higher; a second play on the same day submits nothing.
DAILY = """async () => {
  const out = {};
  const days = []; for (let i = 0; i < 50; i++) days.push(MaffsDay.addDays('2026-12-15', i));
  const ids = days.map(d => dailyQuestion(d).id);
  out.distinct = new Set(ids).size;
  out.stable = dailyQuestion('2026-12-15').id === dailyQuestion('2026-12-15').id;
  out.core = ids.every(id => QUESTIONS.core.some(q => q.id === id) && !!QUESTIONS.core.find(q => q.id === id).followUp);
  out.order = [dailyScore(1.2, 0), dailyScore(1.2, 10), dailyScore(1.5, 10), dailyScore(1.5, 5), dailyScore(40, 10)];
  localStorage.clear();
  const subs = [];
  MaffsLeaderboard.submitScore = function () { subs.push(Array.prototype.slice.call(arguments)); return Promise.resolve(); };
  async function playDay() {
    startDaily();
    out.today = MaffsDay.ukDate();
    const q = currentQ, chain = q.chain;
    out.pickedToday = q.id === dailyQuestion(out.today).id;
    for (let i = 0; i < chain.length; i++) {
      if (chain[i].given) continue;
      document.getElementById('input-' + i).value = chain[i].reference;
      document.getElementById('submitBtn-' + i).click();
    }
    document.getElementById('chainSubmitBtn').click();
    document.getElementById('nextBtn').click();
    document.querySelector('#fuDirBtns [data-val="' + followDirection(q).answer + '"]').click();
    document.getElementById('fuContBtn').click();
    document.querySelector('#fuExpBtns [data-val="right"]').click();
    document.getElementById('fuNextBtn').click();
    return document.getElementById('dailyNote').textContent;
  }
  out.note1 = await playDay();
  out.subs1 = subs.length ? subs[0] : null;
  window.MaffsLock && MaffsLock.newSession();
  out.note2 = await playDay();
  out.subs2 = subs.length;
  return out;
}"""


def check_daily(page, rep):
    where = ('chromium daily', 'daily-fermi')
    page.goto(page.url.split('?')[0])
    page.evaluate(RAWJS)
    r = page.evaluate(DAILY)
    if not r['stable'] or r['distinct'] != 50 or not r['core']:
        rep[where].append(f'the day pick: stable {r["stable"]}, {r["distinct"]} distinct in 50 days, all marked Core {r["core"]}')
    o = r['order']
    if not (o[1] > o[0] > o[2] > o[3] > o[4]):
        rep[where].append(f'the board numbers do not rank closer then more marks higher: {o}')
    if not r['pickedToday']:
        rep[where].append('startDaily did not load the question for today')
    s1 = r['subs1']
    if not s1 or s1[0] != 'fermi-lab' or s1[1] != 'day-' + r['today'] or s1[2] != 999900:
        rep[where].append(f'the first attempt submitted {s1}, not fermi-lab / day-{r["today"]} / 999900')
    if r['subs2'] != 1 or 'not ranked' not in r['note2']:
        rep[where].append(f'a second attempt the same day submitted ({r["subs2"]} in all) or did not say so: {r["note2"]!r}')


def run(path, browser_play=True, fold_limit=0, raw_probe=False):
    from playwright.sync_api import sync_playwright
    rep = defaultdict(list)
    counts = defaultdict(int)
    src = open(path, encoding='utf-8').read()
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.add_init_script(bc.NO_LOCK_FRESH_INIT)   # PLAY presses Lock as soon as loadQuestion() renders
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            if os.path.abspath(path) != os.path.abspath(PAGE):
                page.route(f'**/games/{SLUG}/', lambda route: route.fulfill(
                    status=200, content_type='text/html; charset=utf-8', body=src))
            page.goto(f'{base.rstrip("/")}/games/{SLUG}/')
            data = page.evaluate(READ)
            page.evaluate(RAWJS)
            counts['items'] = len(data['items'])
            counts['figures'] = len(data['fig'])
            check_data(data, src, rep)
            check_followups(data, rep)
            check_givens(data, rep)
            check_readable(data, rep)
            check_conversions(data, rep)
            check_no_hints(data, rep)
            if browser_play:
                play(page, data, rep, counts)
            if raw_probe:
                probe_raw(page, data, rep)
            if browser_play or fold_limit:
                fold(page, data, rep, counts, fold_limit or None)
                results_fold(page, data, rep, counts, fold_limit or None)
            if browser_play or fold_limit:
                check_daily(page, rep)
            browser.close()
            for e in errors:
                rep[('page', 'script error')].append(e)
    finally:
        proc.terminate()
        proc.wait()
    return rep, counts


def report(rep, counts):
    print(f'{SLUG}: ' + ', '.join(f'{v} {k}' for k, v in counts.items()))
    for (kind, where), msgs in sorted(rep.items()):
        for m in msgs:
            print(f'  FAIL [{kind}] {where}: {m}')
    return 1 if rep else 0


def plant(src, old, new):
    assert src.count(old) == 1, f'self-test anchor not found once: {old[:60]}'
    return src.replace(old, new)


def selftest():
    src = open(PAGE, encoding='utf-8').read()
    cases = [
        ('a chain that changes unit (household electricity in watts)', 'household-electricity-kwh',
         lambda s: plant(s, 'unit:"kW",reference:0.4,', 'unit:"watts",reference:400,')),
        ('a note that types its figure', 'eq_sleep_loss',
         lambda s: plant(s, 'answerNote:figText(FIG.gcseCohortEngland.value) + " students',
                         'answerNote:"600,000 students')),
        ('a figure its source does not support (coach fuel 8 L/100 km)', 'eq_school_trip',
         lambda s: plant(s, 'coachFuelPer100km: {value:20,', 'coachFuelPer100km: {value:8,')),
        ('a key that is not the chain (piano tuners keyed 140, the chain gives 82: fermi-lab-s1-003)', 'piano-tuners-london',
         lambda s: plant(s, 'acceptedAnswer:82,answerNote:"Classic Fermi problem.', 'acceptedAnswer:140,answerNote:"Classic Fermi problem.')),
        ('a right explanation whose first word contradicts the computed direction', 'eq_canteen',
         lambda s: plant(s, 'right:"Larger, because more students eating', 'right:"Smaller, because more students eating')),
        ('a vague explanation that says "larger"', 'eq_canteen',
         lambda s: plant(s, 'vague:"The answer would change, because the number of students in the canteen varies.',
                         'vague:"The answer would be larger, because the number of students in the canteen varies.')),
        ('a Core key of 112.5 (a decimal on an estimate)', 'eq_morning_routine',
         lambda s: plant(s, 'acceptedAnswer:110,answerNote:"30 ', 'acceptedAnswer:112.5,answerNote:"30 ')),
        ('an eval_question left in', 'eq_canteen',
         lambda s: plant(s, 'followUp:{step:1,value:800,', 'eval_question:"x",followUp:{step:1,value:800,')),
        ('a scored step equal to a number in the question', 'eq_wedding_food',
         lambda s: plant(s, 'question:"Estimate the total cost of the meal for the guests at a wedding."',
                         'question:"Estimate the total cost of the meal for the 100 guests at a wedding."'), 'readable'),
        ('a label that carries the working (x 5)', 'eq_wedding_food',
         lambda s: plant(s, 'label:"Number of guests"', 'label:"Number of guests (20 \u00d7 5)"'), 'conversion'),
        ('a Days in a year step', 'eq_wedding_food',
         lambda s: plant(s, 'chain:[{label:"Number of guests"',
                         'chain:[{label:"Days in a year",unit:"days",reference:365,tolerance:{green:1.1,amber:1.5}},'
                         '{label:"Number of guests"'), 'conversion'),
        ('a hint key', 'eq_wedding_food',
         lambda s: plant(s, 'label:"Number of guests",', 'label:"Number of guests",hint:"x",'), 'hint'),
        ('a conversion by 61', 'eq_morning_routine',
         lambda s: plant(s, 'convert:[{op:"divide",by:60,label:"Minutes to hours"}],acceptedAnswer:110',
                         'convert:[{op:"divide",by:61,label:"Minutes to hours"}],acceptedAnswer:110'), 'conversion'),
        ('a Given whose number is not in the question', 'eq_bin_lorries',
         lambda s: plant(s, '{label:"People",given:true,unit:"people",reference:85000}', '{label:"People",given:true,unit:"people",reference:95000}')),
        ('a stored figure with no source URL', 'ukPowerPerPerson',
         lambda s: plant(s, 'url:"https://www.gov.uk/government/statistics/energy-consumption-in-the-uk-2025/energy-consumption-in-the-uk-ecuk-2025"}},\npackedLunchShare',
                         'url:""}},\npackedLunchShare')),
    ]
    failed = 0
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t_:
        t_.write(plant(src, "document.getElementById('fuStep1').style.display = 'none';\n  document.getElementById('fuStep2')",
                       "document.getElementById('fuStep2')"))
        tmp = t_.name
    try:
        rep, _ = run(tmp, browser_play=False, fold_limit=3)
    finally:
        os.unlink(tmp)
    hit = any(k == 'chromium fold' for (k, _) in rep)
    print(f'  {"caught" if hit else "MISSED"}: step 1 and step 2 forced onto one view (fold)')
    failed += not hit
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t_:
        t_.write(plant(src, "  document.getElementById('fuExpBtns').innerHTML = h;\n  document.getElementById('fuStep1')",
                       "  document.getElementById('fuExpBtns').innerHTML = h;\n  document.querySelector('#fuExpBtns .fu-btn').classList.add('fu-spare');\n  document.getElementById('fuStep1')"))
        tmp = t_.name
    try:
        rep, _ = run(tmp, browser_play=False, fold_limit=3)
    finally:
        os.unlink(tmp)
    hit = any(k == 'chromium fold' and any('explanations shown' in m for m in v) for (k, _), v in rep.items())
    print(f'  {"caught" if hit else "MISSED"}: an explanation hidden before the tap')
    failed += not hit
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t_:
        t_.write(plant(src, 'style="display:none">Continue \u2192</button>'.replace('\u2192', '\u2192'),
                       'style="display:none">Go ' + '\\' + 'u2192</button>'))
        tmp = t_.name
    try:
        rep, _ = run(tmp, browser_play=False, raw_probe=True)
    finally:
        os.unlink(tmp)
    hit = any(k == 'raw escape' for (k, _) in rep)
    print(f'  {"caught" if hit else "MISSED"}: a raw backslash-u2192 shown on a button')
    failed += not hit
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t_:
        t_.write(plant(src, '    <button class="next-btn" id="nextBtn" onclick="resultsContinue()">Next Question</button>\n    <div class="cascade-container"',
                       '    <div style="height:900px"></div><button class="next-btn" id="nextBtn" onclick="resultsContinue()">Next Question</button>\n    <div class="cascade-container"'))
        tmp = t_.name
    try:
        rep, _ = run(tmp, browser_play=False, fold_limit=3)
    finally:
        os.unlink(tmp)
    hit = any(k == 'chromium results fold' for (k, _) in rep)
    print(f'  {"caught" if hit else "MISSED"}: results Next pushed below the fold')
    failed += not hit
    for label, old, new in (
            ('a second attempt the same day still ranked (first-attempt rule removed)', 'counts: !localStorage.getItem(dailyKey(date))', 'counts: true'),
            ('a board number that ranks a worse estimate higher', 'return DAILY_TOP - (t * 10', 'return DAILY_TOP + (t * 10')):
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t_:
            t_.write(plant(src, old, new))
            tmp = t_.name
        try:
            rep, _ = run(tmp, browser_play=False, fold_limit=3)
        finally:
            os.unlink(tmp)
        hit = any(k == 'chromium daily' for (k, _) in rep)
        print(f'  {"caught" if hit else "MISSED"}: {label}')
        failed += not hit
    for label, where, mutate, *kind in cases:
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='\n') as t:
            t.write(mutate(src))
            tmp = t.name
        try:
            rep, _ = run(tmp, browser_play=False)
        finally:
            os.unlink(tmp)
        hit = any(w == where and (not kind or k == kind[0]) for (k, w) in rep)
        print(f'  {"caught" if hit else "MISSED"}: {label}')
        failed += not hit
    print(f'self-test: {len(cases) + 6 - failed}/{len(cases) + 6} planted faults caught')
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--file', help='check another copy of the page')
    ap.add_argument('--selftest', action='store_true', help='plant faults and require each to be caught')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    return report(*run(a.file or PAGE))


if __name__ == '__main__':
    sys.exit(main())
