<!-- Rung G of climb batch 44b: six kinds of valid programs that died compiled now run. Three by the finished patches of the dying-programs probe, as filed; a typecase clause's name stored at its selector's type; a function cast at an assignment and at a tuple binding; an imported trait's operator parameter found in the type table. Four defects met, each with its test and row. -->

# Six kinds of valid programs that die compiled

Seven commits, `ca99aac901` to `ce65c29385`, and `git log` of the branch for the tests after them. The skeptic's repairs of steps 4 and 5 are written into sections 3, 4, 6 and 7; `SKEPTIC.md` has their evidence. Line numbers are those of `ce65c29385`; `CodeGen.java` is `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`.

## 1. The outcome

| Step | Row | Was | Is | Commit |
|---|---|---|---|---|
| 1, a number's getter on a type variable | R-1602, R-1678 | NoSuchMethodError | runs | `ca99aac901` |
| 2, a sized method of a later supertrait | R-1603 | AbstractMethodError | runs | `c6bd5d7801` |
| 3, a method's own operator parameter | R-1686, the first half of R-764 | the checker crashed | runs | `f5a0574927` |
| 4, a `typecase` name above its selector | R-1067, R-1070 | VerifyError | runs | `3ead019691`, `7342f1e4b1` |
| 5, a function of a strict subtype assigned | R-1637 | ClassCastException | runs | `274a125d65`, `437ceeb656`, `c298a9f6af` |
| 6, an imported trait's operator | R-1645 | NullPointerException in the code generator | runs | `ce65c29385` |

No step needed a judgement, and none refuses a program of the library, a test, a demo or microGPT. The one new refusal is the one that the section names (R-818; `perf-probes/dying-programs/programs/ReceiverAssumedArgument.fss`).

## 2. Steps 1 to 3: the patches

Patches 1 to 6 of `explorations/perf-probes/dying-programs/patches/` are applied as filed, in their order, a tests patch and its code patch in one commit. **Nothing differs from the files.** Their reasons, ways left and programs are in that report, sections 2 to 6.

The spelling changed by patch 1, `tests/ArrayElementAlgebra.fss:6`, a test of the revival's: before, `shown(v: Any): String = v.asString || " : " || v.ilkName`; after, a `typecase` with `o: Object => o.asString || " : " || o.ilkName` and `else => "" || v`. `Any` declares neither getter, and what the test checks is the same.

**One test more than the probe foresaw passes compiled:** `tests/ArrayScalarExtension.fss`, unlisted so far, died at R-1602 on the base (`FRR64.zero()`). It joins step 7's list with `ArrayElementAlgebra`.

## 3. Step 4: the name of a `typecase` clause

**The text.** `Specification/basic/expressions/typecase.tex:106-108`: "Each such identifier is an immutable variable, and its static type in the expression block is the intersection of the static type of the value or the element that it names and its guarding type."

**Cause.** The checker gives the name that intersection. The code generator held the name in a JVM local of the clause's type. For `a: Sq` and `x: Shape` the local was a `Shape`, and the call on `x` asks for a `Sq`. The JVM's verifier refuses it.

**The change.** `CodeGen.clauseNameType` says at which type the name is held, and `forTypecase` hands it to the two methods that bind names. They are unchanged, and a `catch` clause, which has no selector, does not go through it. The name is held at the selector's type where that lies below the clause's, else at the clause's, as before; for a tuple, element by element, also in a nested pattern. A selector's type that names a size opened at a call keeps the clause's type, since no class has such a name (`namesOpenedSize`).

**Where neither type lies below the other,** as at `n: ZZ32 => n` over `a: T`, returned at `T`, no one type fits every use. There the name is held at the clause's type and cast where it stands at another type of its intersection. `castToTypeBelow` does this, the function that already casts `self` where the checker reads it as a listed type, and it stands at every such use: an argument, a result, a binding, an arm of a conditional. The base died there with 'Bad return type', which R-1294's notes give to R-1067. Three things come with it:

- a `typecase` with such a name, or `self`, in one arm alone is cast too, which closes R-1070;
- the block and the clauses of a `try` are cast, as a conditional's arms are;
- a method is called on such a name over a union, as `x: Shape => x.nm()` over `if b then Sq else Ci end`, through the clause's trait, where the code generator crashed.

