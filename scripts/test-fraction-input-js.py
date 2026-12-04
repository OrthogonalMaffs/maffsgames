#!/usr/bin/env python3
# ci-line: Fraction input modes (default unchanged, whole, signed and bottomOptional modes, keyboard/keypad, layout and planted faults) |
# ci-deps: scripts/fixtures/fraction-input.html schools/assets/fraction-input.js schools/assets/keypad.js schools/assets/answer.js
"""FRACTION-WHOLE: exercise the real component, including combinations and sign-dropping plants.
Y-SO-STEEP-BOXES (3 Dec 2026): the sign button always reads "±", a "−" before the fraction shows a negative; bottomOptional
(a whole number typed with the bottom box empty) is read only where it was asked for, never in the default mode.

KEYPAD-BOXES (4 Dec 2026): a decimal point (or comma) is refused whole, in every mode, typed on a real keyboard, pasted
from the clipboard and sent by the keypad: the box keeps the value it had, the sign is left alone, the line shows under
the boxes and is put in the polite live region once. Every box carries maffsFraction; in signed mode its toggleSign does
what the ± button does.
KEYPAD-BOXES-HOLD (4 Dec 2026): the box that refused a point is held. 0 . 5 leaves "0", never "05"; further digits are
refused; the line stays and filled() is false, whatever the other boxes hold, while the sign and the other boxes still
work; deleting the box to empty (Backspace, the keypad's DEL or C, clear(); Backspace alone in a box held while empty)
releases it and clears the line; then 1 over 2 reads 1/2 and is filled.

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
    ('whole omitted', "if (whole) inputs.unshift(whole);", "if (false) inputs.unshift(whole);"),
    ('whole dropped from raw', "var raw = w && f ? w + ' ' + f : w || f;", "var raw = f;"),
    ('sign dropped from raw', "return raw && negative ? '-' + raw : raw;", "return raw;"),
    ('sign typing ignored', "if (sign && el.value.indexOf('-') !== -1) toggleSign();", "if (false) toggleSign();"),
    ('compact whole width broken', "'.mfi-sign{cursor:pointer}',", "'.mfi-sign{cursor:pointer}', '.mfi-parts>.mfi-in{width:12rem}',"),
    ('bottomOptional leaks into the default', "bottomOptional = !!opts.bottomOptional && !opts.whole;", "bottomOptional = !opts.whole;"),
    ('bottomOptional ignored', "bottomOptional = !!opts.bottomOptional && !opts.whole;", "bottomOptional = false;"),
    ('negative shown on the button only', "minus.classList.toggle('off', !negative);", "sign.textContent = negative ? '−' : '±';"),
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
    ("a script's '' not releasing a held box (the keypad's C)", "if (v === '') release(); }", "}"),
    ('the line said twice', "if (msg.textContent !== t) { msg.textContent = t;", "{ live.textContent = ''; msg.textContent = t;"),
    ('the sign hook not matching the button', "toggleSign: opts.signed ? toggleSign : null", "toggleSign: opts.signed ? function () { negative = !negative; } : null"),
    ('a refused point still toggles the sign', "if (POINT.test(el.value)) { put(good);", "if (POINT.test(el.value)) { if (sign && el.value.indexOf('-') !== -1) toggleSign(); put(good);"),
    ("a script's write not remembered (an older value restored)", "if (!POINT.test(v)) good = v;", ""),
    ('a box not marked as a fraction box', "el.maffsFraction = { part:", "el.notMarked = { part:"),
]
LINE = "Decimal points don't go in these boxes: type a fraction, top over bottom."
MODES = [{}, {'whole': True}, {'signed': True}, {'whole': True, 'signed': True}, {'bottomOptional': True},
         {'signed': True, 'bottomOptional': True}]

# What the page reads back after each step: every box's value, the component's own readings, the line as seen and as said.
SNAP = r"""() => { const host=document.getElementById('host'), f=window.__f, m=host.querySelector('.mfi-msg'), l=host.querySelectorAll('[aria-live]');
  const b=host.querySelector('button'), neg=host.querySelector('.mfi-neg'), boxes=f.inputs.map(e=>e.getBoundingClientRect());
  const mr=m?m.getBoundingClientRect():null, shown=!!m && getComputedStyle(m).display!=='none' && mr.height>0;
  return { values:f.inputs.map(e=>e.value), raw:f.raw(), value:f.value(), filled:f.filled(),
    line: shown ? m.textContent : '', live: l.length===1 && l[0].getAttribute('aria-live')==='polite' ? l[0].textContent : null, said: window.__said,
    under: shown ? mr.top >= Math.max(...boxes.map(r=>r.bottom)) - .5 : null, inside: !!m && host.contains(m),
    inWindow: shown ? mr.left >= 0 && mr.right <= innerWidth + .5 : null,
    sign: b ? [b.textContent, b.getAttribute('aria-label'), b.getAttribute('aria-pressed'), getComputedStyle(neg).visibility] : null,
    marks: f.inputs.map(e => e.maffsFraction ? [e.maffsFraction.part, typeof e.maffsFraction.toggleSign] : null),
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
              window.__said=[]; const l=host.querySelector('[aria-live]');
              if(l) new MutationObserver(rs=>{ for(const r of rs) for(const a of r.addedNodes) if(a.textContent) window.__said.push(a.textContent); }).observe(l,{childList:true}); }""", opts)
            snap = lambda: page.evaluate(SNAP)
            n = 3 if opts.get('whole') else 2
            signed, whole = bool(opts.get('signed')), bool(opts.get('whole'))
            top = 1 if whole else 0
            s = snap()
            eq(s['marks'], ([['whole', 'function' if signed else 'object']] if whole else []) +
               [['top', 'function' if signed else 'object'], ['bottom', 'function' if signed else 'object']], tag + ' every box marked')
            eq([s['line'], s['live'], s['inside']], ['', '', True], tag + ' no line to begin with')
            if s['marks'] and not all(s['marks']):
                continue
            # A hardware keyboard, every box: 0 . 5 leaves 0 then 05 (the digits typed), the line shown after the point.
            for i in range(n):
                page.evaluate('i => { __f.clear(); __said.length = 0; __f.inputs[i].focus(); }', i)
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
                    eq([s['sign'][2], s['line'], s['values']], ['true', LINE, want], tag + ' box %d held: the sign still toggles, the line stays' % i)
                    page.keyboard.press('-')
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
                page.keyboard.type('4'); want[i] = '4'
                s = snap()
                eq([s['values'], s['line']], [want, ''], tag + ' box %d: Backspace releases an empty held box, then 4 is taken' % i)
                page.evaluate('__f.clear()')
                s = snap()
                eq([s['values'], s['line'], s['live'], s['raw']], [[''] * n, '', '', ''], tag + ' clear() empties the boxes and the line')
            # 0 . 5 in the top box with the bottom box filled: not filled; released, then 1 over 2 reads 1/2 and is filled.
            page.evaluate('i => { __f.clear(); __f.inputs[i + 1].focus(); }', top)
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
                        eq(s['sign'][2], 'false', tag + ' pasting %r does not toggle the sign' % text)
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
                # The hook is the button: same state, name, aria-pressed and minus slot, each way, whatever the boxes hold.
                page.evaluate('i => { __f.clear(); __f.inputs[i].value = "3"; }', top)
                seen = []
                for how in ('document.querySelector("#host button").click()', '__f.inputs[0].maffsFraction.toggleSign()',
                            '__f.inputs[%d].maffsFraction.toggleSign()' % (n - 1), 'document.querySelector("#host button").click()'):
                    page.evaluate(how)
                    s = snap()
                    seen.append([s['sign'], s['raw'][:1] == '-'])
                neg, pos = [['±', 'Make positive', 'true', 'visible'], True], [['±', 'Make negative', 'false', 'hidden'], False]
                eq(seen, [neg, pos, neg, pos], tag + ' the sign hook and the button do the same')
                # (the keypad mounted above keeps the boxes read-only, so the point is sent as the keypad sends a key)
                page.evaluate('i => { const t = __f.inputs[i]; t.value = t.value + "."; t.dispatchEvent(new Event("input", { bubbles: true })); }', top)
                page.evaluate('__f.inputs[0].maffsFraction.toggleSign()')
                s = snap()
                eq([s['line'], s['sign'][2]], [LINE, 'true'], tag + ' held: the sign hook still works and the line stays')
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
        eq(host.querySelectorAll('button').length,signed?1:0,'button count');
        type(n,'3'); type(d,'4'); if(w) type(w,'2');
        const positive=whole?'2 3/4':'3/4';
        eq(f.raw(),positive,tag+' positive raw'); eq(f.filled(),true,'filled');
        eq(f.value(),whole?{num:3,den:4,whole:2}:{num:3,den:4},'positive value');
        if(signed) {
          const sign=host.querySelector('button');
          eq(sign.getAttribute('aria-label'),'Make negative','positive label');
          eq(sign.getBoundingClientRect().left < f.inputs[0].getBoundingClientRect().left,true,'sign before whole or fraction');
          const neg=host.querySelector('.mfi-neg');
          eq(sign.textContent,'±','positive button'); eq(!!neg && getComputedStyle(neg).visibility,'hidden','no minus shown while positive');
          const before=f.inputs[0].getBoundingClientRect().left;
          sign.click(); eq(sign.textContent,'±','negative button'); eq(sign.getAttribute('aria-label'),'Make positive','negative label');
          eq(!!neg && getComputedStyle(neg).visibility,'visible','minus shown while negative'); eq(!!neg && neg.textContent,'−','minus text');
          if(neg) { const nr2=neg.getBoundingClientRect(); eq(sign.getBoundingClientRect().right<=nr2.left && nr2.right<=f.inputs[0].getBoundingClientRect().left,true,'minus between sign and boxes'); }
          eq(f.inputs[0].getBoundingClientRect().left,before,'nothing moves when the sign changes');
          eq(sign.getAttribute('aria-pressed'),'true','negative pressed');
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
        if(signed) eq(host.querySelector('button').getAttribute('aria-label'),'Make negative','clear sign');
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
        if(signed) { const sr=host.querySelector('button').getBoundingClientRect(); eq(sr.height,nr.height,'sign height'); eq(sr.width,nr.width,'sign width'); }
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
          type(d,''); type(n,'7'); host.querySelector('button').click();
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
        eq(host.querySelector('button').getAttribute('aria-pressed'),'true','keypad sign on target '+i);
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
                errors.extend('%dx%d: %s'%(width,height,e) for e in found)
                print('%dx%d: %s'%(width,height,'PASS' if not found else found))
                context.close()
            context = browser.new_context(viewport={'width':320,'height':568},has_touch=True,is_mobile=True)
            context.grant_permissions(['clipboard-read', 'clipboard-write'])
            page = context.new_page()
            page.goto(base+'/?cb=fraction-plants')
            for name, before, after in PLANTS:
                planted = pc.apply_plant(script,before,after,name=name)
                caught = check(page,planted) or decimal_check(page, planted, sizes=((320, 568),))
                print('PLANT %s: %s'%(name,'CAUGHT (%s)'%str(caught[0])[:110] if caught else 'MISSED'))
                if not caught: errors.append('plant missed: '+name)
            browser.close()
    finally:
        proc.terminate(); proc.wait(timeout=10)
    for error in errors: print('FAIL: '+error)
    print('PASS: default, whole, signed, combined, bottomOptional; five layout sizes; decimal points refused (keyboard, paste, keypad); %d plants caught'%len(PLANTS) if not errors else 'FAILED')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
