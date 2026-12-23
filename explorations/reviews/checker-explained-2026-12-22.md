<!-- What the compiled type checker does with a program, what one use of an overloaded name such as `=` makes it ask, where it asks the same question again and why the code was written so, what it remembers within a run and what the disk caches keep between runs, and which checking each kind of run of this project does: the evidence behind the page "What the checker does" for the curator, 2026-12-22, by an Opus worker. The code is `e95e207f4e`'s, the build `/home/user/fortress-base42d`; a count is a run unless a line says that it was read or cited. The programs, scripts and counts are in `checker-explained-2026-12-22/`. Paths without a prefix are under `ProjectFortress/src/com/sun/fortress/scala_src/`. -->

# What the checker does, and what it does again

## Where it stands, 2026-12-23

- **The account of the steps, of what is kept and of who pays holds.** The counts are those of the code before climb batch 43. That batch landed the four patches of section 7 (`b82bca83f0`) and took the 82 `=` between two number types out of the library (`82a6177fb4`). So one `=` compares far fewer pairs today.
- **"What is not kept is the small answers inside one file's check":** seven patches keep them for one component's check and let them go at its end, with the choice of a declaration cut out into a module of its own. They are finished and tested, and landed with climb batch 44, rung D (`../perf-probes/rational-compile/REPORT.md`). For `RationalTest`, the slowest program of the gate, the checker's CPU time falls from 25 to 31 s to 3 to 4 s in a new JVM, about 2.5 s of it the JVM's warm-up, and from 18 s to 0.9 s in a warm one.
- Section 5's disk caches: the curator chose the team's store of components that never change, which landed with climb batch 44, rung C (`cache-designs-compared-2026-12-23/REPORT.md`).

## 1. In short

- **The checker's answers are right, and it asks for them far too often.** At one `n = 7` in a program of ten lines, compiled against the one library, it compares pairs of the 109 declarations of `=` 23,544 times. A second `=` at the same types costs the same again, and asks nothing new.
- **At a call, no later step reads the result of those comparisons**, neither of the two copies. The call replaces it by the type of the declaration that it chose (section 3.2). The probe of today had said "half"; that is half of a reference that no call applies.
- **The results of the checking are written to disk: one checked tree for each file.** That works. It saves a program's compile 53.0 of 55.9 million steps. What is not kept is the small answers inside one file's check, and that is memory, not disk.
- **Who pays:** each compile, the count stage, the distance stage, step 7. Who does not: `fortress run`, walk, `testSystem`, `testSpecData`. The training step of microGPT does not.
- **The four probed patches help programs too, not only the library.** Over 39 programs of step 7's list, compiled against the one library, the checker's work fell from 106.4 to 19.6 million steps, its CPU time from 24.2 to 11.3 s, and the CPU time of the whole compile from 76.4 to 58.3 s.

A **step** is one tree node taken by the generated `Walker`, the unit of `perf-probes/checker-library-growth/REPORT.md`, section 2. The machine's load does not change it.

## 2. The steps of one compile

`Seven.fss`, in `checker-explained-2026-12-22/`:

    n: ZZ64 = 7
    if n = 7 then println("seven") end

It compiles and prints `seven` on the prelude. The checker's steps are in `compiler/StaticChecker.java`, `checkCompilationUnit`; the CPU milliseconds are the thread's, one run against the one library, caches filled (`counts.txt`, `plain-one.txt`; the lines are `@@PHASE`):

1. The type hierarchy: no cycle among the traits. 15 ms.
2. The table of types (`TraitTable`), and each written type is well formed. 27 ms.
3. The types of functions that state no return type, on demand (`Thunker`). 29 ms.
4. The bodies: each expression gets a type, each call its declaration. 1,369 ms.
5. The types again, those that step 4 wrote. 14 ms.
6. The overloading rules: each two declarations of one name in this file, and each of them beside the library's. 42 ms.
7. The exports. 14 ms.