In the first form of this step (`3ead019691`), a name whose clause was a trait beside a type variable was held at the variable. `Boolean`, `Character` and `JavaString` are traits of the prelude whose values have a class written by hand, so `b: Boolean => if b then ...` over `a: T`, which ran on the base, failed its verification.

**The way left.** The checker writes the narrower of the two types where one lies below the other. It would not be enough alone, since the code generator reads the clause's type from the clause. It is the cure of a neighbour, section 6.

## 4. Step 5: a function assigned to a variable

**The text.** `Specification/basic/types-vals-vars.tex:456-457`: "Arrow types are covariant in their return type and exception types and contravariant in their parameter type". So `Any -> ZZ32` lies below `ZZ32 -> ZZ32`, and the assignment is valid.

**Cause.** A compiled function implements the interface of its own arrow type alone. Where a wider arrow type is wanted, the code generator casts it, which wraps it. A declaration casts its first value, an argument is cast, an assignment was not.

**The change.**

- `forAssignment` casts the value where the variable has an arrow type (`:2971`), by the same function as a declaration (`conditionallyCastParameter`).
- **A second place had the same fault: a tuple binding whose right side is no written tuple.** `var (k: ZZ32 -> ZZ32, n: ZZ32) = wides()` died so too, a plain local and a field of an object with 'IncompatibleClassChangeError', and an element that is itself a tuple likewise. `castTupleElement` (`:9586`) casts the element at both places (`:386`, `:6097`), only where the two types differ. `TupleBindingFields` is now made by the constructor's code generator (`initCodeGen.new`), into whose method the cast must go.
- **A third place: a call whose one argument is a tuple's value.** `f(wides())` for `f(a: ZZ32 -> ZZ32, n: ZZ32)` handed each element on at the argument's own type, and died with 'IncompatibleClassChangeError'. `evalArg` casts each element by `castTupleElement` too.
- **The casts after a cell's read are now one** (`437ceeb656`). Whatever writes a cell has cast the function, so a top-level variable and a `var` field are read by `VarCodeGen.castCellValue`, as a local is. Their classes no longer carry the name of the type that only this cast used.

**Decision: at an assignment, only a function is cast.** The declaration's function casts also where the two types merely differ, as an object assigned to a variable of its trait. That cast does nothing, since the read casts. With it, `__replayLeft` and `__replayRight` of the library, which walk a reduction in a loop, got one more cast at each step (seen by comparing the jars). A tuple needs none either: its read already rewraps it.

**The other way,** which `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md` section 4 names: every read casts by `generalizedCastTo`. It would wrap such a function again at each read, and would not mend the plain local of a tuple binding.

## 5. Step 6: an imported trait's operator parameter

**The text.** `Specification/basic/trait-parameters.tex`, "Operator Parameters": "Operator parameters are instantiated with operators. They may be used to instantiate other operator parameters and the names of operator declarations."

**The change.** Where a call names an operator that stands for a trait's operator parameter, `forFunctionalRef` looks up the parameter's own name in the trait's declaration. It asked the component's table alone. It now asks `typeAnalyzer.typeCons` (`:5689`), which holds the imported traits too, as `methodCall` does.

`one_library_tests/OprParamImportedInstance` only compiled an instance so far. It now calls the operator at `Baz[\OCIRC\]`, through a type variable, as the first and the second of two operator parameters, and beside a type parameter, and asserts each value. Its interface gains the trait `TypeAndOpr` for the last.

The interpreter stops at such a call by R-1519, as the section says.

## 6. Defects met

The first three were seen on the base's code too, by `old-fortress.sh` or by the base's classes. The fourth is the interpreter's, whose code this rung does not touch. The draft rows are in `record.md`.

