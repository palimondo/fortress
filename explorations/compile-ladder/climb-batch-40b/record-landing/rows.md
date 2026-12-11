<!-- The record-landing workflow's evidence of the gap ledger: each row that 0f595ad34..9f5ddbc47 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 62, 286, 290, 291, 307, 343, 918, 1002, 1092, 1202, 1264, 1337, 1354, 1369, 1389, 1390, 1425, 1427, 1430
- closed as FIXED: 996, 1300, 1353, 1357, 1361, 1372, 1373, 1374, 1376, 1378, 1379, 1380, 1381, 1382, 1384, 1385, 1386, 1391, 1392, 1396, 1399, 1400, 1404, 1405, 1410, 1411, 1412, 1413, 1415, 1416, 1417, 1423, 1424, 1426, 1428, 1429, 1431, 1433
- rewritten: 1063, 1212, 1360, 1366, 1367, 1375, 1393, 1394, 1395
- opened: 1434, 1435, 1436, 1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445, 1446, 1447, 1448, 1449, 1450, 1451, 1452, 1453, 1454, 1455, 1456, 1457, 1458, 1459, 1460

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 62, noted

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: typesetter (tools).
- Claim: Fortify typesets `x_h[t]` as `x_{\mathrm{h}}_{t}`, which LaTeX refuses with `! Double subscript`
- Reproducer: none
- Notes now: Workaround: rename to `xh`, or bind the row first. Probe `explorations/gap-ledger-probes/g14.fss` and its output `g14.tex` (run `latex` on the fragment), in the parent of `e879b6a44`. Also after a name that ends in a digit: `g0[i]` gives `g_0_{i}` (`explorations/run-c4/src/MicroGptFlatQuick.fss:49`); the microGPT walk-through sets `g_0[i]` (`OVERRIDES` in `explorations/microgpt-walk/notation.py`). That line is now `explorations/run-c4/src/MicroGptFlatQuick.fss:50`.
- The notes gained: That line is now `explorations/run-c4/src/MicroGptFlatQuick.fss:50`.

## Row 286, noted

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a **template that writes the host's caret drops its right operand silently**: `<[ (1.0 (l)) ^ (r) ]>` expands to `1.0 (l)` with no diagnostic, so `apl⦇ 10*10 ⦈` is `10.0` and `apl⦇ 2*3 ⦈` is `2.0`
- Reproducer: none
- Notes now: In the template translator; `^` is also the exponent and postfix-operator character (R-133, R-144, R-158). To reproduce, write the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:238` as `<[ (1.0 (l)) ^ (r) ]>` and run `explorations/apl/mg/MicroGptApl.fss`. The causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit (step 1 `3.3659665281147144` against the golden `3.365966947584851`). Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:40`, `b^e`), as line 238 does. Checks, in the parent of `1ee3b0bc5`: `explorations/apl/mg/checks/model_run.out.1` (the caret), `explorations/apl/mg/checks/model_run.out` (through `pow`). full text: history, R-286
- The notes gained: `explorations/apl/mg/AplMgSyntax.fsi:238` as `<[ (1.0 (l)) ^ (r) ]>` and run `explorations/apl/mg/MicroGptApl.fss`. The causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit (step 1 `3.3659665281147144` against the golden `3.365966947584851`). Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:40`, `b^e`), as line 238; they lost: `explorations/apl/mg/AplMgSyntax.fsi:234` as `<[ (1.0 (l)) ^ (r) ]>` and run `explorations/apl/mg/MicroGptApl.fss`. The causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit (step 1 `3.3659665281147144` against the golden `3.365966947584851`). Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:37`, `b^e`), as line 234

## Row 290, noted (changed after the landing)

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a template's expansion arrives unparenthesized unless the template text writes the parentheses, so under `fortress compile` `println(m⦇ … ⦈)` is `Argument to function must be parenthesized.` for every template that does not wrap itself
- Reproducer: none
- Notes now: siblings: R-1441. `<[ 42 ]>`, `<[ (a) ]>` and `<[ (a) + (a) ]>` fail; `<[ ((a) + (a)) ]>` compiles; bound to a variable, `x: ZZ32 = m1⦇ ⦈`, an unwrapped one compiles; `println((m1⦇ ⦈))` fails. The checker's error is `scala_src/typechecker/impls/Operators.scala:243` (at c124c6b65), against the grammar api's line 1 (R-213). Walk misses it. Workaround: every template wraps itself. Only behind R-289's shims. Probe `explorations/perf-probes/grammar-compile/shim/MatrixC.fsi`, in the parent of fc89ee7a5. The gap case is R-1441's; with its patch, `<[ (a) ]>` at `println(parp⦇ k ⦈)` and `<[ 42 ]>` at `println((bare⦇ ⦈))` still fail (plan-41/probes/apl-compiled, section 3). full text: history, R-290
- The notes gained: siblings: R-1441. `<[ 42 ]>`, `<[ (a) ]>` and `<[ (a) + (a) ]>` fail; `<[ ((a) + (a)) ]>` compiles; bound to a variable, `x: ZZ32 = m1⦇ ⦈`, an unwrapped one compiles; `println((m1⦇ ⦈))` fails. The checker's error is `scala_src/typechecker/impls/Operators.scala:243` (at c124c6b65), against the grammar api's line 1 (R-213). Walk misses it. Workaround: every template wraps itself. Only behind R-289's shims. Probe `explorations/perf-probes/grammar-compile/shim/MatrixC.fsi`, in the parent of fc89ee7a5. The gap case is R-1441's; with its patch, `<[ (a) ]>` at `println(parp⦇ k ⦈)` and `<[ 42 ]>` at `println((bare⦇ ⦈))` still fail (plan-41/probes/apl-compiled, section 3).; they lost: `<[ 42 ]>`, `<[ (a) ]>` and `<[ (a) + (a) ]>` fail; `<[ ((a) + (a)) ]>` compiles and prints `42`; bound to a variable (`x: ZZ32 = m1⦇ ⦈`) the unwrapped template compiles; parentheses at the use site, `println((m1⦇ ⦈))`, do not help. Where the expansion loses `isParenthesized` is not located; the checker raises the error at `scala_src/typechecker/impls/Operators.scala:243` (at c124c6b65), agains...

## Row 291, noted (changed after the landing)

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, a template naming a function of the using component crashes the post-typecheck assertion: the type checker has no rules for template ASTs
- Reproducer: none
- Notes now: `ClassCastException: scala.runtime.BoxedUnit cannot be cast to AbstractNode` from `STypesUtil.scala:2150` (c124c6b65) ← `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:264` ← `:126` ← `TypeCheckPhase.java:43`: a `<[ … ]>` body still holds `OutAfterTypeChecking` nodes. `scala_src/typechecker/` has no `TemplateGap` or `_SyntaxTransformation` case. No import fixes it. It runs on walk; R-270 and R-282 hold under walk only. Probe `explorations/perf-probes/grammar-compile/shim/G_dblp.fsi`, in the parent of fc89ee7a5. Under FORTRESS_LIBRARY=one, plan-41/probes/apl-compiled/r1063.patch compiles and runs it (that folder's REPORT.md, section 2). full text: history, R-291
- The notes gained: Under FORTRESS_LIBRARY=one, plan-41/probes/apl-compiled/r1063.patch compiles and runs it (that folder's REPORT.md, section 2).

## Row 307, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: **the compiled checker refuses by name to infer a `bool`, `dim` or `unit` static parameter**
- Reproducer: `ProjectFortress/compiler_tests/XXXNatBoolChecker.test`
- Notes now: siblings: R-761, R-763, R-764. `makeInferenceArg` throws '… bool static parameter b is not supported by the type checker.' (`STypesUtil.scala:585-606` at `63e420a33`) at the declaration's parameter, not the call, hiding the component's other errors; `nat` and `int` ones are inferred. So it refuses `pick(x: Shape)` beside `pick[\bool b\](x: BoolBox[\b\])` (probe at `2ac58ab65c`). Walk unifies a `bool` one (`tests/GenericArmBoolWalk.fss`). A size that `reflect` makes at run time runs compiled, read back, dispatched on or opened at a call (`tests/NatReflectTest.fss`, `compiler_tests/NatOpenRun`). full text: history, R-307
- The notes gained: unifies a `bool` one (`tests/GenericArmBoolWalk.fss`).; they lost: does not unify a `bool` one.

## Row 343, noted (changed after the landing)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: **under walk, a top-level variable exported through an api is undefined when the implicitly imported library declares its name too** (`shared`), and neither path reports the static error of two declarations of one name in one namespace
- Reproducer: none
- Notes now: Walk: `undefined variable [shared]`, against the library's function `shared` (`Library/FortressLibrary.fsi:45`). `BuildApiEnvironment.forVarDecl` (`interpreter/evaluator/BuildApiEnvironment.java:118-140`) binds it only where `getValueRaw` finds a value (`:135`). Compiled under `FORTRESS_LIBRARY=one` too: `compiler_tests/ExportVarRungX`, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`), at e795b7e487 (plan-41/probes/prelude-harvest, section 3.2); the prelude has no `shared`. The static error belongs in the checker. Workaround: a free name. Probes `explorations/compile-ladder/rung-export-var/probes/skeptic/SkKw*.fss`, in the parent of `ab067d9b6`. full text: history, R-343
- The notes gained: the library's function `shared` (`Library/FortressLibrary.fsi:45`). `BuildApiEnvironment.forVarDecl` (`interpreter/evaluator/BuildApiEnvironment.java:118-140`) binds it only where `getValueRaw` finds a value (`:135`). Compiled under `FORTRESS_LIBRARY=one` too: `compiler_tests/ExportVarRungX`, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`), at e795b7e487 (plan-41/probes/prelude-harvest, section 3.2); the prelude has no `shared`. The static error belongs in the checker. Workaround: a free name.; they lost: `shared[\T extends Any\](x:T):T` at `Library/FortressLibrary.fsi:45`. `BuildApiEnvironment.forVarDecl` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildApiEnvironment.java:118-140`) binds the name only when `getValueRaw(sname)` answers a value, else adds it to `api.unresolvedExports` (`:135`); `putValueRaw` (`:132`) copies the value. The compiled prelude has no `shared`; the st...

## Row 918, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker over the one library judges a program's own operator against the library's by the No Duplicates Rule only, so it accepts pairs that the Meet Rule refuses: a trait's functional `+` beside the array-and-number `+`, and a top-level `+` over unsized arrays beside `AdditiveGroup`'s
- Reproducer: `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`
- Notes now: siblings: R-1427. `checkOverloading` applies the No Duplicates Rule alone against the implicit library (`OverloadingChecker.scala:296-301` at d8df33331). Inside one component the checker refuses both shapes, 'Invalid overloading of PLUS' for the trait's case and 'Invalid overloading of OTIMES' for a group-trait copy beside a top-level `OTIMES` over two arrays; both pass against the library. Walk refuses the trait's case at load (the reproducer) and loads the top-level case (R-1427). The compiled half waits for the switch-over. Neither C4's vocabulary nor `FlatArrays2` declares an operator over two arrays without sizes now (`explorations/run-c4/src/FlatArrays.fsi:15-21`).
- The notes gained: Neither C4's vocabulary nor `FlatArrays2` declares an operator over two arrays without sizes now (`explorations/run-c4/src/FlatArrays.fsi:15-21`).; they lost: The repair refuses C4's own `×` (`explorations/run-c4/src/FlatArrays.fss:25`) until C4's arrays carry sizes (decision D, the curator's to decide).

## Row 996, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: two compiles of one source by one build can write some classes' bridge methods and a generic function class's local slots in different orders, since …
- Claim at the base: two compiles of one source by one build can write some classes' bridge methods and a generic function class's local slots in different orders, since the code generator meets them in an order that the JVM's identity hashes set
- Reproducer: none
- Notes now: fixed `9c7b8e514`; its tests are the unit tests NarrowingBridgeOrderJUTest, DispatchInferenceOrderJUTest and GenericFinderOrderJUTest (ProjectFortress/src/com/sun/fortress/compiler/codegen/), outside the test folders, OK under the default identity hashes and under -XX:hashCode=0 on the merged code; full text: history, R-996
- The notes gained: fixed `9c7b8e514`; its tests are the unit tests NarrowingBridgeOrderJUTest, DispatchInferenceOrderJUTest and GenericFinderOrderJUTest (ProjectFortress/src/com/sun/fortress/compiler/codegen/), outside the test folders, OK under the default identity hashes and under -XX:hashCode=0 on the merged code; full text: history, R-996; they lost: siblings: R-430, R-990. A dispatch method's tests, a trait's forwarders and a component's closure tables take one order (the three `*OrderJUTest`s); two declarations of one name, line and column keep the sets' order (`CodeGen.java:1321` at eaf3b4ebc5), which only an orphaned functional method cloned from another file's trait for an `opr` parameter (`:570-603`) could give: read, not run. Sites a...

## Row 1002, noted

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: typesetter (tools).
- Claim: Fortify sets the static parameters of a postfix operator declaration inside the exponent: `opr (m: Matrix[\RR64,r,c\])^T[\nat r, nat c\]` gives `^{T\llbracket\KWD{nat} r, \KWD{nat} c\rrbracket}`
- Reproducer: explorations/run-c4/src/FlatArrays.fss
- Notes now: siblings: R-63, R-64. Lines 47 and 48 of the reproducer; R-64's form has no static parameters. Run `emacs -batch FILE -l Fortify/fortify.el -l explorations/microgpt-walk/fragments.el -f walk-file` on a copy of the file named FILE.tic and read FILE.tex. Workaround: the walk-through's build moves the parameters out of the exponent (`OVERRIDES` in `explorations/microgpt-walk/notation.py`).
- The notes gained: 47 and 48; they lost: 50 and 51

## Row 1063, rewritten (status, reproducer, notes) (changed after the landing)

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-BOUNDED at the base, NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: under `FORTRESS_LIBRARY=one`, a program that imports a grammar api whose template binds an `Id` gap as a function's parameter, as `fn i => b` for `i:Id`, crashes the compiled checker on the api: 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'
- Reproducer: `explorations/compile-ladder/plan-41/probes/apl-compiled/tests/GrammarApiTemplatesUse.fss`
- Notes now: siblings: R-288, R-291, R-1202. Its compile, rc=1, at e795b7e487; walk prints PASS. Three of the checker's walks of an api enter its `GrammarDecl`, where the disambiguator stops (`ExprDisambiguator.scala:321`): `TypeWellFormedChecker.walk` and its `parameterTypeSpans` finder (`TypeWellFormedChecker.scala:475`, `:61`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The generated `Walker` has no case for a template gap: a `TemplateGapId` matches `SId` and is rebuilt from its null `apiName` (`FortressAst.scala:643`), at f3a61e53ab. A fix that skips `GrammarDecl` in the three: `explorations/compile-ladder/plan-41/probes/apl-compiled/r1063.patch`.
- The notes gained: R-288, R-291, R-1202. Its compile, rc=1, at e795b7e487; walk prints PASS. Three of the checker's walks of an api enter its `GrammarDecl`, where the disambiguator stops (`ExprDisambiguator.scala:321`): `TypeWellFormedChecker.walk` and its `parameterTypeSpans` finder (`TypeWellFormedChecker.scala:475`, `:61`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The generated `Walker` has no case for a template gap: a `TemplateGapId` matches `SId` and is rebuilt from its null `apiName` (`FortressAst.scala:643`), at f3a61e53ab. A fix that skips `GrammarDecl` in the three: `explorations/compile-ladder/plan-41/probes/apl-compiled/r1063.patch`.; they lost: R-288. The api imports `FortressAst.{...}` and `FortressSyntax.{...}` and declares `grammar Over extends {Expression, Identifier}` with `Expr \|:= over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>`; the program `run(): () = println("PASS")` imports it. `FORTRESS_LIBRARY=one bin/fortress compile` of it: that message, rc=1, from `SId$.apply` under `TypeWellFormedChecker.check` (`Ty...

## Row 1092, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-BOUNDED. Class: implementation gap (library).
- Claim: the one library's `RR32` declares no `exp`, `log` or trigonometric function, where `RR64` declares `sin` to `exp`, so by reading `exp(r)` for an `RR32` `r` converts the argument to `RR64` and answers an `RR64`, on both paths
- Reproducer: none
- Notes now: `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:41-81` (`RR32`, with `SQRT`) against `Library/FortressLibrary.fsi:366-374` (`RR64`'s `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2`, `log`, `exp`), at `a62e1e30e6`; read, not run: the conversion is `RR64`'s `coerce(x: RR32)`. It blocks a `float` softmax and loss in the flat program (`MicroGptFlat.fss:23`, `:56`; `FlatArrays.fss:31-32`). P-27's plainest case: a form that the library has for one number type and lacks for another. Since the flat program's arrays carry sizes, its softmax and loss are at `explorations/run-c4/src/MicroGptFlat.fss:25`, `:54`.
- The notes gained: Since the flat program's arrays carry sizes, its softmax and loss are at `explorations/run-c4/src/MicroGptFlat.fss:25`, `:54`.

## Row 1202, noted (changed after the landing)

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, a typed lambda written in a template is `Unbound type: ZZ32`: the type checker has no rules for template ASTs, and a template's type is never disambiguated
- Reproducer: none
- Notes now: siblings: R-291. `Unbound type` is `TypeWellFormedChecker.scala:252` (c124c6b65), a template's type the disambiguator never entered. `scala_src/typechecker/` has no `TemplateGap` or `_SyntaxTransformation` case. No import fixes it. It runs on walk; R-285 holds under walk only. Probes `explorations/perf-probes/grammar-compile/shim/G_lamp.fsi` and `G_app.fsi`, in the parent of fc89ee7a5. Under FORTRESS_LIBRARY=one 'Unbound type: ZZ32' stands at e795b7e487, on the api; plan-41/probes/apl-compiled/r1063.patch, which skips a GrammarDecl in the checker's walks of an api, compiles and runs the template (that folder's REPORT.md, section 2).
- The notes gained: Under FORTRESS_LIBRARY=one 'Unbound type: ZZ32' stands at e795b7e487, on the api; plan-41/probes/apl-compiled/r1063.patch, which skips a GrammarDecl in the checker's walks of an api, compiles and runs the template (that folder's REPORT.md, section 2).

## Row 1212, rewritten (reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two generic declarations of one name whose type parameters share a name and have different bounds stop code generation on a duplicate jar entry for the arms' arrow class: `name[\T extends Shape\](x: T)` beside `name[\T extends Round\](x: T)`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericBoundsSharedNameCompiled.test`
- Notes now: siblings: R-537. 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`compiler/codegen/CodeGen.java`, `nonCollidingClosureName`) and at the arm (`compiler/OverloadSet.java`, `generateCall`). With the second parameter renamed `U` the compile passes and the run dies as R-537's does, so this row's fix alone runs neither call. The checker accepts the set, also with the bounds as `where` conditions (`compiler_tests/WhereBoundOverloadCompiled`).
- The notes gained: 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`compiler/codegen/CodeGen.java`, `nonCollidingClosureName`) and at the arm (`compiler/OverloadSet.java`, `generateCall`). With the second parameter renamed `U` the compile passes and the run dies as R-537's does, so this row's fix alone runs neither call. The checker accepts the set, also with the bounds as `where` conditions (`compiler_tests/WhereBoundOverloadCompiled`).; they lost: `bin/fortress compile GenBoundedFix.fss`, rc=1: 'java.util.zip.ZipException: duplicate entry: GenBoundedFix?$name????$\=?Arrow?T,...' (`reviews/overload-static-params-ways.md` §2.2, §2.3; probe `explorations/reviews/overload-static-params-ways/probes/GenBoundedFix.fss`, from 55ee35080, deleted by 84aef6a4f). With the second parameter renamed `U` the compile passes and the run dies (R-537). The...