Before them, name binding gives `=` its list of declarations; after them the desugarer and the code generator run. The checked tree goes to `analyzed_cache` once all phases of the command have passed (`reviews/disk-caches-2026-12-22/REPORT.md`, 2.1).

## 3. One use of `=`

### 3.1 Which declaration, and the rule

- **In reach: 109 declarations** against the one library, 12 against the prelude (`addOverloadings of = with 109 declarations`). By `grep -cE '^\s*(abstract |override )*opr =\s*\('` over the two interfaces `Library/FortressLibrary.fsi` and `LibraryBuiltin/FortressBuiltin.fsi`: 67 and 40.
- **Chosen: `opr =(self, b:ZZ32):Boolean` in `ZZ64`**, `Library/FortressLibrary.fsi:725`. Read in the checked tree (`-Dclg.dump`): the operator's `_exprType` names that line, and the `7` is a `TraitCoercionInvocation` at `ZZ32`. 7's default type is `ZZ32`.
- **Why declarations must be compared.** The specification asks for the most specific declaration that fits: "the most specific applicable declaration is chosen, if any" (`Specification/basic/overloading.tex`, the chapter's opening), with "more specific" defined on two declarations at a time (section "Overloading Resolution"). Where only conversions make declarations fit, "more specific" needs three questions on two types: exclusion, conversion, and "rejects", over all conversions into a type (`basic/conversions-coercions.tex`, "Coercion Resolution"). And a set of declarations must be free of ambiguity "whether or not these calls actually appear in the program", decided "by comparing declarations pairwise" (`Specification/advanced/overloading.tex`, "Principles of Overloading"). That last comparison is owed once for a set, where it is declared, not at each use.
- **The type of a function value** is "an arrow type (or possibly an intersection of arrow types)" (`basic/types-vals-vars.tex:414-416`). No rule asks that the intersection be free of duplicates.

### 3.2 The questions at the use, and their number

Counted by the probe's counters, `count-compile.sh`, `counts.txt`:

| | prelude, one use | one library, one use | one library, two uses | one use, patched | two uses, patched |
|---|---|---|---|---|---|
| declarations of `=` | 12 | 109 | 109 | 109 | 109 |
| comparisons for the type of a reference, all names | 312 | 23,568 | 47,136 | 628 | 1,256 |
| of them for `=`: 4 × n(n-1)/2 | 264 | 23,544 | 47,088 | | |
| rankings of two candidates asked | 6 | 677 | 1,354 | 677 | 1,354 |
| questions for the conversions into a type (different ones) | 24 (13) | 1,088 (50) | 2,175 (50) | 1,051 (50) | 1,114 (50) |
| conversion signatures built | 51 | 5,516 | 11,025 | 52 | 52 |
| million steps, the program | 0.05 | 2.86 | 5.64 | 0.41 | 0.48 |

- **The type of the reference** (`typechecker/impls/Functionals.scala:2519`, `useful/SExprUtil.scala:124-151`, `types/TypeSchemaAnalyzer.scala:330`). Each of the 109 signatures is compared with each before it, to drop those that are written alike. It is done for the signatures and for their general forms, and both twice: 5,886 pairs, four times.
- **At a call nothing reads it.** `rewriteApplicand` (`useful/STypesUtil.scala:1494`, called at `Functionals.scala:2552`, `:2619`, `:2702`) calls `addOverloadings` again with the few declarations that the call can reach, and that sets both fields anew. Between the two, the choice reads the list of declarations, not the two fields (`getCandidatesForFunction`, `:2238-2258`). In `Seven`'s checked tree the operator's `_overloadingType` is the one signature of line 725. The code generator reads the fields of a function that is passed as a value with written static arguments (`compiler/codegen/CodeGen.java:5438-5452`) and of a generic call. Read in the code and seen in one tree; I ran no variant without the first computation.
- **The ranking** (`Functionals.scala:1407`, `:1426`) puts the candidates that fit in order. The numeral is why there are many: it converts into most number types, 54 conversions succeed and 68 fail.
- **The conversions into a type** (`typechecker/CoercionOracle.scala:108-138`) are the declarations `coerce(x: T)` of that type, each made into a signature, again at each question.

**The second use asks nothing that the first did not.** The different types asked about are 50 for one use and 50 for two; patched, the second use computes 0 of its 584 rankings of types and builds 0 signatures.

### 3.3 An expression checked twice

The checker also checks some expressions more than once: 1.32 times on average over `FortressLibrary`, a name's reference 1.76 times (F-587). To try a reading of an expression, it builds a new node around operands that it has already checked, and checks the whole again (`reviews/architecture-debt-2026-12-22/evidence/checker.md`, finding 2). In a chain of nine `+` without parentheses the innermost sum is checked nine times. It is a constant factor on everything above, and it has stopped a valid file (R-1480, open). The four patches do not touch it.

## 4. Whose code, and why

`git blame` ends at `5a68404fdf`, a snapshot of 2012-07-19 where the conversion of the history cut its parents, so its author's name is not evidence. The strings appear first in `9ac5af5401`, a snapshot of 2011-12-05. So "the team, by December 2011" is all that the history gives.

| what | whose | evidence |
|---|---|---|
| duplicates found by comparing each two; both results computed and dropped where `skipOverloads` is set | the team | `git show a874948ac:.../useful/SExprUtil.scala`, `addOverloadings`; `TypeSchemaAnalyzer.scala:330-335` |
| `addOverloadings` called twice at each reference, the second result dropped | the revival, `9aacbb04ca`, 2026-12-16 | the team's line 672 of `Functionals.scala` calls it once. The change made two compiles of one source write the same bytes (R-1487) |
| the signatures of a type's conversions built at each question | the team | `getCoercionsTo`, the same text at `a874948ac` |
| candidates put in order by asking pairs | the team by a sort, the revival by a table of pairs, each pair at most once, `a3eba5067f`, 2026-11-08 | the team's `candidates.sortWith(moreSpecificCandidate)`, line 452; the sort crashed on such an order (F-334) |
| `=` with 26 declarations in the interpreter's library, and no `coerce` | the team | the grep above at `a874948ac`: 23 and 3; `coerce`: 0 and 0 |
| `=` with 107 and 53 `coerce` | the revival | the same at `e95e207f4e`: 67 and 40; 41 and 12. The number types became siblings that convert, and each declares `=` with each type that it is compared with |
| the four small integer types, +57 % of the checker's work | the revival, `e143d45f00`, 2026-12-20 | F-586 |

**Why it was written so.** The team's checker read the compiler's prelude: 12 declarations of `=` in `CompilerBuiltin.fsi`, one each in `CompilerLibrary.fsi` and `CompilerAlgebra.fsi`. For 14, one computation is 182 comparisons. The library with 26 was walk's, and walk does not run the checker. So the plain loop was cheap where it ran. The revival pointed the same loop at the library with 109.

**What the checker cost before, and each repair** (each pair on one tree and one host; the pairs do not compare with each other):

- 2026-09-23, `d28cf74d09`: 1,149 to 112 s, a type's parents and exclusions remembered (F-65).
- 2026-10-10, `3c67d5204b`: past its 900 s limit to 387 s, the subtype and exclusion answers shared (F-65).
- 2026-10-16, `ee6bfcb8d4`: 437 to 97 s, formulas, exclusions and type names remembered (F-235).
- 2026-12-22, the four patches, not landed: 201.8 to 84.4 s (the probe's report, section 1).

No test watches the amount of work, so each growth was found by a stage that had become slow. The probe asks for such a test with the repair (its section 8).

## 5. What is remembered, and for how long

**In memory, for one scope of the source** (a new `TypeAnalyzer` for each scope with type parameters of its own): normal forms of types, and the subtype and exclusion answers that read the scope (`types/TypeAnalyzer.scala:97`, `:430`, `:475`, `:639`, `:653-660`). The first memos are the team's.

**In memory, for the check of one file** (`typechecker/TraitTable.scala:38-39`, `:122-123`, `:143`, and the shared exclusions): a type by its name, a type's parents and exclusions, the subtype and exclusion answers that read no scope. All the revival's. The table is made anew for each file (`StaticChecker.java`, `new TraitTable(index, env)`), and the overloading check makes its own. So `FortressLibrary`'s interface and its component share none.

**Never:** the list of a name's signatures without duplicates, the conversions into a type, which of two candidates is more specific, whether a type converts to another. The patches keep the last three for one file's check, and make the first cheap.

**On disk, from run to run** (`analyzed_cache`): the checked tree of a whole file, valid while no source that it depends on is newer (F-589). It holds no small answer. Its faults, R-1610 to R-1619, are other faults: an entry that does not say what it was made from. No wrong verdict of the checker comes from the answers of this section.

**What the disk saves, counted:** `Seven` against the one library from an empty folder: 53.0 million steps for the interfaces that it reads, 2.86 for the program. From a filled one: 2.86. On the prelude: 3.44 and 0.05. A third compile with nothing changed ran no step of the checker.

## 6. Each kind of run

CPU shares are the checker's thread against the whole JVM, compile threads of the JVM included, one run each, with the load at 12 to 20; read them as orders of size.

| run | what is checked | what of it repeats an earlier run | the checker's share |
|---|---|---|---|
| `fortress run`, walk | nothing: `run` compiles nothing, and `walk` sets no type checking (`Shell.java:432-436`) | | 0 |
| one program compiled | its own file; the interfaces come from disk | not the file, if it was edited. But the comparisons among the library's own 109 declarations are the same in every program | ten lines: 0.87 of 6.5 s CPU, 13 %, on the prelude; 1.5 of 9.0 s, 17 %, on the one library. Of 39 programs of step 7's list in one JVM: 24.2 of 76.4 s, 32 %. Counted here |
| a library component compiled after an edit | the whole file, whatever the edit; after an edit of an interface, that one and all that import it, at any depth | all but what the edit reaches: `FortressLibrary` alone has 14,728 expressions | `CompilerBuiltin`, 7.2 of 42.2 s, 17 %; `FortressBuiltin` against the one library, 28.3 of 75.5 s, 37 %. Counted here. `FortressLibrary` not measured |
| the count stage | from an empty folder, 14 interfaces and the `FortressLibrary` component: 602.7 million steps | all but what changed in the checker or the library since | 96 %: of 13,348 samples of a recording, 473 are in the parser, name binding, the index and the cache (`architecture-debt-2026-12-22/evidence/phases.md`, M5). About 236 s at the last gate (F-240) |
| the distance stage | from an empty folder, the fourteen components and their interfaces | the count stage's whole work, 218 of its 400 s, in the same gate; the rest as above | as the count stage's, by reading: the same phases (F-111) |
| `testFast` | each program of the compiled test folders once, the library's interfaces from the JVM's own folder; before them the prelude three times and the one library's fourteen components once, from empty folders | the library's builds: the same sources as the tree's own caches | 58 programs of `compiler_tests/` in one JVM: 9.5 of 55.7 s, 17 %, counted here. The builds: not measured |
| `testSystem`, `testSpecData` | nothing, they walk | | 0 |
| step 7 | 464 programs against the one library and 3 against the prelude; before them the fourteen components once more | the fourteen: the third time after an earlier stage of the same gate | the 32 % above |

**In one gate the `FortressLibrary` component and its interfaces are checked four times on the same sources by the same checker**: the count stage, the distance stage, the onelibrary track and step 7 (the builds counted in `disk-caches-2026-12-22/REPORT.md`, 2.4). Three of the four are repeats. That is the disk's side: each stage starts from an empty folder by design. A shared, read-only library folder would drop them (that report's step S5, after S1).

**After the switch-over the share of runs that pay grows.** Every compile then reads the one library, and walk runs the checker too (P-12).

**A compile's largest other repeat is on disk.** A program with a numeral reads the library component's whole tree, 30.6 MB, 1.8 to 2.0 s of 5.5 to 5.9 s (F-583).

## 7. What the repair changes

- **Changes:** a signature is compared only with those of the same outline; a result that is dropped is not computed; the ranking, the conversions of a type and "does it convert" are answered once in a file's check; the pairs of the overloading check take a short way where nothing is generic. 113 lines added and 38 removed, in seven Scala files (`git diff --stat` after the four patches).
- **The library's check:** 602.7 to 130.4 million steps, the count stage 201.8 to 84.4 s. Answers equal: 6.4 million shortened answers computed again, no difference (the probe's section 5).
- **Programs, new here:** the 39 programs, 106.4 to 19.6 million steps, the same exit code for each. 33 compile and 6 are refused, before and after.
- **Leaves:** the rules and the verdicts; the disk caches; the four checks in a gate; the whole file as the unit of a check; expressions checked twice; each file's own tables. Of the 120.5 million steps that the library costs without the four small types, 27 are questions about pairs of generic declarations, whose parameters get fresh names each time, so that no memo answers them (the probe's section 7).
- **State:** patches in `perf-probes/checker-library-growth/patches/`; PLAN holds them as a rung for the next planning. Not run on them: `ant testOneLibrary`, the library track, the byte oracle.

