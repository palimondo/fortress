<!-- What the clean-up batch of the compiled path should hold, 2026-12-24, for the planning after climb batch 44 and before the unboxing (P-33, P-204, P-205): everything on record as known and undone, put against the code of `main` at `3a29988923`, as one list without doubles; a ranking by what later work rests on, with a proposed batch of 18 rungs in three runs and the line below it; which pieces edit the same methods and which can move forward; seven probes and one question for the curator, ready to hand out; what is left out and why. Found: of the 22 items of `architecture-debt-2026-12-22/RANKED.md` two have landed and three are begun; seven rows about which methods a class holds were filed in two days, one of them a silent wrong choice, so that piece ranks right after the calls' own; the table of representations waits for review-queue item 711, not for code. Read only: nothing was built and no program was run. -->

# The clean-up batch: what it should hold, 2026-12-24

**The answer in short.** Three runs, 18 rungs, about 19 by size. Run 1 puts up the guards and has each fact made in one place. Run 2 has every reader ask there. Run 3 gives the code generator the four places into which the unboxing rules go. Two probes can start at once and four should start from run 2's tree. One question is really the curator's: review-queue item 711.

**How to read it.** Line numbers are those of `main` at `3a29988923`, before run 2 of climb batch 44 landed; run 2 will move many. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. What stands here about the code was read, not run. Sizes are judged. The old list is `architecture-debt-2026-12-22/RANKED.md`, called RANKED here; "RANKED 3" is its item 3.

**Words**
- **Entry**: the JVM method in which a declaration's code stands: its class, name and signature.
- **Row**: a line of the gap ledger, `R-1464`. **Closed by reading**: the code says that the piece should close the row; a test must show it.
- **Oracle**: the tool that compiles a fixed set of programs before and after a change and compares every class file.
- **Class check**: `explorations/coordinator/tools/link-check/`, which reads class files and reports each call, field or method that does not fit.
- **C1, C2a …**: the rungs of the unboxing, `explorations/representation-design/00-rungs.md`.

## 0. What has changed since RANKED was written

| RANKED | on `main` now |
|---|---|
| 1, class files that do not fit | The tool has landed. No step of the gate calls it, and it does not read the compiled suites' programs. |
| 2, slow class making | Landed, up to the first error of a failed class and the array factories, which are run 2's rung K. |
| 3, 4, 6, 7, 8, 9, 10, 11, 13, 17, 18, 20, 22 | Open as described. Differences are named at the pieces below. |
| 5, a component publishes its facts | Landed with the store of components. Missing: the fields of a value type, the headers of classes, and the check at `run`. |
| 14, an expression checked twice | First step landed: the choice is a module, `DeclarationChoice.scala`, and its answers are kept. |
| 19, static state | The leaks are cured. Left: the settings that the store's names must hold. |
| 21 | b is closed by the store; a, c, d, e, f are open. |

**What run 2 of climb batch 44 takes**, so that this list does not: R-1166, R-1080, R-1679 (rung P); R-1604, R-1608, R-1609, R-1620, R-340 (A); R-1641, R-1640, R-1638 (F); R-1631, R-1632, R-1633 (Z); R-1602, R-1603, R-1678, R-1686, R-1067, R-1637, R-1645 (G); R-1514, R-1648, R-1650, R-1651, R-1652 (W); R-1495, R-1592 (M); R-1605, R-1606, R-1656, R-1657 (E); R-1681, R-1654, R-1676, R-1677 (B); R-1468 (K). If a rung of it fails, its rows come back: G's belong to pieces 9 and 10, M's must land before C1, P's before piece 4.

## 1. The list

Pieces 1 to 18 are the proposed batch, in its order. Pieces 19 to 31 are below the line, in the order in which I would take them. "Gives" says who gains.

### Before the batch: the class check in the gate (0.25, tool work)

The class check is called by no step, so a mistake in a class that no program reaches still lands. It should read the libraries, the three model programs and the programs of the compiled suites, between `testFast` and `testSystem`, where the suites' jars still stand (`batch-44-review.md`, "Ready"). `known.tsv` loses its lines for R-1603 and R-1495 after run 2. It guards pieces 3, 9, 10, 14 to 17, so it should stand before run 1.

### Run 1: guards, and the facts made in one place

**1. The compiler reports all its errors, and answers for one stage.** (RANKED 11)
- *Today.* The first declaration that the code generator refuses ends the compile: `sayWhat` is called at 64 places in 49 methods of `CodeGen.java`, and nothing catches it. `checkCompilationUnit` (`compiler/StaticChecker.java:164-300`) returns early at five points. So the two tools that count errors carry patched copies: `tools/distance/shadow-patch.py` patches five classes by their text, and the count stage keeps a copy of `StaticChecker`. A rung that changes a patched line breaks the gate.
- *After.* The code generator goes on after a refused declaration, reports all of them and writes no jar. The checker's stages are a list, each with what it needs. One function gives each command its settings. Both copies are gone.
- *Gives.* Every later rung: the text of `CodeGen.java` and `StaticChecker.java` becomes free. A programmer sees all errors.
- *Size* 1.5. *Design* known: the patch's `try` around each declaration has run at every gate.
- *Files.* `compiler/StaticChecker.java`, `Shell.java`, `compiler/phases/{TypeCheckPhase,CodeGenerationPhase}.java`, `CodeGen.forComponent` and `sayWhat`; `tools/distance/`, `tools/checker-count/`.
- *Held by.* A test with two refused declarations and both messages; the distance and the count equal to those of the patched tools on one tree; oracle.

