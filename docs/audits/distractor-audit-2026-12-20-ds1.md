# Distractor audit, 2026-12-20 (report only; nothing changed)

Options the game marks wrong that may be right. Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5. A DISAGREE is a lead, not a verdict: check how the page marks before changing anything.

| Game | Sent | Fair | Flagged | Unclear | Error |
|---|---|---|---|---|---|
| better-value | 90 | 90 | 0 | 0 | 0 |
| binomial-blaster | 100 | 100 | 0 | 0 | 0 |
| boolean-blitz | 42 | 40 | 2 | 0 | 0 |
| characteristic-quest | 26 | 26 | 0 | 0 | 0 |
| circle-theorem-spotter | 55 | 55 | 0 | 0 | 0 |
| complex-converter | 110 | 110 | 0 | 0 | 0 |
| component-crusher | 12 | 12 | 0 | 0 | 0 |
| coordinate-geometry-dash | 80 | 80 | 0 | 0 | 0 |
| core-maths-paper1 | 32 | 32 | 0 | 0 | 0 |
| core-maths-paper2a | 35 | 35 | 0 | 0 | 0 |
| core-maths-paper2b | 36 | 36 | 0 | 0 | 0 |
| core-maths-paper2c | 36 | 36 | 0 | 0 | 0 |
| correlation-or-coincidence | 85 | 85 | 0 | 0 | 0 |
| curling-friction | 76 | 76 | 0 | 0 | 0 |
| d-by-dx-why | 108 | 108 | 0 | 0 | 0 |
| differentiation-duel | 98 | 98 | 0 | 0 | 0 |
| dimension-checker | 28 | 28 | 0 | 0 | 0 |
| eigenvalue-extractor | 25 | 25 | 0 | 0 | 0 |
| eigenvector-engine | 25 | 25 | 0 | 0 | 0 |
| expectation-station | 120 | 120 | 0 | 0 | 0 |
| factor-theorem | 2 | 2 | 0 | 0 | 0 |
| force-resolver | 72 | 72 | 0 | 0 | 0 |
| formula-forge | 96 | 96 | 0 | 0 | 0 |
| formula-unlocked | 106 | 106 | 0 | 0 | 0 |
| given-that | 50 | 50 | 0 | 0 | 0 |
| growth-and-decay | 45 | 45 | 0 | 0 | 0 |
| index-laws | 45 | 45 | 0 | 0 | 0 |
| integration-duel | 90 | 90 | 0 | 0 | 0 |
| its-just-base-60-bruv | 192 | 192 | 0 | 0 | 0 |
| linear-equation-solver | 141 | 141 | 0 | 0 | 0 |
| log-laws | 45 | 45 | 0 | 0 | 0 |
| maths-court | 44 | 44 | 0 | 0 | 0 |
| matrix-crunch | 53 | 53 | 0 | 0 | 0 |
| moments-master | 69 | 69 | 0 | 0 | 0 |
| partial-fractions-duel | 50 | 50 | 0 | 0 | 0 |
| probability-paradox | 38 | 38 | 0 | 0 | 0 |
| probability-pioneer | 20 | 20 | 0 | 0 | 0 |
| proof-builder | 47 | 47 | 0 | 0 | 0 |
| proportion-blaster | 113 | 113 | 0 | 0 | 0 |
| scale-factor-scaling | 54 | 54 | 0 | 0 | 0 |
| sequence-solver | 154 | 154 | 0 | 0 | 0 |
| simultaneous-solver | 50 | 50 | 0 | 0 | 0 |
| some-thingies | 45 | 45 | 0 | 0 | 0 |
| spot-the-error | 125 | 109 | 16 | 0 | 0 |
| spot-the-muppet | 120 | 120 | 0 | 0 | 0 |
| standard-form-blitz | 100 | 100 | 0 | 0 | 0 |
| surd-simplifier | 100 | 99 | 1 | 0 | 0 |
| terrible-advice | 50 | 50 | 0 | 0 | 0 |
| test-the-claim | 192 | 175 | 17 | 0 | 0 |
| trig-identity-duel | 99 | 99 | 0 | 0 | 0 |
| truth-will-set-you-free | 32 | 32 | 0 | 0 | 0 |
| unit-converter | 64 | 64 | 0 | 0 | 0 |
| word-problem-decoder | 113 | 112 | 1 | 0 | 0 |
| wrong-on-the-internet | 45 | 45 | 0 | 0 | 0 |

## Reviewed (home)

- Test the Claim, Poisson H0 (12 items): the right answer is written with lambda, and the same statement written with mu is offered as wrong. Exam boards use either letter for a Poisson mean, so this is a real content question (for a ruling).
- Test the Claim, normal.h1 3 and normal.decision 6: read from a bank taken before #1175 reworded the page; see the ds1b rerun.
- Spot the Error stage 2 (16 items): the same weakness as the feedback audit's twelve; already waiting on Project Claude's content rulings.
- Boolean Blitz 24 (AB + BC): the page accepts it. Not a fault. Boolean Blitz 3 (2AB): the game is Boolean algebra. Not a fault.
- Surd Simplifier alevel 40: (4+2√3)/2 is offered as wrong. It is equal but not simplified, so it is fair as worded for most students; arguable.
- Word Problem Decoder ks3 71: "forming expressions" offered as wrong for a phrase that states an equation pair; arguable.

## Flagged

### boolean-blitz, level QUESTIONS, index 3: B) 2AB

```
Level: level4

Simplify fully.

A \cdot B + A \cdot B

Options:
A) AB
B) 2AB
C) A + B
D) A

THE GAME ACCEPTS: A
```

**FINAL: B** is unfairly rejected, because the question never says it is Boolean algebra.

**Working**

- **Boolean reading.** The accepted answer AB only works if this is Boolean algebra. There the idempotent law gives X + X = X, so A·B + A·B = AB.
- **Ordinary algebra reading.** The question just says "Simplify fully." In a UK maths revision game, the default is ordinary algebra, where A·B + A·B = 2AB. A student reading it that way would choose B and be marked wrong.

**Other options**

- **C (A + B):** wrong under either reading.
- **D (A):** wrong under either reading.

FINAL: B

### boolean-blitz, level QUESTIONS, index 24: A) AB + BC

```
Level: level4

Simplify fully.

\overline{A} \cdot B \cdot C + A \cdot B \cdot C + A \cdot B \cdot \overline{C}

Options:
A) AB + BC
B) ABC
C) B(A + C)
D) BC

THE GAME ACCEPTS: C
```

**Working:**

- Expression: $\overline{A}BC + ABC + AB\overline{C}$
- Group the first two terms: $\overline{A}BC + ABC = BC(\overline{A} + A) = BC$
- Group the last two terms: $ABC + AB\overline{C} = AB(C + \overline{C}) = AB$
- The term $ABC$ may be used twice, since $X = X + X$. So the expression equals $AB + BC = B(A + C)$.

**Checking each option:**

