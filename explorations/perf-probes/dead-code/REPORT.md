<!-- The team's code that nothing calls, read by P-210 against the tree that is coming (climb batch 45 run 1 with the ten pieces): 49 pieces in three groups, 34 whose idea lives on, 6 whose idea is nowhere else and is worth finishing, 9 that stay and are named, each with its author, its date, the place where its idea lives and a recommendation; then the revival's own leftovers, the work done for nothing, and what the ten pieces did to the list. No code is changed. Branch probe/dead-code, base edd573470, compared with dbfff2dfbe. -->

# Dead code, read by P-210

## What the coming tree changes

The list was made on the tree of climb batch 44. You decide for the tree that is coming, so each piece was looked up there: climb batch 45's run 1 with the ten finished pieces.

- **Almost everything still stands.** Of the listed pieces, four small ones went.
- **Two readers of compiled names in the class loader went.** One was David Chase's draft of a finer reader. Its idea lives on in the one reader of names.
- **A name helper of the overloading code went.** It gave back what it was given. The one record of a compiled declaration makes such names now.
- **A constant for the integer type went,** with the tables for imported Java types. The one table of native types holds it.
- **One idea of the team's was carried out.** Justin Hilburn wrote a comparison of two methods for the code generator, and nobody called it. The new class plan does that comparison. Hilburn's code stands, still without a caller.
- **One commented-out idea was carried out.** The team had a rewriting of `case` into `if`, switched off in a comment. The checker does that work now.
- **The two sketches of transactions stand.** One piece took them out and a later change put them back, because one hint in them lives nowhere else.
- **The ten pieces and run 1 took out about 55 more methods of the team's, all in use until then.** Each has its successor. No idea of the team's was lost with them, as far as I can read.
- **They left a dozen more small functions and constants of the team's without a caller,** and one function of the revival's.

Section 5 has the detail.

## 1. In plain words

**49 pieces of the team's code have no caller.** They fall into three groups.

- 34 pieces: the idea lives on in what replaced them.
- 6 pieces: the idea is nowhere else and is worth finishing.
- 9 pieces: the idea is nowhere else and nothing planned needs it. They stay.

**My recommendation:** of the 34, let eight go, because they stand in the way. Leave the other 26 until somebody works in their file. Delete nothing of the other two groups.

**One point needs your eye.** For five of the 34, the successor is the revival's work, whole or in part. By your rule such a piece goes only when you have seen both. They are marked "the revival's".

### Group one: the idea lives on (34)

**The eight that I would let go, and why**

1. **A second overloading checker,** by Justin Hilburn. A fresh start that stopped after its first rules. The working checker does all that it planned. Both have the same name, so a search finds the wrong one.
2. **Two old copies of the rewriting of assignments,** by Guy Steele. Steele's third copy is the one in use. Whoever changes one must ask whether the others matter.
3. **An older reader of Java classes,** by David Chase, for imported Java code. Chase wrote its successor four months later. One of the ten pieces had to edit it all the same.
4. **Two sketches of compiled transactions,** by Christine Flood. You named these. Flood's own later code took their place. First write their one hint into the open defect that it could help: a clock for each block.
5. **A list of the fields that an object sets at its start,** by Karl Naden. Naden replaced it the same week. It is still made and emptied at every object, for nothing.
6. **A table of exported functions,** by David Chase. It is filled at each compile and never read.
7. **A mark for the outermost transaction,** by Christine Flood. It is written at each transaction and never read.
8. **202 small classes of the interpreter,** one for each built-in operation, as adding two numbers. Several authors. The library calls shared functions instead, which both paths use: the revival's. A repair made in one of the old classes would change nothing. No list had them. For 23 of them the record says already that they stay, so one answer should cover all.

**The 26 that can wait**

In the checker and the phases before it:

9. The first solver for unknown type arguments, by Dan Smith and Justin Hilburn. The second solver does all of it and more.
10. The comparison of two methods, by Justin Hilburn. The class plan does it: the revival's.
11. Four drafts of the rule for return types, in comments. The fifth is in use.
12. A start on gathering inherited methods, by Justin Hilburn. The finished one is beside it.
13. The type of a list of variables, and the way back, by Justin Hilburn. Sukyoung Ryu wrote a better way a year later.
14. Nine small helpers of the checker, by five people. Each has a twin in use.
15. The checker's cases for forms that an earlier phase rewrites, as `for` and subscripts. A run of the suites should show first that nothing reaches them.
16. A check of return types from 2009, by Justin Hilburn. Inference took its place a month later.
17. A third rewriting of assignments, by Justin Hilburn. One half of its idea is in group two.
18. The rewriting of `case`, in a comment. The checker does it: the revival's.
19. The command for the old type checker, by Eric Allen. The new command took its place.
20. Four small helper files, by Sukyoung Ryu, Michael Spiegel and others.
21. Two one-line helpers of the store of compiled files, by Eric Allen.

In the code generator:

22. A second test of what is worth running in parallel, by Eric Allen. The first does more.
23. The sorting of top-level values, by Jan-Willem Maessen. Maessen found a better way nine days later.
24. A plain parent class for all instances of a generic type, by David Chase. A description of each type at run time does its work.
25. Handing a task its parent, by Christine Flood. A task now asks for the current one.
26. The compile of a subscript, by Jan-Willem Maessen. A subscript is a method call by then.
27. Thirteen small helpers, most by David Chase.
28. 22 names of Java classes and methods, by six people or more. The names are written where they are used.

In the run time:

29. Two ways to start a program and to hand it its arguments, by Jan-Willem Maessen and Christine Flood. David Chase's way is in use.
30. The first class for a string, by Christine Flood. A later class for Java's strings took its place.
31. A switch that lets a waiting worker help, by Jan-Willem Maessen. Java's own pool does that by itself. The change of pool was the revival's.
32. Two printers for debugging, by Christine Flood. A debug switch prints instead.
33. Old aids in the class loader, by David Chase and Karl Naden.
34. Three small helpers for names and two for single values. One undoes an old way of spelling names. One asks whether an argument is a constant, which the one reader of names answers: the revival's.

### Group two: nowhere else, and worth finishing (6)

1. **Objects written inside a function, compiled.** Angelina Lee wrote the converter in 2008. Sukyoung Ryu removed most of it in 2010 with the old checker. One shard, one empty table, one dead switch and an unfinished check remain. The compiled path cannot compile such objects today. Work: after the switch-over. The design should start from Lee's converter, which git keeps.
2. **Components made of components.** Eric Allen's rule gives each private name an address, so that two parts can both have a helper of the same name. It is a sketch. Two functions beside it add the parts to the build. Work: after the switch-over, with the fortress operations of the specification.
3. **How many bits a value needs.** David Chase's table from 2009. The table of representations, phase six, already builds on it. One idea is not yet taken up: a closed set of small types packed into one number with a tag.
4. **A walk that remembers the type parameters in reach,** by Justin Hilburn. The revival has written the same lines again three times. Work: the next time somebody edits those checks.
5. **More of a tuple assignment in parallel.** Justin Hilburn had it. Guy Steele gave it up knowingly and left a note. The specification says in parallel where possible, so today's order is allowed. Small, for phase six or later.
6. **A clock for each block of a transaction.** The hint in Christine Flood's sketch. Work: the repair of nested transactions, an open defect.