**2. The checker writes down which declaration a call chose.** (RANKED 3, first step)
- *Today.* The checker knows the declaration and drops it. A method call keeps a schema only (`Functionals.scala:2084-2107`); one place passes `None` with the team's note "DRC break here, None is wrong" (`:1970`); a field read (`Misc.scala:376-380`) and a setter (`Operators.scala:500-504`) keep a type.
- *After.* `FieldRef`, `MethodInvocation` and the setter's form hold an `Overloading` with the declaration's unambiguous name, as a function call does (`astgen/Fortress.ast:802`, `:981`, `:1751`).
- *Gives.* The unboxing: a call can ask whether its target takes a bare `double`. The language: about a dozen rows, through piece 9.
- *Size* 0.5. *Design* needs probe 1, for two details: what names a getter that the compiler made from a field, and which declaration is meant when api and component both declare it.
- *Files.* `Fortress.ast`, `impls/Functionals.scala`, `impls/Misc.scala` (field read), `impls/Operators.scala` (setter), `STypesUtil.rewriteApplicand`, `KeptChoice.scala` (a kept answer must keep the field), `ExprFactory`, `DesugaringVisitor`.
- *Held by.* Oracle with no difference; the count and the distance unchanged; a check in piece 6 that no call lacks it.

**3. One function says what a declaration's entry is.** (RANKED 3, second step)
- *Today.* A signature is computed at 35 lines in 28 methods of `CodeGen.java` and at 14 lines in 9 methods of `OverloadSet.java`; `NamingCzar` has nine forms of `jvmSignatureFor` (`:1081-1245`); the class of a generic function and the name of a generic method are put together at 16 more lines each.
- *After.* One function takes a declaration and an instance, and answers class, name, signature, kind of JVM call, and the form in which each parameter and the result travel, today always a box. The writers of methods and the arms of dispatch methods ask it.
- *Gives.* The unboxing: here an unboxed entry is added once (C2a and every rung after it).
- *Size* 1. *Design* needs probe 1.
- *Files.* `NamingCzar`'s signature family; `OverloadSet`'s nine methods; in `CodeGen` the writers only: `generateFunctionalBody`, `functionalMethodWrapper`, `generateGenericFunctionClass`, `generateTraitDefaultMethod`, `emitOrphanedFunctionalMethods`, `forObjectDeclPrePass`, `apiDeclarationAbove`, `staticBodySig`, `forFnExpr`, `localFunctionClosure`, `emitRttiField`, `RttiClassAndInterface`, `dumpTraitMethodSigs`. The callers are piece 9's; `generateForwardingFor` and `tupleElementsMethods` are piece 10's.
- *Held by.* Oracle; class check; a JUnit test of the function.

**4. One evaluator of arguments in place of five.** (RANKED 4)
- *Today.* `genParallelExprs` (`CodeGen.java:2718`), `forExprsSerial` (`:7020`), `evaluateSubExprsAppropriately` (`:7098`), `evalVarargsArgs` (`:9261`) and `evalArg` (`:9402`), with `pushTupleBoxed` (`:9026`) beside them. RANKED counted four. `evaluateSubExprsAppropriately` and `evalVarargsArgs` do not call `receiveAt`, so a cast that the others make is left out there. `paramCount` is a field that evaluators set and others read (19 lines, 8 methods).
- *After.* One evaluator takes the arguments with the entry's parameters, and returns what it left. `paramCount` is gone.
- *Gives.* The unboxing (C2a): the place where an argument is boxed or not. Rows by reading: R-917 and R-1056, a tuple as an operand.
- *Size* 0.5. *Design* known. The two missing calls of `receiveAt` change behaviour, so each gets its test first (P-204).
- *Files.* The six methods above, `forOpExpr`, `emitFnApp`, `resolveMethodAndSignature` and `forFnRef` where they touch `paramCount`. After run 2's rung P, which edits `evalArg`.
- *Held by.* Oracle, with the differences of the two repaired places named; the two tests.

**5. The run time stands without the compiler, and stamping is a function.** (RANKED 9)
- *Today.* `runtimeSystem/InstantiatingClassloader.java:40-43` imports `NamingCzar`, two writers of the code generator and `SignatureParser`; `Naming.java:24` and `MainWrapper.java:15` import from the compiler too. A hello program loads about a thousand classes of the syntax tree (RANKED 9). Making a class from a template cannot be tested without a class loader, though `readAndExpandGenericThing` nearly takes bytes and returns bytes.
- *After.* No class of the run time names the compiler, the checker or the tree; a test over the built classes refuses such a use. Stamping is a function from bytes and arguments to bytes.
- *Gives.* The unboxing: C1's table must be read by the run time and must not drag the checker in; L1's pass hooks into the stamping function and can be tested alone. Start-up time of every program.
- *Size* 1.5. *Design* known. The compiler may go on using the loader's 14 static members: that direction is right, and moving them would touch lines of pieces 3 and 4.
- *Files.* `InstantiatingClassloader`, `Naming`, `MainWrapper`, `MethodInstantiater`, `ManglingClassWriter`, `ManglingMethodVisitor`, `SignatureParser`. After run 2's rung K, and Z for `Naming`.
- *Held by.* Oracle, stamped classes included; the test over the classes; a JUnit test that stamps one template.

**6. A check of the checked tree, and the typecase's type written right.** (RANKED 8, first half)
- *Today.* What later phases may rely on is written nowhere. One assertion looks at seven kinds of node (`StaticChecker.java:277-278`, `STypesUtil.scala:2775`). A typecase gets a raw union as its type (`Misc.scala:729`), and the code generator works round it in `castToTypeBelow` (`CodeGen.java:9495`).
- *After.* One walk over the tree says for each node what it must hold: a normal type, no inference variable, a chosen declaration. It runs after the check and after the desugaring. At first it counts, and refuses only the kinds whose count is zero.
- *Gives.* The unboxing: its rules read a type at every expression, and a wrong type would give a wrong number instead of a crash. R-1479 closes. R-1012, R-1430 and R-1489, which die at the run, would be reported at the line.
- *Size* 1. *Design* known; probe 6 counts beforehand, which fixes what the rung can refuse.
- *Files.* A new class; the body of `STypesUtil.assertAfterTypeChecking`; one call in `DesugarPhase`; `Misc.scala`'s typecase. Not `StaticChecker.java`, which is piece 1's.
- *Held by.* Its own JUnit test on broken trees; the count printed at the gate; oracle, with the typecase's casts named.

