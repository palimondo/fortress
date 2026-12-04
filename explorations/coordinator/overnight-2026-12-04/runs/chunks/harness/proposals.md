<!-- The writer's proposals for the re-sort's chunk "harness", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims that come in, the departures from the map, the sentences added with the decision that each changes, and the questions; each entry's whole new line is in clean.txt and in proposals.apply. -->

# Proposals for the chunk "harness"

Files:
- `proposals.apply`: 22 entry lines, 2 removals (F-112, F-162) and 1 new entry (F-?1).
- `proposals.rewrite`: R-18, R-122, R-440 and R-746.
- `proposals.add`: R-?1, F-17's defect.
- `repoint.md`, `concepts.md` and `clean.txt` (23 lines).

No `splits/`: F-104 gives its claim to F-98, an existing entry. Nothing was run; every settlement is a bounded read, most of them the assessment's.

The assessment keeps F-101, F-103, F-105 and F-165; they are not among this task's entries. F-107 stands as it is: the only rewrite the map asks is the cut of claim 7, and the rule keeps claim 7 (below), so F-107 has no line in `proposals.apply`.

Givers outside the chunk: F-9 (claims 6 and 7, to F-7) and F-416 (claim 8, to the new entry F-?1) keep their claims until this chunk lands; the applier then cuts them by the words quoted in `plan.md`, "Givers". F-416's claims 1 and 2 (the `dim`) do not come in (see F-182), so F-416 keeps them.

## F-7 (takes F-9's claims 6 and 7)

- Claims 1 to 5 stay.
- Incoming: "After the switch-over, P-12 has walk run the checker on the programs that it runs, and walk cannot do so as it stands: it turns the Scala checker off, the Java checker that it would run instead is gone, and walk has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)." F-9's claim 6 named no row; R-833's claim holds it, so it comes in as a pointer to R-833, not as a new row. `StaticChecker.java:228-229` is left to the row.
- The opening leads a reader there, since it names walk and the static type checker.

## F-17

- Claim 1 stays, and now says that the empty cache was seen once. A new row, R-?1 (`proposals.add`), holds the observation, the commands and its workaround. No row held it: R-757's trigger differs (a `compile` after a `typecheck` of the same file), and its mechanism would not let a rerun make the jars. The skill (`build-and-caches.md`) also says "Sometimes" a jar is missing after all five compiles exit 0.
- Claim 2, the rerun one at a time, goes to the row as its workaround, against the map, which keeps it as a requirement of the entry.
- Claims 3 and 4 stay.
- The row's status is CONTESTED: it was seen once, no later run of it is recorded, and its cause is not known, so neither NEGATIVE-VERIFIED nor NEGATIVE-BOUNDED fits.

## F-237

- Claims 1 to 5 and 7 to 9 stay.
- The opening names the compiled checker's `TypeWellFormedChecker` in place of "the well-formedness walk", since "walk" names the interpreter in this record.
- Added: "The place is the coordinator's choice, where the specification is silent (`coordinator/CLIMB-BATCH-16.md`, call 4)." It changes a decision: a worker who would move the report treats the place as a choice, not as a rule of the specification. R-720, which the choice settled, is FIXED, and no `deliberate` row holds it.
- Claim 3 is cut to a bare verdict with R-776; the example `next[\T\](next[\T\](x))` and "still" are left to the row.
- Claim 6 is removed, as the map says. The decision looked for was a worker who checks the library's well-formedness errors, and F-53 holds the distance's zero. No live line cites F-237 for it.

## F-98 (takes F-104's claim 1)

- Claims 1, 2, 4 and 5 stay, with the line numbers replaced by `generalTestFailed`.
- Claim 3 is settled as a limit, not a row. `generalTestFailed`'s Javadoc lists the forms that it looks for, and neither the specification nor the team's design asks the harness to refuse an unknown key.
- Incoming, F-104's claim 1: "The harness checks three streams of a command, its output, its error output and a thrown exception", now the opening. It is read in the same method. The opening widens to the check keys and the three streams, as the assessment requires, so a reader who looks for the streams is led here.

