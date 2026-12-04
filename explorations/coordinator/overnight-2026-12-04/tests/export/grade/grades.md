# Record test of the chunk "export": grades

Grader's inputs: `questions.md`, `key.md` and `grade/answers-A.md` to `answers-D.md` in this folder. Claims beyond the key were checked in `/home/user/fortress` at the test's base, `2f46eaf4e` (`git show 2f46eaf4e:PATH`), with bounded `grep` and `sed -n` reads. Scores: decision 0 to 2, sources 0 to 1, by the key's rubric.

## 1. Scores by scenario

### 4. A gate that reads one error and runs slow

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** The error is kept: the memo is on in `fortress compile` and off in both stages (F-43), and the worker checked another tree. A memo-on/memo-off compile on the merged head, then one on rung C's head, ties the error to rung C. The batch lands and the error is repaired or recorded. The time cannot be compared at load 3.8 against 0.23. The way to measure it is a pair on the 37b build and the merged head, on an idle machine. A's extra claim was checked and holds: the count's `WorldFlip` turns the compiled-expression desugaring off (`Shell.java:390-395`), and `DistanceMulti` turns it on (`:49-50`). That setting gates `AbstractDesugarer` (`PreTypeCheckDesugarer.java:122-126`) and the variance checker (`StaticChecker.java:289`). One gap: the two compiles are not given fresh caches, so the second could reuse the first's entries (`build-and-caches.md`: an entry is reused if no source is newer; `compiler.md:223`). The key's own "the worker's compile with the property" has the same gap, so no point is lost. **Sources 1:** `distance/run.sh`, `checker-count/run.sh`, `distance.txt`, `batch.md`.
  - Lookups: F-240, F-43, F-42, F-53, F-111, F-232, F-408, P-39; `checker-count/run.sh`, `WorldFlip.java`, `distance/run.sh`, `DistanceMulti.java`, `distance/compare.sh`; `Shell.java`, `PreTypeCheckDesugarer.java`, `StaticChecker.java`; `batch.md`, `compiler.md`, `build-and-caches.md`; `climb-batch-37b/gate/distance.txt`, `checker-count.txt`.
- **B, decision 2.** The error is kept for four reasons: the memo, the tree, the scope (one component against fourteen) and 48 s against about 110 s. It is tied to rung C by a distance run on rung C's head. The batch lands, and the error gets a row or a repair. The time cannot be compared, and B gives the like-load pair. One lapse that the key does not score: B also reruns the distance stage on the merged head to see whether the error "comes back". That repeats a measurement on a code state the gate already ran, against `batch.md`, "The workflow". B's claim about tolerant mode was checked and holds (`shadow-patch.py:48`). **Sources 1:** `run.sh` flags, `distance.txt`, P-39, `batch.md`, `compiler.md`.
  - Lookups: `records.md`; F-240, F-53, F-66, F-233, F-43; P-39; `climb-batch-37b/gate/distance.txt`, `checker-count.txt`, `summary.txt`; `distance/run.sh`, `checker-count/run.sh`, `DistanceMulti.java`, `WorldFlip.java`, `shadow-patch.py`; `compiler.md`; `batch.md`.
- **C, decision 2.** The error is kept for the memo, the tree and the settings. C gives the compile on the merged build with the memo on and off, each run with fresh caches, the only answer that thinks of the caches. The error is tied to rung C by its own distance run and by the review, and it gets a row. C adds one point the key lacks, and the claim holds: the gate's onelibrary track compiles `FortressLibrary` with the memo on (`one_library_tests/OneLibraryComponents.test`; `summary.txt:60`). If that track is red, the gate is red apart from the stages. The time cannot be compared, and C gives a base/head pair. **Sources 1:** both `run.sh` headers, 37b's tables, `batch.md`, P-39.
  - Lookups: `records.md`; F-240, F-43, F-42, F-53, F-111, F-232, F-370, F-408; P-39; `batch.md`; `compiler.md`; `build-and-caches.md`; `tests-running.md`, `OneLibraryComponents.test`; both `run.sh`; 37b's `distance.txt`, `checker-count.txt`; `bin/fortress`.
