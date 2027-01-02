#!/usr/bin/env python3
# ci-line: Log Laws Solve (layers C + D, SymPy) and the Laws bank's keys and options (two faults planted) | --require-katex
"""Layers C + D verification for log-laws Solve mode
(docs/next-contract-log-laws-solve.md, step 6; design in docs/log-laws-solve-build-notes.md).

WHY THIS READS THE LIVE PAGE, NOT A HAND-COPY OF THE POOLS
----------------------------------------------------------
A Python re-implementation of the six families could drift from the game and would
then be verifying itself. The game builds every line of working once, as an
expression tree, and exports the result on window.LL_SOLVE: for each line the TeX the
student sees and the SymPy text of the same tree. This script launches the stub
server (CLAUDE.md: "ALWAYS use the stub server"), reads window.LL_SOLVE back from
the loaded page, and checks THAT data with SymPy.

WHAT IT ASSERTS
---------------
For every item in every family:
  - every non-final state names all nine moves, each exactly once: a move is either
    an edge (`go`) or a named reason (`why`), and every reason exists;
  - every line has the same solution set as the first line, on the item's domain
    (every log argument of the first line positive);
  - every edge obeys the law it is named after: take logs, power, product,
    quotient, log 10 = 1 / ln e = 1, undo the log, or rearrange (which may not
    change the set of logs present);
  - every final line is `x = <no x>`, and its value matches SymPy's own solution
    of the first line, and the game's answer key, to 1e-9;
  - no answer lies within 1e-6 of a 3 s.f. rounding boundary;
  - every misconception value differs from the answer at 3 s.f.;
  - F5: the rejected root really makes a log argument <= 0 and the kept one does
    not, and the offered roots are exactly the roots of the quadratic;
  - every family pool has >= 40 items and no repeated question;
  - no `\\log_` other than `\\log_{10}` appears in any Solve string;
  - every TeX string and every \\( \\) segment parses in KaTeX (when KaTeX loads:
    always in CI, where --require-katex makes a missing KaTeX a failure).

And for the Laws bank (QUESTIONS, read from the same page; contract LOG-NOTATION, 10 Oct 2026):
  - every key equals its question's value (\\log base 10, \\ln base e, a symbol inside a log
    positive), read by bank_common.parse_value / equal, B11's own parser;
  - no option equals another: no wrong option equals the key, and no two wrong options are equal.
  Two faults are planted on every run and must each be caught: QUESTIONS[22] as it was before
  10 Oct (1/3 log 27 keyed 1, with log 3 offered as wrong) and QUESTIONS[24]'s old 2 log x.
  - the Laws view states the base (SR-17; SWEEP-1, log-laws-s1-001): when any Laws question, option
    or explanation uses a bare \\log (four keys rely on base 10), both the Laws start screen
    (#lawsOpts) and the Laws Quick Reference title (#mainGame .maffs-ref-phone .maffs-ref-show, the collapsed card's label while asking) say "log means log" with the subscript 10,
    read from the rendered page. The old markup of each, which did not, is planted and must be caught.

And for the Solve REASONS texts (SWEEP-1, log-laws-s1-003):
  - a reason that says a move takes you back to "the equation you started from" is shown only where
    that is true: at every state where it is used and which was reached by taking logs (so undoing the
    log returns to the line before), that line must be the first line. The old U_back text, which the
    capacitor items (F3-rc, line 3 -> line 2) contradicted, is planted and must be caught.

USAGE
-----
    python scripts/verify-log-laws.py                  # CI runs --require-katex
    python scripts/verify-log-laws.py --katex-dir DIR  # serve KaTeX from a local
                                                       # copy of its dist/ folder
                                                       # (sandboxes without the CDN)
"""
import argparse
import asyncio
import math
import os
import re
import sys
import time

import mpmath
import sympy as sp
from urllib.parse import urlsplit
from sympy import S

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import bank_common as bc  # noqa: E402  (start_stub_server: checked start, free port)
SLUG = "log-laws"
PORT = None  # set by main() to the free port the stub server got
KATEX_PREFIX = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
PINNED_KATEX = os.path.join(ROOT, "scripts", "fonts", "katex", "dist")   # the default KaTeX: no network
MIN_POOL = 40
TOL = 1e-9

