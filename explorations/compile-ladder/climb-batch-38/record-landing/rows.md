<!-- The record-landing workflow's evidence of the gap ledger: each row that da7e3d7eb..85592da64 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 444, 579, 643, 779, 918
- closed as FIXED: 780, 1120, 1123, 1133, 1134, 1136, 1137, 1138, 1139, 1142, 1144, 1145, 1149, 1150, 1160, 1167, 1168, 1254
- rewritten: 1140, 1159, 1233, 1255
- opened: 1267, 1268, 1269, 1270, 1271, 1272, 1273, 1274, 1275, 1276, 1277, 1278, 1279, 1280, 1281, 1282, 1283, 1284, 1285, 1286

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 444, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an overloading of a dotted method across inheritance that the Meet Rule refuses is accepted and dispatched: `m(x: ZZ32)` in `trait Tm` beside `m(x: Any)` in `object Om extends Tm` prints 1 and 2
- Reproducer: none
- Notes now: siblings: R-544, R-735. `Om` provides no `m` for `(Om, ZZ32)`, and neither `(Om, Any)` nor `(Tm, ZZ32)` is below the other; the checker refuses, 'Invalid overloading of m in trait Om'. With a size on `Tm`'s `m` (`m[\nat n\](x: ZZ32)`) too: both print `1` and `2`, cold, at c124c6b65. One `OverloadedMethod` compares an object's inherited and own `m` without the receiver (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388`), save two generic dotted methods, read with theirs (`OverloadedFunction.methodPairValid`): that pair is refused (`tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`). Probes and full text: history, R-444
- The notes gained: checker refuses, 'Invalid overloading of m in trait Om'. With a size on `Tm`'s `m` (`m[\nat n\](x: ZZ32)`) too: both print `1` and `2`, cold, at c124c6b65. One `OverloadedMethod` compares an object's inherited and own `m` without the receiver (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388`), save two generic dotted methods, read with theirs (`OverloadedFunction.methodPairValid`): that pair is refused (`tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`). Probes and; they lost: compiled checker refuses, 'Invalid overloading of m in trait Om'. With a size on `Tm`'s `m` (`m[\nat n\](x: ZZ32)`) too: both print `1` and `2`, cold, at c124c6b65. By reading: one `OverloadedMethod` compares an object's inherited and own `m` without the receiver (`interpreter/evaluator/values/Constructor.java:383-388`; `explorations/compile-ladder/rung-walk-overload-if/REPORT.md` §11). Probes...

## Row 579, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses the floor and ceiling brackets, `truncate` and `even` of a natural numeral, as `\|\7/\|`: the brackets and `truncate` as an ambiguous coercion between `QQ`'s and `RR32`'s, `even` as not applicable, though its default `ZZ32` takes them
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryIntegralNumeral.test`
- Notes now: siblings: R-1000. `checkApplicable` infers a functional method's lifted static parameters from the numeral's own type at `self` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:157-160` at d8df33331, `STypesUtil.inferLiftedStaticParams`), which no `Integral[\I\]` takes, so `Integral`'s declarations never become candidates of the call's resolution with numerals; a probe copy that reads such a numeral at its default there passes `fortress typecheck` of the reproducer's program. A `ZZ32` variable's brackets compile (`one_library_tests/OneLibraryIntegralBrackets`). An `RR64`'s and a radix-point numeral's `round` is R-1000's.
- The notes gained: `checkApplicable` infers a functional method's lifted static parameters from the numeral's own type at `self` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:157-160` at d8df33331, `STypesUtil.inferLiftedStaticParams`), which no `Integral[\I\]` takes, so `Integral`'s declarations never become candidates of the call's resolution with numerals; a probe copy that reads such a numeral at its default there passes `fortress typecheck` of the reproducer's program. A `ZZ32` variable's brackets compile (`one_library_tests/OneLibraryIntegralBrackets`).; they lost: `Integral`'s api states both brackets and `round(self)` (`Library/FortressLibrary.fsi`, trait `Integral`), so a `ZZ32` variable's brackets and `round` compile and answer `ZZ32` (`one_library_tests/OneLibraryIntegralBrackets`). A numeral reaches no inherited method of the self-typed `Integral` through its default: 'Ambiguous coercion in call to operator \|\_/\|: ... QQ->ZZ; RR32->ZZ64.' and 'Int...

## Row 643, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic method inherited from a generic trait and called by name inside another trait's method links and dies at run time with `NoSuchMethodError` on the calling trait's `mp`
- Reproducer: `ProjectFortress/compiler_tests/XXXInheritedGenericMethodCalledByName.test`
- Notes now: With `trait Gen[\E\]` declaring `mp[\G\](f: E->G): Gen[\G\]`, `trait Twice[\H\] extends Gen[\H\]` whose `again()` calls `mp[\String\](fn (e:H):String => "x")`, and `object Box[\E\](x: E) extends Twice[\E\]` providing `mp`, `Box[\ZZ32\](3).again()` dies: 'NoSuchMethodError: ... XXXInheritedGenericMethodCalledByName$\=Twice?...FZZ32?.\=mp??Arrow?Arrow?H,...'; the same on 83b1cae78, where the shape with no shared name compiles; walk prints `PASS`. Not traced. The pair is `InheritedGenericMethodCalledByNameLink.test` with the XXX run test. Workaround: none known. Unchanged after 4bf04e027. Also `tests/VectorMatrixCastsWalk.fss` at `Vector`'s `+` (`Library/FortressLibrary.fss:2805`).
- The notes gained: Unchanged after 4bf04e027. Also `tests/VectorMatrixCastsWalk.fss` at `Vector`'s `+` (`Library/FortressLibrary.fss:2805`).

## Row 779, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, two generic functional methods of a trait or object without static parameters, one inside the other, are refused at load, 'fails the Meet Rule': `which[\T extends Shape\](self, x: T)` beside `which[\U extends Round\](self, x: U)`; the same two top-level functions load
- Reproducer: `ProjectFortress/tests/XXXGenericFunctionalMethodsNestedWalk.fss`
- Notes now: siblings: R-723, R-724, R-765, R-780. The same declared in an object, or with `T` unbounded; in a trait with static parameters the pair loads and an extending object runs it (`tests/GenericTraitFunctionalMethodsNestedWalk.fss`). The two are own generics read by `genericPairValid` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:960` at c124c6b65), whose `instanceHolding` (`:2573`, called at `:967-968`) finds neither domain inside the other; not traced further. The compiled path stops at compile with R-724's 'ClassCastException: ... FunctionalMethod cannot be cast to ... Method'.
- The notes gained: loads and an extending object runs it (`tests/GenericTraitFunctionalMethodsNestedWalk.fss`).; they lost: stops at an extending object's first instance (780).

