#!/usr/bin/env python3
# ci-line: Fraction input modes (default unchanged, whole, signed and bottomOptional modes, keyboard/keypad, layout and planted faults) |
# ci-deps: scripts/fixtures/fraction-input.html schools/assets/fraction-input.js schools/assets/keypad.js schools/assets/answer.js
"""FRACTION-WHOLE: exercise the real component, including combinations and sign-dropping plants.
Y-SO-STEEP-BOXES (3 Dec 2026): the sign button always reads "±", a "−" before the fraction shows a negative; bottomOptional
(a whole number typed with the bottom box empty) is read only where it was asked for, never in the default mode.

FRACTION-SPLIT (5 Dec 2026): no sign button in any mode; "-" typed (a real key), pasted, or the keypad's minus toggles the
sign, the "−" before the boxes shows it, the polite live region says it and the group's name ends ", negative".
bottomOptional starts as one box: "/" typed, pasted or sent by the keypad's "/" key splits it (the digits each side in
their box, focus to the bottom), a second "/" is refused, Backspace or Delete (or the keypad's DEL) in an empty bottom box
joins it back, clear() returns to one box, Enter in the one box submits; the readings are the same in both shapes.

KEYPAD-BOXES (4 Dec 2026): a decimal point (or comma) is refused whole, in every mode, typed on a real keyboard, pasted
from the clipboard and sent by the keypad: the box keeps the value it had, the sign is left alone, the line shows under
the boxes and is put in the polite live region once. Every box carries maffsFraction; in signed mode its toggleSign is
the group's sign, as "-" typed in a box is (the ± button is gone: FRACTION-SPLIT).
KEYPAD-BOXES-HOLD (4 Dec 2026): the box that refused a point is held. 0 . 5 leaves "0", never "05"; further digits are
refused; the line stays and filled() is false, whatever the other boxes hold, while the sign and the other boxes still
work; deleting the box to empty (Backspace, the keypad's DEL or C, clear(); Backspace alone in a box held while empty)
releases it and clears the line; then 1 over 2 reads 1/2 and is filled. (In bottomOptional mode, Backspace alone in an
empty held bottom box also joins the group; the check opens it again.)

The expected raw strings and values below are fixed independently of the component. MaffsAnswer only
checks that its existing parser reads those strings; it does not supply the test's expected values.
"""
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright
import bank_common as bc
import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'schools/assets/fraction-input.js'
FIXTURE = ROOT / 'scripts/fixtures/fraction-input.html'
PLANTS = [
    ('decimal mode off', "if (decimal && el === top && !split && POINT.test(el.value)) {", "if (false && decimal && el === top && !split && POINT.test(el.value)) {"),
    ('whole omitted', "if (whole) inputs.unshift(whole);", "if (false) inputs.unshift(whole);"),
    ('whole dropped from raw', "var raw = w && f ? w + ' ' + f : w || f;", "var raw = f;"),
    ('sign dropped from raw', "return raw && negative ? '-' + raw : raw;", "return raw;"),
    ('sign typing ignored', "if (signed && el.value.indexOf('-') !== -1) toggleSign();", "if (false) toggleSign();"),
    ('compact whole width broken', "'.mfi-neg.off{visibility:hidden}',", "'.mfi-neg.off{visibility:hidden}', '.mfi-parts>.mfi-in{width:12rem}',"),
    ('bottomOptional leaks into the default', "bottomOptional = !!opts.bottomOptional && !opts.whole;", "bottomOptional = !opts.whole;"),
    ('bottomOptional ignored', "bottomOptional = !!opts.bottomOptional && !opts.whole;", "bottomOptional = false;"),
    ('the "−" never shown', "minus.classList.toggle('off', !negative);", ""),
    # KEYPAD-BOXES
    ('the strip restored (0.5 reads 5)', "if (POINT.test(el.value)) { put(good); kept = good; if (!held) { held = true; holds++; } said(DECIMAL_LINE); return; }", ""),
    ('the line missing', "said(DECIMAL_LINE); return;", "return;"),
    ('the line never cleared', "if (!holds) said('');", ""),
    # KEYPAD-BOXES-HOLD
    ('a digit accepted into a held box (0 . 5 reads 05)', "if (held && c !== '' && !cutFrom(c, kept)) c = kept;", ""),
    ('the line cleared while a box is still held', "good = kept = c;", "good = kept = c; if (c !== '') said('');"),
    ('filled() true while a box is held', "return !holds && filled();", "return filled();"),
    ('a held box released without being emptied', "if (typed === '') release();", "release();"),
    ('an empty held box that Backspace cannot release', "(e.key === 'Backspace' || e.key === 'Delete')) release();", "false) release();"),
    ("a script's '' not releasing a held box (the keypad's C)", "if (!POINT.test(v)) good = v; if (v === '') release();", "if (!POINT.test(v)) good = v;"),
    ('the line said twice', "if (msg.textContent !== t) { msg.textContent = t;", "{ live.textContent = ''; msg.textContent = t;"),
    ('the sign hook not the group\'s sign', "toggleSign: signed ? toggleSign : null", "toggleSign: signed ? function () { negative = !negative; } : null"),
    ('a refused point still toggles the sign', "if (POINT.test(el.value)) { put(good);", "if (POINT.test(el.value)) { if (signed && el.value.indexOf('-') !== -1) toggleSign(); put(good);"),
    ("a script's write not remembered (an older value restored)", "if (!POINT.test(v)) good = v;", ""),
    ('a box not marked as a fraction box', "el.maffsFraction = { part:", "el.notMarked = { part:"),
    # FRACTION-SPLIT (5 Dec 2026): the contract's six, then the rest of the step's rules
    ('the sign button drawn', "minus.textContent = '−'; wrap.appendChild(minus);",
     "var sb = document.createElement('button'); sb.type = 'button'; sb.className = 'mfi-in mfi-sign'; sb.textContent = '±'; sb.addEventListener('click', toggleSign); wrap.appendChild(sb); minus.textContent = '−'; wrap.appendChild(minus);"),
    ('"-" not toggling (a real key)', "if (e.key === '-') { e.preventDefault(); toggleSign(); }", "if (e.key === '-') { e.preventDefault(); }"),
    ('"/" not splitting', "if (!bottomOptional || split || heldTop()) return null;", "return null;"),
    ('a second "/" accepted (its digits taken)', "if (bottomOptional && typed.indexOf('/') !== -1) {", "if (bottomOptional && !split && typed.indexOf('/') !== -1) {"),
    ('Backspace in an empty bottom not joining', "{ e.preventDefault(); join(); } });", "{ e.preventDefault(); } });"),
    ('a split leaving digits in the wrong box', "put(digits(halves[0])); kept = good;\n          splitAt(digits(halves[1]));",
     "put(digits(halves[1])); kept = good;\n          splitAt(digits(halves[0]));"),
    ("the keypad's DEL in an empty bottom not joining", "if (el === bot && bottomOptional && typed === '' && was === '') join();", ""),
    ('a DEL that empties the bottom box joining it', "var typed = el.value, was = before;", "var typed = el.value, was = good;"),
    ('clear() leaving two boxes', "api.clear = function () { clear1(); join(); };", "api.clear = function () { clear1(); };"),
    ('starting as two boxes', "if (bottomOptional) shape(false);", ""),
    ('the sign not said', "if (!quiet) live.textContent = negative ? SIGN_LINES.on : SIGN_LINES.off;", ""),
    ("the sign not in the group's name", "wrap.setAttribute('aria-label', label + (negative ? ', negative' : ''));", ""),
    ('the sign said on clear()', "if (negative) setSign(false, true); };", "if (negative) setSign(false); };"),
    ('Enter in the one box going nowhere', "if (!split) bot.dispatchEvent(", "if (false) bot.dispatchEvent("),
    ('a split held top box', "if (!bottomOptional || split || heldTop()) return null;", "if (!bottomOptional || split) return null;"),
]
SIGN_ON, SIGN_OFF = 'Negative.', 'Not negative.'

