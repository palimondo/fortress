<!-- The record-landing workflow's evidence of the gap ledger: each row that bec5d583c..269de2a65 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 115, 844, 871, 1025, 1087, 1130, 1264
- rewritten: 770, 1151, 1157, 1257, 1295, 1296
- closed as FIXED: 1098, 1105, 1141, 1143, 1163, 1240, 1247, 1248, 1252, 1256, 1259, 1260, 1265, 1266, 1302
- opened: 1306, 1307, 1308, 1309, 1310, 1311, 1312, 1313, 1314, 1315, 1316, 1317, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330, 1331

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 115, noted

- Section: 3. Traits, objects and components. Status: POSITIVE-VERIFIED. Class: —.
- Claim: value traits work, and a reference object extending a value trait is rejected: the trait rule is the one valueness rule that is enforced
- Reproducer: `ProjectFortress/tests/NonValueBelowValueTypeWalk.fss`
- Notes now: The good case runs (`a.area + b.area = 18.0`, `Sq(3.0) SEQV Sq(3.0) = true`), though both instances print as `Shape(area=9.0)`, the inherited getter's rendering; `object Bad(s: RR64) extends Shape` gives `Bad: non-value subtype of value type Shape`. The check passes only the symbolic type of a type parameter (`FTraitOrObject.enforceValueness`, at fcdf7bc2da). Object valueness is not enforced (R-112). The compiled checker refuses it too, in walk's words, since `TypeHierarchyChecker.checkDeclComprises` reads the modifier (`compiler_tests/XXXNonValueBelowValueTraitChecker.test`). full text: history, R-115
- The notes gained: The compiled checker refuses it too, in walk's words, since `TypeHierarchyChecker.checkDeclComprises` reads the modifier (`compiler_tests/XXXNonValueBelowValueTraitChecker.test`).

## Row 770, rewritten (claim, status, class, notes) (changed after the landing)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: CONTESTED at the base, NEGATIVE-VERIFIED. Class: implementation gap (specification).
- Claim: the export section's note 2 says that a component trait's method without a body satisfies an api's method that is not `abstract` where each type its `comprises` clause lists defines it, against the export check, which rightly refuses `num(self): ZZ32` in `trait Q comprises { R }`
- Claim at the base: the compiled export check refuses an api whose trait declares a method, not `abstract`, that the component's trait declares without a body, even where each type that its `comprises` clause lists defines it: `num(self): ZZ32` in `trait Q comprises { R }`, `object R` defining it; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`
- Notes now: The refusal is the team's 2012 rule: `9f26d81d64` (Tristan King, "Bug fix: enforcement of abstract") made `equalMember` compare `abstract` (`ExportChecker.scala:1009-1020`, at 997e7f2ed6), which `AbstractDesugarer` puts on a bodiless method, and `aadfc4befe` wrote `abstract` in the api where the component's method had no body (`explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md`, 3.1 and 4). The curator let it stand on 2026-12-08. Note 2 (`source-code.tex:461-467`, at 997e7f2ed6) is a 2009 `\note`, hidden in a release build. The test pins the right refusal, though its `XXX` name reads it as a gap. Workaround: `abstract` on the api's method.
- The notes gained: The refusal is the team's 2012 rule: `9f26d81d64` (Tristan King, "Bug fix: enforcement of abstract") made `equalMember` compare `abstract` (`ExportChecker.scala:1009-1020`, at 997e7f2ed6), which `AbstractDesugarer` puts on a bodiless method, and `aadfc4befe` wrote `abstract` in the api where the component's method had no body (`explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md`, 3.1 and 4). The curator let it stand on 2026-12-08. Note 2 (`source-code.tex:461-467`, at 997e7f2ed6) is a 2009 `\note`, hidden in a release build. The test pins the right refusal, though its `XXX` name reads it as a gap. Workaround: `abstract` on the api's method.; they lost: siblings: R-739, R-727, R-815, R-835. The component's declaration takes `abstract` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`), the api's not, and `equalMember` compares the modifiers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:969`): so also a dotted method, and with no object or `comprises` clause. It turns on w...

## Row 844, noted

