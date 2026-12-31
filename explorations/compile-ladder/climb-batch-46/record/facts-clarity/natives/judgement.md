<!-- The judgement of the clarity workflow's chunk "natives" of FACTS (re-sort mode: F-666, F-298, F-299, F-308, F-322, F-670, F-671, F-674, F-675), 2026-12-26, after the second cold read: 5 apply; F-666, F-298, F-299 and F-308 held as one group for one sentence of F-299 that a run refutes; the runs, the trial on a scratch copy, the measures, and what waits on the applier. -->

# Chunk "natives": judgement

Base: `main` at `f65be402a1`. The nine lines of FACTS are the texts of `plan.md`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. I read each sentence of the fix round at its source, and ran a few small programs where only a reading stood behind a claim.

**Verdicts: 5 apply, 4 hold.** Applied, each alone: F-322 with the row R-846 and one repoint, F-670, F-671, F-674, F-675. Held as one group: F-666, F-298, F-299, F-308, and the new row R-?1 with them. There is one ground, one sentence of F-299. `queue.md` has the sentence that mends it, and the sources settle it, so the curator need not be asked.

## The held group

Claims move among the four: the refusals from F-298 (C7) and F-299 (C6) to F-666, and a program's own type of a library type's name from F-299 (C7) and F-308 (C5) to F-666. `resort.md` rules a move as one: all of its blocks or none. So F-299's fault holds the other three, which I would apply as they stand.

- **F-299: hold.** The sentence, which came from a wording of `check.md`: "That is at load, but in a dotted method of a generic trait or object when an instance's method is made (R-864), and in a local function when its block runs". It names two exceptions, and there is a third: a generic function that is not overloaded. Walk makes its closure when an instance is made (`FGenericFunction.newClosure`, reached from `getSymbolic` and `typeApply`), so a misfit there does not stop the program at load. Runs 1 and 2 below show it. A worker would act wrongly: the second reader concluded that a load vouches for every binding but the two kinds named, and a generic function is how a program binds the array store's helpers (`elementAt[\E\]` in `NativeHelperOwnOperationFormsWalk`, a test that the entry names). Nothing in the folder settles it. The old text is wrong in more cases, since it says "at load" with no exception; `queue.md` says so.
  The rest holds. The local function: run 3, which was only read before. The list of `carried`, the names and their apis, `self`, the header: `StaticNativeApp`. The own operations: `NativeApp.OWN_OPERATIONS` and `ARRAY_HELPERS`. The forms: `NativeHelperOwnOperationFormsWalk`. The rows' words: R-864, R-928, R-1806, R-1807. The removal of R-846 passes: the row is about a glue class.
- **F-666: held with it.** The text holds in `NativeTypes`: the rows, `names`, `choose`, `Choice.under` (the interface of `Any` takes less than `Object`, as the writer has it against the check), the four refusals, `transferred`. The cast at a type parameter: `Natives.scala`, `gives` and `made`. What walk needs for a new type: `StaticNativeApp`, `carried`, `unbox`, `box`. F-519's places: that entry. "No test holds the refusal of several overloads": a search of the tests finds none.
- **F-298: held with it.** The correction is right, and now it is seen: run 4. The node and its arguments: `PreDisambiguationDesugaringVisitor.withNativeOperation`, `forLetFn`, `forFnDecl`. The commands that pass a misspelt helper: rung P's report, section 6. The gap: P-58, "The compiled path is to refuse a string that names no helper". R-368's sentence says what the row says.
- **F-308: held with it.** The one transfer that checks a range: `simpleChar.java`. The signed helper: `rung-natives-hard/SKEPTIC.md`, "The failure mode"; the rule today: `NativeTypesJUTest.testATypeOfTheSameJavaTypeIsAnother`. The gate runs `SmallIntegerTypes` compiled: `gate/suite-compiled.tsv`.
- **R-?1: held with F-298.** True today, by run 4. No `final.add`.

## The applied entries

