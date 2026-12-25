# Rung N of climb batch 45: one reader and one writer for the compiled names

Base `4b11603bae`. The change is the names probe's: `explorations/perf-probes/names/REPORT.md`, section 3 for what each patch does, section 8 for every place that writes or reads a name. This report says what landed, what differs from the patches and what ran on this code.

## 1. What was wrong, and what changed

The name of a compiled class holds its static arguments as text, `C$Maybe⟦T⟧`. Some twenty places of the code generator, the class loader and the run-time type descriptors took that text apart or put it together, each with its own loop over brackets and commas. Now `runtimeSystem/CompiledName.java` does both: `read` and `ofClass` take a name apart into its stem, static arguments and rest, `kind()` says what it names, and `text`, `spell` and `spellAtOperators` write it. `Naming` has one walker of a descriptor (`DescriptorTranslation`, `descriptorTypes`) in place of four. The spelling is the team's, as before (`Papers/Implementation/TypeMapping.tex`).

| Commit | What |
|---|---|
| `990e7bce45` | patch 1: `CompiledName`, its unit test, and the readers and writers that ask it; 17 files, +902 −1,391 |
| `7a253923e7` | patch 2: ten places in `CodeGen`, `OverloadSet`, `VarCodeGen` |
| `9a79ebe08e` | patch 3: R-1630, R-1636, the probe's D-3, with their three tests |
| `cfda1b526a` | patch 4: `tools/link-check/LinkCheck.java` reads names through `CompiledName` |
| `6d5963a1da` | three expected failures, for the rows `NEW-N-1` to `NEW-N-3` |
| `0ab40040f1` | the additions to the patches, below |
| `c65e790d0d`, `362ea7939a`, `e7165045bc` and the commit after them | the skeptic's repairs: section 9 |

**The three defects that patch 3 repairs:**

- **R-1630.** The class loader put the static argument in the place of any method's name that equals a static parameter's name. `MethodInstantiater` now rewrites a called method's name through the opr parameters alone, as `Instantiater.visitMethod` does for a declared one. This covers a getter, a setter and a method alike.
- **R-1636.** `Naming.genericFunctionPkgClass` escapes a slash in the name of a generic operator, which parted a package from the rest of the class's name. So a call of the library's own `BIG //` with a written static argument runs too: `BIG //[\ZZ32\](seq(0#2))`, compiled against the one library, died on the base with 'Illegal class name "fortress/FortressLibrary⚙$BIG //...' and prints its two lines here.
- **D-3.** The type descriptor of an object with opr parameters only holds a class constant, which the loader copied without the operator. `MethodInstantiater.visitLdcInsn` puts it in. The descriptor of an object that has a type or a size beside the operator asked for its class by a string constant, with the same fault, which the skeptic repaired (section 9).

**What differs from the patches.** All four applied as they stand, no hunk by hand. Added in `0ab40040f1`:

- `FieldNamedAsStaticParameter` also asserts a method `k` beside a size `k`. No test held a method.
- `CompiledName.java` lost the copyright header that the probe had given it. Such a header marks a file that the team made (`fortress-repo`, `records.md`), and the revival's new classes, as `Flatten.java`, have none.
- `VarCodeGen.java` lost an import that patch 2 left without a use.

`javap -c` of `CompiledName` is the same before and after these two edits, and of the 4,300 class files of the build only the classes of these two sources differ, in their line numbers. So the byte oracle of section 4, which ran before `0ab40040f1`, stands for it.

## 2. The specification

- **R-1630:** a name "immediately after the `.' of a dotted field access or dotted method invocation" is "the name of the field or dotted method provided by the static type of the receiver expression" (`Specification/basic/declarations.tex:420-423`). A static parameter of the code around it does not enter.
- **R-1636:** `///` is an operator: "\UnicodeOp{U+2AFB}{TRIPLE SOLIDUS BINARY RELATION}{}{\texttt{///}}" (`Specification/appendices/operators.tex:184`), and "Fortress allows most Unicode characters that are specified to be mathematical operators to be used as operators in Fortress expressions, as well as these characters", `/` among them (`Specification/basic/operators/operator-app.tex:19-24`).
- **D-3:** "the most specific applicable declaration is chosen" (`Specification/basic/overloading.tex:25`). A box at `Op[\+\]` with an `Op[\-\]` fits no instance of `pick[\T extends Object\](b: Box[\T\], x: T)`.

