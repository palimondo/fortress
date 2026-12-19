<!-- Cold read of the entries that climb batch 42b's record landing rewrites: what each entry means to a reader who has only CLAUDE.md and the fortress-repo skill, and what blocked that reader. -->

# Cold read: climb batch 42b, record landing

File read: `explorations/compile-ladder/climb-batch-42b/record-landing/clean.txt`, 36 entries (29 facts, 7 positions).

Context used: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; for terms, the skill's `references/compiler.md`, `interpreter.md`, `library.md`, `gate.md`, `records.md`, `tests-writing.md` and `tests-running.md`. Nothing else was read: not the record, its history, git or any report.

In "Could not resolve", "Unclear wording" means the words allow two readings or none; "Concept I lack" means a term of the language or the code that neither the entry nor the skill defines; "Not self-standing" means the entry cannot be applied without a source it only points to. A cross-reference to another entry or ledger row (F-, P-, R-) is not counted as a block where the entry states what it needs from it.

## F-557. Compiled task class names

**Established:** On the compiled path, the class written for a task (work run on the fork/join pool) is named `<component>$task@<N>`, N counting the component's tasks from 0. No Fortress identifier holds `@`, so no type of the component, whose class is `<component>$<name>`, can get that name: an object `task0` is `X$task0`, the first task class `X$task@0`. A function expression's class uses `$fn@` the same way.

**Conditions:** Compiled path. The unused `gensymArrowClassName` gives `$implementation<N>`, with no `@` (read in the code, not run). The class loader finds and instantiates task classes, generic ones included, by rules that the `@` does not affect.

**Consequence:** A new generated class name of a component must hold a character that no identifier can hold, so that it cannot clash with a type of the program. Code that recognises task classes by name (a task trace, a jar's entry list) matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does.

**Evidence:** `compiler/NamingCzar.java:988-990`, `:1006`, `:1027-1029`; test `one_library_tests/ObjectNamedLikeTaskClass`; three sections of the rung's report.

**Could not resolve:**
- "A compiled task trace": I take it to be the printed trace of tasks on the compiled path (as `printTaskTrace` prints); the entry does not say. Unclear wording, minor.
- "The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds": stated as a fact, not a rule. I read it as "must hold". Unclear wording, minor.
- "finds and expands the task classes": I read "expands" as the loader's instantiation of a template; the skill does not use the word. Minor.

## F-32. Native bindings: helper or glue class

**Established:** Every live `builtinPrimitive` binding of the one library names either a static helper under `nativeHelpers/`, which both paths call with plain Java values, or a walk glue class, which takes walk's boxed values and so cannot be used compiled. On the library of `6fbe7d22d1`, 402 of 430 live bindings name a helper; the other 28 are `Reflect`'s glue bindings, which microGPT does not reach. `println` (through `stdOut` over `JavaBufferedWriter`, whose natives are `fileOps` helpers), `nanoTime` and `System`'s `args` all reach helpers. A count at `a1f8c4b8b`, before any binding moved, sorted 449 bindings into five groups (154 matching a prelude helper, 59 with a helper under another name or signature, 158 needing a new helper, 36 native I/O methods needing more than a helper, 42 with no compiled analogue) and says where each of the 42 went; 29 of the 449 left with the object `IntLiteral`.

**Conditions:** The count reads the `builtinPrimitive` strings of `Library/` and `ProjectFortress/LibraryBuiltin/`, leaving out the compiler's files, `AnyType` and one string inside a comment, and counts `FlatString`'s `natLineSeparator`, whose string is on the next line. Each count is at a named commit.

**Consequence:** Only `Reflect`'s 28 bindings are glue-only; everything on microGPT's path has a helper that the compiled path can call. A recount must use the same method.

**Evidence:** the count on `6fbe7d22d1` (climb-batch-42b RECORD); its method (rung-number-objects REPORT); the earlier counts (climb-batch-28 RECORD, natives-shape.md, CLIMB-BATCH-23).

**Could not resolve:**
- "live" binding is not defined; I inferred it from the count's method (not in a comment, not in the compiler's files). Unclear wording.
- "binds to a helper at the same owner and signature": "owner" can be the Fortress type that declares the operation or the Java class of the helper. Unclear wording.
- 449, less the 29 of `IntLiteral` and the deleted `getProgramArgsPrim`, is 419, not 430; the entry does not say where the other 11 came from. The two counts do not reconcile from the entry alone. Minor.

## F-48. The checker's exclusion rule and its arguments

**Established:** The compiled checker enforces "no type extends two instantiations of one generic trait" by comparing the two instantiations' static arguments. Type arguments are compared. Sizes count as different only when both are literals: `object V extends { Vec[\3\], Vec[\4\] }` is refused, "Types Vec[\3\] and Vec[\4\] exclude each other". Two `bool` arguments never count as different, so two instantiations that differ only in a `bool` pass the checker and stop in code generation (R-406). A static parameter set against another argument counts as no difference either (R-414).

**Conditions:** Compiled checker only: `TypeAnalyzer.checkP`, its local `cP`, with the team's comment "Todo: Handle bool args".

**Consequence:** The checker does not catch two instantiations that differ in a `bool` or in a size that is not a literal; such a program reaches the code generator. The repair for `bool` is owed (R-406, part of P-40 as F-67 says).

**Evidence:** `compiler_tests/XXXNatExcludeChecker` gates the refusal of two literal sizes; `compiler_tests/XXXBoolExtendsTwice` holds the `bool` defect; reviews/spec-refused-examples-judgement.md section 6.

**Could not resolve:**
- "a static parameter beside another argument counts as none either": "beside" can mean "at the same position, compared with" or "next to another argument in the same list". I read the first. Unclear wording.
- The refusal of two literal sizes is "gated by" an `XXX` test. The skill defines an `XXX` test as an expected failure that records a defect; here the `XXX` test seems to hold a correct refusal, green because the compile fails. F-140 states this use ("each `XXX` test passes because its program is refused"); this entry does not, so a reader can take the refusal for an open defect. Unclear wording.

## F-67. The checker's sizes

**Established:** The compiled checker checks `nat` and `int` static parameters, the sizes. A size is a size parameter's name, a literal, or an operation on sizes. Two sizes are equal when their written forms are equal after numeral arithmetic: `2 3` equals `6`, `m n` does not equal `n m`. A size parameter read as a value is a `ZZ32`. The static parameters of a numeral coercion are not sizes: read as values they are `ZZ` where nothing fixes a type (F-342). A call that leaves a size uninferred is refused, "Could not infer static argument ... without context". The checker cannot infer a `bool`, `dim` or `unit` static argument, a defect (R-307).

**Conditions:** Compiled checker. F-69 gives when an overload set is refused; F-48 the exclusion rule's comparison. It builds P-40.

**Consequence:** Write the static arguments where inference leaves a size unknown; do not expect `m n` and `n m` to be one type; do not rely on inference of a `bool`, `dim` or `unit` argument.

