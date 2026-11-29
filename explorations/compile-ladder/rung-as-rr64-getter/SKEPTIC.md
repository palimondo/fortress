# Skeptic of rung F, climb batch 36b (rung-as-rr64-getter)

Judged: the worker's head 54144d2bf5. One launch of the skeptic worked this rung: the branch held no skeptic commit and no `tmp/rung-as-rr64-getter/skeptic/` when it started. REPORT.md and record.md were already on the branch (54144d2bf5), so nothing was written from the run's journal.

## What I checked

1. **The stages.** Both ran once, on 229aa86b0f, after the last library edit (70c02a126a); the two later commits change tests, `suite-compiled.tsv` and records, which neither stage reads. Read against the worker's files: `diff explorations/compile-ladder/climb-batch-36/gate/checker-count.txt tmp/rung-as-rr64-getter/checker-count-postedit.txt` prints nothing; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-36/gate/distance.txt tmp/rung-as-rr64-getter/distance-postedit.txt` prints `DISTANCE SAME   0`; `dist-post/errors.tsv` holds its header only. The checker's Scala is not edited, so no timing is due. The report's tables are those of the worker's head; I ran no stage after my commits, which change tests and records only.
2. **Test first**, in the worker's transcript (agent-a7908099bca29dd2d.jsonl): AsRR64GetterWalk's first run (18:01:14Z, call fZW7un) failed another way, 'RHS expression type Ratio is not assignable to LHS type RR64', with the test's `third: RR64 = 1/3` the cause; the next call (dFqKEs, 18:01:47Z) fixed the test, checked `git status --short Library ProjectFortress/LibraryBuiltin` (empty), echoed a new `Expected failure:` line and failed as stated: 'Cannot find definition for method asRR64 given receiver 7: ZZ32', 'FAILURES!!!', 'Tests run: 1,  Failures: 1'. OneLibraryAsRR64Getter's first form failed through `junit.sh fail` (xkoJfK, 18:02:00Z, ended 18:06:26Z: 'Tests run: 15,  Failures: 1'); the first library edit is call TvD5Xo at 18:07:05Z, after it. The final form failed on the base's code through old-fortress.sh (xj3da8, 18:18:37Z). Both pass after the last code change: walk's suite on 70c02a126a and `ant testOneLibrary` on 229aa86b0f. The record is whole.
3. **The diff** against P-165, fork F1 and the section. The eight declarations are getters (`Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`), each on its earlier native, `asFloat` gone with no alias, every library use rewritten (`FortressLibrary.fss:386-387`, `:514-518`, `:727`, `:2893-2899`, `:4866`; `FortressBuiltin.fss:193`; `QuickCheck.fss:371-372`; `Random.fss:203`; `String.fss:529`; `Timing.fss:30-32`); the vector norm reads the getter, as F1 asks. D1's placement (the getter block, not `asFloat`'s line) is forced by walk's parser and changes no behaviour. `grep -rn asFloat` over every `.fss`/`.fsi`/`.java`/`.scala`/`.test` outside `explorations/` finds only the prelude's tests (`compiler_tests/NativeHelperFamilyAsFloatCompiled.fss`, `NativeHelperFamilyUnsignedCompiled.fss`, P-37), three Java comments in `nativeHelpers/`, and the team's `tests/extendNumber.fss:19` (its own object's method, D6). Walk's `glue/prim/*$AsFloat` classes are named by no `builtinPrimitive` string of the one library.
4. **The team's tests and the demos.** Every rewritten line keeps its checked value (REPORT.md's table read against the diff). The 18 demos' lines are each `asFloat(e)` to `e.asRR64` or `(e).asRR64`.
5. **The tests' cases** against the specification and the decisions: AsRR64GetterWalk's exact and rounded values are the nearest doubles (2^53+1 to 2^53, 2^64-1 to 2^64, 2^100+1 to 2^100, 1/3 to `1.0/3.0`, `RR32` 0.1 to its own value); OneLibraryAsRR64Getter compiles and runs, so the checker accepts `x.asRR64` at the eight types (the compiled suite also passes AsRR64GetterWalk under `one`). XXXOneLibraryRoundNumeral pins a refusal that P-46 answers (the numeral at its default `RR64`): an `XXX` test is the right home.
6. **Provenance and citations** opened with sed: `CompilerBuiltin.fsi:268`, `:327` (`asRR64(): RR64`), `FortressLibrary.fss:963-967` and `.fsi:578-582` (the integer getters), `5a68404fdf:Library/FortressLibrary.fss:355` (`asFloat(self): RR64`), the eight declaration lines, `FortressLibrary.fss:548`, `:794`, `.fsi:444` (row 579's `round`s). One citation was off by a line (fix 3). P-165's date of 23 November 2026 is that of be43ddc647.
7. **The specification.** numbers.tex:58-76 and Appendix I's `revival-asfloat` with its mentions (`changes.tex:578`, `:2881-2971`, `:4951`, `:5350`, `:5418`) are in the revision form; `changes.tex:5356-5358` and `:5762-5763` stay as history, rightly. No other `.tex` names `asFloat`.
8. **Competing declarations** of `asRR64`: the prelude's dotted `asRR64()` on `ZZ32` and `NN32` (`CompilerBuiltin.fsi:268`, `:327`, `.fss:744`, `:809`) and its test `compiler_tests/NumberObjectsCompiled.fss:90`, under the other library; nothing in `ProjectFortress/src/com/sun/fortress/` names it. A getter reserves no name in a program.

## My programs (all under `tmp/rung-as-rr64-getter/skeptic/`)

- **ConvSites**, every library site the rung rewrites that a program reaches: `RR64`'s two coercions, `RR64`'s `^` at `ZZ64`, `NN64` and `ZZ` exponents, `RR32`'s `^` at a `ZZ64`, the vector norm at `QQ`, `strToFloat`, `Timing`'s three getters, `SystemRandomGen.random()`, and the eight conversions; the old copy writes `asFloat(x)` for `x.asRR64`. Walk, new (`bin/fortress ConvSites.fss`) and old (`old-fortress.sh ... ConvSites.fss`), print the same lines, among them:

      coerceZZ32 7.0
      rr32powZZ64 3.375
      normZZ32 2.5
      strToFloat 3.25
      secs 1.5 msecs 1500.0 usecs 1500000.0

  Compiled under the one library (`FORTRESS_LIBRARY=one fortress compile ConvSites3.fss && fortress run ConvSites3`, without `Random`, `Timing` and `strToFloat`, which the compiled one library cannot run: `Random.fsi` is refused, 'The static argument U does not satisfy the corresponding bound Number.', and `Timing` is no compiled library component), new and old print the same ten lines (`diff` prints nothing), ending `nn32 7.0 zz64 3.0 nn64 2.0 zz 4.0 rr32 0.10000000149011612 rr64 2.0`.
- **strToFloat compiled** dies on new and old alike: 'Caused by: java.lang.AbstractMethodError: Receiver class RangeInternals$CompactFullParScalarRange does not define or inherit an implementation of the resolved method ... left()'. Reduced to `s[2:]` on a `String` (OpenSub): walk prints `PASS`; compiled, 'Receiver class RangeInternals$LeftScalarRange does not define or inherit ... left()'. A defect the rung does not cause, recorded (fix 2).
- **NumGet**, a getter on a numeral receiver: `(2.5).nextUp`, `(2.5).asRR64`, `(3).asRR64` (old: `asFloat(2.5)`, `asFloat(3)`). Walk new and old, and compiled new and old under the one library, each print `nextUp 2.5000000000000004`, `asRR64 2.5`, `intAsRR64 3.0`. The worker's probe (`a: RR64 = (2.5).asRR64; println(a)`) dies compiled, but so does `a: RR64 = 2.5; println(a)` (PrintRR): 'NoSuchMethodError: ... fortress.FortressLibrary.println(fortress.FortressLibrary$Number)', row 1098, not the getter. So D3's untraced NoSuchMethodError, and the worker's third question for the curator, rest on row 1098; the numeral receiver takes its default, `RR64`, as revival-changes.md, "Numbers", has it for any place that fixes no type ("Elsewhere the numeral takes its default"), and both paths run it so.
- **Reserved points.** A demo: `buffons.fss` (a rewritten line; it has `atomic` blocks and `var`s) under walk, new and old, at `FORTRESS_THREADS=1` and `=4`: each exits 0 and prints its end, 'Buffons: estimated Pi = ... took time ...'. A team test: `testRR32.fss` and `expTest.fss`, new through `harness-one.sh`, old (the base's text) through the base build's `harness-one.sh`: `OK (2 tests)` each. A model line: none changes (`grep -rn 'asFloat\|asRR64' explorations/run-c4/src explorations/apl/mg` prints nothing).

## Findings and fixes

1. **AnyNativesIntrinsicWalk's "computed RR64" became a numeral** (`ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:19`): the rewrite `r: RR64 = asFloat(3)` to `r: RR64 = 3` leaves the assertion 'a computed RR64's ilk' false, against the rung's own D4. Correction, c8752ac1ca: `r: RR64 = i.asRR64` over the test's `i: ZZ32 = 3`. `harness-one.sh ... AnyNativesIntrinsicWalk.fss` on the head: 'OK (1 test)'. REPORT.md's "except in three places that keep a computed value" is four with it.
2. **A string's left-bounded range subscript dies compiled under the one library** (home 2, a linkage failure at run time; `Library/RangeInternals.fss:682` declares `getter left(): Just[\ZZ32\]` beside `Range`'s `abstract getter left(): Maybe[\I\]`, `Library/FortressLibrary.fsi:2328`). 2b4ddd4995 adds `ProjectFortress/one_library_tests/OneLibraryOpenRangeSubscript.fss` and `.test` (compile) and `XXXOneLibraryRunOpenRangeSubscript.test` (run, `run_out_contains=REACHED`), in the folder's form beside `OneLibraryHalf`, and the row NEW-F-1 in record.md (`ledger.py check --rows`: '1 rows, 0 fail the template'). The answer is the specification's: `basic/expressions/ranges.tex`, "Ranges", "The implicit range a: ... treated as a:u". Through the harness:

       Expected failure: on the rung's head, under FORTRESS_LIBRARY=one, OneLibraryOpenRangeSubscript compiles (OK) and XXXOneLibraryRunOpenRangeSubscript's run dies after REACHED with an AbstractMethodError of left(), which the harness reports as an expected failure; OK (2 tests)
       $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk-xxx1 ProjectFortress/one_library_tests OneLibraryOpenRangeSubscript.test XXXOneLibraryRunOpenRangeSubscript.test
       . run ProjectFortress/one_library_tests/OneLibraryOpenRangeSubscript (1319ms) REACHED
       Saw expected failure (Exit code != 0)
       OK (2 tests)

   With `t = "25"` in place of `t = s[2:]` for one run (restored after): 'Did not see expected failure', 'FAILURES!!!', 'Tests run: 2,  Failures: 1'. On the base's code (`FORTRESS_LIBRARY=one old-fortress.sh ... junit` of the two files): 'Saw expected failure (Exit code != 0)', 'OK (2 tests)'. The tests are outside the section's files (a point to report).
3. **A citation off by a line**: record.md's Revival change cited `Specification-1.0-frozen/basic/traits.tex:430` for "A getter method must not throw any checked exception.", which stands at `:431`. Correction, 9d9d2ea409.

No fix changes the library, walk, the checker or a shared phase, so no whole suite is due; `ant testOneLibrary` gains the two files above.

## Where I differ from the worker's account

- D3: the compiled `NoSuchMethodError` of the probe is row 1098's `println` at `Number`, not the getter on a numeral (NumGet and PrintRR above). Its third question for the curator is answered by the rule on a numeral's default; it is not forwarded as open.
- REPORT.md's "Programs run old against new" lists none of its own beyond the two tests; the differentials above cover the rewritten library sites.

## For the gather

The skill's `references/revival-changes.md` ("`Number` declares nothing (P-165)", "`/` on two integers answers a `QQ`", "A numeral converts where it stands") and `references/library.md` name `asFloat` as the one library's conversion; REPORT.md lists them for the skill writer. F-324's rewrite and row 579's rewrite are in record.md; NEW-F-1 is added by `ledger.py add`.

## Verdict

Approved: the change is right with the three corrections above, none contested.
