<!-- The probe of C5's quick check after climb batch 39 (2026-12-09, at ed7fe1a9a3): walk calls `0 MAX m0` ambiguous because its coercion path compares the declarations' instances, and the library's new sized MAX has the instance of C5's own; the fix drops C5's vocabulary MAX, which the library now holds (P-88, P-27), and a draft row records walk's defect, which predates the batch. -->

# C5's check and the library's sized `MAX`: walk's tie on the coercion path

**Setup.**
- Tree: the worktree `/home/user/fortress-c5max`, branch `probe-c5-max-2026-12-09`, at `ed7fe1a9a3`, seeded from `/home/user/fortress-base39` (`690f0eaa69`) and built once (`ant compileAll`, BUILD SUCCESSFUL, its caches started again, empty).
- Old code: `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 /home/user/fortress-c5max/tmp/old-caches P.fss`. `git diff --stat 690f0eaa69 190640f2dc -- Library ProjectFortress/LibraryBuiltin ProjectFortress/src` prints nothing, so the base build runs the library and walk of `190640f2dc`, the tree before the batch's gather.
- Every program ran under walk with the skill's setup lines, `FORTRESS_THREADS=1`. The machine: `nproc 4`, `Intel(R) Xeon(R) Processor @ 2.30GHz`, `openjdk version "25.0.5.1"`. No timing is kept.
- The programs are in this folder. `run-probes.sh`, the loop that ran them, is scratch: it runs each from this folder with `bin/fortress P.fss`, or through `old-fortress.sh` as above.
- Nothing in the original tree was edited. The change is two lines of C5's vocabulary.

**In short.** At `mr = 0 MAX m0` no declaration takes the numeral at its default, so walk tries the declarations applicable with coercion. It compares them by their instances at the call. The library's new `MAX` at a sized `Matrix` (`Library/FortressLibrary.fss:3341-3343`), instantiated at `RR64, 16, 64`, has exactly the parameter types of C5's own `MAX` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:23`) at `16, 64`: `(RR64, Matrix[\RR64,16,64\])`. Neither is more specific than the other, so walk stops with 'Ambiguous coercion'. By the parameter types they declare, C5's lies strictly inside the library's and should run (`Specification/basic/conversions-coercions.tex:540-543`, P-46). Walk's coercion path has compared instances since before the batch: a program without any library operator shows the same tie on the base. The library's new pair overloads validly, and no program without its own `MAX` meets it. The fix is in C5's vocabulary alone: drop its `MAX`, which P-88 leaves to the library's scalar-extension block and which the library now holds at a sized `Matrix`. All three quick checks pass with it. Walk's defect is the draft row in section 8, for a climb batch.

## 1. The failure, reproduced

`explorations/coordinator/tools/mg-run.sh tmp/mg-landed landed` on the landed tree (exit 1):

    --- landed MicroGptQuick 2026-12-09T05:29:02Z
    loader: max |θ - P0| over 4192: diff 0.0 PASS
    corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
    com.sun.fortress.exceptions.ProgramError: /home/user/fortress-c5max/explorations/run-c5/fable/src/MicroGpt.fss:45:68:
    Ambiguous coercion, args = (0: ZZ32,__DefaultMatrix[\RR64,16,64\]), applicable with coercion = {
      coerced MAX[\T extends FortressLibrary.Number MultiplicativeRing[\T\] StandardMax[\T\],nat n,nat m\](other:T,me:Matrix[\T,n,m\]):Matrix[\T,n,m\][\RR64,16,64\] (RR64,Matrix[\RR64,16,64\])->Matrix[\RR64,16,64\] .../Library/FortressLibrary.fss:3341:1-3350:27
      coerced MAX[\T extends FortressLibrary.Number StandardMax[\T\],I extends FortressLibrary.Index\](y:T,x:Array[\T,I\]):Array[\T,I\][\RR64,(ZZ32,ZZ32)\] (RR64,Array[\RR64,(ZZ32,ZZ32)\])->Array[\RR64,(ZZ32,ZZ32)\] .../Library/FortressLibrary.fss:5286:1-5287:1
      coerced MAX[\nat r,nat c\](x:FortressLibrary.RR64,a:Matrix[\FortressLibrary.RR64,r,c\]):Matrix[\FortressLibrary.RR64,r,c\][\16,64\] (RR64,Matrix[\RR64,16,64\])->Matrix[\RR64,16,64\] .../explorations/run-c5/fable/lib/ArrayAlgebra.fss:23:1-95}
    rc=1 secs=46

(The message is one line; it is split here at each `coerced`.) C4's and the APL program's checks: `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, `rc=0`. The commit stage's reading holds: three declarations apply with coercion. The tie is between the first and the third, whose instances are equal; the `Array` one lies below both and takes no part in it. On the base, C5's check passed 7 of 7 (`explorations/run-c5/fable/fast-2026-12-08.md`, section 5, run 5).

