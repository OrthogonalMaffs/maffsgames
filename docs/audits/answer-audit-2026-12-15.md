# Answer audit, pilot (2026-12-15)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-15-132959`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| differentiation-duel | 98 | 0 | 98 | 0 | 0 | 0 | 0 |
| index-laws | 45 | 0 | 45 | 0 | 0 | 0 | 0 |
| integration-duel | 90 | 0 | 90 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|

## Not audited: needs its figure


## Not audited: unexpected shape

- differentiation-duel RULES_BASE #0: KeyError: 'correct'
- differentiation-duel RULES_BASE #1: KeyError: 'correct'
- differentiation-duel RULES_BASE #2: KeyError: 'correct'
- differentiation-duel RULES_BASE #3: KeyError: 'correct'
- differentiation-duel RULES_BASE #4: KeyError: 'correct'
- differentiation-duel RULES_BASE #5: KeyError: 'correct'
- differentiation-duel RULES_BASE #6: KeyError: 'correct'
- differentiation-duel RULES_BASE #7: KeyError: 'correct'

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 233 | 94256 | 28976 | 124 | $0.24 |
| 2 | claude-opus-5-5 | 0 | 0 | 0 | 0 | $0.00 |

Total: $0.24.
