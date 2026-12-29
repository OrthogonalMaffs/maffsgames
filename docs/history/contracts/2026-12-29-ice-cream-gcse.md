# I Dropped My Ice Cream: four more GCSE stages (spec, Project Claude, 28 Dec 2026)

Jon, 26 Nov 2026: GCSE-only stages for cylinders, arcs and sectors, spheres and hemispheres, and the whole ice cream (a cone with a hemisphere on top). Level 3 is unchanged. Jon, 2 Dec 2026: not listed until there is more content, so this is what listing waits for. DfE G17, G18.

Same page, same look, same marking: `gcse` gains stage-5 to stage-8, 12 fixed items each (gcse_049 to gcse_096), 8 a run, in the bank's present shape (given, answers, traps, prompt), each answer to 1 d.p. by MaffsAnswer.decimal from full accuracy. Boards `gcse-stage-5` to `gcse-stage-8`: build them as the present ones are; if a Firebase rules change is needed, write it with its tests and leave the deploy to Jon.

| Stage | Asked | Formula shown | Traps |
|---|---|---|---|
| 5 Cylinder | (a) volume πr²h, (b) total surface area 2πr² + 2πrh; the diameter given in half | none: students must recall it | diameter for radius; one end only; curved part only |
| 6 Arcs and sectors | (a) arc length, (b) area; in 4 items (b) is the perimeter of the sector | none | area and arc swapped; the two radii left off the perimeter; the fraction taken out of 180 |
| 7 Sphere and hemisphere | 6 spheres: (a) volume, (b) surface area; 6 solid hemispheres: (a) volume, (b) total surface area 3πr² | the sphere's two | diameter for radius; the volume not halved; the flat face left off |
| 8 The whole ice cream | a cone with a hemisphere on top: (a) total volume; (b) in 6 items the total outside area πrl + 2πr² | the cone's and the sphere's | a whole sphere added; the third left out; h for l; the circle where they join counted in the area |

Rules for the numbers: radii 2 to 15 in halves or wholes, never r = 3 for a sphere or hemisphere (its volume and surface area are the same number, so a mix-up would be marked right); heights 5 to 40; sector angles 25° to 320°, not multiples of 90; no answer whose second decimal place is within 0.005 of a rounding boundary; every trap differs from the answer and from the other traps by at least 0.2.
Worked check values: cylinder r 3.5, h 12: 461.8 and 340.9. Sector r 9, 70°: arc 11.0, area 49.5, perimeter 29.0. Cone r 3, h 11 with its hemisphere: volume 160.2, outside area 164.0.
Contexts are ordinary things (a tin, a pizza slice, a football, a bowl, a scoop); Stage 8 is always an ice cream.
Feedback: the existing trap lines are reused only where they say the same thing (diameter, third left out). New traps get a plain teaching line ("Count both ends: 2 × πr²."). Jon adds jokes later; list the new traps in the PR for him.
Diagrams: drawn to the true ratio in the page's SVG, labels clear of every line, as the cone is.
Verifier: verify-i-dropped-my-ice-cream.py recomputes every answer and trap, and the number rules above. Plants: a hemisphere without its flat face; r = 3; a rounded radius carried forward.
One PR, Medium. The full bank is printed in it. Roster row 112 and todo ICE-CREAM-GCSE updated; the game stays unlisted until Jon has played it.