**7. A native operation is a node of its own.** (RANKED 7, first half)
- *Today.* The parser turns `builtinPrimitive("…")` into an import of Java and a call (`Parser.java:157`, `:329`, `compiler/BuiltinPrimitiveRewriter.java`). Later parts take the made-up name apart again: `NamingCzar.java:379-508` and `:1912-1926`, `CodeGen.java:5720`, `ForeignJava.java:486`, `:514`, and since run 1 also `FactsPublisher.java:328-333`. The rewrite misses a local function and a component with a grammar, and parses each component three times (R-883).
- *After.* The tree holds a node with the operation's text, the named helper, and its types. The checker has one rule that sets the Fortress type against the helper's Java type. The wrapper classes stay for now and are written from the node.
- *Gives.* The unboxing: C2a's template reads the node; SA's two readings of the array store get their one home; piece 16 can follow. Rows by reading: R-849, R-865, R-884, R-885, R-886, R-883.
- *Size* 1. *Design* needs probe 5. The curator gets one line about it (section 4, "Told, not asked").
- *Files.* `Parser.java`, `BuiltinPrimitiveRewriter.java`, `Fortress.ast`, `impls/Decls.scala`, `NamingCzar`'s foreign tables, `FactsPublisher.java`, `ForeignJava.java`, `CodeGen.functionalRefToPackageClassAndMethod`.
- *Held by.* The four rows' tests, first; a refused helper of a wrong type; oracle for the rest.

**8. Dead code, read by P-210.** (RANKED 22) *Decided since, otherwise than below:* `coordinator/PLAN.md`, "The team's unused code", by the study `perf-probes/dead-code/REPORT.md`. Eight pieces go; `LocalGetterSetterEnv` stays, and the others named here wait for a rung in their file.
- *Today.* RANKED §9 lists it. By P-210 a piece of the team's goes only where its idea lives on.
- *After.* These go, since what replaced them is in the tree: `overloading/OverloadingChecker.scala`, `FValueHandle`, `TransactionRecord`, `ReturnTypeChecker`, `LocalGetterSetterEnv`, `FortressForeignAdapter`, `HasSomeExtraState`, `ArrowTypeTail`, `SParallelismAnalyzer`, `simplePrintArgs`, `simplePrintResult`, `NodeSpanEquals`, `SpanGetterVisitor`. These stay: `DottedMethodRewriteVisitor`, `KindEnvWalker`, `AssignmentDesugarer`, `codegen/Common`, `HygienicRenamer`, `JavaDBRepository`, `linker/`, `bin/comp`. `Unbox.java` waits for C1, the bytecode optimizer for the unboxing.
- *Gives.* Nobody directly. Fewer files to move and to read.
- *Size* 0.5. *Design* known for the list above; the worker reads the rest of RANKED §9 for its ideas and reports what stays.
- *Files.* The files named. *Held by.* The build, the suites, oracle.

### Run 2: every reader asks there

**9. Each kind of call asks piece 3's function.** (RANKED 3, last step)
- *Today.* The code generator finds the declaration again, in about a dozen ways and often by text: `coveredApiGenericCallTarget` (`CodeGen.java:2387`), `coveredApiCallTarget` (`:2430`), `resolveMethodAndSignature` (`:2488`), `genericMethodFinderName` (`:3967`), `declarationAt` (`:5394`), `receiverOfTemplate` (`:5540`), the block that the team called AMAZING HACK (`:5648-5672`), `functionalRefToPackageClassAndMethod` (`:5710`), `emitBodyGivenBy` (`:8590`), `genericMethodTakesOneParameter` (`:8973`), `callTakesTupleBoxed` (`:8997`), `intersectionMethodOwner` (`:9077`), `typeVariableMethodOwner` (`:9116`), `varargsCallDispatches` (`:9325`), and `DeclarationChoice.selfDeclaration` (`DeclarationChoice.scala:518`) by source position.
- *After.* Each asks about the declaration that piece 2 wrote; the searches are deleted.
- *Gives.* The unboxing (C2a, C3). Rows by reading: R-594, R-1013, R-1035, R-1257, R-1308, R-1421, R-1422, R-1489, R-1498, R-1572, R-1574, R-537. Since run 2 casts a receiver to its bound's trait, the loader's guess between a class call and an interface call (`MethodInstantiater.java:248-300`) probably has no work left and can go too.
- *Size* 1.5. *Design* by probe 1. *Rests on* 2 and 3.
- *Files.* The methods above, `methodCall`, `forMethodInvocation`, `callStaticSingleOrOverloaded`, `callGenericCover`, `genericTemplate`, `assumedReceiverCall`, `assumedArgumentsCall`, `openedSizeCall`, `generateHigherOrderCall`, `forFnRef`, `forFunctionalRef`, `for_RewriteFnApp`.
- *Held by.* Oracle; class check; each row's test first, as steps of their own after the consolidation.

**10. One plan of a class's methods.** (RANKED 6, the code generator's half)
- *Today.* Seven passes each decide some of a class's methods: `dumpMethodChaining` (`CodeGen.java:1156`), `overrideBridges` (`:1434`), `laterSupertraitBridges` (`:1482`), `tupleElementsMethods` (`:1569`), `narrowingBridges` (`:1697`), `dumpOverloadedMethodChaining` (`:1883`) and the dispatch methods. Six functions write a method that only passes a call on, and the class writer drops doubles at the end. The passes do not know of each other, so each new shape needs a repair in one of them.
- *After.* One plan names each slot, a name with a signature, and what stands in it: a body, a call passed on, a dispatch. One writer writes it. The passes are gone.
- *Gives.* The unboxing: half of the library's methods only pass a call on (RANKED 6), and each that takes or gives a number gets an unboxed twin; a forgotten one is an `AbstractMethodError`. The language: twelve open rows. RANKED counted five open rows: R-724, R-1106, R-1230, R-1464 and the contested R-1244. Seven more were filed on 12-22 and 12-23: R-1623, R-1675, R-1687, R-1688, R-1695, R-1696 and R-1697. R-1688 runs the wrong body in silence. The last five have no line on PLAN. R-1354, R-1389 and R-1486 may belong here too.
- *Size* 2, soft: first the plan with no difference, then the rows, each with its test first. If time runs out, rows stay, not passes.
- *Design* needs probe 2. *Rests on* 3.
- *Files.* The seven passes, `generateForwardingFor`, `tupleElementsBridge`, `genericNarrowingFinder`, `functionalForwardingMethod`, `functionalMethodWrapper`, `forwardToMember`, `forwardToPrincipal`, `CodeGenClassWriter`, `OverloadSet.generateClosureTableOwner`; `STypesUtil.reachedOverloadings` (`:1473`), which foretells in the checker what a class will run and is wrong at R-1675.
- *Held by.* Oracle for the first step; class check; the rows' tests.