lg = sp.Function("lg")
ln = sp.Function("ln")
X, T = sp.symbols("x t")
NS = {"x": X, "t": T, "lg": lg, "ln": ln, "E": sp.E}

_FAILURES = []
_MAX_PRINT = [60]


def fail(msg):
    _FAILURES.append(msg)
    if len(_FAILURES) <= _MAX_PRINT[0]:
        print("FAIL: " + msg)


# Every TeX string in the export, and every \( \) segment of every mixed string,
# rendered with throwOnError so a parse error is reported rather than drawn red.
KATEX_JS = r"""
() => {
  if (typeof katex === 'undefined') return null;
  const D = window.LL_SOLVE, bad = [];
  const segs = s => { const out = []; const re = /\\\(([\s\S]*?)\\\)/g; let m; while ((m = re.exec(s))) out.push(m[1]); return out; };
  const tryTex = (where, tx) => { try { katex.renderToString(tx, { throwOnError: true }); } catch (e) { bad.push(where + ': ' + String(e.message || e).slice(0, 160)); } };
  const tryMixed = (where, s) => segs(s).forEach(tx => tryTex(where, tx));
  D.moves.forEach(m => tryMixed('move ' + m.id, m.label));
  Object.keys(D.reasons).forEach(k => tryMixed('reason ' + k, D.reasons[k].t.replace(/\{v\}/g, 'x')));
  D.laws.forEach((l, i) => tryTex('law ' + i, l));
  D.families.forEach(f => {
    tryTex(f.id + ' eg', f.eg);
    f.items.forEach(it => {
      tryMixed(it.id + ' prompt', it.prompt);
      it.states.forEach((s, i) => {
        tryTex(it.id + ' state ' + i, s.tex);
        if (s.note) tryMixed(it.id + ' note ' + i, s.note);
        if (s.choose) { s.choose.options.forEach(o => tryTex(it.id + ' option', o.tex)); tryMixed(it.id + ' okMsg', s.choose.okMsg); }
      });
      it.mis.forEach(m => tryMixed(it.id + ' ' + m.id, m.msg));
    });
  });
  return bad;
}
"""


async def fetch(katex_dir):
    from playwright.async_api import async_playwright

    base = "http://127.0.0.1:%d" % PORT
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        async def route(r):
            u = r.request.url
            # Nothing leaves the machine (contract ANSWER-LOCK-FLAKE, 15 Nov 2026): KaTeX comes from --katex-dir, or
            # else from the pinned copy in scripts/fonts/ (the bytes the CDN serves), never from the CDN, whose stall
            # holds the page short of 'load' (bank_common.offline, the same rule for every check).
            if u.startswith(KATEX_PREFIX):
                p = os.path.join(katex_dir or PINNED_KATEX, u[len(KATEX_PREFIX):].split("?")[0])
                if os.path.isfile(p):
                    return await r.fulfill(path=p)
                return await r.abort()
            if u.startswith(base):
                return await r.continue_()
            return await r.abort()

        await page.route("**/*", route)
        await page.goto(base + "/games/" + SLUG + "/?cb=verify%d" % int(time.time()),
                        wait_until="load", timeout=30000)
        try:
            await page.wait_for_function("typeof katex !== 'undefined'", timeout=8000)
        except Exception:
            pass
        data = await page.evaluate(
            "() => window.LL_SOLVE ? JSON.parse(JSON.stringify(window.LL_SOLVE)) : null")
        # The Laws bank: a top-level const, so reachable by name on the page (LOG-NOTATION).
        laws = await page.evaluate(
            "() => typeof QUESTIONS !== 'undefined' ? JSON.parse(JSON.stringify(QUESTIONS)) : null")
        if data is not None:
            data["laws_bank"] = laws
        # The Laws view's own words about the base, as rendered (SR-17; log-laws-s1-001).
        view = await page.evaluate(
            "() => { const t = e => e ? e.textContent.replace(/\\s+/g, ' ').trim() : null;"
            " return { start: t(document.getElementById('lawsOpts')),"
            " ref: t(document.querySelector('#mainGame .maffs-ref-phone .maffs-ref-show')) }; }")
        if data is not None:
            data["laws_view"] = view
        katex_bad = await page.evaluate(KATEX_JS)
        await browser.close()
        return data, katex_bad, errors


