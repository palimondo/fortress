# Rung X, the skeptic: the export check

Verdict: **approved**, with three repairs of code, each with a test that failed on the worker's code `f64ae6cd99`. Nothing is contested. Tests stand in `ProjectFortress/compiler_tests/` where no folder is named, the checker's files in `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/`. My programs were in the tree's `tmp/`; what is worth keeping of them is in the tests.

## What I found, and what I did

**1. A client's call of a dotted generic method died where the component lists its bounds in another order.** Step 2 accepts `hd[\T extends { B, A }\](x: T)` for the api's `{ A, B }`. A compiled dotted generic method is named by the intersection of its own and its trait's bounds, as each text wrote them, so the program linked and died, where the base refused it at compile time:

    java.lang.NoSuchMethodError: 'java.lang.Object SkBtm$Hd.\=hd??Arrow?Intersection?SkBtm\%A,SkBtm\%B?,...'

A trait's bounds do it too, `trait Hd[\T extends { A, B }\]` with a generic method over `T`. A generic function, a functional method, a generic object's constructor and its plain methods, and bounds in a `where` clause have no bound in their names and ran. Repair: `compiler/codegen/FnNameInfo.java`, `boundsFor`, the one place that makes the intersection, for the checker's calls and the code generator's declarations: the bounds in the order of their text. Settled by the footnote on "the same header" (`Specification/basic/components/source-code.tex`, "Export Statements") and the section, which says that each is accepted. Test: `Adds` in `ExportHeaderOrder` and its client. Commit `aec0c63cd0`.

The repair renames one method of the one library, `Matrix`'s `mul`, in four class files of `fortress.FortressLibrary.jar`; every other entry of that jar and of `FortressBuiltin`'s, and of the prelude's `CompilerLibrary`, `CompilerBuiltin` and `CompilerAlgebra`, has the bytes of the base build's.

**2. A getter or a setter without its types stopped the compiler.** For the api's `x: ZZ32`, `getter x() = 1` ended in `java.util.NoSuchElementException: None.get`, on the base as well; so did a setter for `settable x`. `ApiTypeExtractor.isExported` read the api's explicit accessor alone, though its index holds a field's own beside it. With an explicit getter and setter in the api, `setter x(v) = ...` got the getter's types: 'Setter declarations must return void', 'Could not assign an expression of type ()'. Beside them, a function `x()` for the api's variable `x: ZZ32` ended in `ClassCastException`, since every such variable was read as one of an arrow type, and a method `x()` for a field in `None.get`. It is the extraction of step 4, at the accessors that step 1 lets stand for a field. Settled by `Specification/basic/components/type-inference.tex`, "Type Inference for Components", and `Specification/basic/traits.tex`, "Abstract Field Declarations". Now an accessor takes its type from the api's of its kind, explicit or a field's; a function or a method that stands for nothing is refused with the export check's words. Tests: `ExportAccessorTypes`, `XXXExportValueByFunction`. Commit `7368370f91`.

**3. One field declaration of two names was refused for the api's two.** Step 1 compares an api's field name by name, so a component's `first: ZZ32` and `last: ZZ32` meet a trait's `(first, last): (ZZ32, ZZ32)` in the api; the reverse was 'missing members of the trait/object in the component', by the count of declarations before the comparison (`ExportChecker.equalListMembers`). The count reads names now. Settled by the sentence on a field declaration. An object cannot hold such a declaration, a syntax error on both paths. Test: `Apart` and `Joined` in `ExportSettableFieldByMutableField` and its client. Commit `7eb16bc138`.

**4. The lines for the record were not whole.** F-370 still said that a parameter beside an array type is refused, F-606 that the export check reads a field's modifiers, and `library.md` of the skill gives the old rule for a field and none for the order of a clause. `record.md` has the new text for these, for F-36 and for F-469.

The three tests on the worker's code, before my edits were built:

    Expected failure: ExportHeaderOrderUse: the run dies, NoSuchMethodError on Adds' add, whose name holds the bounds in the client's order
    Expected failure: ExportAccessorTypes: the link stops with the Java exception NoSuchElementException: None.get
    Expected failure: XXXExportValueByFunction: a Java exception, ClassCastException or None.get, in place of the refusal
    Expected failure: ExportSettableFieldByMutableField: refused, 'missing members of the trait/object in the component' for Apart; its Use does not link
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh worker ProjectFortress/compiler_tests ExportHeaderOrder.test ExportHeaderOrderUse.test ExportAccessorTypes.test XXXExportValueByFunction.test ExportSettableFieldByMutableField.test ExportSettableFieldByMutableFieldUse.test
    Tests run: 9,  Failures: 7,  Errors: 0

each for the reason given. My client of `Apart` had an object `Range` first, a name of the library, so its link was refused for that on the mended code; it is `Ends` now.