**11. One encoder and one decoder for compiled names.** (RANKED 10, and the first half of rung NC, P-194)
- *Today.* A type inside a class name is taken apart as text: the brackets are named in 15 source files, tests left out; `Naming.java:631-936`, `InstantiationMap`, `RTHelpers.java:252`, `SignatureParser` and `NamingCzar.java:2102-2174` each read or write it. The loader asks for prefixes at 41 places (`InstantiatingClassloader.java:293-360` and on). The name of an overloaded set is spelled in two ways.
- *After.* One encoder writes; one decoder answers a value with a kind: a type with arguments, tuple, arrow, `()`, size, operator, a set's members. The spelling stays as it is.
- *Gives.* The unboxing: L1 and L2a ask of a static argument just what the value answers. Rows by reading: R-1636, R-1630, R-339, R-408, R-995, R-376, R-1212.
- *Size* 1. *Design* needs probe 3. *Rests on* 5.
- *Files.* The files above, `Flatten`, `MethodInstantiater`, `TupleRTTI`, `ArrowRTTI`, `OverloadRewriteVisitor.setName`. Its lines in `CodeGen.functionalMethodWrapper` and `openedSizeCall` stand in methods of 9 and 10: they stay for piece 17.
- *Held by.* Oracle with no difference; a JUnit test that reads back every name of the library's jars.

**12. One node for an exact constant.** (RANKED 13, first half)
- *Today.* The compiler folds `3 + 4` and then writes the value back as operators and numerals (`IntegerLiteralFoldingVisitor.written`, `:227-250`), with a static map for the sign (`:122`). So the checker has to recognise it again, in eight functions of `STypeChecker.scala:591-736`, in `DeclarationChoice.scala:575`, `Functionals.scala:1215` and `CoercionDesugarer.scala:41`, and the code generator in `numeralTarget` (`CodeGen.java:5830`) and `forFloatLiteralExpr` (`:3287`). The list of number types is written out four times.
- *After.* One node holds the exact value and the four numbers of P-174, from the fold to the code generator and to walk. With it, the rule of item 711.
- *Gives.* The unboxing: C1 lists the checker's numeral conversion as one of its twelve places (F-519), and `00-rungs.md` puts 711 before C1. The language: a program's own number types. By reading R-956, R-1375, R-1443, R-1449, R-1451, R-1452, R-1453, R-1456, R-1624, R-1627, R-1699.
- *Size* 1.5 to 2. *Design* waits for the curator, then probe 7.
- *Files.* The fold; `STypeChecker.scala:563-736`; `DeclarationChoice.decideByNumerals`; `Functionals.isFoldedConstant`; `CoercionOracle.scala:741-880`; `CoercionDesugarer`; `CodeGen`'s numeral methods (`:5830-5882`, `:9609-9964`) and `for_RewriteFnApp`'s numeral branch; `FactsPublisher.java:243`; walk's `Numerals`.
- *Held by.* The rows' tests on both paths; the programs of `perf-probes/user-zz128/`; the checker's time (P-148).

**13. The tree check refuses, and `case` writes its own types.** (RANKED 8, second half)
- *Today.* `CaseExprDesugarer.java:86-101` calls the component's checker a second time and changes the clause list while it reads it. For that, `AnalyzeResult` hands the checkers from phase to phase.
- *After.* The rewrite writes its types itself. No checker outlives its phase. The check of piece 6 refuses every kind.
- *Gives.* The unboxing: from here a wrong type stops the compile. R-1480 closes; R-1690, a `case` that stops the code generator, is worth a look here.
- *Size* 1. *Design* known; its size by probe 6. *Rests on* 1 and 6.
- *Files.* `CaseExprDesugarer`, `DesugarPhase`, `AnalyzeResult`, the check's class, and what the count names.
- *Held by.* The check itself over both libraries and the suites.

### Run 3: the places where the unboxing rules go

**14. Compiling an expression says what it leaves.** (RANKED 4)
- *Today.* "For now we always have 1 pointer on stack" (`CodeGen.java:2585`); a value's size is the constant 1 (`VarCodeGen.java:57-58`). The generator is a visitor that returns nothing, with 70 methods for kinds of expression and 57 calls of `accept(this)`. Casts are written at 54 lines in 34 methods.
- *After.* The caller passes the form that it wants, and the visitor returns the form that it left. One function converts between two forms: today only casts, later a box and its value.
- *Gives.* The unboxing: without it C2a needs a second emitter beside the first, as its prototype had (`perf-probes/unboxing-slice2/`). Rows by reading: R-322, R-365, R-526, R-1070, R-1459, R-1055, R-1542, R-1562.
- *Size* 1, soft. *Design* needs probe 4. *Rests on* 4 and 9.
- *Files.* All `for…` methods of `CodeGen`, the cast functions (`:9148`, `:9495`, `:9524`), `VarCodeGen.castCellValue`, `OverloadSet.castArmResultToRange`.
- *Held by.* Oracle; class check.

**15. One small class says in which slot a parameter lies.** (RANKED 4)
- *Today.* `ALOAD i` with a slot counted by hand at 38 lines in 20 methods of `CodeGen` and 12 in `OverloadSet`. A `double` takes two slots, so each would break.
- *After.* The class is made from the entry of piece 3 and answers slot and load for each parameter.
- *Gives.* The unboxing (C2a, C3). *Size* 0.5. *Design* known. *Rests on* 3, 9, 10.
- *Files.* The writers among the 20 methods. Six of them also compile expressions, so piece 14 changes them and takes their loads along: `forObjectDeclPrePass`, `forTry`, `genParallelExprs`, `generateTaskCompute`, `localFunctionClosure`, `runArmInLine`.
- *Held by.* Oracle.