## Row 780, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, two generic functional methods of a generic trait, one inside the other, stop at an extending object's first instance, 'at least one pair …
- Claim at the base: under walk, two generic functional methods of a generic trait, one inside the other, stop at an extending object's first instance, 'at least one pair of parameters must have excluding types': `which[\T extends Shape\](self, x: T)` beside `which[\U extends Round\](self, x: U)` in `Holds[\S\]`
- Reproducer: `ProjectFortress/tests/GenericTraitFunctionalMethodsNestedWalk.fss`
- Notes now: fixed `b4361557d`; full text: history, R-780
- The notes gained: fixed `b4361557d`; full text: history, R-780; they lost: siblings: R-779, R-723, R-724, R-1125. The object's overloaded method `which` holds both symbolic instances since climb batch 36's rung G keys generic methods by their bounds (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388` at 750e37dea6, `OverloadedMethod`); walk does not read the pair on its declared domains, and the parameter check refuses it. Before,...

## Row 918, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker over the one library accepts a program's trait that declares its own functional `+` and excludes neither `Number` nor arrays beside the library's `+` between an array and a number, a pair that it refuses inside one component and walk refuses at load
- Reproducer: `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`
- Notes now: With `Number` open, walk's load check: 'fails the Meet Rule: neither is found to be more specific than the other or to exclude it' (the reproducer, `Library/FortressLibrary.fss:5061`). The count stage's driver over the reproducer: '### rc=0'; over a copy with the library's `opr +` declared in the program as `PLUS`: 'Invalid overloading of PLUS in component OpenPlusControl', 1 error. `tests/CoercionOverloadRungC.fss:6` now excludes `Number`. Its compiled half waits for the switch-over. `checkOverloading` judges a unit's own name against the implicit library's by the No Duplicates Rule only (`OverloadingChecker.scala:296-301` at d8df33331): this pair still passes.
- The notes gained: `checkOverloading` judges a unit's own name against the implicit library's by the No Duplicates Rule only (`OverloadingChecker.scala:296-301` at d8df33331): this pair still passes.

## Row 1120, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: the specification's overview gives `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` as ASCII shorthands for `≢`, `⊄` and `⊈`, which the operators appendix …
- Claim at the base: the specification's overview gives `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` as ASCII shorthands for `≢`, `⊄` and `⊈`, which the operators appendix that it defers to does not give; both paths follow the appendix and refuse `t NOTEQUIV f` for two booleans, 'Operator NOTEQUIV is not defined.'
- Reproducer: `ProjectFortress/tests/NotEquivShorthandWalk.fss`
- Notes now: fixed `c199610c6`; full text: history, R-1120
- The notes gained: fixed `c199610c6`; full text: history, R-1120; they lost: siblings: R-184. The overview (`Specification/preliminaries/overview.tex:401-405`) defers to the ASCII appendix (`:422-423`), which gives operators' short names by the operators appendix (`ascii-to-unicode.tex:218-224`): `NEQV`, `NSUBSET`, `NSUBSETEQ` (`operators.tex:452`, `:643`, `:645`). The team's later word, its 2012 restart, puts them there too (`Documentation/Specification/Prose/Language/...

## Row 1123, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, of two generic functional methods of one name and arity in an object, excluding at a plain parameter, the second is never chosen: `fm(O, …
- Claim at the base: under walk, of two generic functional methods of one name and arity in an object, excluding at a plain parameter, the second is never chosen: `fm(O, 4, "a")` stops, 'Failed to find any matching overload', for `fm[\T\](self, x: T, z: ZZ32)` beside `fm[\T\](self, x: T, z: String)`
- Reproducer: `ProjectFortress/tests/GenericFunctionalMethodsExcludingWalk.fss`
- Notes now: fixed `b4361557d`; full text: history, R-1123
- The notes gained: fixed `b4361557d`; full text: history, R-1123; they lost: siblings: R-1057, R-779, R-780, R-724. Before 84ca5ae101 both calls stopped, 'Cannot find definition for method fm[...] given receiver O', as R-1057's dotted pair did; since, `fm(O, 4, 5)` runs, and the call over a String fails in `OverloadedMethod.getApplicableMethod`, from `FunctionalMethod.getApplicableClosure` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FunctionalMet...

## Row 1133, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, generic dotted methods of one name that differ only in their bounds, neither domain inside the other's, are refused at load where a third …
- Claim at the base: under walk, generic dotted methods of one name that differ only in their bounds, neither domain inside the other's, are refused at load where a third covers the overlap: `m[\A extends ZZ32, B extends Number\](x: A, y: B)` beside `m[\A extends Number, B extends ZZ32\]` and one bounded by `ZZ32` twice
- Reproducer: `ProjectFortress/tests/GenericMethodBoundsMeetWalk.fss`
- Notes now: fixed `b4361557d`; full text: history, R-1133
- The notes gained: fixed `b4361557d`; full text: history, R-1133; they lost: siblings: R-1125, R-779. 'at least one pair of parameters must have excluding types': `methodPairValid` reads two symbolic instances only where one declared domain lies inside the other (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:1126` at 750e37dea6), and the Meet Rule's readers `genericMeetCovered` and `domainsExcludeTogether` read `FGenericFunct...

## Row 1134, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object's generic dotted method bounded by its own component's type, beside an inherited one bounded by an api's type of the same simple …
- Claim at the base: under walk, an object's generic dotted method bounded by its own component's type, beside an inherited one bounded by an api's type of the same simple name, is read as the inherited one's redeclaration: the trait's is dropped, and a call on the api's type stops, 'Meet(Foo, Foo) not a singleton'
- Reproducer: `ProjectFortress/tests/GenericMethodBoundSameNameWalk.fss`
- Notes now: fixed `b4361557d`; full text: history, R-1134
- The notes gained: fixed `b4361557d`; full text: history, R-1134; they lost: siblings: R-1125, R-762. The key writes a bound's names without their apis (`Constructor.genericKey`, `BoundWriter`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:956` at 750e37dea6), so the two share one key; by reading, each key's symbolic instantiation is made in the object's environment (`:216`), where the trait's `Foo` names the object's type, so a key...

## Row 1136, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker keeps with no error the first by place of a tie among the unit's own declarations at a type that holds no value, and refuses the …
- Claim at the base: the compiled checker keeps with no error the first by place of a tie among the unit's own declarations at a type that holds no value, and refuses the same call through an api, 'Ambiguous call': two generic declarations at excluding bounds, called at a type parameter bounded by both
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericTieInUnitAmbiguous.test`
- Notes now: fixed `9dac09d54`; full text: history, R-1136
- The notes gained: fixed `9dac09d54`; full text: history, R-1136; they lost: siblings: R-935, R-391. P-181 makes the call a static error, 'Ambiguous call', in the unit as through an api. `head`'s branch `top.forall(ofThisUnit)` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1212-1213` at 61b50cd34) leaves such a tie to the overloading check, which accepts `f[\T extends A\](x: T): ZZ32` beside `f[\T extends B\](x: T): String` for `tr...

## Row 1137, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a function expression in an object's generic method that reads a getter of `self` fails the JVM's verification where the method …
- Claim at the base: on the compiled path a function expression in an object's generic method that reads a getter of `self` fails the JVM's verification where the method is called through a value of a trait's type: the closure holds `self` at the trait's type, 'VerifyError: Bad type on operand stack'
- Reproducer: `ProjectFortress/compiler_tests/GenericMethodClosureSelfThroughTrait.test`
- Notes now: fixed `d6d3485be`; full text: history, R-1137
- The notes gained: fixed `d6d3485be`; full text: history, R-1137; they lost: The closure's class takes `self`'s type as its last static parameter (`public final ☃ self` in the template of `fn@11`), and the instance made at `p.gen[\ZZ32\](…)` for `p: Gen[\ZZ32\]` gives it `Gen⟦ZZ32⟧`, while its body calls `Holder.g` by `invokevirtual` (7c7b040927); with `p: Holder` it runs. Against the one library `SimpleIndexValuePairs.generate` (`Library/FortressLibrary.fss:4056`) does...

## Row 1138, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a narrowing bridge in a generic trait's class forwards to the trait's own method at a descriptor where a parent's binding of a …
- Claim at the base: on the compiled path a narrowing bridge in a generic trait's class forwards to the trait's own method at a descriptor where a parent's binding of a static parameter of the same name replaces the trait's own: a call at the parent's signature dies, 'NoSuchMethodError', as `copy` of a `Vector`
- Reproducer: `ProjectFortress/compiler_tests/NarrowingBridgeTargetParameterName.test`
- Notes now: fixed `d6d3485be`; full text: history, R-1138
- The notes gained: fixed `d6d3485be`; full text: history, R-1138; they lost: siblings: R-1091, R-643. `Par[\T extends Par[\T,E\], E\]` gives `tab(f: ZZ32 -> E): T` a body; `Ar[\T\] extends Par[\Ar[\T\], T\]`; `Vc[\T\] extends Ar[\T\]` narrows `tab` to `Vc[\T\]`. Ar's `cp` calls `self.tab` on a `Vco[\ZZ32\]`, and Vc's class of default methods calls `Vc⟦ZZ32⟧.tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧)` answering `Vc⟦Ar⟦ZZ32⟧⟧`, on b5a758846d and after rung C; with Vc's parameter named `U`...

## Row 1139, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object that inherits two generic dotted methods of one name from two traits, neither more specific and none at their meet, loads and …
- Claim at the base: under walk, an object that inherits two generic dotted methods of one name from two traits, neither more specific and none at their meet, loads and runs, where the Meet Rule refuses it: `tb[\U extends Number\](y: U)` in `Ta`, `tb[\U extends ZZ32\](y: U)` in `Tb`, `object Both extends { Ta, Tb }`
- Reproducer: `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss`
- Notes now: fixed `b4361557d`; full text: history, R-1139
- The notes gained: fixed `b4361557d`; full text: history, R-1139; they lost: siblings: R-1133, R-1134, R-780. The Meet Rule for dotted methods asks for a declaration that `Both` provides at the meet of `(Ta, U extends Number)` and `(Tb, U extends ZZ32)` (`Specification/advanced/overloading.tex:411-430`); there is none. The compiled checker refuses the object under both libraries, 'Invalid overloading of tb in object Both' (`explorations/compile-ladder/climb-batch-36/gat...

