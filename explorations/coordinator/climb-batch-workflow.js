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
// point. The gather brings the approved rungs onto main, builds and pushes, and from then on whoever commits pushes. Then the gate runs, and beside it the record is written and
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
// then 1). args.mended, args.answered and args.gatherAnyway act after the last rung, and args.mended changes the gather's message and those
// after it, of agents that had not started. args.base and args.baseBuild may not. This file may differ from the launch's where it changes no message of an agent that is to be kept: tools/workflow-replay.js RUN_ID says so before the resume. The files of batch-roles/ may be corrected, since only their names are in a message.

export const meta = {
  name: 'climb-batch-46',
  description: 'Climb batch 46: ten finished pieces that show all errors at once and run programs which died',
  phases: [
    { title: 'Disk', detail: 'df -P /home/user read before the scatter; under the floor of 1.5 G a rung and 4 G for the main tree, the run stops before any rung starts' },
    { title: 'Rung', detail: 'the rung done from its goal, test first where a program can observe it, in its own seeded worktree, committed and pushed to its wip/ branch as it goes' },
    { title: 'Skeptic', detail: 'the rung checked by reading and by programs of its own on the old and new code; what it finds it fixes, test first where a program can observe the fix\'s goal, and it marks a fix contested when nothing on record settles it' },
    { title: 'Judge', detail: 'Opus for a first ruling, Fable for a second on the same rung or tree: only on a contested fix, a refusal, a worker that stopped, a blocking review or a red gate' },
    { title: 'Gather', detail: 'each approved rung applied to main in one commit, and the merged code built' },
    { title: 'Record', detail: 'beside the gate, the facts, the ledger, the specification\'s sentences and the plan brought in line with what landed' },
    { title: 'Review', detail: 'after the record, beside the gate: the merged diff, the skeptics\' fixes and the record read as a whole, once' },
    { title: 'Gate', detail: 'compileAll and both libraries, incrementally; the suites at four threads, the class check of what they compiled, the atomic runs, the interpreter\'s suite on the compiled path and the class check of it; beside them, one after another, the distance, the libraries from nothing and compared, the checker count, microGPT compiled and its classes checked, the demos' },
    { title: 'Commit', detail: 'the gate\'s tables landed, microGPT checked under walk with nothing beside it, the tables pushed, the points that stand open written into the record, the worktrees removed' },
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
// Generated by explorations/compile-ladder/plan-46/manifest/gen46.py from
// CLIMB-BATCH-46.md and lists46.py; check46.js checks it.
// Climb batch 46: rungs E, J, P, M, A, R, S, F, C, the manifest's order, in which the finished patches were merged.
// Per rung: phase is read by the record-landing, not by this script; expectedMinutes
// orders the start only.
// ===========================================================================

const BATCH = '46'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-46.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-46/manifest/lists46.py'

const E_SECTION = [
"**Wrong today.** The checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type. So the code generator searches again, in about a dozen ways and often by text. Where two of these places differ, a valid program dies compiled: a reference to an overloaded generic function as a value (R-1489, R-1717, R-1782), or to one with declarations of one and of two parameters (half of R-1420); a generic functional method with self second (R-594), or as a value inside its generic trait (R-1013); a method that an imported trait hands down (R-1696); a call over generic declarations that only their bounds tell apart (R-537); a call under a type assumption of a generic trait (R-1088). One runs the wrong declaration in silence: one(p) for p: (ZZ32, Object) = (1, 3) runs one(x: Any) beside one[\\T extends Any\\](x: (T, ZZ32)).",
"",
"**Right after.** The nodes of a method call, a field read and a setter's call hold the chosen declaration, as a function call does. Entry.of(declaration, place, instance), in compiler/codegen/Entry.java, answers the class, the name, the signature, the kind of call and the form of each parameter, and every writer of a method and every arm of a dispatch method asks it. The programs above run.",
"",
"**What settles it.** P-204; P-191. For the silent case Specification/advanced/overloading.tex, \"Declarations with Static Parameters\".",
"",
"**The patch.** The commit 66e152e8aa370f5d3a9ae4f2db2f44f10cc04b84, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/entry/REPORT.md.",
"",
"**Checks left.** None beyond the patch's own tests on your build. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests and unit tests pass.",
"",
"**Where to look.** A call on a value whose type is a type parameter with a where clause: there the gate of climb batch 44b turned red, and this patch moves that code (WhereVariableBoundReceiverCompiled). A method that two imported traits hand down.",
"",
"**Must not touch.** The searches that steps 4 to 10 of the report's section 5.2 take away. MethodInstantiater's guess at an interface call.",
"",
"**Rows.** Closes 1489, 1717, 1782, 1696, 1013, 537, 594 and 1088, each with the test of the report's section 6 or of the merge's section 8.3. R-1420 loses its half on numbers of parameters. Notes on 1228, 1354, 1437, 724 and 1574, by the report's section 8.1. New rows: its drafts 1 to 3. F-473 is written anew.",
].join('\n')

const J_SECTION = [
"**Wrong today.** What the later phases may rely on in the checked tree is written nowhere. One assertion looks at seven kinds of node, and dies with a ClassCastException where it finds one (R-1479). A typecase gets the raw union of its arms' types. So (a, b) = typecase x of ... end is refused, 'Right-hand side has type OR((ZZ32, String),BottomType), but left-hand side is a tuple of 2 variables' (R-1765), and a function that a typecase answers cannot be called.",
"",
"**Right after.** compiler/TreeCheck.java walks the tree after the check and after the desugaring, and asks each node what the report's section 2 lists. It refuses 375 of the 390 pairs of a rule and a kind. The 15 others stand in its list OPEN, each with its cause. A typecase has the join of its arms' types.",
"",
"**What settles it.** P-204; P-191, since a wrong type would give a wrong number once numbers are unboxed. For the typecase Specification/basic/expressions/typecase.tex, \"Typecase Expressions\".",
"",
"**The patch.** The commit cf672c4f42ba80bb2b723e040476311d96a71e84, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/tree-check/REPORT.md. It holds three repairs that climb batch 45's rungs U and T made necessary: explorations/perf-probes/together/REPORT.md, section 8.2, points 1 to 3. Each has its test. And one mend made before this run, in scala_src/types/TypeAnalyzer.scala: an intersection is a subtype of a union that lists it. Without it the walk stopped valid programs with a clause's name of two types; its test is TypecaseNameOfTwoTypesInUnion.",
"",
"**Checks left.** None beyond the patch's own tests on your build. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests pass, with TreeCheckJUTest and the four programs of climb batch 45 that rest on the three repairs, ResultAtSubtypeArrowReturned, TypecaseClauseCoercedCompiled, TupleBranchesWiderBesideNumeral and TupleBranchesWiderElement.",
"",
"**Where to look.** A good program that the walk stops, with the words 'A defect of the compiler'. Nodes that a desugaring writes: comprehensions, big operators, setters, coercions in a tuple in a function.",
"",
"**Must not touch.** The causes in OPEN: piece 13, designed in the report's section 6, takes them. StaticChecker.java beyond the patch.",
"",
"**Rows.** Closes 1479 and 1765. Notes on 1481, 1489 and 1690, by the report's section 9. New rows: its two drafts, a case inside a case and an ascription inside an ascription. F-377 is corrected, and F-640's last choice, which names this very piece, is done.",
].join('\n')

const P_SECTION = [
"**Wrong today.** The parser turns a body builtinPrimitive(\"...\") into an import of Java and a call under a made-up name, and four later parts take that name apart again. The rewrite misses a local function (R-865) and a component that imports a grammar (R-884). It picks the wrong one of two helpers of one name (R-885), refuses with words about the library's own transfer (R-886, R-849), and parses each such component three times (R-883). Which Java type stands for which Fortress type is written in four tables.",
"",
"**Right after.** The tree holds a node NativeOperation with the operation's text, its arguments, the named helper and its types, from the first desugaring to the end, on both paths. One table, compiler/NativeTypes.java, and one rule in it, NativeTypes.choose, say which helper fits. The checker, walk, import java, the writer of the wrappers and the code generator read it.",
"",
"**What settles it.** P-204, and P-58: how a binding is written, the named helper, and that each binding is checked. All three stay. The curator said yes to this piece on 24 December, at 20:06 UTC.",
"",
"**The patch.** The commit 58f899385c987047358a30ccd2a8d559a21d5bda, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/native-node/REPORT.md. It deletes compiler/BuiltinPrimitiveRewriter.java: see that no class of that name is left under ProjectFortress/build. The files under nodes/ and scala_src/nodes/FortressAst.scala are generated: git status shows none of them changed after the build.",
"",
"**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge, on both paths (its section 8.4).",
"",
"**Where to look.** A binding whose parameter is a type parameter, a tuple or a value of a trait. Two components that bind helpers of one name in one program. A program's own type with the name of a library's type, under walk (R-877).",
"",
"**Must not touch.** The wrapper classes and the helpers that lie around another: piece 16, designed in the report's section 5, takes them away.",
"",
"**Rows.** Closes 865, 884, 885, 886, 849 and 883. R-877 loses its half on JavaString. A new row: the report's draft, import java with a boxed Java class. Its section 8 has the corrections of F-298, F-299, F-301, F-308, F-321 and F-519, and of the notes of R-368, R-845, R-1250 and R-1617.",
].join('\n')

const M_SECTION = [
"**Wrong today.** Seven passes of CodeGen.java decide one after another which methods the class of a trait or an object holds. Each was added where a program had met a gap of the others. The shapes that no pass thought of are the rows.",
"- A wrong body runs in silence: a generic method that a subtrait narrows (R-1464), or at a narrower or wider bound (R-1688); one at the type's own static parameter (R-1675); an override at Any beside a narrower method (R-1729); a method of the first supertrait's conditional parent (R-1740); an overload at a where clause's type (R-1741).",
"- The call dies: a result narrowed to a static parameter (R-1623); a finder at a wider bound (R-1687); a method that the trait's api does not declare (most of R-1695); an imported functional method with a narrower result (R-1697); a generic method that a generic trait hands down (R-1354).",
"- The class does not load where two methods become one at an instance (R-1244).",
"- The compiler stops: a generic functional method beside a plain one (R-724), override over a static parameter (R-1106) or of a generic method (R-1230), a varargs method beside another (half of R-1086).",
"",
"**Right after.** compiler/codegen/ClassPlan.java lists for one type each slot of its class, a name and a descriptor, and what stands there. It reads the checker's index and nothing that a pass wrote. CodeGen.writePlanned writes it. The seven passes are gone. The programs above run, and a varargs method is refused with a message where some arguments fit both declarations.",
"",
"**What settles it.** P-204; Specification/basic/traits.tex, \"Method Declarations\"; P-45, for the choice on the arguments. The plan is the team's: Papers/Dispatch/body.tex, \"Copy Inherited Methods and Assign Unique Integers\" and the two sections after it.",
"",
"**The patch.** The commit 82d0ed8fd2bf8bc40038f755fb926562fcb15e66, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/class-plan/REPORT.md.",
"",
"**Two of the probe's decisions stay as the patch has them.** Decision 7: where two methods of a generic type become one at an instance, the more specific one as written runs. That is the answer to review-queue item 720, decided on 25 December 2026 by the coordinator, and the curator has been told. It rests on the team's paper of 2012, by which the choice between two declarations is made on them as written (Papers/Welterweight/inference.tick, lines 9 to 17), and on their type checker, which judges a type once, with its parameters open. It is settled for this run. Walk refuses such a program, so the difference gets a row (P-209), with compiler_tests/MethodsMeetAtInstance. Decision 8, its third case: a program's own method that has by chance the name of a library's hidden one still replaces it, on both paths. tests/XXXUnexportedMethodName and the report's draft 2 hold it, and the rung for it is on the list after this batch (item 721).",
"",
"**Mends stand in the patch that the report does not have.** They were made before this run, each with a test that is red without it. All lie in the two places where the plan judges: which of two declarations takes less, and whether the first supertrait's class answers already.",
"- MethodChainMeetsAtInstance. Three methods of one type in a chain, written find(x: Object), find(x: T), find(x: S) in object Shelf[\\S extends T, T extends Object\\]: at Shelf[\\Apple, Object\\] the first two become one, and the one written first ran, where find(x: T) is the more specific one. ClassPlan.atInstance gives its flags in the order of the declarations now, and CodeGenClassWriter holds the methods that give way until the class ends and writes them in that order. The class loader keeps the first, as before.",
"- GenericMethodBoundsInOneType, two generic methods of one type that differ in a bound, and GenericMethodInsideAnother, m[\\X\\](x: X) beside m[\\E\\](x: Box[\\E\\]): a call ran the wider one, in silence, where the landed code is right. The choice compares the instances now, and not the static parameters place by place alone (ClassPlan.View.takesMore; P-45).",
"- DispatchOfFirstSupertrait. A class wrote no dispatch where the class of its first supertrait has one that runs another declaration, in silence too (ClassPlan.answeredBy, passesOn).",
"- GenericMethodBoundsBesideInherited. Two generic methods whose bounds alone differ, beside an inherited third: a call ran a wider one. The landed code does the same. One dispatch template answers the finders of both sets now (OverloadSet).",
"- FunctionalMethodAtSwappedInstance. A functional method inherited at an instance of its trait overflowed the stack beside the object's own. The landed code dies in the same way. The repair is in the checker, STypesUtil.makeSpecialArrowFromFunctionalMethod.",
"",
"Five expected failures came with them, each with its cause in the test: XXXFunctionalMethodChainMeetsAtInstance, XXXFunctionalMethodMeetsNarrowerResult, XXXUnexportedMethodBesideSupertrait, XXXOverrideBesideOwnNarrower and XXXUnexportedMethodBesideExported.",
"",
"On the last tree of the stack, with all mends in it, class-plan/compare.sh finds nothing new over both libraries and the rows. Over the suites it finds 17 differences, each with its reason in explorations/compile-ladder/plan-46/before-the-launch.md. All 397 test files of the one library pass.",
"",
"**Checks left.** None: the rung applies the patch and runs its tests on its own build. The search is made: class-plan/compare.sh suites has asked the plan of every program of the suites, 25,880 slots, and the gate before the launch ran them all. This tree has been built before the launch with the mends in it, both libraries with it: the class check has nothing new, and the patch's tests and the mends' pass, 81 of compiler_tests/, 6 of the one library, and walk's.",
"",
"**Where to look.** Random hierarchies found six of the mended faults: explorations/compile-ladder/plan-46/hierarchies/many.sh makes them, with the answer to each call in the program. They have no size, boolean or operator parameters, no self-typed traits, no fields or getters and no varargs. By hand: a type with two parameters that inherits one of two methods that meet, or two of three. Conditional supertraits. Fields and getters among the slots. A trait of one component, a subtrait in another, an object in a third.",
"",
"**Must not touch.** The names of methods and finders (R-1389, R-1212). STypesUtil.reachedOverloadings. functionalForwardingMethod, forwardToMember and forwardToPrincipal. The arms with another number of parameters (R-1310).",
"",
"**Rows.** Closes 1464, 1623, 1675, 1687, 1688, 1697, 724, 1106, 1230, 1244, 1354, 1729, 1740 and 1741. R-1695 stays open for one shape: a method that the api does not declare, beside one of its name that the api does, has no body in another component's object. XXXUnexportedMethodBesideExported holds it, and a narrower line of known.tsv; the other shapes of the row are repaired. R-1696 is E's. R-1086 loses the half where no arguments fit both; R-1724 is a refusal with a message now; R-1792 stays open with a new claim, refused at the compile with that message. Notes on 1257, 1264 and 1389. New rows: the report's drafts 2 and 3, and walk's refusal by decision 7. Nine entries of FACTS name a pass that is gone: F-338, F-378, F-400, F-436, F-455, F-490, F-561, F-563 and F-584. The lines of R-1623, R-1696 and R-1697 leave known.tsv with this patch, and R-1695's gets narrower. New rows for the defects that the landed code has too: closed at once, with FunctionalMethodAtSwappedInstance and with GenericMethodBoundsBesideInherited; open, with four of the expected failures above: functional methods in a chain that meet at an instance overflow the stack (siblings R-1244, R-1389); a call of two functional methods that meet and answer different types dies, NoSuchMethodError (R-1244); of two methods that no api declares, a trait's and its subtrait's, an object of another component runs the wider (R-1695, R-1264); the checker refuses as ambiguous a call that an overridden method and the object's own narrower one take (R-1760, R-694). A note on R-1389: where the object repeats a generic method with a narrower where bound, the wrong body runs in silence.",
].join('\n')

const A_SECTION = [
"**Wrong today.** Five methods of CodeGen.java each evaluate the arguments of a call a little otherwise, and six fields tell one what another left on the stack. What a program sees of it: an overloaded function's name as an operand, a varargs argument, a tuple's element or a first value stops the compile, though its declared type chooses a declaration (what is left of R-1420); a generic operator at a pair dies (R-1056); a bracketing operator with one parameter stops the code generator at two operands; the operands of <|f(), g()|> run one after another.",
"",
"**Right after.** evalArguments(x, args, at) takes with Taken what the called method's parameters ask, leaves one value for each, and answers what it left. A function's result goes through the same place. The fields are gone.",
"",
"**What settles it.** P-204; P-191. For the operands Specification/basic/expressions/operator-app.tex, \"Operator Applications\": they are evaluated in parallel.",
"",
"**The patch.** The commit 9cee5640eeb3a22f704bc84d24d7a68d57b7c75e, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/one-evaluator/REPORT.md. Its rule for the cast, castFor, is C's Conversion.convert in the end: do not refine it here.",
"",
"**Known to pass on the base build in part:** ThrowInTupleCompiled, ResultAtSubtypeArrowReturned and OverloadedFnValueReturned. Climb batch 45 brought them, and this patch adds cases. The cases of this patch fail there.",
"",
"**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge (its section 8.4). The search is made: the programs with a varargs operator, a bracketing operator such as <| |>, or an overloaded function's name where a value stands. The merge ran those of compiler_tests/ and one_library_tests/, and the gate before the launch all.",
"",
"**Where to look.** Effects in operands that ran in order until now, at four threads: <|f(), g()|>, a varargs operator, a tuple of a varargs call. A spread argument.",
"",
"**Must not touch.** How arms are forked, joined or run in line. Entry: Taken is made from the call's domain still, and a later step makes it from the entry.",
"",
"**Rows.** Closes 1056. R-1420 names what is still refused after E and this piece. A new open row: a function expression whose result is a pair with a throw, with XXXThrowInFunctionResultTuple (explorations/perf-probes/together/REPORT.md, section 7.4). The report's open draft 4 needs none if C is in the run, which closes it. Its section 6.2 has the corrections of F-350, F-390, F-473, F-507, F-561, F-613 and F-636, and of R-1475.",
].join('\n')

const R_SECTION = [
"**Wrong today.** A program compiled against the one library loads 1,024 classes of the compiler's syntax tree before its first line, since the loader takes a few names from the compiler's table. And a function whose result is a union or an intersection does not run: VerifyError: Bad return type (R-365), indexOf in a grid and (#3) CMP (#4) (R-1562), an overloaded function captured by another, 'Unable to read serialized data for Intersection' (R-1421).",
"",
"**Right after.** The run time names no class of the compiler, the checker or the tree, and RunTimeAloneJUTest refuses one that does. Stamping.stamp makes an instance's class from the template's bytes, and loads nothing. The JVM type of a union or an intersection is Object, in a declaration as in a call, and a template keeps the type until it is stamped. The programs above run.",
"",
"**What settles it.** P-204; P-198, since the unboxing changes a class where it is stamped.",
"",
"**The patch.** The commit 595ec192c3e2168f306ae2def748a77e0e5e1c15, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/runtime-alone/REPORT.md. ManglingClassWriter, ManglingMethodVisitor and SignatureParser move to runtimeSystem/. The last is the team's: the move keeps its history, git log --follow shows it. FValueHandle.java and TransactionRecord.java stay (P-210).",
"",
"**Checks left.** None beyond the patch's own tests on your build, with python3 -B explorations/coordinator/tools/link-check/test_link_check.py, whose reader this patch changes for the gate's class check. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests pass, 13 of compiler_tests/, that of the one library, and RunTimeAloneJUTest, StampingJUTest, CompiledNameJUTest and three more unit test classes.",
"",
"**Where to look.** A union that names a static parameter, in a method of a generic type, in a closure in it, and as a parameter's type and not a result's. A typecase on such a value.",
"",
"**Must not touch.** R-559 and R-1472, the descriptors of an intersection and of a union of three: a small rung after this batch.",
"",
"**Rows.** Closes 365, 1421 and 1562. A new row: the report's OprArmOfOwner. R-559 and R-1472 get their causes. The corrections of F-385, F-558, F-521 and F-536 and the three new facts: the report's section 10.",
].join('\n')

const S_SECTION = [
"**Wrong today.** The check of a component ends at the first step that finds an error, and the code generator at the first declaration that it refuses. So a programmer repairs one error to learn of the next. Twice the error that is told is the wrong one: a call is called ambiguous, and the pair of declarations that makes it so is not named (R-1286); an override's refusal is never reached (R-1292). The two tools that count the checker's errors work on a patched copy of the compiler, which goes stale.",
"",
"**Right after.** StaticChecker.STAGES lists the steps, each with what it needs. A step whose needs are met still runs. An error that can come from an earlier one is not shown. The code generator notes each refusal and goes on. The two tools listen to the compiler as it is, and the copies are gone.",
"",
"**What settles it.** P-204: one function, Shell.useSettingsOf, gives each command its settings. For the rest plain sense: every compiler of a language that you know does so.",
"",
"**The patch.** The commit 9960657417b1416aaa94aaccf6b8f0895e25c774, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/all-errors/REPORT.md. Four tests expect more errors than before, and its section 4 has the reason for each. It deletes files under explorations/coordinator/tools/distance/, checker-count/ and after-repair/, all the revival's.",
"",
"**Checks left.** None beyond the patch's own tests on your build and the tools' own two, checker-count/test_run.py and distance/test_classify.py. This tree was built and tested by the merge (its section 8.7). The search is made: every program that is refused. The merge ran every expected failure of both compiled folders and walk's 388 refusals, and the report compared the texts that the old and the new compiler print for 1,675 programs.",
"",
"**Where to look.** An error that is hidden as a follow-up and is none. No comparison so far can show it: the old compiler stopped before it, so neither prints it, and a count looks right. So take it by its text. Read the rules in scala_src/typechecker/FollowUps.scala, and for each write a program with one error that the rule hides rightly and one that only looks like it. Then take some twenty of the suites' refused programs with more than one error, or two put together. Mend the first error in a copy, compile again, and set the texts side by side: each error that is new in the second was hidden in the first, and has to follow from the one that you mended. Beside that: an error in an api that a second component imports, and a program that was refused and now compiles.",
"",
"**Must not touch.** The refusals of the code generator that come as an exception with a Java trace: the report's section 1, \"What is left open\".",
"",
"**Rows.** Closes 1286 and 1292. The corrections of F-42, F-53, F-111, F-295 and F-408, and the lines for the skill's part on the count stage: the report's section 7.",
].join('\n')

const F_SECTION = [
"**Wrong today.** A compiled program can stop for good: a component's class is not initialized before the program's run, so a numeral's place in it is filled at its first use, while others wait for the class (R-1797). A class file depends on which jars happen to lie in the cache (R-1610). fortress run starts parts that were not made for each other, and they die later with a NoSuchMethodError. For fear of all this a build empties the caches.",
"",
"**Right after.** A component publishes the headers of its types' classes, and other components' code asks for them and opens no jar. A run compares its parts before the first statement, and refuses those that do not fit, by name. The imported components are initialized before run again. A build empties no cache.",
"",
"**What settles it.** P-211. For the order Specification/basic/components/source-code.tex and F-348: the components that a program imports are initialized first.",
"",
"**The patch.** The commit 5cde83ba8ec84c249edddbc17dedb71388e84e92, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/facts-fields/REPORT.md, and for the form on this tree explorations/perf-probes/together/REPORT.md, sections 8.8 and 8.9. Two of its decisions the curator has heard of: the words of the message, and that the common class of two stamped classes stays java/lang/Object, an exception to P-200.",
"",
"**Checks left.** For the worker none beyond the patch's own tests on your build: the merge built and tested this tree. For the skeptic one, and it is worth more time than in the other rungs: this patch changes the build and the caches on which each later worktree runs, and no test of the suites builds twice. Two builds back and forth in one tree, with nothing emptied. Build, compile and link three programs, one with a native helper and one on the one library. Change one line of the code generator, build, run the old program without a new link, compile a part of it alone, link, run. Take the line back, build, and do the same. Each run either works or names what does not fit, and no class of the other build runs. Then the same with an edit of an api. Then what a rung does to a tree: seed a worktree from the base build by seed-worktree.sh, apply a change of the compiler, build, and run a program of the gate's step 7 and a test through junit.sh, first without library-build.sh and then with it. Look at what library-build.sh takes away while a second program is being linked. And the program SlowPlace of the review, section \"The programs\", once at four threads under a limit of 60 seconds.",
"",
"**Where to look.** The order in which imported components are initialized, where two import each other. A run while a compile writes into the same folder. library-build.sh, which takes the names of another build's code away.",
"",
"**Must not touch.** StoreSweep, which keeps four generations: it is on the list after this batch.",
"",
"**Rows.** Closes 1610, with the test ComponentFactsJUTest.testAClassFileIsTheSameWhateverJarsAreThere. Closes 1797 too, the program that stops for good, with NumeralPlaceFilledBeforeRun: the report's draft row is the same one. The corrections of F-100, F-589, F-630, F-521, F-537, F-348, F-354 and F-404: the report's section 8.",
].join('\n')

const C_SECTION = [
"**Wrong today.** Each method of the code generator leaves a value on the JVM's stack, and whoever asked casts it, by eight functions with a rule each. A call with an if of two pairs, one element of which needs a conversion, runs the wrong function in silence: g(if k = 1 then (k, 2) else (3, k) end) runs g(p: (ZZ64, ZZ64)) in place of g(x: Any) (R-1796). A try or an atomic block as an argument or an operand does not compile (R-322, R-526). A call of a closure that never returns, as a function's value, does not load. An assignment to a variable that an api exports is dropped where nothing reads it before.",
"",
"**Right after.** compile(e, wanted) answers what is left, and Conversion.convert makes of it what is wanted: the one place that converts and casts. Each of the 28 kinds of expression is one method. A block that has a handler starts with an empty stack. runtimeSystem/Slots.java says in which local a parameter lies. The programs above run.",
"",
"**What settles it.** P-204; P-191: the bare double becomes one more form there. For the call Specification/basic/conversions-coercions.tex, \"Coercion Resolution\".",
"",
"**The patch.** The commit 3442966af2f39353e9af1108c393dbcdac83d487, as tmp/$SLUG/1-tests.patch and tmp/$SLUG/2-code.patch. The report: explorations/perf-probes/place-and-form/REPORT.md, and for the form on this tree explorations/perf-probes/together/REPORT.md, sections 8.10 to 8.12. It takes the place of climb batch 45's castResult, needsCastTo and heldAt, and of A's castFor.",
"",
"**Four mends stand in the patch that the report does not have.** They were made before this run, each with a test that is red without it.",
"- OneLibraryForbidClause. A try with a forbid clause did not compile against the one library any more, 'Not in the trait table: ForbiddenException'.",
"- TypecaseInClauseNoMatch. A typecase without an else that stands in another's clause ran its last clause on a value that none matches, in silence. It throws MatchFailure. On the base build its compile stops.",
"- TypedTupleBindingUnlikeBranches. Names with types, bound to an if of two unlike pairs, stopped the compile, as fields and at the top level too. That is so on the base build.",
"- JoinConvertedBesideWiderDeclaration. The rule by which an argument with numerals chooses among declarations. The probe's piece let every join of pairs rank as a coercion, and so spoiled calls that are right on the landed code: g(if k = 1 then (1, 2) else (3, 4) end) ran g(x: Any). Now it asks whether a typed value in the argument needs a declared coercion, whatever the argument's form: an if, a try, a typecase or a written pair (Functionals.coercesTyped). XXXNumeralJoinAtOverloadedFunction has climb batch 45's message again.",
"",
"**Known to pass on the base build:** DispatchArmNarrowerResultCompiled, GenericMethodAtTwoNumerals, NumeralPairAtWiderType, ThrowTraitValueCompiled and TypecaseInTypecaseCoercedCompiled, by climb batch 45 or a piece beneath. Five tests of the patch show it alone: ClosureNeverReturnsCompiled, AssignImportedUnreadCompiled, OverloadedFnValueInBranch, BranchesCoercedAtArgument, AtomicBlockLaterArgument.",
"",
"**What stays.** g((1, 2)), a pair of numerals written as the one argument, runs g(x: Any) beside g(p: (ZZ64, ZZ64)), on both paths, where P-173 asks for the pair's (R-1705, R-1558). It is for the first rung after this batch.",
"",
"**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge (its section 8.12). The search is made: this patch changes every kind of expression, so it would be every program. The merge ran 1,058 files of compiler_tests/ and 458 tests of the one library on it, every expected failure among them, and the gate before the launch all. Choose no more.",
"",
"**Where to look.** A value that waits on the stack while a try, a label or an atomic block is compiled, in every place that evaluates two things: a comparison chain, a string's parts, a field's assignment, a generator's bounds. A value held at a type above the one wanted, where Conversion.holds says that no cast is needed.",
"",
"**Must not touch.** The loads of the dispatch methods (the report's section 7). Functionals.preDefault.",
"",
"**Rows.** Closes 322, 526 and 1796, the last with BranchesCoercedAtArgument and JoinConvertedBesideWiderDeclaration. New rows, closed at once: the first three drafts of explorations/perf-probes/together/REPORT.md, section 8.11, since the fourth is R-1796; and two for TypecaseInClauseNoMatch and TypedTupleBindingUnlikeBranches, whose defects the landed code has. R-1769 stays open as it is. The corrections of R-559, R-1669 and R-1472. What the report says of rows that climb batch 45 or R closes is done: once is enough.",
].join('\n')

const E_ENTRY = { id: 'E', slug: 'rung-chosen-declaration-kept', path: '/home/user/fortress-chosen-declaration-kept', branch: 'wip/rung-chosen-declaration-kept', expectedMinutes: 75, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true,
    title: "The checker keeps the declaration that a call chose, and one function says where its code stands",
    blurb: "the checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type, so the code generator searches again: the tree now holds the declaration, and one function says in which JVM method its code stands.",
    section: E_SECTION,
    pointsToReport: [
      "A class file of a library that changes beside those of the report.",
      "A program that runs another declaration than before, beside those of the rows.",
      "Each of the team's methods that goes, with the place where its idea lives on.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-191",
      "P-45",
      "F-473",
      "ledger:1420",
      "ledger:1696",
      "doc:explorations/perf-probes/entry/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/entry/REPORT.md#3. Piece 3",
      "doc:explorations/perf-probes/entry/REPORT.md#4. Function values",
      "doc:explorations/perf-probes/entry/REPORT.md#6. The tests",
      "doc:explorations/perf-probes/entry/REPORT.md#8. For the coordinator",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Where the first five pieces met run 1 of climb batch 45, and what stands there.",
      "Five places that git joined and that still needed an edit.",
      "What need not run again.",
      "The code generator owns each value's representation.",
      "Which of two generic declarations is more specific.",
      "What the entry on a function as a value says today, which this piece makes false.",
      "The overloaded function as a value, of which one half closes.",
      "The inherited method of an imported trait, which closes.",
      "The piece's commits and what each brings.",
      "The function that says where the code stands, and what is deleted.",
      "What a program sees otherwise.",
      "Each test with its failure on the old code.",
      "The rows, the decisions and the lines for your record.md.",
    ],
    checks: [
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-191",
      "P-45",
      "F-473",
      "ledger:1420",
      "ledger:1696",
      "doc:explorations/perf-probes/entry/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/entry/REPORT.md#3. Piece 3",
      "doc:explorations/perf-probes/entry/REPORT.md#4. Function values",
      "doc:explorations/perf-probes/entry/REPORT.md#6. The tests",
    ] }

const J_ENTRY = { id: 'J', slug: 'rung-check-of-checked-tree', path: '/home/user/fortress-check-of-checked-tree', branch: 'wip/rung-check-of-checked-tree', expectedMinutes: 70, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["E"],
    stackedOn: { start: "66e152e8aa370f5d3a9ae4f2db2f44f10cc04b84", rungs: ["E"] },
    title: "A check of the checked tree that counts, and a typecase of the right type",
    blurb: "what the later phases may rely on in the checked tree is written nowhere: one walk says for each node what it must hold, counts what breaks it, and refuses the kinds whose count is zero; a typecase gets its right type (R-1479).",
    section: J_SECTION,
    pointsToReport: [
      "A valid program that the check stops, with the node.",
      "A cast that a class file lost or gained, beside those of the report.",
    ],
    briefing: [
      "P-148",
      "P-204",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "ledger:1479",
      "ledger:1481",
      "F-377",
      "doc:explorations/perf-probes/tree-check/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/tree-check/REPORT.md#2. What each node holds",
      "doc:explorations/perf-probes/tree-check/REPORT.md#4. The causes",
      "doc:explorations/perf-probes/tree-check/REPORT.md#9. For the record",
      "doc:explorations/perf-probes/tree-check/REPORT.md#10. Decisions",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "Each decision of the compiler in one place.",
      "Where the first five pieces met run 1 of climb batch 45, and what stands there.",
      "Five places that git joined and that still needed an edit.",
      "What need not run again.",
      "The check that dies in place of its message, which closes.",
      "The local function that the checker leaves unchecked, which the walk now names.",
      "What casts an arm of a conditional, to which a typecase now belongs.",
      "Each file with what changes in it.",
      "The ten rules.",
      "The kinds that stay open, and why.",
      "The rows, the corrections and the fact for your record.md.",
      "What the probe decided.",
    ],
    checks: [
      "P-148",
      "P-204",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "ledger:1479",
      "ledger:1481",
      "F-377",
      "doc:explorations/perf-probes/tree-check/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/tree-check/REPORT.md#2. What each node holds",
      "doc:explorations/perf-probes/tree-check/REPORT.md#4. The causes",
      "doc:explorations/perf-probes/tree-check/REPORT.md#10. Decisions",
    ] }

const P_ENTRY = { id: 'P', slug: 'rung-native-operation-node', path: '/home/user/fortress-native-operation-node', branch: 'wip/rung-native-operation-node', expectedMinutes: 75, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["J"],
    stackedOn: { start: "cf672c4f42ba80bb2b723e040476311d96a71e84", rungs: ["E", "J"] },
    title: "A native operation is a node of its own, and one table says which types cross",
    blurb: "the parser turns a native binding into an import of Java and a call under a made-up name that four later parts take apart again; the tree now holds a node with the helper and its types, and one table and one rule say which helper fits, on both paths.",
    section: P_SECTION,
    pointsToReport: [
      "A binding that is accepted now and was refused, or the other way round, beside the report's section 3.",
      "A message whose words change.",
      "Each of the team's methods that goes, with the place where its idea lives on.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-58",
      "F-298",
      "F-299",
      "ledger:849",
      "doc:explorations/perf-probes/native-node/REPORT.md#2. How a rung takes it",
      "doc:explorations/perf-probes/native-node/REPORT.md#3. The rows",
      "doc:explorations/perf-probes/native-node/REPORT.md#4. Decisions of piece 7",
      "doc:explorations/perf-probes/native-node/REPORT.md#8. For the record",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Both paths give the same answer.",
      "Where the first five pieces met run 1 of climb batch 45, and what stands there.",
      "Five places that git joined and that still needed an edit.",
      "What need not run again.",
      "What the curator decided of a binding, all of which stays.",
      "What the entry on the rewrite says today, which this piece makes false.",
      "Walk's words for a string that names no helper.",
      "The varargs binding, which closes by a refusal with its reason.",
      "Each file with the methods that change.",
      "Each row with its test and its failure on the old code.",
      "The rule, and what the probe decided.",
      "The corrections and the facts for your record.md.",
    ],
    checks: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-58",
      "F-298",
      "F-299",
      "ledger:849",
      "doc:explorations/perf-probes/native-node/REPORT.md#2. How a rung takes it",
      "doc:explorations/perf-probes/native-node/REPORT.md#3. The rows",
      "doc:explorations/perf-probes/native-node/REPORT.md#4. Decisions of piece 7",
    ] }

const M_ENTRY = { id: 'M', slug: 'rung-one-plan-of-a-class', path: '/home/user/fortress-one-plan-of-a-class', branch: 'wip/rung-one-plan-of-a-class', expectedMinutes: 110, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["P"],
    stackedOn: { start: "58f899385c987047358a30ccd2a8d559a21d5bda", rungs: ["E", "J", "P"] },
    title: "One plan of a class's methods in place of seven passes",
    blurb: "seven passes decide one after another which methods the class of a trait or an object holds, each with a gap that the next one fills, and some programs run a wrong body in silence (R-1688, R-1740): one plan decides it from the checker's index.",
    section: M_SECTION,
    pointsToReport: [
      "A method that a class lost or gained and that is in no group of the report's table.",
      "A program that is refused anew.",
      "Each of the team's methods that goes, with the place where its idea lives on: the report's section \"How far the switch is\" has the list.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-45",
      "ledger:1688",
      "ledger:1244",
      "ledger:1264",
      "ledger:1695",
      "doc:explorations/compile-ladder/plan-46/ask-720.md#What the piece does",
      "doc:Specification/basic/traits.tex#Method Declarations",
      "doc:Specification/advanced/overloading.tex#Declarations with Static Parameters",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The plan",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The rows that the switch closes",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The design of the switch",
      "doc:explorations/perf-probes/class-plan/REPORT.md#How far the switch is",
      "doc:explorations/perf-probes/class-plan/REPORT.md#Drafts of new rows",
      "doc:explorations/perf-probes/class-plan/REPORT.md#For FACTS",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Both paths give the same answer.",
      "Where the first five pieces met run 1 of climb batch 45, and what stands there.",
      "Five places that git joined and that still needed an edit.",
      "What need not run again.",
      "The choice is made on the arguments, and static parameters line up place by place.",
      "A wrong body in silence, which closes.",
      "Two methods that meet at an instance, which closes with a program at last.",
      "The hidden method beside an exported one, which stays.",
      "The method that an api does not declare, which closes but for one shape.",
      "The chain of three methods at which the order of the lines decides, which is step 1 here.",
      "What a type inherits and what overrides.",
      "Declarations are compared as they are written, over all their instances.",
      "What the plan is.",
      "Each row with its test, and those that stay open.",
      "The eleven decisions, with what is built of each.",
      "The failing runs, what was compared, and the team's code that goes.",
      "The rows for your record.md.",
      "The facts for your record.md.",
    ],
    checks: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-45",
      "ledger:1688",
      "ledger:1244",
      "ledger:1264",
      "ledger:1695",
      "doc:explorations/compile-ladder/plan-46/ask-720.md#What the piece does",
      "doc:Specification/basic/traits.tex#Method Declarations",
      "doc:Specification/advanced/overloading.tex#Declarations with Static Parameters",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The plan",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The rows that the switch closes",
      "doc:explorations/perf-probes/class-plan/REPORT.md#The design of the switch",
      "doc:explorations/perf-probes/class-plan/REPORT.md#How far the switch is",
    ] }

