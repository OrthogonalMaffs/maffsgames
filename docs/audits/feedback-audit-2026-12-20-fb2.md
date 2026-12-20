# Feedback audit (2026-12-20)

Made by `scripts/audit-feedback.py` (contract API-AUDITS 1). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's FAULT and UNCLEAR. **A FAULT is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-093352`. Nothing in any bank or page changes.

| Game | Sent | OK | Resolved | Fault | Unclear | Error | Not audited (no feedback or figure) |
|---|---|---|---|---|---|---|---|
| binomial-blaster | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| curling-friction | 0 | 0 | 0 | 0 | 0 | 0 | 76 |
| its-a-sine | 0 | 0 | 0 | 0 | 0 | 0 | 124 |
| some-thingies | 0 | 0 | 0 | 0 | 0 | 0 | 369 |
| force-resolver | 0 | 0 | 0 | 0 | 0 | 0 | 72 |
| moments-master | 0 | 0 | 0 | 0 | 0 | 0 | 69 |
| partial-fractions-duel | 0 | 0 | 0 | 0 | 0 | 0 | 50 |
| proportion-blaster | 0 | 0 | 0 | 0 | 0 | 0 | 113 |
| standard-form-blitz | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| surd-simplifier | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| trig-identity-duel | 0 | 0 | 0 | 0 | 0 | 0 | 99 |
| formula-forge | 96 | 96 | 0 | 0 | 0 | 0 | 0 |
| formula-unlocked | 106 | 106 | 0 | 0 | 0 | 0 | 0 |
| complex-converter | 110 | 110 | 0 | 0 | 0 | 0 | 0 |
| percentage-flip | 120 | 120 | 0 | 0 | 0 | 0 | 0 |
| boolean-blitz | 42 | 36 | 5 | 1 | 0 | 0 | 14 |
| expectation-station | 240 | 211 | 25 | 4 | 0 | 0 | 0 |
| d-by-dx-why | 108 | 108 | 0 | 0 | 0 | 0 | 0 |
| given-that | 180 | 161 | 6 | 13 | 0 | 0 | 0 |
| higher-power | 118 | 79 | 3 | 36 | 0 | 0 | 2 |
| test-the-claim | 260 | 201 | 55 | 4 | 0 | 0 | 0 |
| growth-and-decay | 30 | 30 | 0 | 0 | 0 | 0 | 135 |
| proof-builder | 47 | 47 | 0 | 0 | 0 | 0 | 0 |
| suvat | 71 | 71 | 0 | 0 | 0 | 0 | 0 |
| probability-pioneer | 26 | 25 | 0 | 1 | 0 | 0 | 19 |
| spot-the-error | 250 | 235 | 3 | 12 | 0 | 0 | 0 |
| correlation-or-coincidence | 85 | 77 | 8 | 0 | 0 | 0 | 0 |
| factor-theorem | 1 | 1 | 0 | 0 | 0 | 0 | 66 |
| truth-will-set-you-free | 32 | 32 | 0 | 0 | 0 | 0 | 0 |
| better-value | 90 | 88 | 1 | 1 | 0 | 0 | 0 |
| circle-theorem-spotter | 0 | 0 | 0 | 0 | 0 | 0 | 55 |
| equation-builder | 0 | 0 | 0 | 0 | 0 | 0 | 120 |
| simultaneous-solver | 0 | 0 | 0 | 0 | 0 | 0 | 90 |
| i-dropped-my-ice-cream | 0 | 0 | 0 | 0 | 0 | 0 | 96 |
| estimation-golf | 56 | 53 | 2 | 1 | 0 | 0 | 0 |
| word-problem-decoder | 0 | 0 | 0 | 0 | 0 | 0 | 114 |
| component-crusher | 3 | 3 | 0 | 0 | 0 | 0 | 101 |

## Faults and unclear replies

### better-value: FAULT, level core, index 43 (bank array index)

**Question as sent:**

```
A subscription box advertises “£250 of products for just £29.99/month!” The 12-month contract costs £359.88 per year. The subscriber estimates she would actually buy about £80 of the products each box — the rest she doesn’t use. She wants the things she actually uses for the least money.

Subscription Box
Monthly: £29.99
Advertised value: £250/box
Usable value: £80/box

Buy What You Need
Monthly spend: £80 (only items you want)

Which conclusion is right?
```

**Marked correct:** The subscription box is better value: £29.99 vs £80 a month for the things she uses

**Feedback shown:**

```
[explanation]
The headline £250 is the full shop price of everything in the box, not what she would buy. The things she uses are worth £80 a month: buying them herself costs £80, the box £29.99, so the box saves her £80 − £29.99 = £50.01 a month (£359.88 a year). Advertised value is not personal value.
```

**Sonnet:** FAULT

Working the question: the box costs £29.99 a month and gives her £80 of products she would actually use. Buying those herself costs £80, so the box saves her £80 − £29.99 = £50.01 a month. Option D is therefore the right conclusion, and the marked answer is correct.

Checking the explanation line by line:
- "The headline £250 is the full shop price of everything in the box, not what she would buy." This is true.
- "Buying them herself costs £80, the box £29.99, so the box saves her £80 − £29.99 = £50.01 a month." The arithmetic is correct.
- "(£359.88 a year)". This is the annual cost of the box (29.99 × 12 = 359.88), not the annual saving. The saving is 50.01 × 12 = £600.12. The bracket sits directly after the saving of £50.01 a month, so it reads as the yearly saving, which is false and misleading.

The explanation misstates the yearly figure by attaching the annual cost to the saving.

FINAL: FAULT

**Opus:** FAULT

**Working:** The things she uses are worth £80 a month. Buying them herself costs £80, and the box costs £29.99. So the box saves £80 − £29.99 = £50.01 a month. Over a year that is £50.01 × 12 = £600.12 (equivalently £960 − £359.88). The marked answer D is correct.

**Feedback check:**
- **[explanation], sentence 2:** "saves her … £50.01 a month (£359.88 a year)" is wrong. £359.88 is the yearly cost of the 12-month contract, not the yearly saving. The yearly saving is £600.12. This misstates the figure and confuses cost with saving.
- The rest of the explanation is correct: £250 is the full shop price, usable value is £80, the monthly saving is £50.01, and advertised value is not personal value.

FINAL: FAULT

### boolean-blitz: FAULT, level QUESTIONS, index 24 (bank array index)

**Question as sent:**

```
Simplify fully.

\overline{A} \cdot B \cdot C + A \cdot B \cdot C + A \cdot B \cdot \overline{C}
```

**Marked correct:** B(A + C)

**Feedback shown:**

```
[steps]
\overline{A}BC + ABC + AB\overline{C}
BC(\overline{A}+A) + AB\overline{C}
Distributive
BC + AB\overline{C}
B(C + A\overline{C})
Complement + Identity + Distributive
B(C + A)
B(A + C)
Absorption variant + Commutative
```

**Sonnet:** FAULT

Working the question: ĀBC + ABC + ABC̄ = BC(Ā+A) + ABC̄ = BC + ABC̄ = B(C + AC̄) = B(C + A) = B(A + C). The marked answer is correct.

Check the options: AB + BC = B(A + C), which is the same expression as option C. Both A and C are therefore equivalent and correct, so the question has two correct options. The game marks only C. That is a flaw in the question, since option A is also a valid simplification, although the marked answer itself is right.

The steps are all correct. Labels: "Distributive" for the factoring step is fine. In the step "Complement + Identity + Distributive", the complement is Ā+A=1 and the identity is BC·1=BC, and the factoring of B is distributive. The final label "Absorption variant" is the C + AC̄ = C + A rule, which is correct. These lines are all true.

The only issue is that options A and C are equivalent, so there are two correct answers. A student choosing A would be marked wrong despite being right. Option A, AB + BC, is exactly B(A+C) expanded.

FINAL: FAULT

**Opus:** FAULT

**Working.** $\overline{A}BC + ABC = BC(\overline{A}+A) = BC$. So the expression becomes $BC + AB\overline{C} = B(C + A\overline{C}) = B(C + A) = B(A + C)$. The marked answer is reached.

**Steps.** Every line is correct.
- "Distributive" covers the factoring of $BC$.
- "Complement + Identity + Distributive" covers $\overline{A}+A = 1$, $BC \cdot 1 = BC$ and factoring out $B$.
- "Absorption variant" for $C + \overline{C}A = C + A$ is acceptable.
- "Commutative" covers the final reorder.

**Problem with the options.** Option A, $AB + BC$, is logically identical to the marked answer: $B(A + C) = AB + BC$. It is also the minimal sum-of-products form, and many Level 4 Boolean algebra courses treat that form as "fully simplified". A student who picks A has given a correct, simplified equivalent and would be marked wrong.

The question gives no rule, such as "factorised form" or "fewest literals", that makes $B(A + C)$ the unique answer. As set, the marked answer is not uniquely correct and option A is not a genuine distractor.

FINAL: FAULT

### estimation-golf: FAULT, level year6, index 2 (bank array index)

**Question as sent:**

```
Work this out. Give the value only.

How many centimetres are in a metre?
```

**Marked correct:** 100

**Feedback shown:**

```
[hint]
A ruler is usually 30 cm — how many rulers make a metre?
```

**Sonnet:** FAULT

The question asks how many centimetres are in a metre. The answer is 100, which is correct.

The hint says "A ruler is usually 30 cm — how many rulers make a metre?" A 30 cm ruler is common in the UK, so the first sentence is true. The second sentence is the problem. A metre is not a whole number of 30 cm rulers: 100 ÷ 30 ≈ 3.33. The hint leads the student to think about 3 rulers (90 cm) or 3.33, and this does not help them reach 100. It is also a poor route to the answer, because a student would need to already know that 100 cm is a metre to make sense of it. It is misleading rather than merely terse. A more useful hint would refer to a metre ruler, or to the prefix "centi" meaning hundredth.

FINAL: FAULT

**Opus:** FAULT

**Fault in the [hint] line.**

The marked answer of 100 is correct: there are 100 cm in a metre.

The hint asks "A ruler is usually 30 cm — how many rulers make a metre?" This is misleading:
- **No whole number works.** 100 ÷ 30 = 3⅓, so a whole number of 30 cm rulers never makes a metre. Three rulers make 90 cm and four make 120 cm.
- **It invites a wrong answer.** A Year 6 pupil who reasons "about 3 rulers make a metre" gets 3 × 30 = 90 cm, a common wrong answer.
- **It is circular.** To work out how many rulers make a metre, the pupil already needs to know that a metre is 100 cm, which is the fact being asked for.

A sound hint would point straight at the prefix, for example "centi means one hundredth, so 1 cm = 1/100 m", or use a referent that divides evenly into a metre.

FINAL: FAULT

### expectation-station: FAULT, level alevel, index 0 (bank array index)

**Question as sent:**

```
A discrete random variable X has the probability distribution shown, where k is a constant. P(X = 2) is twice P(X = 1).

x

x = 1, P(x) = ?
x = 2, P(x) = ?
x = 3, P(x) = 3k
x = 4, P(x) = 4k

Tiles for the cells marked ?: 0.1
0.2
0.3
0.15

Fill in the table, then calculate E(X).
```

**Marked correct:** 3

**Feedback shown:**

```
[interpretations]
E(X) = 3, meaning the long-run average of X is 3
X = 3 is the most likely outcome
The mean is 3, so half the values of X are above 3
P(X = 3) is the highest probability

[explanation]
The probabilities add up to 1: k + 2k + 3k + 4k = 10k = 1, so k = 0.1. So P(X=1)=0.1, P(X=2)=0.2, P(X=3)=0.3, P(X=4)=0.4. E(X) = 0.1 + 0.4 + 0.9 + 1.6 = 3.0.

[kExplanation]
k + 2k + 3k + 4k = 10k = 1, so k = 0.1
```

**Sonnet:** FAULT

Working the question: P(1) = k, P(2) = 2k, P(3) = 3k, P(4) = 4k. The sum is 10k = 1, so k = 0.1. The probabilities are 0.1, 0.2, 0.3, 0.4.

E(X) = 0.1 + 0.4 + 0.9 + 1.6 = 3.0. The marked answer of 3 is correct.

Checking the feedback lines:

- **Explanation and kExplanation:** The algebra and arithmetic are correct, and the working reaches 3.
- **Interpretations, line 1:** "E(X) = 3, meaning the long-run average of X is 3" is true.
- **Interpretations, line 2:** "X = 3 is the most likely outcome" is false. P(X=4) = 0.4 is the highest probability, so X = 4 is the mode.
- **Interpretations, line 3:** "The mean is 3, so half the values of X are above 3" is false. P(X>3) = 0.4, and the mean is not the median. P(X≤3) = 0.6, so the median is 3.
- **Interpretations, line 4:** "P(X = 3) is the highest probability" is false. P(X=3) = 0.3 < 0.4 = P(X=4).

These may be intended as wrong-interpretation distractors, but as shown to the student they are false statements. Lines 2 and 4 also contradict the explanation, which gives P(X=4) = 0.4. Since the feedback presents them as interpretations, they should be flagged.

FINAL: FAULT

**Opus:** FAULT

The marked answer of 3 depends on an assumption the question never states.

**My working.** Let $P(X=1)=a$, so $P(X=2)=2a$. The probabilities sum to 1, so $3a+7k=1$. That is one equation in two unknowns, and the question gives no other condition.

- If $a=k$, then $10k=1$, so $k=0.1$. The probabilities are 0.1, 0.2, 0.3, 0.4, and $E(X)=3$.
- The tiles also allow $a=0.15$, $2a=0.3$, since both tiles are offered and 0.15 is otherwise unused. Then $7k=0.55$, so $k\approx0.0786$, and $E(X)=0.15+0.6+25k\approx2.71$, not 3.

**Faults:**

- **[explanation] and [kExplanation]:** Both start from "k + 2k + 3k + 4k = 10k = 1". This treats $P(X=1)$ as $k$, which the question never says; it only says $P(X=2)=2P(X=1)$. Without that step justified, $k=0.1$ and $E(X)=3$ do not follow. The 0.15/0.3 tile choice is just as consistent with the question and gives a different mean. So the marked answer depends on an unstated assumption, and the question is underdetermined.
- **[interpretations], lines 2–4:** These are false for the distribution the game itself uses (0.1, 0.2, 0.3, 0.4).
  - Line 2, "X = 3 is the most likely outcome", is false: $P(X=4)=0.4$ is the largest probability.
  - Line 3, "half the values of X are above 3", is false: the mean is not the median, and $P(X>3)=0.4$.
  - Line 4, "P(X = 3) is the highest probability", is false for the same reason as line 2.

  If these are meant as distractors, nothing in the text marks them as wrong. A student reading the feedback would see them as true statements alongside line 1, which is the only correct one.

FINAL: FAULT

### expectation-station: FAULT, level alevel, index 8 (bank array index)

**Question as sent:**

```
The discrete random variable X has probability function P(X = x) = x/10 for x = 1, 2, 3, 4.

x

x = 1, P(x) = 0.1
x = 2, P(x) = ?
x = 3, P(x) = 0.3
x = 4, P(x) = ?

Tiles for the cells marked ?: 0.20
0.40
0.25
0.35

Fill in the table, then calculate E(X).
```

**Marked correct:** 3

**Feedback shown:**

```
[interpretations]
E(X) = 3; higher values of X are more likely so the mean is pulled towards the upper end
3 is both the mean and mode of this distribution
The distribution is symmetric about 3
P(X > 3) = P(X < 3)

[explanation]
E(X) = 1(0.1) + 2(0.2) + 3(0.3) + 4(0.4) = 0.1 + 0.4 + 0.9 + 1.6 = 3.0. The linearly increasing probabilities create a negatively (left-) skewed distribution with E(X) = 3.
```

**Sonnet:** FAULT

Working the question: P(2) = 0.2 and P(4) = 0.4. E(X) = 0.1 + 0.4 + 0.9 + 1.6 = 3.0. The marked answer of 3 is correct.

Checking the feedback:

- **[interpretations] line 1:** "E(X) = 3; higher values more likely so mean pulled towards upper end". The mean of 3 does sit above the midpoint of 2.5, so this is fine.
- **[interpretations] line 2:** "3 is both the mean and mode". The mode is 4, since P(4) = 0.4 is the largest probability. This is false.
- **[interpretations] line 3:** "The distribution is symmetric about 3". The probabilities 0.1, 0.2, 0.3, 0.4 are not symmetric about 3, since P(2) = 0.2 but P(4) = 0.4. This is false.
- **[interpretations] line 4:** "P(X > 3) = P(X < 3)". P(X > 3) = 0.4 and P(X < 3) = 0.3, so they are not equal. This is false.
- **[explanation]:** The arithmetic is correct. However, calling the distribution "negatively (left-) skewed" is questionable. The probabilities increase towards the high end, so the mean (3) is below the mode (4) and the long tail is on the left. That does make it negatively skewed, so this part is fine.

Three of the interpretation lines are false statements about this distribution.

FINAL: FAULT

**Opus:** FAULT

**Working it myself**

- P(X = 2) = 2/10 = 0.20 and P(X = 4) = 4/10 = 0.40. The probabilities sum to 0.1 + 0.2 + 0.3 + 0.4 = 1.
- E(X) = 0.1 + 0.4 + 0.9 + 1.6 = 3.
- The marked answer of 3 is correct.

**Explanation:** Correct. The arithmetic is right. "Negatively (left-) skewed" is right, because the tail is towards the low values and the mean (3) is below the mode (4).

**Interpretations, line 1:** Correct. E(X) = 3, and the higher values are more likely.

**Interpretations, line 2:** False. "3 is both the mean and mode" is wrong. The mode is 4, since P(X = 4) = 0.4 is the largest probability.

**Interpretations, line 3:** False. "The distribution is symmetric about 3" is wrong. P(2) = 0.2 but P(4) = 0.4. It also contradicts the explanation, which says the distribution is negatively skewed.

**Interpretations, line 4:** False. P(X > 3) = 0.4 but P(X < 3) = 0.3, so they are not equal.

These three lines are shown as interpretations with nothing marking them as wrong. They may be meant as distractor options, but a student would read them as true. As presented they are false and contradict the explanation.

FINAL: FAULT

### expectation-station: FAULT, level gcse, index 10 (bank array index)

**Question as sent:**

```
A fruit machine has 3 reels. X records the number of matching symbols. P(X = 0) is 0.55 more than P(X = 3).

Matching symbols (x)

x = 0, P(x) = ?
x = 1, P(x) = 0.25
x = 2, P(x) = 0.1
x = 3, P(x) = ?

Tiles for the cells marked ?: 0.60
0.05
0.50
0.10

Fill in the table, then calculate E(X).
```

**Marked correct:** 0.6

**Feedback shown:**

```
[interpretations]
On average, 0.6 symbols match per spin
60% of spins result in a match
The fruit machine pays out on 60% of all spins
Most spins give 1 matching symbol

[explanation]
The missing probabilities add up to 1 − 0.35 = 0.65. P(X = 0) = P(X = 3) + 0.55, so 2 × P(X = 3) + 0.55 = 0.65, giving P(X = 3) = 0.05 and P(X = 0) = 0.60. E(X) = 0.6 matching symbols. Since you typically need 2 or 3 matches to win, the low E(X) shows the machine is designed to rarely pay out.
```

**Sonnet:** FAULT

Working the question: the probabilities sum to 1, so P(0) + P(3) = 1 − 0.35 = 0.65. With P(0) = P(3) + 0.55, 2P(3) + 0.55 = 0.65, so P(3) = 0.05 and P(0) = 0.60.

E(X) = 0(0.6) + 1(0.25) + 2(0.1) + 3(0.05) = 0.25 + 0.2 + 0.15 = 0.6. The marked answer is correct.

The explanation's working is correct. Its last sentence says "you typically need 2 or 3 matches to win", which is an unsupported assumption, and the conclusion that the machine rarely pays out doesn't follow from E(X). Still, P(X≥2) = 0.15, so rare payouts is roughly consistent. This is a minor, unsupported claim rather than a clear falsehood.