**Evidence:** `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; tests `compiler_tests/NatInferredChecker`, `NatValueZZ32Compiled`, `one_library_tests/NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker`, `compiler_tests/XXXNatMismatchChecker`, `XXXNatBoolChecker`; two reports.

**Could not resolve:**
- "A call that leaves a size unknown is refused" is stated without a condition, but the entry's last lines give P-40 as "a size which inference leaves unknown is an error only when it reaches a type, a name or a value". I cannot tell whether every such call is refused, or only one whose unknown size reaches a type, a name or a value. Two readings.
- "one of a numeral coercion's four numbers, a `nat` parameter too": the skill shows a `NaturalNumeral` coercion with three static parameters and a `RadixPointNumeral` one with four. I read "four numbers" as the static parameters of either. Unclear wording, minor.
- The kinds `dim` and `unit` are not in the skill's list of static-parameter kinds, and the skill says dimensions and units are not built. Concept I lack; it does not change the claim.

## F-87. The checker's expected type at a call

**Established:** The compiled checker gives a call an expected type, so that it can infer the call's static arguments, in at least these contexts: a typed declaration's right-hand side; a clause of an `if` without `else` (expected type `()`); a block's last expression (the block's expected type, also after local declarations); a `typecase` clause; a juxtaposition; an operator repeated over three or more operands; a `label` body and each value that an `exit` gives it; another call's argument. In a juxtaposition or a repeated operator, the expression's expected type goes to the application that it resolves to. So a written `f(x)`, which the parser builds as a tight juxtaposition, keeps the expected type, as do a method call and an operator. At another call's argument, the checker retries the outer call against each declaration's parameter type (P-51, F-221).

**Conditions:** Compiled checker. The list is not complete: `Specification/basic/inference.tex`, "The Static Arguments of a Call", "The expected type", lists every context.

**Consequence:** The case of `SJuxt` whose `fnApp` flag is true (`scala_src/typechecker/impls/Operators.scala`) is reached only by desugarings, so editing that case alone changes nothing for a written `f(x)`. The `label` contexts build P-50.

**Evidence:** tests `compiler_tests/InferResultOnly*` and `one_library_tests/InferResultOnly*` (among them `compiler_tests/InferResultOnlyLabelBody`, a type-check test), `Infer*Context` in both folders, `one_library_tests/InferCoercionShapes`; two reports.

**Could not resolve:**
- "an operator repeated between three or more operands": I read it as a chain such as `a + b + c` that the parser keeps as one node. Unclear wording, minor.

## F-250. A `where` constraint as a bound, in the checker

**Established:** In the compiled checker, a `where` clause's constraint `X extends B` inside a declaration acts as a bound of `X`. On the declaration's own static parameter it is added to that parameter's bound in the declaration's function type, so a call is checked against it, and a static argument written at a top-level call is checked too (`g[\String\]("s")` is refused). A method's constraint on its trait's or object's static parameter bounds that parameter in the method's body. The overloading check reads such a constraint as a bound on the own static parameters of a function, a functional method or a method, not on a trait's parameter or a `where` clause's own variable. So two overloads that differ only in constraints over excluding traits are valid; a declaration with the clause beside the same one without it is valid; and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, `A` and `B` unrelated, is refused, 'Invalid overloading of f', as walk refuses it (F-27). The abstract-method check reads it too: a method under a `where` bound implements an abstract method whose header carries the bound, and runs compiled through the trait.

**Conditions:** Compiled checker. Past the checker, such a valid pair can still fail: the code generator stops where the two share a static parameter's name (R-1212), a run can die (R-537), an object's two such methods fail to load (R-1389). Walk refuses the abstract-method case at load (R-1395). Dotted calls, a type's use and `comprises` clauses are F-256's.

**Consequence:** A test of such an overload pair asserts the checker's verdict, not a run.

**Evidence:** tests `compiler_tests/WhereBoundMethodChecker`, `XXXWhereBoundFunctionCall`, `WhereBoundOverloadCompiled`, `WhereBoundMethodOverloadCompiledLink`, `one_library_tests/WhereBoundBesideUnboundedCompiled`, `compiler_tests/WhereBoundImplementsAbstract`, `XXXStaticArgWhereTopLevelCall`; code `OverloadingChecker.boundedStaticParameters`, `AbstractMethodChecker.domainApart`; the clause-beside-no-clause pair observed in a run; three reports.

**Could not resolve:**
- Evidence, "the pair beside a plain declaration in a run of the rung that built the overloading check": I take it to mean that the with-clause and without-clause pair was observed in that rung's run of old code against new; the phrase is hard to parse. Unclear wording, minor.

## F-308. Transfer helpers for `NN32`, `NN64` and `Char` bindings

**Established:** On the compiled path, a `builtinPrimitive` binding that declares `NN32`, `NN64` or `Char` at a parameter, at `self` or at its result, where the helper has a Java `int` or `long`, compiles: the rewrite wraps that argument, or the call, in the matching one of six transfer helpers, as the compiler's prelude does. Walk needs none. The transfers return their argument unchanged, so the checker accepts whatever the helper computes: an `NN32` binding to the signed `simpleIntArith.intLT` compiles and answers `true` for 2^31 < 1, as walk does.

**Conditions:** No transfer where the helper's class overloads the method at that arity (R-885). The declared type is matched by its simple name (R-886). `self` in a generic owner gets none; no binding meets this.

**Consequence:** The checker does not catch a signed helper bound over an unsigned type. Test such a binding on both paths at values where a signed and an unsigned reading differ, as the family guards do.

**Evidence:** `BuiltinPrimitiveRewriter.header`; tests `compiler_tests/NativeHelperTransferCompiled`, `NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled`, `NativeHelperFamilyUnsignedCompiled`; the rung's REPORT and SKEPTIC.

**Could not resolve:**
- "the declared type is read by its simple name (R-886)": I read it as "a program's own type named `NN32` also gets a transfer"; the entry does not say what goes wrong. Minor.
- Not a clarity block: the entry cites "The `fortress-repo` skill's `references/compiler.md`, 'Natives'". The skill's `records.md` says an entry cites the code, the specification, a test or a command, never the skill.

## F-320. Local functions compiled as closures

**Established:** The code generator compiles each local function of a block as a closure class, made as a function expression's is, bound under its name in the block's environment; a call of it and its use as a value both go through the closure. It reaches itself through its own `this`, and each sibling through a field of its class that the block sets once, after the whole group is made and before the body runs. So local functions may be recursive and mutually recursive without a mutable cell.

**Conditions:** Compiled path. After the checker passes a program, the code generator refuses three forms that the specification allows, each with its own message: a local function with its own static parameters (R-304), two of one name in a block (R-1203), one with the `atomic` modifier (R-1204). A varargs one stops at 'Can't compile VarArgs yet' against the compiler's prelude and compiles with the one library (F-390).

**Consequence:** A compiled program may use recursive and mutually recursive local functions; it must avoid the three refused forms.

**Evidence:** `compiler/codegen/CodeGen.java`; five compiled tests, their walk twins `tests/LocalFunction*Walk`, and three `XXX` tests; the rung's report sections 1 and 5.

**Could not resolve:**
- "compiles under the selection of the one library": I read "selection" as `FORTRESS_LIBRARY=one`. Minor.

## F-408. How the checker decides a call, and 'Ambiguous call'

**Established:** The compiled checker chooses a call's declaration by the declared signatures of its candidates, coerced or not, and refuses any call that no rule decides, 'Ambiguous call', for the unit's own declarations as for imported ones. A declaration met twice counts once. The order: (1) a candidate that the declared signatures put above every other decides; (2) else one of three ties: P-60's tie (several most specific declarations under a closed trait, `self` read as F-225 says), a tie among duplicates (which the overloading check reports), or a tie among arrows without a declaration. Each keeps its first candidate by source place as the call's head, which the code generator calls, or, where the visible declarations below the head span components, dispatches over them (F-444); (3) else a tie that an override decides: the overridden declaration gives way (by the modifier `override`, by a declaring type lower down, or by `self` at one position); (4) else 'Ambiguous call'. P-60's tie gets the intersection of its return types where no tied declaration, and no more specific one that the call may run, has static parameters, and no two tied parameter types exclude; a tie at excluding types is 'Ambiguous call'. The call's type against its context is the decided declaration's. Where the overloading check refuses the set of a tie among the unit's own declarations, its refusal is reported in place of 'Ambiguous call'. A coerced declaration ranks below one that needs no coercion; a tie among coerced ones is 'Ambiguous coercion', outside three narrow cases. Among a value's coercions into one type, the most specific is used, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. Candidates are ordered by place (file, line, column), so a result never depends on JVM identity hashes.

**Conditions:** Compiled checker. Limits: the override rule does not read the specification's condition that the parameter type be strictly narrower (no accepted program differs); a numeral at a generic trait's `self` (R-579); beside another type error, a tie among the unit's own declarations is reported as ambiguous instead of the set's refusal (R-1286); a tie typed by an intersection with no value, as `String & ZZ32`, makes a later library call 'Ambiguous call' and hides the set's refusal (R-1292). The place order chooses the body that a compiled call runs across components only where the dispatch keeps the checker's set (F-444).

**Consequence:** Expect 'Ambiguous call' for a tie that no rule decides; the result depends on source place only. `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42). The code generator's call on `self` is F-377's. It builds P-45, P-60's tie and P-181.

**Evidence:** fifteen compiled tests named; two REPORTs, a SKEPTIC, a repair review and a batch review.

**Could not resolve:**
- "the candidate that the declared signatures put above every other on its declared arrow": I cannot tell what "on its declared arrow" adds: compared by declared arrow types, or compared only over the candidate's own domain. Unclear wording.
- "a tie among arrows without a declaration": I do not know what an arrow without a declaration is (a value of arrow type? an intersection of arrow types from a parameter?). Concept I lack.
- "`self` at one position", as a way an override decides a tie: unclear what is compared. Unclear wording.
- "the first by place of a tie that the type's other coercions cover": "cover" presumably means that another coercion of the type covers the tied ones' meet; not stated. Unclear wording.
- The "three narrow cases" in which a tie among coerced declarations is not refused are only in the cited report. Not self-standing.
- "that the overridden parameter type be strictly narrower": I expect "overriding". Two readings, minor.
- The entry holds several subjects (the order of decision, the typing of a tie, the choice among coercions, the order in which errors are reported, determinism); it is hard to hold as one fact.

