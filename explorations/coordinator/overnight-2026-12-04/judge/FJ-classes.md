<!-- The Fable 5.1 judgement of the re-sort's chunk "classes" (run from 832988d7c, output runs/chunks/classes/, K check tests/classes/gate.md), night of 2026-12-04: each judgement call the checker marked ruled with its ground, every other gate re-read, each removal tested against the decisions that could turn on it, and the ruling on each entry: land as written or hold. -->

# FJ, chunk "classes": the rulings

Read: `GOAL.md`, `00-common.md`, `tests/classes/gate.md`, `grade/grades.md`, `arms.txt`, `tests/classes.md`; `runs/chunks/classes/judgement.md`, `queue.md`, `final.apply`, `final.rewrite`, `final.add`, `final-splits/`, `final-repoint.md`, `check.md` ("What the text adds"), `cold-read-2.md` (F-23, F-369, F-372, F-391, F-406); the old lines of F-23, F-369, F-372, F-391 and F-406 (FACTS at `832988d7c`) against their new lines; `rung-method-forwarders/REPORT.md` ("What the specification settles", "Decisions"); `coordinator/CLIMB-BATCH-31.md` (forks M1, M2); review-queue item 559; `PLAN.md:737`; `rung-compiled-missing-methods/REPORT.md` ("8. Decisions"); `CLIMB-BATCH-35.md` (forks M1, M2 of batch 35b), `reviews/batch-35b-review.md:328` ("Record defaults"), `climb-batch-35b/RECORD.md` ("Items for the curator") and `PLAN.md`'s "Climb batch 35b, listed for his review"; `rung-api-method-index/REPORT.md` ("Decisions" 4), `CLIMB-BATCH-33.md` (fork R1); R-359 and `rung-library-comments/REPORT.md` D1; `CodeGen.java` (no `ArrayElements` case), `tests/DimWithoutDefaultWalk.fss`; the form in `judge/R07-pilot-2.md` (sections 5 and 6) and `judge/FJ-integers.md`. Nothing run but `facts-extract.sh`, `grep`, `sed`, `awk` and `git show`. I write no entry text.

