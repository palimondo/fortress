<!-- The record-landing workflow's evidence of the gap ledger: each row that dc5a8bd2c..7241b7a7a opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 368, 724, 770, 1146, 1147, 1151, 1166, 1267
- closed as FIXED: 460, 570, 723, 744, 760, 1094, 1097, 1104, 1107, 1108, 1109, 1126, 1128, 1156, 1158, 1162, 1165, 1258
- noted: 837, 917, 1106, 1250
- opened: 1287, 1288, 1289, 1290, 1291, 1292, 1293, 1294, 1295, 1296, 1297, 1298, 1299, 1300, 1301, 1302, 1303, 1304, 1305

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 368, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import where the type is of another Java package, as `java.lang.Class` or `java.util.List`, the native-wrapper generator where it is a class of the helper's package
- Claim at the base: the native-wrapper generator refuses a whole imported Java class if any of its public methods has a parameter or result type with no Fortress counterpart
- Reproducer: none
- Notes now: siblings: R-895, R-874, R-1250. `FortressMethodAdapter.visitMethod` skips a private method (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`), not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor' (`toImplFFFF`, `:295-302`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`) (compiles at dc5a8bd2c and 2212ddf1f, climb batch 38b rung M and its skeptic). No gated test: R-1299. Workaround: give each public helper a mappable signature.
- The notes gained: R-874, R-1250. `FortressMethodAdapter.visitMethod` skips a private method (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`), not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor' (`toImplFFFF`, `:295-302`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`) (compiles at dc5a8bd2c and 2212ddf1f, climb batch 38b rung M and its skeptic). No gated test: R-1299.; they lost: R-874. A private method no longer counts: `FortressMethodAdapter.visitMethod` skips a method whose access has `ACC_PRIVATE`, as it skips `<init>`, `<clinit>` and unsayable descriptors (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`, at e0b8983db); `compiler_tests/NativeHelperPrivateUnmappedCompiled` binds a helper whose class holds a private `...

## Row 460, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not narrow a `typecase` variable in the shorthand form: `typecase c of Rel[\E\] => useRel[\E\](c)` is refused, 'not …
- Claim at the base: the compiled checker does not narrow a `typecase` variable in the shorthand form: `typecase c of Rel[\E\] => useRel[\E\](c)` is refused, 'not applicable to an argument of type Cond'
- Reproducer: `ProjectFortress/compiler_tests/TypecaseNarrowsVariable.test`
- Notes now: fixed `bb5ae1091`; full text: history, R-460
- The notes gained: fixed `bb5ae1091`;; they lost: Walk runs the shorthand form on a trait type and an arrow type. The binding form `typecase x = e of`, which neither path accepts, is a row of its own. Fixed half: the compiled run reads the clause-binding form `rp:T =>`, which the library writes (`Library/FortressLibrary.fss:33-37`), since fd5cb4864 (R-351). Probe `TcTrait.fss`, gone.

## Row 570, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled overloading checker checks no object expression per provider, so a pair of functional methods that only an object expression provides …
- Claim at the base: the compiled overloading checker checks no object expression per provider, so a pair of functional methods that only an object expression provides together is checked by no rule: `object extends { A, B } end`, with `A` and `B` each declaring `pick(self)`, passes the checker
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionalMethodMeetObjectExpression.test`
- Notes now: fixed `500cfd04c`; full text: history, R-570
- The notes gained: fixed `500cfd04c`;; they lost: siblings: R-375. The per-provider loop visits only the unit's named traits and objects (`typeConses`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:361-362`, at c124c6b65). The team planned to lift object expressions to named top-level objects (`AbstractMethodChecker.scala:217`; R-375). Code generation then stops, 'CompilerError: emitDesc of type AND(A,B)...

## Row 723, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object that overloads a functional method with a static parameter of its own beside a plain one of the same name stops at load, …
- Claim at the base: under walk, an object that overloads a functional method with a static parameter of its own beside a plain one of the same name stops at load, 'Missing type T': `g[\T extends Ping\](self, x: T)` beside `g(self, x: Pong)` in an object, `Ping` and `Pong` objects
- Reproducer: `ProjectFortress/tests/GenericFunctionalMethodBesidePlainWalk.fss`
- Notes now: fixed `96acaae71`; full text: history, R-723
- The notes gained: fixed `96acaae71`; full text: history, R-723; they lost: siblings: R-567, R-724, R-760. `GenericMethod.finishInitializing` reads the parameter types in an environment without the method's own static parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:149`, its TODO at `:144-145`, at c124c6b65), called from `OverloadedFunction.finishInitializingFirstPart` (`OverloadedFunction.java:163`) when the name is ov...

