<!-- The record-landing workflow's evidence of the gap ledger: each row that 47ec9dd49..369be63bc opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 1069, 1367, 1469, 1514, 1538
- closed as FIXED: 1336, 1366, 1439, 1501, 1502, 1504, 1511, 1512, 1526, 1535, 1536, 1537, 1539, 1543, 1545, 1548, 1549, 1551, 1552, 1554, 1556, 1557, 1563, 1564
- rewritten: 1516
- opened: 1565, 1566, 1567, 1568, 1569, 1570, 1571, 1572, 1573, 1574, 1575, 1576, 1577, 1578, 1579, 1580, 1581, 1582, 1583, 1584, 1585, 1586, 1587, 1588, 1589, 1590, 1591, 1592, 1593, 1594, 1595

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 1069, noted

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-BOUNDED. Class: implementation gap (tests).
- Claim: `ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` can fail in `ant testFast` on a loaded machine: its four tasks wait 60 s at a barrier on a pool of four threads, and the case ends in `AssertionError`; alone it passes in 0.08 s
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java`
- Notes now: Seen once, in testFast at `3f3984e82f` (load average 9 to 12 on 4 CPUs): 'testFourTasksAddIntoOneElementInsideAtomic took 60.01 sec … java.lang.AssertionError', at `onPool` (`ArrayStoreJUTest.java:197`); the barrier is `:204`, the forks and in-order joins `:218-219`. `ant testOnly -DtestPattern=ArrayStoreJUTest` right after: 8 run, 0 failures. The class reaches no code generator or class loader. Not tried: a pool whose primordial task joins a stolen task while a fourth stays queued, leaving three tasks at the barrier. Seen in climb batch 42c's gate at 7030dbaf41, beside the distance stage, load 1.66 4.91 4.66 after: TimeoutException at ArrayStoreJUTest.java:207; nothing it reaches changed.
- The notes gained: Seen in climb batch 42c's gate at 7030dbaf41, beside the distance stage, load 1.66 4.91 4.66 after: TimeoutException at ArrayStoreJUTest.java:207; nothing it reaches changed.

## Row 1336, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on the compiled path, inside an object, a naked call of the name of one of its dotted methods runs the top-level function of that name, which the …
- Claim at the base: on the compiled path, inside an object, a naked call of the name of one of its dotted methods runs the top-level function of that name, which the method shadows: `pick(x, k, 100)` in `O`'s `pick(x: ZZ32)` prints PASS; walk calls the method and stops, 'Unification error ... got arg (1,5,100)'
- Reproducer: `ProjectFortress/tests/DottedMethodShadowsRefused.test`
- Notes now: fixed `0ae139f8a`; Its other shape, DottedMethodScopeInheritance.; full text: history, R-1336
- The notes gained: fixed `0ae139f8a`; Its other shape, DottedMethodScopeInheritance.; full text: history, R-1336; they lost: siblings: 1511. A dotted method declared in an object shadows a top-level function of its name within the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), and a call without a receiver there is a naked method invocation (`basic/expressions/function-calls.tex`), so the call is a static error of arity. The checker accepts it and the code runs the top-level `pick`; not traced....

## Row 1366, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id', comparing a declaration whose type has an `opr` static parameter: …
- Claim at the base: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id', comparing a declaration whose type has an `opr` static parameter: `pick[\opr ODOT\](x: OpBox[\ODOT\])` beside `pick(x: Shape)`, or an object `OpBox[\opr ODOT\]` with a trait's method
- Reproducer: `ProjectFortress/compiler_tests/OprArmDispatchLink.test`
- Notes now: fixed `27f87c7aa`; full text: history, R-1366
- The notes gained: fixed `27f87c7aa`; full text: history, R-1366; they lost: siblings: R-366, R-1157. Four sites read the parameter's name as an `Id`: `SNodeUtil.alphaRenameTypeSchema` (`scala_src/useful/SNodeUtil.scala:197`) and the inference variables of `TypeSchemaAnalyzer` (`scala_src/types/TypeSchemaAnalyzer.scala:353`, `:375`, `:497`), at 921b98d2b6. With the first renamed as an operator name and the others skipping it, in a scratch build, the checker refuses the...

## Row 1367, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call dispatched over a plain declaration and one generic in an `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/tests/XXXGenericArmOprWalk.fss
- Notes now: siblings: R-761, R-1157. The `bool` half is fixed (`tests/GenericArmBoolWalk.fss`). The generic arm is no candidate: inference unifies an instance's static arguments without its `opr` ones (`interpreter/evaluator/types/FTraitOrObject.java:300`, `getTypeParams()`), `FTypeOpr.unifyStaticArg` is unimplemented, and with both repaired in a trial an instance still declares `x: OpBox[\ODOT\]`, since `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:323-325`) makes the operator of the written name and reads no binding: 'got arg OpBox[\+\] of type OpBox[\+\]'. Compiled, the checker accepts it and the dispatch runs the plain one too (R-1568).
- The notes gained: Compiled, the checker accepts it and the dispatch runs the plain one too (R-1568).; they lost: The checker crashes on it (R-1366).