**Verdict: LAND WITH HOLDS F-23, F-372, F-406.** The checker's three holds stand. No ruling differs from the checker's; two holds gain a ground that the checker did not state (F-372 fails gate 5 too; F-406's decision is named). `apply.sh`'s `HOLD` set is right as written.

## 1. The calls the checker marked

### F-372, gate 2 and gate 5: HOLD, confirmed, on two grounds

- **The claim removed.** Old: "The batch's planner chose both readings as defaults, and the curator has not decided them". New: "Both readings, the lower type's declaration and the api's body, are a worker's choice (`rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)".
- **Gate 5, which the checker did not reach.** The new words are false against their sources. `CLIMB-BATCH-31.md`, section 3, lists the two readings as the plan's forks with "**Default: so**" (M1, "A trait's own declaration replaces an inherited body at the same parameter types"; M2, "A method that an api declares without `abstract` has a body in its component"). The report's decisions 1 and 3 choose among ways of building each default ((a), (b), (c); "forward to every body-less declaration" against `isAbstractFnDecl`), not the readings themselves; its "What the specification settles" calls the two-path case "the question for the curator". Review-queue item 559 ("Default: as landed", Home F-372) and `PLAN.md:737` (M.worker.1, "Default: as landed ... Review-queue item 559") hold it for him. So "a worker's choice" says of a plan's default what the sources deny, and the old words were right.
- **The decision that turns on it (gate 2's test).** The coordinator's answer to a worker who proposes to change what the code generator writes for an object that reaches one method along two paths, or to forward to every body-less api declaration: with the old words he keeps the default and points to item 559; with the new words he lets the worker change a "worker's choice" and tells the curator nothing. The second cold reader, with the new text alone, named exactly this ("a reader cannot tell whether a later worker should hold to it or raise it with the curator", `cold-read-2.md`, F-372). The test does not reach F-372 (`tests/classes.md`, "Not covered"), so R07's item 5 applies: hold.
- **What the hold keeps.** The old line whole, with its three-claim opening, its closed rows R-990, R-732 and R-571 by number, and R-1037's scope as "self-typed and generic" where the row says "have static parameters". Nothing stands twice: F-352's claim 8 is in F-391 either way (the old F-372 never held it), and no applied line, row or repoint cites F-372. The release is one phrase in place of the new sentence: "the batch plan's defaults (forks M1 and M2), which the curator has not decided (review-queue item 559)"; the new line's other corrections (R-1037's scope, the two-path sentence, the one-claim opening) are right and can be reused.

### F-406, gate 2: HOLD, confirmed; the arguable one, ruled by the form

- **The claim removed.** Old: "The written method is a default of the batch's plan, and the forwarder a worker's choice beyond the plan; the other way was to make each call through the trait. The curator has decided neither." New: "The written method is the batch plan's default (fork M2), and the forwarder a worker's choice; the way not taken was to make each call through the trait (`rung-compiled-missing-methods/REPORT.md`, "8. Decisions" 3 and 4)".
- **What the sources say.** `CLIMB-BATCH-35.md` fork M2 ("the overload method written or the call made through the trait. **Default: so.**"); the report's decisions 3 (fork M2's first way) and 4 (the forwarder, no fork). No curator item holds either: `climb-batch-35b/RECORD.md`'s "Items for the curator" lists E's and L's points only, `PLAN.md`'s "Climb batch 35b, listed for his review" the same, and `reviews/batch-35b-review.md:328` routes run 2's forks, "not consequential", to no queue item: "F-403, F-405 and F-406 state what E, L and M built, and the batch record keeps the forks". So F-406 is, by the record's own routing, the one place that states these two choices and their standing. The new words keep the fork and the way not taken; they drop that he has decided neither, and for the forwarder they leave "a worker's choice" bare, where the old line had "beyond the plan" and the closing sentence.
- **Why hold rather than land.** The removed sentence is the integers' clause (F-403's "which the curator has not decided") in another entry of the same batch group, and the forwarder's bare "a worker's choice" is the exact form that lost the point to every new reader in both pilots and in integers (R07, section 3, item 1; `FJ-integers.md`, F-403 and F-411). The decision that turns on it: the coordinator's answer to a worker who proposes to drop `forwardToPrincipal` or to make the calls through the trait; with the old words he treats both as open and the curator's to settle on his list, with the new, the forwarder as settled by its rung. The test does not reach F-406, so nothing shows the readers unaffected, and R07's item 5 says hold. The difference from F-372: here "the batch plan's default (fork M2)" may carry the standing of the written method on its own, as the checker says; I rule the hold all the same, since the forwarder's words do not, and the release is one phrase.
- **What the hold keeps.** The old line less its claim 7, which step 7 cuts because comprises landed it in F-225 (`apply.sh`, confirmed by the checker's second run). Nothing stands twice. The new line's setter sentence ("the dotted call `c.t(v)`, which carries no arrow, the type that the checker gives every other call", the report's section 1) and its one-claim opening are right and wait for the release: the new line with "; the curator has decided neither" restored after "a worker's choice".

### F-23, gate 5: HOLD, confirmed

- **The claim.** The new text turns "and" into "so": "`createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected".
- **The sources.** R-359: "`createSpan` ... steps back over spaces only, so a comment consumed at the end of a production stays in the span; which productions consume it was not traced." The report's D1: "one ending in `end` is not affected", with the probe's spans and no cause. Neither gives the stepping over spaces as the cause of the `end` exemption; the second cold reader stopped on the same "so" and supplied the missing link himself. The entry would say more than its evidence (gate 5), as the judge ruled.
- **What the hold keeps.** The old line as it stands, without the evidence sentence; nothing stands twice; no applied line cites F-23. The release is "and" for "so", as queue item 1 says.

## 2. The other gates, re-read

- **Gate 1.** New readers 36 of 36, old 34 (`grades.md`). No point was lost by a new reader, so R07's trace (item 1) finds nothing to trace to the text. The two old-copy losses: D's S2 (a) is the new text's gain (new F-88 states the equal-types case in words where old F-400 had an aside); A's S5 is a fact absent from both copies (the compiled form `array1[\E, n\]()`, R-1173's load death, and walk's R-1020 are in neither F-368, F-320 nor F-181), recorded for a later pass, not failed. Pass.
- **Gate 2, removals.** Each tested by the decision that could turn on it:
  - F-22's 7 (the report's two unbuilt repairs): a worker who repairs R-320 decides where by "The missing step is the component repository's", which stays, and the report, named, holds the ways. Stands.
  - F-320's 5 (F-34's count on `dbf4825e0`): a measure of one day on a tree since moved on; F-34 holds the present count. Stands.
  - F-393's 2 to 6 (the `VerifyError` before the fixed R-1078; one scratch-copy run with the verifier on; the two `RangeInternals` methods; a line number): F-396 states the present run with the verifier on, R-1054 the two methods, `rehearsal.md` the count; S4 (a) turned on the methods, and B and C found R-1054 from the new copy's bare verdict (grades, S4). Stands.
  - F-369's 8 (`MicroGptFlat.fss:72` as a checker site): F-58 owns the model's sites. Stands.
  - F-399's 3 and F-181's 9: line numbers, and F-320 owns local functions. Stands.
  - F-39's 5 and 6: gone at the base (R-366 fixed). Right.