How a compiled class is named, the specification does not say: `grep -rniE "mangl|class file|bytecode" Specification/basic Specification/advanced` finds nothing on it.

The change makes no sentence of the specification false.

## 3. The tests, failing and passing

The command of the first two runs:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/compiler_tests FieldNamedAsStaticParameter.test GenericOperatorSlashLink.test GenericOperatorSlash.test OprInstancesApart.test

**On the base's build**, with patch 3's test files alone in the tree:

    Expected failure: FieldNamedAsStaticParameter's run dies with NoSuchMethodError on Sized.3(), GenericOperatorSlash's run with ClassFormatError 'Illegal class name', OprInstancesApart's run prints REACHED and dies with ClassCastException Box[Op[+]] to Box[Op[ODOT]]; the four links pass

    java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 FieldNamedAsStaticParameter$Sized.3()'
    java.lang.ClassFormatError: Illegal class name "GenericOperatorSlash?$///\=?com\|sun\|...
    REACHED
    java.lang.ClassCastException: class OprInstancesApart$\=Box?OprInstancesApart\%Op?+?? cannot be cast to class OprInstancesApart$\=Box?OprInstancesApart\%Op?ODOT??
    Tests run: 7,  Failures: 3,  Errors: 0

**With the patches:** `OK (7 tests)`. On the last code, `0ab40040f1`, the same four files with the five files of the expected failures of section 8: `OK (12 tests)`, at four threads as the harness runs them. The three programs also print PASS at one thread, run directly.

**The added assertion**, on the old code (`old-fortress.sh <base build> <caches> junit .../FieldNamedAsStaticParameter.test`), then here:

    Expected failure: on the old code, the run of FieldNamedAsStaticParameter dies with NoSuchMethodError on Teller.3(FZZ32), the link passes
    java.lang.NoSuchMethodError: '...FZZ32 FieldNamedAsStaticParameter$Teller.3(com.sun.fortress.compiler.runtimeValues.FZZ32)'
    Tests run: 2,  Failures: 1,  Errors: 0

    OK (2 tests)

`XXXGenericOperatorSlash` is promoted to `GenericOperatorSlash`; `GenericOperatorSlashLink.test` holds its link as before.

## 4. The checks that were left

**The byte oracle** against the base build, `explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base45 <tree> <tree>/tmp/...`:

    TOTAL jars 339, entries 33994, classes 26367, jars differing 23
    FLIPS 52, caught 52

Every program of the set passes on both sides, the 24 atomic ones among them. The 23 jars are the probe's, for its two reasons:

- 15 hold a class whose name holds a slash in a generic operator's name, or a class that calls one: `FortressLibrary` (5 templates, the same in each of its 6 copies), `FlatArrays`, `FlatArrays2`, `ArrayAlgebra`, the three model programs' own jars, and the stamped classes of their three quick checks.
- 8 are the wrapper of `nativeHelpers/stringOps`, whose list of inner classes now names `CompiledName$Kind` and `stringOps$1`. `javap -c` shows the same instructions.

The first reason is the only one in the 15: `java -Dslash=true Respell <base build> <the oracle's base folder> <its head folder>`, the base's names respelled by that one rule:

    TOTAL 172 jars, 33827 entries, 0 differ, 0 in one only

**The old readers and writers against the new**, `java DiffNames <base build> <this build> <jar>...`:

    over the 19 jars of both libraries' caches:                 TOTAL 286189 comparisons, 0 differences {}
    over the oracle's 157 jars, 29 of them stamped classes:     TOTAL 668432 comparisons, 0 differences {}