1. **NEW-G-1, the checker: a `typecase` name at a tuple type.** `q: (Shape, Any) => do (s, r) = q ...` over `p: (Sq, Any)` is refused: 'Right-hand side has type AND((Shape, Any),(Sq, Any)), but left-hand side is a tuple of 2 variables.' The checker leaves the intersection as it is where one type lies below the other. Test: `compiler_tests/XXXTypecaseTupleNameAboveSelector`, shown green as it is and red with the clause `(s: Shape, r: Any) =>`. **The repair is one line after rung A's sixth step:** its function `met` in `Misc.scala` gives the clause's type where that lies below the selector's; it should also give the selector's where that lies below the clause's. I did not write it here, since rung A edits those three places.
2. **NEW-G-2, a function's result is not cast** to its declared arrow or tuple type: `narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f`. R-1422 has one case, an overloaded name. Test: `compiler_tests/XXXResultAtSubtypeArrowReturned` with its link.
3. **NEW-G-3, `immutableArray1[\ZZ32,2\]().fill(7)`** dies compiled at the constructor of a function's class. `tests/VectorMatrixCastsWalk`, which died at R-1602, now dies there. Test: `one_library_tests/XXXOneLibraryRunImmutableArrayFill` with its link.
4. **NEW-G-4, the interpreter** cannot apply a function that a field of an object's body holds. Test: `tests/XXXBodyFieldOfArrowTypeAppliedWalk`.

5. **R-1486, two forms more.** Two objects that take one `opr`-parameterised trait's operator at one instance stop the code generator, and an object that takes it through a trait below stops the component's class load, on the base too. Tests: `compiler_tests/XXXOprParamTwoObjectsOneInstance`, and `XXXOprParamThroughSubtrait` with its link.

R-1689, R-1688 and R-1687 are left, as the section says.

## 7. The tests, failing and passing

Through `junit.sh` in one JVM, on the base's build in this tree, before any edit of code:

    Expected failure: GenericNarrowThroughLaterSupertrait links, its run dies at g.sized: AbstractMethodError; ... ArrowVariableAssignedSubtype links, its run dies at f(1): ClassCastException; each run one failure of JUnit
    Caused by: java.lang.AbstractMethodError: Receiver class GenericNarrowThroughLaterSupertrait$O does not define or inherit an implementation of the resolved method 'abstract java.lang.Object \=sized...
    Caused by: java.lang.ClassCastException: class ArrowVariableAssignedSubtype$\=fn@22\!8-49\!2 cannot be cast to class \=Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,...
    Tests run: 7,  Failures: 5

    Expected failure: TypecaseClauseNameAboveSelector links, its run fails verification, VerifyError at a clause's name; one failure
    Exception in thread "main" java.lang.VerifyError: Bad type on operand stack ... TypecaseClauseNameAboveSelector.passed(...)
    Tests run: 3,  Failures: 1

    Expected failure: OneLibraryRunArrayMapThroughArray compiles, its run dies at subarray: AbstractMethodError; OprParamImportedInstance's compile and link stop with a NullPointerException, tst_tci is null, in CodeGen.forFunctionalRef
    java.lang.NullPointerException: Cannot invoke "com.sun.fortress.compiler.index.TypeConsIndex.staticParameters()" because "tst_tci" is null
    Caused by: java.lang.AbstractMethodError: Receiver class fortress.FortressLibrary$\=__DefaultVector?...
    Tests run: 5,  Failures: 4

    Expected failure: compiled against the one library, ZZOneGetterWalk and ArrayElementAlgebra die, NoSuchMethodError: zero(), exit 1
    ZZOneGetterWalk compile=0 run=1: ... NoSuchMethodError: '... FZZ.zero()'      ArrayElementAlgebra compile=0 run=1: ... NoSuchMethodError: '... FRR64.zero()'

    Expected failure: GenericNarrowThroughLaterSupertrait's link stops at g.by, ClassCastException TraitType to IdOrOp; BoolStaticArgMethodWrittenLink's link stops, ClassCastException TraitType to BoolExpr
    java.lang.ClassCastException: class com.sun.fortress.nodes.TraitType cannot be cast to class com.sun.fortress.nodes.IdOrOp

The first form of `TypecaseClauseNameAboveSelector` failed another way in the first run, at its link: it held the case of NEW-G-1. That case went into its own expected failure, and the second run above is the test as it stands. `ArrowVariableAssignedSubtype` got its cases of tuple bindings after its first failing run; each failed alone on the base's code (`ArTupVar` ClassCastException, `ArTupLet`, `ArFieldTupLet` and `ArNestTup` IncompatibleClassChangeError, probes of mine, not kept).