## Row 724, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops on an object, or a trait that an object extends, that overloads a functional method with a static parameter of its own beside a plain one of the same name: `ClassCastException: FunctionalMethod cannot be cast to Method` in `OverloadSet.getFunctionToCall`
- Claim at the base: the code generator stops on an object that overloads a functional method with a static parameter of its own beside a plain one of the same name: `ClassCastException: FunctionalMethod cannot be cast to Method` in `OverloadSet.getFunctionToCall`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericFunctionalMethodBesidePlain.test`
- Notes now: siblings: R-723, R-594, R-565, R-779, R-780. `OverloadSet$ForTraitOrObject.getFunctionToCall` casts the member to `Method` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2786` at dc5a8bd2c), as do `functionName`, `generateClosureTableName` and `generateClosureTableOwner`, and `makeTypeStructure` to `DeclaredMethod` (`:1359`). Converted as a `FunctionalMethod`, the arm stops at class load, 'VerifyError: Operand stack underflow' in `Joiner.g?0`: `generateCall` skips self at `selfIndex`, so the closure gets one argument too few; with self also tested and passed there, the test passes (climb batch 38b rung M's probe). Walk runs it, since R-723's fix.
- The notes gained: R-565, R-779, R-780. `OverloadSet$ForTraitOrObject.getFunctionToCall` casts the member to `Method` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2786` at dc5a8bd2c), as do `functionName`, `generateClosureTableName` and `generateClosureTableOwner`, and `makeTypeStructure` to `DeclaredMethod` (`:1359`). Converted as a `FunctionalMethod`, the arm stops at class load, 'VerifyError: Operand stack underflow' in `Joiner.g?0`: `generateCall` skips self at `selfIndex`, so the closure gets one argument too few; with self also tested and passed there, the test passes (climb batch 38b rung M's probe). Walk runs it, since R-723's fix.; they lost: R-779, R-780. The checker accepts the pair; `OverloadSet$ForTraitOrObject.getFunctionToCall` casts a member with static parameters to `Method`, assuming a dotted method's overload set (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2574-2578` at c124c6b65), reached from `CodeGen.forObjectDeclPrePass` (`CodeGen.java:4989`) through `generateTopLevelOverloads` (`:5331`, declared a...

## Row 744, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a dotted call writing static arguments to a name its receiver overloads by a plain and a generic method stops, 'Don't actually resolve …
- Claim at the base: under walk, a dotted call writing static arguments to a name its receiver overloads by a plain and a generic method stops, 'Don't actually resolve overloading of generic methods yet.' at `Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])`, an inherited `distribute[\K\]` beside a plain `distribute`
- Reproducer: `ProjectFortress/tests/DottedStaticArgsPlainBesideGenericWalk.fss`
- Notes now: fixed `96acaae71`; full text: history, R-744
- The notes gained: fixed `96acaae71`; full text: history, R-744; they lost: siblings: R-21, R-723, R-1057, R-1257. `DottedMethodApplication.genericOverloadsAt` gives up on an overload that is no generic method's instance (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java:186`, `:157` at 0920e46a3b); the team met it in 2008 (`Library/Generator2.fss:75-76`). The call should run the instances of the generic methods that take t...

## Row 760, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object that declares a generic dotted method beside a plain one of the same name stops at load, 'Missing type T': `genericFirst[\T …
- Claim at the base: under walk, an object that declares a generic dotted method beside a plain one of the same name stops at load, 'Missing type T': `genericFirst[\T extends Shape\](x: T)` beside `genericFirst(x: Circle)` in `object Describer`
- Reproducer: `ProjectFortress/tests/DispatchGenericMethodBesidePlain.fss`
- Notes now: fixed `96acaae71`; full text: history, R-760
- The notes gained: fixed `96acaae71`; full text: history, R-760; they lost: siblings: R-21, R-723. `GenericMethod.finishInitializing` reads the parameter types in an environment without the method's own static parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:149` at c124c6b65), called from `OverloadedFunction.finishInitializingFirstPart` (`OverloadedFunction.java:163`) when the name is overloaded. Declared in a trait tha...

## Row 770, rewritten (claim, status, spec, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, CONTESTED. Class: implementation gap (checker).
- Claim: the compiled export check refuses an api whose trait declares a method, not `abstract`, that the component's trait declares without a body, even where each type that its `comprises` clause lists defines it: `num(self): ZZ32` in `trait Q comprises { R }`, `object R` defining it; walk runs it
- Claim at the base: the compiled checker refuses an api whose trait and an object below it both declare a functional method of one name and parameter type, as `num(self): ZZ32` in `trait Q comprises { R }` and `object R extends Q`: its export check, 'Unmatched declarations ... due to different method num'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`
- Notes now: siblings: R-739, R-727, R-815, R-835. The component's declaration takes `abstract` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`), the api's not, and `equalMember` compares the modifiers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:969`): so also a dotted method, and with no object or `comprises` clause. It turns on whether a declaration without a body satisfies: the section's note 2 lets a `comprises` trait whose listed types define it; `apis.tex`'s "matching definition" asks a definition; "Import Statements" does not bear. Workaround: `abstract` on the api's declaration.
- The notes gained: component's declaration takes `abstract` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`), the api's not, and `equalMember` compares the modifiers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:969`): so also a dotted method, and with no object or `comprises` clause. It turns on whether a declaration without a body satisfies: the section's note 2 lets a `comprises` trait whose listed types define it; `apis.tex`'s "matching definition" asks a definition; "Import Statements" does not bear. Workaround: `abstract` on the api's declaration.; they lost: overloading check reads `Q`'s `self` at `Q` in the signature and accepts the pair; the export check, which runs after it, matches no member of the component's `Q` with the api's `num`, 'Asbtract method num ... is not declared in the API' (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:791-800`, `:829-850` at b5a758846d); untraced further. The same at b5a758846d...

## Row 837, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object's field declared without a type, 'Must provide type for initializer', and the distance stage, which goes on past the error, then leaves the object unchecked ('Cannot handle (LValue ...'), where the grammar's `FldDecl` lets a field leave out its type
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectFieldWithoutType.test`
- Notes now: Three sites, at 26e4a735c: `scala_src/typechecker/Thunker.scala:91` throws for an object's field whose lvalue has no type; `impls/Decls.scala:163-164` binds the fields for the methods, and `:177-178` for later fields, from the untyped lvalue, 'Cannot handle (LValue ...' (`staticenv/STypeEnv.scala:212`); `compiler/index/FieldGetterMethod.java:31-34` gives its getter no type, 'Pair has no getter called sz'. A probe typing the field from its initializer at the first two compiles and runs `sz = a + b` read in a method. Walk prints PASS. Workaround: write the type, as `Library/CovariantCollection.fss:135`. PureList's one-library compile stops at `Library/PureList.fss:499`'s `ls`.
- The notes gained: Three sites, at 26e4a735c: `scala_src/typechecker/Thunker.scala:91` throws for an object's field whose lvalue has no type; `impls/Decls.scala:163-164` binds the fields for the methods, and `:177-178` for later fields, from the untyped lvalue, 'Cannot handle (LValue ...' (`staticenv/STypeEnv.scala:212`); `compiler/index/FieldGetterMethod.java:31-34` gives its getter no type, 'Pair has no getter called sz'. A probe typing the field from its initializer at the first two compiles and runs `sz = a + b` read in a method. Walk prints PASS. Workaround: write the type, as `Library/CovariantCollection.fss:135`.; they lost: Thrown by `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:91` (the team's) for an object's `SVarDecl` whose lvalue has no type. `XXXObjectFieldWithoutType`, `object Pair(a: ZZ32, b: ZZ32)` with `sz = a + b`: 'Must provide type for initializer List(sz)' at the field; under walk the program prints PASS, so only the compiled path shows it. The distance stage's 'Cannot han...

## Row 917, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (codegen).
- Claim: on the compiled path, a program's one-parameter native binding over `Any`, called with a tuple-typed variable, stops with a `ClassCastException` when the call stands inside a juxtaposition: `println("t: " tName(t1))` for `t1: (ZZ32, ZZ32)` and `tName(x: Any): String` on `stringOps.typeName`
- Reproducer: none
- Notes now: Compiled scratch program `TupNameP.fss` at 551b02858: after 'REACHED', `a: Any = t1; s: String = tName(a)` printed 'tuple via Any: (ZZ32,ZZ32)', and `println("tuple direct: " tName(t1))` stopped: 'class com.sun.fortress.compiler.runtimeValues.FZZ32 cannot be cast to class fortress.CompilerBuiltin$String'. Tried: through an `Any` variable, which runs. Not tried: a function over `Any` that is not a native binding, and the call outside a juxtaposition. A two-parameter binding on `equality.sEquiv` at two tuple variables, `bs(sEq(t1, t2))`, ran. A plain `show(x: Any)` at `t: (ZZ32, ZZ32)` inside a concatenation fails the same (climb batch 38b rung M's skeptic): R-1166's cause.
- The notes gained: A plain `show(x: Any)` at `t: (ZZ32, ZZ32)` inside a concatenation fails the same (climb batch 38b rung M's skeptic): R-1166's cause.

## Row 1094, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object's dotted method that redeclares, with a narrower return type at the same parameter types, a dotted method of a …
- Claim at the base: the compiled checker refuses an object's dotted method that redeclares, with a narrower return type at the same parameter types, a dotted method of a self-typed trait or of a trait that comprises the object: it reads the trait's receiver as the meet, equivalent to the object
- Reproducer: `ProjectFortress/compiler_tests/SelfTypedMethodNarrowedReturn.test`
- Notes now: fixed `500cfd04c`; full text: history, R-1094
- The notes gained: fixed `500cfd04c`; full text: history, R-1094; they lost: siblings: R-879, R-993, R-1127. `toMethodArrows` takes a dotted method's receiver from the index's self type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:214`), the meet that the bodies read; `checkOverridingReturnType` runs `returnTypeCheck` both ways at equal parameter types (`:733-734`), at 0579b62a7f and 8f5f1912ab: 'For g, the return type of (Tn[\On...

