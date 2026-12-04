<!-- The assessor's settlement of the chunk "harness" of the FACTS re-sort (29 entries), at base b621bf97a: for each entry, each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, settled by a bounded read with its source; each failing check with its quoted passage; each claim where the map and resort.md's rules differ; and the entry's disposition. -->

# Assessment of the chunk "harness"

Base: `main` at `b621bf97a`. Brief: `tools/record-clarity/assess.md`, in re-sort mode (`resort.md`, "The assessor's part"): a check that passes has no line here. Reads were bounded: the code, the scripts, the rows, the cited report sections; nothing was run but `grep` and `git`.

The whole chunk carries one caveat from plan.md: the pilot of 2026-11-24 ran no claim that needs a build or a test, so for F-162, F-165, F-166, F-169, F-319 and F-371 "sound" meant only that the cited items exist. I re-read what the settlements below name, not every behavioural claim of the specification's entries.

## Dispositions

| Entry | Disposition | Why, in short |
|---|---|---|
| F-7 | reorganize | takes F-9's claims 6 and 7, as a pointer to R-833 |
| F-17 | reword | its defect has no row: a new row; claim 2 is the row's workaround |
| F-237 | reword | the coordinator's choice unmarked; "well-formedness walk" ambiguous; R-776 restated; claim 6 cut |
| F-98 | reorganize | takes F-104's claim 1; opening must widen; line numbers; claim 3 is a limit, no row |
| F-99 | reword | R-640's measurement restated |
| F-100 | reword | claims 1, 4, 5 false today; the start-of-build deletion missing; F-416's claim 8 belongs elsewhere |
| F-101 | keep | every check passes |
| F-102 | reword | pointer to F-29 should be F-383; line numbers |
| F-103 | keep | every check passes |
| F-104 | reorganize | split: claim 1 to F-98 |
| F-105 | keep | every check passes |
| F-107 | reword | only because the map cuts claim 7, which the rule keeps as evidence; the line may stand |
| F-112 | reorganize (remove) | removal passes the test; two skill-source lines cite it by title and need repointing |
| F-113 | reword | the failure message is stated as seen; its cited source does not show it |
| F-203 | reword | line numbers |
| F-234 | reword (not removed) | P-150 and review-queue item 249 rest on it; the opening has examples and two claims |
| F-283 | reword | R-986's cause restated; line number; "still" |
| F-383 | reword | opening holds an example and the defect; line number; R-1160's workaround restated |
| F-404 | reword | line numbers |
| F-239 | reword | the choice is marked by history, not by its `deliberate` row R-746; line number |
| F-162 | reorganize (remove) | the skill holds its rule; the skill's sources.md:401 cites it by title and needs repointing |
| F-163 | reword | the opening holds three claims |
| F-165 | keep | claim 4 settled by reading |
| F-166 | reword (not removed) | P-25 rests on it; claim 5 restates P-25 |
| F-169 | reword | line numbers; the body restates the opening |
| F-319 | reword | R-440 restated; claim 9 settled (no `.test` needed) |
| F-371 | reword | the opening holds a second claim |
| F-182 | reword | line numbers; rows' messages restated; its "no row" defects have rows; the `dim` stays out; R-120 to close |
| F-185 | reword | claim 4 names the wrong file; it is a limit, not a row |

Counts: keep 4 (F-101, F-103, F-105, F-165); reword 20; reorganize 5 (F-7, F-98, F-104, and the removals F-112, F-162); investigate 0. Every entry but the four kept goes to rewrite.

## The entries

### F-7 · reorganize

- Settled, F-9's claims 6 and 7 (plan.md, "Givers"): R-833's own claim holds both: "walk runs with type checking and the Scala checker off, the Java checker is gone, and walk has no case for the checker's `CoercionInvocation` nodes" (NEGATIVE-VERIFIED; its notes: "By reading; not run"). So F-9's claim 6, which `remains.md` section 3 lists as a defect that names no row, has its row: R-833. It enters F-7 as one sentence with P-12's requirement and a pointer to R-833, by reading. F-7 already holds "Walk switches the checker off, and no switch turns it on", so only P-12's step and R-833's two causes are new.
- Its own pointers exist: `interpreter.md`, "What walk checks"; `SKILL.md`, "How a program runs"; `repo-internals.md`, "The two worlds".
- No check fails. It goes to rewrite for the claim that comes in.