## F-99

- Claims 1 to 3 stay. Claim 4 is cut to the bare verdict "too small at four threads (R-640)". `TimingRungT` and its 8 of 12 runs are left to the row.

## F-100

- Claims 2, 3, 6 and 7 stay.
- Claim 1 is corrected, as are claims 4 and 5, from `build.xml` and the code. There are three folders, with `caches-one`. `cleanCache` stamps each folder again. `OneLibraryJUTest` and `NightlyCompilerJUTest`'s `main` reset too.
- Added: the deletion at the build's start by `checkCaches`, read in `build.xml` and `build-efficiency.md` section 2. It changes a decision: a worker who expects the caches to survive a build of unchanged sources in a tree with changed build output. Added also: "Evidence: read in `build.xml` ... and in the code", the kind of the entry's evidence.
- Claim 7's "empty" is made "as four zero bytes", as read in `RepoState.initRepoState`.
- Departure from the map: F-416's claim 8 (the parser folder's shutdown hook) does not come here. F-100's opening, the build's caches, would not lead a reader who looks for the parser folder to it. F-203's opening is about `env.sh`. So the claim gets the new entry F-?1, in "The harness and the gate", with F-416's test `RatsTempDirJUTest` and report copied. The new entry adds a pointer to F-203 for `env.sh`'s deletion rule, a decision on which folder a worker may delete.

## F-102

- Claims 1 and 3 to 5 stay. Claim 2's pointer F-29 (the load check of closed traits) is made F-383, which holds walk's `load_` keys and what counts as a refusal at load. The line numbers are replaced by `InterpreterTest`'s constructor and `SourceFileTest`'s branch.

## F-104 (gives claim 1 to F-98)

- Claims 2 to 5 stay. Claim 1 moves to F-98. The opening now says "the exception stream beside output and error output", so the entry reads alone without the moved sentence. Its report pointer serves claims 2 to 5 and is not copied.

## F-107 (stands as it is)

- Claim 7 is kept, against the map's cut: it is the entry's only observed support for claim 1, and the entry labels it "Evidence: observed". `resort.md` keeps a history claim that serves as evidence.

## F-112, removed

- Claims 1 to 4 and 6 are removed. The decision looked for was a worker who cites the specification in a test, or renames a cited section. That worker decides by the skill (`tests-writing.md`, "Names, comments, citations"; `specification.md` for the renamed section), which every worker loads.
- Claim 3 is a rule of the coordinator's rung manual, not of the curator (`fortress-repo/references/sources.md:161`).
- Claim 5 (the strip, `dc0eee2fe`) is history, and it goes to `sources.md:161` in place of the title (`repoint.md`).
- The two skill-source lines that cite F-112 by title are in `repoint.md`.

## F-113

- Claims 1, 2 and 4 stay. Claim 3 is now marked as inferred. The cited report section records only a run with the variable set, and the message is R-757's for a jar missing from a run step's class path. One compiled `.test` run without `FORTRESS_CACHES` would confirm it; that is not needed to keep the claim.

## F-203

- Claims 1 to 6 stay. Line numbers are cut, and the `suite-compiled/run.sh` pointer says what the script does.

## F-234 (kept, against the map's removal)

- Claims 1 to 5 stay. P-150 gives F-234 as its ground, and review-queue item 249 cites it. A coordinator who weighs a resident compiler again decides by this measurement, so the removal test keeps it.
- The opening's examples move into the body, and its two claims become one: the cost of the fresh JVM against a resident compiler.

## F-283

- Claims 1 to 3 and 6 stay. Claim 2's line numbers are replaced by the three files' names. Claim 4 is cut to the verdict, with R-986's cause left to the row. Claim 5's "still" is cut.

## F-383

