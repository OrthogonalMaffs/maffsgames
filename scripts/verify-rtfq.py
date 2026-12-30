#!/usr/bin/env python3
# ci-line: RTFQ (every right and misread answer of the 192 items worked out again from the printed question; fault plants) |
# ci-deps: schools/assets/rtfq-gen.js
"""RTFQ: Read The Full Question, the bank (docs/history/contracts/2026-12-29-rtfq.md, PR 1; 29 Dec 2026).

The bank is loaded from schools/assets/rtfq-gen.js in Chromium and checked here with separate code: each right and
misread answer is worked out from the numbers PRINTED in the question, never from the generator's variables.

  every stage   48 items, no question twice, a line for the slip and one of reason, no broken grammar
  stages 1, 2   16 templates, 3 items each; Stage 2's numbers differ from Stage 1's
  stage 3       12 slips, 4 items each, 3 or 4 lines; the line marked wrong is the first false one, every later line
                follows from it, and the fix is true
  stage 4       8 templates, 6 items each
  phrases       3 to 5 in Stage 1, at least 4 elsewhere; the trap is one of them and appears once in its question
  workings      every sum in the right method and the student's lines is arithmetically true; the method ends on the
                answer, the student's on the misread answer
  runs          8 items, easiest first, no two of one template, no name twice, no placeholder left

The plants at the end each break one item and require a failure.
"""
import copy
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GEN = os.path.join(ROOT, "schools", "assets", "rtfq-gen.js")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common  # noqa: E402,F401  every browser gets the pinned KaTeX and cannot reach its CDN

SEEDS = range(1, 401)


def load():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.add_script_tag(path=GEN)
        banks = page.evaluate("() => [1,2,3,4].map(s => MaffsRTFQ.bank(s))")
        runs = page.evaluate("(seeds) => [1,2,3,4].map(s => seeds.map(n => MaffsRTFQ.session(s, n)))", list(SEEDS))
        lines = page.evaluate("() => MaffsRTFQ.LINES")
        browser.close()
    return banks, runs, lines


# RTFQ-FRIDAY: the lines Jon approved, word for word (docs/queue/next.md, 30 Dec 2026).
FRIDAY = {
    'start': "I've read the title. How hard can it be?",
    'the': 'I think THE is the most important word here.',
    'and': "I've circled AND. Twice.",
    'of': "OF. It's always OF.",
    'stop': "I've circled the full stop. They did say read the FULL question.",
    'qmark': "I've circled the question mark. That's the bit they're asking.",
    'equals': "I've circled the equals sign. It looked lonely.",
    'lastline': "I only check the last line. It's nearest the pen.",
    'zero': 'Reading between the lines, I think we should multiply both sides by zero.',
    'gap': "Reading between the lines, there's a gap. I've left mine blank to match.",
    'horse': "Reading between the lines, I think it's the horse again.",
    'right1': 'You read ALL of it? There were loads of words.',
    'right2': "I'd have got that, if I'd read it.",
    'wrong1': "That's what I put. I'd worry about that.",
    'wrong2': 'I had my answer before I saw the question. Saves time.',
    'resAll': 'Every one right. Did you get a different question to me?',
    'resHalf': '"Some right, some wrong." I stopped reading after "some right".',
    'resUnder': "Try reading them again. I'm told it's different the second time.",
}


def plain(q):
    return q.replace("[[", "").replace("]]", "")