**16. The code generator writes a native operation's call itself.** (RANKED 7, second half)
- *Today.* A native operation calls a generated wrapper class, which converts and calls the helper. For the unsigned, small and character types a second helper is laid around it (14 of them, `BuiltinPrimitiveRewriter.java:186-206`).
- *After.* The call to the helper stands in the declaration's body, with the conversions from one table. Wrappers and the 14 helpers go; the `Char` helpers check their own range.
- *Gives.* The unboxing: it is C2a's template, still with boxes. K5 falls away and C8 shrinks to tests.
- *Size* 1. *Design* known after 7. *Rests on* 7, 9.
- *Files.* `CodeGen`'s native call, `ForeignJava`, `FortressMethodAdapter`, `InstantiatingClassloader`'s wrapper branch, `nativeHelpers/` for the types named.
- *Held by.* The library's number tests; class check; the oracle shows the wrappers gone and nothing else.

**17. The compact names.** (P-194, second half of NC)
- *Today.* The spelling of names is 48 % of the one library's class-file bytes (F-538).
- *After.* A code table and back-references inside one name; the rest of piece 11's lines ask the encoder.
- *Gives.* Load time and size. The unboxing does not need it: once 11 has landed, the change stays inside encoder and decoder. That corrects `00-rungs.md`, which puts NC before C1 because they share files.
- *Size* 1. *Design* needs probe 3; the scheme is decided. *Rests on* 11.
- *Held by.* The JUnit test of 11 on the new spelling; the suites; the oracle starts a new baseline, so it lands after every rung that needs the oracle.

**18. A component's facts hold a value type's fields, and `run` checks that the parts fit.** (RANKED 5, the rest)
- *Today.* The facts (`repository/ComponentFacts.java`, `compiler/FactsPublisher.java`) name native helpers and numeral coercions, but no fields. A class file still depends on which jars lie in the cache (R-1610). `fortress run` judges nothing after a changed interface (`component-store-design-2026-12-23/NOTES.md`, 7), and for that reason `build.xml` empties the caches.
- *After.* The facts hold each value type's fields and each class's header; `run` refuses parts that do not fit, with a message.
- *Gives.* The unboxing across components (C2b, C6), not C2a. P-211: a clean build stands in for nothing.
- *Size* 1. *Design* known, except the wording of the refusal. *Rests on* nothing here; collides with 5 and 7 in run 1.
- *Files.* `FactsPublisher`, `ComponentFacts`, `GraphRepository`, `ManglingClassWriter.componentJar`, `Shell.run`, `MainWrapper`, `build.xml`.
- *Held by.* R-1610's scripts; a test with a changed interface.

### Below the line

| | what is wrong | after | gives | size | design | files; held by |
|---|---|---|---|---|---|---|
| **19** | Generated code sets the current task as a field (`CodeGen.java:763`, `:6887-6920`), and `BaseTask` saves and restores it at three places (RANKED 17) | one final method of `BaseTask` starts and ends an arm | LT and C7b, which change the task classes | 1 | known | `generateTaskCompute`, `generateMainMethod`, `BaseTask`; atomic runs |
| **20** | The loader writes arrow and tuple classes by hand in four methods (`InstantiatingClassloader.java:1046`, `:1133`, `:1287`, `:1714`) | one model writes them | C4, C5, C7b | 1 | known (RANKED 9, step 2) | those methods; oracle |
| **21** | A constant is placed at its type by several functions, a second time for expressions (RANKED 13, second half) | one placing function | the language | 1.5 | after 12 | `STypeChecker`, `CoercionOracle`; numeral tests |
| **22** | Small doubles, each written twice or more (list below the table) | one place each | the next worker | 1 | known | see the list; oracle or the checker's suites |
| **23** | Declarations have no order of their own, seven are written (`CodeGen.java:1411`, `OverloadSet.java:406`, `:2640`, `STypesUtil.scala:66`, `Functionals.scala:1981` …), two by file name, two by path | one order | steady class files | 0.5 | known; piece 10 brings the plan's order | the comparators; oracle |
| **24** | The code generator makes class writers at 45 places; union tests stand in `ManglingMethodVisitor.java:122-133` (N2, N5 of the design) | one factory; the tests at the type | nobody yet | 0.5 | known | those places; oracle |
| **25** | The checker checks its own output again (`Operators.scala:181`, `:389`, `:419`, `:523`; `Functionals.scala:2029`) and tries whole checkers in 20-odd places (RANKED 14) | an expression is checked once | the checker's time; R-1370 | 1.5 to 2 | needs a probe: can a coerced argument take its type without a new check? | those places; count, time |
| **26** | Twelve functions rebuild a declaration's signature (RANKED 15) | one value | the checker's correctness | 2 | needs a probe | `STypesUtil`, `OverloadingChecker`, `AbstractMethodChecker`; checker suites |
| **27** | Eight functions say what a type provides (`STypesUtil.scala:1740`, `:1924`, `:2045`, `:2140`, `:2176`, `:2359`, `:2418`, `:2483`), `implemented` stands twice (`OverloadingChecker.scala:163`, `:191`) | one table of members | R-694, R-1407, R-1583, R-1513 | 2.5 to 3 | after 26 | the same; checker suites |
| **28** | The scope of an import is decided in seven places (RANKED 18) | one | R-813, R-814 | 1.5 | needs a probe on walk's side | the disambiguator, `GraphRepository`, the loader of walk; both paths' tests |
| **29** | The compiled path cannot compile an object expression, and the checker does not check it as an object (RANKED 20) | it is lifted to a declaration before the check | R-375, R-1303, R-1312 | 1.5 | the team's own converter, deleted in `9e6082f875`, is the design (`unused-files-harvest-2026-12-23.md`, 3) | a new desugaring; `XXXObjectExpr…` promoted |
| **30** | `CodeGen.java` has 10,840 lines | three parts move out as they are | readers | 1 | known | after 14 to 16, else every branch conflicts; oracle |
| **31** | A dispatch method also infers static arguments (`OverloadSet.generateCall`, RANKED 16) | the arm gets them from the plan | R-538, R-699, R-1212, R-1310, R-1437, R-1568, R-1587 and others | 2 | after C3, which rewrites the same method | `OverloadSet`; dispatch tests |

