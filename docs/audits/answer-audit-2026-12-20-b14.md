# Answer audit, pilot (2026-12-20)

Made by `scripts/audit-answers.py` (contract ANSWER-AUDIT-PILOT). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's DISAGREE and UNCLEAR. **A DISAGREE is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-081355`.

| Game | Sent | Excluded (figure) | Agree | Resolved | Disagree | Unclear | Error |
|---|---|---|---|---|---|---|---|
| better-value | 90 | 0 | 90 | 0 | 0 | 0 | 0 |
| circle-theorem-spotter | 55 | 0 | 55 | 0 | 0 | 0 | 0 |
| equation-builder | 120 | 0 | 109 | 6 | 5 | 0 | 0 |

## Disagreements and unclear replies

| Status | Slug | Level | Index | Question as sent | Game key | Sonnet | Opus | Opus working |
|---|---|---|---|---|---|---|---|---|
| DISAGREE | equation-builder | ks3 | 6 | Level: ks3, gcse, level4<br><br>Three friends share prize money in the ratio of the number of tickets they each bought. Amy bought 2, Ben bought 3 and Chloe bought 5. The total prize is £P. Write a formula for Amy’s share A.<br><br>Fill every box, one tile to a box: [ ]  [ ]  [ ]  [ ]  [ ]<br>Tiles: 2P  \|  10  \|  =  \|  5  \|  ÷  \|  +  \|  P÷10  \|  ×  \|  A  \|  P<br><br>End with the whole completed formula, the tiles and fixed parts in order with a space between each. | A = P ÷ 5 | A = 2P ÷ 10 | A = 2P ÷ 10 | **Working**<br><br>- Total number of tickets is $2 + 3 + 5 = 10$, so there are 10 equal parts.<br>- Amy has 2 of those parts.<br>- So her share is $A = \dfrac{2P}{10}$, which simplifies to $\dfrac{P}{5}$.<br><br>**Filling the boxes**<br><br>$A = 2P ÷ 10$ uses exactly five tiles: A, =, 2P, ÷, 10.<br><br>$A = P ÷ 5$ is the simplified form and also fits five boxes. It is equally correct, so the game should accept it too.<br><br>I have chosen the first form because it follows directly from "2 parts out of 10". This is a guess at what the game expects.<br><br>FINAL: A = 2P ÷ 10 |
| DISAGREE | equation-builder | ks3 | 46 | Level: ks3, gcse, level4<br><br>From the top of an 80 m cliff, the angle of depression to a boat is 34°. Write the equation to find the horizontal distance d metres from the cliff base to the boat.<br><br>Fill every box, one tile to a box: [ ]  [ ]  [ ]  [ ]  [ ]<br>Tiles: =  \|  +  \|  d  \|  80d  \|  sin34°  \|  ÷  \|  ×  \|  tan34°  \|  cos34°  \|  80<br><br>End with the whole completed formula, the tiles and fixed parts in order with a space between each. | tan34° = 80 ÷ d | d = 80 ÷ tan34° | d = 80 ÷ tan34° | **Working:**<br><br>- The angle of depression from the cliff top equals the angle of elevation from the boat, by alternate angles. So the angle at the boat is 34°.<br>- In the right-angled triangle, the cliff (80 m) is opposite the 34° angle and d is adjacent to it.<br>- So $\tan 34° = \dfrac{80}{d}$, which rearranges to $d = 80 \div \tan 34°$.<br>- This gives $d \approx 118.6$ m.<br><br>The tiles could also make $80 = d \times \tan34°$, which is equivalent. I have chosen $d = 80 \div \tan34°$ because it is already solved for d, and the question asks for an equation to find d.<br><br>FINAL: d = 80 ÷ tan34° |
| DISAGREE | equation-builder | ks3 | 84 | Level: ks3, gcse, level4<br><br>A population grows: P = P₀eᵏᵗ. Write the equation after taking natural logs when P = 2P₀.<br><br>Fill every box, one tile to a box: [ ]  [ ]  [ ]  [ ]  [ ]<br>Tiles: ln(2)  \|  −  \|  ln(P₀/2)  \|  +  \|  =  \|  ln(2P₀)  \|  ln(P₀)  \|  ÷  \|  ×  \|  kt<br><br>End with the whole completed formula, the tiles and fixed parts in order with a space between each. | kt = ln(2P₀) − ln(P₀) | ln(2P₀) = ln(P₀) + kt | ln(2P₀) = ln(P₀) + kt | Start from $P = P_0e^{kt}$ and substitute $P = 2P_0$:<br>$2P_0 = P_0e^{kt}$<br><br>Take natural logs of both sides:<br>$\ln(2P_0) = \ln(P_0e^{kt}) = \ln(P_0) + \ln(e^{kt}) = \ln(P_0) + kt$<br><br>This uses exactly five tiles, one per box: ln(2P₀), =, ln(P₀), +, kt.<br><br>(This simplifies to $\ln 2 = kt$, but that uses only three tiles, so it cannot fill the five boxes. The order ln(2P₀) = kt + ln(P₀) is also mathematically correct, but ln(P₀) + kt is the standard form.)<br><br>FINAL: ln(2P₀) = ln(P₀) + kt |
| DISAGREE | equation-builder | ks3 | 86 | Level: ks3, gcse, level4<br><br>y = x²·sin(x). Write a formula for dy/dx.<br><br>Fill every box, one tile to a box: [ ]  [ ]  [ ]  [ ]  [ ]<br>Tiles: ×  \|  −  \|  =  \|  dy/dx  \|  x²cos(x)  \|  +  \|  x²sin(x)  \|  ÷  \|  2x·sin(x)  \|  2xcos(x)<br><br>End with the whole completed formula, the tiles and fixed parts in order with a space between each. | dy/dx = x²cos(x) + 2x·sin(x) | dy/dx = 2x·sin(x) + x²cos(x) | dy/dx = 2x·sin(x) + x²cos(x) | **Working:** Use the product rule with $u = x^2$ and $v = \sin x$.<br><br>- $u' = 2x$<br>- $v' = \cos x$<br><br>So $\dfrac{dy}{dx} = u'v + uv' = 2x\sin x + x^2\cos x$.<br><br>The five boxes are filled as: dy/dx, =, 2x·sin(x), +, x²cos(x).<br><br>FINAL: dy/dx = 2x·sin(x) + x²cos(x) |
| DISAGREE | equation-builder | ks3 | 102 | Level: ks3, gcse, level4<br><br>Write the sum 1 + 4 + 9 + 16 + 25 in sigma notation.<br><br>Fill every box, one tile to a box: [ ]  [ ]  [ ]  [ ]  [ ]<br>Tiles: 6  \|  r=0  \|  to  \|  r³  \|  5  \|  ×  \|  Σ  \|  r=1  \|  +  \|  r²<br><br>End with the whole completed formula, the tiles and fixed parts in order with a space between each. | Σ r² r=1 to 5 | Σ r=1 to 5 r² | Σ r=1 to 5 r² | The terms are $1, 4, 9, 16, 25$, which are $1^2, 2^2, 3^2, 4^2, 5^2$. Each term is $r^2$, for $r$ from 1 to 5.<br><br>So the sum is $\displaystyle\sum_{r=1}^{5} r^2$.<br><br>Filling the five boxes in order gives: Σ, r=1, to, 5, r².<br><br>The other tiles (6, r=0, r³, ×, +) are distractors.<br><br>FINAL: Σ r=1 to 5 r² |

## Not audited: needs its figure


## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Requests | Input tokens | Output tokens | Output a request | Cost |
|---|---|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 265 | 131623 | 49403 | 186 | $0.38 |
| 2 | claude-opus-5-5 | 11 | 5442 | 3841 | 349 | $0.05 |

Total: $0.43.

## Reviewed

Four of the five equation-builder rows are orders the page's ACCEPTED list already takes. The fifth (eb_l4_023) is a lead: the page takes "Σ r² r=1 to 5" and "Σ r² r=0 to 5" but marks "Σ r=1 to 5 r²", the usual linear order, wrong.

Also checked by computation (scripts/audit-computed.py, no API): gradient-hunter 45 and stat-attack 36, no findings.
