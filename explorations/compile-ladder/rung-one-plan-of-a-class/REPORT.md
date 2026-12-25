<!-- Climb batch 46, rung M: one plan decides from the checker's index which methods the class of a trait or an object holds, in place of seven passes of the code generator. The patch as applied, the failing and the passing runs, a mend that the patch lacked (a conditional parent's overload, inherited), what the classes of both libraries gained and lost, the team's methods that go and where their ideas live, and the programs of the interpreter's suite that now pass compiled. -->

# Rung M: one plan of a class's methods

The design, its decisions and its proof are the probe's: `explorations/perf-probes/class-plan/REPORT.md`, below "the probe's report". The mends of the patch that it does not have are in `explorations/compile-ladder/plan-46/before-the-launch.md`. This report says what was applied, what I ran, and what I changed.

## 1. What was wrong, and what stands now

Seven passes of `CodeGen.java` decided one after another which methods a class holds, each added where a program had met a gap of the others. A shape that none had thought of ran a wrong body in silence, died at its call, did not load, or stopped the compiler. `compiler/codegen/ClassPlan.java` now lists, for one type, each slot of its class, a name and a descriptor, and what stands there. It reads the checker's index and nothing that a pass wrote. `CodeGen.writePlanned` writes it, and the passes are gone.

The way is the team's. `Papers/Dispatch/body.tex` plans a class in three steps: "Copy Inherited Methods and Assign Unique Integers" (`:1762`), "Rewrite Overloaded Dotted Methods" (`:2006`) and "Linking and Final Assembly" (`:2090`). Their `dumpMethodChaining` and `dumpOverloadedMethodChaining` were two halves of it.

The rule is `Specification/basic/traits.tex:584-592`:

> A trait declaration *inherits* method declarations from the declarations of its immediate supertraits except those method declarations that are *overridden* […] or whose parameter type (not including the type of the self parameter) is equal to the parameter type of a method declaration that occurs in the trait declaration. A trait declaration *provides* the method declarations that it declares or inherits.

Which of the provided ones a call runs is `Specification/basic/overloading.tex:317-319`: "we choose an arbitrary declaration among the declarations such that no other applicable declaration is more specific than them".

## 2. The patch as applied

- `e4fb44ee0d`: `1-tests.patch` of commit `82d0ed8fd2`, 128 files, unchanged.
- `ab0dba1ef2`: `2-code.patch`, 13 files, unchanged. After it, `git diff 82d0ed8fd2` printed nothing.
- `420888f3ee`: my changes of the patch, 7 files. Each of the later patches of the stack (A, R, S, F, C) still applies on it with `git apply`, one after another.

**What I changed:**

1. *A mend* (section 4): `ClassPlan.underItsConditions` with its small helper `where`, `CodeGen.amongMembers`, the two lines of `OverloadSet.ForTraitOrObject` that make a `MemberOracle`, and the test `ConditionalParentOverloadInherited`.
2. *The comparison* (section 4): `ClassPlanComparison.effect`, four lines.
3. *Two leftovers of the passes*: `fortress.debug.overloaded.methods` goes from `ProjectProperties.OTHER_SWITCHES`, since the patch takes away its one reader and its line in `default_repository/configuration`. The comment at `CodeGen`'s abstract method named `dumpSigs`, and names `writeInterface` now.
4. *Step 7's list* gets twelve programs (section 6).

## 3. The failing run and the passing run

**On the base build's code** (climb batch 45), through `old-fortress.sh … junit`, the 51 changed or new `.test` files of `compiler_tests/`: `Tests run: 83, Failures: 37`. The four of `one_library_tests/`: `Tests run: 6, Failures: 6`. One line for each kind of failure:

    ComprisesWhereDottedOverload            FAIL:  y =/= x; an argument of the type itself
    DispatchOfFirstSupertrait               FAIL:  Wide =/= Below; a citrus fruit, the object's plain one
    GenericMethodInsideAnother              FAIL:  any =/= a box; inherited, a box
    LaterSupertraitConditionalParent        FAIL:  Par.same =/= Seq.same; through the conditional parent
    MethodBoundNarrowedBySubtrait           FAIL:  narrow =/= wide; at String, the subtrait first
    UnexportedMethodsOfSubtrait             FAIL:  narrow, wide, narrow =/= narrow, narrow, narrow; listed first, a string
    ResultNarrowedToStaticParameter, MethodBoundWidenedBySubtrait, FunctionalNarrowedOfImported,
      GenericMethodNarrowedSameParameterName, UnexportedTraitMethods, UnexportedMethodAtTuple     AbstractMethodError
    GenericMethodBesideImported, InheritedOverloadedGenericMethods, …Imported                     NoClassDefFoundError
    InheritedGenericBesidePlainMethod, InheritedGenericTwoStaticParameters                        IndexOutOfBoundsException
    MethodsMeetAtInstance, MethodChainMeetsAtInstance, XXXFunctionalMethodChainMeetsAtInstance    ClassFormatError: Duplicate method name
    FunctionalMethodAtSwappedInstance                                                             StackOverflowError
    OverrideGenericMethodCompiled, OverridePlainByGenericCompiled          Can't compile an override of or by a method with static parameters of its own yet
    OverrideAtInstanceCompiled, OverrideOverStaticParameterCompiled        Can't compile an override in a trait or object with static parameters, …
    GenericFunctionalMethodBesidePlain                                     ClassCastException: FunctionalMethod cannot be cast to Method
    OneLibraryVarargsMethodOverloaded (compile, link, run)                 OptionUnwrapException
    the three XXXOneLibrary…Varargs… tests                                 did not satisfy compile_exception_contains