const A_ENTRY = { id: 'A', slug: 'rung-one-evaluator-of-arguments', path: '/home/user/fortress-one-evaluator-of-arguments', branch: 'wip/rung-one-evaluator-of-arguments', expectedMinutes: 70, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["M"],
    stackedOn: { start: "82d0ed8fd2bf8bc40038f755fb926562fcb15e66", rungs: ["E", "J", "P", "M"] },
    title: "One evaluator of a call's arguments in place of five methods",
    blurb: "five methods of the code generator evaluate the arguments of a call, each a little otherwise, and a field tells one what another left: one evaluator, asked with what the called method takes, and one rule for the cast.",
    section: A_SECTION,
    pointsToReport: [
      "A program whose operands ran in order and whose output changes.",
      "A class file that differs by more than casts and stack frames.",
      "Each of the team's methods that goes, with the place where its idea lives on.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-191",
      "F-640",
      "F-507",
      "ledger:1056",
      "ledger:1420",
      "doc:Specification/basic/expressions/operator-app.tex#Operator Applications",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#2. The evaluator",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#3. Decisions",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#4. The tests",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#6. For the coordinator",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Both paths give the same answer.",
      "Where the first five pieces met run 1 of climb batch 45, and what stands there.",
      "Five places that git joined and that still needed an edit.",
      "What need not run again.",
      "The code generator owns each value's representation.",
      "What casts a stored function or tuple.",
      "The arms that run in line.",
      "The generic operator at a tuple, which closes.",
      "The overloaded function as a value, whose other half this piece takes.",
      "An operator's operands are evaluated in parallel.",
      "What asks, what answers, and what is gone.",
      "What the probe decided.",
      "Each test with its failure on the old code.",
      "The rows, the corrections and the team's code that went.",
    ],
    checks: [
      "P-204",
      "P-210",
      "P-209",
      "doc:explorations/perf-probes/together/REPORT.md#8.1 What git reports",
      "doc:explorations/perf-probes/together/REPORT.md#8.2 What git does not show",
      "doc:explorations/perf-probes/together/REPORT.md#8.4 The runs of the five",
      "P-191",
      "F-640",
      "F-507",
      "ledger:1056",
      "ledger:1420",
      "doc:Specification/basic/expressions/operator-app.tex#Operator Applications",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#2. The evaluator",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#3. Decisions",
      "doc:explorations/perf-probes/one-evaluator/REPORT.md#4. The tests",
    ] }