- **A) $AB + BC$** is logically identical to the accepted answer. It is the minimal sum-of-products form, and UK mark schemes usually accept it as fully simplified. Factorising it to $B(A + C)$ is a matter of presentation, not further Boolean simplification. A student choosing it has given an equivalent, correct answer, so marking it wrong is unfair.
- **B) $ABC$** is not equivalent. For example, $A=0, B=1, C=1$ makes the original expression 1 but $ABC = 0$.
- **D) $BC$** is not equivalent. For example, $A=1, B=1, C=0$ makes the original expression 1 but $BC = 0$.

FINAL: A

### spot-the-error, level ks3.phrase, index 5: B) first pattern uses 1 tile

```
Level: ks3, gcse, level4

Sequences

Square tiles are laid in a growing pattern. The first pattern uses 1 tile, the second uses 5, the third uses 9. A student finds the nth term.

Worked solution: Step 1: Difference between terms = 5 − 1 = 4
Step 2: Multiply by position: nth term = 4n
Step 3: Check: when n = 1, T = 4. But first term is 1.

Which phrase of the question did the wrong step misread or ignore?

Options:
A) nth term
B) first pattern uses 1 tile
C) growing pattern

THE GAME ACCEPTS: A
```

**Working**

- The correct nth term is 4n − 3.
- The error is in Step 2. It takes the difference of 4 and writes 4n, with no adjustment for where the sequence starts.
- Step 3 shows the problem directly: when n = 1, 4n gives 4, but the question says the first pattern uses 1 tile.
- So the phrase the wrong step ignored is "first pattern uses 1 tile". That is option B.
- **Option A ("nth term"):** the step did find an expression in n. It did not misread what an nth term is; it just used the wrong constant. This is the accepted answer, so it is not reported here.
- **Option B ("first pattern uses 1 tile"):** this is the most natural correct answer, so a student picking it is unfairly marked wrong.
- **Option C ("growing pattern"):** this is not what was ignored. The difference of 4 does reflect the growth, so C is a fair wrong option.

FINAL: B

### spot-the-error, level ks3.phrase, index 53: C) buys a TV for £400

```
Level: ks3, gcse, level4

Percentage

A shop buys a TV for £400 and sells it for £520. A student calculates the percentage profit.

Worked solution: Step 1: Profit = £520 − £400 = £120
Step 2: % profit = (120 ÷ 520) × 100 = 23.1%

Which phrase of the question did the wrong step misread or ignore?

Options:
A) percentage profit
B) sells it for £520
C) buys a TV for £400

THE GAME ACCEPTS: A
```

**Working:** The error is in Step 2. Percentage profit should be calculated on the cost price: (120 ÷ 400) × 100 = 30%. The student divided by the selling price, £520, instead.

- **A (percentage profit):** This is the accepted answer. The student misunderstood what "percentage profit" means, because it is measured against cost.
- **B (sells it for £520):** The student read £520 correctly as the selling price. The mistake was using it as the base, not misreading it. This is a fair wrong option.
- **C (buys a TV for £400):** Step 2 does not use the cost price at all, yet it is the figure that should be the denominator. The faulty step therefore literally ignored the phrase giving the cost price. The question asks what the step "misread or ignored", so this is an equally reasonable answer. Students are commonly taught that "profit % is based on the cost price", which points straight to this phrase.

C is a correct answer on a reasonable reading of the question, so a student choosing it would be unfairly marked wrong.

FINAL: C

### spot-the-error, level ks3.phrase, index 73: A) width 10

```
Level: ks3, gcse, level4

Histogram

A histogram bar has width 10 and height 3. A student reads the frequency.

Worked solution: Step 1: Frequency = height = 3

Which phrase of the question did the wrong step misread or ignore?

Options:
A) width 10
B) frequency
C) height 3

THE GAME ACCEPTS: B
```

**Working:** In a histogram, the bar height is frequency density, not frequency. So the correct frequency is height × width = 3 × 10 = 30. The worked step wrote "Frequency = height = 3" and never used the width.

- **A) width 10**: The step left this out entirely, and the correct answer depends on it. That makes "width 10" the phrase the step most plainly **ignored**. A student choosing A has given a correct answer to the question as worded, so marking A wrong is unfair.
- **B) frequency** (accepted): The step misunderstood how frequency is found, so this is defensible. It is not reported because it is the accepted option.
- **C) height 3**: The step read the value 3 correctly and used it. The real mistake was leaving out the width, not misreading the height. Calling this the misread phrase is a stretch, so C works as a tempting distractor.

FINAL: A

### spot-the-error, level ks3.phrase, index 75: A) P(rain) = 0.4

```
Level: ks3, gcse, level4

Probability Tree

P(rain) = 0.4 over two days, and rain on one day does not affect the next. A student draws a tree diagram but makes an error in the second branch.

Worked solution: Step 1: Day 1: P(rain) = 0.4, P(no rain) = 0.6
Step 2: Day 2 after rain: P(rain) = 0.4, P(no rain) = 0.4

Which phrase of the question did the wrong step misread or ignore?

Options:
A) P(rain) = 0.4
B) tree diagram
C) two days

THE GAME ACCEPTS: C
```

**Working:**

- Rain on one day does not affect the next, so after rain on Day 1, Day 2 should still have P(rain) = 0.4 and P(no rain) = 1 − 0.4 = 0.6.
- The student wrote P(no rain) = 0.4 on Day 2. The rain probability of 0.4 has been applied to "no rain" as well, so the two branches add to 0.8, not 1.
- The phrase that was misread is therefore "P(rain) = 0.4". It says 0.4 belongs to rain only, so no rain must be 0.6. **A** is a correct answer and is unfairly rejected.
- **C ("two days")** is not misread. The student does draw two days with correct Day 1 values. Getting one Day 2 branch value wrong has nothing to do with the number of days, so C is not a sound answer.
- **B ("tree diagram")** is a weak link. You could say tree branches must sum to 1, but the student did draw a tree. The specific number they misused comes from "P(rain) = 0.4", so B is a fair wrong option.

FINAL: A

### spot-the-error, level ks3.phrase, index 78: B) radius 5

```
Level: ks3, gcse, level4

Circle Equation

A circle has centre (3, −2) and radius 5. A student writes the equation.

Worked solution: Step 1: (x − 3)² + (y + 2)² = 5

Which phrase of the question did the wrong step misread or ignore?

Options:
A) centre (3, −2)
B) radius 5
C) equation

THE GAME ACCEPTS: C
```

**Working**

- The circle equation is $(x-a)^2+(y-b)^2=r^2$. Here that gives $(x-3)^2+(y+2)^2=25$.
- **Centre (3, −2):** The student wrote $(x-3)$ and $(y+2)$, which is correct. So A is a fair wrong option.
- **Radius 5:** The right-hand side should be $5^2=25$. The student wrote 5, treating the radius as if it were $r^2$. This step misreads "radius 5", so B is a correct answer and is unfairly rejected.
- **Equation:** The student did write an equation of the correct form. The only fault is the radius value, so the accepted option C looks questionable. That is covered by another check.

FINAL: B

### spot-the-error, level ks3.phrase, index 79: C) 6/√3