# ---------- a small evaluator: + - x / ( ) squared, halves, "p% of", pi, one variable x, implicit multiplication ----------
def evaluate(text, x=None):
    s = text.replace("−", "-").replace("×", "*").replace("÷", "/")
    s = re.sub(r"(\d+) h (\d+) min", lambda m: "(%s+%s/60)" % m.groups(), s)
    s = re.sub(r"(\d+(?:\.\d+)?)% of", r"(\1/100)*", s)
    tokens = re.findall(r"\d+(?:\.\d+)?|[-+*/()²½πx]|\S", s)
    pos = [0]

    def peek():
        return tokens[pos[0]] if pos[0] < len(tokens) else None

    def take():
        t = peek()
        pos[0] += 1
        return t

    def atom():
        t = take()
        if t == "(":
            v = expr()
            if take() != ")":
                raise ValueError(text)
        elif t == "½":
            v = F(1, 2)
        elif t == "π":
            v = F(str(math.pi))
        elif t == "x":
            if x is None:
                raise ValueError("x with no value: " + text)
            v = F(x)
        elif t and t[0].isdigit():
            v = F(t)
        else:
            raise ValueError("unreadable: " + text)
        while peek() == "²":
            take()
            v = v * v
        return v

    def unary():
        if peek() == "-":
            take()
            return -unary()
        return atom()

    def term():
        v = unary()
        while True:
            t = peek()
            if t == "*":
                take()
                v *= unary()
            elif t == "/":
                take()
                v /= unary()
            elif t is not None and (t in ("(", "x", "π", "½") or t[0].isdigit()):   # 3x, 2(x + 6), 100π
                v *= atom()
            else:
                return v

    def expr():
        v = term()
        while peek() in ("+", "-"):
            if take() == "+":
                v += term()
            else:
                v -= term()
        return v

    v = expr()
    if pos[0] != len(tokens):
        raise ValueError("unread tail in: " + text)
    return v


def nums(text):
    return [F(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]


def one(pattern, text):
    found = re.findall(pattern, text)
    if len(found) != 1:
        raise ValueError("%r finds %d in %r" % (pattern, len(found), text))
    return found[0]


def pounds(text):
    return [F(n) for n in re.findall(r"£(\d+(?:\.\d+)?)", text)]


# ---------- right and misread answers, from the printed question ----------
def read_answers(t, q):
    """-> (right, misread) as lists of Fractions, or the pi coefficient for 'in terms of pi'."""
    n = nums(q)
    if t == "how-many-more":
        a, b = n
        return [abs(a - b)], [a + b]
    if t == "change":
        each = F(one(r"£(\d+(?:\.\d+)?) each", q))
        note = F(one(r"£(\d+) note", q))
        count = F(one(r"(?<![£.\d])(\d+)(?![.\d])", q))
        return [note - count * each], [count * each]
    if t == "there-and-back":
        dist = F(one(r"(\d+) (?:miles|km)", q))
        days = F(one(r"(\d+) days", q))
        return [2 * dist * days], [dist * days]
    if t == "perimeter":
        a, b = n
        return [2 * (a + b)], [a * b]
    if t == "fixed-charge":
        each = F(one(r"£(\d+) each", q))
        fee = [p for p in pounds(q) if "£%s each" % p not in q]
        fee = fee[0] if fee else each
        count = F(one(r"(?<![£\d])(\d+)(?!\d)", q))
        return [count * each + fee], [count * (each + fee)]
    if t == "each-twice":
        a, b, c = n
        return [a * b * c], [b * c]
    if t == "increase":
        price = pounds(q)[0]
        pc = F(one(r"(\d+)%", q))
        return [price * pc / 100], [price * (100 + pc) / 100]
    if t == "whole-ones":
        people, cap = n
        return [F(math.ceil(people / cap))], [F(math.floor(people / cap))]
    if t == "difference-ratio":
        total = pounds(q)[0]
        a, b = (int(v) for v in one(r"ratio (\d+) : (\d+)", q))
        return [total * (b - a) / (a + b)], [total * b / (a + b)]
    if t == "mixed-units":
        metres = F(one(r"(\d+) m\b", q))
        cm = F(one(r"(\d+) cm\b(?!²)", q))
        return [metres * 100 * cm], [metres * cm]
    if t == "not":
        a, b, c = n
        first = one(r"has \d+ (\w+)", q)
        if one(r"that it is not (\w+)\?", q) != first:
            raise ValueError("'not' names something other than the first kind: " + q)
        return [(b + c) / (a + b + c)], [a / (a + b + c)]
    if t == "fraction-left":
        a, b = (F(int(x), int(y)) for x, y in re.findall(r"(\d+)/(\d+)", q))
        return [1 - a - b], [a + b]
    if t == "simplest-form":
        a, b = n
        return [a / b], [a / b]
    if t == "significant-figures":
        d = Decimal(one(r"(0\.0\d+)", q))
        sig = d.quantize(Decimal(1).scaleb(d.adjusted() - 1), rounding=ROUND_HALF_UP)
        places = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return [F(sig)], [F(places)]
    if t == "diameter":
        d = [v for v in n if v != 3]        # "3 as an estimate for π"; a diameter is even
        if len(d) != 1:
            raise ValueError("one diameter expected: " + q)
        return [3 * (d[0] / 2) ** 2], [3 * d[0] ** 2]
    if t == "joins-later":
        count, mean, new = n
        return [(count * mean + new) / (count + 1)], [mean]
    if t == "original-price":
        now = pounds(q)[0]
        pc = F(one(r"(\d+)%", q))
        return [now * 100 / (100 - pc)], [now * (100 + pc) / 100]
    if t == "without-replacement":
        red, total = n
        return [red / total * (red - 1) / (total - 1)], [(red / total) ** 2]
    if t == "percentage-change":
        a, b = n
        return [abs(b - a) * 100 / a], [abs(b - a) * 100 / b]
    if t == "both-solutions":
        b, c = one(r"x² = (\d*)x \+ (\d+)", q)
        b, c = int(b or 1), int(c)
        roots = sorted((r for r in range(-200, 201) if r * r == b * r + c), reverse=True)
        return [F(r) for r in roots], [F(roots[0])]
    if t == "in-terms-of-pi":
        r = F(one(r"radius (\d+)", q))
        return [r * r], [F(Decimal(math.pi * int(r) ** 2).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))]
    if t == "bound":
        a, b = n
        return [(a + F(1, 2)) * (b + F(1, 2))], [a * b]
    if t == "coordinates":
        two = re.findall(r"y = (\d*)x(?: ([+−]) (\d+))?", q)
        if len(two) != 2:
            raise ValueError("two lines expected: " + q)
        (m1, s1, c1), (m2, s2, c2) = two
        m1, m2 = int(m1 or 1), int(m2 or 1)
        c1 = int(c1 or 0) * (-1 if s1 == "−" else 1)
        c2 = int(c2 or 0) * (-1 if s2 == "−" else 1)
        x = F(c2 - c1, m1 - m2)
        return [x, m1 * x + c1], [x]
    if t == "area-scale-factor":
        a, b = (int(v) for v in one(r"ratio (\d+) : (\d+)", q))
        small = F(one(r"has area (\d+)", q))
        return [small * b * b / (a * a)], [small * F(b, a)]
    raise ValueError("no rule for template " + t)