Both tools need `-Dfortress.autohome=<tree>`, which the probe's report does not say.

**What climb batch 44 changed after the probe was cut**, read as `git diff 04d3f8648b 4b11603bae` of the loader, `MethodInstantiater`, `Naming`, `NamingCzar`, `OverloadSet`, `CodeGen` and `VarCodeGen`: one new line takes a name apart as text, `new BigInteger(s.substring(1, s.length() - 1))` in `MethodInstantiater`, and the fitted patch 1 gives it `onlyArgument(s).text()`. Two others are near it and no reader: `Naming.refusedInstance` splits a size at its postfix marks, which is the size's own reader, and `ClassLoadFailureJUTest` puts one name together in a test.

## 5. The other tests

- The unit tests `CompiledNameJUTest` (7), `InstantiationMapJUTest` (3), `NamingJUTest` (8) and batch 44's `ClassLoadFailureJUTest` (3): all `OK`, also on the last code.
- The compiled tests with a `run` that batch 44 added or changed, with their link tests, `XXXOprParamTwoObjectsOneInstance` and `XXXOprArmDispatch`: 61 files of `compiler_tests/`, `OK (87 tests)`. They are the tests that meet the code on which the patches now stand. Each expected failure among them still fails.
- The same of `one_library_tests/`, with `OprParamImportedInstance` and `ExportOprStaticArg`: 15 files with `FORTRESS_LIBRARY=one`, `OK (21 tests)`.
- **The programs that hold the constructs.** In the list of the gate's last step, eight programs have an opr static parameter (`OprParamBesideGenericMethodWalk`, `OprParamInstanceFixesOperatorWalk`, the three `OprParam...Refused`, the two `TypeAlias...`, `XXXOprParamMethodWalk`). Compiled against the one library, each gives the verdict that the list holds. None of the list calls a generic operator with a slash; the two programs of `tests/` that use `BIG //`, `GeneratorDeclarations` and `UnwrittenBigOperatorsWalk`, are refused by the checker for other reasons, as before. Left to the gate: the programs of `compiler_tests/` with an opr parameter that the probe ran.
- The link check on the one library's caches: `new: none`.
- Programs of my own, on both paths, all right: a setter, a getter of a trait, a method on a type variable, a closure and a local function, each beside a static parameter of the member's name; an object that inherits a method of the name of its own static parameter; `///` as a functional method of a generic trait and of a generic object, and overloaded with a plain one.

## 6. Points to report

**A class file that differs for another reason than the two of the probe's report:** none (section 4).

**Each of the team's methods that goes, with the place where its idea lives on.** All of them read or wrote a name.