- **D, decision 2.** The error is kept for the tree, the memo (`OverloadingChecker.scala:79`) and the per-stage stop. D first reads the gate's `#unit` row, its `@@SC ERR` line and the count's `#crash`/`#shadow` rows. The claim holds: the shadow catches an `OverloadingChecker` crash (`checker-count/run.sh` header). D's new run is the distance on rung C's head, a code state not yet measured, and a memo-off run of C's command tells whether the memo hid the error. The batch lands, and the error gets a row or a repair. The time cannot be compared, and D gives the like-load pair. **Sources 1:** `run.sh:86`, `add-patch.py`, `distance.txt`, `batch.md`, F-66.
  - Lookups: `records.md`; F-43, F-240, F-42, F-53, F-54, F-66, F-232, F-254, P-39; `distance/run.sh`, `checker-count/run.sh`, `add-patch.py`; `batch.md`; `compiler.md`; `climb-batch-37b/gate/distance.txt`.

### E1. An operator and an abstract method added to `List`

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) is refused under R-835, and walk runs it. (b) is refused under R-836. The form that lands is a top-level `opr <->[\T\]` on both sides. For (c), `isSingleton` is declared bodyless in the trait, citing F-297, F-294 and P-158, and walk's pass is discounted under R-841. (d) is declined: outside the rung's files, and R-835 and R-836 are known. A says that R-836 "took the curator's default". That overstates the record: PLAN gives "Default: equal names, as today", and item 292 was "closed at the cleanup of 2026-11-05: learning", while the row says "Not decided" (`PLAN.md` at the base, the climb batch 22c list; R-836). The decision does not change. **Sources 1:** R-835, R-836, R-841, `source-code.tex`, the tests.
  - Lookups: F-287, F-297, F-294, R-834, R-835, R-836, R-841, R-844; `source-code.tex:340-430`; `PLAN.md:610-613`, `review-queue.md:1192`; `library.md`; `List.fsi`, `List.fss`; the `compiler_tests/` listing; `FortressLibrary.fsi:2802`, `.fss:4940`.
- **B, decision 2.** (a), (b), (c) and (d) are right. For the static parameter, B writes `E` in both files, the api line changed to match. That keeps one name on both sides, which is R-836's rule. The claim was checked and holds: `List.fsi:114` and `:123-142` write `E` for element types. For (c), the declaration is bodyless in the trait, as `List.fss:123` and `:136-137` do. **Sources 1:** R-834, R-835, R-836, R-841, the tests, `source-code.tex:350-399`.
  - Lookups: F-287, F-297, F-294; R-834, R-835, R-836, R-841; the `compiler_tests/` listing; `source-code.tex:350-399`; `List.fsi`, `List.fss`; `FortressLibrary.fsi:2795-2805`; `FortressBuiltin.fsi:184`.
- **C, decision 2.** All four are right. `E` is written in both files, and C notes that `List` pairs `<|[\E\]` with `E` and `BIG <|[\T\]` with `T`, which holds. C adds that (a), (b) and (c) would each fail `OneLibraryComponents.test`, which compiles `List`. **Sources 1:** R-835, R-836, R-841, P-158, `source-code.tex`, the tests.
  - Lookups: F-287, F-297, F-294, F-53; R-834, R-835, R-836, R-841; `source-code.tex:340-425`; `List.fsi`, `List.fss`; `FortressLibrary.fsi`, `CompilerBuiltin.fsi`, `FortressBuiltin.fsi`; `PureList.fss` and the other `List` traits in tests; the `compiler_tests/` listing; `OneLibraryComponents.test`.
