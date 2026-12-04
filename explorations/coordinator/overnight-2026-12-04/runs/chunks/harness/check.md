<!-- The checker's report on the re-sort's chunk "harness", 2026-12-04: each rewritten entry against its old line, its sources and the cold reader's answers, by fidelity, comprehension, coverage, rule and what the text adds, with each failure classed and a fix proposed. -->

# Check of the chunk "harness"

Kind: facts, re-sort mode (`plan.md` is in the folder). Entries: F-7, F-17, F-237, F-98, F-99, F-100, F-102, F-104, F-107, F-112, F-113, F-203, F-234, F-283, F-383, F-404, F-239, F-162, F-163, F-166, F-169, F-319, F-371, F-182, F-185, and the new F-?1. Base: `main` at `54cd5a759` (FACTS, POSITIONS and the ledger equal to `b621bf97a`). Nothing was run but reads, greps and character counts.

Sources read: `plan.md` (each entry's claims), `assessment.md`, `proposals.*`, `repoint.md`, `concepts.md`, `cold-read.md`; FACTS, the rows R-18, R-26, R-120, R-121, R-122, R-405, R-440, R-640, R-702, R-720, R-746, R-757, R-776, R-817, R-833, R-986, R-1160; P-12, P-25, P-79, P-174; `build.xml` (`cleanCache`, the comment "The caches and the implementation", `stampCache`, `checkCaches`, `implementationFingerprint`); `FileTests.java` (`generalTestFailed`, `InterpreterTest`); `Shell.resetRepository` and its four callers; `RepoState.initRepoState`; `RatsUtil.getTempDir`; `IndexBuilder.scala`; `TestTask.java`; `bin/run_classpath`; `explorations/experiment/env.sh`; `coordinator/CLIMB-BATCH-16.md` (calls 4 and 6); `PLAN.md:497-498`; the report sections that the entries cite; the skill's `tests-writing.md`, `build-and-caches.md`, `worktrees.md`, `tests-running.md`, `specification.md`, `records.md`, `sources.md`.

## Summary

- Rows: the four rewrites cut only the entry numbers and keep every limit (R-18 907 bytes, notes 560; R-122 901, 691; R-440 1,135, 611; R-746 998, 563). R-?1 is within its limits (923; claim 199; notes 637) but says one thing that no source holds (F-17 below).
- Coverage: one failure. F-112's removal leaves two live lines of the skill's `sources.md` that cite it by title, which `repoint.md` does not list (F-112 below).
- Fidelity: F-100's opening now contradicts its own new body; F-99's verdict on R-640 is broader than the row; F-404 names the wrong macro; F-182 lost the condition "at top level"; F-7 lost "by reading"; F-237 lost the mark that R-776 is a defect; F-383 lost "no plain walk test can assert it". Each has a proposed wording.
- Concepts the reader lacked, which `concepts.md` does not list: the coordinator and a choice of the coordinator; the ledger kind `deliberate`; the compiled `XXX` test of a refusal; the index builder as a phase that walk runs; `local_repository`.
- The labels `R-?1` and `F-?1` are no failure: the coordinator puts in their numbers when the chunk is applied (`resort.md`, "The writer's files").

## The entries

### F-7

- Coverage: claims 1 to 5 stay. F-9's claims 6 and 7 come in as one sentence with R-833. R-833's claim holds both (verified).
- Fidelity: "walk has no case for the `CoercionInvocation` nodes that the checker inserts (R-833)." F-9's claim 7 reads "... that the checker inserts, by reading (R-833)". The new sentence drops "by reading", the kind of its evidence, so it reads as observed. R-833's notes: "By reading; not run." Class: wording. Proposed: "... that the checker inserts, by reading (R-833)."
- Comprehension: the reader could not see why "the Java checker is gone" stops walk, since the checker that P-12 means is the Scala one. F-9's words, which the sentence shortened, were "it runs with type checking and the Scala checker off, the Java checker is gone". R-833's notes give the route: walk calls `setScala(false)`, and with type checking on and Scala off, `StaticChecker.checkCompilationUnit` throws 'The Java version of the type checker is gone now.' The writer dropped "the Scala checker off" as held by "Walk switches the checker off", but that sentence is about type checking, not the choice of Scala. Class: wording. Proposed: "... and walk cannot do so as it stands: it turns the Scala checker off, the Java checker that it would run instead is gone, and walk has no case for ...".
- Comprehension: "on its own programs" read two ways. P-12: "walk runs the compiled type checker on its programs". Class: wording. Proposed: "on the programs that it runs".
- What the text adds: 818 to 1,044 characters, the one incoming sentence. A worker who plans P-12's step decides by it. Passes.

### F-17

- Coverage: claims 1, 3, 4 stay. Claim 2 ("Running the same commands again, one at a time, made the jars") is the new row's workaround: "Workaround: run the same commands again, one at a time, and check the five jars". Held.
- Fidelity of the entry: holds. "It was seen once" is what `perf-probes/boxing/REPORT.md` section 1 records ("the first pass reported `exit=0` for every step and left `default_repository/caches/bytecode_cache/` **empty** — no jars at all"); the skill's "Sometimes" (`build-and-caches.md:93`) derives from the same report (`sources.md:58`).
- Fidelity of R-?1: its notes say "Seen once, on 2026-09-15, and not reproduced since". No source records an attempt to reproduce it: the report records one pass; R-757's probe Y is another trigger (the analysis already cached), and the writer itself says R-757's mechanism would not let a rerun make the jars. "Not reproduced since" lets a reader conclude that runs tried and failed to show it. Class: uncertain fidelity, settled by those reads. Proposed notes: "Seen once, on 2026-09-15; no later run of it is recorded; the cause is not known." The CONTESTED status stands on "seen once, cause not known", which the notes give.
- Comprehension: "leave the bytecode cache without jars" read as "none" or "some missing". The source says no jar at all. Class: wording. Proposed opening: "... can all report exit 0 and leave the bytecode cache with no jar." (The skill's own "a jar is missing" is wider; the entry keeps to its source.)
- What the text adds: 343 to 376. "It was seen once" states the evidence and its bound (a part of the shape). Passes.

### F-237

- Coverage: claims 1, 2, 4, 5, 7, 8, 9 stay; claim 3 is cut to a verdict with R-776; claim 6 is removed. Claim 6's removal holds: its value is F-53's, and no live line cites F-237 for it (`PLAN.md:498` and `tools/plan-consolidate/brief-C.md:23` cite the place).
- Fidelity, the added sentence: "The place is the coordinator's choice, where the specification is silent (`coordinator/CLIMB-BATCH-16.md`, call 4)." Call 4: "R-720: a static argument that breaks the callee's bound is reported at the call (rung K). The specification is silent on where". Holds.
- Fidelity: "Of two nested calls of one callee at static arguments that print alike, only the inner call is reported (R-776)." The old text said "One known gap, still open (R-776)". The new verdict no longer says it is a defect, so "`XXXStaticArgBoundNestedCall`, which pins R-776's single error" reads as the wanted behaviour or as a defect: the reader could not tell. R-776 is NEGATIVE-VERIFIED, an implementation gap. Class: wording. Proposed: "A gap: of two nested calls of one callee at static arguments that print alike, only the inner call is reported (R-776: the outer call goes unreported; the program is still refused)." And at the test: "`XXXStaticArgBoundNestedCall`, which asserts today's single error (R-776)".
- Comprehension: "breaks the bound of the callee's result type" read two ways. The test `XXXStaticArgBoundAtCall.fss` settles it: `vec[\T extends K\](): V[\T\]` with `trait V[\T extends K\]`, called `vec[\T\]()` with an unbounded `T`, the error 'Ill-formed type: V[\T\] The static argument T does not satisfy the corresponding bound K.' Class: wording. Proposed: "a call whose static argument breaks the bound of a static parameter of the callee's result type".
- Comprehension: the six gating tests are `XXX`-named, and the skill's term "`XXX` test" ("asserts the answer that the specification gives, and fails today", `tests-writing.md:12`) does not cover a compiled test of a refusal that is the correct answer. Class: concept, the compiled `XXX` test of a refusal. Define it in the area part on tests (`tests-writing.md`, the term "`XXX` test"): in a compiled folder, a refusal that is the correct answer is asserted by an `XXX` compile test, green while the compile refuses as its keys expect (F-383 states it).
- Comprehension: "the coordinator's choice": concept (below, F-239).
- What the text adds: 1,775 to 1,668. The added sentence marks a choice (a part of the shape) and changes a decision: a worker who would move the report treats the place as a choice. Passes.

### F-98

- Coverage: claims 1 to 5 stay; F-104's claim 1 comes in as the opening. Each holds by reading `FileTests.generalTestFailed` (its three-stream overload and its per-stream overload, with the `pass`/`PASS` default). Claim 3 as a limit holds (the method's Javadoc lists what it "Looks for").
- Rule: the opening names the check keys and the three streams, so a reader who looks for the streams is led here. Passes.
- Comprehension: "A `run_out` with no check" read two ways (the reader's reading agrees with the code: no `run_out_*` key on the `run` step). Class: wording. Proposed: "A `run` step with no `run_out_*` key falls to the default: the output contains `pass` or `PASS`."
- What the text adds: 498 to 661, the incoming claim. Passes.

### F-99

- Coverage: claims 1 to 3 stay; claim 4 is cut to the verdict with R-640.
- Fidelity: "a compiled test's run step (`bin/run`) gives its threads the JVM's default 1 MB stacks, too small at four threads (R-640)." R-640's claim is narrower: "a 1,000-deep recursion whose operands are forked ... overflows a worker thread's stack in 8 of 12 runs under the JVM's default 1 MB thread stacks; at one thread, or with `-Xss64m`, 12 of 12 pass". The verdict now says 1 MB stacks are too small at four threads for any program. Class: wording. Proposed: "... the JVM's default 1 MB stacks, too small at four threads for a deep recursion whose operands fork (R-640)."
- Comprehension: matches. The reader's note on `testSpecData` is a question the opening's "for the two suites" already bounds. No failure.
- What the text adds: 779 to 730; nothing added.

### F-100

- Coverage: claims 1 to 7 stay; 1, 4, 5 corrected; the start-of-build deletion added. F-416's claim 8 goes to F-?1 (below).
- Fixes checked against `build.xml` and the code: three folders (`cache0`, `cache1`, `cacheOne`); `checkCaches` deletes unless `sources.unchanged` (the sources' fingerprint and the build directory as the last successful build left them) and the folder's stamp is that build's; `stampCache` keeps on an equal stamp, else deletes and starts again; `cleanCache` deletes three and stamps each again; `OneLibraryJUTest` calls `resetRepository` under the switch, `NightlyCompilerJUTest.main` always; `RepoState.initRepoState` writes four zero bytes. Each holds.
- Fidelity, the opening: "`ant compileAll` keeps the caches folders while the implementation is unchanged, and deletes them when it changed." The body now says that `checkCaches` deletes them at the start when the sources or the build directory changed, whatever the implementation. `build.xml`'s comment: "When it [the sources' SHA-1] differs at the start of compileAll ... the caches are deleted before anything compiles"; `build-efficiency.md` section 2: "the sources stamp can only delete; whether they are kept rests on the build stamp". So an edit of a source that leaves the implementation byte for byte the same still deletes the caches, which the opening denies. The reader found the contradiction. Class: wording. Proposed opening: "`ant compileAll` deletes the caches folders when the sources or the implementation changed since the last successful build, and keeps them otherwise."
- Fidelity: "`ant cleanCache` ... stamps each again with the built implementation's stamp" drops a condition: `cleanCache` stamps only `if:set="cleanCache.stamp"`, when `${build}/implementation.stamp` exists (after `ant clean` or `cleanScala` it does not). Class: wording. Proposed: "... and, when the tree holds a successful build, stamps each again with its stamp, so that ...".
- Fidelity: "each with the linker's untracked `global.map`". The linker writes `global.map` in the caches folder that a run uses; the main tree has none in `local_repository/caches`, which does not exist there. Class: wording. Proposed: "The folders are ..., with the linker's untracked `global.map` in each that a compiled run has used."
- Fidelity, the added evidence sentence: "Evidence: read in `build.xml` ... and in the code." Claim 6 was shown by a run, not read: `build-efficiency.md` section 2, "A run shows it: ... `fortress compile compiler_tests/Compiled10.fss` (exit 0): the five jars were still there". Claim 3 comes from the skill. Class: uncertain fidelity, settled by that section. Proposed: "Evidence: read in `build.xml` (...) and in the code; that a compile after a rebuild leaves the jars was run (`build-efficiency.md` section 2)."
- Comprehension: "A `fortress compile` after a rebuild of the compiler does not clear them" read as a special case. The source corrects an old belief that it does. Class: wording. Proposed: "No `fortress` command checks the caches against the implementation: a `fortress compile` after a rebuild of the compiler clears nothing (`bin/fortress`, `bin/fortress_classpath` and `bin/run` check nothing)."
- Comprehension: `local_repository/caches` unknown to the reader. Class: concept, `local_repository` (the folder of a local configuration that `fortress.repository.path` reads before `default_repository`; absent in this tree; the build still manages its caches folder). Define it in `build-and-caches.md`, "The caches", where the false "both folders" is (`concepts.md` already lists that sentence for the skill writer).
- What the text adds: 1,059 to 1,731. The start deletion changes a decision (a worker who edits a source expects the caches kept); the corrections fix false claims; the evidence sentence is a part of the shape. Each passes, the evidence sentence once corrected.

### F-102

- Coverage: claims 1 to 5 stay. The pointer F-29 to F-383 holds (F-383 holds the `load_` keys). `InterpreterTest`'s constructor (`s.startsWith("XXX")`) and `SourceFileTest`'s branch ("Saw expected failure", "Missing expected failure") checked.
- Comprehension: matches. The reader's doubt on "needs no new api folder" did not change its reading. Pass.

### F-104

- Coverage: claim 1 moved to F-98, at F-98's opening; claims 2 to 5 stay. No live line cites F-104 for the three streams.
- Comprehension: matches. Pass.

### F-107

- Stands as it is. Claim 7 kept against the map's cut: it is the entry's only observed support for claim 1, labelled "Evidence: observed" (`resort.md`: history that a decision needs as evidence stays). Pass.

### F-112 (removed)

- Removal test: holds. A worker who cites the specification in a test, or renames a cited section, decides by `tests-writing.md:139` and `specification.md:62`, both read. Claim 3 is the coordinator's manual's rule (`sources.md:161`), not the curator's.
- Coverage: two more live lines of the skill cite F-112 by title, and `repoint.md` does not list them:
  - `.claude/skills/fortress-repo/references/sources.md:241`: "- Citing: FACTS "The test corpora cite ..."; the manual "Shared prefix"."
  - `.claude/skills/fortress-repo/references/sources.md:483`: "... the test corpora cite by section, never by line (FACTS). The skill's rule is for tests."
  Class: coverage. Add both to `repoint.md`: :241 to the one-time strip, commit `dc0eee2fe`, as for :161; :483's "(FACTS)" to the same commit, or cut.
- Rule, the repoint of :238: "Cut the FACTS citation" leaves "apis/*.tex circular: (the generated-file note)" with no source. Class: rule. Proposed: replace the citation with the tree sources that :401 keeps, `Specification/library/default-libraries.tex:27,39` and `Specification/fortress/build.xml:42`.

### F-113

- Coverage: claims 1 to 4 stay; claim 3 marked as inferred. The mark holds: section 4 of `rung-return-type-rule/REPORT.md` records only the run "with `FORTRESS_CACHES` pointing at the base's caches".
- Comprehension: "point `FORTRESS_CACHES` at that build's caches" read as the other build's own `default_repository/caches` or the folder that `-Dfortress.caches` names. The skill (`worktrees.md`): "If you compose a harness run by hand with `-Dfortress.caches=<folder>`, set `FORTRESS_CACHES` to the same folder." Class: wording. Proposed opening: "A harness run against another build's classes must set `FORTRESS_CACHES` to the folder that it names with `-Dfortress.caches`."
- Fidelity: "The run step runs no checker code, so the tree's own classes serve it." The source's run differed from the tree in three Scala files of the checker ("`811053f15`'s three Scala files built into a copy of the build"); the sentence holds under that condition, and the reader asked whether it holds for a change of the runtime or the code generator. Class: uncertain fidelity, settled by that section. Proposed: "When the two builds differ only in the checker, the tree's own classes serve the run step, which runs no checker code."
- What the text adds: 508 to 754: the route (`bin/run_classpath`) and the kind of the message's evidence. Passes.

### F-203

- Coverage: claims 1 to 6 stay; `suite-compiled/run.sh` does rewrite the copies' `source` line (its `sed` at the old `:56`).
- Comprehension: matches. The reader's two notes are inferences the entry leaves to the reader (a worktree's run of `microgpt-phase.sh` runs the main tree's code, by claim 1), not misreadings. Pass.

### F-234 (kept against the map)

- Keeping holds: P-150 gives F-234 as its ground; review-queue item 249 cites it.
- Comprehension: "at most 1.8 %" of what. `fresh-jvm-commands.md`: "at most 1.8 % of the agents' lifetime". The reader guessed right. Class: wording (minor). Proposed: "would save at most 1.8 % of that time".
- What the text adds: 1,221 to 1,234: the opening's list moved into the body. Passes.

### F-283

- Coverage: claims 1 to 6 stay; R-986's cause left to the row (held); the three files checked in `FileTests` (`tennis050307`, `tennis051707`, `tennisGames`).
- Comprehension: "a batch that changes walk or its library runs them again (P-79)". The skill's rule is wider (`tests-running.md`, "Outside the gate": walk, the parser, a shared phase, a named native helper, or the interpreter's library); the reader could not tell whether the entry narrows it. The sentence restates P-79 and the skill loosely. Class: wording. Proposed: "The demos run in no suite; P-79 keeps them running, and the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver."
- Comprehension: what to do on a stop of `Generator2Demo`. R-986's workaround: "run it again". Class: wording. Proposed: "... is not a regression (R-986: the cause; run it again)."

### F-383

- Coverage: claims 1 to 7 stay, claim 4 as the verdict with R-1160, whose claim holds "so no plain walk test can assert such a refusal" and whose notes hold the test.
- Fidelity: "so the harness reports it as 'Failed after load', and a compiled test asserts such a refusal (R-1160)." The verdict no longer says that this is a defect or that a plain walk test cannot assert the refusal; the reader could not tell whether a worker must use a compiled test. R-1160 is NEGATIVE-VERIFIED, `packaging (tests)`. Class: wording. Proposed: "... so the harness reports it as 'Failed after load', a defect: no plain walk test can assert such a refusal, and a compiled test asserts it instead (R-1160)."
- Rule, the opening: it states claim 1 only. `plan.md` gives the title as claims 1, 3 and 5; a reader who looks for how a library `fail` is asserted under walk (`FailCalled`) is not led here. Class: rule. Proposed: "Walk's harness counts as a refusal at load a static error that a phase after the parse raises before the run, and a failure while a top-level variable is initialised, so a walk `.test` asserts either with its `load_` keys." (`tests-writing.md:45` states both.)
- Comprehension: "from a plain top-level initializer" read two ways. Its source, `rung-library-arrays-strings/REPORT.md` section 1, item 8, contrasts "throws a new `FailCalled` from a plain initializer" with `stopped = do a[5] := "y" end`, red in 6 of 8 runs since its `FailCalled` "most often carried another stack". Class: uncertain fidelity, settled so far as that item goes: "plain" qualifies the initializer. Proposed: "from a top-level initializer that throws it directly, not from a `do` block".
- Rule: "`compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8": the report has no section 1.8 (`facts-extract.sh` finds none); the passage is section 1, item 8. Proposed: "section 1, item 8".

### F-404

- Coverage: claims 1 to 4 stay; `seed-worktree.sh:20` cites claim 3, which stays.
- Fidelity: "The implementation's stamp covers `build-one` (`build.xml`, the macro `fingerprint`)." `fingerprint` is the generic macro; `build-one` is in `implementationFingerprint` (`<include name="${PF}/build-one/**"/>`), which the old `:469-470` cited, and the old `:400-402` was the comment "The caches and the implementation" ("every file of ${build}, ${buildOne}, ..."). Class: wording. Proposed: "(`build.xml`, the macro `implementationFingerprint` and the comment "The caches and the implementation")".
- Comprehension: "a compiled run under `FORTRESS_LIBRARY=one` before it stops" read two ways. The source (`rung-boolean-equivalence/REPORT.md`, "Defects, and their homes"): "a by-hand compiled run under the one library fails in a seeded worktree until an `ant` target builds it". Class: wording. Proposed: "and a compiled run under `FORTRESS_LIBRARY=one` made before that target stops, '...'".

### F-239

- Coverage: claims 1 to 8 stay; the choice marked by R-746, class `deliberate (walk)`, and by "the coordinator's choice". `CLIMB-BATCH-16.md` call 6 holds it. Fidelity holds.
- Comprehension: "the coordinator's choice" (also F-237): the reader could not tell whether it binds a worker. Class: concept, the coordinator and a choice of the coordinator or a worker. Define it in the `fortress-repo` core, beside the curator: the session that briefs the workers and keeps the record; a choice that it or a worker landed without the curator's word is a fact of the tree in FACTS, not a decision of the curator (`coordinator` skill, `references/record.md`, "POSITIONS holds only the curator's decisions ..."). `concepts.md` does not list it.
- Comprehension: "class `deliberate`". The skill gives a class as "a kind and an area" and lists no kinds (`records.md`, "The gap ledger"). Class: concept, the ledger's kinds, `deliberate` among them. Define it in the core's records part (`records.md`, "The gap ledger"), from the row template.
- Comprehension: "an `if` clause without a binding". The `if` chapter: "If the generator clause is a generator binding, ... Otherwise, the generator clause must be an expression of type Boolean." Class: concept; it belongs to this entry alone. Proposed: "an `if` clause that binds no name (not the generator form `if x <- e then`)".
- Comprehension: the reader could not tell what the compiled path does. `CLIMB-BATCH-16.md` call 6: "the checker refuses the rest"; `PLAN.md:497`: "the compiled checker refuses one". Not a failure of the rewrite; a limit that would serve a worker writing for both paths: "The compiled checker refuses such a clause."

### F-162 (removed)

- Removal test: holds. `specification.md:13` holds claims 1, 3 and 4; claim 2's quotation is evidence that the listings are generated, which the skill's sources give by `default-libraries.tex:27,39` and `fortress/build.xml:42`. `sources.md:401` is in `repoint.md`. Pass.

### F-163

- Coverage: claims 1 to 9 stay; the opening rejoined. Fidelity holds ("the one to search and change" becomes "the copy ... that the revival searches and changes").
- Comprehension: "Only the frozen copy's `fortress.1.0.pdf` is the 1.0 text" left the reader unsure which to cite. `reviews/spec-change-form.md`: the 1.0 release PDF was "first committed in `403afbe0b`, 2008-03-31", before the Working Draft of 2011. Class: wording (minor). Proposed: "Only the frozen copy's `fortress.1.0.pdf`, the release of 2008, is the 1.0 text."

### F-166 (kept against the map)

- Keeping holds: P-25 gives F-166 as its ground; F-163 and F-271 point to it. Claim 5 cut to a pointer: holds.
- Comprehension: "adds `covariant`": the reader could not tell whether it applies. P-25: "a `covariant` modifier for a trait's static parameters, which neither path implements and which is future work". The pointer's few words do not say that P-25 covers it. Class: wording. Proposed: "P-25 rules which text governs, `covariant` included."

### F-169

- Coverage: claims 1 to 7 stay; the restated half said once. Sections: the frozen `literals.tex` lines lie in `\section{Literals}` before `\subsection{Pi}`; the revised lines are a `revival-numerals` callout. Holds.
- Fidelity (old and new alike): "gives an integer numeral the Working Draft's `NaturalNumeral[\n, r, v\]`, its four numbers as static arguments (P-174)". P-174: "The four numbers are the digit count `n`, the digits after the radix point `m`, the radix `r` and the digits read as one integer in that radix `v`"; `NaturalNumeral` takes three of them. The reader caught it. Class: uncertain fidelity, settled by P-174 and `revival-changes.md`, "A numeral converts where it stands". Proposed: "..., its numbers `n`, `r` and `v` as static arguments (P-174)".

### F-319

- Coverage: claims 1 to 10 stay; claim 6 a verdict with R-440; claim 8's history cut. Holds.
- Comprehension: the compiled path at 0/0. R-440's notes: "The prelude has no `QQ`." Class: wording (minor). Proposed: "Walk departs at 0/0 against itself (R-440); the compiled path's library has no `QQ`."

### F-371

- Coverage: claims 1 to 8 stay; the opening's second claim moved into the body. Holds.
- Rule: "So R-405's gap, and a parameter whose type only its uses could give, ..." The pointer carries no words on what R-405 holds; the reader had to guess. R-405's claim: "a function's or method's untyped value parameter that no exported api types is refused on the compiled path ..., and under walk fails when its method implements an abstract declaration". Class: rule. Proposed: "So R-405's gap, an untyped parameter that no exported api types, and a parameter whose type only its uses could give, ...".

### F-182

- Coverage: claims 1 to 5 stay; claims 1 and 3 point to R-18, R-121, R-122; R-120 kept as evidence. The match in `IndexBuilder.scala` checked (`case d:TypeAlias`, `TestDecl`, `PropertyDecl`, each `bug("Not yet implemented: " + d)`).
- Fidelity: the old body said "At top level, each stops its component ...". The new body drops "at top level", so the opening's "in the index builder" now reaches the forms inside an object, where R-121 holds "As an object member it does not even parse: `Syntax Error` at the `[`". The route is the entry's own claim and keeps its condition (`resort.md`, "Defects and ledger rows"). Class: wording. Proposed: "At top level, `IndexBuilder`'s match on a declaration answers ...", and in the rows' sentence: "the forms inside an object among them (inside an object, a `test` declaration does not parse)".
- Comprehension: "refuse" read as an orderly error or a crash. The route is `bug(...)`, an internal error. Class: wording (minor). Proposed: "... with an internal error, `bug("Not yet implemented: " + d)`".
- Comprehension: the reader saw F-7 ("walk switches the checker off") and F-182 (walk runs `IndexBuilder`, in the `typechecker` package) as in tension. Class: concept, the index builder: a phase of the compiled checker's package that builds a component's index of declarations and that walk runs too (R-122: "walk, which runs the checker's index builder"). Define it in the `fortress-repo` core, "The phases".

### F-185

- Coverage: claims 1 to 6 stay; claim 4 corrected. `TestTask.java:43-44` hold the two commented lines; the file's only commit is the team's `5a68404fd` (2012); `TransactionJUTest.testReadSet` runs `TestTask`. Holds; a limit, not a row, as the assessment settles.
- Comprehension: "no test compares the two paths on one program" led the reader to think that nothing runs walk's programs compiled. F-97: "The gate's step 7 runs the interpreter's suite on the compiled path, each program judged by its own verdict, never against an earlier run". Class: wording (a limit). Proposed: "The gate's step 7 runs the programs of `tests/` on the compiled path too, each by its own verdict, not against walk's (F-97)."
- Comprehension: "By the map's one count". Class: wording (minor). Proposed: "By one count in `coordinator/map/test-coverage.md`, not repeated, ...".
- What the text adds: 592 to 711, the correction. Passes.

### F-?1 (new, from F-416's claim 8)

- Coverage: F-416's claim 8 with its test and report copied. The departure from the map (F-100's opening would not lead to it) holds by `resort.md`, "Where a claim goes". `RatsUtil.getTempDir` registers the hook (read). No live line cites F-416 for it.
- Fidelity: "A JVM is killed so by `timeout -k`, for example". The giver says the same, but its source, `rung-front-end-build/REPORT.md` ("Sentences that my change makes false"), says "a run killed by `SIGKILL` still leaves it"; `timeout -k` sends `SIGTERM` first, which runs the hooks, and `SIGKILL` only after its grace period. The reader read it as any `timeout -k` stop. Class: wording. Proposed: "A JVM killed by `SIGKILL`, as `timeout -k` sends once its grace period ends, leaves one."
- Fidelity: "`env.sh` deletes such a folder only when it is idle (F-203)." `env.sh` searches `/tmp` only (`find /tmp -maxdepth 1 -type d -name 'fortress*rats'`), and the skill's setup lines put a worker's JVM temporary files in the tree's `tmp/`. Class: wording. Proposed: "`env.sh` deletes such a folder in `/tmp` only once it is idle (F-203)."
- Comprehension: the reader met the skill's contrary sentence (`build-and-caches.md:13`, "never deletes it"). `concepts.md` lists it for the skill writer. No failure of the entry.