- **F-322: apply.** The narrower opening holds: a row of `Object` takes any parameter on the compiled path. The row of `String` is `NO_PARAMETER`, that of `FlatString` is `BOUND` (`NativeTypes`, `ONE_LIBRARY`). `self`: both paths ask the same rows (`Natives.scala` and `StaticNativeApp`, `takes`). `match` in `FortressLibrary.fss` has the two overloads. It does not depend on the held group: its pointer to F-666, "the rule", is right in the old text too, and only the name of one test, `NativeHelperFlatStringResultCompiled`, stands in both until the group lands.
  - **R-846 goes with it** (`final.rewrite`): the false sentence, that a helper in a method of `String` gets the same text, is corrected by F-322's own claim. The methods named in place of line numbers are right (`Util.SS2B`, `S2V`, `FObject.getString`, `FTraitOrObject.toString`). Its "refused at load" is as short as F-299's, but here only the refusal matters: no helper receives the wrong text, whenever it is refused.
  - **The repoint goes with it** (`final-repoint.md`): `PLAN.md:78`. The checker refuses the binding too, so its sentence is false.
- **F-670: apply.** The rule and the folders: `RunTimeAloneJUTest`, `RUN_TIME` and `SHARED`. About a thousand classes on the one library, none on the prelude, one program, by the JVM's list: `perf-probes/runtime-alone/REPORT.md`, section 2; the count before the change is that of `edd573470`, on which the branch stands. "A table that both need": the same report, section 1. The removals pass: a search by its name finds each class that moved, and the finding on `Class.forName` was of its day.
- **F-671: apply.** The second claim left the opening. What has no template: `loadClassHoldingLock`, whose `switch` sends arrows, tuples, unions, plain closures and the descriptors of tuples and arrows to methods of their own, and the rest that is expanded to `Stamping.stamp`. The place of a pass: `Stamping.stamp`, and the probe's report, section 1. The removal of `only()` passes.
- **F-674: apply.** The limit of the fix round holds: `onEmptyStack` calls `keep` for each waiting value and for the block's own value, and `keep` writes `ASTORE` to one local. `above` and `evalBeside` with `STAYS` register a value. The removal of the list of places passes: the opening says "wherever they stand", `ArmInLineJUTest` holds the arm that runs in line, and no entry cites F-674 for the list.
- **F-675: apply.** Each named place counts by hand: `generateCall` and `generateLeafCall`, `instantiateWrappedArrow`, `instantiateAbstractArrow`, `instantiateConcreteTuple`, `instantiateUnion`, `Instantiater.callAtTuple`, `FortressMethodAdapter.generateNewBody`; `armCallsVarargsDeclaration` is from the probe's report, section 7. I searched `runtimeSystem/` and `compiler/` for `visitVarInsn` again and found no other place that counts parameters so. The finder's `long`: `Entry.FINDER_SIGNATURE`. F-502 still finds what it cites.

What the second reader still raises in these five is terms: descriptor, union, finder and `Entry` are in `concepts.md`; I added the plain function.

## The runs

All on the build of `main` at `f65be402a1`, one thread, in private caches folders of mine.

1. Walk, a program that never calls `g[\T\](x: ZZ32, y: T): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.intOverflowingAdd")`: it prints `loaded`, rc 0. So does one whose generic function names `arrayOps.gett`, which does not exist. With a second overload of `g`, the load is refused.
2. Walk, the same program with the call `g[\ZZ32\](1, 2)` after `println("loaded")`: `loaded`, then 'no Java type carries the declared type of parameter y.', rc 1.
3. Walk, a local `g(x: ZZ32): Boolean` bound to `intNeg` in a function `once`: not called, the program loads and ends, rc 0; called, it stops when the block runs, 'has no overload that fits the declaration's types, ZZ32->Boolean'.
4. `FORTRESS_LIBRARY=one`, `link` and `run` of `compiler_tests/XXXNativeHelperOutsidePackageCompiled.fss`: the link passes, and the run stops, 'FAIL: Implementation should not invoke builtinPrimitive java.lang.Math.abs'.
5. `perf-probes/native-node/programs/CharOutOfRange.fss`: walk prints `-5`, `5`, `no error`; compiled against the one library, `-5`, `overflow`.