## Row 1264, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check accepts a component's trait that overloads an exported member with a member its api does not export, which the text forbids: a trait `Shape` declaring `area(self, tag: String)` beside its api's `area(self, scale: ZZ32)` compiles
- Reproducer: none
- Notes now: siblings: R-1263, R-816. `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:919-945` at 921b98d2b6). Refusing there each component method that matches no api member and has an api method's name refuses the compiler's prelude, in a scratch build: `TotalComparison`'s `opr CMP(self, other: Unordered)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1490`) beside its api's `opr CMP(self, other: TotalComparison)`, so `CompilerBuiltin` no longer compiles. Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile` exits 0.
- The notes gained: `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:919-945` at 921b98d2b6). Refusing there each component method that matches no api member and has an api method's name refuses the compiler's prelude, in a scratch build: `TotalComparison`'s `opr CMP(self, other: Unordered)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1490`) beside its api's `opr CMP(self, other: TotalComparison)`, so `CompilerBuiltin` no longer compiles. Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile` exits 0.; they lost: The text: a satisfying trait "may contain method and field declarations not exported by the API but these might not be overloaded with method or field declarations provided by ... any declarations exported by the API" (`source-code.tex:442-447`). `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.s...

## Row 1300, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic dispatch that reads the static argument of an object extending a generic trait at a tuple or arrow type dies in the …
- Claim at the base: on the compiled path a generic dispatch that reads the static argument of an object extending a generic trait at a tuple or arrow type dies in the object's RTTI, 'IllegalMonitorStateException' in its `lazyInit`: `probe(h, p)` for `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)`
- Reproducer: `ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled.test`
- Notes now: fixed `9c7b8e514`; full text: history, R-1300
- The notes gained: fixed `9c7b8e514`; full text: history, R-1300; they lost: siblings: R-1158, R-1426. The first error: `CodeGen.generateTupleTypeReference` and `generateArrowTypeReference` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7586`, `:7605` at 79dc0a5472) name the factory's class `Tuple*2`, not `Tuple*2$RTTIc` (`Naming.stemClassToRTTIclass`, as `MethodInstantiater.rttiReference` writes it), so `instantiateTupleRTTI` dies, 'StringIndexOut...

## Row 1337, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a generic object whose generic method writes arithmetic on the method's own size in its declared type stops when the object is made: 'IntExpr m evaluated to m (instead of IntNat)' for `rep[\nat m\](x: Vector[\ZZ32,m\]): Vector[\ZZ32,m k\]` in `Box[\nat k\]`
- Reproducer: explorations/compile-ladder/plan-39/probes/static-hyperparameters/ShpMethodSize.fss
- Notes now: siblings: R-767. `FunctionClosure.finishInitializing` evaluated the method's return type before its own static parameters were bound, and `EvalType` refused the symbolic `m` (`interpreter/evaluator/EvalType.java:444`, at 690f0eaa69). Since 8ef1a94401, R-1361's fix, `EvalType.forIntBinaryOp` makes a symbolic size of `m k` and the probe prints PASS under walk; the row stays open for a walk test. The checker accepts the program and it runs compiled.
- The notes gained: `FunctionClosure.finishInitializing` evaluated the method's return type before its own static parameters were bound, and `EvalType` refused the symbolic `m` (`interpreter/evaluator/EvalType.java:444`, at 690f0eaa69). Since 8ef1a94401, R-1361's fix, `EvalType.forIntBinaryOp` makes a symbolic size of `m k` and the probe prints PASS under walk; the row stays open for a walk test. The checker accepts the program and it runs compiled.; they lost: `Constructor.accumulateEnvMethods` makes each generic method's closure for the new object (`GenericMethod.newClosure`), and `FunctionClosure.finishInitializing` evaluates its return type there, before the method's own static parameters are bound; `EvalType.forIntArg` evaluates `m k` and `longify` refuses the symbolic `m` (`interpreter/evaluator/EvalType.java:444`, at 690f0eaa69). Also `2 m`. Th...

## Row 1353, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a dispatch method's generic arm whose member's one parameter is a pair dies at its call, 'ClassCastException' to the …
- Claim at the base: on the compiled path a dispatch method's generic arm whose member's one parameter is a pair dies at its call, 'ClassCastException' to the one-parameter `AbstractArrow⟦Object,Object⟧`: `g[\T extends Object\](p: (T, T))` beside `g(x: Any)` at `p: Any = (1, 2)`; walk runs the generic declaration
- Reproducer: `ProjectFortress/compiler_tests/DispatchGenericTupleArm.test`
- Notes now: fixed `9c7b8e514`; full text: history, R-1353
- The notes gained: fixed `9c7b8e514`; full text: history, R-1353; they lost: siblings: R-1054, R-832, R-509. The arm instantiates the declaration (`RTHelpers.loadClosureClass`) and casts its closure to the arrow of `f.getParameters().size()` parameters, one (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1862-1864` at 44676da5ae), where the closure, below `AbstractArrow⟦Tuple⟦T,T⟧,String⟧`, takes the pair's elements, `apply(T, T)` (javap). The same wher...

## Row 1354, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the inherited arm, 'IndexOutOfBoundsException' in the class loader: `Sm[\ZZ32\].distribute(Sm[\ZZ32\])`, `Red`'s `distribute[\K\]` beside `Sm`'s `distribute(r: Mx[\T\])`; walk gives `none`
- Reproducer: ProjectFortress/compiler_tests/XXXInheritedGenericBesidePlainMethod.test
- Notes now: siblings: R-495, R-21. The arm takes the inherited declaration at `Sm`'s one parameter where `Red` has two, `Sm` extending `Red[\T, T\]`, at three sites of `compiler/OverloadSet.java`: the closure table's owner (`generateClosureTableOwner`), `Red⟦T⟧$DefaultTraitMethods`, 'Index 1 out of bounds for length 1'; with it named at the self type's `Red[\T, T\]` (a trial, reverted, not committed), the template named at the instance's arrow, `Red⟦T,K⟧` for `Red⟦R,K⟧`, 'Unable to read serialized data'; and the RTTIs passed, `Sm`'s `T` for `R` and `L`. Linked by `InheritedGenericBesidePlainMethodLink.test`.
- The notes gained: arm takes the inherited declaration at `Sm`'s one parameter where `Red` has two, `Sm` extending `Red[\T, T\]`, at three sites of `compiler/OverloadSet.java`: the closure table's owner (`generateClosureTableOwner`), `Red⟦T⟧$DefaultTraitMethods`, 'Index 1 out of bounds for length 1'; with it named at the self type's `Red[\T, T\]` (a trial, reverted, not committed), the template named at the instance's arrow, `Red⟦T,K⟧` for `Red⟦R,K⟧`, 'Unable to read serialized data'; and the RTTIs passed, `Sm`'s `T` for `R` and `L`.; they lost: dispatch's inherited arm reads its closure table from `Red⟦T⟧$DefaultTraitMethods`, which the method dispatch's `generateClosureTableOwner` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2796` at 79dc0a5472) names at the receiver's static parameters, `Sm`'s `T`, where `Red` takes two, `Sm` extending `Red[\T, T\]`: the loader maps [R, L] onto [FZZ32], 'Index 1 out of bounds for...