- Section: 3. Traits, objects and components. Status: CONTESTED. Class: deliberate (checker).
- Claim: the compiled export check compares an object's value parameter by its modifiers other than `var`, so a component's `object O(var x: ZZ32)` satisfies its api's `object O(x: ZZ32)`, where the export rule asks a satisfying object declaration for the same header
- Reproducer: `ProjectFortress/compiler_tests/ExportVarObjectParameter.test`
- Notes now: siblings: R-829, R-838, R-839. `equalParams` drops `Modifiers.Var` on both sides (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:694`), so `OneShot( var canTryIt : Boolean )` matches its api (`Library/OneShotFlag.fss:15`). The text: a satisfying declaration "has the same header" (`source-code.tex:392-394`; also `basic/components/apis.tex:256`), and an object's header holds its value parameters with their modifiers (`basic/objects.tex:104-109`). Unsettled: whether the rule compares that `var`, which without `settable` only affects implementations (`traits.tex:759-761`). The checker accepts, so no gated test holds the text's rule.
- The notes gained: (`source-code.tex:392-394`;; they lost: (`source-code.tex:373-375`;

## Row 871, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled overloading check reads no `where` constraint on a function's own static parameter as a bound: it accepts `pick[\U\](u: U): String where { U extends Named }` beside `pick(z: ZZ32): String`, but refuses the pair with `U extends Named` in the header, 'Invalid overloading of pick'
- Reproducer: none
- Notes now: siblings: R-787, R-537. By P-151 a `where` condition on a function's own static parameters bounds them, so each `where` pair gets its header twin's answer. `bin/fortress compile` accepts the `where` pick pair, whose run prints 'named cat', 'int', as walk's; the header pair: 'Invalid overloading of pick … [\U extends Named\]U->String'. The `h` pair, `A excludes { B }`, is refused with `where`, 'There are multiple declarations of h …', which walk loads and runs by each clause (`tests/GenericWhereOverloadsSameParamNameWalk.fss`); with header bounds the checker accepts it, then R-537's 'duplicate entry'. Programs: `rung-codegen-where/SKEPTIC.md` 6. R-677, fixed: the clause as a bound in a body.
- The notes gained: gets its header twin's answer. `bin/fortress compile` accepts the `where` pick pair, whose run prints 'named cat', 'int', as walk's; the header pair: 'Invalid overloading of pick … [\U extends Named\]U->String'. The `h` pair, `A excludes { B }`, is refused with `where`, 'There are multiple declarations of h …', which walk loads and runs by each clause (`tests/GenericWhereOverloadsSameParamNameWalk.fss`); with header bounds the checker accepts it, then R-537's 'duplicate entry'. Programs: `rung-codegen-where/SKEPTIC.md` 6.; they lost: should get its header twin's answer. Programs `SkWhereOverload*` (`explorations/compile-ladder/rung-codegen-where/SKEPTIC.md` section 6). `bin/fortress compile` accepts the `where` pick pair, whose run prints 'named cat', 'int', as walk's does; the header pair: 'Invalid overloading of pick … [\U extends Named\]U->String'. The `h` pair, `A excludes { B }`, is refused with `where`, 'There are mul...

## Row 1025, noted

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an array literal assigned to a variable of an array type is not built into an array: `t := [7 8]` for `var t: ZZ32[2]` stops with `Type mismatch assigning (7,8): (ZZ32,ZZ32) (type (ZZ32,ZZ32)) to t (type Array1[\ZZ32,0,2\])`
- Reproducer: `ProjectFortress/tests/XXXArrayLiteralAssigned.fss`
- Notes now: siblings: R-49, R-104, R-142. Only a declaration builds the paste: `LHSEvaluator.forLValue` in a block, the variable's cell and `BuildEnvironments.forVarDecl4` at the top level; an assignment compares the paste with the variable's type. The same at a top-level `var` and at a local one. Workaround: bind the literal to an immutable name of the type and assign the name. An array literal inside a tuple is built at an assignment, as at a declaration: `u := ([7 8], 9)` for `var u: (ZZ32[2], ZZ32)` binds the array (`Coercions.coerceTuple`, climb batch 38c rung E, its SKEPTIC.md section 4).
- The notes gained: An array literal inside a tuple is built at an assignment, as at a declaration: `u := ([7 8], 9)` for `var u: (ZZ32[2], ZZ32)` binds the array (`Coercions.coerceTuple`, climb batch 38c rung E, its SKEPTIC.md section 4).

## Row 1087, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: under the compiler's prelude, a matrix type `RR64[n,n]` at a declared return type crashes the compiled checker, 'Not in the trait table: CompilerLibrary.Array2': the type names an `Array2` that the prelude does not declare
- Reproducer: `ProjectFortress/tests/wrongOverload.fss`
- Notes now: siblings: R-626. `cd ProjectFortress && ../bin/fortress compile tests/wrongOverload.fss` (the team's walk test; `mkMatrix[\nat n\]() : RR64[n,n]`, `:45`): 'RuntimeException: Not in the trait table: CompilerLibrary.Array2'. The name carries its api, so the trait table's search by the prelude's names does not apply (`TraitTable.scala:105`). With `FORTRESS_LIBRARY=one` the checker reaches the program and reports static errors, 'Ill-formed type: Matrix[\N,n,m\]' first. Until the switch-over. `RR64[3]` at a parameter type, or in an `extends` entry as `object O extends Holder[\RR64[3]\]`, crashes alike: 'Not in the trait table: CompilerLibrary.Array1' (probes at 2a146e364 and bea7b62fae).
- The notes gained: CompilerLibrary.Array2'. The name carries its api, so the trait table's search by the prelude's names does not apply (`TraitTable.scala:105`). With `FORTRESS_LIBRARY=one` the checker reaches the program and reports static errors, 'Ill-formed type: Matrix[\N,n,m\]' first. Until the switch-over. `RR64[3]` at a parameter type, or in an `extends` entry as `object O extends Holder[\RR64[3]\]`, crashes alike: 'Not in the trait table: CompilerLibrary.Array1' (probes at 2a146e364 and bea7b62fae).; they lost: CompilerLibrary.Array2', the file's first error in the compile ladder since its baseline. The name carries its api, so the trait table's search by the prelude's names does not apply (`TraitTable.scala:105`). With `FORTRESS_LIBRARY=one` the checker reaches the program and reports static errors, 'Ill-formed type: Matrix[\N,n,m\]' first. Until the switch-over. `RR64[3]` at a parameter type crashes...

## Row 1098, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a call of an api function that its component meets only by a wider declaration dies, 'NoSuchMethodError', naming the api …
- Claim at the base: on the compiled path a call of an api function that its component meets only by a wider declaration dies, 'NoSuchMethodError', naming the api declaration's own method: `pick(k)` for `k: ZZ32`, with an api's `pick(x: ZZ32)` and `pick(x: Object)` met by `pick(x: Object)`
- Reproducer: `ProjectFortress/compiler_tests/CoverWiderCall.test`
- Notes now: fixed `aa0f065bd`; full text: history, R-1098
- The notes gained: fixed `aa0f065bd`; full text: history, R-1098; they lost: siblings: R-1265, R-1266, R-834, R-769. Settled by the curator: the export check keeps its cover, the component's wider declaration meeting an api declaration that a wider exported one covers (`uncoveredDeclarations`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621` at 14ce42e55); the call, which names the chosen declaration's descriptor (`CodeGen.java:45...

## Row 1105, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an array literal inside a tuple bound at a tuple type that names an array type is not built: `t: (ZZ32[2], ZZ32) = ([1 2], 3)`, and `(arr, …
- Claim at the base: under walk an array literal inside a tuple bound at a tuple type that names an array type is not built: `t: (ZZ32[2], ZZ32) = ([1 2], 3)`, and `(arr, n): (ZZ32[2], ZZ32) = if flag then ([4 5], 6) else ([7 8], 9) end`, stop at load, 'Type mismatch binding ((1,2),3) ...'
- Reproducer: `ProjectFortress/tests/TypedTupleArrayLiteralWalk.fss`
- Notes now: fixed `d371fc0b9`; full text: history, R-1105
- The notes gained: fixed `d371fc0b9`; full text: history, R-1105; they lost: siblings: R-142. Walk builds an array literal only where it is the whole value at an array type (`interpreter/env/LazilyEvaluatedCell.java:71-74`); `Coercions.coerceTuple` (`interpreter/evaluator/values/Coercions.java:317-334`) converts a tuple element by coercion and finds none for an array literal. The tuple binding over an `if` reaches it since its temporary is declared at the names' types (...

## Row 1130, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call between a generic and a plain declaration depends on the state of the caches: from caches that hold no analyzed entry of the api `Executable`, `f(a, b)` on two `ZZ32` runs `f[\T\](x: T)` over the plain `f(x: ZZ32, y: ZZ32)`
- Reproducer: none
- Notes now: siblings: R-996. On `4b0e3abd6a`, under the prelude, `tests/OverloadSingleParamUnbounded.fss` compiled into a copy of the caches the library order leaves fails its second assert, 'FAIL: 1 =/= 2; f(a, b) on two ZZ32 values runs the declaration of two parameters' (8 of 8 compiles); after any other program's compile, as `tests/fib.fss`'s, has written `analyzed_cache/Executable-<hash>.tfi`, its compile runs the plain `f` and prints PASS. Walk passes it. No site traced. Not reproduced at bec5d583c4, from the base build's caches (`explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, section 5); the gate's step 7 lists it under the one library.
- The notes gained: Not reproduced at bec5d583c4, from the base build's caches (`explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, section 5); the gate's step 7 lists it under the one library.; they lost: The gate's step 7 compiles each program from its pristine caches (`explorations/coordinator/tools/suite-compiled/run.sh`) and leaves this program out of its list.