## Row 1140, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a failing `assert` with a message dies, 'AbstractMethodError: Receiver class NativeArray$PrimImmutableArray⟦Any,1⟧ does not define or inherit ... map⟦⟧Arrow⟦Arrow⟦Object,Object⟧,Generator⟦Object⟧⟧', in place of its `FailCalled`
- Claim at the base: compiled against the one library, a failing `assert` with a message dies, 'AbstractMethodError: Receiver class NativeArray$\=PrimImmutableArray... does not define or inherit an implementation of the resolved method ... map', in place of its `FAIL` line
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunAssertMessage.test`
- Notes now: siblings: R-1170, R-1101, R-1102, R-1149. `assert`'s `BIG \|\|` over its varargs (`Library/FortressLibrary.fss:320`) calls `map` through `Generator[\Any\]`; the array's class and its superclass `ImmutableArray1⟦T,b0,s0⟧$DefaultTraitMethods` hold `map`'s closure finders at `ImmutableArray1`'s and `ImmutableArray`'s schemas only (javap at 9262c7c41), as in R-1170: the generic narrowing bridge (`dumpOverloadedMethodChaining`, `compiler/codegen/CodeGen.java`) is written only for a declaration of `toConsider`, which drops one that another covers (read in the code; for `map` not traced). Link test: `OneLibraryRunAssertMessageLink.test`. Step 7: `tests/NumeralCoercionNumberAtCallWalk.fss`.
- The notes gained: R-1170, R-1101, R-1102, R-1149. `assert`'s `BIG \|\|` over its varargs (`Library/FortressLibrary.fss:320`) calls `map` through `Generator[\Any\]`; the array's class and its superclass `ImmutableArray1⟦T,b0,s0⟧$DefaultTraitMethods` hold `map`'s closure finders at `ImmutableArray1`'s and `ImmutableArray`'s schemas only (javap at 9262c7c41), as in R-1170: the generic narrowing bridge (`dumpOverloadedMethodChaining`, `compiler/codegen/CodeGen.java`) is written only for a declaration of `toConsider`, which drops one that another covers (read in the code; for `map` not traced). Link test: `OneLibraryRunAssertMessageLink.test`. Step 7: `tests/NumeralCoercionNumberAtCallWalk.fss`.; they lost: R-1101, R-1102, R-1137. The failure's message is built by `BIG \|\|` in `assert` (`Library/FortressLibrary.fss:318` at 61b50cd34), and that call dies. Seen at the gate's step 7: `tests/NumeralCoercionNumberAtCallWalk.fss` under the one library, whose assertion fails for R-1132's reason, 'run exit 1: java.lang.AbstractMethodError' (`explorations/compile-ladder/climb-batch-36/gate/suite-compiled/...

## Row 1142, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: two on-demand imports of one signature pass the compiled checker, and the code generator stops: `import A.{...}` and `import Z.{...}`, each api …
- Claim at the base: two on-demand imports of one signature pass the compiled checker, and the code generator stops: `import A.{...}` and `import Z.{...}`, each api declaring `pick(x: ZZ32): String`, 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: `ProjectFortress/compiler_tests/XXXOnDemandImportsDuplicate.test`
- Notes now: fixed `9dac09d54`; full text: history, R-1142
- The notes gained: fixed `9dac09d54`; full text: history, R-1142; they lost: siblings: R-813, R-814. P-181: two imports of one signature are refused as duplicates, by the No Duplicates Rule, as the checker refuses them imported by name, 'There are multiple declarations of pick with the same parameter type: ZZ32'. The checker keeps the first by place with no error. Apis `DupApiA` and `DupApiZ` beside it in the folder. Walk runs it: 'body of DupApiZ'.