def value_of(text, kind):
    """An answer string as a Fraction (pi answers: the coefficient)."""
    s = text.replace("−", "-")
    if kind == "pi" and s.endswith("π"):
        s = s[:-1]
    return F(s)


def as_values(ans, kind):
    return [value_of(a, kind) for a in (ans if isinstance(ans, list) else [ans])]


# ---------- the sums in the worked lines ----------
def check_sums(line, answer_x, errors, where):
    """Every '=' line that is arithmetic (or an equation in x, true at answer_x) must hold."""
    rounded = "(to 1 decimal place)" in line
    s = line.replace(" (to 1 decimal place)", "")
    m = re.match(r"^(\d+) ÷ (\d+) = (\d+) remainder (\d+)$", s)
    if m:
        a, b, k, rest = map(int, m.groups())
        if not (a == b * k + rest and 0 <= rest < b):
            errors.append("%s: wrong division: %s" % (where, line))
        return
    s = re.sub(r"^(?:Probability|Fraction|Area) = ", "", s)
    s = re.sub(r"^x = -?\d+ works: ", "", s)
    if "=" not in s:
        return
    for part in s.split(" or "):
        chunks = [c.strip() for c in part.split("=")]
        if any(re.search(r"[A-Za-wyz]", c.replace("min", "").replace("of", "")) for c in chunks):
            continue   # a sentence, not a sum
        try:
            if " or " in s:      # "x = 9 or x = −3": each side names a solution
                continue
            values = [evaluate(c, answer_x) for c in chunks]
        except (ValueError, ZeroDivisionError) as e:
            errors.append("%s: cannot read the sum %r (%s)" % (where, line, e))
            continue
        tol = F(1, 20) if rounded else F(1, 10 ** 9)
        if any(abs(v - values[0]) > tol for v in values[1:]):
            errors.append("%s: the sum is false: %s" % (where, line))