## Row 1141, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call dispatches only over the declarations of the component of the declaration that the checker names and the call's statically applicable …
- Claim at the base: a compiled call dispatches only over the declarations of the component of the declaration that the checker names and the call's statically applicable ones, so a more specific declaration of another component never runs: `s: S = Vo; choose(s)` runs `choose(s: S)`, not the imported `choose(v: V)`
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentDispatch.test`
- Notes now: fixed `aa0f065bd`; full text: history, R-1141
- The notes gained: fixed `aa0f065bd`; full text: history, R-1141; they lost: P-181 asks a compiled call to dispatch over every visible declaration of the name that its arguments can reach, whichever component declares it. `choose(s: S)` from api `CovPa`, `choose(t: T)` and `choose(v: V)` from `CovPb`, beside it in the folder: compiled it prints 'FAIL: the body at S ran', walk 'PASS BothResult'. The same with the unit's own `choose(s: S)` and `choose(t: T)` and an import...

## Row 1143, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call of a tie that a `comprises` clause covers, among declarations of two components, runs the body of the first tied declaration by place, …
- Claim at the base: a compiled call of a tie that a `comprises` clause covers, among declarations of two components, runs the body of the first tied declaration by place, so the order of the apis' file names decides it: `choose(m)` at `m: M = Vo` runs `choose(s: S)` or `choose(v: V)`
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentCoveredTie.test`
- Notes now: fixed `aa0f065bd`; full text: history, R-1143
- The notes gained: fixed `aa0f065bd`; full text: history, R-1143; they lost: siblings: R-1141. P-181: the order of declarations never decides a call, and a compiled call dispatches over every visible declaration that its arguments reach. `CovUse` imports `choose(s: S)` from `CovPa`, `choose(t: T)` and `choose(v: V)` from `CovPb`, and prints 'FAIL' compiled; `CovUseQ.fss`, the same with the apis named `CovQb` and `CovQa`, prints 'PASS BothResult'. Walk prints 'PASS BothR...

## Row 1151, rewritten (claim, status, notes)

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED at the base, NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the checker refuses a numerals' array literal whose numerals' default is not the declared element type, which fixes their type: `g: RR64[3] = [0 1 3]`, 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', and `q: QQ[2] = [0.5 1.5]`; walk binds both
- Claim at the base: against the one library the checker refuses a numerals' array literal whose numerals' default type is not the declared element type: `g: RR64[3] = [0 1 3]`, 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', and `q: QQ[2] = [0.5 1.5]`; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/XXXNumeralArrayLiteralWiderElement.test`
- Notes now: siblings: 1245, 1295. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f), with no use of the binding's declared type; walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). The curator decided on 2026-12-08 that a typed binding's declared array type fixes its literal's numerals at its element type. The repair passes the declared element type, an expected type, to the literal's numerals.
- The notes gained: 1245, 1295. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f), with no use of the binding's declared type; walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). The curator decided on 2026-12-08 that a typed binding's declared array type fixes its literal's numerals at its element type. The repair passes the declared element type, an expected type, to the literal's numerals.; they lost: 1245. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f); walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). It turns on whether a binding's declared array type fixes its literal's numerals' type: the numeral rule fixes one at a place whose declared type has a coerci...

## Row 1157, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an object whose `opr` static parameter names its own operator method stops at instantiation: for `object Opv[\opr ODOT\](v: ZZ32)` with `opr ODOT(self, other: Opv[\ODOT\]): ZZ32 = v`, `Opv[\+\](3)` stops, 'Missing value: +', a second with a `NullPointerException`; compiled, it runs
- Claim at the base: under walk, an object whose `opr` static parameter names its own operator method dies at instantiation: `Opv[\+\](3) + Opv[\+\](4)` for `object Opv[\opr ODOT\](v: ZZ32)` with `opr ODOT(self, other: Opv[\ODOT\]): ZZ32 = v` stops with `NullPointerException`; compiled, it gives 3
- Reproducer: `ProjectFortress/tests/XXXOprParamMethodWalk.fss`
- Notes now: The generic registers its functional method at load under `ODOT`; an instance's methods are the declaration with `ODOT` read as `+`, and the pending flush looks `+` up in the component's top level, which holds none (`interpreter/evaluator/types/FTraitOrObjectOrGeneric.java:161`, from `FTypeGeneric.flushPendingTraitFMs`, `types/FTypeGeneric.java:96-105`, at bec5d583c). The flush nulls its entry before the throw, so the next instantiation meets the null. The cure adds an instance's renamed operator method to its name's overload set at run time, beyond the flush. Compiled, the sum of two is 3: `compiler_tests/OprParamOnlyObjectCompiled`.
- The notes gained: The generic registers its functional method at load under `ODOT`; an instance's methods are the declaration with `ODOT` read as `+`, and the pending flush looks `+` up in the component's top level, which holds none (`interpreter/evaluator/types/FTraitOrObjectOrGeneric.java:161`, from `FTypeGeneric.flushPendingTraitFMs`, `types/FTypeGeneric.java:96-105`, at bec5d583c). The flush nulls its entry before the throw, so the next instantiation meets the null. The cure adds an instance's renamed operator method to its name's overload set at run time, beyond the flush. Compiled, the sum of two is 3: `compiler_tests/OprParamOnlyObjectCompiled`.; they lost: 'Cannot invoke ...FTraitOrObjectOrGeneric.finishFunctionalMethods() because "tt" is null' at `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTypeGeneric.java:101`, reached from `GenericConstructor$Factory.make` (`interpreter/evaluator/values/GenericConstructor.java:58`). The specification lets an object declare an operator method for its `opr` parameter and use it. Compiled,...

## Row 1163, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a postfix operator after the exponentiation of a subscripted element, `a[1]^2!`, is refused, 'Syntax Error: an exponentiation should not be …
- Claim at the base: under walk a postfix operator after the exponentiation of a subscripted element, `a[1]^2!`, is refused, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.', where the reassociation applies the operator to the power and the compiled path runs it
- Reproducer: `ProjectFortress/tests/PostfixAfterSubscriptPower.fss`
- Notes now: fixed `d371fc0b9`; full text: history, R-1163
- The notes gained: fixed `d371fc0b9`; full text: history, R-1163; they lost: siblings: R-1006. `Evaluator.forMathPrimary` refuses a math primary that ends in an exponentiation where a postfix operator follows (`interpreter/evaluator/Evaluator.java:1255-1259`, at `fc9b75abb`). The team made this refusal a rule in `d115a03b46`, beside `db28b3291e`'s `a^b!` (both 2008-01-17); its later word refuses only a subscripting or an exponentiation after an exponentiation (`juxtamea...

## Row 1240, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker's readers of a type's parents, other than its subtype relation, ignore a conditional parent's `where` clause and see the parent …
- Claim at the base: the compiled checker's readers of a type's parents, other than its subtype relation, ignore a conditional parent's `where` clause and see the parent at no instance: `TypeAnalyzer.ancestors`, read by `checkP` and the overloading checker's `above`
- Reproducer: `ProjectFortress/compiler_tests/ConditionalParentExclusionChecker.test`
- Notes now: fixed `fb99b32ee`; full text: history, R-1240
- The notes gained: fixed `fb99b32ee`; full text: history, R-1240; they lost: siblings: R-1252. The revised paragraph: the type "extends the entry's type exactly where the constraints hold". The test, at eb486e094: `f(x: P[\Yes\])` beside `f(x: Q[\Yes\])`, where `P[\E\]` extends `G[\ZZ32\]` under `where { E extends Fine }` and `Q[\E\]` extends `G[\String\]`, is refused, 'Invalid overloading of f': instantiation exclusion's `checkP` finds no `G[\ZZ32\]` above `P[\Yes\]`....

