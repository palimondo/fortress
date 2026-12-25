// Workflow script: one batch of the compile-path ladder climb. Its manual, with the reason for each rule in force, is
// explorations/coordinator/climb-batch-workflow.md. What must stay true of any change here, each with its reason, is in
// explorations/reviews/workflow-redesign-2026-12-23/REPORT.md, section 2.
//
// This file holds the order of the stages, the data that passes between them and what each returns. What each role is for
// and how it works stands in files, batch-roles/, which the agents read themselves ("The briefs", below).
//
// A batch changes the block between the MANIFEST and END MANIFEST lines and nothing else: the coordinator splices it from
// the batch's generator (explorations/compile-ladder/plan-<N>/manifest/), builds the batch's one base build, and launches:
//   Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js',
//             args: {base: '<the full hash of the base>', baseBuild: '<the base build, a built worktree at that commit>'}})
//
// Each rung has a worker and then a skeptic, which mends what it finds. A judge rules only where the two cannot settle a
// point. The gather brings the approved rungs onto main and builds. Then the gate runs, and beside it the record is written and
// the review reads the whole. A red gate goes to a judge, and what is broken is repaired, round after round, until the gate
// is green. The landing puts the results in place and pushes. Every agent runs on Opus but a judge's second
// ruling, which runs on Fable. No backticks and no non-ASCII character anywhere in this file. tools/workflow-scenarios.js checks it.
//
// A resume. The tool knows a finished agent by a key that takes in its message, its options (label, model, effort, schema)
// and the calls before it. In the main line these are all earlier calls. A rung's calls are a line of their own, which hangs
// on what was called before the scatter, and not on the other rungs. So a change in one message, in a model or in the order of
// one line makes every later agent of that line work again: trial 1 of reviews/workflow-redesign-2026-12-23/evidence/
// 10-build/NOTES.md, section 9, did that with a number in the first message. Hence no message here holds a time, a count of
// starts, the number of lanes or anything else that a resume could change, and what a resume has to do anew is a step of the
// coordinator's before it, or of an agent that starts after what is to be kept. args.lanes and args.holdSkeptics stand in no
// message and change the order only between rungs, so they may differ at a resume (trials/trial-lanes.js there: 3 lanes,
// then 1). args.mended and args.gatherAnyway act after the last rung, and args.mended changes the gather's message and those
// after it, of agents that had not started. args.base and args.baseBuild may not. This file may differ from the launch's where it changes no message of an agent that is to be kept: tools/workflow-replay.js RUN_ID says so before the resume. The files of batch-roles/ may be corrected, since only their names are in a message.

export const meta = {
  name: 'climb-batch-45',
  description: 'Climb batch 45, run 1 of 2: the compiler cleaned up in six places, and valid programs that died now run',
  phases: [
    { title: 'Disk', detail: 'df -P /home/user read before the scatter; under the floor of 1.5 G a rung and 4 G for the main tree, the run stops before any rung starts' },
    { title: 'Rung', detail: 'the rung done from its goal, test first where a program can observe it, in its own seeded worktree, committed and pushed to its wip/ branch as it goes' },
    { title: 'Skeptic', detail: 'the rung checked by reading and by programs of its own on the old and new code; what it finds it fixes, test first where a program can observe the fix\'s goal, and it marks a fix contested when nothing on record settles it' },
    { title: 'Judge', detail: 'Opus for a first ruling, Fable for a second on the same rung or tree: only on a contested fix, a refusal, a worker that stopped, a blocking review or a red gate' },
    { title: 'Gather', detail: 'each approved rung applied to main in one commit, and the merged code built' },
    { title: 'Record', detail: 'beside the gate, the facts, the ledger, the specification\'s sentences and the plan brought in line with what landed' },
    { title: 'Review', detail: 'after the record, beside the gate: the merged diff, the skeptics\' fixes and the record read as a whole, once' },
    { title: 'Gate', detail: 'compileAll and both libraries, incrementally; the suites at four threads, the class check of what they compiled, the atomic runs, the interpreter\'s suite on the compiled path and the class check of it; beside them, one after another, the distance, the libraries from nothing and compared, the checker count, microGPT compiled and its classes checked, the demos' },
    { title: 'Commit', detail: 'the gate\'s tables landed, microGPT checked under walk with nothing beside it, main pushed in one atomic push, the worktrees removed; no push while a step that cannot be undone is unlifted' },
  ],
}

// Temporary, for the week of the Fable 5.2 launch offer (the curator's order of 2026-11-10): every agent runs
// on Fable, at medium effort where it ran on Opus; the disk check keeps its low effort, and a judge's second
// ruling runs at high effort, so that it stays above the first. Set FABLE_WEEK to false to go back.
const FABLE_WEEK = false
const FABLE_MODEL = 'claude-fable-5-1'   // Fable 5.1 wherever a script runs Fable, by the curator's rule of 2026-11-30, until a newer Fable is released; then 'fable' again
const OPUS = FABLE_WEEK ? FABLE_MODEL : 'opus'   // every agent but a judge's second ruling
const FABLE = FABLE_MODEL // a judge's second ruling on the same rung or tree
const judgeTier = (priorRuling) => priorRuling ? (FABLE_WEEK ? { model: FABLE, effort: 'high' } : { model: FABLE }) : { model: OPUS }
const BASE = args && args.base
if (!BASE) throw new Error('args.base is required: the commit every wip/ branch is cut from')
// The batch's one base build, a worktree at BASE that the coordinator built once before the launch: every rung's tree is
// copied from it, and the old code runs from it. Nobody builds, compiles or runs anything else in it.
const BASE_BUILD = args && args.baseBuild
if (typeof BASE_BUILD !== 'string' || !/^\/[A-Za-z0-9._\/-]+$/.test(BASE_BUILD) || /\/$/.test(BASE_BUILD))
  throw new Error('args.baseBuild is required: the absolute path of the worktree at the base, built once before the launch (climb-batch-workflow.md, "Before the launch"), with no trailing slash, space or quote')
const TOOLS = 'explorations/coordinator/tools'
const MAIN = '/home/user/fortress'
const LEDGER = TOOLS + '/ledger.py'

// ===========================================================================
// MANIFEST - the coordinator replaces everything between this line and the
// "END MANIFEST" line, and changes nothing else in this file.
//
// Generated by explorations/compile-ladder/plan-45/manifest/gen45.py from
// CLIMB-BATCH-45.md and lists45.py; check45.js checks it.
// Climb batch 45: rungs N, B, D, O, C, H, V, U, T, X, Q, L, F, the manifest's order.
// Per rung: phase is read by the record-landing, not by this script; expectedMinutes
// orders the start only.
// ===========================================================================

const BATCH = '45'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-45.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-45/manifest/lists45.py'

const N_SECTION = [
"**Wrong today.** The name of a compiled class holds its static arguments as text, Maybe[T] in Oxford brackets, and some twenty places take that text apart or put it together, each with its own loop over brackets and commas: 172 lines in 17 Java files. A field that bears the name of the caller's static parameter is renamed with it, NoSuchMethodError (R-1630). A generic operator whose name holds a slash does not load, ClassFormatError (R-1636). And two instances of an object at different operators are one type to a generic declaration, ClassCastException (the probe's D-3).",
"",
"**Right after.** runtimeSystem/CompiledName.java reads a name into a value, its stem, arguments, rest and kind, and writes it back. Every reader but one prefix test asks it, and all code that joins brackets and commas. The spelling stays as it is, so no class file changes but the renamed classes of the operators with a slash. The three programs run.",
"",
"**What settles it.** P-204, one place for each decision. P-194 asks for one encoder and one decoder first and the compact spelling after: this is the first half alone. The spelling of today is the team's (Papers/Implementation/TypeMapping.tex).",
"",
"**The patches,** four, in explorations/coordinator/evidence/climb-batch-45/N/, in the order of their numbers, with git apply --index, each a commit: 1-one-reader-one-writer.patch, 2-codegen-lines.patch, 3-rows.patch, 4-link-check.patch. The report is explorations/perf-probes/names/REPORT.md: section 3 for what each patch does, section 7 for the rows and defects, section 8 for every place that reads or writes a name, section 9 for this rung's brief. The first patch differs from the probe's by one line, in MethodInstantiater, where climb batch 44 had taken a test away: new BigInteger(onlyArgument(s).text()). The report asked for that line.",
"",
"The tests are in the patches: CompiledNameJUTest, and in the third FieldNamedAsStaticParameter, GenericOperatorSlash, which was an expected failure, and OprInstancesApart. Put the third patch's test files on first, alone, for the failing run.",
"",
"**Already shown,** on 04d3f8648b, before climb batch 44's run 2: the byte oracle over 339 jars, 28,251 classes, where 23 jars differ for the two reasons of section 3; 662,174 comparisons of the old readers with the new, no difference; 118 tests of the harness and 50 unit tests; the class check's reports as before.",
"",
"**Checks left.** Three, since run 2 has landed below the patches: the byte oracle once against the base build, whose jars that differ must be those of section 3, and which tools/Respell.java -Dslash=true must then find the same; tools/DiffNames.java over the jars of both libraries; and, by reading, the places where climb batch 44 changed the loader and MethodInstantiater after the probe was cut: a new line there that takes a name apart as text gets the reader too.",
"",
"**Must not touch.** The spelling of any name. The three methods of CodeGen.java that count a descriptor's parameters by mangling it, coveredApiCallTarget, forwardToMember and forwardToPrincipal, which the report leaves to this rung: later pieces take these methods away. The fifth patch of the probe, the compact spelling, and its question belong to the curator. The suffixes such as $DefaultTraitMethods stay, for the rung that parts the run time from the compiler.",
"",
"**Files.** runtimeSystem/: CompiledName, Naming, InstantiationMap, InstantiatingClassloader, MethodInstantiater, RTHelpers, Flatten, Instantiater; compiler/: NamingCzar, OverloadSet, codegen/CodeGen, codegen/VarCodeGen, codegen/ManglingClassWriter, codegen/ManglingMethodVisitor, nativeInterface/SignatureParser, runtimeValues/RTTI, ArrowRTTI, TupleRTTI; nativeHelpers/stringOps; src/Union.java; explorations/coordinator/tools/link-check/LinkCheck.java, which the fourth patch changes, though rung.md keeps the folder from a rung.",
"",
"**Rows.** Closes 1630 and 1636. A new row for the probe's D-4, whose draft stands in section 7 of the report. D-1 is a second route of 365: a note there.",
].join('\n')

const B_SECTION = [
"**Wrong today.**",
"",
"1. The task that a worker thread runs is a field, and each generated compute() sets it as its first instruction and never puts the old value back (compiler/codegen/CodeGen.java:752-757, :6970-6990). So BaseTask.joinIfForked and both halves of joinOrRun save and restore it round every call that can run another task. Five defects came of it, each repaired in its own way (R-876, R-971, R-979, R-1102 and the transactions of bf23583ad7).",
"2. A draw of drandom inside an atomic block that a conflict makes run again draws again, so its value, and every later draw of its task, depends on the schedule, on both paths (R-1471).",
"",
"**Right after.** 1: BaseTask.compute() is written once and is final. It saves the current task, sets this one, calls the generated body(), and restores the old one in a finally. The copies in joinIfForked and joinOrRun go. 2: an abandoned evaluation leaves the task's place in the sequence of draws as it was.",
"",
"**What settles it.** 1: P-204, and the design of explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, T6. 2: Specification/basic/expressions/atomic.tex:91-93, by which the effects of an abandoned evaluation are discarded, and P-187, by which a draw depends on its task's place.",
"",
"**What is known.** 1: the classes that write a compute() of their own and extend this BaseTask are the generated tasks, the generated main class, BaseTask.ArmInLine, which throws, ArrayStoreJUTest.Task, and tests/unit_tests/TestTask and TestTask2. FortressExecutable.compute is abstract, with one anonymous class at :114 that is no BaseTask and stays. Code off the pool has no task: compute() keeps the test thread instanceof FortressTaskRunner in one place. enterArmInLine and leaveArmInLine set and restore the field for an arm that has no task object: they stay, and their comments follow. The numbers of the pedigree must not move. T6's second method, enter(work), with the one pool, is not in this rung. 2: read, not tried: dotProduct advances in makeNewRandom (runtimeSystem/BaseTask.java:108-111; walk's interpreter/evaluator/tasks/BaseTask.java:61-64). It is kept at the start of a transaction and put back where that transaction is abandoned. A committed one, and a nested one that commits into its parent, keep what they drew. gamma, which numbers the tasks that a block makes, has the same shape: look whether an abandoned block's child tasks move it, and treat it alike if so.",
"",
"**The tests.** 1: no program can see it. What shows it: DrandomScheduleFreeCompiled, ForkByWorkJUTest, ArrayStoreJUTest, the tests that name an arm in line, and the atomic programs of explorations/coordinator/tools/atomic-runs.sh at four threads. The byte oracle's differing classes are the tasks' and the main classes', and nothing else. A JUnit test: a task that another waits for leaves the waiter's current task as it was, also where its body throws. 2: a program that draws inside atomic in a parallel loop, sums the draws and compares the sum with the one of a sequential loop, on both paths, run at four threads; make a conflict sure with a shared variable, as tests/ does for the transactions.",
"",
"**Must not touch.** How arms are forked, joined or run in line. Transaction.java beyond the two calls of step 2. The evaluators of arguments in CodeGen.java.",
"",
"**Files.** runtimeSystem/BaseTask.java, FortressTaskRunner.java if the setter's visibility changes; CodeGen.generateMainMethod, generateTaskCompute; interpreter/evaluator/tasks/BaseTask.java and where walk abandons a transaction; the three test classes.",
"",
"**Rows.** Closes 1471. Notes on 876, 971 and 979 only if their text names a method that is gone.",
].join('\n')

const D_SECTION = [
"**Wrong today.**",
"",
"1. Whether a size condition is met, or stated by a where clause around, is decided in Functionals.unmetCondition (scala_src/typechecker/impls/Functionals.scala:239) and again in CoercionOracle.whereHolds (scala_src/typechecker/CoercionOracle.scala:319).",
"2. Whether a method's operator is a static parameter of its trait is decided by the name's text in OverloadingChecker.isOprParameterMethod (:789), though IndexBuilder gives such a method a class of its own, ParametricOperator.",
"3. Whether a name is one that the checker opened is asked by looking for a #, in KindEnv.lookupOpened (scala_src/typechecker/staticenv/KindEnv.scala:249), in Formula.isOpenedSize and in GraphRepository.namesOpenedType (repository/GraphRepository.java:684).",
"4. An answer about types may be shared only if its computation read no scope. Each reading is counted by hand, traits.readContext() at some twenty lines of TypeAnalyzer.scala, CoercionOracle.scala, Functionals.scala and TypeWellFormedChecker.scala. A new reading without its call compiles and passes its tests, and then an answer depends on what was asked before.",
"5. Two written types with a type parameter are never found alike, the same text twice included, so TypeSchemaAnalyzer.removeDuplicates keeps their duplicates (R-1673).",
"",
"**Right after.** 1: one function of nodes_util/SizeConditions or beside it answers met, false, or open and not stated, and both ask it. 2: the class answers. 3: one predicate, beside the constant openedSizeMark, and the three ask it. 4: the kind environment counts its own reads. No call of readContext stands in the rules any more, but where an answer that was kept passes its mark on. 5: two such types are alike where they are the same but for the names of their static parameters.",
"",
"**What settles it.** P-204, for 1 to 4. For 5 the function's own comment, 'syntactically equivalent under alpha renaming'.",
"",
"**What is known.** 1: the two differ in one thing: at a constructor an open condition is left to the instance (atConstructor), and the words of the refusal are made by unmetCondition alone. 4: TraitTable.contextReads is the counter, and an analyzer holds both the table and the environment. The environment's readers are few: lookup, staticParam, contains, conditions, isExact. So the analyzer hands out an environment that counts its own reads; that is the way decided, and env keeps its name. A place that only extends the environment counts nothing. Reads of the cycle history are counted too, and are no reads of the environment: those calls stay, and the report lists them. 5: syntacticEqGeneric (scala_src/types/TypeSchemaAnalyzer.scala:274) instantiates each bound with the type's static arguments, and a bound declares no static parameter, so the instantiation answers None (:301). Row 1673 has the reading.",
"",
"**The tests.** Nothing changes for a program with 1 to 4. What shows it: the byte oracle without a difference; the count stage's table and output equal; and for 4, once, a run of the count stage with -Dfortress.analyzer.ground.cache=false and -Dfortress.analyzer.answers.cache=false, whose output is the same. 4 can also count more than before, which costs time and changes no answer: the pair of timings shows it. 5 first gets a case in TypeSchemaAnalyzerJUTest, [T]List[T] with itself, which fails today, and one of two types that differ only in the parameter's name.",
"",
"**Must not touch.** DeclarationChoice.scala; ExportChecker.scala, whose doubles are rung X's; the bodies of the subtype and exclusion rules.",
"",
"**Files.** The files named above, and nodes_util/SizeConditions.java.",
"",
"**Rows.** Closes 1673.",
].join('\n')

const O_SECTION = [
"**Wrong today.**",
"",
"1. Where the compiler writes from a set of declarations it sorts them, and six comparisons say the order: STypesUtil.declaredBefore (scala_src/useful/STypesUtil.scala:66), Functionals.declaredBefore (scala_src/typechecker/impls/Functionals.scala:1962), the ends of OverloadSet.ARM_ORDER and MEMBER_ORDER (compiler/OverloadSet.java:406, :2640), CodeGen.PLACE_ORDER (compiler/codegen/CodeGen.java:1459) and the place of DeclarationChoice (scala_src/typechecker/DeclarationChoice.scala:296). The first four go by the file's name, the last two by its whole path. So the same sources in other folders can give another order, and two of the six can disagree.",
"2. Compiled against the prelude, a program whose component is named FlatString dies where its own object FlatString is a static argument, VerifyError, since the run time's one table of types with a Java class holds the one library's rows under the prelude too (R-1739; explorations/compile-ladder/rung-own-type-beside-runtime-class/programs/FlatString.fss).",
"",
"**Right after.** 1: one comparison of two places in a source says the order: the file's name without its folder, then line, then column. The six ask it, and each keeps what it compares after the place. 2: the table answers for the library in use, as the compiler's own does since climb batch 44, and the program prints PASS.",
"",
"**What settles it.** 1: P-204; that two compiles of one source give the same class files (F-354); and that no order of the declarations decides a call (P-181), so the order can only decide how the class files are written. 2: walk, and P-190, by which no name of the library decides anything.",
"",
"**What is known.** 1: nodes_util/NodeUtil or Span is the place for the one comparison, since both Java and Scala read it. DeclarationChoice keeps the first of a tie in this order, and a tie between two files of one name is not decided by it: say in the report what happens there, before and after. 2: the rows stand in Naming.java:352-371, entered by bl. NamingCzar's table was mended by rung M of climb batch 44 (explorations/compile-ladder/rung-own-type-beside-runtime-class/REPORT.md). The run time knows its library by the class path: the classes under src-one come first with the one library.",
"",
"**The tests.** 1: first a run that shows it. A unit test beside compiler/codegen/SiblingFolderJUTest: one program and two apis that both offer the overloads of a bridge, once with the folders named so that the paths sort as the names, once the other way round, with the same class files each time. See it fail on the code as it is. If no arrangement makes it fail, say so, and the byte oracle without a difference shows the rest. 2: the program as a test in compiler_tests/.",
"",
"**Must not touch.** What decides which declaration a call runs. The seven passes that read PLACE_ORDER.",
"",
"**Files.** The six places; Span.java or NodeUtil.java; runtimeSystem/Naming.java, its table alone.",
"",
"**Rows.** Closes 1739. If the test of 1 fails today, a new row for the folder's part in the order, closed by the rung.",
].join('\n')

const C_SECTION = [
"**Wrong today.**",
"",
"1. The name of a kept result lists the switches that made it by hand, and two kinds are missing: those of the checker's own memories, fortress.analyzer.*, and fortress.disable.contravariance, which changes the code. So a check with such a switch turned off finds the old entry, checks nothing and exits 0 (Shell.settings, Shell.java:98; explorations/reviews/batch-44-review.md, section 2, 5).",
"2. The name that walk gives a parameter written _, and a tuple's variable, holds the whole path of its file, so an entry of walk's caches differs from folder to folder (compiler/WellKnownNames.java, tempForUnderscore, tempTupleName; the same review, finding 4).",
"3. ant compileAll keeps the classes of a deleted source, so a test that reads every built class judges code that is gone (R-1680).",
"4. The gate's last step moves each program's files out of the caches folder before the next one compiles, since what one program leaves was once able to change the next one's verdict (R-1130, closed long ago; explorations/coordinator/tools/suite-compiled/README.md). A kept result says today what it was made from, so nothing is left for this to prevent.",
"",
"**Right after.** 1: every switch that ProjectProperties or a system property gives to the checker or the code generator, and that can change what is kept, is in the name, by one list that the readers of the switches use too, so that a new switch cannot be forgotten. 2: the name has the file's name and no folder. 3: after a source is deleted, ant compileAll leaves no class of it. 4: the step compiles all programs of a library into one folder and moves nothing.",
"",
"**What settles it.** P-211: an incremental build is right by design, and no step rests on a clean one. The store's own rule: the name of a kept result covers all that it was made from (explorations/reviews/component-store-design-2026-12-23/NOTES.md, section 5).",
"",
"**What is known.** 1: the switches are read at some 25 places by ProjectProperties.getBoolean; fortress.bytecode.list, fortress.log.classloads and the debug switches change no result and stay out, each named in the report. 2: NodeFactory.terseSpan strips a folder. Whether two such names can then be the same in one component: line and column part them. 3: ${build} holds classes of Java, of Scala and generated ones; the sources of the generated ones are generated too. The rule that holds for all: a class file whose SourceFile attribute names a source that exists nowhere under the source folders goes. A small Java program that the target runs after the compile does it in one pass, and it must cost well under a second. build-one has the same need. 4: the driver's change is to take the move away, with its reason in the README. The whole list once, by run.sh, on your tree shows whether a verdict changes: it takes about ten minutes, and the gate repeats it.",
"",
"**The tests.** 1: a method of ComponentStoreJUTest: a check, then the same check with a switch turned, does work again. 2: a method of SiblingFolderJUTest or of TreeReadBackJUTest: the same source in two folders gives the same tree text under walk. 3: a script beside the build's other checks, or a JUnit test over the program's one function: a class without its source goes, one with an inner class and its source stays. 4: the verdicts of the list equal the last landed gate's, explorations/compile-ladder/climb-batch-44b/gate/suite-compiled/verdicts.tsv.",
"",
"**Must not touch.** GraphRepository.java. The build's own emptying of the caches, build.xml:380-382, :516, :580-582: it waits for the check at run that the parts of a program fit together. Say in the report which other places of explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md, section 6, are left and why.",
"",
"**Files.** Shell.java, repository/ProjectProperties.java, compiler/WellKnownNames.java, build.xml in the target compileAll, one new class for 3, explorations/coordinator/tools/suite-compiled/, which is this rung's to change, though rung.md keeps the folder from a rung.",
"",
"**Rows.** Closes 1680.",
].join('\n')

