<!-- The switch-over's inventory at climb batch 41's code (`b8fccfd90d`), 2026-12-14, a measuring probe for the curator's question what it would cost to finish the switch-over now: the compiled checker over every library component and api outside the distance's fourteen by F-290's own method, re-measured on climb batch 22's code beside it; the code generator behind it; the compiled tests' exposure to the prelude, by greps; the names work's fixed inventory checked item by item; what runs today, cited; and the decision frame. Run by an Opus worker against the base build `/home/user/fortress-base41` (read only, private caches) and a worktree of its own at `e0ec620a9`, `/home/user/fortress-swinv22`, built and removed after; no source of the original tree changed. -->

# The switch-over's inventory, at climb batch 41's code

## In short

- **The library outside the fourteen is where climb batch 22 left it.** By F-290's own driver, on `b8fccfd90d`: **605 distinct component errors in 25 of the 38 components** outside the distance's fourteen, **100 api errors in 9 apis** (each counted to its api's first failing stage), and **19 crash rows**. The same run on climb batch 22's code gives **623 in 30 components, 92 in 10 apis, 25 crash rows**, F-290's 624, 92 and 25 within the stage's known run-to-run variation of 2 to 4. The two that F-290 counted and the distance now holds, `CovariantCollection` and `OneShotFlag`, read 0 inside it.
- **No component went to zero untouched.** Five left the list, each by work aimed at it: `File` and `FileSupport` (the reader rung and `8b04e74170`), `System` (the string and system natives), `CovariantCollection` and `OneShotFlag` (taken into the distance, F-288). `SetClosure`'s two errors dissolved under checker changes, and it now crashes the compile instead (a new row draft below). `Pairs` went from 0 to 1. Of the 623 sites, 523 stand by a loose key, 100 are gone and 82 are new; nobody saw the move.
- **The arrays work did not reach this part of the library.** 374 of the 605 are the classifier's OT, one-off body errors, and 126 its NM, members that a trait or api does not declare. The big shared classes that the distance campaign cleared hardly occur here. By hand: 132 missing members, 112 declared types that the body does not meet, 199 other refused calls, and the rest small (section 1.4). They come to about 336 distinct root keys. `Reflect` and `ReflectiveQuickCheck` hold 63 of the 605 and stay on walk by the curator's decisions (P-58's exception, P-177).
- **Behind the checker, the code generator takes a clean component.** Under the one library, the tolerant driver compiles 8 of the 9 checker-clean components that have declarations whole. `Tuple` loses one declaration to a `case` inside a generic function (a new row draft). `FortressLibrary`'s 554 declarations all compile.
- **The switch-over itself needs none of the 25 dirty components.** No gated compiled test links or runs one: `one_library_tests`' three `PureList` programs only compile, against its clean api. MicroGPT reaches one, `FortressAst`, through the APL grammar's api; its one error is the component's export check, and the APL program runs compiled (F-491). Checker-cleaning them is library completeness, separable from the switch.
- **The compiled tests' exposure, by grep:** 75 programs (61 run by a `.test`) of the prelude's corpora name a prelude spelling:
  - R-348's reversed operators: 11 programs, 158 lines;
  - `CompilerSystem`: 27 live importers of F-293's 28;
  - `CompilerBuiltin` or `CompilerAlgebra` by name: 4;
  - the prelude-only types `JavaString`, `ZZ32Vector` and `StringVector`: 26;
  - `Character` or a bare `Nothing`: 11;
  - `shift` as a binder: none.

  Beyond these: 484 `.test` files pin a diagnostic, 35 of them naming a library type. Step 7 runs 110 of its 408 programs under the prelude only. Nothing has run the prelude's 2,463 compiled JUnit tests under the one library.
- **The names work's fixed inventory is half struck.** The carriers, the rehearsal's W4, W5 to W11 and W15 to W16 are done (F-396, rows FIXED). What stands is mechanical but wide:
  - 29 source files name the prelude, and 20 branch points on the world flag sit in 10 files;
  - the trait table's search;
  - the first set of run-time classes;
  - the library order;
  - three decisions owed: `CompilerSystem`, R-320, and the tuple rendering.
- **The decision frame, in rungs and batches**, a batch being one landing of 4 to 6 rungs:
  - the names: 4 to 7 rungs, 1 to 2 batches;
  - the tests' move: 1 to 3 batches, unsized until one report-only run of the prelude's tracks under the one library (probe X), about one session;
  - the switch in all: 2 to 5 batches, the old estimate's range, but now mostly tests where it was mostly carriers;
  - checker-cleaning the 23 components not kept on walk: 16 to 25 rungs, 4 to 6 batches if done alone, each rung touching only its own component.
- **My read:** run both, the switch-over rungs beside the representation rungs, with the library's clean-up as filler and the full-library sweep added now as a report-only monitor. It costs about 64 s more in the distance stage's run (section 5).

## 1. The library under the checker, re-measured by F-290's method

### 1.1 How

F-290's method is the distance stage's driver over the components outside the distance's list, in one JVM (`reviews/phase3-exit/zero-audit.md`, "A.2 Scope"). `sweep.sh` beside this report runs the gate's own stage script (`explorations/coordinator/tools/distance/run.sh`) unchanged but for its target list:

- `Library/FortressLibrary.fss` first, so that its apis, at any depth, are checked with every stage as in the stage;
- then every component of `Library/` and `ProjectFortress/LibraryBuiltin/` outside the stage's fourteen, the compiler's four files and `GeneratorLibrary`, in name order;
- then a two-line program, `ExecutableProbe.fss`, so that `Executable`, the one api without a component, is checked.

F-290's census put no `FortressLibrary` first. The re-run on climb batch 22's code below shows that this changes none of its numbers.

    # today, against the base build (nothing written in it; caches and shadows in the scratch folder)
    explorations/perf-probes/switchover-inventory/sweep.sh /home/user/fortress-base41 <out>/sweep.txt <out>/sweep <out>/ExecutableProbe.fss
    # climb batch 22's code (e0ec620a9, the zero audit's), in a worktree built for it, with that tree's own distance tools
    DISTANCE_TOOLS=/home/user/fortress-swinv22/explorations/coordinator/tools/distance \
      explorations/perf-probes/switchover-inventory/sweep.sh /home/user/fortress-swinv22 <out>/sweep22.txt <out>/sweep22 <out>/ExecutableProbe.fss

Settings:

- Both runs read `### order=check setting=... (extendsObject=false compiledExpr=true)`: today the default `compile` setting, which follows `Shell.useCompilerLibraries()` and has the switch off; then the old script's default `any`.
- Both exit 1 with `#total none`, as F-290's census did, since `Avl.fss` stops before the checker: 'File Avl.fss has 25 errors.' (R-830). The counts below are `errors.py`'s distinct errors.

The tables are `sweep-b8fccfd90d.txt` and `sweep-e0ec620a9.txt` beside this report, today's sites one a line in `sites-b8fccfd90d.tsv`.

    today:        # 605 distinct errors from 1 runs; 696 raw error lines        #seconds 141  FortressLibrary 77
    climb b. 22:  # 623 distinct errors from 1 runs; 692 raw error lines        #seconds 164  FortressLibrary 110

### 1.2 The counts against F-290

| | F-290 (climb batch 22) | re-run on climb batch 22's code | today (`b8fccfd90d`) |
|---|---|---|---|
| components checked | 40, and `Avl` stopped | 40, and `Avl` stopped | the same 40: 38 outside the fourteen, and `CovariantCollection` and `OneShotFlag` inside them |
| distinct component errors | 624 | 623 | 605 |
| components with errors | 30 | 30 | 25 |
| api errors, to each api's first failing stage | at least 92 in 10 apis | 92 in 10 | 100 in 9 |
| crash rows | 25 | 25 | 19 |
| `Executable`'s api | not checked | 0 | 0 |

Per component, with today's hand kinds (section 1.4) and the code generator's results under the one library (section 1.5):

| component | errors, climb batch 22 | errors, today | api, cb22 → today | crash rows, cb22 → today | today's hand kinds | code generator today, OK / refused |
|---|---|---|---|---|---|---|
| Random | 63 | 71 | 40 → 40 | 0 → 0 | OVL 4, ARR 16, MAY 6, NUM 13, API 5, BND 2, DCL 12, CAL 13 | 15 / 33 |
| PureList | 35 | 65 | 6 → 0 | 6 → 1 | EXP 1, MAY 5, NUM 1, API 10, DCL 15, CAL 33 | 41 / 44 |
| SkipList | 57 | 57 | 0 → 0 | 0 → 0 | EXP 1, OVL 4, MAY 1, API 18, DCL 10, GEN 3, CAL 20 | 15 / 23 |
| QuickCheck | 48 | 53 | 10 → 18 | 0 → 0 | EXP 1, OVL 10, MAY 3, NUM 4, BND 3, DCL 6, INF 1, CAL 25 | 94 / 63 |
| Sparse | 35 | 41 | 16 → 16 | 0 → 0 | EXP 1, ARR 11, NUM 2, BND 2, DCL 14, CAL 11 | 6 / 18 |
| Heap | 40 | 40 | 0 → 0 | 0 → 0 | EXP 1, MAY 4, API 10, BND 10, DCL 2, GEN 6, CAL 7 | 15 / 13 |
| PrefixSet | 38 | 38 | 2 → 4 | 0 → 0 | EXP 1, API 11, BND 3, DCL 6, CAL 17 | 13 / 26 |
| ReflectiveQuickCheck | 63 | 38 | 0 → 0 | 0 → 0 | EXP 1, API 13, DCL 5, INF 1, CAL 18 | 17 / 20 |
| Generator2 | 35 | 35 | 0 → 0 | 1 → 1 | EXP 1, API 9, BND 2, DCL 7, INF 7, CAL 9 | 19 / 17 |
| IntMap | 33 | 34 | 2 → 2 | 0 → 0 | EXP 1, API 4, DCL 24, CAL 5 | 17 / 24 |
| PrefixMap | 29 | 29 | 6 → 8 | 1 → 1 | EXP 1, OVL 4, API 11, BND 1, DCL 1, GEN 1, CAL 10 | 12 / 15 |
| Reflect | 29 | 25 | 0 → 0 | 0 → 0 | EXP 1, OVL 3, API 10, DCL 2, CAL 9 | 34 / 23 |
| Lazy | 15 | 15 | 0 → 0 | 0 → 0 | EXP 1, API 13, DCL 1 | 7 / 4 |
| Map | 15 | 15 | 0 → 0 | 1 → 1 | EXP 1, API 2, DCL 1, CAL 11 | 19 / 14 |
| Relation | 9 | 13 | 2 → 6 | 0 → 0 | EXP 2, OVL 1, BND 6, DCL 1, CAL 3 | 12 / 19 |
| Set | 11 | 11 | 0 → 0 | 0 → 0 | EXP 2, OVL 1, API 4, BND 1, DCL 2, CAL 1 | 19 / 13 |
| CaseInsensitiveString | 7 | 7 | 0 → 0 | 0 → 0 | API 6, DCL 1 | 1 / 8 |
| FortressAstUtil | 7 | 7 | 0 → 0 | 0 → 0 | API 2, CAL 5 | 2 / 12 |
| ChunkedSparseArray | 5 | 4 | 0 → 0 | 0 → 0 | API 3, DCL 1 | 7 / 6 |
| Format | 2 | 2 | 0 → 0 | 13 → 13 | API 1, CAL 1 | 17 / 22 |
| FortressAst | 1 | 1 | 0 → 0 | 0 → 0 | EXP 1 | 275 / 0 |
| Pairs | 0 | 1 | 0 → 2 | 0 → 0 | DCL 1 | 16 / 0 |
| QuickSort | 1 | 1 | 0 → 0 | 0 → 0 | BND 1 | 6 / 2 |
| Shuffle | 1 | 1 | 0 → 0 | 0 → 0 | CAL 1 | 2 / 10 |
| Treap | 1 | 1 | 0 → 0 | 0 → 0 | EXP 1 | 15 / 0 |
| Avl | 0 | 0 | — → — | 0 → 0 | — | — |
| Constants | 0 | 0 | 0 → 0 | 0 → 0 | — | 3 / 0 |
| Containment | 0 | 0 | 0 → 0 | 0 → 0 | — | 4 / 0 |
| CovariantCollection | 12 | 0 | 0 → 0 | 2 → 0 | — | — |
| File | 2 | 0 | 4 → 0 | 0 → 0 | — | 4 / 0 |
| FileSupport | 24 | 0 | 0 → 0 | 0 → 0 | — | 6 / 0 |
| FortressSyntax | 0 | 0 | 0 → 0 | 0 → 0 | — | — |
| Generator22D | 0 | 0 | 4 → 4 | 1 → 1 | — | 11 / 48 |
| OneShotFlag | 1 | 0 | 0 → — | 0 → 0 | — | — |
| Reader | 0 | 0 | 0 → 0 | 0 → 0 | — | 3 / 0 |
| SetClosure | 2 | 0 | 0 → 0 | 0 → 1 | — | 8 / 5 |
| StatDigest | 0 | 0 | 0 → 0 | 0 → 0 | — | 2 / 0 |
| System | 2 | 0 | 0 → 0 | 0 → 0 | — | 9 / 0 |
| Testable | 0 | 0 | 0 → 0 | 0 → 0 | — | — |
| Timing | 0 | 0 | 0 → 0 | 0 → 0 | — | 4 / 0 |
| Tuple | 0 | 0 | 0 → 0 | 0 → 0 | — | 12 / 1 |
| **total** | **623** | **605** | **92 → 100** | **25 → 19** | | |

Notes on the table:

- `Avl` stops before the checker on both trees, with 25 errors (R-830).
- `Generator22D`'s component crashes on both, 'Generator22D.fsi:87:33 Type is not inferred' at the api extraction, then `NoSuchElementException`, so its 0 is not a clean result.
- `SetClosure`'s 0 today is a crash at the stage that checks for intermediate nodes (section 1.3).
- An error printed by several components is counted under the first by name, as the stage's `#unit` rows count it.
- The code generator's column counts declarations, the refused ones including those the driver refused before generation (`PREFAIL`). In a component with checker errors, most refusals are their consequence ('OptionUnwrapException', 'Can't compile Juxt', 'Missing type information').

### 1.3 Which went to zero, and what dissolved them

Six components of F-290's 30 now read 0. Five were touched by work aimed at them, and the sixth is not clean:

| component | then | dissolved by |
|---|---|---|
| `CovariantCollection` | 12 and 2 crashes | taken into the distance's list (F-288), cleared there; its crash, 'Must provide type for initializer', is R-837's, fixed by `412121e44a` |
| `OneShotFlag` | 1 | taken into the distance's list (F-288) and cleared there |
| `File` | 2, api 4 | P-164's reader rung (`71d1018d1b`, `File` and `Reader` plain components) and `8b04e74170` ('The library's File reads under the checker'); F-475 |
| `FileSupport` | 24 | `8b04e74170`; F-475 |
| `System` | 2 | the string family's helpers (`93884be8d3`) and `System`'s own natives (`8ff5cb7ffd`); F-321 |
| `SetClosure` | 2, 'Cannot infer type for function closureLoop … because it has reference cycle' | no edit of the file since (`git log e0ec620a9..b8fccfd90d -- Library/SetClosure.fss` is empty). A checker change between the two trees, not bisected, removed the refusal. The checker now leaves the two local functions without a return type, and the compile of the component dies (drafts 1 and 2 below) |