## Row 1247, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a generic method that an object declares, called with an argument outside its written bound, stops with an `InterpreterBug`, '** bug! …
- Claim at the base: under walk, a generic method that an object declares, called with an argument outside its written bound, stops with an `InterpreterBug`, '** bug! Meet(ZZ32, Shape) not a singleton: []', not a type error; declared in a trait, it fails with walk's type error, 'Cannot unify'
- Reproducer: `ProjectFortress/tests/GenericMethodBoundObjectRefusedWalk.test`
- Notes now: fixed `d371fc0b9`; full text: history, R-1247
- The notes gained: fixed `d371fc0b9`; full text: history, R-1247; they lost: siblings: R-471. At eb486e094 `bin/fortress` on the probe stops with the `InterpreterBug`, and on `GenericMethodBoundTraitWalk.fss` beside it with a `ProgramError`, 'Unification error: ... Cannot unify ZZ32 ... with Shape'. Where the inference with conversion finds no instance, walk falls back to unification; for a trait's method it reads the trait's member environment and not the bound, the te...

## Row 1248, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, two generic overloads of one name whose static parameters agree in name, kind and bounds share one symbolic instantiation, though their …
- Claim at the base: under walk, two generic overloads of one name whose static parameters agree in name, kind and bounds share one symbolic instantiation, though their `where` clauses differ
- Reproducer: `ProjectFortress/tests/GenericWhereOverloadsSameParamNameWalk.fss`
- Notes now: fixed `d371fc0b9`; full text: history, R-1248
- The notes gained: fixed `d371fc0b9`; full text: history, R-1248; they lost: siblings: R-478, R-1256. The test, at eb486e094: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f[\T\](x: T): ZZ32 where { T extends B }`, with `A excludes { B }`, is refused at load, 'fails because their parameter lists have the same types'; with the second's parameter renamed `U`, the pair loads. The key of the shared instantiation, `GenericComparer` (`interpreter/evaluator/values/Generic...

## Row 1252, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker's readers of a type's `extends` clause itself ignore a conditional parent's `where` clause and apply the inherited `excludes` …
- Claim at the base: the compiled checker's readers of a type's `extends` clause itself ignore a conditional parent's `where` clause and apply the inherited `excludes` clauses at every instance: `TypeAnalyzer.excludesClause`, `ExclusionOracle.transitivelyExcludes`, `TypeHierarchyChecker`
- Reproducer: `ProjectFortress/compiler_tests/ConditionalParentExcludesChecker.test`
- Notes now: fixed `fb99b32ee`; full text: history, R-1252
- The notes gained: fixed `fb99b32ee`; full text: history, R-1252; they lost: siblings: R-1240. The revised paragraph: the type "extends the entry's type exactly where the constraints hold". The test, at eb486e094: `object Both extends { P[\String\], B }`, where `P[\E\]` extends `A` under `where { E extends Fine }` and `trait A excludes { B }`, is refused, 'Types P[\String\] and B exclude each other.', though `String` does not extend `Fine`. The readers of the clause its...

## Row 1256, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call of a generic function runs where its argument breaks the function's own `where` clause: `f(Ob)` prints `1` for `f[\T\](x: T): ZZ32 …
- Claim at the base: under walk, a call of a generic function runs where its argument breaks the function's own `where` clause: `f(Ob)` prints `1` for `f[\T\](x: T): ZZ32 where { T extends A } = 1` and `object Ob extends B`
- Reproducer: `ProjectFortress/tests/WhereBoundFunctionCallWalk.test`
- Notes now: fixed `d371fc0b9`; full text: history, R-1256
- The notes gained: fixed `d371fc0b9`; full text: history, R-1256; they lost: siblings: R-777, R-1248. At eb486e094 `bin/fortress` on the test's program prints `1`, rc 0. The compiled checker refuses the call, 'Could not check call to function f', '[\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.' (`bin/fortress compile` on the same program). R-777 is a dotted call's case. Beside a second declaration `f[\U\](x: U): ZZ32 where { U extends B } = 2`, walk...

## Row 1257, rewritten (claim, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call that writes static arguments to a name with a plain and a generic declaration runs the plain one, which its checker left out: `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)` runs 'plain', and so does `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]`
- Claim at the base: a compiled call that writes static arguments to a name with a plain and a generic declaration runs the plain one, which its checker left out: `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)` prints 'plain', and so does `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]`
- Reproducer: ProjectFortress/compiler_tests/XXXStaticArgsPlainBesideGenericCompiled.test
- Notes now: siblings: R-744, R-1290, R-724. The checker leaves the call the one generic overloading; the code generator names the component's generic dispatch template of `f` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4764` at 2c6e4b5c6a), which also holds the plain declaration, the generic's body renamed beside it (`:4137`). No node tells the code generator that the static arguments were written, where an inferred call rightly names that template. The dotted form runs through the object's own method set. Dotted: `XXXDottedStaticArgsPlainBesideGenericCompiled.test`.
- The notes gained: R-744, R-1290, R-724. The checker leaves the call the one generic overloading; the code generator names the component's generic dispatch template of `f` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4764` at 2c6e4b5c6a), which also holds the plain declaration, the generic's body renamed beside it (`:4137`). No node tells the code generator that the static arguments were written, where an inferred call rightly names that template. The dotted form runs through the object's own method set. Dotted: `XXXDottedStaticArgsPlainBesideGenericCompiled.test`.; they lost: R-744. The checker types such a call only against the declarations that the written arguments instantiate (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1741-1746`, `:1894-1919` at 0920e46a3b): with the generic returning `Any`, `s: String = f[\ZZ32\](n)` is refused, 'Right-hand side has type Any'. That stated rule of the team's is the language's. Walk runs...

## Row 1259, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a reference object that extends a value trait: `object O(x: ZZ32) extends T`, for `value trait T` with `getter f(): …
- Claim at the base: the compiled checker accepts a reference object that extends a value trait: `object O(x: ZZ32) extends T`, for `value trait T` with `getter f(): ZZ32`, compiles and runs under both libraries, where walk refuses it at load, 'O: non-value subtype of value type T'
- Reproducer: `ProjectFortress/compiler_tests/XXXNonValueBelowValueTraitChecker.test`
- Notes now: fixed `fb99b32ee`; full text: history, R-1259
- The notes gained: fixed `fb99b32ee`; full text: history, R-1259; they lost: siblings: R-115. Probe, not kept: that `T`, `O` declaring `getter f(): ZZ32 = x`, and `run() = println("REACHED " O(3).f)`; at 6b27ad02c `bin/fortress compile` and `run` print `REACHED` then `3` under both libraries, and walk stops, 'O: non-value subtype of value type T'. `tests/NonValueOfValue.fss`, whose `O` also lacks `f`, is refused compiled for that alone, 'The inherited abstract method ab...

## Row 1260, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object that extends a generic trait at an abbreviated array type, `object O extends Holder[\RR64[3]\]`: 'Type O …
- Claim at the base: the compiled checker refuses an object that extends a generic trait at an abbreviated array type, `object O extends Holder[\RR64[3]\]`: 'Type O excludes Holder but it extends Holder.', on both libraries; written out, `Holder[\Array1[\RR64,0,3\]\]`, it compiles and runs
- Reproducer: `ProjectFortress/one_library_tests/AbbreviatedArrayExtendsOneLibrary.test`
- Notes now: fixed `fb99b32ee`; full text: history, R-1260
- The notes gained: fixed `fb99b32ee`; full text: history, R-1260; they lost: siblings: R-1087. The message is `TypeHierarchyChecker.scala:305-308` at 2a146e364. `cd ProjectFortress && FORTRESS_LIBRARY=one ../bin/fortress compile P.fss`, P holding `trait Holder[\T\] end` and that object: 'P.fss:6:18-33: Type O excludes Holder but it extends Holder.', exit 255; the same under the prelude. `Holder[\Array1[\RR64,0,3\]\]` and `Holder[\Vector[\RR64,3\]\]` compile and run with...

## Row 1264, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check accepts a component's trait that overloads an exported member with a member its api does not export, which the text forbids: the one library's `String` declares `opr \|\|` at tuples of four to six elements beside the api's `\|\|`, and `FortressLibrary` passes the check
- Reproducer: explorations/reviews/export-rule-616-probes-2026-12-07.md
- Notes now: siblings: R-1263, R-816. The text: a satisfying trait "may contain method and field declarations not exported by the API but these might not be overloaded with method or field declarations provided by ... any declarations exported by the API" (`source-code.tex:442-447`). `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:844-871` at aa41be33d), under a comment quoting the clause (`:335-339`). With `FORTRESS_LIBRARY=one`, `fortress typecheck Library/FortressLibrary.fss` exits 0 and reports nothing.
- The notes gained: (`source-code.tex:442-447`).; they lost: (`source-code.tex:423-428`).