## F-496. A sample of compiled tests under the one library

**Established:** Forty tests drawn at random from `compiler_tests/` (from the 633 not marked `XXX` whose first program does not import `CompilerSystem`), each run with `FORTRESS_LIBRARY=one` and judged by its own `.test`, gave 38 passes. Two of the 38 pass only after their compiling sibling has run, as in the suite. The two failures: `Compiled90`, whose third program imports `CompilerSystem` (F-293), and `ExportVarRungX`, refused at name binding because an exported variable collides with the library's `shared` (R-343), which walk meets too.

**Conditions:** One sample of 40, a 95 % interval of about 83 to 99 % passing; at `eaf3b4ebc5`, before climb batch 40b; the `XXX` tests, `other_compiler_tests/` and `library_tests/` not run. 15 of the 40 now stand in `one_library_tests/` (F-565), and the probe's `run-sample.sh` still looks for them at their old place.

**Consequence:** A count of the names that only the prelude declares does not find every test that the one library breaks. The probe script, run as it is, will not find 15 of its tests.

**Evidence:** observed once with `compile-ladder/plan-41/probes/prelude-harvest/run-sample.sh`, with three controls that fail under the one library; its REPORT, section 3.2.

**Could not resolve:**
- "their compiling sibling": I read it as the `.test` file that compiles and links the program that the run test uses. Minor.

## F-522. The prelude's compiled tracks under the one library

**Established:** The compiler, othercompiler and library tracks (2,114, 263 and 86 JUnit tests, 2,463 in all), run as `testFast` runs them but with `FORTRESS_LIBRARY=one`, passed 1,485 (failures 911, 35, 32). 740 of the 911 are one cascade (R-1299): after `Compiled2`'s link fails on `StringVector`, every later link in that JVM fails with 'FortressBuiltin.StringVector is undefined'; rerun outside the cascade, 440 of the 552 affected programs pass. Without the cascade, 2,225 pass (90.3 %). The 238 other failures, in 144 programs, are classed (programs/tests): reversed operators 5/13 (gone since, F-569); other prelude-only names 27/55 (26/53 without `ComparisonTest1`, now in `one_library_tests/`, F-567); pinned diagnostic texts 8/8; `XXX` tests whose failure is gone 27/27; `CompilerSystem` importers 22/34; the prelude's own files 6/7; the prelude-only types 33/76; value differences 12/12 (10 from R-76); real gaps 4/6 (R-343, R-1000, R-661, R-701). Of step 7's 110 prelude-only programs, 107 pass under the one library and now run there; the 3 failures are real gaps (R-1277, R-747, R-1482). The move was estimated at 6 to 8 mechanical rungs, 13 to 15 with the seven real gaps fixed first. By grep, 75 programs name a prelude-only spelling, and R-348 reaches 11 programs (7 run), not the "at least 48" of an earlier note.

**Conditions:** One run at 4 threads on a worktree of `b8fccfd90d`; a program that passed in its whole track was not rerun; the `XXX` tests whose failure is gone were not run as plain tests; the rung count is an estimate. The tests moved since, and the tracks' counts after the move, are F-565's.

**Consequence:** Most of the difference between the libraries on these tracks is the cascade and mechanical renaming; seven real gaps remain. It agrees with F-496's sample.

**Evidence:** full runs of the three tracks (`track.sh`, then `junit-list.sh` and `single.sh` outside the cascade) and of step 7's list (`suite-compiled/run.sh`); the machine named; two reports.

**Could not resolve:**
- 2,225 is 2,463 less the 238, so the 90.3 % counts all 740 cascade failures as passes; yet the entry says 112 of the 552 affected programs still failed when rerun outside the cascade. I cannot tell whether those 112 programs' failures are among the 238, or whether the 90.3 % overstates. Two readings.
- "rung", a unit of work in the compile ladder, is not defined in the skill. Inferable, minor.

## F-562. An overloaded function value at a generic call

**Established:** On the compiled path, under either library, where a generic call passes an overloaded function (its type an intersection of arrow types) at a parameter whose type mentions a static parameter other than as the whole type (as `f: T -> U`, or as an element of a tuple parameter), the checker infers the static arguments once for each choice of one arrow, by subtyping and with coercion. If that gives more than one distinct instance, and the declaration is the call's most specific, the call is refused with `AmbiguousInstanceError`: '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one ...'. Nested domains count (`nn(x: Shape)` beside `nn(x: Circle)`), and so do instances that only the attempt with coercion finds. Written static arguments (`app2[\String, ZZ32\](hh)`), or an expected type that leaves one instance, compile. At a parameter whose whole type is the static parameter (`x: T`), the value fixes it.

**Conditions:** Not reached by any run, read in the code: a program's own generic coercion from an arrow type; more than 64 choices of arrows, where the search goes one value at a time. Walk checks no static types (P-12).

**Consequence:** A refusal at a call's inference must be added in both inference paths, by subtyping and with coercion. To pass an overloaded function to such a generic, write the static arguments. It builds P-181.

**Evidence:** `Functionals.scala:380-443`, `:1331-1340`, `:1404-1411`; `ApplicationError.scala:190-208`; test `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals; the rung's REPORT and SKEPTIC.

**Could not resolve:**
- The title says the checker refuses such a call "and the call writes its static arguments", but the body says that a call with written static arguments compiles. I read the title as "unless the call writes them" or "so the call must write them"; read literally it says the opposite. The quoted message ends "and the call writes them", with the same problem. Two readings.
- "which `Formula.reduce` alone would give one branch" and "solves the constraint by the same first branch of an `Or`": internal details of the solver that I cannot follow; they give the reason for checking in both paths, but the reason stays opaque. Concept I lack.

## F-97. Gate step 7

**Established:** The gate's step 7 runs the interpreter's suite programs on the compiled path, each judged by its own verdict, never against an earlier run (P-103). It runs each program of `compile-ladder/gate/suite-compiled.tsv` under its listed library, and tries under both libraries each program of `ProjectFortress/tests/` that the batch added or changed. A listed program that fails is red unless a rung declared it leaving the list (`expectedMoves`); a tried program that passes joins the list. The list holds 442 programs: 439 run under the one library and 3 under the compiler's prelude only, each a real gap under the one library (R-1277, R-747, R-1482); no gate tries those 3 under the one library. MicroGPT's 18 components are not compiled in step 7; at climb batch 35b's gate, the last that measured them, all 18 stopped at disambiguation under the prelude, at types that the prelude does not declare.

**Conditions:** The list at `09528d13be`. Read in the tool and in the list.

**Consequence:** Step 7 does not check microGPT. A failing listed program needs a declared move or a fix. The 3 prelude-only programs will not show that their gaps are fixed unless someone tries them under the one library.

**Evidence:** `coordinator/tools/suite-compiled/README.md`; the list; the switch-over inventory's REPORT.

**Could not resolve:** Nothing blocked me.

## F-354. Deterministic compiles and the byte oracle

**Established:** Compiling is deterministic: two cold compiles of one source by one build give the same class files, whatever else their JVMs compiled and wherever the source sits; two runs of one compiled program have the class loader make ("stamp") the same classes. So a comparison of two builds' class files, the byte oracle, shows that a change meant to keep behaviour changed no class. The mechanisms: the arrows of a reference to an overloaded name are listed in declaration order (file name without folder, line, column, printed arrow); task classes are numbered within their component (R-1488); the desugarer's temporaries are numbered by a counter of the compilation unit; a DSL template's renamed binders are numbered within the unit's expansion; no generated name holds a folder (SourceFile is the base name; places go through `Naming.withoutFolders`). Dispatch tests, a trait's forwarders, closure-table fields, narrowing bridges, a generic call's finder and a dispatch method's inference are written in fixed orders (R-996, each with a JUnit test). Before R-996's fix, two builds of different code differed in 32 of 590 prelude classes; since, two builds of different code gave the same class files over 243 jars and wrapper classes (prelude 476 classes, one library 2,196, the programs' 800, and 10,972 stamped).

**Conditions:** Compare jar entry by entry, never jar files: each entry carries its write time. "Wherever the source sits" holds for a program, not for a library component compiled from a tree other than `FORTRESS_HOME` (31 of 243 jars differed; cause not sought). The place order compares absolute file names, so the order of bridges and finders could follow where a program sits on disk (read in the code; 110 tests showed no difference). A tie in closure-table order can come only from an orphaned functional method (read in the code). Each trial has its own limits (one run, one thread, which components were cold).

**Consequence:** A new generated-class counter is per component, shared by the component's `CodeGen`s, never static; a desugarer's or template's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`; a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s is sorted before it writes bytes; each side of a byte oracle compiles its own tree's library, with `FORTRESS_HOME` and the sources in one tree. A consolidation is checked by the oracle.