### Group three: nowhere else, and it stays (9)

1. The interpreter calls compiled functions: a plan by David Chase, in a comment.
2. A database as the store of compiled files, by Eric Allen. It connects, and nothing more.
3. The interpreter's top-level names compiled into a class, by Michael Spiegel. It worked, as an experiment. It is switched off.
4. The optimizer of finished bytecode, by Christine Flood. It is large, 42 files. It fails on today's classes. The unboxing work goes another way to the same goal.
5. A shortcut for one kind of type question, by David Chase. The comment asks whether it is safe. Nobody answered.
6. A type parameter without a bound means "any object", by Guy Steele. It is switched off. Today it means "anything at all".
7. A printer of a value and its class while a compiled program runs, by Christine Flood.
8. Stops for a debugger, by David Chase, for a fault that came and went. They may still serve.
9. A list that let a type call its own getters by their bare names, by Justin Hilburn. Sukyoung Ryu gave it up on purpose, and the specification agrees with Ryu.

### The revival's own leftovers, and work done for nothing

- **The revival left little behind, in four places.** Two small functions. Nine small classes of the interpreter. Eight helpers, whose removal is planned already.
- **Both places on the list that worked for nothing are repaired already.**
- **Six more are left, all in the team's code.** By reading, the largest copies every compiled instruction as text, and only a debug switch reads the text. I measured nothing, so I claim no saving.

---

## 2. The team's pieces, in detail

**How to read this.** Paths are under `ProjectFortress/src/com/sun/fortress/`. Lines are of the coming tree, `dbfff2dfbe`, in `/home/user/fortress-place-45b`. The numbers are those of section 1. Dates and authors are by `git log -S` over the team's 5,397 commits to `a874948ac`. "Cut" marks a commit without a parent, one of the conversion's: its date is the latest possible, and its author need not be the writer. Everything here was read, and [my reading] marks a step that no text states. Nothing was built, and no Fortress program ran.

### 2.1 Group one: the idea lives on

"Finish" is empty for this group: the successor is finished, unless a line says otherwise. The choices are the same for each: let it go, or leave it. The recommendation is **go** for 1 to 8 and **leave** for 9 to 34.