# ── SymPy helpers ────────────────────────────────────────────────────────────

def parse(s):
    return sp.sympify(s, locals=NS)


def sem(e):
    """Give lg and ln their meaning: log base 10 and natural log."""
    return e.replace(lg, lambda a: sp.log(a, 10)).replace(ln, lambda a: sp.log(a))


def logs_in(e):
    return set(e.atoms(lg)) | set(e.atoms(ln))


def num(v):
    c = complex(sp.N(v, 30))
    return c.real if abs(c.imag) < 1e-12 else None


def in_domain(args, var, v):
    for a in args:
        try:
            val = num(sem(a).subs(var, v))
        except Exception:
            return False
        if val is None or val <= 0:
            return False
    return True


def solutions(lhs, rhs, var, dom_args):
    """Real solutions of lhs = rhs on the domain, as sorted floats."""
    f = sem(lhs) - sem(rhs)
    if var not in f.free_symbols:
        return None
    g = sp.expand_log(f, force=True)
    cands = []
    try:
        ss = sp.solveset(g, var, S.Reals)
        if isinstance(ss, sp.FiniteSet):
            cands = list(ss)
    except Exception:
        pass
    if not cands:
        try:
            cands = sp.solve(g, var)
        except Exception:
            cands = []
    out = []
    for c in cands:
        v = num(c)
        if v is None or not in_domain(dom_args, var, v):
            continue
        # Substitute the exact candidate, and judge the residual against the size
        # of the sides: 5^x = 6^(x-2) has its root near 19.6, where both sides are
        # about 1e13, so an absolute tolerance would reject a true root.
        try:
            res = complex(sp.N(f.subs(var, c), 40))
            scale = max(1.0, abs(complex(sp.N(sem(lhs).subs(var, c), 40))),
                        abs(complex(sp.N(sem(rhs).subs(var, c), 40))))
        except Exception:
            continue
        if abs(res) > 1e-12 * scale:
            continue
        if not any(abs(v - w) < 1e-9 * max(1.0, abs(v)) for w in out):
            out.append(v)
    return sorted(out)


def same_set(a, b):
    return a is not None and b is not None and len(a) == len(b) and all(
        abs(p - q) <= TOL * max(1.0, abs(p)) for p, q in zip(a, b))


def zero(e):
    d = sp.expand(e)
    return d == 0 or sp.simplify(d) == 0


def power_law(e):
    """F(b**p) -> p*F(b); F(exp(u)) -> u*F(E), for F in lg, ln."""
    def is_pow_log(n):
        return isinstance(n, (lg, ln)) and (n.args[0].is_Pow or isinstance(n.args[0], sp.exp))

    def apply(n):
        a = n.args[0]
        if isinstance(a, sp.exp):
            return a.args[0] * n.func(sp.E)
        return a.exp * n.func(a.base)
    return e.replace(is_pow_log, apply)


def special_one(e):
    """log 10 = 1 and ln e = 1, including their one-step forms ln(e^u) = u, log(10^u) = u."""
    def hit(n):
        if isinstance(n, ln):
            a = n.args[0]
            return a == sp.E or isinstance(a, sp.exp)
        if isinstance(n, lg):
            a = n.args[0]
            return a == 10 or (a.is_Pow and a.base == 10)
        return False

    def apply(n):
        a = n.args[0]
        if a == sp.E or a == 10:
            return sp.Integer(1)
        return a.args[0] if isinstance(a, sp.exp) else a.exp
    return e.replace(hit, apply)