Nothing else moved to zero. Where untouched files moved, the checker's or another component's change moved them:

- `Reflect` 29 → 25 and `Sparse` 35 → 41, both with no commit on the file. `Sparse`'s rise is the array family's new bound: 'Ill-formed type: Vector[\N,n\] The static argument N does not satisfy the corresponding bound MultiplicativeRing[\N\]'.
- `Pairs` 0 → 1 and its api 0 → 2: 'For singleton, the return type of … Map.fsi:96 should be a subtype of …', an overloading return-type check across imported apis.
- `PureList` 35 → 65: R-837's fix dissolved its five crashes, four object declarations 'Cannot handle (LValue …)' and the thunker's, and the checker now reaches the code behind them. This is the distance campaign's lesson again: "a fix of an early error can raise it" (the `fortress-repo` skill, compiler part).
- Among the touched ones: `ReflectiveQuickCheck` 63 → 38 and `QuickCheck` 48 → 53 under the number-type and conversion rungs (`f6e24650e7`, `dad1b1c96f` and others), `Random` 63 → 71, `Relation` 9 → 13 under P-189's CONVERSE rename (`7bb4fe9fc9`).
- The apis: `QuickCheck` 10 → 18, `Relation` 2 → 6, `PrefixSet` 2 → 4, `PrefixMap` 6 → 8; `File` 4 → 0 and `PureList` 6 → 0.