## 8. The curator's picture, point by point

| the point | the evidence |
|---|---|
| the same work is done several times | yes: sections 3 and 6 |
| the results are not written to the cache, so they are computed again | two things. The results of a file's check are written to disk and used. The answers inside a check are not kept in memory. The cost comes from the second |
| a fundamental part is broken | it is fundamental: each call of each compiled program goes through it. It is not broken in its answers: no run shows a wrong verdict from this cause. It is wrong in its amount |
| each and every run pays | each compile and each check of the library, not `fortress run`, nor walk today. A ten-line compile pays about a sixth of its CPU time, the count stage nearly all of it |
| work on such parts pays off | yes, and at once: 24 lines take away 290 of 603 million steps; the count stage is 2.4 times faster |

## 9. Findings and hand-overs

**Defects.** None new. The slowdown has no ledger row; F-586 holds it.

**Sentences of the specification made false.** None.

**Decisions.**
- *The unit.* Steps, not seconds, for every comparison between two states; CPU seconds only for a share within one run. A batch ran on the machine.
- *The sample.* Every twelfth program of step 7's list that runs on the one library (39 of 464), and every twelfth of the 697 of the cache review (58). The mean of the first, 3.0 million steps, rests on one program, `FlatWeightsImmutableArray`, with 54.8 million; the median is 0.33. So I give no total for step 7.