def check_combine(A, B, law):
    """Product or quotient law, combining two logs into one on exactly one side."""
    (Al, Ar), (Bl, Br) = A, B
    sides = [(Al, Bl), (Ar, Br)]
    changed = [(a, b) for a, b in sides if not zero(a - b)]
    if len(changed) != 1:
        return "the %s law should change exactly one side" % law
    a, b = changed[0]
    removed = logs_in(a) - logs_in(b)
    added = logs_in(b) - logs_in(a)
    if len(removed) != 2 or len(added) != 1:
        return "the %s law should turn two logs into one (removed %s, added %s)" % (law, removed, added)
    r1, r2 = sorted(removed, key=str)
    new = list(added)[0]
    if not (r1.func == r2.func == new.func):
        return "the %s law mixed bases" % law
    u, v, w = r1.args[0], r2.args[0], new.args[0]
    if law == "product":
        ok = zero(w - u * v)
    else:
        ok = zero(w - u / v) or zero(w - v / u)
    if not ok:
        return "the new log's argument %s is not the %s of %s and %s" % (w, law, u, v)
    if not zero(sp.expand_log(sem(a) - sem(b), force=True)):
        return "the %s law changed the value of a side" % law
    return None


def check_edge(move, A, B, var):
    (Al, Ar), (Bl, Br) = A, B
    if move in ("log", "ln"):
        F = lg if move == "log" else ln
        if not (zero(Bl - F(Al)) and zero(Br - F(Ar))):
            return "taking %s should give %s(lhs) = %s(rhs)" % (move, F, F)
        return None
    if move == "power":
        if not any(n.args[0].is_Pow or isinstance(n.args[0], sp.exp) for n in logs_in(Al) | logs_in(Ar)):
            return "the power law needs the log of a power"
        if not (zero(power_law(Al) - Bl) and zero(power_law(Ar) - Br)):
            return "the power law result does not match"
        return None
    if move in ("product", "quotient"):
        return check_combine(A, B, move)
    if move == "sp1":
        fwd = zero(special_one(Al) - Bl) and zero(special_one(Ar) - Br) and not (zero(Al - Bl) and zero(Ar - Br))
        rev = zero(special_one(Bl) - Al) and zero(special_one(Br) - Ar) and not (zero(Al - Bl) and zero(Ar - Br))
        return None if (fwd or rev) else "log 10 = 1 / ln e = 1 does not account for this line"
    if move == "undo":
        if not isinstance(Al, (lg, ln)):
            return "undo needs a single log on the left"
        F = Al.func
        if isinstance(Ar, F):
            ok = zero(Bl - Al.args[0]) and zero(Br - Ar.args[0])
        elif Ar.is_number:
            ok = zero(Bl - Al.args[0]) and zero(Br - (10 ** Ar if F is lg else sp.exp(Ar)))
        else:
            return "undo needs a single log, or a number, on the right"
        return None if ok else "undo should equate the insides of the logs"
    if move == "rearrange":
        if logs_in(Al) | logs_in(Ar) != logs_in(Bl) | logs_in(Br):
            return "rearranging changed which logs are present"
        return None
    return "unknown move " + move


def boundary_distance(expr):
    """Distance from |value| to the nearest 3 s.f. rounding boundary, at 50 digits."""
    mpmath.mp.dps = 50
    v = abs(mpmath.mpf(str(sp.N(expr, 50))))
    e = int(mpmath.floor(mpmath.log10(v)))
    if mpmath.power(10, e + 1) <= v:
        e += 1
    if mpmath.power(10, e) > v:
        e -= 1
    q = mpmath.power(10, e - 2)
    f = v / q
    return float(abs(f - mpmath.floor(f) - mpmath.mpf("0.5")) * q)


def r3(v):
    return float("%.3g" % v)


# ── Per-item checks ──────────────────────────────────────────────────────────