```
Level: ks3, gcse, level4

Surds

A student is asked to rationalise 6/√3.

Worked solution: Step 1: 6/√3 × √3/√3 = 6√3/9

Which phrase of the question did the wrong step misread or ignore?

Options:
A) A student
B) rationalise
C) 6/√3

THE GAME ACCEPTS: B
```

**Working**

- Correct method: 6/√3 × √3/√3 = 6√3/(√3 × √3) = 6√3/3 = 2√3 ≈ 3.46.
- The worked solution gives 6√3/9 ≈ 1.15, which is the wrong value. The error is in the denominator: √3 × √3 was taken as 9, as though √3 were 3.
- **B ("rationalise")**: the student did rationalise. The new denominator, 9, is rational, so the instruction itself was followed. The method was right; only the arithmetic on the surd was wrong.
- **C ("6/√3")**: the mistake comes from mishandling the √3 in the given expression, treating it as 3 when squaring. On a reasonable reading of "which phrase was misread", C is a correct answer and arguably the best one.
- **A ("A student")**: this phrase is irrelevant to the error, so it is a fair wrong option.

FINAL: C

### spot-the-error, level ks3.phrase, index 83: A) radius 10 cm

```
Level: ks3, gcse, level4

Arc Length

A sector has radius 10 cm and angle 72°. A student finds the arc length.

Worked solution: Step 1: Arc length = (72/360) × π × 10 = 6.28 cm

Which phrase of the question did the wrong step misread or ignore?

Options:
A) radius 10 cm
B) angle 72°
C) arc length

THE GAME ACCEPTS: C
```

The correct arc length is $\frac{72}{360} \times 2\pi \times 10 = 12.57$ cm. The worked solution used $\pi \times 10$ instead of $2\pi \times 10$, so its answer of 6.28 cm is half the correct value.

Circumference is $\pi d$. Writing $\pi \times 10$ is exactly what you get by treating the 10 cm as a diameter. In other words, the step misread "radius 10 cm".

- **A (radius 10 cm):** This is a correct answer on a natural reading, arguably the most natural one. The step behaves as if 10 were the diameter, so a student who picks A is unfairly marked wrong.
- **B (angle 72°):** The step uses 72/360 correctly, so this is a good wrong option.
- **C (arc length):** This is the accepted answer, read as "used the wrong formula for arc length", so it is not reported here.

FINAL: A

### spot-the-error, level ks3.phrase, index 84: C) 2x + 3y = 13

```
Level: ks3, gcse, level4

Simultaneous

A student solves: 2x + 3y = 13 and 4x − y = 5 by substitution.

Worked solution: Step 1: From eq2: y = 4x − 5
Step 2: Sub into eq1: 2x + 3(4x − 5) = 13
Step 3: 2x + 12x − 5 = 13, so 14x = 18, x = 18/14

Which phrase of the question did the wrong step misread or ignore?

Options:
A) 4x − y = 5
B) by substitution
C) 2x + 3y = 13

THE GAME ACCEPTS: B
```

**Locating the error**

- Step 1: from $4x - y = 5$ we get $y = 4x - 5$. This is correct.
- Step 2: substituting into equation 1 gives $2x + 3(4x - 5) = 13$. This is correct, so the substitution itself was done properly.
- Step 3: $3(4x - 5)$ was expanded as $12x - 5$. It should be $12x - 15$. This is the wrong step.

**Checking each option**

- **B ("by substitution")**: The method was carried out correctly in Steps 1 and 2. The mistake is a bracket expansion, not a misreading of the instruction to use substitution. This makes the accepted answer doubtful, but that is checked separately.
- **C ($2x + 3y = 13$)**: The faulty step applied the coefficient 3 of $y$ from this equation only to $4x$, not to $-5$. In effect it mishandled "$3y$", treating it as $3 \times 4x - 5$ rather than $3(4x - 5)$. This is a reasonable reading of which phrase was mishandled, so C is defensible and unfairly rejected.
- **A ($4x - y = 5$)**: This equation was rearranged correctly in Step 1, so A is not a correct answer.

FINAL: C

### spot-the-error, level ks3.phrase, index 92: A) ∫

```
Level: ks3, gcse, level4

Integration

A student evaluates ∫(4x + 1) dx.

Worked solution: Step 1: ∫(4x + 1) dx = 4x² + x + c

Which phrase of the question did the wrong step misread or ignore?

Options:
A) ∫
B) 4x + 1
C) evaluates

THE GAME ACCEPTS: C
```

**Working:**

- The correct result is ∫(4x + 1) dx = 2x² + x + c.
- The student wrote 4x², so they raised the power but did not divide by the new power, 2.
- That is a misapplication of the integration rule. The symbol ∫ is what calls for that rule, so A ("∫") is a correct answer on a reasonable reading.
- B ("4x + 1") is not supported. The integrand was copied correctly and the error lies in the operation, not in reading the expression.
- C ("evaluates") is the accepted option. The word does not obviously point to this error, but that is checked separately.

So A is unfairly rejected.

FINAL: A

### spot-the-error, level ks3.phrase, index 93: C) (2x + 5)³

```
Level: ks3, gcse, level4

Chain Rule

y = (2x + 5)³. A student finds dy/dx.

Worked solution: Step 1: dy/dx = 3(2x + 5)²

Which phrase of the question did the wrong step misread or ignore?

Options:
A) finds dy/dx
B) student
C) (2x + 5)³

THE GAME ACCEPTS: A
```

**Working:** The correct derivative is $\frac{dy}{dx} = 3(2x+5)^2 \times 2 = 6(2x+5)^2$. The student's step leaves out the factor 2, which is the derivative of the inner function $2x+5$. In other words, the student treated $(2x+5)^3$ as if it were $x^3$ with no inner function to differentiate.

- **C) "(2x + 5)³":** The error comes from ignoring the inner bracket $2x+5$ inside this expression. A student could reasonably name this phrase as the one that was misread or ignored. It is arguably the most direct answer, so marking it wrong would be unfair.
- **A) "finds dy/dx":** This is the accepted answer. The student did attempt to find $\frac{dy}{dx}$ and got it wrong. It is not my job here to judge it.
- **B) "student":** This is irrelevant to the error, so it is a fair wrong option.

FINAL: C

### spot-the-error, level ks3.phrase, index 97: B) [[4, 1], [2, 3]]

```
Level: ks3, gcse, level4

Eigenvalue

Matrix A = [[4, 1], [2, 3]]. A student finds the eigenvalues.

Worked solution: Step 1: det(A − λI) = 0
Step 2: (4−λ)(3−λ) + 2 = 0

Which phrase of the question did the wrong step misread or ignore?

Options:
A) eigenvalues
B) [[4, 1], [2, 3]]
C) A student finds

THE GAME ACCEPTS: A
```

**Working**