The small doubles of piece 22: a size condition is decided in `Functionals.unmetCondition` (`:239`) and in `CoercionOracle.whereHolds` (`:319`); the test for a cover in `OverloadingChecker.coverOverloading` (`:1514`) and `ExportChecker.uncoveredDeclarations`; what counts as an accessor in `ExportChecker` (`:1215-1283`), `VarianceChecker` (`:168`) and `NodeUtil` (`:709`); an operator parameter in `OverloadingChecker.isOprParameterMethod` (`:746`) and the index; run-time class names as text, about 15 in `CodeGen` and 31 lines in `FortressMethodAdapter`; the settings in the store's names, kept by hand, which miss `fortress.analyzer.*` and `fortress.disable.contravariance` (`OverloadSet.java:1344`); `ParallelismAnalyzer.java:196`, which names a library component; an exported alias's second scanner (`ExportChecker.scala:531`, R-359).

**Fillers**, which touch no file of the batch, or only where named. Each can start in any run, or take a lane when a rung drops out:
- **f1.** A JUnit test sets each integer helper against `BigInteger` at the edges (0.5; RANKED 21a). New test file only.
- **f2.** The build drops the classes of a deleted source (R-1680), and the places that empty caches without need go (`component-store-design-2026-12-23/NOTES.md`, 6) (0.5). `build.xml`, `junit.sh`, `run-subset.sh`; not beside 18.
- **f3.** The tree's generator writes a `with…` method for each field, and the headers rebuilt by hand use it; one of them drops every contract (R-781) (0.5). `astgen/`, `TypeDisambiguator`, `NodeFactory`; not beside 2 or 7, which edit `Fortress.ast`.
- **f4.** More tests move onto the one library (`CLIMB-BATCH-42.md`, section 5) (1). Tests only.
- **f5.** Walk's doubles: `clampedGet` ten times, the name of a lifted coercion at `Coercions.java:56`, `:123`, `:157`, `:256`, the unused `IntLiteral.ToZZ32` family (0.5). Not beside 12.
- **f6.** The subtype memos count their own reads of the environment, a rule now kept by hand at 15 places and more (0.25; RANKED 21d). `TypeAnalyzer`, `KindEnv`, `CoercionOracle.scala:334`, `Functionals.scala:260`; run 3 only.

## 2. The ranking, and the line

What later work rests on decides, in this order: does an unboxing rung have to edit the same decision in many places otherwise; does a later piece of this batch build on it; does it close rows; what does it cost.

1. **The entry (2, 3, 9).** Every unboxing rung from C2a on adds or calls an unboxed entry. Today 37 methods compute one, and a dozen search for one.
2. **The plan of a class's methods (10).** RANKED put it in "if the batch has room". I rank it here, for two reasons. An unboxed twin forgotten by one of seven passes is a crash in a program, and seven rows of its family came in two days, while repairs of single shapes went in.
3. **Place and form (4, 14, 15).** Without them C2a builds a second emitter.
4. **The contract (6, 13).** The unboxing rules read types that nobody checks today.
5. **The run time apart, and the decoder (5, 11).** C1 is read by the run time; L1 and L2a read static arguments.
6. **The native node (7, 16).** 600 bindings name a helper. With them, C2a's template is a change of one function, and K5 with most of C8 falls away.
7. **The tools' copies (1).** It serves the batch itself: without it, each rung that edits `CodeGen` risks a red gate for a reason that is not its own.
8. **The constant (12).** C1 needs it, or must leave the checker out of its table.
9. **The facts' fields and the names (18, 17).** C2b, C6 and nobody.
10. **The dead code (8).**

**Why three runs.** A rung cannot build on a rung of its own run. The entry has to exist (run 1) before the calls ask it (run 2), and the calls have to be done before the visitor changes in the same methods (run 3). So the chain needs three runs at any size. Two runs are possible only without 14 and 15, and then the unboxing's first rung does them, together with its own design, which P-33 and P-204 want to avoid.

**The runs on four lanes**

| run | rungs, the longest first | size |
|---|---|---|
| 1 | 5, 1, 3, 6, 7, then 2, 4, 8 | 7.5 |
| 2 | 10, 12, 9, 11, then 13 | 7 to 7.5 |
| 3 | 14, 16, 18, 15, then 17 | 4.5 |

Run 3 has room for one or two fillers, or for 19.

**If less is wanted**, thin the runs, in this order: 18, 17, 16, 12, 8. The core is 1 to 7, 9 to 11 and 13 to 15: 13 rungs, about 14 by size. Without 12, C1 either waits or leaves the checker's numeral list alone.

**The price.** Climb batch 44's plan counts 1.2M to 1.4M tokens a rung, from the last two batches (`CLIMB-BATCH-44.md`, "Time and tokens"). 18 rungs come to 22M to 25M, before the probes and the planning; run 1 of that batch came to 5.6M where 4M were planned. RANKED guessed 45M to 50M for its 18.

**A rehearsal** pays in run 1 for pieces 2 with 7 (one syntax tree file) and 1 with 6 (two phases); in run 2 for 9 with 10 and 12.

## 3. Which pieces edit the same methods

**Inside a run**