| no. | piece | what it was to do, and how | who, when | where the idea lives |
|---|---|---|---|---|
| 1 | `scala_src/overloading/OverloadingChecker.scala` (157 lines), with `compiler/index/DummyVariableFunction.java` (93) | Check that two declarations of one name may stand together: `f(x: ZZ32)` beside `f(x: Number)`. One function for each rule of the specification. Its lists for types are empty | Hilburn, 2010-05-07 to 2011-09-30 | `scala_src/typechecker/OverloadingChecker.scala`, which does each rule (`reviews/unused-files-harvest-2026-12-23.md`, item 14) |
| 2 | `forAssignment`, `forSubscriptExpr` in `compiler/desugarer/PreDisambiguationDesugaringVisitor.java:542-679` and `PreTypeCheckDesugaringVisitor.java:444-586`, behind `Shell.getAssignmentPreDesugaring()` | Rewrite `(a, b.field, c[s1, s2]) += e` into bindings of the parts, one of the right side, and one assignment for each. The two copies differ in debug prints | Steele, 2011-10-04 (`fc1937ae0b`) | `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`: the same comment and steps, after the names are bound. In use |
| 3 | `compiler/nativeInterface/FortressForeignAdapter.java` (85) | Read a Java class with ASM and write a wrapper that turns `int` into `ZZ32`, for `import java` | Chase, 2009-04-22 | `FortressMethodAdapter`, Chase, 2009-08-31 (`6896886fbc`). Runtime-alone had to change its imports |
| 4 | `runtimeSystem/FValueHandle.java` (72), `TransactionRecord.java` (66) | The notes of an `atomic` block: what it read, what it wrote, and a name for each variable | Flood, 2012-01-31 (`b6d8718a29`) | `runtimeSystem/Transaction.java`, `compiler/runtimeValues/MutableFValue.java`, and `pushHandle` and `assignHandle` of `VarCodeGen` (harvest, section 1). The clock in each record: nowhere, see 2.2, item 6 |
| 5 | `CodeGen.initializedInstanceFields_O` (`:305`, `:441`, `:4977`, `:5159`), `runtimeSystem/InitializedInstanceField.java` (14) | The fields that an object computes at its start: `object O x: ZZ32 = f() end` | Naden, 2011-06-28 (`cb03eba196`) | The class `InstanceFields` of `CodeGen`, Naden, the same week (`c6488beab8`, `c3a5859758`) |
| 6 | `CodeGen.exportedToUnambiguous` (`:242`, `:426`, `:484`, `:517`) | From an exported overloaded name to the names of its single declarations, for a caller that knows which one it wants | Chase, 2009-10-27 (`b2563fe0e3`). The comment: "it looks like this information is currently unused" | A direct call takes its target from the declaration's own record, `compiler/codegen/Entry.java` [my reading] |
| 7 | `Transaction.topLevelTransaction` (`:87`, `:178`, `:187`), `isTopLevelTransaction` (`:141`), `globalLockFree` (`:137`) | Find the outermost block from a nested one | Flood, 2012-04-09 and 2012-05-21 (`9f63f98590`, `11beddd1d6`) | A nested block commits into its parent, through `getParent`. `globalLockHeld` asks the opposite question and is in use |
| 8 | 202 of the 312 classes of `interpreter/glue/prim/*.java` that are left there, as `RR32.Add`, `Char.IsDigit`, `Reader.readLine` | Walk's built-in operations. `opr +(self, b: RR32): RR32 = builtinPrimitive("…glue.prim.RR32$Add")` | Most by Maessen, with Ryu, Chase, Flood and others: 62, 22, 14 and 14 of the commits to the folder. Not traced one by one | The static helpers of `nativeHelpers/`, a folder that the team began and the revival filled (from `640acb4a17`, 2026-10-30, on). Of 184 whose Fortress declaration my script found, 161 have a declaration of the same name bound to a helper today. The other 23, most of them of readers and writers of files, I did not follow (`evidence/prim-now.py`). **The revival's** |
| 9 | `scala_src/typechecker/ConstraintFormula.scala` (319), `ConstraintJUTest.scala` (204), and the comment `StaticTypeReplacer.argsMatchParams` (`compiler/typechecker/StaticTypeReplacer.java:268`) | For `f[\T\](x: T, y: T)` called with a `ZZ32` and an `RR64`, note what the call asks of `T`, as "or" of "and"s of bounds, and solve. After Dan Smith's paper, whose title it cites with its section, "Java Type Inference is Broken" | Dan Smith, Java, 2008-01-11 (`1abfb613e2`); Hilburn, Scala, 2008-12-24 (`501eec2189`). `argsMatchParams`: Nels Beckman, 2008-06-06 (`dd9d5d14b7`) | `scala_src/typechecker/Formula.scala`: and, or, implies, reduce, solve, and exclusion, negation, sizes and operators besides. For `argsMatchParams`, `STypesUtil.staticArgsMatchStaticParams` (`:954`). Only the citation is nowhere else: carry it into `Formula`'s header |
| 10 | `scala_src/overloading/OverloadingOracle.scala:414-465`: `compare`, `narrows`, `shadows`, `overloads` | Does a subtype's method hide the inherited one, narrow its result, or stand beside it? For the code generator | Hilburn, 2011-09-02 and 2011-09-30 (`70f8bb2835`, `9fcf5d879f`) | `ClassPlan.answer` (`compiler/codegen/ClassPlan.java:581`): for each inherited slot, the most specific declaration and those below it. **The revival's**, by the piece class-plan-switch |
| 11 | the same file, `:289-361`, comments | The Return Type Rule: if `f(x: ZZ32)` is more specific than `f(x: Number)`, its result must fit the other's | in the file by 2011-09-30; the writer of each draft is not traced | The live rule, `:79-91` |
| 12 | `STypesUtil.oldInheritedMethods` | Gather the inherited methods, group them by name; then it answers `null` | Hilburn, by 2011-09-12 (`87bf3f6046`) | `STypesUtil.inheritedMethods` |
| 13 | `STypesUtil.makeLhsType` (`:372`), `addLhsTypes` (`:391`) | For `(x, y) = (1, "a")`: one tuple type of the left side, and the types back into it | Hilburn, 2009-07-21 (`cc9221e026`) | The case for variables in `impls/Decls.scala`, Ryu, 2010-06-13 (`10a2fee013`). It pairs each variable with its value, and takes a list with some types missing |
| 14 | Nine helpers: `TypeAnalyzer.anyExclude` (`scala_src/types/TypeAnalyzer.scala:510`); `CoercionOracle.mostSpecific` (`:67`); `Functionals.noApplicableFunctions` (`:69`); `STypeChecker.equivalentTypes` (`:335`), `getModsFromName` (`:377`), `getFnIndicesFromName` (`:399`); `SExprUtil.addSpan` (`:101`), `haveTypesOrUncheckable` (`:56`); `SNodeUtil.alphaRenameHeader` (`:217`) | One question each | Hilburn (5, 2009 and 2010), Ryu (2009-06-16), Chase (2009-10-27), Kilpatrick (2009-09-22), Steele (2011-12-06) | In order: `allExclude` beside it, the same pairs under "and" (nobody asks "or"); `PartialOrder.minimal`; the messages of `Functionals`, Hilburn, 2009-08-07; `analyzer.equivalent`; `isMutableName`, the one question that is asked; the environment's own `getFnIndices`, and the overloadings that a name carries in the tree [my reading]; the factories, which take a place; the checks at each use; `alphaRenameTypeSchema` |
| 15 | cases of `scala_src/typechecker/impls/`: `Functionals.scala:2156`, `Operators.scala:433`, `:509`, `:560`, `:603`, `Misc.scala:139`, `:691` | The types of `a[i]` as a value, `a < b < c`, `x += e`, `(x, y) := e`, `for` | Ryu, 2009-05-20 (`54226ad4f4`) for `for`; the others not traced | The rewritings before the checker: `AssignmentAndSubscriptDesugarer`, `ChainExprDesugarer`, `PreDisambiguationDesugaringVisitor.forFor`. That nothing reaches the cases is read, not shown (section 8, question 3) |
| 16 | `compiler/ReturnTypeChecker.java` (47) | Refuse a program where a function lacks its return type | Hilburn, 2009-06-11 | Inference of return types, `scala_src/typechecker/Thunker.scala`, 2009-07-09 |
| 17 | `compiler/desugarer/AssignmentDesugarer.scala` (296) | As item 2, with the parts of a tuple evaluated in parallel | Hilburn, 2009-08-20, and Kilpatrick | `AssignmentAndSubscriptDesugarer.scala`. The parallel half: 2.2, item 5 |
| 18 | `PreTypeCheckDesugaringVisitor.java:590-640`, comments | `case 2 + 2 of 4 => a; 5#2 => b end` into a chain of `if`, with `=` for the number and `∈` for the range | A comment from its first commit in this history, 2012-02-08 (`7c450aadeb`, cut, Tristan King, "Spec-compliant compilation of case expressions") | `Functionals.checkExprFunctionals`, in the checker, which knows the types and so can choose between the two. **The revival's**, by tree-check |
| 19 | `Shell.java:448`, `:499`, `typecheck-old` | Check a program against the interpreter's library with the Java checker | Allen, 2009-02-06 (`352c788800`) | The command `typecheck` |
| 20 | `nodes_util/HasSomeExtraState.java`, `nodes_util/NodeSpanEquals.java`, `parser_util/ArrowTypeTail.java`, `parser_util/precedence_resolver/SpanGetterVisitor.java` (157 together) | Extra data on a tree node; equality of nodes with their place; the end of `A -> B throws C` in the parser; the place of an operator | in the first commit, 2007-01-04; Spiegel, 2008-07-22; Ryu, 2007-07-28; first commit | The nodes' `info`; identity maps; `TypeResolver.java`, 2008-01-26; casts in `Resolver.java` (harvest, items 10 to 13) |
| 21 | `GraphRepository.nodeDependsOnApiNotComponent` (`:292`), `Disambiguator.expandExports` (`:399`) | An edge of the build graph; the apis behind a compound api that a component exports | Allen, 2009-07-14 (`f86b10acf5`) and 2009-06-25 (`85afb981d2`) | The same edge, added directly at `GraphRepository.java:277`; `ExportExpander`, called directly in `Disambiguator` |
| 22 | `compiler/codegen/SParallelismAnalyzer.scala` (67) | Which parts of `(f(x), g(y))` are worth a task each | Allen, 2009-07-11 | `compiler/codegen/ParallelismAnalyzer.java`, which does more |
| 23 | `CodeGen.topSortDeclsByDependencies` (`:9049`) | `y = x + 1` before `x = f()` at the top level: compute `x` first | Maessen, 2009-09-16 (`194a8f11ea`) | A class for each top-level value, which the JVM computes at its first use, Maessen, 2009-09-25 (`134c49b565`). The message gives the reason: components may depend on each other |
| 24 | `CodeGen.EMIT_ERASED_GENERICS` (`:221`, `:4820`, `:5737`), `emitErasedClassFor` (`:5310`) | `Box[\ZZ32\]` and `Box[\String\]` get one plain parent `Box`, so that a dispatch can ask "is it a `Box` at all?" | Chase, 2010-01-28 (`b91e84b393`), 2011-05-05 (`37ed230634`) | The interface of the type's run-time description, which the dispatch asks for and reads the arguments from (`compiler/OverloadSet.java:887-919`) |
| 25 | `CodeGen.getTaskFreeVars` (`:5362`), `VarCodeGen.BaseTaskVar` (`:655`) | A task keeps its parent as one more captured variable | Flood, 2012-05-21 (`11beddd1d6`, cut) | `BaseTask.getCurrentTask` |
| 26 | `CodeGen.forSubscriptExpr` after its `throw` (`:5629`) | Compile `a[i]` | note signed "JWM", Maessen, 2009-09-04: "It ought to be turned into a MethodInvocation" | The rewriting does so. Place-and-form's report keeps the method, which throws, on purpose |
| 27 | Ten of `CodeGen`: `cgWithNestedScope` (`:758`), `normalizeParamsToList` (`:1229`), `sampleLookupTable` (`:2839`), `generateWrapperMethodCode` (`:3099`), `makeBoring` with `isBoring` (`:3888`), `oprTaggedGenericStemNameKP` (`:6361`), `putExtendeeField` (`:6658`), `exprOptType` (`:7715`), `implMethodName` (`:8918`), `setCw` (`:9136`). Three of `OverloadSet`: `tweakedSubtypeTest` (`:699`), `generateLeafCall` (`:1923`), `notGeneric` (`:2703`) | A step each of writing a class file | Maessen, 2009-05-05, the first; Chase, 2009 to 2012, the rest | In order: `new CodeGen(this)`; the same expression in `FnNameInfo`; the pattern written by `generateGenericMethodClosureFinder`; the names of `Entry`; `Naming.mangleFortressIdentifier`, whose spelling can be undone; its twin beside it; the instruction at its use; `getExprType`, called directly; `Naming.fmDottedName`; the field; `normalizeSelfType`; the loop over the arms (`:1795-1812`); `isGeneric` (`:1861`) |
| 28 | 22 constants of `compiler/NamingCzar.java`: four of readers and writers (Steele, 2011-07-12), `descFortressNN32` (2011-11, not traced), `descObject` (Naden, 2011-08-11), `fortressExecutable`, `…Run`, `…RunType` (Maessen, 2009-06-16), `internalBoolean`, `Double`, `Long` (Flood, 2009-03-09), `internalFloat`, `Int`, `stringArrayToVoid` (Ryu, 2009), `internalCharacter` (Naden), `internalFortressStringVector`, `ZZ32Vector` (Flood, 2011-09-07), `jvmSignatureForNObjects`, `logLoads` (Chase), `optimizedcache` (Flood, 2010-03-12), `primordialTask` (Flood, 2009-05-28) | The JVM's spelling of a class or method, in one place | as named; **all the team's** | One-line spellings. Where the thing is still used, its spelling stands at the use |
| 29 | `nativeHelpers/systemHelper.java` (48), `FortressExecutable.runExecutable` (`:75`, a comment) | Start a program, and put the words of the command line into `args` by reflection | Maessen, 2009-03-31 (`9fe4434d9b`); Flood, 2009-04-01 (`b4de951a77`) | `MainWrapper.cachedArgs`, Chase, 2012-06-14 (`6b5517af61`), read by `import CompilerSystem.args` |
| 30 | `compiler/runtimeValues/FString.java` (32) | The compiled path's first string | Flood, 2009-03-09 (`2f8744701d`) | `FJavaString`, 2011-11-17, by Steele or Chase: both committed the file that day (`3404a756da`, cut; `8d670cd194`) |
| 31 | `FortressExecutable.useHelpJoin` (`:31`, `:54`), `FORTRESS_HELP_JOIN` | A worker that waits for a task runs others meanwhile | Maessen, 2009-12-18 (`7a77949a4d`) | `java.util.concurrent`'s `join` helps by itself (`BaseTask.java:306-308`). The change of pool, `2ed045233b`, 2026-08-19: **the revival's** |
| 32 | `nativeHelpers/simplePrintArgs.java`, `simplePrintResult.java` (39) | Print what a call got and gave | Flood, 2009-07-01 | The `debug` switches of the run time |
| 33 | `InstantiatingClassloader`: five forms of `eep` (`:751-781`), `getRTTIclass` in comments (`:2687-2750`), the second half of `mustUseSystemLoader`; the second `castTo` | Print from generated code; find a type's description class; ask Java's security manager before a load | Chase, 2010-09-17 (`dfc66c3e8e`); Naden, 2011-08-01 (`babe99f3bb`); Chase, 2009-07-29 (`4179cee844`) | The debug switches; `RTHelpers.java:19-57`, where the method moved; Java has no security manager now |
| 34 | `runtimeSystem/Naming.java`: `isEncodedConst` (`:408`), `deDollar` (`:478`), `mangleFortressFileName` (`:762`). `Instantiater.getInstanceName`, `FStringVector.asSring` (`:34`, misspelt) | Is this static argument a number? Undo one level of escaping in a name. Spell a file's name | Chase, 2010-06-11; Maessen, 2009-10-07, and Chase; Chase, 2009-11-25; Ryu, by 2010-05-22; Flood, 2011-08-16 | `runtimeSystem/CompiledName.java`, **the revival's**; names have one level of escaping since; `mangleFortressIdentifier`; the field; `asString` of the sibling classes |