LINE = "Decimal points don't go in these boxes: type a fraction, top over bottom."
MODES = [{}, {'whole': True}, {'signed': True}, {'whole': True, 'signed': True}, {'bottomOptional': True},
         {'signed': True, 'bottomOptional': True}]

# What the page reads back after each step: every box's value, the component's own readings, the line as seen and as said.
SNAP = r"""() => { const host=document.getElementById('host'), f=window.__f, m=host.querySelector('.mfi-msg'), l=host.querySelectorAll('[aria-live]');
  const g=host.querySelector('[role=group]'), neg=host.querySelector('.mfi-neg'), boxes=f.inputs.map(e=>e.getBoundingClientRect());
  const mr=m?m.getBoundingClientRect():null, shown=!!m && getComputedStyle(m).display!=='none' && mr.height>0;
  return { values:f.inputs.map(e=>e.value), raw:f.raw(), value:f.value(), filled:f.filled(),
    line: shown ? m.textContent : '', live: l.length===1 && l[0].getAttribute('aria-live')==='polite' ? l[0].textContent : null, said: window.__said,
    under: shown ? mr.top >= Math.max(...boxes.map(r=>r.bottom)) - .5 : null, inside: !!m && host.contains(m),
    inWindow: shown ? mr.left >= 0 && mr.right <= innerWidth + .5 : null,
    sign: neg ? [g.getAttribute('aria-label'), getComputedStyle(neg).visibility] : null, buttons: host.querySelectorAll('button').length,
    shown: f.inputs.map(e => e.getClientRects().length > 0), bar: !!host.querySelector('.mfi-bar') && host.querySelector('.mfi-bar').getClientRects().length > 0,
    focus: f.inputs.indexOf(document.activeElement),
    marks: f.inputs.map(e => e.maffsFraction ? [e.maffsFraction.part, typeof e.maffsFraction.toggleSign, typeof e.maffsFraction.split] : null),
    sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }; }"""