def verify_item(it, move_ids, reasons):
    iid = it["id"]
    var = T if it["v"] == "t" else X
    states = it["states"]
    parsed = {}
    for i, s in enumerate(states):
        if s["kind"] == "choose":
            continue
        try:
            parsed[i] = (parse(s["lhs"]), parse(s["rhs"]))
        except Exception as e:
            fail("%s state %d does not parse: %s" % (iid, i, e))
            return
    dom_args = [n.args[0] for n in logs_in(parsed[0][0]) | logs_in(parsed[0][1]) if var in n.args[0].free_symbols]

    # Coverage: all nine moves, each exactly once, every reason real.
    for i, s in enumerate(states):
        if s["kind"] in ("final", "choose"):
            continue
        g = set((it["go"].get(str(i)) or {}).keys())
        w = it["why"].get(str(i)) or {}
        if g & set(w):
            fail("%s state %d: a move is both an edge and a reason: %s" % (iid, i, g & set(w)))
        if g | set(w) != set(move_ids):
            fail("%s state %d does not cover all nine moves (missing %s)" % (iid, i, set(move_ids) - (g | set(w))))
        for m, rid in w.items():
            if rid not in reasons:
                fail("%s state %d: move %s names unknown reason %s" % (iid, i, m, rid))

    # The root(s) of the first line, on the domain.
    expected = solutions(parsed[0][0], parsed[0][1], var, dom_args)
    if not expected:
        fail("%s: SymPy finds no solution to the first line" % iid)
        return
    if len(expected) != 1:
        fail("%s: the first line has %d solutions on its domain, expected 1" % (iid, len(expected)))
        return
    root = expected[0]

    # Every line: same solution set on the domain.
    for i, (l, r) in parsed.items():
        got = solutions(l, r, var, dom_args)
        if not same_set(got, expected):
            fail("%s state %d (%s = %s): solutions %s, expected %s" % (iid, i, l, r, got, expected))

    # Every edge obeys its law.
    for i_s, edges in it["go"].items():
        i = int(i_s)
        for move, j in edges.items():
            if states[j]["kind"] == "choose":
                continue
            err = check_edge(move, parsed[i], parsed[j], var)
            if err:
                fail("%s: %d -[%s]-> %d: %s" % (iid, i, move, j, err))

    # Final lines: x = <no x>, value = root = the game's key.
    finals = [i for i, s in enumerate(states) if s["kind"] == "final"]
    for i in finals:
        l, r = parsed[i]
        if l != var or var in r.free_symbols:
            fail("%s state %d is final but is not %s = <number>" % (iid, i, var))
            continue
        v = num(sem(r))
        if v is None or abs(v - root) > TOL * max(1.0, abs(root)):
            fail("%s state %d evaluates to %s, SymPy's root is %s" % (iid, i, v, root))
        if abs(it["answer"] - root) > TOL * max(1.0, abs(root)):
            fail("%s: the game's answer %s does not match SymPy's %s" % (iid, it["answer"], root))
        if boundary_distance(sem(r)) < 1e-6:
            fail("%s: the answer is within 1e-6 of a 3 s.f. rounding boundary" % iid)

    # F5: the choice of root.
    chooses = [i for i, s in enumerate(states) if s["kind"] == "choose"]
    for i in chooses:
        ch = states[i]["choose"]
        prev = [int(a) for a, e in it["go"].items() if i in e.values()]
        for p in prev:
            l, r = parsed[p]
            quad = sorted(num(c) for c in sp.solve(sem(l) - sem(r), var))
            if not same_set(quad, sorted(float(v) for v in ch["roots"])):
                fail("%s: offered roots %s are not the roots %s of the line before" % (iid, ch["roots"], quad))
        if abs(ch["keep"] - root) > TOL:
            fail("%s: kept root %s is not the solution %s" % (iid, ch["keep"], root))
        if not in_domain(dom_args, var, ch["keep"]):
            fail("%s: the kept root %s makes a log argument <= 0" % (iid, ch["keep"]))
        if in_domain(dom_args, var, ch["reject"]):
            fail("%s: the rejected root %s does not make any log argument <= 0" % (iid, ch["reject"]))
        if abs(it["answer"] - root) > TOL:
            fail("%s: the game's answer %s is not the kept root" % (iid, it["answer"]))
    if not finals and not chooses:
        fail("%s has no final state" % iid)

    # Misconceptions differ from the answer at 3 s.f.
    for m in it["mis"]:
        if r3(m["v"]) == r3(it["answer"]):
            fail("%s: misconception %s gives the answer itself (%s)" % (iid, m["id"], m["v"]))


def strings(data):
    out = [m["label"] for m in data["moves"]]
    out += [r["t"] for r in data["reasons"].values()]
    out += data["laws"]
    for f in data["families"]:
        out.append(f["eg"])
        for it in f["items"]:
            out.append(it["prompt"])
            for s in it["states"]:
                out += [s["tex"], s.get("note") or ""]
                if s.get("choose"):
                    out += [o["tex"] for o in s["choose"]["options"]] + [s["choose"]["okMsg"]]
            out += [m["msg"] for m in it["mis"]]
    return out


