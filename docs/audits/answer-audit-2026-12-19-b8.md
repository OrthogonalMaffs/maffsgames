# Answer audit, pilot (2026-12-19)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-19-225457`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| given-that | 180 | 0 | 178 | 0 | 2 | 0 | 0 |
| d-by-dx-why | 108 | 0 | 108 | 0 | 0 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|
| DISAGREE | given-that | alevel.phase2 | 21 | Level: alevel<br><br>Events A and B: P(B) = 0.5, P(A\|B) = 0.6<br>A only: 25<br>A and B: 30<br>B only: 20<br>Neither: 25<br>Total: 100<br><br>Given that: event A occurs<br><br>Using P(A ∩ B) = 0.3 and P(A) = 0.55, find P(B\|A).<br><br>Give your answer as a decimal (to 4 decimal places if it does not end sooner). | 0.545454545 | 0.5455 | 0.5455 | The two-way table gives $P(A \cap B) = \frac{30}{100} = 0.3$ and $P(A) = \frac{25+30}{100} = 0.55$. This is consistent with the given data, since $P(A \cap B) = P(A\|B)\,P(B) = 0.6 \times 0.5 = 0.3$.<br><br>Using the definition of conditional probability:<br><br>$$P(B\|A) = \frac{P(A \cap B)}{P(A)} = \frac{0.3}{0.55} = \frac{6}{11} = 0.545454\ldots \approx 0.5455 \text{ (4 d.p.)}$$<br><br>FINAL: 0.5455 |
| DISAGREE | given-that | level4.phase2 | 14 | Level: level4<br><br>2,000 motor operation periods<br>Total: 2000<br>Motor will fail (8%): 160<br>  then Vibration alarm triggered: 136<br>  then No alarm: 24<br>Motor OK (92%): 1840<br>  then Vibration alarm triggered: 92<br>  then No alarm: 1748<br><br>Given that: the vibration alarm triggers<br><br>Find P(motor will actually fail \| alarm).<br><br>Give your answer as a decimal (to 4 decimal places if it does not end sooner). | 0.596491228 | 0.5965 | 0.5965 | **Working:**<br><br>- Alarm triggers when the motor will fail: 136<br>- Alarm triggers when the motor is OK: 92<br>- Total alarms: 136 + 92 = 228<br><br>So<br><br>$P(\text{fail} \mid \text{alarm}) = \dfrac{136}{228} = 0.596491\ldots$<br><br>To 4 decimal places this is $0.5965$.<br><br>FINAL: 0.5965 |

**Reviewed (home, 19 Dec): both rows are agreements, not faults.** The bank stores 9 decimal places, the prompt asked for 4, and 0.5455 and 0.5965 are those keys to 4 places. The game marks the exact fraction, or a decimal to 3 significant figures. The script now rounds such a key to 4 places.

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 288 | 134082 | 29032 | 100 | $0.28 |
| 2 | claude-opus-5-5 | 2 | 940 | 493 | 246 | $0.01 |

Total: $0.29.