# RTFQ-SUMS (Jon, 30 Dec 2026): the game tests reading, so no sum in a non-calculator stage may stop anyone.
def figures(n):
    return len(n.replace(".", "").strip("0"))


def hard_sums(line):
    """The multiplications of two numbers that both have two or more significant figures (unless both are 12 or less)
    and the divisions by a two-figure number above 12, as written on the line."""
    s = re.sub(r"[£,]", "", line)
    out = []
    for a, op, b in re.findall(r"(?<![\d.])(?=(\d+(?:\.\d+)?) ([×÷]) (\d+(?:\.\d+)?))", s):
        if op == "×" and figures(a) > 1 and figures(b) > 1 and max(F(a), F(b)) > 12:
            out.append("%s × %s" % (a, b))
        if op == "÷" and figures(b) > 1 and F(b) > 12:
            out.append("%s ÷ %s" % (a, b))
    return out


# ---------- stage 3 ----------
def slip_answer(t, q):
    if t in ("add-before-multiply", "negative-subtract", "adding-bottoms"):
        return evaluate(one(r"^Work out (.+)\.$", q))
    if t == "negative-square":
        e, v = one(r"^Work out (.+) when x = (−?\d+)\.$", q)
        return evaluate(e, value_of(v, "number"))
    if t in ("expand-first-only", "sign-when-moving"):
        left, right = one(r"^Solve (.+) = (.+)\.$", q)

        def f(x):
            return evaluate(left, x) - evaluate(right, x)
        return -f(0) / (f(1) - f(0))
    if t == "five-percent":
        pc = F(one(r"(\d+)%", q)) / 100
        p = pounds(q)[0]
        if "goes up" in q or "added" in q:
            return p * (1 + pc)
        if "reduced" in q:
            return p * (1 - pc)
        if q.startswith("Three friends"):
            return 3 * p * pc
        raise ValueError("no rule for " + q)
    if t == "triangle-half":
        n = [F(v) for v in re.findall(r"(\d+) (?:cm²|cm|m²|m)(?![A-Za-z²])", q)]
        money = pounds(q)
        if "two parts" in q:
            h, a, b = n[:3]
            area = F(1, 2) * (a + b) * h
            if money:
                return area * money[0]
            return 2 * area if "Two of these triangles" in q else area
        if "delivery" in q:
            base, h = n[:2]
            return F(1, 2) * base * h * money[0] + money[1]
        if q.startswith("Two triangles"):
            base, h, cut = n[0], n[1], F(one(r"area (\d+) cm²", q))
            return 2 * F(1, 2) * base * h - cut
        raise ValueError("no rule for " + q)
    if t == "mean-count":
        data = [F(v) for v in re.findall(r"\d+", one(r"mean of (\d+(?:, \d+)* and \d+)", q))]
        mean = sum(data) / len(data)
        if q.startswith("Work out how far"):
            return F(one(r"how far (\d+)", q)) - mean
        if "then add" in q:
            return mean + F(one(r"add (\d+)", q))
        if "take away" in q:
            return mean - F(one(r"take away (\d+)", q))
        raise ValueError("no rule for " + q)
    if t == "hours-and-minutes":
        h, m = (int(v) for v in one(r"(\d+) h (\d+) min", q))
        count = F(one(r"(?:shown|are) (\d+)", q))
        return (h + F(m, 60)) * count
    if t == "angles-360":
        if q.startswith("Two angles"):
            a, b = (F(v) for v in re.findall(r"(\d+)°", q))
            return 180 - a - b
        if "two equal angles" in q:
            return (180 - F(one(r"(\d+)°", q))) / 2
        if "angles of x, 2x and 3x" in q:
            return F(180, 6)
        return 180 - sum(F(v) for v in re.findall(r"(\d+)°", q))
    if t == "ratio-one-part":
        ratio = [int(v) for v in one(r"ratio (\d+(?: : \d+)+)", q).split(" : ")]
        total = pounds(q)[0] if "£" in q else F(one(r"Share (\d+)", q))
        part = total / sum(ratio)
        if "larger" in q:
            return part * max(ratio)
        if "smaller" in q:
            return part * min(ratio)
        return part * ratio[0]
    raise ValueError("no rule for slip %s: %s" % (t, q))