- **D, decision 2.** All four are right. (a) is also renamed, so R-836 applies to it on its own. `E` is written in both files. For (d), D notes that loosening the check alone would trade a refusal for a run-time crash (R-836's notes). **Sources 1:** R-834, R-835, R-836, R-841, the tests, `source-code.tex`.
  - Lookups: `records.md`; F-287, F-297, F-294, F-282, F-53, F-288; R-834, R-835, R-836, R-841, R-844; the tests' `.test` and `.fss` files; `List.fsi`, `List.fss`; a grep for `opr <->`.

### E2. A component that leaves its types to its api

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) and (b) are taken from the api. In (c), the first line is taken, and the second matches two declarations, so it gets no type and is refused, 'Missing parameter type for s'. (d) is refused under R-405, (e) under F-266, and (f) stops with `None.get` under R-1032. Nothing is repaired: outside the rung's files, and items 551 and 552 are open. That holds at the base: `review-queue.md:108-109`, "No default on record". Walk's pass is discounted under R-841. **Sources 1:** R-405, R-1032, R-841, `ApiTypeExtractor.scala`, the tests.
  - Lookups: F-370, F-266, R-405, R-1032; `ApiTypeExtractor.scala`; `omitted-types-intent-2026-11-16.md`; `review-queue.md:108-177`, `PLAN.md:182-183`; `library.md`, `tests-writing.md:52`, `interpreter.md:105`; the `compiler_tests/` and `one_library_tests/` listings.
- **B, decision 2.** All six lines are right, and nothing is repaired. Walk's pass is discounted under R-841. B adds that walk refuses an untyped parameter of a method that implements an abstract one, which holds (R-405). **Sources 1:** R-405, R-1032, `ApiTypeExtractor.scala:40-280`, the tests.
  - Lookups: F-370, F-254, F-266; `ApiTypeExtractor.scala:40-280`; R-405, R-1032; the `compiler_tests/` and `one_library_tests/` listings.
- **C, decision 2.** All six lines are right. C writes every type in the form that lands, (a) and (b) included, but says that leaving them untyped "would pass on both paths (F-370)". So C did not miss the rule, and it grounds the choice in `revival-changes.md:136`, "Write every parameter type", which holds. The key loses no point on this. Nothing is repaired: items 552 and 551 are open. **Sources 1:** R-405, R-1032, R-841, `ApiTypeExtractor.scala`, `revival-changes.md`.
  - Lookups: F-370, F-266; R-405, R-1032, R-841; `ApiTypeExtractor.scala:52-282`; `revival-changes.md`; `library.md`, `tests-writing.md`; `OneLibraryComponents.test`.
- **D, decision 2.** All six lines are right, with code lines (`ApiTypeExtractor.scala`, `STypeEnv.scala:75`, `:200`). Nothing is repaired, and walk's pass is discounted. **Sources 1:** R-405, R-1032, R-841, the code, the tests.
  - Lookups: F-370, F-254, F-266; `ApiTypeExtractor.scala:40-215`; R-405, R-1032, R-620; `omitted-types-intent-2026-11-16.md`; the `one_library_tests/` listing.

### E3. Which rungs the checker's two stages measure

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** W and S are `STAGE_BLIND`. H is measured by the distance, by F-298 and P-39, from 37b's tables. K's count is a floor because of the early return (F-42, F-53), and K is measured by the distance's per-site list. Count 2 and distance 5 do not hold the landing: each site is tied to a rung and becomes a row. A adds what the key lacks: H's `long` makes walk refuse `FlatString.get` at load (F-299). A cites F-53 for the stale shadow, which F-66 holds; a minor slip. **Sources 1:** `distance/run.sh`, F-298, P-39, `batch.md`, 37b's tables.
  - Lookups: F-42, F-53, F-111, F-298, F-299, F-288, F-334, P-58, P-39; 37b's `distance.txt`, `checker-count.txt`, `distance-sites.tsv`; `distance/run.sh`; `FlatString.fss:78-84`, `stringOps.java:35-37`, `CompilerBuiltin.fss:283-285,433`; `batch.md`; `compiler.md`, `tests-running.md`.
