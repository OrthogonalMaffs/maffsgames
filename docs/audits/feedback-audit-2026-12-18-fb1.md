# Feedback audit (2026-12-18)

Made by `scripts/audit-feedback.py` (contract API-AUDITS 1). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's FAULT and UNCLEAR. **A FAULT is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-18-153123`. Nothing in any bank or page changes.

| Game | Sent | OK | Resolved | Fault | Unclear | Error | Not audited (no feedback or figure) |
|---|---|---|---|---|---|---|---|
| angle-ace | 0 | 0 | 0 | 0 | 0 | 0 | 85 |
| characteristic-quest | 26 | 26 | 0 | 0 | 0 | 0 | 0 |
| coordinate-geometry-dash | 80 | 80 | 0 | 0 | 0 | 0 | 0 |
| core-maths-paper1 | 32 | 31 | 1 | 0 | 0 | 0 | 4 |
| core-maths-paper2a | 35 | 35 | 0 | 0 | 0 | 0 | 1 |
| core-maths-paper2b | 36 | 36 | 0 | 0 | 0 | 0 | 0 |
| core-maths-paper2c | 36 | 34 | 1 | 1 | 0 | 0 | 0 |
| differentiation-duel | 98 | 98 | 0 | 0 | 0 | 0 | 8 |
| dimension-checker | 28 | 27 | 1 | 0 | 0 | 0 | 0 |
| eigenvalue-extractor | 25 | 25 | 0 | 0 | 0 | 0 | 0 |
| eigenvector-engine | 25 | 25 | 0 | 0 | 0 | 0 | 0 |
| fermi-lab | 100 | 88 | 10 | 2 | 0 | 0 | 0 |
| formula-plug-in | 50 | 50 | 0 | 0 | 0 | 0 | 0 |
| index-laws | 45 | 45 | 0 | 0 | 0 | 0 | 0 |
| integration-duel | 90 | 90 | 0 | 0 | 0 | 0 | 0 |
| its-just-base-60-bruv | 192 | 192 | 0 | 0 | 0 | 0 | 0 |
| linear-equation-solver | 141 | 141 | 0 | 0 | 0 | 0 | 0 |
| log-laws | 45 | 45 | 0 | 0 | 0 | 0 | 0 |
| maths-court | 45 | 36 | 9 | 0 | 0 | 0 | 0 |
| matrix-crunch | 53 | 53 | 0 | 0 | 0 | 0 | 0 |
| new-shapes | 240 | 240 | 0 | 0 | 0 | 0 | 0 |
| normal-navigator | 0 | 0 | 0 | 0 | 0 | 0 | 47 |
| probability-paradox | 38 | 37 | 0 | 1 | 0 | 0 | 0 |
| scale-factor-scaling | 54 | 54 | 0 | 0 | 0 | 0 | 0 |
| screening-room | 70 | 57 | 12 | 1 | 0 | 0 | 0 |
| sequence-solver | 154 | 154 | 0 | 0 | 0 | 0 | 0 |
| spot-the-muppet | 120 | 118 | 2 | 0 | 0 | 0 | 0 |
| terrible-advice | 50 | 50 | 0 | 0 | 0 | 0 | 0 |
| think-of-a-number | 50 | 50 | 0 | 0 | 0 | 0 | 0 |
| truth-buster | 60 | 59 | 0 | 1 | 0 | 0 | 0 |
| unit-converter | 64 | 64 | 0 | 0 | 0 | 0 | 0 |
| wrong-on-the-internet | 45 | 27 | 17 | 1 | 0 | 0 | 0 |

## Faults and unclear replies

### core-maths-paper2c: FAULT, level core, index 34 (bank array index)

**Question as sent:**

```
A population is modelled by \(P = 1200e^{0.04t}\). A student claims: "The doubling time is constant regardless of the starting population."

Is the student correct?
```

**Marked correct:** B) Yes — for exponential models, doubling time is constant

**Feedback shown:**