def line_holds(line, x):
    """Is this line true? Both sides of each "=" are worth the same, with the question's unknown equal to x. Also read:
    "30 min = 0.5 h" and "5% = 0.05"."""
    text = line.replace("°", "")
    m = re.fullmatch(r"(\d+) min = (\d+(?:\.\d+)?) h", text)
    if m:
        return F(int(m.group(1)), 60) == F(m.group(2))
    m = re.fullmatch(r"(\d+)% = (\d+(?:\.\d+)?)", text)
    if m:
        return F(int(m.group(1)), 100) == F(m.group(2))
    if text.count("=") != 1:
        raise ValueError("one '=' a line: " + line)
    left, right = text.split("=")
    return evaluate(left, x) == evaluate(right, x)


def result_of(line):
    return value_of(line.split("=")[-1].replace("°", "").strip(), "number")


def is_mistake(t, q, line, right):
    """Does this line make the mistake the item is about? Said here for each mistake, from the question, so that the
    bank's own numbering of the wrong line is checked and not believed. A "setup" mistake is a true sum that was the
    wrong one to do (24 ÷ 3 for four numbers), so truth alone cannot find it."""
    left = line.split("=")[0].strip()
    two = re.fullmatch(r"(\d+(?:\.\d+)?) ([+×÷]) (\d+(?:\.\d+)?)", left)
    a, op, b = (F(two.group(1)), two.group(2), F(two.group(3))) if two else (None, None, None)
    if t == "add-before-multiply":
        return op == "+" and re.search(r"\+ %s ×" % b, q) is not None
    if t == "mean-count" and op == "÷":
        return b != len(re.findall(r"\d+", one(r"mean of (\d+(?:, \d+)* and \d+)", q)))
    if t == "ratio-one-part" and op == "÷":
        return b != sum(int(v) for v in one(r"ratio (\d+(?: : \d+)+)", q).split(" : "))
    if t == "triangle-half" and op == "×":
        n = [F(v) for v in re.findall(r"(\d+) (?:cm|m)(?![A-Za-z²])", q)]
        base = n[1] + n[2] if "two parts" in q else n[0]
        height = n[0] if "two parts" in q else n[1]
        return {a, b} == {base, height}
    if t == "angles-360":
        return "360" in line
    if t == "five-percent" and op == "×":
        return b == 50 or (b == 5 and a == pounds(q)[0] / 10)
    return t not in ("add-before-multiply", "mean-count", "ratio-one-part", "triangle-half") and not line_holds(line, right)


def check_slip(it, errors):
    """RTFQ-PAPER rules 1 to 4 and 6: exactly one line is wrong, the rest are true or follow from it, the answer the
    student wrote is where the lines end, and the same working done properly from the wrong line reaches the right one."""
    where = it["key"]
    right = slip_answer(it["t"], it["q"])
    lines, w, fixed = it["lines"], it["wrong"], it["right"]
    if value_of(it["answer"], it["kind"]) != right:
        errors.append("%s: the answer is %s, the question gives %s" % (where, it["answer"], right))
    if not 3 <= len(lines) <= 5:
        errors.append("%s: %d lines, not 3 to 5" % (where, len(lines)))
    if not 0 <= w < len(lines) - 1:
        errors.append("%s: the wrong line needs a line of working after it" % where)
        return
    if any(plain(it["q"]).find(ln) >= 0 for ln in lines) or any(re.search(r"\([^()]*\(", ln) for ln in lines):
        errors.append("%s: a line repeats the question, or has nested brackets" % where)
    found = [i for i, ln in enumerate(lines) if is_mistake(it["t"], plain(it["q"]), ln, right)]
    if found[:1] != [w] or (it["t"] not in ("expand-first-only", "sign-when-moving") and found != [w]):
        errors.append("%s: the mistake is on line %s, the bank says %s" % (where, found, w))
    theirs = result_of(lines[-1])
    if value_of(it["misread"], "number") != theirs or theirs == right:
        errors.append("%s: the lines end on %s, the answer written is %s" % (where, theirs, it["misread"]))
    if theirs.denominator not in (1, 2, 4, 5, 7, 10, 20) or right.denominator > 20:
        errors.append("%s: an answer a student would have stopped at: %s" % (where, theirs))
    for i, ln in enumerate(lines):
        if i < w and not line_holds(ln, right):
            errors.append("%s: two wrong lines: %r is wrong as well" % (where, ln))
        if i > w and not line_holds(ln, theirs):
            errors.append("%s: two wrong lines: %r does not follow from the wrong one" % (where, ln))
    # the wrong line: not what the proper working writes there (a false sum, or a true sum that was the wrong one to do)
    if not fixed or lines[w] == fixed[0] or it["fix"] != fixed[0]:
        errors.append("%s: the fix is the wrong line, or is not where the proper working starts" % where)
        return
    for ln in fixed:
        if not line_holds(ln, right):
            errors.append("%s: the proper working has a false line %r" % (where, ln))
    if result_of(fixed[-1]) != right:
        errors.append("%s: the proper working ends on %s, not %s" % (where, result_of(fixed[-1]), right))