## Row 1357, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a `String` read through `Indexed[\Char,ZZ32\]` dies at `indices`, 'AbstractMethodError: Receiver class …
- Claim at the base: compiled against the one library, a `String` read through `Indexed[\Char,ZZ32\]` dies at `indices`, 'AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit ... Generator⟦ZZ32⟧ indices()': the payload object's class lacks its traits' classes' bridges
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunStringIndicesThroughIndexed.test`
- Notes now: fixed `9c7b8e514`; full text: history, R-1357
- The notes gained: fixed `9c7b8e514`; full text: history, R-1357; they lost: siblings: R-1263. `FlatString` (`Library/FlatString.fss:32`) is an object over the payload class `FJavaString`, so its class extends no trait's class: it lacks `String`'s class's bridge `Generator⟦ZZ32⟧ indices()` to `String`'s `getter indices(): CompactFullRange[\ZZ32\]` (`Library/FortressLibrary.fsi:2598`), and the object passes (`compiler/codegen/CodeGen.java`, `narrowingBridges`, `laterSupe...

## Row 1360, rewritten (reproducer, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk runs a getter invoked with `()`: `t.g()` for `getter g(): Boolean` declared in a trait `T` answers the getter's value, where the specification invokes a getter only with the field access syntax and the compiled checker refuses the call, 'No such method T.g.'
- Reproducer: ProjectFortress/tests/XXXGetterCalledWithParensRefusedWalk.fss
- Notes now: Walk cannot tell the two forms apart: the getter and setter desugaring, which walk runs too (`Shell.java:1288`), drops the `getter` modifier (`compiler/desugarer/DesugaringVisitor.java:604`) and rewrites `t.g` as a call with a void argument (`:494-498`), so walk's tree after the phases holds `t.g` and `t.g()` as the same call, the argument's span apart. The repair reaches that shared phase. The form let `FileSupport.fss` call `eof()` and `ready()` at ten sites that walk ran and the checker refused; R-633 fixed three such library sites.
- The notes gained: cannot tell the two forms apart: the getter and setter desugaring, which walk runs too (`Shell.java:1288`), drops the `getter` modifier (`compiler/desugarer/DesugaringVisitor.java:604`) and rewrites `t.g` as a call with a void argument (`:494-498`), so walk's tree after the phases holds `t.g` and `t.g()` as the same call, the argument's span apart. The repair reaches that shared phase. The form let `FileSupport.fss` call `eof()` and `ready()` at ten sites that walk ran and the checker refused; R-633 fixed three such library sites.; they lost: prints 'field access: true' and 'with parentheses: true'; `FORTRESS_LIBRARY=one fortress compile` refuses line 15. The form let `FileSupport.fss` call `eof()` and `ready()` at ten sites that walk ran and the checker refused (18 of its 24 errors); R-633 fixed three such library sites. A rule settles it: a gated `XXX` walk test.

## Row 1361, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a function declared for a generic object and for the trait it extends is refused at load where the extends clause writes arithmetic on the …
- Claim at the base: under walk, a function declared for a generic object and for the trait it extends is refused at load where the extends clause writes arithmetic on the object's sizes: 'IntExpr p evaluated to p (instead of IntNat)' for `Blocks[\nat p, nat r\]() extends Sized[\p r\]` with `kind` for both
- Reproducer: `ProjectFortress/tests/ExtendsClauseSizeArithWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1361
- The notes gained: fixed `6c678da92`; full text: history, R-1361; they lost: siblings: R-1337, R-767. `kind[\nat n\](x: Sized[\n\])` beside `kind[\nat p, nat r\](x: Blocks[\p,r\])`; the message names the `p` of the extends clause (`FableExtendsSize.fss:14:45-46`); `interpreter/evaluator/EvalType.java:444` raises it, as for R-1337. Reproduced at ed7fe1a9a3. Without the two declarations the object loads and `Blocks[\2,3\]().size()` is 6. The checker accepts the component;...

## Row 1366, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id', comparing a declaration whose type has an `opr` static parameter: `pick[\opr ODOT\](x: OpBox[\ODOT\])` beside `pick(x: Shape)`, or an object `OpBox[\opr ODOT\]` with a trait's method
- Claim at the base: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id' (`SNodeUtil.alphaRenameTypeSchema`), comparing a declaration whose type has an `opr` static parameter: `pick[\opr ODOT\](x: OpBox[\ODOT\])` beside `pick(x: Shape)`, or an object `OpBox[\opr ODOT\]` with a trait's method
- Reproducer: ProjectFortress/compiler_tests/XXXOprArmDispatch.test
- Notes now: siblings: R-366, R-1157. Four sites read the parameter's name as an `Id`: `SNodeUtil.alphaRenameTypeSchema` (`scala_src/useful/SNodeUtil.scala:197`) and the inference variables of `TypeSchemaAnalyzer` (`scala_src/types/TypeSchemaAnalyzer.scala:353`, `:375`, `:497`), at 921b98d2b6. With the first renamed as an operator name and the others skipping it, in a scratch build, the checker refuses the valid pair by the Return Type Rule: 'the return type of [\opr ODOT\]OpBox[\ODOT\]->OpBox[\ODOT\] ... should be a subtype of the return type of Shape->Shape'. Walk runs both forms, its dispatch apart (R-1367).
- The notes gained: Four sites read the parameter's name as an `Id`: `SNodeUtil.alphaRenameTypeSchema` (`scala_src/useful/SNodeUtil.scala:197`) and the inference variables of `TypeSchemaAnalyzer` (`scala_src/types/TypeSchemaAnalyzer.scala:353`, `:375`, `:497`), at 921b98d2b6. With the first renamed as an operator name and the others skipping it, in a scratch build, the checker refuses the valid pair by the Return Type Rule: 'the return type of [\opr ODOT\]OpBox[\ODOT\]->OpBox[\ODOT\] ... should be a subtype of the return type of Shape->Shape'. Walk runs both forms, its dispatch apart (R-1367).; they lost: Stack: `SNodeUtil.scala:197`, `TypeSchemaAnalyzer.subtypeEDInner` (`:167`), `OverloadingOracle.lteq` (`:71`), at `ac5c0f3140`. `object Op[\opr ODOT\]() end` (`compiler_tests/OprParamOnlyObjectCompiled`) compiles. Walk runs both forms, its dispatch apart (R-1367). So a dispatch arm whose return type names an `opr` static parameter is not reached compiled.

## Row 1367, rewritten (claim, reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call dispatched over a plain declaration and one generic in an `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Claim at the base: under walk, a call dispatched over a plain declaration and one generic in a `bool` or `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/tests/XXXGenericArmOprWalk.fss
- Notes now: siblings: R-761, R-1157. The `bool` half is fixed (`tests/GenericArmBoolWalk.fss`). The generic arm is no candidate: inference unifies an instance's static arguments without its `opr` ones (`interpreter/evaluator/types/FTraitOrObject.java:300`, `getTypeParams()`), `FTypeOpr.unifyStaticArg` is unimplemented, and with both repaired in a trial an instance still declares `x: OpBox[\ODOT\]`, since `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:323-325`) makes the operator of the written name and reads no binding: 'got arg OpBox[\+\] of type OpBox[\+\]'. The checker crashes on it (R-1366).
- The notes gained: The `bool` half is fixed (`tests/GenericArmBoolWalk.fss`). The generic arm is no candidate: inference unifies an instance's static arguments without its `opr` ones (`interpreter/evaluator/types/FTraitOrObject.java:300`, `getTypeParams()`), `FTypeOpr.unifyStaticArg` is unimplemented, and with both repaired in a trial an instance still declares `x: OpBox[\ODOT\]`, since `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:323-325`) makes the operator of the written name and reads no binding: 'got arg OpBox[\+\] of type OpBox[\+\]'. The checker crashes on it; they lost: Walk's inference does not unify a `bool` or `opr` static argument, so the generic arm is no candidate: `onlyB(BoolBox[\true\]())` for `onlyB[\bool b\](x: BoolBox[\b\])` alone stops, 'Cannot unify BoolBox[\true\] … with BoolBox[\b\]'. `FTraitOrObject.unifyNonVarGeneric` (`interpreter/evaluator/types/FTraitOrObject.java:303-310` at 229ff3c188) unifies a type and a `nat` argument only; `FTypeOpr.u...

## Row 1369, noted

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a value that a call returns at a size the call opens dies at a later use: `w = filled(reflect(n))`, `filled[\nat k\](v: N[\k\]): Vector[\RR64,k\]`, then `\|w\|` 'ClassCastException … to ReadableArray1⟦FRR64,0,n#1⟧' and `w[0] := 2.5` 'IncompatibleClassChangeError'; walk runs
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryRunOpenedSizeResult.test
- Notes now: siblings: R-1173, R-751. The call runs and its answer is cast to its nearest supertype naming no opened size (`CodeGen.openedSizeCall`), but the checker types `w` at `Vector[\RR64,n#1\]`, and each later call site names `w`'s class at that size: the receiver's cast and owner, a functional method's parameter cast; carrying `w` at a supertype reaches each site and a declaration it does not hold, as `ReadableArray1`'s `\|self\|` (read in the code). Linked by `OneLibraryRunOpenedSizeResultLink.test`. Workaround: return the value at a type that names no size, as C4's `view` does.
- The notes gained: The call runs and its answer is cast to its nearest supertype naming no opened size (`CodeGen.openedSizeCall`), but the checker types `w` at `Vector[\RR64,n#1\]`, and each later call site names `w`'s class at that size: the receiver's cast and owner, a functional method's parameter cast; carrying `w` at a supertype reaches each site and a declaration it does not hold, as `ReadableArray1`'s `\|self\|` (read in the code).; they lost: R-1173's fix instantiates the call when it runs and casts its answer to its nearest supertype naming no opened size (`CodeGen.openedSizeCall`, `supertypeNamingNoOpenedSize`, at da4f875a0d), but the checker types `w` at `Vector[\RR64,n#1\]`, and a later dotted or functional call on it writes the opened size into the class that it names. A generic call that opens it again runs, as `sizeOf(w)` for...