**Five successors are the revival's, whole or in part:** those of 8, 10, 18, 31 and 34. Two more stand behind pieces that are gone already: the one reader of names and the one table of native types (section 5).

### 2.2 Group two: nowhere else, and worth finishing

**1. Object expressions compiled, by lifting them out.** `compiler/desugarer/DottedMethodRewriteVisitor.java` (117 lines); `boxedRefMap` in `compiler/Desugarer.java:118` and `DesugaringVisitor.java:66`, always empty; the switch `Shell.getObjExprDesugaring` (`:274`), which nothing reads; four lines of the root `build.xml` (`:1271`, `:1309`, `:1345`, `:1389`) for a test that is gone; `AbstractMethodChecker.checkObjectExpression` (`:224`) with two trace functions (`:77`, `:218`).

- *What and how.* An object can be written where a value is needed, as in the team's test `ProjectFortress/tests/objectCC_mutVar1.fss`:

        object O(var v: ZZ32)
            bar(): T = object extends T
                          inc(): ZZ32 = do v := v + 1; v end
                       end
        end

  The converter makes a named top-level object of it. What the object uses from outside becomes its parameters. `v` changes on both sides, so it moves into a box that both hold: `boxedRefMap` says which fields read through the box. The visitor that is left rewrites `self.m(…)` inside the object where `m` is the outer object's.
