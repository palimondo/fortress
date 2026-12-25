<!-- The dead code of the compiled path, read by P-210: for each piece of the team's on the list of architecture-debt-2026-12-22/RANKED.md, section 9, what it was for, who wrote it, where its idea lives on and what would finish it; then the revival's own leftovers and the work done for nothing. UNFINISHED, paused 2026-12-25: the checker's and most of the code generator's pieces are studied, the run time's and the phases' small ones are not; no code is changed yet. Branch probe/dead-code, base edd573470. -->

# Dead code, read by P-210

## Where this stands: paused, unfinished

- **Nothing in the original tree is changed on this branch.** There is no patch yet. Nothing was built and no Fortress program was run.
- **Part 1, the team's pieces:** the checker's and most of the code generator's are read with their history (below). The run time's small ones, the phases' small ones and 23 names of `NamingCzar` are not.
- **Part 2, the revival's leftovers:** two searches made, not yet sorted. No deletion is decided.
- **Part 3, the work done for nothing:** both named items are already on the base (below). Three of the same kind are left.
- **Next:** finish part 1, sort the searches of part 2 and name the commit of each find, write the edits of parts 2 and 3; then, when a lane is free, the build, the tests and the measurement.

## 1. The team's pieces in plain words, so far

No deletion is recommended. "Lives on" names a place that I read today, unless the line says otherwise.

**Studied before** (`explorations/reviews/unused-files-harvest-2026-12-23.md`, `explorations/reviews/repository-harvest-2026-12-23/REPORT.md`): the seventeen small files, `HygienicRenamer` and `JavaDBRepository`. Their findings stand and are not repeated here yet. `FValueHandle` and `TransactionRecord` are deleted by the branch `probe/runtime-alone`, so they leave this list.

**The checker**
- **The first solver for unknown type arguments.** It collects what a call demands of them and finds types that fit. A second solver, the one in use, took its place.
- **A comparison of two methods.** It says whether a method of a subtype hides, narrows or overloads an inherited one. Written for the code generator, never called. I have not yet looked for its idea elsewhere.
- **The check of an object written inside an expression.** It gathers all the methods and then reports nothing, because such an object has no name. It waits for the work of R-375.
- **Stops for a debugger.** Empty functions, and one check repeated five times, to catch a fault that came and went. Their commit believed the fault repaired.
- **About a dozen small helpers.** Most have a near twin in use beside them.
- **Cases for forms that an earlier phase rewrites** (subscripts, some assignments, `for`, chained comparisons). Whether they are ever reached needs a run of the suites.

**The code generator**
- **Sorting the top-level values so that each is computed after those it needs.** Given up nine days later for a better way, which is in use: each value has a class of its own, and the JVM computes it at its first use.
- **A plain parent class for all instances of a generic type.** A step towards choosing among overloads of generic types. Switched off. What took its place is not yet established.
- **A printer of a value and its class while a compiled program runs.** A debugging aid. I know of no other; not yet searched.
- **Handing a task its parent as one of its captured variables.** Today the task asks for the current task instead.
- **The compile of a subscript,** behind a `throw` that says no subscript should reach it.
- **A list of the fields that an object sets at its start.** Always empty; another list does its work.
- **About ten small helpers,** each with its twin in use or its use gone.

**Not yet studied:** `InitializedInstanceField`'s neighbours in the run time (`systemHelper`, `FString`, the parts of the loader, of `Naming` and of `Transaction`), the two old copies of the assignment rewriting, `compiler/environments/` with its phase, `boxedRefMap`, the switches of `Shell`, the private methods of `GraphRepository` and `Disambiguator`, `Unbox.java`, the bytecode optimizer, and the 23 names of `NamingCzar`.

## 2. The detail, so far

Paths are under `ProjectFortress/src/com/sun/fortress/`; lines are of `edd573470`.