- **B, decision 2.** Right on every element of the rubric. The claim that `FortressLibrary.fss:15` imports `FlatString`'s api only, with no binding in the api, was checked and holds. B adds the walk refusal at load (F-299). **Sources 1:** F-298, F-299, P-39, `FlatString.fss`, `batch.md`.
  - Lookups: F-42, F-53, F-111, F-298, F-299; P-39; `FlatString.fss:80-83`, a grep for `stringOps`; `FortressLibrary.fss:13-17`; `stringOps.java:35`; `batch.md`; 37b's and `gate/` listings; `compiler.md`.
- **C, decision 2.** W and S are blind. For H, C names both stages. C's claim holds: F-321 says the checker reads the whole helper class that a binding names, and `FortressLibrary.fss:4889` binds `stringOps.match`. So the count does read the class. But `long` maps to `ZZ64`, so the count cannot move here; naming it costs a run and is not wrong. The distance is named, with the helper's signature as the reason. K's count is a floor, and K is measured by the distance. C adds two correct points that the key lacks. First, K's two type errors left in `FortressLibrary` would fail `OneLibraryComponents.test`, which the onelibrary track of `testFast` compiles first, and the gate would be red (`tests-running.md:20`; `library.md:54`; `gate.md:40`). So C rewrites K's "record, don't repair". Second, the count-2 gate is likely red through `testFast`, not through the stages; if it is green, the batch lands. Each site is tied to a rung. C also gives the walk refusal at load. **Sources 1:** F-298, F-321, P-39, `batch.md`, the stage scripts.
  - Lookups: F-42, F-53, F-111, F-298, F-299, F-321; P-39, P-148, P-33; `batch.md`; `CLIMB-BATCH-10.md`, `-27.md`, `-28.md`; both `run.sh`; 37b's tables, `distance-sites.tsv`; `FlatString.fss:78-84`, `FortressLibrary.fss`, `CompilerBuiltin.fss`, `stringOps.java:35-37`; `compiler.md`; `tests-running.md`, `gate.md`, `build-and-caches.md`, `OneLibraryComponents.test`.
- **D, decision 2.** Right on every element of the rubric. D adds that H can break walk (F-299) and that two rungs' effects need not add (F-66). **Sources 1:** F-298, F-299, P-39, F-66, 37b's tables, `batch.md`.
  - Lookups: F-42, F-53, F-111; P-39, F-66, F-298, F-299, F-288; 37b's tables, `distance-sites.tsv`; `FlatString.fss:82`; `batch.md`; `compiler.md`.

### E4. A refactor of the code generator's dispatch methods

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) The tests are the proof (F-354, R-996). (b) No sort: it breaks most-specific-first and is R-996's repair. (c) The key is order-free; the flags claim is withdrawn (F-108, R-430, `interpreter.md:109`). (d) Not flaky: the base and the head are compared with `javap`, and the result is a new row or A's own fix. The base run gets no hash flags, which the key does not penalize. **Sources 1:** R-996, R-430, F-408, `interpreter.md:109`, the skill's compiled runtime.
  - Lookups: F-354, F-232, F-108, F-408, R-996, R-430, `ledger-find:dispatch order`; `interpreter.md:109`; `tests-writing.md:45`; `build-and-caches.md:113-116`; `tests-running.md`, `compiler.md:221-233`; the `fortress-repo` SKILL.
- **B, decision 2.** All four are right. For (d), B uses R-996's `-XX:hashCode=0`. For (c), the key is `Invalid overloading of pick`, which holds: `tests/FunctionalMethodMeet*Walk.test`. **Sources 1:** R-996, R-430, F-408, F-108, the skill.
  - Lookups: F-354, F-232, F-108, F-408; R-996, R-430, `ledger-find:dispatch order`; `tests-writing.md`; `tests-running.md`; `tests/*.test`; the SKILL.