def check_laws(laws):
    """Problems in the Laws bank: a key that is not its question's value, or two equal options."""
    out = []
    for k, q in enumerate(laws or []):
        opts = [q["correct"]] + list(q["distractors"])
        vals = [bc.parse_value(o) for o in opts]
        vq = bc.parse_value(q["q"])
        if vq is None or vals[0] is None:
            out.append("Laws[%d] %r: the question or its key does not parse" % (k, q["q"]))
            continue
        if not bc.equal(vq, vals[0]):
            out.append("Laws[%d] %r is keyed %r, which is not its value" % (k, q["q"], q["correct"]))
        for a in range(len(opts)):
            for b in range(a + 1, len(opts)):
                if vals[a] is not None and vals[b] is not None and bc.equal(vals[a], vals[b]):
                    out.append("Laws[%d] %r: options %r and %r are equal%s" % (
                        k, q["q"], opts[a], opts[b], " (one is the key)" if a == 0 else ""))
    return out


def laws_plants(laws):
    """The two faults this check exists for, planted in a copy of the bank: each must be caught."""
    def find(qtext):
        return next(i for i, q in enumerate(laws) if q["q"] == qtext)
    i22, i24 = find("\\tfrac{1}{3}\\log(27)"), find("-2\\log(x)")
    old22 = [dict(q) for q in laws]
    old22[i22] = dict(old22[i22], correct="1", distractors=["3", "\\log(9)", "\\log(3)"])
    old24 = [dict(q) for q in laws]
    old24[i24] = dict(old24[i24], distractors=["\\log(x^2)", "\\log(-2x)", "2\\log(x)"])
    return [("QUESTIONS[%d] keyed 1 (before 10 Oct)" % i22, old22, "is keyed '1'"),
            ("QUESTIONS[%d] offering 2 log x (before 10 Oct)" % i24, old24, "are equal")]


# A bare \\log (no subscript base) in a Laws string relies on log meaning log base 10 (SR-17).
BARE_LOG = re.compile(r"\\log(?!_)")
BASE_STATED = re.compile("log means log\u2081\u2080")


def check_laws_base(laws, view):
    """The Laws start screen and Quick Reference title state the base when any Laws string uses bare \\log."""
    def texts(q):
        return [q["q"], q["correct"], q.get("exp") or ""] + list(q["distractors"])
    users = [k for k, q in enumerate(laws or []) if any(BARE_LOG.search(t) for t in texts(q))]
    if not users:
        return []
    out = []
    for key, where in (("start", "the Laws start screen (#lawsOpts)"),
                       ("ref", "the Laws Quick Reference title (#mainGame .maffs-ref-phone .maffs-ref-show, the collapsed card's label while asking)")):
        txt = (view or {}).get(key)
        if txt is None:
            out.append("%s is missing from the page" % where)
        elif not BASE_STATED.search(txt):
            out.append("%s does not state the base: %d Laws questions use a bare log (e.g. QUESTIONS[%d]); "
                       "it reads %a" % (where, len(users), users[0], txt[:100]))
    return out


def laws_base_plants(view):
    """The Laws view's markup before SWEEP-1: neither place stated that log means log base 10."""
    old_start = dict(view or {}, start="The laws students always mix up. 12 questions, take your time. "
                                       "Can you keep them straight?")
    old_ref = dict(view or {}, ref="Quick Reference")
    return [("the Laws start screen without the base (before SWEEP-1)", old_start,
             "the Laws start screen (#lawsOpts) does not state the base"),
            ("the Laws Quick Reference title without the base (before SWEEP-1)", old_ref,
             "the Laws Quick Reference title (#mainGame .maffs-ref-phone .maffs-ref-show, the collapsed card's label while asking) does not state the base")]


# A reason that claims the move returns to the item's first line.
CLAIMS_START = re.compile(r"(equation|line) you started (from|with)")