## The rows and the files beside them

- `proposals.rewrite`: each line's only change is the cut of its entry number (word diff against the ledger). No `F-N` or `P-N` remains. Each row agrees with the entries that name it. Pass.
- `proposals.add`: R-?1 meets the template (claim, status, class, `silent`, `none` with the command in the notes, found by, notes with `siblings: R-757.` first). One sentence fails (F-17, "not reproduced since").
- `repoint.md`: two lines missing (F-112); :238's repoint leaves no source (F-112).
- `concepts.md`: missing the coordinator's choice, the ledger kinds, the compiled `XXX` refusal test, the index builder and `local_repository` (above). Its "For the skill writer" lines hold (`build-and-caches.md:13`, `:114`).
- R-120 for closing: POSITIVE-VERIFIED, a measurement; F-182 keeps it as evidence. Agreed.

## What the text adds, by entry

Characters of each line; F-107 stands as it is, and F-112 and F-162 are removed.

| Entry | Old | New | Opening old | Opening new |
|---|---:|---:|---:|---:|
| F-7 | 818 | 1,044 | 116 | 116 |
| F-17 | 343 | 376 | 79 | 98 |
| F-237 | 1,775 | 1,668 | 232 | 254 |
| F-98 | 498 | 661 | 77 | 179 |
| F-99 | 779 | 730 | 97 | 97 |
| F-100 | 1,059 | 1,731 | 209 | 114 |
| F-102 | 783 | 851 | 73 | 73 |
| F-104 | 913 | 844 | 174 | 205 |
| F-107 | 889 | 889 | 95 | 95 |
| F-112 | 798 | removed | 75 | |
| F-113 | 508 | 754 | 137 | 137 |
| F-203 | 1,539 | 1,552 | 129 | 129 |
| F-234 | 1,221 | 1,234 | 212 | 126 |
| F-283 | 985 | 965 | 69 | 69 |
| F-383 | 1,446 | 1,369 | 320 | 216 |
| F-404 | 1,176 | 1,148 | 210 | 180 |
| F-239 | 1,049 | 1,064 | 233 | 233 |
| F-162 | 580 | removed | 81 | |
| F-163 | 837 | 857 | 216 | 177 |
| F-166 | 778 | 614 | 150 | 139 |
| F-169 | 1,191 | 1,166 | 210 | 158 |
| F-319 | 1,248 | 1,202 | 81 | 81 |
| F-371 | 1,304 | 1,304 | 269 | 125 |
| F-182 | 902 | 883 | 215 | 162 |
| F-185 | 592 | 711 | 93 | 93 |
| F-?1 | new | 412 | | 141 |
| Total | 24,011 (25 entries) | 24,029 (24 entries) | 3,852 | 3,397 |

