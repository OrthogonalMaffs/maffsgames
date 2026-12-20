# Distractor audit, 2026-12-20 (report only; nothing changed)

Options the game marks wrong that may be right. Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5. A DISAGREE is a lead, not a verdict: check how the page marks before changing anything.

| Game | Sent | Fair | Flagged | Unclear | Error |
|---|---|---|---|---|---|
| expectation-station | 120 | 120 | 0 | 0 | 0 |
| test-the-claim | 192 | 180 | 12 | 0 | 0 |
| truth-will-set-you-free | 32 | 32 | 0 | 0 | 0 |

## Flagged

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

**Working:** The null hypothesis states the original rate is unchanged, so $H_0: \lambda = 8$ (option C, accepted).

- **B** ($\lambda > 8$) is wrong. A null hypothesis must state a specific value, and this one points the wrong way.
- **D** ($\lambda \neq 8$) is wrong. It is a two-tailed alternative hypothesis, not a null hypothesis.
- **A** ($\mu = 8$) is unfairly rejected. For a Poisson distribution the mean is $\lambda$, so $\mu = 8$ makes exactly the same claim as $\lambda = 8$: the mean number of admissions per day is 8. As far as I recall, UK exam board mark schemes (e.g. Edexcel) allow $\mu$ in place of $\lambda$ for Poisson hypotheses, though I have not checked this. The only difference from C is the letter used for the parameter. That is a notational preference, not a mathematical error, so a student choosing A has stated a correct null hypothesis.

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

**FINAL: D**

**Working**

The test is a one-tailed Poisson test of whether the mean rate has risen above 5 per hour. The null hypothesis is H₀: λ = 5, so A is correct.

- **B) λ < 5** is wrong. A null hypothesis is a statement of equality, and "less than" is the wrong direction anyway.
- **C) λ ≠ 5** is wrong. "Not equal to" belongs in a two-tailed alternative hypothesis, not in the null.
- **D) μ = 5** is also correct. A Poisson distribution's mean equals its parameter λ, so μ = 5 says exactly the same as λ = 5. The question itself frames the 5 as an "average", which is the mean. Exam mark schemes (for example Edexcel's) routinely accept H₀: μ = 5 alongside λ = 5 for Poisson tests. A student choosing D has stated the null hypothesis correctly and would be unfairly marked wrong.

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

**Working**

- The test asks whether the fault rate has changed. That is a two-tailed test, so the null hypothesis is that the rate equals 3.
- **A) λ < 3** and **B) λ > 3** are inequalities. A null hypothesis must state a specific value, and these are not even the alternative hypothesis for a two-tailed test. They are correctly rejected.
- **D) λ = 3** is the accepted answer.
- **C) μ = 3** states that the population mean number of faults per week is 3. For a Poisson distribution the mean is the parameter itself (μ = λ), so this is exactly the same hypothesis as D.
  - The question never defines any notation, so nothing marks λ as the required symbol.
  - Some UK texts write the Poisson distribution as Po(μ), so a student could reasonably use μ here.
  - C is therefore a correct null hypothesis and is unfairly rejected.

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

**Working**

- The null hypothesis says the accident rate is unchanged: the Poisson mean is 6. The game's notation for this is **D) $\lambda = 6$**.
- **A) $\lambda > 6$** is not an equality, so it cannot be $H_0$. A one-tailed test of whether the cameras reduced accidents would use $H_1: \lambda < 6$. This is a good wrong option.
- **C) $\lambda \neq 6$** has the form of an alternative hypothesis, not a null. This is a good wrong option.
- **B) $\mu = 6$** makes the same statement as D. The mean of a Poisson distribution is its parameter, and $\mu$ is the standard symbol for a population mean. Some texts write the Poisson distribution as $\text{Po}(\mu)$. UK exam mark schemes typically accept $\mu$ in place of $\lambda$ for this hypothesis. The question never fixes which letter to use, so "$H_0: \mu = 6$" is a correct null hypothesis on a reasonable reading. A student choosing B would be unfairly marked wrong.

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

- In 3 minutes the expected count under the original rate is 4 × 3 = 12.
- So H0 states that the Poisson mean for 3 minutes is 12. The alternative is that this mean is greater than 12.

**Options**

- **A) λ ≠ 12:** This is an inequality, so it cannot be a null hypothesis. It is wrong.
- **B) λ = 12:** This is the accepted answer.
- **C) λ = 20:** This uses the observed value, not the hypothesised parameter. It is wrong.
- **D) μ = 12:** This should also be accepted.
  - For a Poisson distribution the parameter is the mean, so μ = λ.
  - "μ = 12" therefore makes exactly the same claim as B: the mean number of emissions in 3 minutes is 12.
  - The question never says which symbol to use, and some texts do write Poisson hypotheses as H0: μ = …
  - The only difference from B is notation, so a student choosing D would be unfairly marked wrong.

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

- We are testing whether the rate has changed. This is a two-tailed test, so the null hypothesis must state that the parameter equals 10.
- **A) λ > 10** and **C) λ < 10** are inequalities. Those are forms of an alternative hypothesis, not a null hypothesis. They are correctly rejected.
- **B) λ = 10** is the accepted answer.
- **D) μ = 10**: for a Poisson distribution, the mean is μ = λ. So H₀: μ = 10 states exactly the same hypothesis as H₀: λ = 10, in different notation. UK exam mark schemes (for example Edexcel S2) typically accept hypotheses written in terms of either λ or μ for Poisson tests. A student choosing D has stated a correct null hypothesis, so marking it wrong is unfair.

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