On the final code, built once more, with both libraries made by it:

    ONE_JVM=1 .../junit.sh near ProjectFortress/compiler_tests <107 files>     Tests run: 174,  Failures: 1
    ONE_JVM=1 .../junit.sh xxx2 ... BoolStaticArgRunLink.test XXXBoolStaticArgRun.test ...     OK (3 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh near1 ProjectFortress/one_library_tests <21 files>     OK (32 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh final-one ... OneLibraryRunArrayMapThroughArray.test OprParamImportedInstance.test ...     OK (11 tests)
    .../suite-compiled/run.sh <list of 4> -     LISTED 4  PASS 4  FAIL 0

The one failure of the first line is `XXXBoolStaticArgRun`, whose link file my list lacked; the second line has the pair. The 107 are the tests whose program names a value in a `typecase` clause, binds a tuple, holds a `var` beside an arrow type or has an operator parameter, with those of assumptions, narrowed methods and functions as values. The list of 4 is `ArrayElementAlgebra`, `ArrayScalarExtension`, `ZZOneGetterWalk` and `GenericFunctionAssignedWalk`. 48 unlisted programs of `tests/` that use what changed were compiled and run once: these two join, and the others stop at defects of their own.

Under the interpreter the programs of steps 2 to 4 pass. `ArrowVariableAssignedSubtype` stops there at its field of a body, NEW-G-4.

**After the skeptic's repairs**, on their code, built with both libraries:

    ONE_JVM=1 .../junit.sh sknear2 ProjectFortress/compiler_tests <187 files>     OK (305 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh sk1l2 ProjectFortress/one_library_tests <108 files>     OK (265 tests)
    .../suite-compiled/run.sh <list of 99> -     LISTED 99  PASS 99  FAIL 0

The 187 are the 107 with the tests of `self` at a listed type, of intersections and unions, and of `try`; the 99 are step 7's programs that hold a `typecase` or a `try`, with the four above.

**The count stage** (P-148), once each, one after the other: base 127 s, this tree 118 s, `#total 0` and `#locations 0`, the two tables and the two `run.txt` files equal.

## 8. What else changes

- **The class files.** Of the prelude's jars none differs from the base's. Of the one library's fourteen, five classes differ, those that the probe named: the functions at `FortressLibrary.fss:2729` and `:3471`, `Vector`, `ActualRange2D` and `ActualRange3D`. Steps 4 to 6 change none.
- **microGPT.** Its three programs were linked with the base's compiler and with this tree's, and the jars compared (`byte-oracle/jarcmp.py`): no class of their own components differs, and in the library the same five.

## 9. Points to report

- **What differs from the patches as filed:** nothing.
- **A line of microGPT whose compiled code now casts or calls otherwise in a loop by 4, 5 or 6:** none (section 8).

## 10. Sentences made false

- `Specification/appendices/changes.tex:7791-7792`: "and the code generator crashes on a call of the operator that an instance of an imported API's trait passes (row~1645)". The clause goes, and the "and" moves before "crashes on a method whose own operator parameter has the name of its type's (row~1570)".
- `.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path", the point 'Where a `typecase` clause types its binder at a trait above the selector's object type, a method call on the binder fails the JVM's verification' (R-1067).
- FACTS: `record.md` has the new sentences for F-36, F-57, F-117, F-134, F-417, F-575 and F-614.

No other `.tex` file names a row of this rung.

## 11. For the gather

- `methodCall`: `gather/methodCall-g-m.txt` fits as it is. No step adds a call of `fortressTypeIsSpecial` or `payloadObjectClass`, whose parameters M changes: `isInterface` asks `typeIsFortressSpecialType`, which M leaves.
- `castTupleElement` stands after `conditionallyCastParameter`, and its call in `evalArg` below what P edits there. `git merge-tree` with each other rung's head stops at `methodCall` alone.
- With A's sixth step in, NEW-G-1's repair is one line of its `met`.