def decimal_check(page, script, sizes=((320, 568), (1280, 800))):
    """KEYPAD-BOXES: the refused decimal point, in every mode, from a real keyboard, a real paste and the keypad."""
    errors = []

    def eq(got, want, what):
        if got != want:
            errors.append('%s: %r != %r' % (what, got, want))

    for width, height in sizes:
        page.set_viewport_size({'width': width, 'height': height})
        for opts in MODES:
            tag = 'decimal %dx%d %s' % (width, height, opts or 'default')
            page.set_content(FIXTURE.read_text(encoding='utf-8'))
            page.add_script_tag(content=(ROOT / 'schools/assets/answer.js').read_text(encoding='utf-8'))
            page.add_script_tag(content=(ROOT / 'schools/assets/keypad.js').read_text(encoding='utf-8'))
            page.add_script_tag(content=script)
            page.evaluate("""(opts) => { const host=document.getElementById('host'); window.__f=MaffsFractionInput.mount(host,opts);
              window.__open=i=>{ const s=__f.inputs[0].maffsFraction && __f.inputs[0].maffsFraction.split; if(s && __f.inputs[i].getClientRects().length===0) s(); __f.inputs[i].focus(); };
              window.__said=[]; const l=host.querySelector('[aria-live]');
              if(l) new MutationObserver(rs=>{ for(const r of rs) for(const a of r.addedNodes) if(a.textContent) window.__said.push(a.textContent); }).observe(l,{childList:true}); }""", opts)
            snap = lambda: page.evaluate(SNAP)
            n = 3 if opts.get('whole') else 2
            signed, whole = bool(opts.get('signed')), bool(opts.get('whole'))
            bo = bool(opts.get('bottomOptional')) and not whole
            top = 1 if whole else 0
            s = snap()
            hook = lambda: 'function' if signed else 'object'
            sp = 'function' if bo else 'object'
            eq(s['marks'], ([['whole', hook(), sp]] if whole else []) +
               [['top', hook(), sp], ['bottom', hook(), sp]], tag + ' every box marked')
            eq(s['buttons'], 0, tag + ' no button drawn')
            eq([s['shown'], s['bar']], [[True] * (n - 1) + [not bo], not bo], tag + (' one box to begin with' if bo else ' every box shown'))
            eq([s['line'], s['live'], s['inside']], ['', '', True], tag + ' no line to begin with')
            if s['marks'] and not all(s['marks']):
                continue
            # A hardware keyboard, every box: 0 . 5 leaves 0 then 05 (the digits typed), the line shown after the point.
            for i in range(n):
                page.evaluate('i => { __f.clear(); __said.length = 0; __open(n - 1); __f.inputs[i].focus(); }'.replace('n - 1', str(n - 1)) if bo else
                              'i => { __f.clear(); __said.length = 0; __f.inputs[i].focus(); }', i)
                want = [''] * n
                page.keyboard.type('0'); want[i] = '0'
                eq(snap()['values'], want, tag + ' box %d after 0' % i)
                for key in ('.', ',', '.'):
                    page.keyboard.type(key)
                s = snap()
                eq(s['values'], want, tag + ' box %d keeps its value when a point or comma is typed' % i)
                eq([s['line'], s['live']], [LINE, LINE], tag + ' box %d: the line seen and in the live region' % i)
                eq(s['said'], [LINE], tag + ' box %d: said once for three refusals' % i)
                eq([s['under'], s['inWindow'], s['sw'] <= s['cw']], [True, True, True], tag + ' box %d: the line under the boxes, in the window, no sideways scroll' % i)
                # Held: 5 (and any digit, a letter) is refused, so 0 . 5 is "0", never "05"; nothing is filled.
                for key in ('5', '7', 'x'):
                    page.keyboard.type(key)
                s = snap()
                eq([s['values'], s['line'], s['filled'], s['said']], [want, LINE, False, [LINE]], tag + ' box %d held: 0 . 5 leaves 0, the line, not filled, said once' % i)
                other = (i + 1) % n          # another box of the same component still takes digits; the line stays
                page.evaluate('i => __f.inputs[i].focus()', other)
                page.keyboard.type('x')
                page.keyboard.type('5'); want[other] = '5'
                s = snap()
                eq([s['values'], s['line'], s['live'], s['filled']], [want, LINE, LINE, False], tag + ' box %d held: box %d takes a digit, the line stays, not filled' % (i, other))
                if signed:
                    page.keyboard.press('-')
                    s = snap()
                    eq([s['sign'][1], s['line'], s['values']], ['visible', LINE, want], tag + ' box %d held: the sign still toggles, the line stays' % i)
                    page.keyboard.press('-')
                    page.evaluate('() => { __said.splice(0, __said.length, ...__said.filter(t => t !== "%s" && t !== "%s")); }' % (SIGN_ON, SIGN_OFF))
                page.keyboard.press('Backspace'); want[other] = ''
                page.evaluate('i => __f.inputs[i].focus()', i)
                page.keyboard.press('End')
                page.keyboard.press('Backspace'); want[i] = ''
                s = snap()
                eq([s['values'], s['line'], s['live']], [want, '', ''], tag + ' box %d: deleted to empty, released, the line gone' % i)
                page.keyboard.type('.')       # held while empty: digits refused, Backspace releases
                page.keyboard.type('5')
                s = snap()
                eq([s['values'], s['line'], s['filled']], [want, LINE, False], tag + ' box %d: a point then 5 into an empty box leaves it empty and held' % i)
                eq(s['said'], [LINE, LINE], tag + ' box %d: said again after it was cleared' % i)
                page.keyboard.press('Backspace')
                if bo and i == n - 1:
                    # bottomOptional: Backspace in the empty bottom box (held) releases it and joins the group, focus to the top
                    s = snap()
                    eq([s['shown'], s['bar'], s['focus'], s['line']], [[True, False], False, 0, ''], tag + ' box %d: Backspace in the empty held bottom box joins the group' % i)
                    page.evaluate('i => __open(i)', i)
                page.keyboard.type('4'); want[i] = '4'
                s = snap()
                eq([s['values'], s['line']], [want, ''], tag + ' box %d: Backspace releases an empty held box, then 4 is taken' % i)
                page.evaluate('__f.clear()')
                s = snap()
                eq([s['values'], s['line'], s['live'], s['raw']], [[''] * n, '', '', ''], tag + ' clear() empties the boxes and the line')
            # 0 . 5 in the top box with the bottom box filled: not filled; released, then 1 over 2 reads 1/2 and is filled.
            page.evaluate('i => { __f.clear(); __open(i + 1); }', top)
            page.keyboard.type('2')
            page.evaluate('i => __f.inputs[i].focus()', top)
            for key in ('0', '.', '5'):
                page.keyboard.type(key)
            s = snap()
            eq([s['values'][top:], s['filled'], s['line']], [['0', '2'], False, LINE], tag + ' a held top box over a filled bottom box is not filled')
            page.keyboard.press('Backspace')
            page.keyboard.type('1')
            s = snap()
            eq([s['values'][top:], s['filled'], s['line'], s['raw'], s['value']], [['1', '2'], True, '', '1/2', {'num': 1, 'den': 2, 'whole': 0} if whole else {'num': 1, 'den': 2}],
               tag + ' released, 1 over 2 reads 1/2 and is filled')
            # A real paste: 0.5 over nothing and over a selected 3; the box as it was, so never 05 and never 5.
            for text in ('0.5', '0,5', '-0.5', '1.'):
                for before in ('', '3'):
                    page.evaluate("""async ([i, before, text]) => { __f.clear(); const el=__f.inputs[i]; el.focus();
                      if (before) document.execCommand('insertText', false, before); el.select();
                      await navigator.clipboard.writeText(text); }""", [top, before, text])
                    page.keyboard.press('Control+V')
                    s = snap()
                    want = [''] * n; want[top] = before
                    eq(s['values'], want, tag + ' pasting %r over %r' % (text, before))
                    eq(s['line'], LINE, tag + ' pasting %r over %r shows the line' % (text, before))
                    if signed:
                        eq(s['sign'][1], 'hidden', tag + ' pasting %r does not toggle the sign' % text)
                    if not before:
                        eq([s['value'], s['filled'], s['raw']], [None, False, ''], tag + ' pasting %r reads as nothing' % text)
                    elif opts.get('bottomOptional'):
                        eq([s['value'], s['raw'], s['filled']], [{'num': 3, 'den': 1}, '3', False], tag + ' pasting %r over 3 still reads 3, held, not filled' % text)
            # A paste of digits is taken as ever.
            page.evaluate("async i => { __f.clear(); __f.inputs[i].focus(); await navigator.clipboard.writeText('12'); }", top)
            page.keyboard.press('Control+V')
            eq(snap()['values'][top], '12', tag + ' pasting 12')
            # A value a script wrote with no input event (a page showing an answer), then a point: that value stays.
            page.evaluate('i => { __f.clear(); __f.inputs[i].value = "7"; __f.inputs[i].focus(); }', top)
            page.keyboard.type('.')
            s = snap()
            eq([s['values'][top], s['line']], ['7', LINE], tag + ' a point after a script wrote 7')
            # The keypad sends a point (its handle; the key itself is not drawn over fraction boxes: check-keypad.py).
            got = page.evaluate("""(i) => { __f.clear(); __said.length = 0;
              const kp=MaffsKeypad.mount(document.getElementById('keys'),{targets:__f.inputs,keys:{minus:true},enabled:()=>true});
              kp.select(i); const r=[kp.type('in','0'), kp.type('in','.'), __f.inputs[i].value, document.querySelector('#host .mfi-msg').textContent];
              const line=()=>document.querySelector('#host .mfi-msg').textContent;
              kp.type('in','5'); r.push(__f.inputs[i].value, line(), __f.filled());
              kp.type('del',''); r.push(__f.inputs[i].value, line());                       // DEL to empty releases
              kp.type('in','1'); kp.select(i+1); kp.type('in','2'); r.push(__f.raw().slice(-3), __f.filled());
              kp.select(i); kp.type('in','.'); kp.type('in','5'); r.push(__f.inputs[i].value, line(), __f.filled());
              kp.type('clear',''); r.push(__f.inputs[i].value, line());                     // C releases
              __f.inputs[i].value = '7'; kp.type('in','.'); r.push(__f.inputs[i].value, line());
              return r; }""", top)
            eq(got, [True, True, '0', LINE, '0', LINE, False, '', '', '1/2', True, '1', LINE, False, '', '', '7', LINE],
               tag + ' the keypad: 0 . 5 held, DEL releases, 1 over 2, held again, C releases, a point after a script wrote 7')
            eq(snap()['said'], [LINE, LINE, LINE], tag + ' the keypad: said once each refusal')
            if signed:
                # The hook is the group's sign, as "-" typed in a box is: the same state, "−", name and words, each way.
                page.evaluate('i => { __f.clear(); __f.inputs[i].value = "3"; __said.length = 0; }', top)
                seen = []
                for how in ('__f.inputs[0].maffsFraction.toggleSign()', '__f.inputs[%d].maffsFraction.toggleSign()' % (n - 1),
                            '__f.inputs[0].dispatchEvent(new KeyboardEvent("keydown", {key: "-", bubbles: true, cancelable: true}))',
                            '__f.inputs[%d].dispatchEvent(new KeyboardEvent("keydown", {key: "-", bubbles: true, cancelable: true}))' % top):
                    page.evaluate(how)
                    s = snap()
                    seen.append([s['sign'], s['raw'][:1] == '-', s['live']])
                label = 'Your answer as a fraction'
                neg, pos = [[label + ', negative', 'visible'], True, SIGN_ON], [[label, 'hidden'], False, SIGN_OFF]
                eq(seen, [neg, pos, neg, pos], tag + ' the sign hook and "-" do the same: the "−", the name, the words')
                eq(snap()['said'], [SIGN_ON, SIGN_OFF, SIGN_ON, SIGN_OFF], tag + ' each change of sign said once')
                # (the keypad mounted above keeps the boxes read-only, so the point is sent as the keypad sends a key)
                page.evaluate('i => { const t = __f.inputs[i]; t.value = t.value + "."; t.dispatchEvent(new Event("input", { bubbles: true })); }', top)
                page.evaluate('__f.inputs[0].maffsFraction.toggleSign()')
                s = snap()
                eq([s['line'], s['sign'][1]], [LINE, 'visible'], tag + ' held: the sign hook still works and the line stays')
    return errors