## Row 1097, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker checks no return type of an object expression's getter or dotted method against the declaration of its name that it keeps from …
- Claim at the base: the compiled checker checks no return type of an object expression's getter or dotted method against the declaration of its name that it keeps from being inherited: `object extends T getter g(): Number = 3 end`, `T` declaring `getter g(): ZZ32`, passes `fortress typecheck`
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectExpressionGetterReturnType.test`
- Notes now: fixed `500cfd04c`; full text: history, R-1097
- The notes gained: fixed `500cfd04c`; full text: history, R-1097; they lost: siblings: R-570, R-375. `checkOverridingReturnType` runs in the per-provider loop over the unit's named traits and objects (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:377-378`, the call at `:422`), which R-570 names. At 355edea65c and on the base, `fortress typecheck` exits 0 on `mk(): T = object extends T getter g(): Number = 3 end` and on its dotted f...

## Row 1104, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object's field declared by a tuple binding whose right side is not a tuple expression fails verification when the object's …
- Claim at the base: on the compiled path an object's field declared by a tuple binding whose right side is not a tuple expression fails verification when the object's class loads: `(first, second): (ZZ32, ZZ32) = pairOnce()` in `object Pair()` stores the whole tuple in each field and runs the call once per field
- Reproducer: `ProjectFortress/compiler_tests/FieldTupleBindingCompiled.test`
- Notes now: fixed `f887682bd`; full text: history, R-1104
- The notes gained: fixed `f887682bd`; full text: history, R-1104; they lost: siblings: R-837, R-1026. `compiler/codegen/CodeGen.java:5312-5318` (the team's, `a874948ac` `:4340-4346`) takes each field's element only where the right side is a tuple expression of as many elements; any other right side goes whole to each field: 'java.lang.VerifyError: Bad type on operand stack' in `Pair.<init>`, '\=Tuple?...FZZ32,...FZZ32?' not assignable to 'FZZ32'. Walk runs it once (`tes...

## Row 1106, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses the modifier `override` in a generic trait or object where the override's parameter types or the overridden declaration's name a static parameter, which walk runs
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideOverStaticParameterCompiled.test`
- Notes now: siblings: R-650. `checkOverrideCompilable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1204-1213` at c5c2bd6d7a) stops: 'Can't compile an override in a trait or object with static parameters, ...'. At an instance that makes the two parameter types equal, as `G[\Any\]` over `A[\T\]`'s `f(x: T)`, the class held the bridge and the override under one signature: 'ClassFormatError: Duplicate method name'. Walk runs it (`tests/disp1.fss`). An override under a conditional extension stops here too (`compiler_tests/OverrideConditionalExtensionChecker.fss`).
- The notes gained: An override under a conditional extension stops here too (`compiler_tests/OverrideConditionalExtensionChecker.fss`).

## Row 1107, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an `override` in a generic trait that extends a trait under a `where` clause, over an inherited declaration that it …
- Claim at the base: the compiled checker refuses an `override` in a generic trait that extends a trait under a `where` clause, over an inherited declaration that it overrides only by the clause's bound: with `trait G[\T\] extends A[\T\] where { T extends ZZ32 }`, `override f(x: ZZ32)` over `A`'s `f(x: T)`
- Reproducer: `ProjectFortress/compiler_tests/OverrideConditionalExtensionChecker.test`
- Notes now: fixed `500cfd04c`; full text: history, R-1107
- The notes gained: fixed `500cfd04c`; full text: history, R-1107; they lost: siblings: R-773, R-774. The overloading check reads `A`'s `f` with `T` unbounded, the condition not held (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:410-411` at c5c2bd6d7a): on the base 'Invalid overloading of f in trait G', and since the override check reads the same table, also 'Invalid override of f in trait G: ... has the modifier override and does...

## Row 1108, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not check an `override` in an object expression, so one that overrides nothing type checks: `object extends A override f(y: …
- Claim at the base: the compiled checker does not check an `override` in an object expression, so one that overrides nothing type checks: `object extends A override f(y: String): String = "E" end`, beside `A`'s `f(x: ZZ32)`, passes `fortress typecheck`, where walk refuses it at load
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectExpressionOverrideNothing.test`
- Notes now: fixed `500cfd04c`; full text: history, R-1108
- The notes gained: fixed `500cfd04c`; full text: history, R-1108; they lost: siblings: R-570, R-693. The per-provider loop that holds the check visits only the unit's named traits and objects (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:377` at c5c2bd6d7a), as for R-570. `bin/fortress typecheck` of that object expression in `mk(): A`, with `run() = println(mk().f(3))`, exits 0; walk: 'Invalid override of f in *objectexpr_ObjectEx...

## Row 1109, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object's `override` hides every declaration of its name that the object inherits, not only those it overrides: with trait `A`'s …
- Claim at the base: under walk, an object's `override` hides every declaration of its name that the object inherits, not only those it overrides: with trait `A`'s `f(self, other: ZZ32)` and `f(self, other: String)` and object `B`'s `override f(self, other: Number)`, `f(B, "s")` stops, 'Unification error'
- Reproducer: `ProjectFortress/tests/OverrideKeepsOtherOverloadsWalk.fss`
- Notes now: fixed `96acaae71`; full text: history, R-1109
- The notes gained: fixed `96acaae71`; full text: history, R-1109; they lost: siblings: R-614, R-650. `Constructor` records each name that the object's own declarations override and gathers no declaration of that name from its traits (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:243-250`, `:274`, `:833`, `:844` at 13f4fdea75): 'Unification error: Closure/Constructor for f param 1 (other:Number) got arg "s" of type String'; the dotte...