## Row 1265, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a caller's overload method, written where the checker leaves a call several declarations, calls another component's member at its renamed body, not …
- Claim at the base: a caller's overload method, written where the checker leaves a call several declarations, calls another component's member at its renamed body, not its dispatch method: a narrower declaration of that component never runs, and where it has none the call dies, 'NoSuchMethodError'
- Reproducer: `ProjectFortress/compiler_tests/CallerOverloadArm.test`
- Notes now: fixed `aa0f065bd`; full text: history, R-1265
- The notes gained: fixed `aa0f065bd`; full text: history, R-1265; they lost: siblings: R-1141, R-1098. `OverloadSet.AmongApis.invokeParticularMethod` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2821-2823` at 14ce42e55) tests its own set's key and names the owner's `q♙`. `q(NarrowOf(1))`, an api's `q(x: Wide)` and `q(x: Any)`, `Narrow` coercing to `Wide`: compiled `q(Any)`, walk `q(Narrow)`, for a component with an unexported `q(x: Narrow)` (`p7b/`);...

## Row 1266, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check accepts an api function met only by a wider declaration whose return type is wider than the api declaration's: api `f(x: …
- Claim at the base: the compiled export check accepts an api function met only by a wider declaration whose return type is wider than the api declaration's: api `f(x: ZZ32): ZZ32` and `f(x: Object): Object`, met by `f(x: Object): Object = "str"`; a call typed `ZZ32` can get a `String`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportCoverWiderReturn.test`
- Notes now: fixed `aa0f065bd`; full text: history, R-1266
- The notes gained: fixed `aa0f065bd`; full text: history, R-1266; they lost: siblings: R-1098, R-834. `uncoveredDeclarations` drops `f(x: ZZ32)` as covered, asking only `satisfiesReturnTypeRule(f, g)`, the narrow return below the wide (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621` at 14ce42e55); the text asks each satisfying return type below the exported one (`source-code.tex:356-361`). `n: ZZ32 = f(k)` (`NarrowRetUse.fss` bes...

## Row 1295, rewritten (claim, notes) (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses an array literal of numerals beside a `ZZ32` value at a `ZZ32` array type: `[k 2 3]` for `k: ZZ32`, 'Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],...),0,3\], ...'; walk binds it; `[-1 2 3]` is refused only by `fortress typecheck`
- Claim at the base: against the one library the checker refuses an array literal of numerals beside a `ZZ32` value or a negated numeral at a `ZZ32` array type: `[k 2 3]` for `k: ZZ32` and `[-1 2 3]` at `ZZ32[3]`, 'Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],...),0,3\], ...'; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/XXXNumeralArrayLiteralMixedElement.test`
- Notes now: siblings: 1151, 1245, 1330. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala`, at 2e5c9aa0f) converts a literal's numerals into their default only where every element is a numeral. `fortress compile` folds `-1` into one numeral first, so `[-1 2 3]` at `ZZ32[3]` and `[-1 2; 3 4]` at `ZZ32[2,2]` compile (the numerals audit, at 0c906b96d7); `fortress typecheck`, and the test's `typecheck` key, skip the fold (`compiler/phases/PhaseOrder.java:108-114`, R-1330), so there `-1` is typed `ZZ32` and its literal is mixed. With the numerals at their default, `ZZ32`, the literal is an `Array1[\ZZ32,0,3\]` under either reading of the numeral rule.
- The notes gained: 1245, 1330. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala`, at 2e5c9aa0f) converts a literal's numerals into their default only where every element is a numeral. `fortress compile` folds `-1` into one numeral first, so `[-1 2 3]` at `ZZ32[3]` and `[-1 2; 3 4]` at `ZZ32[2,2]` compile (the numerals audit, at 0c906b96d7); `fortress typecheck`, and the test's `typecheck` key, skip the fold (`compiler/phases/PhaseOrder.java:108-114`, R-1330), so there `-1` is typed `ZZ32` and; they lost: 1245. `numeralsAtDefault` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, at 2e5c9aa0f) converts a literal's numerals into their default only where every element is a numeral; a negated numeral, folded, is typed `ZZ32`, so