These settle the three cases of `proposals.md`, "For a worker to run".

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: none. A line number in an applied line: none.
- `clean.txt`, `proposals.md` and `proposals.apply` hold the same nine lines, and `final.apply` five of them, letter for letter.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories at `f65be402a1`, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "row 846: rewritten (1053 characters)", "1 changes"; `record.py apply final.apply`, five entries "rewritten", exit 0; `record.py check`, and with `--base HEAD`, "FACTS.md 531 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before; `ledger.py check`, "1848 rows, 0 fail the template". Each of the five lines stands in FACTS letter for letter.
- Then, on the same copy, the held group with F-299's sentence mended as `queue.md` has it: `ledger.py add` took the new row (it became 1850 there), `record.py apply` rewrote the four, and both checks gave 0 failures. The copy is deleted, and `md5sum` shows the six files of `main` unchanged.

## Measures

- **Entries:** 9 old, 9 new, of which F-666, F-298, F-299 and F-308 stay old.
- **Characters:** 14,157 old, 15,083 new; 18,287 once the group lands. **Openings:** 1,360 old, 1,260 new; 1,302 once the group lands.
- **Claims** (83 in `plan.md`): kept 35, some corrected or shortened; moved 0; sent to a row 0; kept for a receiver's chunk 0; removed 1 (F-674's C5); held 47. Parts removed from kept claims: F-670's C2, C3, C6 and C7, F-671's C2, F-675's C3.
- **Rows:** 1 rewritten (R-846), 0 added; 1 held (R-?1).
- **Entries over 600 characters:** 9 old, 9 new.
- **Tokens that the writer stream wrote:** 292,099 (`writer-1.log`) and 85,399 (`writer-2.log`, context 377,498).
- **Each entry's length**, in characters. "Check" is the checker's table, on the text before the fix round; "Bytes" is `wc -c` of the final line with its newline. R-846 has 1,054 bytes, its notes 640 characters.

| Entry | Old | Check | Final | Bytes | Opening old | Opening final |
|---|---|---|---|---|---|---|
| F-666 | 2,169 | 3,604 | held: 2,169 (the new text 4,094) | | 195 | 195 (216) |
| F-298 | 2,519 | 2,888 | held: 2,519 (3,054) | | 180 | 180 (190) |
| F-299 | 2,783 | 2,815 | held: 2,783 (3,086) | | 150 | 150 (157) |
| F-308 | 1,471 | 1,694 | held: 1,471 (1,912) | | 184 | 184 (188) |
| F-322 | 764 | 1,070 | 1,070 | 1,071 | 115 | 156 |
| F-670 | 1,365 | 1,174 | 1,174 | 1,175 | 98 | 98 |
| F-671 | 922 | 1,164 | 1,189 | 1,190 | 232 | 99 |
| F-674 | 1,245 | 1,121 | 1,184 | 1,185 | 106 | 106 |
| F-675 | 919 | 1,346 | 1,524 | 1,525 | 100 | 92 |

## For the coordinator

- **The held group needs one sentence, not a decision** (`queue.md`). Its texts are the four blocks of `proposals.apply` and the row of `proposals.add`. Until it lands, FACTS says four false things: that a compile refuses a string outside the package (F-298), that a new type needs a row "and nothing anywhere else" (F-666), that every transfer is an identity (F-308), and that walk refuses every misfit at load (F-299).
- **R-864's gap has two more shapes**, a generic function that is not overloaded and a local function (runs 1 to 3). The row names a generic type's dotted method alone. It can take them in its notes, or they get a row of their own.
- **A defect without a row** (run 5): a helper over an `int` bound at `Char` gives walk a character outside the range, with no error, where the compiled path raises `IntegerOverflow`. `StaticNativeApp.box` calls `FChar.make`, which checks nothing.
- **F-18**, outside the chunk, sends a worker to `readAndExpandGenericThing` for a change that F-671 places in `Stamping.stamp`. The two do not conflict.

## For the chunks that follow

- Claims kept in a giver for another chunk, claims of a giver outside the chunk, and homes that depart from the plan: none.
- For the applier, with F-322 (`final-repoint.md`): `explorations/coordinator/PLAN.md:78`, one sentence to cut.
- F-180 and P-169 cite F-299 for claims that both its old and its new text hold. No pointer changes.
