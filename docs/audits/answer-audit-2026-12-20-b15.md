# Answer audit, pilot (2026-12-20)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-084857`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| simultaneous-solver | 90 | 0 | 90 | 0 | 0 | 0 | 0 |
| i-dropped-my-ice-cream | 96 | 0 | 94 | 2 | 0 | 0 | 0 |
| estimation-golf | 56 | 0 | 51 | 2 | 3 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|
| DISAGREE | estimation-golf | gcse | 1 | Level: gcse<br><br>Work this out. Give the value only.<br><br>Estimate 23% of 840. | 193.2 | 160 | 160 | **Working (round each number to 1 significant figure):**<br><br>- 23% ≈ 20%<br>- 840 ≈ 800<br>- 20% of 800 = 0.2 × 800 = 160<br><br>The exact value is 0.23 × 840 = 193.2. The question does not say how to round. Another common estimate, 25% of 800 = 200, is closer to the exact value. I have used the standard GCSE 1 s.f. rounding, which gives 160.<br><br>FINAL: 160 |
| DISAGREE | estimation-golf | level4 | 0 | Level: level4<br><br>Work this out. Give the value only.<br><br>Estimate the RMS value of a sinusoidal wave with peak voltage 325 V. | 229.8 | 230 | 230 | **Working:**<br><br>For a sinusoidal wave, the RMS value is the peak value divided by $\sqrt{2}$:<br><br>$V_{\text{rms}} = \dfrac{V_{\text{peak}}}{\sqrt{2}} = \dfrac{325}{\sqrt{2}} \approx 229.8\ \text{V}$<br><br>The question asks for an estimate, so round this to about 230 V. This matches UK mains voltage.<br><br>FINAL: 230 |
| DISAGREE | estimation-golf | level4 | 7 | Level: level4<br><br>Work this out. Give the value only.<br><br>A cylinder has diameter 60 mm and length 200 mm. Estimate its volume in cm³. | 565.49 | 565 | 565.5 | **Working**<br><br>- Convert to cm: the diameter is 60 mm = 6 cm, so the radius is 3 cm. The length is 200 mm = 20 cm.<br>- Volume = $\pi r^2 h = \pi \times 3^2 \times 20 = 180\pi \approx 565.49$ cm³.<br><br>No precision was stated, so I have given the answer to 1 d.p.<br><br>"Estimate" could instead mean using $\pi \approx 3$, which would give 540 cm³. I have used the exact value of $\pi$.<br><br>FINAL: 565.5 |

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 242 | 91755 | 40141 | 165 | $0.29 |
| 2 | claude-opus-5-5 | 7 | 2635 | 3292 | 470 | $0.04 |

Total: $0.33.

## Reviewed

No fault. The three estimation-golf rows are rounding (229.8 against 230; 565.49 against 565.5) or a rounded estimate where the game scores by closeness to the exact value. For i-dropped-my-ice-cream's two-box items only the last box is asked (area or surface area).

Also checked by computation (scripts/audit-computed.py, no API): simultaneous-solver's numeric stages, four-quadrant-explorer 45, 3-gon-line-up 48 and shape-shifter's rotations: no findings. glorious-gantt 15: five scenarios disagree, which confirms the open findings of 6 Oct (docs/audits/findings/glorious-gantt.yml); the game is unlisted until GANTT-REBUILD.
