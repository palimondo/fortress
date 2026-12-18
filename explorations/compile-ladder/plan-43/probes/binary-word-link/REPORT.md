<!-- Probe of the binary-word link design (explorations/reviews/binary-word-link-design-2026-12-18.md as revised at 06e459fa52), its section 7: the trait BinaryWord[\b\], the plain leaf Word[\b\] in its stand-in form, and ZZ32, NN32, ZZ64 and NN64 extending the word of their width, built on both paths over the size-conditions probe's patch. Built 2026-12-18 by an Opus worker in a scratch worktree, /home/user/fortress-wordprobe (seeded from /home/user/fortress-base42 at 059a990bb5, size-conditions.patch applied and committed there as a local scratch commit), from main at 4c5ae0ab38. No edit of the original tree is committed: the change is binary-word-link.patch. Another worker built beside it; no timing here is final. -->

# Probe: the binary-word link

## Summary

- **The link can be built, on both paths.** The trait, the leaf and the four 32- and 64-bit integers that extend it take 89 lines added and 8 changed in the library (`Library/FortressLibrary.fsi` +34/-3, `.fss` +51/-3, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` and `.fss` +2/-1 each), close to the design's estimate of 150. Each number declares only `word`; the trait's other members have bodies through `self.word`. The walk test and its one-library twin assert every group of the design's section 7.2, eleven of them plus two cases added (two 32-bit numbers joined into a 64-bit word, and a 32-bit number's half as a 16-bit word), and both pass: `OK (13 tests)` under walk, `OK (7 tests)` compiled. The one library's fourteen components compile (`OK (14 tests)`), and the count stage stays at total 0.
- **Today's `narrow(y)` is `y.lowHalf.asZZ32` at every value asserted, on both paths:** the four `ZZ64` and three `NN64` values of P-72's test, and the team's `UnsignedTest` lines through the view. `x.word.asNN32` equals `x.bitsAsNN32` at the edges of all four types.
- **Five things the design did not know, each with its run:**
  1. *The size-conditions patch crashes walk at load on the words* (`IllegalArgumentException: fromIndex(1) > toIndex(0)`): `ZZ64` and `NN64` inherit `||`, whose condition `b < 6` fails at 6, and the patch's unformed member has no parameters, from which a functional method removes `self`. Every walk program stops. The probe carries a one-line guard (`unformed-functional-method-guard.patch`); rung Z needs it, or the word rung does. Draft row DR-1.
  2. *The trait needs `excludes { String }`.* Without it walk refuses the library at load (the Meet Rule against `||(a: Any, b: String)`) and the checker refuses three pairs in the api. P-160's own remedy; built.
  3. *The api cannot say `comprises { ... }`:* the checker refuses each extender declared in the same api, 'a trait with a comprises ..., such as FortressLibrary.BinaryWord, should not be extended.' And listing fixed-size objects in a generic trait's `comprises` is refused by the checker and accepted by walk (draft row DR-3). So the probe's trait is open. This bears on section 10, item 4.
  4. *The leaf's own `where` clause needs braces around its `extends`:* `extends BinaryWord[\b\] where { b <= 6 }` gives the clause to the extends entry, so `Word[\7\]` was made on both paths and refused only by the class loader at run time. `extends { BinaryWord[\b\] } where { b <= 6 }` makes it the object's, and both paths refuse `Word[\7\]` statically.
  5. *The name `Word` collides:* on both paths a program's own top-level `Word` is refused, 'Type name may refer to: Word, FortressLibrary.Word'. That breaks 17 test files once rung Z's tests are in (6 walk and 9 compiled tests of Z, `GenericTraitExcludesKindEnv`, `XXXConditionalExtensionTypeTestWalk`). The leaf's name is a question for the curator (decisions not taken, 1).
- **Two refusals give another message than the design's.** A getter's size condition is not checked by the checker at a read, so `lowHalf` on the one-bit word is refused compiled by the kind range of its declared type, in the library's api, not by its condition (draft row DR-2: with a well-formed result type the compiled path reads the value that walk refuses). And 256 at `BinaryWord[\3\]` is refused compiled with the plain assignment message, not the coercion's.
- **Rungs.** The word rung is one rung of about 1 to 1.5 units: the library above, the four small types' lines once rung I has landed, the specification's text, about 400 lines of tests, and the renaming of the 17 programs' own `Word` if the leaf keeps its name. It needs Z with the guard, and I for the eight-type form. It cannot share a run with I or B (both edit the integer types' declarations). The earliest run of batch 42 it fits is run 4, after I lands in run 3 (section "The rungs, and batch 42").

## What was built

The patch, `binary-word-link.patch`, applies to the tree that `size-conditions.patch` makes from `059a990bb5`, without the two generated parsers, which `ant compileAll` makes again.

- **The trait,** in `Library/FortressLibrary.fsi` and `.fss`, beside `NN64` and `ZZ32`: `trait BinaryWord[\nat b\] excludes { String } where { b <= 6 }`, with the numeral coercion `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 2^(2^b) }` (body `Word[\b\](v)`), `abstract getter word(): Word[\b\]`, the getters `lowHalf` and `highHalf` (`where { b > 0 }`, answering `Word[\b-1\]`), `bit(m: ZZ32): Word[\0\]`, `opr ||(self, other: BinaryWord[\b\]): Word[\b+1\] where { b < 6 }`, `signedLT`, `unsignedLT`, `signedIndex()` and `unsignedIndex()`. Each body reads `self.word.asNN64`, the leaf's unsigned reading, which never raises at `b <= 6`; masks are formed at the half width with shifts, at most 2^32 - 1, and no body computes `2^(2^b)`.
- **The leaf,** `value object Word[\nat b\](payload: NN64) extends { BinaryWord[\b\] } where { b <= 6 }`: `word` (itself), the readings `asNN64` (the payload), `asNN32` (checked), `asZZ64` (two's complement at width `2^b`), `asZZ32` and `asZZ` (checked, from `asZZ64`), and `opr =` at `Word[\b\]` by the payload.
- **The numbers.** `BinaryWord[\5\]` in the `extends` of `ZZ32` and `NN32`, `BinaryWord[\6\]` in those of `ZZ64` and `NN64`, and `getter word()` on each, after their coercions (the checker's order rule: coercions first, then getters, then methods). `ZZ32`'s `word` is `Word[\5\](self.bitsAsNN32.asNN64)`, so `bitsAs…` keeps its native and the tests assert the equality, as the design's section 3.2 allows.
- **No deletion:** `narrow`, `widen`, `signed`, `unsigned` and `big` stay, so the tests compare the view with them.
- **The walk guard** (`unformed-functional-method-guard.patch`, inside the main patch too): `MethodClosure.adjustParameterList` leaves an empty parameter list alone (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:58`), with its walk test `tests/SizeConditionFunctionalMethodUnformedWalk.fss`. It is the only Java of the probe.
- **The tests:** `ProjectFortress/tests/BinaryWordLinkWalk.fss` and its twin `ProjectFortress/one_library_tests/OneLibraryRunBinaryWordLink.fss` (`link`, `run`, `run_out_contains=PASS`), and five refusal pairs, a walk `tests/BinaryWord<X>RefusedWalk.fss` with its `.test` and a compiled `one_library_tests/BinaryWord<X>Refused.fss` with `XXXBinaryWord<X>Refused.test`, for `LowHalfZero`, `NumeralBeyond`, `ConcatSixtyFour`, `TraitSeven` and `LeafSeven`. The keys of three of them hold today's messages, which depart from the design's (section "Defects").
- **The programs** (`programs/`), for the design's section 7.4 and the defects; `walkprogs.sh` and `compprogs.sh` run them. Not built, as section 7.1 says: no table change, no natives, no small types, no timing, and no specification text.