const R_ENTRY = { id: 'R', slug: 'rung-run-time-alone', path: '/home/user/fortress-run-time-alone', branch: 'wip/rung-run-time-alone', expectedMinutes: 60, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["A"],
    stackedOn: { start: "9cee5640eeb3a22f704bc84d24d7a68d57b7c75e", rungs: ["E", "J", "P", "M", "A"] },
    title: "The run time without the compiler, and a result whose type is a union",
    blurb: "a compiled program loads a thousand classes of the compiler's syntax tree before its first line, and a function whose result is a union or an intersection does not load (R-365, R-1421, R-1562): the run time names no class of the compiler, and an instance's class is made by one function.",
    section: R_SECTION,
    pointsToReport: [
      "A class of the compiler that the run time still reaches in another way than by its name.",
      "A class file that changes beside the sixteen jars of the report's section 3.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.6 The three later pieces",
      "doc:explorations/perf-probes/together/REPORT.md#8.7 The runs of the three",
      "F-385",
      "F-521",
      "ledger:365",
      "ledger:1421",
      "ledger:559",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#4. R-1421",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#5. Defects",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#9. Decisions",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#10. For the record",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Where this piece met run 1, and what stands there.",
      "What need not run again.",
      "The fall-back that goes.",
      "The register of class headers, whose writer moves.",
      "The union result that does not verify, which closes.",
      "The captured overloaded function, which closes.",
      "The intersection that stays open, with its new cause.",
      "What moved, and what stamping is.",
      "The rule for a union in a template, and each test with its failure on the old code.",
      "The new row and the rows that stay.",
      "What the probe decided.",
      "The facts and the corrections for your record.md.",
    ],
    checks: [
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.6 The three later pieces",
      "doc:explorations/perf-probes/together/REPORT.md#8.7 The runs of the three",
      "F-385",
      "F-521",
      "ledger:365",
      "ledger:1421",
      "ledger:559",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#4. R-1421",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#5. Defects",
      "doc:explorations/perf-probes/runtime-alone/REPORT.md#9. Decisions",
    ] }

