#!/usr/bin/env python3
"""d by dx? Why?: question bank generator (Project Claude). Phase 1, differentiation, stages 1-5 (26 Nov 2026); Phase 2,
integration, stages 6-9 (8 Dec 2026). Deterministic: no randomness. Phase 1's 60 item lines are unchanged by Phase 2.

Nine stages of 12 items, Level 3 (EAL AME3-004, assessment 004C). Built to the item TYPES of Jon's paper, never its wording
or numbers. Every expression is held as a list of terms; TeX is written from the terms here, and the page shows only the
TeX. Every distractor comes from a named error (canon SR-4) and carries that error's key, so the page can show its line.

Term kinds (coefficients and powers are exact fractions, written "p" or "p/q"):
  ["pow", c, n]      c * v^n           ["const", c]        c
  ["sin", c, a]      c * sin(a v)      ["cos", c, a]       c * cos(a v)
  ["exp", c, a]      c * e^(a v)       ["ln", c, a]        c * ln(a v)
  ["over", c, d]     c / (d v)         ["recipln", c, a]   c / ln(a v)
  ["xexp", c, a]     c * v * e^(a v - 1)   ["overpow", c, d, m]   c / (d v^m)
  ["C"]              + C, the constant of integration (Phase 2): always last, value 0 on every graph and check
Options are TeX strings; dataset.val is the answer's or decoy's "tex" exactly.
"""
import hashlib
import json
import math
import sys
from fractions import Fraction as F

STAGES = {1: "Power terms", 2: "Rewrite first", 3: "Sin and cos", 4: "e and ln", 5: "Sums of terms",
          6: "Power terms, backwards", 7: "Rewrite first, backwards", 8: "e to a power, backwards", 9: "Sums of terms, backwards"}
FORMS = ["wrt", "leib", "fn"]
# Phase 2's three wordings (8 Dec 2026): "Find the integral", "Integrate ... with respect to", and Jon's reverse
# differentiation, "dy/dx = ... Find y" (26 Nov 2026: "what do I need to differentiate to get this answer?").
IFORMS = ["int", "wrt", "leib"]
# The dependent letter for the wrt and leib forms (Jon, 27 Nov 2026: "we need students to not always look at x and y"):
# A for r, as the mock's A = 3r^2; s for every other t item; y otherwise. The fn form always uses f.
def dep(v, k):
    return "A" if v == "r" else ("s" if v == "t" and k % 2 == 0 else "y")



