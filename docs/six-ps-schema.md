# The 6 P's: question bank schema (schema 1)

The shape of every question The 6 P's player asks (contract SIX-PS-PLAYER (a), Project Claude's schema of 25 Oct
2026, given in full). The home lane writes the banks to it; the player (`the-6-ps/index.html`) renders and marks any
question in it and knows nothing about topics, so adding a topic is a bank file and never a page change.

Notes marked **Recorded:** are Code Claude's: the maths renderer (the schema asked for the repo's convention to be
recorded) and SR-3 (a standing ruling the schema refers to). **Marking through `MaffsAnswer`** (below) is Jon's ruling
of 25 Oct 2026, which brought the schema into line with canon §7.1.2, §7.1.3, SR-2 and SR-3: the optional `dp`, money
at two decimal places, and `MaffsAnswer`'s reading of a typed number replace what the schema first said.

## Bank file

`schools/assets/six-ps/<topic-id>.json`:

```json
{"topic": "<topic-id>", "schema": 1, "questions": [ ... ]}
```

## Question fields

- **id**: `"<topic-id>-<source hash, 8 hex>"`. Stable: the same source item always gives the same id, so the
  device's "seen recently" list survives regeneration.
- **topic**: the topic id from `schools/assets/exam-topics-ocr-foundation.json`.
- **source**: `{"game": "<slug>", "ref": "<where in the game>"}`, where `ref` is a variable path and index (e.g.
  `QUESTIONS.ks3[12]`) or `generator:<function>:<seed>`. Provenance, not a paper reference.
- **band**: integer 1 to 5, the grade the question is pitched at. (The topic file's `"2-5"` ranges are per topic;
  each question gets one integer.)
- **calc**: `true`, `false` or `"optional"`. Shown as "Calculator", "Non-calculator" or "Calculator optional". `"optional"` (contract
  PIE-CHARTS-BANK, Jon, 26 Oct 2026) is for a question either tool suits; it is the first value that is not a boolean, and the
  player reads a boolean exactly as before.
