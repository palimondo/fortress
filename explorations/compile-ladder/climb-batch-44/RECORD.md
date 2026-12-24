<!-- The record of climb batch 44, run 1 of explorations/coordinator/CLIMB-BATCH-44.md: the rungs C, J and D with their commits on main, what ran on the merged tree, the rows, the entries of FACTS with what keeps each sentence, each skeptic's repairs, the points to report, the item for the curator, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 44, run 1: the record

Three rungs of finished patches, C, J and D, each cut from `5f8704a944` on `main`. All three were approved by their skeptics and landed. No ruling was asked, and nothing was contested. The gather's head before its first commit is `d0b2d3534e`.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| C, the disk caches as the team's store of components | `rung-store-of-components` | `2c9f936ae8` | `7ab68ae34c` |
| J, a compile leaves nothing for the next one, and step 7 compiles in one JVM | `rung-one-compile-after-another` | `aeb4e6904c` | `29a40812a8` |
| D, the checker's choice of a call's declaration, a module whose answers are kept | `rung-checker-choice-of-declaration` | `40d6b4598c` | `a753eff0a0` |

Then `bcaa53be28`, which mends J's program `Repeat.java` for the merged tree. The code that the gate tests is `a753eff0a0`'s.

The order is C, J, D: J lands only with C and after it, and the batch's record and the rehearsal give the rest. The patches met at one place, the end of the case of a reference in `Functionals.scala`, D after J. The lines of D's `evidence/functionals-c-j-d-mended.txt` stand there, with the skeptic's `formed`, which the rehearsal's text lacks. Each rung's `record.md` was folded into the project's record and did not land.

The record's commits: `7fb220b09a` (new rows), `eb9e119ef3` (closes), `162ef198bb` (FACTS), `8bde893eaa` (cited lines), `d1095fe9dc` (PLAN), and this file's.

## What ran on the merged tree

At `a753eff0a0`, by the gather; nothing of it was run again.

- **The build:** `ant clean` once, since C renames a class (R-1680), `ant compileAll`, 'BUILD SUCCESSFUL', and `library-build.sh`, "the tree's two libraries stand, asked for in 253 s".
- **C and J together,** `ant testOnly`: `NeighbourCompilesJUTest` 14 tests, `SiblingFolderJUTest` 1, `FormulaJUTest` 6, `ComponentStoreJUTest` 26, no failure.
- **`Repeat.java`** on the 1,157 `.fss` files of `compiler_tests/`, each compiled five times in one JVM: 'DONE 1157 programs, 5 times each, 52 differ', in 7 min 58 s. No exit code, message or class file differs. 51 of the lines are a program's own api, which the first compile writes and a later one finds in memory. The last, at `NumeralAcrossComponentApi`, is no leak: the program before it in the list had this component checked for its facts, so its tree was in memory after `Repeat` had deleted the file. `Repeat.java` first had to be mended: it compared each component's jar byte for byte, times included, and it reset the numbers of opened types itself. It ran without that reset, so the run also shows that the store starts these numbers at each check.
- **D's test at the merged place:** `XXXIllFormedAtEachAlikeCall.test`, 'File IllFormedAtEachAlikeCall.fss has 6 errors.', 'OK (1 test)'.
- **What one rung keeps and another empties:** the gather read the places where the three share a file or a count, the fresh names, the opened types, the inference variables, the kept answers and the Java imports of a compile, and found none.

## The record's own runs

On `bcaa53be28`, against the prelude, in a private caches folder copied from the tree's.