- *Who, when.* Angelina Lee, 2008-07-25 to 2008-08-21 (`0985ada284`, `f442affdff`), with Ryu. Ryu removed the other five files on 2010-07-26 (`9e6082f875`). The check: Steele, 2011-12-28 (`3dad6703e4`): "the eventual plan is to lift all object expressions to become top-level objects with generated names".
- *Where it lives.* Nowhere on the compiled path. I looked for a pass over `ObjectExpr` in the desugarers, the checker and the code generator, which throws "Can't compile ObjectExpr" (R-375). Walk has its own way (`interpreter/rewrite/DesugarerVisitor.java:930`).
- *What would finish it.* A pass after the checker that does what Lee's did, with Lee's list of cases: constants, mutable variables, type parameters, shadowed names, exits to an outer label. The code is at `9e6082f875^`, 2,775 lines, written against the old checker, so it is a design and not a patch. Flood's box of 2012 can serve as the box. With the object named, `checkObjectExpression` can report what it gathers, which closes R-1303.
- *Choices.* Plan it after the switch-over, with R-375, R-1303 and R-1312, as `PLAN.md:85` has them. Or before, if a program that you want asks for it. microGPT does not. **Recommendation: after, starting from Lee's design. All pieces stay until then.**

**2. Components made of components.** `scala_src/linker/HygienicRenamer.scala` (293); `GraphRepository.addComponentComprisesDependencies` (`:317`) and `collectComponentDependencies` (`:1117`, its one call a comment at `:372`).

- *What and how.* `component Gary comprises {Ralph, Rita} end` makes one component of two. Both may have a private `helper`. The rule gives each name its address: `Gary?Ralph?helper`. A name that Gary exports stays. The two methods bring the parts into the build and collect what they import.
- *Who, when.* Eric Allen, 2009-08-14 and 2009-09-01 (`824569ffb8`, `fbeca1a030`).
- *Where it lives.* Nowhere else (`reviews/repository-harvest-2026-12-23/REPORT.md`, 3.1). The store of January 2012 in `bin/comp/` fails for the lack of it.
- *What would finish it.* Declarations and operators renamed as well as uses, the calls put into its walk, and the merge of the parts. That report sizes the ways at 1.5 to 3 rungs, after R-320.
- *Choices.* With the fortress operations of the "After the switch-over" list (`PLAN.md:301`), or not at all. **Recommendation: with them. The pieces stay.**

**3. How many bits a value needs.** `compiler/optimization/Unbox.java` (250).

- *What and how.* For each type, its width in bits and the Java types that hold it. `ZZ32` is an `int`. `value object CC64(re: RR64, im: RR64)` is its fields side by side. A type with one value needs no bits. A closed set of types, `trait Shape comprises {Dot, Line} end`, is a small tag and the data in one number.
- *Who, when.* David Chase, 2009 (`@author dr2chase`).
- *Where it lives.* In the design of the table of representations, which cites it for the numbers, the fields and the one-value case (`representation-design/01-table-and-codegen.md`, sections 2.1 to 2.3). In code, nowhere yet: rung C1 is not built. The packed `comprises` set is left boxed there on purpose (Q6).
- *What would finish it.* C1 (`00-rungs.md:40`), phase 6. For the tag, a later rung.
- *Choices.* When C1 is built, let the file go, or keep it for the tag. **Recommendation: keep it until the tag is built or decided against. C1's own class should name it.**

**4. A walk that remembers the type parameters in reach.** `scala_src/useful/KindEnvWalker.scala` (55).

- *What and how.* A pass over the tree that knows, inside `f[\T extends Number\](x: T)`, what `T` is, and forgets it at the end.
- *Who, when.* Justin Hilburn, 2009-08-21 (`002cc6d9e4`). In use for three weeks.
- *Where it lives.* As an idea in one place, nowhere. Its lines stand again in `TypeHierarchyChecker.scala`, in `typechecker/OverloadingChecker.scala` (`:526`, `:545`, `:679`) and, by hand, in `nodes_util/TypeInstances.java`: all the revival's.
- *What would finish it.* A hook that lets a pass say what it keeps, and the passes as its subclasses. Part of a rung; the byte comparison and the tests of refusals show it.
- *Choices.* A rung of its own, or with the next one that edits those checks. **Recommendation: with the next one.**

**5. The parallel half of a tuple assignment.** `AssignmentDesugarer.scala`, and the note at `AssignmentAndSubscriptDesugarer.scala:89`, which both old copies have too.

- *What and how.* In `(a[f(x)], b[g(y)]) := (p, q)`, the parts `f(x)`, `g(y)`, `p` and `q` may run side by side. Hilburn's version binds them as one tuple, which Fortress evaluates in parallel. Steele's binds one after the other: nested binding tuples did not work, which "merely loses a bit of potential parallelism".
- *Who, when.* Hilburn, 2009-08-20. Steele, 2011-10-04 (`fc1937ae0b`).
- *Where it lives.* Only in the unused file and the note. The specification says "in parallel where possible".
- *What would finish it.* Whether the binding of a nested tuple works today is not tried. If it does, a few lines.
- *Choices.* Finish it, or leave the note. The code generator starts tasks only where it judges the parts large, so a gain is rare. **Recommendation: leave the note; take it up if a program in phase 6 shows the cost.**

**6. A clock for each block.** In `TransactionRecord.java:39-57`.

- *What and how.* Each record has its own `snapshot`, and a nested block watches its parent's. Flood's later design has one clock for the whole program.

        atomic do
          (atomic do p = u; q = u; … end, u := u + 1)
        end

  Here the nested block can see two values of `u` (R-984): the outer block's write moves no clock. A clock in the outer block that its writes move would show it. [inferred by the harvest; nothing was tried]
- *Who, when.* Flood, 2012-01-31. No reason on record for giving it up.
- *Where it lives.* Nowhere else: `Transaction.java` has the one `global_lock`.
- *What would finish it.* R-984's repair.
- *Choices.* Keep the sketch for it, or write the hint into R-984's row and let the sketch go. **Recommendation: the second. The draft of the note is in section 6.**

### 2.3 Group three: nowhere else, and it stays

For each, "leave it, and name it" is the recommendation. The other choice, to finish it, serves nothing on the plan today.

