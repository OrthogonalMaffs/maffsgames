# Answer audit, pilot (2026-11-29)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-11-29-163611`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| angle-ace | 0 | 85 | 0 | 0 | 0 | 0 | 0 |
| binomial-blaster | 100 | 0 | 99 | 1 | 0 | 0 | 0 |
| coordinate-geometry-dash | 80 | 0 | 80 | 0 | 0 | 0 | 0 |
| core-maths-paper1 | 32 | 4 | 32 | 0 | 0 | 0 | 0 |
| core-maths-paper2a | 35 | 1 | 35 | 0 | 0 | 0 | 0 |
| core-maths-paper2b | 36 | 0 | 36 | 0 | 0 | 0 | 0 |
| core-maths-paper2c | 36 | 0 | 36 | 0 | 0 | 0 | 0 |
| curling-friction | 76 | 0 | 76 | 0 | 0 | 0 | 0 |
| fermi-lab | 65 | 0 | 63 | 2 | 0 | 0 | 0 |
| force-resolver | 72 | 0 | 72 | 0 | 0 | 0 | 0 |
| log-laws | 45 | 0 | 45 | 0 | 0 | 0 | 0 |
| moments-master | 69 | 0 | 69 | 0 | 0 | 0 | 0 |
| normal-navigator | 0 | 47 | 0 | 0 | 0 | 0 | 0 |
| partial-fractions-duel | 50 | 0 | 50 | 0 | 0 | 0 | 0 |
| probability-paradox | 38 | 0 | 38 | 0 | 0 | 0 | 0 |
| proportion-blaster | 100 | 0 | 100 | 0 | 0 | 0 | 0 |
| screening-room | 70 | 0 | 69 | 1 | 0 | 0 | 0 |
| standard-form-blitz | 100 | 0 | 100 | 0 | 0 | 0 | 0 |
| surd-simplifier | 100 | 0 | 94 | 6 | 0 | 0 | 0 |
| trig-identity-duel | 99 | 0 | 99 | 0 | 0 | 0 | 0 |
| truth-buster | 60 | 0 | 60 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|

## Not audited: needs its figure