The interpretations field lists four statements, and some are not true:
- "On average, 0.6 symbols match per spin" is correct.
- "60% of spins result in a match" is false. E(X) = 0.6 is a mean number of matches, not a probability. P(match) = P(X≥1) = 0.4, and P(X=0) = 0.6 means 60% of spins have no match. This statement is wrong.
- "The fruit machine pays out on 60% of all spins" is false, since nothing is stated about payouts and 0.6 isn't a payout proportion.
- "Most spins give 1 matching symbol" is false, since P(X=1) = 0.25 and the most likely outcome is 0 matches.

If these interpretations are shown as true statements, they are misleading and contradict the table. They may be intended as a list of options, some of which are wrong, but there is no indication of which are correct, so I treat them as faulty.

FINAL: FAULT

**Opus:** FAULT

The table and E(X) are right, but the interpretations field shows false statements as if they were true, so the feedback fails.

**My working.** The two missing probabilities sum to 1 − (0.25 + 0.1) = 0.65. With P(X = 0) = P(X = 3) + 0.55, that gives P(X = 3) = 0.05 and P(X = 0) = 0.60. Then E(X) = 0(0.60) + 1(0.25) + 2(0.1) + 3(0.05) = 0.6. The marked answer of 0.6 is correct, and the working in the explanation field matches it.

**Faults in the [interpretations] field.** Four statements are shown, none marked as wrong, so the student will read them all as true.
- **Line 2, "60% of spins result in a match":** False. 0.60 is P(X = 0), so 60% of spins have *no* match. Only P(X ≥ 1) = 0.4, i.e. 40% of spins, give a match. This also contradicts the table.
- **Line 3, "The fruit machine pays out on 60% of all spins":** False. E(X) = 0.6 is a mean number of symbols, not a payout probability. The explanation itself implies a win needs 2 or 3 matches, which has probability 0.1 + 0.05 = 0.15.
- **Line 4, "Most spins give 1 matching symbol":** False. The most likely outcome is X = 0 (0.60), not X = 1 (0.25).

Only line 1, "On average, 0.6 symbols match per spin", is a correct interpretation of E(X).

**Minor point.** The explanation's last sentence uses E(X) to argue the machine rarely pays out. Strictly, that depends on P(X ≥ 2) = 0.15, not on E(X). It is loose rather than false.

FINAL: FAULT

### expectation-station: FAULT, level gcse.interpret, index 10 (bank array index)

**Question as sent:**

```
A fruit machine has 3 reels. X records the number of matching symbols. P(X = 0) is 0.55 more than P(X = 3).

Matching symbols (x)

x = 0, P(x) = ?
x = 1, P(x) = 0.25
x = 2, P(x) = 0.1
x = 3, P(x) = ?

Tiles for the cells marked ?: 0.60
0.05
0.50
0.10

Which statement correctly interprets E(X)?
```

**Marked correct:** On average, 0.6 symbols match per spin

**Feedback shown:**

```
[explanation]
The missing probabilities add up to 1 − 0.35 = 0.65. P(X = 0) = P(X = 3) + 0.55, so 2 × P(X = 3) + 0.55 = 0.65, giving P(X = 3) = 0.05 and P(X = 0) = 0.60. E(X) = 0.6 matching symbols. Since you typically need 2 or 3 matches to win, the low E(X) shows the machine is designed to rarely pay out.
```

**Sonnet:** FAULT

Work the question: the known probabilities sum to 0.25 + 0.1 = 0.35, so the missing two sum to 0.65. Let P(3) = p, so P(0) = p + 0.55. Then 2p + 0.55 = 0.65, which gives p = 0.05 and P(0) = 0.60.

E(X) = 0(0.6) + 1(0.25) + 2(0.1) + 3(0.05) = 0.25 + 0.2 + 0.15 = 0.6. So the marked answer D is correct.

Now check the explanation line by line:
- The sum 1 − 0.35 = 0.65 is correct.
- The equation 2P(3) + 0.55 = 0.65 is correct, and P(3) = 0.05, P(0) = 0.60 are correct.
- "E(X) = 0.6 matching symbols" is correct, but the working for E(X) is not shown. That is incomplete rather than wrong.
- "Since you typically need 2 or 3 matches to win, the low E(X) shows the machine is designed to rarely pay out." This claim is unsupported. The question says nothing about what counts as a win or about payouts. It also draws a conclusion about design from E(X), and E(X) is the average number of matching symbols, not a payout rate. The rule about needing 2 or 3 matches is invented, and the inference matches the reasoning of the distractor C (pays out on 60% of spins). It is also misleading, since P(X ≥ 2) = 0.15 and the line blurs the interpretation the question asks for.

The final sentence introduces unsupported information and an unjustified inference, so the explanation is faulty.

FINAL: FAULT

**Opus:** FAULT

**Own working:** The missing probabilities sum to 1 − (0.25 + 0.1) = 0.65. P(X=0) = P(X=3) + 0.55, so P(X=3) = 0.05 and P(X=0) = 0.60. Then E(X) = 0(0.60) + 1(0.25) + 2(0.1) + 3(0.05) = 0.6. The marked answer, D ("On average, 0.6 symbols match per spin"), is correct.

**Explanation, sentences 1–3:** The working is correct. The sum 0.65, the equation 2P(X=3) + 0.55 = 0.65, the values 0.05 and 0.60, and E(X) = 0.6 are all right. Showing the E(X) sum term by term would help, but leaving it out is not a fault.

**Explanation, final sentence:** "Since you typically need 2 or 3 matches to win, the low E(X) shows the machine is designed to rarely pay out" is faulty in two ways:
- The question never states a winning rule, so "need 2 or 3 matches to win" is an invented premise.
- It reasons from E(X) to how often the machine pays out. That is the misinterpretation the question is testing for in options B and C. The mean number of matches does not determine payout frequency; on the stated assumption that would come from P(X ≥ 2) = 0.15, not from E(X). The sentence therefore undercuts the lesson that E(X) is a long-run average count, not a payout rate.

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 0 (bank array index)

**Question as sent:**

```
200 patients — Treatment trial results
Rows: Outcome. Columns: Group.
|  | Treatment | Placebo | Total |
|---|---|---|---|
| Recovered | 72 | 40 | 112 |
| Not recovered | 28 | 60 | 88 |
| Total | 100 | 100 | 200 |

Given that: the patient received the treatment

Find P(recovered | treatment).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.72

**Feedback shown:**

```
[phase2]
col_Placebo
the patient received the treatment
Find P(recovered | treatment).
\tfrac{72}{100}
100 patients received treatment. Of those, 72 recovered. P(R|T) = 72/100 = 18/25.
```

**Sonnet:** FAULT

The question asks for P(recovered | treatment). The treatment column total is 100 and 72 of those recovered, so the answer is 72/100 = 0.72. This matches the marked answer, and 72/100 = 18/25 is correct.

The explanation text is accurate. "col_Placebo" is an odd line, though. It looks like a stray internal label or tag, and it may be a field naming the restricted column. If it is shown to the student, it names the Placebo column when the condition is the Treatment column. That would be misleading and inconsistent with the question and the working, which both use the Treatment column.

It could be a hidden identifier, but as presented it is labelled as part of the feedback and points to the wrong column.

FINAL: FAULT

**Opus:** FAULT

**Working it myself.** Given treatment, the reduced sample space is the Treatment column, which has 100 patients. Of these, 72 recovered. So P(R | T) = 72/100 = 0.72, which equals 18/25. The marked answer of 0.72 is correct.

**Checking the feedback**
- "\tfrac{72}{100}" is correct.
- The explanation ("100 patients received treatment. Of those, 72 recovered. P(R|T) = 72/100 = 18/25") is correct and agrees with 0.72.
- The condition line and the restated question match the question.
- **[phase2] "col_Placebo" is a fault.** The given condition is "the patient received the treatment", so the column to restrict to is Treatment. This line names the Placebo column. If it marks the conditioning column, it points the student to the wrong one (Placebo gives 40/100). That contradicts the condition and the 72/100 working that follows. It should identify the Treatment column.

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 6 (bank array index)

**Question as sent:**

```
250 working days — Lateness and Deadlines
Rows: Missed a deadline?. Columns: Arrived late?.
|  | Late | On time | Total |
|---|---|---|---|
| Yes | 15 | 10 | 25 |
| No | 35 | 190 | 225 |
| Total | 50 | 200 | 250 |

Given that: the employee arrived late

Find P(missed deadline | arrived late).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.3

**Feedback shown:**

```
[phase2]
col_On time
the employee arrived late
Find P(missed deadline | arrived late).
\tfrac{15}{50}
50 days had a late arrival. Of those, 15 had a missed deadline. P = 15/50 = 3/10. Compare with P(missed deadline) = 1/10: three times the overall rate.
```

**Sonnet:** FAULT

The question asks for P(missed deadline | arrived late). The table shows 15 of the 50 late days had a missed deadline, so P = 15/50 = 0.3. The marked answer is correct.

Checking the feedback:
- "50 days had a late arrival. Of those, 15 had a missed deadline. P = 15/50 = 3/10." This is correct.
- "Compare with P(missed deadline) = 1/10": 25/250 = 1/10, which is correct. 0.3 is three times 0.1, so "three times the overall rate" is also correct.
- The fraction \tfrac{15}{50} is correct.

One oddity is the label "col_On time" at the top of the feedback. It looks like a tag for a named slip or an option, and it is attached to the wrong column. The correct conditioning column is "Late", so a label saying "On time" is misleading if it is shown to the student as describing the answer or the working. This may just be an internal phase marker or a descriptor of the wrong option (for example, a slip that used the On time column). Since it is shown in the feedback text, it is ambiguous. If it names a wrong-option slip, it would be correctly describing an error, but as written it contradicts the working, which uses the Late column. It looks like a mislabel of the correct path.

The maths itself is all right, but the "col_On time" label conflicts with the Late-column working, so I count it as a fault.

FINAL: FAULT

**Opus:** FAULT

**Fault: `[phase2]`, line "col_On time"**

My working: P(missed deadline | arrived late) = 15/50 = 0.3. The marked answer is correct.

- **Fraction line:** "\tfrac{15}{50}" is correct.
- **Explanation:** "50 days had a late arrival. Of those, 15 had a missed deadline. P = 15/50 = 3/10" is correct.
- **Comparison:** P(missed deadline) = 25/250 = 1/10, and 3/10 is three times that, so this line is correct.
- **"col_On time":** This is the fault. It points the student at the "On time" column, but the condition is that the employee arrived late, so the relevant column is "Late" (total 50). The "On time" column has 10 missed out of 200 and is not the conditioning set. The line contradicts the question and the working that follows. It also appears to be a raw internal key leaking into what the student sees.

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 10 (bank array index)

**Question as sent:**

```
Joint probability table — Events X and Y
Rows: Y. Columns: X.
|  | X | X' | Total |
|---|---|---|---|
| Y | 0.12 | 0.28 | 0.4 |
| Y' | 0.18 | 0.42 | 0.6 |
| Total | 0.3 | 0.7 | 1 |

Given that: Y has occurred

Find P(X|Y).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.3

**Feedback shown:**

```
[phase2]
row_Y'
Y has occurred
Find P(X|Y).
\tfrac{0.12}{0.40} = 0.3
P(X|Y) = P(X∩Y)/P(Y) = 0.12/0.40 = 0.3. Since P(X|Y) = P(X) = 0.3, X and Y are independent.
```

**Sonnet:** FAULT

Working the question: P(X|Y) = P(X∩Y)/P(Y) = 0.12/0.4 = 0.3. The marked answer is correct.

Checking the feedback:
- The working line 0.12/0.40 = 0.3 is correct.
- The explanation's formula and arithmetic are correct.
- The independence claim: P(X) = 0.3 and P(X|Y) = 0.3, so X and Y are independent. Check: P(X)P(Y) = 0.3 × 0.4 = 0.12 = P(X∩Y). This is true.
- The label "row_Y'" at the top looks odd, because the given event is Y, not Y'. It may just be an internal tag, but if it is shown to the student it names the wrong row. The conditioning row is Y, so this is a potentially misleading line. It reads as a stray field identifier rather than a claim, though, and the content itself is correct.

The mathematics is all right. The "row_Y'" tag is likely a metadata artifact, but it contradicts the question (Y has occurred, so the relevant row is Y). Being cautious, I treat it as a mislabel shown in the feedback.

FINAL: FAULT

**Opus:** FAULT

**Own working:** given Y, restrict to the Y row. P(X|Y) = P(X∩Y)/P(Y) = 0.12/0.4 = 0.3. This matches the marked answer.

**Calculation line** (`\tfrac{0.12}{0.40} = 0.3`): correct.

**Explanation line:** correct. P(X) = 0.3 = P(X|Y), so X and Y are independent. The table agrees: 0.3 × 0.4 = 0.12 and 0.3 × 0.6 = 0.18.

**Fault — the line "row_Y'":** this directs the student to the Y′ row. The condition is that Y has occurred, so the relevant row is Y (0.12, 0.28, 0.4). The calculation itself uses that Y row. So "row_Y'" contradicts both the question and the working, and could send the student to 0.18/0.6 instead. (That would also give 0.3, but only because the events are independent.)

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 13 (bank array index)

**Question as sent:**

```
500 customers — Product A and Product B purchases
Rows: Bought B?. Columns: Bought A?.
|  | Yes | No | Total |
|---|---|---|---|
| Yes | 60 | 90 | 150 |
| No | 140 | 210 | 350 |
| Total | 200 | 300 | 500 |

Given that: the customer bought B

Find P(bought A | bought B). Compare with your Phase 1 answer.

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.4

**Feedback shown:**

```
[phase2]
row_No
the customer bought B
Find P(bought A | bought B). Compare with your Phase 1 answer.
\tfrac{60}{150}
P(B|A) = 60/200 = 0.3 but P(A|B) = 60/150 = 0.4. These are different! The direction of the condition matters.
```

**Sonnet:** FAULT

From the table, the row "Bought B? Yes" has 60 customers who bought A, out of 150 who bought B. So P(A|B) = 60/150 = 0.4, and the marked answer is correct.

Feedback lines:
- The worked step 60/150 is correct.
- "P(B|A) = 60/200 = 0.3": 60/200 is 0.3, so that is correct. P(B|A) means B given A, with A total 200 and both = 60, which is right.
- "P(A|B) = 60/150 = 0.4": correct.
- "These are different!": true.

One oddity is the label "row_No" at the top of the feedback. The question's condition is "bought B", which corresponds to the Yes row, not the No row. If "row_No" is a displayed field, it would be misleading, since the relevant row is Yes. It looks like a stray identifier, perhaps for the row option, and it contradicts the working, which uses the Yes row (60/150). Since it is shown to the student in the feedback, it is probably an error, though it may be an internal tag. The question text itself says "the customer bought B", which is the Yes row, so "row_No" is inconsistent with it.

Because this label is shown and wrongly names the No row, I flag it.

FINAL: FAULT

**Opus:** FAULT

**Working.** The condition "bought B" restricts us to the Yes row of the table, which has total 150. Of those, 60 also bought A. So P(A | B) = 60/150 = 0.4. The marked answer of 0.4 is correct.

**Lines that are fine:**
- The fraction line $\tfrac{60}{150}$ is correct.
- The explanation is correct: P(B|A) = 60/200 = 0.3 and P(A|B) = 60/150 = 0.4. The point about the direction of the condition is valid.

**Fault:** the line "row_No" is shown directly above "the customer bought B". It points the student to the "No" row of "Bought B?", which is the customers who did not buy B. The conditioning row is actually the Yes row (60, 90, 150). This contradicts both the question's condition and the working $\tfrac{60}{150}$, which uses the Yes row. A student following it would look at the 140/210/350 row instead. It looks like a mislabelled or leaked internal tag, but as displayed it is misleading.

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 15 (bank array index)

**Question as sent:**

```
Joint probability distribution: X and Y
Rows: Y. Columns: X.
|  | X = 1 | X = 2 | X = 3 | Total |
|---|---|---|---|---|
| Y = 1 | 0.1 | 0.15 | 0.05 | 0.3 |
| Y = 2 | 0.2 | 0.3 | 0.2 | 0.7 |
| Total | 0.3 | 0.45 | 0.25 | 1 |

Given that: Y = 2

Find P(X = 2 | Y = 2).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.4286

**Feedback shown:**

```
[phase2]
row_Y = 1
Y = 2
Find P(X = 2 | Y = 2).
\tfrac{0.30}{0.70} \approx 0.429
P(X=2 ∩ Y=2) = 0.30, P(Y=2) = 0.70. P(X=2|Y=2) = 0.30/0.70 = 3/7 ≈ 0.429.
```

**Sonnet:** FAULT

The question: P(X=2 | Y=2) = P(X=2, Y=2) / P(Y=2) = 0.3/0.7 = 3/7 ≈ 0.428571, which rounds to 0.4286 at 4 d.p. The marked answer of 0.4286 is correct.

Checking the feedback:
- The working \tfrac{0.30}{0.70} and the explanation's figures (joint 0.30, marginal 0.70, ratio 3/7) are all correct.
- The feedback gives the final value as ≈ 0.429, whereas the question asks for 4 decimal places (0.4286). This is a 3 d.p. rounding, which is not wrong as an approximation, but it does not match the marked answer's precision. A student who types 0.429 might be marked wrong, and the feedback does not show the required 0.4286. This is a minor inconsistency with the marked answer and the question's instruction.
- The stray "row_Y = 1" line is just a field label or leftover, not a mathematical claim. It does not match "Y = 2", but it appears to be an index (0-based row 1), so it is not a fault.

The feedback's 0.429 is a correct rounding of 3/7 but is inconsistent with the stated 4 d.p. requirement and the marked answer 0.4286. A careful teacher would flag it as misleading, since the displayed final answer differs from the accepted one.

FINAL: FAULT

**Opus:** FAULT

**Fault.** The arithmetic is right, but one line is misleading.

**My working:** P(X=2 | Y=2) = P(X=2 ∩ Y=2) / P(Y=2) = 0.30 / 0.70 = 3/7 = 0.428571… which is 0.4286 to 4 d.p. The marked answer 0.4286 is correct.

**Feedback check:**
- **[phase2] line "row_Y = 1":** This contradicts the question, which conditions on Y = 2. It is probably a leaked zero-based row index, since the Y = 2 row is index 1. A student would read it as "use the Y = 1 row", which is the wrong row (0.1, 0.15, 0.05).
- **[phase2] lines "\tfrac{0.30}{0.70} \approx 0.429" and "…= 3/7 ≈ 0.429":** The fraction and the value 3/7 are correct. However, the question asks for 4 d.p., and the marked answer is 0.4286. Giving 0.429 to 3 d.p. does not match the marked answer, and a student copying it would be marked wrong. This is a minor inconsistency.
- **[phase2] lines "Y = 2" and "P(X=2 ∩ Y=2) = 0.30, P(Y=2) = 0.70":** Both correct.

FINAL: FAULT

### given-that: FAULT, level alevel.phase2, index 18 (bank array index)

**Question as sent:**

```
400 survey responses — Age group and Preference
Rows: Prefers online?. Columns: Age group.
|  | Under 30 | 30 and over | Total |
|---|---|---|---|
| Yes | 100 | 80 | 180 |
| No | 60 | 160 | 220 |
| Total | 160 | 240 | 400 |

Given that: the person is under 30

Find P(prefers online | under 30). Is preference independent of age?

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.625

**Feedback shown:**

```
[phase2]
col_30 and over
the person is under 30
Find P(prefers online | under 30). Is preference independent of age?
\tfrac{100}{160}
P(online) = 0.45 but P(online|under 30) = 100/160 = 0.625. Since 0.625 ≠ 0.45, preference is not independent of age group.
```

**Sonnet:** FAULT

The question gives a table with 100 of the 160 people under 30 preferring online, so P(online | under 30) = 100/160 = 0.625. This matches the marked answer.

The explanation also checks out. P(online) = 180/400 = 0.45, which is not equal to 0.625, so preference and age are not independent.

The first feedback line says "col_30 and over", which looks like a leftover label. The question conditions on "under 30", so a student could read this as pointing at the wrong column. It is probably an internal tag that the student sees as stray text, and it contradicts the condition "under 30". The tag appears to name the wrong column and is misleading. If the student sees it, it is a fault.