```
[working]
Both "Yes" answers are right. Doubling time \(T = \ln(2) \div k\) depends only on \(k\), not on \(C\) (the initial value), so it is constant. A doubling time exists only for growth, \(k > 0\), and here \(k = 0.04\), so "only when \(k > 0\)" is true too.
```

**Sonnet:** FAULT

The question has a single marked answer, B. The working says "Both 'Yes' answers are right", which conflicts with a single-answer question and with the marked answer.

Checking the maths: T = ln2/0.04 ≈ 17.3, which is independent of 1200. So the student is correct, and B is right.

Option D says "Yes — but only when k > 0". Doubling time does exist only for k > 0, since for k < 0 the quantity decays and there is a half-life instead. So D is arguably also true, which makes the question ambiguous. The wording "only when k > 0" is a true restriction on the existence of a doubling time. The feedback endorses both B and D as right, yet the game marks only B. That is an inconsistency between the feedback and the marked answer. A student who picks D is told it is right and then marked wrong.

There is also a fault in the question design. D is defensible, so the game's distinct-answer structure is undermined.

The working's claim that "both Yes answers are right" contradicts the marked answer (B alone).

FINAL: FAULT

**Opus:** FAULT

**FAULT**

My own working: for \(P = Ce^{kt}\), doubling needs \(e^{kT} = 2\), so \(T = \ln 2 / k\). This does not depend on \(C\). Here \(T = \ln 2 / 0.04 \approx 17.3\). The student's claim is true, so B is a reasonable answer.

**[working], first line:** "Both 'Yes' answers are right." This contradicts the game, which marks only B as correct. A student who picked D would be marked wrong while being told D is right.

**[working], last sentence:** "so 'only when \(k > 0\)' is true too." This repeats the endorsement of D. Either the feedback should explain why D is not the intended answer, or the question has two defensible correct options and needs rewording.

The formula and the reasoning that \(T\) depends only on \(k\) are correct. The fault is that the feedback is inconsistent with the single marked answer.

FINAL: FAULT

### fermi-lab: FAULT, level core, index 0 (bank array index)

**Question as sent:**

```
How many hours in total does a Year 10 class of 30 students spend getting ready for school in one week (5 days)?

Work it out in these steps:
1. Students in class (students). Hint: The question states 30 students.
2. Minutes to get ready per day (minutes). Hint: Think about shower, getting dressed, breakfast. About 45 minutes is typical.
3. School days per week (days). Hint: Monday to Friday.
4. Convert to hours (÷60) (hours). Hint: Divide total minutes by 60.
Give your final estimate as a single number.
```

**Marked correct:** 110

**Feedback shown:**

```
[answerNote]
30 × 45 × 5 = 6,750 minutes ÷ 60 = 112.5 hours, so about 110 hours. An estimate is a whole number, never a decimal.
```

**Sonnet:** FAULT

The calculation itself is correct: 30 × 45 = 1,350, and 1,350 × 5 = 6,750 minutes. Dividing by 60 gives 112.5 hours. Rounding that to 110 (to 2 significant figures) is reasonable for an estimate.

The fault is the last sentence: "An estimate is a whole number, never a decimal." This is false. Estimates can be decimals, and the game's own working has just produced 112.5 as an intermediate value. It also gives a misleading reason for the rounding. The real justification is that the 45-minute figure is only approximate, so the answer should be given to a sensible precision such as 1 or 2 significant figures.

A smaller issue is that 112.5 rounds to 110 only at 2 significant figures. The note does not say this, so "about 110" is left unexplained. Even so, the main fault is the false statement about decimals.

FINAL: FAULT

**Opus:** FAULT

**Working:** 30 × 45 × 5 = 6,750 minutes, and 6,750 ÷ 60 = 112.5 hours. Rounding to about 110 hours is a reasonable estimate, so the marked answer is acceptable and the arithmetic in the answerNote is correct.

**Fault, in the answerNote, second sentence:** "An estimate is a whole number, never a decimal." This is false as a general rule. Estimates can be decimals, for example 1.5 litres or 2.5 kg. It also does not explain the rounding used here. If the only rule were "make it a whole number", 112.5 would become 113 (or 112), not 110. The answer 110 comes from rounding to a sensible precision (2 significant figures, or the nearest 10), not from removing a decimal. The line teaches a false rule and does not match the step it is meant to justify.