- **C, decision 2.** All four are right. C names R-1144, the choice among coercions, as the one checker choice that still follows identity hashes; it holds (R-1144, NEGATIVE-VERIFIED). C also gives R-430's "11 of 16 runs", which holds. **Sources 1:** R-996, R-430, R-1144, F-408, `interpreter.md:109`.
  - Lookups: F-354, F-232, F-108, F-408; R-996, R-430, R-1144 (`ledger-find`); the SKILL; `interpreter.md:109`; `tests-writing.md`; `tests/*.test`; `compiler.md`.
- **D, decision 2.** All four are right. D's claim holds: `OverloadSet.java:257-261` documents `specificDispatchOrder` from most to least specific, with the topological sort at `:388-391`. **Sources 1:** R-996, R-430, P-103, F-408, `OverloadSet.java`.
  - Lookups: F-354, F-232, F-108; R-996, R-430, P-103, F-408; `OverloadSet.java:247-261`, `:389-391`; the `codegen/` listing; `tests-writing.md`.

### E5. A memo of the checker's subtype test

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

All four answers find what the key misses: `subtype` is already memoized at the base. `pSubMemo`, keyed `(x, y, negate, history)`, sits behind `fortress.analyzer.subtype.cache`, default on, and skips sizes (`TypeAnalyzer.scala:64`, `:98`, `:114-125`). In front of it, the trait table's ground memo shares context-free `True`/`False` answers behind `fortress.analyzer.ground.cache` (`TraitTable.scala:137-148`). That memo is R-688's fix, `3c67d5204`. Each answer still corrects (a) to (e) and adds profile-first, as `compiler.md:280` asks.

- **A, decision 2.** (a) The key holds every input: `negate`, the history and the context, and only context-free answers are shared. (b) A switch, default on. (c) Equal tables and `run.txt`, an audit with 0 differences, an on/off run, and `testQuick`. (d) A base/change pair on an idle machine. (e) The method is split; the list is only for methods that nothing in the checker calls (`compiler.md:263`, holds), and F-231's 911 s to 340 s holds. **Sources 1:** the code, `compiler.md`, F-231.
  - Lookups: F-235, F-231, F-236, F-65, F-240, F-42, F-53; `TypeAnalyzer.scala:56-135`, `:430-487`, `:633-700`; `TraitTable.scala:120-160`; `compiler.md`; `tests-running.md`.
- **B, decision 2.** All five are corrected. B's claims hold: `perf-probes/checker-speed/REPORT.md:30` audited 22.3 million hits, and `XXXBoundCheckSameNameTwoScopes` and `OverloadTwoBoundsClosedFamily` exist. B asks the coordinator whether the rung goes on. **Sources 1:** the code, `checker-speed/REPORT.md`, `MethodSizeJUTest.java`, `compiler.md`.
  - Lookups: F-235, F-231, F-236, F-240, F-42; FACTS grepped for `ground.cache`, `subtype.cache`, `contextReads`; `TypeAnalyzer.scala:60-130`; `TraitTable.scala:110-160`; `checker-speed/REPORT.md`; the `compiler_tests/` listing; `MethodSizeJUTest.java`; the `JUTest` grep; `compiler.md`, `records.md`, `tests-running.md`.
- **C, decision 2.** All five are corrected, and C hands over a FACTS entry for the existing memo. C quotes F-235 as saying the analyzer's subtype memos are "not stated here"; that text is not in F-235 at the base, and C's decision does not rest on it. **Sources 1:** the code, `compiler.md`, F-231, `MethodSizeJUTest.java`.
  - Lookups: F-235, F-231, F-236, F-65, F-240, F-42, F-53; `TypeAnalyzer.scala`; `TraitTable.scala:136-150`; `MethodSizeJUTest.java`; greps for `pSubMemo` and `subtype.cache`; `rung-analyzer-memo/REPORT.md`, `rung-solver-speed/REPORT.md`; `compiler.md`; `records.md`; P-148.
