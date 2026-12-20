# Rung K2, rung-compiled-overload-tag-once: the pawn decided once, the lifted coercion's prefix and the springboard each read in one place, tuple spreading's last sites on the role, R-1556 and a one-value position fixed

- problem: the pawn decided at 16 calls of `mangleAwayFromOverload` in 10 methods against four sets, explorations/reviews/compiler-architecture-review-2026-12-14.md:108-121; the readers of the prefix and the springboard, explorations/reviews/batch-42-review.md:169-170; K1's sites, explorations/compile-ladder/rung-compiled-flatten-one-function/SKEPTIC.md:172-186; R-1556, explorations/fortress-gap-ledger.md:1539
- spec: none for steps 1 to 5, no rule changes (`grep -rn '~1556' Specification --include=*.tex` prints nothing); R-1556, Specification/basic/variables.tex, "Top-Level Variable Declarations"; the dispatch's result, Specification/basic/overloading.tex, "Applicability to Dotted Method Calls"
- precedent: K1's roles and their entry, ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:22-53 and ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1564-1574; the one function named in NamingCzar, NamingCzar.makeLiftedCoercionName at ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1838-1840
- deviation: the one set is keyed by the JVM name that a dispatch takes at its instance (a method's name and descriptor, or a generic class's or generic method's name), a string, not by the declaration object, ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:950-971
- deviation: four definition sites name the declaration's own method by construction, not by a lookup (`NamingCzar.ownName(name, true)` or a caller's flag), ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4218, :10747, :915, :962
- deviation: the generic dispatch's element-arm condition keeps its own test of a lone tuple-shaped domain, ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1586
- deviation: the static `OverloadSet.getSignature(IntersectionType, ...)` and both overloaded-domain signatures keep PARAMETERS, no program showing a defect there, ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:760, :968, :980
- historical: ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java, ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java, ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java, ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java, ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala, ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java, ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0, "seeded from /home/user/fortress-base42c (47ec9dd496) in 4 s"). Commits on `wip/rung-compiled-overload-tag-once`, each built:

| step | commit | what |
|---|---|---|
| 1 | 7627d2430e | the pawn decided once |
| 2 | 864edff97e | the lifted coercion's prefix, one predicate |
| 2 | 9f3439f74b | the springboard's name and descriptor, one constant pair |
| 3 | 3d76efa530 | run 1's settled edits |
| 4 | bbb522dad1 | tuple spreading's last sites on the role |
| 5 | (no commit) | the byte oracle on bbb522dad1 |
| 6 | 8de6797cbe | R-1556, test promoted |
| 7 | 42c515b9a7 | the dispatch's result position, RESULT |

## 1. What changed and why

### Step 1: the pawn, once (7627d2430e)

A declaration's own method carries the pawn, `Naming.NON_OVERLOADED_TAG` (U+2659), where a dispatch method or class takes its plain name at the same instance. At the base the answer was kept in four sets and asked at 16 calls of `NamingCzar.mangleAwayFromOverload`, each site testing its own set by its own key: `CodeGen.topLevelOverloadedNamesAndSigs` and `CodeGen.typeLevelOverloadedNamesAndSigs` (copies, made in `generateTopLevelOverloads` after each overload set was written, of the next two), `OverloadSet.overloadSubsets`'s keys and `OverloadSet.otherOverloadKeys`.

Now:

- **The one set**, `NamingCzar.OverloadNames` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:950-971`): the names that one scope's dispatch methods and classes take, a component's top level or one trait, object or object expression. `take(String)`, `takes(String)`, and `method(String name, String desc)`, the one spelling of a method's name at its instance. Every overload set of a scope, and each of its subsets, shares one (`OverloadSet.takeNamesIn`, `OverloadSet.java:306`; `makeSubset`, `:2679`, `:3091`), adding each subset's key as it splits (`:539`, `:560`) and its template class names (`addExtraKeys`, `:540`, `:561`; a generic method's name, `:2817`). `CodeGen.generateTopLevelOverloads` makes the scope's set, hands it to each set before it splits (`CodeGen.java:10547`) and returns it; `CodeGen`'s two fields hold the top level's and the current type's (`CodeGen.java:265`, `:271`), assigned at the same moments as before.
- **The one function**, `NamingCzar.ownName(String name, boolean pawn)` (`NamingCzar.java:982-984`): the only place that appends the tag. `mangleAwayFromOverload` is deleted.
- **The four sets made one**: `otherOverloadKeys` and `getOtherKeys` are deleted; the subset map stays only as the map of subsets that the dispatch methods are written from, and no pawn test reads it; `CodeGen`'s two fields are the scope's one set, not copies, and the copy loop of `generateTopLevelOverloads` is deleted. `FortressMethodAdapter`'s field of the returned set changes type (`FortressMethodAdapter.java:138`, `:254`).

The 16 sites, by file and member, before and after (line numbers after, at 42c515b9a7):

| # | member | before | after |
|---|---|---|---|
| 1 | `CodeGen.generateForwardingFor`, generic branch (:915) | `forward_to_non_overload ? mangle(mname) : mname` | `ownName(mname, forward_to_non_overload)` |
| 2 | `CodeGen.generateForwardingFor`, plain branch (:962) | the same | the same |
| 3 | `CodeGen.generateForwardingFor` (:967-971) | `typeLevel.contains(from_name+actual_from_sig+"")` then `from_name = mangle(from_name)`, a store that nothing read | `typeLevel.takes(OverloadNames.method(from_name, actual_from_sig))`; the dead store deleted: where a dispatch takes the name, no forwarder is written, as before |
| 4, 5 | `CodeGen.generateGenericMethod` (:3870-3872) | `typeLevel.contains(method_name)` then the method's and its table's names mangled | one test, `ownName` of both |
| 6 | `CodeGen.generateFunctionalBody` (:4218-4221) | `mangle(mname)` always; a forwarder from the plain name unless `typeLevel.contains(mname+sig+schema)`, `schema` always `""` | `ownName(mname, true)`: an object's body always takes its own name; the forwarder unless `typeLevel.takes(method(mname, sig))`; the always-empty `schema` deleted |
| 7 | `CodeGen.nonCollidingClosureName` (:4841-4842) | `topLevel.contains(pair.PCN)` then both class names computed again | `mname = ownName(mname, topLevel.takes(<class name>))` before the two names are made once |
| 8 | `CodeGen.nonCollidingSingleName` (:5222-5225) | `topLevel.contains(mname+sig+schema)` | `ownName(mname, topLevel.takes(method(mname, sig)))`; its always-empty `schema` parameter deleted with its four callers' `""` |
| 9 | `CodeGen.assumedArgumentsCall` (:8646-8655) | `topLevel.contains(mname + sig)`, then `mangle(mname)` | one `takes`, then `ownName(mname, overloaded)` |
| 10 | `CodeGen.partiallyAssumedCall` (:8702) | `mangle(mname)` under the caller's test | the caller's `ownMname` passed in |
| 11 | `CodeGen.dumpTraitMethodSigs` (:10746-10747) | `mangle(mname)`, both names declared abstract | `ownName(mname, true)` |
| 12 | `OverloadSet.invokeArmAtTemplateParams` (:1517-1519) | `otherOverloadKeys.contains(<template class>)` | `ownGenericFunctionName(f)` (`:1527-1532`), the one test of a generic member's template class |
| 13 | `OverloadSet.generateCall` (:1912-1913) | the same test written again, with the class name built twice | `ownGenericFunctionName(f)` |
| 14 | `OverloadSet.ForTraitOrObject.invokeParticularMethod` (:2736) | `getOverloadSubsets().containsKey(mname+sig)` | `ownName(mname, overloadNames.takes(method(mname, sig)))` |
| 15 | `OverloadSet.AmongApis.invokeParticularMethod`, generic (:3035-3039) | `getOverloadSubsets().containsKey(<arm class>)`, the class built twice | one test, the class built once from the own name |
| 16 | `OverloadSet.AmongApis.invokeParticularMethod`, plain (:3046-3047) | `callTargets == null && getOverloadSubsets().containsKey(name.stringName()+sig)` | `ownName(mname, callTargets == null && overloadNames.takes(method(name.stringName(), sig)))` |

Copies deleted: the second copy of the template-class test (sites 12 and 13 now one helper), the dead store of site 3, the always-empty `schema` (site 6's local and site 8's parameter), the copy loop and `getOtherKeys`, and two commented-out calls of `mangleAwayFromOverload` (`CodeGen.java:4166-4170` and `OverloadSet.java:1903` at the base). Lines: NamingCzar +43 -3, OverloadSet +45 -48, CodeGen +38 -70, FortressMethodAdapter +2 -2 (`git show --numstat 7627d2430e`). At sites 7, 13 and 15 the class name is now built once for the test, at the plain name, and once from the own name, where the base built it once and again only where it pawned it (the skeptic's correction).

Why the merged set answers as the four did: every key is a name at an instance, and each kind has its own shape: a method's name followed by a descriptor that opens with `(`; a generic class's name, `<pkg>⚙$<name><decoration>✉$✚<arrow>` (`runtimeSystem/Naming.java:1069-1073`), whose decoration is `⟦⟧` for a template key and `⟦T...⟧`, never empty, for a subset's key (`NamingCzar.genericDecoration`, `NamingCzar.java:2071-2084` at the base); a generic method's name, `<name>↑✗<arrow>`. A key of one name or kind cannot equal a query of another. The scope's set is read by `CodeGen` only after `generateTopLevelOverloads` returns, as the copies were, so the code generator's reads during the overload sets' own writing see what they saw. The byte oracle (section 3) shows it on its corpus.

### Step 2: the lifted coercion's prefix and the springboard (864edff97e, 9f3439f74b)

- `NamingCzar.isLiftedCoercionName(String)` (`NamingCzar.java:1846-1848`), the one test of `LIFTED_COERCION_PREFIX`. Its seven readers, before each `startsWith(LIFTED_COERCION_PREFIX)` of its own, now call it: `NodeUtil.isLiftedCoercion` (`nodes_util/NodeUtil.java:1549`), `OverloadingChecker.isDeclaredName` (`scala_src/typechecker/OverloadingChecker.scala:1175`), `CoercionOracle.numberUses` (`scala_src/typechecker/CoercionOracle.scala:834`), `CodeGen`'s `numeralCoercionSiteDesc`, `isNumeralCoercionCall` and `numeralCoercionMethods` (`CodeGen.java:9625`, `:9639`, `:9870`) and walk's `Coercions.coercionTypes` (`interpreter/evaluator/values/Coercions.java:253`).
- `NamingCzar.SPRINGBOARD_NAME` and `SPRINGBOARD_DESC`, `"main"` and `"()V"` (`NamingCzar.java:118-125`). The writer, `CodeGen.generateMainMethod` (`CodeGen.java:725-726`), wrote its own literals; the reader, `MainWrapper.springboard` (`runtimeSystem/MainWrapper.java:49-65`, the method at `:57-65`), took the name `"main"`, no parameters and a `void` result; it now compares the name and the method's descriptor (`org.objectweb.asm.Type.getMethodDescriptor`) with the pair, and its message is spelled from it. Both are compile-time constants, so `MainWrapper` loads no class of `NamingCzar` (`InstantiatingClassloader.java` already imports it).

### Step 3: run 1's settled edits (3d76efa530)

- `NamingCzar.gensymArrowClassName(String)`, uncalled, deleted with its counter `implementationCount` (a grep of `ProjectFortress/src` for both names finds only the three-argument form's two callers, `CodeGen.java:4972`, `:5128`).
- The comment on the call without the checker's arrow (`CodeGen.java:8772-8773` at the base), before: "A call without the checker's arrow: the read of a compound assignment to a field, whose field access holds the setter's."; after (`CodeGen.java:8767-8771`): "A call without the checker's arrow, which no getter's or setter's call is: the desugarer rewrites a compound assignment to a field before the checker (PreTypeCheckDesugarer.desugarComponent), so its read is a field read with its getter's arrow.  Typed by the argument's and the call's own static types." (settled by `compiler/PreTypeCheckDesugarer.java:120-124`).
- `openedSizeTable`'s comment, before: "The key, the hash of the static arguments' descriptors (RTHelpers.loadClosureClass), names one instance of the one callee of the call."; after (`CodeGen.java:10134-10137`): "The key, a sum of the static arguments' serial numbers (RTHelpers.loadClosureClass), finds a chain of the callee's instances, each kept with the serial numbers that it was made for, which a hit compares." (settled by `runtimeSystem/RTHelpers.java:181-191`).
- `runtimeSystem/BaseTask.java:32`, before `Fib$task0 tmp = new Fib$task0(arg);`, after `Fib$task@0 tmp = new Fib$task@0(arg);` (settled by `NamingCzar.gensymTaskName`, `NamingCzar.java:1037-1039`).

### Step 4: tuple spreading's last sites on the role (bbb522dad1)

`NamingCzar.spreadsTuple(Type, Flatten.Role)` (`NamingCzar.java:1576-1584`): whether a value of the type travels at the role as its elements, as `jvmTypeDesc` gives its form there: a tuple type, neither `()` nor with a varargs part, at a role whose `Flatten.Role.spreadsTuple` holds. The tree side of the role's answer, beside `jvmTypeDesc(type, ifNone, role)`, as K1 put the role's entry there (fork X4: `Flatten` reads no syntax tree).

| role of the site | before | after |
|---|---|---|
| the callee's binding of its parameters, `CodeGen.addParams` (`:4330-4342`) | `params.size() == 1 && NO_SELF && idType instanceof TupleType`, then a test of zero elements | the lone parameter's `()` takes no JVM parameter (`NodeUtil.isVoidType`); one that `spreadsTuple(·, PARAMETERS)` takes binds its elements |
| the callee's count, `generateFunctionalBody` (`:4199-4206` at the base) | a count `n` with its own lone-tuple test | deleted: nothing read `n` (the forwarder counts the descriptor's JVM parameters, `:4224`) |
| a call's tuple expression at a tuple domain, `evalArg` (`:9379`) | `domain_type instanceof TupleType` | `spreadsTuple(domain_type, PARAMETERS)` |
| a call's tuple-typed argument, `evalArg` (`:9410`) | `arg_t instanceof TupleType` | `spreadsTuple(arg_t, PARAMETERS)` |
| the dispatch's tuple arm, `OverloadSet.generateCall` (`:1574-1575`) | `domain instanceof TupleType && elements.size() > 1` | `spreadsTuple(domain, PARAMETERS)` |
| the dispatch's element arm (`:1586`) | `parameters.size() == 1 && domain instanceof TupleType` | kept, with a comment: it also takes a lone `()` or varargs parameter, which no role spreads (K1's skeptic's reason) |

`forOpExpr`'s test (`CodeGen.java:7035-7037`) is kept: it routes one tuple-typed or `()` operand to `evalArg`, where the spread is now decided; spelled by the role, it would send the `()` operand of a varargs operator elsewhere. Lines: NamingCzar +10, OverloadSet +4 -3, CodeGen +10 -15.

Why each answer is kept: a declared parameter type or an expression's static type is never a varargs tuple, nor a one-element tuple (`OverloadingOracle.getDomainType` gives a lone parameter's type itself, `scala_src/overloading/OverloadingOracle.scala:473-478`); a lone varargs parameter has no plain element, so it reached the element arm before and does now; a `()`-typed argument that `evalArg` now leaves to its plain branch is pushed as before, and `castToTypeBelow` casts only a self type (`CodeGen.java:9462-9488`).

### Step 6: R-1556 (8de6797cbe)

`CodeGen.forVarRef` bound an imported top-level variable with its field's descriptor at the PARAMETERS role, which spreads a tuple, so the descriptor named two types (`"L…FZZ32;L…FZZ32;"`) where the declaring component's field holds the pair boxed (`generateVarDeclInnerClass`, `CodeGen.java:8166-8181`, its descriptor `internalToDesc` of the CLASS form, `addTopLevelVarBinding`, `:8304-8315`). It now takes FIELD (`CodeGen.java:8376-8378`), whose form is that descriptor at every type (the visitor's `withLSemi` branches, `NamingCzar.java:1586-1660`). The expected failure is promoted by `git mv`: `compiler_tests/ImportedTupleVariableCompiled.fss` and `.test` (`tests=`, `link`, `run`, `run_out_contains=PASS`), beside `ImportedTupleVariableCompiledLink.test` (`tests=ImportedTupleVariableCompiled`, `link`); the program's `REACHED` line is gone.

### Step 7: the one-value positions

- **The dispatch's result** (`OverloadSet.getSignature(int)`, `OverloadSet.java:698`, `:687` at the base), 42c515b9a7. A program showed the defect: a trait's dotted method overloaded at `ZZ32` and `String`, each answering a pair, has no principal member, so `OverloadSet.ForTraitOrObject` writes its dispatch at the joined signature, and its range at PARAMETERS gave `"(Lfortress/AnyType$Any;)L…FZZ32;L…FZZ32;"`; the trait's class died as it loaded, `ClassFormatError` (the functional form, `pick(self, x: ZZ32)` beside `pick(self, x: String)`, died alike, `pick?0`). The position takes RESULT. Its case is added to its family's test, `compiler_tests/OverloadedMethodTupleParameterCompiled` (a trait `PairResults` with `pick`, an object `PairPicker`, two calls), whose comment line now names a pair result too. NEW-K2-2.
- **The static signature over an intersection's result** (`OverloadSet.getSignature(IntersectionType, …)`, `:760`, `:749` at the base) keeps PARAMETERS. It is read for an overloaded function used as a value (`CodeGen.java:5470-5486`). With a principal member, the value takes the declaration's own arrow and never reaches it: `pick(x: ZZ32)` beside `pick(x: Any)`, each answering a pair, `g = pick`, `(a, b) = g(k)`, compiles and prints PASS on the base and on the change. Without one, the call dies with `NoSuchMethodError` whatever the role, since no dispatch method is written (NEW-K2-1): `pick(x: ZZ32)` beside `pick(x: String)`, the same with `ZZ32` results.
- **The joined parameter types** (`overloadedDomainSig`, the static one `:968` and the instance one `:980`, `:957` and `:969` at the base) keep PARAMETERS. The instance one is reached by a type's dispatch without a principal member: `put(p: (ZZ32, ZZ32), s: String)` beside `put(p: (ZZ32, ZZ32), n: ZZ32)` in a trait writes `put(FZZ32, FZZ32, Any)` into the trait's default-methods class, whose body tests local 1 as the whole pair and local 2 as the second argument (`javap -c -p` of `ElemA$Holder$DefaultTraitMethods`, below); the class verifies and loads, every call names a member's own signature, and the program prints PASS, base and change. The static one: `g = put` for the same pair at top level dies with `NoSuchMethodError` (NEW-K2-1); with `put(p, x: Any)` in place of the string one it prints PASS. No program shows a wrong outcome there, so no test is made up.

## 2. The tests: failing on the base, passing after

R-1556's expected failure, on the base's code (the base build through `old-fortress.sh`), at 21:44:34, before the fix was written:

    Expected failure: XXXImportedTupleVariableCompiled green as an expected failure on the base's code: its run dies before REACHED with java.lang.ClassFormatError (Field ... has illegal signature), the link test passes; JUnit prints OK (2 tests)
    $ old-fortress.sh /home/user/fortress-base42c <tree>/tmp/.../old-caches junit <tree>/ProjectFortress/compiler_tests/ImportedTupleVariableCompiledLink.test <tree>/ProjectFortress/compiler_tests/XXXImportedTupleVariableCompiled.test
    java.lang.ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"
    Saw expected failure (Exit code != 0)
    OK (2 tests)

Promoted by `git mv`, on the base's code, at 21:45:16, before the fix was built:

    Expected failure: on the base's code the promoted ImportedTupleVariableCompiled is red: the links pass, the run dies with java.lang.ClassFormatError (Field "ONLY" ... has illegal signature) and exits non-zero; JUnit prints FAILURES!!! with one failure
    $ old-fortress.sh ... junit .../ImportedTupleVariableCompiledLink.test .../ImportedTupleVariableCompiled.test
    java.lang.ClassFormatError: Field "ONLY" in class ImportedTupleVariableCompiled has illegal signature "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"
    FAILURES!!!
    Tests run: 3,  Failures: 1,  Errors: 0

The pair-result case, on the base's code, at 21:54:13 (a first run at 21:52:37 named the object `Picker`, which other tests' components declare; renamed `PairPicker` and run again), before the fix was built:

    Expected failure: on the base's code OverloadedMethodTupleParameterCompiled, its object renamed PairPicker, is red: it links, and its run dies with java.lang.ClassFormatError, Method "pick" in class ...$PairResults$DefaultTraitMethods has illegal signature; JUnit prints FAILURES!!! with one failure
    $ old-fortress.sh ... junit .../OverloadedMethodTupleParameterCompiledLink.test .../OverloadedMethodTupleParameterCompiled.test
    java.lang.ClassFormatError: Method "pick" in class OverloadedMethodTupleParameterCompiled$PairResults$DefaultTraitMethods has illegal signature "(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"
    FAILURES!!!
    Tests run: 3,  Failures: 1,  Errors: 0

Both after, on the final code (built at 22:03, the last change of code), at 22:04:33:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fixes ProjectFortress/compiler_tests ImportedTupleVariableCompiledLink.test ImportedTupleVariableCompiled.test OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test
    OK (6 tests)

Steps 1 to 4 have no test written first: they change no class file (the curator's rulings of 2026-12-16; section 3 of the record). What shows them met is the byte oracle (section 3) and the drift check's search (section 8).

## 3. The byte oracle

`explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42c /home/user/fortress-compiled-overload-tag-once <tree>/tmp/rung-compiled-overload-tag-once/oracle`, on bbb522dad1 (steps 1 to 4) built, started 21:47:15, exit 0. Each side compiles its own tree's sources with its own `FORTRESS_HOME`, every cache in a new, empty folder (cold); the base side is the run's base build (K1.skeptic.4):

    base one-library exit=0 236s
    base qc-MicroGptQuick ALL PASS lines: 1
    head one-library exit=0 217s
    head qc-MicroGptQuick ALL PASS lines: 1
    TOTAL jars 243, entries 32955, classes 25608, jars differing 0

Every step exited 0 on both sides, each of the five programs printed its PASS, no `VerifyError` line. The jars compared: the prelude's five, the one library's fourteen, the five programs' own and their native wrappers, and the classes that the five runs stamped (243 jars and wrapper classes, 25,608 classes). The negative control, one bit flipped in a copy of the head's `fortress.CompilerBuiltin.jar`:

    $ python3 -I explorations/coordinator/tools/byte-oracle/negctl.py <oracle>/head/prelude/bytecode_cache/fortress.CompilerBuiltin.jar <negctl>/b/fortress.CompilerBuiltin.jar
    flipped one bit in fortress/CompilerBuiltin$emptyJavaString.class
    $ python3 -I explorations/coordinator/tools/byte-oracle/jarcmp.py <negctl>/a <negctl>/b
    DIFFER fortress.CompilerBuiltin.jar: 305 entries (241 classes), 1 differ, 0 in one only
       differs: fortress/CompilerBuiltin$emptyJavaString.class
    TOTAL jars 1, entries 305, classes 241, jars differing 1

Steps 6 and 7 change class files by design, only where the base died: a tuple-typed imported variable's descriptor and a type's dispatch without a principal member at a tuple range; the oracle was not run again on them.

## 4. Where the fix belongs, and the precedent

- The pawn: `NamingCzar`, the compile-time front of the names (`explorations/coordinator/map/modules-and-phases.md`, B.11's naming row; the review's section 4.1, K2: "one function ... The four sets become one, or views of one"). The set is a class of `NamingCzar` because both `CodeGen` and `OverloadSet` reach it there; `OverloadSet` keeps its subsets map, which writes the subsets' code. Precedent: K1's one function in one class with every site calling it (`runtimeSystem/Flatten`).
- The prefix and the springboard: `NamingCzar`, beside `LIFTED_COERCION_PREFIX` and `makeLiftedCoercionName`, as the review's section 7 moves give them.
- The spread: the role, K1's precedent; the tree-side predicate beside `jvmTypeDesc(type, ifNone, role)`, since `Flatten` reads no syntax tree (fork X4).
- R-1556 and the result: the role of the position, K1's FIELD and RESULT.

Sites of the same defect in the files of the precedent: the review counts 16 pawn sites, and a grep of `mangleAwayFromOverload(` at the base gives 16 live calls and 2 commented out; at the head, 0. Of the prefix, 7 readers at the base, 0 left beside the predicate (`grep -rn 'startsWith(.*LIFTED_COERCION_PREFIX' ProjectFortress/src`: only `NamingCzar.java:1847`). K1's skeptic named 4 spread sites; 3 ask the role now, the element arm stays (above).

## 5. What the specification settles

No rule changes in steps 1 to 5. R-1556: a top-level variable is a value of its declared type wherever it is imported (`Specification/basic/variables.tex`, "Top-Level Variable Declarations"; `basic/components/source-code.tex`, "Import Statements"); walk prints PASS. The dispatch's result: each call runs the declaration that the rules choose (`basic/overloading.tex`, "Applicability to Dotted Method Calls"); walk prints PASS on both forms.

## 6. Programs run old against new

Each compiled on the prelude, `old-fortress.sh` for the base, the tree's `bin/fortress` with its own caches copy for the change; walk on the base.

| program | base, compiled | change, compiled | walk, base |
|---|---|---|---|
| `ResultA`: trait `Pairs` with `pick(x: ZZ32): (ZZ32, ZZ32)` and `pick(x: String): (ZZ32, ZZ32)`, `object P extends Pairs`, `P.pick(k)` | ClassFormatError, `Method "pick" in class ResultA$Pairs$DefaultTraitMethods has illegal signature "(Lfortress/AnyType$Any;)L…FZZ32;L…FZZ32;"` | PASS | PASS |
| `ResultB`: the same as functional methods `pick(self, x: …)`, `pick(q, k)` | ClassFormatError, `Method "pick?0" in class ResultB$Shape$DefaultTraitMethods has illegal signature …` | PASS | — |
| `ResultC`: top-level `pick` at `ZZ32` and `String` answering pairs, `g = pick`, `g(k)` | NoSuchMethodError, `…ResultC.\=pick{…}(fortress.AnyType$Any)` | the same | PASS |
| `ResultD`: `pick(x: ZZ32)` beside `pick(x: Any)`, pairs, `g = pick` | PASS | PASS | — |
| `ElemA`: trait `Holder` with `put(p: (ZZ32, ZZ32), s: String)` and `put(p: (ZZ32, ZZ32), n: ZZ32)`, `H.put(pr, s)`, `H.put(pr, n)` | PASS | PASS | — |
| `ElemB`: the same pair at top level, `g = put`, `g(pr, n)` | NoSuchMethodError | the same | — |
| `ElemD`: `put(p, x: ZZ32)` beside `put(p, x: Any)`, `g = put` | PASS | PASS | — |
| `ValueNoPrincipal`: `pick(x: ZZ32): ZZ32` beside `pick(x: String): ZZ32`, `g = pick`, `g(k)` | NoSuchMethodError, `'com.sun.fortress.compiler.runtimeValues.FZZ32 ValueNoPrincipal.\=pick{ValueNoPrincipal\,fss\!4\!1-27,ValueNoPrincipal\,fss\!5\!1-26}(fortress.AnyType$Any)'` | the same | PASS |

`ElemA`'s dispatch, `javap -c -p` of `ElemA$Holder$DefaultTraitMethods` on the base:

    public com.sun.fortress.compiler.runtimeValues.FZZ32 put(com.sun.fortress.compiler.runtimeValues.FZZ32, com.sun.fortress.compiler.runtimeValues.FZZ32, fortress.AnyType$Any);
         0: aload_1
         1: invokestatic  #42  // Method "\\=ConcreteTuple?…FZZ32,…FZZ32?".isA:(Ljava/lang/Object;)Z
         7: aload_2
         8: instanceof    #44  // class fortress/CompilerBuiltin$String

The reserved point "a program of the tracks whose result changes at step 6 or 7": none found. No api of `ProjectFortress/test_library/`, `Library/` or `ProjectFortress/LibraryBuiltin/` declares a top-level variable of a tuple type (`grep -n '^[a-zA-Z_][a-zA-Z0-9_]*: *(' test_library/*.fsi ../Library/*.fsi` prints nothing), and no program of `ProjectFortress/tests/` declares one name twice with a tuple result in a type (a grep of method headers ending `): (` with a non-empty tuple, per file, prints only `assert` calls). The suites below are the check over the rest.

## 7. The stages and the checker's timing

Both stages ran once, on 42c515b9a7 built (the last change of code), into `tmp/rung-compiled-overload-tag-once/`. Their before is the last landed gate's tables, `explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt` and `distance.txt`, and the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` (header only).

**The count.** `explorations/coordinator/tools/checker-count/run.sh tmp/rung-compiled-overload-tag-once/checker-count-postedit.txt tmp/rung-compiled-overload-tag-once/cc-post`: `#total 0`, `#locations 0`, `#crash none`, exit 0. `diff explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt tmp/rung-compiled-overload-tag-once/checker-count-postedit.txt` prints nothing.

**The distance.** The stock stage stops on this tree, before any check:

    $ explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post
    #shadow	STALE: a shadow edit no longer matches the tracked sources: AssertionError: compiler/codegen/CodeGen.java: anchor not found: Set<String> overloaded_names_and_sigs = new HashSet<; see .../dist-post/shadows.txt
    # distance: full output .../dist-post/run.txt, rc=not run; ...
    EXIT=1

Its shadow patch anchors on two lines of `CodeGen.generateTopLevelOverloads` that step 1 rewrote (`explorations/coordinator/tools/distance/shadow-patch.py:201-202`, `:216-217`). The brief forbids an edit of the tools, so the stage ran from a scratch copy of the tool whose two anchors are respelled to the tree's text and whose `run.sh` points `D=` at the copy (record.md, finding 8, gives the respelling; every other anchor matched):

    $ bash tmp/rung-compiled-overload-tag-once/distance-tool/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post
    #total	0
    #crash	none
    #shadow	every shadow edit matched the tracked sources
    EXIT=0
    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt
    DISTANCE SAME   0

`diff` of the two tables differs only in `#seconds` (187 against 229) and `#machine` (the load at start, 0.12 against 22.40). `dist-post/errors.tsv` holds its header alone, as the per-site list does: no site moved.

**The checker's timing** (P-148; `compiler.md`, "The checker's time"). The machine: nproc 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 167`, `cpu MHz: 2300.000`; booted 2026-12-19 06:20:08; openjdk 25.0.5.1; `FORTRESS_THREADS=1`. The same command for both, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`:

| run | tree | commit | load at start | real |
|---|---|---|---|---|
| base | /home/user/fortress-base42c | 47ec9dd496 | 0.00 | 1m35.784s |
| change | this tree | 42c515b9a7 | 2.93 | 1m29.528s |

The tables are equal: `diff count/base.txt checker-count-postedit.txt` prints nothing. The two `run.txt` files, each tree's path and scratch folder replaced by one word, are equal (34 lines each, `diff` prints nothing). The second pass: a JFR profile of the change's count run (a scratch copy of `run.sh` with `-XX:StartFlightRecording=…,settings=profile` on its java line; `jfr view hot-methods`) gives as its top frames `Walker.walkCases7$` 7.94 %, `ASTGenHelper$.scalaify` 6.67 %, `Walker.walkCases5` 4.42 %, `walkCases4` 3.50 %, `walkCases3` 3.14 %; of about 7,500 samples, 4 hold a frame of the changed code (`isLiftedCoercionName`, `isDeclaredName`, `numberUses`) anywhere in their stack. No gain there, so the pass changes nothing, and no `pass` run is made; `change`'s results stand. The checker's change is two calls of a predicate in place of a `startsWith`.

**The suites** (`tests-running.md`, "When to run a whole suite": the checker's Scala, walk's `Coercions.java` and `NodeUtil`, which both paths' phases call), once each on 42c515b9a7:

    $ ant testQuick
    [junit] Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 298.766 sec   (othercompiler)
    [junit] Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 309.702 sec    (library)
    [junit] Tests run: 1689, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 777.753 sec  (compiler)
    BUILD SUCCESSFUL
    Total time: 13 minutes 5 seconds
    $ ant testOneLibrary
    [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,034.357 sec
    BUILD SUCCESSFUL
    Total time: 17 minutes 18 seconds
    $ ant testSystem
    [junit] Tests run: 268, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 421.212 sec
    [junit] Tests run: 274, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 422.112 sec
    [junit] Tests run: 275, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 441.685 sec
    [junit] Tests run: 272, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 452.78 sec
    BUILD SUCCESSFUL
    Total time: 7 minutes 36 seconds

testSystem's four shards hold 1,089 tests. The suites run at four threads; the oracle's five programs ran at one.

**The team demos** (`tests-running.md`, "Outside the gate": walk's `Coercions.java` and `NodeUtil` are edited), once on 42c515b9a7, `bash tmp/run-demos.sh tmp/demos`:

    demos: 52 run, 52 reached their end
    EXIT=0

**The interpreter's suite on the compiled path** (step 10 of the brief): no list was written, and `suite-compiled/run.sh` was not run: no program of `ProjectFortress/tests/` that the list lacks can pass by this change (section 6, the reserved point; decision 11). The listed programs are the gate's step 7.

## 8. The drift check's places

After the change, searched in `ProjectFortress/src` (with `src-one`, the library and walk where the thing is a name):

- the pawn: `grep -rn 'mangleAwayFromOverload\|NON_OVERLOADED_TAG\|\\u2659' ProjectFortress/src ProjectFortress/src-one`: the tag's definition and `METHOD_SPECIALS`, the mangler's set of special characters (`runtimeSystem/Naming.java:1260-1263`), and `NamingCzar.ownName` (`NamingCzar.java:983`); no call of `mangleAwayFromOverload` (deleted). Every test of whether a dispatch takes a name is `OverloadNames.takes`, at the sites of section 1.
- the prefix: `grep -rn 'LIFTED_COERCION_PREFIX' ProjectFortress/src`: its definition (`NamingCzar.java:116`), the predicate (`:1847`), the writer `makeLiftedCoercionName` (`:1839`), walk's three spellings of a lifted coercion's name, `LIFTED_COERCION_PREFIX + target.getName()` (`interpreter/evaluator/values/Coercions.java:56`, `:123`, `:157`), walk's strip of the prefix (`:256`), and the JUnit test's two names (`compiler/desugarer/NumeralCoercionFoldJUTest.java:57`, `:67`). Walk's three spellings decide a lifted coercion's name from a type's name, copies of `makeLiftedCoercionName` over a `String` in members outside the section's (`Coercions.java:253`); the strip at `:256`, in the section's member `coercionTypes`, decides the type's name from a lifted coercion's name, which no other place decodes. Both are reported for the batch after, where one decoder beside `makeLiftedCoercionName` would serve them, the rung not widened (the skeptic's correction).
- the springboard: `grep -rn '"main"' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/runtimeSystem`: only `NamingCzar.java:124`.
- the spread: the role's predicate at the four sites; the element arm's condition (kept, above) and `forOpExpr`'s routing test (kept, above) are the two places that still read a lone tuple-shaped type by their own test.

## 8b. Competing declarations of the names added

`grep -rlw NAME ProjectFortress/src/com/sun/fortress ProjectFortress/tests ProjectFortress/*_tests ProjectFortress/test_library Library ProjectFortress/LibraryBuiltin` for each: `OverloadNames`, `ownName`, `takeNamesIn`, `ownGenericFunctionName`, `isLiftedCoercionName`, `SPRINGBOARD_NAME`, `SPRINGBOARD_DESC` and `ImportedTupleVariableCompiled` occur only in the rung's own files; `PairResults` only in its test; `spreadsTuple` is also the name of `Flatten.Role`'s field (`runtimeSystem/Flatten.java:49`), which the new method of `NamingCzar` reads, another class's member, no clash. The test's object, first named `Picker`, which five other tests' components declare (`tests/CoercionOverloadRungC.fss` among them), was renamed `PairPicker` before the test's failing run on the base was repeated (section 2).

## 9. Open rows that cite a file this rung edits

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each file edited prints 78 rows: NamingCzar.java R-320, R-339, R-365, R-845, R-995, R-1495; OverloadSet.java R-499, R-509, R-538, R-724, R-851, R-854, R-1086, R-1212, R-1228, R-1354, R-1437, R-1486, R-1554; CodeGen.java R-304, R-320, R-352, R-353, R-375, R-377, R-406, R-526, R-594, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1212, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1255, R-1257, R-1310, R-1344, R-1345, R-1389, R-1420, R-1422, R-1475, R-1556; FortressMethodAdapter.java R-368, R-1250; NodeUtil.java R-7, R-14, R-124, R-125, R-193; CoercionOracle.scala R-1131; OverloadingChecker.scala R-545, R-813, R-814, R-817, R-835, R-918, R-1096, R-1304, R-1438, R-1439, R-1543, R-1544; MainWrapper.java R-1560; BaseTask.java R-1471; Coercions.java none. Each but R-1556 stays: the rung fixes no row beyond its section's (fork X3; P-180), and none of them is a pawn's, a prefix's, a springboard's or a lone tuple's decision that the consolidations change; R-1556 closes with `compiler_tests/ImportedTupleVariableCompiled`. R-1420 and R-1421, the overloaded value's siblings, stay beside NEW-K2-1.

## 10. Sentences made false

The specification: none (`grep -rn '~1556' Specification --include=*.tex` prints nothing; no Appendix I entry names the code generator's pawn, prefix, springboard, a tuple spread or an imported variable's field).

FACTS (quoted in record.md with the words that make each true): F-556 ("…the code generator …, the checker … and walk … read the constant, and the compiled overloading check … takes a name with the prefix as a checked name too"); F-558 ("`MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`)"); F-557's limits ("Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:992-995`) holds none (read in the code).", which step 3 makes false: the method is deleted; the skeptic's correction); F-561's limits ("three lines keep PARAMETERS at a one-value position, `OverloadSet.getSignature` (`OverloadSet.java:687`, `:749` …) and `CodeGen.forVarRef`'s imported variable (… R-1556)" and "three older kinds of site decide the lone tuple parameter's spread by their own tests of the syntax tree and ask `Flatten` nothing: …").

The skill: `.claude/skills/fortress-repo/references/tests-writing.md:124`, "Example: `compiler_tests/XXXImportedTupleVariableCompiled.test` and `ImportedTupleVariableCompiledLink.test`." (the pair is promoted).

## 11. Points to report reached

- The pawn's function as made: `NamingCzar.ownName(String name, boolean pawn): String` and `NamingCzar.OverloadNames` (`take`, `takes`, `method`), `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:950-984`; the 16 sites, the four sets made one and each copy deleted: section 1, step 1.
- The predicate and the constant pair: `NamingCzar.isLiftedCoercionName(String): boolean` (`NamingCzar.java:1846`), `SPRINGBOARD_NAME`, `SPRINGBOARD_DESC` (`:124-125`); each reader before and after: section 1, step 2.
- Run 1's settled edits: section 1, step 3.
- Each lone-tuple site on the role, by role, before and after: section 1, step 4.
- The byte oracle's lines: section 3.
- R-1556's test, its expected failure echoed, and passing after; the one-value positions' programs: sections 2 and 6, and step 7 of section 1.
- The count's and the distance's tables and the checker's timing: section 7.
- The drift check's places: section 8.
- Each open row citing an edited file: section 9.
- The files edited, and the sentences of FACTS and of the skill made false: section 10 and record.md.
- Not on the list, of that kind: the distance stage's own shadow patch anchors on two lines of `CodeGen.generateTopLevelOverloads` that step 1 rewrote (section 7); the stock stage stops on this tree, `#shadow STALE`.

## 12. Decisions

1. **The one set keyed by a name at an instance, a string, per scope** (`NamingCzar.OverloadNames`). Ways not taken: keyed by the declaration object (`Functional` or `FnDecl`) and its static-type replacer, as the review's words "not a string" read: the definition sites hold a `FnDecl` and the call sites a `TaggedFunctionName`, so the key would need a map between the two kinds of node, and a name at an instance is what decides a JVM clash (two declarations at one descriptor clash whichever is the principal), so the answer could differ; one set for the whole component, with the scope in the key: the top level and a type are different scopes by the JVM (a class each), and the base kept them apart ("in the case of functional methods, both may be relevant", `CodeGen.java:267-269`).
2. **The one function spells the tag from a flag; the set's `takes` answers the flag** (`ownName(name, pawn)`), so the four sites that name an own method by construction (an object's body, the trait's second abstract method, the two forwarders whose caller asks for both names) pass `true` or their caller's flag. Way not taken: `ownName(name, set, key)` alone, which those sites cannot call without a fake set that takes every key.
3. **`OverloadSet` keeps its map of subsets**, read only to write the subsets' code (`generateAnOverloadDefinition`, `forwardToPrincipal`, `for_RewriteFnOverloadDecl`); its keys stay a second record of the names. Way not taken: the map's keys removed in favour of the set, which would change how the subsets are found and the order they are written in.
4. **The tree-side spread predicate in `NamingCzar`, beside `jvmTypeDesc(type, ifNone, role)`**. Ways not taken: a method of `Flatten`, which reads no syntax tree (fork X4); comparing each site's descriptor through `Flatten.tupleParameter`, which computes a declaration's descriptor again at each site (K1's decision 7's way not taken).
5. **The element arm and `forOpExpr`'s routing test kept** (reported as not small): moving them through the role changes the dispatch of a lone `()` or varargs parameter, an answer that no role gives (K1's skeptic). Way not taken: a new role for them.
6. **FIELD for the imported variable**, the role of its position, whose form at every type is the declaring component's `internalToDesc` of CLASS. Way not taken: `internalToDesc(jvmTypeDesc(ty, CLASS))` spelled as `addTopLevelVarBinding` spells it, the same answer by two calls.
7. **RESULT at the instance `getSignature`, PARAMETERS kept at the static one and at both joined-domain signatures**: only the first showed a defect in a program (section 6). Way not taken: all four changed by the design's rule that a one-value position never spreads (K1.worker.1), which the brief bars where no program shows a defect.
8. **The new case in its family's file** (`OverloadedMethodTupleParameterCompiled`, fork X18), its comment line widened to a pair result. Way not taken: a new file.
9. **NEW-K2-1 filed as a row with no test**, under fork X18 (a case that a defect still breaks waits for its fixing rung; its family's home, `compiler_tests/OverloadedFnValue`, is a passing file). Way not taken: an `XXX` file beside the home.
10. **The distance stage run from a scratch copy of its tool with its two anchors respelled** (section 7), since the brief forbids an edit of `explorations/coordinator/tools/`. Ways not taken: no distance stage (the brief asks for one); `CodeGen`'s old lines kept for the tool's sake.
11. **No list for the interpreter's suite on the compiled path** (step 10 of the brief): no program of `ProjectFortress/tests/` imports a tuple variable or overloads a type's method with a tuple result (section 6), so none that the list lacks can pass by this change.
12. **The second pass of the checker's timing changes nothing**: the profile shows no frame of the changed code among its top methods (section 7).

## 13. Defects, each with its home

- R-1556 (an imported tuple variable dies at class load): home 1, repaired, `compiler_tests/ImportedTupleVariableCompiled` (promoted).
- NEW-K2-2 (a type's dispatch without a principal member at a tuple result dies at class load, `ClassFormatError`): home 1, repaired, `compiler_tests/OverloadedMethodTupleParameterCompiled`; the gather files and closes the row.
- NEW-K2-1 (an overloaded function without a principal member, used as a value and called, dies with `NoSuchMethodError`; walk runs it): deferred, settled by the specification (`basic/functions.tex`, "Function Applications"), home 2 by the skill, filed as a row with no test under fork X18 (decision 9); its program and output are in the row's notes.
- A type's dispatch without a principal member over a joined tuple parameter among several is written with the pair spread in its descriptor and a body that reads the pair whole (`ElemA`, section 6): read in the class file; no run shows a wrong outcome, since no call reaches it. No row.
- The distance stage's shadow anchors (section 7): a tool of the record, not a defect of the tree; the respelling is the coordinator's (record.md).