## Row 1126, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call on a receiver assumed at a trait of a method name that the trait overloads by two generic dotted methods stops, 'Missing type U': …
- Claim at the base: under walk, a call on a receiver assumed at a trait of a method name that the trait overloads by two generic dotted methods stops, 'Missing type U': `(Inherits asif Tk).tk(1, 2)` with `tk[\U\](y: U, z: U)` beside `tk[\U\](y: U, z: U, w: U)` in `trait Tk`
- Reproducer: `ProjectFortress/tests/AsIfGenericMethodOverloadsWalk.fss`
- Notes now: fixed `96acaae71`; full text: history, R-1126
- The notes gained: fixed `96acaae71`; full text: history, R-1126; they lost: siblings: R-1057, R-922, R-760. `DottedMethodApplication.asMethodOverloads` finishes the trait's members' overloaded function (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java:131` at 529e8955ba), which reads the generic methods' parameter types without their static parameters, R-760's mechanism; alike on the base. The same calls on the object itse...

## Row 1128, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker types a variable that a `typecase` without a binding narrows at its original type, not at its intersection with the arm's type: …
- Claim at the base: the compiled checker types a variable that a `typecase` without a binding narrows at its original type, not at its intersection with the arm's type: with `v: Any`, the arm `ZZ32 => v.asString` is refused, 'Any has no getter called asString' under the one library; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/TypecaseNarrowsVariable.test`
- Notes now: fixed `bb5ae1091`; full text: history, R-1128
- The notes gained: fixed `bb5ae1091`; full text: history, R-1128; they lost: refused under either library; the same body at `v: ZZ32` compiles (`repro/TypecaseNarrowAsStringZZ.fss`); 17 of the count's 19 one-library refusals 'Any has no getter called asString' (`compile-ladder/suite-compiled-2026-11-24/REPORT.md`)

## Row 1146, rewritten (claim, spec, reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check refuses a unit whose own two overloads on closed traits an imported declaration covers at their meet, where the unit never refers to the name: a component that only implements an api, `choose(s: S)` and `choose(t: T)` beside an imported `choose(v: V)`
- Claim at the base: walk's load check refuses a unit whose own two overloads on closed traits are covered by an imported declaration at their meet: `choose(s: S)` and `choose(t: T)` beside an imported `choose(v: V)`, 'first parameters t:[T] and s:[S] are unrelated'
- Reproducer: `ProjectFortress/tests/XXXImportedCoverExportedWalk.fss`
- Notes now: siblings: R-936, R-551, R-1141. One overload set holds a unit's own and imported declarations (`Specification/basic/components/source-code.tex:257-259`). Walk checks the own set in the set that joins it with the imports (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:137-147` at eaa3114b7), which the overload rewrite builds only at a reference (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:112`); else the own set is checked alone (`BuildEnvironments.forFnDecl3`): '... are unrelated'. A unit that refers to the name loads (`ImportedCoverMeetRuleWalk`).
- The notes gained: One overload set holds a unit's own and imported declarations (`Specification/basic/components/source-code.tex:257-259`). Walk checks the own set in the set that joins it with the imports (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:137-147` at eaa3114b7), which the overload rewrite builds only at a reference (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:112`); else the own set is checked alone (`BuildEnvironments.forFnDecl3`): '... are unrelated'. A unit that refers to the name loads (`ImportedCoverMeetRuleWalk`).; they lost: A unit's own and its imported declarations of a name are one overload set (`Specification/basic/components/source-code.tex:257-266`), so the cover `choose(v: V)` from api `CovV` meets the Meet Rule. Walk: '... are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present'. The compiled checker accepts the unit, and its run takes the body at `S` (R-1141).

## Row 1147, rewritten (claim, reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a unit that imports two declarations of one signature from two apis, and runs one of the two bodies by no rule of the language: `import ImportsDuplicateSignatureA.{...}` and `import ImportsDuplicateSignatureZ.{...}`, each declaring `pick(x: ZZ32): String`, print one api's body
- Claim at the base: walk loads a unit that imports two declarations of one signature from two apis, and runs one of the two bodies by no rule of the language: `import DupApiA.{...}` and `import DupApiZ.{...}`, each declaring `pick(x: ZZ32): String`, print 'body of DupApiZ'
- Reproducer: `ProjectFortress/tests/XXXImportsDuplicateSignatureWalk.fss`
- Notes now: siblings: R-1142, R-813, R-1267, R-1287, R-1288. P-181: two imports of one signature are refused as duplicates. The set that joins a unit's declarations of a name with its imports adds an import that declares the name once as checked already (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:179` at ad7490902), so it is compared with nothing. Checking it refuses the pair, and also `Library/QuickCheck.fss` (R-1287) and two team tests (R-1288), so it waits for their repair. The compiled checker refuses the pair, 'There are multiple declarations of pick'.
- The notes gained: R-813, R-1267, R-1287, R-1288. P-181: two imports of one signature are refused as duplicates. The set that joins a unit's declarations of a name with its imports adds an import that declares the name once as checked already (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:179` at ad7490902), so it is compared with nothing. Checking it refuses the pair, and also `Library/QuickCheck.fss` (R-1287) and two team tests (R-1288), so it waits for their repair. The compiled checker refuses the pair,; they lost: R-813. P-181: two imports of one signature are refused as duplicates. Imported by name, in either order (`DupUse.fss`, `DupUseR.fss` beside it), walk runs the same body; the compiled checker refuses both,

## Row 1151, rewritten (claim, status, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, CONTESTED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a numerals' array literal whose numerals' default type is not the declared element type: `g: RR64[3] = [0 1 3]`, 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', and `q: QQ[2] = [0.5 1.5]`; walk binds both
- Claim at the base: against the one library the checker refuses a numerals' array literal at a declared number array type: `g : RR64[3] = [ 0.0 1.0 3.14 ]`, 'Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\], ...),0,3\], but declared type is Array1[\RR64,0,3\]', as is `ZZ32[2] = [5 6]`; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/XXXNumeralArrayLiteralWiderElement.test`
- Notes now: siblings: 1245. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f); walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). It turns on whether a binding's declared array type fixes its literal's numerals' type: P-173 fixes one at a place whose declared type has a coercion from it, names no aggregate's element so, and gives a type parameter that numerals fix their narrowest default, which reads the element type so; aggregate.tex types the literal as its elements' union; Import Statements' sentence does not reach it. The reading is the curator's.
- The notes gained: siblings: 1245. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f); walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). It turns on whether a binding's declared array type fixes its literal's numerals' type: P-173 fixes one at a place whose declared type has a coercion from it, names no aggregate's element so, and gives a type parameter that numerals fix their narrowest default, which reads the element type so; aggregate.tex types the literal as its elements' union; Import Statements' sentence does not reach it. The reading is the curator's.; they lost: The team's `sequivTest.fss:36`, the one library's only error in the file at the gate's step 7. `fortress typecheck` with `FORTRESS_LIBRARY=one` on `tests/ArrayLiteralLocalVar.fss`: 'Right-hand side has type Array1[\OR(NaturalNumeral[\1,10,7\],NaturalNumeral[\1,10,8\]),0,2\], but declared type is Array1[\ZZ32,0,2\]'. The checker types the literal at the union of its elements' numeral types. By P...