- **The case of J.skeptic.1 with one declaration.** With `give[\T, U\](f: T -> U, y: U): U = y` and `one(x: ZZ32): ZZ32 = 1`, `fortress compile` takes `call(): Any = give(one, true)`, exit 0. With `two(x: ZZ32): ZZ32` and `two(x: String): String` it refuses `give(two, true)`: 'fits the call's arguments at more than one instance, [\String, OR(String,Boolean)\] and [\ZZ32, OR(ZZ32,Boolean)\], and no rule chooses one'. So the checker takes a value that is no value of the function's result type where the function has one declaration, and the refusal counts such instances.
- **What a compile with a numeral reads.** A component with `x: RR64 = 7`, compiled with `-Dfortress.astio.logfile=<file>`: five lines `R`, the `.tfi` of `CompilerLibrary`, `CompilerBuiltin`, `CompilerAlgebra`, `AnyType` and `Executable`, and one line `W`, its own tree. `CompilerBuiltin`'s `.tfs.facts` has 132,428 bytes and its `.tfs` 8,216,492. The jar's fingerprint has the lines `fact CompilerBuiltin fn coerce✎RR64 ...` and `fact CompilerBuiltin fn coerce✎ZZ32 ...`. The program prints 7.0.

## The review's runs

On `3db9439863`, whose code is `a753eff0a0`'s, each in a private caches folder copied from the tree's.

- **Code from a kept tree against code from a fresh check, with all three rungs in the tree.** Rung C's skeptic ran this without D, whose kept answers put one node into several places of a checked tree, and without J. All programs of a list compiled in one JVM, their jars deleted, and all compiled again in a second JVM, which then makes code from the trees that the store kept. The 1,295 programs of `compiler_tests/`, `library_tests/` and `other_compiler_tests/` on the prelude: 712 jars, and with the library's five `TOTAL jars 717, entries 9246, classes 7714, jars differing 0` (`jarcmp.py`). The 494 of step 7's list on the one library: 429 jars, and with the library's fourteen `TOTAL jars 443, entries 8085, classes 6225, jars differing 0`. Every exit code and every message is the same in both passes, that of `XXXImportExceptOperator` too, which varied before J.
- **The checker's switches and the store.** `fortress typecheck` of one program over one folder, first with `-Dfortress.analyzer.answers.cache=true` and then with `false`: 'Not in the store', then 'In the store', and nothing is checked. No switch `fortress.analyzer.*` is in an entry's name (F-589), so a comparison by a switch needs a folder for each setting. D's `check.sh` has two.
- **A refused link of a program that was edited too.** Five programs, linked, then the program's text and its part's changed, the part to one with an error, under names that sort before and after each other: `fortress link` is refused, and `fortress run` prints the text of the first link each time, 'prog one,  lib one'. The program's own code is made last.
- **Step 7 finds the library.** `fortress junit one_library_tests/OneLibraryComponents.test` over a copy of the gate's `onelib-jars`, as `suite-compiled/run.sh` asks: 'OK (14 tests)' in 17 s, and no new entry.
- **R-1430 again:** 'java.lang.NoClassDefFoundError: E#22$RTTIc', where the row had `E#160`.

## Rows

**Opened:**

| Row | Placeholder | Section | Claim, in short | Place in `PLAN.md` |
|---|---|---|---|---|
| R-1699 | NEW-D-1 | 7 | A quotient with a radix point that the numeral fold writes, `1.0/3.0`, is refused at `QQ` on both paths | phase 4, the checker's line |
| R-1700 | J's record, `?` | 2 | The order of an overloaded function's declarations decides whether a call that passes it beside an argument of its result's type compiles | phase 4, the checker's line, after the answer to J.skeptic.1 |

**Closed,** by C's commit: R-757, R-1540, R-1576, R-1611, R-1612, R-1613, R-1614, R-1615, R-1616, R-1617, R-1618, R-1619, R-1667, R-1684. By J's: R-882, R-1299, R-1607, R-1668. Each row names its test method. D closes none.