| Gone | Its idea | Where it lives on |
|---|---|---|
| `InstantiatingClassloader.genericTemplateName` (two), `functionTemplateName` | the file of the template of a stamped class: the name without its static arguments, which come back beside it | `InstantiatingClassloader.templateName`, `CompiledName.template`, `argumentTexts` |
| `InstantiatingClassloader.functionTemplateNameDetailed`, never called | a draft of a finer reader: a function's name parted into function, tag and static arguments, closures and generics alike | `CompiledName`'s stem, arguments and rest, which is the schema |
| `InstantiatingClassloader.xlationForGeneric` (two), `xlationForFunction` | the translation data of a name's template | `InstantiatingClassloader.xlationFor` |
| `InstantiatingClassloader.isExpandedOx`, `isExpandedAngle`, `isExpanded` | whether a class is a stamped one, at types or at operators | `CompiledName.kind`, `hasBrackets`, `atOperators` |
| `InstantiatingClassloader.stringListToGenericOfObjects`, never called | a stem at a list of arguments; the word "OfObjects" was not carried out | `CompiledName.spell`; the arrow at `Object`s is `NamingCzar.objectFooTypeForNParams` |
| `RTHelpers.extractStringParameters` (two), `InstantiationMap.extractStringParameters`, `canonicalizeStaticParameters` | the static arguments of a name, as texts, and the name without them | `CompiledName.read`, `argumentTexts`, `template` |
| `InstantiationMap.templateClosingRightOxford`, never called | the bracket that ends the static arguments where a schema with brackets of its own follows | `CompiledName.read`, which ends the arguments at their own bracket |
| `InstantiationMap.maybeVarInOxfords`, `mVIO`, `maybeBareVar`, `maybeVarInLSemi`, `maybeVarInTypeDesc`, `maybeVarInMethodSig`, `nonVar`, with the comment that lists their states | the substitution of the static parameters, at any depth, in a name and in a descriptor; nothing inside a schema | `InstantiationMap.argumentFor` and `inDescriptor`, over `CompiledName.textWith` (a schema stays) and `Naming.mapDescriptor` |
| `InstantiationMap.maybeBareMethodName`, `maybeChunk` | the same in a method's name, word by word as far as the schema | `InstantiationMap.getMethodName`, `word` |
| `InstantiationMap.oxfordSensitiveSubstitution`, commented out | the substitution of the first naming scheme, whose static parameters had tags and indexes | the team's own later code, above, had taken its place |
| `MethodInstantiater.FACTORY_SUFFIX`, `FACTORY_SUFFIX_LENGTH` | the end of the name of an instance's descriptor class | `MethodInstantiater.isInstanceDescriptor` |
| `Naming.mangleOrNotFortressFileName`, and the private forms of `mangleFortressIdentifier`, `demangleFortressIdentifier`, `mangleOrNotFortressIdentifier` that began at an index | one walker for an identifier, a file's name and the classes in a descriptor | `Naming.mangleOrNotFortressIdentifier(s, mangleOrNot, specials)`, and `DescriptorTranslation` for the descriptors |

**The lines of the team's unit test that change.** `InstantiationMapJUTest` (2009, the team's) called two of the methods that go, and now asks `getTypeName` and `getMethodDesc` for the same names. Each value that it checked is there still; the index at which a walker stopped, which it checked too, went with the walkers.

| Before | After |
|---|---|
| `maybeVarInOxfords("A⟧")` stops at 2 with `ant⟧` | `getTypeName("X⟦A⟧")` is `X⟦ant⟧` |
| `maybeVarInOxfords("BB⟧")` stops at 3 with `BB⟧` | `getTypeName("X⟦BB⟧")` is `X⟦BB⟧` |
| `maybeVarInOxfords("C,D⟧")` stops at 4 with `cat,dog⟧` | `getTypeName("X⟦C,D⟧")` is `X⟦cat,dog⟧` |
| `testMaybeVarInLSemi`, empty, a TODO | `getMethodDesc("(LA;LX⟦B,D/D⟧;)LCC;")` is `(Lant;LX⟦bat,D/D⟧;)LCC;` |
| `maybeBareVar("A")` stops at 1 with `ant` | `getTypeName("A")` is `ant` |
| `maybeBareVar("B;")` stops at 1 with `bat` | `getMethodDesc("()LB;")` is `()Lbat;` |
| `maybeBareVar("CC;")` stops at 2 with `CC` | `getTypeName("CC")` is `CC` |

The bodies of `Naming.mangleMethodSignature`, `demangleMethodSignature`, `NamingCzar.parseArgs`, `parseResult` and `SignatureParser`'s constructor were four more walkers of a descriptor; the methods stay, over the one walker. In `generalizedCastTo`, the lines go that computed the arrow at `Object`s and used it only in a comment; the team's comment on the "boring signature" stays. `Naming.TUPLE_OX` and `ARROW_OX` have no reader now; they are the team's, and stay.

Of the revival's own, `MethodInstantiater.isSizeLiteral`, `LinkCheck.arguments` and the loops of `Flatten` go.

## 7. Decisions

