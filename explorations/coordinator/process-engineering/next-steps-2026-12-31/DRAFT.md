<!-- A draft, held by the curator on 31 December 2026 and not begun: what to do after the ledger study's second report and the report on the prompts. The coordinator's proposal of that morning (repair how the workers are told their work, sort the 364 rows of old debt, then plan climb batch 47), with the corrections that a fresh reader brought, and the curator's objections, which come before it: the principles of the big picture are missing, the gap ledger is made the only source of planning though the technical-debt map drove the last batches, and earlier rounds of process improvement were hardly consulted. -->

# What next? A draft, on hold

**State:** the coordinator's proposal of 31 December 2026. The curator holds it back: "Parts of your proposal were solid, but I don't see the big picture principles that we should be organizing our work around reflecting clearly enough. Hold on to that plan (persist it as draft), pending further revisions." Nothing of it has begun.

## What has to change in it first, by his words

- **The principles of the big picture** have to stand in it, and the steps have to follow from them.
- **The sources of planning.** "I see you overcorrecting to use of gap ledger as only source for planning... while we have recently produced technical debt map and drove recent consolidation batches from there(?)." The map: `reviews/architecture-debt-2026-12-22/RANKED.md`, and `reviews/cleanup-batch-candidates-2026-12-24.md`, which puts everything known and undone into one ranking.
- **What earlier rounds of improvement found and tried,** and whether it worked. "I feel like each post-mortem placates my immediate worry but ultimately results in partial solution to poorly understood problem."
- **His own account** of how things came to be, and of the whole work process as he sees it. He is about to give it.

## What has come in since, for the revision

- **How the next batches are chosen** is decided (P-213, 31 December): a rung starts at a place in the code that is the root of several open rows, and pulls it into one; debt and gaps drive together. That takes the place of point 2 below, which sorted the rows alone.
- **The roots,** `../../../reviews/roots-2026-12-31/REPORT.md`: seven of them hold 196 of the 617 open rows. The first is how many values a call hands over, decided in 16 places, 39 rows, 7 of them silently wrong. About half of all rows come from a decision made in several places or built twice, and 26 of the 43 compiled rows that are wrong without an error.
- **The switch-over is two steps.** The old library's end is worth taking early for its tests: 1,235 test files still read it, and the unboxing is planned on the new library. The interpreter on the compiler's checker comes later: in 70 rows the checker refuses programs that the interpreter runs, and four of the roots have to go first. Open with him: where that step stands (P-12, P-33), and if the 75 rows that would end with it may wait for it.
- **Who decides what,** from his words: `who-decides-what.md`, with seven places where our texts say something else.
- **Why orders get lost,** `../kaizen-timeline-2026-12-31/evidence/lost-orders.md`: a text written anew is held against the text before it and not against what he ordered.
- **His account and the principle in it,** `his-account.md`: what a session learns is left behind, so that the next one starts from it.

## The proposal as it stood

1. **The prompts** (`../prompt-layers-2026-12-30/REPORT.md`, "The way there"): first the five places are settled where prompt and skill contradict each other; then the two sentences go that put the prompt above the skill; the 70 standing paragraphs are sorted (30 go, 17 into the skill, 23 stay); sections, reading lists and typed briefs become files; before each launch he gets a list of what the workers are newly told and no longer told, which a reader goes through, since the trial of the script was circular. What the rewrites of 23 and 25 December dropped comes back in the same pass (his order of 29 December).
2. **The debt** (`../ledger-origins-2026-12-28/SUMMARY.md`): each of the 364 rows from the climb is run again, and says how large its repair is, what it waits for and which coming work it lies under.
3. **Climb batch 47,** at his go: the 22 rows in which a compiled program silently runs the wrong function first (15 in the code generator and the run time, 7 in the checker), then the checker's and the code generator's bugs, and a trial of the terse brief on two ordinary rungs.

**Left for later in it:** the unboxing, and any further study of the process.

**Open in it:** which changes of the prompts wait for his yes (review-queue item 703); the new words of P-180, without "or says in its report why a row stays"; the end of phase 6 (item 726). Its cost was put at 2 to 3 % of a week for the debt, going by the study, and at a guess the same for the prompts.