## Row 1144, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker's choice among a value's applicable coercions into one type follows the JVM's identity hashes: `object K` with coercions from …
- Claim at the base: the compiled checker's choice among a value's applicable coercions into one type follows the JVM's identity hashes: `object K` with coercions from `S`, `T` and `V`, at `m: M = Vo`, names `coerce_K:(T)` by default and `coerce_K:(S)` under `-XX:hashCode=2`
- Reproducer: none
- Notes now: fixed `9dac09d54`; The base already refuses the uncovered tie (overloading check, 'Invalid overloading of coerce_K'); the covered tie's named method, read by javap -c of CoCovA's run over 15 compiles under -XX:hashCode=0, 1 and 5, is coerce_K:(S) each time, where the base named T 8 times and S 7; XXXCoercionTieAmbiguous pins the new refusal.; full text: history, R-1144
- The notes gained: fixed `9dac09d54`; The base already refuses the uncovered tie (overloading check, 'Invalid overloading of coerce_K'); the covered tie's named method, read by javap -c of CoCovA's run over 15 compiles under -XX:hashCode=0, 1 and 5, is coerce_K:(S) each time, where the base named T 8 times and S 7; XXXCoercionTieAmbiguous pins the new refusal.; full text: history, R-1144; they lost: siblings: R-996, R-391. P-181: a rule decides a call, or it is a static error; a tie among coercions is decided by a rule, the cover, or refused as 'Ambiguous coercion'. `CoercionOracle.scala:363-383` at 61b50cd34 takes the head of a list built from a hash set of `Coercion`s, which override no `hashCode`. The named method dispatches again, so both paths print 'coercion from V': only the method...

## Row 1145, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: of a program that it refuses, the compiled checker reports the error that the first declaration by place leads to, not the decided one's: `f[\T\](x: …
- Claim at the base: of a program that it refuses, the compiled checker reports the error that the first declaration by place leads to, not the decided one's: `f[\T\](x: T): T` beside `f[\U\](x: Box[\U\]): U` gives the call's 'Right-hand side has type ZZ32' in one order and the Return Type Rule's error in the other
- Reproducer: `ProjectFortress/compiler_tests/XXXTieErrorOrderA.test`
- Notes now: fixed `9dac09d54`; full text: history, R-1145
- The notes gained: fixed `9dac09d54`; full text: history, R-1145; they lost: P-181: the order of declarations never decides; the error reported follows the decided declaration. `DecA.fss`, with `f[\T\]` first: 'Right-hand side has type ZZ32, but declared type is Box[\ZZ32\].', its only error; `DecB.fss`, the other order: 'the return type of [\U\]Box[\U\]->U ... should be a subtype of the return type of [\T\]T->T'. `Functionals.scala:1019-1024` at 61b50cd34 keeps the fir...

## Row 1149, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a string subscripted by a left-bounded implicit range, `s[2:]`, compiles and dies at run time, 'AbstractMethodError: …
- Claim at the base: compiled against the one library, a string subscripted by a left-bounded implicit range, `s[2:]`, compiles and dies at run time, 'AbstractMethodError: Receiver class RangeInternals$LeftScalarRange does not define or inherit ... left()', where walk answers the rest of the string
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunOpenRangeSubscript.test`
- Notes now: fixed `d6d3485be`; full text: history, R-1149
- The notes gained: fixed `d6d3485be`; full text: history, R-1149; they lost: siblings: R-1140. `LeftScalarRange` declares `getter left(): Just[\ZZ32\]` (`Library/RangeInternals.fss:682`) where `Range` declares `abstract getter left(): Maybe[\I\]` (`Library/FortressLibrary.fsi:2328`), and `ScalarRangeWithLeft`'s `maxLeft` calls `other.left` (`Library/RangeInternals.fss:672`): the class answers `left()` at `Just` only. The same on the base. `String.beyond`'s `self[(n+1):]...

## Row 1150, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a component's own top-level declaration at a library boolean operator's parameter types is not refused statically: the code generator stops, …
- Claim at the base: a component's own top-level declaration at a library boolean operator's parameter types is not refused statically: the code generator stops, 'malformed overload set not rejected' (`opr XOR(a: Boolean, b: Boolean)` under either library, `opr NAND` under the one); walk runs the component's own
- Reproducer: `ProjectFortress/compiler_tests/XXXOwnOperatorAtLibraryTypes.test`
- Notes now: fixed `9dac09d54`; full text: history, R-1150
- The notes gained: fixed `9dac09d54`; full text: history, R-1150; they lost: siblings: 237, 814, 1142. The declarations that a component declares or imports must satisfy the overloading rules (`Specification/basic/components/source-code.tex:257-259`), so the pair breaks the No Duplicates Rule (`advanced/overloading.tex:548-549`); the code generator's message is a late form of the rule's refusal; walk's departure is row 237. A program declaring `opr XOR(a: Boolean, b: Bo...

