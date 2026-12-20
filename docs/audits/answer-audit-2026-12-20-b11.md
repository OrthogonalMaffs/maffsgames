# Answer audit by computation (2026-12-20)

Made by `scripts/audit-computed.py` (ANSWER-AUDIT-WIDEN batch 11). No API: each answer follows from its question by exact arithmetic, worked again here independently of the game's own verifier. Cost: nothing.

```
fraction-equivalence: 46 items, 0 findings
negative-number-line: 30 items, 0 findings
decimal-detective: 45 items, 0 findings
estimation-engine: 45 items, 0 findings
like-terms-collector: 40 items, 0 findings
seven-bridges: 150 items, 0 findings
total findings: 0
```

- **What is checked:** equivalence flags; orderings and add or subtract answers; decimal orderings, roundings and number-line ranges; each estimate's exact value, rounded figures and estimate; like-term totals, answers and distractors; each graph's Euler path, circuit, odd vertices and sample walk.
- **Meant, not faults:** Decimal Detective offers 0.77 with 0.770 (and 0.44 with 0.440) in one ordering, and the game takes either order; on 7.895 to 2 decimal places it offers "7.9" against "7.90" to test the trailing zero, and marks only "7.90".
- **Not covered here:** prime-or-composite and factor-race hold only the numbers; the game works the answer out, so there is no stored answer to check.