### F-17 · reword

- Settled, claim 1, a defect that names no row (`remains.md` section 3; map section 8): no row holds it. `ledger-find` finds none, and the only row on a compile that exits 0 and writes no jar is R-757, whose trigger differs (a `compile` after a `typecheck` of the same file). No team comment makes it intended. It needs a new row. Its source, `perf-probes/boxing/REPORT.md` section 1, saw it once (2026-09-15): every one of the five compiles reported `exit=0` and left `bytecode_cache/` empty while the analysis caches filled; the same commands run again one at a time made the jars. R-757 may share its cause; no source shows that.
- Map against rule: claim 2 ("Running the same commands again, one at a time, made the jars") is the defect's workaround, so it goes to the new row (`resort.md`, "Defects and ledger rows"), though the map gives it as a requirement that stays. The entry keeps its pointer to the skill's check of the five jars (`build-and-caches.md`, "The library order", which holds the check, the rerun and "report it as a defect").
- Evidence fails: "The bytecode cache can come up empty after a library order that reports exit 0." The entry does not say that this was seen once.
- Ownership fails: the defect's description has no row.

### F-237 · reword

- Settled, claim 1, beyond its support (checks of 2026-11-24; map section 8, "whether their designs are a worker's choice or the coordinator's"): the place is the coordinator's choice. `coordinator/CLIMB-BATCH-16.md`, call 4: "R-720: a static argument that breaks the callee's bound is reported at the call (rung K). The specification is silent on where". PLAN.md:498 holds it as a default ("with the coordinator's call 4; F-237 ... Default: as landed"). It is no decision of the curator and has no `deliberate` row (R-720, which it settled, is FIXED). The consolidation of 2026-11-24 wrote "The coordinator chose this place" into F-237 (`apply-checker-3.md`), but that text never landed: the entry's history has no block of that day. The entry marks the choice by a few words and its pointer.
- Settled, claim 6 (map: cut): no decision turns on it. It measured the rung's change in the library at the time, and the distance's value is F-53's (0 errors). No live line cites F-237 for it: PLAN.md:498 and `plan-consolidate/brief-C.md:23` cite it for the place. The cut agrees with the removal test.
- The six tests and the source names exist (`check`, `error`, `outside`, `within`, the `SLocalVarDecl` case).
- Scope fails: "The well-formedness walk reports an ill-formed type whose span lies outside the expression ... at that expression, so a call whose static argument breaks the bound of the callee's result type is reported at the call." It states as established a design that is the coordinator's choice.
- Comprehension fails: "The well-formedness walk". In this record "walk" names the interpreter. The opening does not say that this is the compiled checker's `TypeWellFormedChecker`.
- Ownership fails: "One known gap, still open (R-776): of two nested calls of one callee at static arguments that print alike, `next[\T\](next[\T\](x))`, only the inner call is reported; the program is still refused." R-776's claim holds this, its example included, and "still open" is a state word. Also, on F-53's subject: "and the distance holds no well-formedness error (F-53)".

### F-98 · reorganize

- Settled, claim 3, a defect that names no row (`remains.md` section 3; map section 8): it is a limit, not a row. `FileTests`'s `generalTestFailed` reads only the keys that it knows; its Javadoc lists the forms that it "looks for". Neither the specification nor the team's design asks the harness to refuse an unknown key (`resort.md`: "a limit, kept in the entry, where neither does").
- Claims 1, 2 and 4 hold by reading `generalTestFailed`: `_WIcontains` collapses whitespace on both sides, `_WImatches` on the output only, and a `run_out` with no check falls to the `pass`/`PASS` default.
- Settled, F-104's claim 1 (three streams): it holds by reading the same method (`out`, `err`, `exception`), the source that F-98 already cites. Map against rule: F-98's opening as it stands ("The harness's `run_out_WIcontains` key is whitespace-insensitive containment.") would not lead a reader who looks for the three streams to it. The move holds only if the new opening names the check keys and the three streams that they test. If not, the claim stays in F-104.
- Line numbers: "`FileTests.java:156-189`, `:277-283`". Name `generalTestFailed`.