## Row 1159, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under the one library, the compiled checker types a pure list's open-range subscript `l[#]` at `Indexed`'s, `Indexed[\ZZ32,ZZ32\]`, not as a `List`, since PureList declares no `opr[_:TrivialOpenRange]`: `chkPop(li[#],i)` for a `chkPop` over `List[\ZZ32\]` is refused
- Claim at the base: under the one library, PureList's api declares no range subscript, so the compiled checker types a pure list's `l[0:4:2]` or `l[#]` at `ZeroIndexed`'s: 'Right-hand side has type ZeroIndexed[\ZZ32\], but declared type is PureList.List[\ZZ32\].'
- Reproducer: `ProjectFortress/tests/PureListQuick.fss`
- Notes now: Indexed's `opr[_:TrivialOpenRange] : Indexed[\E,I\]` (`Library/FortressLibrary.fsi:1460`) answers `self[openRange[\I\]()]` (`Library/FortressLibrary.fss:2266`), which under walk runs PureList's `opr [n:Range[\ZZ32\]]: List[\E\]`; neither `Library/PureList.fss` nor its api declares an open-range subscript. At af2c33075 `explorations/coordinator/tools/suite-compiled/run.sh` stops `tests/PureListQuick.fss:90` under the one library: 'Could not check call to function chkPop'. A range subscript, strided or not, checks as a List (`one_library_tests/OneLibraryPureListRangeSubscript`). Walk runs the program.
- The notes gained: Indexed's `opr[_:TrivialOpenRange] : Indexed[\E,I\]` (`Library/FortressLibrary.fsi:1460`) answers `self[openRange[\I\]()]` (`Library/FortressLibrary.fss:2266`), which under walk runs PureList's `opr [n:Range[\ZZ32\]]: List[\E\]`; neither `Library/PureList.fss` nor its api declares an open-range subscript. At af2c33075 `explorations/coordinator/tools/suite-compiled/run.sh` stops `tests/PureListQuick.fss:90` under the one library: 'Could not check call to function chkPop'. A range subscript, strided or not, checks as a List (`one_library_tests/OneLibraryPureListRangeSubscript`). Walk runs the program.; they lost: The component declares `opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]` (`Library/PureList.fss:67-68`); the api's `List` (`Library/PureList.fsi:41-74`) declares neither, so an importer sees `ZeroIndexed`'s range subscript. It shows since R-355's header fix let the api check: on 2aa88f5b6b the gate's compiled-suite runner stops `tests/PureListStridedSubscriptWalk.fss` (2 errors), `tests/...

## Row 1160, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: packaging (tests).
- Claim: the walk harness's `load_` keys do not count a refusal of the parser's syntax check, as 'Object method n lacks a body.', as a refusal at load: it …
- Claim at the base: the walk harness's `load_` keys do not count a refusal of the parser's syntax check, as 'Object method n lacks a body.', as a refusal at load: it reports 'Failed after load', so no plain walk test can assert such a refusal
- Reproducer: `ProjectFortress/tests/SyntaxCheckRefusalAtLoad.fss`
- Notes now: fixed `c199610c6`; full text: history, R-1160
- The notes gained: fixed `c199610c6`; full text: history, R-1160; they lost: `FileTests.InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:875-885`) counts only a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's error reaches it as a `ProgramError` of the parse. Run: `harness-one.sh` on a walk test whose `.test` holds `load_exception_contains=Object method n lacks a body.`: ' Fail...

## Row 1167, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: the one library's `Condition` api leaves out `getDefault`, which its component declares on `Condition` and which `Just` and `Nothing` declare: against …
- Claim at the base: the one library's `Condition` api leaves out `getDefault`, which its component declares on `Condition` and which `Just` and `Nothing` declare: against the one library the checker refuses `n.getDefault(7)` for `n: Maybe[\ZZ32\]`, 'No such method Maybe[\ZZ32\].getDefault.', which walk runs
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryMaybeGetDefault.test`
- Notes now: fixed `c199610c6`; full text: history, R-1167
- The notes gained: fixed `c199610c6`; full text: history, R-1167; they lost: siblings: R-579. `Library/FortressLibrary.fss:1741` gives `Condition` `getDefault(e:E): E`; `Library/FortressLibrary.fsi:1015-1044`, `Condition`, declares no `getDefault`, and `Maybe`'s api (`:1078-1087`) none, while `Just`'s and `Nothing`'s do (`:1094`). The prelude's `Condition` declares it abstract (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:626`). Climb batch 37b's gate, step 7, un...

## Row 1168, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: against the one library the compiled checker refuses `QuickCheck`, a library component that no stage checks: `GenGenerator`'s `generate` answers …
- Claim at the base: against the one library the compiled checker refuses `QuickCheck`, a library component that no stage checks: `GenGenerator`'s `generate` answers `Generator[\(K, V)\]` where the `Gen[\Map[\K,V\]\]` it extends declares `Map[\K,V\]`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryQuickCheckImport.test`
- Notes now: fixed `c199610c6`; full text: history, R-1168
- The notes gained: fixed `c199610c6`; full text: history, R-1168; they lost: siblings: R-1095, R-1096. Climb batch 37b's gate, step 7, the program under the one library: 15 errors, among them 'For generate, the return type of (QuickCheck.GenGenerator[\(K, V),Map.Map[\K,V\]\], QuickCheck.TestContext)->Generator[\(K, V)\] @ Library/QuickCheck.fsi:112:5-43 should be a subtype of the return type of ... @ Library/QuickCheck.fsi:91:5-96:35'. Walk runs the program.

## Row 1233, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: against the one library the compiled checker finds `Random`'s api ill-formed at its bounds, 'Ill-formed type: Random.RandomGen[\U\]', so it refuses a program that imports `QuickCheck`, which imports `Random`, with ten errors
- Claim at the base: against the one library the compiled checker finds `Random`'s types ill-formed at their bounds, 'Ill-formed type: Random.RandomGen[\U\]', among its errors on `QuickCheck`, a library component that no stage checks
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryQuickCheckImport.test`
- Notes now: siblings: R-1095, R-1096, R-1229. `trait RandomGen[\T extends Number\]` (`Library/Random.fsi:24`) is named at unbounded parameters, `RandomGen[\U\]` and `RandomGen[\T\]` at `:15`, `:56`, `:73`, `:142`, `:143`, `:151`: 'The static argument U does not satisfy the corresponding bound Number.'; and `Vector[\N,degree\]` at an unbounded `N` at `:214` and `:223`, against the bounds `MultiplicativeRing[\N\]` and `Number`. At b868ff9f8 these ten are the test's only errors. Walk runs `tests/GenZZPerturbWalk.fss`.
- The notes gained: R-1096, R-1229. `trait RandomGen[\T extends Number\]` (`Library/Random.fsi:24`) is named at unbounded parameters, `RandomGen[\U\]` and `RandomGen[\T\]` at `:15`, `:56`, `:73`, `:142`, `:143`, `:151`: 'The static argument U does not satisfy the corresponding bound Number.'; and `Vector[\N,degree\]` at an unbounded `N` at `:214` and `:223`, against the bounds `MultiplicativeRing[\N\]` and `Number`. At b868ff9f8 these ten are the test's only errors. Walk runs `tests/GenZZPerturbWalk.fss`.; they lost: R-1096. Climb batch 37b's gate, step 7, the program under the one library: 15 errors, among them 'Ill-formed type: Random.RandomGen[\U\]' and 'The static argument U does not satisfy the corresponding bound Number.' R-1095 holds `Random`'s getters. Walk runs the program.

## Row 1254, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: the parser refuses the `where` constraint `T widens or coerces U`, 'Syntax Error' at `coerces`, on both paths: its alternative `Type widens Type` …
- Claim at the base: the parser refuses the `where` constraint `T widens or coerces U`, 'Syntax Error' at `coerces`, on both paths: its alternative `Type widens Type` comes first and takes `or` as the second type, so the alternative written for the form is never reached
- Reproducer: `ProjectFortress/parser_tests/WhereWidensOrCoerces.test`
- Notes now: fixed `c199610c6`; full text: history, R-1254
- The notes gained: fixed `c199610c6`; full text: history, R-1254; they lost: siblings: R-1237, R-1255. `WhereConstraint` in `ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats` lists `a1:Type w widens w a2:Type` before `a1:Type w widens w or w coerces w a2:Type`, at eb486e094. `bin/fortress compile` and walk on the test's program both give 'Syntax Error' at the column of `coerces`. The specification's own example, `Vector[\T\]`'s `coerce[\S extends Number...

## Row 1255, rewritten (claim, class, reproducer, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a widening coercion, `coerce(x: ZZ32) widens = e`, passes the front end and the compiled checker, but the code generator refuses it, 'Don't know how to compile this kind of FnDecl.': the modifiers that it compiles leave out `widens`; walk runs the program
- Claim at the base: a widening coercion, `coerce(x: ZZ32) widens = e`, is refused on both paths by the parser's syntax check, 'widens cannot modify a method, coerce', though the grammar and the specification give a coercion the reserved word `widens`
- Reproducer: `ProjectFortress/compiler_tests/XXXWideningCoercionCompiled.test`
- Notes now: siblings: R-1254. `CodeGen.forFnDecl` throws `sayWhat` where `fnDeclCompilableModifiers` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3558-3561`, read at `:3633`), getter, setter, io, private, abstract, test and override, does not hold a declaration's modifiers. For `coerce(x: ZZ32) widens = Wd()` in `object Wd()`, `parser_tests/WideningCoercionModifier.test` typechecks the program, and walk prints PASS. The coercion of `parser_tests/WhereWidensOrCoerces.fss` stops there too.
- The notes gained: `CodeGen.forFnDecl` throws `sayWhat` where `fnDeclCompilableModifiers` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3558-3561`, read at `:3633`), getter, setter, io, private, abstract, test and override, does not hold a declaration's modifiers. For `coerce(x: ZZ32) widens = Wd()` in `object Wd()`, `parser_tests/WideningCoercionModifier.test` typechecks the program, and walk prints PASS. The coercion of `parser_tests/WhereWidensOrCoerces.fss` stops there too.; they lost: At eb486e094, `bin/fortress compile` and walk on the test's program, `coerce(x: ZZ32) widens = Wd()` in `object Wd()`, both give the message. Its form is `SyntaxChecker`'s (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java`), which refuses a modifier that a kind of declaration does not take; that it reads the coercion as a method is inferred from the message, not traced. No p...

## Row 1267, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a unit whose two on-demand imports declare one name at two types that do not exclude each other, with nothing at their meet, and runs one body by no rule: `pick(x: S)` and `pick(x: T)` from two apis, an object `V` extending both, `pick(s)` for `s: S = V` prints the second api's body
- Reproducer: `ProjectFortress/compiler_tests/OnDemandImportsMeet.fss`
- Notes: siblings: R-1147, R-1142. The declarations that a component declares or imports, on demand too, must satisfy the overloading rules, so the set breaks the Meet Rule: the compiled checker refuses it, 'Invalid overloading of pick' (`compiler_tests/XXXOnDemandImportsMeet`), where the base compiled it and ran the first api's body. Walk, from `ProjectFortress/compiler_tests`, `../bin/fortress OnDemandImportsMeet.fss` on da7e3d7eb and on the rung (walk's code unchanged): 'body of OnDemandImportsMeetZ'.

