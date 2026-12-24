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
// then 1). args.base and args.baseBuild may not. This file may differ from the launch's where it changes no message of an agent that is to be kept: tools/workflow-replay.js RUN_ID says so before the resume. The files of batch-roles/ may be corrected, since only their names are in a message.

export const meta = {
  name: 'climb-batch-44b',
  description: 'Climb batch 44, run 2 of 2: ten repairs, among them pairs, sizes, fields and = by exact value',
  phases: [
    { title: 'Disk', detail: 'df -P /home/user read before the scatter; under the floor of 1.5 G a rung and 4 G for the main tree, the run stops before any rung starts' },
    { title: 'Rung', detail: 'the rung done from its goal, test first where a program can observe it, in its own seeded worktree, committed and pushed to its wip/ branch as it goes' },
    { title: 'Skeptic', detail: 'the rung checked by reading and by programs of its own on the old and new code; what it finds it fixes, test first where a program can observe the fix\'s goal, and it marks a fix contested when nothing on record settles it' },
    { title: 'Judge', detail: 'Opus for a first ruling, Fable for a second on the same rung or tree: only on a contested fix, a refusal, a worker that stopped, a blocking review or a red gate' },
    { title: 'Gather', detail: 'each approved rung applied to main in one commit, and the merged code built' },
    { title: 'Record', detail: 'beside the gate, the facts, the ledger, the specification\'s sentences and the plan brought in line with what landed' },
    { title: 'Review', detail: 'after the record, beside the gate: the merged diff, the skeptics\' fixes and the record read as a whole, once' },
    { title: 'Gate', detail: 'compileAll and both libraries, incrementally; the suites at four threads, the atomic runs, the interpreter\'s suite on the compiled path; beside them, one after another, the distance, the libraries from nothing and compared, the checker count, microGPT compiled, the demos' },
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
// Generated by explorations/compile-ladder/plan-44/manifest/gen44.py --run 2 from
// CLIMB-BATCH-44.md and lists44.py; check44.js checks it.
// Climb batch 44b: rungs P, A, F, Z, G, W, M, E, B, K, the manifest's order.
// Per rung: phase is read by the record-landing, not by this script; expectedMinutes
// orders the start only.
// ===========================================================================

const BATCH = '44b'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-44.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-44/manifest/lists44.py'

const P_SECTION = [
"**Wrong today,** compiled; the interpreter is right in each case. The programs are in explorations/compile-ladder/plan-44/probes/.",
"",
"    println(<|(1, 2), (3, 4)|>[1])          prints 4, and (3,4) in the interpreter",
"    p = (1, 2) ; println(p)                 prints 2",
"    show(p)   for show(x: Any): String      gets the ZZ32 2, not a pair",
"    h(p)      for h: Any -> String = show   IncompatibleClassChangeError",
"    t.n(p)    for a trait's n(x: Any)       IncompatibleClassChangeError",
"    f((k, k)), f(())   for f(x: Any)        stop the code generator",
"",
"The first five lines compile without an error. R-1166, R-1080 and R-1679 hold the first three and the last. The function type and the dotted method were found by this planning. A pair in a try with a catch also fails the JVM's verification (one_library_tests/XXXOneLibraryTryIgnorePair).",
"",
"**Right after.** Every line does what the interpreter does. A tuple type is a subtype of Any (Specification/basic/types-vals-vars.tex, \"Tuple Types\"), and () is a value.",
"",
"**What is known.** CodeGen.evalArg (compiler/codegen/CodeGen.java:9402) spreads a tuple by the type of the argument, whatever the parameter's type is; for a tuple that is written out it does nothing, with the comment \"Passed to Any, probably.\"; and it puts nothing on the stack for a written (). A generic function, g[\\T\\](x: T), gets the pair right today. The dotted call has a case for a method that takes a tuple as one value (callTakesTupleBoxed, :8997), which a parameter of type Any does not meet. A function that is called with a pair and declared twice, f(x: Any) and f(a: ZZ32, b: ZZ32), must still run the second (F-378 has the convention of tuples).",
"",
"**The tests.** The four expected failures become plain tests: compiler_tests/XXXPairCallAtAnyCompiled with its companion PairCallAtAnyCompiledLink.test, XXXTupleArgumentAtAnyCompiled, XXXVoidArgumentAtAnyCompiled, and one_library_tests/XXXOneLibraryTryIgnorePair with OneLibraryTryIgnorePairLink.test. New: the line with the list, which needs the one library; the function type; the dotted method on a trait and on an object; the function declared twice.",
"",
"**Rows.** Closes 1166, 1080 and 1679. Look at 917 beside them.",
].join('\n')

const A_SECTION = [
"**Wrong today.** The first three programs are in explorations/reviews/architecture-debt-2026-12-22/programs/, the fourth is explorations/perf-probes/variance/CovObject.fss.",
"",
"1. takes(FullCrate[\\String\\]()) for takes(c: Crate[\\ZZ32\\]) compiles and prints 1, if a loaded interface declares a type Crate without static parameters (R-1604, CrateOfAnother.fss).",
"2. For q = typecase x of String => (1, 2) else => (3, 4) end, (c, d) = q is refused, 'Right-hand side has type OR((NaturalNumeral ...', and the same where a label gives the tuples (R-1608, NumeralTupleTypecase.fss, NumeralTupleLabel.fss). An if of the same tuples runs.",
"3. n: ZZ32 = try 3000000000 finally g() end compiles, and its class fails verification (R-1609, OutOfRangeFinally.fss).",
"4. value object Tag[\\covariant S\\](x: RR64) compiles, a Tag[\\Dog\\] passes for a Tag[\\Animal\\], and the program dies when it loads (R-1620).",
"5. At each refusal of an expression the checker checks the whole expression again, twice, and throws both answers away: \"Repeat calculation for debugging\" (scala_src/typechecker/STypeChecker.scala:571-572). Nested refusals multiply it.",
"6. A tuple that holds the variable of a typecase clause dies as it loads, 'Unable to read serialized data for Intersection', where the clause's type is the selector's or lies below it: p = (n, n) in the clause n: ZZ32 of typecase v for a v: ZZ32 (explorations/coordinator/evidence/climb-batch-44-run-2-patches/programs/TypecaseNameInTuple.fss; the interpreter runs it). The checker leaves the variable the type AND(ZZ32, ZZ32). It is a sixth route of R-559.",
"",
"**Right after.** 1, 3 and 4 are refused, 2 is accepted, 5 happens only when somebody debugs, 6 runs.",
"",
"**2 and 6 go together.** (e, f) = typecase i of m: ZZ32 => (m, 2) else => (i, 2) end is refused today, with a message. With 2 alone it compiles and dies of 6. If 6 has to leave the branch, 2 leaves with it.",
"",
"The sentences. For 1, the call is refused today wherever no second Crate is loaded. For 3, Specification/basic/expressions/literals.tex:230: \"It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there.\" For 4, Papers/Variance/lang.tex:113-115, an object's \"type parameters do not have variance annotations because they are always invariant\", and Documentation/Specification/Prose/Language/types.tick:322-323, which gives the modifier to a trait's parameter. For 2, Specification/basic/inference.tex, \"A Numeral Whose Conversions Tie\".",
"",
"**What is known.** 1: scala_src/types/TypeAnalyzer.scala:268 looks the static parameters up by the trait's bare text (declaredTypeCons), where the guard one line above has just found the trait itself; it is the only caller. 2: tried, and works: explorations/perf-probes/batch-44-trials/patches/A3-1-tests.patch, first and alone for the failing run, then A3-2-code.patch. tupleJoin gets no new cases. It asks resultLeaves beside it for the results of the join, sees that each is a tuple and that their numerals' defaults give one type, and calls joinInto; these two have every form already, the exits of a label among them. Two more programs run so: a tuple of numerals beside a throw, which died, and if c then (n, 2) else (3, n) end, which was refused. The report's section 6. The sentence of Specification/basic/inference.tex:389-391 names the branches of an if or a case alone: it gains the other forms that the code reads, typecase and the exits of a label among them, in the revision form, with its entry in Appendix I (P-95). 3: CoercionOracle.outOfRangeAt reads a try only where it has no finally clause, though a finally adds no value of its own: the try's value is still its block's or a catch clause's (Specification/basic/expressions/try.tex:84-87), as tupleJoin reads it. 4: VarianceChecker passes over each declaration that is no trait. No object of the library, the tests or the demos has the modifier (searched on 23 December). 5: the two lines are the team's, and their idea is a place to step into with a debugger. They stay, and run only when debugging is on, by a switch such as useful/Debug has for the other parts. No type of that list is the checker's yet. 6: tried on run 1's tree, and works: explorations/coordinator/evidence/climb-batch-44-run-2-patches/A/typecase-variable-1-tests.patch, first and alone for the failing run, then typecase-variable-2-code.patch, after the two patches of 2. Misc.met gives the variable the clause's own type where that lies below the selector's, at the three places that made the intersection. With it (m, m) beside (i, i) compiles too, which is refused today. The one library's fourteen components compile, and eleven of their classes differ: ten lose casts of a clause's variable, and one names its type in the table of local variables. The README beside the patches has the runs.",
"",
"**The tests.** In compiler_tests/, each program as a refusal with its message or as a run that asserts c and d; 3 in the family of the numeral tests where one fits. The patch of 2 has its tests, in NumeralTupleBranchesUntypedCompiled, and that of 6 in TypecaseNarrowsVariable; it also promotes XXXTupleClauseSpreadRungG. Program 1 varies with what the store holds: run it with both interfaces compiled before and without.",
"",
"**Not in this rung.** A pair with an RR64 in one branch and a numeral in the other still dies (R-1694). if c then (n, 7) else (7, n) end for a ZZ64 n is still refused, though the single if c then n else 7 end is a ZZ64.",
"",
"**Rows.** Closes 1604, 1608, 1609, 1620 and 340. 559 takes 6 as its sixth route, repaired; the other five stay.",
].join('\n')

const F_SECTION = [
"**Wrong today.**",
"",
"1. object I extends R end, with trait R declaring y: ZZ32, compiles, and a read of r.y dies, AbstractMethodError. The interpreter refuses the object (R-1641).",
"2. x: ZZ32 = 5 beside getter x(): String = \"a\" is accepted on both paths, and O.x is the string (R-1639).",
"3. g(): ZZ32 = v in a trait with a field v is accepted on both paths, and dies where it is read (R-1640).",
"4. The specification gives an implicit setter to a settable field alone. Both paths give one also to an object's var field and to a field declared by :=, by the team's later commits of 18 August 2008, 3a97529083 and 56afbe7a16 (R-1638).",
"",
"**Right after.** 1 is refused where the trait is of the object's own component, and 3 is refused, on both paths; 2 is refused compiled; the text of 4 says what the team built.",
"",
"The sentences. Specification/basic/traits.tex:745-746: \"Traits may also include abstract field declarations that are implicit declarations of abstract getter methods.\" Specification/basic/declarations.tex:603-604: \"the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter.\" Specification/basic/traits.tex:433-435, the team's note of 8 November 2008: a naked reference to a field \"within trait declarations are not allowed. We require a dotted field access by a 'self.' prefix.\" For 4 the team's later word wins (P-26).",
"",
"**What is known.** 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/F1-1-tests.patch, first and alone for the failing run, then F1-2-code.patch, one line in AbstractMethodChecker.isAbstractMethod (:264): a trait's field is an abstract getter where the trait is the component's own. A missing setter is refused with it: object I(z: ZZ32) under settable z: ZZ32 compiled, and died at the assignment. A hidden field declares no getter, so the inherited one stays without a definition, and the object is refused too. A trait of an imported interface stays accepted, and a read there still dies (R-1693): the interface cannot say whether its component gives the field a getter with a body. The report's section 5. 2: OverloadingChecker.checkSetters compares a setter with a getter, and nobody compares a getter with its field, nor a setter with it. The interpreter compares no static types until it runs the checker (P-12), so its half stays in the row. 3: ExprDisambiguator.scala:168 puts a trait's fields in scope, under the comment that says not to. With that line gone the one library loaded and 625 of the interpreter's 1,121 tests ran, none failing. 4: basic/traits.tex:768-783 and basic/objects.tex:303-306, in the revision form, with an entry in Appendix I. Beside it, the field in of STypesUtil.ProvidedMember is the revival's own and nothing reads it: it goes.",
"",
"**The tests.** The patch of 1 has its tests: XXXAbstractFieldUndefined, whose key becomes the refusal, AbstractFieldDefined with nine ways to define the field, and the companion AbstractFieldUndefinedLink.test deleted. Promoted: tests/XXXNakedTraitFieldRefusedWalk. For 2 a compiled refusal; the interpreter's tests/XXXFieldGetterTypeRefusedWalk stays as it is. New cases: a setter of a type that the field's type does not fit; a getter of a wider type, accepted.",
"",
"**Rows.** Closes 1641, 1640 and 1638, and narrows 1639 to the interpreter. 1693, the field of an imported interface's trait, stays open.",
].join('\n')

const Z_SECTION = [
"**Wrong today,** each compiled; the interpreter is right.",
"",
"1. mk[\\0 - 1\\]() for mk[\\int e\\](): Any = IBox[\\2^e\\](0) and object IBox[\\int k\\](v: ZZ32) makes a class at a size that is no number, and the program runs on (R-1631).",
"2. app(k[\\0\\]) for app(f: () -> ZZ32), with k[\\nat n\\](): ZZ32 where { n > 1 } beside k[\\nat n\\](x: ZZ32): ZZ32, compiles, and the run dies, 'Unable to read serialized data' (R-1632).",
"3. coerce(y: Holder[\\T\\]) = BoxS[\\T\\](y.v.area()) in object BoxS[\\T extends Object\\](a: ZZ32) where { T extends Shape } is refused, 'Ill-formed type: BoxS[\\T\\]' (R-1633).",
"",
"**Right after.** 1 stops the program with the words that a size out of range has, 2 is a static error, 3 compiles and runs.",
"",
"The sentences, Specification/basic/trait-parameters.tex. For 1, :96: these parameters \"are instantiated at runtime with numeric values\", and :428-430: a size condition that is not computed \"is an error there as a false one is.\" For 2, :417-419: \"A call of a functional or a method is a static error where a size condition of its declaration is false at the call's static arguments\"; a reference with written static arguments is decided where it is made (climb batch 42d). For 3, the interpreter runs it, and no text refuses it.",
"",
"**What is known.** 1: Naming.refusedInstance (runtimeSystem/Naming.java:1413) passes over every size that is no numeral. readPostfix, which it calls for the conditions, already tells an uncomputed size from one that still names something open. The open one is passed over, as today. 2: the case of a reference in Functionals.scala refuses only where no declaration meets its conditions, and gives the reference the type of all of them. The one that fails has to leave its type and its overloadings. Since run 1 the types of a reference are kept, so what is left out must be out before that question is asked. 3: CoercionLifter.makeLiftedCoercion lifts the coercion with its own where clause and without the object's. The body's check has read the object's clause since climb batch 42d (impls/Decls.scala:53-69); if the lifted clause serves both, one of the two readings goes.",
"",
"**The tests.** 1 in the family of refused instances in compiler_tests/, asserting that the line after the call is not reached; 2 as a refusal beside those of k[\\nat n\\]; 3 as a test of the interpreter that the gate's last step compiles.",
"",
"**Rows.** Closes 1631, 1632 and 1633.",
].join('\n')

const G_SECTION = [
"Cases 1 to 3 are finished patches of a probe: bring them on, and design nothing again. Cases 4 to 6 you work out.",
"",
"**Wrong today.** The interpreter runs the first five.",
"",
"1. v.zero for v: T, T extends { Number, MultiplicativeRing[\\T\\] }, at RR64: NoSuchMethodError. So the library's matrix[\\RR64,2,2\\](1.5) dies (R-1602).",
"2. w.atSize[\\2\\](1) for w: Wide = Later, object Later extends { Other, Narrow }: AbstractMethodError, and the same for a vector's subarray (R-1603).",
"3. Sum.by[\\+\\](1, 2) for by[\\opr ODOT\\](x: ZZ32, y: ZZ32): ZZ32 in object Sum: the checker crashes, ClassCastException (R-1686, MethodOwnOperator.fss).",
"4. typecase a of x: Shape => x.nm() for a: Sq, object Sq extends Shape: the class fails verification (R-1067).",
"5. f := fn (x: Any): ZZ32 => 8 for a local var f: ZZ32 -> ZZ32, then f(1): ClassCastException (R-1637; explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md, section 4, has the four kinds of cell).",
"6. Qux OCIRC 5 for object Qux extends Baz[\\OCIRC\\], where another file's interface declares trait Baz[\\opr OP\\]: NullPointerException in the code generator (R-1645).",
"",
"**Right after.** Each prints what the interpreter prints. The sixth, at which the interpreter stops by a defect of its own (R-1519), prints got 5, as it does where the trait stands in the same component.",
"",
"**The patches of 1 to 3,** in explorations/perf-probes/dying-programs/patches/, tests and code in turn, with git apply --index in the order of their numbers. The report is explorations/perf-probes/dying-programs/REPORT.md, its section 6 above all. They apply on run 1's code too.",
"",
"- 1-tests-type-variable-receiver.patch, 2-code-type-variable-receiver.patch. A dotted call on a type variable finds the method's owner among the variable's bounds at every call, not only at one with static arguments, and the receiver is cast to it. So methodCall takes a trait's type alone, and its guess for a type variable goes, with the team's note \"BUG HERE\" that asked for this repair. No fallback is needed: the checker finds a method on a type variable only through the same bounds.",
"- 3-tests-sized-method-later-supertrait.patch, 4-code-sized-method-later-supertrait.patch. parameterTypesAtInstance names each static parameter by its place, of whatever kind, by STypesUtil.staticParamToArg.",
"- 5-tests-method-own-operator.patch, 6-code-method-own-operator.patch. FnNameInfo.boundsFor lets every static parameter that is no type stand for itself, and an operator gets its place too. The checker calls boundsFor.",
"",
"**Already shown,** on main's code before this batch: section 5 of the report has each test failing before and passing after, and 110 neighbouring tests; section 4 has 19 programs of the probe's own. The one library's fourteen components compile, and five of their classes differ. No line of microGPT's three programs casts or calls otherwise, and each quick check passes 7 of 7.",
"",
"**Checks left.** For 3, the count stage once on the base build and once on your tree, since the checker calls the changed function (P-148). Nothing else of 1 to 3.",
"",
"**What 1 refuses from now on.** p.m(s asif Object) on a type variable, where the bound overloads m: \"Can't compile a dispatched call whose arguments are not all type assumptions\" (R-818). A receiver of the trait's own type has this refusal already. Until now such a call ran the wrong declaration without a word.",
"",
"**What is known of 4 to 6,** all in compiler/codegen/CodeGen.java. 4: bindAndGenerateClauseBody and bindElements store a clause's name at the guard's type, where the checker gives it the meet of the guard and the selector's type. Rung A's sixth step changes that type only where the guard lies below the selector's, and here it lies above. 5: forAssignment (:2950) stores the value as it is, where a declaration's first value is cast to the variable's type. With the cast there, the two casts after a cell's read may become one (VarCodeGen.castCellValue). 6: forFunctionalRef (:5660) looks the trait up in the component's own table alone.",
"",
"**The tests of 4 to 6.** Each program above with its value asserted. For 4 compiler_tests/XXXTypecaseClauseNameAboveSelector is promoted, with its companion TypecaseClauseNameAboveSelectorLink.test; add the clause of a tuple pattern. The patches of 1 to 3 hold theirs, in the files of their families; tests/ArrayElementAlgebra.fss then compiles and joins the list of the gate's last step (R-1678), where tests/ZZOneGetterWalk.fss stands already.",
"",
"**Not in this rung.** Three neighbours that the probe found and left: R-1687, R-1688 and R-1689.",
"",
"**Rows.** Closes 1602, 1603, 1678, 1686, 1067, 1637 and 1645. Narrows 764 to its second half, a bool parameter that passes the checker and stops when the program runs (R-763).",
].join('\n')

const W_SECTION = [
"**Wrong today.**",
"",
"1. The interpreter refuses the valid set f(a: ZZ32, b: Any), f(a: Any, b: ZZ32) and f(x: ZZ32...), whose third declares the meet of the other two (R-1514; explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss).",
"2. The interpreter accepts f(x: Any): String beside f(): ZZ32 (R-1648). The checker refuses it.",
"3. Both paths accept m(x: Any): String beside m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32 in an object (R-1651).",
"4. override m(x: Any) over an inherited m(a: ZZ32, b: ZZ32) works on neither path. The interpreter refuses it when it loads (R-1650). The checker accepts it, and the code generator dies, 'Index 1 out of bounds for length 1' (R-1652).",
"",
"**Right after.** The first set loads, and the third runs at two integers. 2 and 3 are refused. The override runs on both paths.",
"",
"The sentences. Specification/advanced/overloading.tex:193-194: \"The Subtype Rule also requires a relationship between the return types of the two declarations.\", and :200-201. The argument () and the pair (ZZ32, ZZ32) lie below Any. The chapter's \"Principles of Overloading\" judges a varargs declaration on its expansions. For the override, Specification/basic/traits.tex:673-677: it overrides an inherited declaration \"whose parameter type, not counting the type of the self parameter, is a strict subtype of the overriding declaration's parameter type.\"",
"",
"**What is known.** 1 to 3 in the interpreter: interpreter/evaluator/values/OverloadedFunction.java, meetExistsIn (:856), which looks for the meet among the declared parameter lists alone, and acrossLengths (:1405), which reads one parameter beside several and no varargs. The checker offers a varargs declaration at its expansion (OverloadingChecker.declarationsAt). Two dotted methods, one without parameters, stay unread: after the desugarer a field's getter and setter cannot be told there from two methods (R-1647). 3 in the checker: the loop of OverloadingChecker.checkOverloading reads a varargs declaration beside a plain one at the plain one's own number of parameters only. 4 in the interpreter: Constructor.overriddenBy (:1011) passes over an inherited method of another length. This half of 4 is read and not tried.",
"",
"4 compiled: tried, and works: explorations/perf-probes/batch-44-trials/patches/W5-1-tests.patch, first and alone for the failing run, then W5-2-code.patch. CodeGen.generateForwardingFor handed the inherited method's parameters on one by one. Now tupleMakingBridge makes a tuple of them and calls the override, and tupleElementsMethods, which had the same body written out, calls it too. An override of a method without parameters died as well, 'Operand stack underflow': the bridge passes the void value there. The report's section 2.",
"",
"**The tests.** tests/VarargsExpansionDispatch.fss takes 1, as calls that assert which declaration runs, also for three traits with one, two and any number of parameters. Promoted: tests/XXXReturnRuleAnyBesideNullaryRefusedWalk, tests/XXXReturnRuleDottedAnyBesideVarargsRefused and tests/XXXOverrideAnyBesideTwoParamsWalk. The patch of 4 has the compiled test, OverrideAnyBesideTwoParamsCompiled, promoted, with methods of two, three and no parameters. It calls through the trait: a call at the object's own type hands a written pair to a parameter of type Any, which stops the code generator until rung P is in (R-1080), so the gather runs that one. The interpreter's load check reads every program: run the programs of tests/ that name overloading, varargs or override.",
"",
"**Rows.** Closes 1514, 1648, 1650, 1651 and 1652.",
].join('\n')

const M_SECTION = [
"**Wrong today.**",
"",
"1. Compiled against the one library, a program's own object named Character, JavaString, ZZ32Vector, StringVector or FlatString is written in the class files as the run-time class of that name, and the run dies, NoSuchMethodError. The interpreter prints mine and 130 (R-1495; explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgCharacterName.fss). The defect is wider than its row: a program's own trait Boolean, with the library's left out of the import, dies on both libraries, VerifyError (explorations/coordinator/tools/link-check/programs/OwnTraitBoolean.fss; the team's compiler_tests/Compiled6.u.fss has such classes, which the class check finds).",
"2. A method's size parameter with the name of a size variable of its trait's where clause is accepted on both paths: m[\\nat q\\](x: Bytes[\\q\\]): ZZ32 = x.n in trait AnyW comprises { W[\\q\\] } where [\\nat q\\] (R-1592).",
"",
"**Right after.** The first runs as in the interpreter. The second is refused, as the same name of a type is today: 'Type E is already declared.'",
"",
"The sentences. For 1, nothing in the specification reserves these names, and no list of names in the compiler decides anything (P-190). For 2, Specification/basic/declarations.tex:426-431: it is a static error \"for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other\".",
"",
"**What is known.** 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/M1-1-tests.patch, first and alone for the failing run, then M1-2-code.patch. NamingCzar entered each row of its table of special types twice, under the name with its interface and under the bare name (compiler/NamingCzar.java:579-582), and a program's own type, which has no interface in its name, found the second. That line goes. A type without an interface in its name belongs to the component that is being compiled, so fortressTypeIsSpecial, payloadObjectClass and payloadObjectRow take that component's name: thisApi() at five calls of CodeGen.java, and the checker's own at scala_src/typechecker/impls/Misc.scala:682, which refused a program's own object FlatString as a value. The subscript of a vector (CodeGen.java:7194) needs no edit: forSubscriptExpr throws at its first line. No type of the library had lost its interface. The report's section 3. By reading, the same line cures Boolean: its row goes into the table by the same method as Character's (:594), so it stood there under its bare name too, for either library, and each type is now asked for with its component's name. Nobody has run that. If the program still dies, find its own cause, and mend it here if it is as small. 2: TypeDisambiguator.refuseDeclaredInReach reads a where clause's type variables and not its size variables. Beside it, the refusal of two traits of one name stands in ExprDisambiguator.checkForShadowingType, away from the others; it moves to TypeDisambiguator.declareTypes with no change of behaviour (a settled fix of climb batch 42d).",
"",
"**Not in this rung.** Whether a program's own function, variable or trait may have a name that the library offers (R-1629, R-1659, R-1235). It waits for the curator's word.",
"",
"**The tests.** The patch of 1 has its test, one_library_tests/OneLibraryRunOwnTypeNames, a type for each of the five names. Add OwnTraitBoolean.fss, whose last line prints no, as a test in compiler_tests/, and in one_library_tests/ with the import that the one library asks for: see each fail on the old code first. R-1592's program in tests/TypeAliasDeclaredTwiceRefused.fss. What shows that no type of the library lost its class: the class files of the one library are the same, byte for byte.",
"",
"**Rows.** Closes 1495 and 1592. 1495's text takes the wider claim: any type of the table, Boolean among them, on both libraries.",
].join('\n')

const E_SECTION = [
"**Wrong today.** The programs of 1 and 2 are in explorations/reviews/architecture-debt-2026-12-22/programs/.",
"",
"1. A component whose one twice(x: ZZ32): ZZ32 satisfies the same declaration of two exported interfaces, neither containing the other, is accepted. The same at a trait is refused (R-1605, TwoExportsOneFunction.fss).",
"2. A component that lacks firstOnly for one interface and secondOnly for the other is told that the second lacks both (R-1606, TwoExportsLacking.fss).",
"3. An interface's abstract pick[\\U\\](x: U): U where { U extends Mw } in a trait is satisfied by the component's abstract pick[\\U\\](x: U): U (R-1656).",
"4. An interface's trait Cx[\\E\\] extends Base where { E extends Base } is satisfied by the component's trait Cx[\\E\\] extends Base (R-1657).",
"",
"**Right after.** 1 is refused with the words that the trait has, 'Multiple exported API declarations must not be satisfied by a single definition.' 2 names secondOnly alone. 3 and 4 are refused.",
"",
"**What must stay accepted.** Two interfaces that both declare a function of one name, where two functions of the component serve them: Shapes declares area(s: Square), Solids declares area(c: Cube), and the component has both. Two interfaces of which one contains the other. Two that both contain a third, whose one declaration is seen twice: today such a component's trait is refused, wrongly. And two traits, one in each interface, whose operator parameters have one name, trait Fst[\\opr OP\\] and trait Snd[\\opr OP\\]: they are two definitions.",
"",
"The sentences. Specification/basic/components/intro.tex:41: \"A definition in a component must not match more than one declaration in exported APIs.\" It stands in a note, not in the text: the team added it on 11 November 2009 with \"the technical decisions since F1.0beta and the issues to discuss\" (93f5018fd2), and built it into the export check, where it takes effect for types alone. The coordinator applies its word, the definition, to functions too. So the unit is the definition, not the name. A comment in the checker, ExportChecker.scala:126-128, speaks of the name; its own message speaks of the definition. For 3 and 4 Specification/basic/components/source-code.tex:392-405: a trait is satisfied \"by a declaration that has the same header\", whose footnote lets only the order of the modifiers, the clauses and three clauses' types differ, and an abstract method by \"a method declaration with the same header\".",
"",
"**What is known,** all in scala_src/typechecker/ExportChecker.scala. 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/E1-1-tests.patch, first and alone for the failing run, then E1-2-code.patch. checkExports recorded an exported name only inside the test that it is recorded already, so never. Recording each name, as the row proposes, would refuse the two functions of area. So each function of the component is kept with the first declaration that it matched, and a second match in another interface is the error; existsMatching, which answered whether, became matching, which answers which. A function can also serve a variable of an arrow type, and that counts. The blocks for variables, for traits and objects, for dimensions and for units became one function, since each of these has one definition for its name. The block for operator parameters is gone, since they have not. 22 components of the library, the test folders and microGPT export more than one interface, and the refusal hits none. A dimension or a unit in an interface is refused before this check, 'Unbound type', so no program shows those two. The report's section 4. 2: the three lists of errors are made before the loop over the interfaces and not emptied in it. 3 and 4: equalFnHeaders and equalTraitTypeWheres do not compare the clauses; equalOptWhereClauses, which does, is there since climb batch 42d. With three interfaces 1's messages show 2's defect too.",
"",
"**The tests.** The patch of 1 has its tests: XXXExportOneDefinitionTwice, a function and a variable, and ExportTwoDefinitionsOneName and ExportTwoWholes, accepted. In compiler_tests/ beside them: 2, pinning its message; an interface that contains the other, accepted; 3 and 4 in the family of ExportTraitWhereClause. The team's XXX1i holds the trait's form.",
"",
"**Rows.** Closes 1605, 1606, 1656 and 1657.",
].join('\n')

const B_SECTION = [
"**Wrong today.**",
"",
"1. i DIVREM n for i: ZZ32 and n: ZZ64 is refused on both paths, and so are DIVMOD and DIVIDES, where n DIVREM i and i DIV n answer (R-1681).",
"2. z CMP q for a ZZ32 and a QQ is refused, where q CMP z and z < q answer (R-1654).",
"3. n SEQV 7 is false for a ZZ64 7, since the 7 is read as a ZZ32.",
"4. n = x for the ZZ64 3 and the RR64 3.0 is false with no warning, on both paths, and so for each of the ten pairs of number types that no type holds. No conversion fits, so the library's general = answers, and it says a SEQV b. Compiled, a number whose static type hides it meets the same answer: b = 0 for a zero ZZ64 or ZZ32 in code over I extends Integral[\\I\\], so that a generic Euclid divides by zero, and a = 7 for a ZZ64 7 held at Any, Number or a type parameter. The interpreter is right there. The change of 23 December took these compiled answers away (82a6177fb4; explorations/reviews/equality-across-types-2026-12-23.md, section 3).",
"",
"**Right after.** 1 and 2 answer by value, in either order. In 3 the 7 is a ZZ64, and the answer is true. In 4 two numbers of the library's types are equal when their exact values are, whatever their types and however they are held: the ZZ64 3 equals the RR64 3.0, and the ZZ64 2^53 + 1 does not equal the RR64 2^53. An infinity of QQ equals the float's infinity of its sign, and a NaN equals nothing. Any other two values compare by SEQV, as before, unless their type declares an =; so does a program's own number type beside another type. No conversion is added: n + x and n < x stay refused.",
"",
"**What settles them.** 1: the specification's ZZ declares opr DIVREM(self, other: ZZ) for itself (Specification/basic-lib/basic-integers.tex:306), and every integer type but one converts into a wider one (P-74). 2: the specification's QQ declares opr CMP(self, other: QQ): Comparison (Specification/basic-lib/numbers.tex:417). 3: the curator's rule, \"when numerals are being operated in pairs with known types, they must always take the left side's type\" (11:54 UTC on 22 December; P-173); the coordinator told them on 23 December at 02:51 UTC that it makes n SEQV 7 true, with no exception. 4: the curator took the default of the second Fable review at about 00:30 UTC on 24 December (review-queue item 714). = on numbers always asked whether they are the same number, in the specification's number chapters and in the interpreter's library; false was never decided, it followed from the change of 7 November. Every implicit conversion is exact (P-74), so the comparison is. And both paths must give one answer (P-209). The study: explorations/reviews/equality-across-types-2026-12-23.md, sections 1, 3 and 9; the review: explorations/reviews/equality-across-types-2026-12-23/evidence/fable-review-2.md. To refuse such a comparison is another question, and nothing here prevents it.",
"",
"**What is known.** 1: the three stand once, in Integral (Library/FortressLibrary.fss:799-805), whose self is the trait, into which no integer converts. Each integer type declares MINNUM and floorAverage at its own type for the same reason, the way that climb batch 42d's judge chose. 2: QQ inherits the CMP of a trait, with the same fault; its own has the trait's body.",
"",
"3: a finished patch, fitted to run 1's tree and tried there: explorations/coordinator/evidence/climb-batch-44-run-2-patches/B/7-any-is-one-type.patch. Its reasons and its two limits are in explorations/perf-probes/generic-equals/REPORT.md, section 15.1. One limit departs from the letter of the curator's rule, and the first page tells them: the arguments of a varargs parameter, as format's Any..., each stand by themselves. Its hunks for the checker stand in DeclarationChoice.scala, where run 1 has moved atOneType and its caller. What the new clause reads, the value's type, the parameter's type and whether that is a varargs one, is in the key of a kept answer already, so the key does not change. The specification: the first two passages of the report's section 15.5, and the sentence of Specification/appendices/changes.tex:7870 that says false for this very case, which that section does not list.",
"",
"4: two finished patches, after 3: explorations/coordinator/evidence/climb-batch-44-run-2-patches/B/8-equals-by-value.patch, the body of the general = with three private helpers, and debugText made private; then explorations/reviews/equality-across-types-2026-12-23/infinities.patch, which gives an infinity its value in QQ, 1/0 or -1/0. Both ran on both paths. tests/XXXNumeralBesideAnyWalk.fss then holds what stays of the accepted difference between the paths (the end of section 15.2 of the report). The specification: the last two passages of section 15.5, which stand at changes.tex:3137-3140 and :5941-5945 today. In the first, \"A NaN or an infinity equals no number of an exact type\" is false with the second patch: it becomes that a NaN equals nothing, and an infinity only the infinity of its sign. The sentence before the second, on a = 0, becomes false with it, and changes too.",
"",
"**The tests.** Promoted: tests/XXXDivRemNarrowerIntegerFirstWalk, tests/XXXRationalCmpIntegerFirst, both compiled by the gate's last step too. 3 and 4: each patch holds its own; put its test files on first, alone, for the failing run (git apply --include). 4 gets two groups of assertions more, in tests/NumberMixedEqualityWalk.fss, which the interpreter's suite runs and the gate's last step runs compiled: the generic Euclid at ZZ, ZZ64 and ZZ32, which answers 6 at each (explorations/reviews/equality-across-types-2026-12-23/EuclidAnyInteger.fss, which prints and asserts nothing); and numbers held at a type parameter, unbounded, under Number and under Integral, beside a numeral and beside a ZZ32, in both orders, at equal and at other values, with =/= (explorations/reviews/equality-across-types-2026-12-23/HiddenNumbers.fss, the same; the patch has Any and Number already). See both fail compiled on the old code. Then the tests that climb batch 43 owes, each of which holds an answer that no gated test holds today:",
"",
"- A compiled test of m(1, 2) for m[\\U\\](x: U): String beside m(a: ZZ32, b: ZZ32): String, which prints the second's answer (R-1547), and of 3037000500 + j.",
"- tests/InferCoercionRungK.fss:21: T extends { Number, AdditiveGroup[\\T\\] }, so that it compiles (R-1676). Library/String.fsi declares the getter avFlat(): RR32 of StringStats, which its component has and the team's test reads; one_library_tests/XXXOneLibraryStringStatsAvFlat is promoted (R-1677).",
"- The key of tests/NatValueZZ32Walk.test matches the checker's right refusal too: load_exception_matches=(?s).*(is not assignable to LHS type|Right-hand side has type ZZ32, but declared type is NN32).*",
"- Four messages of tests/RR32SiblingRungV.fss, :65, :66, :70 and :71, name declarations that climb batch 43 took away. Their values stay.",
"- The three shifts of an NN64 by a written numeral that stop tests/NativeHelperShiftPowerWalk.fss and tests/WrapOperatorsRungD.fss compiled (R-1277) go into a program of their own, so that the two files join the gate's last step.",
"- The team's tests/XXXtypeParamShadowing.fss is refused since climb batch 42d, as its text asks. It loses the XXX and gets a .test with the refusal's words.",
"",
"**Not in this rung.** = on tuples of more than three (R-923). The curator wants it for any length, which needs a design. < and its kin between two numbers that no type holds, and the compiled case that needs the general = (R-1690): both are on PLAN's list for the next planning. R-1541, which 4 hides at a ZZ32 in generic code and does not repair.",
"",
"**Rows.** Closes 1681, 1654, 1676 and 1677. Row 1016 is written again: the compiled path now finds a number typed Any, Number or a type parameter equal by its value, and what stays of the row is the end of section 15.2.",
"",
"For the record's writer. P-165: its general = compares two numbers by their exact values and any other two values by SEQV; and its sentence \"Where no type takes both ...\" becomes \"Where no type takes both, as an RR64 and a ZZ64, they compare by their exact values; the written conversion, x.asRR64 = y, rounds first, and the unwritten = does not.\" Its sentence that the tree departs by 82 declarations is no longer true. F-324's sentence on the ten pairs with no common type says the same as P-165. The study's section 12 has three facts for FACTS. And the sentences of P-173 and F-599 on n SEQV 7 say true.",
].join('\n')

const K_SECTION = [
"**Wrong today.**",
"",
"1. A class that failed to load is remembered as loaded. Its second request answers with nothing, and the program dies of another error than the first, which hides the cause (runtimeSystem/InstantiatingClassloader.java:261, :283).",
"2. FException puts every raised exception into a map that nothing reads and nothing empties, from any thread and with no lock (compiler/runtimeValues/FException.java:18, :26, and the same file in src-one). A program that raises and catches in a loop keeps each one.",
"3. The first array of each new length makes 83 classes. array1 and array2 try twelve clauses, each on a type that holds the length.",
"4. For each instruction the code generator builds the text of the whole Java call stack, for a debug line that nobody asked for (compiler/codegen/CodeGenMethodVisitor.java:114).",
"5. A grammar's interface that is read back from the caches has lost the parentheses that its template wrote. So every program that uses the grammar in a later JVM is refused, 'Could not determine all parameter types of function expression.' (R-1468; one_library_tests/GrammarParenGapUse.fss under another name, compiled after GrammarParenGap is in the caches).",
"",
"**Right after.** 1: each request gives the first error, with the class and its cause named. 2: no exception outlives its use. 3: about 40 classes. 4: the text is built only when that debug level is on. 5: the program compiles.",
"",
"**What is known.** 1: the name enters the history before the class is defined. R-417's note has the history of this line. 2: the map is the team's, of July 2012 at the latest. Its idea seems to be the way back from a Fortress exception value to the Java exception that carried it. That idea is finished nowhere else, so the lines stay in both files as comments that say this, and stop running (P-210). 3: a finished patch, tried again on run 1's tree: explorations/compile-ladder/plan-44/probes/array-witness.patch, 26 lines. The witness is __same[\\T\\](x: T): T = x, and a clause reads ZZ32 -> ZZ32. A function type matches only its own type there, also where the element type is Any or Bottom. Tried on 23 December on main's code: the one library's fourteen components compile; tests/ArrayFactoryNumberTypes.fss, tests/ArrayInferredElementVectorWalk.fss and ArrayFactoryOtherTypes.fss beside the patch pass on both paths; ManySizes.fss there, 100 lengths, makes 4,431 classes in place of 8,757. 4: Debug.isOnFor(2, Debug.Type.CODEGEN). 5: NodeReflection.getPrintableFields (:218) leaves a template gap's info out of what it prints; climb batch 41 added it there, and both programs compiled.",
"",
"**The tests.** 1: a unit test of the loader, or a compiled program that asks twice for a class that cannot be made: the same message twice. 3: ArrayFactoryOtherTypes.fss, and the older tests of the factories. 5: a unit test that writes an interface of the library and a grammar's, reads each back and finds it equal; explorations/reviews/disk-caches-2026-12-22/scripts/RoundTrip.java is its start, and it fails on the grammar today. For 2 and 4 no program can see them.",
"",
"**Rows.** Closes 1468. A note on 417 if 1 makes its last sentence false.",
].join('\n')

const P_ENTRY = { id: 'P', slug: 'rung-tuple-at-any-parameter', path: '/home/user/fortress-tuple-at-any-parameter', branch: 'wip/rung-tuple-at-any-parameter', expectedMinutes: 75, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A pair, or the void value, passed where a parameter has the type Any",
    blurb: "a pair, or the void value, passed compiled where a parameter has the type Any arrives in pieces or stops the code generator: println of a pair out of a list prints 4 for (3,4) (R-1166, R-1080, R-1679), and a function type or a dotted method over Any dies.",
    section: P_SECTION,
    pointsToReport: [
      "A call of the library or of microGPT whose compiled code now makes a tuple in a loop: name it, measure nothing.",
    ],
    briefing: [
      "ledger:1166",
      "ledger:1080",
      "ledger:1679",
      "F-378",
      "P-209",
      "doc:Specification/basic/types-vals-vars.tex#Tuple Types",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void evalArg(ASTNode x, Type domain_type, Expr arg) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private boolean callTakesTupleBoxed(TraitType t, IdOrOp method, Type domain_type) {",
    ],
    reasons: [
      "The pair that arrives as its last element, which closes.",
      "The pair written out, which closes.",
      "The void value, which closes.",
      "How a tuple stands in a method's JVM parameters.",
      "Both paths give the same answer.",
      "A tuple type lies below Any.",
      "The place where an argument is put on the stack.",
      "The dotted call that passes a tuple as one value already.",
    ],
    checks: [
      "ledger:1166",
      "ledger:1080",
      "ledger:1679",
      "F-378",
      "P-209",
      "doc:Specification/basic/types-vals-vars.tex#Tuple Types",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void evalArg(ASTNode x, Type domain_type, Expr arg) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private boolean callTakesTupleBoxed(TraitType t, IdOrOp method, Type domain_type) {",
    ] }

const A_ENTRY = { id: 'A', slug: 'rung-checker-accepts-what-dies', path: '/home/user/fortress-checker-accepts-what-dies', branch: 'wip/rung-checker-accepts-what-dies', expectedMinutes: 125, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Four verdicts of the checker against the rules, the type of a typecase's variable, and its check repeated at a refusal",
    blurb: "four verdicts of the checker: a crate of strings taken for a crate of integers beside another interface's plain Crate (R-1604), tuples of numerals out of a typecase or a label refused (R-1608), a numeral out of range in a try with a finally (R-1609), covariant on an object's parameter (R-1620); a pair that holds the variable of a typecase clause dies as it loads (R-340, a route of R-559); and a check that runs three times at each refusal.",
    section: A_SECTION,
    pointsToReport: [
      "What 5 changes in the messages, if anything: a message may be signalled by the repeat today.",
      "Whether the refusal of (n, 7) beside (7, n) for a ZZ64 n breaks a sentence of the specification: if it does, it is a new row.",
    ],
    briefing: [
      "P-148",
      "ledger:1604",
      "ledger:1608",
      "ledger:340",
      "ledger:559",
      "doc:explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md#What they do to each other",
      "ledger:1609",
      "ledger:1620",
      "doc:Specification/basic/expressions/literals.tex#Literals",
      "doc:Specification/basic/inference.tex#A Numeral Whose Conversions Tie",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#6. A3",
      "doc:explorations/representation-design/05-variance.md#5.1",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala#  def resultLeaves(e: Expr): List[Expr] = e match {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "A type compared through another of its bare name, which closes.",
      "The two forms that tupleJoin lacks, which closes.",
      "The tuple clause that crashes the code generator, which closes.",
      "The instance at an intersection, of which step 6 repairs one route.",
      "Why step 6 goes with step 2, and what stays refused.",
      "The try with a finally, which closes.",
      "The modifier on an object's parameter, which closes.",
      "A numeral outside its range is a static error.",
      "The sentence that gains the typecase and the label.",
      "The tuples of step 2, tried: the better place, and what else it cures.",
      "Why an object's parameters are invariant.",
      "The forms that tupleJoin is to match.",
    ],
    checks: [
      "P-148",
      "ledger:1604",
      "ledger:1608",
      "ledger:340",
      "ledger:559",
      "doc:explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md#What they do to each other",
      "ledger:1609",
      "ledger:1620",
      "doc:Specification/basic/inference.tex#A Numeral Whose Conversions Tie",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#6. A3",
    ] }

const F_ENTRY = { id: 'F', slug: 'rung-fields-inherited-getter-naked', path: '/home/user/fortress-fields-inherited-getter-naked', branch: 'wip/rung-fields-inherited-getter-naked', expectedMinutes: 120, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Fields: an inherited one that nobody defines, a getter of another type, and a trait's field without self",
    blurb: "an object that never defines an inherited abstract field compiles and dies (R-1641), a getter of another type than its field is accepted (R-1639), a trait's field read without self dies (R-1640): each refused; and the specification's text on which fields have a setter (R-1638).",
    section: F_SECTION,
    pointsToReport: [
      "Each declaration that a step refuses, whose it is, and what you did.",
      "The text of 4 before and after.",
    ],
    briefing: [
      "P-148",
      "ledger:1641",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#5. F1",
      "ledger:1639",
      "ledger:1640",
      "ledger:1638",
      "P-26",
      "doc:Specification/basic/traits.tex#Abstract Field Declarations",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala#  private def isAbstractMethod(meth: JavaFunctional, tt: TraitType): Boolean = {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala#    private def checkSetters(ti: TraitIndex): Unit =",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The inherited field that nobody defines, which closes.",
      "Step 1, tried: whom it refuses, and the imported trait that stays accepted.",
      "The getter's type, whose compiled half closes.",
      "The trait's field without self, which closes.",
      "The setter that the text does not give, which closes.",
      "The team's later decision wins, for the setter.",
      "A field in a trait declares an abstract getter.",
      "The rule on a field's getter and setter types.",
      "The test that reads the modifier alone.",
      "The neighbour of the new comparison.",
    ],
    checks: [
      "P-148",
      "ledger:1641",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#5. F1",
      "ledger:1639",
      "ledger:1640",
      "ledger:1638",
      "P-26",
      "doc:Specification/basic/traits.tex#Abstract Field Declarations",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala#  private def isAbstractMethod(meth: JavaFunctional, tt: TraitType): Boolean = {",
    ] }

const Z_ENTRY = { id: 'Z', slug: 'rung-sizes-uncomputed-reference-coercion', path: '/home/user/fortress-sizes-uncomputed-reference-coercion', branch: 'wip/rung-sizes-uncomputed-reference-coercion', expectedMinutes: 110, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Sizes: an uncomputed size at the class loader, a reference to an overloaded name, and a coercion's object clause",
    blurb: "three answers about sizes: the class loader makes an instance at a size that is not computed, as 2^-1 (R-1631); a reference with a written size is accepted where the only fitting declaration's condition fails (R-1632); a valid coercion is refused where its object's clause bounds a type (R-1633).",
    section: Z_SECTION,
    pointsToReport: [
      "A size of the library's that the loader now refuses.",
    ],
    briefing: [
      "P-148",
      "ledger:1631",
      "ledger:1632",
      "ledger:1633",
      "doc:Specification/basic/trait-parameters.tex#Where Clauses",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionLifter.scala#  protected def makeLiftedCoercion(f: FnDecl, t: TraitObjectDecl): FnDecl = {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The instance at an uncomputed size, which closes.",
      "The reference to an overloaded name, which closes.",
      "The coercion under its object's clause, which closes.",
      "Where a size condition is decided, and when it is an error.",
      "What the loader refuses today.",
      "The lifted function, with the coercion's clause alone.",
    ],
    checks: [
      "P-148",
      "ledger:1631",
      "ledger:1632",
      "ledger:1633",
      "doc:Specification/basic/trait-parameters.tex#Where Clauses",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionLifter.scala#  protected def makeLiftedCoercion(f: FnDecl, t: TraitObjectDecl): FnDecl = {",
    ] }

const G_ENTRY = { id: 'G', slug: 'rung-compiled-dying-programs', path: '/home/user/fortress-compiled-dying-programs', branch: 'wip/rung-compiled-dying-programs', expectedMinutes: 130, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Six kinds of valid programs that die compiled",
    blurb: "six kinds of valid programs die compiled: a getter of a number on a type variable, as in matrix[RR64,2,2](1.5) (R-1602), a sized method of a later supertrait (R-1603), a method's own operator parameter, each by finished patches; a typecase's name above its selector (R-1067), a function of a strict subtype assigned to a local (R-1637), an imported trait's opr parameter (R-1645).",
    section: G_SECTION,
    pointsToReport: [
      "What differs from the patches as filed.",
      "A line of microGPT whose compiled code now casts or calls otherwise in a loop by 4, 5 or 6: name it, measure nothing.",
    ],
    briefing: [
      "P-148",
      "ledger:1602",
      "ledger:1603",
      "ledger:1686",
      "ledger:1067",
      "ledger:1637",
      "ledger:1645",
      "ledger:818",
      "ledger:764",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#2. Case 1",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#3. Case 2",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#4. The programs",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#5. The tests, failing and passing",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#6. What the rung",
      "doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#4. The cast after",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The number's getter in a generic body, which closes.",
      "The sized method of a later supertrait, which closes.",
      "The method's own operator parameter, which closes.",
      "The typecase's name, which closes.",
      "The function assigned to a local, which closes.",
      "The imported trait's operator, which closes.",
      "The refusal that a call on a type variable now meets.",
      "The bool parameter, whose first half closes.",
      "The first repair, the ways left, and what it does beside the row.",
      "The second repair, and the operators.",
      "What the probe tried, so that the skeptic tries something else.",
      "The runs that you quote.",
      "The three steps in the words of the probe.",
      "R-1637's programs, and why the two casts differ.",
    ],
    checks: [
      "P-148",
      "ledger:1602",
      "ledger:1603",
      "ledger:1686",
      "ledger:1067",
      "ledger:1637",
      "ledger:1645",
      "ledger:818",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#2. Case 1",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#3. Case 2",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#4. The programs",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#5. The tests, failing and passing",
      "doc:explorations/perf-probes/dying-programs/REPORT.md#6. What the rung",
      "doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#4. The cast after",
    ] }

const W_ENTRY = { id: 'W', slug: 'rung-walk-load-check-override-any', path: '/home/user/fortress-walk-load-check-override-any', branch: 'wip/rung-walk-load-check-override-any', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk's load check over expansions, no parameters and varargs, and override at Any on both paths",
    blurb: "walk refuses a valid set whose meet only a varargs declaration gives (R-1514) and accepts two pairs whose calls can answer two types (R-1648; R-1651, on both paths); override with a parameter of type Any works on neither path (R-1650, R-1652).",
    section: W_SECTION,
    pointsToReport: [
      "A declaration of the library, a test of the team's or a demo that the interpreter now refuses.",
    ],
    briefing: [
      "P-148",
      "ledger:1514",
      "ledger:1648",
      "ledger:1651",
      "ledger:1650",
      "ledger:1652",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#2. W5",
      "ledger:1647",
      "doc:Specification/advanced/overloading.tex#Subtype Rule",
      "doc:Specification/basic/overloading.tex#Applicability for Functionals with Varargs and Keyword Parameters",
      "doc:Specification/basic/overloading.tex#Applicability to Dotted Method Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void tupleElementsMethods(TraitType tt, Set<Functional> viaFirst) {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The meet by an expansion, which closes.",
      "Two functions, one of no parameters, which closes.",
      "The varargs method beside a lone Any, which closes.",
      "The override under walk, which closes.",
      "The override compiled, which closes.",
      "The compiled half of step 4, tried, and what its test cannot call.",
      "The dotted pair that stays unread, and why.",
      "The rule that the two pairs break.",
      "A varargs declaration as its expansions.",
      "A dotted call's arguments as one tuple.",
      "The reading across lengths.",
      "The body that makes a tuple of parameters, for another case.",
    ],
    checks: [
      "P-148",
      "ledger:1514",
      "ledger:1648",
      "ledger:1651",
      "ledger:1650",
      "ledger:1652",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#2. W5",
      "ledger:1647",
      "doc:Specification/advanced/overloading.tex#Subtype Rule",
      "doc:Specification/basic/overloading.tex#Applicability for Functionals with Varargs and Keyword Parameters",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void tupleElementsMethods(TraitType tt, Set<Functional> viaFirst) {",
    ] }

const M_ENTRY = { id: 'M', slug: 'rung-own-type-beside-runtime-class', path: '/home/user/fortress-own-type-beside-runtime-class', branch: 'wip/rung-own-type-beside-runtime-class', expectedMinutes: 110, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A program's own type named as a run-time class, and a size named twice",
    blurb: "a program's own type named Character, JavaString, ZZ32Vector, StringVector, FlatString or Boolean dies compiled, since a table knows types by their bare name (R-1495); a method's size parameter named as a size variable of its trait's where clause is accepted (R-1592).",
    section: M_SECTION,
    pointsToReport: [
      "A class file of the one library that changes; none is expected.",
    ],
    briefing: [
      "P-148",
      "ledger:1495",
      "ledger:1592",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#3. M1",
      "P-190",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    private static String[] payloadObjectRow(String api, String name) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java#    private void refuseDeclaredInReach(List<? extends IdOrOp> names) {",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The type taken for a run-time class, which closes.",
      "The size variable named again, which closes.",
      "Step 1, tried: the callers, and that no type of the library had lost its interface.",
      "No name of the library decides anything in the compiler.",
      "Two declarations of one name whose reaches overlap.",
      "The look-up that already checks the interface.",
      "Where a name taken in its reach is refused.",
    ],
    checks: [
      "P-148",
      "ledger:1495",
      "ledger:1592",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#3. M1",
      "P-190",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    private static String[] payloadObjectRow(String api, String name) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java#    private void refuseDeclaredInReach(List<? extends IdOrOp> names) {",
    ] }

const E_ENTRY = { id: 'E', slug: 'rung-export-check-two-apis-where', path: '/home/user/fortress-export-check-two-apis-where', branch: 'wip/rung-export-check-two-apis-where', expectedMinutes: 100, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The export check: two apis satisfied by one function, one api's errors in another's, and where clauses",
    blurb: "the export check misses one function that satisfies two exported interfaces (R-1605), lists the first interface's missing declarations under the second (R-1606), and ignores the where clause of a method (R-1656) and of an extends entry (R-1657).",
    section: E_SECTION,
    pointsToReport: [
      "A component of the library or a test of the team's that 1, 3 or 4 refuses.",
    ],
    briefing: [
      "P-148",
      "ledger:1605",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#4. E1",
      "ledger:1606",
      "ledger:1656",
      "ledger:1657",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala#  def checkExports(component: ComponentIndex,",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "One function for two interfaces, which closes; the repair that its row proposes is not the one.",
      "Step 1, tried: by the definition, and the cases that stay accepted.",
      "One interface's errors in another's, which closes.",
      "A method's where clause, which closes.",
      "An extends entry's where clause, which closes.",
      "What satisfies an exported declaration.",
      "The six blocks and the three lists.",
    ],
    checks: [
      "P-148",
      "ledger:1605",
      "doc:explorations/perf-probes/batch-44-trials/REPORT.md#4. E1",
      "ledger:1606",
      "ledger:1656",
      "ledger:1657",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala#  def checkExports(component: ComponentIndex,",
    ] }

const B_ENTRY = { id: 'B', slug: 'rung-library-integers-order-of-operands', path: '/home/user/fortress-library-integers-order-of-operands', branch: 'wip/rung-library-integers-order-of-operands', expectedMinutes: 140, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The library's integers and fractions in either order, a numeral beside a value at Any, equality by value, and owed tests",
    blurb: "the library answers in one order of the operands only: DIVREM, DIVMOD and DIVIDES of two integer types (R-1681), CMP of an integer with a QQ (R-1654); n SEQV 7 is false for a ZZ64 7; = between two numbers that no type holds is false at equal values, so that a generic Euclid dies compiled; and tests that climb batch 43 owes.",
    section: B_SECTION,
    pointsToReport: [
      "Each program of the library, the tests, the demos or microGPT whose printed line changes with 3: a function of two parameters of type Any that prints a numeral beside an RR64 now prints 7.0; the probe found none.",
      "Each comparison there whose answer changes with 4; the probe's marker found none that is not a wrong false today.",
    ],
    briefing: [
      "P-148",
      "ledger:1681",
      "ledger:1654",
      "ledger:1016",
      "ledger:1676",
      "ledger:1677",
      "P-209",
      "P-47",
      "P-74",
      "P-173",
      "P-165",
      "doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md",
      "doc:explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md#Which patch for which rung",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.1",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.2",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.5",
      "doc:explorations/reviews/equality-across-types-2026-12-23.md#3. How the revival came",
      "doc:explorations/reviews/equality-across-types-2026-12-23.md#9. What is ready",
      "doc:explorations/reviews/equality-across-types-2026-12-23/evidence/fable-review-2.md#3. Right for this library now",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "The three operators, which closes.",
      "The CMP that QQ lacks, which closes.",
      "What stays of the difference between the paths, which is written again.",
      "A test that the static rules refuse, which closes.",
      "The getter that an interface leaves out, which closes.",
      "Both paths give the same answer.",
      "An operator's operands take the type that both convert into.",
      "An exact conversion is implicit.",
      "A numeral beside a value takes its type.",
      "What = and SEQV do between number types.",
      "The ruling on a body in Integral against one on each type.",
      "The fitted patches, and what a kept answer reads.",
      "n SEQV 7: the reading, its two limits and its harm.",
      "The = by the exact value: why it stands so, and what stays of the exception.",
      "The new words of each passage.",
      "What the changes of 7 November and 23 December took, and what gives it back.",
      "The patches, the test that is owed, and the words.",
      "The grounds of the exact value, and its cost.",
    ],
    checks: [
      "P-148",
      "ledger:1681",
      "ledger:1654",
      "ledger:1016",
      "P-209",
      "P-47",
      "P-74",
      "P-173",
      "P-165",
      "doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md",
      "doc:explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md#Which patch for which rung",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.1",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.2",
      "doc:explorations/perf-probes/generic-equals/REPORT.md#15.5",
      "doc:explorations/reviews/equality-across-types-2026-12-23.md#3. How the revival came",
      "doc:explorations/reviews/equality-across-types-2026-12-23.md#9. What is ready",
      "doc:explorations/reviews/equality-across-types-2026-12-23/evidence/fable-review-2.md#3. Right for this library now",
    ] }

const K_ENTRY = { id: 'K', slug: 'rung-loader-first-error-array-witness', path: '/home/user/fortress-loader-first-error-array-witness', branch: 'wip/rung-loader-first-error-array-witness', expectedMinutes: 100, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A failed class's first error, the array factories' witness without a length, and a grammar's cached parentheses",
    blurb: "a class that failed to load forgets its first error, every raised exception is kept for ever, the first array of each new length makes 83 classes, the code generator builds a text for nobody at each instruction, and a grammar read back from the caches loses its template's parentheses (R-1468).",
    section: K_SECTION,
    pointsToReport: [
      "An array that is a vector or a matrix where it was not, or the other way round.",
    ],
    briefing: [
      "P-210",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T9. Failures and exceptions are kept badly",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T1. Making an instance is far too expensive, and arrays make many",
      "F-624",
      "F-229",
      "ledger:417",
      "ledger:1468",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java#    private Class loadClassHoldingLock(String name, boolean resolve)",
    ],
    reasons: [
      "The team's lines that stop running stay readable.",
      "The failed class and the kept exceptions.",
      "The cost of a length, and the witness.",
      "What a new length costs since climb batch 43.",
      "Why array1 and array2 test a witness, and what must stay.",
      "What the loader does at a class that failed.",
      "The template's parentheses, which closes.",
      "The history that a name enters too early.",
    ],
    checks: [
      "P-210",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T9. Failures and exceptions are kept badly",
      "doc:explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md#T1. Making an instance is far too expensive, and arrays make many",
      "F-229",
      "ledger:417",
      "ledger:1468",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java#    private Class loadClassHoldingLock(String name, boolean resolve)",
    ] }

const RUNGS = [P_ENTRY, A_ENTRY, F_ENTRY, Z_ENTRY, G_ENTRY, W_ENTRY, M_ENTRY, E_ENTRY, B_ENTRY, K_ENTRY]
const BATCH_INTRO = "This run is climb batch 44, run 2 of the record CLIMB-BATCH-44.md: ten repairs on the landed tree of run 1. Each section says what is wrong, with a program that shows it, what is right, and what is known of the place. The defects were seen again on main's code on 23 December. Where a section names a repair, it is what the reading or a trial points to. If the code shows a better place, take it and say why. If the repair turns out to need a design, or to be larger than the section says, stop that step, report what you saw and do the next one: no rung designs a new structure (P-205). A section's steps are independent, unless it says otherwise. Each is a commit of its own.\n\n**A refusal that hits somebody's program.** Some steps refuse programs that run today, since the text calls them wrong. If such a step refuses a program of the library, a test or a demo of the team's, or microGPT, look at that program. Where its right spelling is plain, respell it in the same commit and keep what it checks (P-79); your report gives each line before and after. Where it is not plain, leave the step out of your branch and return the program with its message. Never touch a line of microGPT: there the step stays out. The revival's own tests that break the rule are corrected. Nothing stops for this.\n\n**What this run may decide.** Each step here has an answer that the specification, the team's text or a decision gives. If you find that a step needs somebody's judgement after all, leave it out and say what the question is.\n\n**The checker's speed** (P-148). A rung that changes the checker or the name binding makes its change fast in the same rung. A, F, Z, E, W and M do, G with its third case and B with its third step. When the change is right, time the count stage once on the base build and once on your tree, one right after the other. If yours takes several times as long, find out why and mend it. A small difference is noise. No profile and no second pass where there is nothing to find. A question that the checker is asked again and again gets its answer kept by the rule of TypeAnalyzer.kept (F-235), and never in a memory of your own. Which declaration a call runs is kept since run 1, by its question, QuestionShape in KeptChoice.scala: whatever the choice newly reads needs a place there. A program checked with -Dfortress.analyzer.answers.cache=false gives the same messages if nothing is missing.\n\n**One JVM compiles many programs since run 1,** in the gate's last step, and nothing is cleared between two. So a new piece of state in the compiler belongs to one unit, one jar or one command, and what is written out of a set goes in the order of the declarations (STypesUtil.declaredBefore), never in the set's own.\n\n**No whole suite and no demo.** Your own tests, and the tests that name the thing that you changed. The gate runs the rest once.\n\n**The store of components is in this tree.** A touch compiles nothing. After an edit of a library component, fortress compile of that component is enough: a program made by fortress compile then runs with it, and one made by fortress link keeps the old one until it is linked or compiled again. After an edit of a library's interface, run explorations/coordinator/tools/library-build.sh. If you try an edited class before the build's on the class path, take a fresh copy of the caches: the store names what such a run makes by the build's stamp. To see an entry's lines, read the .fingerprint file beside it.\n\n**Where a test goes.** A section names the files that hold tests of the same family. A new case goes there. If you delete or rename a test file, your report names the test that holds its assertion now.\n\n**For the gather.** The record's section \"How the rungs meet\" says who edits what in each shared file. Among the finished patches git stops at one place, CodeGen.methodCall, between G and M: explorations/coordinator/evidence/climb-batch-44-run-2-patches/gather/methodCall-g-m.txt has the lines that take the place of both sides. On the merged tree run these programs, each where two or more rungs meet. Their folders are explorations/coordinator/evidence/climb-batch-44-run-2-patches/programs/ and explorations/perf-probes/batch-44-trials/programs/.\n\n- On both paths, compiled against the one library: MeetTuplesAndNumerals (A, B), MeetReceiverAndNumerals (G, B), MeetOneCallTwice (B on run 1's checker), MeetOverrideAndReceiver (G, W), MeetOwnTypesAndRest (M, W, G, B, K, A). The last two have run compiled alone so far, since they need the interpreter's half of W.\n- Compiled against the one library: MeetEqualityByValue (B, A, G, K); OwnNameAndZero (M, G).\n- On both paths: OverrideAnyOwnType (P, W), a call at the object's own type that hands a written pair to a parameter of type Any. Neither rung alone can run it compiled.\n- Compiled, and still to be written: v.m((1, 2)) for a v of a type parameter whose bound declares m(x: Any) (P, G)."
// =========================== END MANIFEST ==================================
// The lanes: one for each CPU (args.lanes, else this machine's 4); how they run is at the scatter, below.
const LANES = (args && Number.isInteger(args.lanes) && args.lanes > 0) ? args.lanes : 4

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
'A command that takes more than two minutes runs detached, as the skill\'s session.md, "Long commands", gives it. Then wait for it with this, in place of the skill\'s wait_for, again and again until it shows the log\'s EXIT= line:',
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

const rungValues = (rung) => ({ RUNG: rung.id, SLUG: rung.slug, WORKTREE: rung.path, BRANCH: rung.branch })
const sectionPart = (rung) => ['The section of the batch\'s record: ' + rung.id + ', ' + (rung.title || rung.slug), rung.section]
const pointsPart = (rung) => ['The rung\'s points to report', (rung.pointsToReport || []).map(p => '- ' + p).join('\n') || 'None is named.']
// A rung tied to another: only the landing is.
const tiedPart = (rung) => (rung.landsOnlyWith || []).length > 0 && ['It lands only with ' + rung.landsOnlyWith.join(' and '),
  'Only the landing is tied: the base lacks that change, so this rung builds and passes without it. What only both together can show goes into its report, as a program for the merged tree.']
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
    briefingPart(rung, round && round.kind !== 'stop' ? 'checks' : 'briefing'), sectionPart(rung), tiedPart(rung), pointsPart(rung)])
}
const skepticBrief = (rung, worker) => brief('skeptic for ' + rung.id, ['skeptic.md'], rungValues(rung), [
  briefingPart(rung, 'checks'), sectionPart(rung), tiedPart(rung), pointsPart(rung), ['What the worker returned', 'Its own account, a claim and no evidence:\n\n' + json(worker)]])

const JUDGE_CALLS = {
  contested: ['Contested repairs: rule on each of these.', (worker, verdict) => ({ contested: verdict.contested || [], workerDecisions: (worker && worker.decisions) || [] })],
  refusal: ['A refusal: the skeptic says that the rung cannot be mended here.', (worker, verdict) => ({ refusalReason: verdict.refusalReason, findings: verdict.findings, fixes: verdict.fixes })],
  stop: ['A stop: is the step one that cannot be undone, or one against a decision on record?', (worker) => ({ stopReason: worker.stopReason, decisions: worker.decisions, summary: worker.summary })],
}
const judgeRungBrief = (kind, rung, worker, verdict) => brief('judge of rung ' + rung.id, ['judge-rung.md'], rungValues(rung), [
  ['Your question', JUDGE_CALLS[kind][0] + '\n\n' + json(JUDGE_CALLS[kind][1](worker, verdict))], briefingPart(rung, 'checks'), sectionPart(rung)])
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
const approvedPart = (approved) => ['The approved rungs', json(approved.map(r => ({ rung: r.rung, slug: r.slug, branch: r.branch, state: r.state,
    rowsClosed: (r.worker && r.worker.rowsClosed) || [], newRows: (r.worker && r.worker.newRows) || [], pointsToReport: (RUNGS.find(m => m.id === r.rung) || {}).pointsToReport || [],
    skepticFixes: ((r.verdict && r.verdict.fixes) || []).map(f => f && (f.commit + ' ' + f.kind + ': ' + f.finding)),
    rulings: (r.judge && r.judge.rulings) || [], leftForGather: (r.verdict && r.verdict.leftForGather) || [],
    pointsReached: [].concat((r.worker && r.worker.pointsReached) || [], (r.verdict && r.verdict.pointsReached) || []) })))]
const gatherBrief = (approved) => brief('gather', ['main-tree.md', 'gather.md'], {}, [
  ['Rungs that land only with others', landsAfterText(approved) + '.'], approvedPart(approved)])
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
  ['What this batch adds to the steps', '- Step 4, testSpecData: ' + specData + '.\n- Step 7, declared to leave the list: ' + (expectedMoves.join('; ') || 'none') + '.\n- Step 8, CHECKER_DECLARED: ' + checkerDeclared(expectedChecker)],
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
  conflicts: LIST('each hunk that did not apply cleanly, and how it was resolved'), unresolved: FLAG('a conflict was left, and the tree is clean again'),
  built: FLAG('the merged code builds, and the library with it'), rowsNumbered: LIST('each row that you had to number for a test: its number and its placeholder; empty if none'),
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
  microgptCompiled: TEXT('the lines VERDICT and rc= of the three programs, with each one\'s wall, and the line all 3; or why the check did not end'), testedHead: TEXT('the hash that tmp/gate-batch-' + BATCH + '/started-<your GATE> holds'),
  checkerCount: TEXT('the total, the last landed one, and every line of the comparison'), distance: TEXT('the same'), summary: TEXT() }, ['green', 'failing', 'stopped', 'fromNothing', 'microgptCompiled', 'testedHead', 'summary'])