It is ambiguous whether this is shown to the student, but the field is listed in the feedback. A column label of "30 and over" for a question conditioned on under 30 is inconsistent with the working, which uses the Under 30 column (160).

FINAL: FAULT

**Opus:** FAULT

**Fault.** The calculations are right, but one line points at the wrong column.

**My working:** P(online | under 30) = 100/160 = 0.625. P(online) = 180/400 = 0.45. Since 0.625 ≠ 0.45, preference is not independent of age. The marked answer 0.625 is correct.

**Feedback check:**
- The \tfrac{100}{160} line is correct.
- The explanation line is correct and matches the marked answer. It finds P(online) = 0.45 and P(online|under 30) = 0.625, and correctly concludes "not independent".
- The phase2 line "col_30 and over" is misleading. It names the "30 and over" column, but the question conditions on "under 30". The working also uses the under-30 column (100/160). If this line labels or highlights the conditioning column, it points the student at the wrong column. That contradicts the next line, "the person is under 30", and the working.

FINAL: FAULT

### given-that: FAULT, level core.phase2, index 0 (bank array index)

**Question as sent:**

```
500 road traffic accident casualties
Rows: Injury. Columns: Seatbelt worn?.
|  | Yes | No | Total |
|---|---|---|---|
| Minor | 200 | 50 | 250 |
| Moderate | 80 | 70 | 150 |
| Serious | 20 | 80 | 100 |
| Total | 300 | 200 | 500 |

Given that: the casualty was NOT wearing a seatbelt

What is the probability of a serious injury given no seatbelt?

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.4

**Feedback shown:**

```
[phase2]
col_Yes
the casualty was NOT wearing a seatbelt
What is the probability of a serious injury given no seatbelt?
\tfrac{80}{200}
200 casualties were not wearing seatbelts. Of those, 80 had serious injuries. P = 80/200 = 2/5.
```

**Sonnet:** FAULT

The question asks for P(serious | no seatbelt). In the table, the No column has total 200, and the Serious row has 80 in that column. So P = 80/200 = 0.4, which matches the marked answer.

Checking the feedback lines:
- The worked line "200 casualties were not wearing seatbelts. Of those, 80 had serious injuries. P = 80/200 = 2/5" is correct. 2/5 = 0.4.
- The fraction \tfrac{80}{200} is correct.
- The first line, "col_Yes", looks like a stray internal label. If it is a field showing which column is the condition, it says "Yes" while the condition is "No" (not wearing a seatbelt). This contradicts the question. It might be an internal identifier, but if it is displayed to the student, or if it records the conditioning column as Yes, it is wrong. The given condition is the "No" column, so the label "col_Yes" is inconsistent with the question.

Because the label names the wrong column, I treat it as a fault.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** P(serious | no seatbelt) = 80 / 200 = 0.4. The marked answer is right.

**Checking the feedback:**
- The fraction line `\tfrac{80}{200}` is correct.
- The explanation "200 casualties were not wearing seatbelts. Of those, 80 had serious injuries. P = 80/200 = 2/5" is correct, and 2/5 = 0.4 matches the marked answer.
- **Fault:** the [phase2] line `col_Yes` names the "Yes" (seatbelt worn) column as the conditioning column. The question conditions on "NOT wearing a seatbelt", which is the "No" column, and the working itself uses that column (total 200, serious 80). If this tag selects or highlights the Yes column, it points the student at the wrong group. That column has total 300 and 20 serious, which would give 20/300. So the line contradicts both the stated condition and the working.

FINAL: FAULT

### given-that: FAULT, level core.phase2, index 16 (bank array index)

**Question as sent:**

```
500 students — Phone usage in lessons and Grades
Rows: Grade. Columns: Phone in lessons?.
|  | Uses phone | No phone | Total |
|---|---|---|---|
| A/B | 20 | 130 | 150 |
| C/D | 40 | 110 | 150 |
| E/U | 140 | 60 | 200 |
| Total | 200 | 300 | 500 |

Given that: the student uses their phone in lessons

What is P(grade E or U | uses phone)?

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.7

**Feedback shown:**

```
[phase2]
col_No phone
the student uses their phone in lessons
What is P(grade E or U | uses phone)?
\tfrac{140}{200}
200 students use phones. 140 got grade E or U. P = 140/200 = 7/10 = 70%.
```

**Sonnet:** FAULT

The question asks for P(E/U | uses phone). The "Uses phone" column total is 200, and the E/U cell in that column is 140. So 140/200 = 0.7, which matches the marked answer.

The worked steps are correct: 200 students use phones, 140 of them are E/U, and 140/200 = 7/10 = 70%.

One line looks wrong. The first line of the feedback reads "col_No phone". This looks like a label or tag for the conditioning column, and it names the "No phone" column. The question conditions on "Uses phone", so this label contradicts both the question and the working, which uses the "Uses phone" column. If the student sees it, it is misleading. It could be an internal identifier, but it is displayed as part of the feedback, and it points to the wrong column.

FINAL: FAULT

**Opus:** FAULT

**Working:** 200 students use their phone in lessons, and 140 of them got E/U. So P(E/U | uses phone) = 140/200 = 0.7. The marked answer 0.7 is correct.

**Feedback check:**
- **"\tfrac{140}{200}"** and the explanation line ("200 students use phones. 140 got grade E or U. P = 140/200 = 7/10 = 70%") are correct and match the marked answer.
- **"col_No phone"** (phase2) is a fault. This line points the student to the "No phone" column. The condition is "uses phone", so the conditioning column should be "Uses phone", which is where the 200 and 140 come from. Highlighting "No phone" sends the student to the wrong column (total 300, E/U entry 60). It also contradicts the working that follows, which uses the Uses phone column.

FINAL: FAULT

### given-that: FAULT, level gcse.phase2, index 0 (bank array index)

**Question as sent:**

```
Students, revision class, maths pass/fail

100 students — Revision class and Maths result
Rows: Maths result. Columns: Took revision class?.
|  | Yes | No | Total |
|---|---|---|---|
| Pass | 30 | 30 | 60 |
| Fail | 10 | 30 | 40 |
| Total | 40 | 60 | 100 |

Given that: the student took the revision class

What is P(passed maths | took revision class)?
```

**Marked correct:** \tfrac{30}{40}

**Feedback shown:**

```
[phase2]
the student took the revision class
What is P(passed maths | took revision class)?
\tfrac{30}{40}
40 students took the revision class. Of those 40, 30 passed maths. P = 30/40 = 3/4.
col_No
\tfrac{30}{40}
\tfrac{30}{100}
\tfrac{30}{60}
\tfrac{40}{100}
```

**Sonnet:** FAULT

The question asks for P(pass | revision class). The revision class column totals 40, and 30 of those passed, so the answer is 30/40 = 3/4. This matches the marked answer.

Checking the feedback lines:
- The worked explanation is correct: 40 took the class, 30 of them passed, and 30/40 = 3/4.
- The line "col_No" looks like a stray internal label rather than a student-facing hint. It also contradicts the question, because the relevant column is "Yes", not "No". If it is shown to the student as a hint, it is misleading, since it points to the wrong column.
- The option list is repeated with no named slips, so there are no false statements there.

The "col_No" line is either a leaked label or an incorrect hint pointing to the "No" column. The correct conditioning column is "Yes", so this line is wrong or at least misleading.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** 40 students took the revision class (the Yes column total), and 30 of them passed. So P(pass | revision) = 30/40 = 3/4. The marked answer A, 30/40, is correct.

**Feedback check:**
- **Explanation line** ("40 students took the revision class. Of those 40, 30 passed maths. P = 30/40 = 3/4."): correct and reaches the marked answer.
- **Question, answer and option lines:** these simply repeat the question, answer and options, and are consistent.
- **"col_No" line:** this is a fault. It is a raw internal tag shown to the student, and it points to the **No** column. The condition "took revision class" means the **Yes** column (30 pass out of 40). If this tag highlights or refers to a column, it names the wrong one and contradicts the working. A student could be led to look at the No column, which gives 30/60 (distractor C). At best it is a stray label that should not appear in the feedback.

FINAL: FAULT

### given-that: FAULT, level gcse.phase2, index 14 (bank array index)

**Question as sent:**

```
Students, year group, hot/cold lunch

200 students — Year group and Lunch choice
Rows: Lunch. Columns: Year group.
|  | Year 10 | Year 11 | Total |
|---|---|---|---|
| Hot | 40 | 30 | 70 |
| Cold | 25 | 35 | 60 |
| Packed | 35 | 35 | 70 |
| Total | 100 | 100 | 200 |

Given that: the student is in Year 10

What is P(hot lunch | Year 10)?
```

**Marked correct:** \tfrac{40}{100}

**Feedback shown:**

```
[phase2]
the student is in Year 10
What is P(hot lunch | Year 10)?
\tfrac{40}{100}
100 students are in Year 10. Of those, 40 chose hot lunch. P = 40/100 = 2/5.
col_Year 11
\tfrac{40}{100}
\tfrac{40}{200}
\tfrac{40}{70}
\tfrac{100}{200}
```

**Sonnet:** FAULT

The question asks for P(hot | Year 10). The Year 10 column total is 100, and 40 of those students chose hot lunch. So the answer is 40/100 = 2/5, and the marked answer is correct.

The worked steps are right: 100 students are in Year 10, 40 of them chose hot, and 40/100 simplifies to 2/5.

One line is a problem. The feedback contains "col_Year 11", which looks like a stray field label or hint. It appears to point to the Year 11 column. The given condition is Year 10, so this would mislead a student if they saw it. It could be an internal tag that is not shown as a hint, but as presented it names the wrong column. The Year 11 column does not apply to this question, and the line contradicts the condition "the student is in Year 10".

The other lines are just the option list, with no named slips or explanations attached to the wrong options.

The working and the answer are correct. The "col_Year 11" line is inconsistent with the question, so I am flagging it.

FINAL: FAULT

**Opus:** FAULT

**Working:** The Year 10 column total is 100, and 40 of those students chose hot lunch. So P(hot | Year 10) = 40/100 = 2/5. The table is internally consistent (row and column sums check), and the marked answer A is correct.

**Feedback check:**
- **Explanation:** "100 students are in Year 10. Of those, 40 chose hot lunch. P = 40/100 = 2/5." This is correct.
- **Given condition, question and answer lines:** These match the question.
- **Option list:** This matches the question.
- **Line "col_Year 11":** This looks like the column reference or highlight that directs the student to the conditioning group. The condition is "the student is in Year 10", and the answer uses the Year 10 column (40 out of 100). Pointing to the Year 11 column contradicts both the given condition and the worked explanation. It would steer the student to 30/100 or the wrong column. It should reference Year 10.

FINAL: FAULT

### given-that: FAULT, level gcse.phase2, index 16 (bank array index)

**Question as sent:**

```
Students, handedness, wears glasses

160 students — Handedness and Glasses
Rows: Wears glasses?. Columns: Hand.
|  | Right | Left | Total |
|---|---|---|---|
| Yes | 35 | 15 | 50 |
| No | 85 | 25 | 110 |
| Total | 120 | 40 | 160 |

Given that: the student is left-handed

What is P(wears glasses | left-handed)?
```

**Marked correct:** \tfrac{15}{40}

**Feedback shown:**

```
[phase2]
the student is left-handed
What is P(wears glasses | left-handed)?
\tfrac{15}{40}
40 students are left-handed. Of those, 15 wear glasses. P = 15/40 = 3/8.
col_Right
\tfrac{15}{40}
\tfrac{15}{160}
\tfrac{15}{50}
\tfrac{40}{160}
```

**Sonnet:** FAULT

The question asks for P(wears glasses | left-handed). The left-handed column totals 40, and 15 of those wear glasses. So the answer is 15/40 = 3/8, and the marked answer is correct.

The worked step says "40 students are left-handed. Of those, 15 wear glasses. P = 15/40 = 3/8." This is accurate. 15/40 simplifies to 3/8.

There is one odd line in the feedback: "col_Right". It looks like a leftover internal label, probably a highlight or hint tag. It names the Right column, but the condition is left-handed, so the relevant column is Left. If this is shown to the student as a hint or highlight, it points to the wrong column and contradicts the working. It reads like a mislabelled field, either a wrong highlight target or a stray token. As displayed, it is inconsistent with the question.

The remaining lines just repeat the options, and no named slips or hints are given for them.

The "col_Right" line is the fault: it points to the Right column when the conditioning group is the Left column.

FINAL: FAULT

**Opus:** FAULT

**Working:** 40 students are left-handed, and 15 of those wear glasses. So P(glasses | left-handed) = 15/40 = 3/8. The marked answer, option A, is correct.

**Feedback check:**
- **Phase2 explanation line** ("40 students are left-handed. Of those, 15 wear glasses. P = 15/40 = 3/8."): correct, and it matches the marked answer.
- **Condition, question and answer lines:** consistent with the question.
- **"col_Right" line:** this appears to name the column the feedback focuses on or highlights. The condition is *left*-handed, so the relevant column is Left (15 and 40). Pointing to the Right column contradicts both the condition and the working. A student would be steered to the wrong column (35/120), and the line conflicts with the explanation beside it. It should be col_Left.
- **Option list lines:** they just repeat the options; nothing wrong.

FINAL: FAULT

### given-that: FAULT, level level4.phase2, index 3 (bank array index)

**Question as sent:**

```
3,000 items produced — Shift and Quality
Rows: Quality. Columns: Shift.
|  | Day | Evening | Night | Total |
|---|---|---|---|---|
| Pass | 900 | 750 | 600 | 2250 |
| Minor defect | 70 | 100 | 200 | 370 |
| Major defect | 30 | 50 | 300 | 380 |
| Total | 1000 | 900 | 1100 | 3000 |

Given that: the item was produced on the night shift

Find P(major defect | night shift).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.2727

**Feedback shown:**

```
[phase2]
col_Day,col_Evening
the item was produced on the night shift
Find P(major defect | night shift).
\tfrac{300}{1100}
1,100 items on night shift. 300 have major defects. P = 300/1100 = 3/11 ≈ 0.273.
```

**Sonnet:** FAULT

The question: P(major defect | night) = 300/1100 = 3/11 = 0.272727..., which to 4 decimal places is 0.2727. The marked answer is correct.

Checking the table: the night column sums to 600+200+300 = 1100, which is correct. The row totals are also correct (900+750+600 = 2250; 70+100+200 = 370; 30+50+300 = 380). The grand total is 3000.

Feedback lines:
- "col_Day,col_Evening" looks like a stray internal field label (perhaps meant to flag the columns that are ignored). It is not a mathematical statement, but it is odd text. If shown to the student it is confusing, though it is not a false claim.
- The working 300/1100 = 3/11 is correct.
- "≈ 0.273" is a correct rounding to 3 decimal places. However, the question asks for 4 decimal places, and the marked answer is 0.2727. The 0.273 is a coarser rounding that is consistent with 0.2727 but does not match the requested precision. A student typing 0.273 might be marked wrong, and the explanation does not reach the required form. This is a minor inconsistency in the explanation with respect to the instruction.

The stray "col_Day,col_Evening" is likely a rendering artefact of the conditioning-highlight data. The working never states the final answer in the requested format (0.2727), only 0.273, which is a mismatch with the marked answer's precision.

I judge this a minor fault: the explanation gives a final value that differs from the marked answer's stated precision, and the stray text is unexplained.

FINAL: FAULT

**Opus:** FAULT

**Fault: the final explanation line stops at 3 d.p.** It ends "P = 300/1100 = 3/11 ≈ 0.273."

- **Marked answer:** correct. On the night shift there are 1,100 items, and 300 of them have a major defect. P = 300/1100 = 3/11 = 0.272727…, which is 0.2727 to 4 d.p.
- **Table:** consistent. Rows sum to 2250, 370 and 380. Columns sum to 1000, 900 and 1100. The grand total is 3000.
- **`\tfrac{300}{1100}` line:** correct.
- **`col_Day,col_Evening` line:** reads as an internal label for the columns to ignore. It is not a false statement.
- **Explanation line:** the method and the fraction 3/11 are right. But the question asks for 4 d.p., and the game marks 0.2727. So the working never reaches the marked answer, and its rounding disagrees with the required precision. A student who copies 0.273 from the feedback would be marked wrong. That makes the line misleading against the marked answer, not merely terse.

FINAL: FAULT

### given-that: FAULT, level level4.phase2, index 14 (bank array index)

**Question as sent:**

```
2,000 motor operation periods
Total: 2000
Motor will fail (8%): 160
  then Vibration alarm triggered: 136
  then No alarm: 24
Motor OK (92%): 1840
  then Vibration alarm triggered: 92
  then No alarm: 1748

Given that: the vibration alarm triggers

Find P(motor will actually fail | alarm).

Give your answer as a decimal (to 4 decimal places if it does not end sooner).
```

**Marked correct:** 0.5965

**Feedback shown:**

```
[phase2]
none
the vibration alarm triggers
Find P(motor will actually fail | alarm).
\tfrac{136}{228}
228 alarms. 136 precede actual failures. P ≈ 0.597.
```

**Sonnet:** FAULT

The tree gives: failures 160, of which 136 have an alarm and 24 have none. Motor OK is 1840, of which 92 have an alarm and 1748 have none.

Total alarms = 136 + 92 = 228.

P(fail | alarm) = 136/228 = 34/57 = 0.596491..., which is 0.5965 to 4 decimal places.

The marked answer, 0.5965, is therefore correct, and the fraction 136/228 and the count of 228 alarms are also correct.

The fault is in the final line of the feedback, "P ≈ 0.597". This is 0.5965 rounded to 3 decimal places, but the question asks for 4 decimal places. The line also does not match the marked answer of 0.5965, so a student could be confused about which value to enter. The rounding itself is not wrong, since 0.5965 rounds to 0.596 or 0.597 depending on the unrounded value, and 0.596491 actually rounds to 0.596 at 3 decimal places. So "≈ 0.597" is also incorrectly rounded: 0.596491 rounds to 0.596, not 0.597.

FINAL: FAULT

**Opus:** FAULT

**Working:** There are 136 + 92 = 228 alarms. Of these, 136 precede a failure, so P(fail | alarm) = 136/228 = 0.596491… This is 0.5965 to 4 d.p., so the marked answer is right.

**Feedback lines:**
- The fraction 136/228 is correct.
- "228 alarms. 136 precede actual failures." is correct.
- "P ≈ 0.597" is wrong. 136/228 = 0.596491…, which is **0.596** to 3 d.p. The figure 0.597 comes from rounding the 4 d.p. answer 0.5965 a second time. This double-rounding error contradicts the true value and could mislead students about rounding.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 0 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

e^\pi
```

**Marked correct:** 23.1407

**Feedback shown:**

```
[fact]
e to the power pi is approximately 23.14. Gelfond's constant.
```

**Sonnet:** FAULT

e^π = 23.140692632779... To 5 decimal places, this is 23.14069.

The marked answer is 23.1407, which is only 4 decimal places. The question asks for 5 d.p., so the correct answer should be 23.14069. The marked answer is therefore inconsistent with the question's instruction. It may be that 23.1407 is accepted as a rounded form, but as written it does not meet the 5 d.p. requirement.

The feedback's fact line says "approximately 23.14", which is true (2 d.p.), and Gelfond's constant is indeed e^π. However, it is inconsistent with the marked answer's precision, and it doesn't give the 5 d.p. value.

The main fault is the marked answer: 23.1407 is not given to 5 d.p. (should be 23.14069).

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer is not given to 5 decimal places.**

e^π = 23.1406926…, so to 5 d.p. it is **23.14069**. The question explicitly asks for 5 decimal places, but the game marks **23.1407**, which is the value to 4 decimal places. A student who follows the instruction and enters 23.14069 could be marked wrong.