What passes there, and why:

- `GenericMethodBoundsInOneType`: it guards what an earlier form of the plan had lost, and the landed code is right. `GenericMethodInsideAnother` was announced as such a guard too, but fails there: the landed code is right for one object's own two, and wrong for inherited ones.
- Six of the seven new expected failures: they hold defects that the landed code has too.
- The link halves of programs that die only as they run.

**On this tree,** at `420888f3ee`, after `ant compileAll` and both libraries:

    compiler_tests, the 51 files, with ConditionalParentOverloadInherited and 16 more tests of conditional extension   OK (103 tests)
    one_library_tests, the 4 files                                                                                    OK (6 tests)
    tests/XXXUnexportedMethodName under walk, at ab0dba1ef2                                                            OK (1 test)

No later edit is code: walk was not run again, since `420888f3ee` changes nothing that walk runs.

## 4. A mend: a conditional parent's method and its overload, both inherited

R-1740's note says of a second shape, "With `same(o: Object)` in the parent the call overflows the stack". The patch's test for the row has the parent's method at the same parameter type alone, so I ran the other one:

    trait Par[\T\]                      same(o: Object): String = "Par"
    trait Seq[\E\] extends { Par[\Seq[\E\]\] where { E extends Shape } }     same(o: Seq[\E\]): String = "Seq"
    object Later[\E\]() extends { Named, Seq[\E\] }

A call of `same` through `Par` on a `Later` died, `StackOverflowError`, with the patch as on the base. Walk runs it.

**The cause.** The plan of `Later` was right: a dispatch, `Seq`'s before `Par`'s. The dispatch that was written had them the other way round, and its first arm called the dispatch itself. `OverloadSet` orders the arms by an oracle to which a declaration is more specific only where its type extends the other's, and inside `Later` nothing said that `Seq[\E\]` extends `Par[\Seq[\E\]\]`. Then neither is the more specific one, and the set has no principal member whose body it would call by its own name.

**The mend.** `ClassPlan` knew the conditions already, one list for each supertype. `underItsConditions` joins them into one analyzer, and the type's dispatches compare by it. Where no conditional parent is above a type, it is the analyzer that was there. Both libraries' classes are the same with it, method by method: `SameMethods`, `classes 4132, methods and fields 31867, differences 0`.

**The test,** `compiler_tests/ConditionalParentOverloadInherited`: a dotted, a functional and a generic method, on objects that list the trait later or first, at an instance, and two traits below. Its run was red on `ab0dba1ef2`'s code and is red on the base build's, `java.lang.StackOverflowError`, and passes at `420888f3ee`.

**Why the comparison had not seen it.** `ClassPlanComparison.effect` answered a call that a method makes of its own slot by what the plan says of that slot. So an arm that calls its own dispatch counted as `WORDS`, "another way to write the same call". It is reported as `OTHER` now, "itself without end". The probe's runs over the suites had counted `WORDS 2`, and nobody had looked at them. I did not look which two they were. Over the suites as they are now there is none:

    compare.sh suites   programs 1567, not compiled 716; programs 440, not compiled 35; types 2703, slots 28313; without effect: (none); NEW: 5
    compare.sh rows     NEW: 0

The five are known: three of `GenericMethodBoundsBesideInherited` and the two of `XXXVoidVarFieldCompiled`, as in `before-the-launch.md`, "The 17 differences of the plans over the suites". Its other twelve are of R's test, which is not in this tree. I ran the comparison, though "Checks left" names none, because I had changed the comparison and the order of the arms.

## 5. Points to report

**1. A method that a class lost or gained and that is in no group of the report's table.** None. The probe's table was made before the mends, so I made it again: `evidence/SameMethods.java` of the probe over the classes of both libraries, the base build's against this tree's, 4,132 classes.

| | the probe | here | |
|---|---|---|---|
| added | 21 | 27 | the 21 by name, and six `apply` of closures in `RangeInternals` (below) |
| gone from the interfaces | 184 | 185 | each stands with code in the interface beside it, but for three (below) |
| gone from the classes, with four table fields | 765 | 764 | |
| other flags | 320 | 320 | |
| interfaces of unexported methods | 40 | 40 | |