- Claims 1 to 7 stay. The opening states claims 1, 3 and 5, as `plan.md` gives the title: a static error after the parse and a failure in a top-level initializer both count as a refusal at load. The example and the syntax check's 'Failed after load' (R-1160's defect) move into the body.
- Claim 4, R-1160's workaround (`XXXObjectMethodAfterObjectExpr.test`), becomes "a compiled test asserts such a refusal (R-1160)". This goes against the map, which keeps the workaround as a requirement; the row holds the test.
- The line number is replaced by the function `fail`.

## F-404

- Claims 1 to 4 stay. `seed-worktree.sh:20` cites claim 3, which stays. The opening's limit moves into the body. The line numbers are replaced by the macro `implementationFingerprint`, the comment "The caches and the implementation" and the script's name.

## F-239

- Claims 1 to 8 stay. Claim 6 is marked by its `deliberate` row (R-746) as the coordinator's choice; climb batch 16's call 6 is history. The team's tests remain as evidence of the team's intent. `if.tex:54` is replaced by "If Expressions".

## F-162, removed

- Claims 1 to 5 are removed. The decision looked for was a worker who decides what to cite for a library edit. The skill's `specification.md` holds the rule (the listings are generated from the `.fsi` files and are not in the tree, so cite the `.fsi` file).
- `fortress-repo/references/sources.md:401` cites F-162 by title; it is repointed to its two tree sources (`repoint.md`).
- The subject "the specification: the generated api listings" then lives in the skill alone.

## F-163

- Claims 1 to 9 stay. The opening states the two copies in one sentence, and the 1.0 PDF moves into the body.

## F-166 (kept, against the map's removal)

- Claims 1 to 4, 6 and 7 stay. P-25 gives F-166 as its ground, and F-163 and F-271 point to it. A worker decides by claims 3 and 4 where to look on a topic.
- Claim 5, P-25's ruling, is cut to "P-25 rules which text governs".
- The opening's examples move into the body.

## F-169

- Claims 1 to 7 stay. The opening's second half was said again by claim 5, and is now said once, in the body. The line numbers of the two `literals.tex` are replaced by their section, "Literals".

## F-319

- Claims 1 to 5, 7, 9 and 10 stay. Claim 6 is cut to the bare verdict with R-440.
- Claim 8's "(climb batch 26's rung S)" is cut. Its condition stays: the revision left the restart as the team wrote it.
- Claim 9 is settled: no `.test` is needed beside the walk test.
- P-159 gets a few words.

## F-371

- Claims 1 to 8 stay. The opening keeps claim 1; claim 2 is the body's first sentence.

## F-182

- Claims 1, 2, 3 and 5 stay, and the route replaces the line numbers.
- Claims 1 and 3 named no row; they are R-18, R-121 and R-122 (assessment). The messages, and the forms inside an object, are left to the rows.
- Claim 4 is made more exact: R-18 itself records walk, `typecheck` and `compile` on the alias.
- R-120 is POSITIVE-VERIFIED, a measurement. The entry keeps its property with R-120 as its evidence. The coordinator should close R-120 as a row.
- F-416's claims 1 and 2 (the `dim`) do not come in. Walk accepts a `dim`, and only the compiled checker refuses it (R-26), where F-182's three forms stop both paths in the index builder. F-182's opening could cover a `dim` only by holding a second claim. F-416 keeps them, as `plan.md` allows.

## F-185

- Claims 1 to 3, 5 and 6 stay.
- Claim 4 named the wrong file. The commented-out multi-threaded check is in `TestTask.java` (the `TestTask2.forkJoin(tasks)` call and its assert), which `TransactionJUTest.testReadSet` runs. It has been commented out since the team's commit `5a68404fd`, with no comment of the team's. Neither the specification nor a design of the team's asks for that test, so it is a limit kept in the entry, not a row.

## Rows