The feedback line itself is fine. [fact] "approximately 23.14" is true, and e^π is indeed Gelfond's constant.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 1 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\pi^e
```

**Marked correct:** 22.4592

**Feedback shown:**

```
[fact]
Pi to the power e is approximately 22.46. Less than e to the power pi.
```

**Sonnet:** FAULT

π^e: ln π = 1.1447298858; times e = 2.718281828 → 1.1447298858×2.718281828 = 3.11171... compute: 1.1447298858×2.718281828 = 2.718281828 + 0.1447298858×2.718281828 = 2.718281828 + 0.393405... (0.1447298858×2.718281828: 0.1×2.71828=0.271828; 0.0447298858×2.71828=0.121587) = 0.393415. Total 3.111697. e^3.111697 = e^3 × e^0.111697 = 20.0855 × 1.11817 = 22.459. So π^e ≈ 22.4592 is right.

The question asks for 5 decimal places, and the marked answer 22.4592 is given to 4 decimal places. The true value is 22.45915..., so to 5 dp it would be 22.45916 or similar. Marked answer 22.4592 is therefore not 5 dp, which is a fault in the answer format relative to the question.

Feedback: "approximately 22.46. Less than e to the power pi." e^π = 23.14069, so π^e < e^π is true. The 22.46 is a rounding to 2 dp, which is correct, but the feedback is inconsistent with the 5 dp requirement and the marked answer.

The marked answer, 22.4592, does not match the requested 5 decimal places. Even if it is a 4 dp value, the question asked for 5 dp, so this is a fault.

FINAL: FAULT

**Opus:** FAULT

**Working:** $\pi^e = 22.459157718\ldots$, which is **22.45916** to 5 decimal places. For comparison, $e^\pi = 23.14069\ldots$.

**Marked answer:** The question asks for 5 decimal places, so the answer should be 22.45916. The game marks 22.4592, which is only 4 decimal places. A student who correctly gives 22.45916 would not match the marked answer, so the marked answer is a fault.

**[fact] line:** "Pi to the power e is approximately 22.46" is true. "Less than e to the power pi" is also true, since 22.459 < 23.141. The line itself is fine, but it does not resolve the precision mismatch between the question and the marked answer.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 2 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

e^e
```

**Marked correct:** 15.1543

**Feedback shown:**

```
[fact]
e to the power e is approximately 15.15.
```

**Sonnet:** FAULT

e^e = e^2.718281828... Computing: ln(15.154262) = e? e^e ≈ 15.15426224147926. So to 5 d.p. it is 15.15426.

The marked answer is 15.1543, which is 4 d.p. (and rounded from 15.15426). The question asks for 5 decimal places, so the correct answer should be 15.15426. The marked answer 15.1543 is not the 5 d.p. value, so it is a fault.

The feedback's fact says "approximately 15.15", which is true as a 2 d.p. approximation but does not match the 5 d.p. requested, and is inconsistent with the marked answer's precision (15.1543).

**Fault:** the marked answer 15.1543 is only given to 4 d.p. (the question asks for 5 d.p., giving 15.15426). The [fact] line's 15.15 is also not to the requested precision.

FINAL: FAULT

**Opus:** FAULT

**Marked answer: wrong precision.** e^e = 15.1542622…, which is not exact, so the question asks for 5 decimal places. That gives **15.15426**. The game marks **15.1543**, which is the value to 4 decimal places. A student who correctly answers 15.15426 would not match the marked answer, and the marked answer breaks the question's own instruction.

**[fact] line: true but does not resolve this.** "e to the power e is approximately 15.15" is a correct statement. It does not show or support the required 5-decimal-place value, so it does not settle the precision problem above.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 3 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\pi^\pi
```

**Marked correct:** 36.4622

**Feedback shown:**

```
[fact]
Pi to the power pi is approximately 36.46.
```

**Sonnet:** FAULT

π^π ≈ 36.46215960720791...

The question asks for 5 decimal places, so the answer should be 36.46216. The game marks 36.4622, which is only 4 decimal places (36.4622 is 36.46216 rounded to 4 d.p.). So the marked answer does not meet the stated precision. The feedback says "approximately 36.46", which is true as a value, but it is only 2 d.p. and does not match the requested format.

The marked answer 36.4622 is inconsistent with the question's "5 decimal places" requirement, so this is a fault.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer is not given to 5 decimal places.**

π^π = e^(π ln π) ≈ e^3.5962735 ≈ 36.4621596…

To 5 decimal places this is **36.46216**.

- **Marked answer:** 36.4622 is the value to 4 decimal places. The question asks for 5. A student who correctly answers 36.46216 would not match what the game marks as correct.
- **[fact]** "Pi to the power pi is approximately 36.46": this is true. It gives no 5-decimal-place value, though, so nothing in the feedback supports the required answer 36.46216.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 4 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\ln(\pi)
```

**Marked correct:** 1.1447

**Feedback shown:**

```
[fact]
ln(pi) is approximately 1.145.
```

**Sonnet:** FAULT

ln(π) = 1.14472988585..., so to 5 decimal places it is 1.14473.

The marked answer is 1.1447, which is only 4 decimal places. The question asks for 5 d.p., so the correct answer should be 1.14473. The marked answer is therefore wrong, or at best under-precise.

The feedback line "approximately 1.145" is 3 d.p. and does not match the marked answer of 1.1447 (4 d.p.). It is also not the 5 d.p. value the question asks for. This is a rounding inconsistency across the feedback, the marked answer and the question.

FINAL: FAULT

**Opus:** FAULT

**Working:** ln(π) = 1.1447298858…, so to 5 decimal places it is **1.14473**.

**Marked answer:** 1.1447 is wrong for this question. The question asks for 5 decimal places, and 1.1447 is only 4. It is not a 5 d.p. value with a trailing zero dropped either, because 1.14470 ≠ 1.14473. A student who correctly enters 1.14473 could be marked against an answer that doesn't match.

**[fact] line:** "ln(pi) is approximately 1.145" is true as a 3 d.p. approximation. But it uses a third level of precision, different from both the question's 5 d.p. and the marked 4 d.p. answer. It never shows the required 5 d.p. value, so it doesn't support or explain the marked answer.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 5 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sum_{n=1}^{\infty} \dfrac{1}{n^2}
```

**Marked correct:** 1.6449

**Feedback shown:**

```
[fact]
The Basel problem -- solved by Euler in 1735.
```

**Sonnet:** FAULT

The sum is π²/6 ≈ 1.644934..., which to 5 decimal places is 1.64493. The question asks for 5 decimal places, but the marked answer is 1.6449, which is only 4 decimal places. Rounded to 4 d.p. it is 1.6449 (the next digit is 3), so the value is right but the precision does not match what was asked. A student who enters 1.64493 would be correct but might be marked wrong, and the marked answer contradicts the question's instruction.

The feedback line itself ("The Basel problem -- solved by Euler in 1735") is true: Euler announced the solution in 1734 and published it in 1735 (the paper was presented in 1735), so the date is acceptable. However, it gives no working and does not state the exact value π²/6 or the 5 d.p. result.

The fault is that the marked answer 1.6449 is not given to 5 decimal places as the question requires. It should be 1.64493.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer.** The sum is $\pi^2/6 = 1.6449340\ldots$. To 5 decimal places that is **1.64493**. The game marks **1.6449**, which has only 4 decimal places. It does not match the precision the question asks for, so a student who correctly gives 1.64493 could be marked wrong.

**[fact] line: OK.** It is true that Euler solved the Basel problem. The 1735 date is acceptable: he presented the solution in December 1735, though some sources give 1734. The line makes no claim about the value, so it does not contradict anything. There is no working shown to check.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 16 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\pi^3
```

**Marked correct:** 31.006

**Feedback shown:**

```
[fact]
Pi cubed is approximately 31.006. Just barely above 31.
```

**Sonnet:** FAULT

π^3 = 31.00627668...

The question asks for 5 decimal places if not exact, so the correct answer is 31.00628. The marked answer, 31.006, is only 3 decimal places. It is therefore not in the requested form, and it would not match 31.00628 if the game checks exact entries.

The feedback says "approximately 31.006", which is true as a rounding, but it doesn't meet the question's 5 d.p. requirement. "Just barely above 31" is a fair description, since 0.006 is small.

The marked answer and the feedback both ignore the 5 d.p. instruction in the question. This is a fault.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer does not follow the question's rounding instruction.**

π³ = 31.0062766… The question asks for 5 decimal places, so the answer should be **31.00628**.

- **Marked answer:** 31.006 is given to only 3 decimal places. It is not exact, so the question's own instruction requires 5 d.p. A student who correctly answers 31.00628 could be marked against an inconsistent key.
- **[fact] line:** "approximately 31.006" and "just barely above 31" are true statements. However, the line repeats the 3 d.p. value, so it reinforces the mismatch with the question's 5 d.p. instruction.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 17 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

e^3
```

**Marked correct:** 20.086

**Feedback shown:**

```
[fact]
e cubed is approximately 20.086. Just above 20.
```

**Sonnet:** FAULT

e^3 = 20.0855369..., so to 5 decimal places it is 20.08554.

The question asks for 5 decimal places if the value is not exact. The marked answer, 20.086, is only 3 decimal places, so it does not meet the instruction. The feedback also says "approximately 20.086" without giving the required 5 d.p. value.

The statement "Just above 20" is true but unhelpful. The main fault is that the marked answer and the fact line both ignore the requested precision.

FINAL: FAULT

**Opus:** FAULT

**Working.** $e^3 = 20.0855369\ldots$, so to 5 decimal places the answer is **20.08554**.

**Fault in the marked answer.** The question asks for 5 decimal places if the value is not exact. $e^3$ is irrational, so 5 d.p. applies. The game instead marks **20.086**, which is 3 d.p. This contradicts the question's own instruction. A student who correctly enters 20.08554 would not match it.

**[fact] line.** "e cubed is approximately 20.086. Just above 20." is true as a statement. However, it repeats the 3 d.p. value as though it were the required answer. It gives no 5 d.p. working, so it does not support a response that meets the question's precision requirement.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 18 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt[3]{12}
```

**Marked correct:** 2.2894

**Feedback shown:**

```
[fact]
The cube root of 12 is approximately 2.289.
```

**Sonnet:** FAULT

The cube root of 12: 2.289^3 = 2.289² × 2.289 = 5.239521 × 2.289 ≈ 11.9930. So it is slightly more than 2.289. The more precise value is 2.28943, since 2.2894^3 = 5.24135 × 2.2894 ≈ 11.9999 (5.24135236 × 2.2894 ≈ 11.99926...). Let me check this more carefully.

2.2894² = 5.24135236 (2.2894 × 2.2894: 2.2894 × 2 = 4.5788, × 0.2894 = 0.66255; total 5.24135). Then 5.24135236 × 2.2894 = 10.48270 + 5.24135 × 0.2894 = 1.516851; total 11.99955. So the cube is about 11.99955, slightly below 12. The derivative is 3x² ≈ 15.724, so the shortfall of 0.00045 gives an increment of about 0.0000286. The cube root is therefore about 2.289429.

To 5 d.p. this is 2.28943. The question asks for 5 decimal places, but the marked answer is 2.2894, which is only 4 d.p. The marked answer is not the 5 d.p. value, since 2.28943 ≠ 2.2894 as written (2.28940). This is a fault in the marked answer.

The feedback line says "approximately 2.289", which is 3 d.p. and does not match the requested 5 d.p. or the marked answer 2.2894. It is consistent in value but imprecise, and it gives no working.

Faults:
- The marked answer 2.2894 is at 4 d.p., not the 5 d.p. required (correct: 2.28943).
- The [fact] line gives 2.289, which doesn't match the marked answer or the requested precision.

FINAL: FAULT

**Opus:** FAULT

The marked answer is wrong: it is given to 4 decimal places when the question asks for 5.

**My working:** $\sqrt[3]{12} = 2.2894285\ldots$ This is not exact, so to 5 decimal places it is **2.28943**. As a check, $2.2894^3 \approx 11.99955$, which is just under 12. That confirms the next digits are about 0.0000286.

**Marked answer:** "2.2894" is $\sqrt[3]{12}$ rounded to 4 decimal places. A student who correctly enters 2.28943 would be marked against 2.2894.

**[fact]:** "The cube root of 12 is approximately 2.289" is true. But it gives only 3 decimal places, so it doesn't support or show the 5 dp answer the question asks for. It is not itself false.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 19 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt{e}
```

**Marked correct:** 1.6487

**Feedback shown:**

```
[fact]
The square root of e is approximately 1.649. Very close to the golden ratio, which is approximately 1.618.
```

**Sonnet:** FAULT

√e = e^0.5 ≈ 1.6487212707, so to 5 d.p. it is 1.64872.

The marked answer is 1.6487, which is only 4 decimal places. The question asks for 5 d.p., so the answer should be 1.64872. As written, 1.6487 does not match the required precision (unless the game accepts it as a tolerance match, but it is shown as the correct answer).

The fact line says "approximately 1.649". That is a 3 d.p. value, and it is not the same as the marked answer. It also says that 1.649 is "very close to the golden ratio, which is approximately 1.618". The difference is about 0.03, so calling it "very close" is a loose claim and slightly misleading. The golden ratio is 1.618 to 3 d.p., which is correct, but the comparison is weak.

Faults:
- The marked answer 1.6487 is not given to 5 d.p. as the question requires (it should be 1.64872).
- The fact line gives 1.649, which is inconsistent with the marked answer and with the required precision.
- The "very close to the golden ratio" comparison is misleading.

FINAL: FAULT

**Opus:** FAULT

**Working:** √e = e^0.5 = 1.6487212707…, so to 5 decimal places it is **1.64872**.

**Marked answer:** The question asks for 5 decimal places, but the game marks 1.6487, which has only 4. A student who correctly gives 1.64872 would not match the marked answer. This is a fault in the marked answer.

**[fact]**
- "The square root of e is approximately 1.649" is true (1.6487… rounds to 1.649).
- "Very close to the golden ratio, which is approximately 1.618" gives the golden ratio correctly. The two values differ by about 0.03, so "very close" is loose, but it is not a decisive error.

The fact line does not contradict anything. However, it gives a 3 d.p. value while the marked answer is 4 d.p. and the question asks for 5 d.p., which adds to the inconsistency around precision.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 21 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sin(1) \text{ (radians)}
```

**Marked correct:** 0.8415

**Feedback shown:**

```
[fact]
sin(1 radian) is approximately 0.841.
```

**Sonnet:** FAULT

sin(1) in radians is 0.841470985..., so to 5 decimal places it is 0.84147.

The question asks for 5 decimal places. The marked answer, 0.8415, is only 4 decimal places (rounded). The feedback line says "approximately 0.841", which is 3 decimal places. Neither matches the requested 5 d.p. value of 0.84147.

Faults:
- The marked answer 0.8415 is not given to 5 d.p., so it does not follow the question's instruction. The correct answer would be 0.84147.
- The [fact] line gives 0.841, which is at odds with the requested precision and with the 5 d.p. answer. It is also not the same as the marked answer 0.8415, so the two are inconsistent.

FINAL: FAULT

**Opus:** FAULT

**Working:** sin(1 rad) = 0.8414709848…, which is 0.84147 to 5 decimal places.

**Marked answer:** The game marks 0.8415 as correct. That is sin(1) rounded to 4 decimal places, but the question asks for 5 decimal places. The marked answer does not meet the question's own instruction and should be 0.84147. This is a fault.

**[fact] line:** "sin(1 radian) is approximately 0.841" is true. However, it gives yet another precision (3 dp) and does not show the student how to reach the 5 dp value the question asks for. So neither the fact nor the marked answer matches the required 0.84147.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 23 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\tan(\tfrac{\pi}{3})
```

**Marked correct:** 1.7321

**Feedback shown:**

```
[fact]
tan(60 degrees) = the square root of 3.
```

**Sonnet:** FAULT

The question asks for tan(π/3) to 5 decimal places if it is not exact. The exact value is √3 ≈ 1.7320508..., which rounds to 1.73205 at 5 d.p.

The marked answer is 1.7321, which is 4 d.p. (1.7321 = 1.73210 to 5 d.p.). That is not the correct 5 d.p. value, since 1.73205 ≠ 1.73210. So the marked answer does not meet the question's stated precision and is slightly wrong as a 5 d.p. answer.

The feedback line itself ("tan(60 degrees) = the square root of 3") is true, but it does not give the numerical value at the required precision and does not reach the marked answer of 1.7321. Because the marked answer conflicts with the question's rounding instruction, there is a fault.

FINAL: FAULT

**Opus:** FAULT

**Working:** $\tan(\tfrac{\pi}{3}) = \tan 60^\circ = \sqrt{3} = 1.7320508\ldots$ This is not exact, so to 5 decimal places it is **1.73205**.

**Marked answer:** The game marks 1.7321 as correct. That is $\sqrt{3}$ to 4 decimal places, not the 5 the question asks for. The marked answer is therefore wrong as stated. A student who correctly gives 1.73205 would not match it.

**Feedback, [fact] line:** "tan(60 degrees) = the square root of 3" is true. But it contradicts nothing only because it never shows a decimal value. Nothing in the feedback supports 1.7321 at the precision requested.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 29 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

2^{64}
```

**Marked correct:** 18400000000000000000

**Feedback shown:**

```
[fact]
2 to the power 64 is approximately 1.84 times 10 to the power 19. One less than this is the total number of grains on the whole chessboard.
```

**Sonnet:** FAULT

2^64 = 18,446,744,073,709,551,616. The marked answer 18400000000000000000 is only an approximation (3 s.f.), but the question says "give the value... if not exact, give to 5 decimal places". The exact value is an integer, so the exact answer should be 18446744073709551616. The marked answer is not the exact value, so it is wrong as the marked answer.

Feedback fact: "2^64 is approximately 1.84 × 10^19" is true. "One less than this is the total number of grains on the whole chessboard": the wheat and chessboard problem has 1+2+...+2^63 = 2^64 − 1 grains, which is true of 2^64 itself, but "this" is ambiguous. If "this" means 2^64, it is correct. It is fine.

The main fault: the marked answer 18400000000000000000 is a rounded approximation rather than the exact value 18446744073709551616. It contradicts the requirement to give the exact value when it is exact. The feedback also says "approximately", which confirms that the marked answer is not exact. The question's instructions imply an exact integer answer is expected.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** $2^{64} = 18\,446\,744\,073\,709\,551\,616$. This is a whole number, so its value is exact.

**Marked answer:** The game accepts 18400000000000000000. That is $2^{64}$ rounded to 3 significant figures, not its value. The question says to give the value, and to round only if it is not exact. $2^{64}$ is exact, so the answer should be 18446744073709551616. The marked answer is wrong.

**[fact] line:**
- "2 to the power 64 is approximately 1.84 times 10 to the power 19" is true.
- "One less than this is the total number of grains on the whole chessboard" is also true, since $1 + 2 + \dots + 2^{63} = 2^{64} - 1$.

**Inconsistency:** The fact line itself calls $1.84 \times 10^{19}$ an approximation. The game still marks that approximation correct for a question that asks for the exact value. Here the feedback contradicts the marked answer.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 33 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\int_0^1 x^x \, dx
```

**Marked correct:** 0.7834

**Feedback shown:**

```
[fact]
The 'sophomore's dream' -- no closed form.
```

**Sonnet:** FAULT

The integral of x^x from 0 to 1 is the sophomore's dream: it equals the sum over n≥1 of (-1)^(n+1) n^(-n) = 1 - 1/4 + 1/27 - 1/256 + ... ≈ 0.78343051...

To 5 decimal places the value is 0.78343. The question asks for 5 decimal places if the answer is not exact. The marked answer, 0.7834, is only 4 decimal places, so it does not meet the requested precision.

Checking the value: 1 - 0.25 = 0.75; + 0.037037 = 0.787037; - 0.00390625 = 0.78313075; + 0.00032 = 0.78345075; - 0.0000214335 = 0.78342932; + 0.00000121 = 0.78343053. So the value is 0.78343.

The marked answer 0.7834 is 4 d.p. and contradicts the question's instruction. It could be accepted as a truncation, but it is not the required 5 d.p. form, so this is a fault in the marked answer.

The feedback line itself ("sophomore's dream -- no closed form") is broadly true, though the sophomore's dream is really the series identity. It gives no working.

FINAL: FAULT

**Opus:** FAULT

**Marked answer: fault.** The integral is $\int_0^1 x^x\,dx = \sum_{n\ge1}(-1)^{n+1}n^{-n} = 0.7834305\ldots$ Since the value is not exact, the question asks for 5 decimal places, which gives **0.78343**. The game marks 0.7834, which is only 4 decimal places. It does not meet the question's own instruction, and a student who correctly answers 0.78343 could be treated as wrong.

**[fact] line: fine.** "Sophomore's dream" is the right name for this integral. "No closed form" is the standard informal claim: there is no elementary antiderivative, and the value is usually written as the series above.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 34 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\int_0^{\infty} e^{-x^2} dx
```