## Row 1268, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, two generic dotted methods of one object with one name, the same bounds and the same parameter types load, the second dropped as a redeclaration, where the No Duplicates Rule refuses them: `m[\A extends Number\](x: A)` beside `m[\B extends Number\](x: B)` in `object O`; `O.m(n)` prints 1
- Reproducer: `ProjectFortress/tests/XXXGenericMethodSameBoundsDuplicateWalk.fss`
- Notes: siblings: R-735, R-1134. `Constructor.genericKey` keys an object's generic methods by name and their static parameters' kinds and bounds (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:906` at 1e977f748), so the two share one symbolic instantiation and one signature, and `putIfAbsent` keeps the first. The same for two generic functional methods of a generic trait at one bound, `which[\T extends Shape\](self, x: T)` beside `which[\U extends Shape\](self, x: U)`. The compiled checker refuses both, 'There are multiple declarations of m with the same parameter type'.

## Row 1269, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an invalid overloading of two generic methods of a generic trait is refused only when an object of the trait is first made, and never where none is: `which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round` in `Holds[\S\]` loads
- Reproducer: `ProjectFortress/tests/XXXGenericTraitMethodsReturnRuleAtLoadWalk.fss`
- Notes: siblings: R-665, R-780. An object's methods are checked in its `Constructor` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388` at 1e977f748), made for a generic object at its first instance (`GenericConstructor.makeAConstructor`); the type that stands for every instance (`BuildEnvironments.symbolicInstance`) makes none. With `H[\ZZ32\]()` made in `run()`, the run stops there, 'fails the Return Type Rule'. The compiled checker refuses the pair, 'the return type of ... should be a subtype of the return type of ...'.

## Row 1270, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, generic dotted methods of one object with one name and the same static parameters and bounds, neither declared domain inside the other's, are refused at load where a third covers their overlap: `m[\T extends Number\](x: T, y: ZZ32)` beside `(x: ZZ32, y: T)` and one over two `ZZ32`
- Reproducer: `ProjectFortress/tests/XXXGenericMethodSharedKeyMeetWalk.fss`
- Notes: siblings: R-1133, R-1248, R-1268. 'fails the Meet Rule': the three share one key and one symbolic instantiation (`Constructor.genericKey`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:906` at 7bad38c66), and `genericMeetCovered` reads no two symbolic instances that share a static argument (`OverloadedFunction.java:1485`); `Apart.of` makes fresh ones for functions only (`:1707`). The same three top-level functions load and answer 1, 2 and 3; the compiled checker accepts the object, and its run answers 1, 2 and 3. On da7e3d7eb walk refused it too, 'at least one pair of parameters must have excluding types'.

## Row 1271, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, of an object's generic dotted method and an inherited one with equal declared parameter types, a call on the object runs the inherited one, not the object's, more specific by its receiver: `m[\T extends Number\](x: Number)` in `Om` beside `Tm`'s `m[\T extends Number\](x: T)`
- Reproducer: `ProjectFortress/tests/XXXGenericMethodReceiverEqualDomainWalk.fss`
- Notes: siblings: R-444, R-735, R-1270. A call prefers a symbolic instance whose declared domain alone lies inside the other's, read without the receiver (`methodDeclaredBelow`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2902-2922` at 7bad38c66); where each lies inside the other, the instances decide (`moreSpecificDeclaration`), and the inherited one's, at `ZZ32`, is the more specific. The load check reads the receivers (`methodPairValid`), so `Om`'s `m[\T extends Number, V\](x: T)` beside `Tm`'s `m[\T extends Number\](x: T)`, refused at load on da7e3d7eb, loads and gives 1. The compiled runs of both give 2. Alike on da7e3d7eb.

## Row 1272, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an object whose component imports a trait from one api that extends another api's trait with a generic dotted method bounded by that other api's type stops where the object is made, 'Missing api name', unless its component imports that other api too
- Reproducer: `ProjectFortress/tests/XXXGenericMethodBoundUnimportedApiWalk.fss`
- Notes: siblings: R-762, R-1134. Each key's symbolic instantiation evaluates the first method's bounds in the object's environment (`createSymbolicInstantiation(bte, ...)`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:216` at 7bad38c66), where the api-qualified bound `BoundUnimportedApiInner.Goo` is no name; the test's object imports `BoundUnimportedApiOuter.{Wx, callM}` only. With `import BoundUnimportedApiInner.{Goo}` added it runs and answers 1. Alike on da7e3d7eb. fortress typecheck under the one library finds no error.

