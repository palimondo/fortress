# Climb batch 40, rung F: the code generator's function values, generic functional methods and closure-table order

- problem: C5's walls 1 and 5 compiled on the one library, R-448 at `each(signum, a)` and R-1402 at `Blocks`'s product, `explorations/compile-ladder/plan-40/probes/recheck/notes.md:15`, `:19`; R-996's closure-table order at the curator's word, `explorations/reviews/batch-39d-review.md:158`
- spec: `Specification/basic/functions.tex:227` (an overloaded function's value has its arrow types; a call runs the most specific applicable declaration); `Specification/basic/traits.tex:607`, `:616` (a functional method, self anywhere, as a top-level function); R-996 none: `grep -rn 'identity hash\|class file' Specification/basic` prints nothing
- precedent: naming an api's member by its own class and the cover's declaration above a covered one, `CodeGen.forwardToMember` and `apiDeclarationAbove` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:10109`, `:2321`); a generic type's functional method as a template over the type's static parameters, `functionalMethodOfGenericTraitObjectWrapper` (`CodeGen.java:4651`) and forFunctionalRef's "Trait static args, followed by method static args" (`CodeGen.java:5152` at 206b7614a0); one written order, `inWrittenOrder` (`CodeGen.java:1109`) and `ARM_ORDER` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:394`)
- deviation: a value that no arrow type receives is the overloaded function at the one number of arguments that all its declarations take, and declarations of several numbers are refused with a message, where the specification's value holds every arrow (`CodeGen.java:5183`, NEW-F-1); a covered api declaration's closure is the declaration above's, at its own arrow type, cast to the receiving one (`CodeGen.java:5149`); the receiver's static arguments are prepended only where the call's own are fewer than the schema's, the team's `sargs.size() == 0` hack kept (`CodeGen.java:5315`); the closure tables sort by name, line and column, without the file name that `ARM_ORDER` reads last, since one component is one file (`CodeGen.java:1327`)
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `Specification/appendices/changes.tex` (each at `a874948ac`)

## 0. Two launches worked this rung

An earlier launch of this role ran from 12:31 to 12:48 UTC and was stopped in a build (`tmp/.../build2.txt`, no `EXIT=` line, the javac step cut off); it committed nothing and left uncommitted: `XXXOverloadedFnValue` renamed to `OverloadedFnValue` with its new program, `OneLibraryRunOverloadedFunctionArgument`, `GenericObjectFunctionalMethodCompiled`, `ClosureTableOrderJUTest`, and an R-448 edit of `CodeGen.java` and `OverloadSet.java`. Its whole logs are its three failing runs on the base's code, each ended before its first build of an edit (12:45:15): R-448's at 12:38:18, R-996's and R-1402's at 12:41:58 and 12:43:21 (section 2). This launch ran none of them again, verified its edit, extended it (section 1), built from a clean `ant compileAll` (the cut-off build had left `ProjectFortress/build` without its stamp and the caches deleted), and did the rest. Both launches' transcripts hold the runs; the earlier one is `agent-ad42f08ec081d33ea` in this run's directory.

## 1. What changed and why

Three rows of the code generator, each in `compiler/codegen/CodeGen.java`, each its own commit, test first.