## Row 1296, rewritten (claim, status, spec, notes)

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED at the base, NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral binds the taken numeral at its own default, where the numerals take the narrowest default that holds them all: `y = if pick(true) then 4 else 5.5 end` prints `4`, and `4.0` compiled
- Claim at the base: an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral differs between the paths: `y = if pick(true) then 4 else 5.5 end` prints `4.0` compiled, the numerals joined at their narrowest default, and `4` under walk, the taken numeral's default
- Reproducer: `ProjectFortress/compiler_tests/LiteralDefaultResultCompiled.test`
- Notes now: siblings: 1156. True on the base (dc5a8bd2c) for an `if` and a `try` without a `finally` clause; the checker joins a `try` with one too. The checker's joins (`impls/Functionals.scala`, `joinNumerals`, `joinInto`) read the branches as one type parameter that the numerals fix, at their narrowest default, as `inference.tex` states for the branches of an `if` or `case` bound to a variable declared without a type; a `try` is read the same way. The test pins the compiled join only; no walk test holds the `4`/`5.5` binding. Workaround: write the integer numeral with a radix point, `4.0`.
- The notes gained: checker joins a `try` with one too. The checker's joins (`impls/Functionals.scala`, `joinNumerals`, `joinInto`) read the branches as one type parameter that the numerals fix, at their narrowest default, as `inference.tex` states for the branches of an `if` or `case` bound to a variable declared without a type; a `try` is read the same way. The test pins the compiled join only; no walk test holds the `4`/`5.5` binding.; they lost: rung's joins take a `try` with one too. The checker's joins (`impls/Functionals.scala`, `joinNumerals`, `joinInto`) read the branches as one type parameter that the numerals fix, at their narrowest default; the numeral rule gives a numeral that nothing fixes its own default, and `if.tex` types an `if` as the union of its branches' types, which walk's `4` meets. No rule decides which, and source...

## Row 1302, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a method that a generic trait declares beside one it inherits under a conditional extension whose bound makes the two …
- Claim at the base: the compiled checker refuses a method that a generic trait declares beside one it inherits under a conditional extension whose bound makes the two exclude: `f(x: String)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` beside `A`'s `f(x: T)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/OverloadConditionalExtensionChecker.test`
- Notes now: fixed `fb99b32ee`; full text: history, R-1302
- The notes gained: fixed `fb99b32ee`; full text: history, R-1302; they lost: siblings: R-1107, R-1240, R-1252. The per-provider loop's overloading check reads the inherited declaration's parameter type at the trait's static parameters alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:532-539`), `T` unbounded, where `STypesUtil.providedAndOverridden` reads an override's relation to it under the entry's conditions. The pair exclud...

## Row 1306, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call whose chosen declaration is generic, its static arguments inferred, never runs another component's more specific plain declaration: `q(o)` at `o: Object = 3`, with one api's `q[\T\](x: T)` and another's `q(x: ZZ32)`, runs the generic body
- Reproducer: ProjectFortress/compiler_tests/XXXCrossComponentDispatchGenericReach.test
- Notes: siblings: 1141, 537. The checker keeps such a call's applicable set (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1295-1297` at b3d243863a): a caller's overload method with a generic member dies at run time, 'Unable to read serialized data' for its class, as rung D's dispatch did before 984b73ce80. Walk prints 'ZZ32'; the base's compiled run 'generic'.

## Row 1307, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call never runs another component's more specific functional method: `choose(s)` at `s: S = Vo`, with an api's `choose(s: S)` and another api's trait `V extends S` that declares `choose(self)`, runs `choose(s: S)`
- Reproducer: ProjectFortress/compiler_tests/XXXCrossComponentDispatchMethod.test
- Notes: siblings: 1141, 894. The call's set adds no functional method (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1248` at b3d243863a), and a caller's overload method has no arm for one. With the trait and both declarations in one component, the compiled call runs the method. Walk prints 'method at V'; the base's compiled run 'top-level at S', as the rung's.

## Row 1308, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call whose chosen declaration has a varargs parameter never runs another component's more specific plain declaration: `f(o)` at `o: Object = 3`, with one api's `f(xs: Object...)` and another's `f(x: ZZ32)`, runs the varargs body
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryCrossComponentVarargsReach.test
- Notes: siblings: 1141, 1086, 1228. The checker keeps the applicable set where one has a varargs parameter (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1234-1240` at b3d243863a): a caller's overload method groups its arms by parameter count (`CodeGen.for_RewriteFnOverloadDecl`), and with a varargs arm its class failed verification, 'VerifyError: Operand stack underflow'. Walk prints 'varargs' too, a defect of its own (`tests/XXXVarargsBesidePlainWalk.fss`).

## Row 1309, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a call at a `ZZ32` runs `f(xs: Object...)` beside `f(x: ZZ32)`, though `f(x: ZZ32)` is more specific than the varargs declaration expanded at one argument: `f(n)` at `n: ZZ32 = 3` prints 'varargs'
- Reproducer: ProjectFortress/tests/XXXVarargsBesidePlainWalk.fss
- Notes: The same with the two declarations in two apis, at `f(o)` for `o: Object = 3`. The compiled path, against the one library, prints 'ZZ32' with both declarations in one component. Run 2026-12-08 under the walk of bec5d583c4 and of rung D's head, which does not change walk.

## Row 1310, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call never runs another component's more specific declaration of another number of parameters: `g(a, b)` at `a: Object = 3`, `b: Object = 4`, with one api's `g(p: (ZZ32, ZZ32))` and another's `g(x: Object, y: Object)`, runs the second
- Reproducer: ProjectFortress/compiler_tests/XXXCrossComponentDispatchTupleParam.test
- Notes: siblings: 1141. A caller's overload method groups its members by their number of parameters (`CodeGen.for_RewriteFnOverloadDecl`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9004` at 2b736ecd32), and the call reaches only its own group, though a tuple parameter is one JVM parameter per element. Walk prints 'tuple of ZZ32'; the base's compiled run 'two Objects'.

## Row 1311, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a unit whose two imports break the Return Type Rule, and runs the more specific body: `choose(v: V): String` of one api beside `choose(s: S): ZZ32` of another, `V` below `S`, prints 'body at V' at `s: S = Vo`
- Reproducer: ProjectFortress/tests/XXXImportsReturnRuleWalk.fss
- Notes: siblings: 1147, 1267. R-1147's mechanism: each api declares the name once, so walk compares the two with nothing. The declarations that a component imports must satisfy the overloading rules, and the compiled checker refuses the unit, 'the return type of ... V->String ... should be a subtype of the return type of ... S->ZZ32'. Run 2026-12-08 under the walk of bec5d583c4 and of rung D's head.