### F-99 · reword

- `build.xml`'s `fastTrack` sets `FORTRESS_THREADS=4` and `JAVA_FLAGS`, with the same reason in its comment, and `systemShard` the threads. Holds.
- Ownership fails (a restated row): "at four threads `library_tests/TimingRungT` overflowed in 8 of 12 runs (R-640)". R-640's claim holds the reproducer and the measurement. The entry keeps the bare verdict: unset `JAVA_FLAGS` gives 1 MB stacks, too small at four threads (R-640).

### F-100 · reword

- Settled, claim 1, false today (checks of 2026-11-24): `compileAll` decides over three folders, `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one` (`build.xml`: `cache0`, `cache1`, `cacheOne`; `checkCaches`, `stampCache`).
- Settled, the omission: `compileAll` also deletes the caches at its start. `checkCaches` deletes each folder unless the sources (`implementation.sources`) and the build directory are as the last successful build left them and the folder's stamp is that build's. At its end, `stampCache` keeps a folder only if its stamp equals the new build's; otherwise it deletes the folder and starts it again, empty, with the new stamp. Sources: `build.xml`'s comment "The caches and the implementation"; `process-engineering/build-efficiency.md` section 2, "The early deletion".
- Settled, claim 4, false today: `cleanCache` deletes the three folders and stamps each again with the built implementation's stamp, "so that the next compileAll keeps what fills them" (its comment in `build.xml`).
- Settled, claim 5, false today: `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call `Shell.resetRepository` unless `fortress.junit.reset` is false (`fastTrack` sets it false). `NightlyCompilerJUTest`'s `main` calls it unconditionally, as build-efficiency.md section 2 also says.
- Claim 7 holds by reading: `RepoState.initRepoState` writes a missing `global.map` as four zero bytes. Claim 6 holds by its source, read in the code (build-efficiency.md section 2: "The check the brief expected does not exist"). Claim 3 was not run; its source is the skill.
- Settled, F-416's claim 8 (plan.md, "Givers"): it holds by reading. `RatsUtil.getTempDir` adds a shutdown hook that deletes its `fortress<random>rats` folder, and `syntax_abstractions/rats/RatsTempDirJUTest.java` tests it. Map against rule: its subject is the parser directory, not the build's caches. F-100's opening (`ant compileAll` and the caches folders) would not lead a reader who looks for the parser directory to it, and could cover it only by holding a second claim. By `resort.md`, "Where a claim goes", it gets a new entry, or joins F-203's claim 3 on the same folder if F-203's new opening names the parser directories. Either way, `proposals.md` says why it departs from the map. F-100 goes to rewrite for its false claims in any case.
- Scope and present meaning fail: "deletes the caches folders, `default_repository/caches` and `local_repository/caches`" (three, not two); "`ant cleanCache`, which deletes both folders whatever the stamp" (three, stamped again); "which `CompilerJUTest` and `LibraryJUTest` call" (also `OneLibraryJUTest`, and `NightlyCompilerJUTest`'s `main`).
- Consistency fails: F-404 has the build start "both `default_repository/caches` and `caches-one` again", a folder that F-100 omits.

### F-101 · keep

The script's header states each claim (`compile-ladder/rung-inference-walk/harness-one.sh`, its opening comment, and the stamp test on `COLD_CACHE`). The map keeps it as it is. Its opening meets the rules, and it has no line number, no row and no claim that comes in or leaves.

### F-102 · reword

- Settled, claim 2's pointer, beyond its support (checks of 2026-11-24): F-29 is the load check of closed traits and does not name the key. F-383 holds walk's `load_` keys and what counts as a refusal at load, and the skill's `tests-writing.md`, "Where a test goes, and how it passes", holds the rule that a `.test` file is needed only for a refusal at load. The pointer becomes F-383.
- Line numbers: "`FileTests.java:784-786` and `:395-413`". These are `InterpreterTest`'s constructor (`s.startsWith("XXX")`) and `SourceFileTest`'s branch for a test that must fail ("Saw expected failure", "Missing expected failure"). Name them.
- Evidence fails: "(F-29: walk's load check and its `load_exception_contains` key)".
- Consistency fails: the pointer disagrees with F-383 and F-29.

### F-103 · keep

The cited section, `rung-tryatomic/REPORT.md`, "The measured defect, and its home", measured the claim with the probe `xxx-runtime-failure.txt` ("Tests run: 2, Failures: 1"). The skill's section "Writing an `XXX` test" exists. The entry does not spell out the kind of its evidence, but the section that it names says "measured", and nothing in it is misstated. The map keeps it as it is. Its opening meets the rules, and it has no line number, no row and no claim that comes in or leaves.

### F-104 · reorganize

- Settled, which tests and pointers go with claim 1 (`remains.md` section 1): none. Claim 1 rests on `FileTests.generalTestFailed`, which F-98 already cites, and F-104 lists no test. Its report pointer, `climb-batch-2/REPAIR-review.md` section 2, serves claims 2 to 5 (the harness path for `compile_exception_contains`, "verified in the source"), so it is not copied. F-104's opening already names "the exception stream". After the move it reads alone if it says "beside output and error output".
- Claim 2 holds: `Shell.java` names no `CompilerError`, and `CompilerError` extends `RuntimeException` (REPAIR-review section 2).
- Map against rule: claim 1 also serves F-104's "third path" (`resort.md`: "A sentence that does two jobs goes with the claim that it serves"). The few words above keep F-104 readable. F-98's opening must name the streams (see F-98).
- Ownership fails: claim 1 is on F-98's subject (the map).

### F-105 · keep

`gate-functions.sh`'s `gate_compare` maps `system-<i>` rows to one key before it compares, and `build.xml` runs `systemShard` at `0/4` to `3/4`. Read in the code, and named. The map keeps it as it is. Its opening meets the rules, and it has no line number, no row and no claim that comes in or leaves.

### F-107 · reword (the line may stand)

- Settled, claim 7 (map: cut as history): the rule keeps it. It is the entry's only observed support for claim 1 ("a gated test can pass at two of them and die at the third"), and the entry labels it "Evidence: observed". `resort.md`: "a claim of history that a decision needs, such as evidence ..., stays as evidence". So the map's fate goes against the rule. The writer keeps claim 7, and `proposals.md` says why.
- The heaps hold: `bin/fortress` `-Xmx256m`, `junitMem` 768m, `env.sh` 4g with 64m stacks, `bin/run` `-Xmx1536m`.
- No check fails. The entry goes to rewrite only because plan.md does not keep it as it is. With claim 7 kept, its line can stand unchanged.

### F-112 · reorganize (remove)

- Settled, claim 3 (map section 8: whether the curator decided the rule): no. The skill's sources list gives its origin as the coordinator's rung manual ("renamed section rule: the manual 'Shared prefix'", `fortress-repo/references/sources.md:161`), and the skill states it (`specification.md:62`). It is a worker rule of the skill, not a fact about the tree.
- Claim 1 holds today. The `grep -rnE '\.tex:[0-9]+'` over the six corpora, `one_library_tests` among them, prints nothing, and the bare `:400-401` stays in `compiler_tests/IntLiteralWrapRepairR2.fss`'s comment.
- Removal test: a worker who cites the specification in a test, or renames a section, decides by `tests-writing.md:139` and `specification.md:62`, which every worker has loaded. That no comment cites by line follows from that rule and from the one-time strip (`dc0eee2fe`). I find no decision that changes without F-112, so the map's removal stands.
- Live lines that cite it, by title (the search by number does not find them): `.claude/skills/fortress-repo/references/sources.md:161` ("FACTS 'The test corpora cite the specification by file and section, never by line'", the source of `tests-writing.md:139`) and `:238` ("apis/*.tex circular: FACTS 'The test corpora cite the specification by file and section ...' (the generated-file note)", an attribution that F-112 no longer holds; F-162's title is the one that holds it). A removal lists both in `repoint.md`: :161 to the strip's commit `dc0eee2fe`, or cut; :238 cut, since its rule's own source line is `sources.md:401`.
- Ownership fails: claim 3 is a worker rule, and claim 5 is history ("Source: the one-time strip of `.tex` line numbers, commit `dc0eee2fe`").

### F-113 · reword

- Settled: claims 1 and 2 hold by reading `bin/run_classpath`. The run step's caches folder is `FORTRESS_CACHES`, else `default_repository/caches`, or `caches-one` under `FORTRESS_LIBRARY=one`. The skill's `worktrees.md:71` says the same.
- Settled, claim 3 (pilot: "not run"): no cited source saw the failure. The cited section (`rung-return-type-rule/REPORT.md` section 4) records only a run with the variable set, and the skill's `sources.md:87` cites the same line. The message is an inference from the mechanism: R-757 records the same message ('Could not load P', 'Resource not found : P.class') for a jar missing from a run step's class path. The entry states its kind: the rule read in `bin/run_classpath`, the message inferred. A run of one compiled `.test` with `-Dfortress.caches` and no `FORTRESS_CACHES` would confirm it. That is not needed to keep the claim.
- Evidence fails: "Without it, the run fails 'Could not load ... Resource not found'." It is stated as seen, and its cited source does not show it.

### F-203 · reword

- Settled by reading: `env.sh` sets `FORTRESS_HOME` from its own place, the JDK, `FORTRESS_THREADS=1` and `JAVA_FLAGS`, and unsets `JAVA_TOOL_OPTIONS`; its removal rule for `/tmp/fortress*rats` is as stated. `grep` finds the drivers named, `experiment/setup.sh`, and the stages' headers ("Run from $FORTRESS_HOME with explorations/experiment/env.sh sourced"). `suite-compiled/run.sh` rewrites the copies' `source` line.
- F-416's claim 8 shares claim 3's subject, the parser directory: see F-100. Note only: `env.sh`'s own comment, "every grammar-importing run leaves a 5.8 MB Rats! temp directory behind (RatsUtil.getTempDir)", is stale since the shutdown hook. It is a comment in the tree, not a line of the record.
- Line numbers: "(`env.sh:4`)", "(`coordinator/tools/suite-compiled/run.sh:56`)".

### F-234 · reword (not removed)

- Settled, the map's "not about the tree", weighed against the removal test of 2026-12-03 (plan.md asks this first): F-234 stays. P-150 ("No resident compiler is built") gives F-234 as its ground ("would save too little of the workers' time to be worth building (F-234)"). Review-queue item 249 cites F-234 for what was not measured (claim 5). A coordinator who weighs a resident compiler again ("not tried again unless something significant changes") decides by this measurement. A removal would leave a decision's pointer dangling, so by plan.md it waits, with the entry kept.
- Claim 2 (one JVM per test class and per `testSystem` shard) is a condition of claim 4's bound, since the suites already share a JVM. It is not a second subject.
- The opening fails the rules: "(`bin/fortress`, `harness-one.sh`, `junit.sh`, or `java` of a Fortress main class)" is a list of examples, and "and that start costs too little to pay for a resident compiler" is a second claim.

### F-283 · reword

- R-986 and R-817 are NEGATIVE-BOUNDED and agree. `tennisRanking`'s three files are named in `FileTests`'s `InterpreterTest` branch for that demo (`tennis050307`, `tennis051707`, `tennisGames`). `4445d848b` exists.
- Ownership fails (a restated row): "`Generator2Demo` draws its arrays by `random`, so a product of them can overflow in `PROD`". That is R-986's cause. The verdict stays: one such stop is not a regression (R-986).
- Line number: "`FileTests.java:810-819`".
- Present meaning fails on a state word: "The compiled checker still refuses `trips.fss` (R-817)."

### F-383 · reword

- Settled: R-1160 (NEGATIVE-VERIFIED) holds three things: the report of the syntax check's refusal ('Failed after load'); its cause (`thrownAtLoad` counts only a `StaticError` or a frame of `evalComponent`, and the syntax check's error arrives as a `ProgramError` of the parse); and its workaround (assert it as a compiled test, `XXXObjectMethodAfterObjectExpr.test`). The route of F-383's own claim, what `thrownAtLoad` counts, stays.
- Settled: the library's `fail` prints `FAIL: ` and throws `FailCalled` (`Library/FortressLibrary.fss`, `fail`).
- Map against rule: claim 4 ("So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`") is R-1160's workaround. The map keeps it as a requirement; by the row rule it becomes a pointer with a few words ("asserted by a compiled test, R-1160").
- The opening fails the rules: "such as the disambiguator's" is an example, and "; it reports a refusal of the parser's syntax check as 'Failed after load'" is a second claim, the defect.
- Line number: "`Library/FortressLibrary.fss:54-57`".