By an exact key (file and message with every span cut), 448 sites stand, 175 are gone and 157 are new (`compare.py`). By a loose key, the message's head with its static arguments and numeral types cut, 523 stand, 100 are gone and 82 are new: most of the exact difference is message drift, such as `IntLiteral` now `NaturalNumeral[\…\]` and the `|_|` candidates' new list. Of the 100 gone, 43 are the five zeroed components and `SetClosure`.

The classifier's classes moved in the same way:

| class | climb batch 22 | today |
|---|---|---|
| I2, I3 (integers in generic code) | 17 | 0, the distance campaign's integer family |
| R3 | 30 | 42 |
| NM | 138 | 126 |
| OT | 371 | 374 |

### 1.4 The errors by root cause

**The distance's classifier** (`tools/distance/classify.py`), which `table.py` runs, gives on today's 605:

| class | n | | class | n |
|---|---|---|---|---|
| H1 exclusion | 1 | | X1 export | 18 |
| H2 comprises | 6 | | V1 arrays' element bound | 11 |
| L1 static-parameter families | 4 | | MB Maybe | 2 |
| M1 Meet Rule | 8 | | NM names the api does not declare | 126 |
| O1 same parameter type | 1 | | GF generator filters | 10 |
| R3 declared-type slips | 42 | | OT other body errors | 374 |
| D2 abstract method | 2 | | | |

Its classes were cut for the fourteen. Outside them, 374 of 605 fall to OT, so I classed every site again by hand rules (`handclass.py`, the first rule that matches; the sites with their kind in `sites-b8fccfd90d.tsv`):

