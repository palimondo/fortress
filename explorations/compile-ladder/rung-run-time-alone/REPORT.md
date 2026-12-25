<!-- Rung R of climb batch 46: the run time of a compiled program names no class of the compiler, the class of an instance is made by one function, and a result whose type is a union or an intersection is an Object at the JVM. The patch of the probe, applied without a changed line, and a mend for the instances at which such a type becomes a smaller one. -->

# The run time without the compiler, and a result whose type is a union

The branch `wip/rung-run-time-alone` starts at `9cee5640ee`, the base with the patches E, J, P, M and A beneath. It has four commits: the tests (`86393f6800`), the code (`937cdfc6fe`), the mend (`667a302589`), and this report.

## 1. What was wrong

- **The run time loaded the compiler.** A program compiled against the one library loaded 1,024 classes of the syntax tree before its first line, since the class loader took a few string constants from `NamingCzar`.
- **A result whose type is a union or an intersection did not run.** The code generator declared such a method at the type's own name, and each call erased the type to `Object`: 'VerifyError: Bad return type' (R-365), `indexOf` in a grid and `(#3) CMP (#4)` (R-1562), and an overloaded function captured by another, 'Unable to read serialized data for Intersection' (R-1421).

## 2. What changed

The two patches of `595ec192c3` are applied as they are: `git diff 595ec192c3 937cdfc6fe -- ProjectFortress Library default_repository/configuration explorations/coordinator/tools` prints nothing. The probe's report, `explorations/perf-probes/runtime-alone/REPORT.md`, sections 1 and 4, describes them. In short:

- What both sides use stands in `runtimeSystem/`: `ManglingClassWriter`, `ManglingMethodVisitor`, the team's `SignatureParser`, the springboard's name. `git log --follow` on `SignatureParser.java` shows the team's `5a68404fdf`. `RunTimeAloneJUTest` reads the class files of the run time and refuses a use of the compiler.
- `Stamping.stamp` makes the class of an instance from its template's bytes, and loads nothing.
- The JVM type of a union or an intersection is `Object`, in a declaration as in a call. A template keeps the type until the static arguments stand in it (`ManglingClassWriter.erases`).

`FValueHandle.java` and `TransactionRecord.java` stay (P-210), each with the one change that the probe made.

What settles it: P-204, one place for each decision, and P-198, since a pass over instances' classes needs one place where they are made.

**The specification.** The type of an `if` is a union, so nothing changes in the language: "The type of an \KWD{if} expression is the union of the types of the expression blocks of each clause" (`Specification/basic/expressions/if.tex:66-67`), and "the static type of the corresponding identifier is the intersection of \VAR{T} and the corresponding guarding type for that clause" (`Specification/basic/expressions/typecase.tex:125-126`). For the mend: "the union of a set of types $S$ is equal to a named type $U$ when any supertype of every type $T \in S$ and of the union of every subset of $S$ is a supertype of $U$" (`Specification/basic/types-vals-vars.tex:640-642`). So the result of `if b then x else "none" end`, for `x: T`, is a `String` where `T` is.

## 3. The tests of the patch

**Failing, on the base build's code** (`$BASE_BUILD`, `ad3f58c981`), through the harness, by `old-fortress.sh` with `junit` and the `.test` files:

    . run .../OverloadedFnValueCaptured (1223ms) REACHED
    java.lang.Error: Unable to read serialized data for Intersection??, recommend you delete the Fortress bytecode cache and relink
    . run .../UnionReturn      java.lang.VerifyError: Bad return type ... UnionReturn.pick
    . run .../UnionTypeValue   java.lang.VerifyError: Bad return type ... UnionTypeValue.over
    Tests run: 8,  Failures: 3,  Errors: 0
    . run .../OneLibraryUnionResult   java.lang.Error: Was not expecting to see character l in (longLjava/lang/String;)Ljava/lang/Object;
    Tests run: 2,  Failures: 1,  Errors: 0

They fail as the probe's report says. `RunTimeAloneJUTest` lists 12 uses of the compiler on the old classes (the probe's report, section 1), and `StampingJUTest` needs the class that the patch brings.