**Evidence:** many runs, at builds `5b42143876`, `6445e57a9b`, `2350a5d511` against `dd28658a3a`, and `b8fccfd90d`; `jarcmp.py`; the order JUnit tests; about a dozen reports.

**Could not resolve:**
- "stamp" and "stamped classes" are not defined in the entry or the skill; I read them as the classes that the class loader makes from templates at run time. Inferable, but undefined.
- "the frames fix alone stamped 887, the probe's registry 918, and the landed registry, at version 69, stamps 887": "the frames fix", "the probe's registry" and "the landed registry" are not defined. I could not tell what is counted or why the numbers differ. Unclear wording.
- "Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`": I cannot tell which trial "that" refers to, the loader's reproducibility just before it or the oracle's trial. Two readings.
- "a generic call's finder", "narrowing bridges", "closure-table", "instance-table field", "orphaned functional method": code generator terms that neither the entry nor the skill defines. Concepts I lack.
- The title says "wherever the source sits", but the body limits it twice (a library component from another tree; the place order by absolute file name). The title overstates.
- Class counts differ between trials (`CompilerBuiltin` 241 and 242; the one library 2,194 and 2,196) without a reason given. Minor.
- The entry holds many subjects (deterministic names, dispatch and forwarder order, the oracle, the loader's reproducibility, the verifier's fall-back, compiling the library from another tree); I could not tell which claims change together.

## F-565. Compiled tests moved into `one_library_tests/`

**Established:** 198 compiled test files, 169 from `compiler_tests/`, 26 from `other_compiler_tests/` and 3 from `library_tests/`, were moved with `git mv`, under their own names and with their programs and helpers, into `ProjectFortress/one_library_tests/`, where the onelibrary track compiles and runs them with `FORTRESS_LIBRARY=one`. No program line changed; the seven moved `.test` files that hold a `STATIC_TESTS_DIR` line name `one_library_tests`; none of the 383 moved files of the 169 names a prelude-only name. Three real gaps moved as expected failures: `XXXRR64FunctionsRungF` (R-1000), `XXXStridedRangeRungT` (R-661), `XXXVarargsContractUse` (R-701). After the move the compiler track keeps 1,056 test files, the othercompiler track 105 of its 263 JUnit tests, and the library track 69 of its 86 (two gone with `ComparisonTest1`, F-567); the four compiled tracks' summed JUnit count rose by 3.

**Conditions:** The tests were chosen by the move's rule (`coordinator/CLIMB-BATCH-42.md:873-887`). These stayed in `compiler_tests/`: the expected failures; tests that a line of the record, the skills or a live text names by file (eight passing ones listed); nine that share a helper with a test that stays; tests that rungs beside the move edited; the gate's concurrency programs. The moved tests' asserts after R-1000's `round` have never run under the one library.

**Consequence:** A test of the team's compiled series (`Compiled10`, `Compiled11`, `NatRt*`, `Infer*`) may now be in `one_library_tests/`, where it runs only under the one library. A moved helper is lost to a test of another folder that imports it, since `Shell.sourcePath` puts the compiled file's own folder first. It builds P-37.

**Evidence:** runs before the move ('OK (522 tests)' for the 169, 'OK (199 tests)' for the 29); the move, `4c6b28a338`; `ant testFast` on `335031191a`, LibraryJUTest 'Tests run: 69'; two reports.

**Could not resolve:**
- The 169 are "463 JUnit cases", but their run before the move reports 'OK (522 tests)'; the entry does not reconcile 463 with 522. Unclear.
- The tracks' counts mix units: test files for the compiler track, JUnit tests for the other two. Minor.
- Clause 5 counts a test as named "only where a citation names its own file, not a bare name in a list that a `compiler_tests/` path heads". So a test named bare after a `compiler_tests/...` path in a record list may have moved. Entries of this file use such lists (F-140, F-308, F-380, F-408 among them), so from an entry alone I cannot be sure which folder a bare-named test is in. This affects the reading of other entries.
- "a live text": not defined; I read it as a current, not historical, text of the tree. Minor.

## F-566. A one-library test of a program in another folder

**Established:** A `.test` file of `one_library_tests/` can compile or link a program of another folder named by a relative path, as `tests=../tests/X`, but cannot run it: `CommandTest` compiles `join(dir, name + ".fss")`, while `TestTest` runs `fortress run name`, and `MainWrapper` turns the name's `/` into `.` and loads it as a class, so the run prints 'Could not load ...tests.X' (or a `ClassNotFoundException`, R-1560).

**Conditions:** The compiled test harness, from `one_library_tests/`.

**Consequence:** A gap of a program that stays in its own folder is held under the one library by an `XXX` test file of `one_library_tests/` that compiles or links it in place (`XXXOneLibraryFixedWidthOverflowRungB.test` for R-1277, `XXXOneLibraryEmptyLoop.test` for R-747, `XXXExportVarRungX.test` for R-343). A run-time gap of such a program gets a ledger note, not a Link and run pair in place (R-1482).

**Evidence:** `FileTests.java:765-768`, `:552-555`; `MainWrapper.java:81-97`; rung S's attempts for `ComparisonTest1`; the failed run attempt for `tests/GenericMethodOverloadSetWalk.fss`; two reports.

**Could not resolve:** Nothing blocked me.

## F-122. `round` on floats

