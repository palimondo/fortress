PASS WITH HOLDS F-23, F-372, F-406
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort's chunk "classes" (its run from 832988d7c, output runs/chunks/classes/): each gate of GOAL.md with its verdict and evidence, read with R07's section 5 for the chunks already running; the holds; the apply tried on scratch worktrees of main at f59dbae34 and at 84ced7dff, after the pilot landed; and the measures. -->

# The chunk "classes": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`, with the seven checks of `judge/R07-pilot-2.md`, section 5. The old entries are FACTS at `832988d7c`, the run's start. Since then integers, comprises and the pilot (inference) have landed on `main`; of this chunk's 30 entries, 3 rows and 12 repointed lines none changed (the guard of `apply.sh`), and of its receivers and givers only F-225 (comprises took F-406's claim 7 into it). The new texts are the judge's `final.apply`, `final.rewrite`, `final.add`, `final-splits/` and `final-repoint.md`. The judge applies 27 entries with their groups and holds F-23. Every read below is bounded; nothing was run but the record's tools on the scratch copies and `grep`, `sed` and `git` on the tree.

## Gate 1, decisions: PASS

The grades came at 04:04 UTC (`grade/grades.md`, four answer files, graded blind). Unblinded by `/home/user/fortress/tmp/overnight-12-04/arms/classes.txt`, copied here as `arms.txt`: A and D read copy p, the old entries; B and C read copy q, the new. Copy q is the new text: B and C cite F-423 (the `dim` entry in their copy) and R-1239 (the new row R-?3 in their copy), which the grader found missing from HEAD.

| | S1 | S2 | S3 | S4 | S5 | S6 | Total |
|---|---|---|---|---|---|---|---|
| New, B | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| New, C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| Old, A | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| Old, D | 3 | 2 | 3 | 3 | 3 | 3 | 17 |

The new entries' readers score 36 of 36, the old entries' 34: the bar of `process-engineering/record-test/2026-12-03/README.md` holds. No point was lost by a new reader, so no point traces to the new text (R07, item 1: no point that both new readers lost and the old kept). The two points lost are the old copy's, each traced in the two texts:

- **D, S2 (a)**, an `override` at the inherited declaration's own parameter types. Old F-400 gives the case only as the aside "equal parameter types included"; new F-88 says "one at an inherited declaration's own parameter types, which overrides nothing, as the traits chapter does and as walk does (F-147)", and B cited F-88 and F-147 for writing it without the modifier. The new text gained the point; the grader's cause (its section 2) holds.
- **A, S5 (e), (f) and (d)**: the compiled form of an array (`array1[\E, n\]()`; the factory `array[\E\](n)` dies at load, R-1173) and walk's refusal of a local generic function (R-1020). Neither copy's F-368, F-320 or F-181 holds either fact: a fact absent from both copies, recorded, not failed. B, C and D found them on their own. Recorded for a later pass on F-368 and F-320 (below).

The test does not reach F-372's or F-406's choice marks ("Not covered: the curator's undecided defaults in F-372 and F-406", `tests/classes.md`); their holds rest on R07's item 5 (gate 2, below). The grader's list of the key's errors (its section 5) changes no grade between the copies.

## Gate 2, no claim lost: PASS WITH HOLDS F-372, F-406

