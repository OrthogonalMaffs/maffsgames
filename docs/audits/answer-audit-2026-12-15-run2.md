# Answer audit, batch 2 (2026-12-15)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-15-224616`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| sequence-solver | 154 | 0 | 153 | 1 | 0 | 0 | 0 |
| scale-factor-scaling | 54 | 0 | 54 | 0 | 0 | 0 | 0 |
| unit-converter | 64 | 0 | 64 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 272 | 107262 | 24741 | 90 | $0.23 |
| 2 | claude-opus-5-5 | 1 | 444 | 721 | 721 | $0.01 |

Total: $0.24.