- The correct characteristic equation is $(4-\lambda)(3-\lambda) - (1)(2) = 0$, which gives $\lambda^2 - 7\lambda + 10 = 0$ and so $\lambda = 2$ or $5$.
- The student wrote $+2$ instead of $-2$.
- Step 1, $\det(A-\lambda I)=0$, is the correct setup for finding eigenvalues. So the student did not misunderstand the "eigenvalues" phrase. The error happens entirely in Step 2.
- Step 2 is where the matrix entries are used. The off-diagonal entries are $1$ and $2$, and their product enters with a minus sign. Writing $+2$ is exactly what you would get if one off-diagonal entry were read as negative, e.g. $[[4,-1],[2,3]]$. So "the student misread or mishandled the matrix $[[4,1],[2,3]]$" is at least as reasonable a diagnosis as "misread eigenvalues". Arguably it is more reasonable, because the eigenvalue setup itself was correct.
- Option C, "A student finds", is irrelevant to the error. It is a fair wrong option.

Option B is a correct answer on a reasonable reading of the question, so a student who picks it is unfairly marked wrong.

FINAL: B

### spot-the-error, level ks3.phrase, index 98: B) (x+1)(x−1)

```
Level: ks3, gcse, level4

Partial Fractions

A student expresses 1/((x+1)(x−1)) in partial fractions.

Worked solution: Step 1: 1/((x+1)(x−1)) = A/(x+1) + B/(x+1)

Which phrase of the question did the wrong step misread or ignore?

Options:
A) partial fractions
B) (x+1)(x−1)
C) expresses

THE GAME ACCEPTS: A
```

**Working:** The correct set-up is $\frac{A}{x+1} + \frac{B}{x-1}$. In Step 1 the student wrote the second denominator as $(x+1)$ instead of $(x-1)$. That means the factor $(x-1)$ in the given denominator was misread.

- **A) "partial fractions"** is the accepted answer. You could argue the student broke the rule for setting up partial fractions, but this option is not under review here.
- **B) "(x+1)(x−1)"** is the most direct description of the error, since the student misread this exact phrase. A student choosing it is answering correctly on a natural reading of the question, so it is unfairly rejected.
- **C) "expresses"** has nothing to do with the error, so it is a fair wrong option.

FINAL: B

### spot-the-error, level ks3.phrase, index 104: A) −3 + 3j

```
Level: ks3, gcse, level4

Modulus-Argument

A complex number is z = −3 + 3j. An engineer converts to modulus-argument form.

Worked solution: Step 1: |z| = √(9 + 9) = 3√2
Step 2: arg(z) = arctan(3/−3) = arctan(−1) = −45°

Which phrase of the question did the wrong step misread or ignore?

Options:
A) −3 + 3j
B) engineer converts
C) modulus-argument form

THE GAME ACCEPTS: C
```

**FINAL: A**

**Working:**
- z = −3 + 3j has a negative real part and a positive imaginary part, so it lies in the second quadrant.
- The correct argument is 180° − 45° = 135°.
- Step 2 took arctan(−1) = −45°, which is a fourth-quadrant angle. The step ignored which quadrant the signs of z put it in.

**Option A ("−3 + 3j"):** The mistake comes directly from ignoring the signs of the real and imaginary parts of this number. These signs are what fix the quadrant. Saying the step ignored "−3 + 3j" is a correct reading of the question, arguably more direct than C. A student who picks A would be unfairly marked wrong.

**Option B ("engineer converts"):** This phrase has nothing to do with the error. It is a good wrong option.

**Option C ("modulus-argument form"):** This is the accepted answer. I do not judge it here.

FINAL: A

### spot-the-error, level ks3.phrase, index 111: C) 12, 6, 3, 1.5

```
Level: ks3, gcse, level4

Geometric Series

A geometric series goes: 12, 6, 3, 1.5... A student identifies r to find S∞.

Worked solution: Step 1: r = 12/6 = 2
Step 2: S∞ = 12/(1−2) = −12

Which phrase of the question did the wrong step misread or ignore?

Options:
A) identifies r
B) geometric series
C) 12, 6, 3, 1.5

THE GAME ACCEPTS: A
```

**Working**

The error is in Step 1. The student computes r = 12/6 = 2, but r is each term divided by the one before it: r = 6/12 = ½. Step 2 then uses r = 2, which gives the impossible result S∞ = −12. A sum to infinity only exists when |r| < 1.

- **A) "identifies r"** is the accepted answer. It names the task the faulty step was doing. That task wording carries no information that could be misread; it only says what the student was trying to do.
- **B) "geometric series"** is a good wrong option. The student did treat the sequence as geometric with a constant ratio, so this phrase was not misread.
- **C) "12, 6, 3, 1.5"** is the phrase that actually holds the information the student got wrong. The terms visibly halve each time (12 → 6 → 3 → 1.5), so r must be ½. Getting r = 2 means the student either divided the terms the wrong way round or ignored that the terms are decreasing. On a reasonable reading, the wrong step misread or ignored exactly this phrase. A student choosing C is arguably more precise than the accepted answer.

So C is a correct answer on a reasonable reading of the question and is unfairly rejected.

FINAL: C

### spot-the-error, level ks3.phrase, index 113: A) find x

```
Level: ks3, gcse, level4

Cramer's Rule

System: 2x + 3y = 7, x + 4y = 9. A student uses Cramer’s rule to find x.

Worked solution: Step 1: A = [[2,3],[1,4]], det(A) = 8−3 = 5
Step 2: A₁ = [[2,7],[1,9]], det(A₁) = 18−7 = 11

Which phrase of the question did the wrong step misread or ignore?

Options:
A) find x
B) 2x + 3y = 7
C) Cramer’s rule

THE GAME ACCEPTS: C
```

**Working**

- Cramer's rule for $x$ replaces the **first** column of $A$ with the constants: $A_x = \begin{pmatrix}7 & 3\\9 & 4\end{pmatrix}$, so $\det(A_x) = 28 - 27 = 1$ and $x = \tfrac{1}{5}$.
- The student used $A_1 = \begin{pmatrix}2 & 7\\1 & 9\end{pmatrix}$. This replaces the **second** column, which is exactly the correct Cramer matrix for finding $y$. It gives $\det = 11$ and $y = \tfrac{11}{5}$.
- So the student did not misuse Cramer's rule. They applied it correctly but to the wrong variable. The phrase they ignored is "find x". Option A is at least as defensible as the accepted C, and arguably better.
- Option B is a good wrong option. The coefficients 2, 3, 7 from that equation were copied correctly.

FINAL: A

### spot-the-error, level ks3.phrase, index 122: C) ∫₀¹

```
Level: ks3, gcse, level4

Integration by Substitution

A student evaluates ∫₀¹ 2x(x² + 1)³ dx using the substitution u = x² + 1.

Worked solution: Step 1: u = x² + 1, du = 2x dx
Step 2: ∫₀¹ 2x(x² + 1)³ dx = ∫₀¹ u³ du
Step 3: [u⁴/4]₀¹ = 1/4

Which phrase of the question did the wrong step misread or ignore?

Options:
A) 2x(x² + 1)³
B) substitution u = x² + 1
C) ∫₀¹

THE GAME ACCEPTS: B
```

**Working:**