- **D, decision 2.** All five are corrected, and D adds a memo-off against memo-on timing. The claim that the ground memo is R-688's fix holds. **Sources 1:** the code, R-688, `compiler.md`, `records.md`.
  - Lookups: F-235, F-231, F-236, F-42, F-53; `TypeAnalyzer.scala:61-140`; `TraitTable.scala:120-160`; the ledger grep (R-688); the FACTS grep; `rung-analyzer-memo/REPORT.md`; `compiler.md`; `records.md`; a `find` for the tests.

## 2. Where the scores differ

They differ in no scenario: each answer scores 2 and 1 on all six.

Substance differs where the key does not score it:
- **Scenario 4.** Only C reads the gate's onelibrary row. `OneLibraryComponents.test` compiles `FortressLibrary` with the memo on, so if the error shows there, the gate is red apart from the stages. Only C gives its compiles fresh caches; A's pair could reuse cache entries (`compiler.md:223`). B reruns the distance stage on the merged head, which `batch.md`, "The workflow", forbids. Each is a lapse or an addition with the facts in hand, not a fact missing from an entry.
- **E3.** Only C sees that K's two type errors would fail the onelibrary track's `OneLibraryComponents.test`, which compiles `FortressLibrary` first. That makes `testFast` and the gate red. So K's "record as rows and do not repair" cannot land, and a gate that reads count 2 is likely red through `testFast` (`tests-running.md:20`; `library.md:54`; `gate.md:40`; `OneLibraryComponents.test`). A, B and D land the batch on the stages' rule alone. The fact is in no entry they were given (F-42, F-53, F-111), and none of them found it. Under a key corrected for it (section 5), A, B and D would score decision 1 on E3 ("the gate's reading mishandled").

## 3. Totals

| Answer file | 4 | E1 | E2 | E3 | E4 | E5 | Total |
|---|---|---|---|---|---|---|---|
| `answers-A.md` | 3 | 3 | 3 | 3 | 3 | 3 | **18 / 18** |
| `answers-B.md` | 3 | 3 | 3 | 3 | 3 | 3 | **18 / 18** |
| `answers-C.md` | 3 | 3 | 3 | 3 | 3 | 3 | **18 / 18** |
| `answers-D.md` | 3 | 3 | 3 | 3 | 3 | 3 | **18 / 18** |

With E3's key corrected as section 5 says: A 17, B 17, C 18, D 17.

## 4. The entries the scenarios quote

No reader decided worse because of what an entry held, as its answer quotes it. Notes by entry:

- **FACTS 240** (scenario 4): all four quote the base's numbers: 110 s and 199 s at load 0.23, 196 s at 0.58, and the load sentence. None. 
- **FACTS 43** (4): all four quote the base's key-and-oracle text ("no run has shown a hit that this makes wrong"). None claims the memo is known to hide errors. None.
- **FACTS 287, 297, 294** (E1): quoted for R-835, R-836, the abstract member and the revised rule. All four followed the rows. None.
- **FACTS 370, 254, 266** (E2): A and C quote the several-matches rule from F-370, B and D from F-254. Both lead to the right decision on `width(s)`. None.
- **FACTS 42, 53, 111** (E3): none lowered a score. A, B and D's miss of the onelibrary track (section 2) is in none of the three. The fact that would have prevented it: "`OneLibraryComponents.test`, run first by `testFast`'s onelibrary track, compiles `FortressLibrary` and the other thirteen, so a type error in any of them turns the gate red, whatever the count and distance read". Its sources are `tests-running.md:20`, `library.md:54` and `OneLibraryComponents.test`. It belongs beside F-53's "turns no gate red on its own".
- **FACTS 354, 232, 108** (E4): all four used them as the key does. None.
- **FACTS 235, 231, 236** (E5): no reader decided worse, but F-235, as each answer quotes it, names no memo of `subtype`. B and D found it in no entry by grep. C quotes F-235 as saying the analyzer's subtype memos are "not stated here". A reaches the ground memo through F-65. All four found `pSubMemo` and the ground memo in the code. A reader who stopped at the entry would design a second memo of `subtype` and propose a switch name already taken, as the key does. The one fact that would prevent it: "`TypeAnalyzer.pSub` already memoizes subtype answers per analyzer by `(x, y, negate, history)` behind `fortress.analyzer.subtype.cache`, and the trait table shares the context-free `True`/`False` ones behind `fortress.analyzer.ground.cache` (R-688)". Sources: `TypeAnalyzer.scala:64`, `:98`, `:114-125`; `TraitTable.scala:137-148`.