# ---------- one item, then the bank ----------
# The form each kind's answer is stored in: what the box for that kind can take (a number box has no "/").
FORMS = {"number": r"-?\d+(\.\d+)?", "money": r"-?\d+(\.\d\d)?", "fraction": r"-?\d+(/\d+)?",
         "simplest": r"-?\d+(/\d+)?", "pi": r"\d+(\.\d+)?π?", "roots": r"-?\d+(/\d+)?", "point": r"-?\d+(/\d+)?"}


def check_item(it, errors):
    where = it["key"]
    q = it["q"]
    text = plain(q)
    for value in (it["answer"] if isinstance(it["answer"], list) else [it["answer"]]):
        if not re.fullmatch(FORMS[it["kind"]], value):
            errors.append("%s: a %s answer the page cannot take: %s" % (where, it["kind"], value))
    if not it.get("says") or (it["stage"] != 3 and not it.get("why")):
        errors.append("%s: no line for the slip or no reason" % where)
    for s in [text] + [it["says"]]:
        if re.search(r"(?<![\d./+−-] )(?<![\d./])\b1 (?!h\b)[a-z]+s\b", s):
            errors.append("%s: '1' with a plural: %s" % (where, s))
        if re.search(r"\b[Aa] £?(?:8(?!\d{3})\d*|11|18)\b", s):
            errors.append("%s: 'a' before a number read with a vowel: %s" % (where, s))
        if "undefined" in s or "NaN" in s or "  " in s:
            errors.append("%s: broken text: %s" % (where, s))
    if it["stage"] <= 3:
        for field in ("working", "student", "lines", "right"):
            for ln in (it.get(field) or []) if isinstance(it.get(field), list) else []:
                for bad in hard_sums(ln):
                    errors.append("%s: a hard sum without a calculator: %s" % (where, bad))
    if it["stage"] == 3:
        check_slip(it, errors)
        return
    right, misread = read_answers(it["t"], text)
    if as_values(it["answer"], it["kind"]) != right:
        errors.append("%s: the answer is %s, the question gives %s" % (where, it["answer"], [str(v) for v in right]))
    if as_values(it["misread"], it["kind"]) != misread:
        errors.append("%s: the misread is %s, the question gives %s" % (where, it["misread"], [str(v) for v in misread]))
    if it["kind"] == "fraction" and not it["working"][-1].endswith(it["answer"]):
        errors.append("%s: the method ends %r, the answer shown is %s" % (where, it["working"][-1], it["answer"]))
    if it["t"] == "percentage-change":
        a, b = [int(v) for v in re.findall(r"\d+", text)][:2]
        if ("decrease" in text) != (a > b):
            errors.append("%s: a fall asks for the decrease, a rise for the change" % where)
    if it["kind"] == "simplest":
        top, bottom = (int(v) for v in it["answer"].split("/"))
        if math.gcd(top, bottom) != 1 or it["misread"] == it["answer"]:
            errors.append("%s: the simplest form item is not a change of form" % where)
    elif right == misread:
        errors.append("%s: the misread answer is the right one" % where)
    if it["kind"] == "roots" and len(right) != 2:
        errors.append("%s: two solutions expected" % where)
    if it["kind"] == "point" and len(right) != 2:
        errors.append("%s: a point has two coordinates" % where)
    phrases = re.findall(r"\[\[(.+?)\]\]", q)
    if phrases != it["phrases"]:
        errors.append("%s: the phrases do not match the question's marks" % where)
    low, high = (3, 5) if it["stage"] == 1 else (4, 6)
    if not low <= len(phrases) <= high or len(set(phrases)) != len(phrases):
        errors.append("%s: %d tappable phrases" % (where, len(phrases)))
    trap = it["trap"]
    if trap not in phrases or len(re.findall(r"(?<![\w.])%s(?![\w])" % re.escape(trap), text)) != 1:
        errors.append("%s: the trap %r is not a phrase that appears once" % (where, trap))
    if it["stage"] in (2, 4):
        ch = it["choices"]
        if len(ch) != 4 or len(set(ch)) != 4 or trap not in ch or not set(ch) <= set(phrases):
            errors.append("%s: the four choices are wrong: %s" % (where, ch))
    # the sums, and where each working ends
    x = right[0] if it["kind"] in ("roots", "point") else None
    for label, key, lines in (("method", it["answer"], it["working"]), ("student", it["misread"], it.get("student"))):
        if lines is None:
            continue
        for ln in lines:
            check_sums(ln, x, errors, "%s %s" % (where, label))
        ends = key if isinstance(key, list) else [key]
        tail = " ".join(lines[-2:]).replace("−", "-")
        for v in ends:
            shown = v.replace("−", "-")
            if it["kind"] == "money":
                ok = any(F(m) == F(shown) for m in re.findall(r"\d+(?:\.\d+)?", tail))
            elif it["kind"] == "fraction":   # marked by value, so 6/10 reaches 3/5
                ok = any(F(int(a), int(b)) == F(shown) for a, b in re.findall(r"(\d+)/(\d+)", tail))
            elif it["kind"] == "point" and label == "method":
                ok = shown in " ".join(lines)
            else:
                ok = shown in tail
            if not ok:
                errors.append("%s %s: the working does not end on %s" % (where, label, v))


