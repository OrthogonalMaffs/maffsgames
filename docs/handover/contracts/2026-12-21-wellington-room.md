WELLINGTON-ROOM. Home lane, Shared tier (hub, front page, sitemap, canon §11.1): one PR, stopping at Gate green for Project Claude's review in decisions.md, then Jon plays it before merge. From Project Claude, 21 Dec 2026; Jon approved 16:38.

START
Save this contract verbatim as docs/handover/contracts/2026-12-21-wellington-room.md in the first commit. Read canon §11, docs/escape-room-voice-rewrite.md (§2, §4, §6) and escape-rooms/christmas-tree-fiasco/room.js (the pattern) and docs/lock-bank-batch13.txt first.

LANE EXCEPTION, THIS CONTRACT ONLY: you may add escape-rooms/dont-melt-the-wellington/ and docs/lock-bank-batch14.txt, and edit escape-rooms/index.html (one card), the front-page escape-room band and its room count in index.html, sitemap.xml (one url), escape-rooms/variants.json, scripts/gen-escape-variants.py and scripts/escape_set_checks.py (this room's three locks only), docs/art/ (three pictures), canon §11.1 (one row), /updates/ (one line) and any other room count the checks name.

TASK
Build and release a new escape room, "Don't Melt the Wellington" (slug dont-melt-the-wellington), exactly as written in the approved draft below, its number libraries generated and checked like every other room.

ROOT CAUSE
New content (Jon, 21 Dec 2026): a Food Technology room at grades 1-3, for the core audience. Jon approved the draft below (prose, objects, locks, hints, misconceptions, worked solutions, generator rules, alt text). The draft is the source: do not rewrite its prose.

CLASS CHECK
Not a bug class: a new room on the existing engine, room.js pattern and generator, with no engine change. `misses` per variant already exists (COMPASS-ROSE). Every number comes from gen-escape-variants.py through escape_set_checks.py (canon §11.3), never typed into prose.

EXACT CHANGE
1. escape-rooms/dont-melt-the-wellington/room.js on the Christmas Tree Fiasco pattern: title "Don't Melt the Wellington", level 'gcse', minutes 15, penalty 45, art 'dont-melt-the-wellington'; hook, brief, stakes, win and wrongLines from the draft; the 8 objects with the draft's ids, names, where, clues (tokens as written) and the two blanks' flavour; three locks, mu (slider 0-1000 step 5, unit g), tp (keypad maxDigits 3) and tm (dial 0-120 step 5, unit minutes), each grade 3, with brief, instrument label, missTitle, missSays, misses where the draft gives them, three hints, solve and onOpen from the draft. sceneAlt, failAlt and winAlt from the draft. No lock sets missArt (the fail picture shows the time-out).
2. docs/lock-bank-batch14.txt: the three locks in batch 13's format (ID, LEVEL, TOPIC, INSTRUMENT, CONTEXT, CLUE, ANSWER, AHA, MISCONCEPTION, SOLVE, TIME, VERIFY, NOTE), Set A's numbers, NOTE = the draft's rules.
3. Number libraries: the three locks in gen-escape-variants.py and escape_set_checks.py with the draft's rules and derived tokens (mu.each; tp.mult; tm.g, tm.lots, tm.meat). Fixed clue figures 32 (tp) and 500 (tm) count for the VALID rules. At most 10 sets a lock; at least 20 VALID draws.
4. index.html and teacher.html for the room on the existing pattern (teacher page noindex). Premise copy (room meta, hub card, front-page card): "Mrs Whisk is the best baker you know, until a judge is watching. Get the school's new oven working in time for her showstopper." Cards carry data-stars from the derived rating (★). Sitemap url. Canon §11.1 row: Don't Melt the Wellington | dont-melt-the-wellington | GCSE | — (no antagonist; Mrs Whisk, Food Technology, has performance anxiety and the students look after her; the clock is the bake) | Live (date; ★).
5. /updates/ line: "New escape room: Don't Melt the Wellington. Mrs Whisk has made the final of the National Staffroom Bake-Off, and the school's new oven came with its manual in Mongolian. Scaling a recipe, Celsius to Fahrenheit and cooking times, against the clock."
6. Art: take docs/art/dont-melt-the-wellington-{scene,fail,win}.webp from branch origin/art/dont-melt-the-wellington (already through strip-gen-watermark.py --frame 1600x873; tip fdcf909) with git checkout origin/art/dont-melt-the-wellington -- docs/art/dont-melt-the-wellington-*.webp. Check each for lettering or people (none). Leave the art branch for Jon.

DO NOT TOUCH
escape-rooms/assets/ (engine, teacher.js, rating.js, css); every other room and its variants; tools/pack-generator/ (a pack is a later item); the draft's wording (report anything that does not fit a slot instead of rewording it); analytics; docs/handover/cloud.md.

SUCCESS CONDITION
check-escape-rooms.py passes with the room (its VALID count printed); test-escape-dial.py, test-escape-keypad.py, test-escape-setcodes.py and test-escape-rating.py pass; the room plays end to end at 390x844 and desktop with no sideways scroll; rating ★ Warm-up everywhere; Gate green; Project Claude's "#N approved" in decisions.md, then a decisions.md line with the PR's preview link for Jon to play, and merge on his word; home.md records the state with a Record line.

STOP IF
Fewer than 20 VALID draws under the draft's rules (report the count and the rule that binds); any lock's rules give fewer than 4 sets; a misconception equals its answer; the slider cannot reach every answer at step 5; any draft text needs a slot the engine lacks; a picture shows lettering or people; main moves and the branch conflicts (report; do not merge main in).

==================== THE APPROVED DRAFT (v1, Jon, 21 Dec 2026, 16:38) ====================
Numbers shown are Set A; the generator makes the rest. HTML entities as in other rooms' prose.

OPENING
Hook: Mrs Whisk is the best baker any of you have ever met. Her rough puff once made a Year 11 go quiet for a whole lesson. She can tell a cake is done by listening to it. And she has made the final of the National Staffroom Bake-Off, the only teacher in the county who did.<br><br>Here is the thing nobody outside this room knows. Put Mrs Whisk in front of a judge and her hands start to shake. In class she is a genius. In a competition she forgets her own name.
Brief: Twenty to four, after school. The final is being judged here, in the food room, and her Year 10 group have stayed behind to cheer her on. The showstopper is a beef wellington, and it has to go in the oven in fifteen minutes or it will not be ready when the judges sit down.<br><br>The oven is the problem. It is an Oven 3000, top of the range, donated last week by a local tech firm, Robo Tech For Quisine. Its manual came in Mongolian, so nobody has set it up right. Its scale still has the recipe for the wrong number of people, its panel only takes Fahrenheit, and its timer has never been set at all.<br><br>Mrs Whisk could make this dish in her sleep. She cannot make it with the judges on their way and an oven she does not understand. That&rsquo;s where you come in.
Stakes (time-out): At five to four the organiser puts her head round the door. The bake cannot finish in time, so Mrs Whisk is moving to the home round: she will bake it in her own kitchen on Saturday and send in a photo. She will probably still win. But you will not be there to see it.<br><br>She thanks you for staying anyway, and she means it.
Win: The wellington comes out at exactly the right moment: deep gold, the lattice crisp. Mrs Whisk cuts the first slice and it is pink all the way through, edge to edge. The judges go very quiet, the way judges only do when something is the best thing they have tasted all year. Nobody will announce it until Friday. Nobody needs to. It is by far the best dish in the country.<br><br>Before she says a word to the judges, Mrs Whisk turns round to you. &ldquo;I couldn&rsquo;t have done that without you,&rdquo; she says.<br><br>She could. Just not today. That&rsquo;s the point.

WRONG-ENTRY LINES (the last repeats)
1 head: The Oven 3000 will not take it. | body: From deep inside it comes a long, low Mongolian throat-sing. Mrs Whisk grips the worktop. &ldquo;It&rsquo;s fine. It does that. I think it does that.&rdquo;
2 head: The setting slides back. | body: Two notes at once now. Mrs Whisk starts reading her own recipe card as if it might have changed since lunch. Somebody hands her a tea towel, just to give her something to hold.
3 head: The panel blinks and resets. | body: She whispers the method to herself, word perfect. She has made this a hundred times. She knows it. It is the oven that doesn&rsquo;t.
4 head: Back where it started. | body: The oven holds its note. Mrs Whisk holds her breath. Somebody tells her it&rsquo;s going to be fine, and she nods as if she believes it.

OBJECTS (8: six clues, two blanks) — id | name | where | clue or flavour | lock
1 recipe-card | Mrs Whisk's recipe card | Propped against the rolling pin | In her neat capitals. BEEF WELLINGTON. SERVES {{mu.a}}. DUXELLES: MUSHROOMS {{mu.M}} g. Underneath: Chop them FINE. | mu
2 entry-form | Bake-Off entry form | Clipped to the clipboard by the door | SHOWSTOPPER. Must serve the judging panel: {{mu.b}} portions. No more, no less. Waste is marked down. | mu
3 sticky-note | Mrs Whisk's sticky note | On the oven door | OVEN: {{tp.C}} &deg;C. NOT A DEGREE MORE. Underlined three times. | tp
4 manual | The Oven 3000 manual | In the drawer under the hob | Forty pages of Mongolian. The only line anybody can read is the one with no words in it: F = 1.8 &times; C + 32. | tp
5 butcher-label | The butcher's label | On the paper round the beef | BEEF FILLET, CENTRE CUT. {{tm.W}} kg. Hand-trimmed. | tm
6 method-card | Back of the recipe card | Same card, other side | THE BAKE. {{tm.r}} minutes per 500 g of beef, then {{tm.f}} minutes more for the pastry to colour. DO NOT OPEN THE DOOR. | tm
7 boot | A green wellington boot | On the oven's middle shelf | (blank) Nobody knows whose it is or how it got in there. &ldquo;Don&rsquo;t let me forget that&rsquo;s in there,&rdquo; says Mrs Whisk.
8 plaque | Donor's plaque | Screwed to the side of the oven | (blank) DONATED WITH PRIDE BY ROBO TECH FOR QUISINE. THE FUTURE OF COOKING. Underneath, someone has written RTFQ in pencil and underlined it.
(name and where are escaped by the engine: write them with real apostrophes, not entities.)

LOCK mu — The scale (slider 0-1000 step 5, unit g) · grade 3
Brief: The Oven 3000&rsquo;s scale is still loaded with the recipe for the wrong number of people. First job: set it to the weight of mushrooms for the judging panel. Too few and the duxelles runs out. Too many and the pastry splits.
Label: MUSHROOMS FOR THE DUXELLES (g)
Set A: serves 4 with 300 g; panel of 6. 300 ÷ 4 = 75 g a portion; 75 × 6 = 450 g. Miss 200.
missTitle: That&rsquo;s the recipe scaled the wrong way.
missSays: {{mu.M}} &times; {{mu.a}} &divide; {{mu.b}} = {{mu.miss}} makes it smaller. More people need more mushrooms, not fewer.
Hints: 1. Work out how much one portion needs first. 2. One portion is {{mu.M}} &divide; {{mu.a}}. 3. Then multiply by the number of portions the panel needs.
Solve: {{mu.M}} &divide; {{mu.a}} = {{mu.each}} g a portion. {{mu.each}} &times; {{mu.b}} = <b>{{mu.answer}} g</b>.
onOpen: The scale settles. You read the number out, and Mrs Whisk weighs the mushrooms again herself, just to be sure. Same number. She lets out a breath she has been holding since lunchtime.
Rules: a in {2, 4, 6, 8}; b in {3, 5, 6, 9, 10, 12}, b more than a, b/a not whole; M 120 to 600; each = M/a whole; answer = M×b/a whole, a multiple of 5, 100 to 950, not 500; miss = M×a/b whole, a multiple of 5, not the answer.

LOCK tp — The panel (keypad, maxDigits 3) · grade 3
Brief: The recipe says Celsius. The Oven 3000 only takes Fahrenheit. Key in the temperature Mrs Whisk needs, in a unit she has never used.
Label: OVEN TEMPERATURE (&deg;F)
Set A: 200 °C. 1.8 × 200 = 360; 360 + 32 = 392 °F. Miss 360. Second miss 430.
missTitle: That&rsquo;s missing the + 32.
missSays: 1.8 &times; {{tp.C}} = {{tp.mult}} is only half the formula. Fahrenheit starts in a different place, so you add 32 as well.
misses: [{ value: 2C + 30, title: "That&rsquo;s the rough rule, not the formula.", says: "Double it and add 30 gets you close in a hurry. Close is not good enough for Mrs Whisk&rsquo;s pastry: use the formula." }]
Hints: 1. The manual has the formula. C is the Celsius temperature. 2. Multiply first, then add: 1.8 &times; {{tp.C}}, then + 32. 3. 1.8 &times; {{tp.C}} = {{tp.mult}}.
Solve: 1.8 &times; {{tp.C}} = {{tp.mult}}. {{tp.mult}} + 32 = <b>{{tp.answer}} &deg;F</b>.
onOpen: The panel glows a calm blue and the oven starts to pre-heat, humming something low and oddly soothing. &ldquo;Is it&hellip; singing?&rdquo; says Mrs Whisk. Yes. Nobody knows why. She laughs for the first time today.
Rules: C in {160, 170, 180, 190, 200, 210, 220}; mult = 1.8C; answer = 1.8C + 32; miss = 1.8C; misses 2C + 30. Fixed clue figure 32 counts for the VALID rules.

LOCK tm — The timer (dial 0-120 step 5, unit minutes) · grade 3
Brief: Last job. The Oven 3000&rsquo;s timer opens the door when it runs out, whether the wellington is ready or not. Set it to exactly how long this beef needs. Short and it&rsquo;s raw in the middle. Long and there&rsquo;s nothing pink left to cut.
Label: BAKING TIME (minutes)
Set A: 1.5 kg, 15 minutes per 500 g, plus 10. 1500 g = 3 lots of 500 g; 3 × 15 = 45; 45 + 10 = 55 minutes. Miss 45.
missTitle: That&rsquo;s forgotten the pastry.
missSays: {{tm.lots}} &times; {{tm.r}} = {{tm.meat}} cooks the beef. The pastry needs its {{tm.f}} minutes on top.
misses (only in sets where W×r + f is whole and a multiple of 5): [{ value: W×r + f, title: "That&rsquo;s per kilogram, not per 500 g.", says: "The card says per 500 g. A kilogram is two lots of 500 g, so count the 500s." }]
Hints: 1. Change the weight into grams. 2. Count how many lots of 500 g that is. 3. Each lot takes {{tm.r}} minutes, then add the {{tm.f}} minutes for the pastry.
Solve: {{tm.W}} kg = {{tm.g}} g = {{tm.lots}} lots of 500 g. {{tm.lots}} &times; {{tm.r}} = {{tm.meat}}. {{tm.meat}} + {{tm.f}} = <b>{{tm.answer}} minutes</b>.
onOpen: The timer locks in. Somebody lifts the wellington boot out of the oven and puts it on the floor. Mrs Whisk picks up the tray, stops at the oven door, and looks at you. You nod. In it goes.
Rules: W in {1, 1.5, 2, 2.5}; r in {10, 15, 20}; f in {5, 10, 15, 20}; g = 1000W; lots = 2W; meat = lots×r; answer = meat + f, 25 to 110; miss = meat. Fixed clue figure 500 counts for the VALID rules.

PICTURES (alt text)
sceneAlt: A school food-technology room in grey afternoon light. A huge, glossy chrome-and-black oven with a blank blue glowing panel stands among steel worktops; through its glass door a green wellington boot sits on the middle shelf. On a wooden board in front, an uncooked beef wellington with a pastry lattice, beside a rolling pin, a bowl of chopped mushrooms and a sheet of pastry. Aprons hang on hooks by the door.
failAlt: The same food room. The oven&rsquo;s panel glows red and a thread of smoke escapes the door seal; inside, the green wellington boot has melted over the shelf. On the board the beef wellington is burnt black. An apron lies dropped on the worktop and a cool box waits by the door, packed to go home.
winAlt: The same food room. The oven&rsquo;s panel glows green and the oven stands empty, its door shut; the green wellington boot is safe on the floor beside it. On the board, a deep-golden beef wellington with one slice cut to show a pink centre.

Amendment (Project Claude, 22 Dec 2026): lock mu's rule is b > a (the panel is always bigger than the recipe), because with b < a the miss M×a/b is the bigger number and the approved missSays ("makes it smaller") is false. No other text changed.

Amendment (Jon via Project Claude, 22 Dec 2026): the room merges UNLISTED so Jon can play it first. Its index.html and teacher.html carry noindex; no hub card, no front-page card (the Library Jam swap waits for the listing), no sitemap url, no /updates/ line; room counts stay at 14 / "Fourteen"; canon §11.1 State reads "Unlisted (merged 22/12/2026, for Jon to play; ★)". scripts/check-canon-rooms.py knows the Unlisted state (no hub card, page carries noindex).

WELLINGTON-LIST (after Jon plays it): remove the noindex meta from escape-rooms/dont-melt-the-wellington/index.html (teacher.html keeps it); add the hub card in escape-rooms/index.html; front-page card replacing The Library Jam; sitemap url; counts 15 / "Fifteen" (hub lede, home band count, lede, button, hero line); canon row State to "**Live** (date; ★)"; /updates/ line dated the listing merge's UK day (text in item 5 above). The listed versions of these files are on branch claude/wellington-room at 425256f (git show 425256f:<path>).