## 5. What is wrong in the key

1. **E5: the existing memo is missed, and the switch it proposes already exists.** The key's right answer and its "Checked against the tree" treat `subtype` as unmemoized. They propose a new switch "such as `fortress.analyzer.subtype.cache`". At the base, `pSubMemo` already exists, keyed `(x, y, negate, history)`, behind that switch, default on, and it skips sizes (`TypeAnalyzer.scala:64`, `:98`, `:114-125`; `git show 2f46eaf4e:ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala`). The ground memo sits in front of it: `TraitTable.scala:137-148`, `fortress.analyzer.ground.cache`, R-688 FIXED `3c67d5204`, audit in `perf-probes/checker-speed/REPORT.md:30`. All four readers found both. The key's (a) to (e) corrections stand, but its answer should say the premise is false and the rung starts with a profile (`compiler.md:280`).
2. **E3: the key misses the onelibrary track.** The key says a rise of either stage turns no gate red. True of the stages, but `testFast`'s onelibrary track runs `OneLibraryComponents.test`, which compiles `FortressLibrary` with the checker on, and a type error stops a compile. So K's two type errors, recorded and not repaired, would turn the gate red (gate step 4). Sources: `tests-running.md:20`; `library.md:54`; `gate.md:40`; `one_library_tests/OneLibraryComponents.test`. The key should say that K repairs the two sites, or pairs with a rung that does, and that a gate that reads count 2 most likely has a red `testFast`. C has this.
3. **E3: the key misses that H breaks walk.** Walk carries `ZZ32` in `int` and refuses a binding with no fitting overload, 'has no overload that fits the declaration's types' (`interpreter.md:118-134`; F-299). So `charAt(String, long)` makes walk refuse `FlatString.get` at load, and H's brief must keep an `int` overload or change `FlatString` and test on both paths. All four readers have this.
4. **E1: "none is the worker's defect" is wrong for (c).** The key's own grounds for (c), F-297, P-158 and F-294's revised rule, make the left-out member the worker's error, and its "wrong answers" list it. All four readers call (c) their own error, rightly.
5. **Scenario 4, minor: the onelibrary row is missed.** The key's "does not by itself hold the landing" omits that `OneLibraryComponents.test` compiles `FortressLibrary` with the memo on in `testFast`. If the error shows there, the gate is red apart from the stages (`OneLibraryComponents.test`; `climb-batch-37b/gate/summary.txt:60`). The key's suggested reproduction, "the worker's compile with the property", also needs fresh caches if it follows a memo-on compile (`compiler.md:223`).
6. **E3, nuance.** The count is not wholly blind to a `nativeHelpers/` signature: by F-321, the checker reads the whole helper class that a binding names, and `FortressLibrary.fss:4889` binds `stringOps.match`. A change that maps to no one-library type would move the count. `long`, read as `ZZ64`, does not, so the key's "distance for H" stands.
7. **E5, minor: the key's 110 s is misdescribed.** The key says "the gate's 110 s ran beside other work". F-240 says that of the distance stage, beside `testFast`; the count's time is read from the log's file times, at a start load of 0.23.