const S_ENTRY = { id: 'S', slug: 'rung-every-error', path: '/home/user/fortress-every-error', branch: 'wip/rung-every-error', expectedMinutes: 65, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["R"],
    stackedOn: { start: "595ec192c3e2168f306ae2def748a77e0e5e1c15", rungs: ["E", "J", "P", "M", "A", "R"] },
    title: "Every error of a compile",
    blurb: "the check ends at the first step that finds an error, and the code generator at the first declaration that it refuses, so a programmer repairs one error to learn of the next (R-1286, R-1292): the steps stand in a list, each with what it needs, and errors that only follow from another are left out.",
    section: S_SECTION,
    pointsToReport: [
      "An error that is told no more, beside the report's follow-ups.",
      "A test of the team's whose expected text changes, beside XXX0v.",
    ],
    briefing: [
      "P-148",
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.6 The three later pieces",
      "doc:explorations/perf-probes/together/REPORT.md#8.7 The runs of the three",
      "F-408",
      "F-42",
      "ledger:1286",
      "ledger:1292",
      "doc:explorations/perf-probes/all-errors/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/all-errors/REPORT.md#3. How the check goes on",
      "doc:explorations/perf-probes/all-errors/REPORT.md#4. The tests",
      "doc:explorations/perf-probes/all-errors/REPORT.md#5. What shows that nothing else changed",
      "doc:explorations/perf-probes/all-errors/REPORT.md#8. Decisions",
      "doc:explorations/perf-probes/all-errors/REPORT.md#7. For the record",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Where this piece met run 1, and what stands there.",
      "What need not run again.",
      "The held ties, which go.",
      "How the check stops today, which this piece makes false.",
      "The call that is told in place of its cause, which closes.",
      "The error that was never reached, which closes.",
      "Each file with what changes in it, and what stays open.",
      "The stages, what each needs, and what counts as a follow-up.",
      "Each test with its failure on the old code, and four tests whose expected text changed.",
      "What need not run again.",
      "What the probe decided.",
      "The rows and the corrections for your record.md.",
    ],
    checks: [
      "P-148",
      "P-204",
      "P-210",
      "doc:explorations/perf-probes/together/REPORT.md#8.6 The three later pieces",
      "doc:explorations/perf-probes/together/REPORT.md#8.7 The runs of the three",
      "F-408",
      "F-42",
      "ledger:1286",
      "ledger:1292",
      "doc:explorations/perf-probes/all-errors/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/all-errors/REPORT.md#3. How the check goes on",
      "doc:explorations/perf-probes/all-errors/REPORT.md#4. The tests",
      "doc:explorations/perf-probes/all-errors/REPORT.md#5. What shows that nothing else changed",
      "doc:explorations/perf-probes/all-errors/REPORT.md#8. Decisions",
    ] }