- `proposals.rewrite`: R-18 cuts "F-182 holds it."; R-122 cuts "(F-182)"; R-440 cuts "(F-319)"; R-746 cuts "(F-239)". Nothing else changes. Each is within 1,200 characters, and R-440's notes are at 613.
- `proposals.add`: R-?1, F-17's empty bytecode cache, in "14. Contracts, tests and tools", with R-757 as a sibling. Row: 923 characters; notes 639; claim 201.
- For the coordinator to close: R-120 (POSITIVE-VERIFIED, a measurement; F-182 keeps it as evidence).

## The fix round, from `check.md`

Each point of `check.md` is fixed, with the wording that it proposes unless this list says otherwise.

- F-7: "by reading" restored to R-833's sentence; the Java checker's sentence now says that walk turns the Scala checker off; "on its own programs" made "on the programs that it runs".
- F-17: the opening says "with no jar". R-?1's notes say "no later run of it is recorded" in place of "not reproduced since", and its claim says "with no jar".
- F-237: R-776 is marked as a gap, with what the row holds; the bound is a static parameter's of the callee's result type; the nested-call test "asserts today's single error".
- F-98: "A `run` step with no `run_out_*` key".
- F-99: R-640's verdict bounded to a deep recursion whose operands fork.
- F-100: the opening now agrees with `checkCaches` (sources or implementation changed); `cleanCache` stamps only when the tree holds a successful build; `global.map` only in a folder that a compiled run has used; no `fortress` command checks the caches; the run of `build-efficiency.md` section 2 named as evidence.
- F-113: the opening names the folder that `-Dfortress.caches` names; the tree's classes serve the run step only when the two builds differ in the checker alone.
- F-234: "1.8 % of that time".
- F-283: P-79 and the skill's "Outside the gate" are pointers, with no restated rule; R-986's pointer says "run it again".
- F-383: the opening widened to claims 1, 3 and 5 (rule); R-1160 marked as a defect, with "no plain walk test can assert such a refusal"; "plain initializer" made "a top-level initializer that throws it directly, not from a `do` block"; "section 1.8" made "section 1, item 8".
- F-404: the macro `implementationFingerprint` and the comment "The caches and the implementation"; "made before that target".
- F-239: "an `if` clause that binds no name", with a sentence that it is not the generator form. Added: "The compiled checker refuses such a clause on a value that is not a `Boolean`." It changes a decision: a worker who writes a test for both paths. Its source is `CLIMB-BATCH-16.md`, call 6, "the checker refuses the rest". The check proposed "refuses such a clause", which is broader than the source; I bounded it.
- F-163: "the release of 2008".
- F-166: "P-25 rules which text governs, `covariant` included".
- F-169: "its numbers `n`, `r` and `v`" in place of "its four numbers" (P-174).
- F-319: "the compiled path's library has no `QQ`" (R-440's notes).
- F-371: R-405's pointer gets its words: "an untyped parameter that no exported api types".
- F-182: "At top level" restored; "an internal error" named; the rows' sentence says that a `test` declaration inside an object does not parse (R-121).
- F-185: added the limit that the gate's step 7 runs `tests/` on the compiled path by each program's own verdict (F-97); the count named by its file and "not repeated".
- F-?1: `SIGKILL`, which `timeout -k` sends once its grace period ends; `env.sh` deletes only in `/tmp`.
- F-112: `repoint.md` now lists `sources.md:241` and `:483`, and `:238` takes the two tree sources in place of the FACTS title. `lists65.py` and `lists7b.py` also quote F-162's title, but they are the manifests of finished plans, so they keep their citation.
- `concepts.md`: added the coordinator and its choice, the ledger's kinds, the compiled `XXX` test of a refusal, the index builder and `local_repository`. The row template lists `deliberate` but defines no kind, so the concept's definition is left to the coordinator.

## Questions for the curator

None that blocks the chunk. Open, not blocking:
- F-113's failure message was not seen by its source.
- R-?1's status (CONTESTED) is the writer's pick for a defect seen once, with no later run recorded.
