# Rung T of climb batch 45: tuples out of a branch, the numerals' one default, and a clause's name element by element

Base 4b11603bae, branch wip/rung-numerals-in-joined-tuples. Paths of the code are below `ProjectFortress/src/com/sun/fortress/`; line numbers at 18c6a74627.

| step | row | commit | what is right now |
|---|---|---|---|
| 3 | R-1718 | 4a124759ff | a clause's name at a pair over a conditional can be taken apart |
| 1 | R-1701, R-1694 | 1681b98b38 | the numerals at one position of the branches' tuples take one default together |
| 2 and 4 | R-1714, R-1735, R-1546 | 594289af8d | a numeral in a tuple that a type parameter takes stands at its default |
| 2 and 4, beside an argument that converts | the same | 344043584b | the same, in the checker's attempt with coercion |
| 1 under walk | none held it | 24c9e55177 | walk does step 1 too, and no longer counts a throw or an exit |

R-1694 and R-1546 were not asked for. The same two edits mend them.

## 1. What was wrong, what changed, and the text that governs it

**Step 1.** `Functionals.tupleJoin` gave each tuple its own defaults and asked that the tuples then have one type, so `(1, 2)` beside `(3000000000, 4)` had none. `meetingByPosition` (`scala_src/typechecker/impls/Functionals.scala:1512`) now takes the results at one position together: the numerals at their narrowest default (`numeralMeeting`, the checker's one rule for them), the written tuples position by position, and any other result at its own type. A conditional of typed values at a position, as `if b then Sq else Ci end`, has its own type, their union, and one of a string and a numeral the union of `String` and the numeral's default. `tupleJoin` (:1526) converts the join into that type with `joinInto`, as before. `numeralResult` (:1561) sees a numeral in a tuple among a join's results; it saw one only in a tuple that was itself the expression.

That last change reaches every place that converts a join where it stands. So the numeral of `if c then ("one", r) else ("two", 0) end` for an `r: RR64` converts at `RR64`, where the checker made a coercion of the pair, whose class dies (R-1694). And an `if` of two pairs of numerals at a parameter `(ZZ64, RR64)` compiles, which stopped the code generator.

The text: "The branches of an if, case or typecase expression, ... are read in the same way where the value of the expression is bound to a variable declared without a type: numerals there take the narrowest default that holds them all" (`Specification/basic/inference.tex:312-318`). "In the same way" is as for a type parameter: "A type parameter that several numerals fix, and no other argument and no expected type, is instantiated at the narrowest default that holds every one of their values" (:304-306).

**Steps 2 and 4.** `Functionals.preDefault` (:1749) gives the numerals of a call's arguments their defaults before the inference.

- Step 2: it looked into a written tuple at a tuple parameter, not into a join of tuples. `flat` now reads each result of the join, so `S` of `first[\S, T\](p: (S, T))` takes `1` and `3` together, and `converted` converts the join where its results then have one type.
- Step 4, the trace. `f(a, b)` and `f((a, b))` are one call: `getArgList` (:97) lists the tuple's elements as the arguments. For a declaration with one parameter `x: T`, `zipWithDomain` pairs the list with one type, the sizes differ, and `preDefault` returned the arguments as they were (`if (domain.size != args.size) return args`). The inference then bound `T` to `(String, NaturalNumeral[\1,10,7\])`. `programs/TupleBesideArgument.fss` shows it: on the base `Duo((s, 7), one)`, where the pair is one argument of two, is at the default, and `Cell((s, 7))` is not. The arguments that one parameter takes whole now take their defaults there (`takenWhole`, :1774).
- Several pairs at one type parameter, `pick((1, 2), (3000000000, 4))`, meet by `meetingByPosition` too. The base refused to bind two names to the call, 'Right-hand side has type Any'. Walk gives a ZZ64 and a ZZ32.
- Where another argument of the call has to convert, as the 2 of `wide((1, 3000000000), 2)` for `wide[\S\](x: S, y: ZZ64)`, the call is checked again, by the attempt with coercion (`checkApplicableWithCoercion`), which starts from the arguments as they were written. It reads the numerals of a join, and of a tuple that a type parameter takes whole, in the same way (`flatten`, `numeralsAlone`). Before that, such a call compiled and died, 'ClassCastException', or was refused.

The text: "Where nothing fixes a type, as where ... a parameter has ... a type parameter declared without a bound, the numeral is converted into its default" (`Specification/basic/expressions/literals.tex:237-243`), and the sentence on several numerals above.

**Step 3.** `Misc.met` (`scala_src/typechecker/impls/Misc.scala:269`) kept the intersection of the clause's type and the selector's wherever the selector holds a union. `lower` (:277) now takes two tuple types of one size element by element. Above a union it takes the clause's type where that says as much (`saysAll`, :298). `heldBelow` loses its case of tuples, which `lower` replaces.

The text: "its static type in the expression block is the intersection of the static type of the value or the element that it names and its guarding type" (`Specification/basic/expressions/typecase.tex:106-108`).

**Walk.** `Evaluator.numeralResults` (`interpreter/evaluator/Evaluator.java:860`) lists a written tuple among a join's results, `numeralResultsAt` (:850) the results at one position, and `Numerals.atJoin` (`interpreter/evaluator/values/Numerals.java:456`) asks for each element of a tuple. That is some twenty lines at the place that the section named, so walk's half is mended and has no row. In the same method a throw or an exit counted as a result that is no numeral, so `if k = 1 then 1 elif k = 2 then 3000000000 else throw Boom end` gave the ZZ32 1 (`programs/ThrowBesideNumerals.fss`). The text: "A throw or an exit among them gives no value and does not count" (`inference.tex:319`). No row held it.

## 2. The tests, failing before and passing after

The four expected failures were renamed and extended before the first edit of the code, and run on the base's code:

    Expected failure: NumeralTupleUnlikeDefaults and TypecaseTupleNameOverUnion do not link, 'Right-hand side has type OR((NaturalNumeral...' and '... AND((Shape, ZZ32),(OR(Ci,Sq), ZZ32))'; NumeralTupleJoinAtTypeParameter does not link either (its bindings of gen(...) are refused, 'Right-hand side has type OR(...')
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests NumeralTupleUnlikeDefaults.test NumeralTupleJoinAtTypeParameter.test TypecaseTupleNameOverUnion.test

    NumeralTupleUnlikeDefaults.fss:58:5-57: Right-hand side has type OR((ZZ64, NaturalNumeral[\10,10,3000000000\]),(ZZ64, NaturalNumeral[\1,10,2\])), but left-hand side is a tuple of 2 variables.
    NumeralTupleJoinAtTypeParameter.fss:26:5-63: Right-hand side has type OR((NaturalNumeral[\10,10,3000000000\], NaturalNumeral[\1,10,4\]),(NaturalNumeral[\1,10,1\], NaturalNumeral[\1,10,2\])), ...
    TypecaseTupleNameOverUnion.fss:18:7-16: Right-hand side has type AND((Shape, ZZ32),(OR(Ci,Sq), ZZ32)), ...
    Tests run: 6,  Failures: 6,  Errors: 0

    Expected failure: OneLibraryPairWithNumeralInstance links, and its run stops at the second assertion, 'a string and a numeral': another instance, or a tuple of an if is refused at the link
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base1 ProjectFortress/one_library_tests OneLibraryPairWithNumeralInstance.test

    FAIL: J16/0:another instance =/= J12/0:String, ZZ32; a string and a numeral
    Tests run: 2,  Failures: 1,  Errors: 0

    Expected failure: NumeralJoinNarrowestWalk stops at the first new assertion, 'the first position of two pairs of numerals': ZZ32 1 where ZZ64 1 is asserted
    explorations/compile-ladder/rung-inference-walk/harness-one.sh tmp/... ProjectFortress/tests/NumeralJoinNarrowestWalk.fss

    FAIL: J6/0:ZZ32 1 =/= J6/0:ZZ64 1; the first position of two pairs of numerals
    Tests run: 1,  Failures: 1,  Errors: 0

These cases were added after the first edit, each with its failure seen on the base's code through `old-fortress.sh`: the number beside a numeral (R-1694: `explorations/coordinator/tools/link-check/programs/NumeralInBranchPair.fss`, 'NoClassDefFoundError'), a method's two numerals (R-1546: `programs/MethodTwoNumerals.fss`, 'ClassCastException'), two pairs at one parameter (`programs/PairsAtOneParameter.fss`, refused), an `if` of two pairs at a declared pair ('Error trying to close method scope'), a clause's name over a conditional in a pair (`programs/NameOverUnionInPair.fss`, 'Unable to read serialized data for Intersection'), and the numerals beside a throw under walk (`programs/ThrowBesideNumerals.fss`, 'ZZ32 1').

After the last edit of code:

- `junit.sh t2` over 133 test files of `compiler_tests/`, all those with a numeral, a tuple, a typecase, a label or a case in their names and those whose programs hold a construct of section 3: "OK (198 tests)". `NumeralTupleJoinAtTypeParameter` once more after a case was added: "OK (2 tests)". `XXXTypecaseTupleNameTwoTraits` after its last edit: "OK (1 test)".
- `junit.sh o2`, `FORTRESS_LIBRARY=one`, over 107 test files of `one_library_tests/`, chosen in the same way: "OK (225 tests)".
- `harness-one.sh` over 87 programs of `tests/`: "OK (87 tests)".
- 58 programs of the gate's last step, each with a tuple binding, a tuple of numerals or a numeral in its name (`tools/suite-compiled/run.sh` on a list of my own): "PASS 58". `NumeralJoinNarrowestWalk` is one, so its new cases hold on both paths. Of 20 programs outside the gate's list that hold the construct, none passes, before or after. No new line for the list.
- `fortress typecheck` under the one library of `MicroGptFlat`, `MicroGptApl` and `MicroGpt`: exit 0 each.
- `TypecaseTupleNameOverUnion` once more after a case was added, a clause below the selector at one element and above it at the other, which the base refused too: "OK (2 tests)".
- `ant testOnly` of `MethodSizeJUTest`, `KeptChoiceJUTest`, `DeclarationChoiceJUTest`: 2, 7 and 4 tests, no failure.

The promoted tests: `NumeralTupleUnlikeDefaults`, `NumeralTupleJoinAtTypeParameter`, `TypecaseTupleNameOverUnion` in `compiler_tests/`, and `OneLibraryPairWithNumeralInstance` in `one_library_tests/`. `OneLibraryPairWithNumeralInstanceLink.test` is gone: the plain test's own link holds it.

**What the kept choices read** (P-148 and `KeptChoice.scala`). Nothing new. An argument that is a tuple or a join has no shape (`Functionals.shapeOf`), so its call's answer is not kept. Where a tuple is the only argument its elements are the arguments, each numeral with its value in the key. `gen((1, 3000000000))` and `gen((1, 2))` in one program, which differ in a numeral alone, have their two types (`NumeralTupleJoinAtTypeParameter`).

**The checker's time.** The count stage, base then change, one after the other: 179 s and 151 s of processor time, 204 s and 156 s by the clock, under other rungs' load (4 CPUs, Xeon 2.10 GHz, booted 2026-12-23 14:38 UTC). The two tables are the same, total 0, and so are the two outputs. The difference is noise. No second pass.

## 3. Points to report

**A program whose types change: none of the library, the tests or the demos.** A program of another kind prints other types than before: where the tuples of a branch go to one name, or to a parameter of type `Any`, the base gave each tuple its own defaults, and now the numerals at one position have one, as a numeral alone has there. So `p = if k = 1 then (1, 2) else (3000000000, 4) end` holds a ZZ64 1, on both paths, where it held a ZZ32 1.

- The class files of both libraries, base beside change (`tools/byte-oracle/jarcmp.py`): the prelude has no difference in 495 classes, the one library one in 2,355, `FortressLibrary.class`. It is `strToFloat` (`Library/FortressLibrary.fss:5235-5238`), which binds `(mant, ex)` to `(s, 0)` beside two pairs whose second element is a call. Its types are as before. The numeral 0 is now a constant where it stands, and no longer a coercion of the pair.
- A search of the demos, the libraries, `tests/` and microGPT for a branch that ends in a tuple with a numeral finds no two numerals of unlike defaults at one position, but in the new cases of `NumeralJoinNarrowestWalk`.

**A pair whose elements' meet has no class.** Three forms, and all stay as they were, refused where names are bound to them:

- an element at a trait beside the selector's: `q: (Marked, ZZ32) =>` over `(a, 3)` for `a: Named`;
- an element over a conditional of two objects that share a second trait: `q: (Solid, ZZ32) =>` over `(if b then Cube else Ball end, 3)`, where both objects extend `Named` too;
- an element at a type above the one trait that a conditional's objects share: `q: (Object, ZZ32) =>` over `(if b then Sq else Ci end, 3)`, where both extend `Shape`. The element could have the type `Shape`; the code generator holds the name at the clause's type (`CodeGen.clauseNameType`), so the program then compiled and died, 'IncompatibleClassChangeError'.

The section says to take the clause's element in the second. That would refuse a program that runs today: `nameOf(q)` for `nameOf(p: (Named, ZZ32))` (`programs/NameAtSecondTrait.fss` prints 6 on the base). So the clause's type is taken only where each trait that the objects share lies above it, and the rest keeps the intersection. `XXXTypecaseTupleNameTwoTraits` is the expected failure of the three forms, NEW-T-1. `TypecaseTupleNameOverUnion` holds the call that still runs.

The intersection of the elements in a tuple was tried first: the test then compiled and died, 'IncompatibleClassChangeError', and so did the program above.

## 4. Decisions

1. **Above a union the clause's type is taken only where nothing is lost.** Not taken: always, as the section says, for the reason in section 3; and the elements' intersection, which dies. Decided by the text's intersection, which `nameOf(q)` needs.
2. **The rule for a union holds outside a tuple too.** `m: Shape =>` over a conditional of two objects gives `m` the type `Shape`, so a pair that holds `m` loads (a part of route 6 of R-559). Not taken: the rule for elements alone, which needs a case more and leaves that program dead.
3. **At a position with numerals and typed values, the numerals take their default together and the values keep their types.** So `(1, a)`, `(3000000000, b)` and `(n, c)` for a `ZZ64` n meet at `ZZ64`. Where the types then differ, nothing changes: `(n, 7)` beside `(7, n)` stays refused (R-1713).
4. **Walk's half is done, not recorded.** The section leaves it to its size.

Reading each position by itself is the batch's decision (its record, section 6, 9), not this rung's.

## 5. Sentences of the specification

`Specification/basic/inference.tex:316-317`, "numerals there take the narrowest default that holds them all", is no longer the whole rule where the results are tuples: read as it stands, the 2 of `(1, 2)` beside `(3000000000, 4)` would be a ZZ64. A sentence after it would say it: "Where the results are tuples, this holds for the numerals at each position by themselves." `Specification/appendices/changes.tex`, the entry `revival-numeral-results`, names two pairs with one default at each position and stays true.

## 6. Defects

- NEW-T-1, `compiler_tests/XXXTypecaseTupleNameTwoTraits.test`, above. The harness was shown to work: as it is, "Saw expected failure"; with the elements named in the pattern for one run, red, "Saw wrong failure. compile".
- NEW-T-2, `compiler_tests/XXXNumeralJoinAtOverloadedFunction.test`: an if of numerals, or of pairs of them, as the argument of an overloaded function whose declarations take it only by coercion, is refused, 'Ambiguous call'. So on the base ('Ambiguous coercion in call' for the pairs).
- NEW-T-3, `tests/XXXGenericNestedPairConvertsWalk.fss`: under walk, no element of a pair in a pair converts at a generic function's parameter. So on the base.
- NEW-T-4, `tests/XXXNumeralPairsAtTypeParameterWalk.fss`: under walk, pairs at one type parameter meet only where one of them holds the widest numeral of each position. So on the base.
- A pair that holds a conditional of three objects dies when it is made, 'NoSuchMethodError: Union$RTTIc.factory'; so on the base. It is the gap of R-1472, whose row gets a note.
- A folded quotient at a position of numerals, `(1, 2)` beside `(1/3, 4)` against the one library, is refused where names are bound to it; walk binds the `QQ` 1. The checker takes the quotient for a value of type `QQ`, which is R-1452; a note for the row.
- R-322 is wider than its claim: a `label` block as the first argument fails verification too where the call is of a generic function, whose closure stands on the stack first (`programs/LabelFirstArgument.fss`, 'Current frame's stack size doesn't match stackmap', on the base). A note for the row.
- R-1317 holds for a tuple's element too: walk gives the 0 of `("two", 0)` beside `("one", r)` as a ZZ32. A note for the row.
- A throw inside a tuple of a branch, `(throw Odd, 1)` beside `(3, 4)`, was refused with 'subtypeCompareTo ... is not implemented!' and compiles and runs now. That is a piece of rung V's R-1707, which I did not touch.
- `y: (ZZ64, NN32) = gen((1, 2))` for `gen[\T\](x: T): T` compiled and died, 'NoClassDefFoundError', and is refused now, 'Right-hand side has type (ZZ32, ZZ32), but declared type is (ZZ64, NN32)', as `y: NN32 = gen(2)` is on the base (`programs/PairAtDeclaredType.fss`). `y: (ZZ64, ZZ32) = gen((1, 2))` died too and runs (`programs/PairAtWiderType.fss`).

## 7. For the gather

- `explorations/coordinator/tools/link-check/known.tsv`: its line for R-1694 goes with the row. `link-check.sh` on the one library's jars of this tree says `new: none`.
- Rung U meets this rung where a function returns an `if` of two pairs of numerals. The checker converts each numeral at the declared type by itself, so the function's branches are pairs of that type and U's cast finds nothing to do.
- Rung V meets it at a throw inside a tuple (section 6).
