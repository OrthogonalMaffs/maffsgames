# Answer audit, pilot (2026-12-20)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-031123`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| factor-theorem | 67 | 0 | 52 | 7 | 8 | 0 | 0 |
| truth-will-set-you-free | 32 | 0 | 32 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|
| DISAGREE | factor-theorem | practice.questions | 2 | Level: practice.questions<br><br>Show that \((x - 1)\) is a factor of f(x) = \(x^3 - 6x^2 + 11x - 6\).<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | 0 | (x-1)(x-2)(x-3) | f(1) = 0 | **Factor theorem:** $(x - 1)$ is a factor of $f(x)$ if and only if $f(1) = 0$.<br><br>**Substitute $x = 1$:**<br><br>$$f(1) = 1^3 - 6(1)^2 + 11(1) - 6 = 1 - 6 + 11 - 6 = 0$$<br><br>Since $f(1) = 0$, $(x - 1)$ is a factor of $f(x)$.<br><br>For reference, dividing out gives $f(x) = (x-1)(x^2 - 5x + 6) = (x-1)(x-2)(x-3)$. This full factorisation is not needed for the proof.<br><br>FINAL: f(1) = 0 |
| DISAGREE | factor-theorem | practice.questions | 4 | Level: practice.questions<br><br>f(x) = \(x^3 + ax^2 - 3x + 2\). When divided by \((x - 1)\), the remainder is 5. Find a.<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | 5 | a=5 | a=5 | By the Remainder Theorem, the remainder when $f(x)$ is divided by $(x - 1)$ is $f(1)$.<br><br>$f(1) = 1 + a - 3 + 2 = a$<br><br>The remainder is 5, so $a = 5$.<br><br>FINAL: a=5 |
| DISAGREE | factor-theorem | practice.questions | 12 | Level: practice.questions<br><br>f(x) = \(x^3 + cx^2 + 3x - 4\). \(f(2) = 14\). Find c and hence find the remainder when f(x) is divided by \((x + 1)\).<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | -7 | c=1, remainder=-7 | c=1, remainder=-7 | **Finding c:**<br>$f(2) = 8 + 4c + 6 - 4 = 10 + 4c$.<br>Since $f(2) = 14$, we get $4c = 4$, so $c = 1$.<br><br>**Finding the remainder:**<br>By the remainder theorem, the remainder when $f(x)$ is divided by $(x + 1)$ is $f(-1)$.<br>$f(-1) = -1 + 1 - 3 - 4 = -7$<br><br>FINAL: c=1, remainder=-7 |
| DISAGREE | factor-theorem | practice.questions | 36 | Level: practice.questions<br><br>f(x) = \(x^3 + px^2 + qx - 6\). \(f(1) = 0\) and \(f(-3) = 0\). Find p and q, and fully factorise.<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | p=4, q=1, (x-1)(x+2)(x+3) | p=4, q=1, f(x)=(x-1)(x+2)(x+3) | p=4, q=1, f(x)=(x-1)(x+2)(x+3) | **Using the given roots:**<br>- $f(1) = 1 + p + q - 6 = 0$, so $p + q = 5$.<br>- $f(-3) = -27 + 9p - 3q - 6 = 0$, so $9p - 3q = 33$, which simplifies to $3p - q = 11$.<br><br>**Solving for p and q:** Adding the two equations gives $4p = 16$, so $p = 4$. Then $q = 5 - 4 = 1$.<br><br>**Factorising:** $f(x) = x^3 + 4x^2 + x - 6$.<br>- Since $f(1) = 0$ and $f(-3) = 0$, both $(x-1)$ and $(x+3)$ are factors.<br>- Their product is $(x-1)(x+3) = x^2 + 2x - 3$.<br>- The remaining linear factor must be $(x + c)$ with $-3c = -6$ (constant terms), so $c = 2$.<br><br>**Check:** $(x^2 + 2x - 3)(x + 2) = x^3 + 4x^2 + x - 6$ ✓<br><br>FINAL: p=4, q=1, f(x)=(x-1)(x+2)(x+3) |
| DISAGREE | factor-theorem | test.questions | 3 | Level: test.questions<br><br>f(x) = \(2x^3 + ax^2 - 5x + 3\)<br><br>(a) Given that (x − 1) is a factor, find a.<br><br>Answer as: a =<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | 0 | a=0 | a = 0 | By the factor theorem, if $(x - 1)$ is a factor then $f(1) = 0$.<br><br>$f(1) = 2(1)^3 + a(1)^2 - 5(1) + 3 = 2 + a - 5 + 3 = a$<br><br>Setting $f(1) = 0$ gives $a = 0$.<br><br>FINAL: a = 0 |
| DISAGREE | factor-theorem | test.questions | 4 | Level: test.questions<br><br>f(x) = \(2x^3 + ax^2 - 5x + 3\)<br><br>(b) Find the remainder when f(x) is divided by (x + 2).<br><br>Answer as: Remainder =<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | -3 | 4a-3 | 13 | Part (a) is not shown, so the value of $a$ is not given here. **The answer below assumes $(x+3)$ is a factor of $f(x)$, which I guessed and could not check.**<br><br>**Finding $a$ (assumed part (a))**<br><br>If $(x+3)$ is a factor, then $f(-3) = 0$:<br><br>$$f(-3) = 2(-27) + 9a + 15 + 3 = 9a - 36 = 0 \;\Rightarrow\; a = 4$$<br><br>**Part (b): remainder theorem**<br><br>The remainder on dividing by $(x+2)$ is $f(-2)$:<br><br>$$f(-2) = 2(-8) + 4(4) - 5(-2) + 3 = -16 + 16 + 10 + 3 = 13$$<br><br>**If part (a) was different, the answer changes.** In general $f(-2) = 4a - 3$. Some other possible conditions give:<br>- $(x-1)$ a factor: $a = 0$, remainder $-3$<br>- $(2x-1)$ a factor: $a = -3$, remainder $-15$<br>- $(2x-3)$ a factor: $a = -1$, remainder $-7$<br><br>Remainder = 13<br><br>FINAL: 13 |
| DISAGREE | factor-theorem | test.questions | 10 | Level: test.questions<br><br>p(x) = \(x^3 + ax + b\)<br><br>(b) Fully factorise p(x).<br><br>Answer as: p(x) =<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | (x-3)(x-2)(x+5) | p(x) = (x-2)(x^2+2x+3) | p(x) = (x+1)(x+2)(x-3) | **The question as given cannot be answered for certain.** It does not state the conditions from part (a) that fix $a$ and $b$, such as which factors $p(x)$ has or what its remainders are. The answer below is a guess at the likely original question.<br><br>**Assumed condition:** $(x+2)$ and $(x-3)$ are factors of $p(x)$. I chose this because it matches a common textbook question, but nothing in the question confirms it.<br><br>**Working under that assumption:**<br><br>- $p(x)$ has no $x^2$ term, so its three roots add up to $0$.<br>- The roots $-2$ and $3$ add to $1$, so the third root is $-1$. The third factor is therefore $(x+1)$.<br>- Expanding, $(x+1)(x+2)(x-3) = x^3 - 7x - 6$. This gives $a = -7$ and $b = -6$.<br><br>If part (a) gives different conditions, use them to find $a$ and $b$, then factorise in the same way.<br><br>FINAL: p(x) = (x+1)(x+2)(x-3) |
| DISAGREE | factor-theorem | test.questions | 17 | Level: test.questions<br><br>f(x) = \(x^3 + kx^2 - 4x - 12\)<br><br>(a) Given that (x + 2) is a factor, find k.<br><br>Answer as: k =<br><br>Give the final answer only, in the simplest form, for example a number, a factorised form such as (x-1)(x+2), or values such as a=4, b=1 or x=1, x=-2. | 3 | k=3 | k = 3 | **Working:** By the factor theorem, if $(x + 2)$ is a factor, then $f(-2) = 0$.<br><br>$f(-2) = (-2)^3 + k(-2)^2 - 4(-2) - 12$<br><br>$f(-2) = -8 + 4k + 8 - 12 = 4k - 12$<br><br>Setting $4k - 12 = 0$ gives $k = 3$.<br><br>FINAL: k = 3 |

## Reviewed (home, 20 Dec): no fault

- **factor-theorem:** the 8 DISAGREE rows are form ("a = 5" against 5, "f(1) = 0" against 0, both constants as well as the remainder) or two exam parts sent without the earlier part's conditions; both were checked by hand (T2(b) is -3, T4(b) is (x-3)(x-2)(x+5)).
- **truth-will-set-you-free:** from the scenario, all 32 expressions agree.
- **By computation (scripts/audit-computed.py, no cost):** truth tables and distractors, and Expected Damage's expected values, higher track and differences (where a track's probabilities add to less than 1, the rest is its escape event):

```
truth-will-set-you-free: 32 items, 0 findings
expected-damage: 60 items, 0 findings
fraction-equivalence: 46 items, 0 findings
negative-number-line: 30 items, 0 findings
decimal-detective: 45 items, 0 findings
estimation-engine: 45 items, 0 findings
like-terms-collector: 40 items, 0 findings
seven-bridges: 150 items, 0 findings
total findings: 0
```

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 99 | 47868 | 17032 | 172 | $0.13 |
| 2 | claude-opus-5-5 | 15 | 6565 | 6469 | 431 | $0.08 |

Total: $0.21.