- *The method case and the header.* Section 1. The way not taken: the patches to the letter.
- *Two of the three new defects are recorded, not repaired.* The section asks for a row for `NEW-N-1`, and `NEW-N-3`'s repair would change the spelling of `Op❮/❯`, which the section forbids. Each has an expected failure. The worker recorded `NEW-N-2` too, which the section does not ask to repair; it is R-1630's fault at the class of a static member, so the skeptic repaired it (section 9).
- *The three counters of `CodeGen` stay* (`coveredApiCallTarget`, `forwardToMember`, `forwardToPrincipal`), as the section says.
- *No measurement of time.* The probe has one, with no difference; `CompiledName` reads in the loader and the code generator, not in a hot loop.

## 8. Defects found

- `NEW-N-1`, the probe's D-4: `compiler_tests/XXXOprBoundInSet`.
- `NEW-N-2`: a call in a generic function whose static parameter has its component's name. It is R-1630's twin for the class of a call, and on the base too (`old-fortress.sh`, 'NoClassDefFoundError: 3'). Repaired in `362ea7939a`, so it needs no row: `compiler_tests/ComponentNamedAsStaticParameter`, which was `XXXComponentNamedAsStaticParameter`; the plain test holds the link too.
- `NEW-N-3`: an object at an operator argument with two slashes together, `compiler_tests/XXXSlashesInOprArgument`. It is R-1636's twin for an argument, and on the base too.
- The probe's D-1 is a second route of R-365; it still dies here, 'VerifyError: Bad return type'. The probe's D-2 and D-5, a Java `Signature` escaped as a Fortress name and a local variable's name escaped twice, are as they were; no Fortress program shows them.

The three expected failures through the harness, before the skeptic's repairs: `OK (5 tests)`, 'Saw expected failure' for the two runs, 'OK Saw expected exception' for the compile. The first of them, `XXXComponentNamedAsStaticParameter`, with its static parameter renamed `k` for one run, was red: 'Did not see expected failure'. Walk runs all three.

## 9. The skeptic's repairs

Each was there on the base too, but the lost comma. `SKEPTIC.md` has the runs.

- **`c65e790d0d`, D-3 beside a type or a size.** For `object OpSize[\opr ODOT, nat n\]() end`, `pick(b, x)` died as D-3 did: 'Box⟦OpSize⟦+,3⟧⟧ cannot be cast to Box⟦OpSize⟦ODOT,3⟧⟧'. The factory of such an object's descriptor (`InstantiatingClassloader.emitDictionaryAndFactoryForGenericRTTIclass`) asked `RTHelpers.getRTTIclass` for the class by the string `OpSize❮ODOT❯`, which the loader does not translate. Where the descriptor's class is a template it now writes the string as the loader's symbolic constant, the team's `RTHelpers.symbolicLdc`, which stood there behind `if (true ||`. Test: two objects more in `OprInstancesApart`. No class of either library changes by it: `Respell -Dslash=true` over the base's and this tree's caches, 'TOTAL 5 jars, 583 entries, 0 differ, 0 in one only' and 'TOTAL 14 jars, 3497 entries, 0 differ, 0 in one only'. The class file of a program that has such a type does change: its `C$X❮❯$RTTIc`.
- **`362ea7939a`, NEW-N-2.** In component `T`, `f[\T extends Object\](x: T): ZZ32 = helper()` died, and so did an overloaded call whose generic declaration keeps its instances in a table of the component's class ('NoSuchFieldError: Class ...$String does not have member field ... table'). `InstantiationMap.getStaticOwner` leaves a word alone as the class of a static member: a component's class is the only one with such a name, since a type parameter has no static member. In the 1,352 templates of both libraries and of these programs, no other static call or static field is on a static parameter.
- **`e7165045bc`, a type at the operator `/`.** `Op[\/\]` printed as `Op[\\]`, since the name of an argument was cut at its last slash, and `Ops[\/,+\]`, which the base printed as `Ops[\,+\]`, as `Ops[\+\]` since patch 1. Both now print as walk prints them. Test: two assertions in `OprParamOnlyObjectCompiled`.