- **Gate 2, moves and rows.** F-387 and F-398's claims stand in F-363 and F-369 (word by word in `final.apply`); F-400's 4, 6 and 7 in F-88 with `XXXOverrideNothingCompiled`; F-391's 4 and 5 in F-325; F-416's 1 and 2 and F-362's 6 in their new entries. Each claim sent to a row is in its row (`final.rewrite`, `final.add`: R-701's guard and `where` sentences; R-?1's probes and the name match; R-?2's class writer; R-?3's missing case). The four kept for receivers stand as their own sentences in F-414, F-416 and F-181. Pass.
- **Gate 3.** F-362's kept line joins two parsing forms of one subject, as the old line did; F-416's kept line carries two sentences for other chunks by the night's rule; F-363 is long but answers one question. Pass.
- **Gate 4.** The three rewritten rows name no `F-N` or `P-N`; R-1089's P-38 is in words and its `hasBodyInItsTrait` sentence agrees with F-325, its owner; R-1171's form agrees with F-378. F-181's and R-?3's pointer to the skill's `compiler.md` is the old line's; GOAL's gate 4 names POSITIONS only, as FJ-integers ruled for F-126. Pass.
- **Gate 5, carried points.** Checked at their source: R-?3's "no `forArrayElements` case" (`grep ArrayElements CodeGen.java`: 0); F-416's new entry (`tests/DimWithoutDefaultWalk.fss` exists; R-26). Two carried, not held, with the checker:
  - **F-391's "a worker's choice"** for the trait table's search: `rung-api-method-index/REPORT.md`, "Decisions" 4, calls it "fork R1's default", and `CLIMB-BATCH-33.md` fork R1 says "Default: so; the worker reports whether any test still reaches it". The same slip as F-372's, in kind; but no curator item holds fork R1 (none in `review-queue.md` or `PLAN.md`), and the search goes with the prelude under P-37 whatever its standing, so no decision turns on whose it is. A later pass writes "the batch plan's default (fork R1)". Not a hold: a hold would bring back no better words.
  - **F-369's opening**, "runs its right side once on both paths", beside the body's wildcards-only binding that never runs it. The old opening said "evaluated once, at the first read of any name", so no loss is new; the body states the limit as a marked choice. A later pass writes "at most once" or moves the wildcard case into the opening's scope. Not a hold.