const F_ENTRY = { id: 'F', slug: 'rung-parts-that-fit', path: '/home/user/fortress-parts-that-fit', branch: 'wip/rung-parts-that-fit', expectedMinutes: 80, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["S"],
    stackedOn: { start: "9960657417b1416aaa94aaccf6b8f0895e25c774", rungs: ["E", "J", "P", "M", "A", "R", "S"] },
    title: "What a component publishes of its classes, and a run that refuses parts that do not fit",
    blurb: "a class file depends on which jars happen to lie in the cache (R-1610), a run starts parts that were not made for each other, and since the store came the imported components are not initialized before run, so a program can stop for good: a component publishes its classes' headers, a run checks its parts, and a build empties no cache.",
    section: F_SECTION,
    pointsToReport: [
      "A program that is refused at its start and that ran before.",
      "A step of a script or of the gate that counted on empty caches.",
      "How much a worktree's two caches folders hold after your builds.",
    ],
    briefing: [
      "P-204",
      "P-211",
      "P-200",
      "F-100",
      "F-589",
      "F-348",
      "ledger:1610",
      "ledger:1797",
      "doc:explorations/perf-probes/together/REPORT.md#8.8",
      "doc:explorations/perf-probes/together/REPORT.md#8.9",
      "doc:explorations/reviews/batch-45-review.md#1.2",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#3. The check at",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#4. Decisions",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#5. Evidence",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#6. What I found",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#8. For the record",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "An incremental build is right by design, and nothing is cleared in place of a repair.",
      "One register answers for the common class of two classes, with the exception that this piece names.",
      "What the entry on the build and the caches says today, which this piece makes false.",
      "What the name of a kept result covers, and what a run judges.",
      "The start that initializes the imported components, which holds again.",
      "The class file that depends on the order of two compiles, which closes.",
      "The program that stops for good, which closes.",
      "Where this piece met the eight, and six things that git does not show.",
      "What need not run again.",
      "The program that stops for good on the landed code.",
      "Each file with what changes in it.",
      "What fits, the message, and what a start costs.",
      "What the probe decided, and the two defaults that the curator hears of.",
      "Each test with its failure on the old code.",
      "How much the caches grow.",
      "The rows and the facts for your record.md.",
    ],
    checks: [
      "P-204",
      "P-211",
      "P-200",
      "F-100",
      "F-589",
      "F-348",
      "ledger:1610",
      "ledger:1797",
      "doc:explorations/perf-probes/together/REPORT.md#8.8",
      "doc:explorations/perf-probes/together/REPORT.md#8.9",
      "doc:explorations/reviews/batch-45-review.md#1.2",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#1. What the branch brings",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#3. The check at",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#4. Decisions",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#5. Evidence",
      "doc:explorations/perf-probes/facts-fields/REPORT.md#6. What I found",
    ] }

