<!-- The adversarial review of colliding JVM names, the code generator's naming and dispatch area (OverloadSet, CodeGen, NamingCzar): four sites shown by runs (a program's own type named like a run-time class, a lone tuple parameter grouped apart from its arity, a getter beside a method of one name, a function named with the lifted-coercion prefix), the sites checked and not sites, and the suspicions. -->
# Colliding JVM names: the code generator's naming and dispatch (2026-12-17)

Brief: `/tmp/claude-0/s/942566632896/scratchpad/b1.md`, the adversarial review of the code generator's naming and dispatch (`compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java`, `compiler/NamingCzar.java`), after the determinism fix (R-1484, `808c6ef236`). Nothing fixed.

Worktree `/home/user/fortress-rv-cg`, seeded from the base build `/home/user/fortress-base42` (`8b74a844c4`), whose code is `main`'s `abc2778730`: `git diff --stat 8b74a844c4 HEAD -- ProjectFortress Library build.xml bin` printed nothing. Every probe ran from a copy in that worktree's `tmp/`, by `bin/fortress P.fss` (walk), `bin/fortress compile P.fss` and `bin/fortress run P`, with `FORTRESS_LIBRARY=one` where a site says "one library". The probes are in `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`, each named `Cg...`. Paths below are under `ProjectFortress/src/com/sun/fortress/`.

## 1. A program's own type named like a run-time class (crash)

Site: `compiler/NamingCzar.java:578-586` and `:588-626`, read at `:1652-1655` (`jvmTypeDesc`, `forTraitType`). The table of special descriptors enters each row twice, under the api's name and under the bare name (`b(APIName, String, String)`, `:578-581`). Its comparator, `PartialTypeComparator` (`:527-551`), compares two trait types by their `Id`'s text alone. So every trait type whose `Id` carries no api name, which is how a component's own types reach the code generator, is looked up by its bare name. The rows under the one library include `Character`, `JavaString`, `ZZ32Vector` and `StringVector` (`:594`, `:603-606`, entered with `fortLib`, which is `FortressBuiltin` there, `:295-296`). The one library declares none of these four. A program may declare them, and its type is then written as the run-time class `FCharacter`, `FJavaString` and so on.

Probe: `probes/CgCharacterName.fss`, `object Character(code: ZZ32)` with a method, and `twice(c: Character): ZZ32 = 2 c.code`.

- Walk prints `mine` and `130`.
- One library: the compile exits clean; the run dies: `Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FCharacter CgCharacterName.Character(com.sun.fortress.compiler.runtimeValues.FZZ32)'`.
- `javap -p -c` of the component class: the factory is declared `public static CgCharacterName$Character Character(FZZ32)`, but `twice` is `twice(com.sun.fortress.compiler.runtimeValues.FCharacter)`, its body calls `FCharacter.code:()`, and `run` calls `Character:(…FZZ32;)…FCharacter;` and `FCharacter.describe`.
- Control, `probes/CgCharactrName.fss`, the same program with its object named `Charactr`, one library: prints `mine`, `130`.
- Prelude: the same program is refused, 'Type name may refer to: Character, CompilerBuiltin.Character', since the prelude declares `Character`. So the site is reached on the one library only, by the four names above.