**Marked correct:** 0.8862

**Feedback shown:**

```
[fact]
The Gaussian integral.
```

**Sonnet:** FAULT

The integral equals √π/2 ≈ 0.886226925..., so to 5 decimal places it is 0.88623.

The marked answer is 0.8862, which is only 4 decimal places. The question explicitly asks for 5 d.p. when the value is not exact. The value is not exact (it is √π/2, irrational in decimal form), so 0.8862 does not meet the requested precision. The correct 5 d.p. answer is 0.88623. The marked answer is therefore wrong or at least inconsistent with the question's instruction.

The feedback line "The Gaussian integral." is true but gives no working. It is not false, but it does not support the marked answer, and it does not mention the 5 d.p. rounding.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** $\int_0^{\infty} e^{-x^2}\,dx = \tfrac{\sqrt{\pi}}{2} \approx 0.886226\ldots$, which is **0.88623** to 5 decimal places.

**Marked answer (fault).** The game accepts 0.8862, which is wrong in either reading of the question:
- **It is not to 5 decimal places.** It has only 4, and 0.88623 is the correct 5 d.p. value.
- **It is not the exact value.** The integral has the exact form $\tfrac{\sqrt{\pi}}{2}$, so under the question's own instruction ("if it is not exact…") the expected answer could be that closed form.

**[fact] "The Gaussian integral."** This is broadly fine as a label. Strictly, the Gaussian integral is $\int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}$, and this question is half of it. That is terse but not false.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 35 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

1 - \dfrac{1}{e}
```

**Marked correct:** 0.6321

**Feedback shown:**

```
[fact]
As n gets large, P(at least one fixed point in a random permutation of n objects) approaches this.
```

**Sonnet:** FAULT

The value of 1 - 1/e is 1 - 0.36787944... = 0.63212056, which is 0.63212 to 5 decimal places.

The marked answer is 0.6321, which is only 4 decimal places. The question asks for 5 decimal places, so the marked answer does not match the required format. It should be 0.63212.

The fact line is a true statement. The probability that a random permutation has at least one fixed point tends to 1 - 1/e, so the derangement probability tends to 1/e.

The fault is therefore in the marked answer, which is given to the wrong precision. If the game accepts only 0.6321, a student who correctly writes 0.63212 would be marked wrong.

FINAL: FAULT

**Opus:** FAULT

**Working:** $1/e = 0.3678794\ldots$, so $1 - 1/e = 0.6321205588\ldots$. To 5 decimal places this is **0.63212**.

**Marked answer:** The game marks **0.6321** as correct. That is 4 decimal places, but the question asks for 5. The marked answer does not match the question's own rounding instruction, and it should be 0.63212. This is a fault.

**[fact] line:** True. The probability that a random permutation of n objects has at least one fixed point is $1 - \sum_{k=0}^{n} \frac{(-1)^k}{k!}$, and this tends to $1 - 1/e$ as n grows. It is consistent with the question.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 36 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\dfrac{1}{e}
```

**Marked correct:** 0.3679

**Feedback shown:**

```
[fact]
P(no fixed point) for large n.
```

**Sonnet:** FAULT

1/e = 0.367879441..., so to 5 decimal places it is 0.36788. The marked answer, 0.3679, is only 4 decimal places (rounded 0.3679). The question asks for 5 decimal places, so the marked answer does not meet the requirement.

The feedback line, "P(no fixed point) for large n", is a true fact: the probability that a random permutation has no fixed point (a derangement) tends to 1/e. It is not a worked step, though, and it does not address the rounding issue.

The fault is in the marked answer. 0.3679 is not given to 5 d.p., and the correct 5 d.p. value is 0.36788.

FINAL: FAULT

**Opus:** FAULT

**My working:** $1/e = 0.3678794\ldots$. To 5 decimal places that is **0.36788**.

**Marked answer:** The game marks 0.3679, which is only 4 decimal places. The question says to give a non-exact value to 5 decimal places, so the marked answer contradicts the question. A student who correctly enters 0.36788 may be marked wrong. This is a fault in the marked answer.

**[fact]** "P(no fixed point) for large n." This is true. The probability that a random permutation of $n$ items has no fixed point (a derangement) tends to $1/e$ as $n$ grows. The line is terse but correct.

FINAL: FAULT

### higher-power: FAULT, level ALEVEL_CARDS, index 38 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\prod_{p \text{ prime}} \dfrac{1}{1-p^{-2}}
```

**Marked correct:** 1.6449

**Feedback shown:**

```
[fact]
Euler's product formula connects primes to pi.
```

**Sonnet:** FAULT

The product over primes of 1/(1-p^{-2}) equals ζ(2) = π²/6 ≈ 1.644934...

To 5 decimal places this is 1.64493. The marked answer is 1.6449, which is only 4 decimal places. The question explicitly asks for 5 decimal places, so the marked answer does not follow the instruction. If the game compares answers strictly, 1.64493 would be expected, and 1.6449 is at best a truncated or less precise form.

The feedback line: "Euler's product formula connects primes to pi." This is true in spirit (ζ(2) = π²/6), though it is vague. It does not contradict anything. But the marked answer's precision is inconsistent with the question's requirement of 5 d.p.

Also, the value is not exact in decimal form, though π²/6 is an exact value; the question asks for a decimal to 5 d.p. if not exact, so 1.64493 is the expected form.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer does not match the precision the question asks for.**

**Working.** By Euler's product formula,
$\prod_p \frac{1}{1-p^{-2}} = \zeta(2) = \frac{\pi^2}{6} = 1.6449340668\ldots$

- The exact value is $\pi^2/6$.
- As a decimal it does not terminate. The question says to give non-exact values to 5 decimal places, which is **1.64493**.

**Marked answer.** The game accepts 1.6449. That is 4 decimal places, not the 5 the question asks for. A student who correctly gives 1.64493 would not match it, so the marked answer contradicts the question's own instruction. It should be 1.64493, or the exact form $\pi^2/6$.

**[fact] line.** "Euler's product formula connects primes to pi" is true. The product over primes equals $\zeta(2) = \pi^2/6$. This line has no fault.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 6 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

2^{32}
```

**Marked correct:** 4294967296

**Feedback shown:**

```
[fact]
2 to the power 32 is approximately 4.3 billion. The max 32-bit value.
```

**Sonnet:** FAULT

2^32 = 4,294,967,296, so the marked answer is correct.

The feedback says it is "approximately 4.3 billion", which is true as a rounding (4.29 billion rounds to 4.3 billion).

The feedback then says "The max 32-bit value." This is slightly loose. The maximum unsigned 32-bit integer is 2^32 − 1 = 4,294,967,295, not 2^32. So 2^32 is the number of distinct 32-bit values, or one more than the maximum. Stated as it is, the line says 2^32 is the max 32-bit value, which is false. A careful teacher would flag this as a factual error, even though it is a common loose phrasing.

The question asks for an exact value, and the feedback calls it "approximately", which is harmless as a side note. The inaccurate "max" claim is the fault.

FINAL: FAULT

**Opus:** FAULT

**Working.** $2^{32} = (2^{16})^2 = 65536^2 = 4294967296$, which is exact. The marked answer is correct.

**[fact] line 1:** "approximately 4.3 billion" is true.

**[fact] line 2:** "The max 32-bit value" is false. The largest value a 32-bit unsigned integer can hold is $2^{32} - 1 = 4294967295$. $2^{32}$ is the number of distinct 32-bit values, not the maximum. Presenting $2^{32}$ itself as the max is an off-by-one error that teaches a wrong fact. It also does not match the exact value just computed.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 9 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt{200}
```

**Marked correct:** 14.142

**Feedback shown:**

```
[fact]
The square root of 200 = 10 times the square root of 2, which is approximately 14.142.
```

**Sonnet:** FAULT

√200 = 10√2 ≈ 14.14214 (5 d.p.). The question asks for 5 decimal places, since √200 is irrational and so not exact.

The marked answer, 14.142, is only 3 decimal places. It does not follow the instruction to give 5 d.p., so the marked answer is wrong or at least inconsistent with the question. The feedback's "approximately 14.142" also does not give the 5 d.p. value, 14.14214.

The identity √200 = 10√2 is correct, but the rounding does not meet the question's requirement.

FINAL: FAULT

**Opus:** FAULT

**Working:** $\sqrt{200} = \sqrt{100 \times 2} = 10\sqrt{2} \approx 14.1421356\ldots$ This is not exact, so to 5 decimal places the answer is **14.14214**.

**Marked answer:** 14.142 is wrong. It is given to 3 decimal places, but the question asks for 5. A student who correctly enters 14.14214 could be marked wrong against it.

**[fact] line:** "$10\sqrt{2}$" is correct. However, "approximately 14.142" repeats the 3 d.p. value. That clashes with the question's instruction to give 5 decimal places, so the feedback reinforces the wrong rounding instead of showing 14.14214.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 13 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\ln(2)
```

**Marked correct:** 0.6931

**Feedback shown:**

```
[fact]
The natural log of 2. Doubling time = 0.693 / rate.
```

**Sonnet:** FAULT

ln(2) = 0.693147..., so to 5 decimal places it is 0.69315.

The marked answer is 0.6931, which is only 4 decimal places. The question asks for 5 d.p. if not exact, and ln 2 is irrational, so the correct answer should be 0.69315. The marked answer is therefore wrong (or under-rounded), and it contradicts the instruction.

The fact line is fine in itself: doubling time ≈ 0.693 / rate is a true approximation (ln 2 / r). But it is a loose, rounded value and does not match the marked answer's precision.

The marked answer does not satisfy the question's rounding requirement.

FINAL: FAULT

**Opus:** FAULT

**Working:** ln 2 = 0.693147…, so to 5 decimal places the answer is **0.69315**.

**Marked answer:** 0.6931 is wrong. It has only 4 decimal places, which breaks the question's instruction to give 5. It is also truncated rather than rounded: 0.6931|47 would round to 0.69315. A student who correctly enters 0.69315 would not match the marked answer.

**[fact] line:** "The natural log of 2" is true. "Doubling time = 0.693 / rate" is a valid rule of thumb for continuous growth with the rate as a decimal. The line is not wrong in itself, but nothing in the feedback gives or supports the 5 d.p. value, so nothing corrects the marked answer.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 14 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\ln(10)
```

**Marked correct:** 2.3026

**Feedback shown:**

```
[fact]
ln(10) is approximately 2.303.
```

**Sonnet:** FAULT

ln(10) = 2.302585093..., so to 5 decimal places it is 2.30259.

The question asks for 5 decimal places, but the marked answer is 2.3026, which is only 4 decimal places. The correct 5 d.p. value is 2.30259, so the marked answer does not match the instruction. This is a fault.

The [fact] line says "approximately 2.303", which is 3 d.p. It is a true approximation, but it doesn't match the required 5 d.p. and is inconsistent with the marked answer of 2.3026 (4 d.p.). It gives the student no support for reaching the required precision.

FINAL: FAULT

**Opus:** FAULT

**Working:** ln(10) = 2.302585093…, so to 5 decimal places it is **2.30259**.

**Marked answer:** 2.3026 is ln(10) rounded to 4 decimal places, not the 5 the question asks for. The correct 5 d.p. value is 2.30259. A student who correctly answers 2.30259 would not match what the game accepts, and 2.3026 itself breaks the question's own rounding instruction. This is a fault in the marked answer.

**[fact] line:** "ln(10) is approximately 2.303" is a true statement. However, it gives a third precision (3 d.p.), different from both the question's 5 d.p. and the marked 4 d.p. That adds to the inconsistency rather than reinforcing the required answer.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 15 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

1.05^{10}
```

**Marked correct:** 1.6289

**Feedback shown:**

```
[fact]
5% compound for 10 years: 1 pound becomes 1.63 pounds.
```

**Sonnet:** FAULT

1.05^10 = 1.628894627 (exact value 1.62889462677744140625). The question says that if it is not exact, give it to 5 decimal places, which would be 1.62889. The marked answer is 1.6289, which is 4 decimal places. That is the wrong rounding, and 1.6289 is not what the question asks for.

The value 1.6289 is also not exact. Written to 5 d.p. it would be 1.62889, and 1.6289 is only the same value if the trailing zero is dropped (1.62890). But 1.62890 is not the correct 5 d.p. value, because 1.628894... rounds to 1.62889.

So the marked answer contradicts the question's stated rounding. The fact line says "1 pound becomes 1.63 pounds", which is true to 2 d.p., so it is not wrong in itself, but it does not support the marked answer.

Fault: the marked answer 1.6289 does not match the required 5 d.p. answer of 1.62889.

FINAL: FAULT

**Opus:** FAULT

**Marked answer: wrong.** Working it directly, $1.05^{10} = 1.62889462677744140625$. This is a terminating decimal with 20 decimal places, so the question asks for 5 decimal places. That gives **1.62889**. The game's answer, 1.6289, is rounded to 4 decimal places. It is neither the exact value nor the requested 5 d.p. value.

**[fact] line: fine.** "1 pound becomes 1.63 pounds" is a correct 2 d.p. rounding of $1.05^{10}$. It is consistent with the true value, though it gives no support for the marked 1.6289 being the required answer.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 16 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

1.1^{10}
```

**Marked correct:** 2.5937

**Feedback shown:**

```
[fact]
10% compound for 10 years more than doubles.
```

**Sonnet:** FAULT

1.1^10 = 2.5937424601 exactly. The exact value is 2.5937424601, which has 10 decimal places, so it is not exact to 5 d.p. and should be given as 2.59374 to 5 d.p.

The marked answer, 2.5937, is only 4 d.p. (the 5 d.p. value is 2.59374). The question explicitly asks for 5 decimal places when the value is not exact. So the marked answer does not meet the requested format, unless it is one of several options and the others are worse. As given, it looks wrong.

The fact line, "10% compound for 10 years more than doubles", is true (2.59 > 2). The fault is in the marked answer's precision.

FINAL: FAULT

**Opus:** FAULT

**Working:** $1.1^{10} = 2.5937424601$. This is an exact terminating decimal, so the question asks for 2.5937424601. Even read as a 5 d.p. answer, it should be 2.59374.

**Marked answer:** 2.5937 is wrong. It is neither the exact value nor correct to 5 decimal places; it has only 4 decimal places. A student who gives the exact value or 2.59374 would be marked against the game.

**[fact]:** "10% compound for 10 years more than doubles" is true, since the multiplier is about 2.59. This line is fine.

The fault is in the marked answer itself.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 17 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

0.95^{20}
```

**Marked correct:** 0.3585

**Feedback shown:**

```
[fact]
5% annual decline over 20 years: only 35.8% left.
```

**Sonnet:** FAULT

0.95^20 = ?

0.95^2 = 0.9025
0.95^4 = 0.81450625
0.95^5 = 0.7737809375
0.95^10 = 0.598736939...
0.95^20 = 0.598736939^2 = 0.358485922...

So 0.95^20 ≈ 0.35849 to 5 d.p. (0.358485922 rounds to 0.35849).

The question asks for 5 decimal places if not exact. The marked answer is 0.3585, which is only 4 d.p. (0.3585 is 0.35849 rounded to 4 d.p.). The marked answer therefore does not follow the instruction: it should be 0.35849. Though 0.3585 equals 0.35850 at 5 d.p., which differs from the correct 0.35849.

The feedback "35.8% left" is also a truncation: 35.85% rounds to 35.8% or 35.9%? 35.8486% to 1 d.p. is 35.8%, so that's fine. But the marked answer itself is not the correct 5 d.p. value.

Fault: the marked answer 0.3585 is not to 5 d.p. and differs from the correct 0.35849.

FINAL: FAULT

**Opus:** FAULT

**Working:** $0.95^{20} = e^{20\ln 0.95} = e^{-1.025866} \approx 0.3584859\ldots$. To 5 decimal places that is **0.35849**.

**Marked answer:** The game marks **0.3585** as correct. That is the value to 4 decimal places, not the 5 the question asks for. The student is told to give 5 d.p., but the marked answer disagrees with that instruction, so a correct answer of 0.35849 could be at odds with the key. This is a fault in the marked answer.

**[fact]:** "5% annual decline over 20 years: only 35.8% left" is true, since 0.35849 is 35.8% to 1 d.p.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 18 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

1.02^{35}
```

**Marked correct:** 1.9999

**Feedback shown:**

```
[fact]
At 2% growth, 35 years to double. Rule of 70: 70 / rate.
```

**Sonnet:** FAULT

1.02^35: ln1.02 = 0.0198026; ×35 = 0.693092; e^0.693092 = 2 × e^(−0.000055) ≈ 2×0.999945 = 1.99989. So 1.02^35 ≈ 1.99989 to 5 dp.

The marked answer is 1.9999, which is the value to 4 dp, not 5 dp. The question asks for 5 decimal places. Checking more precisely: ln1.02 = 0.019802627; ×35 = 0.69309195. ln2 = 0.69314718. Difference = −0.00005523. e^(−0.00005523) = 0.99994477. Times 2 = 1.99988954. To 5 dp this is 1.99989. The marked answer 1.9999 is not the 5 dp value (1.99989), though it is numerically equal to 1.99990, which differs from 1.99989.

The fact line: "At 2% growth, 35 years to double. Rule of 70: 70/rate" gives 70/2 = 35, which is consistent as an approximation. But it says "to double", which is approximate, since the value is 1.99989, not exactly 2. That is acceptable as a rule of thumb, but it is not exact.

Main fault: the marked answer 1.9999 does not match the required 5 d.p. value 1.99989.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer is not given to 5 decimal places.**

**My working:** ln(1.02) ≈ 0.0198026, and 35 × 0.0198026 ≈ 0.693092. That is just below ln 2 ≈ 0.693147. So 1.02³⁵ ≈ 2 × e^(−0.0000552) ≈ 1.9998896, which is **1.99989** to 5 d.p.

- **Marked answer:** The game accepts 1.9999. That is only 4 decimal places, but the question asks for 5. The correct answer is 1.99989.
- **[fact] line:** It is fine as an approximation. The rule of 70 gives 70/2 = 35 years, and 1.02³⁵ ≈ 1.99989 is very nearly 2. It does say "35 years to double" as though doubling is exact, when it is slightly short of double. A brief "about" would help, but this is not a fault on its own.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 20 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

e^2
```

**Marked correct:** 7.389

**Feedback shown:**

```
[fact]
e squared is approximately 7.389. Between 7 and 8.
```

**Sonnet:** FAULT

The question asks for e^2 to 5 decimal places if it is not exact. e^2 = 7.38905609893..., so to 5 d.p. it is 7.38906.

The marked answer, 7.389, is only 3 d.p. It does not meet the 5 d.p. requirement. Since 7.389 is not the same as 7.38906, a student who gives the correct 5 d.p. value could be marked wrong, or the 3 d.p. value could be accepted incorrectly.

The [fact] line says "approximately 7.389. Between 7 and 8." Both statements are true, but the line does not give the 5 d.p. value the question asks for. It is consistent with the marked answer, but the marked answer itself does not follow the question's instruction.

The marked answer does not follow the rounding instruction, so this is a fault.

FINAL: FAULT

**Opus:** FAULT

The question asks for 5 decimal places, so the marked answer does not meet its own instruction.

**Working:** $e^2 = 7.3890560989\ldots$ This is not exact. To 5 decimal places it is **7.38906**.

**Marked answer (fault):** The game marks **7.389** as correct, which is only 3 decimal places. The correct 5 d.p. answer is 7.38906. A student who answers 7.38906 as instructed could be marked wrong, and 7.389 should not be accepted as the 5 d.p. value.

**[fact] line:** "e squared is approximately 7.389. Between 7 and 8." Both statements are true. But the line reinforces the 3 d.p. value instead of the 5 d.p. value the question asks for.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 21 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

