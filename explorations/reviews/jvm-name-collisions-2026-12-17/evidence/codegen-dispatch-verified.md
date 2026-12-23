<!-- Verification of the code generator's naming and dispatch report of the adversarial review of colliding JVM names (step 2 of README.md): each finding rerun, read in the code, checked against the record and the specification, with a verdict and a rank. -->
# The code generator's naming and dispatch: verdicts (2026-12-17)

Brief: step 2 of `README.md` beside this file, for `codegen-dispatch.md`. I ran the probes with the reviewer's build, `/home/user/fortress-rv-cg` (code of `8b74a844c4`), read only, with private copies of its two caches folders in my scratch directory (`FORTRESS_CACHES`). `main` (`2156e00673`) differs from that code only by R-1488's task-class numbering (`45c00cbbf1`: `NamingCzar.gensymTaskName` and its callers in `CodeGen`), which none of these sites touches. Its line numbers shift: `CodeGen.java` by +4 after line 311, `NamingCzar.java` by +5 after line 992. JDK 25, `FORTRESS_THREADS=1`. Each probe ran under walk, compiled on the prelude, and compiled with `FORTRESS_LIBRARY=one`. My extra probes are scratch and not committed; their text is given below. Nothing in the original tree was changed.

## Verdicts

### Finding 1 (section 2): a lone tuple parameter is grouped apart from its arity. Confirmed, wrong result.

- `CgTupleParamArity`: walk `g(a, b) tuple of ZZ32`, `g(3, 4) tuple of ZZ32`. Compiled on both libraries: `g(a, b) two Objects`, `g(3, 4) tuple of ZZ32`. As reported.
- `CgTupleParamArityMethod`: walk `O.g(a, b) tuple of ZZ32`; compiled on both libraries `O.g(a, b) two Objects`. As reported.
- Control `CgTupleParamSameDomain`: the checker refuses, 'There are multiple declarations of g with the same parameter type: (ZZ32, ZZ32)'; walk refuses at load, 'fails because their parameter lists have the same types'. So both paths already treat `g(p: (ZZ32, ZZ32))` and `g(x: ZZ32, y: ZZ32)` as one domain. Only the grouping splits them.
- The code is as cited: `CodeGen.java:10472` (`byCount.putItem(f.parameters().size(), …)`), `:10713` and `:10731` group by `parameters().size()`; `NamingCzar.java:1099-1100` and `:1618-1630` write a lone unboxed tuple parameter as one JVM parameter per element.
- The record: R-1310 holds the same mechanism, but its claim says "another component's". These runs show it in one component and for an object's dotted methods. The fix is a rewrite of R-1310's claim, not a new row.
- The language settles it. A declaration `(x: T)` is applicable to a tuple argument whose type is a subtype of `T` (`Specification/basic/functions.tex:262-266`), and a functional has a single parameter, which may be a tuple (`Specification/basic/overloading.tex:137-138`). So both declarations apply to `g(a, b)` at run time, and the more specific one must run. P-181 says a compiled call dispatches over every visible declaration that its arguments can reach. Nothing is left for the curator.
- Reach: the model programs index through a lone pair parameter. C4's views declare `get(ij: (ZZ32,ZZ32))` (`explorations/run-c4/src/FlatArrays.fss:37`, `:54`, `:94`, `:106`), and C5 and the APL vocabulary do the same (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:35`, `:41`, `:48`; `explorations/apl/mg/FlatArrays2.fss:40`, `:59`). `RowView.get` calls `base.get(i, j)` with two arguments (`FlatArrays.fss:64`). None of these types declares a `get` of another count, so the model programs do not reach it today. An overload of `get` at two `ZZ32` beside the pair form would. P-192 flattens a value object's fields as a tuple parameter is flattened now, so the same grouping gap meets it.

### Finding 2 (section 3): a getter and a method of one name from two supertraits. Confirmed, narrowed: the program is invalid by the specification, so no valid program gets a wrong result.

- `CgGetterBesideMethod` (`extends { P, Q }`): walk `1`, `1`; compiled on both libraries `2`, `2`. `CgGetterBesideMethodQP` (`extends { Q, P }`): walk `2`, `2`; compiled on both libraries `1`, `1`. Control `CgTwoMethodsInherited`: both libraries refuse, 'Invalid overloading of x in object O'; walk prints `1`, `1`. As reported.
- The specification settles the verdict more directly than the report's Meet Rule: "Getter names may not overlap ordinary method names." (`Specification/basic/traits.tex:555`). The program is a static error. So the defect is the checker's acceptance; the opposite answers of the two paths follow from it.
- Narrowed by two probes of mine. A trait that declares both `getter x(): ZZ32 = 1` and `x(): ZZ32 = 2` is refused on both paths, 'Getter/setter declarations should not be overloaded with method declarations.' That check is `scala_src/disambiguator/ExprDisambiguator.scala:991-992`, and it looks at one trait or object body only. An object that declares `x(): ZZ32 = 2` and extends a trait with `getter x(): ZZ32 = 1` is accepted by walk and the prelude's checker; both print `2`, `2`. So the gap is any overlap across a body and its supertraits. The JVM collision (`CodeGenClassWriter.java:39-52`, `:127-131`, first written wins) shows only when two supertraits give the two bodies.
- The code is as cited. `OverloadingChecker.scala:209-211` keeps only declared methods (`isDeclaredMethod`), the cause R-1073 names.
- The record: no row holds a getter beside a method. R-1073 is two getters; R-1360 is a getter called with `()`. A new row is needed, sibling of R-1073, citing `basic/traits.tex`, "Method Declarations".
- Nothing is left for the curator: the specification makes the program a static error. Reach: none in the model programs that I know of; I did not search them for a getter and a method of one name. Not linked to P-191 or P-192.