def fs(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def T(kind, *args):
    return [kind] + [fs(a) for a in args]


# ------------------------------------------------------------------------------------------------ TeX
def frac_tex(x, big=False):
    """A number. big: a stacked \\dfrac (Jon, 27 Nov 2026: "proper fractions"), for every fraction on the line;
    a fraction in a power stays \\frac (a \\dfrac there would be taller than the line)."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ("-" if x < 0 else "") + (r"\dfrac{%d}{%d}" if big else r"\frac{%d}{%d}") % (abs(x.numerator), x.denominator)


def coef(c, lead, attach=True):
    c = F(c)
    sign = "-" if c < 0 else ("" if lead else "+")
    a = abs(c)
    if a == 1 and attach:
        return sign
    return sign + frac_tex(a, big=True)


def ang(a, v):
    a = F(a)
    return v if a == 1 else f"{frac_tex(a)}{v}"


def root_tex(v, n):
    """v^n for a positive fraction n = m/k (k > 1) as a root: v^(3/2) -> sqrt(v^3), v^(2/3) -> cbrt(v^2)."""
    m, k = n.numerator, n.denominator
    inner = v if m == 1 else f"{v}^{{{m}}}"
    return (r"\sqrt{%s}" % inner) if k == 2 else (r"\sqrt[%d]{%s}" % (k, inner))


def back_tex(t, v, lead):
    """A power term written back in the question's form (Stage 2; Jon, 27 Nov 2026: "try and get them to remember
    their index laws"): a negative power as a fraction with a positive power, a fractional power as a root."""
    c, n = F(t[1]), F(t[2])
    sign = "-" if c < 0 else ("" if lead else "+")
    a = abs(c)
    if n == 0:
        return coef(c, lead, attach=False)
    if n > 0:
        body = root_tex(v, n) if n.denominator > 1 else (v if n == 1 else f"{v}^{{{n}}}")
        return coef(c, lead) + body
    p = -n
    body = root_tex(v, p) if p.denominator > 1 else (v if p == 1 else f"{v}^{{{p}}}")
    den = ("" if a.denominator == 1 else str(a.denominator)) + body
    return sign + r"\dfrac{%d}{%s}" % (a.numerator, den)


def term_tex(t, v, lead, back=False):
    if t[0] == "C":
        return "+C"
    k, args = t[0], [F(x) for x in t[1:]]
    c = args[0]
    if back and k == "pow":
        return back_tex(t, v, lead)
    if k == "const":
        return coef(c, lead, attach=False)
    if k == "pow":
        n = args[1]
        if n == 0:
            return coef(c, lead, attach=False)
        return coef(c, lead) + (v if n == 1 else f"{v}^{{{frac_tex(n)}}}")
    if k in ("sin", "cos"):
        return coef(c, lead) + rf"\{k}({ang(args[1], v)})"   # a function's argument always in brackets (Jon, 27 Nov 2026)
    if k == "exp":
        return coef(c, lead) + f"e^{{{ang(args[1], v)}}}"
    if k == "ln":
        return coef(c, lead) + rf"\ln({ang(args[1], v)})"
    if k == "xexp":
        return coef(c, lead) + f"{v}e^{{{ang(args[1], v)}-1}}"
    sign = "-" if c < 0 else ("" if lead else "+")
    if k == "over":
        d = args[1]
        return sign + r"\dfrac{%s}{%s}" % (frac_tex(abs(c)), v if d == 1 else f"{frac_tex(d)}{v}")
    if k == "overpow":
        d, m = args[1], args[2]
        return sign + r"\dfrac{%s}{%s%s}" % (frac_tex(abs(c)), frac_tex(d), v if m == 1 else f"{v}^{{{frac_tex(m)}}}")
    if k == "recipln":
        return sign + r"\dfrac{%s}{\ln(%s)}" % (frac_tex(abs(c)), ang(args[1], v))
    raise ValueError(k)


def tex(terms, v, back=False):
    return "".join(term_tex(t, v, i == 0, back) for i, t in enumerate(terms))


# ------------------------------------------------------------------------------------------------ values (for the checks)
def value(terms, x):
    s = 0.0
    for t in terms:
        if t[0] == "C":
            continue
        k, a = t[0], [float(F(y)) for y in t[1:]]
        c = a[0]
        s += {"const": lambda: c, "pow": lambda: c * x ** a[1], "sin": lambda: c * math.sin(a[1] * x),
              "cos": lambda: c * math.cos(a[1] * x), "exp": lambda: c * math.exp(a[1] * x),
              "ln": lambda: c * math.log(a[1] * x), "over": lambda: c / (a[1] * x),
              "recipln": lambda: c / math.log(a[1] * x), "overpow": lambda: c / (a[1] * x ** a[2]), "xexp": lambda: c * x * math.exp(a[1] * x - 1)}[k]()
    return s


POINTS = (0.37, 0.61, 1.7, 2.3)   # positive, away from ln's zero at a v = 1 for every a used


# ------------------------------------------------------------------------------------------------ prompts and working
def prompt(form, v, q, y):
    """Every prompt names its variable (Jon, 27 Nov 2026). Leibniz is always a stacked fraction, never d/dx with a slash."""
    if form == "wrt":
        return rf"Differentiate \({y} = {q}\) with respect to \({v}\)"
    if form == "leib":
        return rf"\({y} = {q}\). Find \(\dfrac{{d{y}}}{{d{v}}}\)"
    return rf"If \(f({v}) = {q}\), find \(f'({v})\)"


# The working, board-style (Jon, 27 Nov 2026, 18:44): the maths as a teacher writes it on the board, one line per move,
# each line following from the one before, with a short label in the margin naming the move. A step is
# (label, side, rhs): side "f" puts the function on the left (f(t), or y, s, A), "d" its derivative (f'(t), or the
# stacked dy/dt), "" nothing (a line that carries on with "="). rhs is bare TeX. A label names the question's own
# number, never the table's letter: "4 out front", not "a out front" (Jon, 27 Nov 2026, 21:45).
def lhs_of(side, form, v, y):
    if side == "f":
        return f"f({v})" if form == "fn" else y
    if side == "d":
        return f"f'({v})" if form == "fn" else rf"\dfrac{{d{y}}}{{d{v}}}"
    return ""


def factor(x):
    """A number as a second factor: a negative one in brackets."""
    t = frac_tex(x, big=True)
    return f"({t})" if F(x) < 0 else t


def power_down(c, n, v):
    """c v^n -> c x n v^(n-1), written before tidying."""
    c, n = F(c), F(n)
    p = rf"{v}^{{{frac_tex(n)}-1}}"
    if c == 1:
        return frac_tex(n, big=True) + p
    return rf"{frac_tex(c, big=True)} \times {factor(n)}\,{p}"


def pow_steps(c, n, v):
    return [("power down, take one off", "d", power_down(c, n, v)),
            ("tidy up", "", tex([T("pow", F(c) * F(n), F(n) - 1)], v))]

# ------------------------------------------------------------------------------------------------ the graph
# Jon, 27 Nov 2026: draw f with the question and f' over it once answered, "really hammer home that we are finding
# the gradient function". Both curves share one pair of axes (a gradient is in the same units on the same picture).
# READABLE: neither curve's height in its window is more than this many times the other's (checked below); the
# item numbers were changed until every item passes (Jon: "change the numbers so that the graphs are readable").
READABLE = 4
SAMPLES = 400


def window(stage, q):
    """(lo, hi, ticks) for the item's own letter: a window inside the function's domain, chosen by family."""
    k = q[0][0]
    if stage == 3:
        return 0.0, 2 * math.pi, "pi"                       # labelled in multiples of pi/2
    if k == "exp":
        a = float(F(q[0][2]))
        return -2 / a, 1 / a, "num"                         # e^(at) from e^-2 to e^1 of its size
    if k == "ln":
        return 0.2, 4.0, "num"                              # ln needs a positive letter
    if stage in (2, 7):
        n = F(q[0][2])
        if n < 0:
            return max(0.5, float(-n) / READABLE), 3.0, "num"   # clear of the asymptote at 0, f' within READABLE of f
        return 0.25, 4.0, "num"                             # fractional powers: positive letter only
    return -2.0, 2.0, "num"                                 # powers and sums: both sides of 0, so even powers show f' = 0


def nice_out(lo, hi):
    span = (hi - lo) or 1.0
    step = 10 ** math.floor(math.log10(span)) / 2
    return math.floor(lo / step) * step, math.ceil(hi / step) * step


def graph(stage, q, ans):
    lo, hi, ticks = window(stage, q)
    xs = [lo + (hi - lo) * i / SAMPLES for i in range(SAMPLES + 1)]
    f = [value(q, x) for x in xs]
    g = [value(ans, x) for x in xs]
    ys = f + g + [0.0]
    pad = 0.08 * (max(ys) - min(ys))
    ylo, yhi = nice_out(min(ys) - pad, max(ys) + pad)
    return {"x": [round(lo, 6), round(hi, 6)], "y": [ylo, yhi], "ticks": ticks}


def readable(it):
    """max |f| / max |f'| and its inverse over the item's window: both at most READABLE."""
    lo, hi = it["graph"]["x"]
    xs = [lo + (hi - lo) * i / SAMPLES for i in range(SAMPLES + 1)]
    mf = max(abs(value(it["q"], x)) for x in xs)
    mg = max(abs(value(it["answer"]["terms"], x)) for x in xs)
    return max(mf / mg, mg / mf)


# ------------------------------------------------------------------------------------------------ the bank
items = []


def add(stage, v, form, q_terms, q_tex, answer, decoys, working, rows, back=False):
    n = sum(1 for i in items if i["stage"] == stage) + 1
    qt = q_tex if q_tex is not None else tex(q_terms, v)
    ans_tex = tex(answer, v, back)
    if back:   # the last step: write the answer back in the question's form
        working = working + [("write it back", "", ans_tex)]
    y = "f" if form == "fn" else dep(v, n)
    assert working[-1][2] == ans_tex, (stage, n, working[-1][2], ans_tex)   # the chain ends on the answer
    items.append({"id": f"s{stage}-{n:02d}", "stage": stage, "var": v, "form": form, "dep": y, "q": q_terms, "qtex": qt,
                  "prompt": prompt(form, v, qt, y),
                  "graph": graph(stage, q_terms, answer),
                  "answer": {"tex": ans_tex, "terms": answer},
                  "decoys": [{"err": e, "tex": tex(t, v, back), "terms": t} for e, t in decoys],
                  "back": back,
                  "rows": rows,
                  "working": [{"why": w, "lhs": lhs_of(sd, form, v, y), "rhs": r} for w, sd, r in working]})


def stage1():
    for i, (v, a, n) in enumerate([("x", 5, 4), ("t", 3, 5), ("r", 7, 2), ("x", 6, 3), ("t", 2, 6), ("r", 4, 5),
                                   ("z", 9, 2), ("x", -3, 4), ("t", 8, 3)]):
        add(1, v, FORMS[i % 3], [T("pow", a, n)], None, [T("pow", a * n, n - 1)],
            [("power_kept", [T("pow", a * n, n)]), ("coeff_lost", [T("pow", n, n - 1)]),
             ("new_power_used", [T("pow", a * (n - 1), n - 1)])],
            pow_steps(F(a), F(n), v), ["axn"])
    for i, (v, a) in enumerate([("x", 7), ("t", 12), ("r", -5)]):
        add(1, v, FORMS[(i + 1) % 3], [T("pow", a, 1)], None, [T("const", a)],
            [("kept_variable", [T("pow", a, 1)]), ("coeff_lost", [T("const", 1)]), ("treated_as_constant", [T("const", 0)])],
            [("the letter goes, the number stays", "d", frac_tex(a))],
            ["x"])


def stage2():
    for i, (v, a, n) in enumerate([("x", 3, 2), ("t", 4, 3), ("r", 6, 1), ("x", 5, 4), ("z", 8, 2), ("t", -2, 3)]):
        den = v if n == 1 else f"{v}^{n}"
        qt = (r"\dfrac{%d}{%s}" % (a, den)) if a > 0 else (r"-\dfrac{%d}{%s}" % (-a, den))
        bottom = [T("overpow", a, n, n - 1)] if n > 1 else [T("const", a)]
        add(2, v, FORMS[i % 3], [T("pow", a, -n)], qt, [T("pow", -a * n, -n - 1)],
            [("sign_lost", [T("pow", a * n, -n - 1)]), ("power_wrong_way", [T("pow", -a * n, -n + 1)]),
             ("bottom_differentiated", bottom)],
            [("rewrite as a power", "f", tex([T('pow', a, -n)], v))] + pow_steps(F(a), F(-n), v), ["axn"], back=True)
    for i, (v, c, m, k) in enumerate([("x", 1, 5, 2), ("r", 1, 2, 3), ("t", 4, 3, 2), ("x", 1, 7, 2), ("r", 6, 4, 3),
                                      ("t", 2, 5, 3)]):
        root = (r"\sqrt{%s^{%d}}" % (v, m)) if k == 2 else (r"\sqrt[%d]{%s^{%d}}" % (k, v, m))
        qt = ("" if c == 1 else str(c)) + root
        p = F(m, k)
        add(2, v, FORMS[(i + 1) % 3], [T("pow", c, p)], qt, [T("pow", c * p, p - 1)],
            [("root_upside_down", [T("pow", F(c) / p, 1 / p - 1)]), ("power_kept", [T("pow", c * p, p)]),
             ("power_wrong_way", [T("pow", c * p, p + 1)])],
            [("root to a power: its number on the bottom", "f", tex([T('pow', c, p)], v))]
            + pow_steps(F(c), p, v), ["axn"], back=True)


def stage3():
    for i, (f, v, c, a) in enumerate([("sin", "x", 1, 4), ("cos", "t", 1, 3), ("sin", "t", 3, 2), ("cos", "x", 2, 3),
                                      ("sin", "r", 5, 3), ("cos", "t", 4, 2), ("sin", "x", 1, 3), ("cos", "z", 1, 4),
                                      ("sin", "t", 2, 4), ("cos", "r", 3, 4), ("sin", "x", 6, 2), ("cos", "t", 5, 3)]):
        g, s = ("cos", 1) if f == "sin" else ("sin", -1)
        A = ang(a, v)
        if f == "sin":
            first = (f"{a} out front, and in the angle", "d", (rf"{a}\cos({A})" if c == 1 else rf"{c} \times {a}\cos({A})"))
        else:
            first = (f"{a} out front; cos gives a minus", "d", (rf"-{a}\sin({A})" if c == 1 else rf"{c} \times ({-a})\sin({A})"))
        work = [first] + ([("tidy up", "", tex([T(g, s * c * a, a)], v))] if c != 1 else [])
        add(3, v, FORMS[i % 3], [T(f, c, a)], None, [T(g, s * c * a, a)],
            [("a_forgotten", [T(g, s * c, a)]), ("sign_slip", [T(g, -s * c * a, a)]),
             ("a_dropped_from_angle", [T(g, s * c * a, 1)])], work, [f])


def stage4():
    for i, (v, c, a) in enumerate([("x", 1, 3), ("t", 2, 4), ("z", 5, 2), ("x", 3, 2), ("t", 1, 4), ("r", 4, 3)]):
        E = rf"e^{{{ang(a, v)}}}"
        work = [(f"{a} comes down; the power stays", "d", (rf"{a}{E}" if c == 1 else rf"{c} \times {a}{E}"))] + \
               ([("tidy up", "", tex([T("exp", c * a, a)], v))] if c != 1 else [])
        add(4, v, FORMS[i % 3], [T("exp", c, a)], None, [T("exp", c * a, a)],
            [("a_forgotten", [T("exp", c, a)]), ("integrated_instead", [T("exp", F(c, a), a)]),
             ("power_rule_used", [T("xexp", c * a, a)])], work, ["exp"])
    for i, (v, c, a) in enumerate([("x", 1, 4), ("t", 3, 2), ("x", 2, 5), ("r", 6, 3), ("t", 1, 9), ("z", 4, 7)]):
        work = [(f"ln: the {a} cancels", "d", (rf"\dfrac{{1}}{{{v}}}" if c == 1 else rf"{c} \times \dfrac{{1}}{{{v}}}"))] + \
               ([("tidy up", "", tex([T("over", c, 1)], v))] if c != 1 else [])
        add(4, v, FORMS[(i + 1) % 3], [T("ln", c, a)], None, [T("over", c, 1)],
            [("a_kept", [T("over", c * a, 1)]), ("a_divided", [T("over", c, a)]), ("ln_flipped", [T("recipln", c, a)])],
            work, ["ln"])


def stage5():
    # Terms in descending powers, as anyone sane writes them (Jon, 27 Nov 2026, 21:47): q v^n, then p v, then the number.
    for i, (v, p, q, n, k) in enumerate([("t", 5, 2, 3, None), ("t", 4, 3, 2, None), ("x", 2, 5, 4, None),
                                         ("t", 7, 2, 5, None), ("r", 3, 4, 3, None), ("t", 6, 2, 4, None),
                                         ("t", 2, 3, 3, 9), ("x", 8, 2, 2, 4), ("t", 5, 6, 2, -3), ("t", 9, 1, 4, 7),
                                         ("z", 4, 5, 3, None), ("t", 3, 7, 2, -8)]):
        qt = [T("pow", q, n), T("pow", p, 1)] + ([T("const", k)] if k is not None else [])
        ans = [T("pow", q * n, n - 1), T("const", p)]
        decoys = [("kept_variable", [T("pow", q * n, n - 1), T("pow", p, 1)]), ("power_kept", [T("pow", q * n, n), T("const", p)])]
        decoys.append(("constant_kept", ans + [T("const", k)]) if k is not None else ("coeff_lost", [T("pow", n, n - 1), T("const", p)]))
        first = rf"{power_down(q, n, v)} + {p}" + (" + 0" if k is not None else "")
        work = [("each term on its own" + ("; a number alone goes to 0" if k is not None else ""), "d", first),
                ("tidy up", "", tex(ans, v))]
        add(5, v, FORMS[i % 3], qt, None, ans, decoys, work, ["x", "axn"])


# ================================================================================================ Phase 2: integration
# Project Claude, 8 Dec 2026, from Jon's rulings (26 Nov and 8 Dec 2026): indefinite integrals only; power terms, the
# rewrite-first type (fractions and roots: the paper asks for the integral of the square root of r cubed) and e^(av);
# no sin or cos; a missing + C is a wrong answer, so c_missing is one of the three wrong options in every item; every
# item carries a check, differentiating the answer back (mandatory, never scored). Stage 8 stretches past the paper
# with three fractional a (Jon, 11:34: "push the students to be better than the test").
C = ["C"]


def plusC(terms):
    return terms + [C]


def ibody(qt, q):
    """The integrand inside an integral sign: a sum in brackets."""
    return rf"\left({qt}\right)" if len(q) > 1 else qt


def iprompt(form, v, qt, q, y):
    if form == "int":
        return rf"Find \(\displaystyle\int {ibody(qt, q)}\,d{v}\)"
    if form == "wrt":
        return rf"Integrate \({qt}\) with respect to \({v}\)"
    return rf"\(\dfrac{{d{y}}}{{d{v}}} = {qt}\). Find \({y}\)"


def up(c, n, v, lead=True):
    """c v^n integrated, before tidying: the power goes up by one, then divide by the new power."""
    c, m = F(c), F(n) + 1
    sign = "-" if c < 0 else ("" if lead else "+")
    a = abs(c)
    num = ("" if a == 1 else frac_tex(a)) + f"{v}^{{{frac_tex(m)}}}"
    return sign + r"\dfrac{%s}{%s}" % (num, frac_tex(m))


def check_of(q, F_terms, v, back, third):
    """The check: differentiate the answer. Options: the question (right), the question + C (c_kept), and one
    differentiation slip applied to the answer: power_kept (multiplied by the power, kept it) or a_forgotten."""
    if third == "power_kept":
        slip = [T("pow", F(t[1]) * F(t[2]), F(t[2])) for t in F_terms]
    else:
        slip = [T("exp", F(t[1]), F(t[2])) for t in F_terms]   # a_forgotten: e^(av) differentiated without the a
    return [{"key": "right", "tex": tex(q, v, back), "terms": q},
            {"key": "c_kept", "tex": tex(plusC(q), v, back), "terms": plusC(q)},
            {"key": third, "tex": tex(slip, v, back), "terms": slip}]


def iadd(stage, v, form, q, F_terms, decoys, steps, rows, third, back=False):
    """One integration item. F_terms: the answer without + C. steps: (label, rhs) board lines up to the tidied answer;
    "write it back" (back only) and "+ C" are added here, so the chain always ends on the answer."""
    n = sum(1 for i in items if i["stage"] == stage) + 1
    y = dep(v, n)
    qt = tex(q, v, back)
    answer = plusC(F_terms)
    ans_tex = tex(answer, v, back)
    if back:
        steps = steps + [("write it back", tex(F_terms, v, True))]
    steps = steps + [("+ C: any number differentiates to 0", ans_tex)]
    steps = [s for k, s in enumerate(steps) if k == 0 or s[1] != steps[k - 1][1]]   # no line repeats the one before
    lhs = y if form == "leib" else rf"\int {ibody(qt, q)}\,d{v}"
    assert steps[-1][1] == ans_tex
    items.append({"id": f"s{stage}-{n:02d}", "stage": stage, "var": v, "form": form, "dep": y, "q": q, "qtex": qt,
                  "prompt": iprompt(form, v, qt, q, y),
                  "graph": graph(stage, q, F_terms),
                  "answer": {"tex": ans_tex, "terms": answer},
                  "decoys": [{"err": e, "tex": tex(t, v, back), "terms": t} for e, t in decoys],
                  "back": back,
                  "rows": rows,
                  "working": [{"why": w, "lhs": lhs if k == 0 else "", "rhs": r} for k, (w, r) in enumerate(steps)],
                  "check": check_of(q, F_terms, v, back, third)})


def stage6():
    for i, (v, a, n) in enumerate([("x", 6, 2), ("t", 4, 3), ("r", 5, 4), ("x", 3, 1), ("t", 2, 4), ("z", 12, 3),
                                   ("x", 8, 1), ("r", 9, 2), ("t", 5, 2), ("x", -6, 5), ("t", 7, 1), ("z", 10, 4)]):
        a, n = F(a), F(n)
        Fa = [T("pow", a / (n + 1), n + 1)]
        iadd(6, v, IFORMS[i % 3], [T("pow", a, n)], Fa,
             [("differentiated_instead", plusC([T("pow", a * n, n - 1)])),
              ("divided_by_old_power", plusC([T("pow", a / n, n + 1)])),
              ("c_missing", Fa)],
             [("add one to the power, divide by the new power", up(a, n, v)), ("tidy up", tex(Fa, v))],
             ["int_axn"], "power_kept")


def stage7():
    # Fractions: a / v^n, n = 2..4, as a power a v^-n.
    for i, (v, a, n) in enumerate([("x", 5, 2), ("r", 8, 3), ("t", 9, 4), ("x", 2, 3), ("z", 3, 4), ("t", -4, 2)]):
        a, p = F(a), F(-n)
        q = [T("pow", a, p)]
        Fa = [T("pow", a / (p + 1), p + 1)]
        iadd(7, v, IFORMS[i % 3], q, Fa,
             [("int_sign_lost", plusC([T("pow", -a / (p + 1), p + 1)])),
              ("power_taken_off", plusC([T("pow", a / (p - 1), p - 1)])),
              ("c_missing", Fa)],
             [("rewrite as a power", rf"\int {tex(q, v)}\,d{v}"),
              ("add one to the power, divide by the new power", up(a, p, v)), ("tidy up", tex(Fa, v))],
             ["int_axn"], "power_kept", back=True)
    # Roots: c times the k-th root of v^m, as a power c v^(m/k). (r, 1, 3, 2) is the paper's own type.
    for i, (v, c, m, k) in enumerate([("r", 1, 3, 2), ("x", 1, 1, 2), ("t", 3, 1, 2), ("x", 5, 3, 2), ("z", 1, 1, 3),
                                      ("r", 4, 1, 3)]):
        c, p = F(c), F(m, k)
        q = [T("pow", c, p)]
        Fa = [T("pow", c / (p + 1), p + 1)]
        u = 1 / p   # root_upside_down: the root read as v^(k/m), then integrated correctly
        iadd(7, v, IFORMS[(i + 1) % 3], q, Fa,
             [("root_upside_down", plusC([T("pow", c / (u + 1), u + 1)])),
              ("power_taken_off", plusC([T("pow", c / (p - 1), p - 1)])),
              ("c_missing", Fa)],
             [("root to a power: its number on the bottom", rf"\int {tex(q, v)}\,d{v}"),
              ("add one to the power, divide by the new power", up(c, p, v)), ("tidy up", tex(Fa, v))],
             ["int_axn"], "power_kept", back=True)


def stage8():
    # Nine with a whole number in the power, the paper's own type, then three with a fraction (Jon, 8 Dec 11:34).
    # a stays between 1/4 and 4: f and its integral differ in height by exactly a factor of a (READABLE).
    for i, (v, c, a) in enumerate([("x", 1, 3), ("t", 6, 3), ("z", 4, 2), ("x", 3, 2), ("t", 1, 4), ("r", 8, 4),
                                   ("t", 12, 4), ("x", 9, 3), ("t", -6, 2),
                                   ("x", 1, F(1, 2)), ("z", 3, F(3, 2)), ("r", 2, F(1, 3))]):
        c, a = F(c), F(a)
        Fa = [T("exp", c / a, a)]
        E = rf"e^{{{ang(a, v)}}}"
        sign = "-" if c < 0 else ""
        first = sign + r"\dfrac{%s}{%s}%s" % (frac_tex(abs(c)), frac_tex(a), E)
        why = ("divide by the %s; the power stays" % fs(a)) if a.denominator == 1 else \
              ("dividing by %s is multiplying by %s; the power stays" % (fs(a), fs(1 / a)))
        iadd(8, v, IFORMS[i % 3], [T("exp", c, a)], Fa,
             [("differentiated_instead", plusC([T("exp", c * a, a)])),
              ("a_not_divided", plusC([T("exp", c, a)])),
              ("c_missing", Fa)],
             [(why, first), ("tidy up", tex(Fa, v))],
             ["int_exp"], "a_forgotten")


def stage9():
    # q v^n + p v (+ k), descending powers (Jon, 27 Nov 2026, 21:47). A number on its own integrates to k v.
    for i, (v, q, n, p, k) in enumerate([("x", 3, 2, 4, None), ("t", 4, 3, 6, None), ("x", 6, 2, 2, 5),
                                         ("r", 8, 3, 10, None), ("t", 9, 2, 4, -3), ("x", 5, 4, 6, 2),
                                         ("z", 12, 3, 8, None), ("t", 3, 2, -2, 7), ("x", 10, 4, 4, None),
                                         ("r", 6, 2, 8, -1), ("t", 4, 3, 2, 6), ("x", 9, 2, -6, 4)]):
        q, n, p = F(q), F(n), F(p)
        qt = [T("pow", q, n), T("pow", p, 1)] + ([T("const", k)] if k is not None else [])
        Fa = [T("pow", q / (n + 1), n + 1), T("pow", p / 2, 2)] + ([T("pow", k, 1)] if k is not None else [])
        wrong_div = [T("pow", q / n, n + 1), T("pow", p, 2)] + ([T("pow", k, 1)] if k is not None else [])
        decoys = [("c_missing", Fa), ("divided_by_old_power", plusC(wrong_div))]
        if k is not None:
            decoys.append(("constant_lost", plusC(Fa[:2])))
        else:
            decoys.append(("differentiated_instead", plusC([T("pow", q * n, n - 1), T("const", p)])))
        first = up(q, n, v) + up(p, 1, v, lead=False) + ("" if k is None else term_tex(T("pow", k, 1), v, False))
        iadd(9, v, IFORMS[i % 3], qt, Fa, decoys,
             [("each term on its own" + ("; a number on its own gets the letter" if k is not None else ""), first),
              ("tidy up", tex(Fa, v))],
             ["int_axn", "int_k"] if k is not None else ["int_axn"], "power_kept")


# The start screen (Jon, 27 Nov 2026, 18:48-18:50): two pens draw f and f' together, always at the same x, so f''s pen
# crests a hill exactly as f''s pen crosses the axis; three pairs in turn, looping, each left to settle before the next;
# each pair's equations written in as its pens finish. None of them may be a question in the game (checked below).
# Each passes READABLE on its own window. Terms as the bank's.
START_SHOW = [
    {"q": [T("pow", 1, 3), T("pow", -3, 1)], "d": [T("pow", 3, 2), T("const", -3)], "x": [-2.2, 2.2]},
    {"q": [T("pow", F(1, 4), 4), T("pow", -2, 2)], "d": [T("pow", 1, 3), T("pow", -4, 1)], "x": [-3.0, 3.0]},
    {"q": [T("pow", F(1, 5), 5), T("pow", F(-4, 3), 3), T("pow", 3, 1)], "d": [T("pow", 1, 4), T("pow", -4, 2), T("const", 3)],
     "x": [-2.2, 2.2]},
]


def start_show():
    out = []
    for p in START_SHOW:
        lo, hi = p["x"]
        xs = [lo + (hi - lo) * i / SAMPLES for i in range(SAMPLES + 1)]
        f = [value(p["q"], x) for x in xs]
        g = [value(p["d"], x) for x in xs]
        ys = f + g + [0.0]
        pad = 0.08 * (max(ys) - min(ys))
        ylo, yhi = nice_out(min(ys) - pad, max(ys) + pad)
        out.append({"q": p["q"], "d": p["d"], "qtex": tex(p["q"], "x"), "dtex": tex(p["d"], "x"),
                    "graph": {"x": [lo, hi], "y": [ylo, yhi], "ticks": "num"}})
    return out


def check_start(bank_items):
    for p in start_show():
        lo, hi = p["graph"]["x"]
        xs = [lo + (hi - lo) * i / SAMPLES for i in range(SAMPLES + 1)]
        mf = max(abs(value(p["q"], x)) for x in xs)
        mg = max(abs(value(p["d"], x)) for x in xs)
        assert max(mf / mg, mg / mf) <= READABLE, p["qtex"]
        for x in POINTS:   # p["d"] is the derivative of p["q"]
            h = 1e-6
            assert abs((value(p["q"], x + h) - value(p["q"], x - h)) / (2 * h) - value(p["d"], x)) < 1e-4 * max(1, abs(value(p["d"], x)))
        for it in bank_items:  # never a question in the game, in any letter (Jon, 18:50)
            assert max(abs(value(p["q"], x) - value(it["q"], x)) for x in POINTS) > 1e-6, (p["qtex"], it["id"])
    return True


# Which stages each named error may appear in: a key's feedback line is written for these stages only.
# Phase 2 (8 Dec 2026): a key's line must be true in every stage listed. Integration's slips get keys of their own where
# a Phase 1 line would say the wrong thing (power_taken_off, int_sign_lost, a_not_divided). The check's keys are here
# too: c_kept, and power_kept and a_forgotten, whose Phase 1 lines are true of differentiating an answer back.
ERR_STAGES = {
    "power_kept": {1, 2, 5, 6, 7, 9}, "coeff_lost": {1, 5}, "new_power_used": {1}, "kept_variable": {1, 5}, "treated_as_constant": {1},
    "sign_lost": {2}, "power_wrong_way": {2}, "bottom_differentiated": {2}, "root_upside_down": {2, 7},
    "a_forgotten": {3, 4, 8}, "sign_slip": {3}, "a_dropped_from_angle": {3},
    "integrated_instead": {4}, "power_rule_used": {4}, "a_kept": {4}, "a_divided": {4}, "ln_flipped": {4},
    "constant_kept": {5},
    "c_missing": {6, 7, 8, 9}, "c_kept": {6, 7, 8, 9}, "differentiated_instead": {6, 8, 9}, "divided_by_old_power": {6, 9},
    "int_sign_lost": {7}, "power_taken_off": {7}, "a_not_divided": {8}, "constant_lost": {9},
}
ROWS = ["x", "axn", "sin", "cos", "exp", "ln", "int_axn", "int_exp", "int_k"]


def bank():
    items.clear()
    stage1(); stage2(); stage3(); stage4(); stage5()
    stage6(); stage7(); stage8(); stage9()
    return list(items)


# ------------------------------------------------------------------------------------------------ checks
def has_C(terms):
    return any(t[0] == "C" for t in terms)


def check(bank_items):
    from collections import Counter
    assert Counter(i["stage"] for i in bank_items) == {s: 12 for s in range(1, 10)}
    assert len({i["id"] for i in bank_items}) == 108 and len({i["prompt"] for i in bank_items}) == 108
    for it in bank_items:
        integ = it["stage"] >= 6
        opts = [it["answer"]] + it["decoys"]
        assert len(it["decoys"]) == 3 and len({o["tex"] for o in opts}) == 4, it["id"]
        h = 1e-6
        for x in POINTS:
            if integ:   # the answer differentiates to the question (+ C is 0 here)
                d = (value(it["answer"]["terms"], x + h) - value(it["answer"]["terms"], x - h)) / (2 * h)
                want = value(it["q"], x)
            else:       # the question differentiates to the answer
                d = (value(it["q"], x + h) - value(it["q"], x - h)) / (2 * h)
                want = value(it["answer"]["terms"], x)
            assert abs(d - want) < 1e-4 * max(1, abs(want)), (it["id"], x)
        for i in range(4):
            for j in range(i + 1, 4):
                gap = max(abs(value(opts[i]["terms"], x) - value(opts[j]["terms"], x)) for x in POINTS)
                # integration: c_missing equals the answer in value and differs from it by + C alone
                assert gap > 1e-3 or (integ and has_C(opts[i]["terms"]) != has_C(opts[j]["terms"])), \
                    (it["id"], opts[i]["tex"], opts[j]["tex"])
        for d in it["decoys"]:
            assert it["stage"] in ERR_STAGES[d["err"]], (it["id"], d["err"])
        if integ:
            assert has_C(it["answer"]["terms"]) and it["answer"]["terms"][-1] == ["C"], it["id"]
            lacking = [d["err"] for d in it["decoys"] if not has_C(d["terms"])]
            assert lacking == ["c_missing"], (it["id"], lacking)
            for d in it["decoys"]:
                assert not has_C(d["terms"]) or d["terms"][-1] == ["C"], (it["id"], d["err"])
            ck = it["check"]
            assert [o["key"] for o in ck][:2] == ["right", "c_kept"] and len(ck) == 3, it["id"]
            assert ck[0]["tex"] == it["qtex"] and ck[0]["terms"] == it["q"], it["id"]
            for o in ck[1:]:
                assert it["stage"] in ERR_STAGES[o["key"]], (it["id"], o["key"])
            assert len({o["tex"] for o in ck}) == 3, it["id"]
            gap = max(abs(value(ck[0]["terms"], x) - value(ck[2]["terms"], x)) for x in POINTS)
            assert gap > 1e-3, (it["id"], ck[2]["tex"])
        else:
            assert "check" not in it and not has_C(it["answer"]["terms"]), it["id"]
        assert it["working"][-1]["rhs"] == it["answer"]["tex"], it["id"]
        assert it["rows"] and set(it["rows"]) <= set(ROWS)
        assert readable(it) <= READABLE + 1e-9, (it["id"], round(readable(it), 2))
        lo, hi = it["graph"]["x"]
        for x in (lo + (hi - lo) * i / SAMPLES for i in range(SAMPLES + 1)):
            for terms in (it["q"], it["answer"]["terms"]):
                yv = value(terms, x)
                assert math.isfinite(yv) and it["graph"]["y"][0] <= yv <= it["graph"]["y"][1], (it["id"], x)
    p1 = Counter(i["form"] for i in bank_items if i["stage"] <= 5)
    p2 = Counter(i["form"] for i in bank_items if i["stage"] >= 6)
    assert set(p1.values()) == {20} and set(p2.values()) == {16} and set(p2) == set(IFORMS), (p1, p2)
    return True


if __name__ == "__main__":
    b = bank()
    check(b)
    check_start(b)
    blob = "".join(json.dumps(i, separators=(",", ":"), ensure_ascii=False) + "\n" for i in b)
    print("total", len(b))
    print("sha256", hashlib.sha256(blob.encode("utf-8")).hexdigest())
    if "--out" in sys.argv:
        open(sys.argv[sys.argv.index("--out") + 1], "w", encoding="utf-8", newline="\n").write(blob)
    if "--show" in sys.argv:
        for i in b:
            print(i["id"], "|", i["prompt"], "|", i["answer"]["tex"], "|", [(d["err"], d["tex"]) for d in i["decoys"]])
            for w in i["working"]:
                print("     ", w)