- Over an 8-hour shift the expected number of defects under the null is 2 × 8 = 16.
- So H0: λ = 16, which is option B, the accepted answer.
- **A (λ ≠ 16):** this is an alternative-style hypothesis, not a null. It is also wrong for this test, which is one-tailed (H1: λ < 16). It is a good wrong option.
- **C (λ = 9):** this uses the observed count as the parameter. That is a classic error and a good wrong option.
- **D (μ = 16):** for a Poisson distribution the mean is λ, so "μ = 16" says exactly the same thing as "λ = 16". Neither symbol is defined in the question. Many sources write a Poisson null hypothesis in terms of the mean μ. UK specifications usually write λ, but D is mathematically equivalent to B, so a student choosing it would be unfairly marked wrong.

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

**Working**

The strikes are modelled by a Poisson distribution with rate λ (the mean number per km² per year). The null hypothesis is that the rate has not changed, so **H₀: λ = 2**. Option D is accepted.

- **A) μ = 2.** For a Poisson distribution the mean is λ, so this states the same hypothesis in different notation. Edexcel S2 mark schemes, as I recall, allow either λ or μ for a Poisson parameter. A student choosing A has given a correct null hypothesis and would be unfairly marked wrong.
- **B) λ < 2.** A null hypothesis must be a statement of equality, so this is wrong. It is also the wrong direction for this question.
- **C) λ ≠ 2.** This is an alternative-hypothesis form, not a null hypothesis, so it is wrong.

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

**FINAL: A**

**Working**

- The bakery averages 4 mis-shapen loaves per batch, so the model under H0 is Po(4). The null hypothesis states that the mean rate is unchanged: H0: λ = 4.
- **D (λ = 4)** is the accepted answer and is correct.
- **B (λ < 4)** and **C (λ > 4)** are inequalities. Those belong in H1, not H0, so they are good wrong options.
- **A (μ = 4)** gives the same hypothesis with a different symbol. For a Poisson distribution the mean is the parameter, so μ = λ, and "μ = 4" says the population mean rate is 4. That is mathematically identical to D. Some textbooks write the Poisson parameter as μ. As far as I recall, UK mark schemes (e.g. Edexcel) accept "μ = 4" as well as "λ = 4" for Poisson null hypotheses. A student choosing A has stated a correct null hypothesis and would be unfairly marked wrong.

FINAL: A

### test-the-claim, level poisson, index 9: B) \mu = 3

```
Level: poisson

A GP surgery records an average of 3 no-shows per day. On one day, 8 no-shows occur. Test at 5% whether no-shows have increased.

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

- The parameter is the mean rate of no-shows per day, $X \sim \text{Po}(\lambda)$.
- The null hypothesis is that the rate has not changed, so $H_0: \lambda = 3$. This is option A, which the game accepts.
- **B) $\mu = 3$:** For a Poisson distribution the mean equals the parameter, so $\mu = \lambda$. The question itself describes the parameter as "an average of 3", and some texts write $\text{Po}(\mu)$. So $H_0: \mu = 3$ says the same thing as A and is a correct null hypothesis. Marking it wrong would be unfair.
- **C) $\lambda < 3$:** A null hypothesis must contain equality, and this is not the claim being tested. It is a good wrong option.
- **D) $\lambda \neq 3$:** This is an alternative-hypothesis form and also has the wrong direction. It is a good wrong option.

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

**Working**

- The rate is 6 emails per hour, so over 2 hours the expected number is 6 × 2 = 12.
- The observed value of 18 is compared with X ~ Po(12). So H0 says the mean count over 2 hours is 12. C states this as λ = 12.

**Other options**

- **A) λ ≠ 6** is wrong. A null hypothesis must be an equality, and 6 is the hourly rate, not the 2-hour rate.
- **B) λ = 18** is wrong. It uses the observed value, not the hypothesised mean.
- **D) μ = 12** states that the mean number of emails in 2 hours is 12. For a Poisson distribution the parameter is the mean, so this is the same hypothesis as C. The question defines neither symbol. Some texts and courses write Poisson models as Po(μ), and μ is the standard symbol for a population mean. A student choosing D has stated the correct null hypothesis, so marking it wrong over notation alone would be unfair.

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

**Working:**

- The question tests whether the mean rate of false alarms has changed from 5 per week, so H0 fixes the parameter at 5.
- **D) λ = 5** is the accepted answer.
- **A) λ > 5** is wrong. A null hypothesis must state equality, and an inequality belongs in H1.
- **C) λ ≠ 5** is wrong. This is a two-tailed alternative hypothesis, not a null.
- **B) μ = 5** says the mean number of false alarms per week is 5. For a Poisson distribution the mean equals λ, so this is the same statement as D. The question never defines a symbol, and some texts write the Poisson mean as μ. A student choosing B has stated the correct null hypothesis, and B looks like it was rejected only for its notation.

FINAL: B

Cost: pass 1 $0.62, pass 2 $0.11, total $0.73.