Each claim of the 28 entries written (245 claims, `plan.md`'s numbers, from the map's claims files) and the one claim that a giver outside the chunk sends in was found in the new texts by reading old line against new line (`judgement.md`'s lists, checked entry by entry). F-233 and F-389 keep their lines.

- **Kept in their entry** (171), some reworded, cut to a bare verdict or with a line number replaced by its class or method.
- **Moved** (26): F-391's 4 and 5 to F-325 (with `AsIfApiTraitOverrideCompiled`); F-362's 6 to its new entry; F-387's 1 to 5 to F-363; F-398's 1 and 2 to F-363 and 3 to 12 to F-369 (10 to 12 copied to F-363); F-400's 4, 6 and 7 to F-88 (with `XXXOverrideNothingCompiled`); F-416's 1 and 2 to its new entry; F-406's 7, which comprises landed in F-225 and step 7 cuts from F-406 (F-225's sentence points to F-408, which names its test and report).
- **Sent to a row** (11), the bare verdict staying: F-22's 5 and 8 (R-320); F-267's 1 (R-?1); F-325's 6 and 7 (R-818, R-1216, R-1217); F-392's 3 (R-1093); F-394's 3 (R-1094); F-409's 6 (R-?2); F-363's 14 (R-1163's workaround); F-368's 5 (R-?3); F-181's 6 (R-701).
- **Kept for a receiver's chunk** (4), each as its own sentence that the applier cuts by its words: F-414's 3 (runtime, F-117), F-416's 7 (overloading's new entry), F-416's 8 (harness's new entry), F-181's 8 (runtime's new row beside R-50).
- **Removed** (10), each with the decision looked for, none cited by a live file (`git grep` of each number outside FACTS finds only finished batch records and the night's own files):
  - F-22's 7 (the report's two unbuilt repairs): a worker who repairs R-320 decides where by "The missing step is the component repository's", and the report names the ways.
  - F-320's 5 (F-34's count on `dbf4825e0`): whether the library's local functions emit is F-34's present count.
  - F-393's 2 (the `VerifyError` before the fixed R-1078), 3 and 4 (one scratch-copy run with the verifier on), 5 and 6: whether a one-library program runs with the verifier on is F-396's ("runs with the JVM's verifier on, as `Hello` does"), and the two `RangeInternals` methods are R-1054's form (its notes); `rehearsal.md` keeps the count. S4 (a) turned on it: every reader, B and C on the new copy, found R-1054 and the rehearsal's section from the row.
  - F-369's 8 (`MicroGptFlat.fss:72` as a checker site): F-58 holds the model's sites.
  - F-399's 3 and F-181's 9: line numbers; F-320 owns local functions.
  - Gone at the base: F-39's 5 and 6 (R-366, fixed).
