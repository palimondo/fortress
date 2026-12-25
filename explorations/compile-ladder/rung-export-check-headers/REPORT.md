# Rung X: the export check, a mutable field, the order in a header, a compound api, an untyped parameter

All four steps are in, each a commit of its own. Lines are cited at `941c0e6121`; `ExportChecker.scala` and `ApiTypeExtractor.scala` stand in `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/`, the tests in `ProjectFortress/compiler_tests/` where no folder is named.

| step | row | commit |
|---|---|---|
| 1, a field by its getter and its setter | R-1702 | `cfc9e0560f` |
| 2, the order of the types in a clause | R-1733 | `8f7eaf8cf0` |
| 3, a compound api whose declarations name its types | R-1734 | `0cbf314d3f` |
| 4, an untyped parameter beside an array type | R-1658 | `f7b8f761f7` |
| a defect found, its expected failure | NEW-X-1 | `941c0e6121` |

## Step 1: a mutable field for the api's settable one

**Wrong.** The check compared two fields by their modifiers other than `var`, so `var x` for `settable x` was 'different field x'.

**The passage.** `Specification/basic/components/source-code.tex:433-437`: "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration, depending on whether the field is declared to be hidden and/or settable by the exported declaration." `Specification/basic/objects.tex`, "Field Declarations": a field declared `var` or initialized with `:=` "is mutable, and has an implicit setter method, as a field with the modifier settable does, also where it is hidden".

**Changed.** `satisfiedField` (`ExportChecker.scala:1294`) is the one place that says this: for each name of the api's field, a getter and a setter as `NodeUtil.declaresGetter` and `declaresSetter` say that it declares them, in the component an explicit one or a field's own (`isGetterFor`, `isSetterFor`). `fieldFor` (`:1323`) says which field of the component can stand for it: one of the same name and type, not private, that declares no getter, and by `settable` no setter, which the api's field does not. `needsSetter`, `fieldByAccessors`, `equalLValue` and `equalListLValues` go; their idea, a field met by a field or by accessors, is `satisfiedField`.

So these are accepted too, each by the same sentence: `hidden var x` for `hidden settable x`; an explicit getter beside `hidden var x`, and an explicit setter beside `x`, for `settable x`; a trait's setter for `hidden settable x`; and a `wrapped` field, a modifier that an api cannot write. Refused as before, with the words of before: a field without the setter or the getter that the api's declares, `settable` where the api has none, a getter where the api's field is hidden, a private field, another type.

**Tests.** `ExportSettableFieldByMutableField` (was `XXX...`), and its client `ExportSettableFieldByMutableFieldUse`, which assigns and reads each field at the run; the refusals, `XXXExportFieldAccessorsDiffer`.

## Step 2: the order of the types in a clause

**Wrong.** The lists of an extends, an excludes and a comprises clause, and of a bound, were compared place by place.

**The passage.** `source-code.tex:401-406`, the footnote on "the same header": "The order of the modifiers, the clauses, and the types in the extends, excludes and comprises clauses may differ."

**Changed.** `equalInAnyOrder` (`ExportChecker.scala:720`): each entry of the one list is the same as an entry of the other, each used once. `equalClauseTypes` (`:734`) uses it for the excludes and the comprises clause, a static parameter's bounds and the bounds of a where-clause variable and of a where constraint; `equalListTraitTypeWheres` (`:1155`) for an extends clause, whose entry counts with its where clause. A bound is an extends clause of the header, so it goes with them. `equalListTypes` keeps the order for a tuple's elements and every other list. `equalComprises` with `...` looks for the api's types by `equalTypes`, as every other comparison, no longer by the equality of two nodes; without this, step 3 would refuse there.

**Tests.** `ExportHeaderOrder` (was `XXX...`): the three clauses, an entry with a where clause, one type twice, the bounds of a trait's and a function's static parameter and of a where clause; its client `ExportHeaderOrderUse` is compiled against the api's order and runs the component's code. The refusals, `XXXExportHeaderOrderDiffers`: one type fewer, one more, another, `{ B, A, B }` for `{ A, A, B }`, the where clause at another entry, and a tuple type with its elements swapped.