SPLIT_SNAP = r"""() => { const host=document.getElementById('host'), f=window.__f, g=host.querySelector('[role=group]'), neg=host.querySelector('.mfi-neg');
  const vis=e=>e.getClientRects().length>0, bar=host.querySelector('.mfi-bar');
  return { values:f.inputs.map(e=>e.value), shown:f.inputs.map(vis), bar:vis(bar), raw:f.raw(), value:f.value(), filled:f.filled(),
    focus:f.inputs.indexOf(document.activeElement), buttons:host.querySelectorAll('button').length,
    sign: neg ? [g.getAttribute('aria-label'), getComputedStyle(neg).visibility] : null,
    live:(host.querySelector('[aria-live=polite]')||{}).textContent, msg:(host.querySelector('.mfi-msg')||{}).textContent,
    minusBefore: neg ? neg.getBoundingClientRect().right <= f.inputs[0].getBoundingClientRect().left + .5 : null,
    topLeft: f.inputs[0].getBoundingClientRect().left,
    stack: vis(f.inputs[1]) ? f.inputs[0].getBoundingClientRect().bottom <= bar.getBoundingClientRect().top + .5 && bar.getBoundingClientRect().bottom <= f.inputs[1].getBoundingClientRect().top + .5 : null,
    h: Math.round(host.querySelector('.mfi').getBoundingClientRect().height) }; }"""