3\pi
```

**Marked correct:** 9.4248

**Feedback shown:**

```
[fact]
3 times pi is approximately 9.425. Slightly less than pi squared.
```

**Sonnet:** FAULT

3π = 9.42477796..., so to 5 d.p. it is 9.42478. The marked answer, 9.4248, is only 4 d.p., so it does not meet the question's requirement of 5 decimal places. (Possibly the game accepts it as equivalent, but as stated it is wrong.)

The feedback says "approximately 9.425", which is 3 d.p. and is inconsistent with both the marked answer and the 5 d.p. instruction.

"Slightly less than pi squared": π² ≈ 9.8696. 9.4248 is less than 9.8696, but the difference is about 0.445, which is not "slightly" and is a pointless comparison. It is true that 3π < π², but the comparison is misleading.

FINAL: FAULT

**Opus:** FAULT

**Working:** 3π = 9.424777…, which is **9.42478** to 5 decimal places.

**Marked answer:** This is a fault. The game accepts 9.4248, but that is 3π to 4 decimal places. The question explicitly asks for 5 decimal places, so the correct answer is 9.42478. The marked answer contradicts the question's own instruction.

**[fact] line, "approximately 9.425":** True as a rounded value (3 d.p.). It is consistent with 9.42478.

**[fact] line, "Slightly less than pi squared":** True. π² ≈ 9.8696, and 3π < π² because π > 3. The gap is about 0.44, so "slightly" is loose but not false.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 22 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\varphi^2
```

**Marked correct:** 2.618

**Feedback shown:**

```
[fact]
The golden ratio squared = the golden ratio + 1 = 2.618.
```

**Sonnet:** FAULT

φ = (1+√5)/2 ≈ 1.6180339887. φ² = φ + 1 ≈ 2.6180339887, which is 2.61803 to 5 decimal places.

The question asks for 5 decimal places if the value is not exact. φ² is irrational, so it is not exact. The marked answer 2.618 is only 3 decimal places. Strictly, 2.618 is 2.61800 at 5 d.p., which is not the correct 5 d.p. value (2.61803). So the marked answer does not meet the requested precision. The feedback also states "= 2.618" as though it were the value, which is a truncation and not 5 d.p.

A mathematically consistent answer would be 2.61803. The marked answer is therefore a fault, and the feedback inherits it.

The identity φ² = φ + 1 is correct.

FINAL: FAULT

**Opus:** FAULT

**My working:** φ = (1 + √5)/2 ≈ 1.6180339887. Because φ² = φ + 1, φ² ≈ 2.6180339887. This is irrational, so it is not exact. To 5 decimal places it is **2.61803**.

**Marked answer:** 2.618 is wrong as marked. The question tells the student to give an inexact value to 5 decimal places. 2.618 is only 3 decimal places (2.61800 at 5 d.p. is not the right value). A student who correctly writes 2.61803 would not match the game's answer.

**[fact] line:** "The golden ratio squared = the golden ratio + 1 = 2.618."
- The identity φ² = φ + 1 is correct.
- "= 2.618" states an approximation as an exact equality. φ² is irrational, so it should be "≈".
- The value is also given to 3 d.p., which contradicts the 5 d.p. the question asks for. It should read ≈ 2.61803.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 24 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt{2} + \sqrt{3}
```

**Marked correct:** 3.1463

**Feedback shown:**

```
[fact]
The square root of 2 + the square root of 3 is approximately 3.146. Astonishingly close to pi!
```

**Sonnet:** FAULT

√2 ≈ 1.41421356 and √3 ≈ 1.73205081, so the sum is 3.14626437. To 5 decimal places that is 3.14626.

The marked answer is 3.1463, which is only 4 decimal places. The question asks for 5 decimal places, so the marked answer does not meet the stated rounding requirement. It should be 3.14626.

The feedback says "approximately 3.146", which is a correct 3 d.p. value. It does not match the 5 d.p. requested, though, and it contradicts the marked answer of 3.1463. The "close to pi" remark is fair, since pi is 3.14159 and the difference is about 0.0047. "Astonishingly" is just a flourish.

Faults:
- The marked answer 3.1463 is not given to 5 d.p. The correct value is 3.14626.
- The [fact] line gives 3.146, which is inconsistent with both the marked answer and the question's required precision.

FINAL: FAULT

**Opus:** FAULT

**Working:** √2 ≈ 1.4142136 and √3 ≈ 1.7320508, so √2 + √3 ≈ 3.1462644. The sum is irrational, so it must be given to 5 decimal places: **3.14626**.

- **Marked answer:** 3.1463 is given to 4 decimal places, not the 5 the question asks for. The correct 5 d.p. value is 3.14626. A student who answers 3.14626 as instructed would not match the marked answer.
- **[fact] line:** "approximately 3.146" is true. "Astonishingly close to pi" is hyperbole: π ≈ 3.14159, a difference of about 0.0047. It is still a fair informal remark, so the line itself is not a fault.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 25 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt{7}
```

**Marked correct:** 2.6458

**Feedback shown:**

```
[fact]
The square root of 7 is approximately 2.646.
```

**Sonnet:** FAULT

√7 = 2.6457513..., so to 5 decimal places it is 2.64575.

The marked answer, 2.6458, is only 4 decimal places. The question asks for 5 d.p., so the marked answer does not meet the instruction (the correct answer would be 2.64575).

The feedback line says "approximately 2.646", which is 3 d.p. It is a true approximation but contradicts the required precision and does not match the marked answer of 2.6458. The feedback and the marked answer are therefore inconsistent with each other and with the question.

FINAL: FAULT

**Opus:** FAULT

**Working:** $\sqrt{7} = 2.6457513\ldots$, so to 5 decimal places it is **2.64575**.

**Marked answer (fault):** 2.6458 is $\sqrt{7}$ to 4 decimal places, not the 5 the question asks for. A student who correctly gives 2.64575 would not match the marked answer.

**[fact] line (fault):** "approximately 2.646" is true as a rounding of $\sqrt{7}$. However, it is given to 3 decimal places. That disagrees with both the marked answer (4 dp) and the question's instruction (5 dp). It does not support the required answer of 2.64575.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 26 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

3\sqrt{2}
```

**Marked correct:** 4.2426

**Feedback shown:**

```
[fact]
3 times the square root of 2 is approximately 4.243. The diagonal of a 3x3 square.
```

**Sonnet:** FAULT

3√2 = 3 × 1.41421356... = 4.24264069..., so to 5 d.p. it is 4.24264.

The marked answer is 4.2426, which is only 4 d.p. The question asks for 5 decimal places, so the marked answer does not match the instruction. It should be 4.24264.

The feedback says "approximately 4.243", which is 3 d.p. This contradicts both the question's instruction and the marked answer of 4.2426. It is also a rounding of a different precision from the answer shown.

The claim "The diagonal of a 3x3 square" is true, since the diagonal is 3√2.

So the marked answer has the wrong precision, and the feedback gives a different rounding (4.243) from the marked answer (4.2426).

FINAL: FAULT

**Opus:** FAULT

**Working:** $3\sqrt{2} = 3 \times 1.41421356\ldots = 4.2426406\ldots$. This is not exact, so to 5 decimal places it is **4.24264**.

- **Marked answer:** This is a fault. The game accepts 4.2426, which has only 4 decimal places. The question asks for 5 decimal places, so the correct answer is 4.24264. A student who gives 4.24264 as instructed could be marked wrong.
- **[fact] line 1:** "approximately 4.243" is true as a 3 d.p. rounding. However, it does not match either the 5 d.p. answer the question asks for or the 4.2426 the game marks correct. This adds to the confusion about the required precision.
- **[fact] line 2:** "The diagonal of a 3x3 square" is correct, since $\sqrt{3^2+3^2} = 3\sqrt{2}$.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 27 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\sqrt{50}
```

**Marked correct:** 7.0711

**Feedback shown:**

```
[fact]
The square root of 50 = 5 times the square root of 2, which is approximately 7.071. Very close to 7.
```

**Sonnet:** FAULT

The question asks for the answer to 5 decimal places. √50 = 7.0710678..., which to 5 d.p. is 7.07107. The game marks 7.0711, which is only 4 d.p. (7.0711 is 7.07107 rounded to 4 d.p.). So the marked answer does not match the instruction given in the question.

The feedback itself says "approximately 7.071", which is 3 d.p. and does not match the required 5 d.p. or the marked answer 7.0711. The statement √50 = 5√2 is correct, and 7.071 is a true approximation, but it is inconsistent with the requested precision and with the marked answer of 7.0711 (which differs in the number of decimal places shown).

Faults:
- Marked answer: 7.0711 is not given to 5 d.p.; the correct value is 7.07107.
- Feedback [fact]: gives 7.071 (3 d.p.), inconsistent with the 5 d.p. instruction and with the marked answer.

FINAL: FAULT

**Opus:** FAULT

**Working:** √50 = 5√2 = 7.0710678…, which is **7.07107** to 5 decimal places.

**Faults:**
- **Marked answer:** 7.0711 is given to 4 decimal places. The question asks for 5 decimal places, so the correct answer is 7.07107. A student who correctly enters 7.07107 would not match the marked answer.
- **[fact]:** The statements are true: √50 = 5√2 ≈ 7.071, and that is very close to 7. But the line gives only 3 decimal places. It never shows the required 5 dp value, and it does not resolve the mismatch with the question's instruction. It neither reaches nor supports the marked 7.0711.

FINAL: FAULT

### higher-power: FAULT, level GCSE_CARDS, index 35 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\left(\tfrac{3}{2}\right)^{12}
```

**Marked correct:** 129.746

**Feedback shown:**

```
[fact]
Twelve perfect fifths almost equals seven octaves (128).
```

**Sonnet:** FAULT

(3/2)^12 = 531441/4096 = 129.746337890625.

The question asks for the value to 5 decimal places if it is not exact. The value is not exact, since 531441/4096 has a non-terminating decimal only if the denominator has factors other than 2 and 5. Here the denominator is 4096 = 2^12, so the decimal terminates. It has 12 decimal places: 129.746337890625. That is not exact to 5 d.p., so the answer needs rounding: 129.74634.

The marked answer, 129.746, is given to 3 decimal places. This does not meet the "5 decimal places" instruction. The correct answer is 129.74634.

The feedback fact, "Twelve perfect fifths almost equals seven octaves (128)", is a true musical fact (the Pythagorean comma). It is consistent with 129.746 versus 128, but the marked answer itself is not in the required form.

Fault: the marked answer 129.746 is only 3 d.p., whereas the question requires 5 d.p. (129.74634).

FINAL: FAULT

**Opus:** FAULT

**Marked answer is wrong.** $(3/2)^{12} = 3^{12}/2^{12} = 531441/4096 = 129.746337890625$.

This is a terminating decimal, so the value is exact: 129.746337890625. If it is rounded to 5 decimal places as the question asks, it is 129.74634. Either way, the marked answer 129.746 is wrong: it is the value rounded to 3 decimal places, which fits neither the exact value nor the 5 d.p. instruction.

**[fact] line is fine.** Twelve perfect fifths give about 129.75, against seven octaves $2^7 = 128$. That near-match is the Pythagorean comma, so the line is true.

FINAL: FAULT

### higher-power: FAULT, level KS3_CARDS, index 21 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\text{Days in a year}
```

**Marked correct:** 365

**Feedback shown:**

```
[fact]
Actually 365.2422 days -- which is why we need leap years.
```

**Sonnet:** FAULT

The question asks for the number of days in a year, and the game marks 365 as correct. That is the standard calendar answer, and it is a reasonable reading of "give the value", though it is not exact for the tropical year.

The feedback line says "Actually 365.2422 days -- which is why we need leap years." This is a true statement about the tropical year (about 365.2422 days), and it correctly explains leap years. But it conflicts with the question and the marked answer in two ways:

1. The question says "If it is not exact, give it to 5 decimal places." The feedback claims the value is not exactly 365, which implies the answer should be given to 5 decimal places, e.g. 365.24220. That contradicts the marked answer of 365. Either the marked answer is wrong or the feedback is misleading.
2. The feedback uses "Actually", which tells the student that 365 is wrong, even though the game marked it correct.

The feedback and the marked answer are therefore inconsistent. The 4 decimal places given (365.2422) also do not match the 5 requested by the question.

FINAL: FAULT

**Opus:** FAULT

**Working it myself.** "Days in a year" is ambiguous:
- A common calendar year has exactly 365 days.
- A leap year has exactly 366 days.
- The astronomical (tropical) year is about 365.24219 days, which is not exact.

The question says that if the value is not exact, it must be given to 5 decimal places.

**Fault: the [fact] line contradicts the marked answer.** It says "Actually 365.2422 days -- which is why we need leap years." That tells the student the true value is not exact. The question's own rule then requires 5 decimal places, which is 365.24219. The game instead marks the integer 365 as correct. The question and the [fact] line disagree, so the student is shown one answer marked right and a different "actual" value in the same feedback. Either the marked answer should be 365.24219, or the question should ask for days in a common calendar year, which is exactly 365.

**Minor point:** 365.2422 is itself only 4 decimal places, so the fact line does not meet the question's 5 decimal place requirement either.

FINAL: FAULT

### higher-power: FAULT, level KS3_CARDS, index 31 (bank array index)

**Question as sent:**

```
Give the value of this. If it is not exact, give it to 5 decimal places.

\text{Speed of light (m/s)}
```

**Marked correct:** 299792458

**Feedback shown:**

```
[fact]
Light travels 300 million metres every second.
```

**Sonnet:** FAULT

The question asks for the speed of light in m/s, and the game marks 299792458 as correct. That is the exact defined value, so the marked answer is right.

The feedback line says "Light travels 300 million metres every second." This is only an approximation (about 3.00 × 10^8 m/s). The exact value is 299,792,458 m/s, which is about 299.8 million rather than 300 million. Because the question asks for the exact value, the line contradicts the marked answer taken literally: 300,000,000 is not 299,792,458. As a rounded statement it would be acceptable if it said "approximately", but as written it states a flat equality and could mislead a student into thinking 300000000 is the answer.

The line is therefore misleading and inconsistent with the marked answer.

FINAL: FAULT

**Opus:** FAULT

The marked answer is right: the speed of light in a vacuum is exactly 299 792 458 m/s, because the metre is defined from it. No rounding is needed.

**[fact] line:** "Light travels 300 million metres every second" is stated as an exact fact, with no "about" or "approximately". That is false. 300 000 000 is only the 3 s.f. approximation, and it is 207 542 m/s off the true value. It also conflicts with the marked answer. The question tells students to give an exact value where one exists, so a student could reasonably read this line as saying 300000000 is the value. The line should say "about 300 million" or give 299 792 458 m/s exactly.

FINAL: FAULT

### probability-pioneer: FAULT, level STAGE1, index 8 (bank array index)

**Question as sent:**

```
What is the probability of this event, from 0 to 1? Give a decimal (to 4 places if it does not end sooner).

You roll a number greater than 2 on a dice
```

**Marked correct:** 0.75

**Feedback shown:**

```
[label]
Likely: 4 of the 6 faces, more than half but not all
```

**Sonnet:** FAULT

A standard dice has faces 1 to 6. Numbers greater than 2 are 3, 4, 5, 6, which is 4 faces. So the probability is 4/6 = 2/3 ≈ 0.6667.

The marked answer of 0.75 is wrong, since 0.75 would be 3/4 and does not correspond to 4 of 6 faces. The feedback's own statement, "4 of the 6 faces", gives 0.6667, which contradicts the marked answer of 0.75.

The label "Likely" is acceptable, but the marked answer is incorrect and inconsistent with the feedback.

FINAL: FAULT

**Opus:** FAULT

**Working:** On a standard six-sided dice, the numbers greater than 2 are 3, 4, 5 and 6. That is 4 of the 6 faces, so the probability is 4/6 = 0.6667 to 4 decimal places.

**Marked answer:** 0.75 is wrong. It would be 3/4, which does not fit a six-sided dice. The correct value is 0.6667.

**[label] line:** "4 of the 6 faces, more than half but not all" is a true statement in itself. However, 4/6 = 0.6667, not 0.75, so this line contradicts the marked answer.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 5 (bank array index)

**Question as sent:**

```
Sequences

Square tiles are laid in a growing pattern. The first pattern uses 1 tile, the second uses 5, the third uses 9. A student finds the nth term.

Worked solution: Step 1: Difference between terms = 5 − 1 = 4
Step 2: Multiply by position: nth term = 4n
Step 3: Check: when n = 1, T = 4. But first term is 1.

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** nth term

**Feedback shown:**

```
[explanation]
The nth term of an arithmetic sequence is dn + (a − d), not just dn. nth term = 4n + (1 − 4) = 4n − 3.
```

**Sonnet:** FAULT

The sequence is 1, 5, 9, with common difference 4, so the nth term is 4n − 3. The student's 4n fails the check at n = 1, where it gives 4 rather than 1.

The question asks which phrase of the question the wrong step misread or ignored. The wrong step is Step 2, which uses 4n and ignores the constant. The phrase that this ignores is the first term, "first pattern uses 1 tile". The check in Step 3 points to this directly: "But first term is 1."

The game marks "nth term" as correct. That phrase is the thing being found, not something the student ignored. The student's error was failing to adjust for the first term, 1, so option B looks like the intended answer. Marking A as correct is therefore questionable.

The explanation itself is mathematically correct: dn + (a − d) is the right form and 4n − 3 is right. However, it does not support the marked answer. It speaks of the formula for the nth term, which could loosely justify A, but the question asks which phrase was misread or ignored, and the data ignored was the first term.

The marked answer is arguably wrong, since B fits better.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** the sequence 1, 5, 9 has common difference 4. The nth term is 4n + (1 − 4) = 4n − 3. Check: n = 1, 2, 3 gives 1, 5, 9.

The wrong step is Step 2 (nth term = 4n). It uses only the difference and drops the first term. Step 3 itself points this out: "But first term is 1." So the phrase the step ignored is "first pattern uses 1 tile", which is option B.

**Faults:**
- **Marked answer:** "nth term" (A) looks wrong. The student was correctly working towards an nth term. What they left out was the value of the first term, so the answer should be B, "first pattern uses 1 tile".
- **[explanation]:** The algebra is correct: dn + (a − d) = 4n + (1 − 4) = 4n − 3. But the fix it gives is to bring in a, the first term, which is what option B names. So the explanation supports B and contradicts the marked answer A.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 22 (bank array index)

**Question as sent:**

```
Mean

A teacher records 9 test scores: 14, 18, 9, 14, 20, 11, 14, 17, 15. A student finds the median to report to parents.

Worked solution: Step 1: Sort: 9, 11, 14, 14, 14, 15, 17, 18, 20
Step 2: 9 scores so the median is the 4th value = 14

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** finds the median

**Feedback shown:**

```
[explanation]
For 9 values, the median is the (9+1)/2 = 5th value, not the 4th. The 5th value is 14 — same answer here, but the method is wrong.
```

**Sonnet:** FAULT

Working the question: the sorted list is 9, 11, 14, 14, 14, 15, 17, 18, 20. There are 9 values, so the median is the 5th value, which is 14. The worked solution says "the 4th value = 14". The 4th value is 14 as well, so the answer is right but the position is wrong.

The explanation correctly says the median is the (9+1)/2 = 5th value, and that the 5th value is 14. The "same answer here" remark is also true.

The question asks which phrase of the question the wrong step misread or ignored. The marked answer is "finds the median", while the error was in using the wrong position for 9 scores. That points to "9 test scores" (the count of values) as the phrase misread, since the student miscounted or misapplied n = 9. "Finds the median" is arguably what was misapplied, because the method was wrong, but the step used the wrong position for n, which makes "9 test scores" the better fit. The question is ambiguous.

The title "Mean" is also inconsistent with a question about the median. This looks like a mislabel.

The explanation does not say why "finds the median" is the phrase misread. It blames the position formula, which relates to the number of scores, so the marked answer sits uneasily with the feedback. The explanation implies the error came from the count of 9 and the position rule, which supports option B rather than C.

The marked answer is therefore doubtful and the explanation does not support it.

FINAL: FAULT

**Opus:** FAULT

