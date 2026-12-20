# Answer audit, pilot (2026-12-19)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-19-215900`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| percentage-flip | 120 | 0 | 120 | 0 | 0 | 0 | 0 |
| boolean-blitz | 42 | 14 | 40 | 1 | 1 | 0 | 0 |
| expectation-station | 240 | 0 | 238 | 0 | 0 | 2 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|
| DISAGREE | boolean-blitz | QUESTIONS | 24 | Level: level4<br><br>Simplify fully.<br><br>\overline{A} \cdot B \cdot C + A \cdot B \cdot C + A \cdot B \cdot \overline{C}<br><br>Options:<br>A) AB + BC<br>B) ABC<br>C) B(A + C)<br>D) BC | B(A + C) | A) AB + BC, C) B(A + C) | A) AB + BC, C) B(A + C) | **Working:**<br><br>- Combine the first two terms: $\overline{A}BC + ABC = BC(\overline{A} + A) = BC$.<br>- Combine the second and third terms (ABC may be reused because $X + X = X$): $ABC + AB\overline{C} = AB(C + \overline{C}) = AB$.<br>- So the expression simplifies to $AB + BC$, which factorises to $B(A + C)$.<br><br>**Checking the options:**<br><br>- **A)** $AB + BC$ is the minimal sum-of-products form. It is correct.<br>- **C)** $B(A + C)$ is the same expression factorised, with one fewer literal. It is also correct.<br>- **B)** $ABC$ is wrong. For example, $A=1, B=1, C=0$ gives 1 in the original but 0 here.<br>- **D)** $BC$ is wrong. The same input $A=1, B=1, C=0$ gives 1 in the original but 0 here.<br><br>A and C are logically equivalent, so both are correct simplifications. If "simplify fully" is meant to pick only one, $B(A + C)$ is the shorter form.<br><br>FINAL: A, C |
| UNCLEAR | expectation-station | gcse | 2 | Level: gcse<br><br>A dice game pays out based on the number rolled on a standard die. Scores of 1-2 pay £0, 3-4 pay £1, 5-6 pay £3.<br><br>Payout (£x)<br><br>x = 0, P(x) = 1/3<br>x = 1, P(x) = ?<br>x = 3, P(x) = ?<br><br>Tiles for the cells marked ?: 1/3<br>1/3<br>1/6<br>2/3<br><br>Fill in the table, then calculate E(X). | 1.33 | 4/3 | 4/3 | **Filling in the table**<br><br>- Scores 3–4 give £1, so $P(X=1) = \frac{2}{6} = \frac{1}{3}$.<br>- Scores 5–6 give £3, so $P(X=3) = \frac{2}{6} = \frac{1}{3}$.<br>- Check: $\frac13 + \frac13 + \frac13 = 1$.<br><br>The tiles to use are $\frac13$ and $\frac13$.<br><br>**Expected value**<br><br>$$E(X) = 0\times\tfrac13 + 1\times\tfrac13 + 3\times\tfrac13 = \tfrac43$$<br><br>This is about £1.33.<br><br>FINAL: 4/3 |
| UNCLEAR | expectation-station | gcse | 7 | Level: gcse<br><br>A board game uses a spinner numbered 1 to 3. The spinner is biased. P(X = 2) is twice P(X = 3).<br><br>Spinner result (x)<br><br>x = 1, P(x) = 1/2<br>x = 2, P(x) = ?<br>x = 3, P(x) = ?<br><br>Tiles for the cells marked ?: 1/3<br>1/6<br>1/4<br>2/3<br><br>Fill in the table, then calculate E(X). | 1.67 | 5/3 | 5/3 | **Filling in the table**<br><br>- The probabilities must sum to 1, so P(2) + P(3) = 1 − 1/2 = 1/2.<br>- We are told P(2) = 2·P(3), so 3·P(3) = 1/2.<br>- That gives P(3) = 1/6 and P(2) = 1/3.<br><br>The completed table is:<br><br>\| x \| 1 \| 2 \| 3 \|<br>\|---\|---\|---\|---\|<br>\| P(x) \| 1/2 \| 1/3 \| 1/6 \|<br><br>The tiles 1/4 and 2/3 are not used.<br><br>**Expected value**<br><br>E(X) = 1·(1/2) + 2·(1/3) + 3·(1/6)<br>= 1/2 + 2/3 + 1/2<br>= 5/3 (about 1.67)<br><br>FINAL: 5/3 |

## Not audited: needs its figure

- boolean-blitz LAWS #0: 
- boolean-blitz LAWS #1: 
- boolean-blitz LAWS #2: 
- boolean-blitz LAWS #3: 
- boolean-blitz LAWS #4: 
- boolean-blitz LAWS #5: 
- boolean-blitz LAWS #6: 
- boolean-blitz LAWS #7: 
- boolean-blitz LAWS #8: 
- boolean-blitz LAWS #9: 
- boolean-blitz LAWS #10: 
- boolean-blitz LAWS #11: 
- boolean-blitz LAWS #12: 
- boolean-blitz LAWS #13: 

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 402 | 181273 | 73335 | 182 | $0.55 |
| 2 | claude-opus-5-5 | 4 | 1750 | 1734 | 433 | $0.02 |

Total: $0.57.

Correction, 20 Dec 2026: the boolean-blitz #24 row is not a fault. The page marks "AB + BC" right as well as "B(A + C)" (Jon's ruling, 9 Oct; scripts/verify-boolean-blitz.py requires it).
