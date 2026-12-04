<!-- The checker's report on round 2's chunk "r2-owed" of the FACTS re-sort (F-92, F-93, F-237, F-298, F-417, F-146, F-176): each rewritten entry against its line on main and its sources, the cold reader's answers against the source meaning, and the re-sort's coverage, rule and added-text checks, 2026-12-04. -->

# Check: chunk "r2-owed"

Kind: facts, re-sort mode (`plan.md` is in the folder), so `tools/record-clarity/resort.md`, "The checker's part", applies with `check.md`'s three classes. Base: `main` at `c8f927bd1`; each old line is the entry as `FACTS.md` holds it there. Nothing was run but `facts-extract.sh`, `show.py`, `grep`, `sed`, `awk`, `git diff --no-index` and the two mechanical checks. No Fortress program was run.

Sources read: `findings.md`, `assessment.md`, `plan.md`, `proposals.md`, `proposals.apply`, `clean.txt`, `concepts.md`, `cold-read.md`; the rows R-683, R-767, R-849, R-865, R-882, R-883, R-884, R-964, R-1064; `PLAN.md` lines 205, 443, 498, 513, 626-633 and 60-64; `PLAN-history.md`, "Climb batch 37b's landing"; `review-queue.md` items 39, 306-308, 315; `review-queue-learning-2026-11-05.md` items 213, 309, 311; P-154 and its history; `CLIMB-BATCH-16.md` section 2; `CLIMB-BATCH-23.md` header and section 2; `CLIMB-BATCH-37.md` sections 2 and 3; `rung-natives-compiled/REPORT.md`, "Decisions"; `rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why" and "Decisions"; `reviews/generator-size-judgement.md` and `tuple-comparisons-judgement.md`, their recommendations; the code `BuiltinPrimitiveRewriter.fn`, `Evaluator.forTypecase`, `getType`, `bindByPosition`, `TypeDisambiguator.forTypecaseClause`; the test `tests/TypecaseTupleArmMixedBinderWalk.fss`; the skill's `compiler.md`, "Natives" and line 156; and the curator's messages that the sources cite (below, "His quotes").

## The mechanical checks

Both commands of `resort.md`, "The mechanical checks", print nothing. The folder has no `splits/`, `proposals.rewrite`, `proposals.add` or `repoint.md`, and `proposals.md` says why: no claim moves and no row is written. `clean.txt` holds the same seven lines as `proposals.apply`, byte for byte.

## Coverage

A word diff of each old line against its new line (`git diff --no-index --word-diff`) shows changes only in the sentences that `proposals.md` names. So every claim of `plan.md` stays in its sentence, in its entry, except one:

- **F-298, claim 9** ("The skill's `compiler.md`, "Natives", gives the messages"), removed. The decision looked for: a worker who must find a refusal's message. That worker has the skill loaded, and the rows quote the messages: R-849, R-865 and R-884 'Variable builtinPrimitive is not defined.', R-882 'builtinPrimitive names no static helper'. So the worker decides the same without the sentence. Search: `git grep -n -w F-298` over the skills, PLAN, the review queue, POSITIONS, FACTS, the ledger, the tools, `ProjectFortress/` and `Library/` finds no file that cites F-298 for the messages. The skill's `sources.md:935` and `:1009` cite F-298 as a source of the rewrite, which stays in F-298. The history records that the messages went to the skill at climb batch 24 (`FACTS-history.md:5223`). The cut is sound, and `resort.md` ("no entry names a skill") asks for it, against the map's fate "stays".

No whose-words beside a mark or a pointer are cut: this round only adds them. Three changes go beyond `findings.md`: F-298's mark on the refusal keyed to the package, F-298's cut of claim 9 and F-146's words at R-683. `assessment.md` raised all three and marks them for the coordinator. The rules of `resort.md` call for each of them ("Read the claim's report section for a choice that the entry states as a property, and mark it"; "no entry names a skill"; the few words of whose a decision is beside each pointer). So they are no fidelity failure, but the coordinator decides whether this round takes them (`writer.md`: "Change nothing that no finding names").

## Rule

- The openings are unchanged, and each holds no number (mechanical check 1). No row is written. No entry outside the chunk is written.
- **F-298: the new mark does not say whose the reading is.** "Only such a string is refused: a reading of P-58 at a default that the curator has not decided". `resort.md`, "The shape of an entry": "The few words say whose the choice is, and that the curator has not decided it where he has not." The writer's log says the omission was deliberate ("without saying whether it is a worker's or the coordinator's. The sources record only that the curator has not decided it"). A source settles it. `CLIMB-BATCH-23.md`'s header reads "Drafted 2026-10-24 by an Opus planning worker". Fork 3 is a default of its section 2, "Forks the batch takes", which PLAN calls "the planner's readings" (`PLAN.md:628`). The rung kept it ("Fork 3's own default, the refusal keyed to the package, is kept", `rung-natives-compiled/REPORT.md`, "Decisions", 1(a)). So the reading is a worker's. The wording is below, under F-298.
- **F-146: "contested" is R-683's status word.** `resort.md`: "The row's message, example, cause, workaround and status word leave the entry". `concepts.md` itself calls the word "a row's status, `CONTESTED`". `assessment.md` lets the writer keep it so that F-146 matches F-20, F-71, F-129, F-140 and F-382. The rule does not make that exception. The new words, "the curator's to choose", now say what the reader's decision turns on. The fix below also cuts the word. Those five entries lie outside the chunk and are left to a later pass.
- Each added sentence that carries a file path is a pointer to a decision record or a report section (F-298, F-417). No added sentence carries a date, a count or a commit.

## What the text adds

Length is counted in characters per entry line, without the newline (`wc -m`). The totals are 9,755 old and 10,205 new. With the seven newlines they are 9,762 and 10,212, which agrees with `proposals.md`.

| Entry | Old | New | Added or changed text | From | Test: the decision that it changes | At its source |
|---|---|---|---|---|---|---|
| F-92 | 1,458 | 1,486 | "which the curator has not decided" ("built" cut) | findings.md | A worker would take the bound as the curator's settled rule and not raise it with him. | Holds: P-154, "The tuples' own rule is not decided here"; rung-tuple-orders section 1, "listed for his review"; learning item 213 (see F-92) |
| F-93 | 904 | 947 | "at a default that the curator has not decided:"; "the judgement's recommendation" | findings.md | The same, for the counted size and its two departures. | Holds: `PLAN.md:205`, "while his answer is pending ...; default, as built"; item 39 open; the judgement's section 4, "The recommendation: ways 1, 3 and 6" |
| F-237 | 1,770 | 1,817 | "The specification is silent on the place. It is ..., at a default that the curator has not decided" | findings.md | A worker would treat the place of the error as fixed and pin it as a rule. | Holds: `PLAN.md:498`, "Default: as landed", under "Climb batch 16, listed for his review"; `CLIMB-BATCH-16.md`, call 4, "The specification is silent on where" |
| F-298 | 2,085 | 2,182 | (a) "Only such a string is refused: a reading of P-58 at a default that the curator has not decided (...)"; (b) "is the curator's to decide" for "is open"; (c) claim 9 cut | (a) assessment.md; (b) findings.md; (c) assessment.md | (a) A worker could take the refusal keyed to the package for P-58's settled rule, or refuse every string that names no helper. (b) A worker would treat varargs as an open bug to fix on his own. | (a) **Says more than its source** (F-298 below). (b) Holds: R-849's notes, "whether one is rewritten or refused is for the curator"; `PLAN.md:633`. (c) Coverage, above |
| F-417 | 1,545 | 1,627 | "the rung brief's default, which the curator has not decided" with the pointer `coordinator/CLIMB-BATCH-37.md`, section 3, fork W1 | findings.md | A worker would take the binding of the whole value as a settled rule. | Holds: `CLIMB-BATCH-37.md`, section 3, item 9, W1, "Default: so."; rung W's item 2, "A single name of a pattern that is no tuple still binds the whole value" |
| F-146 | 894 | 989 | "its reading the curator's to choose" at R-683; "deferred by default; a solver is the curator's to decide" at R-767 | assessment.md; findings.md | A worker would treat R-683 as a checker bug to fix, or plan a solver for R-767, on his own. | Holds: R-683, "The reading is the curator's to choose"; `PLAN.md:513`, "Plan a solver of sizes, or leave the case deferred? Default: deferred" |
| F-176 | 1,099 | 1,157 | the same R-767 words | findings.md | As in F-146. | As in F-146 |

Each added clause passes the test except F-298's (a), which passes it in its intent but says more than its source.

## F-92: pass

- **Fidelity.** "The bound is a worker's choice at the default of the tuple-comparisons judgement, way 1b, which the curator has not decided". One source seems to disagree, and I settled it. Learning item 213 reads "His "Agreed." of 2026-10-20 took this without its costs", a sort worker's account. His "Agreed." (2026-10-20T06:18:00.255Z) answers ask 4, which asked about lists. P-154's provenance audit settles it: "ask 4 showed tuples only as already built, without those costs, and asked about lists" (`POSITIONS-history.md:1672`). P-154 reads now "The tuples' own rule is not decided here." So "which the curator has not decided" holds. The judgement's recommendation is "Tuples, now: the ways note's way 1b" (`tuple-comparisons-judgement.md:9`).
- **Comprehension.** The reader: "The bound on each element is a worker's choice: it is the default (way 1b) of a judgement the curator has not decided, so it can change." This matches. The reader's other open points (operators other than `<` and `CMP`, the compiled path, whether R-1211 is a defect) concern sentences that this round does not change.

## F-93: pass

- **Fidelity.** "The design is a worker's choice at a default that the curator has not decided: the generator-size judgement's recommendation, its ways 1, 3 and 6". `PLAN.md:205`, item 39 (open, "Default: as built") and the judgement's section 4 hold it. One mark covers the whole design, as `assessment.md` asks.
- **Comprehension.** The reader: "The design is a worker's choice at the default of the generator-size judgement, ways 1, 3 and 6, which the curator has not decided, so it can change." This matches. "The three shapes" is a handle of the judgement that the reader guessed (shapes A to C, `generator-size-judgement.md:13-15`). It stood before this round and is listed below.

## F-237: pass

- **Fidelity.** "The specification is silent on the place. It is the coordinator's choice, at a default that the curator has not decided (`coordinator/CLIMB-BATCH-16.md`, call 4)." Call 4 is under "The coordinator's calls this batch builds, listed for your review". `PLAN.md:498` gives "Default: as landed". No review-queue or learning item answers it (searched for "call 4", R-720 and the sentence's words). The split into two sentences keeps the meaning.
- **Comprehension.** The reader: "This place is the coordinator's choice, at a default the curator has not decided, so it can change." This matches. The reader lacked **the coordinator** ("not defined in the skill"). That concept is already listed by `runs/pilot-2/inference/concepts.md` for the short orientation. Add F-237 to its users.
- **Optional wording, not a failure:** "It is" has the specification as its nearest subject. "The place is the coordinator's choice, at a default ..." removes that reading.

## F-298: failures (wording, from a fidelity loss; rule)

- **Fidelity: the added sentence says more than its source.** "Only such a string is refused: a reading of P-58 at a default that the curator has not decided (`compile-ladder/rung-natives-compiled/REPORT.md`, "Decisions", 3)." The source chose where the error 'names no static helper' is given: "**The refusal only under the helpers' package** (fork 3). Way not taken: refuse every string that names no helper" ("Decisions", 3). The code keys it so (`BuiltinPrimitiveRewriter.fn`: `if (!s.startsWith(HELPERS)) return f;`, then the `StaticError`). The source does not say that no other body is refused. The entry's next two sentences say so: a compile refuses a string outside the package, a local function and a grammar's component, and a varargs declaration "is refused too". So the added sentence contradicts its own entry.
- **Comprehension.** The reader could not resolve it: "'Only such a string is refused' sits beside 'which a compile refuses', applied to several other bodies. I cannot tell what is refused, by whom, or in which runs." The reader's guess ("refusing only the misspelt in-package string") misses what was chosen, which is not to refuse every string that names no helper.
- **Rule:** the mark does not say whose the reading is. It is settled above, under "Rule": a worker's.
- **Proposed wording** (one sentence, which fixes both): "This error is given only under that package, not to every string that names no helper: a worker's reading of P-58, at a default that the curator has not decided (`compile-ladder/rung-natives-compiled/REPORT.md`, "Decisions", 3)."
- **R-849's words pass.** "whether it should be rewritten instead is the curator's to decide (R-849)". R-849 says "whether one is rewritten or refused is for the curator". `PLAN.md:633` lists the question for him ("Default: as landed"). Learning item 311 still waits on "One word of his". The reader: "whether to rewrite it instead is the curator's to decide (R-849)". This matches. Fork 3 is not among "the four decisions the batches took by default" that he answered "all defaults" on 2026-10-31 (items 306, 307, 308 and 312). Item 309, fork 3, went to the learning file unanswered. So "a default that the curator has not decided" holds.
- **The cut of claim 9 passes** (Coverage, above).

## F-417: pass

- **Fidelity.** "the pattern's one name binds to the whole value: the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; ...)". W1 gives "Default: so.", and rung W's item 2 states the binding. The curator's go of 2026-11-29 authorises running the batches in general and rules on no fork (quote below). `CLIMB-BATCH-37.md`, "The forks that wait for you", reads "None", and "Your review list" lists R-1065's form "for your sight". No PLAN line or review-queue item settles W1. "fork W1" stays only inside the pointer, as the label that the batch record gives the item.
- **Comprehension.** The reader: "Otherwise, the pattern's one name binds to the whole value. That is a default from the rung brief, which the curator has not decided." This matches.
- **The reader's conflict with the skill** (an old sentence, not this round's), settled by reading the code, not by a run. The skill reads "A `typecase` tuple pattern with an untyped binder, as `(x, y: ZZ32)`, stops the code generator ... Walk stops on the same clause" (`compiler.md:156`). F-417 reads "each plain name binds to its element". Both are true for different forms. `TypeDisambiguator.forTypecaseClause` turns an arm that is a tuple *type* into a pattern whose undeclared names bind over `Any` (R-1064), so `(first, ZZ32)` binds. An arm already written as a pattern keeps an untyped name as a `PlainPattern` without a type. Walk's `getType` then still throws 'typecase match failure!' before `bindByPosition` runs, as R-964's notes record for walk. Batch 37's W1 covers only "a typed name and ... a name that nothing declares". So the skill's sentence holds. F-417's "each plain name" is broader than the code: walk stops on R-964's form too. This is listed below for a later pass.

## F-146: failures (wording; rule)

- **Fidelity.** "(R-683, contested, its reading the curator's to choose)": R-683 says "The reading is the curator's to choose", and `PLAN.md:443` gives "default kept, gated". "(R-767, deferred by default; a solver is the curator's to decide)": `PLAN.md:513`, C.worker.1, gives "Plan a solver of sizes, or leave the case deferred? Default: deferred". Both hold.
- **Comprehension.** On R-767 the reader matches ("R-767, deferred"; "not to be repaired until decided"). On R-683 the reader fails: "I cannot tell what 'its reading' refers to: the reading of the specification's rule, or the two possible answers about two different parameters." In the row, the reading is of the specification's "Types", which says nothing of two parameters.
- **Rule:** "contested" is the row's status word (above).
- **Proposed wording** (fixes both): "(R-683; whether two different size parameters count as different sizes is the curator's to choose)". The words are R-683's own claim ("counts two different size parameters as different sizes") and its notes.

## F-176: pass

- **Fidelity.** It has the same R-767 words and the same ground as F-146, as `assessment.md` asks.
- **Comprehension.** The reader quotes the pointer as "(R-767)" in its Conditions and drops the added words. Its F-146 answer reads the same words correctly, so this is the reader's compression, not a loss. The reader's open point on two different parameters is in an old sentence (below).

## Pre-existing, outside this round (for the coordinator; `writer.md` keeps these sentences as they are)

- F-417: "each plain name binds to its element" is broader than the code. Under walk, a name without a type in an arm that also has a typed name, as `(x, y: ZZ32)`, stops the run, 'typecase match failure!', as on the compiled path. R-964's notes and `compiler.md:156` hold this; the reading is above. A later pass could say "stops walk and the code generator (R-964)" where the entry now says only "stops the code generator (R-964)". Class: uncertain fidelity, settled by reading. A run of that form under walk on `main` would confirm it.
- F-176 does not say that the specification is silent on two different size parameters. A reader of F-176 alone cannot tell, and R-683's notes state it. Class: wording, a limit that the entry leaves out.
- F-298: "walk's world" (the reader could not resolve it) is already listed in `runs/chunks/natives/concepts.md`. "in every run but walk's" is narrowed by R-882 two sentences later.
- F-93: "the three shapes" is a handle of the judgement that the entry does not define. Class: wording.
- F-92: the reader cannot tell whether R-1211's refusal is intended or a defect. The row's class says which.

## Concepts

- The reader lacked **the coordinator** (F-237). It is listed in `runs/pilot-2/inference/concepts.md`; add F-237's use there or in this chunk's `concepts.md`.
- **default that the curator has not decided**, **judgement** and **contested** are in this chunk's `concepts.md`. The reader read each correctly by inference. If the F-146 wording above lands, F-146 no longer uses "contested".

## For the skill writer

None found false. `compiler.md:156`, which the F-417 reader took for a contradiction, holds by the reading above.

## His quotes

HIS 2026-10-20T06:18:00.255Z | Agreed. We are not designing a new trait at this point. It’s nowhere on the critical path to compiling microGPT that runs fast.
HIS 2026-10-31T08:21:19.326Z | And regarding the four decisions the batches took by default, the answer is all defaults.
HIS 2026-11-29T17:11:11.979Z | Just tell me quickly, and then you are authorized to run and fix stuff, and we need to do house cleaning, all the small chores, fixes. Do have a go for Fable reviews and launching batches.