**Checking the working:** Sorted, the data is 9, 11, 14, 14, 14, 15, 17, 18, 20. With n = 9, the median is the (9+1)/2 = 5th value, which is 14. The 4th value is also 14, so the final answer happens to be right but the position rule is wrong.

**Explanation line:** "For 9 values, the median is the (9+1)/2 = 5th value, not the 4th. The 5th value is 14 — same answer here, but the method is wrong." This is arithmetically and statistically correct.

**Marked answer vs. feedback:**
- The question asks which phrase the wrong step misread or ignored. The step plainly did read "finds the median": it set out to find a median and named it so. What it got wrong is the median's position for a count of 9.
- The explanation pins the error on the count ("For 9 values … the 5th value"). That points to option B ("9 test scores"), not the marked option C ("finds the median").
- Nothing in the feedback explains why "finds the median" is the phrase that was misread or ignored. The explanation and the marked answer therefore do not support each other.
- Strictly, neither phrase was misread. The step quotes "9 scores" correctly and uses a median. The slip is a wrong median-position rule. The question is ill-posed, and the marked answer is not well defended.

**Minor:** The question is headed "Mean", but it is about the median. This is a mislabel that could confuse students.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 73 (bank array index)

**Question as sent:**

```
Histogram

A histogram bar has width 10 and height 3. A student reads the frequency.

Worked solution: Step 1: Frequency = height = 3

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** frequency

**Feedback shown:**

```
[explanation]
In a histogram, frequency = frequency density × class width = 3 × 10 = 30.
```

**Sonnet:** FAULT

The question describes a histogram bar of width 10 and height 3. In a histogram with unequal class widths, the height is frequency density. So the frequency is 3 × 10 = 30, and the student's error was treating height as frequency, which means ignoring the class width.

The question asks which phrase of the question the wrong step misread or ignore. The wrong step "Frequency = height = 3" ignored the width of 10, so the intended answer should be "width 10" (option A). The game marks "frequency" (option B), which is not the phrase that was ignored. The student read "frequency" correctly as the thing to find, but ignored the width. Marking "frequency" as correct is therefore questionable.

The explanation itself is mathematically right (3 × 10 = 30), but it describes the width being used, which supports A rather than B. So the marked answer contradicts the explanation.

One could argue that "frequency" was misread, as in the student took it to equal height instead of frequency density. That is a stretch, though, since the phrase ignored is clearly the width. The ambiguity makes the marked answer unreliable, and the explanation does not justify it.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer looks wrong.**

The wrong step writes "Frequency = height = 3". The phrase it ignores is **"width 10"**. In a histogram the height is frequency density, so frequency = 3 × 10 = 30. Leaving out the class width is exactly the error. You could also argue for "height 3", since the step treats the height as the frequency. "Frequency" is just the quantity the question asks for, so it is the weakest of the three options.

**[explanation] contradicts the marked answer.** The line "frequency = frequency density × class width = 3 × 10 = 30" is correct maths. But its whole point is that the class width was left out. That supports option A ("width 10"), not the marked "frequency". The explanation never says how the phrase "frequency" was misread or ignored. A student would be confused about why "frequency" is the right choice.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 75 (bank array index)

**Question as sent:**

```
Probability Tree

P(rain) = 0.4 over two days, and rain on one day does not affect the next. A student draws a tree diagram but makes an error in the second branch.

Worked solution: Step 1: Day 1: P(rain) = 0.4, P(no rain) = 0.6
Step 2: Day 2 after rain: P(rain) = 0.4, P(no rain) = 0.4

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** two days

**Feedback shown:**

```
[explanation]
Independent events: P(no rain) is always 0.6, not 0.4. Each branch pair must sum to 1.
```

**Sonnet:** FAULT

The question: the student's Step 2 gives P(rain)=0.4 and P(no rain)=0.4 on day 2, so the branches sum to 0.8. The correct value for no rain is 0.6.

Which phrase did the wrong step misread or ignore? The options are "P(rain) = 0.4", "tree diagram", and "two days". The error is that the branch probabilities do not sum to 1, so P(no rain) should be 0.6 given P(rain) = 0.4. The most natural phrase misread is "P(rain) = 0.4", because the complement was computed wrongly from it. Arguably "two days" is the one meaning the second-day branch is needed, but the student did account for day 2. The marked answer "two days" is therefore questionable. The student used P(rain)=0.4 correctly on day 2 (independence), and the error is in the complement, which is derived from P(rain) = 0.4 (1 − 0.4 = 0.6). Neither "two days" nor "tree diagram" was ignored. The marked answer looks wrong or at least poorly justified.

The explanation also does not connect to "two days": it speaks of independence and branches summing to 1, which points to the P(rain) = 0.4 phrase (complement) rather than the number of days. So the explanation does not support the marked answer.

Fault: the marked answer "two days" is not supported by the explanation, and the error is better attributed to P(rain) = 0.4, because the complement was not computed from it.

FINAL: FAULT

**Opus:** FAULT

**Marked answer:** The wrong step is Step 2, which gives P(no rain) = 0.4 after a rainy day. The branch pair should be 0.4 and 0.6, because P(no rain) = 1 − P(rain) = 1 − 0.4 = 0.6. The phrase the step misread is "P(rain) = 0.4" (option A): the student wrongly applied 0.4 to the no-rain branch as well. "Two days" (option C) plays no part in this slip. Step 2 is correctly set up as a second day, so that phrase was neither misread nor ignored. The marked answer "two days" is wrong.

**[explanation]:** The line itself is true. P(no rain) is 0.6 on every branch, and each branch pair must sum to 1. However, it points to P(rain) = 0.4 and the complement rule as the source of the error, not "two days". So it contradicts the marked answer and gives the student no reason why "two days" is correct.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 78 (bank array index)

**Question as sent:**

```
Circle Equation

A circle has centre (3, −2) and radius 5. A student writes the equation.

Worked solution: Step 1: (x − 3)² + (y + 2)² = 5

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** equation

**Feedback shown:**

```
[explanation]
The equation uses r², not r. Correct: (x − 3)² + (y + 2)² = 25.
```

**Sonnet:** FAULT

The student's step is (x − 3)² + (y + 2)² = 5. The centre is handled correctly: (x − 3) and (y + 2) match (3, −2). The error is that the right-hand side should be r² = 25, not 5.

Which phrase was misread or ignored? The radius 5 was used as r instead of r², so the natural answer is B) radius 5. The game marks "equation" as correct. It could be argued that the student ignored the form of the equation (r²), but the phrase in the question that the error concerns is "radius 5": the student misused the radius value. Option C, "equation", is a vague phrase that doesn't carry any specific information that was misread. The marked answer therefore looks wrong, or at best very debatable.

The explanation text is mathematically correct: the equation uses r², and the corrected equation is right. But it says the equation uses r², which pairs with the radius being misapplied, so it is arguably inconsistent with marking "equation" as the misread phrase. The marked answer is the problem.

FINAL: FAULT

**Opus:** FAULT

**The marked answer looks wrong.**

Working it myself: the centre (3, −2) gives (x − 3)² + (y + 2)², and the student handled that correctly. The only error is the right-hand side. It should be r² = 5² = 25, but the student wrote the radius 5 unsquared. So the phrase whose value was misused is "radius 5" (option B), not "equation" (option C). "Equation" is just the generic task word and does not point to the specific error.

**Explanation line.** "The equation uses r², not r. Correct: (x − 3)² + (y + 2)² = 25." This is mathematically true. However, it places the error in how the radius was handled. That supports option B and contradicts the marked answer "equation". A student reading it would reasonably conclude B should have been marked correct.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 82 (bank array index)

**Question as sent:**

```
Equation Rearrangement

A student is asked to make t the subject of v = u + at.

Worked solution: Step 1: v − u = at
Step 2: t = a(v − u)

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** make t the subject

**Feedback shown:**

```
[explanation]
t = (v − u) ÷ a, not a(v − u). The student multiplied instead of dividing.
```

**Sonnet:** FAULT

The correct rearrangement is t = (v − u)/a. Step 1 (v − u = at) is correct. Step 2 (t = a(v − u)) is wrong because it multiplies by a instead of dividing.

The explanation says "t = (v − u) ÷ a, not a(v − u). The student multiplied instead of dividing." This is true about the working.

The question, though, asks which phrase of the question the wrong step misread or ignored. The marked answer is "make t the subject". The student did isolate t on the left, so the goal was addressed. The error was in the inverse operation, not in misreading the task. Arguably the formula v = u + at was handled incorrectly, but that is a stretch. All three options are weak. "A student" is clearly irrelevant, and "make t the subject" is the best of a poor set, since the final answer fails to make t the subject properly, with a still attached to it.

The explanation does not address the question asked, which is about which phrase was misread. It only describes the arithmetic slip and does not connect it to "make t the subject". It does not say why that phrase is the one ignored. The final expression t = a(v − u) does not correctly make t the subject, so the marked answer is defensible, but the feedback never justifies it. It is also arguably misleading, since the student did not misread the instruction; they made an algebra error in executing it.

The explanation is factually true but does not support the marked answer, and the question's premise is shaky. A student reading it would not learn why option B is correct rather than A.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** from v − u = at, divide both sides by a to get t = (v − u)/a. Step 1 is correct. Step 2 is wrong: it multiplies by a instead of dividing.

**Explanation line:** "t = (v − u) ÷ a, not a(v − u). The student multiplied instead of dividing." This is a true statement about the slip.

**Marked answer:** "make t the subject" looks wrong.
- The student did not ignore or misread that instruction. Step 2 does end with t on its own as the subject, just with the wrong expression.
- The real misreading is of the term "at" in the equation v = u + at. Writing t = a(v − u) means treating v − u = at as if it were v − u = t/a. That is option A, not B.
- The explanation itself points at the equation's "at" term, not at the instruction. So it does not support the marked option.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 84 (bank array index)

**Question as sent:**

```
Simultaneous

A student solves: 2x + 3y = 13 and 4x − y = 5 by substitution.

Worked solution: Step 1: From eq2: y = 4x − 5
Step 2: Sub into eq1: 2x + 3(4x − 5) = 13
Step 3: 2x + 12x − 5 = 13, so 14x = 18, x = 18/14

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** by substitution

**Feedback shown:**

```
[explanation]
The −5 should be −15 (3 × −5). Correct: 2x + 12x − 15 = 13, 14x = 28, x = 2.
```

**Sonnet:** FAULT

Working the problem: y = 4x − 5 is correct. Substituting gives 2x + 3(4x − 5) = 13, so 2x + 12x − 15 = 13, so 14x = 28 and x = 2. Then y = 3. Check in eq1: 4 + 9 = 13, correct.

The explanation's maths is correct: the error in Step 3 is that 3 × −5 was written as −5 instead of −15, and the corrected working is right.

The question, however, asks which phrase of the question the wrong step misread or ignored. The marked answer is "by substitution". The error was a failure to distribute the 3 across the bracket, which is an algebra slip. It is not a misreading of the method, since the student did substitute. The phrases in the options are:
- A: 4x − y = 5, which was rearranged correctly.
- C: 2x + 3y = 13, where the 3 multiplying y was partly ignored, since it was applied to 4x but not to −5.

Arguably the "3" in "3y" in eq1 was the thing ignored, so C is the better fit, and B is hard to justify. The marked answer looks questionable. The explanation also does not say why "by substitution" is the phrase misread or ignored. It only describes the arithmetic slip, so it does not support the marked answer. Under a reading where the question is about the multiplication of the bracket, the explanation conflicts with the marked answer, because the student carried out the substitution correctly.

The marked answer is doubtful, and the explanation does not justify it.

FINAL: FAULT

**Opus:** FAULT

**Fault: the marked answer is wrong, and the explanation does not support it.**

**Working the question.** From eq2, y = 4x − 5. Substituting into eq1 gives 2x + 3(4x − 5) = 13. Expanding gives 2x + 12x − 15 = 13, so 14x = 28, x = 2 and y = 3. Check: 4 + 9 = 13 and 8 − 3 = 5.

**Where the student went wrong.** Steps 1 and 2 are correct. The error is in Step 3: the 3 was applied to 4x but not to −5. That 3 is the coefficient of y in "2x + 3y = 13". So the phrase misread is option C.

**Marked answer.** The game marks "by substitution" as correct. That is false. The student did use substitution, correctly, in Steps 1 and 2, so that phrase was neither ignored nor misread.

**Explanation field.** The arithmetic is correct: −5 should be −15, so 14x = 28 and x = 2. But it describes a failure to multiply −5 by the 3 from 3y. That points to option C, not B. The feedback therefore contradicts the marked answer.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 88 (bank array index)

**Question as sent:**

```
Integration

A velocity function is v = 3t² + 2t. An engineer integrates to find the distance s travelled from t = 0.

Worked solution: Step 1: ∫(3t² + 2t) dt
Step 2: = (3t² ÷ 2) + (2t ÷ 1) + c = 1.5t² + 2t + c

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** distance s travelled from t = 0

**Feedback shown:**

```
[explanation]
Integration increases the power by 1 and divides by the new power. ∫3t² = t³. Correct: s = t³ + t² + c, and c = 0 because s = 0 when t = 0, so s = t³ + t².
```

**Sonnet:** FAULT

The question: the worked solution wrongly divides by 2 and 1 (the old powers, or just wrong) instead of 3 and 2. Which phrase did the wrong step misread or ignore? The marked answer is "distance s travelled from t = 0". The error is in the integration technique itself, not in misreading the phrase. Arguably the wrong step ignored "integrates" (the operation), as it did something that's not integration. But the marked answer says the initial condition phrase, whereas the worked solution keeps +c and doesn't use s = 0 at t = 0. So it did ignore "from t = 0" in that c wasn't determined. Hmm, that's also plausible, but the wrong step shown is Step 2, where the dividing is wrong. The step "= (3t² ÷ 2) + (2t ÷ 1) + c" is the wrong step; it misapplies integration. The "from t = 0" would be ignored by leaving +c, but leaving c is not itself wrong as a step; the stated error is the division.

The explanation's content is correct: ∫3t² = t³, ∫2t = t², c = 0, s = t³ + t². The statement "Integration increases the power by 1 and divides by the new power" is true. But the explanation focuses on the power-dividing mistake, which concerns the phrase "integrates", not "distance s travelled from t = 0". The explanation also does not match the marked answer: it never explains why the "from t = 0" phrase was ignored except in passing with c = 0. Also, the worked solution's error is dividing by 2 and 1, which is a misapplication of integration, so the correct phrase would be A. The marked answer looks questionable, and the explanation contradicts it by explaining an error that belongs to option A.

Also, the question itself asks which phrase of the question the step misread; the wrong step (the division) concerns the integration operation. The marked answer appears wrong or at least inconsistent with the explanation.

FINAL: FAULT

**Opus:** FAULT

**The marked answer looks wrong.** The error in Step 2 is a misapplied integration rule. It divides by the existing power and does not raise it: 3t² becomes 1.5t² instead of t³, and 2t becomes 2t instead of t². That is a misreading of what "integrates" means, so the best answer is **A) integrates**, not C.

Keeping "+ c" in Step 2 is not itself an error. An indefinite integral carries a constant until the condition s = 0 at t = 0 is applied. So the step did not misread or ignore "distance s travelled from t = 0".

**Explanation field:** Its working is correct. ∫3t² dt = t³, s = t³ + t² + c, and c = 0 gives s = t³ + t². But its first sentence pins the error on the integration rule ("increases the power by 1 and divides by the new power"). That supports option A and contradicts the marked answer C. It never explains how the step misread "distance s travelled from t = 0".

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 92 (bank array index)

**Question as sent:**

```
Integration

A student evaluates ∫(4x + 1) dx.

Worked solution: Step 1: ∫(4x + 1) dx = 4x² + x + c

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** evaluates

**Feedback shown:**

```
[explanation]
∫4x dx = 2x², not 4x². The power rule increases the exponent and divides by it. Correct: 2x² + x + c.
```

**Sonnet:** FAULT

The integral of 4x + 1 is 2x² + x + c, so the student's 4x² is indeed wrong. The explanation's maths is correct: ∫4x dx = 2x², and the corrected answer 2x² + x + c is right.

The problem is the question itself. It asks which phrase the wrong step misread or ignored. The student's error was dividing by the new exponent incorrectly, which is a failure to apply the power rule to the integrand "4x + 1". The marked answer is "evaluates", but "evaluates" is just the verb describing the task. Nothing in the error misreads it. The error concerns how the integrand 4x + 1 was integrated (option B) or the integral operation (option A). "Evaluates" is a weak candidate, so the marked answer looks wrong.

The explanation also never connects to "evaluates". It describes a power-rule slip, which fits the integral operation or the expression better. The marked answer therefore contradicts the explanation.

Fault: the marked answer "evaluates" does not match the explanation, which describes a power-rule error on 4x + 1 (or in applying ∫), not a misreading of "evaluates".

FINAL: FAULT

**Opus:** FAULT

**Working the question.** The correct antiderivative is ∫(4x + 1) dx = 2x² + x + c. The student's Step 1 gives 4x² for the 4x term. The integrand was copied correctly. The fault is that the integration rule was applied wrongly: the exponent was raised but the student never divided by the new exponent, 2.

**Marked answer.** The game marks "evaluates" as the phrase the wrong step misread or ignored. That doesn't hold up.
- The error is in carrying out the integration denoted by ∫, so the misapplied phrase is "∫" (option A).
- "4x + 1" was read correctly.
- "evaluates" is a generic verb with no mathematical content the student ignored. The student did attempt to evaluate the integral, so nothing about "evaluates" was misread.
- The marked answer therefore looks wrong. Option A is the defensible answer.

**Explanation field.** Its maths is correct:
- "∫4x dx = 2x², not 4x²" is right.
- "The power rule increases the exponent and divides by it" is right.
- "Correct: 2x² + x + c" is right.

However, every point it makes is about how ∫ is carried out. It never links the error to the word "evaluates". So the explanation implicitly supports option A and contradicts the marked answer.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 93 (bank array index)

**Question as sent:**

```
Chain Rule

y = (2x + 5)³. A student finds dy/dx.

Worked solution: Step 1: dy/dx = 3(2x + 5)²

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** finds dy/dx

**Feedback shown:**

```
[explanation]
Chain rule requires multiplying by the inner derivative. dy/dx = 3(2x + 5)² × 2 = 6(2x + 5)².
```

**Sonnet:** FAULT

The question asks which phrase of the question the wrong step misread or ignored. The student's step, 3(2x+5)², omits the factor 2 from the inner derivative.

The correct derivative is 3(2x+5)² × 2 = 6(2x+5)². The explanation's arithmetic is correct.

Which phrase was misread? The student differentiated the outer function only. The task "finds dy/dx" is the requirement they failed to meet fully, but the expression (2x+5)³ is a composite function, and the student ignored its inner part. The phrase that was ignored is arguably "(2x + 5)³", because the composite structure was overlooked. Option A is less defensible: the student did try to find dy/dx, and the error lies in how they treated the function. The game marks A, which is questionable. The explanation does not say why A is the phrase misread. It only states the chain rule correction, so it does not support the marked answer over C.

On balance the marked answer looks wrong: the ignored feature is the inner function 2x+5 inside the cube, which is part of "(2x + 5)³". The "finds dy/dx" phrase was not misread, since the student correctly differentiated with respect to x.

The marked answer A is doubtful, and the explanation does not justify it.

FINAL: FAULT

**Opus:** FAULT

**Working it myself.** With u = 2x + 5, y = u³, so dy/dx = 3u² × du/dx = 3(2x + 5)² × 2 = 6(2x + 5)². The worked step gives 3(2x + 5)², which leaves out the factor 2, the derivative of the inner function.

**Marked answer.** The question asks which phrase the wrong step misread or ignored. The step treats the bracket as if it were a plain variable and drops the derivative of the inner function 2x + 5. That inner function appears only in the phrase "(2x + 5)³", so option C is the natural answer.

You could argue for A on the grounds that the step found dy/du rather than dy/dx. But that reading is strained, and nothing in the feedback makes it.