Kind: crash. Today's reach: none of the model programs' own types bears a name of the table (their trait and object names, by grep of C4, the APL program and C5's sources and vocabulary: Blocks, Corpus, Diag, Gpt, HeadsView, PView, PlaneView, ReadOnly, Row3View, RowView, Rows, Select, Transposed3, UnheadsView, Window). The representation work reaches it directly: this table is one of the eleven copies that F-519 names, and P-191 and P-192 put each type's representation in one table by type. A row keyed so reserves its name in every program; a row for a program's own value type (P-192) keyed by bare name would also take every same-named type of another component.

Recording: way 3 (no rule of the record settles which names a program may give its types; the paths differ, P-180): a row and a test that asserts today's behaviour, or the row only. Draft row in "Defects".

## 2. A lone tuple parameter grouped apart from its arity (wrong result)

Sites: `compiler/codegen/CodeGen.java:10472` (`for_RewriteFnOverloadDecl`, a call's overload method groups its members by `parameters().size()`), `:10713` (`partitionByArgCount`, a component's top-level sets) and `:10731` (`partitionByMethodArgCount`, a type's sets). A declaration of one tuple parameter counts one parameter there. `NamingCzar.jvmSignatureFor` writes that parameter as one JVM parameter per element (`compiler/NamingCzar.java:1099-1100` to `jvmTypeDesc`, whose unboxed tuple case concatenates the elements, `:1618-1630`). In the language, `g(p: (ZZ32, ZZ32))` and `g(x: Object, y: Object)` take the same arguments, and the first is the more specific. On the compiled path they fall into two sets, so no dispatch method holds both, and a call whose static types choose the second never reaches the first.

Probe: `probes/CgTupleParamArity.fss`, both declarations in one component, `a: Object = 3`, `b: Object = 4`:

- walk: `g(a, b) tuple of ZZ32`, `g(3, 4) tuple of ZZ32`;
- compiled, prelude and one library alike: `g(a, b) two Objects`, `g(3, 4) tuple of ZZ32`.

Probe: `probes/CgTupleParamArityMethod.fss`, the same pair as dotted methods of `object O`: walk `O.g(a, b) tuple of ZZ32`; compiled on both libraries `O.g(a, b) two Objects`.

Kind: wrong result. Ledger R-1310 holds this mechanism for declarations of two components only ("another component's more specific declaration"); these runs show it inside one component and for an object's dotted methods. The two-parameter twin of the same domain, `g(x: ZZ32, y: ZZ32)` beside `g(p: (ZZ32, ZZ32))`, is refused by both paths (`probes/CgTupleParamSameDomain.fss`: the checker 'There are multiple declarations of g with the same parameter type: (ZZ32, ZZ32)'; walk refuses at load), so the flattening itself makes no duplicate.

Reach: C4's views declare a lone pair parameter, `get(ij: (ZZ32,ZZ32)): RR64` (`explorations/run-c4/src/FlatArrays.fss:37`, `:54`, `:94`, `:106`); none of them has an overload of another number of parameters today. The representation work reaches it: P-192 flattens a value object to its fields as a tuple parameter is flattened now, and a grouping by declared parameters, not by the domain's width, is the same gap for both.

Recording: way 2 (the rule is the specification's; R-1310 cites `basic/components/source-code.tex`; within one component `basic/overloading.tex`): an `XXX` run pair, or a rewrite of R-1310's claim to drop "another component's". Draft in "Defects".

## 3. A getter and a method of one name from two supertraits (wrong result, by the order of the extends clause)

Sites: a getter `x` and a dotted method `x()` both compile to the JVM method `x()` at one descriptor, and a class holds one method of a name and descriptor (`compiler/codegen/CodeGenClassWriter.java:39-52`, `:127-131`). An object's class extends its first supertrait's class and gets the later supertraits' methods written into it (F-372), so the later supertrait's body takes `x()`. The checker accepts the pair: its overloading check drops getters (`scala_src/typechecker/OverloadingChecker.scala:209-211`, the cause that ledger R-1073 names for two getters).

Probes, `trait P getter x(): ZZ32 = 1 end`, `trait Q x(): ZZ32 = 2 end`, `run` prints `O.x` then `O.x()`:

- `probes/CgGetterBesideMethod.fss`, `object O extends { P, Q }`: walk `1`, `1`; compiled `2`, `2`. `javap -p -c` of `CgGetterBesideMethod$O`: it extends `P$DefaultTraitMethods` and declares `public FZZ32 x()` that calls `Q$DefaultTraitMethods.x`.
- `probes/CgGetterBesideMethodQP.fss`, `extends { Q, P }`: walk `2`, `2`; compiled `1`, `1`; the class's `x()` calls `P$DefaultTraitMethods.x`.
- Control, `probes/CgTwoMethodsInherited.fss`, two dotted methods `x()`: the checker refuses, 'Invalid overloading of x in object O: P->ZZ32 … and Q->ZZ32'; walk prints `1`, `1`.

So each path picks by the order of the extends clause, and they pick opposite ends. By the checker's own rule for two methods the program is to be refused. Kind: wrong result (an invalid program runs, and the two paths disagree). Reach: no model program found with a getter and a method of one name (not searched beyond the type list of section 1). The representation work does not change it. Recording: way 2 for the checker's refusal (`advanced/overloading.tex`, "Meet Rule", as R-1073 cites); a sibling of R-1073.

## 4. A function named with the lifted-coercion prefix (crash on both paths)

Site: `compiler/NamingCzar.java:111`, `LIFTED_COERCION_PREFIX = "coerce_"`, the name space of the top-level functions that the coercion lifter makes (`:1918-1920`). `nodes_util/NodeUtil.java:1546-1549` takes every top-level function whose name starts with it as a lifted coercion, and `scala_src/typechecker/IndexBuilder.scala:449-451` builds a `Coercion` of it, which casts the declared return type to a trait type (`compiler/index/Coercion.java:67`). A program's own function of that name has an unresolved return type there.

Probe: `probes/CgCoercePrefixCall.fss`, `coerce_Celsius(x: ZZ32): Celsius = C(x + 1000)` called by its name. Walk and `fortress compile -debug stacktrace` both stop:

    Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType
        at com.sun.fortress.compiler.index.Coercion.<init>(Coercion.java:67)
        at com.sun.fortress.scala_src.typechecker.IndexBuilder$.buildFunction(IndexBuilder.scala:450)

`probes/CgCoercePrefix.fss` (the same function, used at a typed place `c: Celsius = 5`) stops the same way. Control, `probes/CgCoercePrefixControl.fss`, the function named `coerceCelsius`: both paths print `1005`.

Kind: crash, on both paths. The site lies in NamingCzar's names but the failure is in the index; it may overlap the generated-names area. Reach: none in the model programs (no `coerce_` name). Recording: way 3 (no rule of the record reserves the prefix): the row only, since no gated test can pass while both paths crash.

## Checked, not sites

- `compiler/phases/CodeGenerationPhase.java:86`: a foreign api's overload sets in a `BASet` ordered by `OverloadSet.compareTo`, the name alone (`compiler/OverloadSet.java:656-658`), so two arities of one name keep one set (the determinism report's section 5, "read in code"). The set is passed to `ForeignJava.generateWrappersForApi` (`repository/ForeignJava.java:757-807`), whose only read of it is commented out; the wrappers use `size_partitioned_overloads`. No byte depends on it.
- A generic trait's `m(x: T)` beside `m(x: ZZ32)`, used at `Box[\ZZ32\]`, where both erase to one descriptor (`probes/CgGenericParamMeetsZZ32.fss`): the checker refuses, 'Invalid overloading of m in trait Box'; walk refuses at the instance, 'fails because their parameter lists have the same types'.
- Functional methods of one name with `self` at two places, each with a narrower overload below it (`probes/CgSelfPlaceKey.fss`, and `probes/CgSelfPlaceKeyB.fss` with the declarations reordered so that the set takes the other self place): `ForTraitOrObject.jvmSignatureFor` skips the set's one self index for every member (`compiler/OverloadSet.java:2765-2768`), and `make` names the set by one member's self place (`:2613-2636`). Both runs print `B`, `D` (and `C`, `D`) on both paths, the right declarations: the trait's interface holds `g☞0` and `g☞1` methods at each member's own descriptor.
- Operator names: `OprUtil.fixityDecorator` (`nodes_util/OprUtil.java:98-124`) leaves infix, nofix, multifix, big and enclosing operators undecorated, but an enclosing operator's text is `open_close` and a big one's `BIG op` (`nodes_util/NodeFactory.java:1848-1857`, `:1972`), and `PrecedenceMap.canon` maps the spellings of one operator to one name; read, no collision found.
- `fmDottedName` (`runtimeSystem/Naming.java:1195-1198`) joins the name and the self place with U+261E, which no Fortress identifier holds; read.

## Suspicions (no run shows them)

- `CodeGenClassWriter.java:127-131`: of two bridges at one name and descriptor, the first written stays, and a class's own method silently replaces a bridge at its name and descriptor. Section 3 is one such collision; any other pair of distinct declarations that erase alike (as P-192's flattened value types will) lands here with no error. What would show it: two inherited declarations at one name and descriptor whose bridges forward to different bodies.
- `compiler/OverloadSet.java:518-527` (R-1484's keys, name and JVM signature): where two members of one key are unordered, the later by `ARM_ORDER` keeps the key and the other's subset is lost. Members that differ only in `self` force the type's own declaration below both, which both subsets hold, so a call runs it either way; the other source is a varargs expansion, which another worker holds. What would show it: two unordered members of one key whose subsets differ in a member that a call reaches.
- `compiler/OverloadSet.java:2474-2478`, `memberWithSignature`, the first member of a JVM signature, read for a partly assumed call (`compiler/codegen/CodeGen.java:8696`): reachable only through a key collision of a top-level set, which today only a varargs declaration makes (the determinism skeptic's probe `VarSig` stops in `split`).
- `compiler/codegen/ManglingClassWriter.java:81-83` and `ManglingMethodVisitor.java:100-102`: a union type in a descriptor is erased to `Object`, and its printed text, with its elements in their order, is appended to the method's name. One union printed in two orders names two methods. What would show it: a declaration and a call whose union types, made by the checker's joins, list their elements in different orders.
- `compiler/codegen/CodeGen.java:5805-5812`, `numeralTarget`: a numeral's representation is chosen by its type's bare name (`ZZ32`, `NN32`, `ZZ64`, `NN64`, `ZZ`, `RR64`, `RR32`), with no api, as F-519 notes. Not reachable while each of these names is a library type that a program cannot declare again without ambiguity (section 1's prelude run shows that refusal for `Character`).
- `compiler/OverloadSet.java:2760`, `:3056`: a generic arm of a type's dispatch calls the method `the_function` (`Naming.APPLIED_METHOD`) on the type's class. A program's own dotted method `the_function` at that descriptor would share the name. Not run.

Known and not repeated: R-1212 and R-537 (generic overloads named by their type parameters' text), R-1389 (a generic dotted method's table named by its erased header), R-1073 (two inherited getters).

Found beside, outside this area, with no probe kept: a trait with `g(self, s: Any)` and `g(s: Any, self)`, covered at `(V, V)` by `g(self, s: V)`: the checker refuses 'Invalid overloading of g', the shape that R-585 calls refused by the specification ("The Meet Rule for Functional Methods"); walk loads and runs it. Not pursued; no row searched beyond R-585.

## Defects

- Section 1: no row (`ledger-find:FCharacter`, `ledger-find:specialFortressDescriptors` find none; R-877 is walk's twin for `FlatString` and `JavaString`). Draft:

      | ? | compiled against the one library, a program's own type named `Character`, `JavaString`, `ZZ32Vector` or `StringVector` is written in descriptors as the run-time class of that name, and the run dies: `object Character(code: ZZ32)` with `twice(c: Character)`, 'NoSuchMethodError: …FCharacter CgCharacterName.Character(…FZZ32)' | NEGATIVE-VERIFIED | implementation gap (codegen) | `Specification/basic/components/source-code.tex`, "Components" | none | the review of colliding JVM names, codegen-dispatch | siblings: R-877. The special-descriptor table enters each row under its bare name too and compares trait types by the Id's text alone (`compiler/NamingCzar.java:527-551`, `:578-581`, read at `:1652`), so a component's own type, whose Id has no api, matches. Walk prints `mine`, `130`; renamed `Charactr` the compiled run prints the same. On the prelude the name is refused as ambiguous. Probe `explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgCharacterName.fss`. |

- Section 2: R-1310 holds the mechanism for two components; its claim is narrower than the defect. Draft rewrite of its claim: "a compiled call never runs a more specific declaration of another number of declared parameters, a lone tuple parameter counted one: `g(a, b)` at `a: Object = 3`, `b: Object = 4`, with `g(p: (ZZ32, ZZ32))` and `g(x: Object, y: Object)`, runs the second, in one component, across components and for an object's dotted methods". Probes `CgTupleParamArity.fss`, `CgTupleParamArityMethod.fss`.
- Section 3: no row for a getter beside a method (R-1073 is two getters). Draft: "the compiled checker accepts an object that inherits a getter `x` from one supertrait and a dotted method `x()` from another, and each path then runs one of the two bodies by the order of the extends clause, walk the first supertrait's and the compiled path the last's: `O.x` is `1` under walk and `2` compiled for `extends { P, Q }`, the reverse for `extends { Q, P }`", siblings R-1073, class implementation gap (checker), probes `CgGetterBesideMethod.fss`, `CgGetterBesideMethodQP.fss`, `CgTwoMethodsInherited.fss`.
- Section 4: no row (`ledger-find:coerce_`, `ledger-find:lifted coercion` find none on this). Draft: "a program's own top-level function whose name starts `coerce_` stops both paths before the checker, 'ClassCastException: … VarType cannot be cast to … TraitType' at `compiler/index/Coercion.java:67`: `coerce_Celsius(x: ZZ32): Celsius`", class implementation gap (front end), reproducer none, probe `CgCoercePrefixCall.fss`, control `CgCoercePrefixControl.fss`.
- Read in code, no run shows it: the suspicions above, each at its file:line.

## Decisions

- **Draft rows in this report, not in the ledger.** The brief names the report and the probes as what is committed; the review's plan has a verifier test each finding before rows are written (`README.md` beside this file). No decision of the curator covers it.
- **Section 3 counted in this area.** Its cause is the checker's (R-1073), but the collision is of JVM names in the class the code generator writes, and the code generator's choice is the later supertrait's.
- **Section 4 counted in this area.** The prefix is a NamingCzar name; the crash is in the index. It may repeat in the generated-names report.

## For FACTS

1. **Against the one library, the code generator writes a program's own type whose name is a row of NamingCzar's special-descriptor table, as `Character`, as the run-time class of that row.** Limits: the compiled path on the one library, the four names that the one library does not declare (`Character`, `JavaString`, `ZZ32Vector`, `StringVector`); on the prelude every row's name is a prelude type, and a program's own is refused as ambiguous; a type in a program's api carries its api's name and was not run. The choice a later worker would get wrong: adding a row of the representation table by bare name, which reserves the name in every program. Defect: the draft row of section 1. Evidence: `probes/CgCharacterName.fss` and its control, section 1's commands and `javap`. Detail: section 1.
2. **A compiled overload set groups declarations by their declared parameters, a lone tuple parameter counted one, while its JVM method takes one parameter per element; a call never reaches a declaration of the other group, in one component as across components.** Limits: shown at a top-level function and an object's dotted method, prelude and one library; functional methods not run. Choice a later worker would get wrong: taking R-1310 as a cross-component gap only. Defect: R-1310. Evidence: `probes/CgTupleParamArity.fss`, `probes/CgTupleParamArityMethod.fss`. Detail: section 2.

## Commands

- `javap -p -c -cp default_repository/caches-one/bytecode_cache/P.jar 'P$Type'`, with `JAVA_TOOL_OPTIONS` unset, to read the descriptors a compile wrote (the skill gives `javap` for one class; the one library's jars are in `caches-one`).

## Rules for the skills

- None new.

## Questions for the curator

None: each finding goes to the review's verifier, then to rows or rungs, by the plan of `README.md`.

## Findings, most serious first

1. Wrong result: a lone tuple parameter is grouped apart from its arity, so `g(a, b)` at two `Object` values holding `ZZ32`s runs `g(x: Object, y: Object)` and not `g(p: (ZZ32, ZZ32))`, in one component and for dotted methods, on both libraries (R-1310 holds only the cross-component case). `CodeGen.java:10472`, `:10713`, `:10731`.
2. Wrong result: a getter `x` and a method `x()` inherited from two traits share the JVM method `x()`; the checker accepts the object, and walk runs the first supertrait's body while the compiled path runs the last's (sibling of R-1073). `CodeGenClassWriter.java:39-52`, `:127-131`.
3. Crash, one library: a program's own type named `Character`, `JavaString`, `ZZ32Vector` or `StringVector` is written as the run-time class of that name, `NoSuchMethodError`. `NamingCzar.java:527-551`, `:578-581`, `:1652`. The representation table (P-191, P-192) inherits this keying unless it keys by api and name.
4. Crash, both paths: a program's function named `coerce_…` is read as a lifted coercion, `ClassCastException` at `Coercion.java:67`. `NamingCzar.java:111`, `NodeUtil.java:1546-1549`.
5. Suspicions: the bridges' first-wins rule (`CodeGenClassWriter.java:127-131`), unordered members of one dispatch key (`OverloadSet.java:518-527`), `memberWithSignature`'s first match (`:2474-2478`), a union's element order in method names (`ManglingClassWriter.java:81-83`), `numeralTarget`'s bare name (`CodeGen.java:5805-5812`), the generic arm's `the_function` (`OverloadSet.java:2760`).