- **try_without** (optional): `true`, and only with `calc: "optional"`: the player adds "Try it with pen and paper" (Jon's wording,
  28 Oct 2026; it was "Try without a calculator") under the tag. A bank sets it where every step is a standard Foundation non-calculator
  method with a few lines of working (the rule is in each bank's header), and leaves it out otherwise; absent means no prompt.
- **stem**: plain text; maths inside `\( ... \)`. No HTML. "Not drawn accurately" goes in the stem where the paper
  would say it.
- **diagram**: `null`, or a self-contained inline SVG string: no external references, colours via `currentColor`
  or theme tokens, a `viewBox`, labels as text.
- **format**: one of `number`, `money`, `fraction`, `ratio`, `coordinates`, `choice`, `number_unit`, `pair`, `standard_form`
  (the last two added by contract SIX-PS-PLAYER-FIXES, Jon, 27 Oct 2026).
- **answer**: shape by format (below).
- **accept**: by format (below). Absent means the format's default.
- **unit**: `number` only, optional: a label shown after the box (e.g. `"cm²"`). Not marked.
- **units**: `number_unit` only: 3 or 4 unit labels shown as buttons; the answer's unit is one of them.
- **options**: `choice` only: exactly 4 of `{"val": "a"|"b"|"c"|"d", "label": "<text, \( \) allowed>"}`. `val` is
  the `dataset.val` key; labels must be distinct.
- **worked**: array of 0 to 5 strings, one line each (`\( \)` allowed). Empty only for items on the missing-worked
  list; the player then shows the answer alone.
- **slip**: array (may be empty) of `{"answer": <same shape as answer>, "line": "<what mistake gives this>"}`.

**Recorded (the maths renderer):** the repo's convention uses the same delimiter. Every string with `\( ... \)`
(`stem`, `options[].label`, `worked[]`, `slip[].line`) is rendered by `MaffsText.html()`
(`schools/assets/mathtext.js`), not KaTeX auto-render: it HTML-escapes the prose (so "no HTML" holds even if a bank
breaks it), renders each maths segment through KaTeX inline with `throwOnError: false`, and keeps touching
punctuation on the maths segment's line. A string with no `\( \)` is plain text. **Never `$...$`:** `$` is a literal
in this platform's prose (currency).

## Answer shapes and marking

By value, never by string.

| format | answer | accept |
|---|---|---|
| `number` | `{"value": 12.5}`, or `{"value": 12.5, "dp": 1}` when the stem states a rounding | `{"rule": "exact"}` (default: numerically equal) or `{"rule": "range", "lo": 12, "hi": 13}` (inclusive). Rounding instructions are stated in the stem and the stored value is already rounded; a student's 2.5 equals a stored 2.50. **`dp`** (integer, 0 or more; Jon, 25 Oct 2026) is the decimal places the stem asks for: with it the answer is marked by `MaffsAnswer.decimal(raw, value, dp)`, so a value that rounds to the key without equalling it (2.47 for 2.5 at 1 d.p.) gets SR-3's format message; without it, by `MaffsAnswer.exact(raw, value)`. `dp` is never given with `range`. |
| `money` | `{"pence": 350}` | Exact only, by `MaffsAnswer.money(raw, pence / 100)` (canon §7.1.3, SR-2). Input in pounds, "£" optional. Pence are written to exactly 2 d.p.: 3.50 is correct, **3.5 gets the format message** (Jon, 25 Oct 2026: SR-2, replacing the schema's "3.5 and 3.50 both equal 350p"). A whole number of pounds needs no .00 (3 and 3.00 for 300p). |
| `fraction` | `{"n": 3, "d": 4}`, or with a whole part `{"w": 1, "n": 1, "d": 4}`; sign on `n` (or `w`) | `{"rule": "equivalent"}` (default: any equal value, either form) or `{"rule": "simplest"}` (equal value AND lowest terms, in the form asked: mixed if the answer has `w`). Typed in a box for the top and one for the bottom, with a box for the whole number only when the answer has `w` (How Many Parts?'s pattern: the phone keypad has no "/"), joined into one string ("3/4", "1 1/4", "-3/4") and marked by `MaffsAnswer.fractionForm` (form `mixed` if the answer has `w`, else `simplest`): under `equivalent` its `format` (equal value, other form) counts as correct. |
| `ratio` | `{"parts": [2, 3]}` (2 or 3 parts, order matters) | `"equivalent"` (default: same proportions) or `"simplest"` (same proportions AND no common factor). One box a part, each read by `MaffsAnswer.parse`. |
| `coordinates` | `{"x": -2, "y": 5}` | Exact: each box by `MaffsAnswer.exact`. |
| `choice` | `{"val": "b"}` | Marked by `dataset.val`. |
| `pair` | `{"x": -1, "y": 1}`, or `{"x": 2, "y": -3, "labels": ["m", "c"]}` | Two labelled boxes, "x =" and "y =" (simultaneous equations). The answer may carry `"labels"`: exactly two distinct non-empty strings of letters, at most 12 characters each, shown as "<label> =" (so `["m", "c"]` draws "m =" and "c ="); without it the labels are "x" and "y". The values stay under `"x"` and `"y"` (the first and second box) whatever the labels, so no existing bank changes (PAIR-LABELS, 6 Dec 2026). Exact: each box by `MaffsAnswer.exact`, both right. The answer may also carry `"fractions": true` (PAIR-FRACTIONS, 7 Dec 2026): then each value under `"x"` and `"y"`, the key's and each slip's, is a whole number or `{"n": n, "d": d}` (`d` > 1, lowest terms, sign on `n`), as in `{"x": 2, "y": 1, "labels": ["m", "c"], "fractions": true}` with a slip `{"x": {"n": 1, "d": 2}, "y": 1}`. Each box is then the shared one-box fraction input (`MaffsFractionInput`, signed and `bottomOptional`): one box until "/" splits it into top over bottom, "−" for a negative, and the keypad's "/" key. Each box is read by `MaffsAnswer.fraction` and is right when it equals its value by value (2/4 equals 1/2, 4/2 equals 2); a slip matches by value the same way; a box that is empty or not a number or fraction is unreadable. The shown answer writes a fraction as `\frac`. Without it, values are numbers, marked as above. |
| `standard_form` | `{"m": 4.5, "e": 4}`: the key is itself in standard form, `1 <= abs(m) < 10` and `e` a whole number | Two boxes, "[ ] × 10^[ ]". Right when the value is equal to the key's **and** the first number is at least 1 and under 10. The same value in another form (45 × 10^3, 0.45 × 10^5) is never marked: SR-3's format message ("Right value, but not in standard form: the first number must be at least 1 and less than 10.") and the student writes it again. A different value is wrong. A box that is empty, not a number, or an exponent that is not a whole number is unreadable. |
| `number_unit` | `{"value": 40, "unit": "km/h"}`, `dp` as for `number` | Both must match (value by the `number` rule above). No unit picked: a prompt to pick one, not a mark. |

**Equal but not in the form asked** (a `fraction` or `ratio` under `"simplest"` that has the right value but is not
in lowest terms, or not in the form asked) gets SR-3's format message, not the "wrong answer" feedback.

**A `range` is a reading band** (canon §7.1.2): it never reaches a named wrong answer. Its half-width, the larger
of `value - lo` and `hi - value`, is less than half the gap from `value` to every numeric `slip` answer; the player
drops a question that breaks this, and `value` lies in the range.

**Recorded (SR-3, canon §0.3):** the schema as given says such an answer is "marked wrong with SR-3's format
message". SR-3 says a right value in the wrong form "is never marked right or wrong: no score, no penalty, no
event". The player follows SR-3: the format message shows, nothing is marked or logged, and the student answers
again. Jon's ruling overrides this if he means otherwise.

## Input parsing

Every typed box is read by `MaffsAnswer` (`schools/assets/answer.js`; canon §7.1.3: no game marks a typed number with
its own code). Spaces round the answer are trimmed; a leading "£" is optional on money. **Thousands commas
(`1,200`) and the Unicode minus `−` are unreadable**, as `MaffsAnswer` reads them everywhere on the site (Jon, 25 Oct
2026, replacing the schema's "strip thousands commas; accept −"; the phone keypad types neither). An unreadable
answer gets `MaffsAnswer.message('unreadable', ...)` ("Type just the number, e.g. 12.34", or its fraction wording)
and is not marked.

## Typed answers instead of multiple choice (contract SIX-PS-PLAYER-FIXES (h), Jon, 27 Oct 2026)

A question whose answer a student can write is a typed question, not a choice: a guess on four options scores 25% and the exam asks for a
written answer. `scripts/gen-six-ps.py` converts a game's multiple choice to a typed answer by one rule, after the topic's builder has run
(`to_typed`; never by hand, and the source game is untouched): the id, stem, diagram, band and working stay; the options go; the key's value
is the typed answer (an exact recompute checks the two are equal); a distractor that had a slip line becomes a slip matched by value, and one
without is dropped. The topics: metric-units (`number`, the unit shown beside the box), averages (`number`), trigonometry (`number` with the `dp`
the question states), fraction-operations (`fraction`, `equivalent` unless the question asks for simplest form), coordinates (`coordinates`),
simultaneous (`pair`), standard-form (`standard_form`, and `number` where the question asks for an ordinary number). Multiple choice stays for
algebra answers (Jon, 25 Oct 2026), probability words and statements, ordering, "can you tell" questions, column vectors, a mode with two
values and "which of these is larger / equal" selections.

## Slips

After a wrong answer, compare it with each slip's `answer` by the same rule that marks the question; on a match show
that slip's `line`, then the worked solution.

## `likelihood`: the probability a word comes from (contract SIX-PS-REVIEW-FIXES, Jon, 27 Oct 2026)

A "which word best describes how likely this is" question stores `likelihood: {n, d}`, the probability its answer word comes from, and the
word must match that probability's band: 0 impossible, below 1/2 unlikely, 1/2 even chance, above 1/2 likely, 1 certain. Every such event is
one whose probability can be calculated (dice, coins, cards, months and days of the week), never weather, sport, season, place or opinion.
The field is read by `scripts/six_ps_rules.py` (rule g); the page ignores it.

## The review rules (`scripts/six_ps_rules.py`, run over every bank by `gen-six-ps.py --check`)

An independent review of 1,805 questions (27 Oct 2026) found every stored answer correct and eight kinds of fault around them. Each is a rule,
with a planted case that must be caught: (a) no choice has two options of equal value; (b) an accept rule "simplest" says "simplest form" in the
stem; (c) a slip is stored at the full-precision value of its misconception (a question that states a rounding stores it to that rounding);
(d) the last worked line states the stored answer; (e) no raw backslash or escape outside maths; (f) a diagram whose working uses a right angle
marks it (or the stem says it); (g) the likelihood rule above; (h) words are never typeset inside KaTeX: maths only, so a `\text{}` holds a unit or
a single label, and `P( )` holds a short event (`P(red)`), never a situation. The mechanical cases are fixed for every bank by
`apply_review_fixes` in `gen-six-ps.py`, after the builders run; nothing is edited by hand.