### F-404 · reword

- Settled by reading: `seed-worktree.sh` copies `build-one` and `caches-one` where the base has them, and the implementation's fingerprint includes `${PF}/build-one/**`. `seed-worktree.sh:20` cites F-404 for claim 3 (what happens without the copy), so claim 3 stays, as the map says. `88f286dc30` exists.
- Line numbers: "(`build.xml:400-402`, `:469-470`)", "(`seed-worktree.sh:91-93`, `:101-108`)".
- The opening holds a limit: "where the base build has it".

### F-239 · reword

- Settled: R-746 is of class `deliberate (walk)`. It is the choice's row, not a defect's. The reading is the coordinator's call 6 of climb batch 16 (`coordinator/CLIMB-BATCH-16.md`, call 6; PLAN.md:497; review-queue item 631). Claims 5 and 6 together are a choice, marked by its `deliberate` row: the coordinator's choice, which departs from the `if` chapter (R-746). Claims 5 and 6 are taken from the entry's text, as plan.md says.
- That the team's `maybeTest` and `naturalsTest` write `if` on a `Maybe` is evidence of the team's intent, so it stays as evidence (`resort.md`). "at climb batch 16" is history.
- R-746's notes name F-239 ("not a decision of the curator (F-239)"). The writer rewrites R-746 and cuts it.
- The choice's marking fails the rules: "The reading is the coordinator's choice at climb batch 16". It is history, and the choice's row is not named as such.
- Line number: "`Specification/basic/expressions/if.tex:54`". Name the section, "If Expressions".