## What runs on both paths, and what does not

All runs on the probe's code state: the patch over the size-conditions tree, built (`ant compileAll`, then the library order), the one library compiled into `default_repository/caches-one`.

| case | walk | compiled (one library) |
|---|---|---|
| the walk test and its twin: all of 7.2 | PASS | PASS |
| 1-bit word made (`w0: BinaryWord[\0\] = 1`) | runs | runs |
| `lowHalf` on the 1-bit word | refused, 'Method lowHalf is not applicable: its where clause requires 0 > 0.' | refused, 'Ill-formed type: Word[\0-1\]', at the library's api line (DR-2) |
| 256 at `BinaryWord[\3\]` | refused, 'Type mismatch binding 256' | refused, 'Right-hand side has type NaturalNumeral[\3,10,256\], but declared type is BinaryWord[\3\].' |
| -1 at `BinaryWord[\3\]` (`WordNegativeNumeral`) | refused, 'RHS expression type ZZ32 is not assignable to LHS type BinaryWord[\3\]' | refused, 'Right-hand side has type NaturalNumeral[\1,10,1\], but declared type is BinaryWord[\3\].' |
| `x \|\| x` on two `ZZ64` | refused, 'Failed to find any matching overload, args = (1: ZZ64,1: ZZ64)' (the guard's form) | refused, '... is not applicable: its where clause requires 6 < 6.' |
| `zm1 \|\| z1` on two `ZZ32` | a `Word[\6\]`, PASS | the same |
| `BinaryWord[\7\]` used | refused, 'does not meet the where clause of BinaryWord: 7 <= 6.' | the same, as an ill-formed type |
| `Word[\7\](0)` | refused, 'does not meet the where clause of Word: 7 <= 6.' | the same; the error's span is the library's api, `FortressLibrary.fsi:12:5-536:16` (DR-5) |
| overloads on `Word[\5\]` and `Word[\6\]` (`WordWidthOverloads`) | PASS | PASS |
| slots typed by the trait (`WordTraitSlots`) | PASS | PASS |
| 255 at a place typed `Word[\3\]` (`WordLeafNumeral`) | refused, 'RHS expression type ZZ32 is not assignable to LHS type Word[\3\]' | refused, 'Right-hand side has type NaturalNumeral[\3,10,255\], but declared type is Word[\3\].' |
| `Word[\3\](300)` (`WordConstructorLeak`) | made, prints 'made Word[3] with payload 300' | the same |
| a program's own `Word` (`SizeConditionsWalk`) | refused, 'Type name may refer to: Word, FortressLibrary.Word' | the same |

The runs, each with its command (from the tree's root, set up as `build-and-caches.md` says, every one under `nice -n 19`):

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/h3 ProjectFortress/tests/BinaryWord*.fss ProjectFortress/tests/BinaryWord*.test ProjectFortress/tests/UnsignedTest.fss ProjectFortress/tests/IntSemanticsRungI.fss ProjectFortress/tests/NativeHelperShiftPowerWalk.fss ProjectFortress/tests/SizeConditionComparisonsWalk.fss ProjectFortress/tests/SizeConditionMemberUnformedWalk.fss ProjectFortress/tests/SizeConditionTypeLoadsWalk.fss ProjectFortress/tests/SizeConditionPowerRefusedWalk.fss ProjectFortress/tests/SizeConditionPowerRefusedWalk.test

    . interpret tmp/h3/tests/BinaryWordLinkWalk
    PASS
     OK (time = 662ms)
    . interpret tmp/h3/tests/BinaryWordConcatSixtyFourRefusedWalk
     OK Saw expected refusal at load
    OK (13 tests)

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh words ProjectFortress/one_library_tests OneLibraryRunBinaryWordLink.test XXXBinaryWordLowHalfZeroRefused.test XXXBinaryWordNumeralBeyondRefused.test XXXBinaryWordConcatSixtyFourRefused.test XXXBinaryWordTraitSevenRefused.test XXXBinaryWordLeafSevenRefused.test

    . compile ProjectFortress/one_library_tests/BinaryWordConcatSixtyFourRefused ...BinaryWordConcatSixtyFourRefused.fss:6:5:
        Could not check call to operator ||
        - (BinaryWord[\b\], BinaryWord[\b\])->Word[\b+1\] is not applicable: its where clause requires 6 < 6.
    . run ProjectFortress/one_library_tests/OneLibraryRunBinaryWordLink (2131ms) PASS
    OK (7 tests)

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test

    . compile ProjectFortress/one_library_tests/../../Library/FortressLibrary  OK (time = 155124ms)
    OK (14 tests)

The walk test seen red first, on the size-conditions tree before the library's edit (`harness-one.sh $PWD/tmp/h0 ProjectFortress/tests/BinaryWordLinkWalk.fss`): 'BinaryWord is undefined.', 'Word is undefined.', `Tests run: 1,  Failures: 1`.

**Unchanged, to show what else moved.** `UnsignedTest`, `IntSemanticsRungI` and `NativeHelperShiftPowerWalk` pass under walk (in the run above). `library_tests/IntConversionsRungW` on the prelude: `OK (2 tests)`. The patch's compiled tests on the prelude, `NatArithBeyondRun`, `SizeConditionComparisonsCompiled`, `SizeConditionsCompiled`, `SizeLoaderConditionCompiled` and the nine `XXXSizeCondition*RefusedCompiled`: `OK (21 tests)` (`ONE_JVM=1 junit.sh patch ProjectFortress/compiler_tests ...`). The patch's walk tests that declare no `Word` pass: `SizeConditionComparisonsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionPowerRefusedWalk`. The six that declare their own `Word` (`SizeConditionsWalk` and the five `SizeCondition{Method,Numeral,Type,Coercion,Function}RefusedWalk`) are refused at name binding, 'Type name may refer to: Word, FortressLibrary.Word' (`harness-one.sh $PWD/tmp/h2 ...`: `Tests run: 20,  Failures: 7`, the seventh being `BinaryWordConcatSixtyFourRefusedWalk` before its key took today's message). `XXXConditionalExtensionTypeTestWalk`, which declares `object Word`, stays green, but now fails at name binding, not at the type test it records (R-774): its expected failure is masked.

**The count stage** (`explorations/coordinator/tools/checker-count/run.sh $PWD/tmp/count/words.txt $PWD/tmp/count/words`): `#total 0`, `#locations 0`, `#crash none`; 2m0.7s real beside the other worker's build (load about 5), so no timing claim. Variants, each restored after: without `excludes { String }`, `FortressLibrary 6`, `#total 3`, each 'Invalid overloading of || in API FortressLibrary' against `(Any, String)->String`, `(String, String)->String` and `(String, Any)->String`; with the api's `Word` declared without its value parameter, `#total 1`, 'Unmatched declarations: { (ObjectDecl Word ... due to different parameters, different parameters for object constructors) }'.

## The design's section 7.3: the size conditions on the words

1. **Walk makes the 1-bit word, and each number with its inherited members at its own width.** Yes, once the guard is in: `w0: BinaryWord[\0\] = 1` runs and reads back 1 and -1; `hz: Word[\4\] = zm1.lowHalf` on a `ZZ32` passes. Without the guard, walk stops making `ZZ64` (DR-1).
2. **Compiled, stamping `Word[\0\]` runs** (the twin makes it through the coercion). The numbers' classes carry the inherited members as forwarders: `javap -p -c -cp fortress.FortressLibrary.jar 'fortress.FortressLibrary$ZZ64'` shows `public fortress.FortressLibrary$Word?5? lowHalf()` calling `"fortress/FortressLibrary$BinaryWord?6?$DefaultTraitMethods".lowHalf` with `self` cast to the trait, and `public fortress.FortressLibrary$Word?7? ||?0(fortress.FortressLibrary$BinaryWord?6?)`: the method whose condition fails at 6 is emitted with the name `Word⟦7⟧` in its descriptor. Loading `ZZ64` does not make that class; the checker refuses every call that would.
3. **`lowHalf` on the 1-bit word is refused on both paths,** walk by its condition, compiled by the kind range of `Word[\0-1\]` (DR-2).
4. **`where { v < 2^(2^b) }` and `b <= 6` parse,** on both paths.
5. **256 at `BinaryWord[\3\]` is refused on both paths,** compiled with a less specific message than an object's coercion gives (DR-4).
6. **An inherited member's condition at a subtype's instance:** `x || x` on two `ZZ64` is refused on both paths (walk by the dispatcher, with the guard); on two `ZZ32` it gives a `Word[\6\]` on both paths.
7. **A functional method's condition:** item 6; walk's crash (DR-1) is this case.
8. **`BinaryWord[\7\]` and `Word[\7\]` are refused where used,** 'does not meet the where clause of ...: 7 <= 6.', on both paths, the leaf's only with its `extends` braced (Summary, point 4).

## The design's section 7.4: its other questions

1. **Size arithmetic in member types that a non-generic object inherits:** computed on both paths. `ZZ64`'s `lowHalf` answers `Word⟦5⟧` in its class, and the halving law holds down to the nibbles. No row: R-1337's case does not show.
2. **A value object extending an instantiation at a size,** `ZZ64` and `NN64` both extending `BinaryWord[\6\]`: walk loads it; the checker accepts it (count 0; the one library compiles), and dispatch tells `ZZ64`, `NN64` and `Word[\6\]` apart under `BinaryWord[\6\]` on both paths (the walk test's `kind`).
3. **`comprises` on the generic trait:** the api's `comprises { ... }` cannot be written while the numbers and the leaf are declared in the api (the checker's `TypeHierarchyChecker.scala:347-350`, five errors, one per extender). A listing of fixed-size objects beside the leaf, `trait Bw[\nat b\] comprises { L[\b\], A, B }` with `object A extends Bw[\5\]` (`programs/GenericNatComprises.fss`): walk runs it (PASS); the checker refuses it, 'Invalid comprises clause: A is included in the comprises clause of Bw / but A does not extend Bw[\b\].' (DR-3). So the probe's trait has no `comprises`, and is open. The trait form can be written all the same, so the fallback of section 10, item 4 (c), is not forced by the checker.
4. **The leaf at sizes:** made at 0, 2, 3, 4, 5 and 6; `=` and `SEQV` by the field (`zm1.word = nmax.word` is true, `zm1.word = z1.word` false); overloads on `Word[\5\]` and `Word[\6\]` choose by width on both paths (`programs/WordWidthOverloads.fss`; walk's R-416 concerns traits, and the leaf is an object).
5. **The trait's `||` beside `String`'s:** walk refuses the library at load without an exclusion, 'Overloading of ||(a:Any,b:FortressLibrary.String) ... and BinaryWord[\nat b\](uninstantiated)[\nat b\].||(self:BinaryWord[\b\],other:BinaryWord[\b\]) ... fails the Meet Rule'; the checker refuses three pairs (count stage variant above). `excludes { String }` settles both, as P-160 prescribes. The leaf's `=` raises nothing on either path.
6. **Slots typed by the trait** (`programs/WordTraitSlots.fss`, `javap` on its jar): a parameter and a field typed `BinaryWord[\6\]` are references of the trait's interface type (`viaTrait(fortress.FortressLibrary$BinaryWord?6?)`, field `\%f` of that type), read through `invokeinterface ... BinaryWord?6?.lowHalf`; `viaNumber(FZZ64)` calls `ZZ64.lowHalf` by `invokevirtual`. Today every number is a reference too, so a slot typed by the trait holds the same object as one typed `ZZ64`: no box is added. What the stand-in adds is an allocation: `self.word` in an inherited body makes a new `Word⟦6⟧` on each call (the constructor's arrow through a static field, `ZZ64.word?()`), which the row form's `word`, the identity on the slot, would remove. Nothing timed.
7. **The leaf's name:** a component's own `Word` does not shadow the library's, on either path (walk and the one library compiled refuse `SizeConditionsWalk.fss` alike). 17 tracked test files declare `Word` once rung Z's tests are in, 2 before (`compiler_tests/GenericTraitExcludesKindEnv.fss`, `tests/XXXConditionalExtensionTypeTestWalk.fss`); the compiled ones fail only once they are compiled on the one library (the gate's step 7 compiles `tests/` there; M1 and M2 move compiled tests onto it). Nine more declare `Byte`, which P-197's alias `Byte` would meet the same way.
8. **A numeral at a place typed `Word[\b\]`:** refused on both paths. The coercion on the trait converts into the trait only; the leaf would need its own.
9. **The count stage stays at 0.**
10. **The stand-in's constructor cannot be hidden:** the export check refuses an api object declared without its component's value parameters (count stage variant), and `Word[\3\](300)` runs on both paths with a payload outside the width. The row form has no such field.

## Defects, as draft rows

Each was shown by a run named here; none is in the ledger (`ledger-find` for 'fromIndex', 'getter condition', 'Type name may refer', 'unformed', and 'comprises generic' finds no such row). DR-1 and DR-2 are defects of the size-conditions patch, which is not landed: the base code stops earlier on a trait's size condition (R-1522).

- **DR-1** `| ? | under walk with the size-conditions patch, an object whose inherited functional method's size condition fails at its size stops the load: making `Six` for `opr \|\|(self, other: W[\b\]): ZZ32 where { b < 6 }` in `W[\nat b\]`, `object Six extends W[\6\]`, gives 'IllegalArgumentException: fromIndex(1) > toIndex(0)'; compiled it runs | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | explorations/compile-ladder/plan-43/probes/binary-word-link/programs/FunctionalMethodConditionUnformed.fss | the binary-word link probe | siblings: R-1523. The patch's `FunctionClosure.finishInitializing` gives an unformed member an empty parameter list, and `MethodClosure.adjustParameterList` (`interpreter/evaluator/values/MethodClosure.java:58`) removes `self`'s index from it. Shown on the size-conditions tree (`old-fortress.sh /home/user/fortress-sizeprobe ...`, exit 1); every walk program stops once `ZZ64` extends `BinaryWord[\6\]`. The probe's guard leaves an empty list alone; a call then fails as no overload matching, not by the condition. |`
- **DR-2** `| ? | the checker does not check a getter's size condition at a read: `G[\0\](1).top` for `getter top(): ZZ32 where { b > 0 }` in `value object G[\nat b\](p: ZZ32)` compiles and reads 1; walk refuses, 'Method top is not applicable: its where clause requires 0 > 0.' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | explorations/compile-ladder/plan-43/probes/binary-word-link/programs/GetterConditionValue.fss | the binary-word link probe | The size-conditions patch checks a method's condition at a call (`Functionals.checkApplicable`); a getter read takes the field path. Where the getter's type is ill-formed at the size, as `lowHalf(): W[\b-1\]` at 0, the read is refused by the kind range, at the getter's declaration, also inside the library's api (`GetterConditionAtZero.fss`; the word's `lowHalf`). Batch 42's rung C judges a getter read as the method call; recheck after C and Z land. |`
- **DR-3** `| ? | a generic trait's `comprises` clause that lists objects extending it at fixed sizes, `trait Bw[\nat b\] comprises { L[\b\], A, B }` with `object A extends Bw[\5\]`, is refused by the checker, 'A does not extend Bw[\b\]'; walk runs the program | CONTESTED | implementation gap (checker) | `basic/traits.tex`, "Trait Declarations" | explorations/compile-ladder/plan-43/probes/binary-word-link/programs/GenericNatComprises.fss | the binary-word link probe | Unsettled: no rule says whether such a listing is valid. Read by values (the decision that a comprises clause speaks of values), every value of `Bw[\5\]` is an `L[\5\]` or an `A`. The check is `TypeHierarchyChecker.scala:359-377`, which compares each listed type's supertypes with `Bw[\b\]` at the trait's own parameter. It decides whether the binary-word trait can be sealed (the link design's section 10, item 4). |`
- **DR-4** `| ? | compiled, a numeral beyond a generic trait's numeral coercion is refused without the coercion's message: `w: BinaryWord[\3\] = 256` gives 'Right-hand side has type NaturalNumeral[\3,10,256\], but declared type is BinaryWord[\3\].', where an object's coercion gives 'The numeral 256 does not meet the where clause of the coercion to ...' | NEGATIVE-BOUNDED | implementation gap (checker) | `basic/conversions-coercions.tex`, "Coercion Invocations" | ProjectFortress/one_library_tests/BinaryWordNumeralBeyondRefused.fss | the binary-word link probe | In the probe's patch, not landed. The refusal is right; only its message differs. Not traced: the coercion is declared on a trait, the size-conditions patch's tests declared theirs on objects. |`
- **DR-5** `| ? | compiled, a use of the library's `Word[\7\]` is refused with the span of the library's api, 'Library/FortressLibrary.fsi:12:5-536:16: Ill-formed type: Word[\7\]', not the program's line | NEGATIVE-BOUNDED | implementation gap (checker) | silent | ProjectFortress/one_library_tests/BinaryWordLeafSevenRefused.fss | the binary-word link probe | In the probe's patch, not landed. The program's `w7 = Word[\7\](0)` is line 5; a program's own type at the same use is refused at the program's line (`RunTypeCondition`, size-conditions tree). Not traced. |`

Not rows: walk's refusal of a program's own `Word` (the rule that F-278 states for every library type name, now on the one library compiled too); the stand-in's constructor (a property of the stand-in, which the row form removes); the unbraced `extends ... where` (the grammar gives the clause to the entry; neither path builds a size condition on an entry, F-255, R-774).

Before adding DR-1 and DR-2, run their programs on the tree that holds the landed size-conditions rung: the defects belong to the patch, and rung Z or C may change them.

## The rungs, and batch 42

| rung | what it holds | needs | size |
|---|---|---|---|
| Z's guard | DR-1's fix in walk and its test `SizeConditionFunctionalMethodUnformedWalk` (one line in the probe; a fix that keeps the condition's message at a call is perhaps 10 to 30 lines in `FunctionClosure`) | Z (run 1); in Z itself, or a rung of run 2 | 0.25 |
| the getter's condition | DR-2 in the checker | C and Z (run 1); first a recheck on their landed tree | 0 to 0.5 |
| **the word rung** | the trait, the leaf, eight types extending their words (the four here, and `ZZ8`, `NN8` at `BinaryWord[\3\]`, `ZZ16`, `NN16` at `[\4\]`, with four more readings on the leaf), `excludes { String }`, the tests above, the specification's text (the design's section 4), the 17 programs' own `Word` renamed if the leaf keeps its name, and `XXXConditionalExtensionTypeTestWalk`'s masked failure restored | Z with the guard; I for the eight-type form; the curator's answers below | 1 to 1.5 |
| the names | deleting `narrow`, `widen`, `signed`, `unsigned`, `big`, callers respelled | item 677, deferred until batch 42 lands | as the design's section 9 |
| the row form | the leaf on its row family, natives through the template | C1's table, P-196's weighing | after the batch |

**Could the word rung join a later run of climb batch 42?** Its record places it last, on Z (run 1) and I (run 3) (`explorations/coordinator/CLIMB-BATCH-42.md`, section 5, "The later runs, planned"). What the probe adds:

- *Not run 2.* B (run 2) adds operators to each integer type's declaration, and S edits `FortressLibrary`; the word rung edits the same integer declarations (their `extends` and getters), and "in a run no two rungs edit one declaration".
- *Not run 3.* I edits the same declarations, and the word rung's eight-type form builds on I.
- *Run 4 is the earliest,* on run 3's landed tree, if Z has taken the guard (else the word rung carries it, beside Z's landed walk code) and the curator has answered the leaf's name. Its other questions have defaults that the probe built (section 10, below). A four-type form could go in run 2 or 3 only if it took a declaration no other rung of that run edits, which the integer types are not; it would also leave the small types for another rung.
- *Its test files:* it renames rung Z's tests that declare `Word`, so it goes in a run after Z's landing, as run 4 is.

## The design's section 10: what the probe showed on each decision

The probe built each default and decides none.

1. **The faces question** (`narrow`, `widen`, `signed`, `unsigned`, `big`). Nothing deleted. The respellings are exact at every value asserted, on both paths: `y.lowHalf.asZZ32 = narrow(y)` at 4294967301, 2147483648, -2147483649 and -1; `n.lowHalf.asNN32 = narrow(n)` at 2^64-1, 2^63 and 2^32; `x.asNN64.lowHalf.asNN32 = x` for the team's three `UnsignedTest` values; `x.word.as… = x.bitsAs…` at the four types' edges. So option (a)'s respelling of `narrow` and `bitsAs…` needs no new operation. The low byte of a `ZZ32` as an 8-bit number cannot be written until I lands; the probe reads it at 32 bits (`b56.lowHalf.lowHalf.asNN32 = 200`, `.asZZ32 = -56`). `RR64`'s `asRR32` is not built. The question stays deferred with item 677.
2. **Readings and `=` on the leaf.** Built on the leaf. One name means the reading on the leaf and the value on the number, chosen statically by the receiver's type, on both paths: `n31.word.asZZ64 = -2147483648` while `n31.asZZ64 = 2147483648`. `zm1.word = nmax.word` is true and `lm1 = umax` false on both paths. Option (b) was not built.
3. **`word` or `bits`.** Built `word`, a dotted getter: no library name collides and no program variable is refused. Nothing in the runs prefers either name.
4. **The boxing of a slot typed by the trait.** The trait form can be written and checked, so (c), the value-object fallback, is not forced. Today's code generator holds such a slot as a reference of the trait's interface, as it holds every number, so the word rung adds no box; the cost of (b) appears only with C1's table. Option (a) needs the trait sealed by a `comprises` clause, and the probe found no way to write one: the api's ellipsis is refused with the extenders in the api, and a listing of the fixed-size numbers is refused by the checker (DR-3). (a) waits on DR-3's question, or on another way to seal the trait.
5. **The static coercion's range.** Built as the prose's `v < 2^(2^b)`: 255 at `BinaryWord[\3\]` and 1 at `BinaryWord[\0\]` taken, 256 refused, on both paths.
6. **The signed half.** Built left out: `w: BinaryWord[\3\] = -1` is refused on both paths, and a negative constant reaches a word as a signed integer (`bw: BinaryWord[\6\] = lm1` runs). (b) needs no new mechanism in the runs, but P-174 rules it out as it stands; (c) needs a `-` on the leaf.
7. **The bound.** Built as the numeral: `b <= 6` and `b < 6` parse and are checked on both paths, `BinaryWord[\7\]` and `Word[\7\]` refused, the leaf's restated bound once its `extends` is braced. Nothing tried for (b).
8. **The numbers' operators over the word's.** Not built. `signedLT` and `unsignedLT` agree with `<` at `ZZ32` -1 and 0 on both paths; the probe adds no evidence for or against (b).

## Decisions

Taken in the probe, each the design's own or forced by a run:

- **`excludes { String }` on the trait**, forced by the Meet Rule on both paths (section 7.4, question 5). Alternative: a `comprises` clause from which the exclusion follows, which no form allows (DR-3).
- **No `comprises` on the trait** in api or component, forced by the checker (section 7.4, question 3). Alternative: the api's `comprises { ... }` with the extenders out of the api, which the numbers cannot be.
- **`abstract getter word()` in the api**, by the export check ('Abstract method word ... is not declared in the API'; `library.md`'s rule).
- **The leaf's `extends` braced**, so that its `where` clause is its own (Summary, point 4).
- **The trait's bodies read `self.word.asNN64`;** the leaf declares only `word`, the readings and `=`. Alternative: the leaf redeclaring each member over its payload, which the design's section 8, item 1, already rejects.
- **The walk guard** in the probe, so that the words load under walk; the proper fix is rung Z's.
- **Three refusal tests assert today's messages** (`XXXBinaryWordLowHalfZeroRefused`, `XXXBinaryWordNumeralBeyondRefused`, `BinaryWordConcatSixtyFourRefusedWalk`), each departure with its draft row, so that the probe's tests are green on its tree.

Not taken (for the curator):

1. **The leaf's name.** `Word` is refused beside any program's own `Word`, on both paths. Options: (a) keep `Word` and rename the 17 programs' own types in the word rung; (b) name the leaf otherwise (a name no program declares), leaving the reading's name. No entry rules out either; the fourth Fable 5 reading names it `Word`.
2. **DR-3: can a generic trait's `comprises` list an object that extends it at one size?** Walk says yes, the checker no. It decides whether section 10, item 4 (a) can be built for `BinaryWord`.
3. **Where DR-1's fix goes:** into rung Z before it lands, or into the word rung.

## For FACTS

- **The checker refuses a type in an api that extends a trait whose api `comprises` clause is `{ ... }`:** 'Invalid comprises clause: a trait with a comprises ..., such as T, should not be extended.' (`TypeHierarchyChecker.scala:347-350`). Limits: only where the extender is declared in an api; QQ's `Ratio` is declared in the component only. Matters to anyone adding a sealed library trait whose leaves the api names. Evidence: the one library's compile with `BinaryWord`'s api ellipsis, five errors (this report, "Summary", point 3). Read in the code and shown by one run.
- **A single `extends` entry written without braces takes the declaration's following `where` clause as its own:** `value object L[\nat b\](p: ZZ32) extends T[\b\] where { b <= 6 }` makes `L[\7\]` on both paths; with `extends { T[\b\] }` both refuse it. Limits: shown for a size condition; F-255 and R-774 give what each path then does with the entry's clause. Evidence: `programs/UnbracedExtendsWhere.fss` (walk and compiled print 'made L[7] with 0'). Section "Summary", point 4.
- **Under the one library, the compiled path too refuses a program's own top-level type named like a `FortressLibrary` type:** 'Type name may refer to: Word, FortressLibrary.Word' (F-278 states it for walk). Evidence: `SizeConditionsWalk.fss` compiled with `FORTRESS_LIBRARY=one` on the probe's tree. Section 7.4, question 7.

## Commands

- `git apply --check -R binary-word-link.patch` in the probe's tree checks the patch against it; `git diff HEAD -- . ':!ProjectFortress/src/com/sun/fortress/parser/Fortress.java' ':!ProjectFortress/src/com/sun/fortress/parser/templateparser/TemplateParser.java' ':!tmp'`, after `git add -N` of the new tests, writes it.
- `javap -p -c -cp default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar 'fortress.FortressLibrary$ZZ64'` reads a number's inherited members; the trait's stamped names print with `?` for the brackets.

## Rules for the skills

- In a declaration with its own `where` clause, brace a single `extends` entry, `extends { T }`, or the clause becomes the entry's (FACTS item 2).
- A new type in `FortressLibrary` breaks every program that declares a type of its name, on walk and on the one library: grep the tests before naming one (section 7.4, question 7).
- After restoring a library file with a plain `cp`, its new date makes the next one-library link compile the library again: the probe's last link took 317 s, against 33 to 38 s before the restore (inferred from the dates; no run isolates it). Restore with `cp -p`.

## How to resume

The tree is `/home/user/fortress-wordprobe`, kept: its HEAD is a local commit of `size-conditions.patch` over `059a990bb5` (not pushed), and its working tree holds `binary-word-link.patch`, built, with the one library compiled in `default_repository/caches-one`. From a fresh tree: seed from `/home/user/fortress-base42`, `git apply` `size-conditions.patch`, then `binary-word-link.patch`, `ant compileAll`, the library order, `OneLibraryComponents.test` with `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh`, then the runs above. `walkprogs.sh` and `compprogs.sh` run `programs/` once copied into the tree's `tmp/progs`.