1. **The interpreter calls compiled functions.** `compiler/codegen/Common.java` (68). For each top-level function, a static method and a small class that walk can call, "Simplest case, foo():() = ()". Chase, 2008-10-29. The first step stands in `interpreter/env/ClosureMaker.java`. Looked for in walk's calls and in the code generator: nothing else. It would need one form of value on both paths, which the shared helpers do not give. After the switch-over it could matter again, with one library for both.
2. **A database as the store.** `repository/JavaDBRepository.java` (246). Allen, 2009-06-16. "The resident fortress" of the specification. It connects and disconnects. That the store can be exchanged lives in `FortressRepository`; that it be a database, nowhere. Finishing it: 1 to 1.5 rungs by the harvest's section 4, D, and one JVM at a time could open it.
3. **Walk's names compiled.** `compiler/environments/` but `SimpleClassLoader`, and `compiler/phases/EnvGenerationPhase.java` (1,181 lines with their test and benchmark); the phase is commented out at `PhaseOrder.java:147`. A component's top-level names become a class with one `switch`, in place of a hash table. Michael Spiegel, 2008-06-18 (`c15629abf1`); benchmark, 2008-08-28 (`dff3002aed`). `CUWrapper` can still read it, behind the property `fortress.test.compiled.environments`, and `NamingCzar` takes two name endings from it. On the compiled path each name is a class or a field, which is the same idea carried further. For walk, nowhere.
4. **The optimizer of bytecode.** `compiler/asmbytecodeoptimizer/` (42 files), `bin/BytecodeOptimize`. It follows the values through each method, writes small wrappers into their callers, and takes out a boxing that an unboxing follows. Flood, 2010-03-12 (`b54ba0abbd`) to 2010-07-15. It fails on today's classes (F-502). The unboxing in the code generator (P-33, P-192) reaches the same goal before the bytecode is written, and HotSpot writes small methods into their callers. The way, on finished class files, is nowhere else. `CodeGenMethodVisitor` reads its table of instruction names.
5. **A shortcut for `self`.** `TypeAnalyzer.removeSelfAsSubtype` (`scala_src/types/TypeAnalyzer.scala:643`). Is `self` in `trait T comprises {A, B}` a subtype of `U`? It asks for `T` alone. The live `removeSelf` keeps `{A, B}` too and so can say yes more often. Chase, by 2011-06-30 (`ae2a8504b0`, cut). The comment ends "but does that matter?".
6. **"Any object" as the default bound.** `PreDisambiguationDesugaringVisitor.rewriteStaticParamExtendsClause` (`:138`), behind `Shell.getExtendsObjectPreDesugaring()`, set to false at `Shell.java:390` and `:403`. `f[\T\](x: T)` is read as `f[\T extends Object\](x: T)`. Steele, 2012-05-28 and 2012-05-30 (`91e71e62ee`, `afb02f41d7`). The rule on record is that an unbounded parameter is bounded by `Any`, so that it takes tuples and functions. The distance stage reads that line of `Shell`.
7. **A printer of values.** `CodeGen.printExprAndClassInfo` (`:2446`). It writes instructions that print a value and its class while the program runs. Flood, by 2011-05-10 (`afa086fd40`, cut): "May be useful for debugging expr types". Looked for in `CodeGen`, `MiscCodegenFunctions` and `Utility`: no other.
8. **Stops for a debugger.** `exceptions/TypeError.b0` to `b5`, empty functions to stop at, and five repeated covers (`ExportChecker.scala:275-290`; stops also at `:231`, `:235`, `:299`, `:361`). Chase, 2011-11-02 (`7383510785`): "multiple shots at figuring it out when it finally goes wrong". The same commit "Might have gotten rid of Heisenbug". The repeated covers cost time (section 4).
9. **A type's own getters by their bare names.** `compiler/disambiguator/LocalGetterSetterEnv.java` (47). Inside a type, `left` could stand for `self.left`. Hilburn, 2009-06-01, with the reason against it in the code: "the libraries break horribly if we leave them off". On 2009-09-05 Ryu repaired the libraries and dropped the calls (`c86b8a9c5b`). The specification agrees (`basic/traits.tex:438-442`). The harvest of 2026-12-23 said that it may go. I keep it here, since its idea was given up and not carried on. It hurts nothing.

### 2.4 Not in the 49

- **About 119 helpers that only the compiler's prelude binds** go with the prelude (P-37). `interpreter/glue/prim/IntLiteral.java` and `FloatLiteral.java`, whole, stay by fork N11 (`PLAN.md:72`); 23 of the 202 classes of item 8 are in them.
- **Commented-out lines.** `CodeGen.java` has 576 lines that start with `//` in the coming tree, about 175 of them code by a rough test. It had 678 and 245 in the team's last tree. I read those named above, not each.
- **More classes of the team's without a caller, which no list has.** `evidence/Unused.java` finds them; I read the heads of most, not their history, so they are not judged. Among them:
  - nine contention managers of walk's transactions, beside `GreedyManager`, which `FortressTaskRunner.java:28` uses; `Recoverable`, `GracefulException`. Six of these files name Bill Scherer or Maurice Herlihy as author;
  - in `useful/`: `ISO8601`, `Pickup52` (a program that shuffles cards), `LongLatticeOps`, `MinimalMap`, `Memo2P`, `Memo2PCL`, `LazyMemo1P`, `LazyMemo1PC`, `PairOfComparable`, `PredicateComparator`, `ComposedComparator`, `IterableOnceTranslatingList`, `TTarrowSetT`, `Visitor1`, `UsefulPLT`, `UnicodeCollisions`, `VotingRoundCalc`;
  - empty starts: `ScoutVisitor`, `IndexedEnv`, `STraitDef`, `SObjectDef`, `ProdNat`;
  - `parser_util/NameAndImportCollector`, `numerics/CheckBlasEnvironment`.

## 3. The revival's own leftovers

No patch is written: the order asks for the report. Found by a search over the 4,392 classes of the coming tree's build (`evidence/Unused.java`, `filter.py`, `cand.py`), then each by hand in the Java, the Scala, the `.fss`, `.fsi` and test files. "Byte comparison alone" means that `explorations/coordinator/tools/byte-oracle/oracle.sh` shows the patch right, since the compiled path's class files cannot change if nothing used the code.

| leftover | written by, last caller gone with | the patch | shown by |
|---|---|---|---|
| `nodes_util/NumeralNumbers.signedValue()` (`:121`) | `a26e74f5c8`, 2026-11-09; no caller found since | delete the method | byte comparison alone |
| `CodeGen.paramTypeAtInstance(Type, StaticTypeReplacer)` (`:915`), the shape with a replacer | `06cd094706`, 2026-11-17; class-plan-switch, `f186e6da3a` | delete three lines; the shape beside it stays | byte comparison alone |
| `interpreter/glue/prim/NN32.java:276-294`: `WrappingNegate`, `WrappingAdd`, `WrappingSub`, `WrappingMul`; and `IntLiteral.java:266-294`: `ToZZ32`, `ToZZ64`, `ToNN32`, `ToNN64`, `ToZZ` | `ab914b6e07`, 2026-09-26, bindings gone by `b71495ca44` and `f7a33b97bc`; `9d2e4c8563`, 2026-10-02, bindings gone by `3de571bac7`, 2026-11-09 | delete nine classes; the team's rest of both files stays | **not** by the byte comparison: walk finds these classes by a name in a string. The search for `glue.prim.NN32$Wrapping` and `glue.prim.IntLiteral$To` over the whole tree finds none. A build and walk's suite show the rest |
| Eight helpers `make{ZZ8,ZZ16,NN8,NN16}FromZZ32WithSpecialCompilerHackFor…ResultType` and `makeZZ32From…ArgumentType`, in `simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith`, `simpleUnsignedShortArith` (`:15-16` of each) | `e143d45f00`, 2026-12-20 | none here: `NativeTypes` still puts their names together, and native-node's report plans the removal of all fourteen such helpers with a later piece | that piece |

Not leftovers, though the search lists them: the Scala objects' forwarders; constants that `javac` copies into their users; `BaseTask`'s methods that generated code calls; what `ArrayOps` holds, named by `NativeApp.ARRAY_OPERATIONS`; `FortressMethodAdapter.visitNestHost` and `visitNestMember`, which ASM calls.