const C_ENTRY = { id: 'C', slug: 'rung-place-and-form', path: '/home/user/fortress-place-and-form', branch: 'wip/rung-place-and-form', expectedMinutes: 90, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], finishedPatch: true, landsOnlyWith: ["S"],
    stackedOn: { start: "5cde83ba8ec84c249edddbc17dedb71388e84e92", rungs: ["E", "J", "P", "M", "A", "R", "S", "F"] },
    title: "Whoever compiles an expression says what is wanted, and is told what was left",
    blurb: "the code generator leaves each value on the stack and whoever asked casts it, by eight functions with a rule each, so a branch, a try or a closure can lack its cast or its stack (R-322, R-526), and a call over a branch of pairs runs the wrong function in silence: one function converts what was left into what is wanted.",
    section: C_SECTION,
    pointsToReport: [
      "A cast that a class file lost and that a verifier or a caller needs.",
      "A call that runs another declaration than on the base build, beside those of BranchesCoercedAtArgument and JoinConvertedBesideWiderDeclaration.",
      "Each of the team's methods that goes, with the place where its idea lives on.",
    ],
    briefing: [
      "P-204",
      "P-210",
      "P-209",
      "P-191",
      "P-173",
      "F-377",
      "F-640",
      "ledger:322",
      "ledger:526",
      "ledger:1796",
      "ledger:1705",
      "doc:explorations/perf-probes/together/REPORT.md#8.10",
      "doc:explorations/perf-probes/together/REPORT.md#8.11",
      "doc:explorations/perf-probes/together/REPORT.md#8.12",
      "doc:explorations/reviews/batch-45-review.md#1.1",
      "doc:Specification/basic/conversions-coercions.tex#Coercion Resolution",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#2. The form of the visitor",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#3. The decisions",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#4. The function that converts",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#5. The proof",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#6. The rows",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#11. What is open",
    ],
    reasons: [
      "Each decision of the compiler in one place.",
      "The team's code is studied and kept, and when a piece may go.",
      "Both paths give the same answer.",
      "The code generator owns each value's representation.",
      "A numeral beside a value takes its type, which says which of two declarations a call of pairs runs.",
      "What casts an arm of a conditional.",
      "What casts a stored function or tuple.",
      "The atomic block as an argument, which closes.",
      "The try as an operand, which closes.",
      "The wrong declaration for a branch of pairs, which closes.",
      "The written pair of numerals whose choice stays wrong.",
      "Where this piece met the nine, and what of run 1 it takes the place of.",
      "The rows.",
      "What need not run again.",
      "The wrong declaration on the landed code, call by call.",
      "Which declaration such a call runs.",
      "The 28 kinds of expression, each one method.",
      "What the probe decided.",
      "When a cast comes.",
      "What need not run again.",
      "Each test with its failure on the old code, and the drafts for your record.md.",
      "What stays open, and for whom.",
    ],
    checks: [
      "P-204",
      "P-210",
      "P-209",
      "P-191",
      "P-173",
      "F-377",
      "F-640",
      "ledger:322",
      "ledger:526",
      "ledger:1796",
      "ledger:1705",
      "doc:explorations/perf-probes/together/REPORT.md#8.10",
      "doc:explorations/perf-probes/together/REPORT.md#8.11",
      "doc:explorations/perf-probes/together/REPORT.md#8.12",
      "doc:explorations/reviews/batch-45-review.md#1.1",
      "doc:Specification/basic/conversions-coercions.tex#Coercion Resolution",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#2. The form of the visitor",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#3. The decisions",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#4. The function that converts",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#5. The proof",
      "doc:explorations/perf-probes/place-and-form/REPORT.md#6. The rows",
    ] }

const RUNGS = [E_ENTRY, J_ENTRY, P_ENTRY, M_ENTRY, A_ENTRY, R_ENTRY, S_ENTRY, F_ENTRY, C_ENTRY]
const BATCH_INTRO = "This run is climb batch 46, of the record CLIMB-BATCH-46.md: nine finished pieces of the clean-up of the compiled path. A probe has designed, built and tried each, and all have run together. Nobody designs one again.\n\n**The stack.** The pieces edit the same methods, so they were merged one on another: explorations/perf-probes/together/REPORT.md, section 8. They stand on the batch's base as commits, in this order: E 66e152e8aa370f5d3a9ae4f2db2f44f10cc04b84, J cf672c4f42ba80bb2b723e040476311d96a71e84, P 58f899385c987047358a30ccd2a8d559a21d5bda, M 82d0ed8fd2bf8bc40038f755fb926562fcb15e66, A 9cee5640eeb3a22f704bc84d24d7a68d57b7c75e, R 595ec192c3e2168f306ae2def748a77e0e5e1c15, S 9960657417b1416aaa94aaccf6b8f0895e25c774, F 5cde83ba8ec84c249edddbc17dedb71388e84e92, C 3442966af2f39353e9af1108c393dbcdac83d487. A rung's branch starts at the commit before its own. Its tree holds the pieces beneath, and its change is its own piece. On the tree of all of them a whole gate has run, before the last mends: explorations/compile-ladder/plan-46/before-the-launch.md says what it found, what was mended, and what ran on the tree with the mends.\n\n**Your patch** is one commit, which your section names. This writes it as two files, in your tree:\n\n    bash explorations/compile-ladder/plan-46/manifest/patch46.sh <commit> tmp/$SLUG\n\nAfter both, git diff <commit> -- ProjectFortress Library default_repository/configuration prints nothing. If you change a line of the patch, say which, and why.\n\n**The tests of a patch** were seen to fail on the code before climb batch 45. That batch has repaired some of the same rows in another way. So on the base build such a test can pass. Your section names those that are known. Every other new test fails there, or you say why not. The harness runs the old code for you: explorations/coordinator/tools/old-fortress.sh with junit and the .test files.\n\n**A fault in a piece beneath yours** belongs to that piece's rung. Your report names it with the program that shows it. Mend it only if your own piece brings it out.\n\n**Files under explorations/coordinator/.** Some patches change tools there, M a list, J, S and F scripts, S also deletes some. These are the rungs' own, though rung.md keeps the folder from a rung.\n\n**Where to look.** A section names under these words what the merges have shown to be delicate. It is not the list of what can be wrong. Two readings before the launch, of M and of C, found both sound in their design, and wrong at rare shapes that no program of the tree has, without an error. The gate had seen one of them, and no test and no comparison of class files any. The programs that found them took a construct at every shape that the language allows: generic beside plain, at a bound, at an instance, inherited, in another component, one nested in the other.\n\n**What stands.** What the sections of the reports on their runs list has run, on the tree of all pieces or on a neighbour of it. The search that rung-patch.md asks for, the gated programs that hold a construct which the patch changes, is made too: the gate before the launch ran every gated program on the tree of all pieces. So a worker runs the tests of the patch and what \"Checks left\" names. A skeptic runs programs of their own. The checker's time has been looked at before the launch: nobody times. The curator's target for it is P-212: a skeptic who reads in a change of the checker a work that grows with the declarations of one name, reports it by P-212.\n\n**For the gather.** The order is the stack's. With every piece approved, git diff 3442966af2f39353e9af1108c393dbcdac83d487 -- ProjectFortress Library shows the skeptics' repairs and nothing else. Two patches then meet only where a skeptic changed a line that a later piece changes too: there both intentions hold, and the later piece's form of the line is the frame. S deletes tools/after-repair/stages-fit.sh and the patched copies that it asked about. If S is not in the run's tree, run that script after the last patch, and refresh what it calls stale. Leave the branch wip/climb-batch-46-stack alone."
// =========================== END MANIFEST ==================================
// The lanes: one for each CPU (args.lanes, else this machine's 4); how they run is at the scatter, below.
const LANES = (args && Number.isInteger(args.lanes) && args.lanes > 0) ? args.lanes : 4
// For a resume after the stop before the gather (below). args.mended: ids of rungs that were dropped or stopped and that the
// coordinator has had mended on their branches since: they count as approved. args.gatherAnyway: the approved rungs go on alone.
const MENDED = (args && Array.isArray(args.mended)) ? args.mended : []
const GATHER_ANYWAY = !!(args && args.gatherAnyway)
// args.answered: ids of rungs that waited for the curator, each in line with his answer on its branch: they wait no longer.
const ANSWERED = (args && Array.isArray(args.answered)) ? args.answered : []
ANSWERED.forEach(id => { if (!RUNGS.some(r => r.id === id)) throw new Error('args.answered names no rung of this run: ' + id) })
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
    pointsReached: lastOn(r).pointsReached || [] }, r.mendedByHand ? { mendedByHand: r.mendedByHand } : {})))]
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
const gateBrief = (name, expectedChecker, specData, told) => brief('the gate', ['main-tree.md', 'gate.md'],
  { GATE: name }, [
  ['What this batch adds to the steps', '- Step 4, testSpecData: ' + specData + '.\n- Step 8, CHECKER_DECLARED: ' + checkerDeclared(expectedChecker)],
  told && told.part && ['Only some steps run again', 'A repair changed the tree, and its judge ruled what it can reach. Run again, by gate.md, "When only some steps run again": ' + (told.part.steps.join(', ') || 'none of the steps below the build') + '.\n\nThe others stand as they ran. Each has a line for the summary, tab-separated as it is here:\n\n' + told.part.stand.map(x => ['# stands', x.step, x.gate, x.head, x.why].join('\t')).join('\n')],
  told && told.cleared.length > 0 && ['Red lines of the gate before, which its judge cleared', json(told.cleared)],
  told && told.answered.length > 0 && ['Red lines of the gate before, which a repair\'s own run answers', json(told.answered)]])