## 2. Small programs, on the landed tree and the base

Each program prints its results, and the run-time type of each answer by a `typecase`. "Landed": `bin/fortress P.fss` in this worktree. "Base": the same program through `old-fortress.sh`.

| program | what it calls | landed | base |
|---|---|---|---|
| `MaxNumeralMatrix.fss` | `0 MAX m`, `m MAX 0`, `m = matrix[\RR64,2,3\]()...`; no `MAX` of its own | `0.0 2.5 Matrix[RR64,2,3]`, rc=0 | same, rc=0 |
| `MaxNumeralArray.fss` | the numeral with `array[\RR64\](2,3)` (a `Matrix` at run time), a `Vector[\RR64,3\]`, and `array[\RR64\](2,2,2)` (a rank-3 `Array`, no `Matrix`), each way round | every line answers, rc=0 | same, rc=0 |
| `MaxTypedMatrix.fss` | `z MAX m`, `m MAX z`, `z: RR64 = 0` | rc=0 | rc=0 |
| `MaxTypedArray.fss` | `z` with the three arrays above, each way round | rc=0 | rc=0 |
| `MaxOwnNumeralMatrix.fss` | C5's shape: its own `MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\])`, called `0 MAX m` | 'Ambiguous coercion', the same three, rc=1 | `(the program's own MAX ran)`, rc=0 |
| `MaxOwnZZ32Matrix.fss` | C5's shape, called `i MAX m` with `i: ZZ32 = 0` | 'Ambiguous coercion', rc=1 | own `MAX` ran, rc=0 |
| `MaxOwnTypedMatrix.fss` | C5's shape, called `z MAX m` with `z: RR64 = 0` | own `MAX` ran, rc=0 | own `MAX` ran, rc=0 |
| `CoercedTieBox.fss` | no library operator: `pick[\T extends Number\](x: T, b: Box[\T\])` beside `pick(x: RR64, b: Box[\RR64\])`, called with an `RR64` and with a `ZZ32` | `pick(y, b), no coercion: plain`, then 'Ambiguous coercion, args = (0: ZZ32,Box[\RR64\])', rc=1 | the same, rc=1 |
| `CoercedTieBoxNumeral.fss` | the same pair, called `pick(0, b)` | 'Ambiguous coercion', rc=1 | the same, rc=1 |

So the ambiguity does not reach a program that declares no `MAX` of its own, at a numeral or a typed `RR64`, with a sized `Matrix`, an unsized rank-2 `Array` (which `array` builds as a `Matrix` for `RR64`, through `__arr2` and `array2`, `Library/FortressLibrary.fss:2509-2510`, `:3259`), a `Vector` or a rank-3 `Array`. It reaches a program that declares its own sized `MAX` at any call that converts an argument, a numeral or a `ZZ32` value. The tie itself is older than the batch: `CoercedTieBox` fails alike on the base. The batch's library declaration made C5's call one of its cases.

On the compiled path, against the one library, `FORTRESS_LIBRARY=one bin/fortress typecheck` accepts `MaxOwnNumeralMatrix.fss`, `CoercedTieBox.fss` and `CoercedTieBoxNumeral.fss` (rc=0); copies with a planted error (`r: String = 0 MAX m`, `s: ZZ32 = pick(i, b)`) are refused at that line ('Right-hand side has type String, but declared type is ZZ32.'), so the body is read and the call typed. The compiled run was not tried. Under the compiler's prelude `CoercedTieBox` does not compile: the prelude has no coercion from `ZZ32` to `RR64` ('(RR64, Box[\RR64\])->String is not applicable to an argument of type (ZZ32, Box[\RR64\])').

## 3. Why walk calls the choice ambiguous

The steps, in `interpreter/evaluator/values/OverloadedFunction.java` at `ed7fe1a9a3`:

1. **A numeral at a call (F-366, P-46).** `bestMatch` sends a call with a numeral to `bestMatchForNumerals` (`:2592`, `:2624`). It first seeks the declaration that fits the numeral at its default, `ZZ32`: none does. C5's `x: RR64` does not admit a `ZZ32`; the two generic declarations would need `T` to be `ZZ32` and `RR64` at once. So F-366's rule, a declaration strictly below the one that fits at the default, has nothing to start from, and the coercion attempt runs.
2. **A choice with coercion (F-349).** `bestMatchWithCoercion` (`:2747`) instantiates each generic declaration by inference with promotion and compares the instances' domains with `Coercions.moreSpecific` (`:2783`). The library's sized `MAX` at `[\RR64,16,64\]` and C5's at `[\16,64\]` both have the domain `(RR64, Matrix[\RR64,16,64\])`, so neither is more specific. `mostSpecificThroughOthers` (`:2810-2832`), F-349's rule, finds both more specific than the `Array` one and neither more specific than the other, answers -1, and the call stops, 'Ambiguous coercion' (`:2792`).
3. **The tie's fallback.** `bestMatchForNumerals` catches the error and tries the call with the numeral read as a `ZZ32` value (`:2642-2648`). That is the coercion path again, with the same tie, so the first error is raised. `MaxOwnZZ32Matrix` shows the same tie with no numeral at all.

What the rules ask instead: "A declaration with static parameters is applicable, without or with coercion, when some instance of it whose static arguments satisfy their bounds is, and declarations are compared on the parameter types they declare" (`Specification/basic/conversions-coercions.tex:540-543`; the set of parameter types and its most specific element, `:607-638`); P-46: "The declaration that runs is chosen on the parameter types that each overload declares: first those that apply, then the most specific of them (P-45)." C5's declared `(RR64, Matrix[\RR64,r,c\])` lies strictly inside the library's `(T, Matrix[\T,n,m\])` (`RR64` meets `T`'s bound), so C5's is the most specific and runs. Walk's path without coercion already reads declared domains: `bestMatchInternal` compares by `preferredDeclaration` and `moreSpecificDeclaration` (`:2877`, `:3089-3096`), which is why `z MAX m` with a typed `RR64` runs C5's `MAX` (`MaxOwnTypedMatrix`). The choice on the coercion path decides only the conversions: `CoercedCall` converts the arguments and dispatches them again as an ordinary call (`Coercions.java:469-470`). The two tied candidates make the same conversion, `0` to `RR64`, so either answer would run C5's `MAX`. The error is walk's alone, and it is a defect (section 8).

Before the batch only the `Array` `MAX` and C5's applied; C5's instance lies strictly below, so it ran (the base column of section 2).

## 4. Why rung L added the declaration, and whether the library's pair overloads validly

**Why.** Rung L's row and section (`explorations/coordinator/CLIMB-BATCH-39.md:101-129`, `:875-900`) give R-1342: "a `Vector` or a `Matrix` plus a number answers the unsized `Array`, so the checker loses the size", fixed "in the library's own way: the sized scalar operators as its `DOT` and juxtaposition between a `Vector` or `Matrix` and a `T` are declared", under P-27. The rung's report (`explorations/compile-ladder/rung-library-scalar-float/REPORT.md`, sections 1, 4 and 12) declared `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round (`Library/FortressLibrary.fsi:2883-2890`, `Library/FortressLibrary.fss:3313-3343`), and left the eight at a `Vector` out, refused by P-45's positional rule. The brief reserved "walk's choice of your declarations at microGPT's `v + c` and `c - v`, which the commit stage's quick checks cover" (`CLIMB-BATCH-39.md:898`): the commit stage is where this failure was meant to show.