### F-162 · reorganize (remove)

- Its claims hold today: `Specification/library/apis/` is not in the tree, and `structure.tex` holds the quoted sentence.
- Removal test: the skill's `specification.md:13` holds claims 1, 3 and 4 ("generated from the library's `.fsi` files when the specification is built (`Specification/library/apis/`, not in the tree) ... cannot justify a change of the library. Cite the `.fsi` file."). A worker who decides what to cite has the skill loaded, so no decision changes without F-162.
- A live line cites it, by title: `fortress-repo/references/sources.md:401` ("FACTS 'Citing `Specification/library/apis/*.tex` as an independent standard is circular.'"), with two tree sources beside it. By `resort.md`, a claim that a live file cites is removed only once the citing line is repointed. `repoint.md` cuts the FACTS citation from :401; its sources `default-libraries.tex:27,39` and `fortress/build.xml:42` stay. The subject "the specification: the generated api listings" then lives in the skill alone.
- The entry passes the six checks. Its disposition is the map's removal, on that repoint.

### F-163 · reword

- F-166 stays (see F-166), so the pointer "(F-166)" holds. `2f8b4331a` and `c02fa44d0` exist. `spec-html/spec2html.py` and its README cite F-163 for the draft's commit.
- The opening fails the rules: "Of the two copies of the specification, `Specification/` is the one to search and change; `Specification-1.0-frozen/` is byte for byte the Working Draft of 2011-02-02, and only its `fortress.1.0.pdf` is the 1.0 text." These are three claims. This is the entry's only failure.

