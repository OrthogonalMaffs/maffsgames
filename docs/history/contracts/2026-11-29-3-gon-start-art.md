3-GON-START-ART (Project Claude, Sat 28 Nov 2026 19:55; re-checked against main a75cbbe, Sun 29 Nov 16:25)
Jon, 28 Nov 2026, 19:47: "it lacks a certain something, it's a bit plain, so we add the starter image and leave unlisted whilst I give it some thought".
RECOMMENDED: Claude Code, Sonnet 5.5, effort medium. One picture on one start screen, the pattern two games already use.
LANE: cloud (per-game work). SEND: now (the cloud lane is free; Jon, 29 Nov 16:21). First commit carries the lane's due close-outs (AGENTS.md). Save this contract verbatim as docs/handover/contracts/<date>-3-gon-start-art.md in the same commit.
TIER: Small (one game page, its asset and its verifier): merges on green.

TASK: Put Jon's line-up picture on 3-gon Line-up's start screen, the way I Dropped My Ice Cream and It's a SINE!! show theirs; the game stays unlisted.

ROOT CAUSE: The start screen (games/3-gon-line-up/index.html, #menu from :197; the header :198) has no picture: Jon, having played all four stages, finds it plain. The picture exists: Jon's AI-generated police line-up of six cartoon triangles holding blank placards, with the 5th triangle recoloured blue by Project Claude so no two triangles share a colour and the picture hints at no congruent pair (the generator could not draw an exact pair). It is committed on branch art/3-gon-line-up-start (commit e43774c6) as docs/art/3-gon-line-up-start.webp, 1672 x 941, 57 KB; not on main.

CLASS CHECK: Local. Start art is a per-game asset; the shared pattern already exists (games/i-dropped-my-ice-cream/index.html: the .start-art rule :136-139 with its short-screen cap, the img :174 directly after the header, the picture at assets/start.webp, and its verifier's picture check, scripts/verify-i-dropped-my-ice-cream.py:66 and :263). This contract applies that pattern to one more game; it adds no new mechanism.

EXACT CHANGE:
1. First commit: the close-outs and contract save in the LANE line.
2. The picture: take docs/art/3-gon-line-up-start.webp from origin/art/3-gon-line-up-start byte for byte (git fetch origin art/3-gon-line-up-start, then git show FETCH_HEAD:docs/art/3-gon-line-up-start.webp) and commit it as games/3-gon-line-up/assets/start.webp. Do not re-encode, resize or recolour it; its sha256 must be d45f9b1157f29b88cb496149f64c16e2f29d420f4d392fdaacfddd3fbb80096c. Nothing goes under docs/art/.
3. The page: the .start-art rule and its max-height:600px cap exactly as Ice Cream's (:136-139), and directly after the header div (:198): <img class="start-art" src="assets/start.webp" width="1672" height="941" alt="A cartoon police line-up of six different triangles with faces, each holding a blank placard, under a hanging lamp, with a coffee cup and a magnifying glass on a desk in the corner">. The placards stay blank: no numbers or text over the picture.
4. The verifier (scripts/verify-3-gon-line-up.py): the picture check Ice Cream's verifier makes (the file exists; the img follows the header with its src, width and height matching the file's real size; alt present), with a plant: the img's width changed, which must FAIL.
5. Phone fit: checked by the PR's own phone-fit run for 3-gon-line-up (AGENTS.md: never measure locally in its place). The stage list must still reach the screen as before on the phone sizes.
6. The game stays unlisted: no roster row change beyond its description gaining "Jon's start picture.", no portal card, sitemap, /essentials/ or hub change. /updates/: none (unlisted). docs/handover/cloud.md entry.
7. Merge on green: python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600, run from main's checkout (merge main in and re-run the Gate if main moves first). Record its last line and main's run IDs in cloud.md.

DO NOT TOUCH: the bank, the stages, the marking, LINES, the tagline and every other line of the page; every other game; schools/assets/; the branch art/3-gon-line-up-start (never delete it: AGENTS.md; Jon or Project Claude removes it after the merge); canon; docs/todo.md; scripts/merge-pr.py; every workflow. No force-push.

SUCCESS CONDITION: games/3-gon-line-up/assets/start.webp is byte-identical to the branch's file; the picture shows under the header on every screen size, capped on short screens as Ice Cream's; the verifier's new check and its plant run in CI; phone-fit green for 3-gon-line-up; the game still unlisted; merged with merge-pr.py, main green.

STOP IF: (1) The picture pushes the stage list or the start controls below the fixed footer on a phone size where they fitted before, and the short-screen cap does not fix it: report the figures. (2) The branch or its file is missing, or its sha256 is not d45f9b11…096c. (3) A shared check fails on the new asset (content safety, file size): report it; do not exempt it. (4) A check still fails after your second fix (standing rule). (5) main is red when you come to merge: report it; do not use --override. (6) merge-pr.py cannot reach GitHub or refuses for a reason other than freshness: report its output.