// red: the gate's red lines, { n, text }. holding: the points that stand open and that a repair can settle.
const repairBrief = (kind, decision, red, holding) => brief('repair on the merged tree, for the ' + kind, ['main-tree.md', 'repair.md'], { KIND: kind }, [
  ['The ruling, for the ' + kind, json(decision)],
  red.length > 0 && ['The gate\'s red lines', red.map(l => l.n + '. ' + l.text).join('\n')],
  holding.length > 0 && ['Points that stand open', 'Each is a step against a decision on record that a later commit can take back.\n\n' + json(holding.map(h => ({ id: h.id, from: h.from, point: h.s.point, evidence: h.s.evidence })))],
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
  staysOpen: FLAG('true only for a step taken that cannot be undone, or that acts against a decision on record'),
  cannotBeUndone: FLAG('with staysOpen: true if no later commit can take the step back; else false') }, ['point', 'evidence', 'staysOpen', 'cannotBeUndone'])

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
  ruling: TEXT('what is really the case, and what each side had right'), forCurator: FOR_CURATOR, summary: TEXT('at most 10 lines'),
  curatorsStep: FLAG('with stop: the question is a step that cannot be undone, or that acts against a decision on record; else false') }, more), ['decision', 'instructions', 'ruling', 'summary', 'curatorsStep'])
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
const OUTSIDE = LIST('every path that your own commits changed and that is not under explorations/, or that the gate reads there (main-tree.md names them); empty if none')
const GATHER_SCHEMA = OF({
  headBefore: TEXT('the hash that tmp/gather/head-before-batch-' + BATCH + ' holds'), head: TEXT('HEAD when you finish, pushed'),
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
  curatorItems: ROUTED, headBefore: TEXT('the hash before your first commit'), headAfter: TEXT('the hash after your last'), pathsChanged: LIST('every path that your own commits changed, each as git show --name-only prints it'),
  reached: LIST('every line that tests-reached.py printed, each with its tabs; empty if you changed no test file'),
  testRuns: LIST_OF('each run that repair.md, "What runs again after you", asks of you; empty if none', { how: ENUM(['walk', 'compiled', 'step7', 'demo', 'stage']), test: TEXT('as tests-reached.py names it; a demo by its path; a stage as step 7, checker count, distance or class check'), verdict: ENUM(['pass', 'fail']), lines: TEXT('the command and its verdict') }),
  countChanges: LIST_OF('for each row of the gate\'s summary whose number of tests your commits change; empty if none', { suite: TEXT('the row, as system-0/SystemJUTest'), by: { type: 'integer' }, why: TEXT() }),
  answered: LIST_OF('each red line that a passing run of yours answers, that named a test which the ruling had you take away, or that a ledger row on a demo answers; empty if none', { line: { type: 'integer' }, test: TEXT('the test of that run, or the path of the test taken away'), row: { type: 'integer', description: 'only for a demo that nobody knows how to respell: the ledger row that names it' } }, ['line']),
  gateAgain: LIST_OF('each step of the gate that the ruling lets stand and that your commits can reach all the same; empty if none', { step: ENUM(GATE_STEPS), why: TEXT('what of it they reach') }),
  rowsOwed: LIST_OF('each ledger row that your commit fixes; empty if none', { row: { type: 'integer' }, test: TEXT('as ledger.py close --test takes it') }),
  openSettled: LIST_OF('one entry for each point of your message that stands open, if it has any', { id: TEXT(), settled: FLAG('the repaired tree keeps the decision again'), evidence: TEXT('the command and the lines that show it, or why not') }),
}), ['slug', 'landed', 'stopped', 'filesChanged', 'pointsReached', 'summary', 'headBefore', 'headAfter', 'pathsChanged', 'reached', 'testRuns', 'countChanges', 'answered', 'gateAgain', 'rowsOwed', 'openSettled'])

const COMMIT_SCHEMA = OF({
  mainHead: TEXT(), pushed: LIST('the refs that ls-remote shows at HEAD; empty if the push failed'), cleanedUp: LIST(''),
  microgptWalk: TEXT('the lines VERDICT and rc= of the three programs, or why the check did not end'), untested: LIST('each path of code that changed after the gate\'s run and that your message does not list; empty if none'),
  candidatesRouted: LIST('each program of the kind candidate that failed in step 7, with its reason and its ledger row; empty if none'),
  skillTouched: LIST('each path under .claude/ that a commit of the batch changed; empty if none'), summary: TEXT() }, ['mainHead', 'pushed', 'microgptWalk', 'untested', 'candidatesRouted', 'skillTouched', 'summary'])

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