FINAL: FAULT

### fermi-lab: FAULT, level gcse, index 9 (bank array index)

**Question as sent:**

```
How many football pitches could fit inside the area enclosed by the M25?

Work it out in these steps:
1. Area enclosed by the M25 (km²) (km²). Hint: The M25 is a rough circle 188 km round, so about 60 km across (188 ÷ π).
2. Football pitches per km² (pitches/km²). Hint: A standard pitch is about 100m × 70m = 7,000 m², and 1 km² = 1,000,000 m².
Give your final estimate as a single number.
```

**Marked correct:** 357,000

**Feedback shown:**

```
[answerNote]
The area inside the M25 is approximately 2,500 km². 1,000,000 m² ÷ 7,000 m² ≈ 143 pitches per km², and 2,500 × 143 ≈ 357,000 pitches.
```

**Sonnet:** FAULT

The M25 is about 188 km round, so its diameter is 188 ÷ π ≈ 59.8 km, or about 60 km as the hint says.

The radius is about 30 km, so the area is π × 30² ≈ 2,827 km². With the exact diameter, the radius is 29.9 km and the area is about 2,806 km². Either way it is about 2,800 km², not 2,500 km².

The quoted 2,500 km² could come from a square-ish estimate, but a circle of diameter 60 km gives about 2,830 km², and the hint implies a circle. The M25 encloses roughly 2,500 km² in reality, so 2,500 is a defensible real-world figure, but it does not follow from the hint's own 60 km diameter. The working gives no derivation for it.

Next, 1,000,000 ÷ 7,000 = 142.86, which is about 143 pitches per km². That is correct.

Then 2,500 × 143 = 357,500, which rounds to about 357,000 or 358,000. Using 142.86 gives 357,143. So 357,000 is acceptable as an approximation.

Using the hint's method (about 2,827 km²) would give about 404,000 pitches. The marked answer of 357,000 is therefore inconsistent with the step-1 hint. The feedback states 2,500 km² as the area without justification, and it does not follow from the hint's circle of diameter 60 km. This is a mismatch between the hint and the working, so the feedback is misleading for a student following the steps.

FINAL: FAULT

**Opus:** FAULT

**Fault: the area figure in the answerNote does not follow from the question's own hint.**

Working it myself: step 1's hint gives a diameter of about 60 km, so the radius is about 30 km. The area is then π × 30² ≈ 2,830 km². Using the 188 km circumference directly, 188² ÷ (4π) ≈ 2,810 km².

- **answerNote, first sentence:** "approximately 2,500 km²" does not follow from the hint. A student who follows the hint gets about 2,800 km². 2,500 is not a natural rounding of that (it would be 2,800 or 3,000), and no reason is given for it. The note therefore contradicts the hint's method.
- **answerNote, pitches per km²:** 1,000,000 ÷ 7,000 ≈ 143 is correct.
- **answerNote, final line and marked answer:** 2,500 × 143 = 357,500 ≈ 357,000 is correct arithmetic, but it rests on the unsupported 2,500 km². Following the stated steps gives about 2,830 × 143 ≈ 404,000 pitches, roughly 400,000. The marked answer of 357,000 is therefore inconsistent with the worked steps the question tells the student to use.

FINAL: FAULT

### probability-paradox: FAULT, level PARADOX_QUESTIONS, index 11 (bank array index)

**Question as sent:**

```
The Sleeping Beauty Problem. Sleeping Beauty is put to sleep on Sunday. A fair coin is flipped. If Heads, she's woken on Monday only. If Tails, she's woken on Monday AND Tuesday (with memory erased between). Each time she's woken, she's asked: what's your credence the coin landed Heads?

What should Sleeping Beauty answer?
```

**Marked correct:** 1/3 — she's woken more often on Tails

**Feedback shown:**