**Rewritten:** R-883 (three parses, not four), R-1225 (a link makes other code of a component), R-1242 (a compile that leaves no jar stops with an error); and five that the closes made false in part: R-354, R-368, R-885, R-1131 (another component's coercion is read as facts, whatever was compiled first) and R-1250 (its fix can be gated now). The review rewrote three more: R-705 and R-1456, whose methods D moved to `DeclarationChoice.scala`, and R-1430, whose two opened names have other numbers since C.

`ledger.py landing-check` prints no finding.

## Each skeptic's repairs

No ruling was asked.

- **C:** `6d93f56bff`, a refused link took the last good program away; `fbb4b0eb2f`, a failure of the checker on another component stopped the reader's compile; `47d88ecb52`, the byte oracle's `jarcmp.py` compared the store's jars by their hashes; `44f8ca9132`, the checker count's crash line of a text that comes back; `be9c80e078`, two sentences of the record.
- **J:** `167c426a31`, the JVM's identity hashes decided a call's verdict, since they were the hashes of inference variables; `ffed5c95bb`, which pair a refused overloading names; `69a74dcec9`, `Formula.stackLevel` left raised by an exception; `80f5482e1e`, two tests for R-1700; `408090567c`, a test that a phase inside another gives back its count, and `Repeat.java`; `aeb4e6904c`, the report and the record.
- **D:** `6c9e9bc5d6`, a kept answer gave one type node to all alike calls, so that of calls that make an ill-formed type only the first was refused; `e2a73ef57e`, the report, the record and the gather's text for the one conflict.

## Points to report

All land as they are. None holds the push, and each can be undone.

**What a program or a command now does otherwise:**

- **C.point.1.** A program that `fortress link` made runs with the library of its link until it is linked or compiled again. Before, a run took the library component compiled last. `ComponentStoreJUTest.testALinkedProgramKeepsItsParts`; rung C's `REPORT.md`, section 7, B.
- **C.point.2.** `fortress compile` compiles where it did not, and the other way round: a `touch` compiles nothing; a compile after a `typecheck` or after a source with an older date does; the last compiled of two programs of one name runs; a compile of a program with a numeral first checks the library component that declares its coercion, where the store has no facts of it. The same tests; rung C's `SKEPTIC.md`, "My programs".
- **J.point.1.** A call that passes an overloaded function of five or more declarations to a generic function can get another verdict than it got in a JVM of its own, now always the same one. `NeighbourCompilesJUTest.testTheVerdictOnACallOfManyInstances`; rung J's `SKEPTIC.md`, finding 1.
- **J.point.2.** Two kinds of refusal name something else than they sometimes did, always the same now: which pair of an overloading is wrong, and the refusal of `-a! -b` after an array literal. `testThePairsOfARefusedOverloading`, `testTheParseAfterAnArrayLiteral`.
- **D.point.1.** Where an ill-formed type is refused at an inner expression, a second error with the same words at an expression around it can be missing: 62 of 3,289 errors of generated programs. Every fault is still refused at its call. Rung D's `SKEPTIC.md`, section 3.

**The rest, by the rungs' lists:**

- **C, the team's code that a patch takes away or renames,** each with the place of its idea: rung C's `REPORT.md`, section 7, A. `GraphVisitor`, `ASTIO.deleteJavaAst`, `RepoState.getRewrites` and `Useful.convertList` stay and have no caller now.
- **C, repaired in the rung:** the checker count over a folder that is used again; a program's older parts beside a newer compile, which J's driver could have met; `jarcmp.py`. The sentences that the store makes false are below, for the skill writer and the coordinator.
- **J, a kept thing that a neighbour could still see:** `Resolver.noSpace`, the hashes of inference variables, the sets of `OverloadingChecker` and `Formula.stackLevel`, all repaired; and one left, under walk, where a second program prints the first one's Java import (F-632). No verdict of step 7 differs between the two drivers.
- **D, an answer or a message that changes:** two wrong choices of the patches as they came and the skeptic's third, all repaired before the landing, and D.point.1.

## The rungs that did not land

None.

## The item for the curator

| Id | Kind | Where |
|---|---|---|
| J.skeptic.1 | fork | `PLAN.md`, "Pavol's answers, in the order they are needed", "Fork: `give(hh, true)` ...", since the repair of R-1700 waits for it; default: refused |

It stays a fork after a second reading. The inference chapter lets the argument at `f` fix `U`, which gives one answer; but the checker takes the same call of a function with one declaration (above), and by that reading of the chapter two instances fit, which no rule ranks.

## The specification

No report lists a sentence made false, and the text did not change, so no PDF was built. "The new component shadows the old one" (`Specification/preliminaries/overview.tex:141-142`) was false of the implementation for a second compile of the first program and is true now.

## PLAN.md and review-queue.md lines that name a closed row

The command that the role gives prints ten lines, of which two have 33 and 28 KB. So this is its search with `grep -o` and 150 characters on each side, unchanged. The mention of R-1299 at the end of `PLAN.md:87` is this record's own, and right.

```
explorations/coordinator/PLAN.md:63: (`coordinator/CLIMB-BATCH-38.md`, "What the batch leaves out"). With it go R-1250, the wrapper's message that names the type and not the method, and R-1299, a refused Java import that stays in its JVM and fails every later link there.
explorations/coordinator/PLAN.md:85:ance.md`, section 2.2): R-1621, a covariant parameter accepted at an invariant place of an `extends` clause, with the keyword's checker piece (R-850, R-1607), future work (P-62). Climb batch 42d's gather adds (`compile-ladder/climb-batch-42d/RECORD.md`), from its rung V, a settled fix, the disambiguator b
explorations/coordinator/PLAN.md:87:eptic.2, settled by `Specification/basic/expressions/throw.tex`, "Throw Expressions", whose subexpression need only be a subtype of `Exception`); and R-1540, the one library's `FortressBuiltin` compiled alone with the other thirteen components' jars present writing 8 of its 49 classes otherwise than its c
explorations/coordinator/PLAN.md:87: planning (`coordinator/CLIMB-BATCH-42.md`, section 5). Climb batch 42c's gather adds (`compile-ladder/climb-batch-42c/RECORD.md`), from its rung K4: R-1576, one source compiled by one build giving two sets of class files, a numeral at a built-in number type a constant only where `analyzed_cache` holds, n
explorations/coordinator/PLAN.md:87: declares the coercion; the cause is measured, the numeral fold's read of that entry, which answers nothing where it is missing or stale (F-347), and R-1540 has the same cause, so one fix takes both (settled by F-354's rule that one source compiled by one build gives one set of class files; the way, `revi
explorations/coordinator/PLAN.md:87:ure `compiler_tests/XXXGenericOperatorSlash` (C6.skeptic.2, settled by `Specification/basic/operators/operator-app.tex`, "Operator Names", and walk). R-1668, from the probe of the facts that a component publishes: a program's class file holds a part of its folder's name where the folder's path begins with
explorations/coordinator/PLAN.md:87:of an unmapped Java type that does not name the method, can land with its test, since a refused import no longer reaches the next program in its JVM (R-1299 closed); a gated test of R-368's refusal is owed beside it.
explorations/coordinator/PLAN.md:97:- The limits of the natives' rewrite that stand: R-882, R-883, R-884 and R-886, with the next rung that edits the rewrite; R-885 is review-queue item 347 (closed at the cleanup of 2026-11-05: coordinator)
explorations/coordinator/PLAN.md:189:d:1292`), the postfix test owed by climb batch 37b, R-931 and R-849, the javadoc of `OWN_OPERATIONS`, R-304 with R-1203 and R-1204, R-701 with R-867, R-882 to R-886, R-82, R-896, R-480's compiled test, R-1354, R-440, and the cover test made reusable. Each row's clause gives its dependencies; among the ro
explorations/coordinator/PLAN.md:196:ere its idea lives on in what replaced it (P-210). The defects that the reviews found and a program shows are R-1602, R-1603, R-1604, R-1605, R-1606, R-1607, R-1608 and R-1609, none with a gated test yet, all eight taken by climb batch 44: R-1607 by its rung J, the others by the rungs A, E and G of climb 
explorations/coordinator/PLAN.md:234:- **The names work and the prelude's deletion** (phase 4, step 4), with what goes with them (N5, R-368, R-1250, R-1299, R-321, the compiled fold of the one library's numeral coercions, the prelude's defects that retire with it, R-965, `GCD` and `LCM` on `ZZ`, the wall
explorations/coordinator/PLAN.md:318:e in `coordinator/CLIMB-BATCH-20.md`, section 4: open among them, R-665, R-691, R-697, R-700, R-714, R-716, R-717, R-719, R-725, R-728, R-755, R-756, R-757, R-762, R-763, R-764, R-776, R-777, R-778, R-779, R-781, R-785 and R-787, R-788, R-789; climb batch 37 closed R-768 and R-790 (`bdee2a4c6`, `e0b8983d
explorations/coordinator/review-queue.md:906:- **180, A compile after a typecheck writes no jar.** R-757 holds it, among phase 3's candidates in PLAN; its repair is a tool fix with no decision in it.
explorations/coordinator/review-queue.md:1334:atch 25's rung U (`f7a33b97b`), the next rung that edited the rewrite, took the steps: it probed the seven limits, filed the five that a run shows as R-882, R-883, R-884, R-885, R-886, and wrote R-865's `XXX` test (`ProjectFortress/compiler_tests/XXXNativeHelperLocalFunctionCompiled.test`). Stale by the 
explorations/coordinator/review-queue.md:1334:026-11-03", "Climb batch 24, listed for his review", H.worker.1 and the rewrite's limits; `compile-ladder/rung-natives-unsigned/REPORT.md`; R-865 and R-882, R-883, R-884, R-885, R-886.
```

## The pass

**FACTS, new:** F-629 (a linked program's parts), F-630 (another component's facts), F-631 (the team's rules for a store), F-632 (a compile after another in one JVM), F-633 (the kept choice of a declaration), F-634 (`RationalTest`'s check), F-635 (`ExpressionWalker`).

**FACTS, rewritten for what changed:** F-589 whole; F-17, F-22, F-97, F-100, F-101, F-106, F-113, F-232, F-237, F-298, F-309, F-347, F-354, F-381, F-449, F-521, F-522, F-562, F-583, F-586, F-588, F-590, F-591, F-596. F-404, which rung C's record names, needs no change.

**FACTS, only cited lines or names:** F-78, F-334, F-365, F-366, F-383, F-408, F-444, F-456, F-483, F-490, F-492, F-502, F-503, F-549, F-556, F-557, F-558, F-561, F-563, F-565, F-572, F-574, F-593, F-599, F-603. F-519 stays, whose lines are those of the code that it names.

**POSITIONS:** P-211, its two sentences on the caches: the design is chosen and built. What it decides did not change.

**Sentences of my own, and the question that keeps each** (would a worker act otherwise without it, or misread another; or is it the evidence):

| Entry | Sentence | Kept by |
|---|---|---|
| F-17 | A compile that leaves no jar stops with an error, read in the code | a worker would go on checking the five jars after each library order |
| F-101 | The script starts from its folder whatever was edited since | a worker would empty the folder after an edit |
| F-113 | The three places of the folder's name, and that a harness's own `-D` does not reach the `run` step | the entry said the opposite of the scripts' new rule |
| F-232 | An inference variable's hash is its number, since the solver takes the first solution of a set | a worker would give a new kind of node a bare `Object` again |
| F-309 | Each command of the compiled path starts with no Java class read; under walk the readings last | "once per JVM" was false for a compile |
| F-449 | A deleted or overwritten jar is made again by the next compile or link | the entry said that neither command looks |
| F-583 | A small program's compile time is not in the read of the library's tree | older measurements in the reports name that read |
| F-589 | A compile gives what a compile from nothing gives | without it a worker empties a folder to be sure |
| F-589 | The checker's switches are in no name | a worker would compare a check with its own kept result |
| F-596 | Step 7 finds the library in its copy of the tree's caches | the entry counted a check that the gate does not make |
| F-521 | From when on the registry knows the classes that a writer has begun | since J the code generator's start again with each jar |
| F-590 | The code generator makes the same class files of a tree read back; its two counts | the evidence, on both libraries, that the older comparison lacked |
| F-596 | A component whose facts another's compile reads is checked in its midst | "its own file alone" would mislead about a compile's time |
| F-630 | The limit on class headers | "only as facts" would be false of stack-map frames |
| F-631 | The revised chapter leaves link and upgrade to later, and the components chapter keeps them | a worker would think that the design is gone |
| F-632 | The merged tree's 1,157 programs | the evidence for C and J together |
| F-634 | 0.7 of the 0.9 s are the body, and three quarters of these the 222 questions | the draft gave three quarters of the whole |
| F-97 | A program at which the JVM ends has failed, or is `MISSING` after a kill for memory | the two are read differently at a red gate |

**Rules of work, for the skill writer:**

- `ledger.py close` takes no unit-test class as `--test`. Close with `--test none` and a `--note` that names the test method, then `rewrite` the row with the class's path as its reproducer.
- `-Dfortress.analyzer.answers.cache=false` turns off every answer that `TypeAnalyzer.kept` keeps. A program checked with and without it shows what a key leaves out, with no second build, but only with a caches folder for each: the store does not name the switch, and gives the second check the first one's entry ("The review's runs"). A change of a kept answer's question needs a program that asks two almost alike questions, since the test folders hold almost none.
- `-Dfortress.astio.logfile=<file>` lists the trees that a command reads and writes. The facts and the jars are not in it.
- A class folder of another tree at the head of the class path changes the library that a compile reads: pass `-Dfortress.autohome=<tree>` (`explorations/perf-probes/rational-compile/REPORT.md`, "7. Findings").
- `ant testOnly` on `ComponentStoreJUTest` writes its programs into the tree's own caches, and an alias for `CacheAsks` into `default_repository/caches/global.map`. The suites have caches folders of their own.

**Terms that a reader of these entries needs:** *fingerprint*, the lines beside a kept entry that say what it was made from; *the store*, the entries of `analyzed_cache/`; *facts*, what a component publishes of its functions' bodies for other components' code; *parts*, the folder of links that a linked program runs with; *kept answer*, an answer of the checker that an alike question gets again.

**From rung C's record, for the skill `fortress-repo`:**

Each line gives the place, by the text at `5f8704a944`, and what holds now.

| place | now |
|---|---|
| `SKILL.md:104` | `bytecode_cache/`: for each component's name a link to the jar that it means now; for a linked program the folder `P.parts` with links to its parts. The jars lie in `analyzed_cache/`. |
| `SKILL.md:106` | `<hash>` is the hash of all that the entry was made from. An entry holds no path of its tree, so a copied caches folder serves another tree as it is. |
| `build-and-caches.md:53` | A command uses an entry only if it was made from these very sources, by this very build, with this library. No date counts: `touch` compiles nothing. To force a compile, change the text or remove `analyzed_cache/P-*`. |
| `build-and-caches.md:57` | Entries of another build are never found. The build still empties the two caches folders, because `fortress run` compiles nothing. |
| `build-and-caches.md:74` | The property does the same as the variable, if it is in `JAVA_FLAGS`. |
| `build-and-caches.md:83` | goes: `link` makes the library order's class files. |
| `build-and-caches.md:107` | `fortress run` runs the program of that name that was compiled last. |
| `build-and-caches.md:128` | After an edit of a library body, compile that component. A program made by `compile` then runs with it. A program made by `link` keeps the old one until it is linked or compiled again. A program whose numeral's coercion changed gets other code at its next compile. |
| `build-and-caches.md:129`, `:131` | After an edit of a library `.fsi`, compile the library again: `library-build.sh`, or `link` your program. No `touch`. |
| `build-and-caches.md:150` | goes: no writer leaves half an entry. |
| `build-and-caches.md:151` | A deleted or overwritten jar is made again by the next compile or link of its component. |
| `build-and-caches.md:152` | A compile that is refused leaves the last good code in place, for a program too. |
| `worktrees.md:4` | The seeding copies the caches and rewrites nothing. |
| `tests-running.md:109` | `harness-one.sh` starts from its kept folder, and only what changed is made again. |
| `compiler.md:200` | The early phases need no folder of their own: what they leave is never taken for a finished entry. |
| `compiler.md:217` | `jarcmp.py` compares the jars that the names in `bytecode_cache/` lead to, and leaves out the store's own files, whose names hold the build's stamp. |
| `compiler.md:214` | A failed compile leaves the last good program in place, and a run runs that one. |
| `compiler.md:235` | Keep the fresh copy: the store names what the edited class makes by the build's stamp. If the copy holds P already, remove its `analyzed_cache/P-*`, or P is not compiled again. |

New for "Symptoms": `diff` of two `.fingerprint` files says why a unit was made again, and `ls -l bytecode_cache` shows what each name means. New for the Java: a static field of `ProjectProperties` is a property of every `.test` file, so give it no command's name (NOTES.md, section 9, "Defects", 1).

**From rung J's record, for the skills:**

- `fortress-repo`, `tests-writing.md`, "How a defect is recorded": the paragraph on an `import java` that the compile refuses falls. Such a refusal can have a gated test now. Evidence: R-1299's test.
- `compiler.md`, "Natives": the paragraph "The rewrite runs only in a JVM that has made a Fortress repository" becomes: `parse` and `api` never rewrite a body, so they pass a misspelt helper; test a binding with `compile`. "In a suite, the result of `parse` or `api` depends on whether a compile ran earlier in the same JVM" falls.
- `tests-running.md`, "The two suites": the onelibrary track starts first. The misc track is the one that starts when another ends.
- `gate.md`, "The suite on the compiled path": the step takes about 15 minutes, not 30 to 65. NOT-STARTED and COMPILER-JVM-FAILED are red too; COMPILES, SLOW and JVM-ENDED are not red by themselves (`tools/suite-compiled/README.md`, "The compiles in one JVM").

## Left for the coordinator

From `coordinator/CLIMB-BATCH-44.md`, "After the landings", what no stage of this run does:

- `process-engineering/record-growth/rungs.csv`: C and J at phase 6, D at phase 4, by the batch's table.
- P-150 takes its exception: one step of the gate keeps one JVM for its compiles.
- The class check, `coordinator/tools/link-check/`, over the jars that this run's gate kept, and as a step of the gate, report only.
- The places that still empty a caches folder, one by one (P-211; `reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 6), but for the build's own, which waits for the check at `run`.
- `PLAN.md`: run 1's line under phase 6; "The disk caches" and "The checker's speed" in their landed form; "Where we stand"; the lines above that name a closed row. What the store does not build yet stands in `reviews/component-store-design-2026-12-23/NOTES.md`, section 7.

From rung C's record, for the coordinator's files:

- `explorations/coordinator/batch-roles/gather.md:30`: the `touch` after an edit of a library's `.fsi` goes; `library-build.sh` finds what changed.
- `explorations/coordinator/climb-batch-workflow.md:90`: the item on the `touch` goes with it.
- `explorations/coordinator/tools/old-fortress.sh:8-9`: "since it would read entries that another library made" becomes "since a name of `bytecode_cache/` means one library's code", and the sentence on the paths goes.
- PLAN.md, "The disk caches": done. What is not built stands in NOTES.md, section 7.

And from this record:

- Two older notes describe the judging by dates and the renaming of a copied folder's entries: `coordinator/process-engineering/cache-sharing.md`, "Code facts that decide the design" and "Recommended recipe", and `coordinator/process-engineering/build-efficiency.md:50` and `:246`. F-100, F-101 and F-589 say what holds.
- F-53 and F-240 name climb batch 43's gate as the last landed one; they take this gate's values after the landing.

New rows without a line in `PLAN.md`: none.

Defects read in the code, with no run that shows them:

- `fortress run` of a program that was only compiled can meet a library component that was compiled since against another api (F-589's limits). Its repair is in PLAN, "The disk caches", (1).
- The checker still checks an expression twice more at a refusal, 'Repeat calculation for debugging' (`scala_src/typechecker/STypeChecker.scala:571-572`). Rung A of run 2 takes it.

Measured, and left without a row, since no verdict or value differs: under walk a second program in one JVM prints the first one's Java import (rung J's `SKEPTIC.md`, "What stays open").

## Revival changes, for the skill writer

### Rung C (`rung-store-of-components`)

**The change.**

- *Dates.* The team's repository took a kept analysis if no source under it was newer, "a hashcode of the last-seen build" where a date said nothing (`repository/GraphRepository.java`, `OutOfDateVisitor`, at `a874948ac`). Revived Fortress names each kept component and api by the hash of all that it was made from, and never judges one by its age. So a compile gives what a compile from nothing gives, whatever ran before (`repository/ComponentStoreJUTest`).
- *Two components of one name.* The Working Draft says that the new one "shadows the old one" (`Specification-1.0-frozen/preliminaries/overview.tex:169-170`) and elsewhere that a fortress holds no two of one name (`basic/components/apis.tex:210`). Taken: it shadows, as the revised specification says (`Specification/preliminaries/overview.tex:141-142`; `testTheLastCompiledOfTwoProgramsOfOneNameIsThere`).
- *An edited api.* The Working Draft refuses a second api of a name while a component refers to the first (`Specification-1.0-frozen/preliminaries/overview.tex:285-292`). In revived Fortress the edited api lies beside the old one: what is compiled now uses the new one, and what was linked before keeps the old one with its code. A library could not be written under the team's rule.
- *A link.* The team's linker of 2012 wrote the name of the implementing component into the jar in place (`linker/Linker.java`, at `a874948ac`). Revived Fortress makes a new entry, as the team's script `bin/comp/flink` made a new component, and a linked program keeps its parts until it is linked or compiled again (`testALinkedProgramKeepsItsParts`).
- *Facts of another component.* By the team's paper a check reads "only information in that API or component plus information imported from APIs" (`Papers/Dispatch/body.tick:2093-2096`). That holds. The code generator also takes facts that the api does not state, such as the body of a numeral's coercion, and each is in the name of the code that took it (`compiler/codegen/ComponentFactsJUTest`).

The reason: the program that runs must be the one that was written last, and an incremental build must give what a build from nothing gives.

**Provenance.** Climb batch 44, run 1, rung C. The curator chose to extend the team's store at 17:15 UTC on 2026-12-23, after the comparison `explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md`. The design is `explorations/reviews/component-store-design-2026-12-23/NOTES.md`; the facts and the opened names came from the revival's own repair, `explorations/perf-probes/disk-cache-record/REPORT.md` and `explorations/perf-probes/component-summary/REPORT.md`.

### Rung J (`rung-one-compile-after-another`)

Revival change: none

No rule of the language changes. One kind of call can get another verdict than before in a JVM of its own: one that passes an overloaded function of five or more declarations to a generic function, where the solver has several solutions. The JVM's hashes chose among them; now the numbers of the inference variables do, always alike. What changed is what one compile left in the compiler for the next one, which no source of the team describes.

### Rung D (`rung-checker-choice-of-declaration`)

Revival change: none. Every program is accepted or refused as before, with the same messages, but for a second one for a fault that is still reported inside its place, and the same class files. The change is how often the checker asks a question.