**Established:** `round` on an `RR64` or an `RR32` rounds an exact half to the even integer on both paths; NaN gives 0; a value beyond the `ZZ64` range saturates to the `ZZ64` bounds. A numeral within half an ulp of a tie rounds as its nearest double, not as the exact rational that it denotes (P-173's tie reading, P-172).

**Conditions:** The ties are gated under walk (`tests/RoundHalfEvenRungR.fss`; the numeral guard `tests/RoundNearTieNumeral.fss`). On the compiled path no green test gates the `RR64` ties: `one_library_tests/XXXRR64FunctionsRungF.fss` fails at link on `round` under the one library (R-1000); the compiled `RR32` ties were seen only in a probe. NaN and saturation are gated on neither path: seen in probes, and read in the code (`(long) Math.rint` in `RR32.Round` and in `simpleDoubleArith.doubleRound`).

**Consequence:** A change of these natives can break the compiled `RR64` ties, NaN or saturation with no test failing, until R-1000 is fixed and its asserts run.

**Evidence:** the tests and code above; the rung's REPORT, "What landed" and "Differentials".

**Could not resolve:**
- Whether a compiled `RR64` `round` test exists under the compiler's prelude is not said; I read "by no green test" as covering both libraries. Minor.

## F-132. Overflow under walk

**Established:** Under walk, fixed-width integer arithmetic raises a catchable `IntegerOverflow` when its result does not fit, for every operation whose result can leave its type, `^`, `CHOOSE` and `LCM` included. Four kinds raise nothing: the wrapping operators (F-130); the saturating ⊞, ⊟, ⊡ and ⊠, which stop at the bounds (F-569); the low-bits conversions `narrow`, `widen`, `signed`, `unsigned` and `big` (the checked `as…` getters do raise, F-331); and the shifts `LSHIFT` and `RSHIFT`.

**Conditions:** Walk only; the compiled path is outside the fact. Its known gaps: the prelude's ranges raise where their bounds sum beyond `ZZ32` (R-453, R-1208); `^` saturates, throws an uncatchable Java exception or adds (R-523, R-524, R-525). Its `CHOOSE` raises as walk's does (F-305).

**Consequence:** Under walk, code that means to wrap or saturate uses those operators. Do not rely on the compiled `^` matching. It builds P-73.

**Evidence:** tests `tests/FixedWidthOverflowRungB.fss`, `tests/PowChooseLcmRungE.fss`, `tests/SaturatingOperatorsWalk.fss`; two reports.

**Could not resolve:** Nothing blocked me.

## F-140. The range of a size, and `Naming.sizeOutOfKind`

**Established:** A `nat` or `int` size outside its kind's range is refused by the compiled checker (a literal, or folded from literals), by walk (at run time, where it binds it to a static parameter) and by the class loader (when it would make a class at such a size), each through `Naming.sizeOutOfKind`. The ranges: `nat` 0 to 4294967295, `NN32`'s values; `int` `ZZ32`'s range; where both kinds or neither are known, either range. A size not computed (a power at a negative exponent, which `sizeOp` leaves uncomputed) or, under walk, beyond a long fits neither. All three give the same words (quoted), the loader putting the instance's name first. A size read as a value converts as a numeral does: a `ZZ32`, refused statically where the checker knows it and it does not fit, else `IntegerOverflow` where the value is made.

**Conditions:** The checker refuses an oversized size read as a value only where it is a written static argument of the unit's own generic function; inferred sizes and the other forms compile and raise `IntegerOverflow` (R-1408). Under walk, a size of 2^31 or more read as a value is a `ZZ64` (F-20, R-387); the compiled path raises. Walk keeps a long's limit and computes sizes in a long beside `Naming.sizeOp` (R-1564); the fit of a size read as a value is also in `MethodInstantiater.java:226` and `FZZ32.makeSize`; a numeral's fit to a fixed-size type stands in three tables. It builds P-40.

**Consequence:** Add a kind's bound or a refusal's words only in `Naming`. The `XXX` tests named here pass because their programs are refused.

**Evidence:** the callers at file:line; compiled and walk tests listed; three reports.

**Could not resolve:**
- "a size that it infers at the call, a method's, an imported function's or an object's, and a size written at a name of several declarations": the list's structure is unclear. I read it as: a size inferred at the call; a size written as a static argument of a method, of an imported function or of an object; a size written at an overloaded name. Unclear wording.
- "a `ZZ32` where it is a size": F-67 says that every size parameter read as a value is a `ZZ32`; "where it is a size" seems to restrict this, perhaps against a numeral coercion's static parameters (F-67). Unclear wording, minor.
- "the loader's stamp": term not defined (see F-354). Minor.

## F-366. A numeral at a call, and the more specific declaration

**Established:** On both paths, where a numeral argument fits a declaration at its default type, the call runs another declaration instead only if the numeral's own coercion reaches it and its declared parameter types lie strictly below, by subtyping. Examples: for a zero `u` of `NN32`, `NN64` or `RR32`, `u = 0` and `0 = u` are `true` and `u =/= 0` is `false`; `h = 0.5` is `true` for `h: QQ = 1/2`; `k(5)` runs `k(x: NN32)` beside `k(x: Any)`; a `case` clause `0` matches a zero `NN32`; a program's own number type compares with a numeral by its own `=`. The order is subtyping, not the coercion chapter's relation: `f(1.5)` beside `f(x: RR32)` and `f(x: RR64)` runs the `RR64` one, and `x^2` for an `RR64` keeps its integer power. A value's coercion is not ranked so. Where each of two unordered declarations needs a coercion, the one at which the numeral keeps its default runs (`1.0 s` for `s: ZZ32` checks at `RR64`'s juxtaposition). The checker makes the extra comparison only where the numeral is at a parameter not of its default type, so `i + 1` costs nothing more.

**Conditions:** Under walk, a tuple parameter is reached element by element (F-564). Departures: compiled under the prelude, `u =/= 0` at `RR32` and `RR64` (R-1059) and `u = 0` at `RR32` (R-528) are refused; under walk a numeral beside an `Any` value converts by the value's run-time type (R-1016); on both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017); compiled on the one library, a numeral at an `AnyIntegral` parameter is 'Ambiguous coercion' (R-1277); under walk two numerals do not reach a pair parameter beside `g(p: Any)` (R-1558).

**Consequence:** A model line may compare a number of any type with a numeral, and write a float numeral beside an integer value, on both paths. The subtyping order is the choice of the worker who built it, which the curator let stand without wording a decision; P-46 does not word it. If you change how a numeral chooses, check walk's dispatch cache (the report says which choices it keeps). It builds P-46's rule and P-173's.

**Evidence:** `Functionals.scala` (`numeralAttempt`, `numeralTie`, `resolved`); `OverloadedFunction.java` (`bestMatchForNumerals`, `belowByNumerals`); seven tests; the rung's REPORT.

**Could not resolve:**
- "this builds P-173's rule that a numeral at a call takes its default as the last resort": the example just before has the numeral keep its default while the other argument converts, which reads as the default being the first choice, not the last. I cannot reconcile "last resort" with the example. Two readings.
- Title, "runs, in place of the declaration that fits it at its default, only one that its own coercion reaches ...": "only one" reads as "a single declaration"; I read it as "only a declaration that". Unclear wording, minor.
- "where the declaration that fits has a numeral at a parameter that is not of the numeral's default type": a declaration does not "have a numeral"; I read it as "where the numeral argument is at a parameter whose type is not its default type". Unclear wording.

## F-378. Tuple parameters, compiled

**Established:** On the compiled path, a method parameter of a declared tuple type is passed as the tuple's elements, one JVM parameter each; a parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple instance included. Bridges join the two forms: the code generator writes a method of the boxed signature that calls the body at the tuple type with the elements; in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the elements, and an interface instantiated at the tuple declares that method, abstract. A dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the elements too. A dispatch method's arm passes a tuple the same way (F-453); both layers use one function (F-561).

**Conditions:** Limits: an object whose one value parameter is a pair (R-1055); a generic operator applied to a pair (R-1056).

**Consequence:** The shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter with bodies at a pair or a triple, compiles and runs. In a `VerifyError`, a tuple parameter appears spread in the method's descriptor.

**Evidence:** `runtimeSystem/Instantiater.java`, `visitEnd`; `CodeGen.tupleElementsMethods`; tests `compiler_tests/TupleIndexMethodCompiled.test`, `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait`, `OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`; the rung's REPORT.

**Could not resolve:**
- "the shape of the one library's arrays of rank 2 and 3 ... compiles and runs against the prelude": the prelude has no array types (skill), and the tests cited for the shape are in `one_library_tests/`. I cannot tell whether "against the prelude" is meant (a program copying the shape, compiled against the prelude) or is a slip for the one library. Two readings.

## F-380. Where a numeral converts, compiled

**Established:** On the compiled path a numeral converts where it stands. Where an expected type reaches it (a return type, a typed binding, a parameter, the typed other branch of an `if`) and that type declares a coercion from the numeral type, the checker applies the coercion to the numeral itself, and the code generator folds the result into a constant; out of range is a static error. This holds in every result position (a block's end, also after a local declaration; a `case`; a `typecase`; a `label` and its exits; a `try`; an `atomic` or `tryatomic` expression, inside the transaction) and for each numeral element of a tuple or an array literal (F-448). Where no type reaches, the results of a join meet by one rule, which also meets a type parameter's arguments (F-73), a tuple argument's elements at a tuple parameter and an array literal's elements: the narrowest among the typed values' types, the numerals' defaults and their coercion targets, of those that every typed value is substitutable for and every numeral converts into. Numerals alone meet at their narrowest default; a float numeral's tie between `QQ` and `RR64` is read as `RR64` (`k: ZZ32` beside `2.5` meets at `RR64`); where the rule finds no type, each numeral takes its default (a `String` beside `1` as a `typecase` selector reaches the `ZZ32` clause); typed values alone meet by the rule in an array literal (`ZZ32` and `ZZ64` meet at `ZZ64`).

**Conditions:** The rule holds on both libraries at a join, and on the one library at a tuple argument and an array literal. A folded quotient of integer numerals in a join is typed `QQ`, not met as a numeral (R-1452). Where no type reaches, a numeral that ends a block after a local declaration or local function takes its default, as do the numerals that end a `try` (F-440) and each element of the numeral tuples of a `case`, a `try` or an atomic expression at an untyped tuple binding. A `typecase` selector fixes no type (F-342). `tryatomic` is checked only: the code generator stops at it (R-353).

**Consequence:** A `typecase` that is a whole function body, with numeral clause values, compiles and runs. A numeral in a join with typed values gets the met type, not its default.

**Evidence:** `scala_src/typechecker/impls/Misc.scala`, `numeralAt`; `impls/Functionals.scala`, `numeralMeeting`, `resultLeaves`; some twenty-five tests; five reports and SKEPTICs.

**Could not resolve:**
- "each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding" takes its default; but a `case` with several branches is a join, which the rule above meets. I cannot tell whether such tuples skip the meeting rule, or whether the sentence covers a single branch only. Two readings.
- "so `QQ`, which numeral coercions reach, is not read as narrower than `ZZ64`": I do not see why `QQ` would be a candidate when two typed values `ZZ32` and `ZZ64` meet; the reasoning is opaque. Unclear wording.
- The skill lists an array literal as a construct the code generator has no case for, yet this entry says array-literal numerals convert and fold, and cites `one_library_tests/` tests. I could not tell whether the array-literal case only type-checks or also runs. A conflict with the skill, or a stale skill.

## F-435. Walk's load check of an object's dotted methods

**Established:** Walk's load check reads an object's dotted methods with their receiver, the type that declares each, as a first parameter, as the specification's Meet Rule for Dotted Methods reads one. For two such methods that are both generic or both without static parameters, it checks the declared domains by the No Duplicates, Return Type and Meet Rules: one inside the other must pass No Duplicates and Return Type; neither inside is valid where a method whose receiver is below both holds their overlap; else 'fails the Meet Rule'. Walk reads a generic functional method that an object holds with its parameter list without `self`, and the load check uses that list too, so for an object extending a generic trait it checks a nested pair of the trait's generic functional methods on their declared domains. An object's generic method that widens an inherited generic method's bound without `override` is refused at load.

**Conditions:** Walk only. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key and one domain share one instance, the second dropped (R-1268); a generic object is checked at a run's first instance, a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552).

**Consequence:** A library or program edit that gives an object dotted methods can be refused at load by these rules; the limits name pairs that slip through or are wrongly refused.

**Evidence:** `Constructor.java:399-403`; `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered`, `methodOverlapCovered`; `GenericMethod.getParams`; six walk tests; two REPORTs and SKEPTICs.

**Could not resolve:**
- "two of one key (F-405)": what makes two methods "of one key" is defined only in F-405. Not self-standing.
- "an extending object reads a nested pair of a generic trait's generic functional methods on their declared domains (its choice among them at a call, F-26)": an object does not "read"; I read it as "for an extending object, the load check reads". The parenthesis is opaque. Unclear wording.

## F-547. Size conditions, one evaluator

**Established:** Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`); the class loader refuses an instance whose type's condition fails. The checker decides at a call whose static arguments it infers, at a type's use and at every coercion; a condition left open at a call or a coercion passes only where an enclosing clause states the same condition; at a type's use it is left to the instance. Walk decides at each instance, and does not form a member whose condition fails there, nor count it among its name's overloads. The loader reads a type's conditions from a postfix spelling in the template's data through one reader, `Naming.readPostfix`, whose operators and comparisons are those of `Naming.sizeOp` and `Naming.sizeCompare`, the functions the shared evaluator calls; `NamingCzar` writes the spelling (`PostfixSize`); `foldSize` and `refusedInstance` go through the reader. The loader also refuses a size outside its kind (F-140). Its refusal is a `java.lang.Error`. The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size.

**Conditions:** Several of these are a worker's defaults that the curator is to decide: the rule for an open condition, the refusal's form, the ASCII operators and the exponent, and whether the overloading check should read conditions; the curator's answer may change them. Limits: a call whose static arguments are written is not decided by the checker (R-1539); a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition; under walk, a call of an inherited functional method not formed at its instance fails as no matching overload; the loader's display of a failed condition with operations on both sides is garbled (R-1563). It builds P-151.

**Consequence:** Keep every traversal of a size's spelling in `Naming`. Treat the defaults as open to change.

**Evidence:** `Naming.java:1375-1394`, `:1406-1427`; walk and compiled tests listed; four reports.

**Could not resolve:**
- "The choice a later worker would get wrong: a walk over a size's spelling anywhere but `Naming`.": in this repository "walk" is the interpreter; here it seems to mean a traversal. I read "traversal", but it can be read as walk's own handling of a size's spelling. Two readings.
- "entries of value, spelling and shown form": I read it as entries that each hold a size's value, its postfix spelling and its displayed form. Unclear wording, minor.

## F-561. Tuple spreading, one function

**Established:** On the compiled path, tuple spreading is one run-time function, `runtimeSystem/Flatten` (`tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`). It reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it. Its callers: `NamingCzar.jvmTypeDesc`'s `forTupleType`, the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod`. Every descriptor call of the code generator names its position's role, a value of `Flatten.Role`: PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, with `jvmMethodDesc` folded in (at a non-arrow, which no caller passes, it now throws). No call of `jvmTypeDesc` passes a flag.

**Conditions:** Limits: three lines keep PARAMETERS at a one-value position (`OverloadSet.java:687`, `:749`, read in the code; `CodeGen.java:8408`, R-1556); a dispatch method's parameters keep PARAMETERS per joined type (`OverloadSet.java:957`, `:969`, read in the code); three older kinds of site decide a lone tuple parameter's spread by their own tests of the syntax tree and ask `Flatten` nothing (`CodeGen.addParams` with `generateFunctionalBody`, the dispatch method's arm conditions, `evalArg`).

**Consequence:** A new position takes a role, never a flag or a second traversal of a tuple's elements; a representation rung extends `Flatten`; a new site that chooses a value's representation outside the sites the design documents name is a defect.

**Evidence:** the byte oracle across `2350a5d511` and `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes, none differing (F-354); `tests/DispatchArgumentShape.fss` under walk and compiled on the one library; the rung's REPORT and SKEPTIC.

**Could not resolve:**
- "the closure field's second form" (now gone): I do not know what the two forms were. Unclear wording, minor.
- "the sites the design documents name": which design documents is not said, in the entry or the skill, so a worker cannot check the rule. Not self-standing.

## F-563. A getter, setter or field beside a dotted method of its name

**Established:** Both paths refuse a getter, setter or field beside a dotted method of the same name among the members that a trait, object or object expression provides, its own and inherited: 'Getter/setter declarations should not be overloaded with method declarations.' The disambiguator, which both paths run, checks one body (`partitionDecls`) and the hierarchy (`checkAccessorsBesideInherited`), reporting an own declaration beside an inherited one at the own declaration's name, and two inherited ones at the type's declaration. What a type provides: each supertrait's own members and what its supertraits provide, less each one that an own declaration of the same name and number of parameters keeps from being inherited (`traits.tex`'s definition of "inherits"). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, is accepted, and `O.x` and `O.x()` run the object's own declaration; so is a settable field beside an inherited one-parameter method of another type, since name binding has no type analyzer and compares parameter lists by length (R-1557). A redeclaration along one line of the `extends` clause does not hide the member along another: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths. The library redeclares `Object`'s getters as methods 215 times (203 in `Library/FortressAst.fss`), which this reading accepts and a reading over every member of every supertrait would refuse.

**Conditions:** Whether the accepted redeclarations break "Getter names may not overlap ordinary method names" (`traits.tex:555`) is the curator's to decide (R-1513).

**Consequence:** Name binding's set of what a type provides is computed by count of parameters; it is not the checker's `STypesUtil.providedAndOverridden`, the code generator's `allMethodsNotReplaced` or walk's `Constructor.checkOverrides`.

**Evidence:** `ExprDisambiguator.scala:961-997`, `:1011-1046`; `STypesUtil.scala:2311-2342`; walk tests `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, refused under walk and by `fortress compile` on either library; `compiler_tests/TypecaseBinderMethodCall.fss`; the judge's ruling; the rung's REPORT.

**Could not resolve:**
- "The choice a later worker would get wrong: what a type provides at name binding is read here by count, beside ...": no wrong choice is named. I guess it is "do not assume that name binding's set equals the checker's, the code generator's or walk's". Unclear wording.
- "`compiler_tests/TypecaseBinderMethodCall.fss`, whose `SidedFlagged` inherited `getter side()` beside `side(n: ZZ32)`, respelled `tag`, every value kept": I cannot tell which of the two was respelled `tag`, and only infer that a team test was changed to stay valid. Unclear wording.

## F-564. Walk's choice of a declaration at a call

**Established:** Under walk, of the declarations that apply to a call without coercion, `OverloadedFunction.moreSpecificDeclaration` compares the domains as `atCall` reads them at the call: a varargs parameter at its expansion to the call's arguments; one tuple parameter as its elements; two plain dotted methods as their receiver beside their parameter type taken as one tuple. Of declarations that apply only with coercion, `coercedMoreSpecific` compares two such dotted methods' receivers first. A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters, but only where each element that the pair type does not take as it is is a numeral (or such a tuple), so a value beside the numerals does not convert to reach it. So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`; `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)`, but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`; and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, whether walk analyses the program or loads it from its cache.

**Conditions:** Walk only. Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic one-parameter declaration beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call as ambiguous (R-1553).

**Consequence:** A dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple (`Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. It builds P-46's exception for a numeral's own conversion, and P-181.

**Evidence:** `OverloadedFunction.java:2996-3044`, `:3205-3221`, `:3517-3566`, `:3622-3633`; `Overload.java:43-52`; tests `tests/VarargsExpansionDispatch.fss`, `tests/NumeralMostSpecificWalk.fss`, `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`; the rung's REPORT and SKEPTIC.

**Could not resolve:**
- "the compiled checker refuses the dotted call as ambiguous (R-1553)": I assume it is the `x.m(n, n)` call; the entry does not say which. Minor.

## F-567. The comparisons' meet, `SQCAP`

**Established:** The one library names the comparisons' meet `SQCAP`: on both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan`, the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP`. `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths. `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none; every renamed use is fully parenthesised, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`ComparisonTest1OneLibrary.test`), and `library_tests/Comparison.test` runs `ComparisonTest2` alone. ComparisonTest1's run fails at `:28` (`LessThan.asExprString` is `no expression for LessThan`, R-1559) and at `:33-36` (`asDebugString` is `a LessThan: LessThan`, R-363); its other 56 asserts pass on both paths.

**Conditions:** R-1559 is open; R-363 is the curator's to decide. The lazy meet (`a SQCAP (fn (): Comparison => b)`, `a SQCAP: b`) is refused compiled under the one library: its api lacks the declaration that its component has (R-1561). Compiled against the one library, an extent range's `CMP` dies at class load (R-1562), so extent ranges' meets run only under walk. The compiled values of the 16 `SQCAP` asserts were seen only in a probe copy.

**Consequence:** Add `run` to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled. Spell the meet `SQCAP`. It builds P-189.

**Evidence:** `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure), under walk and in step 7; `ComparisonTest1OneLibrary.test`; library and parser file:line citations; the rung's REPORT.

**Could not resolve:**
- "its run stopping at ... and then at `:33-36`": a run that stops cannot stop again; I read it as two groups of failing asserts, the run going on after the first. Unclear wording, minor.

## F-569. The saturating operators and the prelude's spellings

**Established:** The one library declares the specification's saturating operators on `ZZ32`, `ZZ64`, `NN32` and `NN64`: binary `BOXPLUS` (⊞), `BOXMINUS` (⊟), `BOXDOT` (⊡) and `BOXTIMES` (⊠), and prefix `BOXMINUS`; each is abstract on `Integral` and bound by `builtinPrimitive`, beside its wrapping sibling, to its type's saturating helper of `nativeHelpers/`, the one that the prelude binds. On `ZZ` each is the plain operation. The compiler's prelude now spells them as the specification does: box saturates, dot wraps, `BOXTIMES` and `DOTTIMES` replace `BOXCROSS` and `DOTCROSS`, over helpers it already named; the compiled tests of these operators (89 lines in nine programs) were respelled so that each asserts the same meaning under either library. The unsigned saturating products decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0, and `NN32`'s saturates where the 64-bit product reaches 2^63; this holds under walk, compiled on the one library and under the prelude.

**Conditions:** No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library now declares at top level, as `BOXTIMES`, passed for an `opr` parameter, fails with 'Failed to find any matching overload', where it failed with '** bug! Expect all oprefs to be top level' (R-1519). F-32 gives the count of bindings that name a helper.

**Consequence:** Box means saturating and dot means wrapping, under either library; a test of them means the same on both. It builds P-73 and P-38.

**Evidence:** file:line citations in both libraries and the prelude; tests `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW`, `library_tests/Integer.test` under the prelude; the rung's REPORT, SKEPTIC and JUDGE.

**Could not resolve:**
- Conflict with the skill I was given: `references/compiler.md` says the prelude's `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap, its `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, and it declares no `DOTTIMES` (R-348). This entry says the reverse holds now. I take the entry as current and the skill as stale, but a worker with only the skill would get this wrong.
- "`NN32`'s saturates where the 64-bit product reaches 2^63": for two `NN32` values I expect saturation above 2^32 - 1. I cannot tell whether 2^63 is the intended threshold, or a defect that the entry records as mirroring the overflowing sibling. Unclear wording, or a defect not named.
- "an operator ... for an `opr` parameter": I read it as an operator passed as the static argument of an `opr` static parameter. Minor.

## P-38. The prelude's defects, where a piece moves into the one library

**Decided:** The compiler's prelude is not repaired in general, since the switch-over deletes it; but a piece of it that moves into the one library must be correct, so that piece's defect is fixed in the prelude. The saturating and wrapping operators are such a piece: the one library declares them over the helpers that the prelude binds, and their compiled tests move onto it. So the prelude's spellings took the specification's meaning (box saturating, dot wrapping; `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`), each over a helper the prelude already names, and the compiled test lines that asserted the swapped meaning, in nine programs, were respelled once. A helper of `nativeHelpers/` that the one library binds is fixed for the one library, and the prelude's value moves with it (F-313).

**Applies:** to prelude pieces that move into the one library, and to helpers that the one library binds. Not to the rest of the prelude: its `Maybe` block and its `REM` guard `if other = -1 then 0` stay as landed until the prelude is deleted, and their tests stay.

**Requires:** Do not repair other prelude text. Fix a moving piece's defect in the prelude's text, and a shared helper in its Java. Respell a test line that asserted the old meaning once, keeping its value. Then (see below) the switch-over batch finds the compiler tests that bind `shift`, which becomes a reserved name.

**Unfinished:** `ZZ64`'s compiled shift (R-381); the specification's `shift` on the compiled path (R-383); the promotion of `XXXShiftDeclRungI`; the search for compiler tests that bind `shift`.

**Could not resolve:**
- "Then `ZZ64`'s compiled shift closes (R-381) ...": "Then" follows "until the prelude is deleted". I read it as "once the prelude is deleted, at the switch-over", but it can be read as "once these operators are fixed". Two readings.
- Why the `Maybe` block and the `REM` guard are named is not said: known defects deliberately left, or pieces that do not move into the one library. Unclear.

## P-163. `Char`'s `asExprString`

**Decided:** `Char`'s `asExprString` writes, for every code point, a text that the parser reads back as the same character, in the compiled helper's form, completed. `nativeHelpers/simpleChar.charToExprString` escapes `"` and `\` as `'\"'` and `'\\'`; writes a printable character as itself with its code, as `'é 00e9'` (the redundant form Steele built in 2011); and writes the code alone where the parser cannot read the character: the controls, U+201C, U+201D, U+2028, U+2029 and the surrogates. Walk's binding (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:419`) names that helper (P-58), so both paths write the same text. The parser tries its longer choices of hexadecimal digits first (`parser/Literal.rats:460-466`), so a six-digit code reads back. The specification's list of character-literal forms is revised in the revision form (P-96) to name the redundant form, with an Appendix I entry. Why: the library's contract ("will equal self") holds at every code point only with the code alone or with this form; this form is the team's later word; peers write a printable character as itself.

**Applies:** to `Char.asExprString` on both paths, at every code point. The text changes at about 2K code points compiled, and at every code point outside printable ASCII under walk; no library code, suite test or model line calls it.

**Requires:** one helper for both paths; keep the parser's order of hexadecimal digits; write the code alone for any character the parser cannot read.

**Unfinished:** I cannot tell; the entry is in the present tense throughout.

**Could not resolve:**
- Whether the helper's completion, walk's binding, the parser's order and the specification's revision are all done, or are what the decision asks for. Two readings (a decision or a state).
- "with his own two escape cases reached": I cannot tell what "reached" means here (exercised by tests? covered by the form?). Unclear wording.

## P-188. `CONVERSE`

**Decided:** The comparison's flip, the operator that turns `a CMP b` into `b CMP a`, is named `CONVERSE` in the one library, and its name `INVERSE` is renamed everywhere ("rename INVERSE to CONVERSE everywhere"). The grounds: Steele renamed it in the compiler's prelude in 2011, with its rule stated; the specification names neither; in mathematics the converse of a relation swaps its operands, and an inverse undoes an operation.

**Applies:** to the comparison flip in the one library and its uses (about 33 outside the compiler's files).

**Requires:** spell the flip `CONVERSE`; no `INVERSE` for this operation.

**Unfinished:** not stated for the rename itself. With P-189, `one_library_tests/ComparisonTest1.fss` compiles and links on the one library; its run stops at its `asExprString` asserts (R-1559) and its `asDebugString` asserts (R-363).

**Could not resolve:**
- "everywhere": whether it covers only this operator's uses, or every `INVERSE` in the tree, and whether `explorations/` is left out, as F-567 says for `SYMMETRIC_PARTIAL`. Unclear wording.
- Whether the rename is done: F-567 records `SQCAP`'s rename as built, but no entry in this file records `CONVERSE`'s. Unclear.

## P-189. `SQCAP`

**Decided:** The comparisons' meet, which combines two comparisons axis by axis, is named `SQCAP` (⊓) in the one library, and `SYMMETRIC_PARTIAL` is renamed everywhere ("I concur with the recommended option 3: Rename SYMMETRIC_PARTIAL to SQCAP everywhere"). `LessThan SQCAP EqualTo` is `LessThan`; `LessThan SQCAP GreaterThan` is `Unordered`. The compiler's prelude already declares it so, and the one library already names the `Maybe` types' meet `SQCAP`.

**Applies:** to the comparison types' meet, to `Library/RangeInternals.fss`, whose ranges compare their corners by it, and to every use.

**Requires:** spell the meet `SQCAP`.

**Unfinished:** `ComparisonTest1`'s run stops at its `asExprString` asserts, which the prelude's `Comparison` answers by its name and the one library's does not (R-1559), and at its `asDebugString` asserts, which expect the prelude's form (R-363). F-567 adds the lazy meet (R-1561) and the extent ranges (R-1562).

**Could not resolve:** Nothing blocked me.

## P-73. Overflow, wrapping and saturating operators

**Decided:** Under walk, fixed-width integer arithmetic raises `IntegerOverflow` when its result does not fit: also on the unsigned `NN32` and `NN64` (a subtraction below 0 on `NN32` raises), and for every operation whose result can leave its type, `^`, `CHOOSE` and `LCM` included. The specification's dotted operators wrap: ∔ `DOTPLUS`, ∸ `DOTMINUS`, ⨰ `DOTTIMES`. Its boxed operators saturate: ⊞ `BOXPLUS`, ⊟ `BOXMINUS`, ⊠ `BOXTIMES`, with ⊡ `BOXDOT` a second spelling of saturating multiplication. This meaning and these spellings hold on both paths. The prelude's reverse meaning and its names `BOXCROSS` and `DOTCROSS` (R-348), from Steele's commit `9ce7d8189b`, which states no reason, are read as a mistake. Why: the symbols carry the meaning (a result held inside the box, a dot showing the result escaping); multiplication is the one operation whose symbol exists boxed and dotted; the team's 2012 restart keeps these paragraphs; the compiled path already raised for addition, subtraction, multiplication, division, negation and absolute value on `ZZ32` and `ZZ64`.

**Applies:** raising, to fixed-width integer types under walk; the operators' meaning and spellings, on both paths. On the compiled path the rule holds as the specification's (P-25).

**Requires:** code that means to wrap uses the dotted operators, fully parenthesised, since the specification states their precedence only among the three. The one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58).

**Unfinished:** the compiled path departs at `^` (R-523, R-524, R-525). F-569 adds that no unary ⊞ or ∔ exists (R-429).

**Could not resolve:** Nothing blocked me. (The skill's `references/compiler.md` still describes the prelude's reversed spellings; see F-569.)

## P-184. Rank-3 array literals

**Decided:** A rank-3 array literal fills its indices as the team's code does: index 0 is the row, index 1 the position along the row, index 2 the plane. `[1 2; 3 4;; 5 6; 7 8]` holds 2 at `[0,1,0]` and 5 at `[0,0,1]`. A rank-2 literal's indices stay as they are, and the dimension that `;;` adds is the last index. The planes-first reading is not taken. Why: the team's code agrees at rank 3 (Maessen's `tests/array3test.fss`, `Array3.asString`, the tests `arrayTest2` and `BadBounds`), the specification does not speak there, and walk builds it.

**Applies:** to rank-3 array literals.

**Requires:** keep this layout; the specification gains a sentence for rank 3 in the revision form (P-96).

**Unfinished:** the specification's sentence, if it is not yet written; the compiled path, where the skill lists an array literal as a construct the code generator has no case for.

**Could not resolve:**
- "it gains a sentence for rank 3 in the revision form": whether the sentence is written or owed. Two readings.
- The entry does not say what the compiled path does with a rank-3 literal. Not stated.

## P-197. Type aliases

**Decided:** Type aliases are built as the Working Draft defines them: `type IntList = List[\ZZ64\]` may take static parameters, may not be recursive, makes no new type, and is expanded before type checking (`Specification/basic/types-vals-vars.tex`, "Type Aliases"); the specification itself spells its byte so, `type Byte = BinaryWord[\3\]`. The team's 2012 restart commented that section out with no reason given anywhere; the curator takes the Working Draft's section, as a test of whether the original design holds ("We should do this. ..."). The one library declares the double-struck spelling of each of its number types as an alias: `ℤ32` for `ZZ32`, and `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32`, `ℝ64`, and each later number type's, as `ℤ8` for `ZZ8` (P-196). Why: the representation work is weighed against the whole specified design, and the specified types are spelled through aliases.

**Applies:** to the language's type aliases, and to every number type of the one library, present and later.

**Requires:** build aliases to the Working Draft's section; give each new number type its double-struck alias; do not drop aliases on the strength of the 2012 restart.

**Unfinished:** not stated. The skill says that a phase already expands each type alias and that both paths compare an api's aliases with its component's, so part is built; the entry does not say what is left (static parameters? the refusal of a recursive alias? the double-struck aliases?).

**Could not resolve:**
- Whether "The one library declares ..." describes the library now or what it must do. Two readings.
- "with the weighing of the specified types" (title): I understood it only from the curator's quote, as "testing the specified design rather than assuming it". Unclear wording, minor.
- "the Working Draft": I take it to be the specification under `Specification/`; the skill does not name it. Minor.

## Across the entries

- F-565's rule of what counts as "named" means that a test named bare after a `compiler_tests/...` path in a list may have moved to `one_library_tests/`. Several entries here name tests that way, so the folder of a bare-named test cannot be trusted from the entry alone.
- "walk" names the interpreter in this repository, and F-547 and F-561 also use it for a traversal ("a walk over a size's spelling", "a second walk over a tuple's elements").
- An `XXX` test that holds a correct refusal (green because its program is refused) differs from the skill's definition of an `XXX` test as a recorded defect. F-140 says so; F-48 and F-250 use such tests without saying so.
- The skill's `references/compiler.md` describes the prelude's wrapping and saturating operators the old way (R-348); F-569, P-38 and P-73 say the prelude now spells them as the specification does.
- The skill's `references/compiler.md` lists an array literal as a construct the code generator has no case for; F-380 and P-184 do not say how that fits with their array-literal claims.
- "stamp" (F-354, F-140) is used without a definition.
- Several positions (P-163, P-184, P-188, P-197) are worded in the present tense, so I could not tell what is built from what is owed.

## Verdicts

- F-557: clear (minor wording: "task trace", the rule stated as a fact).
- F-32: mostly clear; "live" and "owner" undefined; 449 and 430 do not reconcile.
- F-48: "a static parameter beside another argument" has two readings; an `XXX` test gates a correct refusal without saying so.
- F-67: blocked: "a call that leaves a size unknown is refused" against P-40's "an error only when it reaches a type, a name or a value".
- F-87: clear.
- F-250: clear (one hard-to-parse evidence phrase).
- F-308: clear (cites the skill, which `records.md` forbids).
- F-320: clear.
- F-408: partly blocked: "on its declared arrow", "arrows without a declaration", "`self` at one position", "a tie that the type's other coercions cover"; the "three narrow cases" are only in the report.
- F-496: clear.
- F-522: blocked: does the 90.3 % count the 112 programs that still failed outside the cascade?
- F-562: blocked: the title says the refused call "writes its static arguments"; the body says such a call compiles.
- F-97: clear.
- F-354: partly blocked: "stamp", "the frames fix", "the probe's registry", "the landed registry", "that trial", code generator terms undefined; the title overstates "wherever the source sits"; too many subjects.
- F-565: mostly clear; 463 JUnit cases against 'OK (522 tests)'; its naming rule makes bare test names in other entries unreliable.
- F-566: clear.
- F-122: clear.
- F-132: clear.
- F-140: mostly clear; the list "a method's, an imported function's or an object's" is ambiguous.
- F-366: blocked: "default as the last resort" against the example where the numeral keeps its default.
- F-378: blocked: "compiles and runs against the prelude", where the prelude has no arrays and the tests are one-library tests.
- F-380: partly blocked: `case` and `try` numeral tuples taking defaults against the join rule; the `QQ` remark; array literals against the skill's code-generator wall.
- F-435: partly blocked: "two of one key" needs F-405; "an extending object reads" unclear.
- F-547: mostly clear; "a walk over a size's spelling" reads two ways.
- F-561: mostly clear; "the design documents" are not named; "the closure field's second form" unclear.
- F-563: mostly clear; the "choice a later worker would get wrong" names no choice; which method was respelled `tag` is unclear.
- F-564: clear.
- F-567: clear.
- F-569: partly blocked: conflicts with the skill's account of the prelude's operators; the `NN32` threshold of 2^63 is unexplained.
- P-38: mostly clear; "Then" (when the shift work happens) reads two ways; why the `Maybe` block and `REM` guard are named is not said.
- P-163: blocked on what is built and what is owed; "his own two escape cases reached" unclear.
- P-188: partly blocked: the scope of "everywhere", and whether the rename is done.
- P-189: clear.
- P-73: clear.
- P-184: partly blocked: whether the specification's sentence is written; the compiled path not stated.
- P-197: partly blocked: what is built and what is left; "declares" as state or requirement.