```
[steps]
Both 1/3 and 1/2 are accepted: the question is genuinely debated, and each answer counts something different
Thirders count wakings. There are three possible waking events: Monday-Heads, Monday-Tails, Tuesday-Tails
Each waking is equally likely from Beauty's point of view, and only 1 of the 3 is a Heads waking: P(Heads | I am awake) = 1/3
Halfers count experiments. The coin is fair, and Beauty knew she would be woken whatever happened, so waking tells her nothing new: P(Heads) = 1/2
The simulation counts wakings over 1,000 experiments, so it shows the thirders' 1/3; counted per experiment, Heads comes up half the time

[misconception]
This is genuinely debated in philosophy! 'Halfers' say 1/2 (the coin is fair), 'Thirders' say 1/3 (there are more Tails-wakings). Many probability theorists are Thirders.
```

**Sonnet:** FAULT

The marked answer is 1/3 (option A), and the question has a real philosophical dispute behind it. The feedback contradicts itself on which answers are acceptable.

**Steps, line 1:** "Both 1/3 and 1/2 are accepted" conflicts with the game marking only A as correct. A student who picks B is told it is wrong yet is also told it is accepted. This is an inconsistency between the feedback and the marking.

**Steps, last line:** It refers to "the simulation counts wakings over 1,000 experiments", but no simulation appears in the question. That is a reference to something the student never saw, which is misleading.

**Steps, thirder line:** "Each waking is equally likely from Beauty's point of view" is the thirder assumption, and it is presented reasonably as their argument. The calculation of 1/3 is fine.

**Misconception field:** This is acceptable as a description of the debate. It does not say which option is the named slip, but that is not false.

The main fault is that the feedback says both 1/3 and 1/2 are accepted while the game marks only 1/3 as correct. The reference to a simulation that the question does not mention is a second fault.

FINAL: FAULT

**Opus:** FAULT

**Working.** Thirders count wakings. Monday-Heads, Monday-Tails and Tuesday-Tails are equally likely awakenings, and one of the three is Heads, so 1/3. Halfers count experiments and say 1/2. The game marks only option A (1/3) as correct.

**Faults**

- **[steps] line 1** says "Both 1/3 and 1/2 are accepted". That contradicts the marked answer, which credits only A (1/3). A student who chose B (1/2) would be marked wrong and then told that 1/2 is accepted. The feedback and the marking cannot both be right. Either B should also be credited, or this line is false.
- **[steps] line 5** refers to "The simulation counts wakings over 1,000 experiments". The question mentions no simulation. This may be a game feature I cannot see, so I note it but it is not the main fault.

**Checked and correct**

- The thirder reasoning in steps lines 2–3 is a correct statement of that position.
- The halfer reasoning in step 4 is a correct statement of that position.
- The misconception text is accurate as a description of the debate. Its even-handed framing ("genuinely debated") also sits awkwardly with a single marked answer.

FINAL: FAULT

### screening-room: FAULT, level gcse, index 17 (bank array index)

**Question as sent:**

```
Email spam filter

Your email account receives 1,000 messages. 400 of them (40%) are actually spam. The spam filter correctly catches 92% of spam, but accidentally sends 3% of real emails to the spam folder.

Of the 386 positive results, what percentage are real? Calculate P(condition | positive).
Give your answer as a percentage to 1 decimal place (e.g. 12.5).
```

**Marked correct:** 95.3%

**Feedback shown:**

```
[explanation]
{pos} emails are flagged as spam. {tp} actually are spam.

[explanationText]
386 emails are flagged as spam. 368 actually are spam.

[answerText]
95.3%

[answerTex]
P = \tfrac{368}{386} = \tfrac{184}{193} \approx 95.3\%

[bayesTex]
P(C \mid +) = \dfrac{0.92 \times 0.4}{0.92 \times 0.4 + 0.03 \times 0.6} = \dfrac{368}{386} \approx 0.953
```

**Sonnet:** FAULT

Working the question: 400 spam × 0.92 = 368 true positives. 600 real × 0.03 = 18 false positives. Total positives = 386, which matches the question.