## Row 1156, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker types a `try` with a `finally` clause as the join of its block's, its catch clauses' and its finally clause's types, so `x: ZZ32 …
- Claim at the base: the compiled checker types a `try` with a `finally` clause as the join of its block's, its catch clauses' and its finally clause's types, so `x: ZZ32 = try four() catch e Exception => five() finally () end` is refused, 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.'
- Reproducer: `ProjectFortress/compiler_tests/TryFinallyValueCompiled.test`
- Notes now: fixed `bb5ae1091`; full text: history, R-1156
- The notes gained: fixed `bb5ae1091`; full text: history, R-1156; they lost: siblings: R-890, R-891, R-1074. `impls/Misc.scala:822-826` (at eaa269f9e7) joins the finally block's type into the `try`'s, as its comment says (`:786`); the text: the finally block's type "must be ()", and the `try` completes "with the provisional value of the try expression". The numeral joins take no `try` with a `finally`, so `x = try 4 catch e Exception => 5 finally println("fin") end` is...

## Row 1158, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator crashes with a `NullPointerException` on an `extends` clause that gives a generic trait a tuple or arrow static argument whose …
- Claim at the base: the code generator crashes with a `NullPointerException` on an `extends` clause that gives a generic trait a tuple or arrow static argument whose element is itself a tuple or an arrow, as `Holder[\((String, ZZ32), ZZ32)\]` or `Holder[\(String -> ZZ32, ZZ32)\]`, which the checker accepts
- Reproducer: `ProjectFortress/compiler_tests/ExtendsGenericAtNestedTuple.test`
- Notes now: fixed `f887682bd`; full text: history, R-1158
- The notes gained: fixed `f887682bd`; full text: history, R-1158; they lost: siblings: R-889. 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null', alike on the base and after rung G: `CodeGen.generateTypeReference`'s tuple and arrow branches give an element that is neither a trait type, a type variable nor `Any` back to `generateTypeReference` with a null name (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6758`,...

## Row 1162, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not bind `outcome` in a function's `ensures` clause: `positive(x: ZZ32): ZZ32 ensures { outcome > 0 provided true } = x` is …
- Claim at the base: the compiled checker does not bind `outcome` in a function's `ensures` clause: `positive(x: ZZ32): ZZ32 ensures { outcome > 0 provided true } = x` is refused, 'Variable 'outcome' not found', with or without the `provided` part; walk binds it
- Reproducer: `ProjectFortress/compiler_tests/EnsuresOutcomeBound.test`
- Notes now: fixed `bb5ae1091`; full text: history, R-1162
- The notes gained: fixed `bb5ae1091`; full text: history, R-1162; they lost: siblings: R-119, R-701, R-781. `fortress typecheck` refuses it against the prelude and with `FORTRESS_LIBRARY=one`; `functions.tex:519-522` binds `outcome` implicitly to the return value. The disambiguator puts `outcome` in scope (`scala_src/disambiguator/ExprDisambiguator.scala:552`); where the checker loses it is not traced. Once the checker binds it, the code generator still refuses the cont...

## Row 1165, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as unreachable a `typecase` clause whose tuple pattern nests a tuple at an element of static type `Any`: for `a: Any, b: …
- Claim at the base: the compiled checker refuses as unreachable a `typecase` clause whose tuple pattern nests a tuple at an element of static type `Any`: for `a: Any, b: Any`, `typecase (a, b) of (ZZ32, q: (s: String, ZZ32)) => s` is refused, 'is unreachable'; walk takes it for `(3, ("k", 4))`
- Reproducer: `ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.test`
- Notes now: fixed `bb5ae1091`; full text: history, R-1165
- The notes gained: fixed `bb5ae1091`; full text: history, R-1165; they lost: siblings: R-1064, R-1081. A value of `Any` can be a tuple, so the clause's type meets the selector's; with `b: (Any, Any)` the checker accepts the clause, on the prelude and with `FORTRESS_LIBRARY=one`. Where the checker decides reachability is not traced. Workaround: declare the element at a tuple type.

## Row 1166, rewritten (claim, spec, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a pair-valued call as the argument of a function whose one parameter has type `Any` passes the pair as two JVM arguments: the callee gets the second element, the first stays on the stack: `show(pairOf(k))` answers for a `ZZ32`; in a `try` with a `catch`, verification fails
- Claim at the base: on the compiled path a `try` whose block ignores a pair-valued call, `ignore(f())` for `f: () -> (ZZ32, ZZ32)`, then answers a `Boolean`, with a `catch` clause naming `DivisionByZero`, fails the JVM's verification when its class loads: 'Inconsistent stackmap frames at branch target 60'
- Reproducer: `ProjectFortress/compiler_tests/XXXPairCallAtAnyCompiled.test`
- Notes now: siblings: R-1080, R-917, R-322, R-526, R-891. `ignore(f())` for `f: () -> (ZZ32, ZZ32)` compiles to both elements, then `invokestatic FortressLibrary.ignore:(Lfortress/AnyType$Any;)`, one parameter; the first element left at the `try`'s join gives 'Inconsistent stackmap frames at branch target 60' (`one_library_tests/XXXOneLibraryTryIgnorePair.test`), not `forTry`'s frames (javap at dc5a8bd2c). Walk passes the pair. `tests/DivRemDivModWalk.fss` meets it compiled. Workaround: bind the call first, `p: Any = f()`, and pass `p`.
- The notes gained: R-1080, R-917, R-322, R-526, R-891. `ignore(f())` for `f: () -> (ZZ32, ZZ32)` compiles to both elements, then `invokestatic FortressLibrary.ignore:(Lfortress/AnyType$Any;)`, one parameter; the first element left at the `try`'s join gives 'Inconsistent stackmap frames at branch target 60' (`one_library_tests/XXXOneLibraryTryIgnorePair.test`), not `forTry`'s frames (javap at dc5a8bd2c). Walk passes the pair. `tests/DivRemDivModWalk.fss` meets it compiled. Workaround: bind the call first, `p: Any = f()`, and pass `p`.; they lost: R-322, R-526, R-891. Under the one library, probes of rung N (`bin/fortress compile` and `run`, FORTRESS_LIBRARY=one): the same function with `f: () -> ZZ32` runs, so does `(a, b) = f()` in the `try`, and so does `ignore(f())` of the pair outside a `try`. The failing frame holds the `catch` variable and an `FBoolean` where the join expects `FValue` and `FBoolean`. `tests/DivRemDivModWalk.fss` m...

## Row 1250, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the native-wrapper generator's refusal of a Java method with an unmapped type names the type and not the method: 'No Fortress type (yet) for foreign Java type descriptor ...'
- Reproducer: none
- Notes now: siblings: R-368, the refusal of the whole import. `toImplFFFF` is given the method's name and throws with the type's descriptor alone (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:295-302`, at e0b8983db). Its fix, naming the method from `inputClassName` and `method_name` there, passed an `XXX` compile test of a helper whose class has a public method over the class itself, run alone; no such test can be gated (R-1299), so the fix was reverted (climb batch 38b rung M).
- The notes gained: Its fix, naming the method from `inputClassName` and `method_name` there, passed an `XXX` compile test of a helper whose class has a public method over the class itself, run alone; no such test can be gated (R-1299), so the fix was reverted (climb batch 38b rung M).

## Row 1258, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a name inside a nested tuple pattern of a `typecase` clause is read as a top-level variable: `(ZZ32, q: (s: String, ZZ32)) => …
- Claim at the base: on the compiled path a name inside a nested tuple pattern of a `typecase` clause is read as a top-level variable: `(ZZ32, q: (s: String, ZZ32)) => tag(s)`, for `b: (Any, Any)`, compiles, and the run stops, 'NoClassDefFoundError: TypecaseTypeOnlyElementWalk$s'; walk binds `s` to `"k"`
- Reproducer: `ProjectFortress/compiler_tests/TypecaseNestedPatternNameCompiled.test`
- Notes now: fixed `f887682bd`; full text: history, R-1258
- The notes gained: fixed `f887682bd`; full text: history, R-1258; they lost: siblings: R-498, R-1165. At 6b27ad02c, `cd ProjectFortress && ../bin/fortress compile tests/TypecaseTypeOnlyElementWalk.fss && ../bin/fortress run TypecaseTypeOnlyElementWalk`, under the prelude, and step 7's runner under both libraries: the run stops in `third` (`:21`), after the asserts of `first` and `second`, whose names stand at the pattern's top level, pass. By reading, no run shows it: `...

## Row 1267, rewritten (claim, reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a unit whose two on-demand imports declare one name at two types that do not exclude each other, with nothing at their meet, and runs one body by no rule: `pick(x: S)` and `pick(x: T)` from two apis, an object `V` extending both, `pick(s)` for `s: S = V` prints one api's body
- Claim at the base: walk loads a unit whose two on-demand imports declare one name at two types that do not exclude each other, with nothing at their meet, and runs one body by no rule: `pick(x: S)` and `pick(x: T)` from two apis, an object `V` extending both, `pick(s)` for `s: S = V` prints the second api's body
- Reproducer: `ProjectFortress/tests/XXXOnDemandImportsMeetWalk.fss`
- Notes now: siblings: R-1147, R-1142. The declarations that a component declares or imports, on demand too, must satisfy the overloading rules, so the set breaks the Meet Rule: the compiled checker refuses it, 'Invalid overloading of pick' (`compiler_tests/XXXOnDemandImportsMeet`). R-1147's mechanism: each api declares the name once, so walk compares the two with nothing; with R-1147's check (dae037f67) walk refused the set at load, '... are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present'.
- The notes gained: (`compiler_tests/XXXOnDemandImportsMeet`). R-1147's mechanism: each api declares the name once, so walk compares the two with nothing; with R-1147's check (dae037f67) walk refused the set at load, '... are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present'.; they lost: (`compiler_tests/XXXOnDemandImportsMeet`), where the base compiled it and ran the first api's body. Walk, from `ProjectFortress/compiler_tests`, `../bin/fortress OnDemandImportsMeet.fss` on da7e3d7eb and on the rung (walk's code unchanged): 'body of OnDemandImportsMeetZ'.

## Row 1287, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: `Library/QuickCheck.fss` imports `List` and `Set` on demand and refers to `singleton`, so its overload set holds `List`'s and `Set`'s `singleton[\E\](e: E)`, two declarations of one signature, which the No Duplicates Rule refuses; walk loads it
- Reproducer: none
- Notes: siblings: R-1147, R-101. QuickCheck's call writes `singleton[\K,V\]`, `Map`'s (`Library/QuickCheck.fss:478`). Walk compares no import that declares a name once (R-1147); with that check (dae037f67), `ant testSystem` on 9dd37a250 stopped five programs that import QuickCheck at load, tests/QuickCheckTest.fss among them: 'Overloading of singleton[\E\](e:E):List.List[\E\] ... and singleton[\E\](x:E):Set.Set[\E\] ... fails because their parameter lists have the same types' (`Library/List.fss:497`, `Library/Set.fss:71`). Workaround: `except { singleton }` on QuickCheck's imports of `List` and `Set`.

## Row 1288, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: a unit that imports `Set` and `Map` on demand and writes a set aggregate `{...}` holds `Set`'s `opr {[\E extends StandardTotalOrder[\E\]\] es: E... }` beside `Map`'s `opr {[\Key,Val\] }`, which both take no element and are refused by the overloading rules; walk loads it
- Reproducer: none
- Notes: siblings: R-101, R-1147. The two declarations are `Library/Set.fss:106` and `Library/Map.fss:189`. Walk compares no import that declares a name once (R-1147); with that check (dae037f67), `ant testSystem` on 9dd37a250 stopped the team's tests/parametricListCompr.fss and explicitStaticArgsToAggregates.fss at load, at `{B}`: 'Overloading of {_}[\E extends StandardTotalOrder[\E\]\](es:E...):Set.Set[\E\] ... and {_}[\Key,Val\]():Map.Map[\Key,Val\] ... fails because of ambiguity in overlapping rest'. Workaround: `except` the operator on one of the two imports, as for `BIG CUP` (R-101).

## Row 1289, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a generic dotted method `g[\U\](x: U)` beside a plain one of its name whose parameter type is a trait inside its declared domain, as `g(x: Number)`, is refused at load, 'at least one pair of parameters must have excluding types', declared by one object or the generic inherited
- Reproducer: `ProjectFortress/tests/XXXGenericMethodBesidePlainAtTraitWalk.fss`
- Notes: siblings: R-760, R-697, R-1270. `OverloadedFunction.validOnDeclaredDomains` reads no symbolic instance of a generic dotted method beside a plain method (NOT_READ, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:813-832` at eaa3114b7), so the team's check judges the pair, passing it only where the plain parameter type is an object type, as `ZZ32` (R-697). The plain domain lies inside the generic one at equal return types (P-45); `FORTRESS_LIBRARY=one fortress typecheck` accepts the test. 'Missing type U' (R-760) hid the own form on the base.

## Row 1290, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call of a functional method that writes static arguments runs the receiver's plain functional method of the name beside an inherited generic one: `m[\ZZ32\](Ob, n)`, with `Ob`'s `m(self, x: ZZ32)` beside `Tr`'s `m[\U\](self, x: U)`, runs the plain one
- Reproducer: `ProjectFortress/tests/FunctionalMethodStaticArgsWalk.fss`
- Notes: siblings: R-744, R-1257, R-724. F-433's rule, a call that writes static arguments reaches only the declarations whose static parameters take them, is the coordinator's reading, which the curator has not decided, so the test pins today's answer, 'plain', alike on the base. Walk's dotted call (R-744, `tests/DottedStaticArgsPlainBesideGenericWalk.fss`) and top-level function call (`tests/DispatchWrittenStaticArgWalk.fss`) run the generic instance. `FORTRESS_LIBRARY=one fortress typecheck` accepts the test; compiled, the code generator stops, ClassCastException (R-724).

## Row 1291, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a trait's override with static parameters of its own whose bound names a type overrides nothing: trait `M` extending `D` with `override k[\U extends Number\](x: U)` over `D`'s `k(x: ZZ32)`, and `F.k(n)` for an object `F` extending `M` runs `D`'s `k`
- Reproducer: `ProjectFortress/tests/XXXTraitGenericOverrideWalk.fss`
- Notes: siblings: R-1109, R-1230, R-1289. `Constructor.overriddenBy` reads a generic override on its declared domain by walk's inference (`OverloadedFunction.instanceHolding`), which reads the types in `getWithin()` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:970` at 35b3eb4fcd), for a trait method the trait's member environment, which encloses no scope: the bound is not read, 'FAIL: J1/0:D =/= J1/0:M'. An unbounded one in a trait, and an object's, override (`tests/OverrideKeepsOtherOverloadsWalk.fss`). `typecheck` accepts the test; compiled, R-1230.

## Row 1292, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: where the overloading check would refuse an override whose return type is no subtype of the overridden one's, a call of a library declaration on the pair's tie, which P-60's clause types by an intersection with no value, is refused 'Ambiguous call' and the checker stops before the override's refusal
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideReturnTypeTieNoValueCall.test`
- Notes: siblings: 1286, 1285. `A`'s `f(self, other: ZZ32): String`, `object B extends A` with `override f(self, other: Number): ZZ32`, `println(f(B, 17))`: 'Ambiguous call to function println: of the declarations applicable to an argument of type BottomType, ...'. `impls/Functionals.scala:1278-1284` types the tie by `String & ZZ32`; `println` is the library's, so its error is not held (`:1291`), and `compiler/StaticChecker.java:257-261` stops before the overloading check (at 26e4a735c). Without the call, the override's refusal (`XXXOverrideReturnTypeNotSubtype`). The test pins today's message; the repair, the set's refusal in the call's error's place or beside it, is the curator's.

## Row 1293, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (tests).
- Claim: seventeen programs of `ProjectFortress/tests/` read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, `else => v.asString`, which the compiled checker refuses against the one library, 'Any has no getter called asString'; walk runs them
- Reproducer: `ProjectFortress/tests/IntegerMaxNumMinNum.fss`
- Notes: siblings: 1128. The `else` clause has no guarding type, so the variable keeps its type there; `Any` declares no member (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`) and `Object` the getter (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-34`). The programs, each `tests/X.fss`: InferCoercionRungK, IntSemanticsRungI, IntegerConversionsWalk, IntegerMaxNumMinNum, IntegerMinMaxRungM, IntegerOrderNumerals, IntegerPowerContractWalk, NatValueZZ32Walk, NativeHelperShiftPowerWalk, NumeralLeftOfRR32Walk, NumeralWithNN32, RR32SiblingRungV, StringAvFlat, WrapOperatorsRungD, XXXInferExpectedTypeRungK, XXXInferVarargsRungK, ZZ32BigEndsWalk. Workaround: `else => "" \|\| v`.

## Row 1294, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker types a variable that a `typecase` without a binding narrows, in a clause not below its type, at its own type, not at their intersection: for `s: Shape`, `Marked => s.mark()`, 'No such method Shape.mark.', and for `x: X` of a type parameter, `ZZ32 => x + 1`; walk runs both
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseNarrowsToIntersection.test`
- Notes: siblings: 1128, 1072, 1067, 559. `checkClause` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, at 4b6d14689) rebinds the variable only where the clause's type is strictly below its own. Rebound at an intersection (cee49adc0), programs the base runs fail: a bound's method on a type parameter's value or a local bound to `self`, 'No such method AND(Marked,X).name.' (R-1072); the value returned at a type parameter instantiated at an object, a VerifyError (R-1067); passed to a generic, 'Unable to read serialized data for Intersection' (R-559). Workaround: name the binder, `m: Marked => s.name() \|\| m.mark()`.