## Step 3: a compound api whose declarations name its types

**Wrong.** An api that comprises another holds its declarations with its own name in the place of the other's (`scala_src/linker/ApiLinker.scala`), so `held(x: ZZ32): Held` stands as `Whole.Held` in the one and `Part.Held` in the other. The component names its type by one of the two, and the check compared the names.

**The passage.** `Specification/basic/components/source-code.tex`, "Export Statements": "A component must provide a declaration, or a set of declarations, that satisfies every top-level declaration in any API that it exports". No rule asks for one name: the two apis hold one declaration, as F-643 has it.

**Changed.**

- `equalIds` (`ExportChecker.scala:781`) takes two names as one type where both apis hold one declaration of it, known by its place, and one of the apis comprises others (`oneDeclaration`, `:793`). The comparisons read the environment for this, as an implicit parameter.
- **`TopLevelEnv.apiQualifyIfComponentExports`** (`compiler/disambiguator/TopLevelEnv.java:357`) gives the component's own type the name of the api of the component's own name, where that api holds it, and the last that holds it only otherwise. With the check alone mended, the component was accepted, linked and died: `java.lang.NoSuchMethodError: 'ExportWholeOwnType$Held ExportWholeOwnType.held(...)'`, since its classes named `ExportWholeOwnTypePart$Held`, which nobody writes. A client names the classes by the api that it imports, which has the component's name (R-320). Walk died too, on the base: 'Missing api name CompoundOwnTypePart'. Which api was the last hung on the hash of the two names.
- `ApiTypeExtractor.inOwnNames` (`:62-73`) gives a type that an api supplies for one that the component leaves out the component's own names. Without it, of six copies of one program under other names three ran, and three were accepted and died, `NoClassDefFoundError: WholcP$Held`.
- `equalOptAPINames` compared two api names only up to the shorter one, so an api `A`'s type was taken for the type of that name in `A.Part`: `other(x: Theirs)` at `ExportOwnTypeOfTwo.Part.Held` satisfied the api's `other(x: Held)` on the base. Now the lengths count.

**Tests.** `ExportWholeOwnType` (was `XXX...`), its client `ExportWholeOwnTypeUse`, and `ExportWholeUntyped`, whose component leaves types out; the two pairs of names are such that the hash gave the wrong api, for the first in name binding, for the second in the extractor. `ExportTwoWholes`, `ExportWholeAndPart` and `ExportKeptWhole` name their trait in a signature now. For walk, `tests/CompoundApiOwnTypeWalk.fss`, which also passes compiled against the one library and joins the list of the gate's step 7. The refusal, `XXXExportOwnTypeOfTwo`: two apis that each declare `Held`.

## Step 4: an untyped parameter beside an array type

**Wrong, as the row read it.** `RR64[3]` in the component is not yet normalized where the extractor compares it with the api's `Array1[\RR64,0,3\]`: 'Missing parameter type for n'.

**The passage.** `Specification/basic/components/type-inference.tex:29-31`: "All program constructs corresponding to declarations in APIs exported by C are expanded so that they include all types and static parameters included in the exported APIs."

**Changed.** `sameType` (`ApiTypeExtractor.scala:226`) compares both normalized. The abstract method that a method implements had the same fault (`implemented`, `:269`) and reads it too.

**Test.** `one_library_tests/ApiTypesUntypedBesideArray`: a function beside an overload at another size, one at a matrix, one at a tuple with an array, an omitted return type, a method of an object, and a method that implements an api's and the component's own abstract method.

## The failing runs