def decimal_mode_check(page, script):
    """BIGGER-BIT-FIXES: decimal: true (with bottomOptional) lets the one box take 1.5 and -1.5; a comma is a point; a second point
    and a fourth decimal place are refused; a "/" still splits and the boxes are digits only after it. Without the option a point
    is refused as ever (decimal_check)."""
    errors = []

    def eq(got, want, what):
        if got != want:
            errors.append('decimal mode: %s: %r != %r' % (what, got, want))
    page.set_content(FIXTURE.read_text(encoding='utf-8'))
    page.add_script_tag(content=(ROOT / 'schools/assets/answer.js').read_text(encoding='utf-8'))
    page.add_script_tag(content=(ROOT / 'schools/assets/keypad.js').read_text(encoding='utf-8'))
    page.add_script_tag(content=script)
    got = page.evaluate("""() => {
      const out = {}, host = document.getElementById('host');
      const type = (el, v) => { el.value = v; el.dispatchEvent(new Event('input', {bubbles: true})); };
      const f = MaffsFractionInput.mount(host, {bottomOptional: true, signed: true, decimal: true});
      const t = f.inputs[0];
      type(t, '1.5'); out.a = [f.raw(), f.filled(), t.value, host.querySelector('.mfi-msg').hidden];
      type(t, '1.5.2'); out.b = [t.value, f.raw()];
      type(t, '2,25'); out.c = [t.value, f.raw()];
      type(t, '1.2345'); out.d = t.value;
      type(t, '-1.5'); out.e = [f.raw(), t.value];
      f.clear(); type(t, '3/'); out.f = [f.raw(), f.inputs[1].hidden === false];
      type(f.inputs[1], '2'); out.g = [f.raw(), JSON.stringify(f.value())];
      f.clear(); type(t, '3'); out.h = [f.raw(), f.filled()];
      return out;
    }""")
    eq(got['a'], ['1.5', True, '1.5', True], 'typing 1.5 (no refusal line)')
    eq(got['b'], ['1.52', '1.52'], 'a second point is refused (the digits join the first)')
    eq(got['c'], ['2.25', '2.25'], 'a comma is a point')
    eq(got['d'], '1.234', 'at most three digits after the point')
    eq(got['e'], ['-1.5', '1.5'], 'a signed decimal')
    eq(got['f'], ['3', True], '/ still splits')
    eq(got['g'], ['3/2', '{"num":3,"den":2}'], 'the split boxes read as a fraction')
    eq(got['h'], ['3', True], 'a whole number')
    return errors


def split_check(page, script):
    try:
        return _split_check(page, script)
    except Exception as exc:              # a step that cannot happen (no split action, a box never shown) is a failure too
        return ['split: broke: %s' % str(exc).splitlines()[0]]