## 4. The work done for nothing

**Both named items are repaired, before batch 45.** The text of the Java call stack: `f915db8ac1`. The checker's repeated check: `572d18036b` (`STypeChecker.scala:571-576`, only at the checker's debug level 1). For the first, its rung measured a compile of `CompilerBuiltin` at 43.7 and 48.4 s before, 39.9 and 32.2 s after, under load, with processor times that differ by less than their noise.

**Six are left, all the team's code.** The costs are by reading; nothing is measured, and no saving is claimed.

| what | cost | the patch | shown by |
|---|---|---|---|
| `CodeGenMethodVisitor`'s constructor (`:66-72`) wraps every method in a `TraceMethodVisitor` with a `Textifier`. The text is read by `dumpBytecodes` (`:105`) at debug level 2 alone; `getText()` (`:114`) has no caller | every instruction of every method is written as text, and kept until the method ends. The largest of the six, I think | wrap only where `Debug.isOnFor(2, CODEGEN)`, as `ManglingClassWriter:292` does with `TRACE_METHODS`. The team's printer stays | byte comparison alone |
| `ParallelismAnalyzer` (`:70`, `:74`, `:78`) joins a node's text before `Debug.debug` asks whether to print. `isComputeIntensive` (`:109`) first writes out the whole table (`:86`) | for each question, the text of each node in the table: table size times questions | pass the parts to `Debug.debug`, as `CodeGenMethodVisitor` does, and ask `Debug.isOnFor` before the table | byte comparison alone |
| `AbstractMethodChecker.checkObjectExpression` (`:224`, called at `:246`) gathers all methods of each object expression and reports nothing | one gathering for each object expression. Few checked programs have one, since the compiled path cannot compile it (R-375) | none: it is the start of R-1303 | |
| `CodeGen.exportedToUnambiguous`, and the list of item 5 of 2.1 | one table entry for each declaration of an overloaded function; one empty list for each object | delete, with items 5 and 6 of 2.1 | byte comparison alone |
| `Transaction.topLevelTransaction` | one write for each transaction | delete, with item 7 of 2.1 | the tests of `atomic`; class files of the run time are not in the comparison |
| `ExportChecker.scala:275-290`: one cover computed five more times for each missing declaration | only where a program is refused | compute once; stop where a debugger's switch is on. The stops `b0` to `b5` stay | **not** by the byte comparison: a refused program has no class file. The tests of refusals show it |

## 5. The coming tree beside the list

Base `edd573470`, coming tree `dbfff2dfbe` (code `58288664f0`): climb batch 45's run 1 to `8832543ed7`, then the ten pieces, one commit each. Compared by name for each item of the list, by `git diff --diff-filter=D`, by the definitions that are gone (`evidence/defs.py`, `where.py`), by the comments that are gone (`comgone.py`), and by the search over the class files of both builds.

**Taken out, from the list**

| piece | by | where the idea lives |
|---|---|---|
| The loader's `functionTemplateNameDetailed`, Chase, 2011-07-19 (`765000bd4d`), and `stringListToGenericOfObjects` | run 1's rung "one reader of names", `161dcd700a` | `runtimeSystem/CompiledName.java`: `read`, `spell`, `argumentTexts`, `template`. The rung's report has a table of each method that went |
| `OverloadSet.oMangle`, Chase, 2009-05-11 | entry, `0ac013841c` | `NamingCzar.ownName` |
| `NamingCzar.fortressZZType`, Jean-Baptiste Tristan, 2012-01-04 (`4305f45d91`) | native-node, `efa1d03e36` | `compiler/NativeTypes.java` |

**An idea of the list carried out:** item 10 by class-plan-switch, item 18 by tree-check (section 2.1).

**The two sketches of transactions:** runtime-alone took them out (`c4a972604f`) and put them back (`039ed9644c`), for the clock in each record. My unfinished report of 01:30 UTC said that they go; it was wrong. `Unprinter.java` stands too.

**Whole files gone:** `compiler/BuiltinPrimitiveRewriter.java`, the revival's, into `NativeTypes` and a node of the tree; `compiler/nativeInterface/SignatureParser.java`, the team's, moved to `runtimeSystem/`, with its three members that counted JVM slots carried into `runtimeSystem/Slots`. `ManglingClassWriter` and `ManglingMethodVisitor` moved to `runtimeSystem/`.

**In use until then, and replaced: 54 methods of the team's** (57 in `where.py`, less three of the table above)

| by | methods | successor |
|---|---|---|
| run 1 | 16: the readers of names (`genericTemplateName`, `functionTemplateName`, `isExpandedOx`, `extractStringParameters` and their like), `equalLValue`, `equalListLValues`, `outFinder`, `generateTaskCompute`, `boundPattern` | `CompiledName`; `ExportChecker.satisfiedField`; `STypesUtil`; `generateTaskBody`; the union's `typecase` of the rung on results |
| entry | 12: the nine that made names of arms and closures in `OverloadSet`, `actuallyOverloaded`, `matchingCount`, `resolveMethodAndSignature` | `compiler/codegen/Entry.java` |
| native-node | 10: the tables of `FortressMethodAdapter`, `fortressTypeForForeignJavaType`, `jvmTypeExtendsAny`; the unit test `NamingCzarJUTest.testForeign` | `NativeTypes`; the test's two assertions stand in `NativeTypesJUTest:71-73` |
| one-evaluator | 6: `genParallelExprs`, `forExprsParallel`, `forExprsSerial`, `forDoParallel`, `evaluateSubExprsAppropriately`, `evalArg` | `evalBeside`, `forkBeside`, `evalArguments` |
| class-plan-switch | 5: `dumpMethodChaining`, `generateForwardingFor`, `dumpOverloadedMethodChaining`, `partitionByMethodArgCount`, `dumpTraitMethodSigs` (Chase, 2011 and 2012) | `ClassPlan` |
| place-and-form | 4: `conditionallyCastParameter`, `pushParamsNotSelf`, `infiniteLoop`, `asm_loadop` | `Slots`, `Form`, `Wanted`; `castToBottom`, called directly |
| all-errors | 1: `StaticChecker.addErrors` | the list of errors that each stage adds to |

About a dozen of these are in no report by name, `testForeign` and `addErrors` among them. Each was a helper whose callers were rewritten.

**Comments of the team's that went:** two calls of `generateRuntimeInstantiationClass` (Naden, 2011-08-01, `babe99f3bb`), whose body still stands as a comment (`CodeGen.java:2692`) and whose work `RTHelpers.loadClosureClass` does; the 42 commented lines of `oxfordSensitiveSubstitution`, in `CompiledName`; a note on `Character` in `NamingCzar`; debugging lines.

