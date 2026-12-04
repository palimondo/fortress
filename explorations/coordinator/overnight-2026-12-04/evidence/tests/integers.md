<!-- The test of decisions for the re-sort's chunk "integers" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "integers"

Run `scen-a`, from the brief `briefs/S01-scenarios.md`. The test is `tests/integers/questions.md` and `tests/integers/key.md` beside this file, in the form of `process-engineering/record-test/2026-11-24/` and `2026-12-03/`: a role, the entries as `{FACTS n}` lines, a task; the key with the right decision, the sentences, where else the facts live, the pointer, the wrong answers and the rubric (decision 0 to 2, sources 0 to 1; total 18). The kit's `fill.py` fills it: run on the base, it fills 16 placeholders.

## The base

`main` at `4858da4d8e4fa1e121ab551b5164081767d8f80f`, named in the head of `questions.md`. FACTS, the ledger, POSITIONS and the reports were read as they stand there; `overnight-2026-12-04/runs/` was not opened.

## The scenarios

No scenario of 2026-11-24 rests on entries of this chunk alone (their entries are F-99, F-107, F-145, F-147, F-374, F-179, F-240, F-43, F-141, F-143, F-228, F-221, F-373, F-401, F-229, F-151, F-279, F-264, F-166, F-47, F-167, F-350, F-356, F-355, F-383, F-103), so all six are new. They are numbered I1 to I6, so that they do not collide with the numbers of the other chunks' tests.

| Scenario | Entries quoted | What the map does to them (sections 5 and 6), and why the scenario aims there |
|---|---|---|
| I1. Shifts and overflow in a twin pair | F-124, F-125, F-132 | F-125 merged into F-124; F-124 split, its claims 4 to 6 (the compiled negation, division and multiplication at the minimum) to F-132, whose opening is walk's and which says "The compiled path is outside this fact", and its claim 2 (`narrow`) to F-331. A rewrite can lose which path each answer is on, F-125's "The compiled path declares no `shift` (F-126)", and F-132's compiled gaps. The decision splits the twin's lines into both paths, walk only and rewritten. |
| I2. Numbers of several types at an `RR64` parameter | F-131, F-139, F-324 | F-131 split (claims 9 and 10 to F-228) and its claim 7, "`NN32` does not yet convert into `RR64`: P-75 decides that it will", is of the kind plan and names no row (map section 8): a claim that a writer could judge to change no decision, while the task turns on it (do not add the coercion: P-75, R-575). F-324 split, its `=` claims 4 and 5 to F-280. F-139 is rewritten with three defects (R-387, R-528, R-529). |
| I3. Integer powers at negative and unsigned exponents | F-263, F-261, F-172 | F-261 merged into F-331, its power claim and "No test checks it" (a defect of no row) to F-263; F-263 rewritten with R-441 and R-523, its long body holding the `2^(-1)` condition deep inside. F-172 stays; it gives the specification's rule that the walk test pins. |
| I4. A token's own `=` and a comparison across types | F-280, F-324, F-326 | F-280 is the owner of "equality and equivalence" and takes parts from F-324 (claims 4, 5), F-403 and, against the order, F-366 (claim 7); it carries R-807 beside its property. F-326 is rewritten with R-908 and R-923. |
| I5. The boolean operators beside `AplCore`'s | F-403, F-411 | F-403 split: its `AplCore` claims 7 to 9, with P-181's overload set, go to F-26 in another chunk; its claim 10 (the `APPROX` pointer) is cut. The undecided default of the top-level form (claim 5, kind choice) sits beside them. F-411 holds a specification slip that no row holds (map section 8). |
| I6. A program's own fixed-point number type | F-379, F-388 | F-379 split, its walk load-check claims 7 and 8 to F-252; F-361 merged into it with five claims cut as history; F-359 merged into F-388. F-388 carries R-1081 and R-1082 as bare verdicts whose descriptions the re-sort sends to the rows; the decision needs both rows' content (CONTESTED; "not settled"). |