def _split_check(page, script):
    """FRACTION-SPLIT step 2: bottomOptional starts as one box; "/" typed, pasted and from the keypad splits it, a second "/"
    is refused, Backspace or Delete (and the keypad's DEL) in an empty bottom box joins it, clear() returns to one box, the
    readings are the same in both shapes, Enter in the one box submits; signed, "-" shows the "−" before the one box."""
    errors = []

    def eq(got, want, what):
        if got != want:
            errors.append('split: %s: %r != %r' % (what, got, want))

    def fresh(opts):
        page.set_content(FIXTURE.read_text(encoding='utf-8'))
        page.add_script_tag(content=(ROOT / 'schools/assets/answer.js').read_text(encoding='utf-8'))
        page.add_script_tag(content=(ROOT / 'schools/assets/keypad.js').read_text(encoding='utf-8'))
        page.add_script_tag(content=script)
        page.evaluate("""(opts) => { window.__f = MaffsFractionInput.mount(document.getElementById('host'), opts); window.__sub = 0;
          document.getElementById('host').addEventListener('fraction-submit', () => window.__sub++); }""", opts)

    snap = lambda: page.evaluate(SPLIT_SNAP)
    for signed in (False, True):
        tag = 'signed' if signed else 'unsigned'
        fresh({'bottomOptional': True, 'signed': signed, 'label': 'm'})
        s = snap()
        eq([s['shown'], s['bar'], s['buttons'], s['raw'], s['filled']], [[True, False], False, 0, '', False], tag + ' one box, no bar, no button, to begin with')
        one_h = s['h']
        # A hardware keyboard: 3, Enter in the one box submits; then "/" splits, focus to the bottom; 4; a second "/" refused.
        page.evaluate('__f.inputs[0].focus()')
        page.keyboard.type('3')
        s = snap()
        eq([s['raw'], s['value'], s['filled']], ['3', {'num': 3, 'den': 1}, True], tag + ' a whole number in the one box')
        page.keyboard.press('Enter')
        eq(page.evaluate('__sub'), 1, tag + ' Enter in the one box submits')
        page.keyboard.type('/')
        s = snap()
        eq([s['values'], s['shown'], s['bar'], s['focus'], s['stack']], [['3', ''], [True, True], True, 1, True], tag + ' "/" splits: 3 over an empty bottom, focus to it')
        eq([s['raw'], s['value'], s['filled']], ['3', {'num': 3, 'den': 1}, True], tag + ' split with the bottom empty reads as the one box did')
        eq(s['h'] > one_h, True, tag + ' the stack is taller than the one box')
        page.keyboard.type('4')
        eq(snap()['raw'], '3/4', tag + ' 3 over 4')
        for box in (1, 0):
            page.evaluate('i => __f.inputs[i].focus()', box)
            page.keyboard.press('End')
            page.keyboard.type('/')
            eq(snap()['values'], ['3', '4'], tag + ' a second "/" in box %d refused' % box)
        # A paste with a "/" into a split group: refused, its digits not taken.
        page.evaluate("async () => { __f.inputs[1].focus(); __f.inputs[1].select(); await navigator.clipboard.writeText('5/6'); }")
        page.keyboard.press('Control+V')
        eq(snap()['values'], ['3', '4'], tag + ' "5/6" pasted into a split group refused')
        # Backspace in the bottom: 4 deleted (still split), then Backspace in the empty bottom joins, focus to the top's end.
        page.evaluate('__f.inputs[1].focus()')
        page.keyboard.press('End')
        page.keyboard.press('Backspace')
        s = snap()
        eq([s['values'], s['shown'], s['raw']], [['3', ''], [True, True], '3'], tag + ' Backspace deletes the 4, the group stays split')
        page.keyboard.press('Backspace')
        s = snap()
        eq([s['values'], s['shown'], s['bar'], s['focus'], s['raw']], [['3', ''], [True, False], False, 0, '3'], tag + ' Backspace in the empty bottom box joins it')
        caret = page.evaluate('[__f.inputs[0].selectionStart, __f.inputs[0].value.length]')
        eq(caret[0], caret[1], tag + ' joined: the caret at the end of the top box')
        page.keyboard.type('2')
        eq(snap()['values'], ['32', ''], tag + ' typing goes on in the top box')
        # Delete joins too.
        page.keyboard.type('/')
        page.keyboard.press('Delete')
        eq([snap()['shown'], snap()['focus']], [[True, False], 0], tag + ' Delete in the empty bottom box joins it')
        # "/" in the middle: the digits each side.
        page.evaluate('() => { __f.clear(); __f.inputs[0].focus(); }')
        page.keyboard.type('12')
        page.keyboard.press('ArrowLeft')
        page.keyboard.type('/')
        s = snap()
        eq([s['values'], s['focus'], s['raw']], [['1', '2'], 1, '1/2'], tag + ' "/" between 1 and 2 splits 1 over 2')
        # clear() returns to one box.
        page.evaluate('__f.clear()')
        s = snap()
        eq([s['values'], s['shown'], s['bar'], s['raw']], [['', ''], [True, False], False, ''], tag + ' clear() returns to one box')
        # Pastes into the one box: "3/4", "12/345", "/7", "1/2/3" (refused), "-5/6" signed.
        for text, want, vals in (('3/4', '3/4', ['3', '4']), ('12/345', '12/345', ['12', '345']), ('/7', '/7', ['', '7']),
                                 ('1/2/3', '', ['', '']), ('9/', '9', ['9', ''])):
            page.evaluate("async t => { __f.clear(); __f.inputs[0].focus(); await navigator.clipboard.writeText(t); }", text)
            page.keyboard.press('Control+V')
            s = snap()
            eq([s['values'], s['raw'], s['shown'][1]], [vals, want, text != '1/2/3'], tag + ' %r pasted into the one box' % text)
            if text in ('3/4', '12/345'):
                eq(s['focus'], 1, tag + ' %r pasted: focus to the bottom box' % text)
            if text == '/7':
                eq([s['filled'], s['value']], [False, None], tag + ' "/7": a bottom box under an empty top is not filled')
        if signed:
            page.evaluate("async () => { __f.clear(); __f.inputs[0].focus(); await navigator.clipboard.writeText('-5/6'); }")
            page.keyboard.press('Control+V')
            s = snap()
            eq([s['values'], s['raw'], s['sign']], [['5', '6'], '-5/6', ['m, negative', 'visible']], tag + ' "-5/6" pasted: negative, 5 over 6')
            # "-" in the one box: the "−" before the one box, named, said; the box does not move.
            page.evaluate('() => { __f.clear(); __f.inputs[0].focus(); }')
            left = snap()['topLeft']
            page.keyboard.type('7')
            page.keyboard.press('-')
            s = snap()
            eq([s['values'], s['raw'], s['sign'], s['minusBefore'], s['live'], s['topLeft']], [['7', ''], '-7', ['m, negative', 'visible'], True, 'Negative.', left],
               tag + ' "-" in the one box: −7, the minus before it, named and said, nothing moves')
            eq(page.evaluate('MaffsAnswer.fraction(__f.raw())'), {'num': -7, 'den': 1}, tag + ' −7 read by MaffsAnswer')
            page.keyboard.type('/')
            page.keyboard.press('-')
            page.keyboard.type('2')
            s = snap()
            eq([s['raw'], s['sign'][1]], ['7/2', 'hidden'], tag + ' "-" in the bottom box toggles the sign back')
        # The decimal refusal and HOLD in the one box: 0 . 5 leaves 0, held; "/" refused while held; deleted, released.
        page.evaluate('() => { __f.clear(); __f.inputs[0].focus(); }')
        for k in ('0', '.', '5', '/'):
            page.keyboard.type(k)
        s = snap()
        eq([s['values'], s['shown'][1], s['filled'], s['msg']], [['0', ''], False, False, LINE], tag + ' one box: 0 . 5 / leaves 0, held, not split')
        eq(page.evaluate('__f.inputs[0].maffsFraction.split()'), None, tag + ' split() refused while the top box is held')
        page.keyboard.press('Backspace')
        page.keyboard.type('1/2')
        s = snap()
        eq([s['values'], s['raw'], s['filled'], s['msg']], [['1', '2'], '1/2', True, ''], tag + ' released, then 1/2')
        # The keypad: "/" splits through split() and the keys move to the bottom box; DEL in an empty bottom joins and moves back.
        got = page.evaluate("""() => { __f.clear();
          const kp = MaffsKeypad.mount(document.getElementById('keys'), { targets: __f.inputs, keys: { minus: true, fraction: true }, enabled: () => true });
          const r = []; const st = () => [__f.inputs.map(e => e.value).join('|'), __f.inputs[1].getClientRects().length > 0, kp.active()];
          kp.select(0); kp.press('3'); r.push(st());
          r.push(kp.press('/')); r.push(st());
          r.push(kp.press('/')); r.push(st());                   // a second "/" refused
          kp.press('4'); r.push(__f.raw());
          kp.press('DEL'); r.push(st());                         // 4 deleted, still split
          kp.press('DEL'); r.push(st());                         // empty: joined, the keys back on the top box
          kp.press('5'); r.push(st());
          kp.press('/'); kp.press('C'); r.push(st());            // C in the empty bottom box joins too
          kp.select(0); kp.press('C'); kp.press('/'); r.push(st()); // "/" into an empty box: 0 over nothing is still a split
          kp.press('7'); r.push(__f.raw(), __f.filled(), JSON.stringify(__f.value()));
          r.push(document.querySelectorAll('#keys [data-act="frac"]').length);
          return r; }""")
        eq(got, [['3|', False, 0], True, ['3|', True, 1], False, ['3|', True, 1], '3/4', ['3|', True, 1], ['3|', False, 0], ['35|', False, 0],
                 ['35|', False, 0], ['|', True, 1], '/7', False, 'null', 1],
           tag + ' the keypad: "/" splits and moves the keys, DEL and C in an empty bottom join and move them back')
    # Not bottomOptional: no split, "/" stripped as ever; whole with bottomOptional: ignored.
    for opts in ({}, {'signed': True}, {'whole': True, 'bottomOptional': True}):
        fresh(opts)
        s = snap()
        eq([all(s['shown']), s['bar']], [True, True], '%s: every box shown' % opts)
        eq(page.evaluate('__f.inputs.map(e => e.maffsFraction.split)'), [None] * (3 if opts.get('whole') else 2), '%s: split is null' % opts)
        page.evaluate('__f.inputs[%d].focus()' % (1 if opts.get('whole') else 0))
        page.keyboard.type('3/4')
        eq(snap()['values'][-2:], ['34', ''], '%s: "/" typed is stripped as ever' % opts)
    return errors