- angle-ace year6 #0: Find angle x
- angle-ace year6 #1: Find angle x
- angle-ace year6 #2: Find angle x
- angle-ace year6 #3: Find angle x
- angle-ace year6 #4: Find angle x
- angle-ace year6 #5: Find angle x
- angle-ace year6 #6: Find angle x
- angle-ace year6 #7: Find angle x
- angle-ace year6 #8: Two angles on a straight line: one is 60°. Find x.
- angle-ace year6 #9: Find angle x
- angle-ace year6 #10: Find angle x
- angle-ace year6 #11: Find angle x
- angle-ace year6 #12: Find angle x
- angle-ace year6 #13: One angle is 270°. Find angle x.
- angle-ace year6 #14: Find angle x
- angle-ace year6 #15: Find angle x
- angle-ace year6 #16: One angle is 200°. Find angle x.
- angle-ace year6 #17: Find angle x
- angle-ace year6 #18: Find angle x
- angle-ace year6 #19: Four angles around a point. Three are 90°. Find x.
- angle-ace year6 #20: Find angle x
- angle-ace year6 #21: Find angle x
- angle-ace year6 #22: Find angle x
- angle-ace year6 #23: Find angle x
- angle-ace year6 #24: Find angle x
- angle-ace year6 #25: Find angle x
- angle-ace year6 #26: Find angle x
- angle-ace year6 #27: Find angle x
- angle-ace year6 #28: Find angle x
- angle-ace year6 #29: Find angle x
- angle-ace year6 #30: What type of angle pair is this?
- angle-ace year6 #31: What type of angle pair is this?
- angle-ace year6 #32: What type of angle pair is this?
- angle-ace year6 #33: What type of angle pair is this?
- angle-ace year6 #34: What type of angle pair is this?
- angle-ace year6 #35: What type of angle pair is this?
- angle-ace year6 #36: What type of angle pair is this?
- angle-ace year6 #37: What type of angle pair is this?
- angle-ace year6 #38: What type of angle pair is this?
- angle-ace year6 #39: What type of angle pair is this?
- angle-ace gcse #0: Find angle x
- angle-ace gcse #1: Find angle x
- angle-ace gcse #2: Find angle x
- angle-ace gcse #3: Find angle x
- angle-ace gcse #4: Find angle x
- angle-ace gcse #5: Find angle x
- angle-ace gcse #6: Find angle x
- angle-ace gcse #7: Find angle x
- angle-ace gcse #8: Find angle x
- angle-ace gcse #9: Find angle x
- angle-ace gcse #10: Find angle x
- angle-ace gcse #11: Find angle x
- angle-ace gcse #12: Find angle x
- angle-ace gcse #13: Find angle x
- angle-ace gcse #14: Find angle x
- angle-ace gcse #15: Find angle x
- angle-ace gcse #16: Find angle x
- angle-ace gcse #17: Find angle x
- angle-ace gcse #18: The triangle is isosceles (marked sides equal). Find x.
- angle-ace gcse #19: Find exterior angle x
- angle-ace gcse #20: Find exterior angle x
- angle-ace gcse #21: Find angle x (two steps needed)
- angle-ace gcse #22: Find angle x
- angle-ace gcse #23: Find angle x in the triangle
- angle-ace gcse #24: Find angle x
- angle-ace gcse #25: Find angle x
- angle-ace gcse #26: Find angle x
- angle-ace gcse #27: Find angle x
- angle-ace gcse #28: Find angle x
- angle-ace gcse #29: Find angle x
- angle-ace gcse #30: Find angle x
- angle-ace gcse #31: Find angle x
- angle-ace gcse #32: Find angle x
- angle-ace gcse #33: Find angle x in the right-angled triangle
- angle-ace gcse #34: Three angles on a straight line. Find x.
- angle-ace gcse #35: Find angle x
- angle-ace gcse #36: Find angle x
- angle-ace gcse #37: Find angle x
- angle-ace gcse #38: Find angle x
- angle-ace gcse #39: Find angle x
- angle-ace gcse #40: Find angle x
- angle-ace gcse #41: Find angle x
- angle-ace gcse #42: The triangle is isosceles (marked sides equal). Find x.
- angle-ace gcse #43: Find exterior angle x
- angle-ace gcse #44: Find angle x
- core-maths-paper1 core #3: A histogram shows the distribution of waiting times at a clinic. How many patients waited between 10 and 40 minutes?
- core-maths-paper1 core #8: A box plot shows scores in a class test. Min: 18, LQ: 34, Median: 51, UQ: 63, Max: 79. A student says "more than half the class scored above 51." Is this correc
- core-maths-paper1 core #11: A histogram shows the ages of visitors to a museum one Saturday. Which age group had the most visitors?
- core-maths-paper1 core #14: A back-to-back stem-and-leaf diagram shows scores for two groups (11 values each). What is the difference between the medians?
- core-maths-paper2a core #0: A bar chart shows the percentage of students achieving grade C or above in four schools. School A: 72%, School B: 68%, School C: 74%, School D: 71%. The y-axis 
- normal-navigator alevel #0: X ~ N(50, 8²). Find the z-score for x = 66.
- normal-navigator alevel #1: X ~ N(100, 15²). Find the z-score for x = 130.
- normal-navigator alevel #2: X ~ N(20, 4²). Find the z-score for x = 14.
- normal-navigator alevel #3: X ~ N(0, 1). This IS the standard normal.
- normal-navigator alevel #4: X ~ N(75, 10²). Standardise x = 75.
- normal-navigator alevel #5: X ~ N(50, 8²). Find P(X < 66).
- normal-navigator alevel #6: X ~ N(100, 15²). Find P(X < 85).
- normal-navigator alevel #7: X ~ N(40, 5²). Find P(X < 47.5).
- normal-navigator alevel #8: X ~ N(200, 25²). Find P(X < 150).
- normal-navigator alevel #9: X ~ N(60, 12²). Find P(X < 60).
- normal-navigator alevel #10: X ~ N(50, 8²). Find P(X > 58).
- normal-navigator alevel #11: X ~ N(170, 10²). Heights of adults. P(height > 190)?
- normal-navigator alevel #12: X ~ N(500, 100²). Exam marks. P(score > 650)?
- normal-navigator alevel #13: X ~ N(30, 6²). P(X > 18)?
- normal-navigator alevel #14: X ~ N(50, 8²). Find P(42 < X < 58).
- normal-navigator alevel #15: X ~ N(100, 15²). P(70 < X < 130)?
- normal-navigator alevel #16: X ~ N(80, 10²). P(65 < X < 95)?
- normal-navigator alevel #17: X ~ N(0, 1). P(−1.96 < Z < 1.96)?
- normal-navigator alevel #18: X ~ N(50, 8²). Find k such that P(X < k) = 0.9.
- normal-navigator alevel #19: X ~ N(100, 15²). Find k such that P(X > k) = 0.05.
- normal-navigator alevel #20: X ~ N(200, 25²). The top 10% get an A. Marks are whole numbers, so round the minimum up. Find the minimum mark.
- normal-navigator alevel #21: X ~ N(170, 10²). Find the height exceeded by 2.5% of people.
- normal-navigator alevel #22: X ~ N(500, 80²). Find the interquartile range.
- normal-navigator alevel #23: Bolts have length X ~ N(50, 0.5²) mm. A bolt is rejected if outside 49–51mm.
- normal-navigator alevel #24: IQ scores: X ~ N(100, 15²). Mensa requires top 2%. IQ scores are whole numbers, so round the minimum up.
- normal-navigator alevel #25: A machine fills bottles with X ~ N(500, 8²) ml. A bottle is underfilled if < 490ml.
- normal-navigator alevel #26: Delivery times: X ~ N(30, 5²) minutes. A pizza is free if > 45 min.
- normal-navigator alevel #27: Exam marks: X ~ N(65, 12²). The pass mark is set so 80% pass. Marks are whole numbers, so round the pass mark up.
- normal-navigator alevel #28: Battery life: X ~ N(48, 4²) hours. A battery is 'premium' if it lasts > 54 hours.
- normal-navigator alevel #29: X ~ N(μ, σ²). P(X  35) = 0.0228.
- normal-navigator alevel #30: X ~ N(50, σ²). P(X < 44) = 0.0668.
- normal-navigator alevel #31: X ~ N(μ, 6²). P(X > 70) = 0.0228.
- normal-navigator alevel #32: X ~ N(μ, σ²). Approximately what percentage of data falls within 1 standard deviation of the mean?
- normal-navigator alevel #33: X ~ N(μ, σ²). What percentage of data is more than 2 standard deviations from the mean?
- normal-navigator alevel #34: X ~ B(100, 0.3). Use a normal approximation.
- normal-navigator alevel #35: X ~ B(200, 0.45). Using normal approx, find P(X ≥ 100).
- normal-navigator alevel #36: A process produces items with mass X ~ N(250, 3²)g. Items outside 244–256g are rejected.
- normal-navigator alevel #37: Items have mass X ~ N(250, 3²)g and are rejected if outside 244–256g. 1000 items are produced.
- normal-navigator alevel #38: Heights of men: X ~ N(175, 7²)cm. Heights of women: Y ~ N(162, 6²)cm. A randomly chosen person is 168cm. Assume equal numbers of men and women.
- normal-navigator alevel #39: A Normal distribution has P(X < 10) = 0.1 and P(X < 20) = 0.75.
- normal-navigator alevel #40: Z ~ N(0,1). Find P(Z > 1.64).
- normal-navigator alevel #41: Z ~ N(0,1). Find the value z such that P(Z < z) = 0.975.
- normal-navigator alevel #42: Z ~ N(0,1). Find z such that P(Z > z) = 0.01.
- normal-navigator alevel #43: X ~ N(120, 20²). In a sample of 400, how many would you expect below 100?
- normal-navigator alevel #44: Weights: X ~ N(70, 8²)kg. What weight is at the 90th percentile?
- normal-navigator alevel #45: X ~ N(60, σ²). P(X > 72) = 0.0668.
- normal-navigator alevel #46: Two events: P(A) = P(Z > 1.5) and P(B) = P(Z < −2). Which is more likely?

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 1263 | 530218 | 169576 | 134 | $1.38 |
| 2 | claude-opus-5-5 | 10 | 4356 | 4837 | 483 | $0.06 |

Total: $1.44.