## Row 1273, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under the one library, the compiled checker types a list's open-range subscript `l[#]` at `Indexed`'s, since `List` declares no `opr[_:TrivialOpenRange]`: `chkPop(li[#],i)` for `chkPop(l:List[\ZZ32\],sz:ZZ32)` is refused, 'not applicable to an argument of type (Indexed[\ZZ32,ZZ32\], ZZ32)'
- Reproducer: `ProjectFortress/tests/ArrayListQuick.fss`
- Notes: siblings: R-1159, R-1283. The only open-range subscript a `List` has is `Indexed`'s `opr[_:TrivialOpenRange] : Indexed[\E,I\]` (`Library/FortressLibrary.fsi:1460`); neither `Library/List.fss` nor its api declares one. The gate's step 7 runner, under the one library at 9262c7c41, stops `tests/ArrayListQuick.fss:90` there, one of its 6 errors. With the component's range subscript (`Library/List.fss:146`) added to a copy of `Library/List.fsi`, `FORTRESS_LIBRARY=one fortress typecheck` of a probe at da2698c58 still refuses `li[#]`, 'List.List[\ZZ32\]->ZZ32 is not applicable to an argument of type Indexed[\ZZ32,ZZ32\].', and checks `li[1#2]` (R-1283). Walk is not affected.

## Row 1274, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/ArrayListQuick.fss:163-168` is ill-typed under the static rules, which walk does not check: it binds `testStr \|\| testLens`, an `AnyList`, at `List[\Object\]`, and calls `drop` on `AnyList` values, which `AnyList` does not declare, so the compiled checker refuses the program
- Reproducer: `ProjectFortress/tests/ArrayListQuick.fss`
- Notes: `List[\String\] \|\| List[\ZZ32\]` takes `AnyList`'s `opr \|\|(self, f:AnyList): AnyList` (`Library/List.fsi:59`). Generics are invariant, so no `List[\E\]` is a `List[\Object\]`, and an `AnyList` opened to `List[\E\]` (P-151) is none either; not R-752, whose value is passed where a listed type is expected. Step 7 at 9262c7c41, one library: 'Right-hand side has type List.AnyList, but declared type is List.List[\Object\].' (:163), 'No such method List.AnyList.drop.' (:165, :166), `chkApp` not applicable (:167, :168). Fix: respell the test at its static types.

## Row 1275, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/FlatTowerRungF.fss:84` is ill-typed under the static rules: `dotShaped[\T extends Number\]` juxtaposes two `T` values, `a_i b[i]`, and `Number` declares no operator, so the compiled checker refuses the call that walk dispatches on the values
- Reproducer: `ProjectFortress/tests/FlatTowerRungF.fss`
- Notes: P-165: generic code over `T extends Number` calls no operator that the number types declare. Step 7 at 9262c7c41, one library: 'Could not check call to operator juxtaposition', each declaration 'not applicable to an argument of type (T, T)'. Fix: bound `T` as the library's `DOT` over vectors does, `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1825`).

## Row 1276, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/FlatTowerRungF.fss:108-110` is ill-typed under the static rules: `two DOT two` for `two: Array[\RR64,ZZ32\]` names the library's `DOT`, declared over `Vector[\T,n\]` and matrices only, so the compiled checker refuses it where walk dispatches on the arrays' run-time types
- Reproducer: `ProjectFortress/tests/FlatTowerRungF.fss`
- Notes: `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\]` (`Library/FortressLibrary.fsi:1825-1842`) takes `Vector[\T,n\]`; `array[\RR64\](2)` is typed `Array[\RR64,ZZ32\]` (`:1645`). Step 7 at 9262c7c41, one library: 'Could not check call to operator DOT', each declaration 'not applicable to an argument of type (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])', at :108, :109 and :110 (`ZZ32`). Fix: respell the test with vectors, as `vector[\RR64,2\]`.

## Row 1277, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker counts no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so a call that another reaches by coercion is 'Ambiguous coercion': `widen(1) LSHIFT 40` between `(ZZ64, ZZ64)` and `(ZZ, ZZ32)`
- Reproducer: `ProjectFortress/tests/FlatTowerRungF.fss`
- Notes: siblings: R-579. `ZZ64` declares `opr LSHIFT(self,b:AnyIntegral):ZZ64` (`Library/FortressLibrary.fsi:705`), which `40` takes at its default `ZZ32` (P-173), and P-46 lets the numeral reach `LSHIFT(self,b:ZZ64)`. A program's own `k(a:W,b:ZZ64)`, `k(a:W,b:AnyIntegral)` beside `k(a:V,b:ZZ32)`, `V` with `coerce(w:W)`: `fortress typecheck` under the one library at 9262c7c41, 'Ambiguous coercion in call to function k: ... (W, ZZ64)->ZZ32; (V, ZZ32)->ZZ32.'; walk runs `k(W, ZZ64)`. Without `V`'s declaration it compiles. Step 7: :132. Not traced in the checker.

## Row 1278, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a dispatch method's generic arm casts its answer to the arm's return type at the arm's own static parameters, a class named at the template's parameter, so the run dies: `APPCOV` of `CovariantCollection`, 'cannot be cast to class CovariantCollection$CovariantCollection⟦T⟧'
- Reproducer: `ProjectFortress/tests/simpleBig.fss`
- Notes: siblings: R-538, R-699. `APPCOV[\T, A extends T, B extends T\]` beside `APPCOV(a: AnyCovColl, b: AnyCovColl)` (`Library/CovariantCollection.fss:30`, `:42`); the dispatcher loads the arm's closure at the join of `A`'s and `B`'s run-time types, then `checkcast CovariantCollection⟦T⟧` (javap at 9262c7c41), from `OverloadSet.java:1856-1863`, which casts to the arm's return type wherever the dispatcher's range is no type variable. R-538's death, casting `Box⟦ZZ32⟧` to `Box⟦T⟧`, is this cast. Step 7, one library: `tests/simpleBig.fss`, 'ClassCastException: class CovariantCollection$\=Singleton⟦Any⟧ ...'.

## Row 1279, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (runtime).
- Claim: compiled against the one library, `tests/StrictEquivalenceRuleWalk.fss` dies, 'ClassCastException: class NativeArray$PrimImmutableArray⟦Tuple⟦ZZ32,String⟧,2⟧ cannot be cast to class ReadableArray1⟦ConcreteTuple⟦ZZ32,String⟧,0,2⟧': a class made from a tuple's run-time type names it `ConcreteTuple`
- Reproducer: `ProjectFortress/tests/StrictEquivalenceRuleWalk.fss`
- Notes: siblings: R-995, R-1149. The cast is in the `apply` of an `AbstractArrow⟦ReadableArray1⟦ConcreteTuple⟦ZZ32,String⟧,0,2⟧,ZZ32⟧`, called from `\|_\|` of a `DelegatedIndexed[\E,I\]` in `List`'s `fromImmutableArray` at `E = (ZZ32, String)`; the array's class names its element `Tuple⟦ZZ32,String⟧`, and the loader makes a tuple from an RTTI as `ConcreteTuple` (`runtimeSystem/InstantiatingClassloader.java:343`). Step 7 at 9262c7c41; the program met it once R-1149's fix took it past `left()`. A list of two pairs and its size runs. Not traced further.