## Row 1312, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object expression that extends a value trait: `object extends T getter f(): ZZ32 = n end`, for `value trait T` with `getter f(): ZZ32`, type checks, where walk refuses it when it is evaluated, 'non-value subtype of value type T'
- Reproducer: none
- Notes: siblings: R-1259, R-115. An object expression has an object trait type without `value`, so it is a reference object (`basic/objects.tex`, the chapter's opening). `TypeHierarchyChecker.checkDeclComprises` refuses only a declared type (`TypeHierarchyChecker.scala:311-314` at 7530a7e963); `checkObjectExprComprises` (`:73-103`) reads no modifier. Probe, not kept: that `T` and `mk(n: ZZ32): T = object extends T getter f(): ZZ32 = n end`; `bin/fortress compile` stops only at the wall 'Can't compile ObjectExpr', on the base and at 6052801ef4; walk stops, '*objectexpr_ObjectExpr at P.fss:8.18: non-value subtype of value type T'. No gated test passes while the checker accepts it.

## Row 1313, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted call of a generic method runs where its argument breaks the method's own `where` clause: `Holder.m(Ob)` gives `1` for `m[\T\](x: T): ZZ32 where { T extends A } = 1` in `object Holder` and `object Ob extends B`
- Reproducer: `ProjectFortress/tests/XXXWhereBoundOwnParamMethodCallWalk.fss`
- Notes: siblings: R-1256, R-777. The same for a generic object's method, `Hold[\ZZ32\](0).m(Ob)`, and on the base, bec5d583c4. A generic method's instance factory binds its static arguments and reads no `where` clause (`GenericMethod.Factory.make`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:67-79`, at 8243ae9b71), where a generic function's refuses such an instance, 'Ob must subtype A' (`FGenericFunction.checkWhere`, R-1256). The compiled checker refuses the call: '[\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.' Workaround: bound the parameter in the method's header.

## Row 1314, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a generic declaration whose `where` clause bounds its static parameter is refused at load beside the same declaration without the clause, 'fails because their parameter lists have the same types': `f[\T\](x: T): ZZ32 where { T extends A }` beside `f[\U\](x: U): ZZ32`
- Reproducer: `ProjectFortress/tests/XXXGenericWhereBesideUnboundedWalk.fss`
- Notes: siblings: R-1248, R-787, R-871. By P-151 the clause bounds `T`, so the first's declared domain is `A`, strictly inside the second's (P-45), and the pair is valid. The same with both parameters named `T`, and on the base, bec5d583c4. The reading on declared domains finds each declaration's instance holding the other's domain (`OverloadedFunction.genericPairValid`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1114-1116`, at 8243ae9b71), read in the code. The compiled checker refuses the pair too, 'There are multiple declarations of f with the same parameter type: T' (R-871's reading).

## Row 1315, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a tuple of numerals at a type parameter bounded by `Object`: `k((1, 2))` for `k[\T extends Object\](x: T): ZZ32` typechecks, where against the one library `k((a, a))` for `a: ZZ32` is refused, 'not applicable to an argument of type (ZZ32, ZZ32).'
- Reproducer: none
- Notes: siblings: R-471, R-258. A tuple type is no subtype of `Object` (the section; P-42), and a numeral takes its default where nothing fixes its type (P-173), so the call is ill-typed; walk refuses it, 'Cannot unify (ZZ32,ZZ32) with Object, the bound of T'. `FORTRESS_LIBRARY=one bin/fortress typecheck` on the program prints no error, at 8243ae9b71; with `(a, a)` or `()` in its place: 'Could not check call to function k'. The compiler's prelude accepts it too (`bin/fortress compile`, rc 0, at bec5d583c4), and `k((a, a))` as well: step 7 of climb batch 38c's gate compiles and runs `tests/GenericBoundObjectTupleRefusedWalk.fss` under it, printing 1 (b5bd7378cf). Not traced.

## Row 1316, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths a folded quotient of integer numerals is refused at a binding of `RR64`, where it converts from its exact value: `a: RR64 = 7/2` gives 'RHS expression type Ratio is not assignable to LHS type RR64' under walk, and 'Right-hand side has type QQ, ...' compiled; the text gives 3.5
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpFold.fss`
- Notes: The fold leaves `7 / 2` as written (F-339), a call of `/` on two numerals, which both paths type as `QQ`; `RR64` takes a `QQ` by no coercion. The revision box of "Literals" says the constant "is rounded at most once where a floating-point type is declared, since at a number type of \library\ it is converted from its exact value". Not traced further. Workaround: `3.5`.

## Row 1317, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a `case`, `typecase` or `label` bound without a type, an `if` with a wider typed branch, and an `if` passed to a type parameter take the taken result at its own default: `y = case k of 1 => 4; 2 => 5.5 else => 6 end` prints `4`, and `y = if c then 1 else k end` for `k: ZZ64` is a `ZZ32`
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpCase.fss`
- Notes: siblings: 1296. Walk evaluates one result; its numeral reaches the place marked, and `LHSEvaluator.forLValue` keeps its default (`Numerals.plain`, `interpreter/evaluator/LHSEvaluator.java:270`, at 0c906b96d7). A generic infers from it alone. No pass gathers the other results. Cells case.2, tc.2, lbl.3, if.11, if.7 and lst.9 of `explorations/reviews/numeral-places-audit-2026-12-08.md`. R-1296 holds `if` and `try` of numerals. Workaround: `4.0`, or a declared type.

## Row 1318, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths a tuple assignment converts no numeral at its variables' types: `(c, d) := (1, 0.5)` for `var d: QQ` is refused, 'Type mismatch assigning 0.5:RR64 ...' under walk and 'Could not assign an expression of type RR64 to variable d of type QQ.' compiled; also at `NN32`
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpTupleAssign.fss`
- Notes: The desugaring before name binding, which both paths run, rewrites `(c, d) := e` as an untyped tuple binding of `e` to temporaries and one assignment each (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:531-546`, at 0c906b96d7), so each numeral takes its default at the binding. A single assignment converts: `q := 0.5`. Workaround: one assignment for each variable.

## Row 1319, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a generic call whose type parameter a numeral and an `NN32` value fix runs at `ZZ64`, where the numeral converts into `NN32`: `pickb(u, 1)` for `pickb[\T\](a: T, b: T): T = b` and `u: NN32` answers the `ZZ64` 1
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpGeneric.fss`
- Notes: siblings: 977, 978. `Numerals.forInference` gives inference each numeral at its default (`interpreter/evaluator/values/Numerals.java:643-650`, at 0c906b96d7), and promotion meets an `NN32` and a `ZZ32` at `ZZ64`, P-74's own example. Compiled, the checker types the call at a union (R-978) and the run answers the `ZZ32` 1. Workaround: `n: NN32 = 1`, then `pickb(u, n)`.

## Row 1320, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a numeral passed to a varargs parameter converts by its default's run-time type, not from its value: `vq(0.5, 1)` for `vq(xs: QQ...)` stops, 'Unification error: ... (v:QQ) got arg 0.5:RR64 of type RR64', and so does `vn(5, 6)` at `NN32...`; compiled, both convert
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpVarargsQQ.fss`
- Notes: `NonPrimitive` puts `Numerals.plain(arg)` into the varargs array (`interpreter/evaluator/values/NonPrimitive.java:247`, at 0c906b96d7), so the array's `put` sees the default: a `ZZ32` coerces into `RR64` (`vr(1, 2)` runs), a `RR64` into `QQ` and a `ZZ32` into `NN32` do not. Workaround: pass values of the element type.

## Row 1321, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a list display of numerals at a declared `List` type is built at its numerals' defaults and refused: `l: List[\RR64\] = <\|1, 2\|>`, 'RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]', and at `List[\QQ\]` and `List[\NN32\]`; compiled, each binds
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpListR.fss`
- Notes: siblings: 510, 511, 20. A display is the varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`). Walk infers `E` from the elements' run-time types and fixes no static argument by a declared type (R-510), where the expected type fixes `E`, which the result type mentions. R-20's fix covers radix-point elements at `RR64`. Workaround: `<\|1.0, 2.0\|>`.

