## PLOT-SCALE: graphs with a real scale in "Maffs It, Then Plot It, Bruv" (lane: cloud; tier: Shared, plot.js; ready: PLOT-IT-LIST merged 27 Dec 2026)

What: Jon, 27 Dec 2026, 19:18 and 19:19: a big graph needs a better scale and a wider margin, not leaving out; "yes, we allow a REASONABLE margin for clicking, but we don't have to keep the 1 square is 1 rule." It undoes departures (a) and (b) of MAFFS-IT-PLOT-IT (22 Dec): conversion graphs left out, cubics cut to x from -2 to 2.
Root cause: one square is always one unit on both axes (plot-it-gen.js: `win` in whole units, YMAX 12, SPAN_Y 28; the page: `square: true, grid: 1`, a tap rounded to a whole unit), so a large value can only make a taller picture.
Class check: the scale belongs to the graph, so plot.js gains it (a grid step for each axis, squares still drawn square) and the page and bank read it; no scaling trick in one stage. Y So Steep and d by dx draw exactly as now.
Do:
1. Each item carries a scale for each axis: what one square is worth, from 1, 2, 5, 10, 20, 50. The axes are numbered to it, and the plot step says it in plain words ("Up: 1 square is 10 km"). The 22 px square and the windows' size limits stay.
2. Marking a tap: a point is right when its true value is within half a square of the crossing tapped, on both axes (a value exactly half way accepts both lines). So with 10 a square, 48 goes on 50 and 16 on 20. Once the step is marked, the point is drawn at its true place and the curve goes through the true values. The feedback says so when it moved ("48 is just under the 50 line."). Table x values always lie on grid lines.
3. "One square out" and the swapped (y, x) slip are judged in squares, each on its own axis, and never fire on a point that was accepted. Lines never call a near value exact.
4. Read-offs: accepted within half a square of that axis, as now where a square is 1 (the turning point's 0.25 stays).
5. New items. Stage 4: miles to kilometres (5 miles = 8 km, k = 1.6m, 0 to 50 miles), pounds to euros (the question states its rate, £1 = €1.20), Celsius to Fahrenheit (F = 1.8C + 32, 0 to 40), and taxi and hire costs with realistic amounts. Stage 3: cubics with x from -3 to 3.
6. The bank refuses an item where two neighbouring table points with different y values would go on the same grid line: the student could not show the shape. At 5 a square x^3 - x, x^3 - 4x, x^3 - 5x and x^3 - 7x pass; plain x^3 does not (-1, 0 and 1 all land on 0), so it keeps x from -2 to 2.
7. The easiest questions of each stage keep 1 a square; scaled ones come later in the run. Stages 1 and 2 do not change.
Verifier: recomputes each scaled item's accepted crossings from its formula. Plants: a tap one full square out is refused; a tap half a square out is accepted; an item breaking point 6 is refused; a point drawn at the tap and not at its true value is caught.
Limits: no new event or field; the question ids of today's items do not change; `LINES` stays empty (Jon's). /updates/ line.
Done when: every new item fits 320x568, 375x667 and a laptop, normal and Aa, no worse than today's tallest; Gate and phone-fit green; Project Claude's "#N approved"; merged.
Stop if: Y So Steep or d by dx draws differently, or an axis cannot carry its numbers legibly at 320 px.
