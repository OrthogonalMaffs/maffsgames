# Answer audit, pilot (2026-12-16)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-16-180048`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| characteristic-quest | 26 | 0 | 26 | 0 | 0 | 0 | 0 |
| eigenvalue-extractor | 25 | 0 | 25 | 0 | 0 | 0 | 0 |
| eigenvector-engine | 25 | 0 | 25 | 0 | 0 | 0 | 0 |
| dimension-checker | 28 | 0 | 28 | 0 | 0 | 0 | 0 |
| matrix-crunch | 53 | 0 | 53 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 157 | 69508 | 21918 | 139 | $0.18 |
| 2 | claude-opus-5-5 | 0 | 0 | 0 | 0 | $0.00 |

Total: $0.18.