| run | pair | where they meet | what keeps them apart |
|---|---|---|---|
| 1 | 2, 7 | `Fortress.ast` | different nodes; the generated files are made again at the gather |
| 1 | 2, 6 | `Misc.scala` | different cases, the field read and the typecase |
| 1 | 3, 7 | `NamingCzar` | the signature family (`:1081-1245`), the foreign tables (`:379-508`, `:1912`) |
| 1 | 1, 6 | the phases | 6 changes the body of `assertAfterTypeChecking` and `DesugarPhase`; 1 leaves both |
| 1 | 3, 4 | `CodeGen` | 3 writers only, 4 evaluators only; `forFnRef` is 4's |
| 2 | 9, 10 | `CodeGen`, `OverloadSet` | the methods named at each piece; `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal` are 10's |
| 2 | 9, 12 | `for_RewriteFnApp`, `generateHigherOrderCall` | real: 12 takes the numeral branch out into its own method first, or 9 leaves both to it |
| 2 | 11, with 9 and 10 | `openedSizeCall`, `functionalMethodWrapper`; `OverloadSet.generateCall` | 11 leaves these lines for 17 |
| 2 | 12, 13 | the list of nodes in the tree check | a note for the gather: the new node needs its line |
| 3 | 14, 15 | six methods (piece 15) | 14 takes them |
| 3 | 14, 16 | `forFunctionalRef` | 14 owns it; 16 changes the function that it calls |
| 3 | 16, 17 | `InstantiatingClassloader` | the wrapper branch, the name branch |
| 3 | 16, 18 | `FactsPublisher` | 16 reads the node there, 18 adds the fields; a look at the gather |

**From one run to the next: the same methods, so never side by side**