The question asks "what percentage are real?" but then says "Calculate P(condition | positive)". Here the condition is spam, so the answer is 368/386 = 95.3%. The wording "are real" is ambiguous. If "real" meant real emails, the answer would be 18/386 = 4.7%. The marked answer is 95.3%, which matches P(spam | positive). The phrase "what percentage are real" is therefore misleading, since 95.3% is the proportion that are actually spam, not real emails. This is a question wording fault, though it is arguably "real" in the sense of "real positives". The feedback itself says 368 are actually spam, which is consistent with the calculation but contradicts the question's "real" if "real" means non-spam.

Checking the feedback lines:
- The explanation field shows raw placeholders {pos} and {tp}, which would display as unfilled template text if it is the one shown. The explanationText field is the filled version, so this may be a template that gets substituted, and I do not count it as a fault.
- 184/193: 368/386 divides by 2 to give 184/193, which is correct. 184/193 = 0.9534, so 95.3% is correct.
- bayesTex: 0.92×0.4 = 0.368 and 0.03×0.6 = 0.018, giving a sum of 0.386. 0.368/0.386 = 0.953, which is correct.

The only issue is the question wording, "what percentage are real?", which conflicts with the marked answer, because the real (non-spam) emails make up only 4.7% of the positives. The feedback says "actually are spam", so the question and the feedback disagree about what is being measured.

FINAL: FAULT

**Opus:** FAULT

**My working:** Spam = 400, and 92% are caught, so 368 are true positives. Real emails = 600, and 3% are flagged, so 18 are false positives. Total flagged = 386. The share of flagged emails that are spam is 368/386 = 184/193 ≈ 0.9534, or 95.3%. The arithmetic in every line is correct. In [bayesTex], 0.368/0.386 = 368/386 ≈ 0.953.

**Faults:**
- **The question's wording conflicts with the marked answer.** The question uses "real emails" to mean non-spam ("accidentally sends 3% of real emails to the spam folder"). It then asks "Of the 386 positive results, what percentage are real?" Read literally, that is 18/386 ≈ 4.7%. The marked answer of 95.3% and [explanationText] ("368 actually are spam") answer a different question: the percentage that are really spam. The follow-up "P(condition | positive)" points to spam. But a careful student who reads "real" as the question itself defined it would be marked wrong. The stem should say "actually spam" rather than "real".
- **[explanation] shows raw template placeholders.** The line reads "{pos} emails are flagged as spam. {tp} actually are spam." The placeholders are not filled in. If the student sees this field, it is meaningless text. The filled-in version appears in [explanationText].

FINAL: FAULT

### truth-buster: FAULT, level tier1, index 13 (bank array index)

**Question as sent:**

```
If two fractions have the same numerator, the one with the larger denominator is bigger.
```

**Marked correct:** FALSE

**Feedback shown:**

```
[revealTitle]
For positive fractions, a larger denominator means a smaller fraction

[revealText]
1/8 is smaller than 1/3 even though 8 > 3. The denominator tells you how many pieces the whole is cut into — more pieces means each piece is smaller. This is consistently one of the most common fraction errors in KS3.

[counterexample]
1/10  2
```

**Sonnet:** FAULT

The statement is false for positive fractions: with the same numerator, a larger denominator gives a smaller fraction. So the marked answer FALSE is correct.

revealTitle: correct for positive fractions.

revealText: 1/8 < 1/3 is true, and the "more pieces, smaller pieces" explanation is sound. The claim that this is "consistently one of the most common fraction errors in KS3" is an unsupported generalisation, but it is not false in any way that harms the student.

counterexample: "1/10  2" looks garbled. It seems to be missing a comparison and a second fraction, for example "1/10 < 1/2". As shown, it is not a meaningful counterexample. The student would see "1/10  2", which could be read as comparing 1/10 with 2, and that does not show the numerator is the same or that the larger denominator gives a smaller fraction. That is a display or content error.

The counterexample line is incomplete to the point of being misleading or incorrect.

FINAL: FAULT

**Opus:** FAULT

**Working:** For positive fractions with the same numerator, a larger denominator gives a smaller fraction. For example, 1/8 < 1/3. So the statement is false, and the marked answer **FALSE** is correct.