The passing runs, on the code of `7eb16bc138`, with both libraries compiled by it:

    junit.sh wide ProjectFortress/compiler_tests <the worker's 130 files, the 20 others that hold a static parameter of several bounds, the two new tests, XXXExportAccessorsByField>
    OK (245 tests)
    FORTRESS_LIBRARY=one junit.sh wideone ProjectFortress/one_library_tests <the worker's 30, the 30 that hold several bounds, a vector or a matrix>
    OK (117 tests)
    junit.sh reversed ProjectFortress/compiler_tests <the rung's tests, each client before its component>
    OK (19 tests)
    ant testOnly -DtestPattern=MethodSizeJUTest
    Tests run: 2, Failures: 0, Errors: 0

## The questions

**Is it right?** Programs that found nothing. "Old" is the base's code.

| program | old | new |
|---|---|---|
| a generic object with `var x: T`, `y := 2` and `var p: (ZZ32, String)` for three `settable` fields; its client assigns each, one through a generic trait and one in an atomic block | refused | 'a b 7 q7 j k 8', the same under walk |
| `hidden settable x` beside `getter x()`; a field beside `setter x(v)`; `var x` in an object for a trait `comprises {...}` | refused | accepted |
| `x` for a trait's `settable x`; `settable x` for `x`, in a trait and in such an object | refused | refused |
| an api's extends clause with two more traits, two of them generic, all in another order; a client's object below it, alone and beside other traits; a method that two of the traits overload; `comprises` and a typecase over it | refused | each line as under walk |
| an api that comprises one that comprises a third, and one more, with a `throws` clause | refused | runs; walk the same |
| two exported apis that comprise a common third, `settable`, a method and a function over its trait | refused | compiles; walk prints PASS |
| a type alias, an excludes clause, a conditional extends entry, an object's `settable` value parameter, an imported generic function as a value, all in a comprised api | refused | runs; walk the same |
| an untyped parameter beside `RR64[k]`, `RR64[0#3]`, `RR64[2+1]`, an alias of `RR64[3]`, `Array1[\RR64,0,3\]` for `RR64[3]`, an arrow and a `Maybe` over arrays, a varargs parameter; of an object, a functional method, an operator; from an imported generic trait's `T[3]` at `ZZ32` and `ZZ64` | not run | each value right, compiled with the one library |
| an array type against the prelude, which has none | 'Unbound type: CompilerLibrary.Array1' | the same |

The second of two exported apis that are not of the component's name still names its types by itself, and the component dies at its own run, `NoClassDefFoundError: SkE$T3`. The base's code does so with a simple api, `NoClassDefFoundError: SkSimY$T3`: R-320, as the report says.

`TopLevelEnv` is walk's too. Old code against new under walk, over `compiler_tests/`: `Compiled5.ar`, whose api comprises others, prints 1 on both, and so does `one_library_tests/Compiled5.ax.A`; `ExportWholeOwnTypeUse` 'Missing api name ExportWholeOwnTypePart' on the old, PASS on the new; `ExportWholeUntyped`, `ExportHeaderOrderUse`, `ExportAccessorTypes` and `ExportSettableFieldByMutableFieldUse` PASS on both. The other gated components of a compound api have no `run`.

**Did the test come first?** Yes. The worker's first run of the tests stands in its transcript at 19:12:42, after the lines `Expected failure:` and before its first edit of the code at 19:16:50; the runs of 19:14:00 and 19:14:55 complete it, and 20:08:51 is the final form on the base's code. Its last runs, from 20:09:29 on, come after its last edit. `CompoundApiOwnTypeWalk` on the old code, run by me: 'Missing api name CompoundOwnTypePart', exit 1.

**Does each test say what the specification says?** Yes. Each valid program is typed as the text gives it, and the clients run it. `XXXExportHeaderOrderDiffers` passes on both codes, a guard. `XXXExportAccessorsByField` asserts what the text gives, by "By default, a field declaration implicitly declares a getter method for the field" (`traits.tex`, "Abstract Field Declarations"); the base refuses it too.

**Where it belongs, complete, smallest?** `satisfiedField` replaces three comparisons and asks the predicate that every other reader asks. `equalListLValues`, the team's, goes with its idea in it. The comparisons take the environment as an implicit parameter, which makes the diff long and changes nothing else.

**A loud failure become a quiet value?** None. Finding 1 was a refusal become a death at the run.

**The checker's time.** One run each of the count stage, the base build and then `7eb16bc138`, one right after the other, under a load of 20: 224.1 s and 351.1 s real, 183.8 s and 180.1 s of processor time. The tables are equal, `#total 0`, and so are the two `run.txt` once each tree's path is one word.

## What the rung reaches beyond its section

- `compiler/codegen/FnNameInfo.java`, not in the section's list of files: finding 1. No other rung's branch edits it.
- Class files: `Matrix`'s `mul` has another name in the one library's jar, where the batch's record expects names to change by rung N alone.
