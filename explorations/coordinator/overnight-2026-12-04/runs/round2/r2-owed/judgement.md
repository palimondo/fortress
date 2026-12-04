<!-- The judge's ruling on round 2's chunk "r2-owed" of the FACTS re-sort (F-92, F-93, F-237, F-298, F-417, F-146, F-176), 2026-12-04: one verdict per entry with the source checked, the scratch trial, the measures, and the lines for the coordinator and the chunks that follow. -->

# Judgement: chunk "r2-owed"

Kind: facts, re-sort mode (`plan.md` is in the folder). Base: `main` at `c8f927bd1`. Each entry is a reword: round 1's landed line with the few words, beside a mark or a pointer, that say whose a decision is (`findings.md`), and in F-298 and F-146 three changes that `assessment.md` raised under the same rules. A word diff of each base line against its line in `proposals.apply` shows changes only in the sentences that `proposals.md` names. No claim moves, no row is written, no split; so there is no `final.rewrite`, `final.add`, `final-splits/` or `final-repoint.md`.

Verdicts: 7 apply, 0 hold.

## The entries

- **F-92: apply.** "The bound is a worker's choice at the default of the tuple-comparisons judgement, way 1b, which the curator has not decided" holds: P-154 reads "The tuples' own rule is not decided here"; `rung-tuple-orders/REPORT.md` section 1 builds "item 43 at the default of ... way 1b ... listed for his review"; learning item 213 left unanswered ("One word of his still changes any of them"). Its "His 'Agreed.' of 2026-10-20" answered ask 4 on lists, as P-154's history block of 2026-10-22 records. The cold reader reads the mark right.
- **F-93: apply.** "a worker's choice at a default that the curator has not decided: the generator-size judgement's recommendation, its ways 1, 3 and 6" holds: `PLAN.md`, item 45 ("built at the judgement's ways 1, 3 and 6 while his answer is pending ...; default, as built"); review-queue item 39, open ("Default: as built"); `reviews/generator-size-judgement.md`, section 4, "The recommendation: ways 1, 3 and 6". One mark covers the design and its two departures, as `assessment.md` asks.
- **F-237: apply.** "The specification is silent on the place of the error. The place is the coordinator's choice, at a default that the curator has not decided (`coordinator/CLIMB-BATCH-16.md`, call 4)." The fix round's "The place is" removes the reading of "It" as the specification. Holds: `CLIMB-BATCH-16.md`, "The coordinator's calls this batch builds, listed for your review", call 4 ("The specification is silent on where"); `PLAN.md`, "Climb batch 16, listed for his review" ("... with the coordinator's call 4; F-237). Default: as landed."); no queue or learning item answers it. "choice" for `findings.md`'s "call" keeps the meaning.
- **F-298: apply, the block as one** (the added mark, R-849's words, the cut of the pointer to the skill).
  - The added sentence, from `check.md`'s proposed wording and checked here as if no source had been seen: "This error is given only under that package, not to every string that names no helper: a worker's reading of P-58, at a default that the curator has not decided". Holds: `BuiltinPrimitiveRewriter.fn` returns a string outside `HELPERS` unchanged before the `StaticError` ('builtinPrimitive names no static helper'); `rung-natives-compiled/REPORT.md`, "Decisions", 3 ("The refusal only under the helpers' package (fork 3). Way not taken: refuse every string that names no helper") and 1(a) ("Fork 3's own default ... is kept"); `CLIMB-BATCH-23.md`, drafted "by an Opus planning worker", fork 3 under "Forks the batch takes, none consequential"; `PLAN.md`, "Climb batch 23, listed for his review" ("Fork 3 ..., its reading of P-58's ... Default: as landed"); learning item 309 ("Does he take that reading?") unanswered, and his "all defaults" of 2026-10-31 took items 306, 307, 308 and 312, not 309. The first round's "Only such a string is refused", which contradicted the entry, is gone. The decision that it changes: a worker could take the package-keyed refusal for P-58's settled rule, or widen it to every string. The cold reader reads it right.
  - "whether it should be rewritten instead is the curator's to decide (R-849)": R-849's notes, "whether one is rewritten or refused is for the curator"; `PLAN.md`, gather.1 of climb batch 23, "Default: as landed".
  - The removal of claim 9, "The `fortress-repo` skill's `references/compiler.md`, "Natives", gives the messages", passes the removal test: the decision looked for is a worker's who needs a refusal's message; that worker has the skill loaded, and R-849, R-865, R-884 ('Variable builtinPrimitive is not defined.') and R-882 ('builtinPrimitive names no static helper') quote the messages. `git grep -n -w F-298` over the skills, PLAN, the review queue, POSITIONS, FACTS, the ledger, the tools, `ProjectFortress/` and `Library/` finds no line that cites F-298 for the messages (`sources.md:934`, `:935`, `:1009` cite it as a source of the rewrite, which stays). "No entry names a skill" (`resort.md`, "The shape of an entry") overrides the map's fate "stays".
- **F-417: apply.** "the pattern's one name binds to the whole value: the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; ...)". Holds: `CLIMB-BATCH-37.md`, section 3, item 9, W1, "Default: so."; rung W's item 2, "A single name of a pattern that is no tuple still binds the whole value"; "The forks that wait for you": "None"; the batch ran at the planner's defaults on his go of 2026-11-29 (`PLAN.md`, climb batch 37b's line), a go for running batches that rules on no fork; the report's "Decisions", 2. The added words say nothing of R-1064's form. "fork W1" stands only inside the pointer.
- **F-146: apply.** "(R-683; whether two different size parameters count as different sizes is the curator's to choose)", from `check.md`'s proposed wording, checked at the row: R-683's claim, "the compiled checker counts two different size parameters as different sizes", and its notes, "says nothing of two parameters ... The reading is the curator's to choose"; `PLAN.md`, "R-683 (`CONTESTED`) ... default kept, gated"; learning item 32. The cut of "contested", R-683's status word, follows `resort.md` ("The row's ... status word leave the entry"). "(R-767, deferred by default; a solver is the curator's to decide)": `PLAN.md`, "Climb batch 17, listed for his review", C.worker.1, "Plan a solver of sizes, or leave the case deferred? Default: deferred". The cold reader reads both right.
- **F-176: apply.** The same R-767 words as F-146, on the same ground. The cold reader dropped them in its Conditions but read the same words right in F-146: its compression, not the text's.

The three changes beyond `findings.md` (F-298's mark on fork 3 and its cut pointer to the skill, F-146's R-683 words) are applied: `writer.md` says to change nothing that no finding names, but `resort.md` holds over a brief's step where they differ, and its rules ask for each ("Read the claim's report section for a choice that the entry states as a property, and mark it"; "no entry names a skill"; the few words beside each pointer). `assessment.md` raised each under those rules.

The second cold reader's open points that touch the changed words are terms: "a default that the curator has not decided", "judgement" and "the coordinator", all in `concepts.md`. Its other points lie in sentences that this round does not change (below, "For the coordinator"). None would make a worker act wrongly on the changed words.

## The trial and the checks

- Mechanical checks on `final.apply` (with `final-splits/*/*.md`, none) and on `final.rewrite final.add` (none): both print nothing.
- Scratch copy at `/home/user/fortress/tmp/judge-r2-owed/` (FACTS, POSITIONS, the ledger and their three histories at their paths, the rest of the tree linked; removed after): `ledger-clarity/apply.py r2-owed --root ...` gave "0 changes"; `record.py apply final.apply --root ...` rewrote the seven entries, each line then equal to its line in `final.apply`; `record.py check --base HEAD --root ...` exits 0, "0 failures; reported: from 34, section 1, size 2", the same reports, line for line apart from the sizes, as `record.py check --base HEAD` on `main`. Nothing on `main` changed.
- Lengths by `wc -c` of each applied line (all ASCII, bytes equal characters): F-92 1,486; F-93 947; F-237 1,837; F-298 2,248; F-417 1,627; F-146 1,032; F-176 1,157.

## The measures

- Entries: 7 old, 7 new. Characters (lines without their newlines): 9,755 old, 10,334 new (+579); with newlines 9,762 and 10,341, as `proposals.md` gives.
- Openings' characters: 874 old, 874 new; no opening changed.
- Claims of `plan.md`: 57. Kept in their entries, where round 1 placed them: 55. Moved: 0. Sent to a row: 0. Kept for a receiver's chunk: 0. Removed this round: 1 (F-298, claim 9). F-237's claim 6 was removed at round 1 and is not in the base line.
- Rows rewritten: 0. Rows added: 0.
- Entries over 600 characters: 7 old, 7 new.
- Tokens that the writer stream wrote: 93,959 (`writer-1.log`) and 31,431 (`writer-2.log`), 125,390 in all.
- The checker's table (first round's text) and the final text:

| Entry | Old | Checker's new (round 1) | Final |
|---|---|---|---|
| F-92 | 1,458 | 1,486 | 1,486 |
| F-93 | 904 | 947 | 947 |
| F-237 | 1,770 | 1,817 | 1,837 |
| F-298 | 2,085 | 2,182 | 2,248 |
| F-417 | 1,545 | 1,627 | 1,627 |
| F-146 | 894 | 989 | 1,032 |
| F-176 | 1,099 | 1,157 | 1,157 |

## For the coordinator

Points in sentences that this round does not change (`check.md`, "Pre-existing, outside this round"); none bears on a verdict, since a held entry would keep the same sentences.
- F-417: "each plain name binds to its element" is broader than the code: under walk an untyped name in an arm written as a pattern, as `(x, y: ZZ32)`, stops the run, 'typecase match failure!' (R-964's notes; `compiler.md:156`). A later pass can say that R-964 stops walk too. A walk run of the form on `main` would confirm it.
- F-176 does not say that the specification is silent on two different size parameters (R-683's notes hold it).
- F-298: "walk's world" is not defined (listed in `runs/chunks/natives/concepts.md`).
- F-93: "the three shapes" is a handle of the judgement that the entry does not define.
- F-92: whether R-1211's refusal is meant or a defect is left to the row's class.
- F-237 and F-298: the cold reader took the `XXX` compile tests for expected failures; the skill's core defines `XXX` so, and only `tests-writing.md`, "How `XXX` works", gives the compiled-folder reading. A term for the skill, not a fault of these entries.
- "contested" stays beside pointers in F-20, F-71, F-129, F-140 and F-382 (outside the chunk), against `resort.md`'s rule on status words, for a later pass.
- `concepts.md`: add F-237 to the users of "coordinator" in `runs/pilot-2/inference/concepts.md`.

## For the chunks that follow

None. No claim waits in a giver for a receiver's chunk, no giver outside the chunk sent a claim, no home lies outside the chunk, and `repoint.md` has no part for the applier. The one departure from the map, F-298's claim 9 removed where the map's fate was "stays", is a removal under `resort.md`, not a move.