## Row 1295, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses an array literal of numerals beside a `ZZ32` value or a negated numeral at a `ZZ32` array type: `[k 2 3]` for `k: ZZ32` and `[-1 2 3]` at `ZZ32[3]`, 'Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],...),0,3\], ...'; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/XXXNumeralArrayLiteralMixedElement.test`
- Notes: siblings: 1151, 1245. `numeralsAtDefault` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, at 2e5c9aa0f) converts a literal's numerals into their default only where every element is a numeral; a negated numeral, folded, is typed `ZZ32`, so its literal is mixed. With the numerals at their default, `ZZ32`, the literal is an `Array1[\ZZ32,0,3\]` under either reading of P-173.

## Row 1296, opened

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED. Class: implementation gap (walk).
- Claim: an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral differs between the paths: `y = if pick(true) then 4 else 5.5 end` prints `4.0` compiled, the numerals joined at their narrowest default, and `4` under walk, the taken numeral's default
- Reproducer: `ProjectFortress/compiler_tests/LiteralDefaultResultCompiled.test`
- Notes: siblings: 1156. True on the base (dc5a8bd2c) for an `if` and a `try` without a `finally` clause; the rung's joins take a `try` with one too. The checker's joins (`impls/Functionals.scala`, `joinNumerals`, `joinInto`) read the branches as one type parameter that the numerals fix, P-173's narrowest default; P-173 gives a numeral that nothing fixes its own default, and `if.tex` types an `if` as the union of its branches' types, which walk's `4` meets. No rule decides which, and source-code.tex's "Import Statements" does not bear; the test pins the compiled join. Workaround: write the integer numeral with a radix point, `4.0`.