**R-448, an overloaded function as a value** (`0204aa5198`). `forFnRef` chose an overloaded name's signature by `paramCount`, which only an application sets; a value has -1, so `OverloadSet.getRange` skipped every arrow and `join` read an empty list (base stack: `OverloadSet.join(OverloadSet.java:692)` < `getRange(:824)` < `getSignature(:724)` < `CodeGen.resolveMethodAndSignature(:2334)` < `forFnRef(:5097)` < `evalArg`). Inside a call of one argument the count was 1, the compile passed, and the closure's class was named at the intersection type: 'Unable to read serialized data for AbstractIntersection??'. Now (fork F1):
- where an arrow type receives the reference, `forFnRef` takes the most specific declaration without static parameters whose domain holds the receiving domain (`declarationReceivedAt`, `CodeGen.java:5109`), finds that member in the overload declaration that the rewriter wrote with each member's api (`declarationAt`, `:5149`), and names its closure by the member's own class and name, as a direct call names it; where the api's cover drops the member, the uncovered declaration above it, at its own arrow type (`DeclaredValue`, `:5130`). The plain method at a member's signature is the member, or the dispatch among it and the declarations below it, so a value received at `Any -> ZZ32` still runs `hh(x: ZZ32)` on a `ZZ32`;
- the receiving type is recorded as each argument is compiled (`receiveAt`, `:5076`, called in `forExprsSerial`, `evalArg`, the tuple argument loop and both halves of `genParallelExprs`, a forked argument carrying it into its task through the copy constructor, `:453`; the task's result, typed at the argument's intersection type, which no class names, died 'Unable to read serialized data for Intersection??' until the skeptic's fix `ed0427786b` typed it at the parameter's arrow);
- where none receives it (`f = hh`, or a parameter of type `Any`), the value is the overloaded function at the number of arguments that all its declarations take, its arrow the joined one (`OverloadSet.getArrow`, `OverloadSet.java:737`), and a call through a variable that holds it casts it to the arrow that the call chose (`CodeGen.java:9998`); declarations of several numbers, a generic one or a varargs one, are refused, 'Can't compile an overloaded function as a value that no arrow type receives yet' (`overloadedValueArity`, `:5183`; NEW-F-1), also at a variable's declared arrow type, which is not read (`p: String -> () = println`). Held in a top-level variable or in a local that a function expression captures, such a value dies at run time, 'Unable to read serialized data for Intersection??' (NEW-F-2); returned at a declared arrow type, it dies where its result is called, 'IncompatibleClassChangeError' (NEW-F-3) (the skeptic's runs, `SKEPTIC.md`).

**R-1402, a generic object's own generic functional method; R-564 and R-565 with it** (`79a7ac53aa`). `functionalMethodWrapper` wrote the method's top-level closure class as a template over the method's own static parameters alone, while its schema, which names the class, lists the type's and then the method's (`schemaSP=[nat p, nat r, nat e]`, traced at `juxtaposition`'s call, `tmp/` trace); a call named it `⟦4⟧` and the loader left `p` and `r` in the class, so the field or method that the call asked for at `Bx⟦2,3⟧` was missing. Now the template is over the type's static parameters followed by the method's (`CodeGen.java:4400`), and `forFunctionalRef` and `forFnRef`'s generic branch both prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `:5315`; `templateStaticArgs`, `:5332`; called at `:5227` and `:5350`). `glue(a, b)` was compiled by `forFnRef`'s generic branch (a closure read, hence 'NoSuchFieldError'), `a b` by `forFunctionalRef` ('NoSuchMethodError'). The same naming cures R-564 (a trait's generic functional method inherited by an object) and R-565 (an override in a generic subtrait, whose wrapper now differs from the supertrait's by the type's parameters in its name, so no 'duplicate entry'). R-594 (self second, a plain trait) still dies (section 7).

**R-996, a component class's closure-table order** (`5627679dd2`). The loop over `topLevelOverloads`' sets, whose order follows the `Functional`s' identity hashes, now takes `tabledInWrittenOrder` (`CodeGen.java:1327`): by name, then the declaration's line and column, a stable sort that reads no identity hash and no absolute path, as run 4's `inWrittenOrder` and `ARM_ORDER` do. Each field keeps its name, `Naming.cacheTableName` of the declaration's unambiguous name.

**Specification** (`eba83f35d2`): Appendix I's sentence on a reference to a covered function as a value (section 6).

**Suite list** (`9d92222677`): three programs of `tests/` now pass compiled (section 5).

## 2. The failing runs and the passing runs

R-448. The earlier launch, before any edit of code, echoed `Expected failure: OverloadedFnValue's link test red, the compile stopping with 'IndexOutOfBoundsException' at OverloadSet.join (f = hh), and its run test red; OneLibraryRunOverloadedFunctionArgument's compile test red with 'IndexOutOfBoundsException' at OverloadSet.join, its run red.` and ran `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r448base ProjectFortress/compiler_tests OverloadedFnValue.test` (and `FORTRESS_LIBRARY=one ... r448base1 ProjectFortress/one_library_tests OneLibraryRunOverloadedFunctionArgument.test`), 2026-12-10T12:38:18Z:

    . link ProjectFortress/compiler_tests/OverloadedFnValue 
     UNEXPECTED exception 
    java.lang.IndexOutOfBoundsException: Index 0 out of bounds for length 0
    Tests run: 2,  Failures: 2,  Errors: 0
    . compile ProjectFortress/one_library_tests/OneLibraryRunOverloadedFunctionArgument ... java.lang.IndexOutOfBoundsException: Index 0 out of bounds for length 0

This launch added to `OverloadedFnValue` the case of R-448's note, the reference inside a call of one argument (`k: ZZ32 = twice(app(hh, z))`), whose base run alone dies 'Unable to read serialized data for AbstractIntersection??' (`old-fortress.sh ... compile OneArgFnValue2.fss` exit 0, `run`: 'java.lang.Error: Unable to read serialized data for AbstractIntersection??, recommend you delete the Fortress bytecode cache and relink'), and ran the test on the old code: `Expected failure: on the old code, OverloadedFnValue's link case red with 'IndexOutOfBoundsException: Index 0 out of bounds for length 0' (the compile of f = hh), and its run case red, 'Could not load OverloadedFnValue'`, `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <tree>/tmp/.../old-caches junit <tree>/ProjectFortress/compiler_tests/OverloadedFnValue.test`, 12:54:43Z:

    . link .../ProjectFortress/compiler_tests/OverloadedFnValue 
     UNEXPECTED exception 
    java.lang.IndexOutOfBoundsException: Index 0 out of bounds for length 0
    Tests run: 2,  Failures: 2,  Errors: 0

and the new library case: `Expected failure: on the old code, OneLibraryRunLibraryFunctionValue's compile case red with 'IndexOutOfBoundsException: Index 0 out of bounds for length 0', and its run case red, 'Could not load'`, `FORTRESS_LIBRARY=one old-fortress.sh ... junit .../one_library_tests/OneLibraryRunLibraryFunctionValue.test`, 13:05:53Z: `. compile ... UNEXPECTED exception`, `java.lang.IndexOutOfBoundsException: Index 0 out of bounds for length 0`, `Tests run: 2,  Failures: 2,  Errors: 0`.

R-996. The earlier launch echoed `Expected failure: on the base's code, ClosureTableOrderJUTest run by hand fails its 5 tests under the default identity hashes, each printing the draw's order of table lines in place of the ascending list; under -XX:hashCode=0 it fails them with another draw's order.` and ran the test class, compiled alone ahead of the base's build, by `java [-XX:+UnlockExperimentalVMOptions -XX:hashCode=0] ... junit.textui.TestRunner com.sun.fortress.compiler.codegen.ClosureTableOrderJUTest`, 12:41:58Z. The order each draw wrote, the declarations' lines (h1 at 9 to 13, h2 at 14 to 18, h3 at 19 to 23, h4 at 24 to 28):

    default:   but was:<[10, 12, 11, 13, 9, 18, 16, 15, 17, 14, 21, 22, 20, 19, 23, 27, 28, 26, 24, 25]>
    hashCode=0: but was:<[11, 12, 10, 13, 9, 16, 14, 17, 18, 15, 23, 21, 20, 19, 22, 24, 25, 26, 28, 27]>
    Tests run: 5,  Failures: 5,  Errors: 0   (each mode)

R-1402. The earlier launch echoed `Expected failure: GenericObjectFunctionalMethodCompiled's link test green, its run test red, the run dying with 'NoSuchFieldError' at glue(a, b), the closure's class named at Bx's p and r unfilled.`; its first run, 12:41:58Z, failed another way, the parse of `\[` in the assertions' strings ('Invalid string literal content: \'), settled by rewording the messages, and its run at 12:43:21Z (`junit.sh r1402base2 ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test`):

    . link ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled  OK (time = 4854ms)
    Caused by: java.lang.NoSuchFieldError: Class GenericObjectFunctionalMethodCompiled?$glue?4??$\=?Arrow?Tuple?GenericObjectFunctionalMethodCompiled\%Bx?p,r?,...
    Tests run: 2,  Failures: 1,  Errors: 0

R-564 and R-565, promoted, on the old code: `Expected failure: on the old code, GenericTraitGenericFunctionalMethodLink green (the link passes), GenericTraitGenericFunctionalMethod's run red with 'NoSuchFieldError'; GenericTraitFunctionalMethodOverride's link red with 'duplicate entry', and its run red`, `old-fortress.sh ... junit .../GenericTraitGenericFunctionalMethodLink.test .../GenericTraitGenericFunctionalMethod.test .../GenericTraitFunctionalMethodOverride.test`, 13:13:56Z:

    java.lang.RuntimeException: java.util.zip.ZipException: duplicate entry: GenericTraitFunctionalMethodOverride?$gen???$\=?Arrow?Tuple?GenericTraitFunctionalMethodOverride\%Gen?E?,E,Arrow?E,R??,R?.class
    Caused by: java.lang.NoSuchFieldError: Class GenericTraitGenericFunctionalMethod?$\=gen?fortress\|CompilerBuiltin\%String??$\=?Arrow?Tuple?...Gen?E?,E,Arrow?E,R??,R? does not have member field ...
    Tests run: 5,  Failures: 3,  Errors: 0

The passing runs, after the last change of code (`5627679dd2`), `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/compiler_tests OverloadedFnValue.test GenericObjectFunctionalMethodCompiled.test GenericTraitGenericFunctionalMethodLink.test GenericTraitGenericFunctionalMethod.test GenericTraitFunctionalMethodOverride.test GenericFunctionalMethodSelfSecondLink.test XXXGenericFunctionalMethodSelfSecond.test` (13:24:30Z) printed `OK (11 tests)`, each run `PASS` and `XXXGenericFunctionalMethodSelfSecond` 'Saw expected failure'; `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh finalone ProjectFortress/one_library_tests OneLibraryRunOverloadedFunctionArgument.test OneLibraryRunLibraryFunctionValue.test` printed `OK (4 tests)`. R-996: `ant testOnly -DtestPattern=ClosureTableOrderJUTest`, `[junit] Tests run: 5, Failures: 0, Errors: 0`, and by hand on the build under each mode `OK (5 tests)`. The expected failure added, `XXXOverloadedFnValueArities`, `OK Saw expected exception` as it is and `Saw wrong failure. compile` with `f` bound through a lambda for one run (`junit.sh xxx1`, `xxx2`, `xxx3`).

## 3. Where the fix belongs, and the precedents

The feature table places a function's value and a functional method's call in the code generator (`explorations/coordinator/map/spec-to-implementation.md`); the walls are code-generator walls of C5 (problem line), the checker typing both programs. R-448: the overload rewriter leaves the reference one name for the set and writes a `_RewriteFnOverloadDecl` that lists each member with its api (`compiler/OverloadRewriter.java:71-92`); a direct call names an api's member through `coveredApiCallTarget`, a dispatch arm through `AmongApis`' call targets, a lone member of its count through `forwardToMember`, a generic one at the cover through `coveredApiGenericCallTarget`: four sites of the file name a member by its class and the cover's declaration above, and the value is now the fifth. R-1402: one site prepended the type's static arguments, `forFunctionalRef`'s, only where the call gave none; `forFnRef`'s generic branch, the other place that names a generic template from a reference, prepended none; both now do, through one helper. R-996: run 4's precedents ordered two of R-996's sites (`ARM_ORDER`, `inWrittenOrder`); two sites stay in the file, the bridges within a name and a generic function class's locals (`reviews/batch-39d-review.md:159-160`), run 2's D's.

The ways the language and the tree offered, with the choices, are in section 8.

## 4. What the specification settles

`basic/functions.tex:227-235`: an overloaded function's type has one arrow type per declaration, and a call runs the declaration of the most specific arrow applicable to the argument. So a value received at an arrow type `D -> R` behaves as the overloaded function on every argument of type `D`: the most specific declaration whose domain holds `D`, with run-time dispatch to the declarations below it, is that function on `D`, which the plain method at its signature is. Where nothing fixes a domain, the value is the whole function; its arrows of several numbers of arguments have no one JVM arrow today (NEW-F-1, settled by the same passage). `basic/traits.tex:607-622`: a functional method is a top-level function, so its instance at a call is the receiver's instance of its type's static parameters with its own. Nothing in the specification orders a class file's members (R-996 is silent).

## 5. Programs run old against new, the C5 compile, the compiled suite

Each under `timeout -k 5 120`, the old code by `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <tree>/tmp/rung-compiled-generic-functional/old-caches[-one]`:
- `OneArgFnValue.fss` (`println(app(hh, z))`): old, compile exit 0, run 'Unable to read serialized data for AbstractIntersection??'; new (`quick` copy of the edit): prints `1` and `2`.
- `LibFnValue.fss` (the library's `println` at `String -> ()`, `match` at `(String, String) -> Boolean`), `FORTRESS_LIBRARY=one`: old, compile 'IndexOutOfBoundsException: Index 0 out of bounds for length 0'; new: 'printed through println passed as a value', 'match true'. An intermediate edit that named the member by the reference's original name alone compiled and died 'NoSuchMethodError: ... LibFnValue.println(fortress.FortressLibrary$String)', the find that made `declarationAt`.
- `ArityFnValue.fss` (`f = gg`, two numbers of arguments): walk 'f(5) 1', 'f(5, 6) 2'; old, compile 'IndexOutOfBoundsException'; new, both libraries, 'Can't compile an overloaded function as a value that no arrow type receives yet' (NEW-F-1).

C5 on the final tree, run 1's other rungs' walls standing: `cd explorations/run-c5/fable/lib && FORTRESS_LIBRARY=one ../../../../bin/fortress compile ArrayAlgebra.fss`, 13:25:04Z, **exit 0**, no output; the source is unchanged (`signum⟦nat r, nat c⟧(a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧ = each(signum, a)`, `lib/ArrayAlgebra.fss:27`), which on the base compiles only with R-448's lambda (problem line).

The interpreter's suite on the compiled path: of the 135 programs of `tests/` that the gate's list does not hold and that the count of 2026-11-24 stopped at code generation, link or run, four hold a generic functional method of a generic type or a name of several declarations passed bare (a grep of their sources); `explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-list.tsv - tmp/.../suite tmp/.../suite-out` under both libraries:

    tests/GenericFunctionalMethodWalk.fss	prelude	listed	PASS
    tests/GenericFunctionalMethodWalk.fss	one	listed	PASS
    tests/GenericTraitGenericFunctionalMethodWalk.fss	one	listed	PASS
    tests/overloadTest6.fss	one	listed	PASS
    tests/VectorMatrixCastsWalk.fss	one	listed	FAIL	run exit 1: java.lang.NoSuchMethodError   (FZZ32.zero(), not this rung's)

The three passing programs are added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`. `overloadTest6` under the prelude stops at the prelude's varargs wall, `VectorMatrixCastsWalk` at 'NoSuchMethodError: ... FZZ32.zero()' (one) and 32 errors (prelude): neither is reached by this rung, and neither is listed.

## 6. Sentences of the specification

`Specification/appendices/changes.tex:5024-5025`, before: "A reference to such a function as a value does not name the declaration above it either (row~448)." After (`:5018-5021`, as the skeptic narrowed it, `c51768a1e5`): "A reference to such a function as a value, passed where a call's parameter of arrow type receives it, names the declaration above it too, and casts it to the parameter's type; before 10~December 2026 such a reference crashed the code generator (row~448).", moved out of the entry's departures, where a sentence on the refusal of a value that no call's parameter receives now stands (`:5028-5031`, row NEW-F-1); `one_library_tests/OneLibraryRunLibraryFunctionValue` shows it for `println` at `String -> ()` (its `String` declaration is covered: an intermediate edit refused it as covered). `grep -rn '~448\|~1402\|~996\|~564\b\|~594\b\|~565\b' Specification --include=*.tex` printed that line alone on the base; it prints the new line alone now. No other sentence is made false: the specification says nothing of R-1402, R-564, R-565 or R-996.

## 7. Rows run once after R-1402: R-564, R-565, R-594

R-564 (`XXXGenericTraitGenericFunctionalMethod`) and R-565 (`XXXGenericTraitFunctionalMethodOverride`) pass and are promoted (section 2). R-594 (`XXXGenericFunctionalMethodSelfSecond`, a plain trait's method with self second) still links and dies, `Caused by: java.lang.NoSuchMethodError: 'java.lang.Object XXXGenericFunctionalMethodSelfSecond$Shape.\=tag?1??Arrow?fortress\|CompilerBuiltin\%Object,fortress\|AnyType\%Any?(long, java.lang.String)'` (the final run, section 2); its trait has no static parameters, so R-1402's naming is not its cause. It stays open, its expected failure green; record.md gives its line with the fact.

## 8. Decisions

1. **R-448's choice of a declaration: by the receiving arrow type's domain** (fork F1's default). Ways not taken: the overloaded function at the receiving arity, its dispatch at the joined signature, cast to the receiving arrow (a set with a generic member, as C5's `signum` beside a generic `signum`, whose dispatch the code generator writes split, 'Temporarily, do not generate code for generic overloads', `CodeGen.java:10209`; not tried); a lambda at each site (R-448's workaround, which P-180 drops). Evidence: `basic/functions.tex:227`; C5's form, `OneLibraryRunOverloadedFunctionArgument`.
2. **The member named by its own class and the cover's declaration above it**, from the rewriter's overload declaration, matched by JVM signature. Ways not taken: the reference's api (none: the name is the set's, `println{FortressLibrary...}`, and its overloadings are emptied by code generation, a debug print of `getNewOverloadings()` gave `[]`); a forwarder at the member's signature in the calling component (the rewriter's set writes its subset methods there without asking what is written, a second write would duplicate). Evidence: the intermediate run's 'NoSuchMethodError: ... LibFnValue.println(fortress.FortressLibrary$String)'.
3. **No receiving arrow type: the overloaded function at one number of arguments, else a named refusal** (NEW-F-1). Ways not taken: the crash as before; an intersection of arrows as one closure (no such JVM class; not small). Evidence: `ArityFnValue`.
4. **The forked argument carries the receiving type** (`genParallelExprs`, the copy constructor). Way not taken: leave a forked reference to the no-receiver path, which refuses a generic member. Evidence: the code (`delegate` compiles a task's argument in a new `CodeGen`); no run reaches a forked function value, so only reading shows it.
5. **R-1402: a template over the type's static parameters followed by the method's**, the order of the schema (`schemaSP=[nat p, nat r, nat e]`) and of `forFunctionalRef`'s existing prepend. Ways not taken: a call that names the class with the receiver's types written into the arrow (the loader finds a template by its stem with its parameters, so it would find none); the method's own parameters first (against the schema). Fork F1.
6. **Prepend only where the call's static arguments are fewer than the schema's**; a call with as many keeps them, the team's "doubled parameters" case, and a mismatch is a `sayWhat`, not the team's `throw new Error("Interesting case found")`. Way not taken: prepend wherever the receiver is generic (doubles the arguments the team saw doubled).
7. **R-564 and R-565 promoted and closed by R-1402's naming**; R-594 left (section 7). Brief, step 2 and 3.
8. **R-996's order: name, line, column** (fork D1's rule). Ways not taken: the table name's string (it holds the absolute path and orders line 10 before 9); `ARM_ORDER`'s keys (the parameter types and the file name, which one component does not need). Evidence: `ClosureTableOrderJUTest` under both hash modes.
9. **R-448's test extended** with the reference inside a call of one argument, since the brief asks the test to assert R-448's note; rerun on the old code (section 2). A new test for the library's functions, `OneLibraryRunLibraryFunctionValue`, since the first form of the edit passed the brief's tests and died on a library function: a case of the same row, so its test, not a row.
10. **Stages: none** (the rung's section: "F and R run neither"), though `CodeGen.java` and `OverloadSet.java` are not among the paths that step 7 names blind; the files are listed for STAGE_BLIND below.

## 9. Points to report

- Each row's fix by file and member: R-448, `CodeGen.forFnRef`, `declarationReceivedAt`, `declarationAt`, `DeclaredValue`, `overloadedValueArity`, `receiveAt` and its five call sites, the copy constructor, `generateHigherOrderCall`'s caller at `:9998`; `OverloadSet.getArrow`. R-1402 (and R-564, R-565): `CodeGen.functionalMethodWrapper`, `receiverOfTemplate`, `schemaStaticParamCount`, `templateStaticArgs`, `forFunctionalRef`, `forFnRef`'s generic branch. R-996: `CodeGen.tabledInWrittenOrder` and the table loop (`:2948`).
- Tests failing on the base and passing after (section 2). Promoted: `XXXOverloadedFnValue` to `OverloadedFnValue`; `XXXGenericTraitGenericFunctionalMethod` to `GenericTraitGenericFunctionalMethod` (with `GenericTraitGenericFunctionalMethodLink`); `XXXGenericTraitFunctionalMethodOverride` to `GenericTraitFunctionalMethodOverride`. New: `GenericObjectFunctionalMethodCompiled`, `OneLibraryRunOverloadedFunctionArgument`, `OneLibraryRunLibraryFunctionValue`, `ClosureTableOrderJUTest`, and the expected failure `XXXOverloadedFnValueArities`.
- Rows not small: none of the section's; R-594 not cured by R-1402's naming (section 7), its line in record.md.
- R-996 on the base under each hash mode, each draw's order (section 2); its order given one, name then line then column.
- The sentence of the specification made false, before and after (section 6).
- Open rows that cite an edited file beyond the section's (P-180, fork X3), section 10.
- Files edited (STAGE_BLIND): `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ClosureTableOrderJUTest.java`, `Specification/appendices/changes.tex`, the tests of section 9, `explorations/compile-ladder/gate/suite-compiled.tsv`. None beyond those the section names (the suite list by step 10; the expected-failure test by the home of NEW-F-1); no file under `Library/`.
- Reserved point reached: three programs of the interpreter's suite change their compiled verdict to PASS under the one library (section 5), each added to the gate's list. No model line.

## 10. Open rows that cite the edited files (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`: `CodeGen.java` 38 rows, `OverloadSet.java` 10, `changes.tex` 7 (the list in `tmp/`, by row). The section's rows: R-448, R-565, R-594, R-996 (and R-564, R-1402, which cite no file). Each other row stays because fork X3 has the rung fix no row beyond its section's, and none is reached by this rung's members:
- other rungs' rows in this batch: R-1300 (R's trace, run 2's D), R-1353, R-1357, R-1389 (run 2's D), R-1377 and R-1241 (`changes.tex`; Y's and the specification's);
- code-generator walls of other constructs, each its own feature and none small: R-304, R-1203, R-1204 (local functions), R-375 (object expressions), R-1245 (array literals), R-353 (`tryatomic`), R-701 (contracts), R-1255 (`widens`), R-1106, R-1230 (overrides with static parameters), R-1088, R-1217, R-1218, R-1219, R-1251 (type assumptions), R-964, R-1067, R-1070 (`typecase`), R-1001, R-1055, R-1344, R-1345 (locals, tuple objects, top-level variables), R-526 (`try` operands), R-377 (native wrappers), R-1086, R-1228 (varargs), R-724 (a generic functional method beside a plain one), R-320 (an api of another name), R-995 (two names of a hand-written type);
- dispatch and overloading rows whose question is the checker's or open: R-1257, R-1310, R-509, R-538, R-537, R-1212, R-499, R-851 and R-854 (CONTESTED), R-446, R-406, R-352, R-1404, R-893.
R-724 is the nearest: by its row, its program, a generic functional method beside a plain one, stops at a cast in `OverloadSet$ForTraitOrObject.getFunctionToCall`, not at the closure's name, and its expected failure, `compiler_tests/XXXGenericFunctionalMethodBesidePlain`, stays green in this tree's `ant testQuick` (section 11).

## 11. Whole tracks

The edit is in the code generator, so its own tests answer for it (`tests-running.md`); the brief's step 6 asks `ant testQuick` and `ant testOneLibrary` once on the final code, `5627679dd2` (the later commits change no code).

`ant testQuick` (13:31 to 13:42 UTC, the build "Caches ... kept"):

    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 135.327 sec     (library)
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 204.224 sec    (othercompiler)
    [junit] Tests run: 2077, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 647.912 sec   (compiler)
    BUILD SUCCESSFUL
    Total time: 10 minutes 52 seconds

`ant testOneLibrary` (13:42 to 13:47 UTC):

    [junit] Tests run: 171, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 310.919 sec
    BUILD SUCCESSFUL
    Total time: 5 minutes 12 seconds

So no program of the compiled tracks changed its verdict besides this rung's tests: every remaining expected failure stays green (R-594's and R-724's among them), and no plain test turned red. Neither the count stage nor the distance stage ran: the rung's section has F run neither ("The stages. None: your edits are in the code generator."), and no edit is in the checker.

## 12. Defects and their homes

- R-448, R-1402, R-564, R-565, R-996's closure-table order: home 1, repaired, each by its plain gated test (section 9).
- An overloaded function of several numbers of arguments as a value that no arrow type receives: home 2, `compiler_tests/XXXOverloadedFnValueArities` and NEW-F-1, settled by `basic/functions.tex`, "Function Applications" (walk runs it).
- R-594: home 2 as it stands (its expected failure, open), with a fact added.
- The skeptic's (`SKEPTIC.md`): a forked argument that is an overloaded function as a value, home 1 (`OverloadedFnValue`, `ed0427786b`); a captured or top-level variable that holds one, home 2, `compiler_tests/XXXOverloadedFnValueCaptured` (NEW-F-2); one returned at a declared arrow type, home 2, `compiler_tests/XXXOverloadedFnValueReturned` (NEW-F-3); under walk, a generic object's generic functional method called with its own static argument written, home 2, `tests/XXXGenericObjectFunctionalMethodStaticArgWalk.fss` (NEW-F-4).
- R-996's two other orders: the row, open (its new line in record.md).
- 'NoSuchMethodError: ... FZZ32.zero()' of `tests/VectorMatrixCastsWalk.fss` under the one library: met in the suite run, not this rung's files and not traced; reported here only ("no run of this rung traces it").

## 13. FACTS made false

- F-444: "Not handled: ...; a reference to a function as a value (R-448); ..." is false: a reference received at an arrow type names its member, or the cover's declaration above a covered one (`OneLibraryRunLibraryFunctionValue`).
- F-354: "the order in which the code generator writes a component class's closure-table fields, some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996); a dispatch method's tests and a trait's forwarders take one order" is false for the closure tables, which take one order (`ClosureTableOrderJUTest`).
- F-399, F-455, F-232: nothing made false (R-594 still dies; the bridge's tie and the remaining orders stand).