**New without a caller, the team's.** Checked by text: `CodeGen.popAll` (`:825`, Maessen, 2009-06-12) and `singleName` (`:3882`); `OverloadingOracle.getNoSelfDomainType` (`:488`, Chase, 2012-01-25), which stands under the team's own note "TODO: REMOVE THE FOLLOWING FUNCTIONS"; `STypesUtil.declToTraitTypeEnhanced` (`:470`) and `staticParamsToArgsEnhanced` (`:455`, Chase, 2011-06-13); `StaticTypeReplacer.replaceInEverything` (`:105`, Chase, 2012-05-08); `Useful.listTranslatedInDelimiters` (`:122`, `:136`, Chase, 2011-02-07); `FnNameInfo.getTrait_static_params` (`:344`, Naden, 2012-05-30); the forms of `NamingCzar.apiAndMethodToMethod` and `…Owner` that take a `Functional` (`:576`, `:611`); the constants `NamingCzar.descClass` (`:200`) and `Naming.ARROW_OX` (`:1204`). Their work is in `ClassPlan`, `Entry` and `CompiledName` now. They belong to no group yet.

## 6. Drafts for the ledger, without numbers

1. **New row.** | — | the compiled checker prints five lines of its own workings to standard output before it refuses an object that lacks a method's body: `This domain: …`, `Concrete methods and domains: …`, `More specific concrete methods and domains: …`, `Domain union of … is …`, `Domain … is not a subtype of …` | implementation gap (checker) | none in the specification | no test | `AbstractMethodChecker.scala:112-117`; Steele's note of 2012-05-30 there calls the last "a lousy message". The error itself follows and is right. Seen printed by the all-errors piece's runs (its report, "Defects found and not repaired"); no run of mine. The repair: print them where the checker's debug switch is on. |
2. **Note for R-984.** "A hint of the team's: in the sketch of 2012-01-31 (`TransactionRecord.java:39-57`, Flood) each record had its own clock, which a nested block watched in its parent. A clock in the outer block that its own writes move would show the write that this row says is missed [inferred, not tried]."
3. **Note for R-1303.** "`AbstractMethodChecker.checkObjectExpression` (`:224`) already gathers the methods and finds the abstract ones. Its error is a comment, since an object expression has no name. It can report once R-375's work gives the object a name."
4. **Note for R-375**, whose text already points to Lee's converter: "What is left in the tree besides `DottedMethodRewriteVisitor`: `boxedRefMap`, always empty (`Desugarer.java:118`, `DesugaringVisitor.java:66`), and four lines of the root `build.xml` for a test that is gone."

No row is closed by this work.

## 7. Corrections to `architecture-debt-2026-12-22/RANKED.md`, section 9

- **`argsMatchParams` is not code.** It stood inside a comment in the team's last tree already.
- **"The rest of the team's pieces here are not yet studied"**: they are, here.
- **The two repeats "done for nothing" are repaired** (section 4). Six others are listed there.
- **`checkObjectExpression` is not on that list, but the review behind it names it as useless work.** It is the start of R-1303.
- **Four names are gone** in the coming tree (section 5).
- **724 commented lines of `CodeGen.java`** are 576 there.
- **Missing from the list:** 202 of walk's native classes, five and four of the revival's in the same folder, and the classes of 2.4.
- **"About 150 lines of the checker that seem never to run"** stands: still read, not shown.
- `coordinator/map/dormant-code.md:232` calls `HygienicRenamer` "finished, unwired". It is a sketch.

## 8. Decisions

**Taken, and why**

- *A piece whose successor is the revival's counts as "lives on", and is marked.* P-210 asks that the curator has seen both before such a piece goes, so the mark is what the decision needs.
- *`LocalGetterSetterEnv` stays,* against the harvest's reading. Its idea was given up, not carried on.
- *`FValueHandle` and `TransactionRecord` count as living on,* with the clock as an item of its own in group two. So the decision on the files does not wait for R-984.
- *The debugger's stops stay, and only their repeated work is named* (section 4).
- *No program was run.* No claim here needs one, but for question 3.

**Not taken, for the curator**

1. **Which of the 34 may go?** Options: (a) none, as "they hurt nothing"; (b) the eight of the first list, in one small rung; (c) all 34. Needs the answer: that rung, and each rung that edits one of these files. For (b): each of the eight shares a name with live code, or is a copy that an editor must judge, or had to be edited by one of the ten pieces, or runs for nothing. A build and the byte comparison show six of them right (1 to 6), the tests of `atomic` item 7, walk's suite item 8. Against (c): 26 of them are in nobody's way, and each deletion costs a review. Whether you have seen the five successors that are the revival's matters most for 8. **I recommend (b), at the switch-over's names batch or after it.**
2. **Walk's 202 native classes: go, or stay?** The record already keeps two whole files of them, `IntLiteral.java` and `FloatLiteral.java` (fork N11, by P-210), which hold 23. Options: (a) all stay, by the same reasoning; (b) all go with the prelude, those 23 too; (c) leave each to the rung that works on it. Needs the answer: the switch-over's names batch. A class here is one operation, as `a + b`; the operation stands in the shared helper. Before (b), the 23 declarations that I did not follow must be looked up. **I recommend (b), one answer for all of them.**
3. **An assertion in the checker, over one run of the suites,** to show that nothing reaches the cases of item 15, about 150 lines. Options: run it with the next gate that has room, or leave the cases. Needs the answer: only the removal of those cases. **I recommend to leave it until a rung works on those files.**
4. **The dozen pieces that the ten pieces left without a caller** (section 5). Options: the later pieces delete them, since their callers were consolidated and their work lives in the one place; or they stay. By P-210's last sentences the first is allowed. **I recommend the first, in the pieces' own follow-up.**

## 9. For the skills and the record

**Rules for the skills**

- *A list of dead code is stale as soon as a batch lands.* Four of its names were gone and both of its speed items were done two days later. Compare it with the tree that is coming before any deletion.
- *Walk's natives are bound by a string.* A search of the class files calls all 312 unused. The bound ones are found by `glue.prim.` in the `.fss` and `.fsi` files (`evidence/prim.py`).
- *Names put together from parts:* `NativeTypes` spells the transfer helpers' names from parts, so a search for a whole name finds none.
- *A commit without a parent proves no author.* In this repository `git log -S` needs `--full-history --min-parents=1`, and the answer is then the latest possible date.

**For FACTS.** One fact, established by reading: *of the 312 classes of walk's natives in `interpreter/glue/prim`, 31 are bound: 28 of `Reflect`'s and `StringPrim$ThrowError` by the library, and two by a test file each; an operation on numbers, characters, strings or files is the static helper of `nativeHelpers/` that its declaration names.* Limits: read at `dbfff2dfbe`; no run. The choice that a worker would get wrong: to repair walk's `ZZ32`, `RR32` or `Char` operation in the class of that name.

**Commands.** `java Unused.java <build folder>` lists each class, field and method that no other class file names; `filter.py` drops generated and test classes; `cand.py REV` and `cand.py TEAM` split the rest by the team's last tree. The folder `evidence/` has them, with `leftover.py`, `first.sh` and `who.sh` for the history. Some hold the paths of this container.

**Not done:** the writer of each commented draft (item 11) and of the single native classes (item 8); the commented lines of `CodeGen.java`, one by one; the classes of 2.4.