**Valid overloading.** The new `MAX` at a `Matrix` and the older one at an `Array` nest: `T`'s bound `{ Number, MultiplicativeRing[\T\], StandardMax[\T\] }` lies inside `{ Number, StandardMax[\T\] }`, a `Matrix[\T,n,m\]` is an `Array[\T,(ZZ32,ZZ32)\]`, and the return types nest the same way, so the Return Type Rule holds. P-45's positional rule does not compare them (three static parameters against two; the rung's report, section 4). The compiled checker counts 0 errors in `FortressLibrary` (`check.sh`, section 7), and walk loads the library. At a call, the pair alone never ties under walk either: wherever both apply, the `Matrix` one's instance has a `Matrix` where the other's has an `Array`, so it is strictly more specific, on the coercion path too (`MaxNumeralMatrix`, `MaxNumeralArray`, `MaxTypedMatrix`, `MaxTypedArray`). The pair becomes ambiguous only beside a third declaration whose instance at the call equals the `Matrix` one's: a program's own sized `MAX`, at a call that converts an argument. That is walk's defect, not the library's. Which of the library's two ran in the probes is read in the code, not shown by a run: both answer a `Matrix` for a `Matrix`.

## 5. Why C4 and the APL program do not meet it

Both lack the two conditions that the tie needs.
- **No `MAX` of their own.** C4's vocabulary leaves `+`, `-`, `MIN` and `MAX` between an array and a scalar to the library (`explorations/run-c4/src/FlatArrays.fss:20-24`, P-88). The APL program's vocabulary, `FlatArrays2`, declares no `MAX` (`grep -n MAX explorations/apl/mg/AplMg.fss explorations/apl/mg/AplMgSyntax.fss explorations/apl/mg/FlatArrays2.fss` prints nothing).
- **No conversion.** C4 writes `mr = 0.0 MAX m0` (`explorations/run-c4/src/MicroGptFlat.fss:55`), and the APL grammar expands `Mr←0⌈M0` to `0.0 MAX (r)` (`explorations/apl/mg/AplMgSyntax.fsi:224-225`). A float numeral fits `T` at its default, `RR64`, so walk chooses without coercion, on declared domains.

Even with an integer numeral, a program without its own `MAX` runs (`MaxNumeralMatrix`).

## 6. The ways to make C5's check pass

| way | what it touches | a model line | run here | verdict |
|---|---|---|---|---|
| **A. Drop C5's vocabulary `MAX`** (`lib/ArrayAlgebra.fss:23`, `lib/ArrayAlgebra.fsi:24`). `0 MAX m0` then runs the library's sized `MAX`, which answers a `Matrix[\RR64,16,64\]` with the same elements (`other MAX e` per element, as C5's `x MAX e`). | C5's vocabulary only | none | yes: 3 of 3 checks pass; the compiled count 0 | **recommended** |
| B. Keep a vocabulary `MAX` that does not tie, as at `x: ZZ32`, so the numeral fits it at its default | C5's vocabulary | none | no | a workaround of walk's defect that changes what the vocabulary means for an `RR64`; against P-88 |
| C. Take the library's `MAX` at a `Matrix` out (`Library/FortressLibrary.fss:3337-3343`, `Library/FortressLibrary.fsi:2889-2890`) | the library | none | no | undoes part of rung L's landed fix of R-1342 for every program |
| D. Walk compares on declared parameter types on the coercion path, as its path without coercion does (`OverloadedFunction.java:2783`, `:2788-2795`, `:2810-2832`; `moreSpecificDeclaration`, `:3089-3096`), or reads candidates of equal instance domains as one, since they convert alike and `CoercedCall` dispatches again | walk | none | no; section 3 shows the converted call runs C5's `MAX` (`MaxOwnTypedMatrix`) | the defect's own repair (section 8); with D alone C5 still declares what P-88 leaves to the library |
| E. Write `mr = 0.0 MAX m0`, as C4 does, so no coercion runs | a model line of `src/` and `short/` | yes | no; `MaxOwnTypedMatrix` is its analogue | the curator's only; not proposed |

**Is C5's vocabulary `MAX` now the library's?** Yes. P-88: "The vocabulary, the array operations that microGPT is written in, declares none of these six operators, an array with a number on either side; the library's scalar-extension block ... serves them." C5's report states its departure and its reason: "The candidate declares `+` and `-` between a `Vector` and a number, and `MAX` between a number and a `Matrix`, at sized types, beside the library's scalar-extension block. C5 does the same: the library's block answers the unsized `Array[\T,I\]` (R-1342)" (`explorations/run-c5/fable/REPORT.md:311`). R-1342's `Matrix` half is fixed, and the library now declares `MAX` between a `T` and a `Matrix[\T,n,m\]`, answering the sized type: the reason is gone for `MAX`, and P-27's rule ("a form that the library has for one ... rank ... and lacks for another" goes into the library) has been carried out by rung L. The `+` and `-` at a `Vector` stay: R-1342's `Vector` half is open.

**Recommended: A**, with D recorded as a row for a climb batch.

## 7. The fix and the checks

The change (vocabulary lines, no model line):

    --- a/explorations/run-c5/fable/lib/ArrayAlgebra.fsi
    @@ -24 @@
    -opr MAX⟦nat r, nat c⟧(x: RR64, a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧
    --- a/explorations/run-c5/fable/lib/ArrayAlgebra.fss
    @@ -23 @@
    -opr MAX⟦nat r, nat c⟧(x: RR64, a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧ = each(fn e ⇒ x MAX e, a)

`explorations/coordinator/tools/mg-run.sh tmp/mg-fixed vocab-max-removed` on this tree, exit 0:

    --- vocab-max-removed MicroGptFlatQuick 2026-12-09T05:34:03Z
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    rc=0 secs=60
    --- vocab-max-removed MicroGptAplQuick 2026-12-09T05:34:03Z
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    rc=0 secs=68
    --- vocab-max-removed MicroGptQuick 2026-12-09T05:34:03Z
    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (7928 ms): diff 0.0 PASS
    step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (4791 ms): diff 4.440892098500626E-16 PASS
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    rc=0 secs=58

The compiled checker over the form against the one library, `explorations/run-c5/fable/check.sh /home/user/fortress-c5max explorations/run-c5/fable/src <name>`, before and after the change (the "before" copy taken before the edit):

    landed:  FortressLibrary errors=0, ArrayAlgebra errors=0, MicroGptData errors=0, MicroGpt errors=0; total 0
    fixed:   FortressLibrary errors=0, ArrayAlgebra errors=0, MicroGptData errors=0, MicroGpt errors=0; total 0

No planted error was run in the form, as `check.sh`'s header advises; the planted copies of section 2 show that the one-library `typecheck` reads such a call.

## 8. Defects

- **Walk's coercion path compares instances, not declared parameter types.** Measured by `CoercedTieBox.fss`, `CoercedTieBoxNumeral.fss`, `MaxOwnNumeralMatrix.fss` and `MaxOwnZZ32Matrix.fss` (section 2), on the landed tree and, for the first two, on the base. Walk only: the compiled checker accepts the programs against the one library; the compiled run was not tried. The ledger holds no row for it (`ledger.py find --all` for "Ambiguous coercion", "bestMatchWithCoercion", "mostSpecificThroughOthers": rows 391, 517, 533, 575, 694, 528, 579, 1000, 1277, 580, 611 and 395, none of this). A rule settles it (`conversions-coercions.tex:540-543`, P-46), so it needs way 2 of `tests-writing.md`, "How a defect is recorded": a gated `XXX` walk test that asserts `pick(i, b)` and `pick(0, b)` give `"plain"`, written by the change that next works in walk. This probe does not edit the original tree. The draft row, which `ledger.py check --rows` passes but for its `?`:

| ? | under walk, a call that only coercion makes applicable stops with 'Ambiguous coercion' where a generic declaration's instance has the parameter types of a declaration declared strictly inside it, as `0 MAX m` beside a program's own `MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\])` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Coercion Resolution" | explorations/compile-ladder/plan-39/probes/c5-max/CoercedTieBox.fss | plan-39 probe c5-max | `bestMatchWithCoercion` and `mostSpecificThroughOthers` (`interpreter/evaluator/values/OverloadedFunction.java:2747-2832` at ed7fe1a9a3) compare the instances' domains; `bestMatchInternal` compares declared domains (`moreSpecificDeclaration`, :3089). Tied calls convert alike, and `CoercedCall` dispatches the converted arguments again (`Coercions.java:469-470`), which runs the inner one. A `ZZ32` value too; on the base too. The checker accepts the probe against the one library. C5's quick check met it beside the library's sized `MAX` (`Library/FortressLibrary.fss:3341-3343`). Workaround: drop a declaration that the library's covers, or pass the argument at the parameter's type. |

- No other defect was found.

## 9. Sentences of the specification made false

None: the change is two lines of a program's vocabulary.

## 10. Decisions

1. **The fix drops C5's vocabulary `MAX` (way A).** Alternatives: B, C, D and E of section 6. Evidence: P-88 asks the vocabulary to declare no `MAX` between an array and a number; C5's own reason for its departure, R-1342, is fixed for a `Matrix` (`REPORT.md:311`; R-1342's notes); the three checks pass and the compiled count stays 0 (section 7). The choice changes C5's vocabulary only, no model line, no decision of the curator, and can be undone, so it is mine (`exploring.md`, "The choices that are yours").
2. **Walk's defect is recorded as a draft row, not repaired here.** Alternative: a walk patch with its test. The brief puts a walk fix in a climb batch, and the vocabulary fix does not need it.
3. **The row's reproducer is the library-free `CoercedTieBox.fss`, not C5's shape.** It shows the defect without the library's operators, and on the base too.

## 11. Points to report

- A model line: none changed. The vocabulary change is in section 7, as a diff.
- The brief names no other point to report.

## 12. For FACTS

1. **Under walk, a call that no declaration takes without coercion chooses among the declarations applicable with coercion by their instances at the call, not by the parameter types they declare.** Limits: walk only (the compiled checker accepts the probes against the one library; the compiled run not tried); without coercion, walk compares declared domains. A generic declaration whose instance equals another declaration's parameter types ties with it, 'Ambiguous coercion', at a numeral or a converted value. It narrows F-349, which does not say which domains its specificity reads. The choice a later worker would get wrong: declaring a program's own sized operator beside a generic library one and expecting the more specific declaration to run at `0 op m`. Defect: the draft row of section 8. Evidence: the runs of section 2; detail: section 3.
2. **The library's `MAX` (and `+`, `-`, `MIN`) at a sized `Matrix` and its older one at an `Array` overload validly, and under walk no call ties between them alone.** Limits: run for `MAX` only, at a numeral and a typed `RR64`, with a `Matrix`, an `array`-built rank-2 array, a `Vector` and a rank-3 `Array`; the others read in the declarations. The choice a later worker would get wrong: taking the library pair for the cause of C5's failure. Evidence: section 2's four library-only programs, landed and base; the compiled count 0 (section 7). Detail: section 4.

## 13. Commands worked out

- The compiled checker's view of a small walk program, against the one library, from the program's folder: `FORTRESS_LIBRARY=one bin/fortress typecheck P.fss` (17 s on a tree whose `caches-one` a build emptied, 2 to 3 s after), with a copy that plants an error at the call to show that the body is read.

## 14. Rules for the skills

- `interpreter.md`, "How walk evaluates a program", says: "To choose among overloads, walk compares their declared domains where one lies strictly inside the other. Otherwise it compares the instances that the call makes." It holds only where some declaration applies without coercion. On the coercion path walk compares instances only, so a generic declaration ties with a plain or generic one that its instance matches (section 3; the draft row).
- Before a library change adds an operator generic over a sized array, grep the model's vocabularies (`explorations/run-c5/fable/lib/`, `explorations/run-c4/src/FlatArrays.fss`, `explorations/apl/mg/FlatArrays2.fss`) for a declaration of that operator: under walk the two tie at any call that converts an argument, until the row of section 8 is fixed. Evidence: this failure.

## 15. Questions for the curator

None. The fix is within P-88 and P-27, and changes no model line.

## 16. What this change leaves stale, in files that are not mine

These record past moments and are kept as they are:
- `explorations/run-c5/fable/REPORT.md:311`: the candidate no longer declares `MAX` between a number and a `Matrix`; its `+` and `-` at a `Vector` stay.
- `explorations/run-c5/fable/fast-2026-12-08.md:10`: the candidate's component was 5,058 characters of code and is now 4,962 (75 lines), its api 2,670 and now 2,600 (`count.py lib/ArrayAlgebra.fss lib/ArrayAlgebra.fsi`).
- The same tie awaits C5's vocabulary `+` and `-` at a `Vector` when R-1342's `Vector` half lands, at any call that converts an argument, until walk is repaired; P-88 then removes them too.