### F-165 · keep

- Settled, claim 4 (map section 8: not checked in the tree): `coordinator/lineage.md`, "Verification against Pavol's recollection", item "Working code", states by reading that the `FTypeArrayList` fix, with two lines in `FTypeTuple.java`, is "the only piece of the port main's code runs". Today `FTypeArrayList.java` is in the tree and `FTypeTuple.java` still uses it. The other graft items that lineage.md lists are dead files, unused jars, cosmetic edits or lines with the same behaviour. The claim stands on its cited reading.
- The map keeps it as it is. Its opening meets the rules, and it has no line number, no row and no claim that comes in or leaves.

### F-166 · reword (not removed)

- Settled, the map's "not about the tree: which text governs is the curator's decision", weighed against the removal test: F-166 stays. Claims 1, 3 and 4 are properties of texts in the tree. `Documentation/Specification/Prose/Language/types.tick` holds "instantiation exclusion" and `covariant` (`grep`). A worker decides by them where to look on a topic: on the rest of static parameters, traits beyond a stub, exceptions, components and the numeric library, `Specification/` is the only statement. P-25 gives F-166 as its ground ("The restart is a new specification that the team began in 2012 and left unfinished (F-166)"), and F-163 and F-271 point to it. A removal would leave P-25's pointer dangling, so it waits.
- Claim 6, the POPL paper later than both (F-271), is a limit on "latest word" and agrees with F-271. The sources exist (`spec-lineage.md` section 6 and "Coordinator's check (2026-09-26)").
- Ownership fails: "Which text governs is the curator's: `Specification/` stays the standard, the Types chapter is cited beside it, and `covariant` is future work (P-25)." It restates P-25's ruling. A pointer with a few words takes its place.
- The opening fails the rules: "such as the exclusion rule and covariance" is a list of examples.