## Row 1439, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker reads a dotted method whose one parameter has the type `()` at another length than one with no parameters: it accepts `object …
- Claim at the base: the compiled checker reads a dotted method whose one parameter has the type `()` at another length than one with no parameters: it accepts `object Both() extends { Wide[\()\], Nullary }`, `m(x: I)` in `Wide[\I\]` beside `m()` in `Nullary`, then refuses `Both().m()` as ambiguous
- Reproducer: `ProjectFortress/tests/NullaryBesideLoneParameterRefused.test`
- Notes now: fixed `53f6f57e8`; full text: history, R-1439
- The notes gained: fixed `53f6f57e8`; full text: history, R-1439; they lost: siblings: R-1382. `OverloadingChecker.tupleParamSpread` spreads a tuple of two or more elements only (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:242` at 6cf31b398c), so the domains are `(Wide[\()\], ())` and `Nullary`, which exclude by their lengths. At 0f595ad34f and 6cf31b398c `fortress typecheck`: 'Ambiguous method invocation Both.m: of the declarati...

## Row 1469, noted

- Section: 11. Parallelism, exceptions and control flow. Status: CONTESTED. Class: implementation gap (walk).
- Claim: `drandomZZ32`'s draws differ between the paths: the team's tree of draws, `draws(12)` of `DrandomScheduleFreeCompiled`, sums to 4093851 under walk and 4114035 compiled, each the same at every schedule, since each path numbers tasks by its own fork tree
- Reproducer: `DrandomScheduleFreeWalk`
- Notes now: Walk numbers a child at each block of a `do … also do` and each element of a list of two or more, forked or not (`interpreter/evaluator/Evaluator.java:355-371`, `tasks/BaseTask.java:77`, at 873cef6244); compiled, a group's first arm stays in its parent and arguments fork only where `ParallelismAnalyzer` marks them. Tabulates: `tests/DrandomTabulateSplits.fss`; equal: `tests/XXXDrandomTabulatePathsAgree.fss`. It turns on which tree places a draw: the text's implicit threads, every element and argument one, or each path's; the text defines no draw, the paths' duty to agree names no tree; the overloading rules (`source-code.tex`, "Import Statements") do not reach it. Repair: the curator's.
- The notes gained: Tabulates: `tests/DrandomTabulateSplits.fss`; equal: `tests/XXXDrandomTabulatePathsAgree.fss`. It turns on which tree places a draw: the text's implicit threads, every element and argument one, or each path's; the text defines no draw, the paths' duty to agree names no tree;; they lost: `tests/DrandomRangeWalk`'s sum: 489792 walk, 502372 compiled. It turns on which tree places a draw: the text's implicit threads, every element and argument one, or each path's forks; the text defines no draw, the paths' duty to agree names no tree, and

## Row 1501, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts two varargs functions of one name whose expansions meet, `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no …
- Claim at the base: the compiled checker accepts two varargs functions of one name whose expansions meet, `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no arguments, and the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: `ProjectFortress/tests/VarargsExpansionsMeetEmptyRefused.test`
- Notes now: fixed `53f6f57e8`; Also VarargsExpansionsMeetEmptyNestedRefused; compiled by step 7's driver.; full text: history, R-1501
- The notes gained: fixed `53f6f57e8`; Also VarargsExpansionsMeetEmptyNestedRefused; compiled by step 7's driver.; full text: history, R-1501; they lost: siblings: 1485, 1518. The overloading check reads a varargs declaration at one varargs argument (`STypesUtil.paramToType`); R-1485's fix (c39d3ee3f5) reads it at other numbers only beside a declaration without varargs (`OverloadingChecker.checkOverloading`). `CodeGen.partitionByArgCount` expands both at no arguments. At d90e35fd11 on both libraries, and so for `f(xs: ZZ32...)` beside `f(ys: Any...

## Row 1502, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not hold an `opr`-parameter method to the overloading rules beside its component's operators: `opr OP(self, y: ZZ32): ZZ32` …
- Claim at the base: the compiled checker does not hold an `opr`-parameter method to the overloading rules beside its component's operators: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside a top-level `opr BOXTIMES(a: Any, b: ZZ32): String` compiles, and `Bar BOXTIMES 3` prints 4
- Reproducer: `ProjectFortress/tests/OprParamOverloadRefused.test`
- Notes now: fixed `27f87c7aa`; full text: history, R-1502
- The notes gained: fixed `27f87c7aa`; full text: history, R-1502; they lost: siblings: 918, 1486, 1512. The specification asks such a method to satisfy the rules with every operator declaration of its component. At d90e35fd11 on both libraries; walk refuses the probe at load: 'fails the Return Type Rule: the second is more specific'. Against the library's operators walk refuses, with an empty cache, any such method of a trait that excludes nothing (probe OrphanSingle.fs...

## Row 1504, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: …
- Claim at the base: the compiled checker refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, whose expansion at two arguments is the meet, 'Invalid overloading of f'
- Reproducer: `ProjectFortress/compiler_tests/VarargsExpansionMeetThird.test`
- Notes now: fixed `53f6f57e8`; full text: history, R-1504
- The notes gained: fixed `53f6f57e8`; full text: history, R-1504; they lost: siblings: 1485, 1514. The Meet Rule's third declarations are the signatures, which read a varargs declaration at one varargs argument (`OverloadingChecker.meetRule`); R-1485's fix, with its skeptic's (b1767ebc6a), adds the varargs declarations read at one arity as thirds only for a pair that a varargs declaration forms with a plain one, not for a pair of two plain ones. At d90e35fd11 on both li...

## Row 1511, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts, inside a trait whose dotted `m(x: String)` shadows a top-level `m(x: ZZ32)`, a call `m(n)` at `n: ZZ32`, and the run …
- Claim at the base: the compiled checker accepts, inside a trait whose dotted `m(x: String)` shadows a top-level `m(x: ZZ32)`, a call `m(n)` at `n: ZZ32`, and the run calls the shadowed top-level function; so for another type's functional method `m(self)`; walk stops the call
- Reproducer: `ProjectFortress/tests/DottedMethodShadowsRefused.test`
- Notes now: fixed `0ae139f8a`; full text: history, R-1511
- The notes gained: fixed `0ae139f8a`; full text: history, R-1511; they lost: siblings: 1336. A dotted method declaration in a trait shadows a top-level declaration of its name, and a functional method of its name that another type provides, within the trait, so `m` there names only the dotted method, which the argument does not fit: a static error. At d90e35fd11 both libraries compile the probe and print `top-level m(x: ZZ32)`, and `functional U.m(self)` for `m(u)` (`Rv...

## Row 1512, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts one operator passed for two operator parameters with infix methods, `object O extends Q[\BOXTIMES, BOXTIMES\]` for `trait …
- Claim at the base: the compiled checker accepts one operator passed for two operator parameters with infix methods, `object O extends Q[\BOXTIMES, BOXTIMES\]` for `trait Q[\opr OPA, opr OPB\]`; the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: `ProjectFortress/tests/OprParamOverloadRefused.test`
- Notes now: fixed `27f87c7aa`; full text: history, R-1512
- The notes gained: fixed `27f87c7aa`; full text: history, R-1512; they lost: siblings: 1366, 1486, 1502, 1548. Restriction 1: where a trait declares or inherits operator methods of one fixity for two operator parameters, the actual operators of an instantiation must differ. At d90e35fd11 walk refuses the object at load, its two methods 'fails because their parameter lists have the same types'; both libraries stop in the code generator. Restriction 2 is R-1548. Walk's re...

## Row 1514, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, '(first) a is less specific than (second) a'
- Reproducer: explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss
- Notes now: siblings: 1504. Valid overloadings with varargs are judged on the expansion (`advanced/overloading.tex`, "Principles of Overloading"); at two arguments it is `f(ZZ32, ZZ32)`, the meet of the other two. At d90e35fd11 and 8773d1c5c7. The compiled checker accepts the set (`compiler_tests/VarargsExpansionMeetThird.test`, its `g`). Its repair moves that case into `tests/VarargsExpansionDispatch.fss` as calls whose declaration it asserts.
- The notes gained: d90e35fd11 and 8773d1c5c7. The compiled checker accepts the set (`compiler_tests/VarargsExpansionMeetThird.test`, its `g`). Its repair moves that case into `tests/VarargsExpansionDispatch.fss` as calls whose declaration it asserts.; they lost: d90e35fd11. The compiled checker refuses the set too, R-1504.

## Row 1516, rewritten (claim, spec, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths load a type that declares a dotted and a functional method of one name in its own body, `m(x: String)` beside `m(self, x: ZZ32)`, or a field beside a functional method of its name, and a type below it that inherits the pair from it alone; `O.m("s")` and `m(O, a)` each run
- Claim at the base: the compiled checker accepts a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside `m(self, x: ZZ32)`; `O.m("s")` and `m(O, a)` each run
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss
- Notes now: siblings: 1517. Name binding refuses the pair on both paths where one is inherited and its members come from two bodies or more (`tests/DottedAndFunctionalOneNameRefused`), not a pair of one body, which the team's `compiler_tests/XXX9c` pins valid (`Compiled9.c.fss:77-87`): fork X29's narrower reading, the repair the curator's. Walk refused it on the base. Field: `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`. A pair of one body beside an own redeclaration of an inherited member of its name is refused: `O extends T` declaring `m(self, x: ZZ32)` and `m(x: String)`, `T` `m(self, x: ZZ32)`.
- The notes gained: Name binding refuses the pair on both paths where one is inherited and its members come from two bodies or more (`tests/DottedAndFunctionalOneNameRefused`), not a pair of one body, which the team's `compiler_tests/XXX9c` pins valid (`Compiled9.c.fss:77-87`): fork X29's narrower reading, the repair the curator's. Walk refused it on the base. Field: `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`. A pair of one body beside an own redeclaration of an inherited member of its name is refused: `O extends T` declaring `m(self, x: ZZ32)` and `m(x: String)`, `T` `m(self, x: ZZ32)`.; they lost: "A trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance." At d90e35fd11 both libraries compile both probes and print `dotted`, `functional`; one body: `RvDottedAndFunctionalOneBody.fss` beside the probe. Walk refuses both at load, R-1517's half, `tests/DottedAndFunctio...

## Row 1526, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: the specification's 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are declared nowhere: a program that names one is refused on both …
- Claim at the base: the specification's 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are declared nowhere: a program that names one is refused on both paths, "NN8 is undefined"
- Reproducer: `ProjectFortress/tests/SmallIntegerTypes.fss`
- Notes now: fixed `e143d45f0`; full text: history, R-1526
- The notes gained: fixed `e143d45f0`; full text: history, R-1526; they lost: `x: NN8 = 5` and its three twins in a `run()`, at `7bce26dd40`: walk, `compile` and `compile` with `FORTRESS_LIBRARY=one` each print 'ZZ8 is undefined.', 'ZZ16 is undefined.', 'NN8 is undefined.', 'NN16 is undefined.', exit 255. No library, built-in or run-time class declares them (`grep -rlw` over `Library` and `ProjectFortress/LibraryBuiltin`: 0 files). The team's unboxing sketch has `ZZ8` an...

## Row 1535, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a dotted call through a type parameter of two bounds whose declarations differ in parameter type and have unrelated …
- Claim at the base: the compiled checker accepts a dotted call through a type parameter of two bounds whose declarations differ in parameter type and have unrelated receivers: `x.s(Dog)` for `s(d: Dog)` in `A`, `s(a: Animal)` in `B`, `T extends { A, B }` or `{ B, A }`; neither is more specific, so the call is ambiguous
- Reproducer: `ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`
- Notes now: fixed `5e5b0a261`; full text: history, R-1535
- The notes gained: fixed `5e5b0a261`; full text: history, R-1535; they lost: siblings: R-1113. A dotted declaration is more specific only where its receiver and its parameter types both lie below (`basic/overloading.tex:364-367`), so the call is a static error, as `x.m()` at equal parameter types already is. Compiled at 059a990bb5 against the prelude: 'has 4 errors', none at lines 34-37 (`x.v := Dog`, `x.s(Dog)`, both orders). The comparison is `moreSpecificDeclared` (`...

## Row 1536, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths compare an exported type alias with the component's after expansion, not as written: a component's `type A = B`, with `type B = ZZ32`, …
- Claim at the base: both paths compare an exported type alias with the component's after expansion, not as written: a component's `type A = B`, with `type B = ZZ32`, satisfies its api's `type A = ZZ32`, which the export rule refuses, the declarations differing as text
- Reproducer: `ProjectFortress/tests/ExportTypeAliasDiffers.test`
- Notes now: fixed `f84eda392`; full text: history, R-1536
- The notes gained: fixed `f84eda392`; full text: history, R-1536; they lost: `TypeAliasExpander.expand(Component)` expands the component and each exported api's aliases, each in its own unit, then calls `ExportChecker.checkTypeAliases`, whose `equalTypeAliases` compares the static parameters and the expanded types (`compiler/TypeAliasExpander.java:90-115`, `scala_src/typechecker/ExportChecker.scala:443-515` at d6e0c7ad15). The rule's footnote compares the declarations a...

## Row 1537, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a type alias declared in a `where` clause is undefined where its declaration uses it, on both paths: `same[\T\](x: U): U where { type U = T } = x` …
- Claim at the base: a type alias declared in a `where` clause is undefined where its declaration uses it, on both paths: `same[\T\](x: U): U where { type U = T } = x` gives 'U is undefined.' at the parameter and the return type, under walk at load and in the compiled checker on both libraries
- Reproducer: `ProjectFortress/tests/TypeAliasExpansion.fss`
- Notes now: fixed `f84eda392`; full text: history, R-1537
- The notes gained: fixed `f84eda392`; full text: history, R-1537; they lost: siblings: R-18. The clause holds a `WhereTypeAlias` (`ProjectFortress/astgen/Fortress.ast`), which the disambiguator binds in no scope of its declaration and `compiler/TypeAliasExpander.java` does not expand. Workaround: a top-level alias with the same static parameters.

## Row 1538, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a `where` clause's constraint on a `bool` static parameter is decided on neither path: `f[\true\]()` for `f[\bool p\](): ZZ32 where { NOT p } = 1` runs under walk, prints 1, and compiles
- Reproducer: none
- Notes now: siblings: R-406, R-763. The rule is the curator's that a function's or method's condition on its own static parameters is checked at the call. The shared evaluator (`nodes_util/SizeConditions.java`) reads a `bool` parameter as unbound, so the condition stays open: at a call it is not refused, and walk passes over it (`EvalType.sizesOf` reads sizes only). Command, on the size-conditions tree: `bin/fortress P.fss` prints 'REACHED 1', exit 0; `bin/fortress compile P.fss` exits 0. A size condition at a call is refused on both paths. A written call keeps only its where clause's size comparisons for its decision (`STypesUtil.clearStaticParams`), so a bool constraint stays undecided there.
- The notes gained: A written call keeps only its where clause's size comparisons for its decision (`STypesUtil.clearStaticParams`), so a bool constraint stays undecided there.

## Row 1539, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not decide a function's size condition at a call whose static arguments are written: `g[\1\]()` for `g[\nat n\](): ZZ32 …
- Claim at the base: the compiled checker does not decide a function's size condition at a call whose static arguments are written: `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 } = n` compiles and runs, printing 1, where walk refuses it, 'Function g is not applicable: its where clause requires 1 > 1.'
- Reproducer: `ProjectFortress/compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test`
- Notes now: fixed `f8e028957`; full text: history, R-1539
- The notes gained: fixed `f8e028957`; full text: history, R-1539; they lost: siblings: R-1313. Written static arguments instantiate the arrow before `Functionals.checkApplicable`, and `STypesUtil.clearStaticParams` drops the arrow's where clause there (`scala_src/useful/STypesUtil.scala:494-497`), so `unmetCondition` finds none (read in the code). Inferred arguments are decided (`compiler_tests/XXXSizeConditionFunctionRefusedCompiled`). On the base both paths ran the ca...

## Row 1543, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m()`, one domain at `T = ()`, then refuses `Q[\()\].m()` as ambiguous, where it …
- Claim at the base: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m()`, one domain at `T = ()`, then refuses `Q[\()\].m()` as ambiguous, where it refuses `m(x: T)` beside `m(x: String)` or `m(a: ZZ32, b: ZZ32)`
- Reproducer: `ProjectFortress/tests/NullaryBesideLoneParameterRefused.test`
- Notes now: fixed `53f6f57e8`; full text: history, R-1543
- The notes gained: fixed `53f6f57e8`; full text: history, R-1543; they lost: siblings: R-1439, R-1497. `OverloadingChecker.atOneParameter` reads a dotted method over a type parameter beside one of two or more parameters at one tuple (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:887` at 95a97936e0); `m()`'s domain is the receiver alone, which excludes `(Q[\T\], T)` by its length. At 95a97936e0 `fortress compile`, with `run` calling...

## Row 1545, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads and runs a generic object's two dotted methods that are valid at each instance made but that the overloading rules, read over the object's …
- Claim at the base: walk loads and runs a generic object's two dotted methods that are valid at each instance made but that the overloading rules, read over the object's type parameter, refuse: `m(x: T)` beside `m(x: Box[\T\])` or `m(a: T, b: T)` in `object Q[\T\]`, which both libraries refuse
- Reproducer: `ProjectFortress/tests/DottedMethodMeetGenericObjectBoxWalk.test`
- Notes now: fixed `ee67d58ee`; Also DottedMethodMeetGenericObjectPairWalk.; full text: history, R-1545
- The notes gained: fixed `ee67d58ee`; Also DottedMethodMeetGenericObjectPairWalk.; full text: history, R-1545; they lost: siblings: R-1269, R-1497. Read with the receiver `Q[\T\]` over every `T`, neither declaration is applicable to every call of the other (at `Q[\ZZ32\]` only one takes a `Box[\ZZ32\]`), they meet at `Q[\Any\]`, and nothing covers the meet, so the Meet Rule refuses the set: 'Invalid overloading of m in object Q' (both libraries: the `Box` form at cc98657cc4, both forms at 95a97936e0; the prelude a...

## Row 1548, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an operator parameter given the name of another operator method of its type: `R[\OTIMES\]` for `object R[\opr ODOT\]` …
- Claim at the base: the compiled checker accepts an operator parameter given the name of another operator method of its type: `R[\OTIMES\]` for `object R[\opr ODOT\]` with infix methods `opr ODOT` and `opr OTIMES`; the code generator stops, 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: `ProjectFortress/tests/OprParamOverloadRefused.test`
- Notes now: fixed `27f87c7aa`; full text: history, R-1548
- The notes gained: fixed `27f87c7aa`; full text: history, R-1548; they lost: siblings: 1366, 1512. Restriction 2: the operator passed for an operator parameter must not be one for which the type also declares or inherits an operator method of the same fixity. At cc98657cc4 both libraries compile the probe to that stop, 'File OprO3.fss has 1 error.'; walk refuses it at load, 'fails because their parameter lists have the same types', a refusal that no gated test holds. Wi...

## Row 1549, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk's load check refuses two declarations over unrelated traits whose overlap a generic declaration bounded by both covers: `v(x: Aa)` and `v(x: Bb)` …
- Claim at the base: walk's load check refuses two declarations over unrelated traits whose overlap a generic declaration bounded by both covers: `v(x: Aa)` and `v(x: Bb)` beside `v[\T extends {Aa, Bb}\](x: T)`, 'first parameters x:[Bb] and x:[Aa] are unrelated'; both compiled libraries accept and run it
- Reproducer: `ProjectFortress/tests/GenericBesidePlainTwoBounds.fss`
- Notes now: fixed `ee67d58ee`; full text: history, R-1549
- The notes gained: fixed `ee67d58ee`; full text: history, R-1549; they lost: siblings: 97, 539. The Meet Rule holds for a pair where some declaration of the set is more specific than both and applicable to every call to which both are applicable: the generic is, its declared domain their meet. At cc98657cc4 walk refuses the probe at load: its cover search for a pair without static parameters skips every generic declaration (`interpreter/evaluator/values/OverloadedFuncti...

## Row 1551, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`, which the Subtype Rule refuses: the pair's parameter type `(ZZ32, ZZ32)` lies below …
- Claim at the base: walk loads `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`, which the Subtype Rule refuses: the pair's parameter type `(ZZ32, ZZ32)` lies below `Any`, and `ZZ32` does not lie below `String`; `f(n, n)` runs the second
- Reproducer: `ProjectFortress/tests/ReturnRuleAnyBesideTwoParamsRefused.test`
- Notes now: fixed `ee67d58ee`; full text: history, R-1551
- The notes gained: fixed `ee67d58ee`; full text: history, R-1551; they lost: siblings: 1515, 806. Walk's load check reads no pair of declarations without static parameters whose parameter lists differ in length and hold no varargs (`OverloadedFunction.validOnDeclaredDomains`, NOT_READ, `interpreter/evaluator/values/OverloadedFunction.java:934` at 28c0b1834d): R-1515's fix reads only an own generic of one parameter so. Both libraries refuse it, 'the return type of (ZZ32,...

## Row 1552, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a trait whose own dotted `m(x: Any)` stands beside an inherited `m(x: ZZ32)`, which the Meet Rule for dotted methods refuses in the trait, …
- Claim at the base: under walk, a trait whose own dotted `m(x: Any)` stands beside an inherited `m(x: ZZ32)`, which the Meet Rule for dotted methods refuses in the trait, loads where no object extends it: `trait U extends T`
- Reproducer: `ProjectFortress/tests/DottedMethodMeetTraitOwnWiderWalk.test`
- Notes now: fixed `ee67d58ee`; full text: history, R-1552
- The notes gained: fixed `ee67d58ee`; full text: history, R-1552; they lost: siblings: 444, 1269. Walk compares a type's dotted methods with their receivers only in an object's `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403` at 28c0b1834d). Both libraries refuse it, 'Invalid overloading of m in trait U'. With `object O extends U` walk refuses it at load, 'fails the Meet Rule' (R-444's fix). Alike on cc98657cc4: walk prints `loaded`.

## Row 1554, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts two varargs methods of one name whose expansions meet at no varargs argument: an object's dotted `m(xs: ZZ32...)` beside …
- Claim at the base: the compiled checker accepts two varargs methods of one name whose expansions meet at no varargs argument: an object's dotted `m(xs: ZZ32...)` beside `m(ys: String...)`, both `O.m()`; a trait's `m(self, xs: ZZ32...)` beside `m(self, ys: String...)`, both `m(O)`
- Reproducer: `ProjectFortress/tests/VarargsExpansionsMeetFunctionalMethodRefused.test`
- Notes now: fixed `53f6f57e8`; full text: history, R-1554
- The notes gained: fixed `53f6f57e8`; full text: history, R-1554; they lost: siblings: 1501. R-1501's pair as methods: `FORTRESS_LIBRARY=one fortress typecheck` reports no error on the probe or on `tests/VarargsExpansionsMeetFunctionalMethodRefused.fss`, the checker of cc98657cc4; on the prelude `fortress compile` of either stops with `edu.rice.cs.plt.tuple.OptionUnwrapException`, where a varargs function gets 'Can't compile VarArgs yet' (R-604). Walk refuses both at lo...

## Row 1556, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a component that reads a top-level variable of a tuple type that it imports dies as its class loads, `ClassFormatError`: `(a, b) …
- Claim at the base: on the compiled path a component that reads a top-level variable of a tuple type that it imports dies as its class loads, `ClassFormatError`: `(a, b) = corner` for an api's `corner: (ZZ32, ZZ32)`; walk gives the pair
- Reproducer: `ProjectFortress/compiler_tests/ImportedTupleVariableCompiled.test`
- Notes now: fixed `53ad3c359`; With ImportedTupleVariableCompiledLink.; full text: history, R-1556
- The notes gained: fixed `53ad3c359`; With ImportedTupleVariableCompiledLink.; full text: history, R-1556; they lost: siblings: R-1055. 'ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature "L…FZZ32;L…FZZ32;"', under the prelude and the one library: the importer's binding of the variable takes its field's descriptor by the PARAMETERS role, which spreads a tuple (`CodeGen.forVarRef`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8408` at 07fcbfecd4...

## Row 1557, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths load an object whose settable field `x` beside an inherited one-parameter method `x(s: String)` overlaps the getter rule, and run `o.x` and …
- Claim at the base: both paths load an object whose settable field `x` beside an inherited one-parameter method `x(s: String)` overlaps the getter rule, and run `o.x` and `o.x("s")`; the refusal reads parameter types by their number, so the field's setter keeps the method from counting as inherited
- Reproducer: `ProjectFortress/tests/SettableFieldBesideInheritedMethodRefused.test`
- Notes now: fixed `0ae139f8a`; full text: history, R-1557
- The notes gained: fixed `0ae139f8a`; full text: history, R-1557; they lost: "Getter names may not overlap ordinary method names": the field's getter `x` and the inherited `x(s: String)`, whose parameter type is not the setter's `ZZ32`, are both provided. `object O(var x: ZZ32) extends Q`, `Q` declaring `x(s: String): String = s`, prints `5` and `s` under walk and compiles against the prelude (`ExprDisambiguator.checkAccessorsBesideInherited`, `STypesUtil.exprProvidedMe...

## Row 1563, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: the compiled class loader's refusal of an instance whose type's size condition fails garbles the condition where both its sides are operations: …
- Claim at the base: the compiled class loader's refusal of an instance whose type's size condition fails garbles the condition where both its sides are operations: `Two[\3,3\]` under `where { a + 1 < b + 1 }` reads 'does not meet the where clause of its type: 3 + 1) < (3 + 1.'
- Reproducer: `ProjectFortress/compiler_tests/SizeLoaderConditionOperationsCompiled.test`
- Notes now: fixed `f8e028957`; full text: history, R-1563
- The notes gained: fixed `f8e028957`; full text: history, R-1563; they lost: The loader shows each operation of a side in parentheses, then strips the first and last character of the whole condition where it starts with '(' and ends with ')' (`runtimeSystem/Naming.java:1350`, refusedInstance, at f1a4af6baf; `:1357` at 2350a5d511). With one side an operation it reads '(3 + 1) < 3.', where walk and the checker show '3 + 1 < 3' (`nodes_util/SizeConditions.java`, show). Pro...

## Row 1564, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a size whose operation passes 2^63 on the way is refused though its value fits its kind: `Box[\2^63 - 2^63\]` for `object Box[\nat k\]` …
- Claim at the base: under walk, a size whose operation passes 2^63 on the way is refused though its value fits its kind: `Box[\2^63 - 2^63\]` for `object Box[\nat k\]` stops, 'The static argument 2^63 is out of range for a nat parameter, ...', where the compiled path computes 0 and runs
- Reproducer: `ProjectFortress/tests/NatBigSizeWalk.fss`
- Notes now: fixed `f8e028957`; full text: history, R-1564
- The notes gained: fixed `f8e028957`; full text: history, R-1564; they lost: Walk computes a size's sum, difference, product and power in a long, each operator recognised by its own literal, and refuses at a long's overflow (`interpreter/evaluator/EvalType.java:502-519`, forIntBinaryOp, at f1a4af6baf), where the checker, the class loader and `SizeConditions` compute exactly through `runtimeSystem/Naming.java`'s sizeOp. Probe: `sz[\nat k\](b: Box[\k\]): ZZ64 = k`, `print...

## Row 1565, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: CONTESTED. Class: design limit (library).
- Claim: the 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` declare no implicit coercion into `RR32` or `RR64`, though every value of each is exact in both, as the curator's rule makes an exact conversion implicit
- Reproducer: ProjectFortress/tests/SmallIntegerTypes.fss
- Notes: siblings: 575. With the eight edges a `ZZ8` or `ZZ16` with an `NN16` reaches `ZZ32` and `RR32`, neither coercing into the other: each operator both declare is 'Ambiguous coercion', and a generic call takes its bound, against the same rule's promotion to the narrowest common type. The team's sources do not settle it (`explorations/reviews/small-types-float-coercions-2026-12-19.md`); the overloading rules of a component's declarations (`basic/components/source-code.tex`, "Import Statements") do not, since the edges refuse calls, not declarations. Waits with R-575 on review-queue items 21 and 281; `dMax.asRR64` in the test writes the conversion.

## Row 1566, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which cannot hold it: `5000000000 + u`, `u: NN32`, gives the `NN32` 705032904 and `300 + c`, `c: NN8`, raises `IntegerOverflow`; walk: the `ZZ64` 5000000200, the `ZZ32` 500
- Reproducer: none
- Notes: siblings: 1449. On the right of the operator the numeral runs the wider type's operator on both paths: `u + 5000000000` gives the `ZZ64` 5000000200. At 47ec9dd496, `FORTRESS_LIBRARY=one`, compiled `100000000000000000000 + w` for `w: NN64` 1000 prints the `NN64` 7766279631452242920, walk the `ZZ` 100000000000000001000. With rung I's types the numeral's value passes the type's range into its helper, which raises: `100000 - d` for `d: NN16` 1000 raises where walk gives the `ZZ32` 99000. A numeral converts exactly or is refused, and the numeral on the right shows the reading both paths share. Not traced.

## Row 1567, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts dotted methods that the Return Type Rule refuses where one's lone parameter has the type `Any`: `m(x: Any): String` beside `m(): ZZ32`, or beside `m(a: ZZ32, b: ZZ32): ZZ32`, in `object O`, though `O.m()` and `O.m(1, 2)` each run the more specific `m`, of `ZZ32`
- Reproducer: none
- Notes: siblings: 1543, 1544, 1551. A dotted call's argument is one type, `()` for none (`basic/overloading.tex`, "Applicability to Dotted Method Calls"), and `Any` holds `()` and every tuple, so the other `m` is the more specific and `ZZ32` is not below `String`. `OverloadingChecker.atOneParameter` groups only a lone parameter of a type parameter's type, and the Return Type Rule reads the written arrows (R-1544), so each pair is read at two lengths. At daa993bff9 `fortress typecheck` exits 0 on each; walk loads each and prints `7` (R-1551's cause).

## Row 1568, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call dispatched over a plain declaration and one generic in an `opr` static parameter runs the plain one where the generic one is more specific: `pick(s)` for an `OpBox[\+\]` behind a `Shape` runs `pick(x: Shape)`, not `pick[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/compiler_tests/XXXOprArmDispatch.test
- Notes: siblings: 1366, 1367, 1464. Seen once the checker accepts the pair (R-1366's fix, 00df2e505d): the run prints 'FAIL: 1 =/= 2' at the generic arm's assert, under both libraries; `tests/XXXGenericArmOprWalk.fss` compiled fails so too, 'FAIL: 1 =/= 3'. Its link passes (`compiler_tests/OprArmDispatchLink.test`). Walk runs the plain one too (R-1367). The arm's type test fails: the dispatch method tests `instanceof OprArmDispatch$OpBox⟦ODOT⟧`, the stem annotated with the parameter's own text (`OverloadSet.makeTypeStructure`, `compiler/OverloadSet.java:1341-1356`, at feb5bc1e70), which an `OpBox⟦+⟧` is not.

## Row 1569, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker reads a method that a type inherits through an `opr` parameter under the parameter's name, not the operator its instance passes: `object Z extends { A[\OTIMES\], B[\OCIRC\] }`, each trait declaring `opr ODOT(self, y: ZZ32)`, is refused, 'Invalid overloading of ODOT in object Z'
- Reproducer: none
- Notes: siblings: 1243, 1486, 1512, 1548. The section says a subtrait inherits such methods under the actual operators' names. `checkProvider` (`OverloadingChecker.scala:574`, at ba422dc28d) reads `allMethods`, whose `STypesUtil.gatherMethods` keys each inherited method by its declared name, R-1243's cause; so it also accepts `object X extends { A[\OTIMES\], C }` beside `C`'s `opr OTIMES(self, y: ZZ32): String`, which the Meet Rule for functional methods refuses at `X`, as walk does; only a call `X OTIMES n` is refused. Programs ProvSplit and ProvMeetNoCall: `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, "Defects". At 47ec9dd496 ProvSplit crashed (R-1366).

## Row 1570, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: TraitType cannot be cast to IdOrOp', on a method whose own `opr` static parameter has the name of an `opr` parameter of its object or trait, `get[\opr ODOT\](x: ZZ32)` in `object Box[\opr ODOT\](v: ZZ32)`, where it should refuse the shadowing
- Reproducer: none
- Notes: The section permits no shadowing but the three kinds it lists, so the program is a static error. The crash is in `StaticTypeReplacer.forStaticParam` (`compiler/typechecker/StaticTypeReplacer.java:210`), at 47ec9dd496 and at ba422dc28d, for a functional method's own parameter (`Tb[\opr ODOT\]`'s `pick[\opr ODOT\]`) too. Walk loads it and stops at the call, 'No matches for instantiation of overloaded method get with [OCIRC]'. Programs OprClash and OprClashFn: `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, "Defects".

## Row 1571, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker checks neither restriction on operator parameters at an instantiation written as a type: `f(x: Q[\OTIMES, OTIMES\])` for `trait Q[\opr OPA, opr OPB\]` with an infix method each compiles, and the run stops loading the instance's class, 'ClassFormatError: Duplicate method name'
- Reproducer: none
- Notes: siblings: 1512, 1548. The restrictions hold for any instantiation of the type; `OverloadingChecker.checkOprInstances` reads only an extends entry and a generic object's constructor with static arguments (`oprInstancesWalked`, `OverloadingChecker.scala:708-750`, at feb5bc1e70). Restriction 2 so too: `g(x: R[\OTIMES\])` for `object R[\opr ODOT\](v: ZZ32)` with infix `ODOT` and `OTIMES` methods. The same at 47ec9dd496, under both libraries. Walk loads the second and runs it. Programs SkTypeAnn and SkTypeAnnR2: `compile-ladder/rung-checker-operator-parameter-refusals/SKEPTIC.md`.

## Row 1572, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a prefix operator method named by an `opr` parameter dies at its call: `opr PRE(self): String` in `trait Pg[\opr PRE\]`, `object M extends Pg[\OMINUS\]`, `OMINUS M` compiles, and the run stops, 'Unable to read serialized data for SkPrefixOnly⟦$prefix OMINUS⟧...'
- Reproducer: none
- Notes: siblings: 1519. The section's own `IdentityOp` declares such a prefix method. The same at 47ec9dd496 and at feb5bc1e70, under the prelude and the one library; an infix method so named runs (SkValid2). Walk stops at the call, 'Expect all oprefs to be top level prefix OMINUS', R-1519's case. Not read: which step names the closure that the run cannot find. Programs SkPrefixOnly and SkValid2: `compile-ladder/rung-checker-operator-parameter-refusals/SKEPTIC.md`.

## Row 1573, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check accepts a pair that the Subtype Rule refuses by its return types where one declaration is generic in an `opr` static parameter: `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): String`, for `object OpBox[\opr ODOT\]() extends Shape`, loads and runs
- Reproducer: none
- Notes: siblings: 1366, 1367. So too `pick(x: OpBox[\+\]): ZZ32` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\]`, which then stops at `pick(OpBox[\-\]())`, 'Failed to find any matching overload' (R-1367). The compiled checker refuses both at feb5bc1e70, 'the return type of ... should be a subtype of the return type of ...', and crashed on both at 47ec9dd496 (R-1366). Programs SkRtrBad and SkInstBad: `compile-ladder/rung-checker-operator-parameter-refusals/SKEPTIC.md`.

## Row 1574, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function whose declarations have no principal member, bound to a local variable and called, dies at the call with `NoSuchMethodError`: `g = pick`, `g(k)` for `pick(x: ZZ32)` beside `pick(x: String)` (walk runs it)
- Reproducer: none
- Notes: siblings: R-1420, R-1421. Prelude, on 47ec9dd496: compile rc 0, run rc 1, 'NoSuchMethodError: ...FZZ32 ValueNoPrincipal.\=pick{ValueNoPrincipal\,fss\!4\!1-27,...}(fortress.AnyType$Any)'; walk prints PASS. The value's closure calls the overloaded method at the joined arrow, which no code writes: the dispatch method is written only where the set has a principal member (`OverloadSet.generateAnOverloadDefinitionInner`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2338`). With `pick(x: Any)` it runs (`compiler_tests/OverloadedFnValue`). Workaround: bind a function expression.

## Row 1575, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a trait's or object's method overloaded at two types with one tuple result and no declaration below the others dies as the type's class …
- Reproducer: `ProjectFortress/compiler_tests/OverloadedMethodTupleParameterCompiled.test`
- Notes: fixed `53ad3c359`; full text: history, R-1575

## Row 1576, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (codegen).
- Claim: on the compiled path one source compiled by one build gives two sets of class files: a numeral at a built-in number type compiles to a constant where the compile reads the prelude's apis from `analyzed_cache`, and through a numeral coercion place where it analyzes them in its own JVM
- Reproducer: none
- Notes: At 47ec9dd496, the old code compiled one component, with a top-level `var total: ZZ32 := 0` and other numerals at `ZZ32`, four ways: into a copy of the base build's caches, `C$total.<clinit>` reads `iconst_0; invokestatic FZZ32.make`; into an empty folder, or the copy less `analyzed_cache/*`, `getstatic C."\=numeral\%coercion\%0"` and a call of `\=numeral\%init\%0`; into the copy less its jars, the constant. 5 of the program's 8 classes differ; both run `PASS`. Two cold compiles agree, so a byte oracle compiles both sides alike. The cause was not looked for.

## Row 1577, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an object's two dotted methods of different numbers of parameters are not read by the Subtype Rule: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32): ZZ32` in `object O` loads, and `O.m(n, n)` runs the second; the compiled checker accepts the object too
- Reproducer: none
- Notes: siblings: 1551, 1545. A dotted call's tuple `(ZZ32, ZZ32)` lies below `Any` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"), so the second is more specific and `ZZ32` must lie below `String`. Walk reads two lengths only over a generic object's instances (`OverloadedFunction.refuseOverInstances`); read at every object it refuses the library's `Map` (R-1578), so the narrower reading stands by fork X29. Probe `object O`: walk prints `6`, `any`; `FORTRESS_LIBRARY=one fortress typecheck` exits 0, though it refuses the top-level form (R-1551). The trait form, `trait U extends T`'s own `m(x: Any)` beside `T`'s two-parameter `m`, loads on both paths.

## Row 1578, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (library).
- Claim: the library's trait `Map` declares `member(x: Key): Maybe[\Val\]` beside `member(x: Key, v: Val): Val`, which the rules refuse over every instance: where `Key` holds a pair the second is more specific and `Val` is not below `Maybe[\Val\]`; the checker refuses `Library/Map.fss`; walk loads it
- Reproducer: none
- Notes: siblings: 1577, 1545. `FORTRESS_LIBRARY=one fortress typecheck Map.fss` on a copy: 'Invalid overloading of member in trait Map', 1 error. Walk's dotted reading across two lengths at each instance made refused it at its first map whose `Key` holds a pair, and `tests/QuickCheckTest.fss`, `tests/ReflectiveQuickCheckTest.fss` and `tests/CovariantCollectionArmsWalk.fss` stopped there (`ant testSystem` at b21c822cc6); the repair changes the library's api (`Library/Map.fsi:32-36`) and its callers, the curator's to decide (fork X29).

## Row 1579, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a trait that inherits two dotted methods of one name which the Meet Rule for dotted methods refuses, and declares none of that name, loads where no object extends it: `trait U extends { T1, T2 }` with `T1`'s `m(x: ZZ32)` and `T2`'s `m(x: Any)`; both compiled libraries refuse it
- Reproducer: explorations/compile-ladder/rung-walk-load-check-second/probes/TraitTwoInheritedDottedNoObject.fss
- Notes: siblings: 1552, 444. Read with their receivers, `(T1, ZZ32)` and `(T2, Any)` are neither more specific than the other and meet at `U`, which nothing covers. R-1552's check at a trait's load (`Constructor.checkTraitDottedMethods`) reads only a name that the trait declares a dotted method of and inherits one of; a name only inherited is compared only in an object that extends the trait (W1's object check). On the rung's head walk prints `loaded`; the base's checker, one library, `typecheck`: 'Invalid overloading of m in trait U: (T1, ZZ32)->String ... and (T2, Any)->String', 1 error.

## Row 1580, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check refuses two declarations over unrelated traits whose overlap a generic covers through its `where` clause: `v(x: Aa)` and `v(x: Bb)` beside `v[\T extends Aa\](x: T) where { T extends Bb }`, 'first parameters x:[Bb] and x:[Aa] are unrelated'; the compiled checker accepts it
- Reproducer: explorations/compile-ladder/rung-walk-load-check-second/probes/GenericWhereCoverBesidePlainPair.fss
- Notes: siblings: 1549, 787. The generic's declared domain is `Aa` met with `Bb`, the instances whose static argument satisfies its bound and its `where` condition (P-151's condition on a function's own static parameters), so it covers the pair's meet as R-1549's generic bounded by both does. R-1549's cover (`OverloadedFunction.boundedDomain`) reads no generic with a `where` clause. Walk refuses the probe on the base and on the rung's head; the base's checker, one library, `typecheck` exits 0, and the base's compiled path, prelude, prints `generic`, `generic`.

## Row 1581, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as an ambiguous coercion a call that a varargs declaration and a plain one take only by coercion, where the varargs one's expansion is more specific: `f(x, y)` for `ZZ32` values beside `f(xs: ZZ64...)` and `f(a: ZZ64, b: Any)`; walk runs the varargs one
- Reproducer: explorations/compile-ladder/rung-walk-load-check-second/probes/CoercedVarargsExpansionMoreSpecific.fss
- Notes: siblings: 1553, 1510. At two arguments the varargs declaration's expansion `(ZZ64, ZZ64)` lies below `(ZZ64, Any)` (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"), so it is the most specific of those applicable with coercion. The base's checker, one library, `typecheck`: 'Ambiguous coercion in call to function f: ... none is more specific than every other: (ZZ64...)->String; (ZZ64, Any)->String', 1 error; the prelude the same. Walk prints `varargs` on the base and on the rung's head.

## Row 1582, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a functional method call through a type parameter of two unrelated bounds whose declarations differ in parameter type: `s(x, Dog)` for `s(self, d: Dog)` in `A`, `s(self, a: Animal)` in `B`, `T extends { A, B }`; neither is more specific, so the call is a static error
- Reproducer: explorations/compile-ladder/plan-42/probes/r1535-audit/FmTwoBounds.fss
- Notes: siblings: R-1535. Compiled at 09528d13be against the prelude: rc 0, no error; `fortress typecheck` at 850ad7ce2a, with R-1535's fix: rc 0, no error. `tieType` (`Functionals.scala:1223` at 850ad7ce2a) takes the two declarations as the comprises tie. A functional method's set is accepted by coverage (`OverloadingChecker.scala:1051-1068`), so the fix tests coverage of the tied declarations; it does not exclude them as R-1535's does.

## Row 1583, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker's static choice at a functional method's override names the overridden declaration: `f(B, 17)` for `A`'s `f(self, other: ZZ32)` and `B`'s `override f(self, other: Number)` names `A`'s, which `B` does not inherit; the run runs `B`'s body
- Reproducer: none
- Notes: siblings: R-1582, R-1292. No program observes it: the types and the run are the same ('f PASS'). `compiler_tests/OverrideModifierCodeGeneration.fss:16`; the base's `Functionals.scala` with a print at `:1420`, compiled ahead of the build, against the prelude, at 09528d13be: 'ms((A, ZZ32)->String,(B, Number)->String)=false above=false', 'decide=None tieType=Some(String) override=Some((B, Number)->String) sortedHead=Some((A, ZZ32)->String)', also with R-1535's fix. `tieType` stands ahead of `decideByOverride` (`Functionals.scala:1506-1514` at 850ad7ce2a). R-1582's fix decides it too.

## Row 1584, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not hold an object's size condition as stated inside its own coercions, as it does inside its methods: in a coercion of `object Box[\nat k\](w: ZZ32) where { k < 4 }`, `g(x)` for `g[\nat n\](v: Vec[\n\]): ZZ32 where { n < 4 }` is refused, 'k < 4, which nothing here states'
- Reproducer: none
- Notes: siblings: 1585. The default met here: a condition open at a call is met where a clause around it states it alike, and the object's where clause is around its coercion. The same call in a method of Box compiles; walk runs the program, prints 3 and PASS. Probe, compiled on the prelude: `coerce(x: Vec[\k\]) = Box[\k\](g(x))` and `m(x: Vec[\k\]): ZZ32 = g(x)` in Box, `b: Box[\3\] = Vec[\3\](7)` in run(): `bin/fortress compile P.fss` refuses the coercion's call alone, at 47ec9dd496 and at eae2497ba5. An inferred constructor call `Box(x)` there is refused the same way.

## Row 1585, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker decides an object's size condition at a constructor call whose static arguments it infers, and leaves it to the instance at one that writes them: in `mk[\nat j\](v: Vec[\j\]): Any`, `Box(v)` is refused, 'j < 4, which nothing here states', `Box[\j\](v)` compiles; walk runs both
- Reproducer: none
- Notes: siblings: 1584. `object Box[\nat k\](v: Vec[\k\]) where { k < 4 }`. The type environment's constructor arrow carries the object's where clause (`typechecker/staticenv/STypeEnv.scala:249-258`), which unmetCondition decides at an inferred call; `STypesUtil.makeArrowFromFunctional` gives a constructor's arrow none, as the object's conditions are decided where its type is used, which a written call is (TypeWellFormedChecker: closed, 'Ill-formed type'; open, left to the class loader). Open: the default for an open condition at a call, the curator's.

## Row 1586, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not decide a generic function's size condition at a reference whose static arguments are written and that is passed as a value: `app(g[\1\])` for `g[\nat n\](): ZZ32 where { n > 1 } = n` and `app(f: () -> ZZ32): ZZ32 = f()` compiles and runs, printing 1
- Reproducer: none
- Notes: siblings: R-1539. Walk refuses the reference, 'Function g is not applicable: its where clause requires 1 > 1.'. The written arguments instantiate the reference's arrow with its size comparisons kept (`scala_src/useful/STypesUtil.scala:494-514`, clearStaticParams, at eae2497ba5), and only `Functionals.checkApplicable` decides them, where an arrow is applied: a local bound to the reference, `h = g[\1\]`, is refused at its call `h()`, 'requires 1 > 1.', not at the reference. Probe at eae2497ba5: `bin/fortress compile P.fss` exits 0 and `bin/fortress run P` prints 'REACHED' and 1; `bin/fortress P.fss` exits 1. At 47ec9dd496 the checker accepted both programs.

## Row 1587, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a call among overloads runs a declaration whose size condition is false at the call's static arguments, though the checker types the call by another: `pk(Vec[\3\](0))` for `pk[\nat n\](x: Vec[\n\]): ZZ32 where { n > 5 } = 1` beside `pk(x: Any): ZZ32 = 2` prints 1; walk prints 2
- Reproducer: none
- Notes: siblings: 1588. The checker reads the declaration as not applicable (`explorations/reviews/size-conditions-design-2026-12-18.md`, section 3.1): with `pk(x: Any): Any`, `b: ZZ32 = pk(Vec[\3\](0))` is refused, 'Right-hand side has type Any'. The dispatch method tests the arguments' types only; a condition in dispatch is that design's Step 4, parked. Since eae2497ba5 a written call does the same: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32) where { n > 5 }` beside `pk[\nat n\](x: Number)` prints 1. Probe at 47ec9dd496 and eae2497ba5: `bin/fortress compile P.fss` and `bin/fortress run P` print 1 twice; `bin/fortress P.fss` prints 1, 2.

## Row 1588, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a call with written static arguments stops where its most specific declaration's size condition is false though another applies: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Number): ZZ32 = 2` stops, 'Function pk is not applicable'
- Reproducer: none
- Notes: siblings: 1587. In an overload set a declaration whose condition is false is not applicable (`explorations/reviews/size-conditions-design-2026-12-18.md`, section 3.1), so the call runs the second declaration and answers 2, as the compiled checker types it since eae2497ba5. At inferred static arguments walk does so: `pk(Vec[\3\](0))` for `pk[\nat n\](x: Vec[\n\]) where { n > 5 }` beside `pk(x: Any)` prints 2. Probe at 47ec9dd496 and eae2497ba5: `bin/fortress P.fss` prints 1 for `pk[\9\](0)`, then exits 1: 'its where clause requires 3 > 5.'

## Row 1589, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse an object whose hidden field `x` stands beside an inherited method `x(s: String)`, 'Getter/setter declarations should not be overloaded with method declarations.', though a hidden field declares no getter
- Reproducer: none
- Notes: "A field declared with modifier hidden has no implicit getter method", and the field shadows the inherited method inside the object (`basic/declarations.tex`, "Reach and Scope of Declarations"). `ExprDisambiguator.checkAccessorsBesideInherited` counts every field as a getter (`ExprDisambiguator.scala:1037-1048` at 55114c94f4), where the desugarer makes none for a hidden one (`DesugaringVisitor.java:301-303`). `bin/fortress P.fss` for `object O(hidden x: ZZ32) extends Q`, `Q` declaring `x(s: String)`, prints 'P.fss:6:17: Getter/setter declarations should not be overloaded with method declarations.' on the base and the rung's code.

## Row 1590, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse an exported type alias of an array type that the component declares the same, 'due to a different declaration of the type alias': `type V3 = RR64[3]` in an api and in its component, with nothing else in either
- Reproducer: none
- Notes: siblings: 1536. `ExportChecker.equalTypeAliases` compares the two declarations as written through `equalTypes`, which has no case for an `ArrayType` or a `MatrixType` and answers false (`scala_src/typechecker/ExportChecker.scala:543-578` at b800a0070b); its comment calls them removed after type checking, and the alias check runs before it. Program: api `ArrayAliasApi` with `type V3 = RR64[3]`, component `ArrayAlias` exporting it and `Executable` with the same line: walk 'Unmatched declarations: {(type V3 = ArrayType at ...', rc 255, on the base build too; compiled, one library, the same, the api's printed `Array1[\RR64,0,3\]`.

## Row 1591, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths compare an exported type alias with the component's as parsed, its names as resolved, not as scanned text: a component's `type P = ZZ32` satisfies an api's `type P = (ZZ32)`, and one text `type X = T` that names `NameA.T` in the api and `NameB.T` in the component is refused
- Reproducer: none
- Notes: siblings: 1536. `ExportChecker.equalTypeAliases` compares the two syntax trees by `equalTypes` (`scala_src/typechecker/ExportChecker.scala:512-578` at d42561c1ff): the parser keeps no redundant parenthesis, and `equalIds` compares each name's api. The footnote compares them after ASCII conversion and scanning, which is not built. Probes: api `ExpParen`, `type P = (ZZ32)`, its component `type P = ZZ32`: walk and compiled 'ExpParen accepted', base and head; apis `NameA` and `NameB` each with `trait T`, api `ExpNames` importing `NameA.{T}` with `type X = T`, its component importing `NameB.{T}` with the same line: both paths 'Unmatched declarations: {(type X = NameA.T at ...', base and head.

## Row 1592, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: neither path refuses a type declaration whose name a type declaration of overlapping reach declares: `f[\A\]` beside a trait `A` runs, and a where clause's alias `A` in `f(x: B): String where { type A = ZZ32 }`, beside a trait `A` and `type B = A`, also replaces the `A` that `B` names
- Reproducer: none
- Notes: siblings: 852. The text makes two declarations of one name in one namespace with overlapping reaches a static error unless one shadows the other, and no type declaration shadows. The disambiguator lets a static parameter (`LocalStaticParamEnv`) and a where alias (`LocalTypeAliasEnv`, d42561c1ff) hide a type of their name; the expander looks a where alias up where `B` is used, so `f` takes a `ZZ32`: compiled 'No such method ZZ32.name.', walk 'Unification error: ... f param 1 (x:ZZ32) got arg AObj'. `f[\U\](x: U): U where { type U = ZZ32 }` makes `f[\String\]("s")` fail likewise. On the base the static parameter runs and the where alias is unbound.

## Row 1593, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of an exported trait's or object's header: a component's `trait Lab[\T\]` with `abstract lab(): T` satisfies an api's `trait Lab[\T\] where { type L = T }` with `abstract lab(): L`
- Reproducer: none
- Notes: siblings: 841. The text satisfies a trait or object declaration only by one with the same header, and its footnote lets only the order of the modifiers, of the clauses and of the types in the extends, excludes and comprises clauses differ. `scala_src/typechecker/ExportChecker.scala:78` ignores where clauses 'for now', and the expander drops a where alias from both declarations before the check (`compiler/TypeAliasExpander.java:217-227` at d42561c1ff). Probe: api `ExpTraitWhere` and its component as above, with an object of the trait: compiled on the one library rc 0, walk 'ExpTraitWhere accepted x'; on the base 'L is undefined.'

## Row 1594, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the gate's step 7 builds under the one library only the fourteen components of `OneLibraryComponents.test`, and links a program only where it imports a helper of `test_library/`, so a `tests/` program that imports another library component, as `System`, dies at run: 'NoClassDefFoundError: System'
- Reproducer: none
- Notes: siblings: 1284. The driver links only where `imports_helper` finds a `test_library/` component (`explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh:91-96`, `:112`, at 47ec9dd496). At 47ec9dd496, `suite-compiled/run.sh` on a probe in `tests/` that imports `System`: 'FAIL one tests/SystemImportProbe.fss run exit 1: java.lang.NoClassDefFoundError', its run 'Resource not found : System.class'; by hand, `fortress link` builds `System` and the probe's run passes. 89 of the 1,092 programs of `tests/` import such a component, 9 `System`, 11 `File`. Workaround: read files through `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does.

## Row 1595, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader stops with `NumberFormatException`, 'Illegal embedded sign character', where it makes an instance that reads as a value a size that is a power at a negative exponent, `isz[\2^e\]` at `e = -1` for `isz[\int k\](b: IBox[\k\]): ZZ32 = k`, not refusing that size
- Reproducer: `ProjectFortress/tests/NatPowerNegativeExponentWalk.fss`
- Notes: siblings: 1563, 1564. The loader's stamp of a size read as a value parses the instance's size as a number before `Naming.sizeOutOfKind` fits it (`runtimeSystem/MethodInstantiater.java:225` at 7030dbaf41); a power that `Naming.sizeOp` leaves uncomputed is no numeral there. Walk refuses the program at load, 'The static argument 2^-1 is out of range for a nat parameter'. The gate's step 7 at 7030dbaf41, both libraries: the compile exits 0, 'compiled, not refused as its .test names', and the run dies, 'Caused by: java.lang.NumberFormatException: Illegal embedded sign character' at `MethodInstantiater.visitMethodInsn`.