def check_reasons_back(data):
    """A reason claiming "back to the equation you started from" is used only where that is true.

    Where a state was reached by taking logs (a log or ln edge), undoing the log returns to the
    line that edge came from, so the claim holds only if that line is state 0."""
    out = []
    claims = {rid for rid, r in data["reasons"].items() if CLAIMS_START.search(r["t"])}
    if not claims:
        return out
    for f in data["families"]:
        for it in f["items"]:
            into = {}
            for a, edges in it["go"].items():
                for move, j in edges.items():
                    if move in ("log", "ln"):
                        into.setdefault(j, []).append(int(a))
            for i_s, w in it["why"].items():
                for move, rid in w.items():
                    if rid in claims:
                        bad = [p for p in into.get(int(i_s), []) if p != 0]
                        if bad:
                            out.append("%s state %s: move %s gives reason %s (%r), but undoing the log returns "
                                       "to line %d, not the first line" % (
                                           it["id"], i_s, move, rid, data["reasons"][rid]["t"][:60], bad[0] + 1))
    return out


def reasons_back_plant(data):
    """U_back's text before SWEEP-1, which the capacitor items contradicted."""
    old = dict(data, reasons=dict(data["reasons"]))
    old["reasons"]["U_back"] = dict(old["reasons"]["U_back"],
                                    t="That is true, but it takes you back to the equation you started from.")
    return old


RIGHT_LAWS_JS = """() => { mode = 'laws'; const out = [];
  QUESTIONS.forEach((q, i) => {
    startGame(); questions = [q, q]; qNum = 0; nextQ(); MaffsLock.clearTimers();
    const b = [...document.querySelectorAll('#choices .choice')].find(x => x.dataset.val === q.correct);
    b.click();
    const ex = document.getElementById('explanation');
    if (!ex.textContent.trim() || !ex.parentNode.querySelector('.maffs-next')) out.push('laws question ' + (i + 1));
  });
  return out; }"""