**Explanation line.** "Chain rule requires multiplying by the inner derivative. dy/dx = 3(2x + 5)² × 2 = 6(2x + 5)²." The maths is correct. However, it puts the error in the inner function, which is the content of "(2x + 5)³" (option C). It never explains why "finds dy/dx" is the phrase that was misread. So the explanation points to C while the game marks A. That is a contradiction between the feedback and the marked answer, and the marked answer itself looks wrong.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 98 (bank array index)

**Question as sent:**

```
Partial Fractions

A student expresses 1/((x+1)(x−1)) in partial fractions.

Worked solution: Step 1: 1/((x+1)(x−1)) = A/(x+1) + B/(x+1)

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** partial fractions

**Feedback shown:**

```
[explanation]
The second denominator should be (x−1), not (x+1). Correct: A/(x+1) + B/(x−1).
```

**Sonnet:** FAULT

The worked solution's Step 1 writes B/(x+1) where B/(x−1) is needed. The error is that the second denominator copies the first factor instead of using (x−1).

The question asks which phrase was misread or ignored. The factorised denominator (x+1)(x−1) is the phrase whose second factor was ignored, so option B is the natural answer. The game marks "partial fractions" as correct. The student did attempt a partial fractions form, with A and B over linear factors, so the technique was not misread. The slip lies in copying the denominator, which is the given expression (x+1)(x−1).

The explanation says the second denominator should be (x−1), which is true. It also gives the correct decomposition A/(x+1) + B/(x−1). However, it points to the denominator, which fits option B and not the marked answer "partial fractions". That makes the explanation inconsistent with the marked answer.

One could argue that "partial fractions" is correct because the form was wrongly set up. That is weak, since the explanation itself identifies the denominator factor as the mistake. The marked answer looks wrong, or at least it contradicts the explanation.

FINAL: FAULT

**Opus:** FAULT

The wrong step writes $B/(x+1)$ where it should write $B/(x-1)$. The student set up a partial-fraction decomposition, so they did not ignore "partial fractions". What they misread was the factor $(x-1)$ in the denominator $(x+1)(x-1)$. The correct option is therefore **B) (x+1)(x−1)**.

- **Marked answer:** "partial fractions" (A) is wrong. The step does use partial-fraction form; the error lies in copying the denominator's factors.
- **[explanation]:** "The second denominator should be (x−1), not (x+1)" is true, and the corrected form $A/(x+1) + B/(x-1)$ is right. However, this describes a misreading of "(x+1)(x−1)", so it contradicts the marked answer. A student told the answer is "partial fractions" while being shown a denominator error would be confused.

FINAL: FAULT

### spot-the-error: FAULT, level ks3.phrase, index 113 (bank array index)

**Question as sent:**

```
Cramer's Rule

System: 2x + 3y = 7, x + 4y = 9. A student uses Cramer’s rule to find x.

Worked solution: Step 1: A = [[2,3],[1,4]], det(A) = 8−3 = 5
Step 2: A₁ = [[2,7],[1,9]], det(A₁) = 18−7 = 11

Which phrase of the question did the wrong step misread or ignore?
```

**Marked correct:** Cramer’s rule

**Feedback shown:**

```
[explanation]
For x, replace the FIRST column with constants: A₁ = [[7,3],[9,4]]. det(A₁) = 28−27 = 1. x = 1/5.
```

**Sonnet:** FAULT

Work the system first. 2x+3y=7, x+4y=9. det A = 8−3 = 5. For x, replace the first column with the constants: [[7,3],[9,4]], det = 28−27 = 1, so x = 1/5.

Check by substitution: x = 1/5, y = (7−2/5)/3 = (33/5)/3 = 11/5. Then x+4y = 1/5+44/5 = 9 ✓. So x = 1/5 and y = 11/5.

The student's step 2 replaced the second column with the constants, giving [[2,7],[1,9]], which is the matrix for y. Its determinant is 18−7 = 11, and 11/5 is y. So the wrong step used the y-numerator when the question asked for x.

Which phrase was misread or ignored? The error was computing the y-matrix instead of the x-matrix. The phrase "find x" is the one that was ignored, because the student solved for y. "Cramer's rule" was applied correctly in method: the determinants were formed properly, only the wrong column was replaced. So the correct answer should be A) find x, and the game's marked answer, "Cramer's rule", looks wrong.

The explanation itself is mathematically correct, but it conflicts with the marked answer. It says to replace the first column for x, which points to the misreading of the target variable, not of the rule.

FINAL: FAULT

**Opus:** FAULT

**Working it myself.** det(A) = 2·4 − 3·1 = 5. For x, replace the first column with the constants: A₁ = [[7,3],[9,4]], det = 28 − 27 = 1, so x = 1/5. Then y = 11/5. Check: 2/5 + 33/5 = 7 and 1/5 + 44/5 = 9. ✓

**The wrong step.** Step 2 replaces the second column, giving [[2,7],[1,9]] with det 11. That is a correct use of Cramer's rule, but it is the determinant for **y** (y = 11/5), not for x. The student applied the method properly to the wrong unknown. The phrase they misread or ignored is therefore "find x" (option A).

**Faults:**
- **Marked answer:** "Cramer's rule" (C) is a weak or wrong key. The student did follow Cramer's rule; they just built the matrix for y instead of x. Option A, "find x", fits the error better.
- **[explanation]:** "For x, replace the FIRST column…" stresses that the slip was about which variable is being found. This supports A, not the marked C, so the explanation sits against the marked answer. It also never says why the phrase "Cramer's rule" was the one misread.

The arithmetic in the explanation (det = 1, x = 1/5) is correct.

FINAL: FAULT

### test-the-claim: FAULT, level binomial, index 3 (bank array index)

**Question as sent:**

```
A politician claims 40% support. A poll of 25 people finds 5 supporters. Test at 1% whether support has fallen.

Significance level (%): 1

Cumulative probabilities: P(X \leq 4) = 0.0095
P(X \leq 5) = 0.0294
P(X \leq 6) = 0.0736

Choose the null hypothesis H0.
```

**Marked correct:** p = 0.40

**Feedback shown:**

```
[crExplanation]
P(X \leq 4) = 0.0095 < 0.01 \text{ and } P(X \leq 5) = 0.0294 > 0.01

[pValueExpr]
P(X \leq 5) = 0.0294

[conclusionContext]
support has fallen below 40%
```

**Sonnet:** FAULT

The question asks for H0, and the marked answer p = 0.40 is correct. H1 would be p < 0.40.

The feedback fields do not match the question being asked:

- **crExplanation:** "P(X ≤ 4) = 0.0095 < 0.01 and P(X ≤ 5) = 0.0294 > 0.01" is true as arithmetic. It is the critical region explanation, which gives a critical region of X ≤ 4. It does not explain why H0 is p = 0.40, so it is not an explanation for this question. It is not false, but it is irrelevant to the part the student answered.
- **pValueExpr:** P(X ≤ 5) = 0.0294 is the correct p-value for 5 supporters. It is correct, though it too is not about the H0 choice.
- **conclusionContext:** "support has fallen below 40%" is a conclusion that would be wrong here. Since 0.0294 > 0.01, we do not reject H0 at the 1% level, so there is insufficient evidence that support has fallen. The line states the opposite of the correct conclusion. As a standalone context phrase it could be a template fragment ("there is evidence that..."), but as shown it asserts that support has fallen, which contradicts the test result.

The conclusionContext line is therefore misleading and contradicts the numbers in the other lines.

FINAL: FAULT

**Opus:** FAULT

**Working the question.** H0 is $p = 0.40$ and H1 is $p < 0.40$, with $X \sim B(25, 0.4)$. The test is one-tailed at 1%.

- $P(X \le 4) = 0.0095 < 0.01$ and $P(X \le 5) = 0.0294 > 0.01$, so the critical region is $X \le 4$.
- The observed value $x = 5$ is not in the critical region.
- Equivalently, the p-value $P(X \le 5) = 0.0294$ is greater than 0.01.
- So we do not reject H0. There is insufficient evidence at the 1% level that support has fallen.
- The marked answer for the null hypothesis, $p = 0.40$, is correct.

**Checking the feedback.**
- **[crExplanation]** This is correct. It properly identifies the critical region as $X \le 4$.
- **[pValueExpr]** This is correct. The p-value is $P(X \le 5) = 0.0294$.
- **[conclusionContext]** "support has fallen below 40%" is wrong. As shown, it states that support has fallen, which is the opposite of the test result. The p-value 0.0294 is greater than 0.01, and 5 lies outside the critical region shown in crExplanation, so H0 is not rejected. The contextual conclusion should be that there is insufficient evidence that support has fallen below 40%. This line contradicts both the crExplanation and pValueExpr lines.

FINAL: FAULT

### test-the-claim: FAULT, level binomial.dist, index 3 (bank array index)

**Question as sent:**

```
A politician claims 40% support. A poll of 25 people finds 5 supporters. Test at 1% whether support has fallen.

Significance level (%): 1

Cumulative probabilities: P(X \leq 4) = 0.0095
P(X \leq 5) = 0.0294
P(X \leq 6) = 0.0736

Which distribution or comparison is used for the test?
```

**Marked correct:** X \sim B(25,\, 0.40)

**Feedback shown:**

```
[crExplanation]
P(X \leq 4) = 0.0095 < 0.01 \text{ and } P(X \leq 5) = 0.0294 > 0.01

[pValueExpr]
P(X \leq 5) = 0.0294

[conclusionContext]
support has fallen below 40%
```

**Sonnet:** FAULT

The question asks which distribution is used. The correct answer is B(25, 0.40), which is the marked answer.

The feedback fields:

[crExplanation]: It says P(X ≤ 4) = 0.0095 < 0.01 and P(X ≤ 5) = 0.0294 > 0.01. Both statements are true given the table. This identifies the critical region as X ≤ 4. It does not explain the distribution, but it is not false.

[pValueExpr]: P(X ≤ 5) = 0.0294. This is the correct p-value for observing 5 supporters in a lower-tail test.

[conclusionContext]: "support has fallen below 40%". Here p = 0.0294 > 0.01, so the result is not significant at 1%. We fail to reject H0, and there is insufficient evidence that support has fallen. The feedback states the conclusion that support has fallen, which is the opposite of the correct outcome. It also contradicts the crExplanation, since 5 is outside the critical region X ≤ 4 and so does not lead to rejection.

The conclusionContext line is therefore wrong. It is possible this field is a template fragment that is only displayed when the result is significant. But as shown, it asserts a false conclusion for this question.

FINAL: FAULT

**Opus:** FAULT

**Marked answer:** correct. Under $H_0$, $p = 0.4$, so $X \sim B(25,\, 0.40)$ with $H_1: p < 0.4$. That is option D.

**[crExplanation]:** correct. $P(X \le 4) = 0.0095 < 0.01$ and $P(X \le 5) = 0.0294 > 0.01$, so the critical region is $X \le 4$.

**[pValueExpr]:** correct. $P(X \le 5) = 0.0294$.

**[conclusionContext]:** wrong. It says "support has fallen below 40%", but the test does not support this:
- The observed value $x = 5$ is not in the critical region $X \le 4$.
- The p-value is $0.0294 > 0.01$.

So $H_0$ is not rejected. There is insufficient evidence at the 1% level that support has fallen. This line contradicts the feedback's own critical region and p-value.

FINAL: FAULT

### test-the-claim: FAULT, level binomial.h1, index 4 (bank array index)

**Question as sent:**

```
A student claims to identify music genres better than chance (1 in 4). In 20 trials, they identify 8 correctly. Test at 10%.

Significance level (%): 10

Cumulative probabilities: P(X \geq 8) = 0.1018
P(X \geq 9) = 0.0409
P(X \geq 7) = 0.2142

Choose the alternative hypothesis H1.
```

**Marked correct:** p > 0.25

**Feedback shown:**

```
[crExplanation]
P(X \geq 9) = 0.0409 < 0.10 \text{ and } P(X \geq 8) = 0.1018 > 0.10

[pValueExpr]
P(X \geq 8) = 0.1018

[conclusionContext]
the identification rate exceeds chance
```

**Sonnet:** FAULT

The question asks only for the alternative hypothesis H1. The student claims to do better than chance, so the test is one-tailed: H1 is p > 0.25. The marked answer is correct.

The feedback fields:

- **crExplanation**: P(X ≥ 9) = 0.0409 < 0.10 and P(X ≥ 8) = 0.1018 > 0.10. Both inequalities are true given the data. They imply a critical region of X ≥ 9, which is consistent with a 10% test. It does not explain why H1 is p > 0.25, but it is not false. It is a critical-region statement rather than an explanation of the choice of H1, so it is a little off-topic for this question.

- **pValueExpr**: P(X ≥ 8) = 0.1018. This is the correct p-value for observing 8 successes in an upper-tail test.

- **conclusionContext**: "the identification rate exceeds chance". This is a problem. The p-value of 0.1018 is greater than 0.10, so H0 is not rejected at the 10% level, and there is insufficient evidence that the rate exceeds chance. Stated as a conclusion, the line contradicts the test result. It could be read as just the description of H1's context, but as a conclusion line it asserts the opposite of what the test shows.

The marked answer and the numbers are right, but the conclusion line is misleading.

FINAL: FAULT

**Opus:** FAULT

**Own working.** The claim is "better than chance", so H0: p = 0.25 and H1: p > 0.25. This is a one-tailed upper test, and the marked answer B is correct.

With X ~ B(20, 0.25):
- P(X ≥ 8) = 1 − 0.8982 = 0.1018
- P(X ≥ 9) = 0.0409

So the critical region at 10% is X ≥ 9. The observed 8 is not in it, and the p-value 0.1018 is greater than 0.10. The result is not significant: do not reject H0, and there is insufficient evidence that the student identifies genres better than chance.

**Checking the feedback.**
- **[crExplanation]** is correct. It shows 9 is the smallest value with tail probability below 10%, and that 8 has 0.1018, which is above 10%.
- **[pValueExpr]** is correct: P(X ≥ 8) = 0.1018.
- **[conclusionContext]** is a fault. "the identification rate exceeds chance" states the conclusion you would draw on rejecting H0. The test does not reject H0: 0.1018 > 0.10, and 8 lies outside the critical region given in crExplanation. The contextual conclusion should say there is insufficient evidence that the rate exceeds chance. As written, the line contradicts the crExplanation and pValueExpr lines and would teach the student the wrong conclusion.

FINAL: FAULT

### test-the-claim: FAULT, level correlation.decision, index 0 (bank array index)

**Question as sent:**

```
A researcher investigates the correlation between daily temperature and ice cream sales using data from 15 days.

Significance level (%): 5

Critical value from the table: 0.514

Carry out the test. Is H0 rejected?
```

**Marked correct:** Reject H0

**Feedback shown:**

```
[crExplanation]
n = 15,\ 5\% \text{ two-tailed: critical value } 0.5140 \text{, so the critical region is } |r| \geq 0.5140

[pValueExpr]
P(|R| \geq 0.58) = 0.0234

[conclusionContext]
a correlation between temperature and ice cream sales
```

**Sonnet:** FAULT

The question as shown gives no value of r. The feedback uses r = 0.58 (in pValueExpr), which the student never sees, so the marked answer cannot be checked from the question alone.

Checking the numbers that are given:
- For n = 15, the 5% two-tailed critical value is 0.514. This is correct.
- If r = 0.58, then 0.58 > 0.514, so H0 is rejected. This is consistent with the marked answer.
- For r = 0.58 with n = 15, t = r√(n-2)/√(1-r²) = 0.58 × 3.606 / 0.8146 ≈ 2.567. With 13 degrees of freedom, the two-tailed p is about 0.0235. The stated 0.0234 is close enough.

Problems:
1. The question never states the sample correlation coefficient. The student cannot carry out the test from the question as shown, so r = 0.58 appears only in the feedback. This is a missing-data fault in the question.
2. The explanation says "5% two-tailed", but the question does not say whether the test is one- or two-tailed. The 0.514 critical value matches two-tailed at 5% for n = 15 (one-tailed 5% would be 0.441). It is consistent, but the assumption is stated in the feedback without support in the question.
3. The conclusionContext fragment "a correlation between temperature and ice cream sales" is only a fragment, but it is consistent with rejecting H0.

The marked answer is plausible given r = 0.58, but the question as presented cannot be answered because the r value is missing. This is a significant fault in the question or feedback.

FINAL: FAULT

**Opus:** FAULT

**Working it myself:** The critical value 0.514 is correct for n = 15 at 5% two-tailed. If r = 0.58, then t = 0.58·√13 / √(1 − 0.58²) ≈ 2.57 on 13 df. That gives a two-tailed p ≈ 0.023, which matches the pValueExpr line of 0.0234. Since 0.58 ≥ 0.514, rejecting H0 would follow.

**Faults:**

- **Question vs marked answer:** The question never gives the sample correlation coefficient r. Without r, the test cannot be carried out, and "Reject H0" cannot be derived from what the student is shown.
- **[pValueExpr]:** This line uses r = 0.58, a value that appears nowhere in the question. The student meets the test statistic for the first time in the feedback, so the feedback does not follow from the question as posed.

**Other lines:**

- **[crExplanation]:** The critical value and the critical region |r| ≥ 0.5140 are correct.
- **[conclusionContext]:** Fine.

FINAL: FAULT

## Not audited

- binomial-blaster: 100 (a drawn question, or no feedback field on the item)
- curling-friction: 76 (a drawn question, or no feedback field on the item)
- its-a-sine: 124 (a drawn question, or no feedback field on the item)
- some-thingies: 369 (a drawn question, or no feedback field on the item)
- force-resolver: 72 (a drawn question, or no feedback field on the item)
- moments-master: 69 (a drawn question, or no feedback field on the item)
- partial-fractions-duel: 50 (a drawn question, or no feedback field on the item)
- proportion-blaster: 113 (a drawn question, or no feedback field on the item)
- standard-form-blitz: 100 (a drawn question, or no feedback field on the item)
- surd-simplifier: 100 (a drawn question, or no feedback field on the item)
- trig-identity-duel: 99 (a drawn question, or no feedback field on the item)
- boolean-blitz: 14 (a drawn question, or no feedback field on the item)
- higher-power: 2 (a drawn question, or no feedback field on the item)
- growth-and-decay: 135 (a drawn question, or no feedback field on the item)
- probability-pioneer: 19 (a drawn question, or no feedback field on the item)
- factor-theorem: 66 (a drawn question, or no feedback field on the item)
- circle-theorem-spotter: 55 (a drawn question, or no feedback field on the item)
- equation-builder: 120 (a drawn question, or no feedback field on the item)
- simultaneous-solver: 90 (a drawn question, or no feedback field on the item)
- i-dropped-my-ice-cream: 96 (a drawn question, or no feedback field on the item)
- word-problem-decoder: 114 (a drawn question, or no feedback field on the item)
- component-crusher: 101 (a drawn question, or no feedback field on the item)

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Input tokens | Output tokens | Cost |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 1494223 | 618495 | $4.59 |
| 2 | claude-opus-5-5 | 133922 | 144784 | $1.72 |

Total: $6.30.

## Reviewed (20 Dec 2026)

Real, in docs/queue/decisions.md:

- better-value core #43: the explanation says the box saves "£50.01 a month (£359.88 a year)". £359.88 is what the box costs a year; the saving is £600.12.
- higher-power GCSE_CARDS #6: "2 to the power 32 ... The max 32-bit value." The largest unsigned 32-bit value is 2^32 - 1.
- spot-the-error stage 2, level ks3.phrase #5, 22, 73, 75, 78, 82, 84, 88, 92, 93, 98, 113: the explanation supports a different phrase from the keyed one (added to the batch 12 item).

Minor, noted only: estimation-golf year6 #2's ruler hint ("How many rulers make a metre?") does not help; expectation-station gcse.interpret #10's last sentence argues from E(X) to how often the machine pays out.

Not faults (the audit's own reading): higher-power's other 35 rows (the run asked for 5 decimal places, which the game never does; rerun in feedback-audit-2026-12-20-fb2hp.md); given-that 13 (phase2.greyOut is an internal field, not shown); expectation-station 3 (the "interpretations" are the options, wrong ones included); test-the-claim 4 (the page puts "sufficient" or "insufficient evidence" before conclusionContext, and shows r); probability-pioneer 1 (0.75 is the "Likely" mark on the scale); boolean-blitz 1 (the page accepts AB + BC).