- The correct substitution is u = x² + 1, so du = 2x dx.
- The limits must change with it. When x = 0, u = 1. When x = 1, u = 2.
- So the integral is ∫₁² u³ du = [u⁴/4]₁² = 4 − 1/4 = 15/4.
- The worked solution wrongly kept the limits 0 and 1 in Step 2.

**Option A (2x(x² + 1)³):** The integrand was converted correctly to u³ du, so nothing was misread here. A is a fair wrong option.

**Option B (substitution u = x² + 1):** This is the accepted answer. It works because the student did not apply the substitution to the limits.

**Option C (∫₀¹):** The error lies in the limits themselves. The student treated the x-limits 0 and 1 as if they were u-limits. "The student misread the limits ∫₀¹" describes the wrong step at least as directly as B does. A student who picks C has found the exact place where the mistake happens, so marking C wrong is unfair.

FINAL: C

### surd-simplifier, level alevel, index 40: C) \dfrac{4+2\sqrt{3}}{2}

```
Level: alevel

Rationalise fully

\dfrac{\sqrt{3}+1}{\sqrt{3}-1}

Options:
A) 4+2\sqrt{3}
B) 2+\sqrt{3}
C) \dfrac{4+2\sqrt{3}}{2}
D) \sqrt{3}+1

THE GAME ACCEPTS: B
```

**Working**

Multiply the numerator and the denominator by the conjugate $\sqrt{3}+1$:

$$\frac{(\sqrt3+1)^2}{(\sqrt3)^2-1^2}=\frac{3+2\sqrt3+1}{2}=\frac{4+2\sqrt3}{2}=2+\sqrt3$$

**Checking each option**

- **A)** $4+2\sqrt3$ is the numerator with the division by 2 left out. It is wrong.
- **B)** $2+\sqrt3$ is the accepted answer.
- **C)** $\dfrac{4+2\sqrt3}{2}$ equals $2+\sqrt3$ exactly. Its denominator is rational, so it is fully rationalised. The question asks to "rationalise fully", not to "simplify fully". A student who picks C has given a correct, rationalised value equal to the accepted answer, so marking it wrong is unfair.
- **D)** $\sqrt3+1$ is just the original numerator. It is wrong.

FINAL: C

### test-the-claim, level normal.decision, index 6: B) Do not reject H0

```
Level: normal

A cereal box states mean weight 750g, σ = 10g. A consumer group samples 40 boxes and finds mean 747.5g. Test at 10%.

Significance level (%): 10

Carry out the test. Is H0 rejected?

Options:
A) Reject H0
B) Do not reject H0

THE GAME ACCEPTS: A
```

**Flagged: B.** The question never states the alternative hypothesis, and the decision flips depending on which one the student uses.

**Test statistic**

$z = \dfrac{747.5 - 750}{10/\sqrt{40}} = \dfrac{-2.5}{1.581} \approx -1.58$

**One-tailed reading** ($H_1: \mu < 750$, a consumer group suspecting underweight boxes)

- The 10% critical value is $-1.2816$.
- Since $-1.58 < -1.28$, $H_0$ is rejected. This gives A, the accepted answer.

**Two-tailed reading** ($H_1: \mu \neq 750$)

- The critical values are $\pm 1.645$.
- Since $|{-1.58}| < 1.645$, $H_0$ is not rejected. This gives B.

**Judgement**

The consumer-group context hints at a one-tailed test. However, the question only says "Test at 10%" and never states the direction. With no alternative given, a two-tailed test is a reasonable default, and it gives the opposite conclusion. A student who chooses B after a correct two-tailed test would therefore be unfairly marked wrong.

FINAL: B

### test-the-claim, level normal.h1, index 3: D) \mu \neq 50

```
Level: normal

A production line produces components with mean diameter 50mm, σ = 0.8mm. A sample of 16 components has mean 49.4mm. Test at 1%.

Significance level (%): 1

Choose the alternative hypothesis H1.

Options:
A) \mu = 50
B) \mu < 50
C) \mu > 50
D) \mu \neq 50

THE GAME ACCEPTS: B
```

**Working**

- The question gives the context, the sample result and the significance level. It does **not** say "test whether the mean has decreased" or anything else directional.
- With no direction stated, the standard approach in UK A-level is a two-tailed test, so H1 is μ ≠ 50.
- The context supports a two-tailed test too. For a manufactured component, a diameter that is too large is just as much a problem as one that is too small.
- Taking H1 as μ < 50 only because the sample mean (49.4) is below 50 means choosing the hypothesis after looking at the data. That is poor statistical practice.
- The test statistic is z = (49.4 − 50)/(0.8/√16) = −3. H0 is rejected at 1% either way, but that does not decide which H1 is correct.

**Other options**

- **A (μ = 50)** is the null hypothesis, not an alternative, so it is a good wrong option.
- **C (μ > 50)** has the wrong direction, so it is a good wrong option.
- **D (μ ≠ 50)** is the correct alternative hypothesis on a reasonable reading of the question as worded, and arguably the best answer. A student who picks it is unfairly marked wrong.

FINAL: D

### test-the-claim, level normal.h1, index 6: C) \mu \neq 750

```
Level: normal

A cereal box states mean weight 750g, σ = 10g. A consumer group samples 40 boxes and finds mean 747.5g. Test at 10%.

Significance level (%): 10

Choose the alternative hypothesis H1.

Options:
A) \mu = 750
B) \mu > 750
C) \mu \neq 750
D) \mu < 750

THE GAME ACCEPTS: D
```

**Answer: C is unfairly rejected.**

- **A** ($\mu = 750$) is the null hypothesis, not an alternative. It is a good wrong option.
- **B** ($\mu > 750$) fits neither the context nor the data, since the sample mean is below 750. It is a good wrong option.
- **D** ($\mu < 750$) is the accepted answer. It assumes the consumer group suspects the boxes are underweight.
- **C** ($\mu \neq 750$) needs a closer look. The question never says the group believes the boxes are underweight. It only says "Test at 10%", with no direction such as "test whether the mean weight is less than stated."
  - With no stated direction, testing whether the claimed mean of 750 g is correct is a natural reading. That makes the test two-tailed.
  - Choosing a one-tailed direction only because the sample mean came out below 750 is poor practice. The hypotheses should come from the question, not from the data.
  - The "consumer group" setting hints at concern about underweight boxes. But the question as written does not specify a direction, so a student choosing C is giving a defensible answer.

FINAL: C

### test-the-claim, level normal.h1, index 10: A) \mu \neq 45

```
Level: normal

A fuel efficiency claim states mean 45mpg, σ = 4mpg. A sample of 20 journeys gives mean 43.2mpg. Test at 5%.

Significance level (%): 5

Choose the alternative hypothesis H1.

Options:
A) \mu \neq 45
B) \mu > 45
C) \mu < 45
D) \mu = 45

THE GAME ACCEPTS: C
```

**Working:**