def right_screens(html):
    """SR-36: in both modes a right answer keeps its working on screen and waits on Next."""
    from playwright.sync_api import sync_playwright
    fails = []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            bc.offline(ctx, base)
            ctx.route(lambda u: bc.is_font_cdn(u), bc.serve_real_font)
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda u: bool(page_url.search(u)), lambda r: r.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            page.goto(base + '/games/%s/?cb=right' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof LL_SOLVE !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            for w in page.evaluate(RIGHT_LAWS_JS):
                fails.append('right: %s: a right answer does not show its explanation and Next' % w)
            # Solve: one item played to its right answer with the moves the item itself allows.
            page.evaluate("() => { mode = 'solve'; startSolve(); }")
            data = page.evaluate('() => { const i = LL_SOLVE.state().item; for (const f of LL_SOLVE.families)'
                                 ' for (const it of f.items) if (it.id === i) return JSON.parse(JSON.stringify(it)); }')
            for _ in range(8):
                st = page.evaluate('() => LL_SOLVE.state().state')
                if data['states'][st].get('kind') in ('final', 'choose'):
                    break
                page.click('#solveMoves .move-btn[data-move="%s"]' % next(iter(data['go'][str(st)] if isinstance(data['go'], dict) else data['go'][st])))
            if data['states'][st].get('kind') == 'choose':
                keep = data['states'][st]['choose']['keep']
                page.evaluate('(k) => [...document.querySelectorAll("#solveChooseGrid .choose-btn")]'
                              '.find(b => Number(b.dataset.val) === k).click()', keep)
            else:
                page.fill('#solveInput', '%.3g' % float(data['answer']), force=True)
                page.click('#solveCheck')
            page.wait_for_timeout(2300)
            got = page.evaluate('() => [LL_SOLVE.state().index, !!document.querySelector("#solveBox .maffs-next"),'
                                ' document.querySelectorAll("#solveLines li").length]')
            if got[0] != 1 or not got[1] or got[2] < 2:
                fails.append('right: solve: a right answer does not keep its working and wait on Next (%s)' % got)
            browser.close()
    finally:
        proc.terminate()
        proc.wait()
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--require-katex", action="store_true",
                    help="fail if KaTeX does not load (CI, where the CDN is reachable)")
    ap.add_argument("--katex-dir", help="serve KaTeX 0.16.9 from this local dist/ folder")
    ap.add_argument("--max-print", type=int, default=60, help="print at most this many failures")
    args = ap.parse_args()
    _MAX_PRINT[0] = args.max_print

    global PORT
    # A free port chosen per run; raises bc.StubServerError, naming the cause, if the
    # stub server cannot start.
    server, base = bc.start_stub_server()
    PORT = urlsplit(base).port
    try:
        data, katex_bad, page_errors = asyncio.run(fetch(args.katex_dir))
    finally:
        server.terminate()

    if not data:
        print("FAIL: could not read window.LL_SOLVE from the live page")
        return 1
    for e in page_errors:
        fail("page error: " + e)

    move_ids = [m["id"] for m in data["moves"]]
    if len(move_ids) != 9:
        fail("expected nine moves, found %d" % len(move_ids))
    reasons = data["reasons"]

    for f in data["families"]:
        items = f["items"]
        print("Verifying %s (stage %d, %d items, %d filtered at a rounding boundary)..."
              % (f["id"], f["stage"], len(items), f["filtered"]))
        if len(items) < MIN_POOL:
            fail("%s has %d items, below the floor of %d" % (f["id"], len(items), MIN_POOL))
        if max(data["lengths"]) > len(items):
            fail("%s cannot fill a %d-question session" % (f["id"], max(data["lengths"])))
        firsts = [it["states"][0]["tex"] for it in items]
        if len(set(firsts)) != len(firsts):
            fail("%s repeats a question" % f["id"])
        ids = [it["id"] for it in items]
        if len(set(ids)) != len(ids):
            fail("%s repeats an item id" % f["id"])
        for it in items:
            verify_item(it, move_ids, reasons)

    laws = data.pop("laws_bank", None)     # out of data, so strings() below walks the Solve data only
    view = data.pop("laws_view", None)
    if not laws:
        fail("could not read the Laws bank (QUESTIONS) from the live page")
    else:
        print("Verifying the Laws bank (%d questions): every key its question's value, no two options equal..."
              % len(laws))
        for problem in check_laws(laws):
            fail(problem)
        for what, bank, expect in laws_plants(laws):
            got = check_laws(bank)
            if any(expect in g for g in got):
                print("  planted fault caught: " + what)
            else:
                fail("planted fault NOT caught: %s (the Laws check found %s)" % (what, got or "nothing"))
        print("Verifying the Laws view states the base wherever a Laws question uses a bare log (SR-17)...")
        for problem in check_laws_base(laws, view):
            fail(problem)
        for what, v, expect in laws_base_plants(view):
            got = check_laws_base(laws, v)
            if any(expect in g for g in got):
                print("  planted fault caught: " + what)
            else:
                fail("planted fault NOT caught: %s (the base check found %s)" % (what, got or "nothing"))

    print("Verifying no reason claims a return to the first line where it returns to a later one...")
    for problem in check_reasons_back(data):
        fail(problem)
    got = check_reasons_back(reasons_back_plant(data))
    if any("U_back" in g for g in got):
        print("  planted fault caught: U_back's text before SWEEP-1 (%d states contradict it)" % len(got))
    else:
        fail("planted fault NOT caught: U_back's old text (the reasons check found nothing)")

    for s in strings(data):
        for m in re.finditer(r"\\log_(\{[^}]*\}|.)", s):
            if m.group(1) != "{10}":
                fail("a Solve string uses another log base: %r" % s[:80])

    if katex_bad is None:
        if args.require_katex:
            fail("KaTeX did not load, so no TeX string could be checked")
        else:
            print("SKIP: KaTeX did not load; TeX strings not parse-checked (CI runs --require-katex)")
    else:
        for b in katex_bad:
            fail("KaTeX: " + b)
        if not katex_bad:
            print("KaTeX: every Solve string parses.")

    html = open(os.path.join(ROOT, "games", SLUG, "index.html"), encoding="utf-8").read()
    for w in right_screens(html):
        fail(w)
    planted = html.replace("  MaffsNext.wrong({mount:document.getElementById('explanation').parentNode,",
                           "  if(correct){ MaffsLock.timer(nextQ,2000); return; }\n  MaffsNext.wrong({mount:document.getElementById('explanation').parentNode,")
    if planted == html or not right_screens(planted):
        fail("self-test: a right answer that moves on by itself was not caught")
    else:
        print("self-test: a right answer that moves on by itself is caught.")

    print()
    if _FAILURES:
        print("%d FAILURE(S)" % len(_FAILURES))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