| kind | n | what it is | who fixes it |
|---|---|---|---|
| EXP | 19 | the export check: a component against its api, in 17 components (each error names only the first differing member of a trait) | the library, mechanically, as the fourteen's were (`rung-export-align`, `rung-export-last`) |
| OVL | 27 | the overloading, exclusion, comprises and abstract-method rules: `QuickCheck`'s `__genMatchElse` family; four apis' `BIG CUP` at one parameter type (`Map`, `Set`, `PrefixMap`, `PrefixSet`); `SkipList`'s comprises; `Reflect`'s exclusion and comprises | the library, one decision for the `BIG CUP` four |
| ARR | 27 | the array family's element bounds, `Number` and `MultiplicativeRing`, at `Vector`, `Matrix` and `Random.RandomGen` (`Random` 16, `Sparse` 11) | the library, by the bound that phase 5 keeps for the family (PLAN, fork 2) |
| MAY | 19 | `Maybe`, `Just` and `Nothing` typed apart ('Function body has type AnyMaybe, but declared return type is Just[\ZZ64\]') | the library |
| NUM | 20 | integer widths, shifts and bit operators on `ZZ64`, numerals at a type parameter, 'Ambiguous coercion in call to operator LSHIFT' | the library; some may be the checker's numeral rule |
| API | 132 | a member that the declared type does not declare: `InternalNode`'s `children` and `keys` (`SkipList`, 12), `F.extractLeft` (`PrefixMap`, `PrefixSet`, 14), `State`'s `val`, `isDone` and `isPending` (`Lazy`, 11), `String.cicmp` (6), `Reflect.Type`'s `generic` (6) | the library: walk found these on the object at run time; the checker asks the trait to declare them |
| BND | 31 | a type parameter without the bound that its use needs, `<=` and `CMP` on `(K, K)` or `(Key, Key)` | the library, mechanically, as R-358's bounds were |
| DCL | 112 | a declared type that the body does not meet: a return type narrower than the body, as 'Function body has type IntMap.IntMap[\Val\], but declared return type is NodeIM[\Val\]', a variable's, a block's, an assumption's | the library, per site |
| INF | 9 | the checker's inference limits: 'Could not determine all parameter types of function expression.' (`Generator2`, 7), an unreachable `typecase` clause (R-1081's kind), `asif` | the checker, or the library's text written around it |
| GEN | 10 | a generator's filter that failed on the error inside it | clears with what it repeats |
| CAL | 199 | other calls refused at their argument types: most are the one-off slips above seen at the call (a narrower constructor, as `QuickCheck`'s `Implied`, `Conjunction` and `Disjunction`, 12 sites of one cause), some cascades | the library, per site |

The kinds that the brief named:

- **Export mismatches** are EXP.
- **Native bindings on glue** count no error: the stages type a glue binding at its declared result with no Java signature (R-849). Only `Reflect`'s 28 bindings name glue (F-32), and they stay on walk by decision.
- **Checker gaps** are INF, the crashes (section 1.6) and the three row drafts.
- **True library errors** are EXP, API, BND, DCL, MAY, most of CAL and NUM: text that walk runs because it dispatches on run-time types and never checks a declared type. The team never ran the static checker over these components.

**Distinct root keys** (`rootkeys.py`): errors that name the same missing member, the same callee or the same declared type count once, as one fix would clear them. That gives 336 for the 605. By component:

- `Random` 39, `PureList` 38, `QuickCheck` 31, `ReflectiveQuickCheck` 27, `SkipList` 26, `Sparse` 24, `IntMap` 22, `PrefixSet` 20, `PrefixMap` 19, `Heap` 18, `Reflect` 17;
- `Generator2` 10, `Map` 9, `Set` 9, `Relation` 8, `Lazy` 6;
- seven more with 1 or 2 each.

The key is read from the text, so it is an estimate of fix sites, not a count. Without `Reflect` and `ReflectiveQuickCheck` it is 292 keys over 542 errors in 23 components.

### 1.5 The code generator behind the checker

Not asked by the brief, but it bounds what "clean" buys. The same sweep with `SWEEP_ORDER=full` under `FORTRESS_LIBRARY=one` runs the distance driver's `-order full`, with the zero audit's flags for F-34's census (`-Dprobe.bottomCompare=true -Dprobe.skipOverloads=true -Dprobe.dumpErrors=true`). Its checker counts equal the check run's, kind for kind and class for class (`full-b8fccfd90d.txt`).

    FORTRESS_LIBRARY=one SWEEP_ORDER=full explorations/perf-probes/switchover-inventory/sweep.sh /home/user/fortress-base41 <out>/full.txt <out>/full
    @@CG lines: 1316 OK, 420 FAIL, 71 PREFAIL; 39 COMPONENT-OK; #seconds 198, FortressLibrary 97

- `FortressLibrary`: 554 declarations, all compile: the control.
- Every checker-clean component with declarations compiles whole, except `Tuple`, which loses `tupleFromIndexed`, 'Can't compile CaseExpr'. Draft 3 traces it: the real compile stops at the case desugarer.
- `FortressAst` (275), `Pairs` (16) and `Treap` (15) also compile whole, each with one checker error.
- In the dirty components the refusals are mostly the checker's errors seen again (`OptionUnwrapException` on an untyped node), so no count of code-generator walls there is meaningful until they are clean.

### 1.6 What the counts hide

Each count is a floor, as F-290's was:

- An api is counted only to its first failing stage: `Random` 40, `QuickCheck` 18, `Sparse` 16, `PrefixMap` 8, `Relation` 6, `Generator22D` 4, `PrefixSet` 4, `IntMap` 2, `Pairs` 2.
- The checker stops a block at its first failing statement (R-474).
- The export check names only the first differing member of each trait (the `fortress-repo` skill's library part).
- 19 crash rows hide what they stop:
  - `Format`'s 12 functions with untyped parameters, 'Missing parameter type for args', and its overloading stage (R-1096);
  - `Generator2`'s and `PureList`'s overloading stage (R-1096, whose text gives `PureList`'s as `NoSuchElementException`; today it is `OptionUnwrapException`);
  - `Map`'s and `PrefixMap`'s one declaration each;
  - `Generator22D`'s api extraction;
  - `SetClosure`'s check for intermediate nodes.

`PureList` is the measured case: five crashes gone, 30 errors more.

### 1.7 The sweep's time

One JVM, on `nproc` 4, Intel(R) Xeon(R) Processor @ 2.30GHz (cpu family 6, model 173, 2300.000 MHz), boot 2026-12-14 07:04:07, load at start 0.16 0.10 0.33, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`, nothing else running:

- 141 s in the JVM (`### all seconds=141`), 2 min 29 s with the shadows' compile (`real 2m28.798s`);
- `FortressLibrary` 77 s, so the other 40 targets took 64 s; their own `### done` lines sum to 45 s, and the rest is their apis' checks between targets;
- the largest: `SkipList` 7 s, `QuickCheck` 6 s, `PureList` 5 s;
- the full order: 198 s in the JVM, `real 3m20.880s`.

Climb batch 41's gate stage took 165 s for the fourteen, `FortressLibrary` 102 s, on another boot (`climb-batch-41/gate/distance.txt`). So the other components cost about a minute in the stage's JVM. No ratio between the two boots is claimed.

## 2. The compiled tests' exposure to the prelude, by grep

The corpora that compile against the prelude today:

| corpus | `.test` files | JUnit tests at climb batch 41's gate |
|---|---|---|
| `compiler_tests/` | 1,202 (1,293 `.fss`) | fast-compiler 2,114, with `parser_tests/` |
| `parser_tests/` | 43 | in fast-compiler |
| `other_compiler_tests/` | 39 | fast-othercompiler 263 |
| `library_tests/` | 23 | fast-library 86 |
| `not_working_compiler_tests/` | 3, ungated | |

The gate's counts are its `summary.txt` rows. `one_library_tests/` already compiles against the one library (fast-onelibrary, 243).

`exposure.py` counts the programs whose text, comments stripped, binds a prelude spelling. A program is "run" where a `.test` of its folder names it, by its `tests=` key or by its own name.

    python3 -I explorations/perf-probes/switchover-inventory/exposure.py /home/user/fortress-base41/ProjectFortress

| kind | programs | run by a `.test` | where |
|---|---|---|---|
| R-348's reversed wrapping and saturating operators (`BOXPLUS` … `DOTCROSS`, `DOTTIMES`, ⊞ ⊟ ⊡ ⊠ ∔ ∸ ⨰) | 11, 158 lines | 7 | `compiler_tests`: `IntSemanticsRungB` 20 lines, `IntegerLiteralsFolding` 7 (no `.test`), `NativeHelperFamilyIntegersCompiled` 9, `XXXBoxDotSpellingsRungW` 2. `library_tests`: `Integer3` 37, `Integer4` 37, `NN64` 14 (no `.test`), `ShiftTest2` 10, `AverageTest` 8, `NN32` 8 (no `.test`), `ZZ` 6 (no `.test`) |
| `import CompilerSystem` (F-293) | 27 live, 28 by a raw grep | 22 | 26 in `compiler_tests`, `Compiled2PreTest3` in `other_compiler_tests`; the 28th, `compiler_tests/Compiled2.h.fss`, has a header comment that never closes, so its import is commented out, and no `.test` names it |
| `import CompilerBuiltin` or `CompilerAlgebra` by name | 4 | 1 | `Compiled6.u` (no `.test`), `MaybeTest15a` (no `.test`), `MaybeTest16`, `not_working_compiler_tests/MaybeTest15` |
| the prelude-only types `JavaString`, `ZZ32Vector`, `StringVector` | 26 | 24 | the native-helper family tests that bind helpers at `JavaString` (`NativeHelperFamily*Compiled`, `NativeHelperBindingCompiled` and others), `XXXVecCtorLoad`, `VectorTest2`, `VectorTest3` |
| the prelude's `Character`, or `Nothing` without static arguments | 11 | 9 | `CharCodePointOutOfRangeCompiled`, `DefaultRenderRungS`, `LabelExitCompiled`, `NativeHelperFamilySmallCompiled`, `NativeHelperTransferCompiled`, `XXXCharacterBeforeStringConcatenationCompiled`, `AssertRung4`, `MaybeRungM`, `MaybeTest9`, and two without a `.test` |
| `shift` bound as a name (P-38) | 0 | | `XXXShiftDeclRungI` calls `shift`, which the switch promotes (R-383); `IntSemanticsRungB` names it only in an assert's message |
| **distinct programs, any kind** | **75** | **61** | 5 programs fall in two kinds |

Two counts for the record:

- **R-348.** PLAN's step 4 gives it "at least 48 compiler tests, inventory B1 step 15". That 48 is the judgement's "rough grep" of compiler-world spellings such as `Nothing[\T\]` and `Char` (`explorations/coordinator/library-route-judgement.md:37`). R-348's own count was 10 files and 138 lines (`explorations/reviews/wrap-dependent-code.md`, section 10). Today it is 11 programs and 158 lines.
- **F-293's 28** holds by a raw grep. One of the 28 is commented out.

**Beyond the spellings, unmeasured.** The behaviour of the prelude's tests under the one library has never been run. The plan review's probe X (`reviews/plan-review-2026-11-10.md`, section 7.4) was not made. The greps show where the risk sits:

- 484 of `compiler_tests/`' 1,202 `.test` files pin a diagnostic: 224 by `compile_err_equals` with its position, 205 by `compile_err_contains`. 35 of the pinned texts name a library type such as `ZZ32`, `String` or `Object`, and 12 list candidates ('is not applicable to'), whose lists the one library changes.
- The `XXX` tests that pin the prelude's own defects close with it rather than move: `XXXBoxDotSpellingsRungW`, `XXXNumeralEqualsRR32Compiled`, `XXXNumeralNotEqualsFloatCompiled`, and R-523's, R-524's and R-525's.
- Step 7's list runs **110 of its 408 programs under the prelude only** (`explorations/compile-ladder/gate/suite-compiled.tsv`: 298 `one`, 110 `prelude`). Its header says a program is listed under `prelude` where it does not pass under the one library, as last tried.

## 3. The names work's fixed inventory, checked in today's code

From the rehearsal's section 6 (`compile-ladder/plan-31/probes/switch-rehearsal.md`) and PLAN's phase 4, step 4. Each line was checked by a grep or a read of `/home/user/fortress-base41`, which is `b8fccfd90d`.

**Struck: done since the rehearsal.**

| item | today |
|---|---|
| the switch's two lines (rehearsal §1) | a selection since F-381: `Shell.java:381-387` branches on `WellKnownNames.compiledPathUsesOneLibrary`; what remains is the flip of the default (below) |
| W2, the carriers: tables, converters, the stores' carriers, re-parented classes, stubs, raise strings | built as the second set, `ProjectFortress/src-one/`, 12 files (F-396); the five objects carried, `FlatString` included |
| W4, `NN32`'s `zero` and `one` at `Number` | `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:264-265` answer `NN32` |
| W5, the 24 refused declarations | R-624, R-81, R-822, R-812, R-819, R-315, R-540, R-875 FIXED; R-818 stands, off the library's path. The fourteen compile (`one_library_tests/OneLibraryComponents.test`) |
| W6, methods written twice (R-571) | FIXED |
| W7, the verifier | programs compiled against the one library run with the verifier on (F-396) |
| W8 to W10 (R-624, R-81, R-315) | FIXED |
| W11, `OverloadSet`'s four bare api names | every owner is `NamingCzar.javaPackageClassForApi` (`OverloadSet.java:331`, `:554`, `:573`, `:1025`, `:1484`, `:1877`, `:1881`, `:2389`); no `dotToSep(f.tagA.getText())` remains |
| W15, W16 (R-832, R-495, R-496, R-732) | FIXED; a matrix product runs in the gate (F-506), and the library's `DOT` in C4's step (F-41) |
| the binders of `shift` (P-38) | none in the compiled corpora (section 2) |

**Standing.**

| item | where, today |
|---|---|
| the flip of the default | `ProjectProperties.compiledPathUsesOneLibrary` (`repository/ProjectProperties.java:290`); `useCompilerLibraries()`'s `else` branch; `bin/fortress_classpath` and `bin/run_classpath`; `caches-one`, which becomes `caches` |
| W1, the library order of fourteen compiles | the documented order is five compiles; `OneLibraryComponents.test` compiles the fourteen in the onelibrary track; the gate's step 3 and its two copies of the caches follow the five |
| N5, the first set of run-time classes | 9 of `src-one`'s 12 files have a twin under `src/com/sun/fortress/compiler/runtimeValues/`, which an edit must change twice (the compiler part of the skill); `src/fortress/CompilerBuiltin.java`, the bootstrap stub; `FStringVector` and `FZZ32Vector`, the prelude's alone |
| N5, the prelude's rows in the type tables | `NamingCzar.specialFortressTypes` (`compiler/NamingCzar.java:588-630`: `fortLib`'s rows from `:593`, `Character`, `JavaString`, `ZZ32Vector` and `StringVector` among them, then the one library's rows under the selection, as `:624`); its run-time copy in `runtimeSystem/Naming.java` (`COMPILER_BUILTIN`, `:239`); `LibraryNames` |
| W3, the trait table's search by the prelude's api names (F-391) | `scala_src/typechecker/TraitTable.scala:79-95`: `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `GeneratorLibrary` |
| the source files that name the prelude (the rehearsal's "seven more") | 29 Java and Scala files name `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra` or `CompilerSystem`: among them `linker/Linker.java:150`, `codegen/ParallelismAnalyzer.java:195-197`, `asmbytecodeoptimizer/Inlining.java:39-50`, `WellKnownNames.java:41-42`, `:118-119`, `:153`, `Types.java`, `TypeWellFormedChecker.scala:80`, `CoercionOracle.scala:686`, `CoercionDesugarer.scala:43`, `NumeralCoercionFold.java:58`, and the nine runtime-value classes |
| the world branches | 20 places in 10 files test `areCompilerLibraries` or `compiledPathUsesOneLibrary`: `KindEnv.scala` (2, the size's value type), `Functionals.scala` (1), `TopLevelEnv.java:976-981` (`CompilerAlgebra`'s implicit import), `NamingCzar` (3), `LibraryNames` (3), `Shell` (2), `WellKnownNames` (4), `ProjectProperties` (3) |
| R-348's respelling, R-381, R-383, `XXXShiftDeclRungI` | NEGATIVE-VERIFIED; the test is there; 11 programs (section 2) |
| `CompilerSystem` (review-queue item 319) | unanswered; 27 live importers, 22 run |
| R-320 (an api implemented by another name), with R-41 | NEGATIVE-VERIFIED, POSITIVE-VERIFIED |
| R-368, R-1250, R-1299 (the refused Java import) | NEGATIVE-VERIFIED |
| R-813, R-814 (imports by name and on demand; `except` of an infix operator) | NEGATIVE-VERIFIED |
| fork 21: walk refuses a helper parameter declared `String` | `interpreter/glue/StaticNativeApp.java:81-83` (`javaForParameter`); no site (F-322) |
| F-296: `print`, `println`, `\|\|` at `Object` | by construction until the prelude goes (`CompilerBuiltin.fsi:37`, `:55`, `:61`) |
| the tuple rendering (judgement item 14) | `Library/FortressLibrary.fss:4823`, `opr ||(a:String, b:Any):String = a || cast[\Object\](b).asString`; no row filed |
| walk's unused numeral glue (fork N11) | `interpreter/glue/prim/IntLiteral.java` and `FloatLiteral.java` are in the tree |
| the prelude's own defects, closed by the deletion (P-38) | R-453, R-1208, R-479, R-481, R-528, R-529, R-1178, R-1179, R-1059, R-1087, R-1089, R-965, R-523, R-524, R-525: all NEGATIVE-VERIFIED |
| `GCD` and `LCM` on the compiled `ZZ` | with the names (PLAN); not checked here |
| the compiled fold of the one library's numeral coercions | `NumeralCoercionFold.java:58` lists `FortressBuiltin` and `FortressLibrary` beside `CompilerBuiltin`, and the fourteen compile; whether `AnyIntegral`'s `do` block takes the static final was not read |
| `QuickCheck` on the compiled path after the switch (P-177) | 53 component errors and 18 api errors to the first stage, `Random` 71 and 40 (R-1233); the ReflectiveQuickCheck test's nine properties as a new test, not written |
| `Reflect`'s 28 glue bindings | stay on walk (P-58's exception) |

## 4. What runs today, cited, not rerun

From climb batch 41's gate on `b8fccfd90d`, `explorations/compile-ladder/climb-batch-41/gate/summary.txt`:

    # suite-compiled LISTED	408	PASS 408	FAIL 0	LEAVES 0	GONE 0
    # suite-compiled CANDIDATES	14	JOINS 0
    # checker COUNT SAME   0, declared none
    # distance DISTANCE SAME   0
    # microgpt-compiled all 3: secs=143 passed=3 of 3

- Step 7 runs 408 programs of the interpreter's suite compiled, all passing: 298 under the one library and 110 under the prelude (`explorations/compile-ladder/gate/suite-compiled.tsv`).
- The onelibrary track: `fast-onelibrary/OneLibraryJUTest 243 0 0 0`.
- The prelude's tracks: `fast-compiler/CompilerJUTest 2114`, `fast-othercompiler/OtherCompilerJUTest 263`, `fast-library/LibraryJUTest 86`, all 0 failures.
- F-509: on `b8fccfd90d`, 46 of the compiled ladder's 53 microGPT-shaped programs compile against the one library as written, run, and print what walk prints; 68 of 75 with the 22 sized `b` spellings. The 7 others stop at the checker on the ladder's own copies of the vocabulary.
- The three microGPT programs' quick checks run compiled, 7 of 7 each (the gate's `microgpt-compiled` lines; F-491).

## 5. The decision frame

The units are a rung, and a batch: one landing of 4 to 6 rungs. Climb batches 38 to 41 landed 4 rungs a run, and 6 in 40b and 41 (their `RECORD.md`s). Ten landings came in six days, 2026-12-07 to 2026-12-12. A batch with its landing costs 5M to 14M tokens (`reviews/plan-review-2026-11-10.md:294`). Every number below is an estimate from the counts above and the precedents named, not a plan.

### (a) Checker-cleaning the components outside the fourteen

Scope: the 23 dirty components that the record does not keep on walk, 542 errors and about 292 root keys. `Reflect` and `ReflectiveQuickCheck`, 63 errors, stay on walk (P-58's exception, P-177). By group, where one fix clears many sites:

| group | sites | rungs | why that many |
|---|---|---|---|
| G1, the export alignments (EXP) | 17 in 15 components, each a floor | 1 to 2 | the fourteen's export errors took `rung-export-align` and `rung-export-last` |
| G2, the checker's own gaps | INF 8; the crashes: R-1096's three overloading crashes, `Format`'s 12 untyped-parameter crashes, `Generator22D`'s api extraction; drafts 1 to 3 | 3 to 5 | each a checker rung with its test; each crash fixed shows the code behind it (`PureList`: +30) |
| G3, bounds (BND, ARR) | 58 | 1 to 2 | mechanical bound writing, as R-358's; `Sparse`'s and `Random`'s array bounds follow the family's one bound |
| G4, overloading (OVL, less `Reflect`'s) | 24 | 1 to 2 | `QuickCheck`'s `__genMatchElse` family; the four apis' `BIG CUP`, one decision; two Meet Rule pairs; `SkipList`'s comprises; `Random`'s `reseed` |
| G5, the library's per-component retyping (API, DCL, MAY, NUM, CAL, GEN) | 435, 234 root keys, in 20 components | 10 to 14 | precedent: one rung took `File` and `FileSupport`'s 28 sites beside other work (`8b04e74170`); one took `CovariantCollection` and `OneShotFlag`'s 13 and 2 crashes (F-288); so one or two components a rung |
| **in all** | 542, floors | **16 to 25 rungs** | **4 to 6 batches if done alone; more if the hidden layers (section 1.6) are large** |

The fix that clears most at once is G5's missing members. About 40 trait or api declarations clear the 132 API sites and many of the CAL sites behind them, as `InternalNode`'s two getters clear 12 sites of `SkipList`.

The distance campaign shows the shape of such work: 627 errors on the twelve at climb batch N (2026-09-29) to 0 at climb batch 22 (2026-10-24), 19 landings, with about 80 rung folders of every kind added from 2026-09-28 to 2026-10-24 (each folder's first commit). Its big classes fell fast, 565 to 85 in six landings (climb batch 8's table to 13b's). Its tail did not: 54 to 0 took ten landings (climb batch 14's table to 22's; every landed `gate/distance.txt`). The 542 here are nearly all tail: one-off slips in code that walk has run for years without a declared type checked.

What it buys: a program can import these components on the compiled path. Not the switch-over. No gated compiled test links or runs one: `OneLibraryPureListImport`, `OneLibraryPureListMap` and `OneLibraryPureListRangeSubscript` only compile against `PureList`'s clean api, and `XXXOneLibraryQuickCheckImport` expects R-1233's refusal. MicroGPT's one, `FortressAst`, holds only an export error and does not stop the APL program (F-290, F-491). P-177 puts `QuickCheck` after the switch.

### (b) The names work, against the 2-to-5-batch estimate

The estimate (`reviews/arrays-timing-2026-12-07.md`, section 3, "Phase 4's last step", citing `reviews/plan-review-2026-11-10.md:307`) is way A2's step 4: "the same work as in A1, 2 to 5 batches". A1's step 2 lists that work: "the carriers with the rungs around them, about seven in all, the verifier's count and what it finds, all 1,907 compiled tests moved or respelled, and the prelude's deletion". So it covered the carriers, the verifier, the tests and the deletion. It did not cover the library outside the fourteen, which (a) prices, nor step 7's 110, which came later.

Since then the carriers are built as the second set, and programs run with the verifier on (F-396). What stands is section 3's list:

| part | rungs |
|---|---|
| N-a, the flip: the default selection, the class path scripts, one caches folder, the library order of fourteen in `build.xml`'s tracks and the gate's step 3 | 1 |
| N-b, N5: `src-one` folded into `src`, the first set and the bootstrap stub deleted, the prelude's rows out of `NamingCzar`, `Naming`, `LibraryNames` and `NumeralCoercionFold`, with R-368, R-1250 and R-1299 | 1 to 2 |
| N-c, the prelude's names in the source: the 29 files, the 20 world branches, the trait table's search (F-391), `Linker`, `ParallelismAnalyzer`, `Inlining` | 1 to 2 |
| N-d, the owed designs: `CompilerSystem` (item 319), R-320 with R-41, R-813 and R-814, the tuple rendering (judgement item 14), `GCD` and `LCM`, the glue clean-up, fork 21 | 1 to 2, and two or three answers of his |
| N-e, the deletion: the three prelude files, or four with `CompilerSystem` | in the landing after the tests' move |
| **the names** | **4 to 7 rungs, 1 to 2 batches** |

### (c) The tests' move and the deletion

What moves:

- 2,463 JUnit tests in three tracks (section 2);
- step 7's 110 prelude-only programs;
- the prelude's `XXX` tests, which close.

By grep, 75 programs need a respelling of a kind that the switch fixes. That is 1 to 2 rungs of mechanical edits: R-348's 11, `CompilerSystem`'s 27 once item 319 is answered, the prelude-only types' 26 and the rest. What the tests do under the one library is unmeasured, and so is the remainder: none, or a batch or more. Section 2 lists the signs: 484 pinned diagnostics, 110 programs not passing there when last tried, and walls one behind another (F-443).

Probe X sizes it:

- one report-only run of the three prelude tracks with `FORTRESS_LIBRARY=one`, and of step 7's 110 under the one library;
- about one `testFast`'s worth of machine time (`testFast: Total time: 14 minutes 14 seconds` at climb batch 41's gate covers every track);
- under 1M tokens.

Without it: 1 to 3 batches, moved test by test under a green gate, as A2 said.

**The switch in all, (b) and (c):** 2 to 5 batches, the old range. Its content has moved from the carriers, now built, to the tests, still unmeasured.

### The three ways

| | finish now, before the performance story | keep it aside, as today | both at once |
|---|---|---|---|
| **costs** | probe X, then 2 to 5 batches before the representation program's B1; phase 6's first rung moves back by that | nothing now. The deferred cost grows: C1, the representation table (B1), must carry both worlds' rows, since `NamingCzar.specialFortressTypes` holds the prelude's and the one library's (`NamingCzar.java:588-630`) and `NumeralCoercionFold`'s representation list names `CompilerBuiltin` (`:58`). Each of 25 to 31 representation rungs that touches a twinned run-time class edits it twice | the same rungs as finishing now, spread at 1 to 2 switch rungs a batch over about 4 to 6 batches, beside 3 to 4 representation rungs. Order: N-b and N-c not in the batch of C1 or SA, which change `NamingCzar`'s tables and the store's carriers in `src-one` (`00-rungs.md`: C1 and SA in B1, L4a in B6); the tests' move and (a)'s rungs touch only test files and their own components, so either fits any batch |
| **risks** | the tests' unknown remainder lands in front of the performance work; his answers on item 319 and the tuple rendering gate it | drift that no gate sees (below); 2,463 tests and 110 programs keep certifying a library that will be deleted; the prelude's defect rows stay open | the gate carries both worlds until the deletion; a switch rung and a representation rung on one declaration must be ordered across batches |
| **buys** | one world under the representation program: one type table, one set of run-time classes, every compiled test on the one library | the representation program starts at once | the representation program starts at once, and the switch lands within its first batches; the deletion comes when the last test moves |
| **unmonitored** | after the deletion, only (a)'s components, unless the sweep is added | the 38 components outside the fourteen; step 7's 110; the prelude tracks' 2,463 under the one library; the code generator over the 38 | as "aside" at first, shrinking with each moved test |

**What "unmonitored" holds today, measured.** No gate reads the 38 components outside the fourteen. The only exception is `File` and `FileSupport`, which `one_library_tests/OneLibraryFileRead.test` links and runs. Between climb batch 22 and climb batch 41, unseen:

- 100 sites cleared and 82 appeared, by the loose key;
- `Pairs` went from clean to an error;
- `SetClosure`'s two errors turned into a crash of its compile;
- four apis' counts rose.

**The cheapest monitor, proposed and not built:**

1. **The full-library sweep, report-only, inside the distance stage's run.** Append the 39 targets of `sweep.sh` after the fourteen in the stage's one JVM, and print their total apart from the distance's, so that the distance's 0 keeps its meaning. Compare per component with the last landed table, as `compare.sh` compares the distance's. Measured cost: about 64 s more in that JVM (section 1.7), so the stage goes from about 165 s to about 230 s. As a stage of its own, about 2.5 minutes. Never red, as P-39 holds the count.
2. **Step 7's 110 tried under the one library, report-only.** About 5 minutes, scaled from the step's own measure of 63 runs in about 3 minutes (`explorations/coordinator/tools/suite-compiled/README.md`, "The gate's minutes"). A program that passes moves to `one` by the step's existing rule.
3. **The prelude's three tracks under `FORTRESS_LIBRARY=one`, report-only, once per batch rather than per gate**: probe X made routine. Its cost is part of `testFast`'s 14 minutes, unsplit.

Under finishing now, 2 and 3 become the gate itself at the deletion, and 1 stays for (a). Under keeping it aside, 1 alone is the cheapest and covers the measured drift. Under both at once, 1 and 2 from now, 3 once as probe X and then per batch until the deletion.

**My read of the evidence: both at once.** The arrays trailblazing cleared the switch's design walls: the carriers, the verifier, varargs, matrices and the dispatch names are all fixed. So the switch is now a bounded list of mechanical rungs plus an unmeasured test move, not a design. It cleared almost nothing of the rest of the library (623 → 605), and the switch does not need that rest. So run the switch's rungs beside the representation rungs, ordered around C1 and SA. Run probe X first, and add monitor 1 now. Keep the library's clean-up as filler rungs, or aside, at his choice.

## Defects

Three defects met in this probe's runs, none in the ledger (`ledger-find` for 'intermediate nodes', 'BoxedUnit', 'SetClosure', 'assertAfterTypeChecking', 'kind env', 'CaseExprDesugarer', 'Tuple.fss'). Each is drafted as a row for the coordinator to file; the brief does not let this probe write the ledger. Each passes `ledger.py check --rows` but for its `?` number cell. The runs, against the base build with a private caches folder copied from its `caches-one`:

    cd <scratch>; FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <scratch>/onecaches compile -debug stacktrace /home/user/fortress-base41/Library/SetClosure.fss
    Exception in thread "main" java.lang.ClassCastException: class scala.runtime.BoxedUnit cannot be cast to class com.sun.fortress.nodes.Expr ...
        at com.sun.fortress.scala_src.useful.STypesUtil$.assertAfterTypeChecking(STypesUtil.scala:2533)
        at com.sun.fortress.compiler.StaticChecker.checkCompilationUnit(StaticChecker.java:277)
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <scratch>/onecaches compile /home/user/fortress-base41/Library/Tuple.fss
    /home/user/fortress-base41/Library/FortressLibrary.fsi:1460:31-36:
    T is not in the kind env [][]
    File Tuple.fss has 1 error.                                                    (rc=255)

Draft 1, the root of `SetClosure`'s crash:

| ? | against the one library the compiled checker leaves no return type on `Library/SetClosure.fss`'s recursive local functions `closureLoop` and `closure2Loop`, written without one, and reports no error, so `fortress compile` of the component dies | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/functions.tex`, "Local Function Declarations" | none | switch-over inventory probe | siblings: R-680. At b8fccfd90d, `FORTRESS_LIBRARY=one fortress compile Library/SetClosure.fss` dies with `ClassCastException` in the check that no intermediate node is left (the next row). The distance stage's driver at `-order full` reports for both functions 'Return type is not inferred' (`Library/SetClosure.fss:50`, `:60`), and at `-order check` no error. At climb batch 22's code the checker refused both, 'Cannot infer type ... because it has reference cycle'. Walk not tried; no workaround tried. |

Draft 2, the check that crashes in place of reporting:

| ? | the compiled checker's check that no intermediate node is left after the type check dies with `ClassCastException` where it finds one, in place of its 'Result of typechecking still contains intermediate nodes' report | NEGATIVE-VERIFIED | implementation gap (checker) | silent | none | switch-over inventory probe | At b8fccfd90d, `FORTRESS_LIBRARY=one fortress compile Library/SetClosure.fss`: 'class scala.runtime.BoxedUnit cannot be cast to class com.sun.fortress.nodes.Expr' at `STypesUtil.assertAfterTypeChecking` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2523-2535`): its walker's `walk` answers `()` (the assignment `result = true`) for the node it finds, and the walker puts that value in the parent's place. The distance stage's driver prints it as a crash of the stage `leftover`. |

Draft 3, `Tuple`'s case expression:

| ? | against the one library `fortress compile Library/Tuple.fss` stops, 'T is not in the kind env' at `Library/FortressLibrary.fsi:1460`: the case-expression desugarer checks `tupleFromIndexed[\T\]`'s `case` again without the function's static parameter | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/case.tex`, "Case Expressions" | none | switch-over inventory probe | siblings: R-822, R-1239. At b8fccfd90d with `-debug stacktrace`: `CompilerBug` from `TypeAnalyzer.staticParam` (`TypeAnalyzer.scala:1124`), reached from `STypeChecker.checkExpr` called by `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java:101`) on `case \|x\| of` with `x = x0[:]`, `x0: Indexed[\T,ZZ32\]` (`Library/Tuple.fss:29-43`). The checker's own stage reports no error; the distance stage's driver at `-order full` reports 'Can't compile CaseExpr' there. Walk not tried. |

Rows met and already held:

- R-1096, the overloading stage's crashes on `Format`, `Generator2` and `PureList`. `PureList`'s is now `OptionUnwrapException`, where the row says `NoSuchElementException: None.get`; the row's text is stale on that point.
- R-830, `Avl`.
- R-1233, `Random`'s api.

No run shows any other defect.

## Sentences of the specification made false

None: nothing was changed.

## Decisions

1. **`FortressLibrary` first in the sweep's order**, where F-290's census put no such target first. Alternatives: F-290's order, or one JVM per component. The stage's own order makes the sweep a direct extension of the gate's stage, and the re-run on climb batch 22's code reproduces F-290's counts with it (section 1.2). No decision of the curator covers it.
2. **The before-photograph re-measured**, not only cited. The record holds F-290's totals and five components' counts, not the 40. So I built `e0ec620a9`, the zero audit's code, in a worktree of my own (`/home/user/fortress-swinv22`, removed after) and ran the same sweep with that tree's own distance tools, whose shadow edits match only their own sources.
3. **The hand kinds** are message rules of my own (`handclass.py`), applied after `classify.py`'s classes, the first rule that matches naming the kind. A site can fit two kinds, and the rules' order decides it. The root keys (`rootkeys.py`) are read from the text, not traced.
4. **The code generator measured, beyond the brief**, by the same driver at `-order full` under `FORTRESS_LIBRARY=one`, since "clean" means little if the code generator refuses the component next. Its checker counts equal the check run's, which is the control.
5. **Two single compiles against the base build** through `old-fortress.sh`, with a private caches folder that I made first as a copy of the base build's `caches-one`, so that the one library's analyses were warm. The tool copies `caches` only when the folder does not exist. These confirm drafts 1 to 3 on the compile command itself.
6. **The tests' exposure from greps only**, as the brief asks. The behavioural size is left to probe X, proposed below and not run.
7. **`Reflect` and `ReflectiveQuickCheck` are left out of (a)'s cost**, by P-58's exception and P-177. They are kept in every count.

## Points to report

The brief's point is the For FACTS hand-overs, with the F-290 re-measurement among them: below. The brief's measures 1 to 4 and its decision frame are sections 1 to 5.

## For FACTS

1. **F-290, re-measured.**
   - The fact: on `b8fccfd90d`, the compiled checker, by the distance stage's driver over `FortressLibrary` and then every library component outside the distance's fourteen, finds 605 distinct component errors in 25 of the 38 components, 100 api errors in 9 apis to each api's first failing stage, and 19 crash rows. The same run on climb batch 22's code (`e0ec620a9`) gives 623 in 30 of the then 40, 92 in 10 apis and 25 crash rows: F-290's 624, 92 and 25 within the stage's variation.
   - Limits: each count is a floor (section 1.6), and `Avl` stops before the checker on both. `Generator22D`'s and `SetClosure`'s 0 are crashes, not clean results.
   - The choice a later worker would get wrong: reading the switch-over's distance of 0 as the library's state, when 25 components outside it hold 605 errors that no gate reads.
   - The number a decision rests on: 605, the component errors outside the fourteen, of which 542 are outside `Reflect` and `ReflectiveQuickCheck`.
   - Its rows: R-1096, R-830, R-1233, and drafts 1 to 3.
   - Evidence: `sweep.sh` with the commands of section 1.1, a measurement on `nproc` 4, Intel Xeon @ 2.30GHz, family 6 model 173, boot 2026-12-14 07:04:07, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`; the tables beside this report.
   - Detail: sections 1.2 and 1.3.
2. **No component outside the fourteen went to zero without work aimed at it.**
   - The fact: since climb batch 22, `File`, `FileSupport` and `System` were cleared by rungs aimed at them, and `CovariantCollection` and `OneShotFlag` inside the distance. `SetClosure` lost its two errors to a checker change and now crashes the compile.
   - The choice a later worker would get wrong: expecting the representation or array work to clean the rest of the library by the way.
   - Its defects: drafts 1 and 2.
   - Evidence: the two sweeps, and `git log e0ec620a9..b8fccfd90d` on each file.
   - Detail: section 1.3.
3. **Under the one library, the code generator compiles whole every checker-clean library component with declarations but `Tuple`.**
   - The fact: by the distance driver at `-order full`, tolerant, on `b8fccfd90d`, `FortressLibrary`'s 554 declarations and those of `Constants`, `Containment`, `File`, `FileSupport`, `Reader`, `StatDigest`, `System` and `Timing` all compile. `Tuple` loses `tupleFromIndexed` (draft 3), and `FortressAst`, `Pairs` and `Treap` compile whole beside one checker error each.
   - Limits: the tolerant driver, not `fortress compile`, except for `Tuple` and `SetClosure`, whose compiles were run. The dirty components' refusals are mostly the checker's errors seen again.
   - Evidence: `full-b8fccfd90d.txt` and the `@@CG` lines of that run.
   - Detail: section 1.5.
4. **The sweep's cost.**
   - The fact: the distance driver over `FortressLibrary` and the 40 other targets takes 141 s in one JVM, `FortressLibrary` 77 s of it, on the machine of item 1.
   - The number a decision rests on: about 64 s, the cost of adding the other components to the distance stage's run.
   - Evidence: `### all seconds=141` and `### done Library/FortressLibrary.fss rc=0 seconds=77`.
   - Detail: section 1.7.
5. **The compiled tests' exposure to the prelude's spellings.**
   - The fact: in `compiler_tests/`, `other_compiler_tests/`, `library_tests/` and `parser_tests/`, 75 programs (61 run by a `.test`) name a prelude spelling. The kinds:
     - R-348's reversed operators: 11 programs, 158 lines, 7 run;
     - `import CompilerSystem`: 27 live, 22 run, F-293's 28 by a raw grep, one in a comment that never closes (`compiler_tests/Compiled2.h.fss`);
     - `CompilerBuiltin` or `CompilerAlgebra` by name: 4;
     - `JavaString`, `ZZ32Vector` and `StringVector`: 26;
     - `Character` or a bare `Nothing`: 11;
     - a binder of `shift`: none.
   - The choice a later worker would get wrong: reading PLAN's "at least 48" as R-348's count. It is a rough grep of compiler-world spellings (`library-route-judgement.md:37`), and R-348's is 11 programs.
   - Limits: greps, not runs, so the behaviour under the one library is not measured.
   - Evidence: `exposure.py`'s command in section 2, read in the tree.
   - Detail: section 2.
6. **Step 7 runs 110 of its 408 listed programs under the prelude only.**
   - The fact: none of the 110 is known to pass under the one library, and no gate tries them there.
   - The choice a later worker would get wrong: counting step 7's 408 as the one library's coverage.
   - Evidence: `explorations/compile-ladder/gate/suite-compiled.tsv`, 298 `one` and 110 `prelude`, read in the tree.
   - Detail: section 2.

F-293 is right, by a raw grep; item 5 refines it. F-290's text stands as a fact about climb batch 22's code. Its successor fact is item 1.

## Commands

- `explorations/perf-probes/switchover-inventory/sweep.sh <built tree> <out-file> <scratch-dir> [extra targets]`: the distance stage over `FortressLibrary` and every library component outside its fourteen, against any built tree, writing nothing in it. Set `DISTANCE_TOOLS` for an older tree's own tools, and `SWEEP_ORDER=full` with `FORTRESS_LIBRARY=one` for the code generator.
- `percomp.py <tools> <errors.tsv> <tree> [rows]`, then `handclass.py <rows> [sites]`, `rootkeys.py <sites>` and `compare.py <rows A> <rows B> [diff]`: the per-component classes, the hand kinds, the root keys and the comparison of two sweeps.
- `exposure.py <ProjectFortress>`: the compiled corpora's prelude spellings, comments stripped.
- A single library component compiled against the one library with the base build, without touching it: `FORTRESS_LIBRARY=one old-fortress.sh <base> <private> compile <base>/Library/X.fss`, with `<private>` made beforehand as a copy of `<base>/default_repository/caches-one`.

## Rules for the skills

- The distance stage's script runs against another built tree's classes and sources unchanged: set `FORTRESS_HOME` to that tree, `FORTRESS_CACHES` to the scratch caches folder that `-Dfortress.caches` names, and keep the scratch folder outside the tree. It then writes nothing there but the parser's transient logs. Evidence: `sweep.sh`'s two runs.
- To run the stage on an older commit, use that commit's own `tools/distance/`. The shadow edits must match its sources exactly once each (`run.sh`'s header). Evidence: the run on `e0ec620a9`.
- `old-fortress.sh` with `FORTRESS_LIBRARY=one` needs a private folder that holds the one library's caches. The tool's own first copy is of `caches`, the prelude's, so make the folder from `caches-one` first. Evidence: the two compiles above, 3.6 s and 4.8 s each, the library's analyses read from the copy.

## Questions for the curator

1. **Which way: finish the switch-over now, keep it aside, or both at once?** Alternatives and their costs: section 5's table. Default, my read: both at once. The switch's rungs go beside the representation rungs, ordered around C1 and SA, after probe X. Evidence: sections 1 to 5.
2. **Add the full-library sweep as a report-only part of the distance stage?** It costs about 64 s a gate and is never red. Alternatives: a stage of its own (about 2.5 min), or nothing. Default: none until he says. Evidence: sections 1.3 and 1.7.
3. **Run probe X, the prelude's three compiled tracks and step 7's 110 under the one library, report-only, before the tests' move is planned?** About one session. Alternative: size the move as it goes. Default: none.
4. **The library outside the fourteen, 542 errors in 23 components:** filler rungs beside other work, a batch of its own, or aside until a program needs a component? Default: aside, as today.
5. **`CompilerSystem` (review-queue item 319)**, which the names work cannot finish without: deleted with the prelude, its 27 programs taking the one library's `System`? It is still unanswered.
