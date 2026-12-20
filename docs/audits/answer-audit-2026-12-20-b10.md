# Answer audit, pilot (2026-12-20)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-005314`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| growth-and-decay | 165 | 0 | 164 | 1 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|

## Also in this batch (home, 20 Dec)

- **proof-builder:** 47 sent, 47 agree (first run of this batch, $0.36 with a first Growth and Decay pass; this report is the second pass, $0.19). The line-sorting proofs are an ordering task and were not audited.
- **growth-and-decay:** the first pass left out the step that gives the constant k, which the page asks first; 14 rows could not be answered without it. With it sent, all 165 agree (the table above).
- **sums-in-disguise:** checked by arithmetic, no API: all 226 sums are right and no decoy equals the answer.

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 165 | 70297 | 23801 | 144 | $0.19 |
| 2 | claude-opus-5-5 | 1 | 453 | 247 | 247 | $0.00 |

Total: $0.19.