That is 15 entries of the chunk's 26, and through the moves F-26, F-228, F-252 and F-331 receive claims that a scenario needs. The chunk's other eleven (F-313, F-126, F-128, F-130, F-138, F-305, F-316, F-331, F-361, F-168, F-359) have no placeholder; F-126 and F-128 are reached by pointer in I1 and I2. Claims that section 8 lists as unsettled were kept out of the keys or checked first: F-138 claim 5 (R-442's text does not hold it) is not used; F-324 claim 3 against the skill was checked (below); F-131 claim 7 and F-411 claim 5 were checked against P-75 and R-575 and against the specification.

## The key's sentences checked against the tree

Each scenario's key lists its checks under "Checked against the tree at the base". In short:

- I1: `simpleIntArith.intBitLeftShift` and `intBitRightShift` (`nativeHelpers/simpleIntArith.java:369-377`), bound for `ZZ32` by both libraries (`CompilerBuiltin.fss:735-736`, `FortressLibrary.fss:934-935`); `intOverflowingDiv` (`:78-82`) and `longOverflowingNeg` (`simpleLongArith.java:101-104`) with their prelude bindings; the prelude's `ZZ64` `narrow` (`CompilerBuiltin.fss:658`), its `NN32` with `<<<` and no `LSHIFT` (`:798-801`), its `ZZ` with `<<<` (`:550`) and no `shift`; walk's `ZZ` `shift` (`FortressLibrary.fss:1278-1280`) and its overflow (`simpleArbitraryPrecisionArith.java:111-120`); the tests named exist.
- I2: `RR64`'s coercions and `=` declarations, `ZZ32`'s `=` at `RR64`, none in `ZZ64` or `NN32`; the fallback `=` at `FortressLibrary.fss:96`; the getter `asRR64` on all eight types (`FortressLibrary.fsi`, `FortressBuiltin.fsi`); `NumberMixedEqualityWalk.fss:114`; R-575 CONTESTED and R-387 NEGATIVE-VERIFIED.
- I3: walk's `ZZ32` power and `intPower` (`FortressLibrary.fss:942-944`, `simpleIntArith.java:450-460`), `powerCount32` (`FortressLibrary.fss:828-850`); `IntegerPowerContractWalk.fss:38`, `:94`; `basic-integers.tex:562-574`; the prelude's `QQ`-less api and its `/` and `^` (`CompilerBuiltin.fsi:417`, `:424-425`); the `XXX` tests exist.
- I4: `FortressLibrary.fss:96`, `:98`, `:100-103`, `:308`; `List.fsi:69`; `XXXNotEqualOwnEquality.fss`.
- I5: `FortressLibrary.fss:4940-4946`; `CompilerBuiltin.fss:998-1003` and no `majority`; `AplCore.fss:207-228`; `booleans.tex:293-294` and `:138`; the model program's imports; `OneLibraryBooleanOplusNandNorMajority.test`.
- I6: the `.test` keys of `XXXNumberTypeExtendRefusedCompiled`, `NumberTypeExtendRefusedWalk` and `XXXTypecaseArmExcludedRefused`; the one library's value objects; the prelude's open `Number` (`CompilerBuiltin.fsi:96`).

## What the checks found, beside the keys

None of these is a claim of a key; each is noted where a key meets it, for the writer and the judge of the chunk.

- F-261's "No test checks it" is narrow at the base: since 2026-11-07 `tests/NativeHelperShiftPowerWalk.fss:280` checks the like case of an `NN64` exponent of 2^63 at base 2; the `NN32` exponent from `unsigned(-1)` is still unchecked.
- F-379's line numbers of the five objects have drifted (`ZZ32` is at `FortressLibrary.fss:854`, not `:846`; `ZZ64` `:959`, `NN64` `:1071`, `ZZ` `:1178`), and F-280's `List.fsi:67` is now `:69`.
- The `fortress-repo` skill's `references/revival-changes.md`, "Numbers", still says that the one library declares `asFloat` and not the getter `asRR64`; the tree has the getter on all eight types and no `asFloat`, as F-324 says (map section 8 settled it). A reader who trusts the skill there writes a call that finds no declaration; the keys of I2 and I4 count `asFloat` as wrong.
- F-403's "no line of microGPT imports `AplCore`" holds for the model program (`explorations/apl/mg/`); the older `explorations/apl/microgpt/MicroGptApl.fss` imports it.

## Decisions taken

- The scenarios are numbered I1 to I6, not continuing the record test's 13 to 17, since six chunks write tests tonight.
- I3's key keeps the line (c) in the walk test, with its message corrected, because F-261 says no test checks it; it does not rest on the reading that `zero^unsigned(k)` is 0, which the key states only as a note.
- I5's key treats the specification's `NOR` slip as the coordinator's to record for a specification rung, since no row holds it and an APL rung does not edit the specification; either a row or a line on the specification's list scores.

## Pushing

`main` was not pushed: `git log origin/main..main` listed other workers' commits of the night beside this run's, twice, and the committing rule pushes only one's own commits.

## The final message

Chunk integers: 6 scenarios (I1 to I6), written at base 4858da4d8e4fa1e121ab551b5164081767d8f80f.
I1 F-124, F-125, F-132; I2 F-131, F-139, F-324; I3 F-263, F-261, F-172; I4 F-280, F-324, F-326; I5 F-403, F-411; I6 F-379, F-388.
Commit 5d477cb37 (the test, its key and this report), not pushed: other workers' unpushed commits were on main.
DONE