const MERGED_REPAIR_SCHEMA = OF(Object.assign({}, RUNG_FIELDS, {
  curatorItems: ROUTED, headBefore: TEXT('the hash before your first commit'), headAfter: TEXT('the hash after your last'), pathsChanged: LIST('every path that git diff --name-only <headBefore> <headAfter> prints'),
  reached: LIST('every line that tests-reached.py printed, each with its tabs; empty if you changed no test file'),
  testRuns: LIST_OF('each run that repair.md, "What runs again after you", asks of you; empty if none', { how: ENUM(['walk', 'compiled', 'step7', 'demo', 'stage']), test: TEXT('as tests-reached.py names it; a demo by its path; a stage as step 7, checker count or distance'), verdict: ENUM(['pass', 'fail']), lines: TEXT('the command and its verdict') }),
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
const AFTER_REPAIR = TOOLS + '/after-repair'   // tests-reached.py, step7-again.py, stages-fit.sh
const repoPath = (p) => p.trim().replace(/^\.\//, '')
const TEST_FILE = /^ProjectFortress\/([A-Za-z_]+_tests|tests|test_library)\/[^/]+\.(fss|fsi|test)$/
const RUN_STEP = { walk: 'testSystem', compiled: 'testFast', step7: 'suite-compiled', demo: 'demos' }     // the step whose verdict on a test a repair's own run replaces
const STAGE_STEP = { 'step 7': 'suite-compiled', 'checker count': 'count-run', distance: 'distance' }
const ROW_STEP = (row) => /^fast-/.test(row) ? 'testFast' : /^system/.test(row) ? 'testSystem' : /^specdata/.test(row) ? 'testSpecData' : ''
const STAGE_TOOLS = {
  'step 7': [TOOLS + '/suite-compiled/', 'explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh', 'explorations/experiment/env.sh'],
  'checker count': [TOOLS + '/checker-count/'],
  distance: [TOOLS + '/distance/'],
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
  const changed = strings(repair.pathsChanged).concat(strings(others)).map(repoPath).filter((p, i, a) => a.indexOf(p) === i)
  const of = (kind) => changed.filter(p => kindOf(p) === kind)
  const whys = [], asked = new Set()      // why a gate has to run, and the steps that a run missing or failed here asks for
  const because = (why, steps) => { whys.push(why); (steps || []).forEach(k => asked.add(k)) }
  if (of('code').length) because('it changed what the gate reads and is no test file: ' + of('code').join(', '))
  const failed = (Array.isArray(repair.testRuns) ? repair.testRuns : []).filter(r => !r || r.verdict !== 'pass')
  if (failed.length) because('a run of the repair did not pass: ' + failed.map(r => r && r.test).join(', '), failed.map(stepOfRun))
  const passed = (how, test) => passingRuns(repair).some(r => r.how === how && repoPath(String(r.test)) === test)
  const reached = strings(repair.reached).map(l => l.split('\t').map(x => x.trim()))
  const unseen = of('test').filter(p => !reached.some(l => l[0] === 'FILE' && l[1] === p))
  if (unseen.length) because('no answer of tests-reached.py on ' + unseen.join(', '), ['testFast', 'testSystem', 'suite-compiled'])
  const owed = reached.filter(l => l[0] !== 'FILE' && !passed(l[0], l[1])).concat(of('demo').filter(p => !passed('demo', p)).map(p => ['demo', p]))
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