The first run, on the base's build before any edit of the code, through `junit.sh base ProjectFortress/compiler_tests ...`, `junit.sh base3 ...`, `junit.sh base4 ...`, and with `FORTRESS_LIBRARY=one` `junit.sh base-one ProjectFortress/one_library_tests ApiTypesUntypedBesideArray.test`. The lines echoed before them:

    Expected failure: ExportSettableFieldByMutableField: refused, 'different field x' for O, Kept, Read and Stored; its Use does not link
    Expected failure: XXXExportFieldAccessorsDiffer: 'Saw failure, but did not satisfy', Match is refused too
    Expected failure: ExportHeaderOrder: refused, 'different extends clauses' for Below and 'does not define' sum; its Use does not link
    Expected failure: ExportWholeOwnType: refused, 'Missing declarations: {held' in one of the two apis; its Use does not link
    Expected failure: XXXExportOwnTypeOfTwo: 'Saw wrong failure', the component compiles, since the check compares the names ExportOwnTypeOfTwo and ExportOwnTypeOfTwo.Part up to the shorter
    Expected failure: ApiTypesUntypedBesideArray: the link is refused, 'Missing parameter type for n'

Two of these programs, and two that should not fail, first failed another way, by faults of the programs: a restricted word as a name, a type listed in a comprises clause with `...` (R-354), `import api`, which is not built, and a comprises clause that left out a type below it. They were corrected and run again before the code was edited.