const H_SECTION = [
"**Wrong today.** The library binds its whole-number operations to some 300 public static methods in nativeHelpers/, written by hand for each width, signed and unsigned, checked, wrapping and saturating. No Java test calls one. Each is tested through Fortress programs, at the values that somebody thought of. Seven closed rows are a wrong result at an edge that a reference would have shown: R-326, R-333, R-335, R-378, R-386, R-521 and R-860.",
"",
"**Right after.** One JUnit class runs every integer helper that the one library binds against java.math.BigInteger: at each type's least and greatest value, one beside them, zero, one, minus one, each power of two and one beside it for the shifts, and some thousand random pairs from a fixed seed. The next piece that needs it is the unboxing, where the code generator writes the operation in the helper's place (P-191): the reference then tests both.",
"",
"**What settles it.** The design, explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, T8. What an operation is to answer: P-66 and P-69 to P-72, and Specification/basic-lib/basic-integers.tex.",
"",
"**What is known.** The bindings are the strings builtinPrimitive(\"com.sun.fortress.nativeHelpers.Class.method\") in ProjectFortress/LibraryBuiltin/FortressBuiltin.fss and Library/*.fss. The classes: simpleIntArith, simpleLongArith, simpleUnsignedIntArith, simpleUnsignedLongArith, simpleByteArith, simpleShortArith, simpleUnsignedByteArith, simpleUnsignedShortArith and simpleArbitraryPrecisionArith. The expected answer follows from the helper's kind: the exact value, or IntegerOverflow; the low bits; the nearest value of the type; a truth value; a comparison. The kind of a helper comes from the operator that the library binds it to, not from its Java name: read it off the Fortress declaration, and write it in the test's table, one line for a helper. So a helper that the library binds and the table lacks fails the test, and a new one cannot be forgotten. An exception is judged by its Fortress name. The test reads the library's text, which is in the tree at a build.",
"",
"**The tests.** The class is the test. That it can fail: change one helper in a copy, or call one with the wrong kind, and see it red; the report has that run. Each wrong answer that it finds is a row with a Fortress program as its expected failure on both paths, and the helper is repaired in this rung where the specification or a sibling helper gives the answer in a few lines. Otherwise the table marks the line with the row's number, and the test asserts today's answer there.",
"",
"**Must not touch.** The helpers that only the prelude binds (R-441, R-523, R-524, R-525): they go with it. The float helpers: their reference needs BigDecimal and a rounding rule, and that is its own piece.",
"",
"**Files.** One new test class in nativeHelpers/, found by testFast as the other ...JUTest classes are.",
"",
"**Rows.** None closes. New ones for what it finds.",
].join('\n')

const V_SECTION = [
"**Wrong today,** each compiled; walk is right. Each has its expected failure.",
"",
"1. same(x: ()): Any = x, called as same(()), dies when the body runs, NoClassDefFoundError (R-1706, compiler_tests/XXXVoidParameterReadCompiled).",
"2. object Holder(v: ()) dies in its constructor, VerifyError (R-1709, XXXObjectVoidValueParameterCompiled), and so does an object whose one parameter is a pair, object Holder(pr: (ZZ32, ZZ32)), ClassCastException (R-1055, XXXObjectTupleValueParameterCompiled).",
"3. name[\\T\\](v: ()): String, a dotted method with static parameters, dies at its call, ClassCastException (R-1710, XXXGenericMethodVoidParameterCompiled).",
"4. t: Any = (throw Stop, k) stops the compile, 'subtypeCompareTo ... BottomType is not implemented!' (R-1707, XXXThrowInTupleCompiled).",
"5. Against the one library, immutableArray1[\\ZZ32,2\\]().fill(7) dies, NoSuchMethodError at a closure's constructor (R-1720, one_library_tests/XXXOneLibraryRunImmutableArrayFill).",
"",
"**Right after.** Each does what walk does.",
"",
"**What settles them.** Specification/basic/types-vals-vars.tex: \"Special Types\", by which () is a type with one value and BottomType lies below every type, and \"Tuple Types\"; Specification/basic/objects.tex, \"Object Declarations\". F-378 has the convention of parameters: a declaration's one parameter of a tuple type is its elements, one JVM parameter each, and () takes none.",
"",
"**What is known,** read and not tried. 1: CodeGen.addParams (compiler/codegen/CodeGen.java:4433) returns at once for a lone parameter () and binds no variable, so the name is read as a top-level variable's class. A local variable of that name that holds the void value mends it; it is made where the name is read, or always, as the tuple's variable a few lines below is. 2: the factory takes the parameters spread, by its descriptor, and the constructor's descriptor has them spread too, but its body reads one variable for the declaration's one parameter. initializeInitMethod (:6776) makes the constructor's scope; what addParams does for a function is what it needs. A var field and a generic object take the same road. 3: genericMethodTakesOneParameter (:9070) answers no for the domain (), so the call casts the closure to an arrow of the receiver alone. A method without parameters has the same domain and must keep its road: the declaration's own number of parameters parts the two. 4: nodes_util/NodeComparator.java compares two types and has no case for two BottomTypes, nor for one beside another type; they are equal, and it needs an order beside the others. 5: getFreeVars (:6857) adds a captured variable's type to the closure's template only where that type is itself a type variable. Each static parameter that the captured type names belongs there, a size as a type. The row says that a program's own trait of this shape ran: find out why before you change it.",
"",
"**The tests.** The six expected failures become plain tests, their companions ...Link.test go. New cases: a () parameter captured by a function expression; object P(pr: (ZZ32, String)) read through a trait and with var; a generic object at a pair; tests/singleArgInference.fss, which dies of 1, on step 7's list if it then passes; tests/VectorMatrixCastsWalk.fss, which dies of 5, the same.",
"",
"**Must not touch.** The signature functions of NamingCzar, evalArg and the other evaluators, forOpExpr: a generic operator applied to a pair (R-1056) belongs to the piece that makes one evaluator of the five. A () as a var field under walk is R-1704, not here.",
"",
"**Files.** CodeGen.java, the four methods named; NodeComparator.java.",
"",
"**Rows.** Closes 1706, 1709, 1055, 1710, 1707 and 1720.",
].join('\n')

const U_SECTION = [
"**Wrong today,** each compiled; walk is right.",
"",
"1. A function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, IncompatibleClassChangeError: narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f, then narrow(g)(1); and shapes(p: (Sq, ZZ32)): (Shape, ZZ32) = p (R-1719, compiler_tests/XXXResultAtSubtypeArrowReturned). An overloaded function returned so dies too (R-1422, XXXOverloadedFnValueReturned).",
"2. (a, n) = if k = 1 then (Disc, k) else (s, k) end for s: Shape, object Disc extends Shape, dies the same way (R-1715, XXXTupleBranchesWiderElement).",
"3. wide(x: Any, k: ZZ32, w: ZZ64): ZZ64 = typecase x of s: String => k; else => w end stops the code generator, 'Error trying to close method scope', and so do a label and a try of two such results (R-1711, XXXTypecaseClauseCoercedCompiled; explorations/compile-ladder/rung-checker-accepts-what-dies/programs/LabelWide.fss, TryWide.fss, UnlikeDeclared.fss).",
"4. throw f(), where f is declared to give an exception trait, fails verification as its class loads (R-1542; explorations/compile-ladder/rung-compiled-frames-registry-69/probes/skeptic/SkThrowTraitValue.fss).",
"",
"**Right after.** Each runs as under walk.",
"",
"**What settles them.** Specification/basic/types-vals-vars.tex, \"Arrow Types\" and \"Tuple Types\", on which of them is a subtype of which; Specification/basic/expressions/typecase.tex and throw.tex: the subexpression of throw need only have a subtype of Exception.",
"",
"**What is known,** read and not tried. A closure and a boxed tuple implement the interface of their own type alone, so whatever stores one casts it to the type of its place (F-640). Three places do not. 1: CodeGen.generateActualMethodCode compiles the body and calls castToTypeBelow (compiler/codegen/CodeGen.java:4419), which passes over arrows and tuples; the apply of the two kinds of closure does the same (:5133, :5279). castTupleElement (:9703) holds the test that is wanted: an arrow or a tuple type that differs from the value's gets conditionallyCastParameter. Call it after castToTypeBelow, which another session is changing: do not edit that method. For an overloaded name the value's type is an intersection of arrows. 2: forIf (:5889, :5899) has the same call after each branch, with the if's own type; the clauses of a typecase and a try have theirs. 3: the checker converts the union of the results as one, and desugarUnionCoercion (compiler/desugarer/CoercionDesugarer.scala:193) writes a typecase whose clauses are patterns of one name, (x: T), and which has no else. CodeGen.forTypecase reads such a pattern as a tuple of one element. The clause form with a plain name, x: T, is the one that a program writes; the last constituent becomes the else. 4: forThrow (:3363) passes the value where FException's constructor takes an FValue; a cast to FValue before the call mends it, as the caught value's own way back has one.",
"",
"**The tests.** The four expected failures become plain tests; R-1542's program becomes one, in compiler_tests/. New cases: a function that returns a parameter of a wider function type out of an if; a method, a getter and a function expression with such a result; UnlikeDeclared.fss, where an if of two unlike pairs stands at declared types; a union of three results, one of which needs no conversion.",
"",
"**Must not touch.** castToTypeBelow, heldAboveDeclared, forTypecase and the evaluators of arguments. A function without a declared result whose if gives two object types (R-365, R-1562) is another mechanism, the descriptor, and belongs to the piece that gives a declaration one entry.",
"",
"**Files.** CodeGen.java: generateActualMethodCode, the ends of the two closures' apply, forIf, forThrow; CoercionDesugarer.scala.",
"",
"**Rows.** Closes 1719, 1422, 1715, 1711 and 1542.",
].join('\n')

const T_SECTION = [
"**Wrong today,** by the compiled checker; walk runs each.",
"",
"1. (a, b) = if c then (1, 2) else (3000000000, 4) end is refused, 'Right-hand side has type OR((NaturalNumeral ...' (R-1701, compiler_tests/XXXNumeralTupleUnlikeDefaults). Walk gives each tuple its own defaults, so its a is a ZZ32 where the text below asks for a ZZ64.",
"2. first(if k = 1 then (1, 2) else (3, 4) end) for first[\\S, T\\](p: (S, T)): S stops the code generator (R-1714, XXXNumeralTupleJoinAtTypeParameter).",
"3. (s, n) = q in the clause q: (Shape, ZZ32) => over the pair (if b then Sq else Ci end, 3) is refused, 'Right-hand side has type AND(...' (R-1718, XXXTypecaseTupleNameOverUnion).",
"4. Against the one library Cell((s, 7)) for object Cell[\\T\\](x: T) is no Cell[\\(String, ZZ32)\\], since the 7 keeps the numeral's own type in the instance (R-1735, one_library_tests/XXXOneLibraryPairWithNumeralInstance).",
"",
"**Right after.** 1: the numerals at one position take one default together, the narrowest that holds them all, so a is a ZZ64 and b stays a ZZ32. The text speaks of the branches' numerals as a whole; the reading by position is this record's decision (section 6, 9), by the text's own rule for a type parameter, so the step needs nobody's judgement. 2 and 4: a type parameter that takes a numeral inside a tuple gets the numeral's default, as one that takes the numeral alone does. 3: two tuple types of one size meet element by element, and q can be taken apart.",
"",
"**What settles them.** 1 and 2: Specification/basic/inference.tex, \"A Numeral Whose Conversions Tie\". 3: Specification/basic/expressions/typecase.tex, \"Typecase Expressions\". 4: Specification/basic/expressions/literals.tex, \"Literals\".",
"",
"**What is known.** 1: Functionals.tupleJoin (scala_src/typechecker/impls/Functionals.scala:1511) gives each tuple its defaults and then asks that the tuples have one type. The narrowest default of several numerals stands already, numeralDefault: asked for each position over all the leaves, and joinInto with the tuple of the answers. tupleMeeting above it does this for typed elements. Nested tuples take the same road. A position that holds a numeral in one tuple and a typed value in the other stays as it is: what such names are is a question for the curator (R-1713). Walk's half is out of this rung, since walk checks no static types: it gets a row of its own, with an expected failure in tests/ that asserts the ZZ64, unless walk's place for the defaults of a join (Numerals, NonPrimitive) takes it in a few lines. 2: preDefault (:1730) knows a numeral, a join of numerals and a written tuple, and no join of tuples: flat needs the leaves of a join. 3: Misc.met (scala_src/typechecker/impls/Misc.scala:270) keeps the intersection where the selector holds a union; for two tuple types of one size the meet of the elements, each by met, is the same type and has a class. For this very program met of Shape and the union of Ci and Sq would still be their intersection, for which the code generator may have no class: where every member of the selector's union lies below the clause's element, take the clause's element, Shape here. If that is not enough, stop the step and report it. 4: where the checker infers the instance is not traced. Trace it first. If it is not in preDefault or beside it, stop there and report the place.",
"",
"**The tests.** The four expected failures become plain tests. New cases, each asserting the types by calls of an overloaded function: three branches with three sizes of numerals; a numeral with a radix point beside a whole one; a nested pair; a typecase and a label in place of the if; (a, b): (ZZ64, ZZ32) = ... unchanged; first(typecase ...). What the kept choices read: a program whose two calls differ only in the numerals inside a tuple (F-635 and KeptChoice.scala).",
"",
"**Must not touch.** (a, b) = if c then (n, k) else (k, n) end for a ZZ64 and a ZZ32: a question for the curator. What a computed constant is (foldedQuotientAt, IntegerLiteralFoldingVisitor; R-1699, R-1737): the same. DeclarationChoice.scala.",
"",
"**Files.** Functionals.scala, the two methods; Misc.scala, met alone.",
"",
"**Rows.** Closes 1701, 1714, 1718 and 1735. A new one for walk's half of 1, unless it is mended.",
].join('\n')

const X_SECTION = [
"**Wrong today.** The compiled export check refuses four valid components.",
"",
"1. An object whose field is var x: ZZ32 = 1 where its api declares settable x: ZZ32, though the field has a setter (R-1702, compiler_tests/XXXExportSettableFieldByMutableField).",
"2. trait Below extends { B, A } for the api's trait Below extends { A, B }; so for the types of an excludes and a comprises clause, and for the bounds of a static parameter (R-1733, XXXExportHeaderOrder).",
"3. A component that exports an api and one that contains it, where a signature names a type that the contained one declares (R-1734, XXXExportWholeOwnType).",
"4. f(a: RR64[3], n): ZZ32 = n for the api's f(a: RR64[3], n: ZZ32): ZZ32, 'Missing parameter type for n' (R-1658).",
"",
"**Right after.** Each is accepted. A component that lacks something is refused as before, with the words of before.",
"",
"**What settles them.** Specification/basic/components/source-code.tex, \"Export Statements\": \"A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration\", and the footnote on \"the same header\", which lets the order of the modifiers, of the clauses and of the types in the extends, excludes and comprises clauses differ. For 3: no rule asks for one name, since the two apis hold one declaration. For 4: Specification/basic/components/type-inference.tex.",
"",
"**What is known,** read and not tried, all in scala_src/typechecker/ExportChecker.scala but the last. 1: equalLValue (:1331) compares the modifiers without var, so settable differs from none, and needsSetter (:1268) decides again what NodeUtil.declaresSetter says for every other reader: ask that function on both sides, and needsSetter goes. 2: equalListTraitTypeWheres (:1112) and equalListTypes (:712) compare place by place. An entry of the one matches one entry of the other, each used once; equalListTypes serves other lists too, whose order counts, as a tuple's elements: a second function for the three clauses and the bounds. 3: a component's own Held is qualified by the last of the exported apis that hold it (compiler/disambiguator/TopLevelEnv.java:355), and equalIds (:758) compares the names of the apis. Two such names are one type where both apis' tables give one declaration, as they do where one api contains the other. Two apis that each declare a Held of their own stay two types. 4: scala_src/typechecker/ApiTypeExtractor.scala:207-219, sameParamTypes, compares the api's normalized type, Array1[\\RR64,0,3\\], with the component's as it is written. The two declarations are to be compared both as written, or both normalized; the row says that this is read alone, so run its program first.",
"",
"**The tests.** The three expected failures become plain tests; 4 gets one in one_library_tests/, with an api of its own. New cases beside them: two traits in the clause swapped, one of them with a where clause; the same type twice; a field that is hidden; settable in the component where the api has none, which stays refused; two apis that each declare Held.",
"",
"**Must not touch.** The unit of the rule on one definition for two apis (F-643). A type alias in a where clause (R-1732), a change of its own. The block of five repeated calls in checkExports that the team wrote for its debugger: it stays (P-210).",
"",
"**Files.** ExportChecker.scala, ApiTypeExtractor.scala, and TopLevelEnv.java only if 3 is mended there.",
"",
"**Rows.** Closes 1702, 1733, 1734 and 1658.",
].join('\n')

const Q_SECTION = [
"**Wrong today.** The first three on both paths, which share the name binding; the fourth compiled.",
"",
"1. Beside a top-level v: ZZ32 = 7, g(): ZZ32 = v in object O with getter v(): ZZ32 = 1 is accepted: walk dies, CastError, and compiled it reads 7 (R-1703, tests/XXXGetterNamedNakedRefusedWalk).",
"2. f(x: ZZ32, x: ZZ32): ZZ32 = x runs (R-852, tests/XXXTwoParametersOfOneNameRefused).",
"3. object Held[\\nat q\\](x: q) end loads, and m(x: q) in trait A[\\nat q\\] stops both paths with a ClassCastException of the implementation (R-1730, tests/XXXSizeParameterAsTypeRefused).",
"4. idy[\\covariant T\\](x: T): T = x compiles, though nothing reads the modifier (R-1712; explorations/compile-ladder/rung-checker-accepts-what-dies/programs/FnVariance.fss).",
"",
"**Right after.** Each is a static error at its place, with words that say what to write.",
"",
"**What settles them.** 1: Specification/basic/declarations.tex, \"Reach and Scope of Declarations\", by which a getter, a dotted method declaration, shadows there a top-level one; and the note in Specification/basic/traits.tex, \"Method Declarations\": \"Getters must always be called with the special syntax: receiver.getterName\". 2: the same section of declarations.tex, two declarations of one name in one reach. 3: Specification/basic/trait-parameters.tex, \"Nat and Int Parameters\". 4: Documentation/Specification/Prose/Language/types.tick:322-323, which gives the modifier to a trait's parameter, and Papers/Variance/lang.tex:122-124, where a method's parameters have bounds and no variance.",
"",
"**What is known,** read and not tried. 1: ExprDisambiguator.extendWithMethods (scala_src/disambiguator/ExprDisambiguator.scala:740) lets a type's dotted methods hide a variable of their name, and leaves accessors out, so the name finds the top-level one. An accessor hides it too, and the reference is then refused as one of a field without self is since climb batch 44 (R-1640), whose words serve: say self.v. The same for an inherited getter and an abstract field, where the compiled checker's words are wrong today. A parameter or a local variable of that name inside the method hides the getter, and stays right. So does a field of the type's own that bears the getter's name, which extendWithMethods keeps out of what the dotted names hide (ownFields): compiler_tests/ExplicitGetterOfField and AccessorTypeNotFieldType name such a field without a receiver and stay accepted. 2: extractParamNames (:946) gathers the names into a set, which drops the second. A list; and the loops of checkForShadowingVars (:885-886), which never reach the last name. _ may stand twice. 3: TypeDisambiguator.handleTypeName (compiler/disambiguator/TypeDisambiguator.java:462) answers any static parameter as a type variable: ask its kind. A bool and an opr parameter alike. 4: VarianceChecker reads traits and, since climb batch 44, objects: a function's, a method's and an alias's parameters beside them. In the same file verifyVarDecl (:187) takes a setter from settable alone and misses a var field's: NodeUtil.declaresSetter answers (F-606), with a test of a covariant parameter as the type of a trait's mutable field.",
"",
"**The tests.** The three expected failures become plain tests, and 4 gets a refusal in compiler_tests/. For each a neighbour that stays accepted: a local v beside the getter v, and a field of the type's own named as its getter; f(_, _); where variables; covariant on a trait.",
"",
"**Must not touch.** Whether a program may use a name that the library also offers (R-1629, R-1659, R-1235): a question for the curator. ExportChecker.scala.",
"",
"**Files.** ExprDisambiguator.scala, TypeDisambiguator.java, VarianceChecker.scala.",
"",
"**Rows.** Closes 1703, 852, 1730 and 1712.",
].join('\n')

