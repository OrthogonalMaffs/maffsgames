# Growth and Decay left students stuck (20 December 2026)

**What happened.** #1182 (QUESTION-ID-BUILD batch 4) added `question_id` to each `question_answered` call by script. In
Growth and Decay one of the calls in `checkMCQ` was given `q.id+'-sq'+sqNum`; `sqNum` does not exist in that function.
A wrong answer on a multiple-choice part threw `ReferenceError` before `MaffsNext` was mounted, so no Next button
appeared and the student could not go on.

**Window.** Live from #1182's merge (11:50 UTC) to #1183's (12:32 UTC): about 42 minutes, plus the Pages deploy.

**Why nothing caught it.** The game's verifier, the question-id check and the Gate all passed: none of them played a
wrong answer on a multiple-choice part.

**Found by** reading the next batch's edits for scope. **Fixed by** #1183, reproduced before and checked after.

**What changes.** A batch that edits answer paths plays a right and a wrong answer on every answer type of every game it
changes, and asserts the advance control is reachable (Project Claude, 20 December: a shared check, with a plant).