**Passing, on the branch's build** (`ant compileAll`, with no `ant clean`, then `library-build.sh`; the three moved classes left the build by themselves). The runs of the last code, `667a302589`:

    junit.sh, 14 files of compiler_tests, one JVM          OK (19 tests)
    junit.sh, OneLibraryUnionResult, FORTRESS_LIBRARY=one   OK (2 tests)
    RunTimeAloneJUTest 3, StampingJUTest 6, CompiledNameJUTest 7, ClassLoadFailureJUTest 3, StackMapJoinJUTest 2, ASTJUTest 13, NamingCzarJUTest 1: no failure
    python3 -B explorations/coordinator/tools/link-check/test_link_check.py    Ran 3 tests ... OK

The 19 are the 13 of the patch and six of section 4. The class check on the caches of both libraries and on a run of `UnionAtInstance`: `new: none`, three times.

## 4. The mend: the instances at which the type becomes a smaller one

**What was wrong.** `orNone[\T extends Any\](x: T, b: Boolean) = if b then x else "none" end`, called at `String`, did not run, and neither did a method at one type twice (`Pair[\ZZ32, ZZ32\]`), at a type and one above it, at a union, or a method inherited at `String`. There were two faults.

- Where the static argument was written, the call had the raw type `OR(String,String)`, and rung J's check refused the program: "A defect of the compiler, found in the tree that the type check left: ... `_RewriteFnApp` holds a type that is not in normal form: OR(String,String) is String".
- Where the checker inferred it, `inferStaticParamsHelper` reduced the chosen declaration's type, so the code generator called `the_function` with the result `String`, while the method that stamping makes holds the union of `String` and `String` in its name: `NoSuchMethodError`.

On the base such a program died at its run, `NoSuchMethodError` or `VerifyError`. With the patch, and without J's refusal, three of my four programs ran. So the patch brings these programs within reach and the check beneath it stops them, which is why I mended it here. It is a commit of its own and can be dropped without the rest.

**What it does.** A call has two types where it had one that served two purposes.

| Place | Change |
|---|---|
| `STypesUtil.inferStaticParamsHelper` | the declaration's arrow keeps its result as it is declared where that holds a union or an intersection (`resultAsWritten`), as it does where the arguments are written |
| `DeclarationChoice` | the type of the call is that result with each union and intersection in its normal form (`STypesUtil.reduced`) |
| `TreeCheck` | the rule `NORMAL` takes the type of a chosen declaration, of a reference or of a method call, whose unions alone are not in normal form. It refuses every other raw union as before |
| `CodeGen.castAnswer` | after a call, the value, held at the declaration's result, is cast to the call's type: a `ZZ32` where the union was held as an `Object` |
| `OverloadSet.generateCall` | makes no structure of a result that holds such a type. Nothing reads that structure, a piece of the team's that stays, and it stopped each overloaded generic function with such a result: "Not handling class ...UnionType type yet in generic overload dispatch" |

An overloaded function's type, an intersection of arrows, is left alone in all of them.

**The test**, `compiler_tests/UnionAtInstance`: written and overloaded functions, a tuple, an operator, a method, a generic method, a field, an inherited method, a value object, an intersection. Before the mend, on the patch's build:

    . link ProjectFortress/compiler_tests/UnionAtInstance ... A defect of the compiler, found in the tree that the type check left:
            ...:40:12-36: _RewriteFnApp holds a type that is not in normal form: OR(String,String) is String
    Tests run: 2,  Failures: 2,  Errors: 0

On the base build it links and dies, 'VerifyError: Bad type on operand stack ... Type 'java/lang/Object' is not assignable to 'UnionAtInstance$Pt''. After the mend it passes, against the prelude and against the one library, and under walk. `TreeCheckJUTest` has a case more, `testTheDeclarationOfACallHasItsUnionAsItIsWritten`.