def check(page, script):
    page.set_content(FIXTURE.read_text(encoding='utf-8'))
    page.add_script_tag(content=(ROOT / 'schools/assets/answer.js').read_text(encoding='utf-8'))
    page.add_script_tag(content=(ROOT / 'schools/assets/keypad.js').read_text(encoding='utf-8'))
    page.add_script_tag(content=script)
    return page.evaluate(r"""() => {
      const errors = [], host = document.getElementById('host');
      const eq = (a,b,what) => { if (JSON.stringify(a)!==JSON.stringify(b)) errors.push(what+': '+JSON.stringify(a)+' != '+JSON.stringify(b)); };
      const type = (el, v) => { el.value=v; el.dispatchEvent(new Event('input', {bubbles:true})); };
      for (const whole of [false,true]) for (const signed of [false,true]) {
        const f=MaffsFractionInput.mount(host,{whole,signed}), tag=JSON.stringify({whole,signed});
        const n=f.inputs[whole?1:0], d=f.inputs[whole?2:1], w=whole?f.inputs[0]:null;
        eq(f.inputs.length,whole?3:2,tag+' input count');
        if(f.inputs.length!==(whole?3:2)) continue;
        eq(f.raw(),'','empty'); eq(f.value(),null,'empty value'); eq(f.filled(),false,'empty filled');
        eq(host.querySelectorAll('button').length,0,tag+' no button');
        type(n,'3'); type(d,'4'); if(w) type(w,'2');
        const positive=whole?'2 3/4':'3/4';
        eq(f.raw(),positive,tag+' positive raw'); eq(f.filled(),true,'filled');
        eq(f.value(),whole?{num:3,den:4,whole:2}:{num:3,den:4},'positive value');
        if(signed) {
          const grp=host.querySelector('[role=group]'), live=host.querySelector('[aria-live=polite]'), label='Your answer as a fraction';
          eq(grp.getAttribute('aria-label'),label,tag+' positive name');
          const neg=host.querySelector('.mfi-neg');
          eq(!!neg && getComputedStyle(neg).visibility,'hidden','no minus shown while positive');
          const before=f.inputs.map(e=>e.getBoundingClientRect().left);
          n.dispatchEvent(new KeyboardEvent('keydown',{key:'-',bubbles:true,cancelable:true}));
          eq(!!neg && getComputedStyle(neg).visibility,'visible','minus shown while negative'); eq(!!neg && neg.textContent,'−','minus text');
          if(neg) { const nr2=neg.getBoundingClientRect(); eq(nr2.width>0 && nr2.right<=f.inputs[0].getBoundingClientRect().left,true,'minus before the boxes'); }
          eq(f.inputs.map(e=>e.getBoundingClientRect().left),before,'nothing moves when the sign changes');
          eq([grp.getAttribute('aria-label'),live.textContent],[label+', negative','Negative.'],tag+' negative: named and said');
          eq(f.raw(),'-'+positive,tag+' negative raw');
          eq(f.value(),whole?{num:3,den:4,whole:-2}:{num:-3,den:4},'negative value');
          eq(MaffsAnswer.fractionForm(f.raw(),whole?{whole:-2,num:3,den:4}:{num:-3,den:4},{form:whole?'mixed':'simplest'}),'correct','existing parser');
          for(const el of f.inputs) {
            el.dispatchEvent(new KeyboardEvent('keydown',{key:'-',bubbles:true,cancelable:true}));
            eq(f.raw(),positive,'physical minus toggles positive');
            el.dispatchEvent(new KeyboardEvent('keydown',{key:'-',bubbles:true,cancelable:true}));
            eq(f.raw(),'-'+positive,'physical minus toggles negative');
          }
          // MaffsKeypad dispatches input, without a physical keydown.
          type(n,'-3'); eq(f.raw(),positive,'input minus toggles');
          eq([grp.getAttribute('aria-label'),live.textContent,getComputedStyle(neg).visibility],[label,'Not negative.','hidden'],tag+' positive again: named and said');
          type(n,'-3'); eq(f.raw(),'-'+positive,'input minus toggles back');
          if(whole) { type(w,'0'); eq(f.raw(),'-0 3/4','negative zero whole'); eq(f.value(),{num:-3,den:4,whole:0},'negative zero value'); }
        } else {
          type(n,'-3'); eq(n.value,'3','unsigned input still strips minus');
        }
        type(d,'0'); eq(f.value(),null,'zero denominator rejected');
        type(d,'x12345'); eq(d.value,'123','three digits only');
        f.mark('wrong'); eq(host.querySelector('.mfi.wrong')!==null,true,'mark wrong');
        f.mark('right'); eq(host.querySelector('.mfi.right')!==null,true,'mark right');
        f.mark(''); eq(host.querySelector('.mfi.right,.mfi.wrong'),null,'mark clear');
        f.clear(); eq(f.raw(),'','clear raw'); eq(f.value(),null,'clear value'); eq(f.inputs.map(e=>e.value),whole?['','','']:['',''],'clear boxes');
        if(signed) { eq([host.querySelector('[role=group]').getAttribute('aria-label'),getComputedStyle(host.querySelector('.mfi-neg')).visibility],['Your answer as a fraction','hidden'],'clear sign');
          eq(host.querySelector('[aria-live=polite]').textContent,'Negative.','clear() does not say the sign'); }
        if(whole) {
          type(w,'2'); eq(f.raw(),'2','whole only'); eq(f.value(),{num:0,den:1,whole:2},'whole only value');
          eq(f.filled(),true,'whole only filled'); f.clear();
        }
        type(n,'3'); eq(f.raw(),'3/','partial fraction'); eq(f.value(),null,'partial invalid');
        if(w) { w.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',cancelable:true})); eq(document.activeElement===n,true,'whole Enter focuses numerator'); }
        n.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',cancelable:true})); eq(document.activeElement===d,true,'numerator Enter focuses denominator');
        let submitted=0; host.addEventListener('fraction-submit',()=>submitted++,{once:true});
        d.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',cancelable:true})); eq(submitted,1,'denominator Enter submits');
        const nr=n.getBoundingClientRect(), dr=d.getBoundingClientRect(), bar=host.querySelector('.mfi-bar').getBoundingClientRect();
        eq(nr.bottom<=bar.top && bar.bottom<=dr.top,true,'stack order');
        if(w) { const wr=w.getBoundingClientRect(); eq(wr.width,nr.width,'whole width'); eq(wr.height,nr.height,'whole height'); eq(wr.right<=nr.left,true,'whole to left'); }
        if(signed) { const mr=host.querySelector('.mfi-neg').getBoundingClientRect(); eq(mr.right<=(w||n).getBoundingClientRect().left && mr.top>=nr.top-30,true,'the minus place before the boxes'); }
        eq(nr.height,innerHeight<=700?40:44,'compact height');
        eq(document.documentElement.scrollWidth<=innerWidth,true,'no horizontal scroll');
      }
      // bottomOptional: a whole number with the bottom box empty, only where it was asked for.
      for (const signed of [false,true]) {
        const tag='bottomOptional '+JSON.stringify({signed});
        const f=MaffsFractionInput.mount(host,{signed,bottomOptional:true}), n=f.inputs[0], d=f.inputs[1];
        eq(f.filled(),false,tag+' empty not filled'); eq(f.raw(),'',tag+' empty raw');
        type(n,'3'); eq(f.filled(),true,tag+' top only filled'); eq(f.raw(),'3',tag+' top only raw'); eq(f.value(),{num:3,den:1},tag+' top only value');
        eq(MaffsAnswer.fraction(f.raw()),{num:3,den:1},tag+' top only read');
        type(d,'1'); eq(f.raw(),'3/1',tag+' over 1 raw'); eq(f.value(),{num:3,den:1},tag+' over 1 value');
        eq(MaffsAnswer.fraction(f.raw()),{num:3,den:1},tag+' over 1 read as the same');
        type(d,'4'); eq(f.raw(),'3/4',tag+' fraction raw'); eq(f.value(),{num:3,den:4},tag+' fraction value');
        type(d,'0'); eq(f.value(),null,tag+' zero denominator still rejected');
        type(n,''); type(d,'5'); eq(f.filled(),false,tag+' bottom only not filled'); eq(f.value(),null,tag+' bottom only value'); eq(MaffsAnswer.fraction(f.raw()),null,tag+' bottom only unreadable');
        if(signed) {
          type(d,''); type(n,'7'); n.dispatchEvent(new KeyboardEvent('keydown',{key:'-',bubbles:true,cancelable:true}));
          eq(f.raw(),'-7',tag+' negative whole raw'); eq(f.value(),{num:-7,den:1},tag+' negative whole value'); eq(MaffsAnswer.fraction(f.raw()),{num:-7,den:1},tag+' negative whole read');
        }
      }
      for (const opts of [{},{signed:true},{whole:true,bottomOptional:true}]) {
        const f=MaffsFractionInput.mount(host,opts), n=f.inputs[opts.whole?1:0], tag='default '+JSON.stringify(opts);
        type(n,'3'); eq(f.filled(),false,tag+' top only not filled'); eq(f.value(),null,tag+' top only no value'); eq(f.raw(),'3/',tag+' top only raw unchanged');
      }
      // Actual touch keypad minus -> state, then digits -> raw, on every target.
      const f=MaffsFractionInput.mount(host,{whole:true,signed:true});
      if(f.inputs.length!==3) { errors.push('keypad requires three mixed-number targets'); return errors; }
      const kp=MaffsKeypad.mount(document.getElementById('keys'),{targets:f.inputs,keys:{minus:true}});
      for(let i=0;i<3;i++) {
        f.clear(); kp.select(i);
        document.querySelector('#keys [data-act="minus"]').click();
        eq(getComputedStyle(host.querySelector('.mfi-neg')).visibility,'visible','keypad sign on target '+i);
        document.querySelector('#keys [data-act="in"][data-val="2"]').click();
        eq(f.inputs[i].value,'2','keypad digit on target '+i);
      }
      return errors;
    }""")