The tests grew while the code was written, so the whole list ran again in its final form on the base's code, `old-fortress.sh <base> <caches> junit <the 13 .test files>`:

    Expected failure: ExportSettableFieldByMutableField refused, 'different field x' and 'different field inner'; its Use does not link
    Expected failure: XXXExportFieldAccessorsDiffer 'Saw wrong failure', Match refused too
    Expected failure: ExportHeaderOrder refused, 'different extends clauses'; its Use does not link
    Expected failure: ExportWholeOwnType, ExportWholeUntyped, ExportTwoWholes, ExportWholeAndPart, ExportKeptWhole (not ExportKeptPart) refused, 'Missing declarations'; ExportWholeOwnTypeUse does not link
    Expected failure: XXXExportOwnTypeOfTwo 'Saw wrong failure', the component compiles
    No failure expected: XXXExportHeaderOrderDiffers

    Missing declarations: {held(x:ZZ32):ExportWholeOwnType.Held at ...
    Missing declarations: {same(x:ExportTwoWholesA.Held):ExportTwoWholesA.Held at ...
    Tests run: 18,  Failures: 16,  Errors: 0

each as said; the two that pass are `XXXExportHeaderOrderDiffers` and `ExportKeptPart`. The walk test, on the base's code through `old-fortress.sh`:

    Expected failure: walk on the old code: 'Missing api name CompoundOwnTypePart', exit code not 0
    exit code 1
    Missing api name CompoundOwnTypePart

## The passing runs

On the code of `f7b8f761f7`, built, with both libraries compiled by it (`library-build.sh`):

    junit.sh wide ProjectFortress/compiler_tests <the 130 .test files there of a component that exports an api of its own, or that imports one of the folder>
    OK (203 tests)
    junit.sh other ProjectFortress/other_compiler_tests <the 3 such>
    OK (9 tests)
    FORTRESS_LIBRARY=one junit.sh wide1 ProjectFortress/one_library_tests <the 30 such, but OneLibraryComponents>
    OK (61 tests)
    harness-one.sh <scratch> <the 27 programs of tests/ that import a component of test_library/, CompoundApiOwnTypeWalk among them, and ExportTypeAlias*>
    OK (29 tests)

`OneLibraryComponents` compiles the fourteen components that `library-build.sh` had just compiled. The four new clients print PASS under walk too.

`XXXExportAccessorsByField` runs green, 'Saw expected failure'; with explicit accessors in the component, for one run, it is red, 'Saw wrong failure. compile'.

## The checker's time (P-148)

One run of the count stage each, base then change, one right after the other: `explorations/coordinator/tools/checker-count/run.sh`.

| | real | user |
|---|---|---|
| base, `4b11603bae` | 225.7 s | 181.5 s |
| change, `f7b8f761f7` | 215.9 s | 178.9 s |

Machine: 4 processors, Intel Xeon at 2.10 GHz, family 6, model 207, up since 2026-12-23 14:38:23, load 15 and 13 at the starts; JDK 25, `FORTRESS_THREADS=1`. The two tables are equal, `#total 0`, and so are the two `run.txt` once each tree's path is one word. Nothing to mend: the check runs once a component, and `oneDeclaration` looks two names up only where the texts are equal and the apis differ. The rung keeps no answer and adds no state.

## The point to report

**A component of the library or a test that is accepted now and was refused, or the other way round.**

- Accepted now: the three tests that lose their XXX, R-1702's, R-1733's and R-1734's. No component of the library: the fourteen and the prelude's five were accepted before, and are now.
- Refused now: a component that writes a type of `A.Part` where its api `A` has its own type of that name (`XXXExportOwnTypeOfTwo`). No component of the library and no test or demo of the team's is of that form: the tests with a dotted api name are among those run above.

microGPT's programs were read, not run: the one new refusal needs an api whose name goes on with a dot where another's ends, and they have none.

## Decisions

- **One rule for a field, by its accessors.** Not taken: comparing `declaresSetter` on both sides in `equalLValue` alone, which would leave a field's implicit getter beside an explicit setter refused, though the same sentence settles it.
- **`settable` in the component where the api has none, and a getter where the api's field is hidden, stay refused**, the first as the section says, the second as its mirror.
- **Bounds in any order also for a trait's and an object's header.** The footnote names the extends clause; a bound is one.
- **The api of the component's own name names its types.** Not taken: the api that declares the type, the constituent. The classes would then be named by a component that is not there.
- **The names are compared through the two apis' tables, by the place of the declaration.** Not taken: skipping in one api a declaration that the check has seen in the other. It fails where a third exported api imports the constituent and names its type. Not taken either: the place alone, without asking for a compound api; two apis made from Java classes can hold declarations with one generated place (read in `NodeFactory`'s generated spans; no run shows it).
- **The extractor renames types, instead of choosing among the apis by an order.** An order is right only where one api holds all the names.

No decision of the curator covers these; each follows the cited passage, or the class names that the compiled path has.

## Defects

- R-1702, R-1733, R-1734 and R-1658 are repaired, by the tests above.
- Repaired with them, without rows of their own: walk's 'Missing api name' at a component of a compound api (`CompoundApiOwnTypeWalk`), and the api names compared up to the shorter (`XXXExportOwnTypeOfTwo`).
- The skeptic found four more, repaired after this report in `aec0c63cd0`, `7368370f91` and `7eb16bc138`: a client's call of a dotted generic method whose bounds the component lists in another order than its api died, `NoSuchMethodError`; a getter or a setter without its types stopped the compiler, `None.get`, where the api has a field, and a setter took the getter's types where the api has both; a function or a method of the name of an api's variable or field stopped it too; and a trait's `(first, last): (ZZ32, ZZ32)` was refused for the api's two fields. `SKEPTIC.md` has them.
- NEW-X-1: a component's field does not satisfy an api's explicit `getter x()` and `setter x(v)`, the mirror of step 1. Test: `XXXExportAccessorsByField`.
- Not repaired, and known: a component that has not the name of an api that it exports dies at its own run where it names a type of the api, `NoClassDefFoundError: SimpA$Held`, on the base with a simple api, and now with a compound one, which the check refused before (R-320). An object's value parameter `var x` does not satisfy the api's `settable x`: it is part of the header, which must be the same (R-844 is the row on `var` there).

## Sentences of the specification made false

None. `grep -rn '1702\|1733\|1734\|1658' Specification --include=*.tex` prints nothing, and no note or revision describes these limits.

## For FACTS, the ledger, the revival's changes

`record.md`: F-282, F-612 and F-643 as they now stand, one new fact, the four closes, NEW-X-1.