**That nothing else changed.** Both libraries, compiled by the patch's build and by the mend's: 24 jars and class files of the prelude and 35 of the one library, none differs (`byte-oracle/jarcmp.py`). The other gated programs were searched for a function, method or operator without a declared result in a program with static parameters, and for the names Union, Intersection, Meet, Tie, Coverage and Typecase: 225 `.test` files, each folder in one JVM, all pass (`compiler_tests` 255 tests, `one_library_tests` 216, `other_compiler_tests` 33, `library_tests` 9, `parser_tests` 9), expected failures among them. `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, `MethodSizeJUTest`: no failure. Left to the gate: the rest of the suites, and every expected failure of the other folders.

The check's work: one walk over the result type of the declaration that a call chose, and a normal form where it holds a union. It does not grow with the declarations of a name (P-212).

**For the gather.** The mend and the pieces S, F and C meet in one file with a conflict, `CodeGen.java`, at the three calls of `castAnswer`. There C's text stands whole: its `answered` holds a call's value at the declaration's result, and its `Conversion` casts it, so `castAnswer` goes. I tried it: the tree of `3442966af2` with this mend and C's `CodeGen.java` builds, and the 21 tests of section 3's list with the row's pair of section 6 pass there, `OK (21 tests)`, and `TreeCheckJUTest`, 20 tests.

## 5. Decisions

1. **The patch is applied unchanged, and the mend is a commit of its own.** Not taken: to leave the fault to rung J. J alone cannot repair it, since its rule says rightly that a call's type is reduced; what the code generator needs beside it is this rung's subject. Not taken either: a ledger row alone, since the repair was at hand (P-180).
2. **The JVM's name of the method follows the declaration, and not the reduced type.** Not taken: stamping reduces the union in the name. It would need to know which type lies below another, so it would read the class files of a hierarchy to name a method.
3. **The rule `NORMAL` got an exception with its reason, and `OPEN` no new line.** A line of `OPEN` stands for a defect of a phase, and would have let every raw union pass.
4. **`return_type_structures` stays**, though nothing reads it (P-210): it is the team's (`5a68404fdf`). It is left empty for a type of which `makeTypeStructure` makes none.

## 6. Defects

Closed: R-365, R-1421, R-1562. New rows, each with an expected failure in `compiler_tests/`. What the base does was run by `old-fortress.sh` with the same tests; walk runs all four programs:

| Row | What | Test |
|---|---|---|
| NEW-R-1 | the dispatch of an overloaded generic method names the descriptor of an object with an operator parameter without its operators. The probe's `OprArmOfOwner`. A type parameter beside the operator changes nothing, which the probe's text left open | `XXXOprArmOfOwner`, `OprArmOfOwnerLink` |
| NEW-R-2 | the checker crashes where an arrow type gives a reference to a generic function with a union result its static argument, 'T is not in the kind env'. So on the base | `XXXUnionResultReference` |
| NEW-R-3 | a name bound to such a reference with a written static argument is refused by the tree's check. On the base it died at the run | `XXXUnionResultReferenceBound` |
| (was NEW-R-4) | an intersection with `Any` was dropped by `TypeNormalizer` when a method is inherited at `Any`, so the call found no method. On the base the checker refused the program with a crash. Mended by the skeptic, with the same fault of a generic method: `SKEPTIC.md`, "Findings", 2 | `IntersectionResultAtAny` |

The skeptic adds NEW-R-5 and NEW-R-6: `SKEPTIC.md`, "Findings", 3 and 4. R-559 and R-1472 stay open, as the section asks, with their causes in `record.md`. `TypeAnalyzer.normalize` leaves the parts of a tuple as they are (`walkTupleTypeInner` answers its argument), so a raw union inside a tuple passes the rule `NORMAL` where the tuple's own type is asked, and is refused at the name bound to the part; seen in a run of `UnionAtInstance` before the last form of the mend, and `reduced` goes into the tuple itself. No row: nothing goes wrong by it now.

## 7. Points to report

- **A class of the compiler that the run time still reaches in another way than by its name:** none found. I read each `Class.forName`, `loadClass`, `getMethod` and `newInstance` under `runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/`, `useful/`, `numerics/` and `src-one/`: they name classes of the run time, of the program or of its library.
- **A class file that changes beside the sixteen jars:** none of the patch, since its code is the probe's. By the mend, those of a program with a call whose union or intersection the static arguments make smaller. Such a program did not run before. No class of the two libraries changes (section 4).
- Beyond the rung's list: the mend edits the checker (`STypesUtil.scala`, `DeclarationChoice.scala`) and a rule of rung J's `TreeCheck`.

## 8. The specification

No sentence becomes false.