def main():
    script = SOURCE.read_text(encoding='utf-8')
    errors = []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            for width, height in [(320,568),(360,640),(375,667),(1280,700),(1280,701)]:
                context = browser.new_context(viewport={'width':width,'height':height}, has_touch=True, is_mobile=True)
                page = context.new_page()
                page.goto(base+'/?cb=fraction-modes')
                found = check(page,script)
                if (width, height) == (320, 568):
                    context.grant_permissions(['clipboard-read', 'clipboard-write'])
                    dec = decimal_check(page, script)
                    print('decimal points (keyboard, paste, keypad; %d modes; 320x568 and 1280x800): %s' % (len(MODES), 'PASS' if not dec else dec))
                    errors.extend(dec)
                    dm = decimal_mode_check(page, script)
                    print('decimal mode (opt-in): %s' % ('PASS' if not dm else dm))
                    errors.extend(dm)
                if (width, height) in ((320, 568), (1280, 700)):
                    context.grant_permissions(['clipboard-read', 'clipboard-write'])
                    sp = split_check(page, script)
                    print('%dx%d split and join (keyboard, paste, keypad; bottomOptional, signed and not): %s' % (width, height, 'PASS' if not sp else sp))
                    errors.extend('%dx%d: %s' % (width, height, e) for e in sp)
                errors.extend('%dx%d: %s'%(width,height,e) for e in found)
                print('%dx%d: %s'%(width,height,'PASS' if not found else found))
                context.close()
            context = browser.new_context(viewport={'width':320,'height':568},has_touch=True,is_mobile=True)
            context.grant_permissions(['clipboard-read', 'clipboard-write'])
            page = context.new_page()
            page.goto(base+'/?cb=fraction-plants')
            for name, before, after in PLANTS:
                planted = pc.apply_plant(script,before,after,name=name)
                caught = check(page,planted) or split_check(page, planted) or decimal_check(page, planted, sizes=((320, 568),)) or decimal_mode_check(page, planted)
                print('PLANT %s: %s'%(name,'CAUGHT (%s)'%str(caught[0])[:110] if caught else 'MISSED'))
                if not caught: errors.append('plant missed: '+name)
            browser.close()
    finally:
        proc.terminate(); proc.wait(timeout=10)
    for error in errors: print('FAIL: '+error)
    print('PASS: default, whole, signed (no button), combined, bottomOptional (one box, split, join); five layout sizes; decimal points refused (keyboard, paste, keypad); %d plants caught'%len(PLANTS) if not errors else 'FAILED')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