**For FACTS.** F-595 (one use of `=`) and F-596 (what is kept, and which runs check), both added with this report; F-586's sentence on the unread half is corrected.

**Commands.**

    P=explorations/perf-probes/checker-library-growth/tools
    $P/build-shadow.sh /home/user/fortress-base42d OUT/shadow -i
    explorations/reviews/checker-explained-2026-12-22/count-compile.sh one OUT/caches OUT/out.txt Seven.fss OUT/shadow
    python3 explorations/reviews/checker-explained-2026-12-22/sums.py OUT/out.txt

The patched checker: the build's `scala_src` copied into a folder with a git repository of its own, the four patches applied there, and `build-shadow.sh` on that folder with the build's class path. The names in `counts.txt`: `pre` the prelude, `one` the one library, `p` patched, `b-` the samples, `plain-` without counters, `cb` and `fb` `CompilerBuiltin` and `FortressBuiltin`.

**Machine.** 4 CPUs, Intel Xeon at 2.10 GHz, family 6, model 207, 2100.000 MHz, booted 2026-12-22 10:35:46, JDK 25, `FORTRESS_THREADS=1`, my JVMs at nice 19, load 12 to 20.

**Rules for the skills.** None.

**Questions for the curator.** None.

**The page.** `explorations/coordinator/pages/checker-explained.html`, at https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm.