## Row 1280, opened

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-BOUNDED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `((0,0)#).every(-1,-1)` dies, 'AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit ... every(Tuple⟦ZZ32,ZZ32⟧)' of `BoundedRange⟦(ZZ32,ZZ32)⟧`: the class answers `every` at `Range`'s descriptor and at the elements only
- Reproducer: `ProjectFortress/tests/RangeBoundedEveryForward.fss`
- Notes: `BoundedRange[\I\]` declares `abstract every(s: I): BoundedRange[\I\]` (`Library/FortressLibrary.fsi:2406`) over `Range`'s `every(s: I): Range[\I\]` (`:2349`); `LeftRange2D` (`Library/RangeInternals.fss:749-751`) takes `ActualRange2D`'s `every(s_i:ZZ32, s_j:ZZ32): Range2D` (`:266`). javap at 9262c7c41: `every(FZZ32, FZZ32)` answering `Range2D`, and a bridge `every(Tuple⟦ZZ32,ZZ32⟧)` answering `Range⟦(ZZ32,ZZ32)⟧`, none at `BoundedRange`'s. Whether that body's `Range2D` answer meets `BoundedRange`'s declaration is not traced. Step 7 at 9262c7c41. Walk runs the program.

## Row 1281, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an object that inherits a generic trait's `override` through a supertrait not its first dies at a call at the overridden one's signature, 'NoSuchMethodError', where the override's return type names the trait's parameter: the bridge names it at the overridden one's instance
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideBridgeInheritedTarget.test`
- Notes: siblings: R-1138, R-1106. `trait W[\U\] extends S[\U\]` overrides `k(x: ZZ32): S[\T\]` by `k(x: Number): W[\U\]`, and `object Wx extends { X, W[\ZZ32\] }`; `s.k(n)` for `s: S[\ZZ32\] = Wx` dies, 'NoSuchMethodError: ... W⟦U⟧ ... Wx.k(fortress.CompilerBuiltin$Number)', on da7e3d7eb and after rung G; with `U` named `T` it names `W⟦Box⟦ZZ32⟧⟧` for `S[\Box[\T\]\]`. `overrideBridges` (`compiler/codegen/CodeGen.java`) passes the overridden declaration's instance for the override's types too (read in the code). Walk prints PASS. Link test: `OverrideBridgeInheritedTargetLink.test`.

## Row 1282, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes on a `where` clause that binds a `bool` static parameter, as `where [\bool b', nat n\]` in `tests/whereTest.fss`: 'non-type where clause bindings: Not yet implemented', where walk runs the program
- Reproducer: `ProjectFortress/tests/whereTest.fss`
- Notes: siblings: R-26. `KindEnv.extractNodeBindings` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/staticenv/KindEnv.scala:178-196`) binds a type, `nat` or `int` where-clause variable and calls `NI.nyi` for any other kind, at af2c33075; the grammar's `WhereBinding` also takes `bool Id` and `unit Id`. `explorations/coordinator/tools/suite-compiled/run.sh` on the program under the one library: 'Exception in thread "main" java.lang.Error: non-type where clause bindings: Not yet implemented'; under the prelude it stops at 12 errors first. The program's trait also has a `unit` parameter (R-26).

## Row 1283, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under the one library, `List`'s api declares no range subscript, so the compiled checker types a list's `l[1#2]` at `ZeroIndexed`'s, not as a `List`, though the component declares `opr [n:Range[\ZZ32\]]: List[\E\]`: `size(li[1#2])` for `size(l: List[\ZZ32\])` is refused
- Reproducer: none
- Notes: siblings: R-1273, R-1159. `Library/List.fss:146` declares it; the api's `List` (`Library/List.fsi:69-111`) declares only `opr [n:ZZ32]: E` (`:98`). At da2698c58, `FORTRESS_LIBRARY=one fortress typecheck` of a probe that imports `List.{...}` and calls `size(li[1#2])` for `li = list(0#4)`: 'List.List[\ZZ32\]->ZZ32 is not applicable to an argument of type ZeroIndexed[\ZZ32\].'; with the declaration added to a copy of the api in the probe's folder, that call checks. Fix: state it in the api, as `Library/PureList.fsi:70` does for PureList (fork L1 of climb batch 38). Walk is not affected.

## Row 1284, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the gate's step 7 compiles each program of `tests/` with `fortress compile`, which builds no component that the program imports, so a program whose imported helper in `test_library/` is a component dies at run: `tests/GenericMethodBoundSameNameWalk.fss`, 'NoClassDefFoundError: BoundSameNameTrait$Wd'
- Reproducer: `ProjectFortress/tests/GenericMethodBoundSameNameWalk.fss`
- Notes: The driver runs `fortress compile`, then `fortress run` (`explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh:95`, `:104`). At da2698c58, from `ProjectFortress/` with a copy of step 7's pristine prelude caches, `../bin/fortress compile tests/GenericMethodBoundSameNameWalk.fss` writes only the program's jar; `../bin/fortress link` of it also writes `BoundSameNameTrait.jar`, and with that jar `fortress run` exits 0. Step 7 at da2698c58 stops so, under both libraries, `GenericMethodBoundRedeclaredThroughApiWalk` and `XXXGenericMethodBoundUnimportedApiWalk` too. Walk loads the helper itself.

## Row 1285, opened (changed after the landing)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call of the tie an invalid overload set leaves as ambiguous, and stops, so the set's refusal is not reported: …
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodBoundsInheritedNoMeetCompiled.test`
- Notes: fixed `1a997bf88`; full text: history, R-1285

## Row 1286, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: beside another error of the type check, the compiled checker reports a call of the tie that a set the overloading check refuses leaves as ambiguous, not the set's refusal: `Both.tb(n)` beside `s: String = n` gives 'Ambiguous method invocation Both.tb' with the type error
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodNoMeetTieBesideTypeError.test`
- Notes: siblings: R-1285, R-1136. The call holds a tie among a unit's own declarations (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1291`); `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:257-261` sets held errors aside only where they are all of the type check's errors, else reports them, and the checker stops before the overloading check (true at the repair's commit). Without the call, only the type error. Fork K1 of climb batch 38 gives 'Ambiguous call' to a set that check accepts. Read, no run: the same beside a well-formedness error (`:282-287`). The test pins today's message.