- H0 is μ = 45, so D is the null hypothesis and cannot be H1. D is a good wrong option.
- B (μ > 45) has no support. Nothing in the context points to the mean being higher, and the sample mean is below 45. B is a good wrong option.
- C (μ < 45) is the accepted answer. It fits the idea of suspecting the claim overstates fuel efficiency.
- A (μ ≠ 45): the question only says "A fuel efficiency claim states mean 45mpg… Test at 5%." It gives no directional wording such as "test whether the mean is lower" or "test whether the claim is exaggerated."
  - At A-level, the direction of H1 must come from the question's wording, not from the sample result. Choosing μ < 45 because 43.2 < 45 is bad practice.
  - Read literally, the task is to test whether the claim of 45 mpg is correct. That is a two-tailed test with H1: μ ≠ 45.
  - So A is a correct answer on a reasonable reading, and a student choosing it would be unfairly marked wrong.

FINAL: A

### test-the-claim, level poisson, index 0: A) \mu = 8

```
Level: poisson

A hospital records an average of 8 emergency admissions per day. Following a new triage system, only 3 admissions are recorded on one day. Test at 5% whether admissions have decreased.

Significance level (%): 5

Cumulative probabilities: P(X \leq 3) = 0.0424
P(X \leq 4) = 0.0996
P(X \leq 2) = 0.0138

Choose the null hypothesis H0.

Options:
A) \mu = 8
B) \lambda > 8
C) \lambda = 8
D) \lambda \neq 8

THE GAME ACCEPTS: C
```

**Accepted answer, C (λ = 8):** this is the standard null hypothesis. It states that the Poisson rate is unchanged.

**A) μ = 8:** for a Poisson distribution the mean μ is the parameter λ. So "μ = 8" states exactly the same hypothesis as "λ = 8", just in different notation. UK mark schemes commonly accept either symbol (for example, "H₀: λ = 8 (or μ = 8)"). The question does not say which symbol to use, so a student choosing A has given a correct null hypothesis and would be unfairly marked wrong.

**B) λ > 8:** a null hypothesis must contain equality, and this is the wrong direction anyway. It is a good wrong option.

**D) λ ≠ 8:** this is a two-tailed alternative-style statement, not a null hypothesis. It is a good wrong option.

FINAL: A

### test-the-claim, level poisson, index 1: D) \mu = 5

```
Level: poisson

A call centre receives an average of 5 complaints per hour. In one hour, 10 complaints are received. Test at 5% whether complaints have increased.

Significance level (%): 5

Cumulative probabilities: P(X \geq 9) = 0.0681
P(X \geq 10) = 0.0318
P(X \geq 11) = 0.0137

Choose the null hypothesis H0.

Options:
A) \lambda = 5
B) \lambda < 5
C) \lambda \neq 5
D) \mu = 5

THE GAME ACCEPTS: A
```

**Working:**

- The question asks whether complaints have *increased*, so the test is one-tailed. The hypotheses are H₀: λ = 5 and H₁: λ > 5.
- **B (λ < 5)** is wrong. A null hypothesis is a statement of equality, and the direction is wrong anyway.
- **C (λ ≠ 5)** is wrong. That is a two-tailed alternative hypothesis, not a null hypothesis.
- **D (μ = 5)** is unfairly rejected. The Poisson parameter is the mean rate, so "the mean number of complaints per hour is 5" says the same thing as λ = 5. The question never defines either symbol. Writing X ~ Po(μ) is standard in some texts. UK mark schemes (e.g. Edexcel) generally accept "H₀: λ = 5 (or μ = 5)". A student who picks D has stated the correct null hypothesis with a different but legitimate symbol, so it should not be marked wrong.

FINAL: D

### test-the-claim, level poisson, index 2: C) \mu = 3

```
Level: poisson

A factory machine produces an average of 3 faults per week. In a sample week, 7 faults are recorded. Test at 5% whether the fault rate has changed.

Significance level (%): 5

Cumulative probabilities: P(X \geq 7) = 0.0335
P(X \geq 8) = 0.0119
P(X \leq 0) = 0.0498

Choose the null hypothesis H0.

Options:
A) \lambda < 3
B) \lambda > 3
C) \mu = 3
D) \lambda = 3

THE GAME ACCEPTS: D
```

**Option D ($\lambda = 3$)** is the standard null hypothesis for a Poisson rate. The test is two-tailed because we are asked whether the rate has *changed*.

- **A ($\lambda < 3$)** is wrong. A null hypothesis must be an equality, and an inequality like this belongs in $H_1$.
- **B ($\lambda > 3$)** is wrong for the same reason. It is a one-tailed alternative, not a null.
- **C ($\mu = 3$)** says the population mean number of faults per week is 3. For a Poisson distribution the mean equals $\lambda$, so $\mu = 3$ and $\lambda = 3$ make the same claim. The question never introduces $\lambda$ or fixes any notation; it only says "an average of 3 faults per week". $\mu$ is the standard symbol for a population mean, and some UK texts write the Poisson parameter as $\mu$. A student who picks C has stated the null hypothesis correctly, just with a different symbol. Marking it wrong punishes notation the question never specified.

FINAL: C

### test-the-claim, level poisson, index 3: B) \mu = 6

```
Level: poisson

A road has an average of 6 accidents per month. After new speed cameras, 1 accident occurs in a month. Test at 1%.

Significance level (%): 1

Cumulative probabilities: P(X \leq 0) = 0.0025
P(X \leq 1) = 0.0174
P(X \leq 2) = 0.0620

Choose the null hypothesis H0.

Options:
A) \lambda > 6
B) \mu = 6
C) \lambda \neq 6
D) \lambda = 6

THE GAME ACCEPTS: D
```

**B is also correct and unfairly rejected; A and C are fair wrong options.**

The number of accidents per month is modelled as Poisson with parameter λ. The null hypothesis must state the claimed value with an equals sign, so H0: λ = 6 (D, accepted) is correct.

- **A) λ > 6:** A null hypothesis must be an equality, and this direction does not even match the suspected change, which is a decrease. It is a fair wrong option.
- **C) λ ≠ 6:** This is the form of a two-tailed alternative hypothesis, not a null. It is a fair wrong option.
- **B) μ = 6:** For a Poisson distribution the mean μ equals λ. The question itself states the claim as "an average of 6 accidents per month", so H0: μ = 6 says exactly the same thing as λ = 6, just using the mean symbol. Some UK texts write the Poisson mean as μ. The only difference from D is notation, so marking B wrong is unfair.

FINAL: B

### test-the-claim, level poisson, index 4: D) \mu = 12

```
Level: poisson

A radioactive source emits an average of 4 particles per minute. In 3 minutes, 20 particles are emitted. Test at 1% whether the emission rate has increased. Any probability not listed can be found with your calculator's Poisson distribution functions.

Significance level (%): 1

Cumulative probabilities: P(X \geq 20) = 0.0213
P(X \geq 21) = 0.0116
P(X \geq 19) = 0.0374

Choose the null hypothesis H0.

Options:
A) \lambda \neq 12
B) \lambda = 12
C) \lambda = 20
D) \mu = 12

THE GAME ACCEPTS: B
```

**Working**