### F-169 · reword

- Line numbers: "`Specification-1.0-frozen/basic/expressions/literals.tex:87-96` and `:132-148`", "`Specification/basic/expressions/literals.tex:146-161`". Name the sections.
- The body restates the opening: the opening's "; the specification's text on these is the revival's" is said again as "So a citation of the specification on them cites the revival, not the team."

### F-319 · reword

- Settled, claim 9 (map section 8: no `.test` beside the walk test): none is needed. Every `.fss` of `tests/` is gated without a `.test` (`tests-writing.md`, "Where a test goes, and how it passes"), and a `.test` there only names a refusal at load (F-102, F-383). `tests/ComparisonAtNaNWalk.fss` and the two compiled tests exist.
- R-440's notes name F-319 ("gated by `ProjectFortress/tests/ComparisonAtNaNWalk.fss` (F-319)"). The writer rewrites R-440.
- Ownership fails (a restated row): "Walk departs at 0/0 against itself, `true` for `=`, `<=` and `>=` and `EqualTo` for `CMP` (R-440)." That is R-440's claim. The bare verdict stays.
- Present meaning: "(climb batch 26's rung S)" is history. The condition, that the restart's text was left as the team wrote it, outside the revision's files, stays.

### F-371 · reword

- R-405 (NEGATIVE-VERIFIED) agrees. "So R-405's gap ... have no design of the team to build" is what the gap means for the work, not a restatement of the row. Review-queue items 551 and 552 read it and agree.
- The opening fails the rules: "; for a method's types taken from the declaration that it implements, the Working Draft holds one sentence and two printed examples, and no rule" is a second claim.

### F-182 · reword