const L_SECTION = [
"**Wrong today,** under walk; compiled each is right.",
"",
"1. import PlusOf.{Foo, opr +}, for a component's own opr +(a: Foo, b: Foo): ZZ32, leaves the loader in an endless loop without a message (R-1692; explorations/reviews/equality-across-types-2026-12-23/ImportOperatorByName.fss).",
"2. object Yes extends Boolean beside import OwnBooleanApi.{...}, with the library's Boolean left out of the import, gets the library's type (R-1731, tests/XXXImportedTypeNamedAsLibrarysWalk).",
"3. g(3) for a field g: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => x + 1 of an object's body, in the object's own method: 'Unexpected method value' (R-1721, tests/XXXBodyFieldOfArrowTypeAppliedWalk).",
"4. With m(self, a: ZZ32, b: ZZ32) in T and m(self, p: (ZZ32, ZZ32)) in O below it, m(O, 3, 3) runs O's (R-1728, tests/XXXFunctionalPairBesideTwoParamsWalk).",
"5. mk[\\()\\]() for mk[\\T\\]() beside mk[\\T\\](x: T) is refused, and so is the library's array1[\\(), 2\\]() (R-1738, tests/XXXGenericNullaryBesideOneAtVoid).",
"",
"**Right after.** Each does what the compiled path does.",
"",
"**What settles them.** 1 and 2: Specification/basic/components/source-code.tex, \"Import Statements\": what an import names, and what an except clause leaves out. 3: Specification/basic/expressions/function-calls.tex, \"Function Calls\". 4 and 5: Specification/basic/overloading.tex, \"Applicability to Named Functional Calls\" and \"Overloading Resolution\". And P-209: both paths give one answer.",
"",
"**What is known.** 1 and 2 have one cause, seen in stack dumps for 1 and read for 2. Driver.evalComponent (interpreter/Driver.java:198-207) repeats its injections until nothing changes. DesugarerVisitor.injectAtTopLevel (interpreter/rewrite/DesugarerVisitor.java:438) drops a name that two sources give differently and notes it as excluded, and then the import by name (Driver.java:301) and injectLibraryTraits (:339-353), which look at neither the excluded names nor the component's except clauses, put it back. So: a name that the import statement itself lists is that import's; a name that an except clause leaves out of a library's import is not injected from that library; and what is excluded stays out. An operator that both the library and the import give as functions is an overloading, as compiled: see how a function of that kind joins today (tests/CrossComponentDispatchWalk.fss). 3: DottedMethodApplication (interpreter/evaluator/values/DottedMethodApplication.java:114) finds the field's value where it looks for a method; a function that a value parameter holds is applied already, so its road is the one to take. 4: SingleFcn.getNormalizedDomain (interpreter/evaluator/values/SingleFcn.java:53) reads one tuple parameter as its elements for a functional method too; there the parameters beside self count. 5: the check of two declarations at an instance refuses two that have the same types there (OverloadedFunction.java:747), though the declared domains, () and Any, lie one inside the other: such a pair is decided by its declared domains.",
"",
"**The tests.** The four expected failures become plain tests. For 1 a test with its own api; see the hang once, with a time limit of a minute, before the change. New cases: an import by name with an alias; an except clause that names an operator; the same type offered by two apis, which stays an error.",
"",
"**Must not touch.** Getters and setters after the desugarer (R-1360, R-1647, R-1704, R-1727): another session changes that code. The choice between varargs declarations and generic ones (R-1722, R-1723).",
"",
"**Files.** interpreter/Driver.java, interpreter/rewrite/DesugarerVisitor.java, interpreter/evaluator/values/: DottedMethodApplication, SingleFcn, OverloadedFunction.",
"",
"**Rows.** Closes 1692, 1731, 1721, 1728 and 1738.",
].join('\n')

const F_SECTION = [
"**Wrong today.**",
"",
"1. fortress api P.fss writes run(): () into the api of a component that also exports Executable, and the compiler then refuses the component with that api (R-1227).",
"2. The refusal of a Java method with a type that Fortress lacks names the type and not the method (R-1250), and the refusal of the whole import has no gated test (R-368).",
"3. f(a, a) beside f[\\T\\](x: T) and f(xs: ZZ32...) runs the right declaration today, and no gated test holds it (R-1506).",
"4. Six programs of ProjectFortress/tests/ pass compiled and are not on the list of the gate's last step: FileWriteStreamParallelWalk, ImmutableArrayRangeSubscript, NativeHelperReaderWalk, OverloadConstructor2, OverloadConstructor3 and realArith.",
"",
"**Right after.** 1: the written api holds what no other exported api declares. 2: the message names the method and its class. 3 and 4: the gate holds them.",
"",
"**What settles it.** 1: the Working Draft, Specification-1.0-frozen/preliminaries/overview.tex:449-452: the api declares what is \"not declared in other APIs exported by C\". 2 to 4: the rows, and explorations/compile-ladder/climb-batch-44b/RECORD.md, \"Left for the coordinator\".",
"",
"**What is known.** 1: nodes_util/ApiMaker.java, forComponent, reads no exported api. The sentence of Specification/preliminaries/overview.tex, \"Automatic Generation of APIs\", and the entry revival-environment of Appendix I state the tool's behaviour as it is: look what the cleaning left of them, and bring both to the new behaviour. 2: compiler/nativeInterface/FortressMethodAdapter.java, toImplFFFF, is given the method's name and throws with the type alone; the row has the fix as it once passed. Another session's patch rewrites that file and is not in this run: change the one method and its caller's words, no more. 3: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss asserts nothing: make it assert. 4: explorations/compile-ladder/gate/suite-compiled.tsv.",
"",
"**The tests.** 1: a JUnit test of the tool, or a program and its written api compared. 2: an expected refusal with the method's name, and one of R-368's words, in compiler_tests/.",
"",
"**Must not touch.** The export check.",
"",
"**Rows.** Closes 1227, 1250 and 1506.",
].join('\n')

const N_ENTRY = { id: 'N', slug: 'rung-one-reader-of-names', path: '/home/user/fortress-one-reader-of-names', branch: 'wip/rung-one-reader-of-names', expectedMinutes: 60, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [], finishedPatch: true,
    title: "One reader and one writer for the compiled names, by four patches",
    blurb: "some twenty places take the name of a compiled class apart as text; one reader and one writer take their place, with today's spelling and no class file changed; a field named as a static parameter (R-1630), an operator with a slash (R-1636) and two instances at different operators then run; finished patches.",
    section: N_SECTION,
    pointsToReport: [
      "A class file that differs for another reason than the two of the report.",
      "Each of the team's methods that goes, with the place where its idea lives on.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "P-194",
      "ledger:1630",
      "ledger:1636",
      "doc:explorations/perf-probes/names/REPORT.md#2. What the team built",
      "doc:explorations/perf-probes/names/REPORT.md#3. Piece 11",
      "doc:explorations/perf-probes/names/REPORT.md#7. Rows, defects, decisions",
      "doc:explorations/perf-probes/names/REPORT.md#8. Every place that writes or reads a name",
      "doc:explorations/perf-probes/names/REPORT.md#9. What the two rungs",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "The curator's word on the names: one encoder and one decoder first; the rest is not this rung's.",
      "The field that is renamed, which closes.",
      "The operator with a slash, which closes.",
      "The two spellings and the border between them, by the team's papers.",
      "What each patch does, and what shows that nothing else changes.",
      "The rows, the defects, the decisions and the facts for your record.md.",
      "Each place with what replaces it.",
      "This rung's checks, in the words of the probe.",
    ],
    checks: [
      "P-204",
      "P-210",
      "P-194",
      "ledger:1630",
      "ledger:1636",
      "doc:explorations/perf-probes/names/REPORT.md#2. What the team built",
      "doc:explorations/perf-probes/names/REPORT.md#3. Piece 11",
      "doc:explorations/perf-probes/names/REPORT.md#7. Rows, defects, decisions",
      "doc:explorations/perf-probes/names/REPORT.md#8. Every place that writes or reads a name",
      "doc:explorations/perf-probes/names/REPORT.md#9. What the two rungs",
    ] }

const B_ENTRY = { id: 'B', slug: 'rung-task-set-once', path: '/home/user/fortress-task-set-once', branch: 'wip/rung-task-set-once', expectedMinutes: 95, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A task begins and ends in one place, and a draw in an atomic block that runs again",
    blurb: "each generated task sets the current task and never puts the old one back, so the run time saves and restores it at three places: compute() is written once, in BaseTask; and a random draw in an atomic block that runs again depends on the schedule (R-1471).",
    section: B_SECTION,
    pointsToReport: [
      "A class file that differs and is no task's and no main class's.",
      "A draw whose value changes for a program that has no conflict.",
    ],
    briefing: [
      "P-204",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T6. The current task",
      "F-507",
      "F-505",
      "P-187",
      "ledger:1471",
      "ledger:876",
      "doc:Specification/basic/expressions/atomic.tex#Atomic Expressions",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java#    public final void joinOrRun() {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void generateTaskCompute(String className, Expr x, String result) {",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The design of step 1, and the five defects behind it.",
      "The stand-in of an arm that runs in line.",
      "The pedigree of walk's tasks, which step 2 keeps in line.",
      "A draw depends on its task's place.",
      "The draw that is drawn again, which closes.",
      "The draws that followed the schedule once.",
      "What an abandoned evaluation leaves.",
      "The two copies that go, with their reason.",
      "The generated method that becomes body().",
    ],
    checks: [
      "P-204",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T6. The current task",
      "F-507",
      "F-505",
      "P-187",
      "ledger:1471",
      "doc:Specification/basic/expressions/atomic.tex#Atomic Expressions",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java#    public final void joinOrRun() {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void generateTaskCompute(String className, Expr x, String result) {",
    ] }

const D_ENTRY = { id: 'D', slug: 'rung-checker-doubles', path: '/home/user/fortress-checker-doubles', branch: 'wip/rung-checker-doubles', expectedMinutes: 100, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Five questions of the checker, each answered in one place",
    blurb: "the checker decides a size condition at two places, an operator that is a parameter by its text, an opened name at three places, counts by hand which answers read a scope, and never finds two types with a type parameter alike (R-1673): each gets one place.",
    section: D_SECTION,
    pointsToReport: [
      "An answer, a message or a class file that changes.",
      "A place where two of the copies had answered differently.",
    ],
    briefing: [
      "P-148",
      "P-204",
      "F-235",
      "F-586",
      "ledger:1673",
      "doc:explorations/reviews/cleanup-batch-candidates-2026-12-24.md#Below the line",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala#  def unmetCondition(arrow: ArrowType, liftedArrow: ArrowType,",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala#  def whereHolds(c: Coercion, sargs: List[StaticArg], target: List[StaticArg]): Boolean = {",
      "doc:Specification/basic/trait-parameters.tex#Where Clauses",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "Each decision of the compiler in one place.",
      "The rule for every kept answer of the checker, and what counts as reading the context.",
      "The answers that are kept already.",
      "The two types that are never alike, which closes.",
      "Piece 22 and the small doubles, which the first two steps take.",
      "The first reading of a size condition.",
      "The second.",
      "Where a size condition is decided.",
    ],
    checks: [
      "P-148",
      "P-204",
      "F-235",
      "F-586",
      "ledger:1673",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala#  def unmetCondition(arrow: ArrowType, liftedArrow: ArrowType,",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala#  def whereHolds(c: Coercion, sargs: List[StaticArg], target: List[StaticArg]): Boolean = {",
    ] }