- The rate is 4 per minute, so over 3 minutes the expected count is $4 \times 3 = 12$.
- The test asks whether the rate has increased. The null hypothesis states the rate is unchanged, a mean of 12 over 3 minutes.
- **B ($\lambda = 12$)** is the accepted answer.
- **A ($\lambda \neq 12$)** is wrong. It uses $\neq$, which belongs to a two-tailed alternative hypothesis, not a null hypothesis.
- **C ($\lambda = 20$)** is wrong. It plugs in the observed count, which is a classic error.
- **D ($\mu = 12$)** states the same hypothesis as B. For a Poisson distribution the parameter is the mean, so $\mu = \lambda = 12$. The question never defines $\lambda$ as the required symbol, and the test is about the population mean. Writing H₀ as $\mu = 12$ is a correct statement of the null hypothesis. It differs from B only in notation, so marking it wrong is unfair. This is a judgement call: a student following the usual UK convention of writing $\lambda$ would pick B, but D is still mathematically correct.

FINAL: D

### test-the-claim, level poisson, index 5: D) \mu = 10

```
Level: poisson

A website receives an average of 10 visits per hour. In one hour, 4 visits are recorded. Test at 10% whether the visit rate has changed. Any probability not listed can be found with your calculator's Poisson distribution functions.

Significance level (%): 10

Cumulative probabilities: P(X \leq 4) = 0.0293
P(X \leq 5) = 0.0671
P(X \geq 16) = 0.0487
P(X \geq 17) = 0.0270

Choose the null hypothesis H0.

Options:
A) \lambda > 10
B) \lambda = 10
C) \lambda < 10
D) \mu = 10

THE GAME ACCEPTS: B
```

**Working**

- The visit rate is modelled as $X \sim \text{Po}(\lambda)$ with a claimed mean of 10.
- The test asks whether the rate has *changed*, so it is two-tailed with $H_1: \lambda \neq 10$.
- The null hypothesis is the equality $H_0: \lambda = 10$, which is option B (accepted).

**Other options**

- **A ($\lambda > 10$) and C ($\lambda < 10$):** A null hypothesis must state equality, and these are one-tailed alternatives anyway. Both are correctly rejected.
- **D ($\mu = 10$):** For a Poisson distribution the parameter is the mean, so $\mu = \lambda$. "$\mu = 10$" states exactly the same hypothesis as "$\lambda = 10$". Using $\mu$ for the Poisson mean is a common and legitimate notation; as I recall, UK mark schemes such as Edexcel's accept hypotheses in terms of $\lambda$ or $\mu$. A student choosing D has given the correct null hypothesis in different notation, so marking it wrong is unfair.

FINAL: D

### test-the-claim, level poisson, index 6: D) \mu = 16

```
Level: poisson

A machine produces an average of 2 defects per hour. Over an 8-hour shift, 9 defects are recorded. Test at 5% whether defect rate has decreased.

Significance level (%): 5

Cumulative probabilities: P(X \leq 8) = 0.0220
P(X \leq 9) = 0.0433
P(X \leq 10) = 0.0774

Choose the null hypothesis H0.

Options:
A) \lambda \neq 16
B) \lambda = 16
C) \lambda = 9
D) \mu = 16

THE GAME ACCEPTS: B
```

**Working**

- The rate is 2 defects per hour, so over 8 hours the expected number is 2 × 8 = 16.
- The null hypothesis is that the rate has not changed: the Poisson mean for the shift is 16.

**Each option**

- **A) λ ≠ 16:** This is a two-tailed alternative, not a null hypothesis. It is wrong.
- **B) λ = 16:** This is the accepted answer.
- **C) λ = 9:** This uses the observed value as the parameter. It is wrong.
- **D) μ = 16:** For a Poisson distribution the mean equals the parameter, and Po(μ) is standard notation in UK specifications. Mark schemes such as Edexcel's accept "λ = 2 (or μ = 2)". The question never names a symbol for the parameter. So μ = 16 states exactly the same hypothesis as B, and marking it wrong would be unfair.

FINAL: D

### test-the-claim, level poisson, index 7: A) \mu = 2

```
Level: poisson

A forest records an average of 2 lightning strikes per square kilometre per year. An exposed ridge of 1 km² records 5 strikes in one year. Test at 10%.

Significance level (%): 10

Cumulative probabilities: P(X \geq 4) = 0.1429
P(X \geq 5) = 0.0527
P(X \geq 6) = 0.0166

Choose the null hypothesis H0.

Options:
A) \mu = 2
B) \lambda < 2
C) \lambda \neq 2
D) \lambda = 2

THE GAME ACCEPTS: D
```

**Working:**

- The parameter under test is the mean number of strikes per km² per year.
- So H0 is that the mean equals 2, and H1 would be λ > 2.
- **B (λ < 2)** and **C (λ ≠ 2)** contain inequalities. A null hypothesis must state a single value, so both are good wrong options.
- **A (μ = 2)** says the same thing as D. The mean of a Poisson distribution equals its parameter, and μ is the standard symbol for a population mean. Some UK texts also write the Poisson distribution as Po(μ). The question never defines λ or μ, so neither symbol is privileged. A student who picks A has stated a correct null hypothesis.

A is unfairly rejected, although this depends on the game treating λ as the only acceptable symbol.

FINAL: A

### test-the-claim, level poisson, index 8: A) \mu = 4

```
Level: poisson

A bakery produces an average of 4 mis-shapen loaves per batch. A new oven produces 9 mis-shapen loaves in one batch. Test at 1%. Any probability not listed can be found with your calculator's Poisson distribution functions.

Significance level (%): 1

Cumulative probabilities: P(X \geq 10) = 0.0081
P(X \geq 11) = 0.0028
P(X \leq 0) = 0.0183

Choose the null hypothesis H0.

Options:
A) \mu = 4
B) \lambda < 4
C) \lambda > 4
D) \lambda = 4

THE GAME ACCEPTS: D
```

**A is unfairly rejected.**

**Working:** The test asks whether the mean number of mis-shapen loaves per batch is still 4. So the null hypothesis must state the parameter equals 4. Option D, $\lambda = 4$, is correct and accepted.

- **A) $\mu = 4$:** For a Poisson distribution the mean is $\lambda$, so $\mu = 4$ says exactly the same thing as $\lambda = 4$. The only difference is the symbol. UK textbooks generally write Poisson hypotheses with $\lambda$, but a hypothesis about the population mean is still correct. Marking this wrong punishes notation, not understanding.
- **B) $\lambda < 4$:** This is an inequality, so it cannot be a null hypothesis. It also points the wrong way. This is a fair wrong option.
- **C) $\lambda > 4$:** This is the alternative hypothesis, $H_1$, not $H_0$. This is a fair wrong option.

FINAL: A

### test-the-claim, level poisson, index 9: B) \mu = 3

```
Level: poisson

A GP surgery records an average of 3 no-shows per day. On one day, 8 no-shows occur. Test at 5%.

Significance level (%): 5

Cumulative probabilities: P(X \geq 7) = 0.0335
P(X \geq 8) = 0.0119
P(X \geq 6) = 0.0839

Choose the null hypothesis H0.

Options:
A) \lambda = 3
B) \mu = 3
C) \lambda < 3
D) \lambda \neq 3

THE GAME ACCEPTS: A
```