def check(banks, runs=None):
    errors = []
    shape = {1: (16, 3), 2: (16, 3), 3: (12, 4), 4: (8, 6)}
    for stage, items in enumerate(banks, 1):
        templates, each = shape[stage]
        counts = {}
        for it in items:
            counts[it["t"]] = counts.get(it["t"], 0) + 1
            try:
                check_item(it, errors)
            except (ValueError, ZeroDivisionError, KeyError) as e:
                errors.append("%s: %s" % (it.get("key"), e))
        if len(items) != templates * each or len(counts) != templates or set(counts.values()) != {each}:
            errors.append("stage %d: %d items in %d templates, not %d x %d" % (stage, len(items), len(counts), templates, each))
        for field in ("key", "q"):
            seen = [it[field] for it in items]
            if len(set(seen)) != len(seen):
                errors.append("stage %d: a %s is used twice" % (stage, field))
    check_positions(banks[2], errors)
    one_nums = {(it["t"], tuple(nums(plain(it["q"])))) for it in banks[0]}
    for it in banks[1]:
        if (it["t"], tuple(nums(plain(it["q"])))) in one_nums:
            errors.append("%s: Stage 1's numbers used again" % it["key"])
    for stage, per_stage in enumerate(runs or [], 1):
        for n, run in enumerate(per_stage):
            names = [w for it in run for w in (it["who"], it["studentName"])]
            ranks = [it["rank"] for it in run]
            if len(run) != 8 or len({it["t"] for it in run}) != 8 or ranks != sorted(ranks) or len(set(names)) != 16:
                errors.append("stage %d, run %d: not 8 items, easiest first, one per template, names unique" % (stage, n))
                break
            left = [s for it in run for s in [it["q"], it.get("trap", "")] + it.get("phrases", []) if "{" in s]
            if left:
                errors.append("stage %d, run %d: a placeholder is left: %s" % (stage, n, left[0]))
                break
    return errors