## Row 1322, opened (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an array literal that is a function's body at a declared array return type is returned as a paste, not an array: `f = fa()` for `fa(): RR64[3] = [1 2 3]` stops, 'Can't infer element type for array construction'
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpArrReturn.fss`
- Notes: siblings: 49, 1025. `Evaluator.forArrayElements` returns the paste (`interpreter/evaluator/Evaluator.java:857-865`, at 0c906b96d7), and only a typed declaration builds it (`LHSEvaluator.forLValue`); the return converts a numeral (`Numerals.atReturn`) but builds no paste. A typed binding of the result builds it: `g: ZZ32[3] = fz()` runs. Workaround: bind the literal to a typed local and return it.

## Row 1323, opened (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an array literal inside a tuple bound at a tuple type is not built: `t: (RR64[2], ZZ32) = ([1 2], 3)` stops, 'RHS expression type ((ZZ32,ZZ32),ZZ32) is not assignable to LHS type (Array1[\RR64,0,2\],ZZ32)'
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpArr1.fss`
- Notes: siblings: 49. `LHSEvaluator.forLValue` builds a paste only where the whole value is one (`interpreter/evaluator/LHSEvaluator.java:175-250`, at 0c906b96d7); a tuple goes to `Coercions.coerceTuple`, which finds no coercion of the inner paste. The cell is arr.14, after arr.13 in the program. Workaround: bind the array first.

## Row 1324, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker leaves the numerals of a `typecase`'s clauses or a `label`'s body and exits at their numeral types: `y = typecase s of String => 4 else => 5.5 end` is typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`; so is such a label, which binds the `ZZ32` 4
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpTypecaseC.fss`
- Notes: siblings: 1296, 963, 340. `defaultNumeral`, `joinNumerals`, `joinInto` and `numeralResult` (`scala_src/typechecker/impls/Functionals.scala:1454-1625`, at 0c906b96d7) match `If`, `CaseExpr`, `Try`, `Block`, `Do`, `AtomicExpr` and `LetExpr`, not `Typecase` or `Label`. Of `1` and `2` the type is `OR(NaturalNumeral[\1,10,1\],NaturalNumeral[\1,10,2\])`, a numeral type that P-174 gives no variable. Typed bindings convert. Workaround: `4.0`.

## Row 1325, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker instantiates a generic call at a union of numeral types where its argument is an `if` of two numerals: `idg(if c then 4 else 5.5 end)`, the identity at `T`, is typed `OR(RadixPointNumeral[...],NaturalNumeral[\1,10,4\])` and answers the `ZZ32` 4, not `RR64` 4.0
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpIfC.fss`
- Notes: siblings: 978. Inference takes `T` from the `if`'s own type; `defaultAtUnfixed` (`scala_src/typechecker/impls/Functionals.scala:1636-1641`, at 0c906b96d7) defaults a join only where its type is already below the parameter's. Walk answers the `ZZ32` 4 too, by R-1317. Workaround: `4.0`.

## Row 1326, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a list comprehension of a numeral at a declared element type other than its default: `l: List[\RR64\] = <\| 1 \| j <- 0#2 \|>` gives 'Right-hand side has type List.List[\Any\], but declared type is List.List[\RR64\].', also at `QQ`; walk binds both
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpListCompC.fss`
- Notes: The checker instantiates the comprehension's big operator at its bound, `Any`, and at the expected type only where the comprehension at the bound does not fit it (`inference.tex`, the revision box after "A Numeral Whose Conversions Tie"); the body's numeral is typed without the element type, so the instance at `RR64` does not take it. Not traced further. Workaround: `1.0`.

## Row 1327, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker types an untyped array literal of numerals beside a typed value at a union with the numerals' own types: `a = [k 2 3]` for `k: ZZ32` is an `Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\]`, where the numerals convert into `ZZ32`
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpArr1UntypedC.fss`
- Notes: siblings: 1295, 1151, 978. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala:1002-1027`, at 0c906b96d7) converts only where every element is a numeral, and the element type is the join of the elements' types; P-174 lets no static argument hold a numeral type. R-1295 holds the refusal at a declared type. The code generator stops first (R-1245). Workaround: declare the type.

## Row 1328, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library a negated numeral at `QQ` loses its sign, with no error: `q: QQ = -0.5` runs as `1/2` and `q: QQ = -3` as `3`, where walk gives `-1/2` and `-3`; at `ZZ64`, `ZZ`, `RR64` and `RR32` the sign holds
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpNeg.fss`
- Notes: Read in the code: at a library type the checker converts a negated numeral through the type's coercion over its four numbers, which carry no sign; only at a program's own type does it apply the prefix minus (`CoercionOracle.buildNonTuple`, `scala_src/typechecker/CoercionOracle.scala:208-219`, at 0c906b96d7). The code generator signs a JVM constant itself (`compiler/codegen/CodeGen.java:2550-2560`); a `QQ` is a `Ratio` object. Workaround, not run: negate a bound value.

## Row 1329, opened (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library a generic varargs call whose numerals' narrowest default is `ZZ64` raises `CastError` when it runs: `vg("c", 1, 3000000000)` for `vg[\T\](c: String, xs: T...)`, which the checker types at `ZZ64`; at `RR64`, `vg("c", 1, 2.5)` converts both
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpVarargsWide.fss`
- Notes: siblings: 511, 978. `vgr(1, 3000000000)` for `vgr[\T\](xs: T...): T` is typed `ZZ64` (`chk/NpVarargsC.fss`). The non-varargs `pickb(3000000000, 1)` answers the `ZZ64` 1. Not traced; a likely cause is the `1` left at its `ZZ32` default in a `ZZ64` array, since a `ZZ32` is a subtype-free sibling. Walk runs it unpromoted (R-511).

## Row 1330, opened (changed after the landing)

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress typecheck`, and a `.test` file's `typecheck` key, check a program without the numeral fold, so they refuse what `fortress compile` accepts: `q: QQ = -0.5` gives 'Right-hand side has type RR64, but declared type is QQ.', and `[-1 2 3]` at `ZZ32[3]` a union element type
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpNegC.fss`
- Notes: siblings: 1295. `PhaseOrder.typecheckPhaseOrder` has no `INTEGERLITERALFOLDING` (`compiler/phases/PhaseOrder.java:108-114`, at 0c906b96d7), nor has `desugarPhaseOrder` (`:116-123`); `compilerPhaseOrder` has it (`:138-148`). R-1295's negated half shows only so, and its `XXX` test uses the `typecheck` key; 66 `.test` files of the compiled folders use that key. Workaround: check with `compile`.

## Row 1331, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a list display of one value of a type parameter: `wrap[\T\](x: T): List[\T\] = <\|x\|>` gives 'Could not check call to operator <\|_\|> - [\E\](E...)->List.List[\E\] is not applicable to an argument of type T.'; walk runs it
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpSideListTC.fss`
- Notes: The generic varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`) is not applicable to one argument of an unbounded type parameter `T`. Not traced. Workaround: a generic of another shape, as `wrapB[\T\](x: T): Box[\T\]`.
