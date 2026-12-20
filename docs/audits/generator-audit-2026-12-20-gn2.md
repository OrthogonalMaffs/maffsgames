# Generator audit, 2026-12-20 (report only; nothing changed)

The games that make their questions in the page, sampled by playing them (scripts/capture-generators.py: the answer-lock driver, seeded, up to 25 questions a level, repeats dropped). A finding is a lead, not a verdict.

| Game | Samples | Faults |
|---|---|---|
| 52dle | 10 | 0 |
| as-you-can-see | 10 | 0 |
| bearing-blitz | 1 | 0 |
| bracket-factor | 6 | 0 |
| cast-away | 10 | 0 |
| distinctly-average | 20 | 1 |
| equatle | 1 | 0 |
| free-daily-pizza | 10 | 0 |
| graph-transformer | 24 | 0 |
| how-many-parts | 10 | 0 |
| i-found-a-mark | 9 | 0 |
| its-on-sale | 10 | 0 |
| just-pythag-it-bruv | 20 | 0 |
| lend-me-a-fiver | 1 | 0 |
| modular-battle | 21 | 0 |
| possibly-maybe | 10 | 0 |
| prime-factorisation | 16 | 0 |
| quadratic-factoriser | 8 | 0 |
| six-sevens-bruv | 13 | 0 |
| split-it | 1 | 0 |
| squared-squirrel | 10 | 0 |
| take-a-walk | 10 | 0 |
| tax-theft | 2 | 0 |
| trig-wars | 15 | 0 |
| trig-worms | 10 | 0 |
| venn-diagrams-again | 10 | 0 |
| who-ate-all-the-pies | 10 | 0 |
| whose-side-are-you-on | 10 | 0 |
| y-so-steep | 6 | 0 |

## Sampling gaps

- equatle: ks3: no mark at question 2; gcse: no mark at question 2
- free-daily-pizza: ks3: no mark at question 11; gcse: no mark at question 11
- maffscards: ks3: did not start

## Faults

### distinctly-average--19 

```
BEFORE (level gcse)
← Back
Distinctly Average
GCSE
Aa
SCORE
0
Q
10/10
BEST
0
MEAN
What is the mean of this data set?
5
19
12
12
12
12
12
12
12
12
12
13.3
120
19
Calculator
About
·
Leaderboards
·
Spec Map
·
Parent guides
·
What's changed
·
Ugh, stats
·
Printable packs
·
Contact
·
Privacy
·
Feedback

AFTER A WRONG ANSWER
← Back
Distinctly Average
GCSE
Aa
SCORE
0
Q
10/10
BEST
0
MEAN
What is the mean of this data set?
5
19
12
12
12
12
12
12
12
12
[the item on the next line is highlighted as right]
12
[the item on the next line is highlighted as wrong]
13.3
120
19
Calculator
[the item on the next line is highlighted as wrong]
WRONG
Sum = 5 + 12 + 12 + 12 + 12 + 12 + 12 + 12 + 12 + 19 = 120
Mean = 120 ÷ 10 = 12
You multiplied the mean by the wrong number of values.
Next →
About
·
Leaderboards
·
Spec Map
·
Parent guides
·
What's changed
·
Ugh, stats
·
Printable packs
·
Contact
·
Privacy
·
Feedback
```

The data set is 5, 19 and eight 12s, so there are 10 values.

- **Sum:** 5 + 19 + 8 × 12 = 120
- **Mean:** 120 ÷ 10 = **12**

The game's answer (12) and its working are correct.

The student picked 13.3. That is 120 ÷ 9, which comes from dividing the sum by the wrong number of values. The feedback says "You multiplied the mean by the wrong number of values." That is false. No multiplication of the mean by any count gives 13.3. The feedback misdescribes the error, so this line of the feedback is wrong.

FINAL: FAULT

Cost: pass 1 $0.58, pass 2 $0.01, total $0.59.