- *The six closures* are lost and gained as one: each answers a typecase inside `FORWARD_CMP` (`Library/RangeInternals.fss:747` and five more), and the union type in its descriptor was the raw one of the arms' types, `java.lang.Object` among them, and is their join now. That is J's typecase of the right type, and not this rung's.
- *Three interface methods stand nowhere beside:* `region` at the two or three elements of a tuple, of `Array2`, `Array3` and `Matrix`. The probe's table says of these that "each stands, with code, in the interface beside it". They come from `Indexed`'s interface instead, which the class loader writes at the tuple with both forms (`Instantiater.callAtTuple`). A program of this shape runs: a library's `trait Pairs extends Holder[\(ZZ32, ZZ32)\]` calls `p.one(1, 2)` and `p.one((1, 2))` of an unexported `one(x: T)`, on an object of another component, and so for a generic trait and for one at `(T, ZZ32)`.

*Since the skeptic's `873790aa55`* 103 methods more are gone from the classes beside the traits' interfaces, and 129 more stand in objects: the slots of the methods that no api declares, which the interface beside each trait's gives by default. `SKEPTIC.md`, "F4".

**2. A program that is refused anew.** Three more shapes stopped with this patch where they ran or compiled before, by a fault of it, and run again since the skeptic's `6b17633265` and `a9d4522786` (`SKEPTIC.md`, "F1" and "F2"). Two shapes stay refused, both against the one library, each with 'Can't compile a varargs method beside another of its name with as many parameters yet, where some arguments can fit both.':

- an object's generic `m[\T\](x: T)` beside its varargs `m(xs: ZZ32...)` (R-1792). It compiled, and a call that ran the generic one died as its class loaded, `VerifyError`. A call that ran the varargs one answered right, and such a program is refused now;
- an object's own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)` (R-1724). It compiled, and its class failed verification.

In the other direction `compare.sh suites` has no program of the suites that compiled before and does not now, beyond the tests of these two rows; the probe compared the two lists, and I did not again.

**3. The team's methods that go, and where each idea lives.** The probe's report, "How far the switch is", has the list, and I checked it against the team's last commit, `a874948ac`: of the methods that left `CodeGen.java`, these five are the team's, and the rest the revival's.

| gone | its idea | where it lives |
|---|---|---|
| `dumpMethodChaining`, `generateForwardingFor` | a class inherits its first supertrait's class and forwards the rest | `ClassPlan.classEntries`, `Entry.inherited`, the kinds `FORWARD` and `BRIDGE` |
| `dumpOverloadedMethodChaining` | an own declaration shadows an inherited one, narrows it, or stands beside it | `ClassPlan.answer`: `Answer.top` and `Answer.below` |
| `partitionByMethodArgCount` | a dispatch among declarations with as many parameters | `CodeGen.dispatched` |
| `dumpTraitMethodSigs` | the interface's abstract methods | `ClassPlan.interfaceEntries`, the kind `ABSTRACT` |

With them go the property `fortress.debug.overloaded.methods` and its printer `TTWtoString`; `compare.sh WORK PROGRAM` prints more than they did.

*Kept, though nothing calls them now* (P-210): `FnNameInfo.getTrait_static_params`, which the probe names, and four more that it does not. `STypesUtil.declToTraitTypeEnhanced` with `staticParamsToArgsEnhanced` makes a declaration's type that carries its static parameters. Its idea lives in `declToTraitType` with the plan's analyzer. `StaticTypeReplacer.replaceInEverything` replaces static parameters also inside a type that has parameters of its own, and `OverloadingOracle.getNoSelfDomainType` gives a declaration's parameters without self. The plan asks `replaceIn` and `STypesUtil.paramsWithoutSelfApart`.

## 6. What else was run

**The rows' other shapes.** A row closes with its test, but its notes can name more. So I ran the shapes that the notes of the closing rows name and no test holds:

- R-1675, a functional method across components: `m(self, x: T)` in a trait `Q[\T\]` or an object below another component's `m(self, x: Object)`, called from both components. Right, as under walk.
- R-1740: section 4.
- R-1106 and R-1230: `tests/disp1.fss` and `tests/OverrideKeepsOtherOverloadsWalk.fss` compile and run on the one library.

**Programs of the interpreter's suite that this change makes pass.** The probe and the gate before the launch ran every *listed* program of the gate's step 7. A rung adds the ones that its change makes pass. So I ran the 612 of `tests/` that are not on the list, `suite-compiled/run.sh` against the one library: 62 pass. I ran twenty of these, by their constructs, on the base build's code. Twelve fail there by a message of a row that closes here, and join the list, `explorations/compile-ladder/gate/suite-compiled.tsv`:

| closed by | programs |
|---|---|
| R-724 | `FunctionalMethodStaticArgsWalk`, `GenericFunctionalMethodBesidePlainWalk`, `GenericFunctionalMethodsExcludingWalk`, `InheritedGenericFunctionalMethodBesidePlain`, `XXXGenericFunctionalMethodsNestedWalk` |
| R-1354 | `LibraryOverloadFamilies`, `MethodStaticArgOverloadedReceiver` |
| R-1106 | `OverrideConditionalExtensionWalk`, `OverrideGenericInstanceEqualTypesWalk`, `disp1` |
| R-1230 | `OverrideKeepsOtherOverloadsWalk`, `XXXTraitGenericOverrideWalk` |

The two `XXX` programs fail under walk, and the list holds such programs. `GenericBoundsMeetWalk` and `GenericFBoundsMeetWalk` pass here and die on the base too, 'Unable to read serialized data', but at a top-level function's name, so by a piece beneath this one: not added.

**Searched for the gated programs that hold a changed construct:** the section names the search as made, `compare.sh suites` over every program of the suites, and I ran it again after my mend. Not run: whole suites, the count and the distance, since `420888f3ee` changes no line of the checker, and the byte oracle.

## 7. Decisions

1. *Mend R-1740's second shape, and not narrow the row.* The other way was to leave the row open for it. The program is valid, walk runs it, the cause lies in the class's dispatch, and the plan had the answer.
2. *One analyzer with all conditions, for the order alone.* Other ways: to hand each dispatch the plan's own order, which would take the choice of the principal member out of `OverloadSet` too, a change of the design; or to add the conditions to `STypesUtil.analyzerInside`, which every method's body reads as well. With all conditions at once, a declaration can only become comparable that was not: two that the conditions make equal are compared at an instance where both hold.
3. *Through a field of `CodeGen`, and not through the factory's constructor,* since rung F inserts a line beside the factory, and the two patches would meet.
4. *The two leftovers go in this rung,* since the patch made them so.
5. *Walk's refusal of two methods that meet at an instance* gets a row with the compiled test as its reproducer, as the section says, and no expected failure in `tests/`.

## 8. Sentences of the specification made false

One, which the probe's report does not have: `Specification/fortress/preamble.tex:86-87`, in the list of what is not yet supported, "some modifiers (`\KWD{override}` in compiled code where a static parameter is involved, `\KWD{io}`, `\KWD{atomic}` on a function, ...)". What the code generator still refuses is an override of or by a varargs method, where the two do not have the same varargs parameter (`CodeGen.checkOverrideCompilable`; R-1725). So: "`\KWD{override}` in compiled code where only one of the two methods has a varargs parameter".

## 9. Defects

Each has its row or a draft in `record.md`:

- R-1695 (narrower), R-1086, R-1724, R-1792 (each with a new claim), and notes on R-1257, R-1264 and R-1389.
- New and open: a hidden method replaced by another component's (NEW-M-1), a varargs method with fewer parameters (NEW-M-2), walk's refusal at an instance (NEW-M-3), and three of the four expected failures (NEW-M-6, NEW-M-7, NEW-M-9). The fourth, NEW-M-8, is mended by the skeptic, who found NEW-M-10 to NEW-M-17.
- New and closed at once: NEW-M-4 and NEW-M-5.
- `evidence/WhereBoundRepeated.fss`: where an object declares its trait's generic method again with a narrower `where` bound, both paths run the object's for each argument, in silence. R-1389 has it.
- Draft 1 of the probe's report needs no row: `GenericMethodNarrowedSameParameterName` holds it.

## 10. Commands

- `old-fortress.sh <base> <caches> junit <absolute .test files>` runs a rung's tests, and their run halves, on the base's code in one JVM; `FORTRESS_LIBRARY=one` before it for `one_library_tests/`.
- `suite-compiled/run.sh <list> - <work> <out>` with a list of one's own tries any programs of `tests/` on the compiled path: 612 took 243 s to compile and some ten minutes to run.
- To run `compare.sh suites` or `rows` without its `libraries` first, copy the tree's `default_repository/caches` and `caches-one` to `WORK/caches-prelude` and `WORK/caches-one`.

## 11. For the skill writer

`compiler.md` says these things that are false now: in "What each path has of its own", the three cases in which a call can run the less specific inherited body (R-1464); in "What the compiled path cannot compile yet", the varargs method that stops with `OptionUnwrapException` (it is refused with a message where some arguments fit both, and runs where none do), and the refusals of `override` where static parameters are involved. `revival-changes.md`, "`override` widens", points to these refusals. The probe's rules, "Rules for the skills" in its report, still stand, with one more: a `WORDS` or `AGAIN` line of `compare.sh` is to be looked at once, since a counted line hid a call without end.