- Settled, claims 1 and 3, defects that name no row (`remains.md` section 3; map section 8): they have rows. R-18 holds the type alias, R-121 the form `test Id[gens] = Expr` ("As an object member it does not even parse"), and R-122 the `property` declaration at top level and inside an object ("an uncaught `java.lang.Error`"). Claim 1 is the three rows' verdict with the route; claim 3 is R-121's and R-122's case inside an object. No new row.
- The route, in place of the line numbers: `IndexBuilder.scala`'s match on a declaration, `case d:TypeAlias`, `TestDecl` and `PropertyDecl`, each `bug("Not yet implemented: " + d)`.
- Settled, F-416's claims 1 and 2 (the `dim`; plan.md and map section 8): not F-182's subject. The index builder builds a `DimDecl` (`buildDimension`). Walk accepts a `dim`, with or without its `default` clause (`tests/DimWithoutDefaultWalk.fss`), and only the compiled checker refuses it, in `checkMisc` (R-26). R-26 is a design limit of the specification, which "marks them not yet supported". F-182's three are forms that the specification defines and that both paths stop in the index builder. F-182's opening could cover a `dim` only by holding a second claim. The claims stay out of F-182, and F-416 keeps them (plan.md).
- Settled: R-120 is POSITIVE-VERIFIED, a measurement. F-182 keeps its property (a `test` function runs under `fortress test`), with R-120 as its evidence. `proposals.md` lists R-120 for the coordinator to close.
- R-18 ("F-182 holds it") and R-122 ("(F-182)") name F-182. The writer rewrites both rows and cuts those words.
- Claim 4: R-18 itself records walk, `typecheck` and `compile` on the alias (`aliases-units-report.md`, "Q1.3 Probes"), so "The rows observe walk" says less than R-18 does.
- Line numbers: "`scala_src/typechecker/IndexBuilder.scala:187-189`", "`explorations/aliases-units-report.md:98-101`".
- Ownership fails (the rows' messages and detail): "each stops its component with `** bug! Not yet implemented:` and the declaration's kind, such as `TestDecl`"; "Inside an object, a `property` declaration stops with an uncaught `java.lang.Error`, and a `test` declaration does not parse."
- Evidence: the entry cites no report section (scout of 2026-11-24). Its rows and `aliases-units-report.md` are its sources.

### F-185 · reword

- Settled, claim 4, which cites a thing that is gone and names no row (checks of 2026-11-24; `remains.md` section 3): the commented-out multi-threaded check is in `TestTask.java`, the `TestTask2.forkJoin(tasks)` call and its assert in `testReadSet`. `TransactionJUTest.testReadSet` runs that code, and `TransactionJUTest.java` holds no such comment. The two lines are already commented out in the earliest commit that has them (`5a68404fd`, from 2012), with no comment of the team's. Neither the specification nor a design of the team's asks for that test, so it is a limit on what the suites cover, kept in the entry, not a row.
- Claim 3 holds: `default_repository/configuration`, at the tree's root, sets `fortress.unittests.noopt=true`, and `FileTests` adds `BytecodeOptimizeEverything` and the `runOpt` tests only when it is false.
- Claim 5 is bounded by "By the map's one count" and was not counted again. It stands as a measurement of one day.
- Evidence fails: "`TransactionJUTest`'s multi-threaded half is commented out." It names the wrong file.

## For the writer, beside the entries

- **A new row:** F-17's empty bytecode cache after a library order that exits 0 (see F-17), with the rerun as its workaround and R-757 as a possible sibling.
- **Rows that name an entry of this chunk**, to rewrite and cut the entry's number from: R-746 (F-239), R-440 (F-319), R-18 (F-182), R-122 (F-182).
- **A row to list for closing:** R-120, POSITIVE-VERIFIED (F-182).
- **Lines that cite removed entries by title** (for `repoint.md`; the search by number misses them): `.claude/skills/fortress-repo/references/sources.md:161` and `:238` (F-112), and `:401` (F-162).
- **Pointers from outside the chunk to entries that the map removes but that stay:** P-25, F-163 and F-271 to F-166, and P-150 and review-queue item 249 to F-234. Nothing needs repointing, since both entries stay.
- **Skill sentences found false** (for `concepts.md`, "For the skill writer"):
  - `.claude/skills/fortress-repo/references/build-and-caches.md:114`: "`ant cleanCache` deletes both folders, whatever their stamp." It deletes three and stamps each again (`build.xml`, `cleanCache`; F-100).
  - `.claude/skills/fortress-repo/references/build-and-caches.md:13`: "The run makes it in its JVM's temporary directory and never deletes it." `RatsUtil.getTempDir` deletes it by a shutdown hook, so only a JVM killed without its hooks leaves one (F-416; `RatsTempDirJUTest`).
  - `.claude/skills/fortress-repo/references/sources.md:238` gives F-112's title as the source of the api-listings rule, which F-162 held.
- **Open, not blocking:** F-113's failure message was not seen by its source; one compiled `.test` run without `FORTRESS_CACHES` would confirm it. Where F-416's claim 8 goes (a new entry, or F-203 with an opening that names the parser directories) is the writer's to settle and to state in `proposals.md`.