const O_ENTRY = { id: 'O', slug: 'rung-one-order-of-declarations', path: '/home/user/fortress-one-order-of-declarations', branch: 'wip/rung-one-order-of-declarations', expectedMinutes: 65, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "One order of declarations, and the run time's table by the library in use",
    blurb: "six comparisons sort declarations, four by the file's name and two by its whole path, so a program's folder can change its class files: one comparison; and a component named FlatString dies compiled on the prelude, since the run time's table holds the one library's rows (R-1739).",
    section: O_SECTION,
    pointsToReport: [
      "A class file of either library that changes, with the two declarations that changed their order.",
    ],
    briefing: [
      "P-204",
      "P-181",
      "F-354",
      "P-190",
      "ledger:1739",
      "doc:explorations/reviews/batch-44-review.md#2. One decision in several places",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private static final Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> PLACE_ORDER = new Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>() {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def declaredBefore(f: Functional, g: Functional): Boolean = {",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The order of declarations never decides a call.",
      "One source gives one set of class files.",
      "No name of the library decides anything.",
      "The component with a library's name, which closes.",
      "The four copies that the review of run 1 found.",
      "The order by the whole path.",
      "The order by the file's name.",
    ],
    checks: [
      "P-204",
      "P-181",
      "F-354",
      "P-190",
      "ledger:1739",
      "doc:explorations/reviews/batch-44-review.md#2. One decision in several places",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private static final Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> PLACE_ORDER = new Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>() {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def declaredBefore(f: Functional, g: Functional): Boolean = {",
    ] }

const C_ENTRY = { id: 'C', slug: 'rung-what-names-a-kept-result', path: '/home/user/fortress-what-names-a-kept-result', branch: 'wip/rung-what-names-a-kept-result', expectedMinutes: 90, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "What names a kept result, the classes of a deleted source, and the last step without a cleared folder",
    blurb: "a check with one of the checker's switches turned off finds the old entry and checks nothing; walk's trees hold their folder's path; the build keeps the classes of a deleted source (R-1680); and the gate's last step moves files away between two programs for a reason that is gone.",
    section: C_SECTION,
    pointsToReport: [
      "A program of step 7 whose verdict changes without the move.",
      "A switch that was in no name and changes a result, with the result.",
    ],
    briefing: [
      "P-211",
      "F-589",
      "ledger:1680",
      "ledger:1130",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#5. What is built",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md#6. The places that still empty a folder",
      "doc:explorations/reviews/batch-44-review.md#2. One decision in several places",
      "code:ProjectFortress/src/com/sun/fortress/Shell.java#    public static String settings() {",
    ],
    reasons: [
      "An incremental build is right by design, and nothing is cleared in place of a repair.",
      "What the name of a kept result covers.",
      "The classes of a deleted source, which closes.",
      "The reason of the move between two programs, closed long ago.",
      "The store, and what a fingerprint holds.",
      "The places, each with its reason.",
      "The switches that the name lacks, its fifth point.",
      "The list by hand.",
    ],
    checks: [
      "P-211",
      "F-589",
      "ledger:1680",
      "ledger:1130",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#5. What is built",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md#6. The places that still empty a folder",
      "doc:explorations/reviews/batch-44-review.md#2. One decision in several places",
      "code:ProjectFortress/src/com/sun/fortress/Shell.java#    public static String settings() {",
    ] }

const H_ENTRY = { id: 'H', slug: 'rung-helpers-against-a-reference', path: '/home/user/fortress-helpers-against-a-reference', branch: 'wip/rung-helpers-against-a-reference', expectedMinutes: 70, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The integer helpers against exact arithmetic",
    blurb: "no test sets the library's hand-written integer operations against a reference: one JUnit class runs each that the one library binds against BigInteger, at every type's limits, before the code generator writes these operations itself.",
    section: H_SECTION,
    pointsToReport: [
      "Each helper whose answer differs from the reference.",
      "A helper whose kind the library's declaration leaves open.",
    ],
    briefing: [
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T8. The native helpers",
      "P-191",
      "P-66",
      "P-69",
      "P-70",
      "P-71",
      "P-72",
      "ledger:378",
    ],
    reasons: [
      "The design, and the seven rows that such a test would have shown.",
      "Who will write the operation next.",
      "Java's defaults and where they are corrected.",
      "The shifts.",
      "GCD and LCM.",
      "The guard at the most negative value.",
      "What narrow keeps.",
      "Ten guards with one mistake, as an example.",
    ],
    checks: [
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T8. The native helpers",
      "P-191",
      "P-66",
      "P-69",
      "P-70",
      "P-71",
      "P-72",
    ] }

const V_ENTRY = { id: 'V', slug: 'rung-void-and-lone-pair-parameters', path: '/home/user/fortress-void-and-lone-pair-parameters', branch: 'wip/rung-void-and-lone-pair-parameters', expectedMinutes: 105, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Five valid programs that die at a parameter: the void value, a lone pair, a throw, a captured size",
    blurb: "five valid programs die compiled at a parameter: one of type () that is read (R-1706), an object that holds one () or one pair (R-1709, R-1055), a generic method over () (R-1710), a throw inside a tuple (R-1707), and a closure that captures a sized array (R-1720).",
    section: V_SECTION,
    pointsToReport: [
      "A class file of the one library that changes, and by which step.",
    ],
    briefing: [
      "ledger:1706",
      "ledger:1709",
      "ledger:1055",
      "ledger:1710",
      "ledger:1707",
      "ledger:1720",
      "F-378",
      "F-561",
      "doc:Specification/basic/types-vals-vars.tex#Special Types",
      "doc:Specification/basic/objects.tex#Object Declarations",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private List<VarCodeGen> addParams(List<Param> params, int selfIndex) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#   private CodeGen initializeInitMethod(List<Param> params) {",
    ],
    reasons: [
      "The parameter that is read, which closes.",
      "The object that holds (), which closes.",
      "The object that holds a pair, which closes.",
      "The generic method, which closes.",
      "The throw in a tuple, which closes.",
      "The captured size, which closes.",
      "How a tuple stands in a method's JVM parameters.",
      "The one function that spreads a tuple, and a position's role.",
      "The void type and BottomType.",
      "An object's value parameters.",
      "What a function does with a lone pair, and with ().",
      "What a constructor lacks.",
    ],
    checks: [
      "ledger:1706",
      "ledger:1709",
      "ledger:1055",
      "ledger:1710",
      "ledger:1707",
      "ledger:1720",
      "F-378",
      "F-561",
      "doc:Specification/basic/types-vals-vars.tex#Special Types",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private List<VarCodeGen> addParams(List<Param> params, int selfIndex) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#   private CodeGen initializeInitMethod(List<Param> params) {",
    ] }

const U_ENTRY = { id: 'U', slug: 'rung-results-at-declared-types', path: '/home/user/fortress-results-at-declared-types', branch: 'wip/rung-results-at-declared-types', expectedMinutes: 110, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Four results that die at their declared type",
    blurb: "four results die compiled where their declared type is wider: a function or a pair returned at a strict subtype (R-1719, R-1422), a pair out of an if (R-1715), a typecase of two number types (R-1711), and a throw of a trait's value (R-1542).",
    section: U_SECTION,
    pointsToReport: [
      "Each function of the one library that gains a cast, from the class files that differ, and whether it stands in a loop of the library.",
      "A line of microGPT whose compiled code now casts in a loop: name it, measure nothing.",
    ],
    briefing: [
      "ledger:1719",
      "ledger:1422",
      "ledger:1715",
      "ledger:1711",
      "ledger:1542",
      "F-640",
      "F-639",
      "doc:Specification/basic/types-vals-vars.tex#Arrow Types",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void castTupleElement(Type from, Type to) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala#  protected def desugarUnionCoercion(coercion: UnionCoercionInvocation, e: Expr): Expr = {",
    ],
    reasons: [
      "The narrower function or pair, which closes.",
      "The overloaded function returned, which closes.",
      "The pair out of an if, which closes.",
      "The typecase that the checker's coercion becomes, which closes.",
      "The trait's value thrown, which closes.",
      "What casts a stored function or tuple, and that a result is not.",
      "How compiled code types a typecase clause's name.",
      "Which arrow lies below which.",
      "The test and the cast that a result lacks.",
      "The typecase without an else.",
    ],
    checks: [
      "ledger:1719",
      "ledger:1422",
      "ledger:1715",
      "ledger:1711",
      "ledger:1542",
      "F-640",
      "doc:Specification/basic/types-vals-vars.tex#Arrow Types",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void castTupleElement(Type from, Type to) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala#  protected def desugarUnionCoercion(coercion: UnionCoercionInvocation, e: Expr): Expr = {",
    ] }

const T_ENTRY = { id: 'T', slug: 'rung-numerals-in-joined-tuples', path: '/home/user/fortress-numerals-in-joined-tuples', branch: 'wip/rung-numerals-in-joined-tuples', expectedMinutes: 115, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Tuples out of a branch: the numerals' one default, and a clause's name element by element",
    blurb: "the compiled path refuses tuples of numerals out of a branch or dies at them: two names bound to (1, 2) beside (3000000000, 4) (R-1701), such an if as an argument (R-1714), a numeral in a tuple at a type parameter (R-1735), and a clause's name over a pair that holds a conditional (R-1718).",
    section: T_SECTION,
    pointsToReport: [
      "A program of the library, the tests or the demos whose types change.",
      "A pair whose elements' meet has no class.",
    ],
    briefing: [
      "P-148",
      "ledger:1701",
      "ledger:1714",
      "ledger:1718",
      "ledger:1735",
      "ledger:1713",
      "P-173",
      "P-174",
      "doc:Specification/basic/inference.tex#A Numeral Whose Conversions Tie",
      "doc:Specification/basic/expressions/literals.tex#Literals",
      "doc:explorations/compile-ladder/rung-checker-accepts-what-dies/REPORT.md#3",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala#  private def tupleJoin(e: Expr): Option[Expr] = {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala#  private def met(clause: Type, selector: Type): Type =",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The unlike defaults, which closes.",
      "The argument, which closes.",
      "The clause's name, which closes.",
      "The numeral in the instance, which closes.",
      "What is a question, and stays refused.",
      "A numeral beside a value takes its type.",
      "A numeral's type exists only at compile time.",
      "The one default of the numerals in the branches.",
      "The default at a type parameter.",
      "What the last batch found when it built tupleJoin.",
      "Where each tuple takes its defaults alone.",
      "The type of a clause's name.",
    ],
    checks: [
      "P-148",
      "ledger:1701",
      "ledger:1714",
      "ledger:1718",
      "ledger:1735",
      "ledger:1713",
      "P-173",
      "P-174",
      "doc:Specification/basic/inference.tex#A Numeral Whose Conversions Tie",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala#  private def tupleJoin(e: Expr): Option[Expr] = {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala#  private def met(clause: Type, selector: Type): Type =",
    ] }

const X_ENTRY = { id: 'X', slug: 'rung-export-check-headers', path: '/home/user/fortress-export-check-headers', branch: 'wip/rung-export-check-headers', expectedMinutes: 85, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The export check: a mutable field, the order in a header, a compound api, an untyped parameter",
    blurb: "the compiled export check refuses four valid components: a mutable field for the api's settable one (R-1702), an extends clause in another order (R-1733), an api with the one that contains it (R-1734), and an untyped parameter beside an array type (R-1658).",
    section: X_SECTION,
    pointsToReport: [
      "A component of the library or a test that is accepted now and was refused, or the other way round.",
    ],
    briefing: [
      "P-148",
      "P-204",
      "ledger:1702",
      "ledger:1733",
      "ledger:1734",
      "ledger:1658",
      "F-643",
      "F-612",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "doc:Specification/basic/components/type-inference.tex#Type Inference for Components",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java#    private Id apiQualifyIfComponentExports(ComponentIndex comp, Id name) {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "Each decision of the compiler in one place.",
      "The mutable field, which closes.",
      "The order in a header, which closes.",
      "The compound api, which closes.",
      "The untyped parameter, which closes.",
      "One definition for the declarations of two apis, which stays.",
      "What the check compares of a header.",
      "What satisfies an exported declaration, and the footnote on the same header.",
      "The types that an api gives its component.",
      "Which api qualifies a component's own type.",
    ],
    checks: [
      "P-148",
      "P-204",
      "ledger:1702",
      "ledger:1733",
      "ledger:1734",
      "ledger:1658",
      "F-643",
      "F-612",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "doc:Specification/basic/components/type-inference.tex#Type Inference for Components",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java#    private Id apiQualifyIfComponentExports(ComponentIndex comp, Id name) {",
    ] }

const Q_ENTRY = { id: 'Q', slug: 'rung-refused-names-and-kinds', path: '/home/user/fortress-refused-names-and-kinds', branch: 'wip/rung-refused-names-and-kinds', expectedMinutes: 100, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Four wrong programs refused: a getter's naked name, a name twice, a size as a type, a modifier without a meaning",
    blurb: "four wrong programs are accepted: a getter's name without a receiver where a top-level name is the same (R-1703), two parameters of one name (R-852), a size parameter written as a type (R-1730), and covariant on a function's parameter (R-1712).",
    section: Q_SECTION,
    pointsToReport: [
      "Each declaration of the library, the tests, the demos or microGPT that a step refuses, whose it is, and what you did.",
    ],
    briefing: [
      "P-148",
      "ledger:1703",
      "ledger:852",
      "ledger:1730",
      "ledger:1712",
      "F-638",
      "F-606",
      "P-62",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "doc:Specification/basic/trait-parameters.tex#Nat and Int Parameters",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def extendWithMethods(definedDecls: Set[FnDecl], ownFields: Set[Id]): Unit = {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java#    private Type handleTypeName(Type that, Id n, Thunk<Type> variableHandler, Lambda<Id, Type> typeConsHandler) {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The getter's naked name, which closes.",
      "The name twice, which closes.",
      "The size as a type, which closes.",
      "The modifier without a meaning, which closes.",
      "A trait's field named without a receiver, refused already.",
      "Which fields have a setter, for the variance check.",
      "The curator's word on covariant, whose piece V1 step 4 is.",
      "What shadows what, and one name in one reach.",
      "What a size parameter is.",
      "What a dotted method hides already.",
      "The name that is any parameter.",
    ],
    checks: [
      "P-148",
      "ledger:1703",
      "ledger:852",
      "ledger:1730",
      "ledger:1712",
      "F-638",
      "F-606",
      "P-62",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def extendWithMethods(definedDecls: Set[FnDecl], ownFields: Set[Id]): Unit = {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java#    private Type handleTypeName(Type that, Id n, Thunk<Type> variableHandler, Lambda<Id, Type> typeConsHandler) {",
    ] }

const L_ENTRY = { id: 'L', slug: 'rung-walk-imports-and-overloads', path: '/home/user/fortress-walk-imports-and-overloads', branch: 'wip/rung-walk-imports-and-overloads', expectedMinutes: 110, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk: an import that hangs, an imported type of a library's name, and three calls",
    blurb: "walk hangs at an import by name of an operator that the library has (R-1692), takes an imported type of a library's name for the library's (R-1731), cannot apply a function that a field holds (R-1721), and answers two calls by the wrong lists of parameters (R-1728, R-1738).",
    section: L_SECTION,
    pointsToReport: [
      "A program of the tests, the demos or the library whose load or answer changes.",
    ],
    briefing: [
      "ledger:1692",
      "ledger:1731",
      "ledger:1721",
      "ledger:1728",
      "ledger:1738",
      "P-209",
      "doc:Specification/basic/components/source-code.tex#Import Statements",
      "doc:Specification/basic/overloading.tex#Applicability to Named Functional Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java#    public boolean injectAtTopLevel(String putName,",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/Driver.java#    private static boolean injectLibraryTraits(List<ComponentWrapper> components, APIWrapper lib) {",
    ],
    reasons: [
      "The import that hangs, which closes.",
      "The imported type, which closes.",
      "The function in a field, which closes.",
      "The pair of a functional method, which closes.",
      "The generic function at (), which closes.",
      "Both paths give the same answer.",
      "What an import names and what an except clause leaves out.",
      "The parameters of a functional method.",
      "Where a name of two sources is dropped.",
      "Where the library's names come back.",
    ],
    checks: [
      "ledger:1692",
      "ledger:1731",
      "ledger:1721",
      "ledger:1728",
      "ledger:1738",
      "P-209",
      "doc:Specification/basic/components/source-code.tex#Import Statements",
      "doc:Specification/basic/overloading.tex#Applicability to Named Functional Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java#    public boolean injectAtTopLevel(String putName,",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/Driver.java#    private static boolean injectLibraryTraits(List<ComponentWrapper> components, APIWrapper lib) {",
    ] }

const F_ENTRY = { id: 'F', slug: 'rung-owed-tests-and-api-tool', path: '/home/user/fortress-owed-tests-and-api-tool', branch: 'wip/rung-owed-tests-and-api-tool', expectedMinutes: 60, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The api tool, a refusal that names its method, and tests that are owed",
    blurb: "fortress api writes run into the api of a component that exports Executable, which the compiler then refuses (R-1227); a refused Java import does not name the method (R-1250); and a mended dispatch and six compiled programs are held by no gated test.",
    section: F_SECTION,
    pointsToReport: [
      "None is expected.",
    ],
    briefing: [
      "ledger:1227",
      "ledger:1250",
      "ledger:368",
      "ledger:1506",
      "doc:explorations/compile-ladder/climb-batch-44b/RECORD.md#Left for the coordinator",
    ],
    reasons: [
      "The api tool, which closes.",
      "The refusal, which closes.",
      "The refusal of the whole import.",
      "The mended dispatch, which closes.",
      "The six programs.",
    ],
    checks: [
      "ledger:1227",
      "ledger:1250",
      "ledger:368",
      "ledger:1506",
      "doc:explorations/compile-ladder/climb-batch-44b/RECORD.md#Left for the coordinator",
    ] }

const RUNGS = [N_ENTRY, B_ENTRY, D_ENTRY, O_ENTRY, C_ENTRY, H_ENTRY, V_ENTRY, U_ENTRY, T_ENTRY, X_ENTRY, Q_ENTRY, L_ENTRY, F_ENTRY]
const BATCH_INTRO = "This run is climb batch 45, run 1 of 2, of the record CLIMB-BATCH-45.md: pieces of the clean-up of the compiled path and small repairs, on the landed tree of climb batch 44. Each section says what is wrong, what is right, what is known of the place, which files the rung changes and what it must not touch. Line numbers are those of 8e093244db; where the tree differs, find the place by the name that the section gives. A section's steps are independent, unless it says otherwise. Each is a commit of its own.\n\n**No rung designs a new structure** (P-205). Where a section says \"read, not tried\", the place is known and the repair is a few lines. If a step turns out to need a design, or to be larger than the section says, stop that step, report what you saw, and do the next one.\n\n**A decision in one place** (P-204). A consolidation deletes every copy that it replaces, in the same commit. What a copy did otherwise than the others is named in the report, with the program that shows it, or with the words that no program does. The team's code goes only where its idea lives on in what replaced it (P-210).\n\n**What the probe session changes at this moment.** Another session builds finished patches for the parts below, and this batch's run 2 or a later batch takes them. So no rung edits them beyond what its section says: in CodeGen.java the evaluators of arguments (genParallelExprs, forExprsSerial, evaluateSubExprsAppropriately, evalVarargsArgs, evalArg), the searches for a call's declaration, the seven passes that decide a class's methods, castToTypeBelow, and the type of a typecase; the signature functions of NamingCzar.java and its tables of foreign types; BuiltinPrimitiveRewriter, ForeignJava and FortressMethodAdapter; Fortress.ast and what is generated from it; the getters and setters in DesugaringVisitor. If your repair can only be made there, stop the step and say so.\n\n**A refusal that hits somebody's program.** If a step refuses a program of the library, a test or a demo of the team's, or microGPT, look at that program. Where its right spelling is plain, respell it in the same commit and keep what it checks (P-79); your report gives each line before and after. Where it is not plain, leave the step out of your branch and return the program with its message. Never touch a line of microGPT: there the step stays out. The revival's own tests that break the rule are corrected.\n\n**What this run may decide.** Each step has an answer that the specification, the team's text or a decision gives. If you find that a step needs somebody's judgement after all, leave it out and say what the question is. Nobody answers during the night.\n\n**The checker's speed** (P-148). A rung that changes the checker or the name binding makes its change fast in the same rung: D, T, X and Q, and K if it runs. When the change is right, time the count stage once on the base build and once on your tree, one right after the other. If yours takes several times as long, find out why and mend it. A small difference is noise. A question that the checker is asked again and again gets its answer kept by the rule of TypeAnalyzer.kept (F-235). Which declaration a call runs is kept by its question, QuestionShape in KeptChoice.scala: whatever the choice newly reads needs a place there.\n\n**One JVM compiles many programs** in the gate's last step, and nothing is cleared between two. So a new piece of state belongs to one unit, one jar or one command, and what is written out of a set goes in the order of the declarations.\n\n**No whole suite and no demo.** Your own tests, and the tests that name the thing that you changed. The gate runs the rest once.\n\n**The programs that hold the construct.** When a step changes what the compiler or walk writes, accepts or refuses at a construct, search the gated programs for that construct before the step is called done, and run those that hold it: compiler_tests/, one_library_tests/, library_tests/, tests/ and the list of the gate's last step, explorations/compile-ladder/gate/suite-compiled.tsv. Do so also where you apply a finished patch, and choose by the construct, not by the case in hand. The last batch's two red lines were two of 32 programs with a where clause that nobody had run: two minutes of work, which cost three and a half hours. If a search gives more than some sixty programs, take those that use the construct in the way that you changed, and say in your report which you left.\n\n**The specification** names no gap of an implementation any more, since its cleaning of 24 December. So a step that mends a gap changes no sentence there, unless its section names one. A sentence that states a rule, and that your change makes false, is still yours to report.\n\n**An expected failure** that a section promotes stood red in the last landed gate, so its defect was there on this very code. A promoted test loses its XXX, and its companion ...Link.test goes where the plain test holds its assertion; your report names the test that holds it now.\n\n**For the gather.** The record's section \"How the rungs meet\" says who edits what in each shared file. No conflict is expected but in the files that are generated from Fortress.ast, and only if both E and P are in the run: take the merged Fortress.ast, run the build, which writes src/com/sun/fortress/nodes/ and scala_src/nodes/FortressAst.scala again, and commit what it wrote. On the merged tree, compiled against the one library and under walk, run a program of your own for each of these places, each where two rungs meet: a function that returns an if of two pairs whose elements are numerals (U, T); an object with one pair as its parameter, made from an if of two pairs (V, U); a getter and a top-level variable of one name in a component that exports two apis (Q, X). And stamp a class whose name holds a slash, a tuple and a size in a program that a task runs (N, B)."
// =========================== END MANIFEST ==================================
// The lanes: one for each CPU (args.lanes, else this machine's 4); how they run is at the scatter, below.
const LANES = (args && Number.isInteger(args.lanes) && args.lanes > 0) ? args.lanes : 4
// For a resume after the stop before the gather (below). args.mended: ids of rungs that were dropped or stopped and that the
// coordinator has had mended on their branches since: they count as approved. args.gatherAnyway: the approved rungs go on alone.
const MENDED = (args && Array.isArray(args.mended)) ? args.mended : []
const GATHER_ANYWAY = !!(args && args.gatherAnyway)
MENDED.forEach(id => { if (!RUNGS.some(r => r.id === id)) throw new Error('args.mended names no rung of this run: ' + id) })

const BATCH_DIR = 'explorations/compile-ladder/climb-batch-' + BATCH
const LOG_DIR = 'tmp/gate-batch-' + BATCH   // the gate's logs, and its results in out/ there; the landing copies them into BATCH_DIR
const PLAN_SECTIONS = ['Pavol\'s answers, in the order they are needed', 'Off the path, parked']   // PLAN.md's two headings for his items

// The disk free on /home/user that the run needs before its scatter, in GiB: 1.5 a rung and 4 for the main tree. A rung's
// tree starts at about 0.2 G and grew to 1.1 in climb batch 27, which started without this margin and ran out.
const DISK_FLOOR_G = { perRung: 1.5, mainTree: 4 }

// The scatter order: longest expected worker first. Manifest order is kept for the gather.
const SCATTER = RUNGS.slice().sort((a, b) => (b.expectedMinutes || 0) - (a.expectedMinutes || 0))

// ---------------------------------------------------------------------------
// The manifest, checked at load.
// ---------------------------------------------------------------------------

const LOOKUP_TOOL = TOOLS + '/facts-extract.sh'
if (!RUNGS.length) throw new Error('no batch stands in this script: its generator writes the block between MANIFEST and END MANIFEST (climb-batch-workflow.md, "Before the launch", step 4)')
const keyOk = (q) => typeof q === 'string' && q.trim() !== '' && !q.startsWith('-') && !/["\x60$\\\n]/.test(q)
RUNGS.forEach(r => {
  for (const field of ['id', 'slug', 'path', 'branch', 'section', 'blurb'])
    if (typeof r[field] !== 'string' || !r[field].trim()) throw new Error('rung ' + r.id + ': ' + field + ' is required')
  if (!/^\/[A-Za-z0-9._\/-]+$/.test(r.path) || r.branch !== 'wip/' + r.slug) throw new Error('rung ' + r.id + ': path must be an absolute path and branch wip/<slug>')
  for (const field of ['briefing', 'checks']) {
    if (!Array.isArray(r[field]) || !r[field].length) throw new Error('rung ' + r.id + ': ' + field + ' is required, a list of keys that is not empty')
    const bad = r[field].filter(q => !keyOk(q))
    if (bad.length) throw new Error('rung ' + r.id + ': ' + field + ' is a list of strings, none empty or opening with -, and none holding a double quote, a backtick, a dollar sign, a backslash or a newline, since each is rendered in double quotes: ' + bad.join(' | '))
  }
  const stray = r.checks.filter(q => !r.briefing.includes(q))
  if (stray.length) throw new Error('rung ' + r.id + ': checks is a sub-list of briefing, and these keys are not in the briefing: ' + stray.join(' | '))
  if (r.finishedPatch !== undefined && r.finishedPatch !== true) throw new Error('rung ' + r.id + ': finishedPatch is true or not there')
  const lacks = [['the patch files', /\.patch\b/], ['the probe\'s REPORT.md', /REPORT\.md/], ['a paragraph "**Checks left.**", the checks that the probe did not run, or that there are none', /\*\*Checks left\.\*\*/]].filter(([, form]) => !form.test(r.section)).map(([what]) => what)
  if (r.finishedPatch && lacks.length) throw new Error('rung ' + r.id + ': its worker applies a finished patch (batch-roles/rung-patch.md), and its section does not name ' + lacks.join('; nor '))
  if (!Array.isArray(r.reasons) || r.reasons.length !== r.briefing.length) throw new Error('rung ' + r.id + ': reasons holds one line per briefing key, in order')
  // expectedCounts: the rows of the gate's summary in which this rung takes tests away on purpose, for its comparison (step 5).
  if (r.expectedCounts !== undefined && !(Array.isArray(r.expectedCounts) && r.expectedCounts.every(c => c && /^[a-z0-9-]+\/[A-Za-z0-9_]+$/.test(c.suite) && Number.isInteger(c.by) && c.by < 0 && typeof c.why === 'string' && c.why && !/[\t\n]/.test(c.why))))
    throw new Error('rung ' + r.id + ': expectedCounts holds entries { suite: "<track>/<class>", by: a negative number, why: one line }')
  // stackedOn: { start, rungs }, for finished patches that were merged one on another before the launch. The rung's branch
  // starts at the commit start, the base with the patches of the rungs named, which stand before it in the manifest.
  const s = r.stackedOn, at = RUNGS.indexOf(r)
  if (s !== undefined && !(s && /^[0-9a-f]{40}$/.test(s.start) && r.finishedPatch && Array.isArray(s.rungs) && s.rungs.length && s.rungs.every(id => RUNGS.slice(0, at).some(o => o.id === id && o.finishedPatch))))
    throw new Error('rung ' + r.id + ': stackedOn is for a finished patch, and holds start, a full hash, and rungs, the finished patches beneath it, each before it in the manifest')
})
const keysOf = (r, field) => Array.isArray(r[field]) ? r[field] : []
const lookupCommand = (keys) => ['    ' + LOOKUP_TOOL + ' \\'].concat(keys.map((q, i) => '        "' + q + '"' + (i < keys.length - 1 ? ' \\' : ''))).join('\n')

// ---------------------------------------------------------------------------
// The briefs. What a role is for, what is at stake and the rules that hold for it stand in files, batch-roles/<role>.md,
// with every-role.md for all of them and main-tree.md for those that work in the main tree. The agent reads them itself,
// from the main tree, since a script reads no file. So a corrected file reaches the agents that start later in a run, and a
// resume still finds the finished ones by their unchanged messages (the study of 2026-12-23, section 8.10; correct a file
// only by a commit, and never while the gather works in the main tree). This script makes the message: the files' names,
// the values of the run as shell variables, which the files use by name, and the results of the stages before. Nothing in
// it may hang on which of two agents ended first, or a resume would run finished work again.
// ---------------------------------------------------------------------------

const ROLE_FILES = 'explorations/coordinator/batch-roles/'
const json = (x) => JSON.stringify(x, null, 2)
const shellWord = (v) => /^[A-Za-z0-9._\/:@%+=,-]+$/.test(v) ? v : '\'' + String(v).replace(/'/g, '\'\\\'\'') + '\''
// The waits go through one program, tools/wait.sh, whose header says why. It is run from the main tree, so that a correction
// of it reaches the agents that are at work, and a worktree at an older commit need not hold it.
const WAITING = [
'A command that takes more than two minutes runs detached, as the skill\'s session.md, "Long commands", gives it. Then wait for it with this, again and again until it shows the log\'s EXIT= line:',
'',
'    ' + MAIN + '/' + TOOLS + '/wait.sh <log>',
'',
'Send it alone in its message, with a Bash timeout of 300000 ms. It returns within four minutes, because your prompt cache lives for five and only a new message renews it: two waits in one message would lose it. It shows the verdict, or that the command still runs, and the log\'s last lines, so nothing is needed after it.',
]
// title: what the agent is; files: its instructions; values: name -> text; parts: [heading, text] each.
function brief(title, files, values, parts) {
  const given = Object.assign({ BATCH, BASE, BASE_BUILD }, values)
  return [
'# Fortress climb batch ' + BATCH + ': ' + title,
'',
'You are an agent of a climb batch of the Fortress revival. Fortress is an experimental language that Sun Labs designed from 2003 to 2012 and left unfinished, and this project finishes it. Load the fortress-repo skill first, as CLAUDE.md asks. Then read these files whole. With this message they are your instructions:',
'',
...['every-role.md'].concat(files).map(f => '- ' + MAIN + '/' + ROLE_FILES + f),
'',
'They name the values of this run as shell variables. In each Bash call that uses one, put this line after the skill\'s setup lines:',
'',
'    export ' + Object.keys(given).map(k => k + '=' + shellWord(given[k])).join(' '),
'',
...WAITING,
'',
'## This batch',
'',
BATCH_INTRO,
'',
RUNGS.length + ' rungs:',
'',
...RUNGS.map(r => '- ' + r.id + ', ' + r.branch + ' in ' + r.path + ': ' + r.blurb),
'',
'The batch\'s record is ' + BATCH_RECORD + '; you have here what you need of it.',
...[].concat.apply([], parts.filter(Boolean).map(([h, t]) => ['', '## ' + h, '', t])),
'',
  ].join('\n')
}

// A stacked rung's BASE is its own start, so that its tree begins there and its change is what stands after it.
const rungValues = (rung) => Object.assign({ RUNG: rung.id, SLUG: rung.slug, WORKTREE: rung.path, BRANCH: rung.branch }, rung.stackedOn ? { BASE: rung.stackedOn.start } : {})
const sectionPart = (rung) => ['The section of the batch\'s record: ' + rung.id + ', ' + (rung.title || rung.slug), rung.section]
const pointsPart = (rung) => ['The rung\'s points to report', (rung.pointsToReport || []).map(p => '- ' + p).join('\n') || 'None is named.']
// A rung tied to another: only the landing is.
const tiedPart = (rung) => (rung.landsOnlyWith || []).length > 0 && ['It lands only with ' + rung.landsOnlyWith.join(' and '),
  rung.stackedOn ? 'If one of these is not approved, this rung does not land either. Those that stand beneath your patch are in your tree already.' : 'Only the landing is tied: the base lacks that change, so this rung builds and passes without it. What only both together can show goes into its report, as a program for the merged tree.']
const stackPart = (rung) => rung.stackedOn && ['What your tree holds already',
  'The finished patches of this batch were merged one on another before the launch. Your branch starts at ' + rung.stackedOn.start + ', and $BASE is that commit here: the batch\'s base with the patches of ' + rung.stackedOn.rungs.join(', ') + ' beneath yours. They are other rungs\' work. The build that the seed copies is the base\'s, without them.']
const briefingPart = (rung, field) => ['Your briefing', 'Run this in ' + rung.path + ' and read all that it prints:\n\n' + lookupCommand(rung[field])
  + (field === 'briefing' ? '\n\nWhy each entry is there:\n\n' + rung.briefing.map((k, i) => '- ' + k + ': ' + rung.reasons[i]).join('\n') : '')]

// round: null for the first pass; { kind, decision } after a judge: 'stop', where a stop was ruled to be none and the worker
// goes on, 'contested' or 'refusal' for a repair round.
function rungBrief(rung, round) {
  const patch = rung.finishedPatch && !(round && round.kind !== 'stop')   // a repair is new work, also of a finished patch
  const call = round && (round.kind === 'stop' ? 'You go on after a stop: the judge ruled that the step you stopped at is yours to take.' : 'You repair: the skeptic ' + (round.kind === 'refusal' ? 'refused this rung' : 'marked repairs of its own as contested') + ', and the judge ordered one round.')
  return brief('rung worker for ' + rung.id, ['rung.md', patch ? 'rung-patch.md' : 'rung-new.md'], rungValues(rung), [
    round && ['What you are called for', call + ' The ruling:\n\n' + json(round.decision)],
    rung.testIsStage && ['Its test is a stage', 'This rung\'s test is the checker count or the distance, and no program can show its goal yet: the stage\'s table is the test, the landed one before and yours after.'],
    briefingPart(rung, round && round.kind !== 'stop' ? 'checks' : 'briefing'), stackPart(rung), sectionPart(rung), tiedPart(rung), pointsPart(rung)])
}
const skepticBrief = (rung, worker) => brief('skeptic for ' + rung.id, ['skeptic.md'], rungValues(rung), [
  briefingPart(rung, 'checks'), stackPart(rung), sectionPart(rung), tiedPart(rung), pointsPart(rung), ['What the worker returned', 'Its own account, a claim and no evidence:\n\n' + json(worker)]])

const JUDGE_CALLS = {
  contested: ['Contested repairs: rule on each of these.', (worker, verdict) => ({ contested: verdict.contested || [], workerDecisions: (worker && worker.decisions) || [] })],
  refusal: ['A refusal: the skeptic says that the rung cannot be mended here.', (worker, verdict) => ({ refusalReason: verdict.refusalReason, findings: verdict.findings, fixes: verdict.fixes })],
  stop: ['A stop: is the step one that cannot be undone, or one against a decision on record?', (worker) => ({ stopReason: worker.stopReason, decisions: worker.decisions, summary: worker.summary })],
}
// The rungs that land only with this one, directly or through another: what a drop of it takes along.
const heldBackBy = (id) => RUNGS.reduce((held) => held.concat(RUNGS.filter(m => !held.includes(m.id) && (m.landsOnlyWith || []).some(o => o === id || held.includes(o))).map(m => m.id)), [])
const dropPart = (rung) => heldBackBy(rung.id).length > 0 && ['What a drop takes along',
  heldBackBy(rung.id).length + ' of the ' + RUNGS.length + ' rungs of this run land only with this one, directly or through another: ' + heldBackBy(rung.id).join(', ') + '. If you decide drop or stop, none of them lands in this run. That makes no wrong change right. But if one round by your instructions can mend this rung, or can take out of it the one step that is wrong, decide repair.']
const judgeRungBrief = (kind, rung, worker, verdict) => brief('judge of rung ' + rung.id, ['judge-rung.md'], rungValues(rung), [
  ['Your question', JUDGE_CALLS[kind][0] + '\n\n' + json(JUDGE_CALLS[kind][1](worker, verdict))], briefingPart(rung, 'checks'), stackPart(rung), dropPart(rung), sectionPart(rung)])
// kind: 'review'; 'gate' for the first red gate of the batch, and 'gate2', 'gate3' for the one after each repair that such a
// ruling ordered. red: the gate's red lines that the judge has to rule on, by their numbers. before: the repairs that ran on
// the merged tree until now, by their labels.
const judgeTreeBrief = (kind, extra, red, before) => brief('judge of the merged tree, for the ' + kind, ['main-tree.md', 'judge-tree.md'], { KIND: kind }, [
  ['Your question', kind === 'review' ? 'The review sent you. It returned:' : 'The gate sent you' + (before && before.length ? ', the one after ' + before.length + ' repair(s)' : '') + '. Its red lines:\n\n' + red.map(l => l.n + '. ' + l.text).join('\n') + '\n\nAll that it returned:'], ['The result', json(extra)],
  before && before.length > 0 && ['The repairs before this gate', json(before)]])

// The pairs the gather's order puts first: each approved rung after the rungs it lands only with.
const landsAfterText = (approved) => approved.map(r => RUNGS.find(m => m.id === r.rung))
  .filter(m => m && (m.landsOnlyWith || []).length)
  .map(m => m.id + ' after ' + m.landsOnlyWith.join(' and ')).join('; ') || 'none in this batch'
const approvedPart = (approved) => ['The approved rungs', json(approved.map(r => Object.assign({ rung: r.rung, slug: r.slug, branch: r.branch, state: r.state,
    rowsClosed: (r.worker && r.worker.rowsClosed) || [], newRows: (r.worker && r.worker.newRows) || [], pointsToReport: (RUNGS.find(m => m.id === r.rung) || {}).pointsToReport || [],
    skepticFixes: ((r.verdict && r.verdict.fixes) || []).map(f => f && (f.commit + ' ' + f.kind + ': ' + f.finding)),
    rulings: (r.judge && r.judge.rulings) || [], leftForGather: (r.verdict && r.verdict.leftForGather) || [],
    pointsReached: [].concat((r.worker && r.worker.pointsReached) || [], (r.verdict && r.verdict.pointsReached) || []) }, r.mendedByHand ? { mendedByHand: r.mendedByHand } : {})))]
// The stack as the launch had it, with those of its rungs that were not approved, for the gather alone.
const stackOf = (approved) => RUNGS.filter(m => m.stackedOn || RUNGS.some(o => o.stackedOn && o.stackedOn.rungs.includes(m.id)))
  .map(m => m.id + ', ' + m.branch + ', starts at ' + (m.stackedOn ? m.stackedOn.start : BASE) + (approved.some(r => r.rung === m.id) ? '' : ': NOT APPROVED, it stays out'))
const gatherBrief = (approved) => brief('gather', ['main-tree.md', 'gather.md'], {}, [
  ['Rungs that land only with others', landsAfterText(approved) + '.'],
  stackOf(approved).length > 0 && ['The stack', stackOf(approved).map(x => '- ' + x).join('\n')], approvedPart(approved)])
// The record is written while the gate runs, since no step of it reads one of its files (the study, section 8.2). What
// keeps the two apart: the writer changes nothing that the gate reads, one agent at a time commits beside the gate (the
// writer, then the review, then its judge), and the review starts from the finished record.
const recordBrief = (gather, approved, notLanded, items) => brief('the record', ['main-tree.md', 'record.md'], {}, [
  ['What the gather returned', json(gather)], approvedPart(approved),
  ['The rungs that did not land', notLanded.length ? json(notLanded.map(r => ({ rung: r.rung, slug: r.slug, branch: r.branch, state: r.state,
    reason: r.withheldReason || (r.judge && r.judge.summary) || (r.worker && r.worker.stopReason) || (r.verdict && r.verdict.refusalReason) || '', skepticFindings: (r.verdict && r.verdict.findings) || [] }))) : 'None: every rung was approved.'],
  ['The items for the curator, by id', json(items)]])
const reviewBrief = (gather, record, items, checkingByRung) => brief('reviewer of the merged change', ['main-tree.md', 'reviewer.md'], {}, [
  ['What the gather returned', json(gather)], ['What the record\'s writer returned', json(record)], ['The commits after each worker\'s, which nobody has read since they were made', json(checkingByRung)], ['The items for the curator, by id', json(items)]])
// name: the gate's own, in the mark of its start, so that a resumed launch knows its own logs from those of a gate before it.
const checkerDeclared = (ec) => '"' + (ec.counts.length ? ec.counts.join(', ') : 'none') + '"' + (ec.crashes.length ? ' "' + ec.crashes[0].replace(/^[^:]*: /, '') + '"' : '')
// told.cleared: the red lines that a judge has shown to be no fault. told.answered: those that a repair's own run answers.
// told.part: what runs again after a repair and what stands (runsAgain), where that is not everything.
const gateBrief = (name, expectedMoves, expectedChecker, specData, told) => brief('the gate', ['main-tree.md', 'gate.md'],
  { GATE: name, LEAVING: [].concat.apply([], expectedMoves.map(m => m.match(/\btests\/[A-Za-z0-9_.]+\.fss\b/g) || [])).join(' ') }, [
  ['What this batch adds to the steps', '- Step 4, testSpecData: ' + specData + '.\n- Step 7, declared to leave the list: ' + (expectedMoves.join('; ') || 'none') + '.\n- Step 8, CHECKER_DECLARED: ' + checkerDeclared(expectedChecker)
    + (expectedChecker.tests.length ? '\n- Step 5, test counts that go down on purpose. Their lines for the summary, tab-separated as they are here:\n\n' + expectedChecker.tests.join('\n') : '')],
  told && told.part && ['Only some steps run again', 'A repair changed the tree, and its judge ruled what it can reach. Run again, by gate.md, "When only some steps run again": ' + (told.part.steps.join(', ') || 'none of the steps below the build') + '.\n\nThe others stand as they ran. Each has a line for the summary, tab-separated as it is here:\n\n' + told.part.stand.map(x => ['# stands', x.step, x.gate, x.head, x.why].join('\t')).join('\n')],
  told && told.cleared.length > 0 && ['Red lines of the gate before, which its judge cleared', json(told.cleared)],
  told && told.answered.length > 0 && ['Red lines of the gate before, which a repair\'s own run answers', json(told.answered)]])
// red: the gate's red lines, { n, text }. holding: the points that hold the push and that a repair can settle.
const repairBrief = (kind, decision, red, holding) => brief('repair on the merged tree, for the ' + kind, ['main-tree.md', 'repair.md'], { KIND: kind }, [
  ['The ruling, for the ' + kind, json(decision)],
  red.length > 0 && ['The gate\'s red lines', red.map(l => l.n + '. ' + l.text).join('\n')],
  holding.length > 0 && ['Points that hold the push', 'Each is a step against a decision on record that a later commit can take back.\n\n' + json(holding.map(h => ({ id: h.id, from: h.from, point: h.s.point, evidence: h.s.evidence })))],
  strings(decision.forCurator).length > 0 && ['The judge\'s items for the curator, by id', json(numbered('judge-' + kind, decision.forCurator))],
  ['The briefings of the rungs', 'For a rung that the ruling names, and for no other, run its command and read what it prints.\n\n' + RUNGS.map(r => r.id + ':\n\n' + lookupCommand(r.checks)).join('\n\n')]])

// ---------------------------------------------------------------------------
// What each role returns.
// ---------------------------------------------------------------------------

const TEXT = (description) => description ? { type: 'string', description } : { type: 'string' }
const LIST = (description) => ({ type: 'array', items: { type: 'string' }, description })
const FLAG = (description) => ({ type: 'boolean', description })
const OF = (properties, required, description) => Object.assign({ type: 'object', properties, required: required || Object.keys(properties) }, description ? { description } : {})
const LIST_OF = (description, properties, required) => ({ type: 'array', description, items: OF(properties, required) })
const ENUM = (values, description) => Object.assign({ type: 'string', enum: values }, description ? { description } : {})

const FOR_CURATOR = LIST('each item that you leave open, by every-role.md, "What you may decide": it opens with its kind (fork, ask, settled fix or form) and gives its evidence; empty if none')
const POINTS = LIST_OF('every point to report reached; empty if none', {
  rung: TEXT('the rung\'s id'), point: TEXT(), evidence: TEXT('file:line, or the command and its line'),
  holdsPush: FLAG('true only for a step taken that cannot be undone, or that acts against a decision on record'),
  cannotBeUndone: FLAG('with holdsPush: true if no later commit can take the step back; else false') }, ['point', 'evidence', 'holdsPush', 'cannotBeUndone'])

const RUNG_FIELDS = {
  slug: TEXT(), landed: FLAG('the change is in place and its test passes, or what shows its goal does'),
  stopped: FLAG('only for a step that is not yours to take'), stopReason: TEXT('empty unless stopped'),
  filesChanged: LIST('each changed source file and new test'),
  recordedFailure: TEXT('the command and the lines of the test\'s run on the code before the change; if no program can observe the goal, "none" and what shows it'),
  recordedPass: TEXT('the command and the verdict of its last run on the change'),
  decisions: LIST('each choice among ways: the way taken, those not taken, and what decided it'),
  newRows: LIST('the placeholders of the rows that record.md adds, each with its first words'), rowsClosed: LIST('each ledger row fixed, with the test that shows it'),
  pointsReached: POINTS, forCurator: FOR_CURATOR, summary: TEXT('at most 15 lines'),
}
const RUNG_SCHEMA = OF(RUNG_FIELDS, ['slug', 'landed', 'stopped', 'filesChanged', 'recordedFailure', 'decisions', 'pointsReached', 'summary'])

const SKEPTIC_SCHEMA = OF({
  slug: TEXT(), verdict: ENUM(['approved', 'contested', 'refused']), refusalReason: TEXT('empty unless refused: the one thing that must change'),
  missing: LIST('REPORT.md or record.md, if the worker\'s head lacks it: then you did nothing else; else empty'),
  fixes: LIST_OF('every commit of yours that changes the rung', { commit: TEXT(), finding: TEXT('what was wrong, with file:line'), kind: ENUM(['correction', 'defect'], 'defect: of the change itself; correction: of a report, a row, a citation or a test'),
    settledBy: TEXT('the source that settles it; empty for a contested one'), test: TEXT('for a defect its test, failing before and passing after, or what shows the repair right'), paths: LIST('') }, ['commit', 'finding', 'kind', 'paths']),
  contested: LIST_OF('those of them that the judge has to rule on; empty if none', { commit: TEXT(), finding: TEXT(), why: ENUM(['worker-argued', 'unsettled']), workerArgument: TEXT(), skepticArgument: TEXT() }),
  failureWasRecorded: FLAG('the worker\'s transcript shows its test failing before the change and passing after it'),
  differentialsRun: LIST('your own programs: the program, what walk and the compiled run answer, old code and new'),
  findings: LIST('each finding, with what you did about it'), pointsReached: POINTS, forCurator: FOR_CURATOR,
  leftForGather: LIST('what only the merged code can show: the program, its command, the answer that shows the fault gone, and its row; empty if none'),
  headJudged: TEXT('the worker\'s head, before your first commit'), headAfter: TEXT('the head after your last commit'),
  earlierLaunch: OF({ verdict: ENUM(['approved', 'contested', 'refused']), fixes: { type: 'integer' }, contested: { type: 'integer' }, judge: ENUM(['stands', 'repair', 'drop', 'stop', 'none']), reverted: { type: 'integer' }, evidence: TEXT('the commits of its SKEPTIC.md and JUDGE.md') },
    ['verdict', 'fixes', 'contested', 'judge', 'evidence'], 'only where an earlier launch of you had committed SKEPTIC.md: what that file and JUDGE.md record of it; else leave it out'),
  summary: TEXT() }, ['slug', 'verdict', 'fixes', 'contested', 'failureWasRecorded', 'differentialsRun', 'pointsReached', 'headJudged', 'summary'])

const judgeSchema = (decisions, more) => OF(Object.assign({
  decision: ENUM(decisions), instructions: LIST('numbered steps, each with what it rests on: for the repair, or for the next batch on land; else empty'),
  ruling: TEXT('what is really the case, and what each side had right'), forCurator: FOR_CURATOR, summary: TEXT('at most 10 lines') }, more), ['decision', 'instructions', 'ruling', 'summary'])
const JUDGE_SCHEMA = judgeSchema(['stands', 'repair', 'drop', 'stop'], { rulings: LIST_OF('on contested repairs, one for each', { commit: TEXT(), ruling: ENUM(['uphold', 'revert']), revertCommit: TEXT('empty if upheld'), why: TEXT() }, ['commit', 'ruling', 'why']) })
// The steps of the gate that can stand after a repair, each by the name of its log. After a repair of code the judge says of
// each whether the repair can reach it, and only those run again (the curator, 2026-12-24: "make the judge use common sense
// and run only what changed after such repair in a gate"). The build, the comparison and the gate's last look are always made.
const GATE_STEPS = ['testFast', 'testSystem', 'testSpecData', 'atomic', 'suite-compiled', 'distance', 'from-nothing', 'count-run', 'microgpt-compiled', 'demos']
const GATE_AGAIN = { gateAgain: LIST_OF('with repair, one entry for each step of the gate (judge-tree.md, "What runs again after the repair"); a step without one runs again. Else empty', { step: ENUM(GATE_STEPS), again: FLAG('the repair can change what this step shows'), why: TEXT('what of the step the repair reaches; or why nothing, and where you saw it') }) }
const REVIEW_JUDGE_SCHEMA = judgeSchema(['repair', 'land', 'drop', 'stop'], GATE_AGAIN)
// The gate's judge may show that a red line is no fault: then the batch lands with nothing changed and nothing run again
// (the curator, 2026-12-23: "allow the judge to apply common sense reasoning"; the study, section 8.8). What is a fault is
// repaired, also after a repair (the curator, 2026-12-24: "Everything broken needs to be repaired").
const CLEARED = { cleared: LIST_OF('each red line that you have shown to be no fault, by its number; empty if none', { line: { type: 'integer' }, proof: TEXT('what shows that nothing is wrong, with where it stands') }) }
const GATE_JUDGE_SCHEMA = judgeSchema(['land', 'repair', 'drop', 'stop'], Object.assign({}, CLEARED, GATE_AGAIN))

const ROUTED = LIST_OF('one entry for each item for the curator that you placed or found placed', { id: TEXT('the item\'s id'),
  section: TEXT('where it is: the heading in PLAN.md, ' + PLAN_SECTIONS.map(x => '"' + x + '"').join(' or ') + ', or the phase whose line holds it, as "Phase 4"; or "settled by <entry>", "done in <commit>", "left for the coordinator"'), entry: TEXT('its opening words') })
const OUTSIDE = LIST('every path that git diff --name-only <headBefore> <headAfter> prints and that is not under explorations/, or that the gate reads there (main-tree.md names them); empty if none')
const GATHER_SCHEMA = OF({
  headBefore: TEXT('the hash that tmp/gather/head-before-batch-' + BATCH + ' holds'), head: TEXT('HEAD when you finish'),
  commits: LIST_OF('', { rung: TEXT(), hash: TEXT(), files: LIST('') }, ['rung', 'hash']), applyOrder: TEXT('the order of the rungs, and what decided it'),
  conflicts: LIST('each hunk that did not apply cleanly, and how it was resolved; each mend of what the merge broke, and the commit that holds it'), unresolved: FLAG('a conflict was left, and the tree is clean again'),
  built: FLAG('the merged code builds, and the library with it'), rowsNumbered: LIST('each row that you had to number for a test: its number and its placeholder; empty if none'),
  repairedUnseen: LIST('each expected failure that was red on the merged code: which rung repaired it, its ledger row, and the test as it is now; or that it stays red, and why; empty if none'),
  programsRun: LIST('each program that a skeptic left for the merged code, with what it printed; empty if none'), filesMissing: LIST('<rung>: <file>, for each report file that a branch lacks; empty if none'),
  foreignCommits: LIST('each commit after headBefore that is not yours; empty if none'), forCurator: FOR_CURATOR, summary: TEXT() }, ['headBefore', 'head', 'commits', 'conflicts', 'unresolved', 'built', 'summary'])
const RECORD_SCHEMA = OF({
  headBefore: TEXT('the gather\'s head'), headAfter: TEXT('HEAD when you finish'), pathsOutsideExplorations: OUTSIDE,
  rowsOpened: LIST('number, placeholder and rung'), rowsClosed: LIST('number, commit and test'),
  forCurator: FOR_CURATOR, pointsFiled: LIST_OF('each point to report by which a program now behaves otherwise; empty if none', { id: TEXT('<rung>.point.<n>'), text: TEXT('the point and its evidence') }),
  curatorItems: ROUTED, curatorUnrouted: LIST_OF('each item that you could not place; empty if none', { id: TEXT(), why: TEXT() }), summary: TEXT() },
  ['headBefore', 'headAfter', 'pathsOutsideExplorations', 'pointsFiled', 'curatorItems', 'curatorUnrouted', 'summary'])

const REVIEW_SCHEMA = OF({
  approved: FLAG('blockingCode is empty'), blockingCode: LIST('findings whose repair needs the code, each with file:line; empty if none'),
  routed: LIST('findings for the next batch, each with the step owed and who owes it, entered in PLAN.md as review-routed.<n>; empty if none'),
  fixed: LIST('what you mended, with the commit'), fixesChecked: LIST('one line for each skeptic\'s repair or later round that you checked'),
  headBefore: TEXT(), headAfter: TEXT(), pathsOutsideExplorations: OUTSIDE, respelled: LIST('each rewritten test line, before and after, with what the earlier form would report; empty if none'),
  pointsReached: POINTS, forCurator: FOR_CURATOR, curatorItems: ROUTED, summary: TEXT() },
  ['approved', 'blockingCode', 'routed', 'fixed', 'fixesChecked', 'respelled', 'pointsReached', 'forCurator', 'curatorItems', 'summary'])

const GATE_SCHEMA = OF({
  green: FLAG('every step ran on this code or stands by your message, and nothing is red'), failing: LIST('one entry for each red line, with the first lines of output that show the failure; empty if green'),
  stopped: FLAG('the gate could not run at all'), compileAll: TEXT(), testFast: TEXT('tests, failures, errors'), testSystem: TEXT('tests, failures, errors'), testSpecData: TEXT('the same, or not run'),
  atomicFourThread: TEXT('how many runs passed, and each line that is not PASS'), demos: TEXT('the driver\'s last line, and each demo that stopped; or why they did not run'), suiteCompiled: TEXT('step 7\'s lines'), nearTheLimit: LIST('each line SLOW of step 7: a program whose compile came near its limit; empty if none'), fromNothing: TEXT('how many class files were compared with those of a build from nothing, and each that differs'),
  classCheck: TEXT('the lines of the three parts of the class check, its CHECKED lines shortened to their numbers'),
  microgptCompiled: TEXT('the lines VERDICT and rc= of the three programs, with each one\'s wall, and the line all 3; or why the check did not end'), testedHead: TEXT('the hash that tmp/gate-batch-' + BATCH + '/started-<your GATE> holds'),
  checkerCount: TEXT('the total, the last landed one, and every line of the comparison'), distance: TEXT('the same'), summary: TEXT() }, ['green', 'failing', 'stopped', 'fromNothing', 'microgptCompiled', 'testedHead', 'summary'])

const MERGED_REPAIR_SCHEMA = OF(Object.assign({}, RUNG_FIELDS, {
  curatorItems: ROUTED, headBefore: TEXT('the hash before your first commit'), headAfter: TEXT('the hash after your last'), pathsChanged: LIST('every path that git diff --name-only <headBefore> <headAfter> prints'),
  reached: LIST('every line that tests-reached.py printed, each with its tabs; empty if you changed no test file'),
  testRuns: LIST_OF('each run that repair.md, "What runs again after you", asks of you; empty if none', { how: ENUM(['walk', 'compiled', 'step7', 'demo', 'stage']), test: TEXT('as tests-reached.py names it; a demo by its path; a stage as step 7, checker count, distance or class check'), verdict: ENUM(['pass', 'fail']), lines: TEXT('the command and its verdict') }),
  countChanges: LIST_OF('for each row of the gate\'s summary whose number of tests your commits change; empty if none', { suite: TEXT('the row, as system-0/SystemJUTest'), by: { type: 'integer' }, why: TEXT() }),
  answered: LIST_OF('each red line that a passing run of yours answers, that named a test which the ruling had you take away, or that a ledger row on a demo answers; empty if none', { line: { type: 'integer' }, test: TEXT('the test of that run, or the path of the test taken away'), row: { type: 'integer', description: 'only for a demo that nobody knows how to respell: the ledger row that names it' } }, ['line']),
  gateAgain: LIST_OF('each step of the gate that the ruling lets stand and that your commits can reach all the same; empty if none', { step: ENUM(GATE_STEPS), why: TEXT('what of it they reach') }),
  rowsOwed: LIST_OF('each ledger row that your commit fixes; empty if none', { row: { type: 'integer' }, test: TEXT('as ledger.py close --test takes it') }),
  holdsSettled: LIST_OF('one entry for each point that holds the push, if your message holds any', { id: TEXT(), settled: FLAG('the repaired tree keeps the decision again'), evidence: TEXT('the command and the lines that show it, or why not') }),
}), ['slug', 'landed', 'stopped', 'filesChanged', 'pointsReached', 'summary', 'headBefore', 'headAfter', 'pathsChanged', 'reached', 'testRuns', 'countChanges', 'answered', 'gateAgain', 'rowsOwed', 'holdsSettled'])

const COMMIT_SCHEMA = OF({
  mainHead: TEXT(), pushed: LIST('the refs that ls-remote shows at HEAD; empty if the push is held'), pushHeld: FLAG(''), cleanedUp: LIST(''),
  microgptWalk: TEXT('the lines VERDICT and rc= of the three programs, or why the check did not end'), untested: LIST('each path of code that changed after the gate\'s run and that your message does not list; empty if none'),
  candidatesRouted: LIST('each program of the kind candidate that failed in step 7, with its reason and its ledger row; empty if none'),
  skillTouched: LIST('what git diff --name-only <the batch\'s first commit> HEAD -- .claude/ prints; empty if nothing'), summary: TEXT() }, ['mainHead', 'pushed', 'pushHeld', 'microgptWalk', 'untested', 'candidatesRouted', 'skillTouched', 'summary'])

// ---------------------------------------------------------------------------
// The items for the curator. The gather places the rungs' items, the review its own and any that the gather missed, a
// repair its judge's. Nothing waits for them: one that is placed nowhere is logged and returned for the coordinator.
// ---------------------------------------------------------------------------

function strings(x) { return Array.isArray(x) ? x.filter(t => typeof t === 'string' && t.trim()) : (typeof x === 'string' && x.trim() ? [x] : []) }
function numbered(prefix, list) { return strings(list).map((text, i) => ({ id: prefix + '.' + (i + 1), text })) }
const curatorItemsOf = (r) => [].concat(
  numbered(r.rung + '.worker', r.worker && r.worker.forCurator),
  numbered(r.rung + '.skeptic', r.verdict && r.verdict.forCurator),
  numbered(r.rung + '.judge-stop', r.stopJudge && r.stopJudge.forCurator),
  (r.judge && r.judge !== r.stopJudge) ? numbered(r.rung + '.judge', r.judge.forCurator) : [])
const inPlanSection = (x) => typeof x === 'string' && (PLAN_SECTIONS.some(sec => x.toLowerCase().indexOf(sec.toLowerCase().replace(/^pavol's /, '')) >= 0) || /\bphase [0-9]/i.test(x) || /^\s*((settled by|done in) \S|left for the coordinator)/i.test(x))
const routedIds = (results) => new Set([].concat.apply([], results.filter(Boolean).map(x => Array.isArray(x.curatorItems) ? x.curatorItems : []))
  .filter(e => e && typeof e.id === 'string' && inPlanSection(e.section)).map(e => e.id))

// What runs again after a repair on the merged tree: only what it can change (the curator, 2026-12-23: "If one test
// broke, it just repairs that part"; reviews/workflow-redesign-2026-12-23/REPORT.md, section 8.8). A repair of test files
// alone runs these tests and the tests that import one of them, itself, and no suite; one of a stage's own tools runs that
// stage. For anything else that the gate reads, a gate builds the tree again and runs the steps that the judge did not let
// stand (gateAgain), those that the repair names besides, and those that a run missing or failed here asks for. Where the
// judge named none, or somebody else changed the code too, the whole gate runs.
const AFTER_REPAIR = TOOLS + '/after-repair'   // tests-reached.py, step7-again.py
const repoPath = (p) => p.trim().replace(/^\.\//, '')
const TEST_FILE = /^ProjectFortress\/([A-Za-z_]+_tests|tests|test_library)\/[^/]+\.(fss|fsi|test)$/
const RUN_STEP = { walk: 'testSystem', compiled: 'testFast', step7: 'suite-compiled', demo: 'demos' }     // the step whose verdict on a test a repair's own run replaces
const STAGE_STEP = { 'step 7': 'suite-compiled', 'checker count': 'count-run', distance: 'distance' }
const ROW_STEP = (row) => /^fast-/.test(row) ? 'testFast' : /^system/.test(row) ? 'testSystem' : /^specdata/.test(row) ? 'testSpecData' : ''
const STAGE_TOOLS = {
  'step 7': [TOOLS + '/suite-compiled/', 'explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh', 'explorations/experiment/env.sh'],
  'checker count': [TOOLS + '/checker-count/'],
  distance: [TOOLS + '/distance/'],
  'class check': [TOOLS + '/link-check/', TOOLS + '/class-check.py'],
}
// Everything else that a step of the gate reads: the build, the two suites, the examples of the specification, its functions,
// step 7's list, and the three programs of microGPT with what they stand on (tools/mg-compiled.sh). A demo is read by no step of it but the one that runs the demos.
const GATE_READS = /^((ProjectFortress|Library|SpecData|bin)\/|(build\.xml|default_repository\/configuration|explorations\/coordinator\/tools\/(gate-functions\.sh|gate-beside\.sh|atomic-runs\.sh|library-build\.sh|library-same\.py|mg-compiled\.sh)|explorations\/compile-ladder\/rung-flat-tower\/machine\.sh|explorations\/compile-ladder\/gate\/suite-compiled\.tsv)$|explorations\/(run-c|run-c4|run-c5|apl)\/.*(?<!\.md)$)/
function kindOf(path) {
  if (TEST_FILE.test(path)) return 'test'
  if (path.startsWith('ProjectFortress/demos/')) return 'demo'
  const stage = Object.keys(STAGE_TOOLS).find(k => STAGE_TOOLS[k].some(t => t.endsWith('/') ? path.startsWith(t) : path === t))
  return stage || (GATE_READS.test(path) ? 'code' : '')
}
const outside = (paths) => strings(paths).map(repoPath).filter(p => !p.startsWith('explorations/') && !p.startsWith('.claude/'))
// The lines that make a gate red, numbered, so that a repair's result can name each by its number.
function redOf(gate) {
  if (!gate || gate.stopped || gate.green) return []
  const lines = strings(gate.failing).concat(strings(gate.countsDown))
  return (lines.length ? lines : ['the gate said that it is red and named no line: ' + (gate.summary || '')]).map((text, i) => ({ n: i + 1, text }))
}
const passingRuns = (repair) => (repair && Array.isArray(repair.testRuns) ? repair.testRuns : []).filter(r => r && r.verdict === 'pass')
// A line is answered by a passing run, by a test that the ruling took away, or, for a demo that nobody knows how to respell, by
// the ledger row that names it (P-79).
const takenAway = (repair) => strings(repair && repair.reached).map(l => l.split('\t')).filter(l => l[0] === 'FILE' && l[2] === 'deleted').map(l => l[1])
const answeredBy = (repair, line) => (repair && Array.isArray(repair.answered) ? repair.answered : []).some(a => a && a.line === line.n
  && ((Number.isInteger(a.row) && /\bdemos?\b/i.test(line.text)) || passingRuns(repair).map(r => String(r.test).trim()).concat(takenAway(repair)).includes(String(a.test).trim())))

// others: the paths that someone else changed since the gate's run, which no run of the repair can answer for. red: the
// lines that this repair has to answer. decision: the ruling that ordered it. It returns whole, or the steps that run again
// and those that stand, or neither where no gate has to run.
function runsAgain(repair, others, red, decision) {
  const whole = (why) => ({ whole: true, why })
  if (!repair) return whole('the repair returned nothing')
  if (!Array.isArray(repair.pathsChanged)) return whole('the repair did not say which paths it changed')
  const reached = strings(repair.reached).map(l => l.split('\t').map(x => x.trim()))
  const named = (word) => reached.filter(l => l[0] === word).map(l => l[1])     // tests-reached.py: FILE, NOT-A-TEST and NO-RUN name a changed path, each other word a run
  const changed = strings(repair.pathsChanged).concat(named('NOT-A-TEST'), strings(others)).map(repoPath).filter((p, i, a) => a.indexOf(p) === i)
  const of = (kind) => changed.filter(p => kindOf(p) === kind)
  const whys = [], asked = new Set()      // why a gate has to run, and the steps that a run missing or failed here asks for
  const because = (why, steps) => { whys.push(why); (steps || []).forEach(k => asked.add(k)) }
  if (of('code').length) because('it changed what the gate reads and is no test file: ' + of('code').join(', '))
  const failed = (Array.isArray(repair.testRuns) ? repair.testRuns : []).filter(r => !r || r.verdict !== 'pass')
  if (failed.length) because('a run of the repair did not pass: ' + failed.map(r => r && r.test).join(', '), failed.map(stepOfRun))
  const passed = (how, test) => passingRuns(repair).some(r => r.how === how && repoPath(String(r.test)) === test)
  const unseen = of('test').filter(p => !named('FILE').includes(p)).concat(named('NO-RUN'))
  if (unseen.length) because('no answer of tests-reached.py on ' + unseen.join(', '), ['testFast', 'testSystem', 'suite-compiled'])
  const owed = reached.filter(l => !['FILE', 'NOT-A-TEST', 'NO-RUN'].includes(l[0]) && !passed(l[0], l[1])).concat(of('demo').filter(p => !passed('demo', p)).map(p => ['demo', p]))
  if (owed.length) because('no passing run for ' + owed.map(l => l.join(' ')).join('; '), owed.map(l => RUN_STEP[l[0]]))
  const stages = Object.keys(STAGE_TOOLS).filter(k => of(k).length), stale = stages.filter(k => !passed('stage', k))
  if (stale.length) because('it changed the tools of ' + stale.join(' and ') + ' and returned no passing run of ' + (stale.length > 1 ? 'them' : 'it'), stale.map(k => STAGE_STEP[k]))
  const open = (red || []).filter(l => !answeredBy(repair, l))
  if (open.length && !of('code').length) because('no passing run answers ' + open.map(l => l.text).join('; '))
  const runs = passingRuns(repair), paths = changed.filter(p => !p.startsWith('explorations/') || kindOf(p))
  if (!whys.length) return { whole: false, runs, paths,
    why: (of('test').length ? 'test files' : stages.length ? 'the tools of ' + stages.join(' and ') : outside(changed).length ? 'only what no step of the gate reads' : 'records alone') + (runs.length ? ', and its own ' + runs.length + ' run(s) of what that reaches pass' : '') }
  const why = whys.join('; ')
  if (strings(others).map(repoPath).filter(kindOf).length || asked.has(undefined)) return whole(why)
  const ruled = (decision && Array.isArray(decision.gateAgain) ? decision.gateAgain : []).filter(Boolean)
  const besides = (Array.isArray(repair.gateAgain) ? repair.gateAgain : []).filter(Boolean).map(x => x.step)
  const stand = GATE_STEPS.filter(k => !asked.has(k) && !besides.includes(k) && ruled.some(x => x.step === k) && ruled.filter(x => x.step === k).every(x => x.again === false && strings(x.why).length))
    .map(step => ({ step, why: ruled.find(x => x.step === step).why.replace(/\s+/g, ' ').trim() }))
  if (!stand.length || (stand.length === GATE_STEPS.length && open.length)) return whole(why)
  return { whole: false, steps: GATE_STEPS.filter(k => !stand.some(x => x.step === k)), stand, runs, paths, why }
}
function stepOfRun(r) { return r ? (r.how === 'stage' ? STAGE_STEP[r.test] : RUN_STEP[r.how]) : undefined }

// The push is held only by a step taken that cannot be undone, or that still acts against a
// decision on record after the repairs (POSITIONS.md, "Reversible stops do not hold a batch."; the
// curator's comment of 2026-10-06: points to report, not stops; and of 2026-11-07, on climb batch
// 27's demo that its repair made run again: "When it was fixed, then it should land."). The points
// are read from each landed rung's last worker and its skeptic, the review, and the repairs on the
// merged tree; an entry that is not an object with a boolean holdsPush holds too. Each repair on the
// merged tree, in order, is given the points that still hold and can be undone (cannotBeUndone
// false), each by its id, and returns in holdsSettled whether it settled each, with the evidence: a
// point a landed repair settled with evidence no longer holds. One that cannot be undone, or is not
// marked false, is never dropped.
const holds = (s) => !(s && typeof s === 'object' && typeof s.holdsPush === 'boolean') || s.holdsPush
const undoable = (s) => !!(s && typeof s === 'object' && s.cannotBeUndone === false)
function holdState(landed, review, repairs) {
  const points = []
  const add = (fromOf, list) => [].concat(list === undefined || list === null ? [] : list).filter(holds)
    .forEach(s => points.push({ id: 'hold.' + (points.length + 1), from: fromOf(s), s }))
  landed.forEach(r => add(() => r.rung, [].concat((r.worker && r.worker.pointsReached) || [], (r.verdict && r.verdict.pointsReached) || [])))
  if (review) add(s => (s && s.rung) || 'review', review.pointsReached)
  for (const k of Object.keys(repairs || {})) {
    const rp = repairs[k]
    if (!rp) continue
    const given = points.filter(h => !h.settledBy && undoable(h.s))
    if (rp.landed === true && rp.stopped !== true && Array.isArray(rp.holdsSettled)) for (const a of rp.holdsSettled) {
      const h = a && a.settled === true && typeof a.evidence === 'string' && a.evidence.trim() && given.find(g => g.id === String(a.id).trim())
      if (h) { h.settledBy = k; h.settledEvidence = a.evidence.trim() }
    }
    add(() => k, rp.pointsReached)
  }
  return points
}
const holdLine = (h) => h.from + ': ' + ((h.s && h.s.point) || String(h.s)) + ((h.s && h.s.evidence) ? ' (' + h.s.evidence + ')' : '')
// The points a repair on the merged tree is given: those that hold before it and can be undone.
const settleable = (landed, review, repairs) => holdState(landed, review, repairs).filter(h => !h.settledBy && undoable(h.s))
function pushHeldBy(landed, review, repairs) {
  return holdState(landed, review, repairs).filter(h => !h.settledBy).map(holdLine)
}
const holdsSettledBy = (landed, review, repairs) => holdState(landed, review, repairs).filter(h => h.settledBy)
  .map(h => holdLine(h) + ', settled by ' + h.settledBy + ': ' + h.settledEvidence)

// ---------------------------------------------------------------------------
// The landing.
// ---------------------------------------------------------------------------

const isHash = (h) => typeof h === 'string' && /^[0-9a-f]{7,40}$/.test(h.trim())
// The first commit before the batch's own: the HEAD that the gather started from; the base only where it returned no hash.
const batchFrom = (gather) => (gather && isHash(gather.headBefore)) ? gather.headBefore.trim() : BASE
// repairs: each repair on the merged tree by what sent it, in their order: review, gate, gate2 and so on.
// The closes that a landed repair on the merged tree owes: ledger.py close takes a commit that is already in HEAD, so a
// repair cannot close in its own commit.
const closesOwedOf = (repairs) => [].concat.apply([], Object.keys(repairs).map(k => {
  const r = repairs[k]
  if (!r || r.landed !== true || r.stopped === true || !Array.isArray(r.rowsOwed)) return []
  const commit = isHash(r.headAfter) ? r.headAfter.trim() : '"$(git log -1 --format=%h -- ' + BATCH_DIR + '/REPAIR-' + k + '.md)"'
  return r.rowsOwed.filter(o => o && Number.isInteger(o.row) && o.row > 0 && typeof o.test === 'string' && o.test.trim() && !/["\x60$\\\n]/.test(o.test))
    .map(o => 'python3 ' + LEDGER + ' close ' + o.row + ' --commit ' + commit + ' --test "' + o.test.trim() + '"')
}))
// The specification's PDFs that a stage kept, newest first, each with the commit whose text it shows.
const keptPdfs = (record, repairs) => Object.keys(repairs).reverse().filter(k => repairs[k] && repairs[k].landed === true && repairs[k].stopped !== true && isHash(repairs[k].headAfter))
  .map(k => 'tmp/repair-' + k + '/fortress-batch-' + BATCH + '.pdf, on the text of ' + repairs[k].headAfter.trim())
  .concat(record && isHash(record.headAfter) ? ['tmp/gather/fortress-batch-' + BATCH + '.pdf, on the text of ' + record.headAfter.trim()] : [])
// after: what was done after the gate's run and stands beside its tables, { kind, commits, paths, runs, countChanges } each.
// cleared: the red lines that the gate's judge has shown to be no fault, { line, proof } each.
function landingBrief(gather, record, gate, heldBy, after, repairs, cleared) {
  const owed = closesOwedOf(repairs)
  return brief('the landing', ['main-tree.md', 'landing.md'], { FROM: batchFrom(gather), TESTED: isHash(gate.testedHead) ? gate.testedHead.trim() : gather.head }, [
    ['The push', heldBy.length ? 'The push is HELD: do not push. Only the curator lifts these:\n\n' + heldBy.map(h => '- ' + h).join('\n') : 'The push is not held.'],
    ['After the gate\'s run', after.length ? 'Each of these came after the gate\'s run, or after the last run of the step that it belongs to, and nothing of the gate ran again for it: the gate reads nothing of it, or its own runs passed. The tables stand.\n\n' + json(after) : 'Nothing: the gate ran on the tree as it stands.'],
    cleared.length > 0 && ['The gate\'s red lines, cleared by its judge', 'The gate was red on these, and its judge has shown that nothing is wrong. Land the batch.\n\n' + json(cleared)],
    owed.length > 0 && ['Rows that a repair fixed', 'After your first commit:\n\n' + owed.map(c => '    ' + c).join('\n')],
    ['Builds of the specification, newest first', keptPdfs(record, repairs).map(t => '- ' + t).join('\n') || 'None.'],
    ['What the gather returned', json(gather)], ['What the gate returned', json(gate)]])
}

// ---------------------------------------------------------------------------
// An agent that comes back with nothing, and the retry (climb-batch-workflow.md, "An agent that comes back with nothing").
//
// agent() returns null for an agent that the harness marked failed, even after it delivered its result, and throws on a
// malformed call, a spent budget or an abort. callAgent is the one door to agent(). It takes null and an error alike and
// runs the role again, up to two more times, under a label ending in ":attempt<n>", told that an earlier attempt may have
// left work (every-role.md, "If you start on work that is already there"). A usage limit, or a role whose nothing would
// be read as a decision (needed), stops the run and decides nothing: resumeFromRunId with the same script and args then
// runs that role again.
// ---------------------------------------------------------------------------

const ATTEMPTS = 3
const LIMIT_ERROR = /usage limit|rate limit|rate_limit|ratelimit|weekly limit|daily limit|hit your .{0,30}limit|limit reached|reached your .{0,30}limit|too many requests|\b429\b/i
let runStop = null
let runStopNext = null   // how to go on, where a resume would not run the stopped role again

function stopRun(why, next) {
  if (!runStop) {
    runStop = why
    runStopNext = next || 'Resume it with resumeFromRunId, the same script and the same args, once the cause is gone: the agents that finished come back from the journal, and the role that stopped it runs again.'
    log('The run stops here, nothing decided: ' + why + '. No agent starts after this. ' + runStopNext)
  }
  return new Error('Run stopped, nothing decided: ' + runStop + '. ' + runStopNext)
}

const retryHead = (role, attempt, cause) => [
'You are attempt ' + attempt + ' of ' + ATTEMPTS + ' at the role ' + role + '. The one before ' + (cause || 'ended without returning a result, and may have done none of the work, a part of it or all') + '. So begin by every-role.md, "If you start on work that is already there", and return the result that your role asks for. What follows is the message that the first attempt got.',
'',
'',
].join('\n')

// The programs that the system killed since the run began, because the memory was full. The kernel counts them from the
// start of the machine, so an agent returns that count with the time of the start (every-role.md), and the disk check gives
// the first one. A system that counts none, as macOS, gives an empty answer, and then nothing is said. The count goes into
// the log and the run's result, and is taken out of the agent's, which stands in later messages.
const withKilled = (opts) => opts.label === 'disk' ? opts : Object.assign({}, opts, { schema: Object.assign({}, opts.schema, {
  properties: Object.assign({}, opts.schema.properties, { killed: TEXT('what the command at the end of every-role.md, "How you work", prints; empty if nothing') }) }) })
const killsSeen = { boots: [], total: 0, stages: [] }   // boots: { boot, from, most } for each start of the machine
function readKilled(role, result) {
  const text = role === 'disk' ? String(result.dfOutput || '').split('\n').filter(l => /^killed /.test(l)).join(' ') : String(result.killed || '')
  if (role !== 'disk') delete result.killed
  const m = /\b(\d{9,11})\s+(\d+)\s*$/.exec(text.trim())
  if (!m) return
  const boot = Number(m[1]), count = Number(m[2])
  const seen = killsSeen.boots.find(b => Math.abs(b.boot - boot) < 60)
  if (role === 'disk') killsSeen.boots.push({ boot, from: count, most: count })
  else if (seen) seen.most = Math.max(seen.most, count)
  else if (killsSeen.boots.length && boot > killsSeen.boots[0].boot) killsSeen.boots.push({ boot, from: 0, most: count })
  const total = killsSeen.boots.reduce((n, b) => n + b.most - b.from, 0)
  if (total <= killsSeen.total) return
  killsSeen.stages.push({ seenAtTheEndOf: role, killedSinceTheRunBegan: total })
  killsSeen.total = total
  log('The system has killed ' + total + ' program(s) since the run began, most likely because the memory was full; seen at the end of ' + role)
}

const attemptsOf = {}   // the attempts that each role has used, by its label, so that a worker run again for its files goes on from them
// from: { attempt, cause }, the attempt to start at and what the attempt before it did.
async function callAgent(prompt, opts, needed, from) {
  opts = withKilled(opts)
  if (FABLE_WEEK && !opts.effort) opts = Object.assign({}, opts, { effort: 'medium' })
  const role = opts.label
  const first = (from && from.attempt) || 1
  for (let attempt = first; attempt <= ATTEMPTS; attempt++) {
    if (runStop) throw stopRun()
    const retry = attempt > 1
    let result = null
    let why = 'no result (null: the agent died, was blocked, or was skipped)'
    try {
      result = await agent(retry ? retryHead(role, attempt, attempt === first && from ? from.cause : null) + prompt : prompt,
                           retry ? Object.assign({}, opts, { label: role + ':attempt' + attempt }) : opts)
    } catch (e) {
      const msg = String((e && e.message) || e).slice(0, 300)
      if (LIMIT_ERROR.test(msg)) throw stopRun(role + ', attempt ' + attempt + ' of ' + ATTEMPTS + ', failed on a usage or rate limit (' + msg + '), and is not run again now')
      result = null
      why = 'an error thrown by agent(): ' + msg
    }
    if (result !== null && result !== undefined) {
      attemptsOf[role] = attempt
      if (retry) log(role + ': attempt ' + attempt + ' of ' + ATTEMPTS + ' returned its result')
      if (typeof result === 'object' && !Array.isArray(result)) { result = Object.assign({}, result) ; readKilled(role, result) }
      return result
    }
    log(role + ': attempt ' + attempt + ' of ' + ATTEMPTS + ' ended with ' + why
        + (attempt < ATTEMPTS ? '; running the role again as attempt ' + (attempt + 1) + ', told to take over what this one left'
          : needed ? '; no attempt left' : '; no attempt left, so the script takes its path for a dead agent'))
  }
  if (needed) throw stopRun(role + ' returned nothing after ' + ATTEMPTS + ' attempts, and its nothing is read as no decision')
  return null
}

// ---------------------------------------------------------------------------
// The disk before the scatter. The script cannot run a command, so one agent reads df -P and returns its output. Under the
// floor the run stops before any rung starts. Then a new launch, not a resume, which returns this reading again. This message
// never changes, since every later call hangs on it ("A resume", above): before a resume the coordinator reads the disk (the
// manual, "A resume"), and the gather and the gate read it at their start. The same agent says whether the base build holds the
// compiled one library, and how many programs the system has killed so far.
// ---------------------------------------------------------------------------

const DISK_PATH = '/home/user'
const DISK_COMMAND = 'df -P ' + DISK_PATH
const NO_LIBRARY = 'the base build holds no compiled one library'
const DISK_SCHEMA = OF({ dfOutput: TEXT('everything the commands printed, word for word') })
const diskPrompt = () => 'You are the disk check of climb batch ' + BATCH + ' of the Fortress revival, which runs before any rung starts.'
  + ' Run these three lines in one call, and nothing else: no skill, no file, no other command.\n\n    ' + DISK_COMMAND
  + '\n    [ -f ' + shellWord(BASE_BUILD) + '/default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar ] || echo "' + NO_LIBRARY + '"'
  + '\n    echo killed $(cat /proc/stat /proc/vmstat 2>/dev/null | sed -n \'s/^btime //p; s/^oom_kill //p\')'
  + '\n\nReturn in dfOutput everything they printed, word for word. Delete nothing and free nothing: the script reads the figures and decides.'
// The Available column, in 1024-blocks, of the line of df -P's output for the mount; null if there is no such line.
function dfAvailableKB(out) {
  for (const l of String(out || '').split('\n')) {
    const m = /^\S+\s+(\d+)\s+(\d+)\s+(\d+)\s+\d+%\s+(\/\S*)\s*$/.exec(l.trim())
    if (m) return { kb: Number(m[3]), line: l.trim() }
  }
  return null
}

// The earlier launch's checking that a skeptic returns where it took over that launch's SKEPTIC.md, or null.
function earlierLaunch(verdict) {
  const e = verdict && verdict.earlierLaunch
  if (!e || typeof e !== 'object' || ['approved', 'contested', 'refused'].indexOf(e.verdict) < 0) return null
  const n = (x) => (typeof x === 'number' && x >= 0) ? Math.floor(x) : 0
  return { verdict: e.verdict, fixes: n(e.fixes), contested: n(e.contested),
    judge: ['stands', 'repair', 'drop', 'stop'].indexOf(e.judge) >= 0 ? e.judge : 'none', reverted: n(e.reverted), evidence: String(e.evidence || 'no evidence given') }
}

// ---------------------------------------------------------------------------
// The run.
// ---------------------------------------------------------------------------

{
  const floorG = DISK_FLOOR_G.perRung * RUNGS.length + DISK_FLOOR_G.mainTree
  const floorText = floorG + ' G (' + DISK_FLOOR_G.perRung + ' G for each of the ' + RUNGS.length + ' rungs and ' + DISK_FLOOR_G.mainTree + ' G for the main tree)'
  const disk = await callAgent(diskPrompt(), { label: 'disk', phase: 'Disk', schema: DISK_SCHEMA, model: OPUS, effort: 'low' })
  const read = dfAvailableKB(disk && disk.dfOutput)
  const relaunch = ' No rung has started. Free disk by the cloud-container skill\'s machine.md, "The disk allowance", then launch the batch again with the same args: a new launch, not resumeFromRunId, which would return this reading from the journal.'
  if (!read) throw new Error('Run stopped before the scatter: the disk check of ' + DISK_PATH + ' returned no line of ' + DISK_COMMAND + ' to read (' + JSON.stringify(String((disk && disk.dfOutput) || 'nothing').slice(0, 200)) + '), and the run needs ' + floorText + ' free.' + relaunch)
  const freeG = Math.round(read.kb / 1048576 * 10) / 10
  if (read.kb < floorG * 1048576) throw new Error('Run stopped before the scatter: ' + DISK_PATH + ' has ' + freeG + ' G free, under the floor of ' + floorText + '; ' + DISK_COMMAND + ' printed "' + read.line + '".' + relaunch)
  log('The disk: ' + DISK_PATH + ' has ' + freeG + ' G free, at or above the floor of ' + floorText + ' ("' + read.line + '")')
  if (String(disk.dfOutput).indexOf(NO_LIBRARY) >= 0) log('The base build holds no compiled one library, so each worker that needs it compiles it on code that nobody changed, about four minutes each time. tools/library-build.sh in the base build makes it.')
}

log('Climb batch ' + BATCH + ': ' + RUNGS.length + ' rungs (' + RUNGS.map(r => r.id).join(', ') + '), ' + LANES + ' agents at a time, the workers in the order '
    + SCATTER.map(r => r.id).join(', ') + '; each rung checked by a skeptic that fixes what it finds; then gather, the gate with the record and the review beside it, landing. Base ' + BASE + '.')

// A rung worker's call: the first pass, or the continuation after a stop that a judge ruled none. A worker whose branch
// lacks its files runs the same call again.
const workerCall = (rung, stopJudge) => ({ prompt: rungBrief(rung, stopJudge ? { kind: 'stop', decision: stopJudge } : null),
  opts: { label: (stopJudge ? 'resume:' : 'rung:') + rung.id, phase: 'Rung', schema: RUNG_SCHEMA, model: OPUS } })

// A worker's REPORT.md and record.md are on its branch or nowhere. A branch that lacks either is a fault of the rung: its
// skeptic finds it first and returns at once, the worker runs again as its next attempt, told what is missing, and a
// skeptic after it. After ATTEMPTS attempts the run stops. A resume would return the skeptic's finding from the journal
// and stop again, so the stop names a new launch.
const rungFilesMissing = (verdict) => strings(verdict && verdict.missing)
const filesCause = (rung, missing) => 'returned its result, but its branch lacked ' + missing.join(' and ') + ' at its head, as its skeptic found, and no stage writes them for it. Write each file that is missing in explorations/compile-ladder/' + rung.slug + '/, from the branch, tmp/' + rung.slug + '/ and the earlier transcript, and commit and push it'
const FILES_NEXT = 'Launch the batch again with the same args once the cause is gone: a new launch, not resumeFromRunId, which would return the skeptic\'s finding from the journal and stop here again; its rung workers and skeptics take over the branches this launch pushed.'

// The lanes. The Workflow tool starts up to eight agents of a run at once, more than this machine's memory carries. So the
// script sets the number itself, LANES. Each lane holds one agent's work at a time: a rung's worker, and later its skeptic
// with its judge and repair. A freed lane goes to the next one waiting, in the order asked. Every worker asks at the start
// and each skeptic only when its worker returns, so the workers run in the scatter's order before any skeptic, and a
// resume replays them in that order.
let lanesFree = LANES
const laneQueue = []
const inLane = async (work) => {
  if (lanesFree > 0) lanesFree--
  else await new Promise(resolve => laneQueue.push(resolve))
  try { return await work() } finally { const next = laneQueue.shift(); if (next) next(); else lanesFree++ }
}

// args.holdSkeptics: the run ends once every rung's worker has returned. A resume without it replays the workers and goes on.
const HOLD_SKEPTICS = !!(args && args.holdSkeptics)

const results = await pipeline(
  SCATTER,

  // Stage 1: the rung worker, in a lane.
  (rung) => inLane(() => { const w = workerCall(rung); return callAgent(w.prompt, w.opts, true) }),

  // Stage 2: the skeptic, which mends what it finds; a judge only on a contested repair, a refusal or a worker's stop; one
  // repair round only on the judge's word, and no second skeptic after it.
  async (worker, rung) => {
    if (HOLD_SKEPTICS) return { rung: rung.id, slug: rung.slug, branch: rung.branch, state: 'held', worker }
    return inLane(async () => {
    let stopJudge = null
    let call = workerCall(rung)
    const out = (state, extra) => Object.assign({ rung: rung.id, slug: rung.slug, branch: rung.branch, state, stopJudge }, extra)
    if (!worker) return out('worker-died', { worker: null, verdict: null })

    if (worker.stopped) {
      log(rung.id + ' stopped: ' + (worker.stopReason || '(no reason given)') + '; the judge rules whether it is a step that cannot be undone')
      stopJudge = await callAgent(judgeRungBrief('stop', rung, worker, null), Object.assign({ label: 'judge:' + rung.id + ':stop', phase: 'Judge', schema: JUDGE_SCHEMA }, judgeTier(null)), true)
      if (stopJudge.decision !== 'repair') return out('stopped', { worker, verdict: null, judge: stopJudge })
      call = workerCall(rung, stopJudge)
      const resumed = await callAgent(call.prompt, call.opts, true)
      if (resumed.stopped || !resumed.landed) return out('stopped', { worker: resumed, verdict: null, judge: stopJudge })
      worker = resumed
    }

    let verdict = await callAgent(skepticBrief(rung, worker), { label: 'skeptic:' + rung.id, phase: 'Skeptic', schema: SKEPTIC_SCHEMA, model: OPUS }, true)
    for (let missing = rungFilesMissing(verdict); missing.length; missing = rungFilesMissing(verdict)) {
      const role = call.opts.label
      const next = (attemptsOf[role] || 1) + 1
      const what = missing.join(' and ') + ' missing from its branch at the worker\'s head' + (isHash(verdict.headJudged) ? ', ' + verdict.headJudged.trim() : '')
      if (next > ATTEMPTS) throw stopRun(role + ' left ' + what + ', after ' + ATTEMPTS + ' attempts, as its skeptic found: a fault of the rung, read as a rung worker that returned nothing', FILES_NEXT)
      log(rung.id + ': its skeptic found ' + what + ': a fault of the rung, read as a worker that returned nothing; ' + role + ' runs again as attempt ' + next + ' of ' + ATTEMPTS + ', and a skeptic after it')
      worker = await callAgent(call.prompt, call.opts, true, { attempt: next, cause: filesCause(rung, missing) })
      verdict = await callAgent(skepticBrief(rung, worker), { label: 'skeptic:' + rung.id + ':attempt' + next, phase: 'Skeptic', schema: SKEPTIC_SCHEMA, model: OPUS }, true)
    }
    const fixes = Array.isArray(verdict.fixes) ? verdict.fixes.length : 0
    const early = earlierLaunch(verdict)
    if (early) log(rung.id + ': its skeptic took over an earlier launch whose skeptic ' + early.verdict + ' it with ' + early.fixes + ' fix(es), ' + early.contested + ' contested, '
      + (early.judge === 'none' ? 'and no judge ruled' : 'and whose judge ruled ' + early.judge + (early.reverted ? ', ' + early.reverted + ' reverted' : '')) + ' (' + early.evidence + ')')
    if (verdict.verdict === 'approved') {
      if (fixes) log(rung.id + ': its skeptic approved it with ' + fixes + ' fix(es) of its own, none contested; no judge runs')
      return out('approved', { worker, verdict })
    }

    const kind = verdict.verdict === 'contested' ? 'contested' : 'refusal'
    log(rung.id + ': ' + (kind === 'contested'
      ? 'its skeptic marked ' + (verdict.contested || []).length + ' of its ' + fixes + ' fix(es) contested; the judge rules on those alone'
      : 'its skeptic refused it (' + (verdict.refusalReason || 'no reason returned') + '); the judge rules'))
    const decision = await callAgent(judgeRungBrief(kind, rung, worker, verdict), Object.assign({ label: 'judge:' + rung.id, phase: 'Judge', schema: JUDGE_SCHEMA }, judgeTier(stopJudge)), true)
    if (decision.decision === 'stands') return out('approved-after-ruling', { worker, verdict, judge: decision })
    if (decision.decision !== 'repair') return out(decision.decision === 'stop' ? 'stopped' : 'dropped', { worker, verdict, judge: decision })

    const repaired = await callAgent(rungBrief(rung, { kind, decision }), { label: 'repair:' + rung.id, phase: 'Rung', schema: RUNG_SCHEMA, model: OPUS }, true)
    return out((repaired.landed && !repaired.stopped) ? 'approved-after-repair' : 'dropped', { worker: repaired, verdict, judge: decision, repaired: true })
    })
  },
)

// A run stopped inside the scatter has a rung whose stage threw: nothing is read from it, so no
// rung is marked dropped, withheld or not landed, and the gather does not start.
if (runStop) throw stopRun()

if (HOLD_SKEPTICS) {
  const held = results.filter(Boolean)
  log('Held before the skeptics (args.holdSkeptics): ' + held.map(r => r.rung + (r.worker && r.worker.stopped ? ' (stopped)' : r.worker && r.worker.landed ? ' (landed)' : '')).join(', ') + '. Resume without holdSkeptics to run the skeptics and the rest.')
  return { held: true, batch: BATCH, rungs: held.map(r => ({ rung: r.rung, branch: r.branch, landed: !!(r.worker && r.worker.landed), stopped: !!(r.worker && r.worker.stopped) })) }
}

const byId = {}
for (const r of results.filter(Boolean)) byId[r.rung] = r

// landsOnlyWith: a rung whose manifest entry names rungs it lands only with is withheld when any
// of them was not approved, repeated until nothing moves.
const isApproved = (r) => r.state === 'approved' || r.state === 'approved-after-ruling' || r.state === 'approved-after-repair'
function applyLandsOnlyWith(rungs, manifest) {
  const needs = {}
  for (const m of manifest) needs[m.id] = m.landsOnlyWith || []
  let out = rungs
  for (;;) {
    const stateOf = {}
    for (const r of out) stateOf[r.rung] = r.state
    let moved = false
    out = out.map(r => {
      const missing = isApproved(r) ? (needs[r.rung] || []).filter(id => !isApproved({ state: stateOf[id] })) : []
      if (!missing.length) return r
      moved = true
      return Object.assign({}, r, { state: 'withheld', approvedAs: r.state,
        withheldReason: r.rung + ' lands only with ' + needs[r.rung].join(', ') + ' (landsOnlyWith in the manifest), and '
          + missing.map(id => id + (stateOf[id] ? ' is ' + stateOf[id] : ' did not report')).join(', ') + ': not applied, its findings folded' })
    })
    if (!moved) return out
  }
}

for (const id of MENDED) if (byId[id] && !isApproved(byId[id]))
  byId[id] = Object.assign({}, byId[id], { state: 'approved-after-repair', mendedByHand: 'it was ' + byId[id].state + ' in this run, and was mended on its branch before the run went on' })
const rungs = applyLandsOnlyWith(RUNGS.map(r => byId[r.id]).filter(Boolean), RUNGS)
const approved = rungs.filter(isApproved)
const notLanded = rungs.filter(r => !isApproved(r))
const withheld = rungs.filter(r => r.state === 'withheld')
if (withheld.length) log('Withheld by landsOnlyWith: ' + withheld.map(r => r.withheldReason).join('; '))
const approvedEntries = RUNGS.filter(m => approved.some(a => a.rung === m.id))
const expectedMoves = [].concat.apply([], approvedEntries.map(m => (m.expectedMoves || []).map(x => m.id + ': ' + x)))
const expectedChecker = {
  counts: approvedEntries.filter(m => m.expectedCheckerCount !== undefined).map(m => m.id + ': ' + m.expectedCheckerCount),
  crashes: approvedEntries.filter(m => m.expectedCheckerCrash !== undefined).map(m => m.id + ': ' + m.expectedCheckerCrash),
  tests: [].concat.apply([], approvedEntries.map(m => (m.expectedCounts || []).map(c => ['# count-declared', c.suite, c.by, 'rung ' + m.id + ': ' + c.why].join('\t')))),
}
// testSpecData, which an approved rung brings into the gate, or which the last landed summary already carries.
const bringsSpecData = approvedEntries.filter(m => (m.gateJoins || []).includes('testSpecData')).map(m => m.id)
const specData = bringsSpecData.length ? 'run it: rung ' + bringsSpecData.join(', ') + ' brings it into the gate in this batch' : 'run it only if the last landed summary has a specdata/ row'

// What the checking cost in agents, per rung, for the post-batch review's measures
// (process-engineering/batch-redesign.md, "The measures"). Where the skeptic took over an earlier launch's
// pushed work (a relaunch after the container's journal was lost), that launch's checking is in earlierLaunch,
// from the branch's SKEPTIC.md and JUDGE.md, and contested, judge and reverted count it where this launch's
// skeptic contested nothing and no judge of this launch ruled: climb batch 38b's result gave rung T no contest
// and no judge, where its first launch's judge had upheld two contested fixes (reviews/batch-38b-review.md,
// Part 1, finding 2).
const checking = {}
for (const r of rungs) {
  const early = earlierLaunch(r.verdict)
  const contestedNow = (r.verdict && Array.isArray(r.verdict.contested)) ? r.verdict.contested.length : 0
  const judgeNow = (r.judge && r.judge.decision) || null
  const takeEarly = !!early && !contestedNow && !judgeNow
  checking[r.rung] = {
    state: r.state,
    skepticVerdict: (r.verdict && r.verdict.verdict) || null,
    skepticFixes: (r.verdict && Array.isArray(r.verdict.fixes)) ? r.verdict.fixes.length : 0,
    contested: takeEarly ? early.contested : contestedNow,
    judge: takeEarly ? (early.judge === 'none' ? null : early.judge) : judgeNow,
    reverted: takeEarly ? (early.reverted || 0) : (r.judge && Array.isArray(r.judge.rulings)) ? r.judge.rulings.filter(x => x && x.ruling === 'revert').length : 0,
    repairRound: !!r.repaired,
    stopJudge: (r.stopJudge && r.stopJudge.decision) || null,
    earlierLaunch: early,
  }
}
const report = { batch: BATCH, base: BASE, rungs, checking, killedBySystem: killsSeen.stages }

const rungItems = [].concat.apply([], rungs.map(curatorItemsOf))
const routers = []
const mergedItems = []
function curatorStatus() {
  const routed = routedIds(routers)
  return rungItems.concat(mergedItems).map(i => Object.assign({}, i, { inPlan: routed.has(i.id) }))
}
const finish = (extra) => Object.assign(report, { forCurator: curatorStatus() }, extra)

// Where rungs stand one on another, one that is dropped near the bottom takes most of the run along. The gate, the record and
// the landing would then be paid for the few beneath it. So the run ends here, with every branch pushed.
if (withheld.length * 2 > RUNGS.length && !GATHER_ANYWAY) {
  const fallen = RUNGS.map(m => rungs.find(r => r.rung === m.id) || { rung: m.id, state: 'did not report' }).filter(r => r.state !== 'withheld' && !isApproved(r))
  log(withheld.length + ' of ' + RUNGS.length + ' rungs are withheld, by ' + fallen.map(r => r.rung + ' (' + r.state + ')').join(', ') + '. The run stops before the gather. Mend that rung on its branch, then resume with args.mended ' + JSON.stringify(fallen.map(r => r.rung))
    + ' beside the launch\'s args' + (approved.length ? '; or land ' + approved.map(r => r.rung).join(', ') + ' alone, with args.gatherAnyway' : ''))
  return finish({ landed: false, reason: 'more than half of the rungs are withheld by ' + fallen.map(r => r.rung).join(', ') })
}
if (approved.length === 0) {
  log('No rung approved; nothing to gather. ' + rungs.map(r => r.rung + ': ' + r.state).join(', '))
  return finish({ landed: false, reason: 'no rung approved' })
}
log('Approved: ' + approved.map(r => r.rung + ' (' + r.state + ')').join(', ')
    + (notLanded.length ? '. Not landed, findings folded anyway: ' + notLanded.map(r => r.rung + ' (' + r.state + ')').join(', ') : '')
    + '. Gathering onto main.')

const gather = await callAgent(gatherBrief(approved), { label: 'gather', phase: 'Gather', schema: GATHER_SCHEMA, model: OPUS })
report.gather = gather
if (!gather || gather.unresolved || gather.built === false) {
  log('Gather stopped: ' + ((gather && gather.summary) || 'agent died'))
  return finish({ landed: false, reason: gather && !gather.unresolved ? 'the merged code does not build' : 'gather unresolved' })
}
// A file that a rung's branch lacked at the gather, as after a repair round or in a rung that did not land: a fault
// of that rung, composed by no stage, logged and returned with the result.
const filesMissing = strings(gather.filesMissing)
if (filesMissing.length) {
  log('The gather found ' + filesMissing.length + ' file(s) missing on the rungs\' branches, each a fault of its rung and composed by no stage: ' + filesMissing.join('; '))
  report.filesMissing = filesMissing
}
const foreign = strings(gather.foreignCommits)
if (foreign.length) {
  log('Commits on main that no agent of the batch made, among those that the gate tests: ' + foreign.join('; '))
  report.foreignCommits = foreign
}
if (batchFrom(gather) === BASE) log('The gather returned no headBefore: the commit stage reads every commit since the base for its check of footers and .claude/')
const gatherItems = numbered('gather', gather.forCurator)
mergedItems.push(...gatherItems)

// The commits each rung's branch holds after its worker's: the skeptic's fixes and a repair round,
// which the review reads, there being no second skeptic.
const checkingByRung = approved.map(r => ({ rung: r.rung, branch: r.branch, state: r.state,
  skepticFixes: (r.verdict && r.verdict.fixes) || [], rulings: (r.judge && r.judge.rulings) || [],
  repairRound: r.repaired ? { judgeInstructions: (r.judge && r.judge.instructions) || [], summary: (r.worker && r.worker.summary) || '' } : null }))

// The gate, and beside it the record and then the review. The gate commits nothing, and the other two commit one after the
// other, so that no two agents ever commit here at once.
const gateRun = callAgent(gateBrief('gate', expectedMoves, expectedChecker, specData), { label: 'gate', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
gateRun.catch(() => null)
// No batch lands without its record. If its writer returns nothing three times, the gate is let come to its end, and the run
// stops with the code committed and nothing pushed; a resume goes on here.
const record = await callAgent(recordBrief(gather, approved, notLanded, rungItems.concat(gatherItems)), { label: 'record', phase: 'Record', schema: RECORD_SCHEMA, model: OPUS }, true)
  .catch(async (e) => { await gateRun.catch(() => null); throw e })
report.record = record
routers.push(record)
// The points to report by which a program now behaves otherwise, each by its id (<rung>.point.<n>).
const pointItems = (Array.isArray(record.pointsFiled) ? record.pointsFiled : [])
  .filter(e => e && typeof e.id === 'string' && e.id.trim() && typeof e.text === 'string').map(e => ({ id: e.id.trim(), text: e.text }))
const recordItems = numbered('record', record.forCurator)
mergedItems.push(...recordItems, ...pointItems)
const reviewItems = rungItems.concat(gatherItems, recordItems, pointItems)

let review = await callAgent(reviewBrief(gather, record, reviewItems, checkingByRung), { label: 'review', phase: 'Review', schema: REVIEW_SCHEMA, model: OPUS })
report.review = review
routers.push(review)
mergedItems.push(...numbered('review', review && review.forCurator))
if (!review) {
  log('The merged-diff review returned nothing after ' + ATTEMPTS + ' attempts: the batch lands on its gate without one, listed as review-missing.1 among its items for the curator')
  report.reviewMissing = true
  mergedItems.push(...numbered('review-missing', ['The merged-diff review returned nothing after ' + ATTEMPTS + ' attempts, so no review read this batch\'s merged diff, its skeptics\' fixes and its folded record beside its gate; the post-batch review is the first to read them.']))
}
const routedFindings = strings(review && review.routed)
if (routedFindings.length) {
  log('The review routed ' + routedFindings.length + ' finding(s) settled by tests and records only to the next batch; no judge runs for them')
  report.reviewRouted = { findings: routedFindings }
  mergedItems.push(...numbered('review-routed', routedFindings))
}
const reviewBlocks = !!(review && strings(review.blockingCode).length)
let reviewDecision = null
if (reviewBlocks) {
  log('Review found ' + strings(review.blockingCode).length + ' finding(s) that touch code; the judge rules while the gate runs on')
  reviewDecision = await callAgent(judgeTreeBrief('review', review), Object.assign({ label: 'judge:review', phase: 'Judge', schema: REVIEW_JUDGE_SCHEMA }, judgeTier(null)), true)
  report.reviewJudge = reviewDecision
  mergedItems.push(...numbered('judge-review', reviewDecision && reviewDecision.forCurator))
}
let gate = await gateRun
report.gate = gate

const recordPaths = strings(record.pathsOutsideExplorations).map(repoPath)
const correctedPaths = strings(review && review.pathsOutsideExplorations).map(repoPath)
const afterGate = []   // what was done after the gate's run and stands beside its tables, for the commit stage
const besideGate = recordPaths.concat(correctedPaths)
let stale = besideGate.filter(kindOf).length ? 'the record or the review\'s corrections touched what the gate reads: ' + besideGate.filter(kindOf).join(', ') : ''
let red = stale ? [] : redOf(gate)
const cleared = []    // the red lines that a judge has shown to be no fault, { line, proof } each
const answered = []   // those that a repair's own run answers, { line, by } each: where their step stands, a later gate reads them again
const ranIn = {}      // the gate that each step last ran in, and the commit that it ran on
const ran = (name, g, steps) => { if (g && !g.stopped) (steps || GATE_STEPS).forEach(k => { ranIn[k] = { gate: name, head: isHash(g.testedHead) ? g.testedHead.trim() : '?' } }) }
ran('gate', gate)
const answers = (by, r, lines) => answered.push(...lines.filter(l => answeredBy(r, l)).map(l => ({ line: l.text, by })))
// A gate after a repair: the whole one, or the steps that runsAgain names. What was done after the gate before is then told
// to the landing only where it belongs to a step that stands.
async function gateAgain(name, label, again) {
  const part = again && again.steps ? { steps: again.steps, stand: again.stand.map(x => Object.assign({}, ranIn[x.step], x)) } : null
  if (!part) answered.length = 0
  const g = await callAgent(gateBrief(name, expectedMoves, expectedChecker, specData, { part, cleared, answered }), { label, phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
  ran(name, g, part && part.steps)
  const stands = (step) => !!part && !part.steps.includes(step)
  const left = afterGate.map(e => Object.assign({}, e, { paths: [], runs: e.runs.filter(r => stands(stepOfRun(r))), countChanges: e.countChanges.filter(c => c && stands(ROW_STEP(String(c.suite)))) }))
  afterGate.length = 0
  afterGate.push(...left.filter(e => e.runs.length || e.countChanges.length))
  return g
}
const partText = (again) => 'The gate builds the tree and runs ' + (again.steps.join(', ') || 'no step besides') + ' again, for the repair: ' + again.why + '. These stand: ' + again.stand.map(x => x.step + ' (' + x.why + ')').join('; ')
const commitsOf = (r) => ((r && r.headBefore) || '?') + '..' + ((r && r.headAfter) || '?')
const standBeside = (kind, r, what) => afterGate.push({ kind, commits: commitsOf(r), paths: what.paths, runs: what.runs, countChanges: Array.isArray(r.countChanges) ? r.countChanges : [] })

let part = null      // what of the gate runs again after the review's repair, where not everything does
if (reviewBlocks) {
  const decision = reviewDecision
  if (decision && decision.decision === 'land') {
    log('The review\'s judge ruled land: its ' + strings(decision.instructions).length + ' step(s) of tests and records go to the next batch, listed for the curator (' + BATCH_DIR + '/JUDGE-review.md); no repair runs')
    report.reviewRouted = { findings: routedFindings.concat(strings(review.blockingCode)), instructions: strings(decision.instructions), ruling: BATCH_DIR + '/JUDGE-review.md' }
    mergedItems.push(...numbered('judge-review-land', decision.instructions))
  } else if (!decision || decision.decision !== 'repair') {
    return finish({ landed: false, reason: 'review blocking, judge did not order a repair' })
  } else {
    const rr = await callAgent(repairBrief('review', decision, red, settleable(approved, review, {})), { label: 'repair:review', phase: 'Review', schema: MERGED_REPAIR_SCHEMA, model: OPUS })
    report.repairReview = rr
    routers.push(rr)
    if (!rr || rr.stopped || rr.landed === false) {
      log('The review\'s repair ' + (!rr ? 'returned nothing' : rr.stopped ? 'stopped (' + (rr.stopReason || 'no reason given') + ')' : 'did not land') + ': its code finding(s) go to the next batch as review-unrepaired, listed for the curator; they do not hold the push')
      report.reviewUnrepaired = strings(review.blockingCode)
      mergedItems.push(...numbered('review-unrepaired', review.blockingCode))
    }
    const again = runsAgain(rr, besideGate, [], decision)
    report.repairReviewRerun = again
    if (again.whole || (again.steps && (!gate || gate.stopped))) stale = again.why
    else {
      if (!again.steps) log('After the review\'s repair the gate does not run again: it changed ' + again.why)
      standBeside('review', rr, again)
      answers('repair:review', rr, red)
      if (again.steps) part = again
      const open = red.filter(l => !answeredBy(rr, l))
      if (open.length < red.length) log('Its runs answer ' + (red.length - open.length) + ' of the ' + red.length + ' line(s) that the gate beside the review was red on')
      red = open
    }
  }
}
if (!stale && outside(recordPaths).length) afterGate.push({ kind: 'record', commits: commitsOf(record), paths: outside(recordPaths), runs: [], countChanges: [] })
if (!stale && outside(correctedPaths).length) afterGate.push({ kind: 'review-corrections', commits: commitsOf(review), paths: outside(correctedPaths), runs: [], countChanges: [] })

if (stale || !gate || part) {
  log(part ? partText(part) : 'The whole gate runs again: ' + (stale || 'the first returned nothing'))
  gate = await gateAgain('gate-after-review', 'gate:after-review', part)
  report.gateAfterReview = gate
  red = redOf(gate)
}

if (!gate || gate.stopped) return finish({ landed: false, reason: 'gate could not run' })
const noWord = []     // red lines that a judge landed the batch over without a word on them: they hold the push
// What a ruling leaves red. With land nothing is left: a line without a proof goes to the coordinator, and holds the push.
function clearBy(decision, lines) {
  const proofs = (Array.isArray(decision.cleared) ? decision.cleared : []).filter(c => c && Number.isInteger(c.line) && typeof c.proof === 'string' && c.proof.trim())
  const proofOf = (l) => (proofs.find(c => c.line === l.n) || {}).proof
  cleared.push(...lines.filter(proofOf).map(l => ({ line: l.text, proof: proofOf(l) })))
  const left = lines.filter(l => !proofOf(l))
  if (decision.decision !== 'land') return left
  noWord.push(...left.map(l => l.text))
  return []
}
// The rounds. A red gate goes to its judge, who clears the lines that are no fault, and the rest is repaired; then what the
// repair can change runs again, and if that is red the next round begins. So nothing that is broken lands, and no batch
// stops because a repair was already spent: climb batch 44b's did, on a line that the first gate had shown and that no judge
// had been asked about. Only a judge's stop or drop ends the rounds, or the last of GATE_ROUNDS, which is there for a repair
// that goes round in circles.
const GATE_ROUNDS = 8
const treeRepairs = {}   // each repair on the merged tree that ran, by what sent it, in their order
if (report.repairReview) treeRepairs.review = report.repairReview
const byLabel = () => Object.keys(treeRepairs).reduce((o, k) => Object.assign(o, { ['repair:' + k]: treeRepairs[k] }), {})
const repairsBefore = () => Object.keys(treeRepairs).map(k => { const x = treeRepairs[k] ; return { repair: k, landed: x.landed === true && x.stopped !== true, commits: commitsOf(x), stopReason: x.stopReason || '', summary: x.summary } })
let ruled = report.reviewJudge
for (let round = 1; red.length; round++) {
  const kind = 'gate' + (round > 1 ? round : ''), next = 'gate' + (round + 1)
  if (round > GATE_ROUNDS) return finish({ landed: false, reason: 'the gate is still red after ' + GATE_ROUNDS + ' rounds of repair' })
  log('Gate red on ' + red.length + ' line(s)' + (round > 1 ? ' after ' + (round - 1) + ' round(s) of repair' : '') + '; the judge looks what is really the case')
  const decision = await callAgent(judgeTreeBrief(kind, gate, red, repairsBefore()), Object.assign({ label: 'judge:' + kind, phase: 'Judge', schema: GATE_JUDGE_SCHEMA }, judgeTier(ruled)), true)
  ruled = decision
  report[kind + 'Judge'] = decision
  mergedItems.push(...numbered('judge-' + kind, decision.forCurator))
  if (decision.decision !== 'repair' && decision.decision !== 'land') return finish({ landed: false, reason: 'gate red, and its judge ruled ' + decision.decision })
  const before = cleared.length
  red = clearBy(decision, red)
  if (cleared.length > before) log('The judge cleared ' + (cleared.length - before) + ' red line(s), with proof: ' + cleared.slice(before).map(c => c.line).join('; '))
  if (decision.decision === 'land') break
  const rg = await callAgent(repairBrief(kind, decision, red, settleable(approved, review, byLabel())), { label: 'repair:' + kind, phase: 'Gate', schema: MERGED_REPAIR_SCHEMA, model: OPUS })
  report['repairG' + kind.slice(1)] = rg
  if (rg) treeRepairs[kind] = rg
  routers.push(rg)
  const again = runsAgain(rg, [], red, decision)
  report['repairG' + kind.slice(1) + 'Rerun'] = again
  if (!again.whole) {
    standBeside(kind, rg, again)
    answers('repair:' + kind, rg, red)
    if (!again.steps) {
      log('After the gate\'s repair nothing else runs again: it changed ' + again.why)
      break
    }
  }
  log(again.whole ? 'After the gate\'s repair the whole gate runs again: ' + again.why : partText(again))
  gate = await gateAgain(next, next, again)
  report[next] = gate
  if (!gate || gate.stopped) return finish({ landed: false, reason: 'the gate after the repair could not run' })
  red = redOf(gate)
}
if (cleared.length) report.cleared = cleared

const notInPlan = curatorStatus().filter(i => !i.inPlan)
if (notInPlan.length) log('Items for the curator not in PLAN.md, for the coordinator: ' + notInPlan.map(i => i.id).join(', ')
    + ((Array.isArray(record.curatorUnrouted) && record.curatorUnrouted.length) ? '; the record\'s writer says why: ' + record.curatorUnrouted.map(u => u && (u.id + ': ' + u.why)).join('; ') : ''))

const mergedRepairs = byLabel()
const heldBy = pushHeldBy(approved, review, mergedRepairs).concat(noWord.map(l => 'the gate was red on "' + l + '", and its judge let the batch land without a word on that line'))
const holdsSettled = holdsSettledBy(approved, review, mergedRepairs)
if (holdsSettled.length) log('Settled by a repair on the merged tree, so no longer holding the push: ' + holdsSettled.join('; '))
if (heldBy.length) log('Push held: ' + heldBy.length + ' step(s) that cannot be undone or still act against a decision on record: ' + heldBy.join('; '))
const commit = await callAgent(landingBrief(gather, record, gate, heldBy, afterGate, treeRepairs, cleared), { label: 'commit', phase: 'Commit', schema: COMMIT_SCHEMA, model: OPUS })
report.commit = commit
// A batch writes no skill text (skills-agenda-audit.md): a path under .claude/ that the batch's own
// commits changed, from the gather's start to the commit stage's head, is listed for the coordinator,
// and holds nothing. A path that command cannot print, one not under .claude/, makes no item.
const touched = strings(commit && commit.skillTouched).map(repoPath).map(p => p.startsWith(MAIN + '/') ? p.slice(MAIN.length + 1) : p).filter(p => p.startsWith('.claude/'))
if (commit) mergedItems.push(...numbered('skill-touched', touched.map(p => 'The batch changed ' + p + ' (git diff --name-only ' + batchFrom(gather) + ' HEAD -- .claude/, the batch\'s own commits), though a batch writes no skill text: only the skill writer edits the skills, after the landing.')))
// Each of the three quick programs prints "VERDICT: n PASS, 0 FAIL of n -- ALL PASS" when it passes. Anything
// else, a failing check, a run cut off or refused, is listed for the coordinator; it holds nothing.
const mgPassed = (t) => typeof t === 'string' && (t.match(/-- ALL PASS/g) || []).length >= 3 && !/-- FAILED|rc=[1-9]/.test(t)
if (commit && !mgPassed(commit.microgptWalk)) mergedItems.push(...numbered('microgpt-walk', ['The microGPT walk check on the landed tree did not show all three quick programs passing: ' + ((commit.microgptWalk || '').trim() || 'no lines returned')]))
// The compiled check of the same three programs, which the gate runs beside its suites, is told in the same way: the item
// names each failing program's first wall, as its rc= line gives it.
if (commit && !mgPassed(gate.microgptCompiled)) mergedItems.push(...numbered('microgpt-compiled', ['The gate\'s compiled microGPT check did not show all three quick programs passing; each failing program\'s first wall is the wall: segment of its rc= line: ' + ((gate.microgptCompiled || '').trim() || 'no lines returned')]))
mergedItems.push(...numbered('near-the-limit', strings(gate.nearTheLimit).map(l => 'The compile of a program came near its limit of 120 seconds, which is there to catch a compiler that gets slower: ' + l)))
const untested = strings(commit && commit.untested)
if (untested.length) heldBy.push('code changed after the gate\'s run that no run answers for: ' + untested.join(', '))
if (untested.length) log('Not pushed: ' + heldBy[heldBy.length - 1])
return finish({ landed: !!(commit && commit.pushed && commit.pushed.length), pushHeld: heldBy.length > 0, heldBy, holdsSettled, afterGate, microgptWalk: commit && commit.microgptWalk, microgptCompiled: gate.microgptCompiled })