## Row 1297, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker hides an enclosing `ensures` clause's `outcome` from the requires clause of a function declared inside that clause's expression, 'Variable 'outcome' not found.', where the text puts it in scope; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXOutcomeInNestedRequires.test`
- Notes: siblings: 1162, 701. `outer(x: ZZ32): ZZ32 ensures { (do inner(y: ZZ32): ZZ32 requires { outcome > 0 } = y; inner(outcome) end) > 0 } = x`: walk prints 3. The `SContract` case (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, at 32835391a) conceals every binding named `outcome` from a requires clause, a provided subclause and an invariant clause; the text scopes the outer one over the whole ensures expression, the inner one over the inner ensures expression only. The base refused the outer `inner(outcome)` instead (R-1162). Workaround: pass the value as an argument. The repair's way is the curator's.

## Row 1298, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on the compiled path a call of a value of static type `Any`, `(v(3)).asString` for `v: Any`, is reported nowhere: `fortress typecheck` and `fortress compile` print nothing and exit 0, the compile writes no jar, and `fortress run` stops 'Could not load'; walk runs the call
- Reproducer: none
- Notes: The same on the base (dc5a8bd2c) and on 32835391a, under the prelude, with fresh caches, so not R-757. `fortress compile -debug stacktrace` prints an empty line and a stack from `ApplicationErrorFactory.makeApplicationError` at `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1181` (`resolved`, at 32835391a). By the text a value whose type is no arrow type is a non-function element, so `v(3)` is a juxtaposition, and none applies to `(Any, ZZ32)`. No gated test can pass while it shows: a typecheck reports no error. Workaround: declare the value at an arrow type.