def check_positions(bank, errors):
    """The wrong line is not always on the same line: varied within each mistake, and no place holds over half."""
    for t in sorted({it["t"] for it in bank}):
        if len({it["wrong"] for it in bank if it["t"] == t}) < 2:
            errors.append("s3 %s: the wrong line is always in the same place" % t)
    for w in {it["wrong"] for it in bank}:
        if sum(it["wrong"] == w for it in bank) > len(bank) / 2:
            errors.append("s3: line %d is the wrong one in more than half the items" % (w + 1))


def plants(banks):
    """Each breaks one thing in one item; the check must fail every time."""
    def find(stage, t, i=0):
        return [k for k, it in enumerate(banks[stage - 1]) if it["t"] == t][i]

    def planted(stage, k, change):
        b = copy.deepcopy(banks)
        change(b[stage - 1][k])
        return check(b)

    def replace_in(it, a, b):
        it["q"] = it["q"].replace(a, b)

    cases = [
        ("misread equal to right", 1, find(1, "how-many-more"), lambda it: it.update(misread=it["answer"])),
        ("a wrong answer", 2, find(2, "diameter"), lambda it: it.update(answer="1")),
        ("the trap phrase missing", 2, find(2, "there-and-back"), lambda it: replace_in(it, "[[each way]]", "")),
        ("a number changed in the question only", 1, find(1, "perimeter"),
         lambda it: it.update(q=re.sub(r"\d+", "99", it["q"], count=1))),
        ("a false sum in the method", 1, find(1, "each-twice"), lambda it: it["working"].__setitem__(0, "2 × 2 = 5")),
        ("a second wrong line, earlier", 3, find(3, "add-before-multiply", 1),
         lambda it: it["lines"].__setitem__(0, "2 + 4 = 7")),
        ("a later line that does not follow", 3, find(3, "expand-first-only"), lambda it: it["lines"].__setitem__(-1, "x = 7")),
        ("the wrong line numbered wrongly", 3, find(3, "mean-count"), lambda it: it.update(wrong=0)),
        ("the mistake on the last line", 3, find(3, "negative-subtract"),
         lambda it: it.update(lines=it["lines"][:2], right=it["right"][:1], misread="4")),
        ("proper working that does not reach the answer", 3, find(3, "five-percent"),
         lambda it: it["right"].__setitem__(-1, "240 + 12 = 250")),
        ("x² = bx + c answered with one box", 4, find(4, "both-solutions"), lambda it: it.update(answer=it["answer"][:1])),
        ("a choice from outside the question", 4, find(4, "bound"), lambda it: it["choices"].__setitem__(0, "a phrase")),
        ("a fraction stored as a number's answer", 3, find(3, "hours-and-minutes"),
         lambda it: it.update(answer="21/4")),
        ("a fall asking for the change", 4, find(4, "percentage-change", 2), lambda it: it.update(q=it["q"].replace("decrease", "change"))),
        ("a method left unsimplified", 1, find(1, "fraction-left"), lambda it: it["working"].__setitem__(-1, "1 = 9/999")),
        ("1 with a plural", 1, find(1, "change"), lambda it: it.update(says="Buy 1 notebooks")),
    ]
    missed = [name for name, stage, k, change in cases if not planted(stage, k, change)]
    k = find(2, "diameter")
    if not any("hard sum" in e for e in planted(2, k, lambda it: it["student"].__setitem__(0, "3 × 24 × 24 = 1728"))):
        missed.append("3 × 24 × 24 in a student's line")
    return len(cases) + 1, missed


def main():
    banks, runs, lines = load()
    errors = check(banks, runs)
    if lines != FRIDAY:
        errors.append("LINES is not the eighteen lines Jon approved (RTFQ-FRIDAY), word for word")
    for e in errors[:40]:
        print("  FAIL ", e)
    if errors:
        print("verify-rtfq: %d failure(s)" % len(errors))
        return 1
    count, missed = plants(banks)
    for name in missed:
        print("  FAIL  plant not caught:", name)
    if missed:
        return 1
    print("verify-rtfq: PASS. %d items checked, %d runs, %d of %d plants caught."
          % (sum(len(b) for b in banks), 4 * len(SEEDS), count, count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