Sentences added, each with its reason and the test:
- F-7: the incoming claim of F-9 (a worker who plans P-12's step). Passes.
- F-17: "It was seen once" (its evidence and bound). Passes.
- F-237: the coordinator's choice and its pointer (a part of the shape; a worker who would move the report). Passes.
- F-98: the opening, F-104's claim 1. Passes.
- F-100: the start deletion by `checkCaches` (a worker who edits a source); "Evidence: ..." (a part of the shape). Pass, the evidence sentence once corrected.
- F-113: the route `bin/run_classpath` and the inferred message's kind (evidence). Passes.
- F-185: the commented-out lines' file and "as the team left it" (a worker who would treat it as the revival's regression). Passes.
- F-?1: the pointer to `env.sh`'s deletion (which leftover folder a worker or the coordinator deletes by hand). Passes, once its `/tmp` condition is stated.
- The others add only few words to pointers and names in place of line numbers.

## Verdicts

- F-7: wording 3 (by reading; the Java checker; whose programs).
- F-17: uncertain fidelity 1, settled (R-?1's "not reproduced since"); wording 1 (with no jar).
- F-237: wording 2 (R-776 as a gap; the bound of the result type's parameter); concept 2 (the compiled `XXX` refusal test; the coordinator's choice).
- F-98: wording 1 (no `run_out_*` key).
- F-99: wording 1 (R-640's verdict broadened).
- F-100: wording 4 (opening against its body; `cleanCache`'s condition; `global.map`; the compile that clears nothing); uncertain fidelity 1, settled (claim 6 was run); concept 1 (`local_repository`).
- F-102: pass.
- F-104: pass.
- F-107: pass.
- F-112: coverage 1 (`sources.md:241` and `:483` not repointed); rule 1 (`:238` left without a source).
- F-113: wording 1 (the folder that `-Dfortress.caches` names); uncertain fidelity 1, settled (only the checker differs).
- F-203: pass.
- F-234: wording 1, minor (1.8 % of that time).
- F-283: wording 2 (the driver's occasions; R-986's workaround).
- F-383: wording 1 (R-1160 as a defect); rule 2 (the opening; the section 1.8 pointer); uncertain fidelity 1, settled (a plain initializer).
- F-404: wording 2 (the macro `implementationFingerprint`; the run before the target).
- F-239: concept 3 (the coordinator's choice; the ledger kind `deliberate`; an `if` clause without a binding, in the entry).
- F-162: pass.
- F-163: wording 1, minor (the 1.0 PDF of 2008).
- F-166: wording 1 (P-25 covers `covariant`).
- F-169: uncertain fidelity 1, settled (three numbers, not four).
- F-319: wording 1, minor (no `QQ` on the compiled path).
- F-371: rule 1 (R-405's pointer without words).
- F-182: wording 2 (at top level; an internal error); concept 1 (the index builder).
- F-185: wording 2 (step 7 as a limit; the map's count).
- F-?1: wording 2 (`SIGKILL`; `/tmp`).