**How far the history goes.** `main` in this clone is cut at `c41d7bfec1` (2026-12-23). The team's own history is here whole, 5,397 commits to `a874948ac`. The revival's is here to 2026-12-23 20:42, through `origin/wip/rehearsal-44`. So nothing had to be fetched. A date from a commit without a parent (the conversion's cuts) is marked "cut": the piece can be older.

### The checker

| piece | who, when | what is known |
|---|---|---|
| `scala_src/typechecker/ConstraintFormula.scala`, with `ConstraintJUTest` | The Java original: Dan Smith, 2008-01-11 (`1abfb613e2`), removed by Sukyoung Ryu 2010-07-23 (`11d4aa0df4`). The Scala test: Justin Hilburn, 2009-03-15 (`0e0dd60312`) | Constraints in disjunctive normal form, after Smith's "Java Type Inference is Broken" (its header). Its last user, `OverloadingOracle`, moved to `Formula` on 2011-09-30 (`9fcf5d879f`). Lives on in `typechecker/Formula.scala`. What it holds that `Formula` lacks: not yet compared |
| `compiler/typechecker/StaticTypeReplacer.argsMatchParams` | Nels Beckman, 2008-06-06 (`dd9d5d14b7`); Hilburn, 2008-06-11 (`91c3a7e5c6`) | **The list is wrong here: the method stands inside a comment already,** in the team's last tree too; the file is unchanged since. It checks that static arguments fit their parameters in number, kind and bound. `staticArgsMatchStaticParams` seems to be its successor, by name; not yet read |
| `scala_src/overloading/OverloadingOracle.scala:414-460`, `compare`, `narrows`, `shadows`, `overloads` | Hilburn, 2011-09-30 (`9fcf5d879f`) | They replaced three placeholders under "TODO: Implement the following functions for use in the code generator". Where the idea lives: open |
| the same file, `:289-361`, commented out | not yet traced | Three earlier forms of the Return Type Rule's check; the live one is `:79-91` |
| `useful/STypesUtil.oldInheritedMethods` (`:2603`) | earliest found: Hilburn, 2011-09-12 (`87bf3f6046`) | A start that gathers the inherited methods, groups them by name and answers `null`. Lives on in `inheritedMethods`, which the checker calls |
| `STypesUtil.makeLhsType`, `addLhsTypes` (`:378`, `:397`) | Hilburn, 2009-07-21 (`cc9221e026`) | The type of a list of bindings, and the way back. Ryu's `10a2fee013` (2010-06-13) changed their uses. Successor: open |
| `types/TypeAnalyzer.anyExclude` (`:507`) | Hilburn, 2010-07-26 (`e828b44b16`) | Do any two of these types exclude each other? Its twin `allExclude` is just above |
| `TypeAnalyzer.removeSelfAsSubtype` (`:640`) | first seen in Karl Naden's merge, 2011-07-13 (`83f1718697`); author open | Reads `self` as its trait alone for a subtype question. Its comment gives the reason and asks a question |
| `typechecker/CoercionOracle.mostSpecific` (`:66`) | Hilburn, 2009-04-02 (`ab00f28ad2`) | The most specific type of a set. The relation that it uses, `moreSpecific`, is below it |
| `impls/Functionals.noApplicableFunctions` (`:69`) | Hilburn, 2009-06-11 (`0087a918ff`) | The message for a call that no declaration takes. Hilburn rewrote those messages on 2009-08-07 (`be110d18be`) |
| `STypeChecker.equivalentTypes` (`:337`) | Hilburn, 2009-06-06 (`dc75ba359c`) | One line over `analyzer.equivalent` |
| `STypeChecker.getModsFromName` (`:379`) | Ryu, 2009-06-16 (`e0c3de9dea`) | A name's modifiers. `isMutableName` beside it answers the one question that was asked |
| `STypeChecker.getFnIndicesFromName` (`:401`) | David Chase, 2009-10-27 (`b2563fe0e3`) | A name's declarations, an imported name's too |
| `useful/SExprUtil.addSpan` (`:101`) | Scott Kilpatrick, 2009-09-22 (`c8651f06e9`) | Named only in a comment of `ChainExprDesugarer.scala:61` |
| `SExprUtil.haveTypesOrUncheckable` (`:56`) | Hilburn, 2009-08-07 (`34d28752e8`) | Its one use, `impls/Operators.scala:104`, is commented out |
| `useful/SNodeUtil.alphaRenameHeader` (`:217`) | Guy Steele, 2011-12-06 (`c8881cb29c`) | Fresh names for a header's static parameters. Steele's rewrite of 2011-12-28 (`3dad6703e4`) changed its uses |
| `AbstractMethodChecker.checkObjectExpression` (`:224`), and the two trace functions | Steele, 2011-12-28 (`3dad6703e4`) | "the eventual plan is to lift all object expressions to become top-level objects with generated names". Finished by R-375's work |
| `exceptions/TypeError.b0` to `b5`; the five repeated covers, `ExportChecker.scala:254-273` | Chase, 2011-11-02 (`7383510785`) | "multiple shots at figuring it out when it finally goes wrong". The same commit repaired `coverOverloading`, "Might have gotten rid of Heisenbug" |
| `impls/Misc.scala`, `SFor` and `handleGens` (`:139`) | Ryu, 2009-05-20 (`54226ad4f4`) | Reached or not: needs an assertion over a run of the suites, as do the cases in `impls/Operators.scala` and `impls/Functionals.scala:2113` |

### The code generator (`compiler/codegen/CodeGen.java`, unless named)

All 13 methods, the constant and the table are in the team's last tree.

| piece | who, when | what is known |
|---|---|---|
| `cgWithNestedScope` (`:770`) | Jan-Willem Maessen, 2009-05-05 (`3c381e568e`) | Lives on: `new CodeGen(this)` is written out at 22 other places |
| `normalizeParamsToList` (`:2333`) | Chase, 2010-02-09 (`f7e9d85da2`) | The same expression stands in `FnNameInfo.java:79` |
| `printExprAndClassInfo` (`:3553`) | signed "chf", Christine Flood; 2011-05-10 (`afa086fd40`, cut) | "May be useful for debugging expr types" |
| `sampleLookupTable` (`:4025`) | Chase, 2010-05-05 (`64e5f04dbf`) | The worked example of the comment at `:4120-4140`, whose pattern `generateGenericMethodClosureFinder` writes |
| `generateWrapperMethodCode` (`:4370`) | Chase, 2009-10-27 (`b2563fe0e3`) | A second name for a function, which forwards to the first. Uses changed 2010-01-13 (`2550415fe5`, "Cleaned out some dead code for unambiguous names") |
| `isBoring`, `makeBoring` (`:5357`, `:5367`) | Chase, 2009-08-31 (`6896886fbc`) | Spells a name with Java's letters alone. Uses changed 2011-06-02 (`e93cd48986`). Successor to confirm in `Naming` |
| `getTaskFreeVars` (`:6878`), `VarCodeGen.BaseTaskVar` (`:677`) | Flood, 2012-05-21 (`11beddd1d6`, cut) | Today the code calls `BaseTask.getCurrentTask` (`:6921`; `runtimeSystem/BaseTask.java:368`) |
| `oprTaggedGenericStemNameKP` (`:7957`) | Chase, 2012-01-13 (`3b7bda65eb`) | Its twin for static arguments, just above, is in use |
| `putExtendeeField` (`:8254`) | Chase, 2011-01-25 (`88b5bf907a`) | The same instruction is written at `:7767` |
| `exprOptType` (`:9351`) | Chase, 2009-07-14 (`daad17ba03`) | A type that may be missing. The method above it refuses a missing one |
| `implMethodName` (`:10734`) | Chase, 2011-06-02 (`e93cd48986`) | `Naming.fmDottedName`, called directly at `:956` and others |
| `topSortDeclsByDependencies` (`:10889`) | Maessen, 2009-09-16 (`194a8f11ea`) | Replaced by Maessen on 2009-09-25 (`134c49b565`), whose message gives the reason: components may depend on each other, and a value may start tasks. Lives on in `generateVarDeclInnerClass` |
| `setCw` (`:11006`) | Chase, 2012-03-22 (`4d419f3707`) | A setter; its getter is beside it |
| `emitErasedClassFor` (`:6826`), `EMIT_ERASED_GENERICS` (`:218`) | Chase, 2010-01-28 (`b91e84b393`) and 2011-05-05 (`37ed230634`) | "a step towards overloaded+generic dispatch". The body says "need to include erased superinterfaces" |
| `exportedToUnambiguous` (`:262`, `:503-545`) | Chase, 2009-10-27 (`b2563fe0e3`) | Filled at each compile, never read: "it looks like this information is currently unused" |
| `forSubscriptExpr` after its `throw` (`:7226`) | note by "JWM", Maessen, 2009-09-04 | "It ought to be turned into a MethodInvocation" |
| `initializedInstanceFields_O` (`:327`), `runtimeSystem/InitializedInstanceField.java` | Naden, 2011-06-28 (`cb03eba196`) | Naden's "declared fields redone" (2011-07-01, `7e0c62df19`, cut) brought what is used now, it seems: the class `InstanceFields` at `:330`. To confirm |
| `OverloadSet.oMangle`, `generateLeafCall`, `notGeneric`, `tweakedSubtypeTest` | Chase: 2009-05-11 (`89cb283976`), 2010-11-22 (`15da8c5c01`), 2010-10-28 (`df795d8aca`), 2009-12-01 (`267db8754c`) | `oMangle` is called at three places and answers its argument. The others are to be read |

**The 23 names of `NamingCzar`,** counted again with the same number: `descFortressJavaBufferedReader`, `descFortressJavaBufferedWriter`, `descFortressNN32`, `descJavaBufferedReader`, `descJavaBufferedWriter`, `descObject`, `fortressExecutable`, `fortressExecutableRun`, `fortressExecutableRunType`, `fortressZZType`, `internalBoolean`, `internalCharacter`, `internalDouble`, `internalFloat`, `internalFortressStringVector`, `internalFortressZZ32Vector`, `internalInt`, `internalLong`, `jvmSignatureForNObjects`, `logLoads`, `optimizedcache`, `primordialTask`, `stringArrayToVoid`. Team or revival: not yet checked.

## 3. The revival's own leftovers: two searches, not sorted

- **By name** (`evidence/leftover.py`): members that all sources name once, and that the team's last tree does not hold. Without the tests and the generated code, few are left: `nodes_util/NumeralNumbers.signedValue` (`:121`); `NN32.WrappingAdd`, `WrappingSub`, `WrappingMul` and `WrappingNegate` in `interpreter/glue/prim/`; and `IntLiteral.ToNN64` and `ToZZ`, which stand in a file of the team's that stays. **These are candidates, not finds:** the commit of each and the last caller are not yet named.
- **Not dead, though the search lists them:** the helpers such as `makeZZ8FromZZ32WithSpecialCompilerHackForZZ8ResultType`. `compiler/BuiltinPrimitiveRewriter.java:203-204` puts their names together from parts.
- **By the class files** (`evidence/Unused.java`, over the 4,251 classes of the seeded build): 952 classes, 1,039 fields and 5,631 methods without a reference. That is the raw count, with the generated tree, the tests and the team's code in it. It says nothing yet of the revival's.

## 4. The work done for nothing

**Both named items are done on the base.** The list was made on `3a29988923`, before run 2 of climb batch 44 landed.

- The text of the Java call stack: `f915db8ac1` (rung K). `CodeGenMethodVisitor.getStackTrace` (`:115`) answers an empty text unless the code generator's debug level 2 is on. Rung K measured a compile of `CompilerBuiltin`, two pairs under load: 43.7 and 48.4 s before, 39.9 and 32.2 s after; the processor times differ by less than their noise (`explorations/compile-ladder/rung-loader-first-error-array-witness/REPORT.md`, section 4).
- The checker's repeated check: `572d18036b`. `STypeChecker.scala:571-576` repeats it only at the checker's debug level 1.

**The same kind, still there, all the team's code,** to run only where its switch is on:

1. `CodeGenMethodVisitor`'s constructor makes a printed copy of every instruction of every method (`Textifier`). I read one reader, `dumpBytecodes`, at debug level 2. Whether anything else calls `getText` is still to be checked.
2. `ParallelismAnalyzer` joins the text of a tree node before it asks whether to print (`:70`, `:74`, `:78`), and `printComputeIntensive` walks its table (`:86`, called at `:109`).
3. `ExportChecker.scala:254-273` computes one cover five more times for each missing declaration.

Not measured. No saving is claimed.

## 5. Where the other branches meet this work, so far

From the diffs against `edd573470`; nothing is merged.

- `probe/runtime-alone` deletes `FValueHandle`, `TransactionRecord` and `nodes_util/Unprinter.java`, moves `ManglingClassWriter`, `ManglingMethodVisitor` and `SignatureParser` to `runtimeSystem/`, and takes one import out of `CodeGenMethodVisitor`. Whose `Unprinter` is, I have not looked up.
- `probe/place-and-form-build` edits `CodeGenMethodVisitor` at its fields and its local variables, not at the constructor's printed copy or the debug lines.
- `probe/all-errors` edits `ExportChecker.scala` and `STypeChecker.scala`; whether at the lines of section 4 is still to be read.
- `probe/together` and batch 45's rungs: not yet compared.