// Whoever commits pushes at once (the curator's rule of August, and of 2026-12-28), and a batch lands and is repaired
// afterwards (5b86db56-5aab, 2026-09-29). One thing waits for his go, by the text that he approved on 2026-11-07
// (761870a5-4a17): a step that cannot be undone, or that acts against a decision on record. What waits is the rung that took
// it, on its pushed branch, with the rungs that land only with it (waitsOnHim, below). All others land (his yes of
// 2027-01-02). One that the review or a repair reports later stands open and holds nothing, since the merged code is pushed
// by then: the landing writes it into the record, and the result names it for the coordinator, who tells the curator at
// once and has it repaired by the next commit. These points are read from the review and the repairs on the
// merged tree; an entry that is not an object with a boolean staysOpen stays open too. Each repair on the
// merged tree, in order, is given the points that are still open and can be undone (cannotBeUndone
// false), each by its id, and returns in openSettled whether it settled each, with the evidence: a
// point a landed repair settled with evidence is closed. One that cannot be undone, or is not
// marked false, is never dropped.
const isOpen = (s) => !(s && typeof s === 'object' && typeof s.staysOpen === 'boolean') || s.staysOpen
const undoable = (s) => !!(s && typeof s === 'object' && s.cannotBeUndone === false)
// What a rung reported that still stands: who worked last on it lists that whole (every-role.md, "What you may decide").
// After a repair round that is its worker, else its skeptic.
const lastOn = (r) => ((r.repaired || !r.verdict) ? r.worker : r.verdict) || {}
const standingIn = (r) => ANSWERED.includes(r.rung) ? [] : [].concat(lastOn(r).pointsReached || []).filter(isOpen)
function openState(review, repairs) {
  const points = []
  const add = (fromOf, list) => [].concat(list === undefined || list === null ? [] : list).filter(isOpen)
    .forEach(s => points.push({ id: 'open.' + (points.length + 1), from: fromOf(s), s }))
  if (review) add(s => (s && s.rung) || 'review', review.pointsReached)
  for (const k of Object.keys(repairs || {})) {
    const rp = repairs[k]
    if (!rp) continue
    const given = points.filter(h => !h.settledBy && undoable(h.s))
    if (rp.landed === true && rp.stopped !== true && Array.isArray(rp.openSettled)) for (const a of rp.openSettled) {
      const h = a && a.settled === true && typeof a.evidence === 'string' && a.evidence.trim() && given.find(g => g.id === String(a.id).trim())
      if (h) { h.settledBy = k; h.settledEvidence = a.evidence.trim() }
    }
    add(() => k, rp.pointsReached)
  }
  return points
}
const openLine = (h) => h.from + ': ' + ((h.s && h.s.point) || String(h.s)) + ((h.s && h.s.evidence) ? ' (' + h.s.evidence + ')' : '')
// The points a repair on the merged tree is given: those that are open before it and can be undone.
const settleable = (review, repairs) => openState(review, repairs).filter(h => !h.settledBy && undoable(h.s))
const openAfter = (review, repairs) => openState(review, repairs).filter(h => !h.settledBy).map(openLine)
const openSettledBy = (review, repairs) => openState(review, repairs).filter(h => h.settledBy)
  .map(h => openLine(h) + ', settled by ' + h.settledBy + ': ' + h.settledEvidence)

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
function landingBrief(gather, record, gate, openPoints, after, repairs, cleared) {
  const owed = closesOwedOf(repairs)
  return brief('the landing', ['main-tree.md', 'landing.md'], { FROM: batchFrom(gather), TESTED: isHash(gate.testedHead) ? gate.testedHead.trim() : gather.head }, [
    ['Points that stand open', openPoints.length ? 'They hold back no push. Write them into RECORD.md:\n\n' + openPoints.map(h => '- ' + h).join('\n') : 'None.'],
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

// A rung that stopped before such a step has a judge's stop that says so. Its work is finished on its branch once he has answered.
const isCuratorsStop = (d) => !!d && d.decision === 'stop' && d.curatorsStep === true
const stoppedForHim = (r) => r.state === 'stopped' && isCuratorsStop(r.judge)
for (const id of MENDED.concat(ANSWERED.filter(id => byId[id] && stoppedForHim(byId[id])))) if (byId[id] && !isApproved(byId[id]))
  byId[id] = Object.assign({}, byId[id], { state: 'approved-after-repair', mendedByHand: 'it was ' + byId[id].state + ' in this run, and was mended on its branch before the run went on' })
const reported = RUNGS.map(r => byId[r.id]).filter(Boolean)
// A rung with a step that waits for the curator stays on its branch, and applyLandsOnlyWith takes along what lands only with it.
const waitingIn = (r) => isApproved(r) ? standingIn(r).map(s => openLine({ from: r.rung, s })) : stoppedForHim(r) ? [r.rung + ': ' + r.judge.summary] : []
const waitsOnHim = (r) => waitingIn(r).length > 0
const rungs = applyLandsOnlyWith(reported.map(r => waitsOnHim(r) ? Object.assign({}, r, { state: 'waits-for-curator', approvedAs: r.state,
  withheldReason: 'waits for the curator: ' + waitingIn(r).join('; ') }) : r), RUNGS)
const heldBy = [].concat.apply([], reported.map(waitingIn))
const approved = rungs.filter(isApproved)
const notLanded = rungs.filter(r => !isApproved(r))
const withheld = rungs.filter(r => r.state === 'withheld')
if (withheld.length) log('Withheld by landsOnlyWith: ' + withheld.map(r => r.withheldReason).join('; '))
const approvedEntries = RUNGS.filter(m => approved.some(a => a.rung === m.id))
const expectedChecker = {
  counts: approvedEntries.filter(m => m.expectedCheckerCount !== undefined).map(m => m.id + ': ' + m.expectedCheckerCount),
  crashes: approvedEntries.filter(m => m.expectedCheckerCrash !== undefined).map(m => m.id + ': ' + m.expectedCheckerCrash),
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
if (heldBy.length) {
  const ids = reported.filter(waitsOnHim).map(r => r.rung)
  report.heldBy = heldBy
  log('For the curator, at once: ' + ids.join(', ') + ' and what lands only with it stay on their pushed branches, for ' + heldBy.length + ' step(s) that cannot be undone or act against a decision on record: ' + heldBy.join('; ')
    + '. The other rungs land. Once he has answered, a resume before the gather takes args.answered ' + JSON.stringify(ids) + '; later the branch lands with the next run')
}

const rungItems = [].concat.apply([], rungs.map(curatorItemsOf))
const routers = []
const mergedItems = []
function curatorStatus() {
  const routed = routedIds(routers)
  return rungItems.concat(mergedItems).map(i => Object.assign({}, i, { inPlan: routed.has(i.id) }))
}
const finish = (extra) => Object.assign(report, { forCurator: curatorStatus() }, extra)

// Where rungs stand one on another, one that is dropped near the bottom takes most of the run along. The gate, the record and
// the landing would then be paid for the few beneath it. So the run ends here, with every branch pushed. A rung that waits for
// the curator ends no run, however many it takes along: the rest lands (his yes of 2027-01-02).
const withoutWaiting = applyLandsOnlyWith(reported.map(r => waitsOnHim(r) ? Object.assign({}, r, { state: 'approved' }) : r), RUNGS)
const takenAlong = withoutWaiting.filter(r => r.state === 'withheld')
if (takenAlong.length * 2 > RUNGS.length && !GATHER_ANYWAY) {
  const fallen = RUNGS.map(m => withoutWaiting.find(r => r.rung === m.id) || { rung: m.id, state: 'did not report' }).filter(r => r.state !== 'withheld' && !isApproved(r))
  log(takenAlong.length + ' of ' + RUNGS.length + ' rungs are withheld, by ' + fallen.map(r => r.rung + ' (' + r.state + ')').join(', ') + '. The run stops before the gather. Mend that rung on its branch, then resume with args.mended ' + JSON.stringify(fallen.map(r => r.rung))
    + ' beside the launch\'s args' + (approved.length ? '; or land ' + approved.map(r => r.rung).join(', ') + ' alone, with args.gatherAnyway' : ''))
  return finish({ landed: false, reason: 'more than half of the rungs are withheld by ' + fallen.map(r => r.rung).join(', ') })
}
if (approved.length === 0) {
  log('No rung approved; nothing to gather. ' + rungs.map(r => r.rung + ': ' + r.state).join(', '))
  return finish({ landed: false, reason: heldBy.length ? 'every approved rung waits for the curator' : 'no rung approved' })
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
const gateRun = callAgent(gateBrief('gate', expectedChecker, specData), { label: 'gate', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
gateRun.catch(() => null)
// No batch lands without its record. If its writer returns nothing three times, the gate is let come to its end, and the run
// stops there, with the merged code on GitHub and the batch not landed; a resume goes on here.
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
// A judge of the merged tree that stops for a step that is the curator's stops no landing, since the code is pushed: the step
// stands open, and he hears of it at once.
const stoodOver = []
function landsOver(kind, d) {
  if (!isCuratorsStop(d)) return d
  stoodOver.push('judge:' + kind + ': ' + d.summary)
  log('For the curator, at once: ' + stoodOver[stoodOver.length - 1] + '. The batch lands with it')
  return Object.assign({}, d, { decision: 'land' })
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
  const g = await callAgent(gateBrief(name, expectedChecker, specData, { part, cleared, answered }), { label, phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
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
  const decision = landsOver('review', reviewDecision)
  if (decision && decision.decision === 'land') {
    log('The review\'s judge ruled land: its ' + strings(decision.instructions).length + ' step(s) of tests and records go to the next batch, listed for the curator (' + BATCH_DIR + '/JUDGE-review.md); no repair runs')
    report.reviewRouted = { findings: routedFindings.concat(strings(review.blockingCode)), instructions: strings(decision.instructions), ruling: BATCH_DIR + '/JUDGE-review.md' }
    mergedItems.push(...numbered('judge-review-land', decision.instructions))
  } else if (!decision || decision.decision !== 'repair') {
    return finish({ landed: false, reason: 'review blocking, judge did not order a repair' })
  } else {
    const rr = await callAgent(repairBrief('review', decision, red, settleable(review, {})), { label: 'repair:review', phase: 'Review', schema: MERGED_REPAIR_SCHEMA, model: OPUS })
    report.repairReview = rr
    routers.push(rr)
    if (!rr || rr.stopped || rr.landed === false) {
      log('The review\'s repair ' + (!rr ? 'returned nothing' : rr.stopped ? 'stopped (' + (rr.stopReason || 'no reason given') + ')' : 'did not land') + ': its code finding(s) go to the next batch as review-unrepaired, listed for the curator')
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
const noWord = []     // red lines that a judge landed the batch over without a word on them: they stand open
// What a ruling leaves red. With land nothing is left: a line without a proof goes to the coordinator, and stands open.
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
  const decision = landsOver(kind, await callAgent(judgeTreeBrief(kind, gate, red, repairsBefore()), Object.assign({ label: 'judge:' + kind, phase: 'Judge', schema: GATE_JUDGE_SCHEMA }, judgeTier(ruled)), true))
  ruled = decision
  report[kind + 'Judge'] = decision
  mergedItems.push(...numbered('judge-' + kind, decision.forCurator))
  if (decision.decision !== 'repair' && decision.decision !== 'land') return finish({ landed: false, reason: 'gate red, and its judge ruled ' + decision.decision })
  const before = cleared.length
  red = clearBy(decision, red)
  if (cleared.length > before) log('The judge cleared ' + (cleared.length - before) + ' red line(s), with proof: ' + cleared.slice(before).map(c => c.line).join('; '))
  if (decision.decision === 'land') break
  const rg = await callAgent(repairBrief(kind, decision, red, settleable(review, byLabel())), { label: 'repair:' + kind, phase: 'Gate', schema: MERGED_REPAIR_SCHEMA, model: OPUS })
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
const openPoints = openAfter(review, mergedRepairs).concat(stoodOver, noWord.map(l => 'the gate was red on "' + l + '", and its judge let the batch land without a word on that line'))
const openSettled = openSettledBy(review, mergedRepairs)
if (openSettled.length) log('Settled by a repair on the merged tree: ' + openSettled.join('; '))
if (openPoints.length) log('Open after the landing: ' + openPoints.length + ' step(s) that cannot be undone or still act against a decision on record, for the curator: ' + openPoints.join('; '))
const commit = await callAgent(landingBrief(gather, record, gate, openPoints, afterGate, treeRepairs, cleared), { label: 'commit', phase: 'Commit', schema: COMMIT_SCHEMA, model: OPUS })
report.commit = commit
// A batch writes no skill text (skills-agenda-audit.md): a path under .claude/ that the batch's own
// commits changed, from the gather's start to the commit stage's head, is listed for the coordinator,
// and holds nothing. A path that command cannot print, one not under .claude/, makes no item.
const touched = strings(commit && commit.skillTouched).map(repoPath).map(p => p.startsWith(MAIN + '/') ? p.slice(MAIN.length + 1) : p).filter(p => p.startsWith('.claude/'))
if (commit) mergedItems.push(...numbered('skill-touched', touched.map(p => 'The batch changed ' + p + ', though a batch writes no skill text: only the skill writer edits the skills, after the landing.')))
// Each of the three quick programs prints "VERDICT: n PASS, 0 FAIL of n -- ALL PASS" when it passes. Anything
// else, a failing check, a run cut off or refused, is listed for the coordinator; it holds nothing.
const mgPassed = (t) => typeof t === 'string' && (t.match(/-- ALL PASS/g) || []).length >= 3 && !/-- FAILED|rc=[1-9]/.test(t)
if (commit && !mgPassed(commit.microgptWalk)) mergedItems.push(...numbered('microgpt-walk', ['The microGPT walk check on the landed tree did not show all three quick programs passing: ' + ((commit.microgptWalk || '').trim() || 'no lines returned')]))
// The compiled check of the same three programs, which the gate runs beside its suites, is told in the same way: the item
// names each failing program's first wall, as its rc= line gives it.
if (commit && !mgPassed(gate.microgptCompiled)) mergedItems.push(...numbered('microgpt-compiled', ['The gate\'s compiled microGPT check did not show all three quick programs passing; each failing program\'s first wall is the wall: segment of its rc= line: ' + ((gate.microgptCompiled || '').trim() || 'no lines returned')]))
mergedItems.push(...numbered('near-the-limit', strings(gate.nearTheLimit).map(l => 'The compile of a program came near its limit of 120 seconds, which is there to catch a compiler that gets slower: ' + l)))
const untested = strings(commit && commit.untested)
if (untested.length) openPoints.push('code changed after the gate\'s run that no run answers for: ' + untested.join(', '))
if (untested.length) log('Open after the landing: ' + openPoints[openPoints.length - 1])
return finish({ landed: !!(commit && commit.pushed && commit.pushed.length), openPoints, openSettled, afterGate, microgptWalk: commit && commit.microgptWalk, microgptCompiled: gate.microgptCompiled })