### Finding 3 (section 1): a program's own type named like a run-time class. Confirmed and widened, crash.

- `CgCharacterName`: walk `mine`, `130`. One library: the compile exits 0; the run dies, 'NoSuchMethodError: …FCharacter CgCharacterName.Character(…FZZ32)'. Prelude: refused, 'Type name may refer to: Character, CompilerBuiltin.Character'. Control `CgCharactrName`, one library: `mine`, `130`. As reported.
- Widened. The one library's rows also enter `FlatString` by its bare name (`NamingCzar.java:622`, `bl(oneFlatString, "FlatString", "FJavaString")`, through `b` at `:578-581`). The api `FlatString` is not visible to a program that does not import it. My probe, `CgCharacterName` with `Character` renamed `FlatString`, prints `mine`, `130` under walk, and dies compiled on the one library: 'NoSuchMethodError: …FJavaString VNameFlatString.FlatString(…FZZ32)'. So five names reach it on the one library: `Character`, `JavaString`, `ZZ32Vector`, `StringVector` and `FlatString`. A name that an implicitly visible api declares is refused as ambiguous: renamed `Char`, the probe is refused by walk and the one library alike, 'Type name may refer to: Char, FortressBuiltin.Char'.
- The code is as cited: `PartialTypeComparator` (`NamingCzar.java:527-551`) compares trait types by `Id.toString()` only, and `forTraitType` (`:1645-1655`) reads the table for any trait type.
- The record: no row (`ledger-find:FCharacter` and `ledger-find:specialFortressDescriptors` find none). R-877 is walk's sibling.
- The record settles it. No rule reserves these names. The paths differ, which is a defect (P-180). Treating a type unlike a program's own because of a library class's name is what P-190 rules out. Nothing is left for the curator.
- Reach: no model program declares one of the five names (the report's list of their types). The representation work reaches it directly. P-191 and P-192 put each type's representation in one table by type; a table keyed this way reserves every row's bare name in every program, and a row for a program's own value type would also catch another component's type of that name.

### Finding 4 (section 4): a function named with the lifted-coercion prefix. Confirmed, crash on both paths.

- `CgCoercePrefixCall` and `CgCoercePrefix`: walk, the prelude and the one library all stop before the checker, 'ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType' at `Coercion.java:67`, from `IndexBuilder.scala:450`. Control `CgCoercePrefixControl` (`coerceCelsius`): `1005` on all three. As reported.
- The code is as cited: `NamingCzar.java:111` (`"coerce_"`), `NodeUtil.java:1546-1549` (`isLiftedCoercion` tests only the prefix), `IndexBuilder.scala:449-451`, `Coercion.java:62-67` (casts the return type to `TraitType`).
- The record: no row (`ledger-find:coerce_`, `ledger-find:Coercion.java`, `ledger-find:isLiftedCoercion` find none).
- The specification settles it. `coerce_Celsius` is one word of letters and underscores, an identifier, and not among the reserved words (`Specification/basic/lexical-structure.tex:664-680`, section "Reserved Words"). So the program is valid and must print `1005`. Nothing is left for the curator. The other generated names use a character that no identifier holds (`generated-names.md`), which shows one way out.
- Reach: none in the model programs. Not linked to P-191 or P-192.

## Checked, not sites

I reran three of the report's controls. `CgSelfPlaceKey`: `g(v, v) B`, `g(q, v) D` under walk and on both libraries. `CgSelfPlaceKeyB`: the same, and walk also `g(q1, v) C`. `CgGenericParamMeetsZZ32`: both libraries refuse, 'Invalid overloading of m in object B'; walk runs the `String` instance and refuses at the `ZZ32` instance. These agree with the report. I did not check the read-only items (`CodeGenerationPhase.java:86`, the operator names, `fmDottedName`).

## Suspicions

The report's six suspicions have no runs. I did not run them, so I give no verdict.

## Defects

- Finding 1: rewrite R-1310's claim to drop "another component's", and add `CgTupleParamArity.fss` and `CgTupleParamArityMethod.fss` as evidence.
- Finding 2: a new row, as the report drafts, with `basic/traits.tex:555` as its citation and the single-body check `ExprDisambiguator.scala:991-992` in its notes; also the object's own method beside an inherited getter, accepted on both paths.
- Finding 3: the report's draft row, with `FlatString` added to the names.
- Finding 4: the report's draft row.

## Ranking

Wrong result first, then crash; within each, nearest to microGPT and the representation work first. No finding is bytes only.

1. Finding 1, wrong result. A valid program runs the less specific declaration compiled. Lone pair parameters are the model programs' indexing idiom, and P-192's flattening meets the same grouping.
2. Finding 2, wrong result of an invalid program. The checker accepts what `basic/traits.tex:555` forbids, and the paths then disagree by the order of the extends clause. Far from microGPT.
3. Finding 3, crash, one library, five names. Directly in the way of P-191 and P-192's one table.
4. Finding 4, crash on both paths. Far from microGPT and the representation work.

## Decisions not taken

None. Each finding's right behaviour is settled by the specification or the record.