- **Held** (21): F-23's 1 to 3 (the judge's hold, below); F-372's 1 to 10 and F-406's 1 to 6, 8 and 9 (K's holds).
- **From the giver F-352** (runtime): its claim 8, that the trait table's search stays, now in F-391 beside F-391's own claim 6, not in F-372 as the map gives (settlement 12); F-352 keeps it until runtime lands.

**The holds, F-372 and F-406: the few words of whose the decision is.** R07's item 5: where the old entry marked a pointee's owner and the new words drop it, hold unless the test shows the readers unaffected. The test does not reach either.

- **F-372.** Old: "The batch's planner chose both readings as defaults, and the curator has not decided them". New: "Both readings, the lower type's declaration and the api's body, are a worker's choice (`rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)". The readings are forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3 ("Default: so"); the report's "What the specification settles" calls the two-path case "the question for the curator"; review-queue item 559 (consequential, open, "Default: as landed", Home F-372) and `PLAN.md:737` ("Climb batch 31, listed for his review", M.worker.1) hold it for him. The decision that turns on it: the coordinator's answer to a worker who proposes to change what the code generator writes for an object that reaches one method along two paths. With the old words he keeps the default and asks the curator; with "a worker's choice" he lets the worker change it. That is the loss FJ-integers confirmed for F-403 and F-411. The release is the phrase: "the batch plan's defaults (forks M1 and M2), which the curator has not decided (review-queue item 559)".
- **F-406.** Old: "The written method is a default of the batch's plan, and the forwarder a worker's choice beyond the plan ... The curator has decided neither." New: "The written method is the batch plan's default (fork M2), and the forwarder a worker's choice". The writer cut the last sentence as a status phrase. `reviews/batch-35b-review.md:328`, "Record defaults", routes climb batch 35b's forks, not consequential, to no queue item: "F-403, F-405 and F-406 state what E, L and M built", so F-406 is the place that states them, as F-403 is for E. The new words keep "default" for the written method and drop "the curator has decided neither" for both; by R07's item 1 ("not decided" among the words to look for) and item 5, hold. This is the arguable one: "the batch plan's default" may carry enough. Release: the same new line with "; the curator has decided neither" restored.

Neither hold breaks another entry's move: no applied line cites F-372 or F-406, and no row or repoint carries them.

## Gate 3, one subject per entry: PASS

Each new entry answers one question; the merges join entries of one subject (F-387 and F-398's 1 and 2 into F-363, math items after a primary on both paths; F-398's 3 to 12 into F-369, a tuple binding on both paths). Doubts carried, none a hold: F-362's kept line joins the sum signs and an api's postfix exponent operator, as the old line and the map did ("Two operator forms parse on both paths"; a hold brings back the old line, which also holds the parsers' claim); F-416's kept line holds the APPROX and rats-folder sentences only until overloading and harness land, by the night's rule; F-325 keeps walk's departures as conditions of the type assumption; F-363 is long (3,089 characters) but one subject, as the second cold reader doubted.

## Gate 4, pointers, not restatements: PASS

The three rewritten rows, read whole (R07, item 3): R-701 loses only "F-181."; R-1171's "(F-378)" becomes "as a compiled method takes a parameter of a declared tuple type", which F-378, the owner, states; R-1089 loses "; F-391" and says P-38 in words ("The prelude's text is not repaired, by the curator's decision; the placeholder goes with the prelude at the switch-over"), and its "a call at an assumption runs the assumed trait's body (`CodeGen.hasBodyInItsTrait`)" agrees with F-325, its new owner. The three new rows agree with their owners: R-?1 with F-267 and F-39, R-?2 with F-409, R-?3 with F-368 (walk builds a typed literal) and R-1151 (the checker's side). No rewritten or new row names an `F-N` or a `P-N` (grep: 0); every row that named an entry of the chunk (R-701, R-1089, R-1171) is rewritten. `ledger.py check`: 0 fail the template. The entries name rows by number with a few words; the defects' messages left for R-320, R-818, R-1216, R-1217, R-1093, R-1094, R-?1. Points carried, each read as few words, none a hold: F-363's "`B.data^T.v` ... (R-1114)" and "`a[1]^2!` ... (R-1163)" keep the row's example as the form a model line meets; F-181 still names the `fortress-repo` skill's `compiler.md`, the old line's pointer (GOAL's gate 4 names POSITIONS only; FJ-integers left F-126's the same way); R-?3 cites the skill's `compiler.md` as the place that lists the construct.

## Gate 5, true: PASS

Each claim that the map's section 8 or `stale-claims.md` flags is settled in the new text:

- F-39, "nine test files" (both): cut to "only test files declare one"; a strict grep finds 12 test files, and two declarations under `Library/incomplete/`, which is not built; the sentence speaks of the one library's live declarations. Its probe `SkOprParam.fss` is no longer cited. The new "writes the operator's name into the mangled names ... once, as it instantiates" is `perf-probes/nat/opr-kind-history.md` section 3's "baking the operator's name into the mangled class/method name, once, at instantiation".
- F-267, does the checker still refuse (both): read in `AbstractMethodChecker.scala`: `check()` runs `checkObjectDeclaration` on each `ObjectTraitIndex` and walks object expressions (whose error is commented out), and matches an abstract method to a concrete one by `meth2.name == meth.name`; so the refusal is an object's, not a subtrait's, as the new text says. The probes are named as not kept; R-?1, `NEGATIVE-BOUNDED`.
- F-393, R-1078 fixed (stale-claims): the sentence removed with its history.
- F-320's 5, F-391's `hasBodyInItsTrait` (present: `CodeGen.java`, used by `emitBodyGivenBy`, which serves any trait, so F-325's "a call at an assumption of a trait" holds beyond an api's trait), F-393's patch (removed), F-409's 6 (R-?2, `CONTESTED`, from `SKEPTIC.md`'s "failure-mode question"), F-363's 9 (R-1114, which exists at the base; the grader confirms), F-416's 1 and 2 (a new entry: walk loads `dim Length`, only the checker refuses, R-26), F-181's 8 (kept for runtime, whose new row it is), the rows that only the entry names (assessment, settlement 7), the behavioural claims of F-362, F-372, F-378, F-387, F-389, F-400 and F-406 (settlement 11).

Added and changed sentences checked at their source (R07, item 4; `check.md`'s "What the text adds"): F-39's "does not substitute it (F-267)" (the name match above); F-88's "(F-147)" (F-147 states walk's refusal); F-267's "object declarations and object expressions only" (above); F-338's and F-362's new entry's worker's choices ("Decisions" 5 of their reports, read); F-362's new entry's reason (`rung-parser-declarations/REPORT.md`, "Decisions" 5: "the build decides by file dates, so a fresh checkout would run the base's parser"; "Points to report reached" 7); F-369's "a binding of wildcards alone emits nothing ... a worker's choice" (`rung-tuple-binding/REPORT.md`, "Decisions" 3) and "its open defect: R-1011" (R-1011 is the first-read rule's defect); F-363's "A subscript that is a math item of its own applies with all its indices" (walk: F-398's `evalAndInvokeMethod`; the checker: `Operators.scala` writes a subscript math item as a method call on `makeMaybeTupleExpr` of all its indices; `m[3,7]^2` is tested under walk only, as old F-398 already said); F-378's R-1054 clause and R-1171 form (R-1171's notes); F-368's "no case for an array literal" (`CodeGen.java` has no `ArrayElements` case); F-181's "through the kind environment (F-384)" (F-384's opening); F-406's setter sentence (held). Rows checked against their owners: gate 4.

Carried, not holds: F-391's added "a worker's choice" for the trait table's search, where `rung-api-method-index/REPORT.md`, "Decisions" 4, says "fork R1's default" (`CLIMB-BATCH-33.md`, fork R1, "Default: so"); no curator item holds fork R1, so no decision turns on whose it is, but a later pass should write "the batch plan's default (fork R1)". F-369's opening, "runs its right side once on both paths", beside its body's wildcard binding that never runs (the second cold reader's point). F-23's held "so" (below).

## Gate 6, the opening: PASS

By the form of `judge/R07-pilot-2.md`, section 6, rule 1, and `R03-reader.md`, section 2: one sentence, the main claim in the subject's own words, no example, limit, defect beyond the claim, mark or number. Mechanically (R07, item 2): no applied opening in `final.apply` or `final-splits/` holds `R-[0-9]+`, `P-[0-9]+` or `F-[0-9]+`, and `final.rewrite` holds no `F-` or `P-` number (grep). By reading, each of the 25 applied openings (23 lines and the two new entries) is one sentence; the ones that held a second claim, a limit or a mark (F-39, F-88, F-325, F-391, F-394, F-409, F-362, F-378, F-400, F-414, F-416, F-181) now hold one; F-372's and F-406's new openings did too, and wait with their holds. Carried: F-363's "as `(f(x))`" spells the construct, so that "a call in parentheses" is not read as `f(x)`, as the judge accepted; F-362's and F-378's openings join two parts of one claim, as FJ-integers accepted for F-313.

## Gate 7, the checks: PASS

On scratch worktrees of `main`, `/home/user/fortress-k-classes`, removed after each run: first at `f59dbae34` (before the pilot landed, with F-372 alone held), then at `84ced7dff` (after it, with F-372 and F-406 held), each `bash explorations/coordinator/overnight-2026-12-04/tests/classes/apply.sh /home/user/fortress-k-classes`. The second run:

- the guard: "held F-372, F-406 (and F-23 by the judge); 26 entries, 3 rows and 12 repoints as at 832988d7c; 3 new rows not in the ledger; 11 pointers resolve";
- `ledger.py add` of `final.add`: rows 1242 (section 2), 1243 and 1244 (section 12) for R-?1, R-?2, R-?3, their labels replaced in the apply file;
- `ledger-clarity/apply.py`: R-701 (1,107 characters), R-1089 (1,098), R-1171 (868);
- `record.py apply`: 21 lines, "F-387: merged into F-363", "F-398: merged into F-369"; FACTS then holds no pointer to either;
- `record.py split` of F-362 (its new entry F-423 in "The harness and the gate"; 205 citations kept) and F-416 (F-424; 265 kept), each from the first line of its files, with the dry run's every line `keep`;
- the 12 repoints of `final-repoint.md` in `sources.md`, `review-queue.md` and the orientation's `regression/key.md`; `ledger.py check`: 1,243 rows, 0 fail the template;
- step 7: `record.py set F-406`, its claim 7 cut from the line that stands (the old one, held), since comprises landed it in F-225; "nothing else owed yet".
- `record.py check --base HEAD`: "FACTS.md 339 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same as `main`'s; exit 0.
- `ledger.py landing-check HEAD`: "no finding"; exit 0.
- `check-index.sh` before and after: the same lists (it exits 1 on notes without a line, before and after).
- Run again on the applied tree, the script stops before writing and names every entry, row, new row and repoint changed since `832988d7c` (first run).

`apply.sh` is the README's steps 0 to 7 with R07's items 6 and 7: the guard of the comprises script, plus a check that F-225 still states F-406's claim 7; the split from each file's first line; step 7's cut of F-406's claim 7 by its words, old or new line; a report of each other line of "For the chunks that follow" that a landed chunk makes owed. Paths to commit: FACTS.md and FACTS-history.md, the ledger and its history, `review-queue.md`, `tools/orientation/regression/key.md`, `.claude/skills/fortress-repo/references/sources.md`, the chunk folder (without the logs and `*.done`) and this folder.

## The holds

- **F-23** (the judge's, confirmed): its final text's "so" in "`createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected" gives a cause that neither R-359 nor the report's D1 gives (gate 5). Keeps its old line; nothing stands twice. Queue item 1 of `queue.md`.
- **F-372** (gate 2, R07 item 5): its old line stays, with its R-990, R-732 and R-571 (fixed), "the batch's planner" and R-1037's scope as "self-typed and generic", where the row says generic; nothing stands twice; F-352's claim 8 is in F-391 either way.
- **F-406** (gate 2, R07 item 5): its old line stays, less its claim 7 (step 7), which F-225 states; nothing stands twice. The new line's corrected setter sentence ("the dotted call `c.t(v)`, which carries no arrow") and its fork pointer wait for the release.

## Decisions

- F-372 and F-406 held by R07's item 5 and FJ-integers' ruling on F-403 and F-411, though the test does not reach them; F-406's is arguable, since its new words keep "default" (the `FABLE` line).
- F-23's hold kept as the judge ruled.
- Step 7's cut of F-406's claim 7 made on the held old line, by R07's item 7 ("adjust by the judges' lines, not by holding"), as a separate `record.py set` after the apply.
- Gate 1 judged on the grades as given; the two old-copy losses are a gain of the new text (D) and a fact absent from both copies (A).
- F-391's "a worker's choice" for fork R1's default, F-39's "only test files" beside `Library/incomplete/`, and F-363's untested compiled `m[3,7]^2` carried, not held: a hold would bring back no better text, and no decision turns on them.

## For the applier and the coordinator

- The new numbers are taken at the apply: on the scratch copy at `84ced7dff`, F-423 and F-424 (the pilot took F-422), rows 1242 to 1244. `apply.sh` prints them.
- Owed later, by `judgement.md`'s "For the chunks that follow": F-414's claim 3 (runtime, F-117), F-416's claim 7 (overloading's new entry) and claim 8 (harness's new entry), F-181's claim 8 (runtime's new row), F-352's claim 8 (in F-391, not F-372, when runtime retires F-352), F-292's "(F-400)" for the checker's refusal, to F-88 (harness). F-403, held in integers, cites F-416 for the APPROX claim: repoint it when overloading lands.
- A later pass on F-368 and F-320: the compiled form of an array (`array1[\E, n\]()`; `array[\E\](n)` dies at load under the one library, R-1173) and walk's refusal of a local generic function (R-1020) are in neither copy (gate 1, grades section 4).
- For the coordinator: `sorting-map-2026-12-02/MAP.md:963` says that F-363's claim 9 has no row, where R-1114 holds it (grades, section 5); the skill lines of `concepts.md`, "For the skill writer" (`sources.md:1435`'s "walk still fails", `interpreter.md:34` on R-1024, `build-and-caches.md:13` on the rats folder).

## The measures

From the scratch copy at `84ced7dff`, against `main` there (FACTS as at `832988d7c` for this chunk's entries):

- FACTS: 434,351 bytes to 433,560 (−791); 434,204 characters to 433,411 (−793); 339 entries to 339 (two merged, two split off).
- Openings, `facts-extract.sh 'titles:'`: 59,405 bytes to 58,492 (−913); bold titles 57,097 characters to 56,179 (−918). The chunk's 28 written entries: openings 5,006 characters to 4,088.
- The chunk's 28 entries written: 37,606 characters to 36,813 (−2.1 %), F-23, F-372 and F-406 at their old lengths but for F-406's cut (1,842 to 1,692); with F-233 and F-389, 39,409 in 30 to 38,616 in 30.
- Claims: 245; 171 kept, 26 moved, 11 sent to a row, 4 kept for a receiver's chunk, 10 removed, 2 gone at the base, 21 held. From the giver F-352: 1 placed (F-391).
- Rows rewritten: 3 (R-701, R-1089, R-1171); rows added: 3 (R-?1 to R-?3).
- Entries over 600 characters: 307 to 308 in FACTS; in the chunk, 23 of 28 to 24 of 28 (F-23, F-414 and the two new entries under).