**Working**

- The variable is the number of no-shows per day, X ~ Po(λ).
- The null hypothesis states that the historical rate holds: **H₀: λ = 3**. This is the accepted option A.

**Checking the other options**

- **C) λ < 3**: This is not a valid H₀. A null hypothesis must state a single parameter value. An inequality like this could only appear in H₁, and here it would point the wrong way, because the alternative is λ > 3.
- **D) λ ≠ 3**: This is an alternative-hypothesis form, not a null. It also suits a two-tailed test, which this is not. It is a good wrong option.
- **B) μ = 3**: For a Poisson distribution, the mean μ equals λ, so "μ = 3" makes exactly the same claim as "λ = 3". UK exam boards accept either symbol: Edexcel mark schemes for Poisson tests typically say "H₀: λ = 3 (allow μ)". The only difference from A is the letter used, so a student choosing B has given a correct null hypothesis and would be unfairly marked wrong.

FINAL: B

### test-the-claim, level poisson, index 10: D) \mu = 12

```
Level: poisson

Emails arrive at an average rate of 6 per hour. In a 2-hour period, 18 emails arrive. Test at 5%. Any probability not listed can be found with your calculator's Poisson distribution functions.

Significance level (%): 5

Cumulative probabilities: P(X \geq 19) = 0.0374
P(X \geq 20) = 0.0213
P(X \leq 5) = 0.0203
P(X \leq 6) = 0.0458

Choose the null hypothesis H0.

Options:
A) \lambda \neq 6
B) \lambda = 18
C) \lambda = 12
D) \mu = 12

THE GAME ACCEPTS: C
```

**Working:**

- The rate of 6 per hour scales to 12 for a 2-hour period. So $H_0$ is that the mean of the Poisson distribution is 12.
- **A)** $\lambda \neq 6$ is not a null hypothesis. It uses the inequality form of an alternative hypothesis, and it also uses the wrong time scale. Wrong.
- **B)** $\lambda = 18$ uses the observed value instead of the hypothesised mean. Wrong.
- **C)** $\lambda = 12$ is the accepted answer.
- **D)** $\mu = 12$ states that the population mean is 12. For a Poisson distribution the mean is the parameter, so this is the same hypothesis as $\lambda = 12$. Some UK texts write the Poisson parameter as $\mu$. Edexcel mark schemes accept "$\lambda$ or $\mu$" for Poisson hypotheses. A student choosing D has given a correct null hypothesis in different notation, so marking it wrong is unfair.

FINAL: D

### test-the-claim, level poisson, index 11: B) \mu = 5

```
Level: poisson

A security system triggers an average of 5 false alarms per week. After recalibration, 2 false alarms occur in one week. Test at 10%.

Significance level (%): 10

Cumulative probabilities: P(X \leq 1) = 0.0404
P(X \leq 2) = 0.1247
P(X \leq 3) = 0.2650

Choose the null hypothesis H0.

Options:
A) \lambda > 5
B) \mu = 5
C) \lambda \neq 5
D) \lambda = 5

THE GAME ACCEPTS: D
```

**Working**

- The test is for a Poisson rate. The claimed average is 5 false alarms per week. So H0 sets the parameter equal to 5, and H1 is λ < 5, because we are testing for a reduction. The accepted answer D, λ = 5, is right.
- **A) λ > 5:** This is an inequality, and it points the wrong way. It cannot be a null hypothesis, so it is a good distractor.
- **C) λ ≠ 5:** This is a two-tailed alternative-style statement, not H0. It is a good distractor.
- **B) μ = 5:** For a Poisson distribution, the mean μ equals λ. So "μ = 5" says the population mean rate is 5, which is the same hypothesis as λ = 5. Some textbooks write the Poisson parameter as μ, for example Po(μ). UK mark schemes routinely accept μ in place of λ for Poisson hypotheses. A student choosing B has stated the correct null hypothesis, so marking B wrong is unfair.

FINAL: B

### test-the-claim, level poisson.h1, index 9: A) \lambda \neq 3

```
Level: poisson

A GP surgery records an average of 3 no-shows per day. On one day, 8 no-shows occur. Test at 5%.

Significance level (%): 5

Cumulative probabilities: P(X \geq 7) = 0.0335
P(X \geq 8) = 0.0119
P(X \geq 6) = 0.0839

Choose the alternative hypothesis H1.

Options:
A) \lambda \neq 3
B) \lambda < 3
C) \lambda = 3
D) \lambda > 3

THE GAME ACCEPTS: D
```

**Flag A.** The question never says what is being tested. It does not mention an increase. It just says 8 no-shows occurred and asks for a test at 5%.

- **D (accepted), $\lambda > 3$:** This is the intended one-tailed reading. It is suggested by the upper-tail probabilities given.
- **A, $\lambda \neq 3$:** No direction is given. In standard A-level practice, hypotheses are set before the data is seen. You should not choose the direction just because the observed value (8) is above 3. Without a stated claim that the rate has *increased*, the default alternative is two-tailed, $H_1: \lambda \neq 3$. That is a correct answer on a reasonable reading of the question as worded. As a check, $P(X \geq 8) = 0.0119 < 0.025$, so a two-tailed test still works with the data given.
- **B, $\lambda < 3$:** Nothing in the question supports a decrease, so this is a fair wrong option.
- **C, $\lambda = 3$:** This is the null hypothesis, not an alternative, so it is a fair wrong option.

FINAL: A

### word-problem-decoder, level ks3, index 71: A) Algebra — Forming Expressions

```
Level: ks3, gcse

A cinema sells adult tickets and child tickets. On Monday, 3 adult tickets and 5 child tickets are sold for a total of £44. On Tuesday, 5 adult tickets and 2 child tickets are sold for a total of £48. Find the price of each type of ticket.

Highlighted phrase: "3 adult tickets and 5 child tickets"
Which one topic does the highlighted phrase call for?

Options:
A) Algebra — Forming Expressions
B) Algebra — Equations & Inequalities
C) Algebra — Functions
D) Algebra — Simultaneous Equations
E) Algebra — Quadratics
F) Algebra — Sequences

THE GAME ACCEPTS: D
```

The whole problem is a simultaneous equations problem: 3a + 5c = 44 and 5a + 2c = 48. That justifies the accepted answer, D.

The question asks about the highlighted phrase only, "3 adult tickets and 5 child tickets". This phrase does not include the total "£44", so it gives no equation. On its own it converts to the algebraic expression 3a + 5c, which is **forming expressions**. A student who reads the question literally and picks A, Forming Expressions, has a correct answer for what is highlighted. So A is unfairly rejected.

The other options do not fit:
- **B (Equations & Inequalities):** the phrase has no "=" or total, so it forms no equation. Solving a single linear equation is not what is called for.
- **C (Functions):** the phrase has nothing to do with functions.
- **E (Quadratics):** the problem has no squared terms.
- **F (Sequences):** the phrase describes no sequence.

FINAL: A

Cost: pass 1 $5.58, pass 2 $0.40, total $5.98.