| methods | pieces |
|---|---|
| `forMethodInvocation`, `methodCall`, `evalArg` | 4, 9, 14 (and run 2's P and G) |
| `functionalMethodWrapper`, `tupleElementsMethods`, `forObjectDeclPrePass` | 3, 10, 15 (and run 2's W) |
| `functionalRefToPackageClassAndMethod` | 7, 9, 16 |
| `openedSizeCall`, `emitVarargsArray` | 9, 15, 17 |
| `InstantiatingClassloader`, `Naming` | 5, 11, 17, C1 |
| `FactsPublisher` | 7, 12, 18 |
| `DesugarPhase`, `AnalyzeResult` | 6, 13 |
| `OverloadSet`'s nine methods | 3, 10, 15, then C3 and 31 |

**What can move forward if a rung drops out.** A moved rung may build on nothing that has not landed and may change no file of the run.
- **In run 1:** no later piece. 18 meets 5 and 7; 11 builds on 5 and meets 3 and 7 in `NamingCzar`; 12 meets 2 and 7. So f1, f2 or f4.
- **In run 2:** 18, if 12 leaves `FactsPublisher.java:243` and 11 leaves `ManglingClassWriter` to it. It is the natural one if 711 has no answer and 12 falls out. 16 not, because of 9. Else f1 to f4.
- **In run 3:** 25, if its probe is back; f1, f3 to f6. 19 shares `CodeGen.java` with 14 to 16, and 20 the class loader with 16 and 17: neither can be moved in later, but 19 can be planned in from the start if 14 leaves `generateTaskCompute` to it.
- **If the entry fails (2 or 3),** 9, 10's rows and 15 lose their ground. Then run 2 holds 11, 12, 13, 18 and fillers, and the batch's core moves by one run. So probe 1 should bring the whole patch.

## 4. The probes, and the questions

### The probes

A look at 91 rungs says what a probe must bring (`prebuilt-rungs-2026-12-23/REPORT.md`): a finished patch for the whole rung cut the worker's median from 77 minutes to 27, and a patch for a part of it saved nothing. So each probe below brings either the whole patch, with its tests, words and record lines, or a design with every decision taken. None brings half a patch.

Common to all: start from a tree that holds run 2's landing, unless said otherwise; load `fortress-repo`; write under `explorations/perf-probes/<name>/`; change no file of the original tree on `main`; show "nothing changed" by the oracle and the class check. Run 2 owns the machine until its gate is through.

**Probe 1, the entry (pieces 2, 3, 9).** *Question:* can one function answer, from the declaration that the checker chose, what about 28 methods compute and a dozen search for? *Do:* record the choice on the three nodes; write the function; put it under the writers of generic methods and under dotted calls, the two hardest users. *Decide:* the name of a getter that the compiler made from a field; api or component declaration; how the instance is told; what a set with several members answers; whether `MethodInstantiater`'s guess can go. *Shows it:* oracle without a difference, and R-1421 or R-1489 repaired by the function alone. *Brings:* finished patches for 2 and 3, a design for 9 with its list of calls.

**Probe 2, the plan of a class's methods (piece 10).** *Question:* does one plan give the methods that seven passes give today, and does it give the right ones where they fail? *Do:* compute the plan beside the passes, change nothing, and compare, over both libraries, the suites' programs and the programs of R-1464, R-1623, R-1675, R-1687, R-1688, R-1695, R-1696 and R-1697. *Decide:* what a slot is; the order of its entries; what a component does about a trait of another component that it does not know (R-1695, R-1697); what the checker's `reachedOverloadings` asks instead. *Shows it:* the list of differences, each explained as a defect of today or of the plan. *Brings:* the plan's class as a finished patch that only compares, and the design of the switch.

**Probe 3, the names (pieces 11, 17).** *Question:* which value does the one decoder return, and which code table and back-references does the compact form use? *Do:* read the names of the library's jars as they are; write the decoder's value as a type; read every name and write it back; count the bytes of two or three code tables, after the re-spelling into legal characters. *Decide:* the value's kinds; both spellings of a set; whether a back-reference counts types or characters; how a name is read in a stack trace. *Shows it:* every name reads back; the share of bytes against F-538's 48 %. *Brings:* encoder and decoder as a finished patch with today's spelling; the scheme as a design with numbers. *Can start now:* it reads jars and needs no build of the tree.

**Probe 4, place and form (piece 14).** *Question:* which new form of the visitor carries "wanted" and "left" through 70 methods? *Do:* turn `if`, `typecase` and a call; write a `double` through all three on paper. *Decide:* what an expression that never returns leaves; that a `try` starts with an empty stack (R-322, R-526); what a statement wants; whether the rest can be turned method by method. *Shows it:* oracle without a difference for the three kinds. *Brings:* the design, with the order in which the rung turns the methods. After probe 1.

**Probe 5, the native node (pieces 7, 16).** *Question:* does a node with text, helper and types go through all phases with today's wrappers, and what is the one rule of Fortress type against Java type? *Do:* carry all 600 bindings of the one library and those of the prelude through; write the rule as a table; put the two readings that SA wants (`Object` as `Any` or `E`) into it. *Decide:* which phase finds the helper's Java types; what walk does with the node; what `import java`, which stays in the language, shares with it. *Shows it:* the four rows' programs run; oracle for the rest. *Brings:* a finished patch for 7, a design for 16.

**Probe 6, the count of the tree check (pieces 6, 13).** *Question:* how many nodes of which kind break the contract today, after the check and after the desugaring? *Do:* write the walk, and count over both libraries, the three model programs and the compiled suites. *Shows it:* a table by kind and by the code that writes the node. *Brings:* the check as a finished patch that counts; the list of causes, which sizes 13. *Can start on run 1's landed tree:* run 2 changes little of what it counts, so a second count after run 2 is enough.

**Probe 7, the constant (piece 12).** After the answer to 711. *Question:* does one node carry the constant through fold, checker, code generator and walk, and what does the answer cost? *Do:* the node with the chosen rule. *Decide:* what an error message prints for it; how the range is read from a type's coercion, and whether that can be kept (P-148). *Shows it:* the programs of `perf-probes/user-zz128/`; the checker's time on `FortressLibrary`. *Brings:* a finished patch or the design.

**The order.** 3 and 6 first, now or as soon as the machine allows. Then 1 and 2 on run 2's gathered tree; they hold the longest chain. Then 5, and 4 after 1. 7 when the answer is there.

### The one question for the curator: item 711

It is on the review queue already, with the coordinator's default. In plain words:

> You write your own number type, say a 128-bit integer `ZZ128`. Its declaration says how a numeral becomes one. Then `x: ZZ128 = 7` works. What about `x: ZZ128 = 3 + 4`, and `x: ZZ128 = 2^100`? The compiler computes both before the program runs, so it knows the exact value.
>
> **A. A computed constant is a numeral of its value, for every type.** Both work, and one that does not fit is refused by the type's own rule. Your types then behave as the library's do. It changes P-174, where a constant first gets a default type and reaches your type only from there.
>
> **B. As P-174 has it.** `3 + 4` works if your type also takes a `ZZ32`; `2^100` never does, since it is a `ZZ` first. The compiler still has to be repaired, as it refuses even `3 + 4` today (R-1624).
>
> **With either: where does the compiler learn which values fit a type?** From the type's own declaration (`coerce … where { v < 2^31 }`), the same way for your types and the library's; or from a table in the compiler, by the type's name, as today. And may the declaration take a negative value, so that your type can write its own least number? Today a numeral has no sign.

- *Default on file:* A, the coordinator's. None for the second part.
- *What I would say:* A, and the type's own declaration. P-174 already lets every number type say with a `where` clause what fits, and P-190 wants no rule by a library type's name. For the sign: yes, only for a constant, since otherwise the least value of a program's type cannot be written.
- *Why the record does not settle it.* The frozen and the working specification give a constant a type of its own, `IntegerConstant[\false, 3+5\]` (`Specification/basic/expressions/constant.tex`), but no library here declares it. P-174 is the curator's own word and says the opposite of A.
- *Needed* before piece 12 is briefed, and in any case before C1.

### Told, not asked

- **The native node (piece 7).** P-58 says that "at the parse, before the checker", a binding is rewritten into an import of Java and a call. RANKED made a question of it, with the default yes. I think that it is none: what the curator decided is the binding's form in the library, the named helper, and that each binding is checked. All three stay; only the compiler's inner step moves. But the sentence stands in POSITIONS, so tell them in one line before the launch, so that they can stop it: "the parser no longer rewrites a native binding; the compiler keeps it as what it is until the code is written".

### Questions that need not be asked now

- **Is an array's length part of its class when only the running program knows it (P-85)?** Nothing here needs it. A probe before L4a.
- **R-1700, whether an api may import names again.** It needs a count of the apis that do so first.
- **What of the dead code may go.** P-210 decides it.
- **Whether names become compact.** P-194 decides it.

## 5. What I would leave out, and why

- **Defects of the language that a clean-up does not close:** the dispatch of varargs, nested `atomic` (R-984), strings by code points, the algebra, `<` and its kin by exact value, `case` with the general `=` (R-1690), tuples of any length under `=` (R-923), a program's own name that the library has too (R-1629, R-1659, R-1235), `SUM` and `PROD` (R-436), `Map`'s keys (R-1649). Several get smaller once 9, 10 or 12 stands, so they come cheaper later.
- **Rows on walk alone:** R-1692, an endless loop in the loader, should go into the next batch that touches walk. It is serious, but no compiled piece meets it.
- **The linker's rows R-1683 and R-1685:** the linker is the team's unfinished design (P-210) and needs one of its own.
- **Dispatch inference (31):** C3 rewrites `OverloadSet.generateCall`. Cleaning it before would be done twice.
- **The checker's own large pieces (25 to 27), 6 to 7 rungs:** no unboxing rung waits for them. They make verdicts right, and are the natural next clean-up, or can ride beside the unboxing. Only 10's question to `reachedOverloadings` is taken in.
- **A class for the checker's types** (RANKED §4, 3 rungs at high risk): only when a measurement asks for it.
- **Every change for speed, and every timing.** The clean-up is measured by the oracle. Numbers belong to the unboxing.
- **The library, the specification's text and the switch-over's work.** Other lines of PLAN hold them.

**For PLAN.** Twelve rows of 12-23 have no line there (`batch-44-review.md`, finding 2). This list takes R-1687, R-1688, R-1695, R-1696 and R-1697 into piece 10, and leaves out R-1683, R-1685 and R-1692. R-1698 is a defect of the compiler's prelude alone and goes with it at the switch-over. Three have no home: R-1689, a value opened to a type; R-1693, an abstract field of an imported api left undefined; R-1694, a numeral in one branch's pair. I would look at their causes after run 2's landing, before run 2 of this batch is packed.

## What this rests on

Read: RANKED with its four reviews; PLAN; the reviews of climb batches 42d, 43 and 44's run 1; `CLIMB-BATCH-44.md`; the ledger's 707 open rows by class; `representation-design/00-rungs.md` to `05-variance.md`; the disk caches' notes; the harvest of unused files; and the code at each place cited. Counts of lines and methods come from text searches over one tree. No row was run again, so "closed by reading" is a guess with a reason, and a rung tests it first.