## Row 1299, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a compile whose Java import is refused leaves the refusal in its JVM: a later link in the same JVM, of a program that imports no Java, fails with the same errors, so a gated test of such a refusal fails every compiled test after it in its track
- Reproducer: none
- Notes: siblings: R-368, R-1250, R-882. At 9529a3f89, `fortress junit` of an `XXX` compile test that binds a helper whose class holds a public method over the class itself, then `PlainAfter.test` (compile, link, run of `println("PASS")`), in one JVM: the compile passes and the link fails, 'No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/probeOpsD;''; alone, all three pass. In `ant testQuick` at 235f21f48, 217 compiler-track tests after such a test failed, each with its refusal. Not traced. Workaround: no gated test of a refused Java import.

## Row 1300, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic dispatch that reads the static argument of an object extending a generic trait at a tuple or arrow type dies in the object's RTTI, 'IllegalMonitorStateException' in its `lazyInit`: `probe(h, p)` for `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)`
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleStaticArgDispatchCompiled.test`
- Notes: siblings: R-1158. At 2212ddf1f, and on the base (dc5a8bd2c) through `old-fortress.sh` with `Holder[\(String, ZZ32)\]` and `Holder[\String -> ZZ32\]`: the run stops in `PairHolder$RTTIc.lazyInit`, called from the RTTI's `Holder__1` getter that the dispatch calls; walk answers 'generic'. With `Holder[\String\]` the same program runs. The `lazyInit` is written by `CodeGen` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6586-6640`); no other exception is printed. Not traced. A method call and a `typecase` at the instance do not read the RTTI.

## Row 1301, opened

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a `typecase` clause whose element pattern is one parenthesized name with its type: `(ZZ32, q: (s: String)) => tag(s)` for `a: Any, b: String` gives 'is unreachable' and 'Variable 's' not found'; walk takes it for `(3, "k")` and binds `s`
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseParenthesizedElementPattern.test`
- Notes: siblings: R-1165, R-1064. A tuple type has two or more element types, so the clause's type is `(ZZ32, String)`, which the selector's type holds; walk answers 'string k', a non-tuple pattern's one name binding its whole value: that binding is F-417's default, which the curator has not decided, and stays open; the clause's reachability is settled. The checker refuses the same at dc5a8bd2c, at 2212ddf1f and with rung T's checker at e7e92911d (`fortress typecheck`); where it reads the pattern's type is not traced. Workaround: `(ZZ32, s: String)`.

## Row 1302, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a method that a generic trait declares beside one it inherits under a conditional extension whose bound makes the two exclude: `f(x: String)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` beside `A`'s `f(x: T)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadConditionalExtensionChecker.test`
- Notes: siblings: R-1107, R-1240, R-1252. The per-provider loop's overloading check reads the inherited declaration's parameter type at the trait's static parameters alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:532-539`), `T` unbounded, where `STypesUtil.providedAndOverridden` reads an override's relation to it under the entry's conditions. The pair excludes at every instance where `G` extends `A`.

## Row 1303, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not check that an object expression defines each abstract method that it inherits: `mk(): A = object extends A end`, `A` declaring `f(x: ZZ32): String` with no body, passes `fortress typecheck`, which refuses a named object so; walk refuses it at load
- Reproducer: none
- Notes: siblings: R-375, R-665, R-1108. `AbstractMethodChecker.checkObjectExpression` finds the abstract method, but its error is commented out ("The typechecker needs for object expression types to have names", `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala:217-231` at cf5f6d4db). `bin/fortress typecheck` exits 0 at dc5a8bd2c and at cf5f6d4db; for `object Ob extends A end`, 'has no concrete implementation in the object Ob'; walk: 'Object *objectexpr_ObjectExpr ... does not define an abstract method declared in type A'. No compiled test is green while it shows: a compile stops at 'Can't compile ObjectExpr' (R-375).

## Row 1304, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk does not check a setter's parameter type against the return type of the getter of its name, which the compiled checker does: `object Ob` with `getter g(): ZZ32` and `setter g(v: String)` runs under walk; the checker refuses it, 'The parameter type of a setter must be the same as'
- Reproducer: none
- Notes: The team's checker states the rule, that a setter's parameter type is its getter's return type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala` at a874948ac, `:291-304`), pinned by the team's `ProjectFortress/compiler_tests/XXX6h.test`; P-26 reads it as the language's rule. The section's note agrees, 'A getter is required to have a type consistent with a corresponding setter.', which a release omits (P-96). A getter and a setter are not overloads, so the overloading rules do not bear. `bin/fortress` on that object, `println(Ob.g)`, prints 1, rc 0, at cf5f6d4db.

## Row 1305, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk does not check a dotted method's or getter's return type against the inherited one that it redeclares at the same parameter types: `object Ob extends T` that redeclares `m(x: ZZ32): ZZ32` as `m(x: ZZ32): Number` and `getter g(): ZZ32` as `getter g(): Number` runs; the checker refuses both
- Reproducer: none
- Notes: siblings: R-1304, R-1172, R-1097. The checker reads the pair by the Return Type Rule (F-394), 'For m, the return type of (Ob, ZZ32)->Number ... should be a subtype of the return type of (T, ZZ32)->ZZ32', and the same for g; walk on the program, `println(Ob.m(1))` and `println(Ob.g)`, prints 4 and 6, rc 0 (on dc5a8bd2c and on 2df78f47a's build). An object expression's widened dotted method runs alike (climb batch 38b rung O's skeptic, `Sk2OeWidenDotted`). Workaround: a return type at or below the inherited one's.