## Row 1372, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker reports an unreachable `typecase` tuple clause at a span that ends outside the program, at the selector's type: `typecase 3 of …
- Claim at the base: the compiled checker reports an unreachable `typecase` tuple clause at a span that ends outside the program, at the selector's type: `typecase 3 of (String, ZZ32) => ...` in `Compiled5.r.fss` is reported at `16:3-.../LibraryBuiltin/CompilerBuiltin.fsi:210:16`, the declaration of `ZZ32`
- Reproducer: `ProjectFortress/compiler_tests/XXX5r.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1372
- The notes gained: fixed `3b3156b10`; full text: history, R-1372; they lost: Before the selector took its default (R-963) the span ended at 'Compiler internal generated.:0:0', the numeral type's own; at a selector of a library type it ended so on the base too, `tests/typecaseTest.fss:36:10-.../CompilerBuiltin.fsi:401:16`. The message is signalled at the clause's pattern, `signal(tp, ...)` in `getTypeAndIdTyList` (`scala_src/typechecker/impls/Misc.scala`); where the patt...

## Row 1373, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker keeps a numeral's own type in an untyped join or at a type parameter beside a value whose type neither takes the numeral nor lies …
- Claim at the base: the compiled checker keeps a numeral's own type in an untyped join or at a type parameter beside a value whose type neither takes the numeral nor lies below its default: `if c then "s" else 1 end` is `OR(NaturalNumeral[\1,10,1\],String)`, so a `typecase` on it refuses its `ZZ32` clause
- Reproducer: `ProjectFortress/compiler_tests/TypecaseSelectorNumeralBesideValue.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1373
- The notes gained: fixed `3b3156b10`; full text: history, R-1373; they lost: siblings: 1324, 1327. `numeralMeeting` (`scala_src/typechecker/impls/Functionals.scala`, at 9b3313e1dd) meets the numerals with the typed results only at the typed results' join where each numeral converts into it, or at the numerals' default where it holds each typed result; else their union keeps the numeral type. So at the base. `k: ZZ32` beside `2.5` gives `OR(RadixPointNumeral[\2,1,10,25\]...

## Row 1374, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a folded quotient of integer numerals at a float type as a call's argument, or with an operand …
- Claim at the base: against the one library the compiled checker refuses a folded quotient of integer numerals at a float type as a call's argument, or with an operand wider than its precision: `f(7/2)` for `f(x: RR64)`, 'RR64->RR64 is not applicable to an argument of type QQ.', and `9007199254740993/2` at `RR64`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryFoldedQuotientBeyondBinding.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1374
- The notes gained: fixed `3b3156b10`; full text: history, R-1374; they lost: siblings: 1316. `foldedQuotientAt` (`scala_src/typechecker/STypeChecker.scala`, at 9b3313e1dd) converts `n / d` only where an expression is checked against its declared type, and only where both operands are exact in that type, 53 or 24 bits, as the fold writes `p.0 / d`; an argument is checked without its parameter type. The revision box of "Literals" rounds the constant once where a floating-...

## Row 1375, rewritten (claim, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses in a tuple assignment at `RR32` a constant that the numeral fold makes negative with a radix point: `(s, t) := (0.25 - 0.75, 1.5 - 2.0)` gives 'Could not assign an expression of type RR64 to variable s of type RR32.', where the numerals convert
- Claim at the base: against the one library the compiled checker refuses, at `RR32`, a constant that the numeral fold makes negative with a radix point: `r: RR32 = 0.25 - 0.75` gives 'Right-hand side has type RR64, but declared type is RR32.', where the numeral `-0.5` converts
- Reproducer: `ProjectFortress/one_library_tests/XXXFoldedNegativeConstantTupleAssignment.test`
- Notes now: siblings: 956, 1179, 1328. The fold writes the constant as prefix minus on its folded numeral, `-(0.5)` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`). Since climb batch 40b rung N's skeptic the checker converts it as the numeral `-0.5` at a binding, an assignment, an argument and a return type of a library number type (`STypeChecker.foldedNegativeAt`; `one_library_tests/FoldedNegativeConstantAtRR32`); a tuple assignment checks its right-hand side with no expected type (`impls/Operators.scala`, the `SAssignment` case of several variables). Workaround: write the numerals.
- The notes gained: the constant as prefix minus on its folded numeral, `-(0.5)` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`). Since climb batch 40b rung N's skeptic the checker converts it as the numeral `-0.5` at a binding, an assignment, an argument and a return type of a library number type (`STypeChecker.foldedNegativeAt`; `one_library_tests/FoldedNegativeConstantAtRR32`); a tuple assignment checks its right-hand side with no expected type (`impls/Operators.scala`, the `SAssignment` case of several variables). Workaround: write the numerals.; they lost: a negative constant with a radix point as prefix minus on a parenthesized numeral (`IntegerLiteralFoldingVisitor.written`, `compiler/desugarer/IntegerLiteralFoldingVisitor.java`), where a written `-0.5` becomes one numeral; the step that types the written form `RR64` is not traced. A single assignment and a tuple assignment are refused alike: `r := 0.25 - 0.75`, 'Could not assign an expression...

## Row 1376, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error: `(1.5 TIMES 10^400) + d` …
- Claim at the base: under walk a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error: `(1.5 TIMES 10^400) + d` for `d: RR64 = 1.0` prints `Infinity`, and `e: RR64 = -1.5 TIMES 10^400` binds `-Infinity`
- Reproducer: `ProjectFortress/tests/NumeralFoldedInfinityAtOperandWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1376
- The notes gained: fixed `6c678da92`; full text: history, R-1376; they lost: siblings: 980, 1316. The fold makes each one exact constant, which converts as a numeral does: into its default at the operand, into `RR64` at `e`'s place, where the text refuses a numeral that rounds to an infinity. Walk's refusal of R-980's numeral (`Numerals.atDefault`, `interpreter/evaluator/values/Numerals.java`) does not reach them: under walk the base and rung W's code print `operand: In...

## Row 1378, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a numerals' array literal as a call's argument at a parameter of a wider element type: `sumA([1 2 …
- Claim at the base: against the one library the compiled checker refuses a numerals' array literal as a call's argument at a parameter of a wider element type: `sumA([1 2 3])` for `sumA(a: RR64[3])`, 'Array1[\RR64,0,3\]->String is not applicable to an argument of type Array1[\ZZ32,0,3\].'; walk builds it at `RR64`
- Reproducer: `ProjectFortress/one_library_tests/ArrayLiteralArgumentWiderElement.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1378
- The notes gained: fixed `3b3156b10`; full text: history, R-1378; they lost: siblings: 1374, 1151, 1245. Step 7 of climb batch 39b's gate, one library, the program's one error, at `:18`. A parameter's type fixes a type, and a literal's numerals stand at its element type, as at a typed binding, where the checker converts them since R-1151's fix (`one_library_tests/NumeralArrayLiteralWiderElement`); an argument is checked without its parameter type, as R-1374's folded quo...

## Row 1379, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled against the one library, a generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` value runs with the `ZZ32` element …
- Claim at the base: compiled against the one library, a generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` value runs with the `ZZ32` element unconverted: `tupS((z, w))` for `tupS[\T\](p: (T, T))` gives '3 : ZZ32, 4 : ZZ64', where walk and the compiler's prelude give `ZZ64` for both
- Reproducer: `ProjectFortress/one_library_tests/InferTupleMixedWidthsOneLibrary.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1379
- The notes gained: fixed `3b3156b10`; full text: history, R-1379; they lost: siblings: 1249, 395. Step 7 of climb batch 39b's gate: under one, 'run exit 1: FAIL: J18/0:3 : ZZ32, 4 : ZZ64 =/= J18/0:3 : ZZ64, 4 : ZZ64; a ZZ32 and a ZZ64 through a tuple parameter (T, T)'; under the prelude the program passes. The call should instantiate `T` at the narrowest type into which every element coerces, and convert each. Not traced: whether the checker instantiates `T` otherwise a...

## Row 1380, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses the order on pairs whose elements at one position are numerals of two defaults: `(1,2) < (1,2.5)`, 'Could not check call …
- Claim at the base: the compiled checker refuses the order on pairs whose elements at one position are numerals of two defaults: `(1,2) < (1,2.5)`, 'Could not check call to operator <', the pair order `[\A, B\]((A, B), (A, B))` not applicable to the pairs of numeral types; walk gives `true`
- Reproducer: `ProjectFortress/one_library_tests/PairOrderNumeralsOfTwoDefaults.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1380
- The notes gained: fixed `3b3156b10`; full text: history, R-1380; they lost: siblings: 1211, 1373. A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they are elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk: `true` (`Library/FortressLibrary.fsi:2815`). Workaround: `2.0`. Likely the same cause, under the one library: `r.left.get = (0,0)` is refus...

## Row 1381, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a numeral through a generic identity into a declared type the numeral's default does not coerce into: `q: QQ = idg(0.5)` …
- Claim at the base: the compiled checker accepts a numeral through a generic identity into a declared type the numeral's default does not coerce into: `q: QQ = idg(0.5)` and `u: NN32 = idg(5)`, for `idg[\T\](x: T): T`, compile and run as `QQ` 1/2 and `NN32` 5, where `T` is `RR64` or `ZZ32` and the binding is refused
- Reproducer: `ProjectFortress/one_library_tests/XXXIdentityNumeralAtDeclaredTypeRefused.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1381
- The notes gained: fixed `3b3156b10`; full text: history, R-1381; they lost: P-173 gives a numeral at an unbounded type parameter its default; the expected type fixes only a parameter that the return type mentions other than as its whole type (`inference.tex:75-90`). Walk refuses both: 'RHS expression type RR64 is not assignable to LHS type QQ'. Landed build 2f1b01c2d1: `FORTRESS_LIBRARY=one bin/fortress compile` of the probe prints no error, exit 0; `idg(5)` for `s: St...

## Row 1382, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a type that provides two dotted declarations of one name at one parameter type, neither return type below the other and …
- Claim at the base: the compiled checker accepts a type that provides two dotted declarations of one name at one parameter type, neither return type below the other and none at their meet, where one takes the tuple as one parameter: `Wide[\I\]`'s `m(x: I)` at `(ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)`
- Reproducer: `ProjectFortress/compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`
- Notes now: fixed `21eeec2f3`; full text: history, R-1382
- The notes gained: fixed `21eeec2f3`; full text: history, R-1382; they lost: siblings: R-1073, R-1280. `object Both1() extends { Wide[\(ZZ32, ZZ32)\], Pairs }` compiles and runs (`compiler_tests/BridgeTieByPlaceCompiled`); with both declarations at one parameter `x: ZZ32` the checker refuses the object, 'Invalid overloading of m in object Both' (a probe on this rung's tree, whose checker is the base's). So it accepted `BoundedRange2D` beside `BoundedRange`'s and `Range2...

## Row 1384, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a numeral that is the body of a function expression whose return type is declared is not converted to that type: `fn (u: ZZ32): RR64 => 8` …
- Claim at the base: under walk, a numeral that is the body of a function expression whose return type is declared is not converted to that type: `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8, where a function's declared return type converts its numeral and the compiled path answers the `RR64`
- Reproducer: `ProjectFortress/tests/NumeralAtFnExprReturnWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1384
- The notes gained: fixed `6c678da92`; full text: history, R-1384; they lost: siblings: R-387, R-587. `fn (u: ZZ32): ZZ64 => 9` answers a `ZZ32` too, and `fn (u: ZZ32): Gen[\T\] => 8`, at a program type's numeral coercion, an 8 with no field `v`, 'Cannot find definition for method v given receiver 8: ZZ32', where a local function `loc(u: ZZ32): RR64 = 10` answers an `RR64`. Observed on the base 229ff3c188 through `old-fortress.sh` and on rung D's tree; compiled, each ans...

## Row 1385, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a top-level function more specific than a functional method of its name loads where the pair check orders the two, a static error: `hop(x: …
- Claim at the base: under walk, a top-level function more specific than a functional method of its name loads where the pair check orders the two, a static error: `hop(x: Pl): ZZ32`, or `hop[\T extends SubPlain\](x: T): ZZ32` with `trait SubPlain extends Plain`, beside `hop(self): ZZ32` of `trait Plain`
- Reproducer: `ProjectFortress/tests/PlainInsideTraitMethodRefusedWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1385
- The notes gained: fixed `e2a872773`; full text: history, R-1385; they lost: siblings: R-894. The pair check (`interpreter/evaluator/values/OverloadedFunction.java`) orders the pair, the function better at the self parameter, and does not read the rule of `basic/components/source-code.tex`, "Import Statements", which `traitMethodPairValid` reads for a generic function beside a generic trait's method. The generic form: `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.f...

## Row 1386, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a top-level call that writes the static argument of two generic functions differing in their bounds is refused at the call, 'fails because …
- Claim at the base: under walk, a top-level call that writes the static argument of two generic functions differing in their bounds is refused at the call, 'fails because their parameter lists have the same types': `g[\String\]("s")` beside `g[\T extends Object\](x: T)` and `g[\T extends String\](x: T)`
- Reproducer: `ProjectFortress/tests/GenericWrittenBoundsTopLevelWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1386
- The notes gained: fixed `e2a872773`; full text: history, R-1386; they lost: siblings: R-470. The instance factory (`interpreter/evaluator/values/OverloadedFunction.java`, `Factory.make`) instantiates each generic declaration whose static parameters take the written arguments in number and kind, reads no bound, and the overloaded function of the instances, equal in domain, fails walk's load check. A dotted call reads the bounds (`DottedMethodApplication.boundsHold`, at...

## Row 1389, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator names a generic dotted method's closure table by its erased header, so an object's two generic methods that differ only in `where` bounds, as `h[\U\](u: U) where { U extends A }` beside `h[\V\](v: V) where { V extends B }`, write one field twice, 'ClassFormatError'
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereBoundMethodOverloadCompiled.test`
- Notes now: siblings: R-1212, R-537. The field is `\=h??Arrow?fortress\|CompilerBuiltin\%Object,fortress\|CompilerBuiltin\%String??table` for both. The table's name is the finder's with a suffix (`Naming.cacheTableName(method_name)`, `compiler/codegen/CodeGen.java`, `generateGenericMethod`), so the finders share a name too, and a call names its finder from the checker's schema (`genericMethodFinderName`), which erases each at its header's bound, `Object`: read in the code. With the bounds in the headers each call runs its own method. Walk runs the first for both calls (R-1313).
- The notes gained: both. The table's name is the finder's with a suffix (`Naming.cacheTableName(method_name)`, `compiler/codegen/CodeGen.java`, `generateGenericMethod`), so the finders share a name too, and a call names its finder from the checker's schema (`genericMethodFinderName`), which erases each at its header's bound, `Object`: read in the code. With the bounds in the headers each call runs its own method. Walk runs the first for both calls; they lost: both (`Naming.cacheTableName`, `compiler/codegen/CodeGen.java:3478` at 19f229e8b6, read in the code). With the bounds in the headers, `h[\U extends A\]` beside `h[\V extends B\]`, the object loads and each call runs its own method. The checker accepts the pair, a `where` condition on a method's own static parameter bounding it. Walk runs the first method for both calls, 'A'

## Row 1390, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker passes over a declaration whose size the call cannot fix, which the argument fits without a conversion or a numeral's default fits, to one only a coercion makes applicable: beside `ee[\nat n\](x: ZZ32): ZZ32 = n` and `ee(x: ZZ64): ZZ32 = 2`, `ee(5)` and `ee(z)`, `z: ZZ32`, run 2
- Reproducer: none
- Notes now: siblings: R-446, R-400. By the curator's decisions a conversion never changes which declaration runs where one already fits, and a call that cannot fix a size of the declaration it would choose is refused. The attempt without coercion holds only the sized declaration's unfixed-size error, so the attempt with coercion is kept (`keptAttempt`, `scala_src/typechecker/impls/Functionals.scala:1147` at 0f595ad34f). Resolving the call from that attempt where the kept one coerces left `ee(5)` and `ee(z)` accepted (climb batch 40b rung N; withdrawn), so the refusal is not where the attempt reads it. The same beside `ee(x: RR64)`. Walk runs the sized arm: 'undefined variable [n]'.
- The notes gained: and a call that cannot fix a size of the declaration it would choose is refused. The attempt without coercion holds only the sized declaration's unfixed-size error, so the attempt with coercion is kept (`keptAttempt`, `scala_src/typechecker/impls/Functionals.scala:1147` at 0f595ad34f). Resolving the call from that attempt where the kept one coerces left `ee(5)` and `ee(z)` accepted (climb batch 40b rung N; withdrawn), so the refusal is not where the attempt reads it.; they lost: a numeral goes to the one its default fits where two are not ordered, and a call that cannot fix a size of the declaration it would choose is refused. The attempt without coercion holds only the sized declaration's unfixed-size error, so the attempt with coercion is kept (`keptAttempt`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1125` at fd5548e2d1), and...

## Row 1391, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker orders a self-typed trait's dotted method by its self type, not its plain receiver: it accepts `object O extends { Again[\O\], …
- Claim at the base: the compiled checker orders a self-typed trait's dotted method by its self type, not its plain receiver: it accepts `object O extends { Again[\O\], Other }` with `m(o: T)` in self-typed `Again[\T\]` and `m(o: O)` in plain `Other`, neither below the other; compiled runs `Other`'s, walk `Again`'s
- Reproducer: `ProjectFortress/compiler_tests/XXXSelfTypedDottedReceiverRefused.test`
- Notes now: fixed `21eeec2f3`; full text: history, R-1391
- The notes gained: fixed `21eeec2f3`; full text: history, R-1391; they lost: siblings: R-1037, R-735, R-1073. By the curator's decision only the exclusion test reads a self-typed trait's self as the trait met with its parameter; specificity keeps the plain signature. `toMethodArrows` gives a dotted arrow its self type as receiver (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:209-219` at fd5548e2d1), so `Again[\O\] & O`, below `Oth...

## Row 1392, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads two generic declarations that overlap where one parameter is F-bounded and the other bounded by an object that extends that trait: `g[\T …
- Claim at the base: walk loads two generic declarations that overlap where one parameter is F-bounded and the other bounded by an object that extends that trait: `g[\T extends Cmp[\T\]\](x: T, y: String)` beside `g[\U extends K\](x: U, y: Any)`, `object K extends Cmp[\K\]`; the checker refuses it
- Reproducer: `ProjectFortress/tests/FBoundedPairOverlapRefusedWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1392
- The notes gained: fixed `e2a872773`; full text: history, R-1392; they lost: siblings: R-713, R-786. `(K, "s")` lies in both declared domains, neither domain lies inside the other and no declaration is at their meet, so the pair breaks the Meet Rule; walk and the compiled checker are to accept the same pairs. Walk runs `g(K, "s")` as 'cmp' and `g(K, 3)` as 'k', on fd5548e2d1 and 2f1b01c2d1, also with `Box[\T\]` and `Box[\U\]` as the parameter types; the checker: 'Invali...

## Row 1393, rewritten (reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call of a generic functional method among overloads runs a declaration whose own `where` condition the argument breaks: `hf(Hh, Ob)` gives "A" for `hf[\U\](self, u: U): String where { U extends A }` beside `hf[\V\](self, v: V): String where { V extends B }` in trait `H`, `Ob` a `B`
- Reproducer: ProjectFortress/tests/XXXGenericFunctionalMethodWhereAtCallWalk.fss
- Notes now: siblings: R-1313, R-777. A `where` condition on a method's own static parameters is checked at the call, by the curator's decision. With the bounds in the headers walk gives 'A', 'B'; with the clauses, 'A', 'A'. Read in the code, no run traces it: the functional method calls the receiver's dotted `hf`, chosen among the dotted overloads by their domains (`FunctionalMethod.getApplicableClosure`), and a generic method's instance reads no `where` clause (R-1313's cause). The compiled checker accepts the pair; the code generator then stops as for R-724. Workaround: bound the parameters in the headers.
- The notes gained: gives 'A', 'B'; with the clauses, 'A', 'A'. Read in the code, no run traces it: the functional method calls the receiver's dotted `hf`, chosen among the dotted overloads by their domains (`FunctionalMethod.getApplicableClosure`), and a generic method's instance reads no `where` clause (R-1313's cause). The compiled checker accepts the pair; the code generator then stops as for R-724.; they lost: prints 'A', 'B'; with the clauses, 'A', 'A', on fd5548e2d1 and 2f1b01c2d1, `A excludes { B }`, `object Hh extends H`. The compiled checker accepts the pair; the code generator then stops as for its header twin, R-724's 'ClassCastException: FunctionalMethod cannot be cast to Method'. The same on e3c1f54137, with climb batch 39c rung V's walk; its gated expected failure is owed.

## Row 1394, rewritten (reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads an object that declares again without its `where` clause a generic method whose `where` condition in a trait bounds the method's own static parameter: `m[\U\](u: U): String where { U extends A }` in `T`, `m[\U\](u: U): String` in `object O extends T`; it refuses the header-bound form
- Reproducer: ProjectFortress/tests/XXXWhereDroppedRedeclarationRefusedWalk.fss
- Notes now: siblings: R-1314, R-1395. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s declaration does not replace `T`'s, whose parameter type differs; `O` provides both, which meet at `(O, A)` with no declaration there. With `U extends A` in the header walk refuses at load, 'fails the Meet Rule', and the compiled checker refuses both forms, 'Invalid overloading of m in object O'. Walk runs `O.m(Oa)` as 'O'. Mechanism not traced.
- The notes gained: R-1314, R-1395. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s declaration does not replace `T`'s, whose parameter type differs; `O` provides both, which meet at `(O, A)` with no declaration there. With `U extends A` in the header walk refuses at load, 'fails the Meet Rule', and the compiled checker refuses both forms, 'Invalid overloading of m in object O'. Walk runs `O.m(Oa)` as 'O'. Mechanism not traced.; they lost: R-1314. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s declaration does not replace `T`'s, whose parameter type differs; `O` provides both, which meet at `(O, A)` with no declaration there. With `U extends A` in the header walk refuses at load, 'Overloading of m[\U extends A\]', and the compiled checker refuses both forms, 'Invalid overl...

## Row 1395, rewritten (claim, class, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses an object whose generic method bounds its static parameter by a `where` condition, where the abstract method it implements has the bound in its header: `m[\U\](u: U): String where { U extends A } = "O"` in `object O extends T`, abstract `m[\U extends A\](u: U): String` in `T`
- Claim at the base: both paths refuse an object whose generic method bounds its static parameter by a `where` condition, where the abstract method it implements has the bound in its header: `m[\U\](u: U): String where { U extends A } = "O"` in `object O extends T`, abstract `m[\U extends A\](u: U): String` in `T`
- Reproducer: ProjectFortress/tests/XXXWhereBoundImplementsAbstractMethodWalk.fss
- Notes now: siblings: R-871, R-1394. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s method implements `T`'s. Walk refuses at load: 'Object O does not define an abstract method declared in type T' (`interpreter/evaluator/values/Constructor.java:441`). Read in the code: walk shares one symbolic instance among generic declarations whose header bounds and `where` clauses compare equal (`GenericFunctionOrMethod.GenericComparer`), so the two forms give `U` two symbolic types and no body lies at the abstract method's domain.
- The notes gained: R-871, R-1394. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s method implements `T`'s. Walk refuses at load: 'Object O does not define an abstract method declared in type T' (`interpreter/evaluator/values/Constructor.java:441`). Read in the code: walk shares one symbolic instance among generic declarations whose header bounds and `where` clauses compare equal (`GenericFunctionOrMethod.GenericComparer`), so the two forms give `U` two symbolic types and no body lies at the abstract method's domain.; they lost: R-871. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s method implements `T`'s. The overloading check reads it so (`OverloadingChecker.boundedStaticParameters`), the abstract-method check does not: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O' (`ProjectFortress...

## Row 1396, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses `truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s `truncate` and `QQ`'s, …
- Claim at the base: against the one library the compiled checker refuses `truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s `truncate` and `QQ`'s, where the declaration that the numeral's default `RR64` fits is to run; walk answers -2
- Reproducer: `ProjectFortress/one_library_tests/TruncateNumeralDefaultTie.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1396
- The notes gained: fixed `3b3156b10`; full text: history, R-1396; they lost: siblings: 579, 1375. Step 7 of climb batch 39c's gate, one library, at `:49`: 'Ambiguous call to function truncate: of the declarations applicable to an argument of type RadixPointNumeral[\2,1,10,25\], none is more specific than every other: RR64->ZZ64; QQ->ZZ.'; `truncate(lit)` for `lit = 2.5` at `:48` checks. By the curator's decision, of two declarations that a numeral reaches and that are n...

## Row 1399, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a folded quotient of integer numerals is not converted at a parameter of a float type: `g(7/2)` for `g(x: RR64)` fails 'Unification error: …
- Claim at the base: under walk a folded quotient of integer numerals is not converted at a parameter of a float type: `g(7/2)` for `g(x: RR64)` fails 'Unification error: Closure/Constructor for g param 1 (x:RR64) got arg QQ of type QQ', where a typed binding converts it
- Reproducer: `ProjectFortress/tests/FoldedQuotientAtParameterWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1399
- The notes gained: fixed `6c678da92`; full text: history, R-1399; they lost: siblings: 1374. A folded quotient converts from its exact value at a typed binding, an assignment and a declared return type only (`tests/FoldedQuotientAtRR64Walk.fss` passes). The revision box of "Literals" rounds the constant once where a float type is declared, and a parameter type fixes a type, as it does for a numeral. Run under walk on 5591d372a1. Workaround: write `3.5`. Also at an array...

## Row 1400, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an untyped binding of an `if` whose branches end in an integer numeral and a folded quotient of numerals takes the integer at its own …
- Claim at the base: under walk an untyped binding of an `if` whose branches end in an integer numeral and a folded quotient of numerals takes the integer at its own default, where the narrowest default of them all is `QQ`: `y = if c then 1 else 7/2 end` binds the `ZZ32` 1, not the `QQ` 1
- Reproducer: `ProjectFortress/tests/NumeralJoinQuotientWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1400
- The notes gained: fixed `6c678da92`; full text: history, R-1400; they lost: siblings: 1317. A join of numerals alone takes the taken numeral at the narrowest default of them all (`Evaluator.numeralJoin`, `Numerals.atJoin`), but a folded quotient joins at the taken numeral's default, and a quotient's own default is `QQ`. Run under walk on 5591d372a1: 'FAIL: J6/0:ZZ32 1 =/= J4/0:QQ 1; an if of an integer numeral and the quotient 7/2'.

## Row 1404, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, an object's field initializer that names a top-level variable which a later field of the object shadows passes the checker, where neither …
- Claim at the base: compiled, an object's field initializer that names a top-level variable which a later field of the object shadows passes the checker, where neither declaration is in scope there, and dies when the object is built, 'NullPointerException'
- Reproducer: `ProjectFortress/compiler_tests/XXXFieldInitializerShadowedNameRefused.test`
- Notes now: fixed `21eeec2f3`; full text: history, R-1404
- The notes gained: fixed `21eeec2f3`; full text: history, R-1404; they lost: siblings: R-1349, R-1405. `n: ZZ32 = 5` at top level and `object P() m: ZZ32 = n + 1; n: ZZ32 = 2 end`: the field `n` shadows the top-level `n` in all of `P`, and is not in scope before its declaration, so `n` in `m`'s initializer is a static error. The checker accepts it, though it refuses a later field that shadows nothing ('Variable 'k' not found.'). The constructor reads `this.n` before it...

## Row 1405, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an object's field initializer that names a field declared after it loads and runs and reads that field, where the name is not in scope: …
- Claim at the base: under walk an object's field initializer that names a field declared after it loads and runs and reads that field, where the name is not in scope: `early: ZZ32 = later + 1` before `later: ZZ32 = a` gives 3; the compiled checker refuses such a name, 'Variable 'k' not found.'
- Reproducer: `ProjectFortress/tests/FieldInitializerLaterFieldRefusedWalk.fss`
- Notes now: fixed `21eeec2f3`; full text: history, R-1405
- The notes gained: fixed `21eeec2f3`; full text: history, R-1405; they lost: siblings: R-1404, R-323. A field's scope leaves out every point that textually precedes its declaration, and only the previous fields are in scope of an initial-value expression (`basic/objects.tex`, "Field Declarations"). Walk's load check passes the name and the constructor reads the later field's value; with that field renamed, walk refuses 'Variable later is not defined', the test's expecte...

## Row 1410, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an array literal that writes its element type alone, `[[\RR64\] 1 2 3]`, 'Explicit static arguments do not match the …
- Claim at the base: the compiled checker refuses an array literal that writes its element type alone, `[[\RR64\] 1 2 3]`, 'Explicit static arguments do not match the required arguments for Array1': it reads them as the array type's whole list, where walk builds the literal at that element type
- Reproducer: `ProjectFortress/one_library_tests/ArrayLiteralElementTypeArgChecker.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1410
- The notes gained: fixed `3b3156b10`; full text: history, R-1410; they lost: siblings: R-12, R-1245. The curator's rule of 2026-12-10: the element type alone, or the array type's whole list where its lower bounds and sizes match the literal's, on both paths. Its element-type form reads one written static argument as the literal's element type, as the team's walk test writes it (`tests/explicitStaticArgsToAggregates.fss:19`); the team's checker asks the whole list, the e...

## Row 1411, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on the compiled path a dotted call on a receiver assumed at a trait whose method is abstract, with an argument that is no assumption, as `(O asif …
- Claim at the base: on the compiled path a dotted call on a receiver assumed at a trait whose method is abstract, with an argument that is no assumption, as `(O asif S).tag("d")`, and a getter read on such a receiver, `(O asif S).nm`, run the object's body, where walk refuses both at the call
- Reproducer: `ProjectFortress/compiler_tests/XXXAsIfAbstractDeclarationRefused.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1411
- The notes gained: fixed `3b3156b10`; full text: history, R-1411; they lost: siblings: R-941, R-818. On the base 4fda056c14, `old-fortress.sh compile` then `run`, `S` with an abstract getter `nm` and an abstract `tag(s: String)`, `O extends S` with bodies: 'O tag d', 'O nm', 'PASS'. Rung C's refusal (`scala_src/typechecker/impls/Functionals.scala`, `checkMethodInvocation`, fe08a1a1a0) reads only a call whose receiver and every argument are assumptions, so the dotted cal...

## Row 1412, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an untyped array literal whose elements are arrays stops, 'Can't infer element type for array construction': `u = [1 2]; v = [3 4]; w = [u …
- Claim at the base: under walk an untyped array literal whose elements are arrays stops, 'Can't infer element type for array construction': `u = [1 2]; v = [3 4]; w = [u v]`, where at a declared type, `w: ZZ32[4] = [u v]`, the vectors are pasted
- Reproducer: `ProjectFortress/tests/ArrayPasteUntypedWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1412
- The notes gained: fixed `6c678da92`; full text: history, R-1412; they lost: siblings: R-49, R-105, R-12. Run on the base 4fda056c14 and on the head alike. Since R-12's fix builds a literal that writes its element type as an array, `[ [[\RR64\] 1 2] [[\RR64\] 3 4] ]` stops the same way, where the base pasted its pieces at `ZZ32` with no error; an element that is an array is pasted (`aggregate.tex:180-184`). `Numerals.pasteDefault` keeps the paste where an element is an...

## Row 1413, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an untyped array literal of a typed value beside a numeral that does not convert into the value's type is built at their join: `[k 2.5]` …
- Claim at the base: under walk an untyped array literal of a typed value beside a numeral that does not convert into the value's type is built at their join: `[k 2.5]` for `k: ZZ32` is a `PrimitiveArray[\Number,2\]`, where the elements meet as a type parameter's arguments do, at `RR64`
- Reproducer: `ProjectFortress/tests/ArrayLiteralUntypedWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1413
- The notes gained: fixed `6c678da92`; full text: history, R-1413; they lost: siblings: R-1373, R-1317. 'RHS expression type PrimitiveArray[\Number,2\] is not assignable to LHS type Array1[\RR64,0,2\]' at the probe's `wm: RR64[2] = mixed` (at 4fda056c14). `Numerals.meet` (`interpreter/evaluator/values/Numerals.java:813`) meets numerals beside typed values only at a typed value's type that each numeral converts into, else at the join; the whole-type rule of `basic/inferen...

## Row 1415, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker types an untyped array literal of typed values alone at the union of their types, converting none: `[k l]` for `k: ZZ32` and `l: …
- Claim at the base: the compiled checker types an untyped array literal of typed values alone at the union of their types, converting none: `[k l]` for `k: ZZ32` and `l: ZZ64` is an `Array1[\OR(ZZ32,ZZ64),0,2\]`, where the elements meet as a type parameter's arguments do, at `ZZ64`
- Reproducer: `ProjectFortress/one_library_tests/ArrayLiteralTypedElementsMeet.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1415
- The notes gained: fixed `3b3156b10`; full text: history, R-1415; they lost: siblings: R-1373, R-1245, R-1416. `FORTRESS_LIBRARY=one bin/fortress typecheck` on the probe at 4fda056c14: 'Right-hand side has type Array1[\OR(ZZ32,ZZ64),0,2\], but declared type is Array1[\ZZ64,0,2\].' `numeralMeeting` (`scala_src/typechecker/impls/Functionals.scala:1494`) meets the elements only where a numeral is among them; typed elements alone keep their union. Walk builds `ZZ64`.

## Row 1416, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: at a place whose declared type is an array type the compiled checker converts a literal's numerals into the element type but types the literal at the …
- Claim at the base: at a place whose declared type is an array type the compiled checker converts a literal's numerals into the element type but types the literal at the union of its other elements' types, so it refuses `ws: Sh[2] = [Ci Sq]` for objects of `Sh` and `m: RR64[2] = [k 2.5]` for `k: ZZ32`, which walk runs
- Reproducer: `ProjectFortress/one_library_tests/ArrayLiteralTypedPlaceElements.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1416
- The notes gained: fixed `3b3156b10`; full text: history, R-1416; they lost: siblings: R-1378, R-1415, R-1245. `FORTRESS_LIBRARY=one bin/fortress typecheck` on the probe at 4fda056c14: 'Right-hand side has type Array1[\OR(Ci,Sq),0,2\], but declared type is Array1[\Sh,0,2\].', and the same at `Array1[\OR(ZZ32,RR64),0,2\]` and `Array1[\OR(ZZ32,ZZ64),0,2\]`. `SArrayElements` passes the expected element type to the numerals only (`scala_src/typechecker/impls/Misc.scala`, `a...

## Row 1417, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: the export section lets a component's trait declare a method that its api does not export, where the compiled export check refuses one that has no …
- Claim at the base: the export section lets a component's trait declare a method that its api does not export, where the compiled export check refuses one that has no body and is not private, by the team's 2012 rule: 'Asbtract method k ... is not declared in the API'
- Reproducer: none
- Notes now: fixed `9c7b8e514`; the sentence of Specification/basic/components/source-code.tex, Export Statements, box revival-export-unexported-abstract; full text: history, R-1417
- The notes gained: fixed `9c7b8e514`; the sentence of Specification/basic/components/source-code.tex, Export Statements, box revival-export-unexported-abstract; full text: history, R-1417; they lost: siblings: R-770, R-637, R-841. The text: "A satisfying trait or object declaration may contain method and field declarations not exported by the API". `allAbstractsMadePublic` (`scala_src/typechecker/ExportChecker.scala`) is Tristan King's "the export checker ensures that abstract method are revealed in API" (`aadfc4befe`, 2012-05-03); a private member is spared since R-637's fix. Walk compares...

## Row 1423, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call of a generic object's own generic functional method that writes the method's static argument stops, 'No matches for instantiation …
- Claim at the base: under walk, a call of a generic object's own generic functional method that writes the method's static argument stops, 'No matches for instantiation of overloaded function': `glue[\4\](a, b)` for `glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`; compiled, it gives 3
- Reproducer: `ProjectFortress/tests/GenericObjectFunctionalMethodStaticArgWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1423
- The notes gained: fixed `e2a872773`; full text: history, R-1423; they lost: siblings: R-1290, R-564. The written arguments instantiate the method's own static parameters (`overloading.tex:149-151`); walk's message lists the method at the object's and its own, `[\nat p,nat r,nat e\]`, 'OverloadedFunction with (4)' (`interpreter/evaluator/values/OverloadedFunction.java:3388`). A generic trait's method called so, `gen[\String\](p, 3, f)`, runs under walk (`tests/GenericTr...

## Row 1424, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk's load check refuses a valid pair of two generic traits' functional methods: a trait's `opr +(other: T, self)` beside `AdditiveGroup`'s `opr …
- Claim at the base: walk's load check refuses a valid pair of two generic traits' functional methods: a trait's `opr +(other: T, self)` beside `AdditiveGroup`'s `opr +(self, other: T)`, where the trait excludes every multiplicative ring, 'at least one pair of parameters must have excluding types'; the checker accepts
- Reproducer: `ProjectFortress/tests/GenericTraitNumberFirstMethodWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1424
- The notes gained: fixed `e2a872773`; full text: history, R-1424; they lost: siblings: R-999, R-1221, R-1342. The pair excludes: a number `T` extends `AdditiveGroup[\T\]`, so the meet fixes `AdditiveGroup`'s parameter at `T`, and the second parameters, `T` and the trait, exclude. Walk reads on declared domains an own generic beside a generic trait's functional method only (`validOnDeclaredDomains`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overl...

## Row 1425, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a program's top-level function more specific than a library trait's functional method of its name loads, and a call runs the method: `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64)` beside `Vector`'s `opr +(self, other: T)`, a static error; the compiled run takes the program's body
- Reproducer: ProjectFortress/tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss
- Notes now: siblings: R-1385, R-918, R-342, R-237. Walk checks a program's declarations of a library operator name against the library's only where the program declares two or more of the name, and only on a cold cache (R-342); within one component it refuses such a function at load. Read in the code: the overload sets that join a unit's declarations with the library's come from the shared phases (`compiler/OverloadRewriter.java`), and walk's load reads them (`interpreter/evaluator/BuildTopLevelEnvironments.java:122-185`). The checker accepts the program by R-918's cause.
- The notes gained: cache (R-342); within one component it refuses such a function at load. Read in the code: the overload sets that join a unit's declarations with the library's come from the shared phases (`compiler/OverloadRewriter.java`), and walk's load reads them (`interpreter/evaluator/BuildTopLevelEnvironments.java:122-185`). The checker accepts the program by R-918's cause.; they lost: cache; the same pair inside one component it refuses at load, on a cold cache (R-342). On the base, 206b7614a0, the same with `Vector`'s own `+` of two vectors beside a program's `opr +[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\])`: walk 8.0, the library's, compiled 12.0, the program's. The checker accepts the program by R-918's cause. C5's vocabulary declared the number form until 670f24...

## Row 1426, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an exception inside an RTTI's `lazyInit` reaches the program as 'IllegalMonitorStateException', its class and message lost: the …
- Claim at the base: on the compiled path an exception inside an RTTI's `lazyInit` reaches the program as 'IllegalMonitorStateException', its class and message lost: the handler's call of `InstantiatingClassloader.eep` loads a second class loader and throws with the monitor held
- Reproducer: `ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled.test`
- Notes now: fixed `9c7b8e514`; full text: history, R-1426
- The notes gained: fixed `9c7b8e514`; full text: history, R-1426; they lost: siblings: R-1300. The handler (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7235-7241` at 79dc0a5472) stores the exception in local 0 and calls `eep`; the instantiating class loader, which does not leave `InstantiatingClassloader` to the system loader (`runtimeSystem/InstantiatingClassloader.java:2969-2991`), loads it again, 'Second classloader detected!!' (`:124`). Run:...

## Row 1427, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a program's top-level operator over two arrays without sizes in their types beside the library's `AdditiveGroup` `+` or `MultiplicativeRing` `TIMES`, as `opr +[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])`, a pair the Meet Rule refuses and walk refuses inside one component
- Reproducer: `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`
- Notes now: siblings: R-918, R-1385. One type can extend both an array type without sizes and `AdditiveGroup[\X\]`, and no declaration covers their meet; a functional method and a function are judged by the Meet Rule for functions. With empty caches walk loads and runs the reproducer; with a copy of the group trait declared in the program it refuses, 'fails the Meet Rule: neither is found to be more specific than the other or to exclude it'. Neither C4's vocabulary nor `FlatArrays2` declares such a pair since their arrays carry sizes: their operators between two arrays are at `Vector`, `Matrix` and `Array3` (`explorations/run-c4/src/FlatArrays.fsi:15-21`, `explorations/apl/mg/FlatArrays2.fsi:19-25`).
- The notes gained: Neither C4's vocabulary nor `FlatArrays2` declares such a pair since their arrays carry sizes: their operators between two arrays are at `Vector`, `Matrix` and `Array3` (`explorations/run-c4/src/FlatArrays.fsi:15-21`, `explorations/apl/mg/FlatArrays2.fsi:19-25`).; they lost: C4's vocabulary's `×` over two such arrays, beside `TIMES`, is such a pair (`explorations/run-c4/src/FlatArrays.fss:25`). So its repair stops C4's walk check at load until C4's arrays carry sizes (decision D, the curator's to decide).

## Row 1428, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a function expression whose parameter has no written type applied where it stands, as `(fn x => x + 1)(3)`, 'Could not …
- Claim at the base: the compiled checker refuses a function expression whose parameter has no written type applied where it stands, as `(fn x => x + 1)(3)`, 'Could not determine all parameter types of function expression.', since it types such a parameter only from an expected arrow type; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/FunctionExpressionAppliedWhereItStands.test`
- Notes now: fixed `3b3156b10`; full text: history, R-1428
- The notes gained: fixed `3b3156b10`; full text: history, R-1428; they lost: siblings: R-405, R-1199. The `SFnExpr` case (`scala_src/typechecker/impls/Functionals.scala:2255-2269` at 206b7614a0) takes parameter types from `expected` only. The APL program's grammar writes each binding statement so, `(fn (a, b) => (r))((e))` (`explorations/apl/mg/AplMgSyntax.fsi:77-107`): the model-closure count command (`compile-ladder/plan-31/probes/model-closure/run.sh check`) reports...

## Row 1429, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads a number-by-array product at `RR64`, `opr SCALE[\I extends Index\](s: RR64, a: Array[\RR64,I\])`, beside one generic in the element type …
- Claim at the base: walk loads a number-by-array product at `RR64`, `opr SCALE[\I extends Index\](s: RR64, a: Array[\RR64,I\])`, beside one generic in the element type over vectors, `opr SCALE[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](s: T, v: Vector[\T,n\])`, which the Meet Rule and the checker refuse
- Reproducer: `ProjectFortress/tests/NumberTimesArrayBesideGenericVectorWalk.fss`
- Notes now: fixed `e2a872773`; full text: history, R-1429
- The notes gained: fixed `e2a872773`; full text: history, R-1429; they lost: siblings: R-788, R-1392. The two overlap at `(RR64, Vector[\RR64,n\])`, neither more specific, no declaration at the meet. With empty caches walk loads and runs the reproducer; the checker: 'Invalid overloading of SCALE'. Walk refuses the two-array shape, `(Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])` beside `[\T, nat n\](Vector[\T,n\], Vector[\T,n\])`, 'fails the Meet Rule'. Mechanism not traced:...

## Row 1430, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, 'NoClassDefFoundError: E#160$RTTIc': `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes now: siblings: R-867, R-1274. Step 7 of climb batch 40's gate, one library, at `:11`: the program compiles, and its run dies in the static initializer of the arrow class of the instance of `app` that `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls (`Library/List.fss:88`, `app` at `:91`), whose name holds the `where`-clause variables `E#160` and `E#161` of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`) and their union; no RTTI class of such a variable exists. Not traced further. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`). Unchanged by 5fbd97a3cc, which makes a static argument's string at load: E#160$RTTIc again.
- The notes gained: Unchanged by 5fbd97a3cc, which makes a static argument's string at load: E#160$RTTIc again.

## Row 1431, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/CovariantCollectionArmsWalk.fss:88` is ill-typed under the static rules, which walk does not check: `ms[1][3,2]` reads a list comprehension …
- Claim at the base: `tests/CovariantCollectionArmsWalk.fss:88` is ill-typed under the static rules, which walk does not check: `ms[1][3,2]` reads a list comprehension that writes no static argument and has no declared type, typed `List[\Any\]`, so the compiled checker refuses it, 'No such method Any._[_]'
- Reproducer: `ProjectFortress/tests/CovariantCollectionArmsWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1431
- The notes gained: fixed `6c678da92`; full text: history, R-1431; they lost: siblings: R-96, R-1274. Step 7 of climb batch 40's gate, one library, the one error; `ms = <\| (if i = 0 then m23 else m43 end) \| i <- 0#2 \|>`. By the curator's decision a type parameter that the arguments do not fix takes its bound, never the union of their types, and the operator `BIG <\|[\T\]\|>` (`Library/List.fsi:114`) takes no argument, so `T` is `Any`; `<\| m23 \| i <- 0#2 \|>` alone i...

## Row 1433, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a top-level generic `opr juxtaposition` whose declared return type writes arithmetic on its static parameters, as `N[\a b\]`, stops the …
- Claim at the base: under walk, a top-level generic `opr juxtaposition` whose declared return type writes arithmetic on its static parameters, as `N[\a b\]`, stops the run at the program's first juxtaposition, also one it does not apply to, as `2.0 s`: 'IntExpr a evaluated to a (instead of IntNat)'
- Reproducer: `ProjectFortress/tests/OprReturnSizeArithWalk.fss`
- Notes now: fixed `6c678da92`; full text: history, R-1433
- The notes gained: fixed `6c678da92`; full text: history, R-1433; they lost: siblings: R-1361, R-1337. Walk orders the overload set (`OverloadedFunction.finishInitializing`) by each generic member's instance at symbolic static arguments (`FGenericFunction.getSymbolic`), whose `FunctionClosure.finishInitializing` evaluates the declared return type; `EvalType.forIntBinaryOp` refuses the symbolic `a` (`interpreter/evaluator/EvalType.java:444`, at 98838fe5bb). `WitOpr.fss`...

## Row 1434, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a whole array printed dies, 'NoClassDefFoundError: T$RTTIc': `"" u` for `u = vector[\RR64,3\](1.5)`, in …
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunArrayAsString.test`
- Notes: fixed `9c7b8e514`; full text: history, R-1434

## Row 1435, opened (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, the bounds of two matrices of one shape compare unequal, so `m[:] := n` fails, 'Can't assign indexed with bounds ([0,1] BY [0,1]) to differently-sized subarray ([0,1] BY [0,1])'; walk compares them equal and assigns
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunMatrixBoundsEquality.test`
- Notes: siblings: R-1457, R-1300, R-481. R-1457 in the library: `CompactFullRange2D` and `CompactFullRange3D` reach `Range2D`'s and `Range3D`'s `=` through a supertrait not their first (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), and their classes write no dispatch among `=`'s overloads, so `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) runs `Range`'s `=`, `false` (`:4344`), at e795b7e487. Scalar ranges list `FullScalarRange` first (`RangeInternals.fss:1300`). Fix and test: `explorations/compile-ladder/plan-41/probes/r1435/`. Met by the APL program's compiled quick check too, at `FlatArrays2.fss:128`; as `assign` it passes 7 of 7 (plan-41/probes/apl-compiled, section 4).

## Row 1436, opened (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, a generic type's generic functional method dies at a call whose own static argument names one of the type's static parameters, 'Unable to read serialized data for' a template of the calling component: C5's `a v` in `Gpt.step`, `e := c` beside `Blocks`' own `c`; walk runs it
- Reproducer: `explorations/compile-ladder/plan-41/probes/r1436/BxSameCap.fss`
- Notes: siblings: R-1458, R-1402, R-627. `STypesUtil.isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1193-1204` at f3a61e53ab) instantiates the method's own static params, then the type's lifted ones, so the second substitution captures an own argument named as a lifted param: the overloading is dropped, the call keeps none, and the code generator names `<caller>⚙$<name>⟦<own args>⟧` at the instance arrow. Not cross-component: one component shows it, both libraries, at e795b7e487. Fix: the probe's `r1436-fix.patch`, one substitution.

## Row 1437, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic declaration whose type parameter types two arguments, or a pair's two elements, is not applicable at dispatch to values of two run-time types: `both(n, s)` for `both[\T extends Object\](a: T, b: T)` beside `both(a: Any, b: Any)` runs the plain one, walk the generic
- Reproducer: `ProjectFortress/compiler_tests/XXXDispatchGenericArgumentsOfTwoTypes.test`
- Notes: siblings: R-589, R-538, R-1353. `n: Any = 1`, `s: Any = "s"`; also `pairOf[\T extends Object\](p: (T, T))` at `(1, "s")`. The dispatch method's run-time inference (`compiler/OverloadSet.java`, `generateCall`) takes a type parameter's first invariant place, a whole parameter type or a tuple's element, and requires each other place's run-time type equal to it, where the text applies any instance whose static arguments satisfy their bounds, here `T = Object`. On the base 0f595ad34f and at c11a33b179. Linked by `DispatchGenericArgumentsOfTwoTypesLink.test`. Walk's sibling is R-589.

## Row 1438, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker orders a comprising trait's dotted method by the trait's self type, not the trait type in which it appears: it accepts `object O() extends { Q, Other }` with `m(o: O)` in `trait Q comprises { O }` and in plain `Other`; compiled runs `Other`'s, walk `Q`'s
- Reproducer: none
- Notes: siblings: R-1391, R-735. A dotted method's receiver is the trait or object type in which it appears; `OverloadingChecker.plainReceiver` makes it plain only for a self type from an F-bound (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:232` at 6cf31b398c), so `Q & O`, below `Other`, is the more specific; read plain, the two are unordered and meet at `O`, which declares no `m`. At 0f595ad34f and 6cf31b398c `fortress typecheck` exits 0; compiled prints 'Other', walk 'Q'. Its repair can move the one library's count.

## Row 1439, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker reads a dotted method whose one parameter has the type `()` at another length than one with no parameters: it accepts `object Both() extends { Wide[\()\], Nullary }`, `m(x: I)` in `Wide[\I\]` beside `m()` in `Nullary`, then refuses `Both().m()` as ambiguous
- Reproducer: none
- Notes: siblings: R-1382. `OverloadingChecker.tupleParamSpread` spreads a tuple of two or more elements only (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:242` at 6cf31b398c), so the domains are `(Wide[\()\], ())` and `Nullary`, which exclude by their lengths. At 0f595ad34f and 6cf31b398c `fortress typecheck`: 'Ambiguous method invocation Both.m: of the declarations applicable to an argument of type (), none is more specific than every other: I->ZZ32; ()->String.' Walk prints 1, `Wide`'s (R-735).

## Row 1440, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a generic trait's two dotted methods of one name that meet where its type parameter is a pair: `m(x: I): ZZ32` beside `m(a: ZZ32, b: ZZ32): String` in `trait W[\I\]`, read at `(W[\I\], I)` and `(W[\I\], ZZ32, ZZ32)`, which exclude by their lengths
- Reproducer: none
- Notes: siblings: R-1382. With `m(x: ZZ32): String` in place of the second, the checker refuses the trait, 'Invalid overloading of m in trait W'. An object that extends `W[\(ZZ32, ZZ32)\]` is refused since `tupleParamSpread` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:242` at 6cf31b398c), but no such object need exist. At 0f595ad34f and 6cf31b398c `fortress typecheck` exits 0 on the trait beside `object S() extends W[\String\]`; walk prints 'two' for `S().m(1, 2)`.

## Row 1441, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: the compiled checker refuses the APL grammar's binding template, `(fn (a, b) => (r))((e))` as expanded, in the APL program's sized `step` and `adam`: 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2-66`, though the form written in a program checks
- Reproducer: explorations/compile-ladder/plan-40/decision-d/apl/run.sh
- Notes: siblings: R-1428, R-1063, R-290. The expansion drops the parentheses that the template writes round a gap, so `((e))` arrives unparenthesized and the tight juxtaposition's rule for an applied function expression (`impls/Operators.scala:341-348`) does not fire: `ExprFactory.makeInParentheses` makes a `TemplateGapExpr` unparenthesized (`ExprFactory.java:1978-1981`), and `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`), at f3a61e53ab. A compile meets it behind R-1063. Fix and test: `explorations/compile-ladder/plan-41/probes/apl-compiled/r1441.patch`.

## Row 1442, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `tests/ExportAlignedMembersWalk.fss`, which the checker accepts since `truncate(-2.5)` resolves to `RR64`'s truncate, dies at run time with `java.lang.IndexOutOfBoundsException`, where walk runs it to its end
- Reproducer: `ProjectFortress/tests/ExportAlignedMembersWalk.fss`
- Notes: siblings: 1396. `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>` at 1e0356d39f, the program listed under `one`: verdicts.tsv 'FAIL run exit 1: java.lang.IndexOutOfBoundsException'; under the prelude the compile stops with 4 errors. The failing construct and its site are not traced.

## Row 1443, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a constant that the numeral fold makes negative with a radix point is refused at `RR32`: `r: RR32 = 0.25 - 0.75` gives 'RHS expression type RR64 is not assignable to LHS type RR32', where the numeral `-0.5` converts and the compiled checker converts the constant
- Reproducer: `ProjectFortress/tests/XXXFoldedNegativeConstantAtRR32Walk.fss`
- Notes: siblings: 1375, 956, 1399. The fold writes the constant as prefix minus on its folded numeral, `-(0.5)` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`), which walk evaluates at `RR64` before the minus. Written as one numeral, `-0.5`, the constant passes both paths but reaches a program's own type through its numeral coercions, which literals.tex, "Literals", refuses (`tests/NumeralFoldedNegativeOwnTypeRefusedWalk.fss`; climb batch 40b rung N, reverted by its skeptic). Workaround: write the numeral `-0.5`.

## Row 1444, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker meets a `ZZ32` value and a float numeral at `RR64` in an array literal or a join, but at one type parameter at their union, the value unconverted: `[k 2.5]` is an `RR64[2]`, `firstA(k, 2.5)` for `firstA[\T\](x: T, y: T): T` an `OR(ZZ32,RR64)`
- Reproducer: none
- Notes: siblings: 1373, 1413, 1415. A literal's element type is chosen as a type parameter's arguments are (aggregate.tex). The candidates tie, `QQ` and `RR64` for `k` and 2.5: `numeralMeeting` (`impls/Functionals.scala`) reads the numeral at its default there, as row 1413 reads 2.5's tie, but the promotion in `checkApplicableWithCoercion` reads numerals only where numerals alone fix the parameter, so the union instance stands. The same with 3000000000 at `OR(ZZ32,ZZ64)`. Walk gives `RR64` 3.0 and `ZZ64` 3. `FORTRESS_LIBRARY=one fortress typecheck` of `x1 = firstA(k, 2.5); y1: String = x1`: 'Right-hand side has type OR(ZZ32,RR64), but declared type is String.'

## Row 1445, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a generic object's own generic functional method called with its static argument written stops where a top-level function of its name is overloaded with it: `glue[\4\](a, b)` beside `glue[\nat e\](x: ZZ32, y: ZZ32)`, 'Failed to find any matching overload'
- Reproducer: ProjectFortress/tests/XXXGenericObjectFunctionalMethodStaticArgOverloadedWalk.fss
- Notes: siblings: R-1423. The method is `glue[\nat e\](self, b: Bx[\r,e\])` of `object Bx[\nat p, nat r\]`. R-1423's fix makes its instance at the written arguments a closure at the object's symbolic static arguments (`OverloadedFunction.ownArgsInstance`, at a840981315), which runs where it is the call's one instance; in an overloaded function the dispatch (`bestMatchInternal`) matches the arguments against its symbolic domain `(Bx[\p,r\], Bx[\r,4\])`, which no value matches. The base stops too, 'Unification error'. The compiled checker accepts the program.

## Row 1446, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads, within one component, a top-level function that overlaps a self-typed trait's functional method with neither more specific and nothing at their meet: `glom(x: Ww, y: Any)` beside `glom(self, other: T)` of `trait AddG[\T extends AddG[\T\]\]`, `object Ww extends AddG[\Ww\]`
- Reproducer: ProjectFortress/tests/XXXTopLevelBesideSelfTypedMethodOverlapRefusedWalk.fss
- Notes: siblings: R-1427, R-1385. The two overlap at `(Ww, Ww)` only, where no declaration of its own lies; a functional method and a function are judged by the Meet Rule for functions. Walk prints 'plain' for `glom(Ww, Ww)` on the base (0f595ad34f, empty caches) and on 90925342f0; the compiled checker refuses the program, 'Invalid overloading of glom'. Mechanism not traced.

## Row 1447, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: FIXED. Class: implementation gap (walk).
- Claim: under walk an array literal that writes the array type's whole list of static arguments is refused, 'An array literal's static argument is its element …
- Reproducer: `ProjectFortress/tests/ArrayLiteralWholeStaticArgsWalk.fss`
- Notes: fixed `6c678da92`; full text: history, R-1447

## Row 1448, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under the one library the compiled checker refuses every program that imports `List.{...}` and `Map.{...}`: `List`'s `singleton[\E\](e: E): List[\E\]` and `Map`'s `singleton[\Key, Val\](k: Key, v: Val): Map[\Key, Val\]` break the Return Type Rule; walk loads and runs such a program
- Reproducer: none
- Notes: siblings: R-1287, R-1147. `FORTRESS_LIBRARY=one bin/fortress typecheck` on a component that imports both and whose run() only prints, at 64cdc68266: 'For singleton, the return type of [\Key, Val\](Key, Val)->Map.Map[\Key,Val\] @ Library/Map.fsi:96:1-50 should be a subtype of the return type of [\E\]E->List.List[\E\] @ Library/List.fsi:132:1-134:50'. A pair is an E, so Map's declaration is the more specific. Also on tests/CovariantCollectionArmsWalk.fss once its :88 reads through a typecase. No workaround tried.

## Row 1449, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker accepts a numeral with a radix point, written or folded, that rounds to an infinity at `RR64` where it is an operand of `RR64`'s `+` or prefix `-`: `(1.5 TIMES 10^400) + d` for `d: RR64`, and `w: RR64 = -1.5 TIMES 10^400`, but refuses one at a receiver
- Reproducer: none
- Notes: siblings: R-1376, R-980, R-1375. `FORTRESS_LIBRARY=one bin/fortress typecheck` exits 0 on `ProjectFortress/tests/NumeralFoldedInfinityAtOperandWalk.fss`, `NumeralFoldedInfinityNegatedWalk.fss` and `NumeralPointInfinityAtOperandWalk.fss`, and on `NumeralFoldedInfinityAtReceiverWalk.fss` reports 'The numeral (150…0.0) rounds to infinity in RR64.', at 64cdc68266; walk refuses all four. The fold writes the negative constant as prefix minus on the numeral (`IntegerLiteralFoldingVisitor.written`). Not traced. Its gated expected failure is left to the checker's rung.

## Row 1450, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a two-dimensional array literal of one column, or whose rows are one-dimensional arrays, is built as one vector: `[1; 2; 3]`, and `[u; v]` for `u = [1 2]`, `v = [3 4]`, untyped and at a declared `ZZ32[4]`, where the text gives rows
- Reproducer: `ProjectFortress/tests/XXXArrayPasteVectorRowsWalk.fss`
- Notes: siblings: R-106, R-107, R-1412. The text writes a two-dimensional literal's rows apart with semicolons and pastes an element that is an array. Walk's paste (`IUOTuple`) stacks along one axis: `[u; v]` reads `w[3]` as 4 and `w[1, 0]` finds no subscript, and `[1; 2; 3]` reads `c[2]` as 3. On the base 0f595ad34f untyped `[u; v]` stopped, 'Can't infer element type for array construction' (R-1412); since R-1412's fix it is the vector too. At `ZZ32[2,2]` or `ZZ32[3,1]` the binding leaves the name unbound ('undefined variable'); `[u 5; v 6]` stops, untyped 'Can't infer element type', at `ZZ32[2,3]` 'Unification error ... got arg (0,0)'. Not traced.

## Row 1451, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a quotient of integer numerals that the fold leaves, whose denominator is beyond `ZZ32`'s range, is not converted at a float type: `x: RR64 = 1/3000000000` gives 'RHS expression type QQ is not assignable to LHS type RR64', and `g(1/3000000000)` for `g(x: RR64)` 'got arg QQ'
- Reproducer: `ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss`
- Notes: siblings: R-1399, R-1374. The fold leaves the quotient one exact constant, which converts as a numeral does at a number type. Walk carries a quotient's exact value with an `int` denominator: `Numerals.quotientAt` and `Numerals.quotient` (`interpreter/evaluator/values/Numerals.java`, at e55b5bbac3) keep the plain `QQ` where the denominator exceeds 2147483647, and `simpleDoubleArith.numeralToDouble` takes the denominator as an `int` base to an `int` power. Both places refuse on the base 0f595ad34f and at e55b5bbac3; `g(3000000001/2)` converts at e55b5bbac3. Workaround: write the value with a radix point.

## Row 1452, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker types a quotient of integer numerals that the fold leaves as a `QQ` value, not as a constant whose default is `QQ`, at a call, a join and an array literal's element: `k(7/2)` runs `k(x: Any)` beside `k(x: RR64)`, and `b: RR64[2] = [1/2 1]` is refused
- Reproducer: none
- Notes: siblings: R-1374, R-1399, R-1416. A folded quotient converts as a numeral does: `k(7/2)` runs `k(x: RR64)`, `two(7/2, 2.5)` for `two[\T\](a: T, b: T)` and `if c then 2.5 else 7/2 end` take `RR64`, and at a typed array place it converts into the element type. Compiled on the base 0f595ad34f: 'k(7/2): k Any QQ 7/2', 'two(7/2, 2.5): QQ 7/2, QQ 5/2'; on climb batch 40b's merged code, after R-1374's fix, 'k(7/2): k Any', 'two(7/2, 2.5): QQ'; its gate's step 7: `tests/NumeralJoinQuotientWalk.fss:18` gives `QQ` 7/2, and `tests/FoldedQuotientAtParameterWalk.fss:15`, `:17` are refused, 'Right-hand side has type Array1[\OR(QQ,RR64),0,2\]'. Walk runs all.

## Row 1453, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a radix-point numeral, written or folded, that rounds to an infinity at `RR64`, its default, is that infinity with no error at a local binding of type `Any` or `Number` and in a tuple bound without a type: `x: Any = 1.5 TIMES 10^400` and `t = (1.5 TIMES 10^400, 1)`
- Reproducer: `ProjectFortress/tests/XXXNumeralInfinityAtDefaultPlacesWalk.fss`
- Notes: siblings: R-1376, R-980. These places take the numeral's default, where the text refuses one that rounds to an infinity. Walk binds them through `Numerals.plain` (`LHSEvaluator.java:344`, `:173`; `BaseEnv.java:333`, at e55b5bbac3), and `Numerals.atDefault` refuses only a numeral, not one inside a tuple, so a top-level tuple and an untyped local one bind `(Infinity,1)`; an assignment at `Any` binds `Infinity` too. A top-level binding of type `Any` is refused. Both on the base 0f595ad34f and at e55b5bbac3.

## Row 1454, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses two generic declarations whose return types compute sizes from their static parameters where the more specific one's instance makes the two one written form: `f[\nat c\](x: Bx[\c\], y: Bx[\c\]): Bx[\c c\]` beside `f[\nat a, nat b\](x: Bx[\a\], y: Bx[\b\]): Bx[\a b\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXReturnTypeRuleSizeArithCompiled.fss`
- Notes: siblings: R-1361, R-1433, R-767. At the more specific declaration's arguments the other's instance has `a` and `b` at `c`, so its return type is `Bx[\c c\]`, the same written form (sizes compare by written form, the curator's rule). Both checkers refuse it, under both libraries: 'For f, the return type of [\nat c\](Bx[\c\], Bx[\c\])->Bx[\c c\] ... should be a subtype of the return type of [\nat a, nat b\](Bx[\a\], Bx[\b\])->Bx[\a b\]', also at `a + b` and `c + c`; at `Bx[\a\]` and `Bx[\c\]` it accepts. Walk loads and runs the pair since R-1361's fix (`tests/ReturnTypeRuleSizeArithWalk.fss`), and refuses `Bx[\a + b\]` beside `Bx[\c c\]`. Not traced.

## Row 1455, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops on a generic object whose `extends` clause gives a trait a size computed from the object's own sizes, as `Sized[\p r\]` or `Sized[\p + 2\]`: 'CompilerError: Only emitting RTTI for types right now'; walk runs it
- Reproducer: `ProjectFortress/tests/ExtendsClauseSizeArithWalk.fss`
- Notes: siblings: R-1361, R-406. Step 7 of climb batch 40b's gate, both libraries: `object Blocks[\nat p, nat r\]() extends Sized[\p r\] end` and `object Padded[\nat p\]() extends Sized[\p + 2\] end` stop `fortress compile` in the RTTI class writer's static arguments (`compiler/codegen/CodeGen.java:7745`, at 8f138278c7), which emit an `IntArg` only as a size parameter of the type or a literal size, not as a sum or a product: read in the code. Not traced further. Walk runs it since R-1361's fix.

## Row 1456, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses `1.0 / 3000000000.0`, which the fold writes as `1.0 / 3000000000`, 'Ambiguous coercion in call to operator /' between `(QQ, QQ)->QQ` and `(RR32, RR32)->RR32`, at `assert`'s parameter of type `Any`; the base refuses it too
- Reproducer: `ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss`
- Notes: siblings: R-1451, R-1374, R-1452. The fold's radix-point form `p.0 / d` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:247-248`): `numeralTie` (`scala_src/typechecker/impls/Functionals.scala`) reads `1.0` at `RR64` and `3000000000` at `ZZ64`, which no `/` takes. `FORTRESS_LIBRARY=one bin/fortress compile` of the file, on the base `0f595ad34f` and at `235febbc74` alike: 'Ambiguous coercion in call to operator /' at `:9:15-16` and `:10:29-30`. Its first case, `1/(0/1)` (`tests/RationalTest.fss:34`), fixed by `235febbc74`: the fold's constant `0 / 1` (`:232-233`, read back `:178-185`), placed at `RR32` by `placedAt`, went unread by `numeralTie`.

## Row 1457, opened (changed after the landing)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an object that reaches a trait's more specific overload of an inherited method through a supertrait not its first runs the wider body where a call reaches it at the wider declaration from another component: `pairKind(self, other: Narrow)` loses to `pairKind(self, other: Wide)`
- Reproducer: `explorations/compile-ladder/plan-41/probes/r1435/tests/OverloadThroughLaterSupertrait.fss`
- Notes: siblings: R-1435, R-1307. A type's class extends its first supertrait's class only (`CodeGen.java:5970`, `:7017` at f3a61e53ab) and writes a dispatch among a method's overloads only for a name it declares itself (`dumpOverloadedMethodChaining`, `:1850-1867`). Functional and dotted methods, either library: the probe's `probes/OverloadLaterPrint.fss` (prelude) and `probes/ExpOrdMain.fss` (one library) at e795b7e487. In one component the caller's dispatch hides it for a functional method. Walk runs the narrower one. The probe's `fix.patch` repairs it where no declaration or domain names a static parameter; a generic object stays (`probes/ExpGenMain.fss`).

## Row 1458, opened (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters: `glue(a, b)` at `a: Bx[\e,m\]` in `glueAt[\nat e, nat m\]`, for `Bx[\nat p, nat r\]`'s `glue[\nat e\]`; walk runs it
- Reproducer: `explorations/compile-ladder/plan-41/probes/r1436/XXXGenericFunctionalMethodReceiverArgOwnName.fss`
- Notes: siblings: R-1436, R-627. '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])', for `glue` and for `a b`, both libraries, at e795b7e487; walk prints PASS. Read in the code, not traced: `inferLiftedStaticParams` (`scala_src/useful/STypesUtil.scala:1103` at f3a61e53ab) puts the receiver's arguments into an arrow that still binds the method's own `e` (`inferStaticParamsHelper`, its step 7), which captures the argument `e`. Workaround: rename the caller's static parameter.

## Row 1459, opened (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic function whose body is `cast[\T\](())` compiles, and its class fails the JVM's verification as it loads, 'VerifyError: Operand stack underflow': `w[\T\](): T = cast[\T\](())`, used as a witness in a `typecase`, on either library; walk runs it
- Reproducer: `explorations/perf-probes/unboxed-store/UnitCastWitness.fss`
- Notes: siblings: R-1080. `bin/fortress compile UnitCastWitness.fss`, rc=0, then `run UnitCastWitness`: at `the_function()` @3 `invokeinterface`, 'Attempt to pop empty stack.', bytecode `b200 14b9 0019 0200 b0`, rc=1, against the prelude and with `FORTRESS_LIBRARY=one`, at e795b7e487: the call pushes no argument for `()`. Walk prints 'a ZZ32 witness'. One form seen. The library's own witness body, `throw ForbiddenException(CallerViolation)`, loads. Not traced.

## Row 1460, opened (changed after the landing)

- Section: 15. Performance and program shape. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of a generic function at a size opened at run time, as `reflect(n)` gives, makes a fresh instance table at each call, so each call finds its callee's class by `RTHelpers.loadClosureClass`'s miss path: 21 % of C4's compiled step
- Reproducer: `explorations/perf-probes/microgpt-compiled/run.sh`
- Notes: `run.sh <tree> build c4h`, `shadows`, `steps c4h 1 40 count-c4h cn`: 'calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623' in 40 steps, at e795b7e487. `CodeGen.openedSizeCall` emits `NEW BAlongTree` at the call (`CodeGen.java:9795-9797`); the two other sites keep the table in a static field (`:2966-2979`, `:3806-3816`). A miss mangles the name by regular expressions and searches `InstantiatingClassloader.history`, a `Vector`, linearly (`:110`, `:261`). The calls are `Array1`'s `opr[r: Range[\ZZ32\]]` under the row views' `[:] :=`. A static table took 5.75 ms off C4h's 27.7 ms step at one thread (its REPORT.md, section 4, on 8f138278c7). Speed only. From `c27be39363`.