- **[revealTitle]:** Correct. It also rightly limits the claim to positive fractions.
- **[revealText]:** Correct. 1/8 < 1/3, and "more pieces means each piece is smaller" is a sound explanation. The remark about common KS3 errors is opinion and does no harm.
- **[counterexample]:** Faulty. The student sees "1/10  2", which reads as comparing 1/10 with 2. That is not a valid counterexample, because 1/10 and 2 do not share a numerator. It also does not state any inequality. It looks as though a "<" and part of a fraction were lost, probably from "1/10 < 1/2". As shown, the line is garbled and misleading.

FINAL: FAULT

### wrong-on-the-internet: FAULT, level ks3, index 3 (bank array index)

**Question as sent:**

```
A social media post works out an answer. What is the correct answer?

−3 + −5 = 2. Minus and minus makes plus!! Two negatives = positive. This is basic maths. Stop arguing with me.
```

**Marked correct:** −8

**Feedback shown:**

```
[explanation]
The rule "two negatives make a positive" applies to multiplication only. Adding two negatives: −3 + (−5) = −8.

[stage2Options]
'Two negatives make a positive' is for multiplying, not adding
The signs are ignored when adding, so the answer is +8
The poster is correct, because two negatives always make a positive
```

**Sonnet:** FAULT

Working: −3 + −5 = −8, so the marked answer A is correct.

Explanation: "Two negatives make a positive" applies to multiplication and division, and to subtracting a negative, not to adding two negatives. The explanation says it applies to "multiplication only". That is slightly incomplete, since it also applies to division and to the double-negative case −(−3). It is not strictly false as a statement about the multiplication context, but "only" is inaccurate. The line is a simplification, and it also holds for division, so "only" is a small overstatement. A careful teacher would flag it, though many would accept it at KS3.

The stage2Options lines are named reasons for the options:
- "'Two negatives make a positive' is for multiplying, not adding" is the right reasoning, with the same slight limitation as above.
- "The signs are ignored when adding, so the answer is +8" is a plausible misconception that leads to 8 (option C).
- "The poster is correct, because two negatives always make a positive" is a misconception, and it is false.

The word "only" in the explanation is wrong: the rule also applies to division, and to subtracting a negative (−3 − (−5) = 2). That means the explanation makes a false claim. Within a KS3 question about adding negatives, it could mislead a student into thinking that subtracting a negative does not follow the rule. This is a genuine inaccuracy, though minor.

FINAL: FAULT

**Opus:** FAULT

**Working:** −3 + (−5) = −8. That is option A, which matches the marked answer.

**Fault, [explanation] line 1:** "The rule 'two negatives make a positive' applies to multiplication only." This is false as stated, because the word "only" excludes cases where the rule does hold:
- It holds for division too, e.g. (−6) ÷ (−2) = 3.
- It also holds when subtracting a negative, e.g. −3 − (−5) = −3 + 5 = 2. This is the "minus and minus makes plus" situation the poster is half-remembering.

A KS3 student could take from this that subtracting a negative does not flip the sign, which is a new misconception. "Applies to multiplying and dividing, not adding" would be correct.

**Other lines:**
- [explanation] line 2 is correct: −3 + (−5) = −8.
- [stage2Options] line 1 ("'Two negatives make a positive' is for multiplying, not adding") is a true statement.
- [stage2Options] lines 2 and 3 are false reasons. They appear to be deliberate distractors, so they are acceptable.

FINAL: FAULT

## Not audited

- angle-ace: 85 (a drawn question, or no feedback field on the item)
- core-maths-paper1: 4 (a drawn question, or no feedback field on the item)
- core-maths-paper2a: 1 (a drawn question, or no feedback field on the item)
- differentiation-duel: 8 (a drawn question, or no feedback field on the item)
- normal-navigator: 47 (a drawn question, or no feedback field on the item)

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Input tokens | Output tokens | Cost |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 1402165 | 472072 | $3.76 |
| 2 | claude-opus-5-5 | 44483 | 42510 | $0.51 |

Total: $4.28.