- **Gate 6.** No applied opening in `final.apply` or `final-splits/` holds `R-N`, `P-N` or `F-N` (the checker's grep; I read the 25 openings). Each is one sentence; F-363's "as `(f(x))`" spells its construct; F-362's and F-378's join two parts of one claim, within the form as FJ-integers accepted for F-313. Pass.
- **Gate 7.** The checker's second `apply.sh` run at `84ced7dff` with F-372 and F-406 held and F-23 out of `final.apply`: `record.py check --base` 0 failures, `ledger.py check` 0, `landing-check` no finding, `check-index.sh` unchanged. My rulings change nothing in the set it ran.

## 3. Each entry of the chunk

| Entry | Ruling | Ground |
|---|---|---|
| F-22 | land | the repository sentence back word for word; claim 7 removed, the report holds the ways |
| F-23 | **hold** | gate 5: "so" states a cause that R-359 and D1 do not give |
| F-39 | land | the false count of nine replaced; the mangled-name sentence from `opr-kind-history.md` |
| F-88 | land (G2) | F-400's checker claims, stated in words that gained S2 (a) |
| F-226 | land | closed rows cut only |
| F-267 | land (G6) | "a subtrait" corrected to an object, by `AbstractMethodChecker.check()`; R-?1 holds the message and probes |
| F-320 | land | claim 5 a one-day measure; F-34 owns the count |
| F-325 | land (G3) | F-391's 4 and 5 with their tests; the overloaded-receiver condition restored |
| F-338 | land | claim 3 kept as a marked choice, "Decisions" 5 |
| F-391 | land (G3) | F-352's 8 placed; "a worker's choice" for fork R1 carried for a later pass (no decision turns on it) |
| F-392 | land | R-1093 holds the code generator's half |
| F-393 | land | the fixed R-1078's history removed; F-396 and R-1054 own what stays |
| F-394 | land | both measures kept, F-53 named |
| F-409 | land (G6) | R-?2 `CONTESTED`, the unobserved limit as `SKEPTIC.md` names it |
| F-362 | land (G4, split) | the two forms kept; claim 6 its own entry with the report's reason |
| F-362's new entry | land | adds the two files and why a branch commits them, which `toolchain.md` lacks |
| F-363 | land (G1) | F-387 and F-398's 1, 2, 10 to 12 stated; R-1114 and R-1163 bare verdicts |
| F-369 | land (G1) | F-398's 3 to 12 stated; the two choices marked; "once" in the opening carried |
| F-372 | **hold** | gates 5 and 2: "a worker's choice" is false against forks M1, M2 and item 559, and cuts whose the decision is |
| F-378 | land (G6) | the plan word replaced by R-1171 and R-1054's present conditions |
| F-387 → F-363 | land (merge) | all five claims in F-363; `sources.md:1435` and item 991 repointed |
| F-398 → F-369 | land (merge) | claims 1, 2 in F-363, 3 to 12 in F-369; no live citer |
| F-399 | land | line numbers cut, `OverloadSet.java` kept |
| F-400 | land (G2) | each wall its own row; "a valid `override`" with the pointer to F-88 |
| F-406 | **hold** | gate 2, R07 item 5: "The curator has decided neither" cut, the forwarder a bare "worker's choice"; the old line less claim 7 |
| F-414 | land | claim 3 kept for runtime as its own sentence |
| F-416 | land (G5, split) | the scopes kept; claims 7 and 8 for their receivers' chunks |
| F-416's new entry | land | walk loads `dim Length`, the checker refuses any `dim` (R-26); its test exists |
| F-368 | land (G6) | R-?3 holds the missing case by reading, `CONTESTED`; the `ArrayElements` grep confirms it |
| F-181 | land (G6) | claim 6 to R-701, claim 9 to F-320, claim 8 kept for runtime |
| F-233, F-389 | land (unchanged) | not written by the run |

**Do the holds leave the chunk sound?** Yes. No applied line, row, repoint or split cites F-23, F-372 or F-406 (grep of `final.apply`, `final.rewrite`, `final.add`, `final-repoint.md`, `final-splits/`: only F-391's provenance note names F-372, for the map's receiver that it declined). F-352's claim 8 stands once, in new F-391, and old F-372 never held it. F-406's claim 7 stands once, in F-225, after step 7's cut from the held old line. The three held lines keep every claim they had. What stands twice after the landing is what stood twice before it: nothing new.

## 4. For the applier and the coordinator

- `apply.sh` runs as written: `HOLD = {'F-372', 'F-406'}` with F-23 out of `final.apply`; three rows added (R-?1 to R-?3, numbered at the apply); step 7's cut of F-406's claim 7 on the held old line. Paths to commit as the checker lists them.
- The next run of F-372: the new line with "the batch plan's defaults (forks M1 and M2), which the curator has not decided (review-queue item 559)" in place of "are a worker's choice (...)". Of F-406: the new line with "; the curator has decided neither" restored. Of F-23: "and" for "so". Each is one phrase; the rest of each new text is right.
- A later pass: F-391's "a worker's choice" to "the batch plan's default (fork R1)"; F-369's opening's "once"; F-368 and F-320 take the facts that both copies lack (`array1[\E, n\]()` with element writes, R-1173's load death of `array[\E\](n)`, walk's R-1020), as the grader's section 4 words them; `MAP.md:963`'s "no row" for F-363's claim 9, where R-1114 holds it.
- The form, as FJ-integers found and this chunk finds twice more (F-372, F-406; F-391 in kind): where a choice is a batch plan's default, "a worker's choice" is false, and where the default is on the curator's list or the entry is the record's only statement of it, the entry keeps that he has not decided it. The mechanical check that R07 asks for (section 3, item 2) should also grep a new line for "a worker's choice" where the old line had "default" or "not decided".

DONE
