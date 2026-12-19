// Workflow script: one batch of the compile-path ladder climb.
//
// What it does, stage by stage, and why: explorations/coordinator/climb-batch-workflow.md
// (the manual) and explorations/coordinator/process-engineering/batch-redesign.md (the
// practice it builds, with the evidence and the cost of each choice). A batch is a manifest
// change and nothing else: the coordinator splices the block between the MANIFEST and END
// MANIFEST lines from the batch's generator (explorations/compile-ladder/plan-<N>/manifest/)
// and launches. Before the launch the coordinator builds the batch's one base build; each
// rung worker makes its own worktree, seeded from it:
//   Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js',
//             args: {base: '<the full hash of the base>', baseBuild: '<the base build, a built worktree at that commit>'}})
//
// The shape since the redesign of 2026-10-08: each rung's worker does the rung from its goal, test first where a program can observe it (P-102);
// its skeptic checks it and fixes what it finds, by the same practice; a judge rules only on a fix
// the skeptic marks contested or on a rung it cannot fix, and a repair round runs only on
// the judge's word; no second skeptic. Then the gather lands the approved rungs on main,
// the merged-diff review and the gate run side by side, and the commit stage lands the
// gate's tables, runs the microGPT walk check and pushes. The batch writes no skill text:
// each rung's revival-change material goes into the batch's RECORD.md, and the standing
// skill writer writes the skill from it after the landing, before a cold read
// (explorations/reviews/skills-agenda-audit.md, "Proposed fix to the mechanism"). Every
// agent is pinned to Opus but a judge's second ruling on the same rung or tree, which runs
// on Fable (POSITIONS.md, "The judge's rulings."). Every prompt
// points to the fortress-repo skill for how to build, test, run the old code, wait and
// commit, and says only what the role does in this batch. No backticks and no non-ASCII
// character anywhere in this file.
//
// Every agent() call goes through callAgent ("An agent that comes back with nothing"),
// which runs a role again, up to two more times, when its agent returns nothing; a usage
// or rate limit, or a rung worker, skeptic or judge that returns nothing after its
// attempts, stops the run there and decides nothing, and resumeFromRunId with the same
// script and args then runs that role again. A rung worker whose branch lacks its REPORT.md or
// record.md counts as one that returned nothing (rungFilesMissing).

export const meta = {
  name: 'fortress-climb-batch',
  description: 'One batch of Fortress compile-ladder rungs in seeded worktrees: each rung done from its goal by its worker, test first where a program can observe it, and checked by a skeptic that fixes what it finds, a judge only on a contested fix or a refusal; gathered onto main, reviewed beside one gate, landed and pushed; its revival-change material left in the batch record for the skill writer',
  phases: [
    { title: 'Disk', detail: 'df -P /home/user read before the scatter; under the floor of 1.5 G a rung and 4 G for the main tree, the run stops before any rung starts' },
    { title: 'Rung', detail: 'the rung done from its goal, test first where a program can observe it, in its own seeded worktree, committed and pushed to its wip/ branch as it goes' },
    { title: 'Skeptic', detail: 'the rung checked by reading and by programs of its own on the old and new code; what it finds it fixes, test first where a program can observe the fix\'s goal, and it marks a fix contested when nothing on record settles it' },
    { title: 'Judge', detail: 'Opus for a first ruling, Fable for a second on the same rung or tree: only on a contested fix, a refusal, a worker that stopped, a blocking review or a red gate' },
    { title: 'Gather', detail: 'each approved rung applied to main in one commit with its record folded, the new ledger rows added through ledger.py, the rows it fixed closed' },
    { title: 'Review', detail: 'the merged diff, the skeptics\' fixes and the folded record read as a whole, once, beside the gate' },
    { title: 'Gate', detail: 'compileAll, the suites at four threads, testSpecData once a rung brings it, the atomic runs, the interpreter\'s suite on the compiled path, the checker count, and the distance stage beside them, reported and never red' },
    { title: 'Commit', detail: 'the gate\'s tables landed, the microGPT walk check run, the batch checked for skill text it should not have written, main pushed to its three branches in one atomic push, the worktrees removed; no push while a step that cannot be undone is unlifted' },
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
// The batch's one base build (POSITIONS.md, "Nothing is built or run twice on the same code."): a
// worktree at BASE that the coordinator built once before the launch. Every rung worktree is
// seeded from it (tools/seed-worktree.sh), and the old code runs from it through
// tools/old-fortress.sh, each rung with a private caches folder in its worktree's tmp/; nobody
// builds, compiles or runs anything else in it.
const BASE_BUILD = args && args.baseBuild
if (typeof BASE_BUILD !== 'string' || !/^\/[A-Za-z0-9._\/-]+$/.test(BASE_BUILD) || /\/$/.test(BASE_BUILD))
  throw new Error('args.baseBuild is required: the absolute path of the worktree at the base, built once before the launch (climb-batch-workflow.md, "Before the launch"), with no trailing slash, space or quote')
const TOOLS = 'explorations/coordinator/tools'
const SEED = BASE_BUILD + '/' + TOOLS + '/seed-worktree.sh'
const OLD = BASE_BUILD + '/' + TOOLS + '/old-fortress.sh'   // runs the base's code from the base build
const oldCaches = (rung) => rung.path + '/tmp/old-caches'   // a rung's private caches folder for the old code
const PUSH_BRANCHES = ['claude/worker-brief-fable-vnnuv8', 'blinded-fable']   // every push of main goes to these too, in one atomic push (the fortress-repo skill's committing.md, "Pushing")
const MAIN = '/home/user/fortress'
const LEDGER = TOOLS + '/ledger.py'

// ===========================================================================
// MANIFEST - the coordinator replaces everything between this line and the
// "END MANIFEST" line, and changes nothing else in this file.
//
// Generated by explorations/compile-ladder/plan-42/manifest/gen42.py --run 2 from
// CLIMB-BATCH-42.md (section 4, each rung's section word for word; section 1, the
// manifest fields; section 6, the intro of run 2) and the briefings of lists42.py;
// check42.js checks it.
// The record holds runs: run 1, climb batch 42 (H, A, C, Z, F, D, L, T, E, U, W1); run 2, climb batch 42b
// (K1, Q, G, S, B, W2, Z2, M1, M2); run 3, climb batch 42c (I and the rungs of its amendment).
// Climb batch 42b: rungs K1, Q, G, S, B, W2, Z2, M1, M2, the manifest's order; none lands only with another.
// Per rung: id, slug, path, branch, expectedMinutes (the scatter's start order only),
// phase (the phase that the rung counts to, read by the record-landing, not by this
// script), writesState, testIsStage, gateJoins (a gate step the rung brings), blurb (one
// line for the batch table), section (the rung's section of the record, read by every
// role on the rung), pointsToReport, briefing and reasons (the facts-extract.sh keys the
// worker reads first, each with its reason; of section 3, the record's keys "The drift
// check, for every skeptic" and "Forks the batch takes" whole, for every rung), checks
// (the sub-list the skeptic, a judge and a repair round read), expectedMoves (programs
// declared to leave the gate's compiled list, none here), and the optional landsOnlyWith,
// expectedCheckerCount and expectedCheckerCrash: no rung lands only with another and none
// writes state (section 1's common fields), and none declares a checker count or a crash
// (the count is reported).
// No rung brings a gate step: every new or moved test is in a gated folder.
// Every string here is ASCII: the record's sections hold no other character.
// No value is set at launch. The base and the base build are args.base and
// args.baseBuild. At most two agents run at once on this box, FIFO (FACTS.md, "The
// Workflow harness runs two agents at once on this box"); the scatter starts the
// longest expected worker first.
// ===========================================================================

const BATCH = '42b'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-42.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-42/manifest/lists42.py'

const K1_SECTION = [
"**The mission.** The representation program's first consolidation (P-192, P-191; representation-design/00-rungs.md, row K1). A compiled method passes a parameter of a declared tuple type as the tuple's elements, one JVM parameter each, and bridges join them to an instance's boxed tuple (F-378). That decision is written in six places of both layers (reviews/compiler-architecture-review-2026-12-14.md, section 1.2): (1) NamingCzar: jvmTypeDesc's forTupleType (compiler/NamingCzar.java:1629-1642, where boxed false spreads), jvmSignatureFor's size-1 domain taken through jvmTypeDesc (:1110-1111, :1133-1134) where every other parameter goes through jvmBoxedTypeDesc (:1115, :1140), the splice variant (:1160-1191), and jvmMethodDesc (:1723), a second visitor, \"Clone of above\", whose forTraitType ignores static arguments where jvmTypeDesc's handles them; (2) the code generator's bridges between the two forms, tupleElementsMethods (compiler/codegen/CodeGen.java:1553-1622) and tupleElementsBridge (:1045-1070); (3) the dispatch method, OverloadSet.generateCall's tuple_arms and element_arms (compiler/OverloadSet.java:1529-1570, :1628, :1949-1959) and its count of JVM parameters (:1534-1538); (4) the loader's stamping, Instantiater.visitMethod (runtimeSystem/Instantiater.java:136-205); (5) the loader's translation of descriptors, InstantiationMap.getFieldDesc(s, flattening_tuples) (runtimeSystem/InstantiationMap.java:102), its flag overridden at :234 (\"Quit flattening tuples!\") and :343; (6) the closure field's two forms, Instantiater.visitField (:113-124) and MethodInstantiater.visitFieldInsn (runtimeSystem/MethodInstantiater.java:77-90); and a seventh use, the factory's spread of a single tuple parameter (CodeGen.java:6274-6277). Which form a position takes is chosen at each call site by flags: at 9138d2f6d0, and again on run 1's landed tree, a grep of the call shapes finds 53 calls of jvmTypeDesc, 24 of jvmBoxedTypeDesc, 22 of jvmBoxedTypeName, 5 of jvmTypeDescAsTrait and 5 of jvmMethodDesc in CodeGen, OverloadSet, VarCodeGen and FortressMethodAdapter (the review counted 57, 23, 22 and 5), beside 61 lines of the jvmSignatureFor overloads; and extendsClauseToInterfaces computes two answers side by side and chooses between them (NamingCzar.java:908-915). The representation rungs C2a, C2b, C4 and L3a extend the flatten to value types; on today's code they would add a seventh copy. Line citations are of run 1's landed tree, a2c2e06c74's code, found again by their symbols at this run's amendment from 9138d2f6d0's: run 1's rungs C, Z, F, H, T and L edited CodeGen.java and NamingCzar.java at declarations of their own, and earlier fixes OverloadSet.java; Instantiater.java, InstantiationMap.java and MethodInstantiater.java did not change, so their lines stand. You make the six one string-level function in a new run-time class that the loader can load, and the call lines name a role in place of flags. The curator's words, which this rung carries out: \"I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate.\" It changes no behaviour, and the byte oracle across two builds proves it.",
"",
"**The guard.** The dispatch edge-case suite (reviews/dispatch-edge-suite-2026-12-17.md, the curator's word of 2026-12-17) gives this rung three of its cases of the argument's shape, which pass under walk and on both compiled libraries today and which your change must keep (fork X17): A14, f(a: ZZ32, b: ZZ32, c: ZZ32), f(p: (ZZ32, ZZ32), c: ZZ32) and f(a: ZZ32, q: (ZZ32, ZZ32)), three domains that share no value, since a tuple inside the argument stays one element, each call f(a, a, a), f((a, a), a), f(a, (a, a)), f(t, a), f(a, t) running its own (probe probes/RvNestedTupleNotFlattened.fss beside the design); A13, object B extends A[\\(ZZ32, ZZ32)\\] defining the abstract f(x: T) of trait A[\\T\\] by f(a: ZZ32, b: ZZ32), and B.f(a, b), B.f(t) and x.f(t) for x: A[\\(ZZ32, ZZ32)\\] = B all running it, and h(a: ZZ32, b: ZZ32) beside h(t: (ZZ32, ZZ32, ZZ32)), each by its count (RvAbstractAtTupleInstance.fss; the team wrote both in tests/XXXtupleTypeParam3.fss, where they never ran, since the program is refused at its first pair; run 1's rung U renamed that file tests/NoDuplicatesShapesRefused.fss and took them out of it, de341d88bc, so the team's pair h is held by no file of the tree until your guard holds it, the post-batch review's section 5); A15, a prefix opr OTIMES(p: (ZZ32, ZZ32)) beside an infix opr OTIMES(a: ZZ32, b: ZZ32), two declarations of different fixity, a OTIMES b running the infix and OTIMES t and OTIMES (a, b) the prefix (RvFixityTupleShape.fss). Their family's home is tests/OverloadSingleParamUnbounded.fss, on step 7's list under the one library, which the design renames tests/DispatchArgumentShape.fss. The guard is no test first: it passes on the base, and it passes on each of your commits. The three probes ran on run 2's base build, under walk and compiled against the prelude, each printing the answer that the design gives and END (section 9, \"Run 2's amendment\"). The guard's commit is your first and touches only the renamed file, so that, if your rewrite does not land, the coordinator lands that commit alone after the run, and the team's pair h keeps a home (section 6, \"After the landing\").",
"",
"**The decisions this rung builds.** P-192 and P-191: one table of representations, which takes your function into its run-time core in rung C1 (document 1, sections 2.5 and 4.1). The rung table's row K1 and its \"How each rung is verified\": the byte oracle and the suites are the proof, and there is no test first (the curator's \"Yes\" of 01:24 UTC on 2026-12-16). A test of the new function would fail only because the function does not exist yet, which detects nothing; a test of it belongs to the later rung that extends it to value types (the curator's rulings of 2026-12-16, now in P-102's history). Section 3's forks X1, X2, X3, X4 and X17, its rulings on tests written first, and its drift check.",
"",
"**What you build, in order.**",
"1. **The guard, first,** in its own commit, your first, which touches no other file: git mv of tests/OverloadSingleParamUnbounded.fss to tests/DispatchArgumentShape.fss, its component line with it, and A13, A14 and A15 written into it in the file's form, each declaration returning its label and each call's label asserted. It passes on the base's code under walk through the harness, and compiled on the one library by the gate's driver over a list of your own that holds tests/DispatchArgumentShape.fss one (gate.md, \"The suite on the compiled path\"). Step 7's list, M2's file, needs no edit: the step drops the old name as gone and tries the new.",
"2. **The function** (fork X4), string-level, in a new class of runtimeSystem/ that depends on no class of the checker and none of nodes: the run-time core's rule (document 1, section 2.5). Write no test of it first: the byte oracle and the suites are this rung's proof.",
"3. **The six places call it,** one place a commit, in the order of the mission's list, each place's own logic of spreading removed: NamingCzar's descriptor functions, CodeGen's bridges and the factory's spread, OverloadSet.generateCall's arms and count, Instantiater.visitMethod and visitField, InstantiationMap.getFieldDesc with its two overrides as roles, MethodInstantiater.visitFieldInsn.",
"4. **The call lines name a role.** Each call of the five descriptor functions and of jvmSignatureFor in CodeGen, OverloadSet, VarCodeGen and FortressMethodAdapter names its role, the flags gone from the call; jvmMethodDesc folded into jvmTypeDesc, where the fold would change an answer the old answer kept as a named role. A call line that you cannot give a role is a reserved point, left as it is and reported.",
"5. **The byte oracle, across two builds** (the compiler architecture review, section 3.1; its appendix's trial.sh and jarcmp.py; the frames probe's moderun.sh and jarcmp_norm.py). For the base build and for your tree, each with every cache in a private folder that starts empty, so that both sides compile cold, since a warm compile of FortressBuiltin writes 8 of its 49 classes otherwise than a cold one, on the base too (R-1540): the library order's five prelude components; the one library's fourteen, FORTRESS_LIBRARY=one ... fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test; explorations/cc64-stress/CC64Mandelbrot.fss and CC64MandelbrotStored.fss compiled cold against a copy of that folder; the three quick checks as explorations/coordinator/tools/mg-compiled.sh lays them out. Run the two stress programs and the three quick checks at FORTRESS_THREADS=1 with -Dfortress.bytecodes.expanded.directory=<dir> and -Xlog:verification=info:file=<file> added to JAVA_FLAGS. Then compare every jar of bytecode_cache and nativewrapper_cache and every expanded.jar entry by entry, after replacing each tree's absolute path in the class bytes, since the SourceFile attributes hold it: jarcmp_norm.py replaces paths of equal length; where your worktree's path and the base build's differ in length, rewrite each constant-pool entry with its length, or compile your side from a seeded copy at a path of the base build's length, and say which. Compare every class, RangeInternals' four of R-1484 included, since 808c6ef236 makes the compile reproducible (F-354), and run 1's rung F keeps it so under its registry. Since rung F every class is written at version 69, where the verifier has no fall-back: neither side's verification logs may hold a Fail over line or a VerifyError; each program prints PASS; the verdict is zero differing jars. A negative control: one bit flipped in one class of a copy of a jar, which the comparison catches. Where a class differs, climb F-354's ladder: javap -c -p with the constant-pool indices blanked, then the members as a multiset; an \"order only\" difference is a reserved point, reported with its javap evidence and never landed on your justification alone: the judge decides it; any other difference is a finding that you remove. The rung lands only as a consolidation, zero class files differing.",
"6. **The guard** once more through the harness under walk on your final code, and compiled by the driver over your own list, as step 1.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The guard (steps 1 and 6), no test first.* It catches a case of the argument's shape whose answer K1's rewrite of tuple spreading changes, on a path. Nothing that runs holds A14 or A15, and A13's copy never ran (the design's section 4, A). The smallest thing is the three cases once in their family's home, passing before and after; walk's copy of the home is a renamed program, which the gate's step 7 drops as gone and only tries under its new name, so the driver over your own list runs its compiled half.",
"- *The byte oracle with its negative control (step 5).* It catches any class file that K1 changes, which a consolidation must not. Nothing that runs compares two builds: the suites pass on many changes of bytes. The smallest thing is the oracle as step 5 gives it, once on your final code and once by your skeptic, with the one-bit negative control.",
"- *No test first of the function, no whole track and no run of step 7's list.* A consolidation has no wrong behaviour that a test written first could catch (the curator's rulings of 2026-12-16); a failure of a track or of a listed program would be a changed byte, which the oracle catches, and the gate runs both on the merged tree. Nothing is put in.",
"",
"**The stages.** None: your edits are in the code generator and the class loader. List your files (STAGE_BLIND). CodeGen.java is anchored by the distance stage's shadow (explorations/coordinator/tools/distance/shadow-patch.py:173-260: the constructor's loop over some_traits, up to this.topLevelOverloads =, and forComponent's loop over its declarations): leave that text as it is; where an edit of yours reaches it, run the distance stage once on your final tree and name the anchor's refresh.",
"",
"**For the skeptic.** The drift check (section 3, \"The drift check, for every skeptic\"), in SKEPTIC.md under its heading, with each call line that still passes a flag to a descriptor function listed among its places. Then the byte oracle once more, run by you on the head that you return, with the negative control, every class compared: the oracle is this rung's proof, and a fix of yours is code.",
"",
"**Rows.** None closes: your work is the rung table's row K1, a determination of the coordinator's from the compiler architecture review.",
"",
"**Specification.** No sentence of the specification names a JVM descriptor or a tuple's spreading. Report any sentence that your change makes false.",
"",
"**For the landing.** FACTS entries that your change makes false or narrows: F-378 (the decision's places, now one function, named), F-354 (\"since the fix, no run has compared two builds\": your oracle is that run; run 1's rung F compared two cold compiles by one build, F-521, not two builds; give your figures). Quote in record.md each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. For the skill writer, in record.md's \"Revival change\": the landed architecture, the curator's proposal of 11:51 UTC on 2026-12-14 that the skill's compiler section teach it as it lands: tuple spreading is one function, its class, its name and its roles; a new site where code chooses a value's representation outside the sites that the design documents name is a defect.",
"",
"**Files.** compiler/NamingCzar.java (jvmTypeDesc and its visitor, jvmBoxedTypeDesc, jvmBoxedTypeName, jvmTypeDescAsTrait, jvmMethodDesc, the jvmSignatureFor overloads, and extendsClauseToInterfaces at its descriptor call), compiler/codegen/CodeGen.java (tupleElementsMethods, tupleElementsBridge, the factory's spread, and each method at its call lines), compiler/OverloadSet.java (generateCall's arms and count, and each method at its call lines), compiler/codegen/VarCodeGen.java and compiler/nativeInterface/FortressMethodAdapter.java at their call lines, runtimeSystem/Instantiater.java (visitMethod, visitField), runtimeSystem/InstantiationMap.java (getFieldDesc and the two overrides), runtimeSystem/MethodInstantiater.java (visitFieldInsn), your new class; the guard, tests/OverloadSingleParamUnbounded.fss renamed tests/DispatchArgumentShape.fss. Not: compiler/codegen/ManglingClassWriter.java, rung F's of run 1; NamingCzar's foreign tables (:416-497), payloadObjects and specialFortressTypes, which are rungs C1's and K5's; the library; the checker's Scala; walk.",
"",
"**Reserved points.** A class file that differs from the base's and that you cannot remove, an \"order only\" difference among them, with its javap evidence. A call line that you cannot give a role. An answer of the fold of jvmMethodDesc that differs from today's and that no role keeps. A case of the guard that fails on the base: leave it out, and report the run; one that fails on a later commit of yours is a finding of your change.",
"",
"**Overlaps by file.** None: no other rung of run 2 edits a file of yours, and run 1's rungs that edited CodeGen.java and NamingCzar.java (C, Z, F, H, T, L) have landed; Z2 edits runtimeSystem/Naming.java, which you do not. U, of run 1, renamed the team's tests/XXXtupleTypeParam3.fss to tests/NoDuplicatesShapesRefused.fss and removed from it the dead copy of A13 that you write into your guard: two files, one each. The decision sites of the post-batch review in your files (its section 7, sites 3 and 4) and run 1's small settled edits there are not yours: they wait for K2 in run 3 (section 5).",
].join('\n')

const Q_SECTION = [
"**The mission.** R-1491, the suite's case F4. app2[\\T extends Object, U extends Object\\](f: T -> U) called as app2(hh), with hh(x: ZZ32): ZZ32 and hh(x: String): ZZ32: both T = ZZ32 and T = String fit, and no rule ranks them. The checker solves an Or by its first solvable branch (scala_src/typechecker/Formula.scala:567), one branch per arrow (scala_src/types/TypeAnalyzer.scala:145), so the order of the declarations decides. By P-181 it is a static error, in the specification's words for the mirror case, a generic function passed where nothing fixes its static arguments (Specification/basic/inference.tex:252-256): the call writes them, app2[\\String, ZZ32\\](hh), which compiles and runs (the review's probes/ChkOrInferWritten.fss; explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md, read after the curator's point of 00:48 UTC on 2026-12-17 that a question the team's rules prescribe is not his). The earlier record's Q also took R-1113, a member read through two bounds; run 1's rung C, one dotted-member path in the checker, took it with its test, XXXTwoBoundsMemberAmbiguousChecker, so Q keeps R-1491 alone. Walk checks no static types until it runs the checker (P-12), and stays as it is. Line citations are of run 1's landed tree, found again at this run's amendment: Formula.scala:567 and TypeAnalyzer.scala:145 stand; run 1's rung Z edited Functionals.checkApplicable (:163) and added unmetCondition (:235) beside checkApplicableWithInference (:265), and rung C added checkDottedCall (:2239). On run 2's base build the review's probes answer as the row says: compiled against the prelude, ChkOrInferA fixes T at ZZ32 and ChkOrInferB at String, walk the reverse (section 9, \"Run 2's amendment\").",
"",
"**The decisions this rung builds.** P-181, P-12, P-148, P-180. Section 3's forks X3, X17 and X20.",
"",
"**What you build, in order.**",
"1. **The test first.** compiler_tests/OverloadedFnValueGenericArrow.fss, a plain component, and compiler_tests/XXXOverloadedFnValueGenericArrow.test (tests=OverloadedFnValueGenericArrow, compile, compile_err_contains= your refusal's words and the count), the refusal test's form, an XXX-named .test over a plain component (compiler_tests/XXXBoundCheckSameNameTwoScopes.test): app2(hh) with hh's declarations in both orders, as the review's ChkOrInferA.fss and ChkOrInferB.fss, beside app2[\\String, ZZ32\\](hh), which compiles. It fails on the base; echo the failure you expect, and see it.",
"2. **The refusal** (fork X20): a call whose inference finds more than one instance that fits, with no rule that ranks them, is refused, its words asking for the static arguments. The test passes.",
"3. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first (step 1).* It catches the instance chosen by the order of the declarations, both orders accepted. Nothing that runs passes an overloaded function at a generic arrow that two declarations fit: the review's probes found it. The smallest thing is one program with the call in both orders and the written form beside them.",
"- *The stages with the checker's timing (step 3).* They catch a call of the one library that the refusal now refuses, and a slowdown of the inference, which every generic call runs. The gate's count stage shows a new refusal, reported and never red, and nothing times the checker but this step (P-148). The smallest thing is one count stage with its timing on the base and on your change.",
"- *No run of step 7's list and no whole track asked here.* A listed program that the refusal refuses fails the gate's step 7; the whole suites are the skill's rule for a change of the checker, ant testQuick and then ant testOneLibrary, whose programs also go through the checker: run 1's gate found there the one program that a checker rung's new refusal made invalid (reviews/batch-42-review.md, section 6). Nothing is put in.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala, which both stages run.",
"",
"**For the skeptic.** The drift check (section 3): the instance that a call's inference fixes is a dispatch choice; a refusal made in Formula.slv, which every constraint of the checker passes through, or a rule that picks an instance, is a finding.",
"",
"**Rows.** The gather closes 1491 with XXXOverloadedFnValueGenericArrow.",
"",
"**Specification.** basic/inference.tex:252-256 gives the rule that you build. Report any sentence that your change makes false.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill (compiler.md, \"The checker's gaps\") that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** The call's inference, scala_src/useful/STypesUtil.scala (inferStaticParams and inferStaticParamsHelper, :1102-1223, the helper at :1147) or scala_src/typechecker/impls/Functionals.scala (checkApplicableWithInference, :265); your test. Not: Formula.scala's slv; G's STypesUtil.exprInheritedMethods; Functionals.checkApplicable, which rung Z changed in run 1; walk.",
"",
"**Reserved points.** A declaration of the one library or a program of the tracks that the new refusal refuses, which the count and the tracks show. A slowdown of the count stage of several times.",
"",
"**Overlaps by file.** G: STypesUtil.scala, where G edits exprInheritedMethods (:2299) or a sibling of it and you inferStaticParams or its helper (:1102-1223), where your site is there; no declaration is shared, and the gather applies the lower edited line first.",
].join('\n')

const G_SECTION = [
"**The mission.** R-1494. \"Getter names may not overlap ordinary method names\" (Specification/basic/traits.tex:555). The disambiguator refuses a getter beside a method of one name in one trait or object body, 'Getter/setter declarations should not be overloaded with method declarations.' (scala_src/disambiguator/ExprDisambiguator.scala:958-994, partitionDecls, the refusal at :992), on both paths. It does not look past the body. An object that inherits a getter x from one trait and a method x() from another is accepted, and each path runs one body by the order of the extends clause: 1 under walk and 2 compiled for extends { P, Q }, the reverse for extends { Q, P } (probes CgGetterBesideMethod.fss and CgGetterBesideMethodQP.fss). An object's own x() beside an inherited getter x is accepted too, and both paths print 2 (codegen-dispatch-verified.md, finding 2). Compiled, the class writer keeps the first of two methods of one name and descriptor (compiler/codegen/CodeGenClassWriter.java:39-52), and at run 1's base the overloading check read declared methods only (scala_src/typechecker/OverloadingChecker.scala:209-211, toMethodArrows). Run 1's rung C made getters and setters dotted members of that check (toMethodArrows, :211) and deleted getterArrow, and the pair still compiles: on run 2's base build the review's probes print 2, 2 compiled and 1, 1 under walk for extends { P, Q }, the reverse for extends { Q, P }, and 2, 2 on both paths for an object's own x() beside an inherited getter (section 9, \"Run 2's amendment\"). Line citations are of run 1's landed tree; run 1 left the disambiguator's lines below as they were. The program is invalid, and both paths must refuse it. The disambiguator runs on both paths, and it already collects what a trait or object inherits (inheritedMethods, :1017, called beside partitionDecls at :162, :249 and :337).",
"",
"**The decisions this rung builds.** P-180, P-148. Section 3's forks X3, X11 and X15.",
"",
"**What you build, in order.**",
"1. **The tests first,** three walk refusal programs in tests/, form R, each with its .test holding load_exception_matches=(?s).*Getter/setter declarations should not be overloaded with method declarations.*, the disambiguator's words, which it gives on both paths, so that the gate's step 7 holds the compiled path to them when it tries the programs: GetterInheritedBesideMethodPQ.fss (extends { P, Q }), GetterInheritedBesideMethodQP.fss (extends { Q, P }) and GetterInheritedBesideOwnMethod.fss (an object's own x() beside an inherited getter x), three programs since walk shows one refusal a program. No compiled twin: the disambiguator is one code on both paths (the curator's rule for test files, section 3, X18). Each loads on the base; echo the failure you expect, and see it.",
"2. **The refusal** (fork X15): the disambiguator's refusal reaches the getters and the methods that the trait or object inherits, with its words. The three tests pass.",
"3. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The three tests first (step 1).* They catch a getter beside an inherited method of one name accepted, each path then running one body by the order of the extends clause. Nothing that runs holds such a pair: the review's probes found it. The smallest thing is one program for each of the three shapes, since walk reports one refusal a program.",
"- *The stages with the checker's timing (step 3).* They catch a declaration of the one library that the wider refusal refuses, and a slowdown of the disambiguator's look-up per inherited name. The gate's count stage shows a new refusal, reported and never red, and nothing times the checker but this step (P-148). The smallest thing is one count stage with its timing on the base and on your change.",
"- *No compiled twin, no run of step 7's list, no whole track asked here.* The compiled half of each case is the same disambiguator's, which step 7 holds to the key when the gate tries the programs; a listed program that the refusal refuses fails the gate's step 7. The disambiguator is name binding, a phase that both paths run, so the skill's rule for such a change asks ant testQuick, then ant testOneLibrary, and ant testSystem (tests-running.md, \"When to run a whole suite\"): they catch a test program, or a component of the one library that walk alone loads, that the wider refusal refuses, as run 1's W1 met Library/PureList.fss (W1.reserved.1). Nothing is put in.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala, which both stages run.",
"",
"**For the skeptic.** The drift check (section 3): the refusal decides which members of one name a type may have; a second place that decides it for inherited members, beside the disambiguator's, is a finding.",
"",
"**Rows.** The gather closes 1494 and 1513, its walk half as the dispatch edge-case suite filed it, with your three tests. R-1073, two getters of one name from sibling traits, the sibling under the Meet Rule, was closed by run 1's rung C. R-1516, a dotted and a functional method of one name, the checker's half, is not yours: it goes to the dispatch suite's C3 in run 3, which builds on your collection of inherited members and deletes walk's copy of the rule with it (section 5).",
"",
"**Specification.** basic/traits.tex:555 gives the rule that your change builds. Report any sentence that your change makes false.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill (interpreter.md, \"What walk checks\"; compiler.md, \"The checker's gaps\") that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** scala_src/disambiguator/ExprDisambiguator.scala (partitionDecls and the three cases that call it beside inheritedMethods), scala_src/useful/STypesUtil.scala (exprInheritedMethods, or a sibling of it that keeps the getters); your tests. As the fall-back only (fork X15): scala_src/typechecker/OverloadingChecker.scala in checkOverloading() and the arrow builder toMethodArrows, as run 1's rungs C and D left them. Not: the code generator; the library.",
"",
"**Reserved points.** A declaration of either library, the prelude's or the one library's, a component that walk alone loads among them, or a program of the tracks, that the new refusal refuses, which the count, the tracks and testSystem show; each by place, with what you did, as run 1's W1.reserved.1 was reported. Under the fall-back, walk's refusal, which the fall-back does not give.",
"",
"**Overlaps by file.** Q: STypesUtil.scala, where Q edits inferStaticParams or its helper (:1102-1223) if its site is there, and you exprInheritedMethods (:2299) or a sibling of it; no declaration is shared, and the gather applies the lower edited line first. No other rung of run 2 edits ExprDisambiguator.scala or OverloadingChecker.scala.",
].join('\n')

const S_SECTION = [
"**The mission.** The curator's P-189: \"Rename SYMMETRIC_PARTIAL to SQCAP everywhere\". The operator that combines two comparisons axis by axis, so that LessThan SQCAP EqualTo is LessThan and LessThan SQCAP GreaterThan is Unordered, is spelled SYMMETRIC_PARTIAL in the one library (Jan-Willem Maessen, 2007; Library/FortressLibrary.fss:145-146, :156, :192-193, :203-204, :218) and SQCAP in the compiler's prelude (Steele, 2011; ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1459-1460, :1482, :1514-1515, :1524, :1533-1534), declaration for declaration the same; the one library already names the Maybe types' meet SQCAP (Library/FortressLibrary.fsi:1095-1189). git grep -nw SYMMETRIC_PARTIAL outside explorations/ prints 42 lines in six files at 9138d2f6d0, and the same 42 on run 1's landed tree: Library/FortressLibrary.fsi (6: :108, :149-150, :159-160, :173), Library/FortressLibrary.fss (8: :145-146, :156, :192-193, :203-204, :218), Library/RangeInternals.fss (13: :122, :127, :136, :141, :217, :274, :344, :532, :574, :607, :1143, :1241, :1331 on run 1's landed tree), ProjectFortress/compiler_tests/Compiled17ee.fss (8: :40-41, :51, :79-80, :90-91, :103, a team copy of the comparison types), CompilerLibrary/FortressLibrary.fsi (6: :118, :151-152, :161-162, :173, the team's 2010 copy of the api, which no suite runs) and the comment of ProjectFortress/tests/XXXComparisonSqcapWalk.fss:1. The half of the pair that renamed INVERSE to CONVERSE (P-188) landed with climb batch 41's rung P: git grep -w INVERSE outside the compiler's sources prints nothing. Line citations are of 9138d2f6d0, read again at this run's amendment on run 1's landed tree: run 1's rung C added isEmpty declarations to RangeInternals' range objects, beside the meets now at :532-607, and holds declarations to the Maybe types, so those lines moved; the other files' lines stand. After the rename, the team's ProjectFortress/library_tests/ComparisonTest1.fss, whose 16 asserts write SQCAP between comparisons (:72-87), compiles and runs on the one library as written (P-189), and R-1473's expected failure, XXXComparisonSqcapWalk, passes.",
"",
"**The decisions this rung builds.** P-189, P-188 (the precedent and its reach), P-37 (the prelude's text stays), P-180. There is no test first (the curator's words of 01:42 UTC on 2026-12-16, which took the step from S, M1 and M2, in P-102's history): a test of the new name would fail only because the name does not exist yet, which detects nothing. The team's library_tests/ComparisonTest1.fss, which writes SQCAP, run on the one library (step 2), is this rung's proof. Section 3's forks X1, X2, X3 and X6, and its principles.",
"",
"**What you build, in order.**",
"1. **The rename** in every file above, in one commit, with R-1473's expected failure promoted: ProjectFortress/tests/XXXComparisonSqcapWalk.fss, and its .test if it has one (at 9138d2f6d0 it has none), becomes ComparisonSqcapWalk (tests-writing.md, \"Promoting an XXX test\"), its comment no longer naming the old spelling as current. Write no test of the new name first. The promoted walk test passes, and compiler_tests/Compiled17ee through the harness. RangeInternals' thirteen lines, the meet in a range's CMP and in the tuples' SCMP and PCMP (Library/RangeInternals.fss:120-141, :216-218), are exercised by the range tests that the gate's tracks run.",
"2. **ComparisonTest1 on the one library** (fork X6), this rung's proof: a test file one_library_tests/ComparisonTest1OneLibrary.test (link, run, run_out_WIcontains=PASS, as library_tests/Comparison.test keys it) that names the team's file where it stands, by a relative path, as one_library_tests/OneLibraryComponents.test names the library's files; it passes on your tree. Where the harness cannot link and run a program so named, shown by the failing attempt's command and lines in your report, the team's ComparisonTest1.fss moves into one_library_tests/ with its own test file, library_tests/Comparison.test keeping ComparisonTest2, and your record.md lists each line of POSITIONS (P-188, P-189) and the ledger (R-1473) that cites its old path, for the landing.",
"3. **The stages** once on your final tree: the one library's api and two components changed.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The promoted test and ComparisonTest1 on the one library (steps 1 and 2), no test first.* They catch a rename that misses a declaration or a use, so that the team's sixteen asserts, or R-1473's program, no longer compile or pass on the one library. Nothing that runs compiles ComparisonTest1 on the one library today. The smallest thing is one test file that names the team's program, and the promoted walk test.",
"- *The stages (step 3).* They catch a checker site that the renamed overloads beside the Maybe types' SQCAP bring into the one library. The gate's count stage shows it, reported and never red. The smallest thing is one count stage and one distance stage on your final tree, with no timing, since the checker is unchanged.",
"- *No walk program run apart, no whole track asked here.* The walk programs that name SQCAP (tests/ExclusionRemainderRungH.fss, ExportAlignedMembersWalk.fss, GeneratorDeclarations.fss, RangeDeclarations.fss) are gated, and the gate's system suite runs them; the onelibrary track that the skill asks of an edit of the one library's components is its rule (tests-running.md, \"When to run a whole suite\"). Nothing is put in.",
"",
"**The stages.** Both, once, with no checker timing: the one library's api and components changed, which both stages read; the checker is unchanged.",
"",
"**Rows.** The gather closes 1473 with ComparisonSqcapWalk.",
"",
"**Specification.** The specification names the operator SQCAP in its operator table (Specification/appendices/operators.tex:354), by its LaTeX glyph \\sqcap in the precedence table (basic/operators/precedence.tex:125) and in a commented line of advanced-lib/algebraic-constraints.tex:1002, and nowhere SYMMETRIC_PARTIAL (grep -rln over Specification/). Report any sentence that your change makes false.",
"",
"**For the landing.** P-189 is built; no rung edits POSITIONS. FACTS entries that your change makes false or narrows: F-522, whose class of prelude-only names counts SQCAP on Comparison (probe X's (a2), ComparisonTest1). Quote in record.md each sentence that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** Library/FortressLibrary.fsi and .fss (the declarations of Comparison, Unordered, TotalComparison, LessThan, GreaterThan and EqualTo, at their SYMMETRIC_PARTIAL lines), Library/RangeInternals.fss (its thirteen lines), ProjectFortress/compiler_tests/Compiled17ee.fss, CompilerLibrary/FortressLibrary.fsi, ProjectFortress/tests/XXXComparisonSqcapWalk.fss, renamed, and its .test if it has one; your test file for ComparisonTest1. Not: Integral and the integer types in FortressLibrary.fsi and .fss, which are B's; ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi and .fss, whose text stays (P-37); the other files of library_tests/, which M2 reads.",
"",
"**Reserved points.** A line of the team's code or tests that the rename changes, each listed. A walk program whose output changes. A refusal at load or a checker site that the new overloads bring, which the count shows.",
"",
"**Overlaps by file.** B: Library/FortressLibrary.fsi and .fss, where B edits Integral and the integer types (.fsi:470-760, .fss:770-1250 at the base) and you edit the comparison types (.fsi:105-175, .fss:140-220); no declaration is shared, the two ranges are three hundred lines apart and more, and the gather applies you first.",
].join('\n')

const B_SECTION = [
"**The mission.** The curator's P-73: the specification's saturating operators \"are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the one library declares them over the existing saturating helpers of nativeHelpers/, each a builtinPrimitive binding (P-58)\". The specification gives saturating addition and subtraction on fixed-size integers as BOXPLUS and BOXMINUS, and saturating multiplication as BOXDOT or BOXTIMES: \"These operations do not overflow.\" (Specification/basic/operators/opr-overview.tex, \"Addition and Subtraction Operators\" and \"Multiplication, Division, Modulo, and Remainder Operators\"). On ZZ, which never overflows, it declares them too, and they \"do exactly the same thing\" as the plain operations (Specification/basic-lib/basic-integers.tex:160-174, :425-470). The one library declares none (R-797). The helpers exist: simpleIntArith.intSaturatingAdd, Sub, Mul and Neg (nativeHelpers/simpleIntArith.java:269-303), simpleLongArith.longSaturating* (nativeHelpers/simpleLongArith.java:247-280), simpleUnsignedIntArith.unsignedIntSaturating* (nativeHelpers/simpleUnsignedIntArith.java:124-155) and simpleUnsignedLongArith.unsignedLongSaturating* (nativeHelpers/simpleUnsignedLongArith.java:136-165). The library's precedent is its wrapping operators, DOTPLUS, DOTMINUS and DOTTIMES (F-130): abstract on Integral (Library/FortressLibrary.fsi:477-486), and on each integer type a builtinPrimitive binding of a wrapping helper, as ZZ32's (Library/FortressLibrary.fss:898-914) and NN32's in the builtin component (ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:312-313). Under the compiler's prelude these spellings are reversed: its BOXPLUS, BOXMINUS, BOXDOT and BOXCROSS wrap, its DOTPLUS, DOTMINUS and DOTCROSS saturate, and it declares no DOTTIMES (R-348). Lines of eleven compiled test programs assert that swapped meaning, about 65 of them its saturation (P-73), so one test would mean opposite things under the two libraries.",
"",
"The curator's P-38: the prelude's own text is not repaired, since the switch-over deletes it, but a piece of the prelude that moves into the one library must be correct, so its defect is fixed in the prelude. His ground, at 01:38 UTC on 2026-12-16: \"this piece of work is moving from prelude to the one library. So it needs to be correct. Therefore, we have to fix it.\" These operators are such a piece. So you also give the prelude's declarations the specification's meaning, over the helpers that they already name (fork X10), and respell R-348's test lines once, so that each test means the same under either library. R-348's eleven programs: compiler_tests/IntSemanticsRungB, IntegerLiteralsFolding, NativeHelperFamilyIntegersCompiled and XXXBoxDotSpellingsRungW, R-348's own expected failure; library_tests/Integer3, Integer4, NN32, NN64, ZZ, ShiftTest2 and AverageTest (probe X's class a1, perf-probes/switchover-inventory/probe-x/REPORT.md, \"(a) The prelude's spellings: 67 programs\"). The search before this run (section 6, \"Before each later run\", step 2) found no other test of compiler_tests/, other_compiler_tests/ or library_tests/ whose code uses a box or dot spelling, by name or by glyph: IntLiteralWrapRepairR2, NN64WrappingNegationHelperCompiled and NativeHelperFamilyUnsignedCompiled name them only in comments, which you leave. Line citations are of 9138d2f6d0, read again on run 1's landed tree at this run's amendment, where they stand: run 1 changed none of your files but Library/FortressLibrary.fsi and .fss, outside your ranges (A's aliases after ZZ's end, C's holds and isEmpty).",
"",
"**The decisions this rung builds.** P-73, P-58, P-38, P-37, P-180. Section 3's forks X1, X2, X3, X7 and X10.",
"",
"**What you build, in order.**",
"1. **The test first,** one program on both paths, as the curator's rule for test files asks (section 3, X18): ProjectFortress/tests/SaturatingOperatorsWalk.fss with its .test: on each of ZZ32, ZZ64, NN32 and NN64, each operator at both bounds and inside them, binary BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES and prefix BOXMINUS, each value asserted by the specification's rule, as ZZ32's largest value BOXPLUS 1 is its largest value and NN32's 0 BOXMINUS 1 is 0; and on ZZ each operator equal to the plain one. It fails under walk on the base, as the operators have no declaration; echo the failure you expect, and see it. Its compiled half on the one library: on the base's code by explorations/coordinator/tools/old-fortress.sh with FORTRESS_LIBRARY=one, where its compile fails, and on your tree, after step 2, by the gate's driver over a list of your own that holds tests/SaturatingOperatorsWalk.fss one (gate.md, \"The suite on the compiled path\"), where it passes; the gate then tries it and it joins step 7's list.",
"2. **The declarations** (fork X7): abstract on Integral beside the wrapping ones; on ZZ32, ZZ64 and NN64 in Library/FortressLibrary.fsi and .fss, and on NN32 in ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss, each a builtinPrimitive binding of its type's saturating helper, in the form of the wrapping binding beside it; on ZZ, each the plain operation's body. The test passes on both paths.",
"3. **R-348's test lines respelled, the tests first** (fork X10). In R-348's eleven programs, each line that uses a box or dot spelling takes the spelling of the meaning that it asserts: a line that asserts wrapping takes DOTPLUS, DOTMINUS or DOTTIMES, and a line that asserts saturation BOXPLUS, BOXMINUS, BOXDOT or BOXTIMES; BOXCROSS and DOTCROSS go. Each value is kept, and a message that names the swapped meaning is respelled with its line. XXXBoxDotSpellingsRungW asserts the specification's meaning already: promote it (tests-writing.md, \"Promoting an XXX test\"), with BoxDotSpellingsRungWLink.test. A line that names a spelling only in its message, where the message already names the meaning that the line asserts, stays as it is: NativeHelperFamilyIntegersCompiled calls helpers, and its messages name the specification's meaning. Then run, under the prelude on the base's code, the test files that run the programs you changed, of compiler_tests/IntSemanticsRungB.test, the promoted pair and library_tests/Integer.test: each fails where its lines assert a value that the two meanings tell apart or name BOXTIMES or DOTTIMES, which the prelude does not declare yet; echo the failure you expect, and see it. The four programs that no test file runs (IntegerLiteralsFolding, library_tests/NN32, NN64 and ZZ) are respelled the same way.",
"4. **The prelude** (fork X10). In ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi and .fss, on ZZ32, ZZ64, NN32 and NN64, each box spelling binds its operation's saturating helper and each dot spelling its wrapping helper, among the helpers that the prelude already imports; BOXCROSS becomes BOXTIMES and DOTCROSS becomes DOTTIMES, on ZZ too. No declaration is added, and no other line of the prelude changes. The test files of step 3 pass under the prelude, and the four programs that no test file runs compile and run there once, by direct runs, each result reported.",
"5. **The stages** once on your final tree: the one library's api and components changed.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first, under walk and compiled (step 1).* It catches an operator missing, or a binding that wraps where it should saturate, on either path. Nothing that runs uses the saturating operators on the one library: they have no declaration there (R-797). The smallest thing is one walk program that the gate's step 7 also compiles on the one library, so that no compiled twin holds the asserts twice.",
"- *The respelled lines under the prelude, first (steps 3 and 4).* They catch a test line that asserts the swapped meaning, or a prelude declaration left swapped, so that one test means opposite things under the two libraries (R-348). The prelude's tracks pass today on the swapped meaning, so nothing that runs catches it. The smallest thing is the test files that run the respelled programs, under the prelude, before and after the prelude's fix.",
"- *The stages (step 5).* They catch a checker site that the new declarations on Integral bring into the one library. The gate's count stage shows it, reported and never red. The smallest thing is one count stage and one distance stage, with no timing, since the checker is unchanged.",
"- *No twin of the test, no run at four threads, no run of PairsRunRangesWalk apart, no whole track asked here.* The helpers are pure functions of their operands, so the thread count reaches nothing; Library/Pairs.fss's own BOXPLUS beside the new declarations is run by the gate's system suite, in tests/PairsRunRangesWalk.fss; the onelibrary track that the skill asks of an edit of the one library's components is its rule. Nothing is put in.",
"",
"**The stages.** Both, once, with no checker timing: the one library changed, the checker did not.",
"",
"**Rows.** The gather closes 797 with SaturatingOperatorsWalk, and 348 with the promoted BoxDotSpellingsRungW, R-348's reproducer under its new name.",
"",
"**Specification.** No sentence is expected to become false: the specification declares the operators that you add. Report any sentence that your change makes false.",
"",
"**For the landing.** FACTS entries that your change makes false or narrows: F-130 (the wrapping operators, declared beside yours now; its sentence that the prelude inverts the spellings and declares no DOTTIMES, false once you land). POSITIONS P-73's sentence that the specification's saturating operators \"are not in the interpreter's library\" is past once you land; quote it for the landing, which no rung edits. R-348's notes, which say that the compiled tests respell its spellings at the switch-over: quote them in record.md for the close. For the skill writer: the skill's references/compiler.md, the bullet on the prelude's reversed spellings (compiler.md:51 on 9138d2f6d0), false once you land, since the prelude's box spellings then saturate and its dot spellings wrap, as the one library's do; and references/tests-writing.md, the example compiler_tests/XXXBoxDotSpellingsRungW.test and BoxDotSpellingsRungWLink.test (tests-writing.md:123 on run 1's landed tree), which you promote.",
"",
"**Files.** Library/FortressLibrary.fsi and .fss (Integral's abstract operators, and the operators of ZZ32, ZZ64, NN64 and ZZ), ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss (NN32's operators); your tests. Not: the comparison types in the same files, which are S's; nativeHelpers/, whose helpers exist (a helper that is missing is reported, not written); the compiler, the checker and walk's glue (a binding that the compiled path cannot rewrite, or that walk refuses at load, is a reserved point, reported, not fixed here). Also yours, by P-38 and fork X10: ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi and .fss, the box and dot operators of ZZ32, ZZ64, NN32, NN64 and ZZ only; R-348's eleven programs, their lines that use these spellings only; compiler_tests/XXXBoxDotSpellingsRungW.fss and .test, promoted, and BoxDotSpellingsRungWLink.test. Not: the prelude's other declarations, whose text stays (P-38); the other lines of R-348's programs, among them the names that review-queue items 663, 664 and 666 decide in ShiftTest2, AverageTest and IntSemanticsRungB.",
"",
"**Reserved points.** A binding that the compiled path cannot rewrite or that walk refuses at load. A walk program whose output changes. A checker site that the new declarations bring, which the count shows. A line of R-348's programs whose assert does not show which meaning it means, and the spelling you gave it. A test of step 3 that still fails under the prelude after step 4, and its cause.",
"",
"**Overlaps by file.** S: Library/FortressLibrary.fsi and .fss, where S edits the comparison types (.fsi:105-175, .fss:140-220) and you edit Integral and the integer types (.fsi:470-760, .fss:770-1250 at the base; run 1's rung A put the double-struck aliases just after ZZ's declaration, which you leave); no declaration is shared, and the gather applies S first. No other rung of run 2 edits your other files: S's section leaves the prelude's text, K1 edits the compiler's Java, and the move's rule, clause 2, keeps R-348's eleven programs, and every test file that names one, out of M1's and M2's lists. Run 3's rung I, the 8- and 16-bit integer types, builds on your declarations on Integral.",
].join('\n')

const W2_SECTION = [
"**The mission.** The dispatch edge-case suite's walk rung W2 (reviews/dispatch-edge-suite-2026-12-17.md, section 8), widened at this run's amendment by R-1550, which run 1's W1 filed for this rung. Three calls where walk runs a less specific declaration than the specification:",
"- **V3, R-1309.** f(n) at n: ZZ32 = 3 runs f(xs: Object...) beside f(x: ZZ32), though f(x: ZZ32) is more specific than the varargs declaration expanded at one argument (basic/overloading.tex, \"Applicability for Functionals with Varargs and Keyword Parameters\"). Its expected failure is tests/XXXVarargsBesidePlainWalk.fss, on step 7's list under the one library, where the compiled run is right.",
"- **N1, R-1508.** f(1, 2) runs f(a: Any, b: Any) beside f(p: (NN32, NN32)). By P-46 a numeral reaches by its own coercion a declaration more specific than the one its default fits, and a tuple coerces element by element (basic/conversions-coercions.tex, \"Coercion Resolution\" and \"Coercions for Tuple and Arrow Types\"); walk does so for two parameters (same(a: NN32, b: NN32) in tests/NumeralMostSpecificWalk.fss), not for one pair parameter; both libraries run f(p) (the design's probes/DeNumeralTupleParam.fss; on run 2's base build, walk f(a: Any, b: Any) and the compiled prelude f(p: (NN32, NN32)), section 9).",
"- **R-1550.** A dotted call that a subtrait's m(xs: ZZ32...) and an inherited m(x: ZZ32, y: ZZ32) both take at two arguments, x.m(n, n) at x: U = O with trait U extends T, runs either one by the order of the overloads, since walk's choice at a call reads no receiver; the receiver makes U's varargs m the more specific (basic/overloading.tex, \"Applicability to Dotted Method Calls\" and \"Overloading Resolution\"). The order follows whether the run analysed the component or loaded it from walk's cache: W1's probe explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsTwoArgumentCall.fss printed U.var in each run that analysed it and T.two in each from the cache, and its converse, DottedVarargsConverseCall.fss, ran T's varargs m at the two-argument call once in 23 runs (R-1550's notes; W1's SKEPTIC.md, decision 7). W1 made walk's load check read an object's dotted methods with their receivers (interpreter/evaluator/values/Constructor.java:399-403, Overload.MethodOverload; F-435); the choice at a call does not yet. The compiled checker refuses the same call as ambiguous (R-1553), a checker row for a later run, so the case cannot go into a program on step 7's list (fork X28).",
"Walk chooses in OverloadedFunction.bestMatch and its helpers (interpreter/evaluator/values/OverloadedFunction.java:2897-3544 on run 1's landed tree: bestMatchForNumerals :2943, belowByNumerals :2992, bestMatchInternal :3214, preferredDeclaration :3292, declaredBelow); run 1's rung W1 edited the file's load check above them (:226-2773), and the citations were found again on the landed tree at this run's amendment. The design's later varargs and numeral cases (V4, V5, V15, N2: R-1505, R-1509 and their compiled siblings) are not yours: their homes are on step 7's list and the compiled path gets them wrong, so each waits for its compiled rung. With them, the post-batch review's review-routed.1: W1's tests/ReturnRuleTupleInstanceRefused.test keys its refusal on walk's words or the checker's, should be a subtype of the return type of, which the checker's message breaks across a line, so the gate's step 7 does not take the program under the compiled path (reviews/batch-42-review.md, section 5, \"Step 7\"); no other rung of this run edits that file.",
"",
"**The decisions this rung builds.** P-46, P-180, P-181. Section 3's forks X3, X17, X18, X19 and X28.",
"",
"**What you build, in order.**",
"1. **The test first.** N1 written into tests/NumeralMostSpecificWalk.fss, form W7: each declaration returns its label, and the program asserts that f(1, 2) runs f(p: (NN32, NN32)) and f(a, a) for a: ZZ32 runs f(a: Any, b: Any) (the design's section 4, N1). It fails under walk on the base; echo the failure you expect, and see it. R-1309's test is its expected failure as it stands.",
"2. **The suite's case N6,** in the same file, since no other rung may edit it: k(x: NN32) beside k(x: Any), where k(4294967295) runs k(x: NN32) and k(4294967296) runs k(x: Any); and kk(a: NN32, b: NN32) beside kk(a: Any, b: Any), where kk(1, 4294967296) runs kk(a: Any, b: Any) (the design's N6; probes/RvNumeralBeyondRange.fss). It passes on every path today; it is no test first.",
"3. **R-1550's test first** (fork X28): a new walk program, tests/DottedVarargsMethodChoiceWalk.fss, off step 7's list, form W7: W1's probe's declarations, each returning its label, and the program asserting that x.m(n, n) at x: U = O and O.m(n, n) run U's varargs m. Seen failing on the base's code through the harness in a call from walk's cache: two calls of harness-one.sh with one scratch folder, the second of which starts from the cache that the first filled (the script's head); echo the failure you expect at the second call, and see it.",
"4. **The choice** (fork X19): a varargs declaration whose expansion at the call's number of arguments is less specific than a plain declaration loses to it; a numeral's coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters; a dotted method's declaration is read with its receiver, the type that declares it, as the load check reads it. The tests pass, R-1550's at two calls of the harness, the second from the cache. Then R-1309's test is promoted (tests-writing.md, \"Promoting an XXX test\"): git mv to tests/VarargsExpansionDispatch.fss, the design's name for the varargs dispatch family, with its component line and its comment; no other line. Step 7's list names the old file and needs no edit: the step drops it as gone and tries the new name.",
"5. **The key of tests/ReturnRuleTupleInstanceRefused.test** respelled so that the checker's message, which breaks a line inside it, meets it: should be a subtype of the\\\\s+return type of in place of should be a subtype of the return type of, its backslash written twice since the file is read as java.util.Properties (tests-writing.md); walk's half of the key unchanged. No test first: the key is a test's own text.",
"6. **The neighbours,** under walk on the base and on your final code: the design's probes/DeVarargsBesideGenericOne.fss (R-1505), DeVarargsBesideTwoAny.fss, RvVarargsValidTwin.fss and DeNumeralVarargs.fss (R-1509), and W1's probes/DottedVarargsConverseCall.fss (R-1550's converse), each twice from one private caches folder. An answer that changes is reported, and the gather notes its row.",
"7. **The renamed program and the respelled key compiled,** tests/VarargsExpansionDispatch.fss and tests/ReturnRuleTupleInstanceRefused.fss, on the one library by the gate's driver over a list of your own that holds both (gate.md, \"The suite on the compiled path\"): the first passes, as it must on step 7's list, and the second's refusal meets its key, as step 7's judge reads it.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first (step 1) and R-1309's expected failure promoted (step 4).* They catch walk running the less specific declaration at either call. Nothing that runs asserts N1 under walk, and R-1309's test passes today only as an expected failure. The smallest thing is N1 in its family's home and the promotion of R-1309's own test.",
"- *N6 (step 2), no test first.* It catches a later change that moves a numeral past its type's range onto the wrong declaration. Nothing that runs holds the case today (the design counts it among those not covered). The smallest thing is the case once in the same home, which no other rung may edit.",
"- *R-1550's test first, from walk's cache (steps 3 and 4).* It catches walk running T's plain m where the receiver makes U's varargs m the more specific. Nothing that runs holds the call: W1's test asserts only the calls that the varargs method alone takes, since the choice varied, and the gate's suites start from empty caches, where the base runs U's. The smallest thing is one program with the two calls, run once from walk's cache before and after the fix.",
"- *The respelled key (step 5) and its compiled run (step 7).* It catches the compiled path's half of R-1515's refusal held by no gated run: step 7 tries the program at each gate and does not take it, since the key misses the checker's words. The smallest thing is the key respelled and the program once in the driver's run that step 7 of your section makes anyway.",
"- *The neighbours (step 6).* They catch a varargs, numeral or dotted call near yours whose answer your change moves. Nothing that runs holds these probes. The smallest thing is each named probe twice under walk, on the base and on your code, the second run from the cache.",
"- *The renamed program compiled (step 7).* It catches the promoted file failing on the one library under its new name, which the gate's step 7 only tries and counts, since it drops the old name as gone. NumeralMostSpecificWalk, which keeps its name, the gate's step 7 runs as listed. The smallest thing is the driver over a list of your own that holds the new name.",
"- *The system suite* is the skill's rule for a change of walk (tests-running.md, \"When to run a whole suite\"); this section asks none beyond it.",
"",
"**For the skeptic.** The drift check (section 3): which declaration a call runs is a dispatch choice; a second rule beside the one that it widens is a finding, and so is a reading of a dotted method's receiver at the call that differs from the load check's (Overload.MethodOverload).",
"",
"**The stages.** None: your edits are walk's, which neither stage reads. List your files (STAGE_BLIND).",
"",
"**Rows.** The gather closes 1309 with VarargsExpansionDispatch, 1508 with NumeralMostSpecificWalk and 1550 with DottedVarargsMethodChoiceWalk. R-1553, the checker's half, stays open, its notes naming your program as the case's walk half, to move into DottedVarargsMethodDispatch with its fix.",
"",
"**Specification.** Report any sentence that your change makes false.",
"",
"**For the landing.** F-366, a numeral's reach on both paths, which your change widens under walk to a pair parameter, and F-435, whose limit \"walk's choice at a call reads no receiver (R-1550, R-1271)\" your change narrows: quote in record.md each sentence that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** interpreter/evaluator/values/OverloadedFunction.java, the choice at a call only, from addOverload (:2790) to make (:3783); walk's numeral coercion where the reach lives outside that file (interpreter/evaluator/values/Coercions.java), not at its lines that read the lifted coercion's prefix (:56, :123, :157, :253-256), whose constant run 1's rung L changed, nor Numerals.java's size conditions, rung Z's; interpreter/evaluator/values/Overload.java where the choice needs the receiver's reading that Overload.MethodOverload gives; tests/NumeralMostSpecificWalk.fss; tests/XXXVarargsBesidePlainWalk.fss, promoted; tests/DottedVarargsMethodChoiceWalk.fss, new; tests/ReturnRuleTupleInstanceRefused.test, its key. Not: the load check in OverloadedFunction.java (:226-2773), W1's, which landed, and its FunctionalMethodMeets (:2582), which the dispatch suite's C3 deletes in run 3; tests/DottedVarargsMethodDispatch.fss, on step 7's list (fork X28); explorations/compile-ladder/gate/suite-compiled.tsv, M2's; the compiled path.",
"",
"**Reserved points.** A listed program whose verdict changes. A walk program of the suite whose output changes. A neighbour's answer that changes. A call of the library's own dotted methods whose choice changes under the receiver's reading, which the system suite shows.",
"",
"**Overlaps by file.** None in run 2: W1, which edited OverloadedFunction.java's load check and wrote ReturnRuleTupleInstanceRefused, landed in run 1, and no other rung of run 2 edits a file of yours.",
].join('\n')

const Z2_SECTION = [
"**The mission.** Run 1's post-batch review checked each place where a rung of run 1 decided again what other code already decides (reviews/batch-42-review.md, section 7), and found two of rung Z's. First, a size's fit to its kind: a nat parameter's values are those of NN32, 0 to 4294967295, and an int parameter's those of ZZ32 (F-140). The class loader decides it in runtimeSystem/Naming.java, refusedInstance (:1308-1362, its own constant NN32_MAX at :1299, the fit at :1310-1320), words it 'X: the static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', and refuses the instance with a java.lang.Error (item 701's default); the checker decides it in scala_src/typechecker/TypeWellFormedChecker.scala, sizeOutOfRange (:176-201, its own constants at :168-170), in the same words without the instance's name, with an int form and a form for either kind; walk decides it where it binds a size, in interpreter/evaluator/EvalType.java, bindGenericParameters (:243-327, the fit at :278-298), and in forIntBase (:474-480) and forIntBinaryOp's overflow (:512-519), in words of its own: 'Static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295', with no article and no full stop, and the team's 'Negative nats are unNATural: N' for a size below 0 (:282, the team's line). At run 1's base Naming.java held no such check (git show cc98657cc4: of the file has no NN32_MAX). Second, the loader walks a size condition's postfix spelling by a stack of its own (Naming.java:1322-1357), beside Naming.foldSize's walk over the same spelling (:1378-1397), each recognising the four operators by its own literals (:1332, :1384); both call sizeOp, and the comparisons go through sizeCompare, which run 1's skeptic made one (e5b4228e84), and the checker and walk reach the same two through nodes_util/SizeConditions.java. You make each one function in Naming, beside sizeOp and sizeCompare, which every place calls, and delete each copy and the code that it leaves without a caller. The curator's words, which this rung carries out with K1: \"I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate.\" It changes no program's result: every size that is accepted or refused today is accepted or refused so after, on each path, and only walk's wording changes, to the words that the checker and the loader already give (fork X27).",
"",
"**The decisions this rung builds.** P-40 and F-140 (the range of a size), P-180, the curator's rulings on tests written first (section 3), and his rule that a consolidation deletes every copy that it replaces and every piece that it leaves without a caller (coordinator/HELD.md, his words of 19:00 UTC on 2026-12-17). Section 3's forks X3 and X27, and its drift check.",
"",
"**What you build, in order.**",
"1. **The guard, first,** in its own commit, your first, which touches no other file: compiler_tests/IntArithBeyondRun.fss and its .test, modelled on NatArithBeyondRun (object IBox[\\int i\\](v: ZZ32), next[\\int i\\](): ZZ64 = sz64[\\i + 1\\](IBox[\\i + 1\\](0)), called at next[\\2147483647\\]() after REACHED; the keys compile, link, run, run_exits_nonzero=true, run_out_contains=REACHED, run_out_does_not_contain=PASS, run_err_contains=out of range for an int parameter): the class loader refuses the instance at 2147483648 with the int words (Naming.java:1320), the one bound of a kind that no gated test holds today (below). It passes on the base through the harness, and on each of your commits. It is no test first: it passes before your change and after it, as K1's guard does.",
"2. **The fit, once.** One function in runtimeSystem/Naming.java that answers whether a size, as a java.math.BigInteger, fits a nat kind, an int kind or either, and gives the refusal's words for a size so shown: the checker's three forms, 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form and the form for either. refusedInstance calls it and keeps its instance's name before the words and its java.lang.Error; TypeWellFormedChecker.sizeOutOfRange calls it and keeps its fold of a size and its static error; walk's three places call it and keep their errors, their words now the shared ones. Delete NN32_MAX, the checker's three constants and walk's literal bounds where nothing else reads them. One commit.",
"3. **The postfix spelling, once.** One evaluator in Naming.java of a size's postfix spelling, its operands and operators joined by ENTER, which foldSize reads to spell its result and refusedInstance reads to decide each condition, each operator recognised in one place. One commit.",
"4. **The keys that spell walk's old words,** respelled to the shared words: tests/NatPowerOutOfRangeWalk.test:1, 'Static argument 4294967296 is out of range for a nat parameter', which a grep of the test folders for 'Static argument' and 'unNATural' finds alone at run 1's landing; each other key that your run of the suites shows. One commit.",
"5. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *No test first; one guard (step 1).* A consolidation has no wrong behaviour that a test written first could catch (the curator's rulings of 2026-12-16). The wrong outcome that the move could bring is a size whose fit changes on one path, at a kind's bound above all, or a condition that the loader decides otherwise. Gated tests that already run hold most of the bounds: walk, tests/NatBigSizeWalk.fss (Box[\\4294967295\\] accepted), NatPowerOutOfRangeWalk, NatPowerOverflowWalk and XXXNatBeyondNN32Walk (a nat refused), and for the int kind XXXIntBeyondZZ32Walk and XXXIntBelowZZ32Walk, expected failures with no .test, green while walk refuses IBox[\\2147483648\\] and IBox[\\0 - 2147483649\\] and red once it reads either (tests-writing.md, \"How XXX works\"); the checker, compiler_tests/NatRtBigSize (accepted) and XXXNatRangeChecker and XXXNatArithRangeChecker (refused at 2147483648 for an int, and at 4294967296 and 2^5000 for a nat); the loader, NatRtBigSize (accepted at 4294967295) and NatArithBeyondRun (a nat refused at -1), SizeLoaderConditionCompiled and run 1's size-condition tests for the conditions. No gated test holds the loader's int fit at either bound, since no compiled program computes an int size at an instance (a grep of the compiled test folders for [\\int  finds the checker's refusals and NatArithInferChecker alone), nor the checker's int kind below -2147483648. The smallest thing for the loader is the guard of step 1, one program at the upper bound, as NatArithBeyondRun holds one bound; the two lower bounds are a reserved point, one program of your skeptic's at each. The suites that the skill asks of a change of the checker and of walk run every test above (ant testQuick, ant testOneLibrary, ant testSystem; tests-running.md, \"When to run a whole suite\").",
"- *The stages with the checker's timing (step 5).* They catch a declaration of the one library whose size the checker's new call refuses or accepts otherwise, and a slowdown of the checker, which P-148 asks every change of the checker to time. The gate's count stage shows a changed count, reported and never red, and nothing times the checker but this step. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"- *No byte oracle.* Your change is in the compiler's and the run time's own code, not in a class file that the code generator writes; a size that the loader accepts or refuses otherwise shows in the suites above. Nothing is put in.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala and in Naming, which the checker reads through SizeConditions.",
"",
"**For the skeptic.** The drift check (section 3, \"The drift check, for every skeptic\"): after the move, Naming holds the one fit with its words and the one postfix evaluator; a bound of a kind, a wording of the refusal, or a walk over a size's postfix spelling left elsewhere is a finding, found by the search that section 3 asks.",
"",
"**Rows.** None closes: your work is the post-batch review's two decision sites, its list for run 2, item 11 (a) and (b).",
"",
"**Specification.** Appendix I's entries say that the compiled class loader checks a size and a type's size conditions where it makes an instance's class (appendices/changes.tex:4467-4469, :6801-6806, :7437), which stays true: the loader still decides, through the one function. Report any sentence that your change makes false.",
"",
"**For the landing.** F-140 and F-547 name Naming.refusedInstance and the loader's functions; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none. Revival change: none, since no rule of the language changes; say so in record.md with the reason.",
"",
"**Files.** runtimeSystem/Naming.java (refusedInstance, foldSize, the new functions, NN32_MAX); scala_src/typechecker/TypeWellFormedChecker.scala (sizeOutOfRange and its constants); interpreter/evaluator/EvalType.java (the fit in bindGenericParameters, forIntBase and forIntBinaryOp's overflow); tests/NatPowerOutOfRangeWalk.test and each key that your suites show spelling walk's old words; your guard, compiler_tests/IntArithBeyondRun.fss and .test. Not: nodes_util/SizeConditions.java, sizeOp and sizeCompare, which already decide once; the loader's refusal's type, a java.lang.Error by item 701's default; InstantiatingClassloader.java, which calls refusedInstance and needs no edit while its signature stays; the code generator's and NamingCzar's spelling of a size, which writes the postfix form and decides no fit.",
"",
"**Reserved points.** A size that one path accepts or refuses otherwise after your change. The two lower bounds that no gated test holds, the loader's int kind and the checker's int kind at -2147483649: one program of your skeptic's at each, on the base's code and on yours. A key of a team test that spells walk's old words. A sentence of the specification that names walk's words.",
"",
"**Overlaps by file.** None: no other rung of run 2 edits a file of yours. K1 edits runtimeSystem/'s Instantiater.java, InstantiationMap.java and MethodInstantiater.java, not Naming.java; W2 edits walk's OverloadedFunction.java and Coercions.java, not EvalType.java.",
].join('\n')

const M1_SECTION = [
"**The mission.** P-37: one library, the interpreter's, becomes the library that the compiler checks, and the compiler's prelude is deleted, its tests kept. The tests' move rides the batches as filler, at the curator's \"Agreed.\" of 10:16 UTC on 2026-12-14 to the recommendation that named it (representation-design/00-rungs.md, \"The switch-over's riding rungs are in no row\"). Probe X ran the prelude's three compiled tracks with FORTRESS_LIBRARY=one on b8fccfd90d, climb batch 41's landing, which run 1 of this batch has changed since (its rungs added, changed, renamed or deleted 47 paths of compiler_tests/, which the move's rule, clause 2, keeps out, and changed the checker, the loader and every class file's version under the rest): 2,225 of their 2,463 JUnit tests pass as written outside R-1299's cascade, the cascade's 440 programs passing in a rerun of their own (F-522). Its classes of each failing program are in explorations/perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv, and each failing step's first message in failures-b8fccfd90d.tsv; a program that the first file does not hold, or holds as class (f), passed. You move the plain tests of ProjectFortress/compiler_tests/ that pass as written into ProjectFortress/one_library_tests/, where the onelibrary track runs them against the one library, by the move's rule (section 3, \"The move's rule, for M1 and M2\"): about 200 of its 1,225 test files on run 2's base (1,202 at 9138d2f6d0, before run 1 added 23; git ls-tree at 083f4d17c3) by the planner's count (section 9), of which the rule keeps out about 560 that a line of the record or the skills names, about 300 expected failures, the gate's concurrency programs and the tests that this batch's other rungs touch or whose operators they change. Your count is the rule's, not this estimate. A move fixes nothing and changes no line of a program, so it has no test first (the curator's words of 01:42 UTC on 2026-12-16, in P-102's history): its proof is the gate's onelibrary track, which runs each moved test in its new place, and its count of the four compiled tracks by their sum, which shows that nothing is lost.",
"",
"**The decisions this rung builds.** P-37; the curator's \"Agreed.\" of 10:16 UTC on 2026-12-14; probe X's defaults, the coordinator's, put to him at 08:54 UTC that day as answered by file, his \"Agreed.\" answering the recommendation that named \"probe X's result folded in\", but for review-queue item 319, reopened (the rung table's note on the riding rungs); P-180. Section 3's forks X1, X2, X3 and X8, its move's rule and its principles.",
"",
"**What you build, in order.**",
"1. **The list.** A script under your tmp/ that applies the move's rule to compiler_tests/: the test files, their programs by each tests= line, probe X's classes, the components and apis each imports from the folder, the operator names, the gate's concurrency programs, and a grep of the record's files and the skills for each file's name. Your report gives its count and the count that each clause removed.",
"2. **Before the move.** The listed test files run under the one library in one JVM at their old place: ONE_JVM=1 FORTRESS_LIBRARY=one with the harness's junit.sh, one_library_tests/OneLibraryComponents.test named first, with a private copy of your tree's default_repository/caches-one (tests-running.md, \"Compiled tests\"). Each passes; one that fails leaves the list, named with its first failure line.",
"3. **The move,** in one commit: git mv of each listed test file with its programs and the helpers that move with it; each moved test file's STATIC_TESTS_DIR line, where it has one, naming one_library_tests or dropped; no other line changed.",
"4. **No moved test reads the prelude:** a grep of the moved programs for CompilerSystem, CompilerBuiltin, CompilerLibrary, CompilerAlgebra, JavaString, ZZ32Vector and StringVector prints nothing (R-1299's trigger).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The run before the move (step 2).* It catches a listed test that no longer passes under the one library on this run's base, since probe X ran on an earlier tree, so that a test that fails would move. Nothing that runs tries the prelude's tests under the one library. The smallest thing is the listed test files once under the one library at their old place.",
"- *The grep for the prelude's names (step 4).* It catches a moved program that reads the prelude, R-1299's trigger, which would fail every later link of the onelibrary track's JVM. The gate would show it only as a cascade of failures on the merged tree. The smallest thing is one grep of the moved programs.",
"- *No run after the move and no whole track by the rung.* A moved test that fails in its new place, or a test lost, is caught by the gate's onelibrary track and its count of the four compiled tracks by their sum (62978c980a). Nothing is put in.",
"",
"**The stages.** None: your paths are test files. List your files (STAGE_BLIND).",
"",
"**Rows.** None closes. A row whose reproducer or notes name a moved file by its folder is none, by the rule's clause 5.",
"",
"**Specification.** None: no test's text changes.",
"",
"**For the landing.** FACTS entries whose counts the move changes: F-522 and F-496 (the prelude's tracks now hold fewer tests); quote the sentence for the landing. For the skill writer: references/tests-writing.md, \"Where a test goes, and how it passes\", whose bullet on one_library_tests/ says it holds \"a test of a binding of the one library, or of a defect that only that library shows\": it now also holds the team's compiled tests moved onto the one library.",
"",
"**Files.** The moved files of ProjectFortress/compiler_tests/ and their new places in ProjectFortress/one_library_tests/. Not: any other folder of tests, which are M2's; explorations/compile-ladder/gate/suite-compiled.tsv, M2's; build.xml; the files that S edits (Compiled17ee) and B's (R-348's programs of compiler_tests/ and the test files that name them); every file that a rung of batch 42 edits or adds, in any run (the move's rule, clause 2).",
"",
"**Reserved points.** A listed test that fails at its old place under the one library, where probe X classed it passing. A test that stays because a helper of its is shared with a test that stays.",
"",
"**Overlaps by file.** None: M2 moves files of other folders into the same folder, under names of their own (the rule's clause 7), and edits the step 7 list, which you do not.",
].join('\n')

const M2_SECTION = [
"**The mission.** The rest of the tests' move that is mechanical now, by P-37 and probe X's defaults, as M1's mission gives them. First, ProjectFortress/other_compiler_tests/ and ProjectFortress/library_tests/, by the move's rule: about 28 and 4 test files by the planner's count; the rule keeps out the gate's ten concurrency programs of other_compiler_tests/ (ATOMIC_OTHER), library_tests/Comparison.test (S's and the prelude's), R-348's and the harvest's programs, and the tests that fail as written. Second, the four real gaps of the one library that the prelude's tracks show, each moved as an expected failure, probe X's default, the coordinator's, which the curator's \"Agreed.\" of 10:16 UTC on 2026-12-14 to the recommendation that named it did not answer one by one: compiler_tests/ExportVarRungX (R-343, the exported variable beside the library's shared), library_tests/RR64FunctionsRungF (R-1000, round of an RR64), compiler_tests/XXXStridedRangeRungT (R-661, a strided range with no generator; it pins R-514's prelude text today) and compiler_tests/XXXVarargsContractUse (R-701, a function with a contract), each failure as probe X quotes it (explorations/perf-probes/switchover-inventory/probe-x/REPORT.md, \"(e) Real gaps of the one library\"; failures-b8fccfd90d.tsv). Third, step 7's list (explorations/compile-ladder/gate/suite-compiled.tsv), which names each program with the library it runs under, \"one\" where it passes there, else \"prelude\": 107 of its 110 \"prelude\" programs pass under the one library as written (probe X, \"1.3 Step 7's 110\"; step7-110-one-b8fccfd90d.tsv), so their column turns to \"one\", the list's own rule. On run 1's landed tree the list holds 436 programs, 326 under the one library and 110 under the prelude, the same 110 that probe X ran; run 1's rung U changed one of the 107, tests/GenericBesidePlainTwoBounds.fss (de341d88bc), so step 4's run decides it as it decides each. Its three failures, tests/FixedWidthOverflowRungB.fss (R-1277), tests/emptyLoop.fss (R-747) and tests/GenericMethodOverloadSetWalk.fss (R-1482), keep \"prelude\" and get one-library expected failures where the harness can name their programs in place (fork X9). As M1's, your rung has no test first (the curator's words of 01:42 UTC on 2026-12-16, in P-102's history): its proof is the gate's onelibrary track and its summed count, and, for step 7's lines, the gate's step 7.",
"",
"**The decisions this rung builds.** P-37; the curator's \"Agreed.\" of 10:16 UTC on 2026-12-14; probe X's defaults, the coordinator's, the seven real gaps moved as expected failures among them, put to him at 08:54 UTC that day as answered by file, but for review-queue item 319, reopened; P-180. Section 3's forks X1, X2, X3, X8 and X9, its move's rule and its principles.",
"",
"**What you build, in order.**",
"1. **The lists** of other_compiler_tests/ and library_tests/, by the move's rule, as M1's step 1; your report gives each count and the count that each clause removed.",
"2. **Before and the move,** as M1's steps 2 and 3, for the two folders, in one commit of moves.",
"3. **The four gaps,** one at a time, each its own commit: the test file and its programs moved into one_library_tests/, named XXX where they are not (XXXExportVarRungX, XXXRR64FunctionsRungF; XXXStridedRangeRungT and XXXVarargsContractUse keep theirs), each test file keeping the step keys that it has (compile, link, run), so that its count of JUnit tests stays, and its keys gaining the failure that the one library gives (tests-writing.md, \"Writing an XXX test\"; the harness makes one JUnit test of each step key and of each run, FileTests.java:1195-1230); in the shell command that first runs each, the failure echoed as Expected failure:, and the run failing that way. Each row's whole new line or note in record.md names the moved test: R-343's reproducer, none today, becomes XXXExportVarRungX; R-1000's, R-661's and R-701's notes name theirs. Each gap moves whole, with the components and apis it imports from its folder (ExportVarRungX with ExportVarRungXApi.fsi and .fss, ExportVarRungXLib.fss and ExportVarRungXLibApi.fsi). Then, for the landing's routing, your record.md lists every line of the ledger and of FACTS that names a moved gap file: a grep of the ledger for ExportVarRungX, RR64FunctionsRungF, XXXStridedRangeRungT and XXXVarargsContractUse hits rows 73, 320, 330, 343, 344, 514 and 604 at 9138d2f6d0 and again on run 1's landed tree, and of FACTS.md the entries F-22, F-120, F-122 and F-496; give each line's file and number, the words that name the file, and its new path or name. R-514's reproducer is ProjectFortress/compiler_tests/XXXStridedRangeRungT.fss by its folder, and its expected failure pins the prelude's text, which the move takes away: give R-514's whole new line in record.md with its new reproducer, a test that still shows R-514's gap where one does, else none with the reason in its notes.",
"4. **Step 7's list.** The 107 lines turned from \"prelude\" to \"one\" in one commit, their program paths unchanged, and the list's header comment untouched. First the 107 run under the one library by the gate's own driver over a copy of the list that holds only them, as probe X ran it (explorations/coordinator/tools/suite-compiled/run.sh <copy> - tmp/<your slug>/s7 tmp/<your slug>/s7-out, detached): LISTED 107 PASS 107. A program that fails keeps \"prelude\", named.",
"5. **Step 7's three** (fork X9), one at a time: a test file in one_library_tests/ for each, XXXOneLibrary<Name>.test, naming the walk program where it stands by a relative path, as one_library_tests/OneLibraryComponents.test names the library's files, keyed on the failure that probe X quotes (R-1277 and R-747 at the compile, R-1482 at the run), its failure echoed and seen; where the harness cannot compile, or for R-1482 link and run, a program so named, no file is written, and your report gives the failing attempt, its command and its lines, and the row's note.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The runs before the moves and before the list's turn (steps 2 and 4).* They catch a test, or a listed program, that no longer passes under the one library on this run's base, since probe X ran on an earlier tree, so that it would move, or turn to \"one\", failing. Nothing that runs tries them under the one library before they move. The smallest thing is the listed tests once at their old place and the 107 programs once by the gate's driver.",
"- *Each gap's expected failure seen (step 3) and step 7's three (step 5).* They catch an expected failure whose key the one library's failure does not meet, which would pass for another reason. Nothing that runs holds these gaps under the one library. The smallest thing is each test's failure echoed and seen once.",
"- *No run after the move and no whole track by the rung.* A moved test that fails in its new place, a test lost, or a turned line that fails, is caught by the gate's onelibrary track, its count of the four compiled tracks by their sum, and its step 7. Nothing is put in.",
"",
"**The stages.** None: your paths are test files and one list under explorations/. List your files (STAGE_BLIND).",
"",
"**Rows.** None closes. The gather writes R-343's and R-514's whole new lines with their reproducers, the notes of R-1000, R-661, R-701, R-1277, R-747 and R-1482 that name their one-library expected failures, and the moved paths in rows 73, 320, 330, 344 and 604, as your record.md gives them, each linted with ledger.py check --rows; the FACTS lines that name a moved gap file (F-22, F-120, F-122, F-496) go to the landing, which no rung edits.",
"",
"**Specification.** None: no test's text changes but four tests' keys.",
"",
"**For the landing.** As M1's: F-522 and F-496; and F-522's step 7 counts, now 107 programs more under the one library. The skill's references/tests-writing.md passage that M1 lists.",
"",
"**Files.** The moved files of ProjectFortress/other_compiler_tests/ and ProjectFortress/library_tests/, the four gaps' files and their new places in ProjectFortress/one_library_tests/, your step 7 expected failures, and explorations/compile-ladder/gate/suite-compiled.tsv at its 107 lines. Not: ProjectFortress/compiler_tests/ beyond the three gaps' files, which are M1's; library_tests/Comparison.test, ComparisonTest1.fss and ComparisonTest2.fss (S's, and the prelude's); R-348's programs of library_tests/ and Integer.test, which names four of them (B's); the walk programs of ProjectFortress/tests/, which stay where they are; every file that a rung of batch 42 edits or adds, in any run (the move's rule, clause 2); build.xml.",
"",
"**Reserved points.** A listed test that fails at its old place under the one library, where probe X classed it passing. A gap whose one-library failure is not the one that probe X quotes. A program of step 7's 107 that fails under the one library.",
"",
"**Overlaps by file.** None: M1 moves files of compiler_tests/ into the same folder, under names of their own (the rule's clause 7), and does not edit the step 7 list.",
].join('\n')

const K1_ENTRY = { id: 'K1', slug: 'rung-compiled-flatten-one-function', path: '/home/user/fortress-compiled-flatten-one-function', branch: 'wip/rung-compiled-flatten-one-function', expectedMinutes: 360, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Tuple spreading as one function, and descriptors chosen by role: the six implementations of today's flatten made one run-time function, the call lines that choose a descriptor's form by flags given roles, jvmMethodDesc folded into jvmTypeDesc, proved byte for byte (the rung table's K1)",
    blurb: "the first consolidation of the representation program: today a parameter of a declared tuple type travels as its elements (F-378), a decision written in six places of the code generator and the class loader and chosen at about 110 call lines by boolean flags; the representation rungs extend it to value types and would add a seventh copy. K1 makes the six one string-level function in a run-time class that the loader can load, and the call lines name a role in place of flags. It changes no behaviour, so it has no test first: its proof is the byte oracle across two builds, zero class files differing, every class compared, and the suites. Beside it, its guard: three of the dispatch edge-case suite's cases of the argument's shape that pass on every path today, a pair inside the argument among them, written into their family's home, renamed, before the first change, and kept green by every commit. No timing.",
    section: K1_SECTION,
    pointsToReport: [
      "The new function as made: its class, its file, its signature, its roles, and the run-time core's rule kept (no class of the checker or of nodes reached).",
      "Each of the six places and the factory's spread, by file and member, before and after; each call line by role, counted before and after (by a grep of the call shapes).",
      "The fold of jvmMethodDesc into jvmTypeDesc: each answer that the fold would change, and the role that keeps it.",
      "The byte oracle's lines, base build against your tree: jars and entries compared, the path replacement used, the differing count, the Fail over lists, the stamped classes, each program's PASS, and the negative control.",
      "Each class file that differed at any point, the ladder's step that explained it, and what you did.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "The guard: the renamed home and its three cases, passing on the base and on your final tree, under walk and compiled on the one library; its commit, your first, by its hash, which lands alone if the rest does not.",
      "The text of CodeGen.java that the distance stage anchors, untouched, or the stage's run if an edit reached it.",
      "Each open row that cites a file you edited, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "P-192", "P-191", "F-378", "F-354", "F-521", "doc:explorations/representation-design/00-rungs.md#How each rung is verified",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.2 A method's descriptor, and today's flatten (tuple spreading): 6 implementations, ~107 choosing call sites",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.1 The definition",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#4.1 Needed: they block or de-risk named representation rungs",
      "doc:explorations/representation-design/01-table-and-codegen.md#4.1 Entries, and the flatten function",
      "doc:explorations/representation-design/01-table-and-codegen.md#2.5 Where the table lives, and who reads it",
      "doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@jars",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    public static String jvmMethodDesc(com.sun.fortress.nodes.Type type,",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiationMap.java#    public String getFieldDesc(String s, boolean flattening_tuples) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#A. The argument's shape",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "One table of representations, triggered by representation, never by a name; the flatten is the table's function.",
      "Decisions A and B as one mechanism, which the consolidation rungs prepare.",
      "Today's tuple spreading, the behaviour that the rung keeps.",
      "Two cold compiles by one build give the same class files, RangeInternals' four classes too, so the oracle compares every class; no run has yet compared two builds, so yours is the first.",
      "Every class at version 69, its frames from the registry and no fall-back, so a Fail over line or a VerifyError on either side is a finding.",
      "The byte oracle and the suites as the proof, no test first.",
      "The six places and the call lines.",
      "The oracle's steps, the comparator and the ladder for a difference.",
      "K1's content, roles and placement.",
      "The flatten that the new function becomes.",
      "The run-time core's rule, no class of the checker.",
      "A comparison of two trees' jars replaces the trees' paths first.",
      "The clone that folds into jvmTypeDesc.",
      "The loader's flag, one of the six places.",
      "No test first for a consolidation, a rename or a move, and the principles held for his review.",
      "The guard's cases A13, A14 and A15, their outlines, answers and probes.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-192", "F-378", "F-354", "doc:explorations/representation-design/00-rungs.md#How each rung is verified",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.2 A method's descriptor, and today's flatten (tuple spreading): 6 implementations, ~107 choosing call sites",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.1 The definition",
      "doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@jars",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const Q_ENTRY = { id: 'Q', slug: 'rung-checker-function-value-generic-arrow', path: '/home/user/fortress-checker-function-value-generic-arrow', branch: 'wip/rung-checker-function-value-generic-arrow', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "An overloaded function passed at a generic arrow that two of its declarations fit refused by the checker as ambiguous, as P-181 makes it a static error (R-1491; the dispatch edge-case suite's case F4)",
    blurb: "an overloaded function passed to a generic function, app2(hh) with hh over ZZ32 and over String, gets the instance that the order of the declarations picks, since the checker solves an Or by its first solvable branch (R-1491). The team's rules and P-181 make it a static error, and the call writes its static arguments, as the specification words the mirror case. Run 1's rung C took the earlier rung Q's other read, R-1113. One compiled refusal test first; then the refusal at the call's inference; the count stage and the distance stage once, with the checker's timing (P-148).",
    section: Q_SECTION,
    pointsToReport: [
      "The test, failing on the base with its expected failure echoed, and passing after.",
      "The refusal as made, by file and member, and its words.",
      "The count's and the distance's tables after your change, against the last landed gate's; each new refusal in the one library, by place.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1491", "P-181", "P-148", "doc:explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md#Short answer",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The overloaded function value whose instance the order of declarations picks, which closes.",
      "An order of declarations never decides a call: it is refused, or a rule decides it.",
      "The checker's speed, timed before and after.",
      "Why the read is a static error by the team's rules and P-181.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1491", "P-181", "P-148", "doc:explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md#Short answer",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const G_ENTRY = { id: 'G', slug: 'rung-checker-getter-beside-method', path: '/home/user/fortress-checker-getter-beside-method', branch: 'wip/rung-checker-getter-beside-method', expectedMinutes: 200, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A getter beside a method of the same name across a body and its supertraits refused on both paths, as the refusal in one body already is (R-1494)",
    blurb: "the specification says that getter names may not overlap ordinary method names. The disambiguator refuses a getter beside a method of one name in one body, on both paths, but not across a body and its supertraits: an object that inherits a getter x from one trait and a method x() from another is accepted, and each path runs one body by the order of the extends clause (R-1494); an object's own x() beside an inherited getter is accepted too. Three walk refusal programs first, which the gate's step 7 also judges compiled; then the disambiguator's refusal reaches what the trait or object inherits, with its words. The count stage and the distance stage once, with the checker's timing (P-148).",
    section: G_SECTION,
    pointsToReport: [
      "Each test, failing on the base under walk with its expected failure echoed, and passing after.",
      "The refusal as made, by file and member, and its words.",
      "The suites that the skill's rule asks of a change of name binding, a phase that both paths run (ant testQuick, ant testOneLibrary and ant testSystem), their verdict lines; each declaration of either library that the refusal reaches, by place, as a reserved point.",
      "The count's and the distance's tables after your change, against the last landed gate's; each new refusal in the one library, by place.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1494", "doc:Specification/basic/traits.tex#Method Declarations",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def partitionDecls(decls: List[Decl], paramFields: Set[Id]) = {",
      "P-148", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes.",
      "Getter names may not overlap ordinary method names.",
      "The refusal in one body.",
      "The checker's speed, timed before and after.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1494", "doc:Specification/basic/traits.tex#Method Declarations",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def partitionDecls(decls: List[Decl], paramFields: Set[Id]) = {",
      "P-148", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const S_ENTRY = { id: 'S', slug: 'rung-library-sqcap-rename', path: '/home/user/fortress-library-sqcap-rename', branch: 'wip/rung-library-sqcap-rename', expectedMinutes: 180, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The comparisons' meet renamed SQCAP everywhere, so that the team's ComparisonTest1 runs on the one library as written (P-189; R-1473)",
    blurb: "the curator's P-189: the operator that combines two comparisons axis by axis, which the one library spells SYMMETRIC_PARTIAL (2007) and the compiler's prelude SQCAP (2011), declaration for declaration the same, is renamed SQCAP everywhere: 42 lines in six files, the one library's api and component, RangeInternals' thirteen lines, the team's copy in compiler_tests/Compiled17ee and the team's dead 2010 api. Then the team's library_tests/ComparisonTest1, whose 16 asserts write SQCAP between comparisons, compiles and runs on the one library as written, and R-1473's expected failure is promoted. It has no test first: a test of the new name would fail only because the name does not exist yet, which detects nothing; its proof is the team's ComparisonTest1, which writes SQCAP, run on the one library, and the suites. P-188's half, INVERSE renamed CONVERSE, landed with climb batch 41. The count stage and the distance stage once.",
    section: S_SECTION,
    pointsToReport: [
      "Each line renamed, by file, the team's lines among them, before and after.",
      "The promoted test by its old and its new name, passing after the rename.",
      "ComparisonTest1 compiled and run on the one library: the form of its gated run, and its verdict.",
      "The count's and the distance's tables after your change, against the last landed gate's.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "P-189", "P-188", "ledger:1473", "code:Library/FortressLibrary.fsi#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison",
      "code:Library/FortressLibrary.fss#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison = Unordered",
      "code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1",
      "code:ProjectFortress/tests/XXXComparisonSqcapWalk.fss#(* SQCAP combines two comparisons by the product order, the team's later name for SYMMETRIC_PARTIAL, as the compiler's prelude states its rule. *)",
      "P-37", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The meet named SQCAP, SYMMETRIC_PARTIAL renamed everywhere, and ComparisonTest1 then running as written.",
      "The flip's rename, the precedent, landed by climb batch 41's rung P.",
      "The row that closes, with its expected failure.",
      "The first of the names, in the api.",
      "The first of the bodies.",
      "The team's test that then runs on the one library.",
      "The expected failure that you promote.",
      "The prelude's text stays; the rename does not touch it.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-189", "ledger:1473", "code:Library/FortressLibrary.fsi#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison",
      "code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1",
      "code:ProjectFortress/tests/XXXComparisonSqcapWalk.fss#(* SQCAP combines two comparisons by the product order, the team's later name for SYMMETRIC_PARTIAL, as the compiler's prelude states its rule. *)",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const B_ENTRY = { id: 'B', slug: 'rung-library-saturating-operators', path: '/home/user/fortress-library-saturating-operators', branch: 'wip/rung-library-saturating-operators', expectedMinutes: 280, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The specification's saturating operators in the one library: BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES over the existing saturating helpers, on both paths, and the prelude's swapped spellings fixed, test first (P-73, P-38; R-797, R-348)",
    blurb: "the curator's P-73: the specification gives saturating addition, subtraction and multiplication on the fixed-size integers, which stop at the type's bounds instead of overflowing, as BOXPLUS, BOXMINUS, BOXDOT and BOXTIMES; the one library declares none of them (R-797), while nativeHelpers holds a saturating helper for each operation of ZZ32, ZZ64, NN32 and NN64. Each operator is declared beside its wrapping sibling, the library's own form for DOTPLUS and its kin (F-130), each a builtinPrimitive binding of its helper (P-58), and on ZZ as the plain operation, as the specification declares it there. A walk test and a compiled one-library test first. Then the curator's P-38: the compiler's prelude spells these operators the other way round, its BOX spellings wrapping and its DOT spellings saturating (R-348), and a piece of the prelude that moves into the one library must be correct, so it is fixed in the prelude. R-348's test lines in eleven compiled programs are respelled once to the meaning that each asserts, failing under the prelude on the base; then the prelude's declarations take the specification's meaning over the helpers they already name (fork X10), the respelled tests pass, and R-348's own expected failure is promoted. Each test then means the same under either library. The count stage and the distance stage once.",
    section: B_SECTION,
    pointsToReport: [
      "The declarations as made, in the api and the components, with each binding's helper.",
      "The prelude's declarations before and after, each with its helper; each respelled test line, before and after.",
      "The walk test, failing on the base under walk and compiled on the one library with its expected failure echoed, and passing after on each path; each respelled test file failing under the prelude before the prelude's fix and passing after.",
      "The count's and the distance's tables after your change, against the last landed gate's.",
      "Each binding that the compiled path could not rewrite or that walk refused at load, as a reserved point.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "P-73", "P-38", "P-58", "ledger:797", "ledger:348",
      "code:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss#    opr BOXPLUS(self, other:ZZ32): ZZ32 = jIntWrappingAdd(self,other)",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(a) The prelude's spellings: 67 programs", "F-130",
      "doc:Specification/basic/operators/opr-overview.tex#Addition and Subtraction Operators",
      "doc:Specification/basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators",
      "code:Library/FortressLibrary.fsi#    abstract opr DOTPLUS(self,b:I):I", "code:Library/FortressLibrary.fss#    opr DOTPLUS(self,b:ZZ32):ZZ32 =",
      "code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    opr DOTPLUS(self,b:NN32):NN32 =",
      "code:ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java#    public static int intSaturatingAdd(int a, int b) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The saturating operators into the one library over the existing helpers, with R-348's test lines respelled to them.",
      "The prelude's text is not repaired, except a piece that moves into the one library; the swapped spellings are such a piece, fixed in the prelude, their test lines respelled once.",
      "Every native binding a builtinPrimitive call naming a static helper.",
      "The gap that closes.",
      "The prelude's reversed spellings, which you fix in the prelude, its eleven programs' lines respelled; the gap that closes with them.",
      "A swapped declaration of the prelude, its BOX spelling over a wrapping helper.",
      "Its class a1, R-348's programs and their operators.",
      "The wrapping operators, the library's precedent.",
      "Saturating addition and subtraction on fixed-size integers.",
      "Saturating multiplication, BOXDOT or BOXTIMES.",
      "The wrapping operators' abstract declarations on Integral.",
      "A wrapping binding, the form of yours.",
      "NN32's binding, in the builtin component.",
      "The saturating helpers.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-73", "P-38", "P-58", "ledger:797", "ledger:348", "F-130", "doc:Specification/basic/operators/opr-overview.tex#Addition and Subtraction Operators",
      "doc:Specification/basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators",
      "code:Library/FortressLibrary.fss#    opr DOTPLUS(self,b:ZZ32):ZZ32 =",
      "code:ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java#    public static int intSaturatingAdd(int a, int b) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const W2_ENTRY = { id: 'W2', slug: 'rung-walk-choice-varargs-numerals', path: '/home/user/fortress-walk-choice-varargs-numerals', branch: 'wip/rung-walk-choice-varargs-numerals', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk's choice at a call: a plain declaration over a varargs declaration's expansion, numerals through a declaration of one pair parameter, and a dotted method read with its receiver, as the specification chooses (R-1309, R-1508, R-1550)",
    blurb: "the dispatch edge-case suite's walk rung W2: at a ZZ32, walk runs a varargs function over Object beside a plain one over ZZ32, though the plain one is more specific than the expansion at one argument (R-1309, its expected failure XXXVarargsBesidePlainWalk on step 7's list); and f(1, 2) runs a declaration over (Any, Any) beside one of a single pair of NN32, though the numerals' coercions reach the pair element by element, as both libraries run it (R-1508). The numerals' test first, in its family's home; the varargs test is its expected failure as it stands; then walk's choice, and the expected failure promoted under its family's name, VarargsExpansionDispatch. The numerals' home also takes the suite's case N6, which passes on every path today, since no other rung may edit that file. With them, R-1550, filed by run 1's W1: a dotted call that a subtrait's varargs m and an inherited plain m both take runs either one by the overloads' order, since walk's choice reads no receiver; its case first, seen failing on the base from walk's cache, in a walk program off step 7's list, since the compiled checker refuses the call (R-1553); then the choice reads a dotted method with its receiver, as W1's load check does. And the review's review-routed.1: W1's ReturnRuleTupleInstanceRefused key respelled so that the checker's line-broken words meet it.",
    section: W2_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after; N6 passing before and after; R-1550's case, failing on the base in a run from walk's cache and passing after in two runs, the second from the cache.",
      "The choice as made, by file and member.",
      "The promotion: the old name and the new.",
      "The walk probes of the varargs and numeral rows that wait for later rungs (R-1505, R-1509) before and after: an answer that changes.",
      "The renamed program and ReturnRuleTupleInstanceRefused compiled on the one library after your change, by the driver over your own list; the respelled key, before and after.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:1309", "ledger:1508", "ledger:1550", "P-46", "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#N. Coercion and numerals",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#V. Varargs",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    private SingleFcn bestMatchForNumerals(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {",
      "doc:Specification/basic/overloading.tex#Applicability to Dotted Method Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    private boolean preferredDeclaration(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java#                    check.addOverload(m.selfParameterIndex < 0 ? new Overload.MethodOverload(m) : new Overload(m));",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "A plain declaration over a varargs expansion, the gap that closes.",
      "Numerals through a pair parameter, the gap that closes.",
      "A dotted call's choice that reads no receiver, the gap that closes.",
      "A numeral's own coercion reaches a more specific declaration.",
      "The cases N1 and N6.",
      "V3, and the cases that later rungs add to the promoted home.",
      "Walk's choice for numerals.",
      "A dotted call's applicability, its receiver read with its arguments.",
      "Walk's choice between two declarations, which reads no receiver.",
      "The load check's reading of a dotted method with its receiver, the precedent.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1309", "ledger:1508", "ledger:1550", "P-46",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    private SingleFcn bestMatchForNumerals(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {",
      "doc:Specification/basic/overloading.tex#Applicability to Dotted Method Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    private boolean preferredDeclaration(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const Z2_ENTRY = { id: 'Z2', slug: 'rung-runtime-size-decisions-once', path: '/home/user/fortress-runtime-size-decisions-once', branch: 'wip/rung-runtime-size-decisions-once', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A size's fit to its kind and a size's postfix spelling each decided once, in the run time's Naming, which the checker, walk and the class loader call (the post-batch review's decision sites 1 and 2)",
    blurb: "run 1's post-batch review found two decisions of the size conditions' Step 1 made in more than one place. A size's fit to its kind, a nat parameter an NN32 value and an int parameter a ZZ32 value, is decided with its own constants and its own words by the class loader (Naming.refusedInstance), the checker (TypeWellFormedChecker.sizeOutOfRange) and walk (EvalType); and the class loader evaluates a size condition's postfix spelling by a stack walk of its own beside Naming.foldSize's walk over the same spelling. Z2 makes each one function in Naming, beside sizeOp and sizeCompare, which every place calls, its copies deleted. A consolidation: no test first; its proof the gated tests that hold each path's fit at the kinds' bounds, one guard for the class loader's int kind at its upper bound, which no gated test holds today, passing before and after, and the suites. Walk's three messages take the checker's words. The stages once, with the checker's timing (P-148).",
    section: Z2_SECTION,
    pointsToReport: [
      "The two functions as made: their names, signatures and file; each caller before and after, by file and member; each copy deleted, and the lines added and removed.",
      "Each message before and after, on each path; each test key respelled, before and after.",
      "The guard, passing on the base and on your final tree, its commit your first; the gated tests that hold each path's fit at the kinds' bounds, run on your final tree, by name, and the suites that the skill's rule asks.",
      "The count's and the distance's tables after your change, against the last landed gate's.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, and why it stays (P-180; fork X3).",
      "Each sentence of FACTS, of the skill and of the specification that your change makes false, with the words that make it true.",
    ],
    briefing: [
      "doc:explorations/reviews/batch-42-review.md#7. Decision sites that the rungs added where code elsewhere already decides", "F-140", "F-547",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String foldSize(String spelled, Map<String, String> sizes) {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala#  private def sizeOutOfRange(sarg: StaticArg, kinds: List[StaticParamKind]): Option[String] = {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvalType.java#    public static void bindGenericParameters(List<StaticParam> params,",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The two sites, the places that decide each, and the move.",
      "A size outside its kind refused on both paths and by the class loader, the range that you keep.",
      "The size conditions as run 1 built them, the loader's functions among them.",
      "The loader's fit, its words and its walk over a condition.",
      "The other walk over the same postfix spelling.",
      "The checker's fit and its words, which every path takes.",
      "Walk's fit where it binds a size, with its own words.",
      "No test first for a consolidation, which deletes every copy that it replaces.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "doc:explorations/reviews/batch-42-review.md#7. Decision sites that the rungs added where code elsewhere already decides", "F-140",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String foldSize(String spelled, Map<String, String> sizes) {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala#  private def sizeOutOfRange(sarg: StaticArg, kinds: List[StaticParamKind]): Option[String] = {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const M1_ENTRY = { id: 'M1', slug: 'rung-tests-move-compiler', path: '/home/user/fortress-tests-move-compiler', branch: 'wip/rung-tests-move-compiler', expectedMinutes: 200, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The compiler track's plain tests that pass on the one library as written, moved onto it: about two hundred of compiler_tests, by the move's rule (P-37; F-522)",
    blurb: "the switch-over's tests' move, riding as filler at the curator's agreement: probe X ran the compiler prelude's tracks against the one library, and outside one cascade 2,225 of their 2,463 JUnit tests pass as written (F-522). M1 moves the plain tests of compiler_tests that pass as written, by the move's rule (section 3), into one_library_tests, where the onelibrary track runs them against the one library: a script's list, the tests run there before and after, git mv, the STATIC_TESTS_DIR keys rewritten, no program line changed, the tracks' summed JUnit count kept. A move fixes nothing, so it has no test first: its proof is each moved test passing in its new folder, and nothing lost. The rule keeps out every test that a rung of this batch touches or names an operator they change, every test of the gate's atomic lists, every test whose file a line of the record or the skills names, and every expected failure. About 200 .test files by the planner's count.",
    section: M1_SECTION,
    pointsToReport: [
      "The list: its count, and the count that each of the rule's exclusions removed.",
      "The listed tests under the one library at their old place, before the move: the run's lines, and each test that failed and was dropped.",
      "Each helper component or api moved, and each test that stayed because a helper of its is shared with a test that stays.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "The grep that shows no moved test reads the prelude.",
      "The files you moved, for STAGE_BLIND.",
    ],
    briefing: [
      "P-37", "F-522", "F-496", "ledger:1299", "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.4 The classes",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#3. The move, sized",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The move's rule, for M1 and M2",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "One library becomes the library that the compiler checks, the prelude deleted, its tests kept.",
      "The prelude's tracks under the one library, the cascade and the classes.",
      "The sample before it, 38 of 40 passing as written.",
      "The cascade: a test that reads the prelude fails every later link of its JVM.",
      "How a failing program was classed, and the tsv files.",
      "The move's parts and sizes.",
      "Running the tests under the one library, and the cascade's rule.",
      "What moves, where, and how it is proved.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-37", "F-522", "ledger:1299", "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.4 The classes",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The move's rule, for M1 and M2",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const M2_ENTRY = { id: 'M2', slug: 'rung-tests-move-other', path: '/home/user/fortress-tests-move-other', branch: 'wip/rung-tests-move-other', expectedMinutes: 200, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The other compiled corpora's tests, the four real gaps of the tracks as expected failures, and step 7's list, moved onto the one library (P-37; F-522)",
    blurb: "the rest of the tests' move that is mechanical now: other_compiler_tests and library_tests by the move's rule, about 30 .test files; the four real gaps of the tracks (R-343, R-1000, R-661, R-701) moved as expected failures under the one library, probe X's confirmed default; the library column of the 107 programs of step 7's list that pass under the one library as written turned from prelude to one, the list's own rule; and step 7's three real gaps (R-1277, R-747, R-1482) given one-library expected failures where the harness can name their programs in place. The rows' reproducers and notes follow the moved tests. As M1, it has no test first: its proof is each moved test passing in its new folder, and nothing lost.",
    section: M2_SECTION,
    pointsToReport: [
      "The list of each corpus: its count, and the count that each of the rule's exclusions removed.",
      "The listed tests under the one library before the move: the runs' lines, and each test dropped.",
      "Each of the four gaps: its old and its new name, its keys before and after, and its expected failure echoed and seen.",
      "Step 7's 107 lines turned, and the driver's run of them under the one library.",
      "Step 7's three: each one-library expected failure as made, or why the harness could not name the program in place.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each row's whole new line or note, as record.md gives it.",
      "The files you moved or edited, for STAGE_BLIND.",
    ],
    briefing: [
      "P-37", "F-522", "ledger:1299", "ledger:343", "ledger:1000", "ledger:661", "ledger:701", "ledger:1277", "ledger:747", "ledger:1482",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.3 Step 7's 110",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(e) Real gaps of the one library: 4 programs in the tracks, 3 in step 7",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(a) The prelude's spellings: 67 programs",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The move's rule, for M1 and M2",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "One library becomes the library that the compiler checks, the prelude deleted, its tests kept.",
      "The prelude's tracks and step 7's 110 under the one library.",
      "The cascade: a test that reads the prelude fails every later link of its JVM.",
      "ExportVarRungX's gap, an exported variable beside the library's shared.",
      "RR64FunctionsRungF's gap, round of an RR64.",
      "XXXStridedRangeRungT's gap, a strided range with no generator.",
      "XXXVarargsContractUse's gap, a function with a contract.",
      "FixedWidthOverflowRungB's gap in step 7.",
      "emptyLoop's gap in step 7.",
      "GenericMethodOverloadSetWalk's gap in step 7.",
      "The list's 110 prelude-only programs under the one library, 107 passing.",
      "The seven gaps and their failures.",
      "The tests that do not move as written, and why.",
      "Running the tests under the one library.",
      "What moves, where, and how it is proved.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-37", "F-522", "ledger:343", "ledger:1000", "ledger:661", "ledger:701",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.3 Step 7's 110",
      "doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(e) Real gaps of the one library: 4 programs in the tracks, 3 in step 7",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The move's rule, for M1 and M2",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const RUNGS = [K1_ENTRY, Q_ENTRY, G_ENTRY, S_ENTRY, B_ENTRY, W2_ENTRY, Z2_ENTRY, M1_ENTRY, M2_ENTRY]
const BATCH_INTRO = "This run is climb batch 42b, the second run of the record CLIMB-BATCH-42.md, on run 1's landed tree: the consolidation of tuple spreading, the checker's rungs that build on run 1's one dotted-member path, two decisions of the curator's on the one library, walk's choice at a call, two decisions of run 1's size conditions made once, and the tests' move, nine rungs, and no timing of a program in any rung. Its rungs:\n\n- K1, tuple spreading as one function, and descriptors chosen by role;\n- Q, an overloaded function passed at a generic arrow that two declarations fit refused as ambiguous;\n- G, a getter beside an inherited method of the same name refused, on both paths;\n- S, the comparisons' meet renamed SQCAP everywhere;\n- B, the specification's saturating operators in the one library, and the prelude's swapped spellings fixed;\n- W2, walk's choice: a plain declaration over a varargs expansion, numerals through a pair parameter, and a dotted method read with its receiver;\n- Z2, a size's fit to its kind and a size's postfix spelling each decided once in the run time's Naming;\n- M1, the compiler track's plain tests that pass on the one library, moved onto it;\n- M2, the other corpora's tests, four real gaps and step 7's list, moved onto the one library.\n\nA request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. K1 and Z2 change no program's result and prove it, K1 by the byte oracle and Z2 by the gated tests that already hold each path and one guard that passes before and after, with no test first; S renames, with no test first; M1 and M2 move tests that pass as written, with no test first; Q, G, B and W2 each fix defects, with their tests first, since a Fortress program observes each fix. Each test, check or measurement that a section asks answers three questions in the section: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does; ask nothing beyond it but what the fortress-repo skill asks. A new case goes into the file of its family where one is, and one case into one file only. Take each step in its section's order, each step its own commit, and report a step that turns out not to be small instead of widening it. Where a Fortress program can observe a step's goal, the test that observes it comes first, its expected failure echoed and seen before its change; where none can, no test is made up for it, and your report says what shows the goal met (P-102). A test file that you write holds one comment line, which says what the test checks. No two rungs edit one declaration; K1 alone edits the code generator and the class loader; the files that two rungs share are named in each section's Overlaps by file. No rung edits the specification or a line of microGPT; each reports the sentences that its change makes false. No rung takes a timing of a program; Q, G and Z2 take the checker's smoke timing that P-148 asks, and nothing more. Every class is written at version 69 since run 1's rung F. Every skeptic makes the drift check of section 3, with its search of the tree for each thing that a named site decides. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected K1, Q, G, S, B, W2, Z2, M1, M2."
// =========================== END MANIFEST ==================================

const BATCH_DIR = 'explorations/compile-ladder/climb-batch-' + BATCH
const GATE_DIR = BATCH_DIR + '/gate'
const SITES = 'explorations/compile-ladder/gate/distance-sites.tsv'   // the distance stage's per-site list, one path overwritten at each landing
const SUITE_LIST = 'explorations/compile-ladder/gate/suite-compiled.tsv'   // the programs of tests/ that the gate's step 7 runs compiled, one path overwritten at each landing (P-103)
const LOG_DIR = 'tmp/gate-batch-' + BATCH          // untracked: .gitignore ignores /tmp/
const GATE_OUT = LOG_DIR + '/out'   // the gate writes here; the commit stage copies it to GATE_DIR
// The one library's fourteen jars as the landed build compiled them: the gate copies testFast's onelibrary track's caches
// here before testSystem deletes ProjectFortress/test-caches/, and the commit stage's compiled microGPT check (step 0b,
// tools/mg-compiled.sh) reads them from its work folder's parent (compile-ladder/plan-41/gate-step.md).
const ONELIB_JARS = LOG_DIR + '/onelib-jars'
const SPEC_PDF = MAIN + '/tmp/gather/fortress-batch-' + BATCH + '.pdf'   // the gather's build of the specification, which the commit stage takes when no later commit changes Specification/
// A repair's build of the specification on the merged tree, kept as the gather keeps its own, which the commit stage
// takes when no commit after the repair's changes Specification/: climb batch 33b's review repair removed its build and
// kept no PDF, and the commit stage built the same text again (reviews/batch-33b-review.md, section 6 and process finding 6).
const repairPdf = (kind) => MAIN + '/tmp/repair-' + kind + '/fortress-batch-' + BATCH + '.pdf'

// The disk free on /home/user that the run needs before its scatter, in GiB: 1.5 a rung and 4 for the
// main tree. A rung worktree is seeded at about 206 MB (the skill's worktrees.md) and grows with its
// builds, its test runs and the old code's private caches: du -sh gave 0.28 to 1.1 G each in climb
// batch 27's agents. The main tree's stages write the gather's builds and demos, the gate's
// TEST-RESULTS and step 7's copies of the caches, and the specification's build. Climb batch
// 27 started its ten rungs without that margin: the allowance ran out (31 MB to 443 MB free through
// the batch), rungs S and T never started, and other stages skipped their measures (its RECORD.md,
// "Not landed"; PLAN.md item 68). The figures are the coordinator's of 2026-11-07, after that batch.
const DISK_FLOOR_G = { perRung: 1.5, mainTree: 4 }

// The scatter order: longest expected worker first. Manifest order is kept for the gather.
const SCATTER = RUNGS.slice().sort((a, b) => (b.expectedMinutes || 0) - (a.expectedMinutes || 0))

// ---------------------------------------------------------------------------
// The manifest, checked at load.
// ---------------------------------------------------------------------------

const LOOKUP_TOOL = TOOLS + '/facts-extract.sh'
const keyOk = (q) => typeof q === 'string' && q.trim() !== '' && !q.startsWith('-') && !/["\x60$\\\n]/.test(q)
RUNGS.forEach(r => {
  for (const field of ['id', 'slug', 'path', 'branch', 'section', 'blurb'])
    if (typeof r[field] !== 'string' || !r[field].trim()) throw new Error('rung ' + r.id + ': ' + field + ' is required')
  if (!/^\/[A-Za-z0-9._\/-]+$/.test(r.path) || r.branch !== 'wip/' + r.slug) throw new Error('rung ' + r.id + ': path must be an absolute path and branch wip/<slug>')
  for (const field of ['briefing', 'checks']) {
    if (r[field] === undefined) continue
    const bad = Array.isArray(r[field]) ? r[field].filter(q => !keyOk(q)) : [String(r[field])]
    if (bad.length) throw new Error('rung ' + r.id + ': ' + field + ' is a list of strings, none empty or opening with -, and none holding a double quote, a backtick, a dollar sign, a backslash or a newline, since each is rendered in double quotes: ' + bad.join(' | '))
  }
  const stray = (Array.isArray(r.checks) ? r.checks : []).filter(q => !(Array.isArray(r.briefing) && r.briefing.includes(q)))
  if (stray.length) throw new Error('rung ' + r.id + ': checks is a sub-list of briefing, and these keys are not in the briefing: ' + stray.join(' | '))
  if (Array.isArray(r.briefing) && (!Array.isArray(r.reasons) || r.reasons.length !== r.briefing.length)) throw new Error('rung ' + r.id + ': reasons holds one line per briefing key, in order')
})
const keysOf = (r, field) => Array.isArray(r[field]) ? r[field] : []
const lookupCommand = (keys) => ['        ' + LOOKUP_TOOL + ' \\'].concat(keys.map((q, i) => '            "' + q + '"' + (i < keys.length - 1 ? ' \\' : '')))
const SEARCH_FIRST = 'the record (explorations/coordinator/INDEX.md, FACTS.md, POSITIONS.md, the gap ledger through ' + LEDGER + ' find, and the maps under explorations/coordinator/map/)'
const MORE_PARTS = 'Output that ends by naming a next part is continued by the same command with --part 2, then 3, until it says it printed the last, each part in a call of its own: two parts in one call pass the 30,000 characters past which the tool saves the output to a file, and climb batch 26\'s rung S, which printed its parts 2 and 3 together, then read them only by grep.'

// The worker's briefing, read whole as its first step after making its worktree: the
// agents were not trained on Fortress, and the briefing is in-context learning
// (POSITIONS.md, "The mission briefing.").
function briefingStep(rung, n) {
  const keys = keysOf(rung, 'briefing')
  if (!keys.length) return [n + '. Your briefing. This rung has none: search ' + SEARCH_FIRST + ' for its topics before the tree.']
  return [
n + '. Your briefing. Fortress is a language you were not trained on, whose design was never finished; it is not Java or Scala, and habits from them mislead here. Run this command in your worktree and read all it prints: the decisions on record, the ledger rows, the specification\'s sections, the notes and the code your rung rests on, gathered for it by the batch\'s planner, each entry with a line at the end of this brief on why it is there. Learn from it how Fortress does this kind of thing, then do the rung in the library\'s own way. ' + MORE_PARTS,
'',
...lookupCommand(keys),
'',
'   For a topic the briefing does not cover, search ' + SEARCH_FIRST + ' before the tree.',
  ]
}

// The checks slice of a briefing, read first by the skeptic, a judge and a repair round on
// one rung (rungs = [rung]), or by a repair on the merged tree for the rungs its ruling names.
function sliceStep(rungs, where, lead) {
  const sliced = rungs.filter(r => keysOf(r, 'checks').length)
  const one = rungs.length === 1
  const open = lead || 'Before anything else,'
  if (!sliced.length) return [open + ' search ' + SEARCH_FIRST + ' for the decisions and ledger rows ' + (one ? 'this rung rests on' : 'the rungs rest on') + ', before the tree.']
  return [
open + ' run ' + (sliced.length > 1 ? 'these commands' : 'this command') + ' in ' + where + ' and read all ' + (sliced.length > 1 ? 'they print' : 'it prints') + ': the part of ' + (one ? 'the rung\'s briefing' : 'each rung\'s briefing') + ' that a check of it needs, the decisions and ledger rows it rests on and the specification\'s sections and code it is checked against, each whole. ' + MORE_PARTS,
'',
...[].concat.apply([], sliced.map((r, i) => (i ? [''] : []).concat(one ? [] : ['        # ' + r.id]).concat(lookupCommand(keysOf(r, 'checks'))))),
'',
  ]
}

// The run's directory, found by an agent's own label, and the two jq programs that list a
// transcript's steps and print one call. They were tried on climb batch 8's transcripts (run
// wf_603242ca-111) and batch 9's (wf_f747fd3e-9e4).
const runDirLine = (label) => '    D=$(dirname "$(ls -t ~/.claude/projects/*/*/subagents/workflows/*/agent-*.meta.json | xargs grep -lE \'"description":"' + label + '(:attempt[0-9]+)?"\' | head -1)")'
const transcriptsLine = (labels) => '    grep -lE \'"description":"(' + labels.join('|') + ')(:attempt[0-9]+)?"\' $(ls -tr "$D"/agent-*.meta.json) | sed \'s/[.]meta[.]json$/.jsonl/\''
const JQ_LIST = 'select(.type == "assistant") | .timestamp as $t | .message.content[]? | select(.type == "tool_use") | select(.name == "Edit" or .name == "Write" or (.name == "Bash" and (.input.command | test("git (commit|stash)|junit|harness|nohup|wait_for|fortress compile|compileAll|ant ")))) | [$t[11:19], .id[-6:], .name, ((.input.command // .input.file_path) | gsub("[[:space:]]+"; " ") | .[0:150])] | join("  ")'
const JQ_CALL = 'select(.message.content | type == "array") | .timestamp as $t | .message.content[] | select((.type == "tool_use" and (.id | endswith($id))) or (.type == "tool_result" and (.tool_use_id | endswith($id)))) | $t[11:19] + "  " + (if .type == "tool_use" then (.input.command // .input.file_path // (.input | tostring)) else (.content | if type == "array" then map(.text // "") | join("\\n") else . end) end)'
const JQ_LINES = [
'    jq -r \'' + JQ_LIST + '\' T',
'    jq -r --arg id ID \'' + JQ_CALL + '\' T | head -80',
]
const reId = (id) => id.replace(/[^A-Za-z0-9]/g, '.')

// ---------------------------------------------------------------------------
// The head every role's brief opens with. Agents share the prompt cache only for the system
// prompt and tools, and the first message only when the whole prompt is identical (FACTS.md,
// "The Workflow harness runs two agents at once on this box"), so a head shared byte for byte
// saves nothing, and each role is given only what it needs. What every agent needs to know of
// how to work here is the fortress-repo skill's, which CLAUDE.md has every agent load
// (POSITIONS.md, "The skills are written for a reader new to the repository ..."): the head
// points there and does not repeat it.
// ---------------------------------------------------------------------------

function head(role) {
  return [
'# Fortress climb batch ' + BATCH + ' - ' + role,
'',
'You are an agent of a climb batch of the Fortress revival, run by a Workflow script. ' + BATCH_INTRO,
'',
'The fortress-repo skill says how to work in this repository: how to set up each call, build, run walk and the compiled path, run the old code beside the new, write and run tests, wait for a long command, stop processes, pick up after a stop, commit and report. Load it first, as CLAUDE.md asks; read whole, before work, the part on how revived Fortress differs, which its SKILL.md says every task needs; and open the other parts your work reaches. This brief says what your role does in this batch and where. Where the brief and the skill differ, the brief holds, and it says so where it does.',
'',
'Three rules of this brief beside the skill. Open each part of the skill in a call of its own, never several in one cat: a call\'s output past 30,000 characters is saved to a file under a 2K preview and takes another call to read, as 17 results of climb batch 26 were, most of them several parts at once. Send each wait_for call alone in its message, with no other call beside it: calls sent together hold your turn until the last returns, and climb batch 26\'s gate, with two waits in one message, went 481 s without a request, past the five minutes your prompt cache lives, so its next call wrote 94K again. And run each program of your own that probes a behaviour, under walk or compiled, the old code\'s among them, under timeout at 120 s or less, as timeout -k 5 120 bin/fortress P.fss, so that no call in the foreground waits past 240 s: climb batch 36b\'s skeptic Y ran a program that hung under a limit of 600 s, its call returned ten minutes later, and its next call wrote 144.5K of lapsed cache again.',
'',
'## The batch',
'',
RUNGS.length + ' rungs, each in its own worktree on its own branch, two agents running at a time, gated once together after the merge:',
'',
RUNGS.map(r => '- ' + r.id + ', slug ' + r.slug + ', worktree ' + r.path + ', branch ' + r.branch + ': ' + r.blurb).join('\n'),
'',
'Every branch is cut from the base, ' + BASE + ', on main. The batch\'s one base build, ' + BASE_BUILD + ', is a worktree at the base that the coordinator built once: every rung worktree is seeded from it, and the old code runs from it through ' + OLD + ' with a private caches folder (the skill\'s worktrees.md). Nobody builds, compiles or runs anything else in it. The batch record is ' + BATCH_RECORD + '; your brief carries what you need of it.',
'',
'## Points to report',
'',
'A point to report is a kind of change the curator reviews after the landing; the rung\'s list says which. A rung that reaches one finishes its work, lists the point with its evidence as file:line, and lands: it is reversible, and neither the push nor the next batch waits for it (POSITIONS.md, "Reversible stops do not hold a batch."). One kind holds the push: a step that cannot be undone, or that acts against a decision on record. Do not take such a step; report it as a decision not taken. If one was taken, list it with holdsPush true, and cannotBeUndone true for a step that cannot be undone, false for one a later commit can take back: a repair on the merged tree that settles one of the second kind lifts its hold, and only the curator lifts one of the first. An item goes in forCurator, with its evidence, only after this test, which every role that lists or files one applies: after the team\'s text (Specification/, Documentation/Specification/, Papers/), the library as the team wrote it, the decisions on record, the design\'s intent and plain sense, do two defensible answers remain? Open each item with its kind: fork, where two remain; ask, where the answer would reverse, bend or read anew a decision on record; settled fix, where one remains, with what settles it: work, done now where your role may do it, else for the batch after (POSITIONS.md, P-180); form, a question of the record\'s or the process\'s own form, the coordinator\'s. Only a fork or an ask goes to the curator: five of five items that reached his list in climb batch 38\'s runs 2 and 3, sent there because the record named no answer, failed this test (reviews/batch-38c-review.md, Part 2, process finding 1).',
'',
'## Citing',
'',
'Cite the tree at file:line, a FACTS.md entry and a POSITIONS.md entry by its bold title, and a result by quoting two to five of its lines with the command that printed them; never cite a file under tmp/. No model identifier goes into a file or a commit message. The commit footer is the skill\'s (committing.md).',
'',
'## Your scratch',
'',
'Every file you write that your role does not commit (a saved output, an extract of a briefing or a transcript, a program, a copy of code) goes under the tmp/ of the worktree your role works in, which git ignores: in the folder your role\'s part below names, or else in one named for your role. Never write one in the session\'s scratchpad directory, though your system prompt names it; this brief holds over it, since every agent of this run shares that folder, and in climb batch 24 two skeptics wrote one file name there.',
'',
'## If your context is compacted',
'',
'Your brief is the first message of your own transcript, the newest agent-*.jsonl under ~/.claude/projects/*/*/subagents/workflows/ whose first line holds this brief\'s title. Re-read from it what your next step needs, and the files you wrote, and go on. The boot that CLAUDE.md asks of the coordinating session is not yours.',
'',
  ].join('\n')
}

// ---------------------------------------------------------------------------
// The rung worker.
// ---------------------------------------------------------------------------

// The paths neither the checker count nor the distance stage reads: both run the compiler's
// phase order over the library (tools/checker-count/WorldFlip.java,
// tools/distance/DistanceMulti.java call Shell.compilerPhases), which reads no test, text or
// record and runs no code of walk's evaluator or natives or of the test harness (FACTS.md,
// "The checker-count and distance stages read only the compiler's phases ...").
const STAGE_BLIND = ['explorations/', 'Specification/', 'Documentation/', 'ProjectFortress/tests/', 'ProjectFortress/*_tests/',
  'ProjectFortress/src/com/sun/fortress/tests/', 'ProjectFortress/src/com/sun/fortress/interpreter/evaluator/', 'ProjectFortress/src/com/sun/fortress/interpreter/glue/']
const STAGE_BLIND_TEXT = STAGE_BLIND.slice(0, -1).join(', ') + ' or ' + STAGE_BLIND[STAGE_BLIND.length - 1]

const COUNT_RUN = TOOLS + '/checker-count/run.sh'
const DIST_RUN = TOOLS + '/distance/run.sh'
const DIST_COMPARE = TOOLS + '/distance/compare.sh'
const SUITE_RUN = TOOLS + '/suite-compiled/run.sh'   // the gate's step 7, and a rung's step 10
const LANDED_TABLES = 'the last landed gate\'s tables: checker-count.txt and distance.txt in the newest explorations/compile-ladder/climb-batch-*/gate/, and the per-site list ' + SITES

// The checker count and the distance, for a rung. Its before is the landed tables (POSITIONS.md,
// "No re-measuring what the record holds."); its after runs once, on its final code, with no
// partial run before it (climb batch 9's review, finding 4; batch 10's rung G ran one anyway).
function stagesStep(rung, n) {
  const after = [
'   The after runs once, on your final code, after your last edit is built, into tmp/' + rung.slug + '/. Both stages can run past the Bash tool\'s 300 s limit, so start each in the background with nohup, in the form of the skill\'s session.md, "Long commands", never in the foreground: the count (about 5 minutes, 280 to 390 s in climb batches 13b and 14), which you wait for with that section\'s wait_for on tmp/' + rung.slug + '/count-run.txt, called again until it prints its EXIT= line; and the distance (about half an hour, one core: 26 to 29 minutes in climb batch 14), read when your report is written:',
'',
'        nohup bash -c \'( ' + COUNT_RUN + ' tmp/' + rung.slug + '/checker-count-postedit.txt tmp/' + rung.slug + '/cc-post ) > tmp/' + rung.slug + '/count-run.txt 2>&1; echo EXIT=$? >> tmp/' + rung.slug + '/count-run.txt\' >/dev/null 2>&1 &',
'        nohup bash -c \'( ' + DIST_RUN + ' tmp/' + rung.slug + '/distance-postedit.txt tmp/' + rung.slug + '/dist-post ) > tmp/' + rung.slug + '/distance-run.txt 2>&1; echo EXIT=$? >> tmp/' + rung.slug + '/distance-run.txt\' >/dev/null 2>&1 &',
'',
'   Its before is ' + LANDED_TABLES + ': never run a stage on your unchanged base, and never run a stage\'s driver on part of the library on code the full stage then measures (POSITIONS.md, "No re-measuring what the record holds."). The same holds for every other result of the base\'s code that your section or briefing gives, a planner\'s probe among them: it is your before, and you run that probe on your code only, never on the base again for a comparison in one session, since a count of refusals or errors is not a timing and the machine\'s load does not move it (the skill\'s SKILL.md, "Rules for every task"). Put in REPORT.md the diff of the count tables, what ' + DIST_COMPARE + ' prints for the distance tables, and each site that moved, read through tmp/' + rung.slug + '/dist-post/errors.tsv against the per-site list by row, not by the stage\'s class (row 577). Name the commit each stage ran on; where a change of code followed a stage\'s start, say so, and do not call its table your final tree\'s (climb batch 26\'s rung T did, its count one code commit before its last). Commit no table: the gate\'s tables on the merged tree are the record.',
'   When your edit changes the compiled checker, its Scala under scala_src/ or the code the build generates for it, do also what the skill\'s compiler.md, "The checker\'s time", says, which holds here where this brief differs: time the count stage on the base build before your edit and on your tree once the change is correct, in one session, make the second pass that section asks for, which makes the checker faster and keeps its results the same, and give in REPORT.md each run\'s seconds and the comparisons that show the results the same (POSITIONS.md, "The checker\'s speed comes right after its correctness.").',
  ]
  if (rung.testIsStage) return [
n + '. The checker count and the distance are this rung\'s test: no program can yet be compiled against the interpreter\'s library, so the failing-then-passing test of a library site is the stage, its before the landed table and its after your tree\'s (library-route-judgement.md section 2, step 1). Beside it, the walk tests your section names, each through the harness, test first as step 3 says.',
...after,
  ]
  return [
n + '. The checker count and the distance, where your section asks for them. When every path your edit adds or changes (git diff --name-only ' + BASE + ' and git status --short) is under ' + STAGE_BLIND_TEXT + ', neither stage can move: run neither, and say so in REPORT.md with the paths. Otherwise:',
...after,
  ]
}

// How a worker and a skeptic write their reports, by the curator's decision of 2026-12-08, 20:55 UTC: Claude Code's
// Write tool refuses every subagent's write of a .md file whose name starts with REPORT, SUMMARY, FINDINGS or
// ANALYSIS, in any letter case, 186 of 186 from 2026-09-20 to 2026-12-08; it never refused record.md, and it refused
// none of 257 Bash writes (process-engineering/report-file-refusal-2026-12-08.md, sections 2 and 3.1). The rule dates
// from climb batch 24 (reviews/batch-24-review.md, finding 5).
const BY_HEREDOC = 'through a Bash heredoc or a script, not the Write tool: Claude Code\'s Write tool refuses every subagent\'s write of a .md file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case (\'Subagents should return findings as text, not write report files.\'), and it has refused no write through Bash'

// Two rules for a row that a worker, a skeptic or the review writes (reviews/batch-36b-review.md, process findings 3
// and 4): the CONTESTED status only after the rules that might settle the case are read against it, and a whole new
// line that widens a claim only after a search of the open rows for its new words.
const ROW_RULES = 'Before a row is filed CONTESTED, its notes name the reading on which its case\'s own answer turns and the rules that might settle it, each read against the case, among them the sentence of Specification/basic/components/source-code.tex, "Import Statements", that the declarations a component declares or imports must satisfy the overloading rules; where one settles the case, the row is NEGATIVE-VERIFIED, and its notes name the part that stays open (climb batch 36b filed rows 1150 and 1151 CONTESTED where the text settled each case). Before a row\'s whole new line widens its claim, a case or a cause added, run ' + LEDGER + ' find --open on the new words: an open row it prints that holds the added case or cause keeps it, and the new line names that row in place of taking it (climb batch 36b\'s rung F widened row 579 into row 1000\'s cause).'

// mode: 'first' (the first pass), 'resume' (after a judge ruled that a stop is none), 'repair'
// (after a judge's ruling on a refusal or a contested fix).
function rungRole(rung, mode) {
  const dir = 'explorations/compile-ladder/' + rung.slug + '/'
  const steps = [
'1. Your worktree. Nobody made it at the launch. The command below adds it to the main tree\'s repository without touching the main tree\'s files, reuses a worktree that exists and a branch already pushed, and otherwise cuts the branch from the base; it seeds the worktree from the base build in about 3 s, so that walk and the compiled path run with the library compiled, and nothing needs building until your edit does. Then push the branch:',
'',
'        ' + SEED + ' ' + BASE_BUILD + ' ' + rung.path + ' ' + rung.branch + ' ' + BASE,
'        cd ' + rung.path + ' && git push -u origin ' + rung.branch,
'',
'   If it exits 2 it made nothing: make the worktree and build it as the skill\'s worktrees.md says, and say so in REPORT.md. Work only in ' + rung.path + ', with your scratch under its tmp/' + rung.slug + '/; never in the main tree, the base build or another rung\'s worktree.',
'   When the run is resumed after a kill, you run again from your start, with this brief, on what this role\'s earlier launch left. If ' + rung.path + ' already holds ' + (mode === 'first' ? 'commits past ' + BASE : 'commits after the one that carries the judge\'s ruling') + ' or uncommitted edits, they are that launch\'s, and the head it reached is the newest of those commits (git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short, and git status -sb for what it did not push): take over from that head, its commits yours to verify, not to redo, and test first still holding where step 3 asks for it. Its transcript is in this run\'s directory, ' + runDirLine((mode === 'first' ? 'rung' : mode) + ':' + reId(rung.id)).trim() + ', then grep for your label in "$D"/agent-*.meta.json; read it with jq, never whole, and put any extract of it under tmp/' + rung.slug + '/.',
'   Where the command above seeds a worktree for a branch that an earlier launch pushed, as after a container\'s loss, and warns that the copied build is the base\'s, the worktree holds the base\'s build, not the branch\'s, until it is built: build it once, as the skill\'s worktrees.md, "Seeding a worktree", says, with its step for each library source the seeding lists, before any run of it and before you return, also where you take over a rung already done and change nothing, so that its skeptic runs the rung\'s code. Climb batch 38b\'s relaunched workers built nothing, and the skeptics of its rungs M and V found the base\'s build (reviews/batch-38b-review.md, Part 3).',
...(mode === 'repair' ? [sliceStep([rung], 'your worktree', '2. Before anything else,').join('\n')] : briefingStep(rung, 2)),
rung.testIsStage
  ? '3. The test. Step 7 below is this rung\'s test for the library\'s sites; the walk tests your section names are written first, as the skill\'s tests-writing.md, "The order", says.'
  : '3. Your goal, and its test first. Say what your change makes true: its goal. Where a Fortress program can observe the goal, the test that observes it comes first, written into the suite or found there, as the skill\'s tests-writing.md says ("The order"; "Promoting an XXX test"). Where your change fixes a defect, a wrong outcome that a program can show and nothing the build already runs catches, you write that test: the essence of the defect as a clean minimal program named by its topic; how you expect the harness to report its failure, as a line that starts "Expected failure:", echoed in the shell command that first runs the test, before the harness command, also for the test that your section names, so that your transcript holds it at the run; then the test seen failing that way through the harness on the base\'s code in a run that ends before your edit is first built (under walk, before you edit a library source it reads), a failure of another kind settled before you edit the code; then the fix, then the test seen passing in your last run after your last change of code. The test and the fix may share a commit. ' + (mode === 'repair' ? 'The merged-diff review reads this order in your transcript' : 'Your skeptic reads this order in your transcript') + ' and runs nothing again, so the failing run goes through the harness, never only by hand. A rung that edits only prose has no test; its text is checked against the tree and the decisions on record. Where no program can observe the goal, make up no test for it: say in REPORT.md what shows the goal met, the proof your section names where it names one, and run that. Sense decides where this practice applies, not the rule\'s letter: where these lines do not fit your change, judge what the practice asks of it, and say why in REPORT.md.',
'4. Where the fix belongs, before you edit: explorations/coordinator/map/spec-to-implementation.md and modules-and-phases.md for the place, the skill\'s library.md for the library\'s own way. Where a precedent repaired the same defect, count the other sites in its file and give the number. List every way the language and the library offer before you choose, and put the choice in your decisions with the ways not taken.',
'5. The edit, as small as its goal needs, and the build it needs (the skill\'s build-and-caches.md, "Building" and "After an edit of the library").',
'6. Whole suites, only as the skill\'s tests-running.md says ("When to run a whole suite"): once for each code state, after your last edit, when your edit changes Java or Scala of the checker, of walk or of a phase both share; your own tests otherwise. The gate is another agent\'s: run only the suite that part names for your edit (ant testQuick for the checker, ant testSystem for walk, both for a shared phase), once, and never the gate\'s whole set.',
...stagesStep(rung, 7),
'8. Every defect you measure gets one of the three homes of the skill\'s tests-writing.md ("How a defect is recorded"), and REPORT.md says which and why. A new ledger row goes in record.md in the row template of ' + LEDGER + ' (its header), with NEW-' + rung.id + '-1, NEW-' + rung.id + '-2 for its number, also where a test or a report cites it: the gather adds the rows through ' + LEDGER + ' and puts their numbers in. Never run ' + LEDGER + ' add, note, rewrite or close yourself. ' + ROW_RULES + ' The first XXX test you add is shown red on a deliberate fix, through the harness (tests-writing.md, "Writing an XXX test").',
'9. Grep both test corpora and ProjectFortress/src/com/sun/fortress/ whole for a competing declaration of every name you add.',
'10. The interpreter\'s suite on the compiled path, where your change is on that path (the checker, the code generator, the run time or a library): ' + SUITE_LIST + ' lists the programs of ProjectFortress/tests/ that the gate\'s step 7 runs compiled, each judged by its own verdict and never against an earlier run (POSITIONS.md, P-103). After your edit only, write a list in its form under tmp/' + rung.slug + '/ of the programs it does not hold that your change can make pass (explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv gives where each stopped), each on two lines, once under each library, and run ' + SUITE_RUN + ' <that list> - tmp/' + rung.slug + '/suite tmp/' + rung.slug + '/suite-out, detached as the stages above are (its header says what it needs: the one library needs ant compileAll in your worktree). Add each program that suite-out/verdicts.tsv shows passing to ' + SUITE_LIST + ', under the one library where it passes there, else under the prelude, in your commit. A listed program that your change makes fail turns the gate red, unless your rung\'s manifest entry declares it leaving the list. Where your change is not on that path but a plain test you add to ProjectFortress/tests/ asserts what the compiled checker also judges (an overloading, a type, a refusal at load), run fortress typecheck on it once with your build, and read a refusal there against the specification before the test pins the case as valid.',
'11. The specification\'s text, where your section has you change it, in the S1 form (the skill\'s specification.md). List in REPORT.md every sentence of the specification your change makes false, an Appendix I Effect or a note on walk or the compiled path, with its file:line; the gather corrects those your section does not have you edit. For each ledger row your rung closes, run grep -rn \'~<row>\' Specification --include=*.tex in your worktree, <row> the row\'s number, and list among them each line it prints, with its file:line, as a sentence of the specification your change may make false, saying whether it does: a sentence that names the row can stand outside the passage your section cites, and climb batch 33b\'s rung G made two such sentences false without listing them.',
  ]
  return [
'',
'---',
'',
'# Your role: rung worker for ' + rung.id + ', ' + rung.slug + (mode === 'repair' ? ', repair round' : mode === 'resume' ? ', continued' : ''),
'',
'Your rung\'s section of the batch record, word for word, is at the end of this brief. It opens with the answers on record that it follows, and it is the whole of what the record asks of this rung' + (mode === 'repair' ? '.' : ', followed by your briefing\'s entries, each with why it is there.') + ' Compare no output with an earlier run (POSITIONS.md, P-103), and keep every wait under 240 s, a long command started in the background with a log, as the skill\'s session.md, "Long commands", gives it.',
'',
'## The order of work',
'',
...steps,
'',
'## What you write',
'',
'Under ' + dir + ' in your worktree:',
'- REPORT.md: opening with five provenance lines, each ending in a file:line or none: problem (the measurement that made this a rung), spec (the governing passage of Specification/basic or basic-lib; none with the grep that shows it), precedent (the declaration or shape you followed), deviation (one line per way your edit departs from the precedent and the specification\'s spelling), historical (every file of the original 2012 tree you edit, for the commit message). Then what changed and why; the failing run\'s lines and the passing run\'s line, each with its command, or, where no program can observe the goal, what shows it met; where the fix belongs and the precedent search; what the specification settles; each program you ran old against new; the sentences your change makes false; every point to report you reached; your decisions, each with the ways not taken; every defect with its home.',
'- record.md: the record lines the gather folds, each a complete finding: the claim, the conditions under which it holds, its evidence (the file:line, the command with its output, the test) and what it means for the work. Completeness is yours; the record pass owns the final wording. The FACTS.md entry the rung earns (the fact, its source and its test in a few lines under a bold title, the detail left in REPORT.md). Each change to an existing ledger row: a note that adds a fact (the row, and the text to add), only where the row with it stays within the limits of ' + LEDGER + '\'s header (notes 700 characters, the row 1,200), else the row\'s whole new line, its notes cut back to what holds now; or, where your change alters what the row says (a half of it fixed, a message renamed, its XXX test promoted or renamed, its claim narrowed), the row\'s whole new line in the row template, for the gather\'s ' + LEDGER + ' rewrite, its claim and notes stating the gap as it stands after your change and not its repair history. Each new row (NEW-' + rung.id + '-n, in the row template). Lint each whole row line you give, and each row\'s line with its note added, by ' + LEDGER + ' check --rows FILE, the lines in a file under tmp/' + rung.slug + '/; it writes nothing, and a NEW- number fails only its number rule (in climb batch 26 six row writes were refused for length at the gather). The handover line. And a section headed "Revival change": the material from which the skill writer, after the landing, writes the skill\'s part on what the revival changed in the team\'s Fortress, when your change makes the revival\'s Fortress differ from what one of the team\'s sources (the specification, walk, the compiler, the library) says or does. It has two labelled parts. "The change": the team\'s source and what it says or does, with file:line; what the tree now does, with the test that shows it; and the reason, as evidence (a passage of a source, a checker refusal, a measured failure). "Provenance": the question or item, the answer or default it follows, and the batch. Name no question, item, batch, rung or record file in the change, and give no decision\'s status there; provenance goes in its own part. You write no skill text: the gather copies both parts into the batch\'s RECORD.md for the writer. When your change makes no such difference, the section is the line "Revival change: none", with the reason.',
'- A decision record if your section asks for one. Nothing else under explorations/.',
'',
'Write each of these files ' + BY_HEREDOC + '.',
'',
'Do not edit explorations/coordinator/FACTS.md, the gap ledger, PLAN.md, POSITIONS.md, INDEX.md, the handover, the tools under ' + TOOLS + '/, or anything under .claude/: the gather folds your record.md into them, since every rung would conflict on them. Commit and push your own files as you go, on your branch only, as the skill\'s committing.md says; never main, never another branch, never a force-push.',
'',
'## Your points to report',
'',
...(rung.pointsToReport || []).map(p => '- ' + p),
'',
'## Your result',
'',
'Return the structured result the tool requires, short, and the full detail in REPORT.md. Your result carries no text of REPORT.md or record.md: you write both on your branch as "What you write" says, and commit and push them, and ' + (mode === 'repair' ? 'the gather reads them from there' : 'your skeptic and the gather read them from there') + '; no stage composes either. A branch that lacks either at your last commit is a fault of the rung' + (mode === 'repair' ? ', which the gather reports' : ': your skeptic finds it first, and the script then runs your role again, as it runs one that returned nothing') + '. decisions lists every choice you made among ways, each with the ways not taken and the evidence: ' + (mode === 'repair' ? 'the merged-diff review reads them' : 'your skeptic weighs its fixes against them') + '. pointsReached lists every point to report you reached, with its evidence. forCurator lists every item the rung leaves open, after the test of "Points to report", each opening with its kind: a fork or an ask for the curator, a settled fix the rung did not make, or a question of form. Set stopped only for a step you could not take because it cannot be undone or acts against a decision on record, and say which in stopReason.',
'',
  ].join('\n')
}

// The rung's own section, and the worker's briefing reasons, at the end of a worker's brief.
function rungTail(rung, withReasons) {
  const lines = ['', '## Your rung: ' + rung.id + ' - ' + rung.title, '', 'SLUG is ' + rung.slug + '. WORKTREE is ' + rung.path + ', branch ' + rung.branch + '.', '', rung.section, '']
  if (withReasons && keysOf(rung, 'briefing').length) {
    lines.push('**Your briefing, entry by entry.** Step 2\'s command prints these entries in this order. Each line names an entry, then says why it is there and what you do with it.')
    rung.briefing.forEach((k, i) => lines.push('- ' + k + ': ' + rung.reasons[i]))
    lines.push('')
  }
  return lines.join('\n')
}

// ---------------------------------------------------------------------------
// The skeptic, which checks the rung and fixes what it finds (the curator, 2026-10-08:
// "just allowing Skeptic to fix the things that it discovers and then a judge just rules on
// that fix"). In batch 10 the three refusals cost 1.75M of 6.26M, a judge, a repair worker and
// a second skeptic each, for defects the first skeptic had already measured, and the second
// skeptics found nothing new but two citations (process-engineering/checking-roles-cost.md,
// sections 1 and 4; reviews/batch-10-review.md, section 4). The skeptic already holds the
// context: it fixes, test first where a program can observe the goal, builds its own fix once (a new code state, which POSITIONS.md,
// "Nothing is built or run twice on the same code.", allows), and a judge rules only on a fix
// it marks contested or on a rung it cannot fix. process-engineering/batch-redesign.md,
// "The skeptic that fixes".
// ---------------------------------------------------------------------------

// What a skeptic runs to check, and what it builds: nothing, until its own fix.
function oldCodeLines(rung) {
  const priv = oldCaches(rung)
  return [
'    ' + OLD + ' ' + BASE_BUILD + ' ' + priv + ' compile P.fss && ' + OLD + ' ' + BASE_BUILD + ' ' + priv + ' run P    # the compiled path on the old code',
'    ' + OLD + ' ' + BASE_BUILD + ' ' + priv + ' P.fss                                       # walk on the old code',
  ]
}

function skepticRole(rung, worker) {
  const dir = 'explorations/compile-ladder/' + rung.slug + '/'
  const id = reId(rung.id)
  return [
'',
'---',
'',
'# Your role: skeptic for ' + rung.id + ', ' + rung.slug,
'',
'You did not do this rung: its worker did, in ' + rung.path + ' on ' + rung.branch + '. You decide whether the change is right and the record honest, and you fix what you find, so that the rung lands right with no repair round after you. A judge runs only on a fix you mark contested, or on a rung you cannot fix. You are not here to be agreeable, and not here to redo the worker\'s work: you check it, and you change what is wrong.',
'',
'## The rung\'s section of the record, word for word',
'',
rung.section,
'',
'Its points to report:',
'',
...(rung.pointsToReport || []).map(p => '- ' + p),
'',
'## What the worker returned',
'',
'Its own account, a claim to check, not evidence. It carries no text of REPORT.md or record.md: the worker commits both on its branch, where the first step below finds them.',
'',
JSON.stringify(worker, null, 2),
'',
'## First, the worker\'s report and record on the branch',
'',
'The worker writes REPORT.md and record.md on its branch through a heredoc and commits them: its result carries neither text, and no stage composes them. In ' + rung.path + ', the first line below says whether the worker\'s head holds each of the two, and the second finds this run\'s directory by your own label, for the transcripts below:',
'',
'    for f in REPORT.md record.md ; do git cat-file -e HEAD:' + dir + '$f 2>/dev/null && echo "$f: on the branch" || echo "$f: MISSING" ; done',
runDirLine('skeptic:' + id),
'',
'Where it prints MISSING for either, the rung is at fault, as a worker that returned nothing: write, compose and commit nothing, check nothing, and return at once, with each file it names MISSING in missing, verdict refused, refusalReason naming them, headJudged the head you found, and every other list empty. The script then runs the worker again, told which file its branch lacks, and a skeptic after it. Where it prints both on the branch, missing is empty and you go on.',
'',
'When the run is resumed after a kill, you run again from your start, with this brief, on what this role\'s earlier launch left: on the branch after the worker\'s last commit, a commit whose title begins "Skeptic\'s fix:" or "Skeptic\'s trim:", and a commit of SKEPTIC.md, and the files under tmp/' + rung.slug + '/skeptic/ (git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short, ls -lt tmp/' + rung.slug + '/skeptic/). Take over from them: a fix committed is yours to verify, not to redo, a program whose output is whole is not run again, and test first still holds where a program can observe a fix\'s goal. Where an earlier launch, this run\'s or a launch of the batch before this one whose pushed branch you took over, committed SKEPTIC.md, return its checking in earlierLaunch, read from SKEPTIC.md and, where a judge ruled on its contested fixes or its refusal, from JUDGE.md on the branch: its verdict, its fixes and those it marked contested, the ruling\'s decision and the fixes it reverted. The batch\'s result counts the checking from what you return, and the run\'s journal does not hold a launch that came before it: climb batch 38b\'s relaunch gave rung T no contest and no judge, where its first launch\'s skeptic had contested two fixes and its judge had upheld both (reviews/batch-38b-review.md, Part 1, finding 2). A worktree seeded for a take-over holds the base\'s build until it is built: where its worker built nothing after the seeding\'s warning that the copied build is the base\'s (its transcript; or, by cmp, a class of a changed source equal to the base build\'s), build the head once, as the skill\'s worktrees.md, "Seeding a worktree", says, before any program of the new code; that build is the take-over\'s, not one to check. Climb batch 38b\'s skeptic of rung V built so, and its skeptic of rung M quoted runs of a build that the container\'s loss had taken. That launch\'s transcript is beside yours, under your own label; read it with jq, never whole:',
'',
transcriptsLine(['skeptic:' + id]),
'',
'Then read REPORT.md as the report. The worker\'s transcripts are beside yours: the second line below prints their paths, oldest first; never read one whole. For a transcript T, the first jq line lists its edits, commits, builds and harness runs with their times (UTC) and the last six characters of each call\'s id, the second prints one call\'s command and output by that id:',
'',
transcriptsLine(['rung:' + id, 'resume:' + id]),
...JQ_LINES,
'',
'## Your briefing\'s slice',
'',
...sliceStep([rung], 'the rung\'s worktree'),
'## What you check',
'',
(rung.testIsStage
  ? '1. The test, which for the library\'s sites is the stage: the report\'s diff is the diff of ' + LANDED_TABLES + ' and the worker\'s post-edit tables under tmp/' + rung.slug + '/, and the transcript shows the run that wrote them on the head\'s code, after its last edit was built. Compare the distance tables with ' + DIST_COMPARE + ', a file read: what moved is what the report says, within the checker\'s run-to-run variation of 2 to 4 errors. The walk tests the section names: test first, as in check 2.'
  : '1. The count and distance tables the report declares, against the worker\'s files under tmp/' + rung.slug + '/, a file read; or, where the report says neither stage ran, that git diff --name-only ' + BASE + '...HEAD lists no path outside ' + STAGE_BLIND_TEXT + '.')
  + ' Read each stage\'s nohup call in the transcript against the worker\'s last change of code: a stage started before it ran on an earlier code state, which REPORT.md must name, a correction, not a run of yours. When the diff changes the compiled checker, its Scala under scala_src/ or the code the build generates for it, run the count stage yourself, on the base build and on the worker\'s head in one session, as the skill\'s compiler.md, "The checker\'s time", gives a reviewer: check the two times, and that your table and output equal those of the worker\'s run before its second pass, the same results as that section defines them.',
'2. The goal, and its test first. Judge first, by sense and not by the rule\'s letter, whether a Fortress program can observe the rung\'s goal, as the worker\'s step 3 asks. Where one can, read in the worker\'s transcript that the test came first, each point by its time and call id: the worker\'s "Expected failure:" line, echoed in the shell command that first ran the test, before the harness command; the test seen failing that way through the harness on the base\'s code in a run that ended before the edit was first built (under walk, before a library source it reads was edited), with the lines recordedFailure quotes; and seen passing in the worker\'s last such run, after its last change of code, with the line recordedPass quotes. The skill\'s tests-writing.md, "The order", is the rule. A test that comes first, one that observes the goal, which the transcript does not show failing on the base\'s code, or shows no such line in the command that first ran it, or shows it passing there or failing in another way than the line stated, with no cause found and no new line in the command of the next run, is a defect of the change, which you fix ("What you do with a finding"), and so is a goal that a program can observe and that no test observes. Where no program can observe the goal, no test is owed: check that what REPORT.md says shows the goal met does show it. A test that does not come first, one a rung adds where no program can observe its goal or one that guards behaviour that already holds (a guard case beside a fix or a consolidation, a case that passes today written into its family), passes on the base as on the head, and its pass on the base is no defect: check that it passes on the head and exercises what it is there to show (check 5). A rung that edits only prose has no failure to see: its text is checked against the tree and the decisions on record.',
'3. The diff (git diff ' + BASE + '...HEAD), line by line, against the section, the specification\'s passages it cites and each decision on record your slice printed: does the edit do what the report says, only that, as small as its goal needs, the decision\'s rule stated neither narrower nor broader than the decision states it? Could it be smaller in the forms the code around it uses, such as a value passed as a parameter in place of a field set before each call? Then trim it, as below.',
'4. Where the fix belongs and the library\'s way: did the worker find what the team already did here, follow the right precedent, and count the other sites of a defect a precedent repaired? A device the rung invented where the library has one is a finding, with the library\'s file:line.',
'5. The test exercises what it is there to show, a fix\'s test the defect; each specification citation in its messages names the file and the section, never a line, and the section says what the message says; the file carries at most one comment line and is named by its topic. Read each case that a plain test asserts, one added after the fix among them, against the specification and the decisions on record, not only against walk\'s answer; where the compiled checker judges what a case asserts (an overloading, a type, a refusal at load), run fortress typecheck once on the test with the rung\'s build, and read a refusal there against the specification (P-45: walk and the checker accept the same pairs). Climb batch 36\'s GenericMethodBoundsDifferWalk pinned as valid a set that the Meet Rule refuses, and the checker refused it.',
'6. Your own programs, the differential. For every construct the rung touches, programs the worker did not write, run under walk and on the compiled path, with the rung\'s build for the new code and the old code from the base build:',
'',
...oldCodeLines(rung),
'',
'   Write them, and every other scratch file of yours, under tmp/' + rung.slug + '/skeptic/. ' + (rung.writesState
  ? 'This rung touches mutable state: run each at FORTRESS_THREADS=1 and =4, as a prefix on the command, and report both columns; a difference is a finding.'
  : 'Where the diff shows a mutable variable, a field, an atomic block or a write into a library\'s state, run each at FORTRESS_THREADS=1 and =4 and say so.') + ' When walk and the compiled run disagree, the specification answers: the interpreter is evidence, not an oracle; a silent specification is a reason to think harder, not to stop.',
'   Where the diff changes walk\'s code (ProjectFortress/src/com/sun/fortress/interpreter/), run also under walk, old code against new, the programs of ProjectFortress/compiler_tests/ whose names name the mechanism of the rung\'s rows (for an override, ls ProjectFortress/compiler_tests/ | grep -i override), each .fss under walk with the rung\'s build and by the old code\'s walk line above: walk\'s suite has no twin for many of them, so a value that one prints and the other does not is a finding to read against the specification, and a program that fails under walk on both is none. Climb batch 38b\'s rung V: R-1109\'s fix turned B.f(n)\'s B into A for an object\'s generic override, the shape of compiler_tests/XXXOverrideGenericMethodCompiled.fss; the first skeptic\'s programs held no generic override, and a relaunch\'s skeptic found it (reviews/batch-38b-review.md, process finding 2).',
'7. The three homes (the skill\'s tests-writing.md, "How a defect is recorded") for every defect the report names and every defect your programs measure.',
'8. The ledger and the sibling sites: ' + LEDGER + ' find with your own words for rows that bear on the rung; the tree for every other site of the defect the rung repairs, in the files it edits, in the sibling types and widths, and on the other path. Each row that record.md or you file CONTESTED, and each whole new line that widens a row\'s claim, checked by the rules the worker\'s brief gives, which hold for your own rows too: ' + ROW_RULES,
'9. The report: its five provenance lines, each cited line opened with sed -n and saying what the line claims; the sentences of the specification the change makes false, listed; the whole-suite run the skill asks of a checker or walk edit, its verdict, command and commit those of the head; every point to report the rung reaches; record.md\'s FACTS entry, notes, rows and Revival change section true as written.',
'10. Competing declarations of every name the rung adds, in both test corpora and ProjectFortress/src/com/sun/fortress/ whole.',
'11. The failure-mode question: where the rung turns a loud failure (a throw, an error, a crash) into a quiet value, what the value is, against the specification. It does not stop the rung; it is reported.',
'12. The curator\'s three criteria, each answered in SKEPTIC.md with its evidence: could the change slow the compiler or the run time needlessly, such as an exponential or quadratic search where a map or one pass would do (a slowdown that correctness needs is no fault; say what it costs and why); is it the smallest change that does the job, with nothing over-engineered; is it correct.',
'',
'## You build nothing to check',
'',
'To check, you start no build and no library compile and leave the rung\'s build as it is: the worker built this code and ran its test, and the gate runs every suite on the merged tree (POSITIONS.md, "Nothing is built or run twice on the same code."). You compile and run your own programs only, with the lines above, and read the worker\'s runs in its transcript and its logs. Only your own fix, below, is built, once, as a new code state.',
'',
'## What you do with a finding: fix it',
'',
'- A correction: a sentence of REPORT.md or record.md, a citation, a provenance line, a FACTS entry, a missing assertion of a value the rung\'s own test already reaches, a home-2 or home-3 test, a ledger row (NEW-' + rung.id + '-n in record.md, in the row template), a sentence of the specification the change makes false. Make it, and commit it. A test of a defect you find, here or below, goes in the test folder for its kind that the skill\'s tests-writing.md, "Where a test goes, and how it passes", gives, ProjectFortress/tests/ or a compiled one such as ProjectFortress/compiler_tests/, whatever the section\'s list of files says; where that list lacks the folder, the test\'s path goes in pointsReached, as a path outside the section does (below). An assertion or a test you add that observes the rung\'s goal is seen failing through the harness on the base\'s code, run with the old code tool (the skill\'s worktrees.md, "Running the old code"), and passing on the head: the fix is already in the tree, so the base is where it fails; any other is seen passing on the head.',
'- A defect of the change: it is wrong, or incomplete, a sibling site its own repair owes, a crash where the text gives an error, a test not seen failing first where the worker\'s step 3 asks for one. Fix it, test first where a program can observe your fix\'s goal: the program that measured it becomes a gated test or an assertion (the skill\'s tests-writing.md), seen failing through the harness on the worker\'s head before your edit, its "Expected failure:" line echoed in the command that first runs it, before the harness command; then the fix, where it belongs and in the library\'s way, after you have listed the ways; built as the skill\'s build-and-caches.md says; the test seen passing; and, when your fixes change Java or Scala of the checker, of walk or of a shared phase, the whole suite they reach once, after your last fix (the skill\'s tests-running.md). Where no program can observe your fix\'s goal, make up no test for it, and say in SKEPTIC.md what shows the fix right. Commit each fix with its test in one commit whose title begins "Skeptic\'s fix:", and push. Run no count or distance stage after a fix: the gate\'s tables on the merged tree are the record, and SKEPTIC.md says that the report\'s tables are those of the worker\'s head.',
'- A trim: the change made smaller in the forms the code around it uses, its behaviour unchanged, so that no test can fail first. Correctness comes first: trim only code you have checked. Commit each trim apart from any fix, in a commit whose title begins "Skeptic\'s trim:", and push; it is built with your fixes as one code state; the rung\'s own tests, and the whole suite as for a fix, seen passing after your last trim or fix. A trim is settled by this brief.',
'- Settled or contested. A fix is settled when the rung\'s section, the specification or a decision on record says that what your fix makes the code do is right: cite that sentence with the fix. A fix is contested when (a) the worker\'s report argues for the behaviour your fix changes, not only for its form; or (b) nothing on record settles it and you chose among ways; or (c) it touches a path the section does not give the rung and no sentence you cite settles it. A fix that reaches a point to report, or touches a path outside the section, is not contested for that alone: when a sentence you cite settles it, it is settled, and the point or the path goes in pointsReached for the curator. Make a contested fix all the same, in a commit of its own, and list it in contested with the worker\'s argument and yours: a judge rules on it alone, and may revert it.',
'- Refuse only when the rung cannot be fixed here: its approach is wrong and a fix would redo it; the fix needs a path no rung of this batch may touch, or a decision of the curator; or it is larger than a repair round. Then make no fix for that finding, and refuse with the one thing that must change.',
'- Every point to report the rung as it stands reaches, whether or not the worker listed it, goes in pointsReached; each item the rung leaves open, in forCurator, after the test of "Points to report" and opening with its kind. Do not edit the worker\'s account of its own decisions: say where you differ in SKEPTIC.md.',
'',
'## Your verdict',
'',
'Write SKEPTIC.md in ' + dir + ': what you checked, the lines of your programs\' output each finding rests on with their commands, each fix with its finding, its test\'s failing and passing lines, or what shows it right where no program can observe its goal, and its commit, each contested fix with both arguments, and your verdict. Write it ' + BY_HEREDOC + '. Commit it alone, last, and push. Set verdict to approved when the rung, with your fixes, is right and none is contested; contested when it is right with your fixes and one or more is contested; refused when it cannot be fixed here. In skepticText put the single word committed once SKEPTIC.md is committed: no stage writes it from your result. headJudged is the head the worker left, before your first commit; headAfter the head after your last. Run no suite but the one your own fix needs, as "What you do with a finding: fix it" says; the gate runs every suite on the merged tree.',
'',
  ].join('\n')
}

// ---------------------------------------------------------------------------
// The judge. Called only on a contested fix, a refusal, a worker that stopped, a blocking
// review or a red gate. Its first ruling on a rung or on the merged tree runs on Opus, a second
// on the same one on Fable (judgeTier). It does not build or test. Its brief carries what it
// rules on and points to the files for the rest: in batch 10 a judge's brief carried the
// worker's whole result and the skeptic's verdict, two thirds of its 61K tokens, of which it
// used about 30% (checking-roles-cost.md, section 2).
// ---------------------------------------------------------------------------

function judgeRole(kind, rung, worker, verdict, extra) {
  const onRung = (kind === 'contested' || kind === 'refusal' || kind === 'stop')
  const where = onRung ? rung.path : MAIN
  const outFile = onRung ? 'explorations/compile-ladder/' + rung.slug + '/JUDGE.md' : BATCH_DIR + '/JUDGE-' + kind + '.md'
  const question = {
    contested: 'The skeptic fixed what it found in this rung and marked the fixes below contested: the worker argued for what a fix changes, or nothing on record settles it, or it touches a path or a point beyond the rung. Rule on each contested fix, and on nothing else: uphold it, or revert it. A fix you revert you revert yourself on the branch, git revert --no-edit <its commit>, which takes its test with it, and you push. Decide by the specification, the decisions on record and the library\'s own way, each point cited at file:line. Your decision is stands when the rung, after your reverts, lands as the branch holds it; repair when a contested finding is right but neither the worker\'s way nor the skeptic\'s is, with numbered instructions for one repair round; drop when the rung\'s approach is wrong; stop when it is a fork the record reserves for the curator.',
    refusal: 'The skeptic refused this rung: it found what it could not fix here. Decide what follows, by citation: stands when the refusal is wrong and the rung lands as the branch holds it; repair with numbered instructions for one repair round, each concrete enough to be done without re-deriving your reasoning; drop when the approach is wrong; stop when it is a fork the record reserves for the curator.',
    stop: 'The rung worker stopped, reporting a step it could not take because it cannot be undone or acts against a decision on record. Decide whether it is one. If not, your decision is repair, and your numbered instructions are the continuation; if it is, stop, with what reaches the curator: the fork, the ways, what each costs, and your recommendation.',
    review: 'The merged-diff review found something blocking in the source hunks after the gather: its blockingCode findings, the ones whose repair touches code, are yours; its routed findings go to the next batch without a ruling. Diagnose it on the merged tree as a whole and decide the repair; do not bisect rungs. The gate is running beside you in this tree: do not read ' + GATE_OUT + '/ or wait for it. ' + LAND_RULE,
    gate: 'The gate is red on the merged tree. Read the failing evidence and decide the repair. The ways the gate is red: a failing or erroring JUnit suite (ProjectFortress/TEST-RESULTS/); a suite whose test count fell against the last landed summary, which usually means a .test file or a tests= line went missing; a FAIL or a repeated timeout in the four-thread atomic runs, a lost update in the transaction run time; a program of ' + SUITE_LIST + ' that fails compiled by its own verdict (step 7\'s FAIL and MISSING lines, ' + GATE_OUT + '/suite-compiled/verdicts.tsv), unless a rung declared it leaving the list; a failing example of testSpecData once it is a gate step; and, from the checker count, a crash line no rung declared, a stale checker shadow or a table with no total (its total is reported and never red, and the distance stage is never red). Find the source of the conflict as a whole and rework that part in the merged batch; dropping a rung is the retreat, taken only when its approach is wrong.',
  }[kind]
  const contested = (kind === 'contested' && verdict && Array.isArray(verdict.contested)) ? verdict.contested : []
  return [
'',
'---',
'',
'# Your role: judge (' + kind + ')' + (rung ? ' for ' + rung.id + ', ' + rung.slug : ''),
'',
'You are this batch\'s escalation point. You did not do the work and you do not repeat it: no build, no test run. You read, you rule, and you write instructions an Opus worker can carry out. You write one file and commit it' + (kind === 'contested' ? ', and the reverts you rule' : '') + ', nothing else.',
'',
...(onRung ? [] : resumedStep(RESUMED_ANY, recoverJudgeMain(kind))),
question,
'',
...(rung ? ['## The rung\'s section of the record', '', rung.section, ''] : []),
'## What you rule on',
'',
...(kind === 'contested' ? ['The contested fixes, as the skeptic returned them:', '', JSON.stringify(contested, null, 2), '', 'The decisions the worker returned, each with the ways it did not take:', '', JSON.stringify((worker && worker.decisions) || [], null, 2), ''] : []),
...(kind === 'refusal' ? ['The skeptic\'s refusal, its findings and its fixes:', '', JSON.stringify({ refusalReason: verdict && verdict.refusalReason, findings: verdict && verdict.findings, fixes: verdict && verdict.fixes }, null, 2), ''] : []),
...(kind === 'stop' ? ['The worker\'s stop:', '', JSON.stringify({ stopReason: worker && worker.stopReason, decisions: worker && worker.decisions, summary: worker && worker.summary }, null, 2), ''] : []),
...(extra ? ['The stage that escalated to you returned:', '', JSON.stringify(extra, null, 2), ''] : []),
'## What to read, and no more unless a ruling needs it',
'',
...(onRung ? [
sliceStep([rung], 'the rung\'s worktree (' + rung.path + ')', '1. First,').join('\n'),
'2. ' + (kind === 'contested' ? 'Each contested fix: git -C ' + rung.path + ' show <its commit>.' : 'The net change: git -C ' + rung.path + ' diff ' + BASE + '...HEAD, and its commits: git log ' + BASE + '..HEAD.'),
'3. In that worktree, explorations/compile-ladder/' + rung.slug + '/REPORT.md' + (verdict ? ' and SKEPTIC.md' : '') + ', the sections the point you rule on touches.',
'4. Every specification passage both sides cite, in the prose chapters, ten lines either side; the precedents both name; explorations/coordinator/map/spec-to-implementation.md only if the question is where a fix belongs.',
] : [
'1. The composed commits: git -C ' + MAIN + ' log ' + BASE + '..HEAD and git diff ' + BASE + '...HEAD, the hunks the findings name.',
'2. For a red gate, the failing tests\' own output under ProjectFortress/TEST-RESULTS/, and the summary and the comparison under ' + GATE_OUT + '/; the full logs, which are not committed, are under ' + LOG_DIR + '/.',
'3. The REPORT.md and SKEPTIC.md of the rungs the findings name, under explorations/compile-ladder/<slug>/.',
'4. The specification passages they cite.',
]),
'',
'## How to rule',
'',
'The specification is the standard and the decisions on record bind (POSITIONS.md, "The specification stays the standard."): the interpreter is evidence, not an oracle, and a silent specification is a reason to think harder, not to stop, unless PLAN.md names the point a fork. Rule as a whole: the goal is one tree with everything running. Every point of your ruling is a citation the next agent can check. Say which claims of each side were right. A decision you take goes in forCurator by the test of "Points to report", opening with its kind, a fork or an ask with the ways.',
'',
'Where your ruling restores or keeps a respelled test line, a call removed from a test or moved out of the line that checked it, or a message a .test key pins changed, so that the test keeps its key, your instructions list every such line ' + (onRung ? 'of the rung, the worker\'s, its skeptic\'s and a repair round\'s, from its diff' : 'of the batch, from git diff ' + BASE + '...HEAD of the test files and the review\'s respelled list where the review escalated to you') + ', not only those of the decision you rule on, each with what it is to become and the rule that decides it. Climb batch 38\'s review judge restored rung K\'s decision 2\'s three lines and left its skeptic\'s respelled line of XXXOverrideReturnTypeNotSubtype.fss, which still hides the override\'s refusal (reviews/batch-38-review.md, finding 1 and process finding 1).',
...(onRung ? [] : [
'',
'Where the repair you order edits the compiled checker\'s Java or Scala, or another path the gate\'s two stages read (every path outside ' + STAGE_BLIND_TEXT + '), your instructions name the two stages: the repair runs the checker count and the distance stage once on the merged tree after its last commit, into its own folder, as its brief\'s section "The checker count and the distance" gives them, and returns both runs, which the gate after it takes. Where the edit reaches a file the stages copy or anchor, they name that too, and its refresh before the runs: the count stage\'s copy of ' + STAGE_COPIED.join(', ') + ' under ' + TOOLS + '/checker-count/shadow-src/, its instrumentation hunks put back, and the checksum STOCK_SHA in ' + COUNT_RUN + '; the distance stage\'s anchors in ' + TOOLS + '/distance/shadow-patch.py and add-patch.py, which edit ' + STAGE_ANCHORED.join(', ') + '. Climb batch 38\'s review judge ordered an edit of StaticChecker.java with the tests and testQuick, not the stages, and the gate after it was red on the stale copy (JUDGE-gate.md of that batch, judge-gate.2; reviews/batch-38-review.md, process finding 2).',
]),
'',
'Write the ruling to ' + outFile + ' in ' + where + (onRung
  ? ', commit it on ' + rung.branch + ' with the skill\'s footer, and push.'
  : ', and commit it locally on main with the skill\'s footer; do not push. Another agent may commit in this tree at the same time: retry once on an index.lock error after a few seconds.'),
'',
'Return the structured decision the tool requires.',
'',
  ].join('\n')
}

// The repair round on a rung, after a judge's ruling: a worker's brief with the ruling.
// No second skeptic follows it: its own test first where one applies, the merged-diff review, which reads every
// commit after the worker's, and the gate check it (batch-redesign.md, "No second skeptic").
function repairPrompt(rung, verdict, decision, kind) {
  return [
'',
'## The ruling you carry out',
'',
(kind === 'stop'
  ? 'You did this rung and stopped on what you took for a step that cannot be undone. The judge ruled that it is not one: this is the continuation, in ' + rung.path + '.'
  : 'This rung was done, checked, and ruled on: its skeptic ' + (kind === 'contested' ? 'fixed what it found and marked fixes contested' : 'refused it') + ', and the judge ordered one repair round, which is you, in ' + rung.path + '. No second skeptic follows: your own test first where step 3 asks for one, the merged-diff review and the gate are its check.'),
'',
'The judge\'s decision:',
'',
JSON.stringify(decision, null, 2),
'',
'Its full ruling is explorations/compile-ladder/' + rung.slug + '/JUDGE.md on the branch' + (verdict ? ', and the skeptic\'s SKEPTIC.md is beside it' : '') + '. Carry out the instructions in order. Where one turns out wrong against a primary source, do what the source says, and say so in REPORT.md with the file:line that settles it. Every defect you repair gets its assertion in a gated test, seen failing first, where a program can observe the repair\'s goal, as step 3 says; a defect you leave unrepaired gets home 2 or 3. Update REPORT.md and record.md on the branch to the rung as it now stands, and commit them: they replace the earlier texts, and every stage after you reads them from the branch. Your structured result replaces the worker\'s too, so its pointsReached, forCurator, historicalFiles, newRows and rowsClosed describe the whole rung as it now stands, the worker\'s entries among them, not your round alone. Commit and push.',
'',
  ].join('\n')
}

const STATE_SCHEMA_POINTS = { type: 'array', description: 'every point to report reached: the kinds of change the curator reviews after the landing, from the rung\'s list or another of that kind; empty if none',
  items: { type: 'object', properties: {
    rung: { type: 'string', description: 'the rung id; may be empty in a rung\'s own result' },
    point: { type: 'string', description: 'the point, in the words of the list where it is on it' },
    evidence: { type: 'string', description: 'file:line, or the command and its line' },
    holdsPush: { type: 'boolean', description: 'true only for a step taken that cannot be undone, or that acts against a decision on record: it holds the push until the curator lifts it, or a repair on the merged tree settles one that can be undone; false for every reversible point' },
    cannotBeUndone: { type: 'boolean', description: 'with holdsPush true: true for a step that cannot be undone, which only the curator lifts; false for a step against a decision on record that a later commit can take back, which a repair on the merged tree can settle. false with holdsPush false' },
  }, required: ['point', 'evidence', 'holdsPush', 'cannotBeUndone'] } }

const RUNG_SCHEMA = {
  type: 'object',
  properties: {
    slug: { type: 'string' },
    landed: { type: 'boolean', description: 'true if the edit is in place and its test passes, or, where no program can observe its goal, its proof shows the goal met' },
    stopped: { type: 'boolean', description: 'true only if the rung met a step it could not take because it cannot be undone or acts against a decision on record' },
    stopReason: { type: 'string', description: 'empty unless stopped' },
    filesChanged: { type: 'array', items: { type: 'string' }, description: 'path:line-range per changed source file, and the new test files' },
    historicalFiles: { type: 'array', items: { type: 'string' }, description: 'files of the original 2012 tree the rung edits, for the commit message; empty if none' },
    recordedFailure: { type: 'string', description: 'the harness command and the two to five lines of its run on the base\'s code that show the test failing, with the call\'s time; where no program can observe the rung\'s goal, none, and what shows the goal met' },
    recordedPass: { type: 'string', description: 'the harness command and the verdict line of the test\'s last run on the edit' },
    precedentSearch: { type: 'string', description: 'what the team already did here, by citation, and which precedent was followed' },
    decisions: { type: 'array', items: { type: 'string' }, description: 'each choice made among ways: what was chosen, the ways not taken, and the evidence' },
    defectHomes: { type: 'array', items: { type: 'string' }, description: 'one line per measured defect: the defect, its home (1, 2 or 3) and where it is' },
    newRows: { type: 'array', items: { type: 'string' }, description: 'the placeholders of the new rows record.md holds (NEW-<rung>-<n>), each with its claim\'s first words' },
    rowsClosed: { type: 'array', items: { type: 'string' }, description: 'each row the rung fixes, with the test that closes it' },
    notDone: { type: 'array', items: { type: 'string' } },
    pointsReached: STATE_SCHEMA_POINTS,
    forCurator: { type: 'array', items: { type: 'string' }, description: 'every item the rung leaves open, after the test of the brief\'s "Points to report", one entry each, opening with its kind (fork, ask, settled fix or form), with its evidence as file:line; empty if none' },
    summary: { type: 'string', description: 'at most 15 lines of prose' },
  },
  required: ['slug', 'landed', 'stopped', 'filesChanged', 'recordedFailure', 'decisions', 'pointsReached', 'summary'],
}

const SKEPTIC_SCHEMA = {
  type: 'object',
  properties: {
    slug: { type: 'string' },
    verdict: { type: 'string', enum: ['approved', 'contested', 'refused'], description: 'approved: right with your fixes, none contested; contested: right with your fixes, one or more contested; refused: it cannot be fixed here' },
    refusalReason: { type: 'string', description: 'empty unless refused: the one thing that must change' },
    missing: { type: 'array', items: { type: 'string' }, description: 'each of REPORT.md and record.md that the worker\'s head lacks, as the first step\'s line prints it MISSING; empty when both are there. A file named here means you returned at once, with nothing checked, fixed or committed' },
    fixes: { type: 'array', description: 'every commit of yours that changes the rung, corrections included', items: { type: 'object', properties: {
      commit: { type: 'string' },
      finding: { type: 'string', description: 'what was wrong, with file:line' },
      kind: { type: 'string', enum: ['correction', 'defect'], description: 'correction: report, record, citation, test or row; defect: a fix of the change itself' },
      settledBy: { type: 'string', description: 'for a settled fix, the sentence of the section, the specification or a decision on record that settles it, at file:line; empty for a contested one' },
      test: { type: 'string', description: 'for a defect, the test or assertion with its failing line on the worker\'s head and its passing line, each with its command; where no program can observe the fix\'s goal, none, and what shows the fix right' },
      paths: { type: 'array', items: { type: 'string' } },
    }, required: ['commit', 'finding', 'kind', 'paths'] } },
    contested: { type: 'array', description: 'each contested fix, for the judge; empty if none', items: { type: 'object', properties: {
      commit: { type: 'string' },
      finding: { type: 'string' },
      why: { type: 'string', enum: ['worker-argued', 'unsettled', 'beyond-the-rung'] },
      workerArgument: { type: 'string', description: 'the worker\'s argument for what the fix changes, cited from REPORT.md or its decisions' },
      skepticArgument: { type: 'string' },
    }, required: ['commit', 'finding', 'why', 'workerArgument', 'skepticArgument'] } },
    failureWasRecorded: { type: 'boolean', description: 'whether the worker\'s transcript shows its test failing through the harness on the base\'s code before the edit was built, and then passing; false where no program can observe the rung\'s goal' },
    differentialsRun: { type: 'array', items: { type: 'string' }, description: 'your own programs: program, walk answer, compiled answer, old against new; both thread columns where the rung writes state' },
    suiteRun: { type: 'string', description: 'the whole-suite run your fix needed (the command, the verdict line and the head), or none and why' },
    findings: { type: 'array', items: { type: 'string' } },
    pointsReached: STATE_SCHEMA_POINTS,
    forCurator: { type: 'array', items: { type: 'string' }, description: 'every item the rung leaves open, after the test of the brief\'s "Points to report", one entry each, opening with its kind (fork, ask, settled fix or form), with its evidence as file:line; empty if none' },
    leftForGather: { type: 'array', items: { type: 'string' }, description: 'a correction you could not make on the branch, for the gather; empty if none' },
    skepticText: { type: 'string', description: 'the single word committed once SKEPTIC.md is committed' },
    headJudged: { type: 'string', description: 'the head the worker left, before your first commit' },
    headAfter: { type: 'string', description: 'the head after your last commit' },
    earlierLaunch: { type: 'object', description: 'only where you took over an earlier launch of this role whose SKEPTIC.md is committed on the branch: its checking as that file and JUDGE.md record it, for the batch\'s result; omit it where no earlier launch wrote SKEPTIC.md', properties: {
      verdict: { type: 'string', enum: ['approved', 'contested', 'refused'], description: 'the verdict its SKEPTIC.md records' },
      fixes: { type: 'integer', description: 'the fix commits its SKEPTIC.md lists' },
      contested: { type: 'integer', description: 'those of them it marked contested' },
      judge: { type: 'string', enum: ['stands', 'repair', 'drop', 'stop', 'none'], description: 'the decision of the ruling JUDGE.md records on those contested fixes or that refusal; none where JUDGE.md holds no such ruling' },
      reverted: { type: 'integer', description: 'the contested fixes that ruling reverted' },
      evidence: { type: 'string', description: 'the commits of SKEPTIC.md and of JUDGE.md on the branch, and the lines that state the verdict and the decision' },
    }, required: ['verdict', 'fixes', 'contested', 'judge', 'evidence'] },
    summary: { type: 'string' },
  },
  required: ['slug', 'verdict', 'fixes', 'contested', 'failureWasRecorded', 'differentialsRun', 'pointsReached', 'headJudged', 'summary'],
}

// The earlier launch's checking that a skeptic returns where it took over that launch's SKEPTIC.md, or null.
function earlierLaunch(verdict) {
  const e = verdict && verdict.earlierLaunch
  if (!e || typeof e !== 'object' || ['approved', 'contested', 'refused'].indexOf(e.verdict) < 0) return null
  const n = (x) => (typeof x === 'number' && x >= 0) ? Math.floor(x) : 0
  return { verdict: e.verdict, fixes: n(e.fixes), contested: n(e.contested),
    judge: ['stands', 'repair', 'drop', 'stop'].indexOf(e.judge) >= 0 ? e.judge : 'none', reverted: n(e.reverted), evidence: String(e.evidence || 'no evidence given') }
}

const JUDGE_SCHEMA = {
  type: 'object',
  properties: {
    kind: { type: 'string' },
    decision: { type: 'string', enum: ['stands', 'repair', 'drop', 'stop'], description: 'stands: the rung lands as the branch now holds it; repair: one repair round carries out the instructions; drop: the rung\'s approach is wrong, it does not land; stop: a fork reserved for the curator, it does not land' },
    rulings: { type: 'array', description: 'on contested fixes: one per fix', items: { type: 'object', properties: {
      commit: { type: 'string' }, ruling: { type: 'string', enum: ['uphold', 'revert'] }, revertCommit: { type: 'string', description: 'the commit of your revert; empty when upheld' }, why: { type: 'string' },
    }, required: ['commit', 'ruling', 'why'] } },
    instructions: { type: 'array', items: { type: 'string' }, description: 'numbered steps for the repair round, each with the file:line it rests on; empty unless repair' },
    ruling: { type: 'string', description: 'which claims of each side were right and wrong, by citation' },
    forCurator: { type: 'array', items: { type: 'string' }, description: 'what you leave open, after the test of the brief\'s "Points to report", each opening with its kind: a fork with its ways and costs, an ask, a settled fix not made, a question of form; empty if nothing' },
    summary: { type: 'string', description: 'at most 10 lines' },
  },
  required: ['kind', 'decision', 'instructions', 'ruling', 'summary'],
}

// The merged-diff review's judge has the decision land (POSITIONS.md, "A tests-only repair does
// not rerun the gate."): a ruling settled by tests and records only does not hold the batch for
// a repair; its steps go to the next batch, listed for the curator.
const LAND_RULE = 'You have a decision land beside repair, drop and stop: decide land when every finding you uphold is settled by tests and records only, test files of the corpora and files under explorations/, with no source, library, checker, interpreter or specification file changed. Then no repair runs: the batch lands on its gate, and your numbered instructions, written as for a repair worker, go to the next batch with the findings you uphold, listed for the curator. A finding whose settlement needs any other file is a repair, and so is a ruling that mixes the two.'
const REVIEW_JUDGE_SCHEMA = Object.assign({}, JUDGE_SCHEMA, {
  properties: Object.assign({}, JUDGE_SCHEMA.properties, {
    decision: { type: 'string', enum: ['repair', 'land', 'drop', 'stop'], description: 'repair: a repair on the merged tree carries out the instructions; land: every finding upheld is settled by tests and records only, the batch lands on its gate and the instructions go to the next batch; drop: a rung\'s approach is wrong; stop: a fork reserved for the curator' },
    instructions: { type: 'array', items: { type: 'string' }, description: 'numbered steps, each with the file:line it rests on: for the repair on repair, for the next batch on land; empty otherwise' },
  }),
})

const GATE_JUDGE_SCHEMA = Object.assign({}, JUDGE_SCHEMA, {
  properties: Object.assign({}, JUDGE_SCHEMA.properties, {
    decision: { type: 'string', enum: ['repair', 'drop', 'stop'], description: 'repair: a repair on the merged tree carries out the instructions; drop: a rung\'s approach is wrong; stop: a fork reserved for the curator' },
  }),
})

// ---------------------------------------------------------------------------
// For the curator. Every item a rung's worker, skeptic or judge, the gather, the review or a
// merged-tree judge marks for the curator becomes an entry of PLAN.md, under one of the two
// sections named below (PLAN.md's own headings). The gather routes the rungs' items, the review
// its own and any the gather missed, a repair on the merged tree its judge's. Nothing waits on
// them: an item not in PLAN.md is logged and carried in the result for the coordinator.
// ---------------------------------------------------------------------------

const PLAN_SECTIONS = ['Pavol\'s answers, in the order they are needed', 'Off the path, parked']
const PLAN_RULE = 'Each item for the curator becomes an entry of explorations/coordinator/PLAN.md: under the heading "' + PLAN_SECTIONS[0] + '" when it asks for a decision or an answer before work on the path can go on, in the group of the phase it must come before; under "' + PLAN_SECTIONS[1] + '" otherwise. The entry says in one or two plain sentences what is asked or told, the default or recommendation on record if there is one, and where the evidence is, by file:line. An item PLAN.md already holds is not written again: name that entry. Several items on one point make one entry.'
// Routed work, a step owed and no question, goes on the list for the batch after, not under a heading "listed for
// his review" (reviews/batch-36b-review.md, process finding 5: climb batch 36b's review filed review-routed.1 and .2
// there).
const PLAN_LIST_AFTER = 'the list for the batch after, the line of a phase of PLAN.md that holds that list, as PLAN.md\'s "Where we stand", "Next", names it: one clause each, with the step owed, and never under a heading "listed for his review", which holds questions for him (climb batch 36b\'s review filed its two routed findings there)'
// Only an item that nothing on record settles goes to him: the test before a filing, on ROW_RULES's model
// (reviews/batch-37-review.md, process finding 2: three of climb batch 37's eight entries listed for his review were
// settled by P-180, F-383 and this manual, and one asked for work the gather had done).
const ITEM_RULE = 'Before an item is filed for him, apply to it the test of "Points to report" above, whatever kind its role gave it: read against it first the entries that might settle it, the decisions on record (POSITIONS.md), FACTS.md, its ledger row, his words that the record quotes and the rules of the batch workflow\'s manual, explorations/coordinator/climb-batch-workflow.md, then the team\'s text, the library as the team wrote it, the design\'s intent and plain sense. Only a fork or an ask is filed for him, its entry opening with its kind. A settled fix is no question for him and goes under no heading for him: give it in curatorItems the section "settled by <the entry>", the entry or the source that leaves one answer, and where it owes work, put that work on ' + PLAN_LIST_AFTER + '. A question of form goes under none either: give it the section "left for the coordinator", and the gather lists it in RECORD.md under that heading. An item that asks for work already done is not filed: give it the section "done in <the commit>". RECORD.md\'s list of the items gives each one\'s kind and its entry, source or commit (climb batch 37 filed A.worker.2 and P.worker.1, which P-180 and F-383 settle, as "No default on record", and an item on the preamble that the gather had already reworded; climb batch 38c filed for him R-1130\'s close and ExclusionOracle\'s deletion, which the ledger\'s form and plain sense settle).'
const PLAN_RULE_SETTLED = PLAN_RULE + ' ' + ITEM_RULE
const CURATOR_ROUTED = { type: 'array', description: 'one entry per item for the curator this role put into PLAN.md or found there, by its id; several ids may share one entry',
  items: { type: 'object', properties: {
    id: { type: 'string', description: 'the item\'s id, as the role gives it' },
    section: { type: 'string', description: 'the PLAN.md section the entry is in: ' + PLAN_SECTIONS.map(x => '"' + x + '"').join(' or ') + ', or for routed work the heading of the phase whose line holds the list for the batch after, as "Phase 4. The switch-over"; for a settled fix, "settled by <the entry>", as "settled by P-180"; for a question of form, "left for the coordinator"; and for one that asks for work already done, "done in <the commit>"' },
    entry: { type: 'string', description: 'the entry\'s opening words, enough to find it' },
  }, required: ['id', 'section', 'entry'] } }
const strings = (x) => Array.isArray(x) ? x.filter(t => typeof t === 'string' && t.trim()) : (typeof x === 'string' && x.trim() ? [x] : [])
const numbered = (prefix, list) => strings(list).map((text, i) => ({ id: prefix + '.' + (i + 1), text }))
// A rung's items: its last worker's, its skeptic's and its judges'.
function curatorItemsOf(r) {
  return [].concat(
    numbered(r.rung + '.worker', r.worker && r.worker.forCurator),
    numbered(r.rung + '.skeptic', r.verdict && r.verdict.forCurator),
    numbered(r.rung + '.judge-stop', r.stopJudge && r.stopJudge.forCurator),
    (r.judge && r.judge !== r.stopJudge) ? numbered(r.rung + '.judge', r.judge.forCurator) : [])
}
// An item counts as routed under a PLAN.md section, on a phase's line, settled or done by what its section names, or left for the coordinator (ITEM_RULE).
const inPlanSection = (x) => typeof x === 'string' && (PLAN_SECTIONS.some(sec => x.toLowerCase().indexOf(sec.toLowerCase().replace(/^pavol's /, '')) >= 0) || /\bphase [0-9]/i.test(x) || /^\s*((settled by|done in) \S|left for the coordinator)/i.test(x))
const routedIds = (results) => new Set([].concat.apply([], results.filter(Boolean).map(x => Array.isArray(x.curatorItems) ? x.curatorItems : []))
  .filter(e => e && typeof e.id === 'string' && inPlanSection(e.section)).map(e => e.id))

// ---------------------------------------------------------------------------
// The stages on the merged tree, in the main tree.
// ---------------------------------------------------------------------------

const MAIN_TREE_ROLE = [
'',
'---',
'',
'You work in the main tree, ' + MAIN + ', on branch main; the rungs\' worktrees are read-only history to you. Set up each call as the skill\'s build-and-caches.md says. The batch\'s base is ' + BASE + '. Commit locally with the skill\'s footer; push only if your role says so. Another agent of this batch may work in this tree at the same time: if a git command fails on index.lock, wait five seconds and retry, up to four times.',
'',
].join('\n')

// A rung's files come from its branch, with its net diff: its worker, or a repair round after it, commits
// REPORT.md and record.md there, and its skeptic SKEPTIC.md. No stage composes them. Until 2026-12-08 a worker
// also returned both texts in its result, and the skeptic and the gather wrote a file the branch lacked from the
// run's journal with tools/journal-text.py (3c36c7ba19), so each worker wrote each text twice; the curator had
// that fallback removed before climb batch 39 (process-engineering/report-file-refusal-2026-12-08.md,
// section 3.1). A file a rung's branch lacks is a fault of that rung: its skeptic finds a worker's
// (rungFilesMissing), and the gather names any other in filesMissing.

// The pairs the gather's order puts first: each approved rung after the rungs it lands only with.
const landsAfterText = (approved) => approved.map(r => RUNGS.find(m => m.id === r.rung))
  .filter(m => m && (m.landsOnlyWith || []).length)
  .map(m => m.id + ' after ' + m.landsOnlyWith.join(' and ')).join('; ') || 'none in this batch'

// The HEAD the gather starts from, kept in a file so that a retry returns the first attempt's: the
// commit stage reads the batch's own commits from it (reviews/batch-31b-review.md, process finding 1).
const GATHER_HEAD = 'tmp/gather/head-before-batch-' + BATCH
// The team's last commit (the fortress-repo skill's records.md): a file it holds is a file of the
// original 2012 tree, which a commit's historical: line names (batch-31b-review.md, process finding 5).
const TEAM_LAST = 'a874948ac'
// A rung's reserved points, its section's "Reserved points." line, for the gather to list each one
// reached, which the landing names in one line (batch-31b-review.md, process finding 4; the coordinator
// skill's references/batch.md, "Reserved points and repairs").
const reservedLineOf = (id) => {
  const m = RUNGS.find(x => x.id === id)
  const r = m && /\*\*Reserved points\.\*\*\s*([^\n]*)/.exec(String(m.section || ''))
  return r ? r[1].trim() : ''
}

// The PLAN.md and review-queue.md lines that name a row the batch closed, for the coordinator's pass at the
// landing: every row whose line the batch's diff of the ledger writes as FIXED, DUPLICATE or RETIRED, by its
// number, through both files. Climb batch 37b's gather listed 5 PLAN lines of 12 and 3 queue items, and climb
// batch 38's missed PLAN.md:301 and :305, which name R-780 (reviews/batch-37b-review.md and batch-38-review.md,
// process findings 3 and 7). On climb batch 38's diff, da7e3d7eb..31a63ffb3, it reads 18 rows and prints 14
// lines, :301 and :305 among them.
const CLOSED_ROWS_GREP = 'N=$(git diff -U0 ' + BASE + ' HEAD -- explorations/fortress-gap-ledger.md | sed -n \'s/^+| \\([0-9]\\{1,\\}\\) | .* | \\(FIXED\\|DUPLICATE\\|RETIRED\\) | .*/\\1/p\' | sort -un | paste -sd\'|\'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md'

function gatherRole(approved, notLanded, items) {
  return MAIN_TREE_ROLE + [
'# Your role: gather',
'',
'Compose one clean local commit per approved rung on main, then one that closes the ledger rows the rungs fixed. Nothing is merged: each branch stays as it is. You write the batch record, ' + BATCH_DIR + '/RECORD.md, once, last, with every hash it needs; no later stage rewrites it.',
'',
'First check that ' + BASE + ' is an ancestor of HEAD (git merge-base --is-ancestor), and whether a launch of the gather ran before you: [ -s ' + GATHER_HEAD + ' ] is true only once one has recorded the HEAD it started from, its first act after these checks. Where it is false, check that git status --porcelain is empty. Report either check that fails. Then record the HEAD you start from, once, before your first commit: mkdir -p tmp/gather && { [ -s ' + GATHER_HEAD + ' ] || git rev-parse HEAD > ' + GATHER_HEAD + ' ; } && cat ' + GATHER_HEAD + '. Return what it prints as headBefore: the commit stage reads the batch\'s own commits from it to its head, and not the commits that landed on main between the base and you.',
'',
...resumedStep('Where [ -s ' + GATHER_HEAD + ' ] was true at your first check, a launch of the gather ran before you, and the main tree is as it left it, dirty or not: you do not check git status --porcelain then, since its uncommitted changes, and its commits after the hash that file holds, are that launch\'s work.', recoverGather()),
'Start every step that can take more than a minute or two (the build of the merged tree, the library order, a harness run, the team demos, the specification\'s build) detached with nohup, in the form of the skill\'s session.md, "Long commands", and wait for it with that section\'s wait_for on its log, each wait a Bash call of its own, called again until it prints its EXIT= line. Never wait longer in one call, by a loop, a sleep or beside Monitor: a call held past five minutes lets your prompt cache lapse, and your next call writes your whole context again (climb batch 25\'s gather waited twice for 600 s on the demos, two refills of 354K each).',
'',
'## The order the rungs go in',
'',
'First, a rung goes after every rung it lands only with (landsOnlyWith in the manifest; here: ' + landsAfterText(approved) + '), so that no commit on main holds a rung without the rungs it needs. Then the rungs that share a file go in the ascending order of their lowest edited line in that file, so that a later rung\'s hunk does not shift the lines a landed record cites: a line is compared only with a line of the same file, never across files, and rungs that share no file keep the manifest\'s order. Where two shared files would order one pair both ways, the pair keeps the manifest\'s order, and the later rung\'s cited lines are re-anchored by symbol, as step 2 below says. Where these orders still make a cycle, as climb batch 36\'s G before K, K before N and N before G did, the manifest\'s order of a pair ordered both ways gives way first, since that pair\'s cited lines are re-anchored in either order; where no such pair is in the cycle, its rungs keep the manifest\'s order. Work it out from git diff ' + BASE + '...<branch> per branch before you apply anything, and say in your result what order you chose and why.',
'',
'## For each rung, in that order',
'',
'1. Its net change: git diff ' + BASE + '...<branch> > tmp/gather/<slug>.patch, then git apply --3way --index on it. A hunk that fails in a file another rung also touched is the conflict this stage exists to see: in unrelated regions, resolve it by hand from both sides and say so; where both changed the same logic, do not guess: leave the tree clean, and return with the conflict named. Then its files under explorations/compile-ladder/<slug>/, which the patch carries from the branch: REPORT.md and record.md as its worker, or a repair round after it, committed them there, and SKEPTIC.md as its skeptic did. No stage composes them, and you compose none. Where the branch lacks one (git cat-file -e <branch>:explorations/compile-ladder/<slug>/<file> fails), the file is missing, a fault of the rung: name it in filesMissing, as <rung>: <file>, and go on without it.',
'2. Its record, record.md, folded. The FACTS.md entry under the section of its area (the file\'s README gives the rule), after the section\'s last entry: the fact, its source and its test in a few lines. Where a skeptic\'s fix replaced the mechanism that the entry gives, the entry states the landed form, and its detail points to the section of SKEPTIC.md that holds that fix, not to REPORT.md (climb batch 36b\'s F-410 pointed to the worker\'s form of a report\'s text, which its skeptic had replaced). Each change to an existing ledger row: a note that adds a fact with ' + LEDGER + ' note N "TEXT"; a row\'s new line, and any change to what a row says (its claim narrowed, a half fixed, its test promoted or renamed, its notes at the limit), with ' + LEDGER + ' rewrite N FILE, the whole line in a file under tmp/gather/, its claim and notes stating the gap as it stands now and not its repair history. A note the tool refuses for length goes in through rewrite, the row\'s notes cut back to what holds now: none is left out. Each new row: its line, its number cell ?, into a file under tmp/gather/, then ' + LEDGER + ' add FILE --section "TITLE", the section its writer names or the one its class fits; the tool numbers it and checks it against the template, and a row it refuses you correct to the template, keeping its claim. Replace the row\'s placeholder (NEW-<rung>-<n>) with its number everywhere the rung\'s files and tests cite it, before the rung\'s commit. Give each new row that stays open a home: a clause with its number on the list for the batch after (step 4 names it), on the line of its area, as a row that a rung routes is given one; where no area\'s line fits it, list it in RECORD.md under "Left for the coordinator" (step 7). Climb batch 38c\'s gather homed only the two rows a rung routed, and nine new rows had none in PLAN.md or the queue (reviews/batch-38c-review.md, Part 1, finding 5). The handover line in the RECORD.md of the batch, section "Handover lines" (the first section of the old handover file is retired into the first section of PLAN.md, which the coordinator keeps). The rung\'s "Revival change" section is folded into no file: copy it, both its parts word for word, or its line "Revival change: none" with the reason, to tmp/gather/<slug>-revival-change.md for step 7. Write nothing under .claude/: the batch writes no skill text, and the skill writer writes the skill from RECORD.md after the landing. Any file:line a record cites that an earlier rung\'s hunk shifted is re-anchored by symbol.',
'3. The corrections still owed: each leftForGather item of the rung\'s skeptic, below; each sentence of the specification that the rung\'s REPORT.md lists as made false by its change and that the rung did not edit, an Appendix I Effect or a note on walk or the compiled path, corrected to what the code does, each clause checked against the code line it states. Such a sentence states what the code does, so it is not a text mismatch.',
'4. Its items for the curator, from the list at the end of this role. ' + PLAN_RULE_SETTLED + ' The evidence named is the rung\'s file that carries the point, at the line it is now at.',
'   Its reserved points too: the kinds of change its section names in its "Reserved points." line (reservedPoints below; where that is empty, the line in the rung\'s section of ' + BATCH_RECORD + '), and any point its worker or skeptic marks as reserved. Each one the rung reached that changes what a program does or accepts (a value or a message it prints, the declaration a call runs, a program loaded, compiled or refused where the base did otherwise) lands with its default, by the coordinator\'s rule for a reversible reserved point, and the landing names it in one line: list it in RECORD.md\'s points to report (step 7), with its evidence as file:line and the default: as landed. Give each point the id <rung>.reserved.<n>, numbered from 1 within the rung, and return it in reservedFiled. A consequential one, such as a line of microGPT, is also an item for the curator, filed in PLAN.md as the rule above says and returned in curatorItems; a point that is no decision, such as an output that a rung cannot explain, is a ledger row, as step 2 adds one. A reserved point the rung reports as none, not reached or unchanged is not listed.',
'   A text mismatch is not blocking. Where one rung\'s specification text and another rung\'s code disagree and the decisions on record settle it, fix the side they settle. Where they do not, it is reversible and lands as a point to report: the text stands as the rung wrote it; the path that departs gets a ledger row and a gated XXX test asserting the text\'s rule, or, where no such test can show the departure, as when it shows only in the one library\'s world, a gated test of today\'s behaviour, the row saying why; the text\'s entry in Specification/appendices/changes.tex names that row among its departures; all in the later rung\'s commit, and the mismatch goes in your forCurator.',
'5. One commit: the applied source and tests, the rung\'s REPORT.md, SKEPTIC.md and JUDGE.md if any, a decision record if it has one (record.md is folded, not landed: take it out of the index and the tree once step 2 has folded it), FACTS.md, the ledger and its history file, the handover, and PLAN.md when step 2 or 4 wrote to it. Stage them by an explicit list and read git diff --cached --stat before you commit. Title: what the repair does, in plain words; body: the two or three sentences of record.md that say why, and where the commit touches any path outside explorations/ and .claude/, a line beginning "historical:" naming the files of the original 2012 tree it edits, or "historical: none" where it edits none. Write that line from what you staged, never from the rung\'s historicalFiles or the historical line of its REPORT.md, which name the worker\'s files and not its skeptic\'s or your own corrections (climb batch 31b\'s rung E commit missed the team file its skeptic edited): it is each path that git diff --cached --no-renames --name-only prints and that the team\'s last commit holds, so a renamed or deleted file of that tree is named by its old path, git diff --cached --no-renames --name-only | while read -r p ; do git cat-file -e ' + TEAM_LAST + ':"$p" 2>/dev/null && echo "$p" ; done. The skill\'s footer. Do not push.',
'',
'## After the rungs',
'',
'6. Close each row a landed rung fixed, as its rowsClosed and REPORT.md name it, once its test passes on the merged tree as the rung last ran it: the walk tests of all the landed rungs in one harness-one.sh call, each X.test named beside its X.fss where it has one, as the skill\'s tests-running.md, "One test, or a few", says (climb batch 26\'s gather ran its 20 twice, the first call without the five .test files); the compiled ones in one ONE_JVM=1 junit.sh call per corpus, those of one_library_tests/ with FORTRESS_LIBRARY=one and OneLibraryComponents.test named first, as its "Compiled tests" says, and each run test after the compile or link test that builds the component its tests= key names, in the same call, since a run test alone has no jar to run (climb batch 36b\'s gather named its two run tests without their compile tests, and both failed, \'Could not load OneLibraryGenericAsString\'); never a whole track, ant testOneLibrary among them, which the gate\'s testFast runs on the same code (climb batch 36\'s gather ran the onelibrary track whole, and the gate ran it again); a row whose test is the checker count or the distance stage closes on the rung\'s run of it, the gate\'s tables on the merged tree its check, and you run neither stage: ' + LEDGER + ' close N --commit <the rung\'s commit on main> --test <the test>. Then ' + LEDGER + ' landing-check ' + BASE + ', which fails on any finding, a failure the base already had among them: a row that breaks the template, an XXX test the batch deleted or renamed that an open row still names, an open row that a landed commit says it fixed, a FACTS or POSITIONS entry that states a row\'s status otherwise. Clear each before this commit, through ' + LEDGER + ' rewrite, close or note, or the entry reworded, and run it again until it prints no finding. One commit, titled "Close the rows climb batch ' + BATCH + ' fixed".',
'7. First the FACTS citations that the batch\'s own edits moved, since a rung\'s hunks move the lines that entries cite and no rung reads FACTS whole (climb batch 37\'s edits moved the citations of 18 FACTS entries, six of them entries the batch rewrote, and no stage read them again before the review): for each file that git diff --name-only ' + BASE + ' HEAD prints, read each entry of explorations/coordinator/FACTS.md that cites a line of it, as FILE:N or FILE:N-M by its whole path or its last parts, against git diff -U0 ' + BASE + ' HEAD -- FILE; a cited line that a hunk above it moved is re-mapped to its line now, and one that a hunk changed is found again by its words; rewrite each entry so re-mapped with python3 ' + TOOLS + '/record.py set N FILE, one call per entry, with --by "climb batch ' + BATCH + ' gather" and a --note naming the hunks read, FACTS.md and FACTS-history.md in this step\'s commit. Then the lines of PLAN.md and of the review queue that name a row the batch closed, each of which may now state as open a row that is closed: run, after step 6\'s commit, ' + CLOSED_ROWS_GREP + ', which prints every such line, and list every line it prints, by file:line with the rows it names and what it says now, in RECORD.md under the heading "PLAN.md and review-queue.md lines that name a closed row", for the coordinator\'s pass at the landing; change none of them (climb batches 37b and 38\'s gathers listed the lines a narrower search found, and missed seven and two). Then ' + BATCH_DIR + '/RECORD.md: the rungs applied, in what order and why, each with its commit hash; the rows opened (number, rung, claim) and closed; each skeptic\'s fixes and contested rulings, by commit; every file of filesMissing, a fault of its rung; the rungs that did not land (below); the points to report every landed rung reached, from the lists below; the items for the curator and where each is in PLAN.md; under the heading "Left for the coordinator", each item that ' + BATCH_RECORD + '\'s "After the landing" leaves after this run to the coordinator\'s tools or lists, such as a program put back on step 7\'s list, with the file it changes and the run that shows it due; each item of the kind form (step 4) and each new row that step 2 gave no line on the list for the batch after; and each defect that a landed rung\'s REPORT.md or SKEPTIC.md gives as read in the code with no run that shows it (grep -n "no run shows it" in both), with its file:line and the probe owed that would show it (climb batch 38c\'s gather carried rung D\'s ExportChecker.scala:634 to no list: reviews/batch-38c-review.md, Part 1, finding 4): no stage of the batch does them, and the record-landing\'s routing names each at every landing until it is done (climb batch 38b\'s gather listed TypecaseTypeOnlyElementWalk.fss so, and it was still off the list at the review: reviews/batch-38b-review.md, Part 1, finding 4, and process finding 5); and last, under the heading "Revival changes, for the skill writer", one subsection per landed rung, headed by the rung, holding its "Revival change" section from tmp/gather/<slug>-revival-change.md, both parts word for word (the change, and its provenance), or its line "Revival change: none" with the reason. One commit.',
'',
'When you build the specification to check its text (the skill\'s specification.md, "Building it"), build it once, on main\'s text after the last edit under Specification/, and before you remove the build\'s files copy Specification/fortress/fortress.pdf to ' + SPEC_PDF + ', from whichever tree you built in: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.',
'',
(notLanded.length
  ? '## The rungs that did not land\n\nTheir source is not applied and their branches stay as they are. Their skeptics\' findings are about the tree, not the rung, so fold them under a heading "Not landed" in RECORD.md, one section per rung: the reason it did not land and the findings of its SKEPTIC.md; and add the new rows its record.md holds through ' + LEDGER + ' add, as step 2 says, in the commit that carries RECORD.md. Its items for the curator go into PLAN.md as step 4 says. Take its REPORT.md and SKEPTIC.md out of its branch by an explicit list of paths (git checkout <branch> -- <path>), naming a missing one in filesMissing and composing none; apply none of its source.\n\n' + JSON.stringify(notLanded.map(r => Object.assign({ rung: r.rung, slug: r.slug, branch: r.branch, state: r.state, reason: r.withheldReason || (r.judge && r.judge.summary) || (r.worker && r.worker.stopReason) || (r.verdict && r.verdict.refusalReason) || '', skepticFindings: (r.verdict && r.verdict.findings) || [] })), null, 2) + '\n'
  : '## The rungs that did not land\n\nNone: every rung of this batch was approved.'),
'',
'The approved rungs, with what their skeptics fixed and left, their rows and their points to report:',
'',
JSON.stringify(approved.map(r => Object.assign({ rung: r.rung, slug: r.slug, branch: r.branch, state: r.state,
  historicalFiles: (r.worker && r.worker.historicalFiles) || [], rowsClosed: (r.worker && r.worker.rowsClosed) || [], newRows: (r.worker && r.worker.newRows) || [],
  reservedPoints: reservedLineOf(r.rung),
  skepticFixes: ((r.verdict && r.verdict.fixes) || []).map(f => f && (f.commit + ' ' + f.kind + ': ' + f.finding)),
  rulings: (r.judge && r.judge.rulings) || [], leftForGather: (r.verdict && r.verdict.leftForGather) || [],
  pointsReached: [].concat((r.worker && r.worker.pointsReached) || [], (r.verdict && r.verdict.pointsReached) || []) })), null, 2),
'',
'The items for the curator, by id (' + (items.length ? items.length + ' of them' : 'none') + '):',
'',
JSON.stringify(items, null, 2),
'',
'Return the structured result the tool requires: headBefore, each rung\'s commit hash, the order and why, the conflicts and how each was resolved, the rows opened and closed, filesMissing (step 1), forCurator (your own points, a text mismatch the decisions do not settle among them, as gather.1, gather.2), reservedFiled (step 4\'s reserved points, by id), curatorItems, one entry for every id above, every gather.N and every <rung>.reserved.N with the PLAN.md section and entry that holds it, and curatorUnrouted, every id you could not put in, with the reason. Nothing waits on these: the batch goes on to its review, gate and commit either way.',
'',
  ].join('\n')
}

const GATHER_SCHEMA = {
  type: 'object',
  properties: {
    commits: { type: 'array', items: { type: 'object', properties: { rung: { type: 'string' }, hash: { type: 'string' }, files: { type: 'array', items: { type: 'string' } } }, required: ['rung', 'hash'] } },
    applyOrder: { type: 'string', description: 'the order the rungs were applied in and what decided it: a rung after the rungs it lands only with, then the lowest edited line in each file two rungs share' },
    conflicts: { type: 'array', items: { type: 'string' }, description: 'each hunk that did not apply cleanly, the file, and how it was resolved or that it was not' },
    unresolved: { type: 'boolean', description: 'true if a conflict was left unresolved and the tree was returned to clean' },
    rowsOpened: { type: 'array', items: { type: 'string' }, description: 'one line per row added: its number, its placeholder and its rung' },
    rowsClosed: { type: 'array', items: { type: 'string' }, description: 'one line per row closed: its number, the commit and the test' },
    notLandedFolded: { type: 'array', items: { type: 'string' } },
    filesMissing: { type: 'array', items: { type: 'string' }, description: 'each file of a rung that its branch lacks, REPORT.md, record.md or SKEPTIC.md, as <rung>: <file>; a fault of that rung, composed by no stage; empty if none' },
    headBefore: { type: 'string', description: 'the hash HEAD was at before your first commit, as ' + GATHER_HEAD + ' holds it' },
    head: { type: 'string', description: 'the hash HEAD is at when you finish' },
    forCurator: { type: 'array', items: { type: 'string' }, description: 'every item this gather finds itself, after the test of the brief\'s "Points to report", one entry each, opening with its kind, with its evidence as file:line; each routed by step 4 as gather.1, gather.2 in this order; empty if none' },
    reservedFiled: { type: 'array', description: 'one entry per reserved point a landed rung reached that changes what a program does or accepts, listed in RECORD.md for the landing\'s one line (step 4); empty if none',
      items: { type: 'object', properties: {
        id: { type: 'string', description: 'the rung, .reserved. and its number within the rung, as O.reserved.1' },
        text: { type: 'string', description: 'the point and its evidence as file:line, as the entry gives it' },
      }, required: ['id', 'text'] } },
    curatorItems: CURATOR_ROUTED,
    curatorUnrouted: { type: 'array', description: 'every item for the curator you could not put into PLAN.md, for the coordinator; empty if none', items: { type: 'object', properties: {
      id: { type: 'string' }, why: { type: 'string' } }, required: ['id', 'why'] } },
    summary: { type: 'string' },
  },
  required: ['headBefore', 'commits', 'conflicts', 'unresolved', 'reservedFiled', 'curatorItems', 'curatorUnrouted', 'summary'],
}

// The merged-diff review, once, beside the gate (POSITIONS.md, "A blocking second review does
// not hold a green batch.": it stays inside the batch as the check of the merged tree's records,
// the points and the routing before the push). Since the redesign it also reads every commit
// made after a worker's, a skeptic's fixes and a repair round, which no second skeptic reads,
// and it no longer re-reads what the skeptic read on each rung (the provenance lines, the three
// homes) or what the commit stage checks (the footers).
function reviewRole(gather, label, items, checkingByRung) {
  return MAIN_TREE_ROLE + [
'# Your role: merged-diff reviewer',
'',
'The rungs were checked one at a time in their own worktrees; nobody has yet read the changes together, nor the record as the gather folded it. You read both. THE GATE IS RUNNING BESIDE YOU in this same tree, on the gather\'s commits: keep your own corrections inside explorations/, but for a clause of the specification\'s text that your own finding names (below), and the gate\'s result stands.',
'',
...resumedStep(RESUMED_ANY, recoverReview()),
'The composed commits: git log ' + BASE + '..HEAD; the whole change: git diff ' + BASE + '...HEAD. The gather returned:',
'',
JSON.stringify(gather, null, 2),
'',
'The commits each rung\'s branch holds after its worker\'s, which no agent has read since its skeptic or its judge made it:',
'',
JSON.stringify(checkingByRung, null, 2),
'',
'Check, and cite file:line for every finding:',
'1. No two rungs add or change the same declaration, method, trait body or operator, and no rung\'s edit depends on another\'s for its meaning or its test; and what two rungs\' changes do together: a change one rung made wrong by another\'s.',
'2. Each fix above, as the gather applied it: it does what its finding says and only that; a defect fix whose goal a program can observe has its test, seen failing through the harness on the worker\'s head and then passing, in its maker\'s transcript (the run\'s directory: ' + runDirLine('review').trim() + '; then grep for its label in "$D"/agent-*.meta.json and read the transcript with jq, never whole), and one whose goal none can, what its maker says shows it right; a settled fix cites a sentence that settles it; a fix a judge reverted is gone from the tree.',
'3. The folded record as a whole: every FACTS line true as written, sourced and checkable, and each FACTS citation of a line that the batch\'s hunks moved re-mapped by the gather (its step 7), one it missed re-mapped in your corrections commit through python3 ' + TOOLS + '/record.py set; every ledger note, rewrite and new row in place (' + LEDGER + ' landing-check ' + BASE + ' prints no finding, with no allowance for a failure the base already had: each finding is a record defect you fix in your corrections commit, through ' + LEDGER + ' rewrite, close or note, or the entry reworded; no NEW- placeholder left where a row is cited: grep -rn "NEW-[A-Z][0-9]*-[0-9]" explorations/fortress-gap-ledger.md explorations/coordinator/FACTS.md explorations/coordinator/PLAN.md explorations/compile-ladder/ ProjectFortress/, where a line of the batch\'s RECORD.md that gives a placeholder beside its number is not a finding, and the batch record and the synthesis under explorations/coordinator/, which name the form as an example, are not searched); every row the gather closed fixed by a landed commit; the handover\'s first section consistent; the revival-change material the gather copied into ' + BATCH_DIR + '/RECORD.md, under "Revival changes, for the skill writer", true of the code as landed. Each row filed CONTESTED and each whole new line that widens a row\'s claim, the gather\'s and your own, read by these rules: ' + ROW_RULES,
'4. Each sentence of the specification a rung\'s REPORT.md lists as made false: corrected, by the rung or the gather, to what the code does.',
'5. The points to report: every one a landed rung reaches, in its hunks or where its REPORT.md or SKEPTIC.md says so, in your pointsReached with the rung, the evidence and holdsPush; true only for a step taken that cannot be undone or acts against a decision on record, with cannotBeUndone true only for the first. It is not a blocking finding.',
'6. The items for the curator: for each id below, the PLAN.md entry the gather\'s curatorItems names is in explorations/coordinator/PLAN.md, under one of the two sections, and says what the item says, or, where it gives the item as settled or done, the entry or commit it names settles it or did the work, or, where it gives it as left for the coordinator, RECORD.md lists it under that heading, a <rung>.reserved.<n> point only where the gather filed it as consequential, the others being listed in RECORD.md for the landing\'s one line; one missing or misplaced you put in yourself in your corrections commit. Your own points go in forCurator, as ' + label + '.1, ' + label + '.2. ' + PLAN_RULE_SETTLED + ' An entry the gather filed for him that is no fork or ask by that test, or that asks for work already done, you take out in your corrections commit and give its curatorItems section so. It is not a blocking finding.',
'7. The programs that the gate\'s step 7 tried and that failed. It tries under both libraries each program of ProjectFortress/tests/ that the batch added or changed and its list does not hold, and such a candidate that fails turns nothing red and prints no line of its own (' + SUITE_RUN + ', its header). After your other checks, wait for its log, ' + LOG_DIR + '/suite-compiled.txt, with the skill\'s wait_for (session.md, "Long commands"), each call alone in its message, until it prints EXIT=. Then read each row of ' + GATE_OUT + '/suite-compiled/verdicts.tsv whose kind is candidate and whose verdict is FAIL, and route it: to the ledger row that already holds it (' + LEDGER + ' find), as a difference of the two paths that a row holds, or to a new row that you add through ' + LEDGER + ' add in your corrections commit. Where the program is a plain test that asserts as valid what the compiled checker refuses, read that case against the specification too: climb batch 36\'s GenericMethodBoundsDifferWalk pinned as valid a set that the Meet Rule refuses. Return each in candidatesRouted. If the log is missing or holds no EXIT= line once no step of the gate runs (ps -eo args | grep suite-compiled), say so there and route none.',
'8. Each respelled test line: every hunk of git diff ' + BASE + '...HEAD in a test file (a .fss or .test directly in ProjectFortress/tests/ or a ProjectFortress/*_tests/ folder) that removes a call from a test, or moves it out of the line that checked it, or changes the message that a .test key pins, so that the test keeps its key, whoever made it: a rung\'s worker, its skeptic or a repair round. For each, read in the code what the earlier form reports now on the merged tree (you build nothing: name the file:line that decides it), and whether a rule of the record (a POSITIONS entry, a FACTS entry, a ledger row, the specification) asks for another error or value there. Return each in respelled: the file:line, its before and after, the commit and its maker, what the earlier form reports now, and the rule, or none. One where a rule asks for another error than the earlier form reports now is a finding, not a part of the fix it came with: in blockingCode where its repair needs code, else in routed with the row that holds it, a row you add where none does. Climb batch 38\'s review passed rung K\'s skeptic\'s XXXOverrideReturnTypeNotSubtype.fss:13, println(f(B, 17)) respelled as r: String = f(B, 17) and println(r), as a part of its fix, where the earlier form reports println\'s ambiguity in place of the override\'s refusal (reviews/batch-38-review.md, finding 1 and process finding 1).',
'',
'The items for the curator from the rungs and the gather, by id:',
'',
JSON.stringify(items, null, 2),
'',
'Three kinds of finding. A record-only or mechanical defect you fix yourself, in one local commit titled "Fold the review\'s corrections", made after check 7. So is a clause of the specification\'s text that your own finding names as missing or false, such as a departure\'s row that an entry of Specification/appendices/changes.tex leaves out: no stage of the gate reads Specification/, so write that clause yourself in the same commit, plain text in the revision form of the skill\'s specification.md, build nothing (the commit stage builds the landed text\'s PDF), and return its path in pathsOutsideExplorations. In climb batch 36 such a clause took a refusal, a ruling and a repair, 356K tokens and 19 minutes. A defect whose repair touches any other path outside explorations/ that is not a test file (source, library, checker, interpreter, or specification beyond such a clause) you do not fix: return it in blockingCode, precisely enough that a judge can rule on it from your words and the diff; a repair runs, and the gate runs again only when it changed a path the gate reads (ProjectFortress/ but test files, Library/, build.xml). A finding settled by tests and records only that you do not fix yourself, a test owed or a test file to change, you return in routed, each with the step the next batch owes and its owner by name, a batch, or a batch record and its rung, never only "the next rung that edits" a file or an area (climb batch 37\'s review-routed.1 was owned so, by its words, by a rung of its record\'s second run whose section did not hold it); put each into PLAN.md as review-routed.1, review-routed.2 in your corrections commit, on ' + PLAN_LIST_AFTER + ', and list the ids in curatorItems with that phase\'s heading as the section: it goes to the next batch and holds nothing. A text mismatch the gather filed as a point to report is not blocking: check its row, its XXX test (or its test of today\'s behaviour, where the row says why no XXX test can show the departure) and its Appendix I mention; complete a missing record yourself; return a missing test in routed. Do not run the gate, and do not push.',
'',
'Record the hash HEAD is at before your corrections commit and the hash after, run git diff --name-only <before> <after>, and return both hashes and every path it prints that is not under explorations/. Do not touch ' + GATE_OUT + '/ or ' + LOG_DIR + '/, which are the gate\'s.',
'',
  ].join('\n')
}

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    approved: { type: 'boolean', description: 'true if blockingCode is empty after your own record fixes' },
    blockingCode: { type: 'array', items: { type: 'string' }, description: 'findings whose repair touches a path outside explorations/ that is not a test file, each with file:line and the rule or claim it breaks; empty if none' },
    routed: { type: 'array', items: { type: 'string' }, description: 'findings settled by tests and records only that you did not fix, each with file:line, the step the next batch owes and the batch or batch record that owns it; each into PLAN.md as review-routed.N; empty if none' },
    fixed: { type: 'array', items: { type: 'string' }, description: 'record or mechanical defects you fixed, and the commit hash' },
    fixesChecked: { type: 'array', items: { type: 'string' }, description: 'one line per skeptic fix or repair commit you checked: the commit and what you found' },
    headBefore: { type: 'string' },
    headAfter: { type: 'string' },
    pathsOutsideExplorations: { type: 'array', items: { type: 'string' }, description: 'every path from git diff --name-only <headBefore> <headAfter> that is not under explorations/; empty if none' },
    candidatesRouted: { type: 'array', items: { type: 'string' }, description: 'check 7: one line per candidate row of step 7\'s verdicts.tsv that failed, its program, library and reason, and the row that holds it or that you added, or why step 7 could not be read; empty if no candidate failed' },
    respelled: { type: 'array', items: { type: 'string' }, description: 'check 8: one line per respelled test line of the batch, its file:line, before and after, commit and maker, what the earlier form reports now, and the rule that asks for another error, or none; empty if none' },
    pointsReached: STATE_SCHEMA_POINTS,
    forCurator: { type: 'array', items: { type: 'string' }, description: 'every item this review leaves open, after the test of the brief\'s "Points to report", opening with its kind, with its evidence as file:line; empty if none' },
    curatorItems: CURATOR_ROUTED,
    summary: { type: 'string' },
  },
  required: ['approved', 'blockingCode', 'routed', 'fixed', 'fixesChecked', 'candidatesRouted', 'respelled', 'pointsReached', 'forCurator', 'curatorItems', 'summary'],
}

// ---------------------------------------------------------------------------
// The gate. Its steps and their reasons are the skill's gate.md, which this role follows; what
// stands here is what the skill points to the script for: the calls of the shell functions that
// write and compare the summary (tools/gate-functions.sh, which a gate run by hand sources too),
// the atomic runs' lines in the summary, step 7's runner (tools/suite-compiled/run.sh, P-103), the
// checker count and the distance stage
// (the ladder's metrics, which the skill does not carry: POSITIONS.md, "The skills are written for
// a reader new to the repository ..."), testSpecData once a rung brings it, and the machine line.
// It commits nothing: the review commits in this tree beside it, and the commit stage lands its
// outputs.
// ---------------------------------------------------------------------------

const ATOMIC_OTHER = 'atomic0 atomic1 atomic2 atomic3 atomic4 atomic5 atomic6 nestedTransactions0 nestedTransactions1 nestedTransactions2'
// The eight before the last two are those of climb batch 30's first run (its record's section 2, "The atomic runs"): its rung P's two, then its rung X's six; the last two are rung A's of climb batch 31 (its record's section 3, fork B2).
const ATOMIC_COMPILER = 'AtomicTopLevelObjectVar AtomicTopLevelVar MutableTopLevelVarInLoop FirstLoadThreadsRungG AlsoArmThrowsJoinsCompiled CallArgumentsForkCompiled AtomicOwnWriteNestedCompiled AtomicNestedSameBodyCompiled NestedAtomicAbortCompiled AtomicNestedViewCompiled AtomicSharedReadsCompiled AtomicThrowRevertsCompiled AtomicExprCompiled AtomicFieldCompiled'
const GATE_FUNCTIONS = TOOLS + '/gate-functions.sh'   // gate_summary, gate_compare and last_landed_summary (step 5), checker_compare, last_landed_checker_count and last_landed_distance (steps 8 and 9); its gate_summary writes the machine line

// Step 7's command: the list, the batch's base (the programs of tests/ it added or changed are tried), its work
// folder, its outputs, and the programs that a rung declared leaving the list (expectedMoves, "path (library):
// reason"), each by its path.
const suiteCommand = (expectedMoves, log) => 'nohup bash -c \'( ' + SUITE_RUN + ' ' + SUITE_LIST + ' ' + BASE + ' ' + LOG_DIR + '/suite-compiled ' + GATE_OUT + '/suite-compiled'
  + [].concat.apply([], expectedMoves.map(m => m.match(/\btests\/[A-Za-z0-9_.]+\.fss\b/g) || [])).map(p => ' ' + p).join('')
  + ' ) > ' + log + ' 2>&1; echo EXIT=$? >> ' + log + '\' >/dev/null 2>&1 &'
const declaredText = (expectedMoves) => expectedMoves.length ? expectedMoves.map(m => '     - ' + m).join('\n') : '     (none: no rung of this batch declared a program leaving the list)'

// The gate's atomic_runs, which the gate's step 6 defines and a run of its stages again after a repair
// of tests only (gateSuitesRole) defines the same way.
const ATOMIC_FN = [
'        ATOMIC_OTHER="' + ATOMIC_OTHER + '"        # other_compiler_tests/',
'        ATOMIC_COMPILER="' + ATOMIC_COMPILER + '"  # compiler_tests/',
'        atomic_runs () {                  # atomic_runs <out-file>; appends "# atomic ..." lines, exit 1 if any is not PASS',
'            local O="$1" p d i out rc',
'            case "$O" in /*) ;; *) O="$PWD/$O" ;; esac     # resolve before the cd',
'            cd "$FORTRESS_HOME/ProjectFortress" || return 1',
'            for p in $ATOMIC_COMPILER $ATOMIC_OTHER ; do',
'                case " $ATOMIC_COMPILER " in *" $p "*) d=compiler_tests ;; *) d=other_compiler_tests ;; esac',
'                [ -f "$d/$p.fss" ] || { echo "# atomic $p ABSENT" >> "$O" ; continue ; }',
'                if ! timeout -k 5 300 ../bin/fortress compile "$d/$p.fss" >/dev/null 2>&1 ; then',
'                    echo "# atomic $p COMPILE-FAILED" >> "$O" ; continue',
'                fi',
'                for i in 1 2 3 ; do',
'                    out=$(FORTRESS_THREADS=4 timeout -k 5 120 ../bin/fortress run "$p" 2>&1) ; rc=$?',
'                    if [ "$rc" -eq 124 ] ; then',
'                        out=$(FORTRESS_THREADS=4 timeout -k 5 120 ../bin/fortress run "$p" 2>&1) ; rc=$?',
'                        [ "$rc" -eq 124 ] && { echo "# atomic $p run$i threads=4 TIMEOUT-TWICE" >> "$O" ; continue ; }',
'                    fi',
'                    case "$out" in',
'                      *FAIL*) echo "# atomic $p run$i threads=4 FAIL" >> "$O" ;;',
'                      *PASS*) echo "# atomic $p run$i threads=4 PASS" >> "$O" ;;',
'                      *)      echo "# atomic $p run$i threads=4 NO-PASS rc=$rc" >> "$O" ;;',
'                    esac',
'                done',
'            done',
'            ! grep \'^# atomic \' "$O" | grep -q \'FAIL\\|TIMEOUT-TWICE\\|NO-PASS\\|COMPILE-FAILED\'   # only its own lines: the summary may hold a suite\'s BUILD FAILED',
'        }',
]

function gateRole(expectedMoves, expectedChecker, specData, taken, label) {
  // This gate's start, marked once at its step 1, so that a resumed launch tells its own earlier launch's logs from a
  // gate's before it, whose logs stay in the same folder (gate:after-review and gate2 after the first gate).
  const started = LOG_DIR + '/started-' + String(label || 'gate').replace(/[^A-Za-z0-9-]+/g, '-')
  // The repair's green runs of the two stages on this code, which this gate takes in place of its own (repairRerun).
  const take = (k) => (taken || []).find(t => t.stage === k)
  const takeText = (t) => {
    const D = stageRunDir(t.kind)
    return t.stage === 'checker-count'
      ? 'The checker count stands from the ' + t.kind + '\'s repair\'s run on this code, ' + t.head + ', with nothing beside it, since no stage measures a code state that another stage ran (the coordinator\'s batch.md, "The workflow"): do not run it. Once step 7\'s log has printed EXIT=, check that git rev-parse --short HEAD and ' + t.head + ' name one commit and that ' + D + '/checker-count.txt and ' + D + '/checker-count/ exist; then cp -p ' + D + '/checker-count.txt ' + GATE_OUT + '/checker-count.txt, and rm -rf ' + LOG_DIR + '/checker-count && cp -a ' + D + '/checker-count ' + LOG_DIR + '/checker-count, which keeps its file times, from which the commit stage reads its seconds. Where HEAD differs or a file is missing, run the stage yourself instead, from ' + MAIN + ', once step 7\'s log has printed EXIT=:'
      : 'The distance stage stands from the ' + t.kind + '\'s repair\'s run on this code, ' + t.head + ': check HEAD as step 8 does, and that ' + D + '/distance.txt, ' + D + '/distance/ and ' + D + '/distance-run.txt exist; then cp -p ' + D + '/distance.txt ' + GATE_OUT + '/distance.txt, rm -rf ' + LOG_DIR + '/distance && cp -a ' + D + '/distance ' + LOG_DIR + '/distance, and cp -p ' + D + '/distance-run.txt ' + LOG_DIR + '/distance.txt. Where HEAD differs or a file is missing, start step 2\'s command for the stage now, and wait for it with wait_for ' + LOG_DIR + '/distance.txt.'
  }
  return MAIN_TREE_ROLE + [
'# Your role: the gate',
'',
'Run the full gate once on the tree as it stands, as the skill\'s gate.md gives it, and report what it says. You change no source and commit nothing: the review is committing in this tree beside you, and the commit stage lands your outputs. Logs go to ' + LOG_DIR + '/, which is untracked; your three outputs are ' + GATE_OUT + '/summary.txt, checker-count.txt and distance.txt, written by the functions and scripts below and never by hand. Start every long step detached with nohup and wait for it with wait_for, both as the skill\'s session.md, "Long commands", gives them.',
'',
...resumedStep('Where ' + started + ' exists before your step 1 makes it, a launch of this gate ran before you: its logs and outputs are those newer than that file, and one older is a gate\'s before this one, never yours to take over. Where it does not exist, this is the first launch.', recoverGate()),
'1. mkdir -p ' + LOG_DIR + ' ' + GATE_OUT + ', then mark this gate\'s start, once: [ -e ' + started + ' ] || touch ' + started + '. The disk check of gate.md\'s step 1.',
'2. rm -rf ProjectFortress/TEST-RESULTS, then ant compileAll to ' + LOG_DIR + '/compileAll.txt; BUILD SUCCESSFUL must end it. ' + (take('distance') ? 'The distance stage stands from the ' + take('distance').kind + '\'s repair\'s run on this code (step 9): do not start it here. Where step 9 finds that run missing, it starts the stage by this command:' : 'At once, before step 3, start the distance stage in the background, once per gate run and never a second beside it; it reads only ProjectFortress/build and the library sources, with its own caches and temporary folder, and step 9 reads it:'),
'',
'        nohup bash -c \'( ' + DIST_RUN + ' ' + GATE_OUT + '/distance.txt ' + LOG_DIR + '/distance ) > ' + LOG_DIR + '/distance.txt 2>&1; echo EXIT=$? >> ' + LOG_DIR + '/distance.txt\' >/dev/null 2>&1 &',
'',
'3. If step 2\'s build printed "Caches <tree>/default_repository/caches started again, empty", run the library order (the skill\'s build-and-caches.md) to ' + LOG_DIR + '/library.txt. Then, before anything else compiles into the caches, step 7\'s two copies for the prelude: mkdir -p ' + LOG_DIR + '/suite-compiled/prelude/root, then cp -a default_repository/caches to ' + LOG_DIR + '/suite-compiled/prelude/root/ladder-caches and to ' + LOG_DIR + '/suite-compiled/prelude/root/pristine.',
'4. ant testFast to ' + LOG_DIR + '/testFast.txt, then rm -rf ' + ONELIB_JARS + ' && cp -a ProjectFortress/test-caches/fast-onelibrary ' + ONELIB_JARS + ', then ant testSystem to ' + LOG_DIR + '/testSystem.txt, never both at once. Both run at four threads, pinned in build.xml whatever the shell exports (POSITIONS.md, "The suites run Fortress in parallel."). The copy, about 70 MB and a second, keeps the one library\'s fourteen jars that testFast\'s onelibrary track compiled with this build, since testSystem deletes ProjectFortress/test-caches/ when it starts; the commit stage\'s compiled microGPT check reads them. Name the folder in onelibJars, or why it is missing.' + (specData
  ? ' Then ant testSpecData to ' + LOG_DIR + '/testSpecData.txt: ' + specData + '; every example must pass.'
  : ''),
'5. The summary, with the machine it ran on, and its comparison with the last landed one. Its functions are in ' + GATE_FUNCTIONS + ': source it from ' + MAIN + ', in each call that uses them, since each call starts a new shell, after the call\'s whole setup of the skill\'s build-and-caches.md, its exports and its unset JAVA_TOOL_OPTIONS, not FORTRESS_HOME alone: gate_summary\'s machine lines read that shell\'s java -version and FORTRESS_THREADS, and climb batch 26\'s gate, which set FORTRESS_HOME alone, committed the proxy\'s "Picked up JAVA_TOOL_OPTIONS" line and FORTRESS_THREADS=unset:',
'',
'        source ' + GATE_FUNCTIONS,
'',
'   Then gate_summary ' + LOG_DIR + ' ' + GATE_OUT + '/summary.txt "gate batch ' + BATCH + '", and gate_compare "$(last_landed_summary)" ' + GATE_OUT + '/summary.txt. A COUNT DOWN or SUITE GONE line is red, with the suite named: it almost always means a .test file or a tests= line went missing. A count that went up is the batch\'s new tests. A suite that is new in the summary is not red by itself.',
'6. The four-thread atomic runs of gate.md, their lines appended to the summary:',
'',
...ATOMIC_FN,
'',
'   Run atomic_runs ' + GATE_OUT + '/summary.txt: ' + (3 * (ATOMIC_COMPILER + ' ' + ATOMIC_OTHER).split(' ').length) + ' lines. Any FAIL, NO-PASS, COMPILE-FAILED or TIMEOUT-TWICE is red; a single timeout whose re-run passes is not.',
'7. The interpreter\'s suite on the compiled path (POSITIONS.md, P-103): each program of ' + SUITE_LIST + ' compiled and run under its library, and each program of ProjectFortress/tests/ that this batch added or changed and the list does not hold tried under both libraries, each judged by its own verdict, as the suite\'s harness judges it under walk, and never against an earlier run (' + SUITE_RUN + ', its header). It replaces the ladder regression, its baseline, its comparisons and its microGPT compile, which the skill\'s gate.md may still give: run none of them. Start it detached, after step 6, and wait for it with wait_for, called again until it prints EXIT= (about 8 minutes):',
'',
'        ' + suiteCommand(expectedMoves, LOG_DIR + '/suite-compiled.txt'),
'',
'   Append each line of its log but EXIT= to the summary, each prefixed "# suite-compiled ". A FAIL or MISSING line is red. A LEAVES line, a program that a rung declared leaving the list and that fails, is not; nor are RENAMED (a listed program that the batch renamed, as a promotion does, judged under its new name: one that fails prints LEAVES after it, declared or not, and leaves the list, since a promoted XXX walk test may fail on the compiled path, which has no such fix yet), GONE (a listed file no longer in the tree that no rename maps) and JOINS (a tried program that passes, which joins the list: the commit stage lands ' + GATE_OUT + '/suite-compiled/list.tsv). A tried program that fails is not red and prints no line of its own: list in your result\'s suiteCompiled each row of ' + GATE_OUT + '/suite-compiled/verdicts.tsv whose kind is candidate and whose verdict is FAIL, with its library and reason, which the merged-diff review routes. Declared leaving:',
'',
declaredText(expectedMoves),
'',
'8. The checker count: the compiled checker over the interpreter\'s library, compared with the last landed table. Start it only once step 7\'s log has printed EXIT=, never beside step 7 or another step of yours: FACTS keeps its seconds (F-240), and a timing that the record keeps runs with nothing beside it (the skill\'s records.md, "Timings and citations"); climb batch 36b\'s gate ran it beside step 7, about 140 s against 66 s at the gate before. Read the header of ' + COUNT_RUN + '. ' + (take('checker-count') ? takeText(take('checker-count')) : 'Then run it from ' + MAIN + ':'),
'',
'        ' + COUNT_RUN + ' ' + GATE_OUT + '/checker-count.txt ' + LOG_DIR + '/checker-count',
'',
'   Then, in a call set up as step 5\'s, source ' + GATE_FUNCTIONS + ', which defines checker_compare and last_landed_checker_count, and run checker_compare "$(last_landed_checker_count)" ' + GATE_OUT + '/checker-count.txt "' + ((expectedChecker && expectedChecker.counts && expectedChecker.counts.length) ? expectedChecker.counts.join(', ') : 'none') + '"' + ((expectedChecker && expectedChecker.crashes && expectedChecker.crashes.length) ? ' "' + expectedChecker.crashes[0].replace(/^[^:]*: /, '') + '"' : '') + ' and append its output to the summary, each line prefixed "# checker ". The total is reported and never red (POSITIONS.md, P-39); a crash line no rung declared, SHADOW STALE and NO TOTAL (a library that stops before the checker) are red.',
'9. ' + (take('distance') ? takeText(take('distance')) + ' Then ' : 'The distance stage started at step 2: wait for it with wait_for ' + LOG_DIR + '/distance.txt, called again until it prints its EXIT= line, and never start it again. Then ') + DIST_COMPARE + ' "$(last_landed_distance)" ' + GATE_OUT + '/distance.txt, in a call that sources ' + GATE_FUNCTIONS + ' as step 8\'s does, its output appended to the summary, each line prefixed "# distance ". It is reported and never red, whatever it prints.' + ((taken || []).length ? ' Last, one line, tab-separated: "# stages-taken", ' + taken.map(t => t.stage + ' from the ' + t.kind + '\'s repair at ' + t.head).join(', ') + ', and git rev-parse --short HEAD.' : ''),
'',
'## What green means',
'',
'Zero failures and zero errors in every suite of testFast and testSystem' + (specData ? ' and testSpecData' : '') + ', BUILD SUCCESSFUL on each build and suite, no COUNT DOWN and no SUITE GONE line, every atomic run PASS, no FAIL and no MISSING line from step 7, and from the checker count an unchanged crash line, unless a rung declared it, and no stale shadow. Anything else is red. Return the structured result; if red, name every failing test and copy the first failure\'s output lines into it.',
'',
  ].join('\n')
}

const GATE_SCHEMA = {
  type: 'object',
  properties: {
    green: { type: 'boolean' },
    compileAll: { type: 'string', description: 'BUILD SUCCESSFUL or the first error' },
    testFast: { type: 'string', description: 'suites, tests, failures, errors' },
    testSystem: { type: 'string', description: 'shards, tests, failures, errors' },
    testSpecData: { type: 'string', description: 'tests, failures, errors, or not run' },
    onelibJars: { type: 'string', description: 'the folder step 4 copied the one library\'s jars to, ' + ONELIB_JARS + ', or why it is missing' },
    countsDown: { type: 'array', items: { type: 'string' }, description: 'every COUNT DOWN or SUITE GONE line, with the suite named; empty if none' },
    atomicFourThread: { type: 'string', description: 'how many of the ' + (3 * (ATOMIC_COMPILER + ' ' + ATOMIC_OTHER).split(' ').length) + ' runs PASS, and every line that is not PASS' },
    suiteCompiled: { type: 'string', description: 'step 7: its LISTED and CANDIDATES lines, every FAIL, MISSING, LEAVES, RENAMED, GONE and JOINS line, and every candidate row of verdicts.tsv that failed, with its library and reason' },
    checkerCount: { type: 'string', description: 'the total, the last landed total, the crash line, every verdict line, the rows that moved' },
    distance: { type: 'string', description: 'the table\'s #total, the verdict line of compare.sh with the last landed total, the kinds and classes that moved, the crashes that went or came, #seconds and #shadow; or why the run produced no table' },
    failing: { type: 'array', items: { type: 'string' }, description: 'failing test names with the key output line each' },
    stopped: { type: 'boolean', description: 'true if the gate could not be run (disk, a build failure before the tests)' },
    summary: { type: 'string' },
  },
  required: ['green', 'failing', 'stopped', 'summary'],
}

// After a repair on the merged tree, the gate runs again only for a path it reads (POSITIONS.md,
// "A tests-only repair does not rerun the gate." and "Nothing is built or run twice on the same
// code."): the whole gate for a path under ProjectFortress/ that is not a test file, under Library/,
// or build.xml; only the stages that read a test file, for one that no passing run of the repair
// exercised (stagesReading, gateSuitesRole). Every other path, the specification's text and the
// skill's among them, leaves the first gate's tables standing, recorded beside its summary.
const TEST_FILE = /^ProjectFortress\/(tests|[A-Za-z_]+_tests)\/[^/]+\.(fss|fsi|test)$/
const repoPath = (p) => p.trim().replace(/^\.\//, '')
const codePathsOf = (paths) => strings(paths).map(repoPath).filter(p => !p.startsWith('explorations/') && !p.startsWith('.claude/') && !TEST_FILE.test(p))
const testPathsOf = (paths) => strings(paths).map(repoPath).filter(p => TEST_FILE.test(p))
const GATE_READS = 'ProjectFortress/, Library/ or build.xml'
const gateReads = (p) => /^(ProjectFortress|Library)\//.test(p) || p === 'build.xml'
const gateCodeOf = (paths) => codePathsOf(paths).filter(gateReads)
const ungatedOf = (paths) => codePathsOf(paths).filter(p => !gateReads(p))
// The gate's stages that read a test file (the skill's gate.md, "The steps"; tests-running.md, "The two
// suites"): testSystem reads ProjectFortress/tests/, testFast the other test folders, and the atomic
// runs their programs by name. Step 7 reads the programs of ProjectFortress/tests/ too, so it runs
// again wherever testSystem does (gateSuitesRole, step 4).
const ATOMIC_PROGRAMS = ATOMIC_COMPILER.split(' ').map(p => 'ProjectFortress/compiler_tests/' + p + '.fss')
  .concat(ATOMIC_OTHER.split(' ').map(p => 'ProjectFortress/other_compiler_tests/' + p + '.fss'))
const stagesReading = (tests) => ({
  suites: ['testFast', 'testSystem'].filter(s => tests.some(p => (s === 'testSystem') === p.startsWith('ProjectFortress/tests/'))),
  atomic: tests.some(p => ATOMIC_PROGRAMS.includes(p)) })
const testNameOf = (p) => p.replace(/^.*\//, '').replace(/\.[^.]*$/, '')
const namesTest = (line, p) => new RegExp('(^|[^A-Za-z0-9_])' + testNameOf(p).replace(/[^A-Za-z0-9_]/g, '\\$&') + '([^A-Za-z0-9_]|$)').test(line)

// The gate's measuring stages whose tools live under explorations/, by step. A repair that changes the tools of one
// and no path the gate reads makes the gate's run of that stage stale and no other's, so that stage alone runs again,
// or the gate takes the repair's own green run of it (repairRerun, gateSuitesRole): climb batch 38's gate repair
// changed only the two stages' tools and ran both, and the whole gate ran again on the code the gate before had run,
// 54 minutes and 142K (reviews/batch-38-review.md, process finding 3). line reads a red line of the gate as the stage's.
const STAGES = {
  'suite-compiled': { name: 'step 7, the interpreter\'s suite on the compiled path', tools: [TOOLS + '/suite-compiled/', 'explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh', 'explorations/experiment/env.sh'],
    line: /^# suite-compiled |\bsuite-compiled\b|\bstep 7\b/i },
  'checker-count': { name: 'the checker count', tools: [TOOLS + '/checker-count/'],
    line: /^# checker |\bchecker[ -]count\b|\bcount stage\b|\bstep 8\b|\bSHADOW STALE\b|\bCRASH CHANGED\b|\bNO TOTAL\b/i },
  distance: { name: 'the distance stage', tools: [TOOLS + '/distance/'], line: /^# distance |\bdistance stage\b|\bstep 9\b/i },
}
const MEASURED = ['checker-count', 'distance']   // the two stages a repair runs itself, whose green runs a gate takes
const toolOf = (k, p) => STAGES[k].tools.some(t => t.endsWith('/') ? p.startsWith(t) : p === t)
const stageToolsOf = (paths) => Object.keys(STAGES).filter(k => strings(paths).map(repoPath).some(p => toolOf(k, p)))
const stageToolPaths = (paths) => strings(paths).map(repoPath).filter(p => Object.keys(STAGES).some(k => toolOf(k, p)))

// The files the two stages hold in another form (judge-gate.2 of climb batch 38; reviews/batch-38-review.md, process
// finding 2). The count stage runs an instrumented copy of each STAGE_COPIED file, from tools/checker-count/shadow-src/,
// ahead of the build and checks the tracked file's checksum (its run.sh, STOCK_SHA), so a change of the file turns its
// table SHADOW STALE, red, until the copy and the checksum are refreshed. The distance stage makes its shadows from each
// STAGE_ANCHORED file by text edits that must each match once (tools/distance/shadow-patch.py and add-patch.py, and its
// run.sh's reading of Shell.java), so a change of an anchored line stops it with no table. A repair that changes one
// runs both stages, or is sent back to (stagesAfterRepair). workflow-scenarios.js checks both lists against the tools.
const FORTRESS_SRC = 'ProjectFortress/src/com/sun/fortress/'
const STAGE_COPIED = ['compiler/StaticChecker.java'].map(p => FORTRESS_SRC + p)
const STAGE_ANCHORED = ['Shell.java', 'compiler/StaticChecker.java', 'compiler/Desugarer.java', 'compiler/codegen/CodeGen.java',
  'compiler/phases/CodeGenerationPhase.java', 'compiler/phases/DesugarPhase.java', 'compiler/phases/TypeCheckPhase.java', 'nodes_util/NodeComparator.java'].map(p => FORTRESS_SRC + p)
const stageSourcesOf = (paths) => strings(paths).map(repoPath).filter((p, i, a) => (STAGE_COPIED.includes(p) || STAGE_ANCHORED.includes(p)) && a.indexOf(p) === i)

// A repair's runs of the two stages, in its own folder (stageRunDir), and the ones a gate takes in place of its own:
// green, and on the repair's last commit, each tagged with the repair's kind.
const stageRunDir = (kind) => 'tmp/repair-' + kind
const sameHead = (a, b) => isHash(a) && isHash(b) && (a.trim().startsWith(b.trim()) || b.trim().startsWith(a.trim()))
const greenRunsOf = (repair, kind) => (repair && Array.isArray(repair.stageRuns) ? repair.stageRuns : [])
  .filter(r => r && MEASURED.includes(r.stage) && r.verdict === 'green' && sameHead(r.head, repair.headAfter))
  .map(r => ({ kind, stage: r.stage, head: r.head.trim() }))
  .filter((r, i, a) => a.findIndex(x => x.stage === r.stage) === i)
const checkerDeclared = (ec) => ' "' + ((ec && ec.counts && ec.counts.length) ? ec.counts.join(', ') : 'none') + '"' + ((ec && ec.crashes && ec.crashes.length) ? ' "' + ec.crashes[0].replace(/^[^:]*: /, '') + '"' : '')
const STAGE_RUNS = { type: 'array', description: 'each run of the checker count or the distance stage you made on the merged tree, into ' + stageRunDir('<kind>') + '/; empty if none',
  items: { type: 'object', properties: {
    stage: { type: 'string', enum: MEASURED },
    head: { type: 'string', description: 'git rev-parse --short HEAD when the run started' },
    verdict: { type: 'string', enum: ['green', 'red'], description: 'green when checker_compare exits 0 (the count), or when the table has a #total row and its #shadow row says every shadow edit matched (the distance); else red' },
    compare: { type: 'string', description: 'the lines checker_compare or compare.sh printed' },
  }, required: ['stage', 'head', 'verdict', 'compare'] } }

// The two stages' commands for a repair, into its own folder.
function stageRunLines(kind) {
  const D = stageRunDir(kind)
  return [
'        nohup bash -c \'( ' + DIST_RUN + ' ' + D + '/distance.txt ' + D + '/distance ) > ' + D + '/distance-run.txt 2>&1; echo EXIT=$? >> ' + D + '/distance-run.txt\' >/dev/null 2>&1 &',
'        nohup bash -c \'( ' + COUNT_RUN + ' ' + D + '/checker-count.txt ' + D + '/checker-count ) > ' + D + '/count-run.txt 2>&1; echo EXIT=$? >> ' + D + '/count-run.txt\' >/dev/null 2>&1 &',
  ]
}

// The repair's brief on the two stages (judge-gate.2 of climb batch 38).
function stagesRepairStep(kind) {
  const D = stageRunDir(kind)
  return [
'',
'## The checker count and the distance',
'',
'The gate\'s two stages read every path outside ' + STAGE_BLIND_TEXT + ': the checker\'s Java and Scala, the code the build generates, the library (FACTS.md, F-111). Two of their tools hold files of the tree in another form. The count stage runs an instrumented copy of ' + STAGE_COPIED.join(', ') + ' from ' + TOOLS + '/checker-count/shadow-src/ ahead of the build and checks the tracked file\'s checksum (' + COUNT_RUN + ', STOCK_SHA): a change of that file turns its table SHADOW STALE, red, until the copy, its instrumentation hunks put back, and the checksum are refreshed (python3 ' + TOOLS + '/checker-count/test_run.py checks run.sh). The distance stage makes its shadows from ' + STAGE_ANCHORED.join(', ') + ' by text edits that must each match once (' + TOOLS + '/distance/shadow-patch.py and add-patch.py; its run.sh reads the line of Shell.java that opens useCompilerLibraries): a change of an anchored line stops it with no table until the anchor is refreshed, which python3 ' + TOOLS + '/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress ' + D + '/shadow-src && python3 ' + TOOLS + '/distance/add-patch.py ' + D + '/shadow-src checks without a run. Climb batch 38\'s review repair changed StaticChecker.java and ran neither stage, and the gate after it was red on the stale copy: a second ruling, repair and gate, 0.53M and 71 minutes (reviews/batch-38-review.md, process finding 2).',
'',
'Where your commit changes one of those files, refresh in the same commit the copy, the checksum or the anchors it made stale, and run both stages once on the merged tree after your last commit, your build current; where it changes another path the stages read and the judge\'s instructions name the stages, run both the same way; where it changes the stages\' own tools (' + MEASURED.map(k => STAGES[k].tools.join(', ')).join(', ') + ') and no path the gate reads, run the stage whose tools you changed. From ' + MAIN + ', mkdir -p ' + D + ', then the distance stage first and the count stage after it, with nothing beside it, each detached and waited for with wait_for (the skill\'s session.md, "Long commands"):',
'',
...stageRunLines(kind),
'',
'Then, in a call set up whole as build-and-caches.md gives it, that sources ' + GATE_FUNCTIONS + ': checker_compare "$(last_landed_checker_count)" ' + D + '/checker-count.txt' + checkerDeclared(expectedChecker) + '; and ' + DIST_COMPARE + ' "$(last_landed_distance)" ' + D + '/distance.txt. Return each run in stageRuns: the stage (checker-count or distance), the short hash HEAD was at when it started, its verdict, and the compare\'s lines. A red run you fix, where the judge\'s instructions reach it, and run again. The gate after you takes a green run on the code it measures, by copying it from ' + D + '/, and does not run that stage again: no stage measures a code state that another stage ran (the coordinator\'s batch.md, "The workflow"). The script checks your pathsChanged against the copied and anchored files above: where one is among them and stageRuns lacks a green run of either stage on your last commit, it sends you back to run them.',
'',
  ]
}

// The repair sent back to run the two stages: its commit changed a file they copy or anchor, and it returned no
// green run of one of them on its last commit (stagesAfterRepair).
function stagesAgainRole(kind, repair, sources, missing) {
  return MAIN_TREE_ROLE + [
'# Your role: the repair on the merged tree (' + kind + '), its two stages',
'',
'The repair on the merged tree (' + kind + ') landed its commit, ' + (isHash(repair.headAfter) ? repair.headAfter.trim() : 'at HEAD') + ', which changes ' + sources.join(', ') + ': files that the gate\'s two stages copy or anchor. It returned no green run of ' + missing.map(k => STAGES[k].name).join(' and ') + ' on its last commit. You take that step and no other: change no path outside ' + TOOLS + '/checker-count/, ' + TOOLS + '/distance/ and ' + BATCH_DIR + '/REPAIR-' + kind + '.md, and run nothing but the checks and the stages below. Its report is ' + BATCH_DIR + '/REPAIR-' + kind + '.md, and its ruling ' + BATCH_DIR + '/JUDGE-' + kind + '.md.',
'',
...resumedStep(RESUMED_ANY, recoverStagesAgain(kind, repair)).slice(0, -1),
...stagesRepairStep(kind),
'Where you refresh a copy, a checksum or an anchor, commit it, one commit, with the skill\'s footer, its message saying that no file of the original tree changes, and run both stages after it; where you change nothing, run only ' + missing.map(k => STAGES[k].name).join(' and ') + '. Add to ' + BATCH_DIR + '/REPAIR-' + kind + '.md a section "The stages", with each compare\'s lines, in that commit or in one of its own. Do not push. Return headBefore and headAfter (the same where you committed nothing), pathsChanged (git diff --name-only <headBefore> <headAfter>), and stageRuns.',
'',
  ].join('\n')
}

const STAGES_AGAIN_SCHEMA = {
  type: 'object',
  properties: {
    headBefore: { type: 'string', description: 'the hash HEAD was at before your first commit' },
    headAfter: { type: 'string', description: 'the hash HEAD is at after your last commit' },
    pathsChanged: { type: 'array', items: { type: 'string' }, description: 'every path git diff --name-only <headBefore> <headAfter> prints' },
    stageRuns: STAGE_RUNS,
    summary: { type: 'string' },
  },
  required: ['headBefore', 'headAfter', 'pathsChanged', 'stageRuns', 'summary'],
}

// After a repair on the merged tree that changed a file the two stages copy or anchor and returned no green run of
// each on its last commit, the script sends it back to run them (judge-gate.2 of climb batch 38), and merges what it
// returns into the repair's result: its later head, its paths and its runs.
async function stagesAfterRepair(kind, rr, phase) {
  if (!rr || rr.stopped || rr.landed === false) return rr
  const sources = stageSourcesOf(rr.pathsChanged)
  if (!sources.length) return rr
  const missing = MEASURED.filter(s => !greenRunsOf(rr, kind).some(r => r.stage === s))
  if (!missing.length) return rr
  log('The ' + kind + '\'s repair changed ' + sources.join(', ') + ', which the gate\'s two stages copy or anchor, and returned no green run of ' + missing.map(k => STAGES[k].name).join(' and ') + ' on its last commit: it is sent back to run them (judge-gate.2 of climb batch 38)')
  const more = await callAgent(head('repair on the merged tree') + stagesAgainRole(kind, rr, sources, missing), { label: 'repair:' + kind + ':stages', phase, schema: STAGES_AGAIN_SCHEMA, model: OPUS }, recoverStagesAgain(kind, rr))
  if (!more) {
    log('The ' + kind + '\'s repair, sent back for its stages, returned nothing: the gate after it runs both stages itself')
    return rr
  }
  const merged = Object.assign({}, rr, {
    headAfter: isHash(more.headAfter) ? more.headAfter.trim() : rr.headAfter,
    pathsChanged: strings(rr.pathsChanged).concat(strings(more.pathsChanged)),
    stageRuns: (Array.isArray(rr.stageRuns) ? rr.stageRuns : []).concat(Array.isArray(more.stageRuns) ? more.stageRuns : []),
    stagesAgain: more,
  })
  const still = MEASURED.filter(s => !greenRunsOf(merged, kind).some(r => r.stage === s))
  if (still.length) log('The ' + kind + '\'s repair still has no green run of ' + still.map(k => STAGES[k].name).join(' and ') + ' on its last commit: the gate after it runs ' + (still.length > 1 ? 'them' : 'it') + ' itself')
  return merged
}

// What a partial gate (rerun 'suites') runs again and takes, for the log and the commit stage.
const partText = (again) => (again.suites || []).concat(again.atomic ? ['the atomic runs'] : [], (again.stages || []).filter(k => !(again.taken || []).some(t => t.stage === k)).map(k => STAGES[k].name),
  (again.taken || []).map(t => STAGES[t.stage].name + ' taken from the ' + t.kind + '\'s repair')).join(', ')
const partLabel = (again) => (again.suites || []).length || again.atomic ? 'suites' : 'stages'

function repairTestsStep(kind, failing) {
  return [
'',
'## Your tests, and whether the gate runs again',
'',
'Record the hash HEAD is at before your first commit and after your last, return both, and in pathsChanged every path git diff --name-only <before> <after> prints. The script decides from it whether the gate runs again after you: a path the gate reads that is not a test file (under ProjectFortress/ or Library/, or build.xml) reruns the whole gate; the specification\'s text and other prose do not, and the first gate\'s tables stand beside a record of those paths; test files do not, when your runs below pass them, and where they do not, only the gate\'s stages that read those files run again, the first gate\'s other stages standing.',
'',
'Every test file you add or change you run in the harness on the merged tree, placed where the gate reads it, all the files of one corpus together in one JVM, as the gate\'s tracks run them (the skill\'s tests-running.md: ONE_JVM=1 junit.sh for the .test files of each compiled corpus, harness-one.sh once for the interpreter tests), each run captured under ' + LOG_DIR + '/repair-' + kind + '-tests/, not committed. In testRuns return one entry per file: the file, the test paths its lines exercise, the summary row it adds to (fast-compiler/CompilerJUTest, fast-library/LibraryJUTest, or system), the JUnit cases it adds, its verdict (pass only when its run printed OK), and the capture. A test path you changed that no run exercises, a file you deleted among them, or a run that did not pass, reruns the gate\'s stages that read it.',
...(kind === 'gate' ? [
'',
'The gate was red on these lines:',
'',
JSON.stringify(strings(failing), null, 2),
'',
'In failingAnswered return one entry per line, in order: the line, and the testRuns file whose passing run now answers it, or empty where none does. The gate does not run again only when every line is answered and your commit changed no path that reruns it. A line no passing run answers that names a test file you changed, as one you withdrew, reruns the gate\'s stages that read that file; any other such line reruns the whole gate.',
] : strings(failing).length ? [
'',
'The gate that ran beside the review was red on these lines:',
'',
JSON.stringify(strings(failing), null, 2),
'',
'Your ruling is the review\'s: take on no line it does not touch. Where your ruling\'s edit is to the test a line names and your run passes it, that run answers the line. In failingAnswered return one entry per line, in order, with the answering file or empty. When every line is answered and your commit changed no path that reruns the gate, no gate judge and no gate repair run after you.',
] : []),
'',
  ]
}

// The points that hold the push and that this repair can settle (holdState), each by its id: the
// repair says of each whether it settled it, with the evidence, and pushHeldBy decides from that.
function holdsStep(holding, kind) {
  if (!holding.length) return []
  return [
'',
'## The points that hold the push',
'',
'These points to report hold the push: each is a step taken against a decision on record that a later commit can take back. One is settled when the tree after your commit no longer acts against the decision it names, as that decision\'s own check, run on the repaired tree, shows: for a team demo that stopped, the demos run again on it and every one reaching its end. For each, return in holdsSettled its id, settled, and evidence: the command you ran on the repaired tree and two to five lines it printed. Where your ruling\'s instructions do not reach a point, run no check for it, and return it settled false with the reason. The script lifts the hold of a point only when your repair lands and you return it settled with its evidence; every other point holds the push for the curator. Name in ' + BATCH_DIR + '/REPAIR-' + kind + '.md each point you settled, with the same lines.',
'',
JSON.stringify(holding.map(h => ({ id: h.id, from: h.from, point: h.s.point, evidence: h.s.evidence })), null, 2),
'',
  ]
}

function mergedRepairRole(decision, kind, failing, holding) {
  return MAIN_TREE_ROLE + [
'# Your role: repair on the merged tree (' + kind + ')',
'',
...resumedStep(RESUMED_ANY, recoverMergedRepair(kind)),
...sliceStep(RUNGS, 'the main tree (' + MAIN + ')', 'First, for the rungs the ruling\'s instructions name and no other (by letter, slug or a path a rung\'s commit changed),'),
'   Run none where the instructions name no rung.',
'',
'The judge has ruled on the merged tree; you carry out the ruling. Its decision:',
'',
JSON.stringify(decision, null, 2),
'',
(strings(decision && decision.forCurator).length
  ? 'The judge marked these for the curator. ' + PLAN_RULE_SETTLED + ' The entries go in your commit, and curatorItems lists each by its id.\n\n' + JSON.stringify(numbered('judge-' + kind, decision.forCurator), null, 2) + '\n\n'
  : '') + 'Its full ruling is ' + BATCH_DIR + '/JUDGE-' + kind + '.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in ' + BATCH_DIR + '/REPAIR-' + kind + '.md with the file:line that settles it. Every edit of code starts from its goal, its test first where a program can observe the goal, as the skill\'s tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.',
'',
'When you build the specification to check its text (the skill\'s specification.md, "Building it"), build it once, on the text after your last edit under Specification/, and before you remove the build\'s files copy Specification/fortress/fortress.pdf to ' + repairPdf(kind) + ' (mkdir -p its folder), as the gather keeps its own build: the commit stage takes that copy in place of a build of its own when no commit after yours changes Specification/.',
...repairTestsStep(kind, failing),
...stagesRepairStep(kind),
...rowsOwedStep(kind),
...holdsStep(holding || [], kind),
  ].join('\n')
}

// The ledger rows a repair on the merged tree fixed. ledger.py close takes a commit already in HEAD, and the
// repair makes one commit, so it cannot close them; it returns them, and the commit stage closes each after
// it (closesOwedOf, commitRole's step 1b). Climb batch 38's review repair left R-1285 open, written "to close
// after this commit", as climb batch 35's gate repair left R-1100 (reviews/batch-38-review.md, finding 2 and
// process finding 5).
function rowsOwedStep(kind) {
  return [
'',
'## The rows your commit fixes',
'',
'A ledger row your commit fixes you cannot close in that commit, since ' + LEDGER + ' close takes a commit already in HEAD: leave its status, return it in rowsOwed, the row\'s number and the test that checks the fix as close\'s --test takes it, and list it in ' + BATCH_DIR + '/REPAIR-' + kind + '.md under "Rows owed". The commit stage runs each close after your commit, with your last commit\'s hash. Climb batch 38\'s review repair wrote R-1285 "to close after this commit" in its report alone, and no stage closed it.',
'',
  ]
}


const MERGED_REPAIR_SCHEMA = Object.assign({}, RUNG_SCHEMA, {
  properties: Object.assign({}, RUNG_SCHEMA.properties, {
    curatorItems: CURATOR_ROUTED,
    headBefore: { type: 'string', description: 'the hash HEAD was at before your first commit' },
    headAfter: { type: 'string', description: 'the hash HEAD is at after your last commit' },
    pathsChanged: { type: 'array', items: { type: 'string' }, description: 'every path git diff --name-only <headBefore> <headAfter> prints' },
    testRuns: { type: 'array', description: 'one entry per test file added or changed outside explorations/, run on the merged tree with the other files of its corpus; empty if none',
      items: { type: 'object', properties: {
        file: { type: 'string' },
        paths: { type: 'array', items: { type: 'string' } },
        suite: { type: 'string', description: 'fast-compiler/CompilerJUTest, fast-library/LibraryJUTest, or system' },
        cases: { type: 'integer' },
        verdict: { type: 'string', enum: ['pass', 'fail'] },
        capture: { type: 'string' },
      }, required: ['file', 'paths', 'suite', 'cases', 'verdict', 'capture'] } },
    failingAnswered: { type: 'array', description: 'one entry per line of the gate\'s failing list when it is in your role; otherwise empty',
      items: { type: 'object', properties: { failing: { type: 'string' }, file: { type: 'string' } }, required: ['failing', 'file'] } },
    stageRuns: STAGE_RUNS,
    rowsOwed: { type: 'array', description: 'each ledger row your commit fixes, which the commit stage closes after it; empty if none',
      items: { type: 'object', properties: {
        row: { type: 'integer', description: 'the row\'s number' },
        test: { type: 'string', description: 'the test that checks the fix, as ledger.py close --test takes it' },
      }, required: ['row', 'test'] } },
    holdsSettled: { type: 'array', description: 'one entry per point of your brief\'s "The points that hold the push"; empty when it lists none',
      items: { type: 'object', properties: {
        id: { type: 'string', description: 'the point\'s id, as hold.1' },
        settled: { type: 'boolean', description: 'true only when the repaired tree no longer acts against the decision the point names, as the evidence shows' },
        evidence: { type: 'string', description: 'the command run on the repaired tree and two to five lines it printed; for a point not settled, why' },
      }, required: ['id', 'settled', 'evidence'] } },
  }),
  required: ['slug', 'landed', 'stopped', 'filesChanged', 'pointsReached', 'summary', 'headBefore', 'headAfter', 'pathsChanged', 'testRuns', 'stageRuns', 'rowsOwed', 'holdsSettled'],
})

// Whether the gate runs again after a repair on the merged tree (repairRerun), and how much of it.
// The whole gate (rerun true) when the repair did not say what it changed, or when it, or the
// review's corrections before it, changed a path the gate reads that is not a test file; and, after
// the gate's repair, when the gate named no failing line, or when a line it failed on is answered
// by no passing run and names neither a test file the repair changed nor a stage whose tools it
// changed. A whole gate takes the repair's green runs of the two stages on its last commit (taken),
// and runs those stages only where it has none. Only some stages (rerun 'suites', gateSuitesRole)
// when the change is of test files, of the stages' own tools and of paths no stage reads: the stages
// that read the changed test files (stagesReading's suites and atomic) where a test path they changed
// is exercised by no passing run, one deleted among them, a run did not pass, the gate's own counts
// fell, or a line it failed on that no passing run answers names a changed test file; and each stage
// whose tools it changed (stages), its run taken from the repair where the repair returned a green one
// (taken). In climb batch 31 the gate's repair withdrew one test of compiler_tests/, and the second
// gate ran every stage again, 20 minutes and 114K, where only testFast reads that folder
// (reviews/batch-31-review.md, section 6); in climb batch 38 the gate's repair changed only the two
// stages' tools and ran both, and the second gate ran every stage again, 54 minutes and 142K
// (reviews/batch-38-review.md, process finding 3).
function repairRerun(repair, reviewPaths, redGate, kind) {
  if (!repair) return { rerun: true, why: 'the repair returned nothing', taken: [] }
  if (!Array.isArray(repair.pathsChanged)) return { rerun: true, why: 'the repair did not list the paths it changed', taken: [] }
  const changed = strings(repair.pathsChanged).concat(strings(reviewPaths))
  const code = gateCodeOf(changed)
  const taken = greenRunsOf(repair, kind)
  if (code.length) return { rerun: true, why: 'changed a path the gate reads (' + GATE_READS + '), not a test file: ' + code.join(', '), taken }
  const tests = testPathsOf(changed)
  const tools = stageToolsOf(changed)
  const again = []   // the reasons for running the stages that read the changed test files again
  const runs = Array.isArray(repair.testRuns) ? repair.testRuns.filter(t => t && typeof t === 'object') : []
  const passing = runs.filter(t => t.verdict === 'pass')
  if (passing.length < runs.length) again.push('a test run of the repair did not pass: ' + runs.filter(t => t.verdict !== 'pass').map(t => t.file).join(', '))
  const exercised = new Set([].concat.apply([], passing.map(t => testPathsOf([t.file].concat(strings(t.paths))))))
  const unrun = tests.filter(p => !exercised.has(p))
  if (unrun.length) again.push('test path(s) no passing run of the repair exercises: ' + unrun.join(', '))
  const lines = redGate ? strings(redGate.failing) : []
  if (redGate) {
    if (strings(redGate.countsDown).length) again.push('the gate\'s own counts fell or a suite went: ' + strings(redGate.countsDown).join('; '))
    if (!lines.length) return { rerun: true, why: 'the gate was red and named no failing line for the repair to answer', taken }
    const answers = Array.isArray(repair.failingAnswered) ? repair.failingAnswered : []
    const passed = new Set(passing.map(t => repoPath(String(t.file))))
    const open = lines.filter(l => !answers.some(a => a && String(a.failing).trim() === l.trim() && typeof a.file === 'string' && passed.has(repoPath(a.file))))
    const ofTools = (l) => tools.some(k => STAGES[k].line.test(l))
    const loose = open.filter(l => !tests.some(p => namesTest(l, p)) && !ofTools(l))
    if (loose.length) return { rerun: true, why: 'gate line(s) no passing run of the repair answers' + (tests.length ? ' and that name no test file it changed' : '') + (tools.length ? ', nor a stage whose tools it changed' : '') + ': ' + loose.join('; '), taken }
    const onTests = open.filter(l => tests.some(p => namesTest(l, p)))
    if (onTests.length) again.push('gate line(s) no passing run of the repair answers, each naming a test file it changed: ' + onTests.join('; '))
  }
  if (again.length && !tests.length) return { rerun: true, why: again.join('; '), taken }
  if (again.length || tools.length) {
    const why = again.concat(tools.length ? ['the tools of ' + tools.map(k => STAGES[k].name).join(' and ') + ' changed (' + stageToolPaths(changed).join(', ') + '), so the gate\'s run' + (tools.length > 1 ? 's' : '') + ' of ' + (tools.length > 1 ? 'those stages are' : 'that stage is') + ' stale, and no other'] : []).join('; ')
    return Object.assign({ rerun: 'suites', why, tests: again.length ? tests : [], stages: tools, taken: taken.filter(t => tools.includes(t.stage)) },
      again.length ? stagesReading(tests) : { suites: [], atomic: false })
  }
  const ungated = ungatedOf(changed)
  const kinds = [testPathsOf(changed).length ? 'test files' : '', ungated.length ? 'paths no gate stage reads (' + ungated.join(', ') + ')' : ''].filter(Boolean)
  return { rerun: false, runs: passing, answered: lines.length ? repair.failingAnswered : [], ungated, why: (kinds.length ? kinds.join(', ') + ' and ' : '') + 'records only' }
}

// The gate's stages that read the test files a repair changed, run again on the tree as it stands
// (repairRerun's rerun 'suites'). The gate before's other stages stand, since no path they read
// changed (the skill's gate.md, "When to run it"). Its summary is the gate's own form: gate_summary
// over TEST-RESULTS, which keeps the gate before's results of the suites not run, then the other
// stages' lines, its own or the gate before's, kept in a folder of their own before anything runs.
const keptBefore = (kind) => LOG_DIR + '/before-suites-' + kind
function gateSuitesRole(again, kind, expectedMoves) {
  const KEEP = keptBefore(kind)
  const suites = again.suites || []
  const stages = again.stages || []
  const taken = (again.taken || []).filter(t => stages.includes(t.stage))
  const takes = (k) => taken.some(t => t.stage === k)
  const runs = (k) => stages.includes(k) && !takes(k)
  // step 7 runs the programs of ProjectFortress/tests/, as testSystem does, and runs again where its tools changed
  const sc = suites.indexOf('testSystem') >= 0 || stages.includes('suite-compiled')
  const count = stages.includes('checker-count'), dist = stages.includes('distance')
  const stand = ['its build and the library order'].concat(['testFast', 'testSystem'].filter(s => suites.indexOf(s) < 0),
    ['testSpecData where it ran'], again.atomic ? [] : ['the atomic runs'], sc ? [] : ['step 7, the interpreter\'s suite on the compiled path'],
    count ? [] : ['the checker count'], dist ? [] : ['the distance stage'])
  const ranAgain = suites.concat(again.atomic ? ['the atomic runs'] : [], sc ? ['step 7, the interpreter\'s suite on the compiled path'] : [],
    MEASURED.filter(runs).map(k => STAGES[k].name))
  const tookText = taken.map(t => STAGES[t.stage].name + ' from the ' + t.kind + '\'s repair\'s run on ' + t.head)
  const countAgain = 'rm -rf ' + LOG_DIR + '/checker-count && ' + COUNT_RUN + ' ' + GATE_OUT + '/checker-count.txt ' + LOG_DIR + '/checker-count'
  const distAgain = 'nohup bash -c \'( rm -rf ' + LOG_DIR + '/distance && ' + DIST_RUN + ' ' + GATE_OUT + '/distance.txt ' + LOG_DIR + '/distance ) > ' + LOG_DIR + '/distance.txt 2>&1; echo EXIT=$? >> ' + LOG_DIR + '/distance.txt\' >/dev/null 2>&1 &'
  const takeLines = (t, n) => {
    const D = stageRunDir(t.kind)
    return t.stage === 'checker-count'
      ? n + '. The checker count stands from the ' + t.kind + '\'s repair\'s run on this code, ' + t.head + ': do not run it. Once every step above has ended, check that git rev-parse --short HEAD and ' + t.head + ' name one commit and that ' + D + '/checker-count.txt and ' + D + '/checker-count/ exist; then cp -p ' + D + '/checker-count.txt ' + GATE_OUT + '/checker-count.txt, and rm -rf ' + LOG_DIR + '/checker-count && cp -a ' + D + '/checker-count ' + LOG_DIR + '/checker-count, which keeps its file times, from which the commit stage reads its seconds. Where HEAD differs or a file is missing, run the stage yourself, with nothing beside it: ' + countAgain
      : n + '. The distance stage stands from the ' + t.kind + '\'s repair\'s run on this code, ' + t.head + ': do not run it. Once every step above has ended, check HEAD as for the checker count, and that ' + D + '/distance.txt, ' + D + '/distance/ and ' + D + '/distance-run.txt exist; then cp -p ' + D + '/distance.txt ' + GATE_OUT + '/distance.txt, rm -rf ' + LOG_DIR + '/distance && cp -a ' + D + '/distance ' + LOG_DIR + '/distance, and cp -p ' + D + '/distance-run.txt ' + LOG_DIR + '/distance.txt. Where HEAD differs or a file is missing, run the stage yourself, with nothing beside it, detached and waited for with wait_for: ' + distAgain
  }
  return MAIN_TREE_ROLE + [
'# Your role: the gate, again for ' + (suites.length || again.atomic ? 'the test files' + (stages.length ? ' and the stages\' tools' : '') : 'the stages\' tools') + ' a repair changed',
'',
'The gate ran on the merged tree. Then the repair on the merged tree (' + kind + ') changed no path the gate reads (' + GATE_READS + ') but ' + [again.tests && again.tests.length ? 'test files that its own runs do not answer for' : '', stages.length ? 'the stages\' own tools' : ''].filter(Boolean).join(' and ') + ': ' + again.why + '.' + (again.tests && again.tests.length ? ' The test files it changed:' : ''),
'',
...(again.tests && again.tests.length ? [JSON.stringify(again.tests, null, 2), ''] : []),
'A gate\'s results stay valid until the tree changes under ProjectFortress/ or Library/, or in build.xml, outside the test files (the skill\'s gate.md, "When to run it"), and a stage\'s run until its own tools change. So ' + (ranAgain.length ? 'you run again, on the tree as it stands, only ' + ranAgain.join(', ') : 'you run no stage again') + (taken.length ? '; you take, in place of a run of your own, ' + tookText.join(', ') + ', since no stage measures a code state that another stage ran (the coordinator\'s batch.md, "The workflow")' : '') + '; and the gate before you stands for every other stage: ' + stand.join(', ') + '. You change no source and commit nothing; the commit stage lands the gate\'s outputs. You rewrite ' + GATE_OUT + '/summary.txt, by the functions below and never by hand' + (sc ? ', and ' + GATE_OUT + '/suite-compiled/ where step 4 runs' : '') + (count || dist ? ', and ' + [count ? 'checker-count.txt' : '', dist ? 'distance.txt' : ''].filter(Boolean).join(' and ') + ' there with ' + [count ? LOG_DIR + '/checker-count/' : '', dist ? LOG_DIR + '/distance/' : ''].filter(Boolean).join(' and ') + ', by the steps below' : '') + (count && dist ? '' : '; ' + [count ? '' : 'checker-count.txt', dist ? '' : 'distance.txt'].filter(Boolean).join(' and ') + ' there, and ' + [count ? '' : LOG_DIR + '/checker-count/', dist ? '' : LOG_DIR + '/distance/'].filter(Boolean).join(' and ') + ', stay as the gate before you wrote them') + '. Start every long step detached with nohup and wait for it with wait_for, both as the skill\'s session.md, "Long commands", gives them. If a step fails, run the rest, as gate.md asks, so that the summary holds every step\'s result.',
'',
...resumedStep(RESUMED_ANY, recoverGateSuites(kind)),
'1. The disk check of gate.md\'s step 1. Then keep the gate before you, once: [ -d ' + KEEP + ' ] || { mkdir -p ' + KEEP + ' && cp -p ' + GATE_OUT + '/summary.txt ' + LOG_DIR + '/*.txt ' + KEEP + '/ ; }. Run no ant compileAll of your own, and do not remove ProjectFortress/TEST-RESULTS: the summary reads there the gate before\'s results of every suite you do not run.',
(suites.length
  ? '2. ' + suites.map(s => 'rm -rf ProjectFortress/TEST-RESULTS/' + (s === 'testFast' ? 'fast-*' : 'system-*') + ', then ant ' + s + ' to ' + LOG_DIR + '/' + s + '.txt').join('; then ') + (suites.length > 1 ? ', never both at once. Both run' : '. It runs') + ' at four threads, pinned in build.xml whatever the shell exports, and builds first, which on this tree compiles nothing new.'
  : '2. No suite runs again: none of the files the repair changed is read by testFast or testSystem.'),
(again.atomic
  ? '3. The four-thread atomic runs of gate.md, into a file of their own:\n\n' + ATOMIC_FN.join('\n') + '\n\n   Run atomic_runs ' + LOG_DIR + '/atomic-again.txt: ' + (3 * (ATOMIC_COMPILER + ' ' + ATOMIC_OTHER).split(' ').length) + ' lines. Any FAIL, NO-PASS, COMPILE-FAILED or TIMEOUT-TWICE is red; a single timeout whose re-run passes is not.'
  : '3. The atomic runs stand: none of their programs is among the files the repair changed.'),
(sc
  ? '4. Step 7 again, the interpreter\'s suite on the compiled path, by the gate\'s command with its log in ' + LOG_DIR + '/suite-compiled-again.txt, detached, waited for with wait_for (' + SUITE_RUN + ', its header; the gate\'s copies of the caches under ' + LOG_DIR + '/suite-compiled/ stand, so it builds no library again):\n\n        ' + suiteCommand(expectedMoves, LOG_DIR + '/suite-compiled-again.txt') + '\n\n   Each program is judged by its own verdict, never against an earlier run.'
  : '4. Step 7, the interpreter\'s suite on the compiled path, stands: none of the files the repair changed is under ProjectFortress/tests/ or among its tools.'),
...(dist ? [takes('distance') ? takeLines(taken.find(t => t.stage === 'distance'), '4a')
  : '4a. The distance stage again, once every step above has ended, with nothing beside it, detached and waited for with wait_for (the gate\'s step 2 starts it beside the suites; here it runs alone):\n\n        ' + distAgain] : []),
...(count ? [takes('checker-count') ? takeLines(taken.find(t => t.stage === 'checker-count'), '4b')
  : '4b. The checker count again, once every step above has ended, with nothing beside it, since F-240 keeps its seconds (the gate\'s step 8), from ' + MAIN + ':\n\n        ' + countAgain] : []),
'5. The summary. Its functions are in ' + GATE_FUNCTIONS + ': source it from ' + MAIN + ', in each call that uses them, after the call\'s whole setup of the skill\'s build-and-caches.md, its exports and its unset JAVA_TOOL_OPTIONS, not FORTRESS_HOME alone, since gate_summary\'s machine lines read that shell:',
'',
'        source ' + GATE_FUNCTIONS,
'',
'   Then gate_summary ' + LOG_DIR + ' ' + GATE_OUT + '/summary.txt "gate batch ' + BATCH + '": its rows hold ' + (suites.length ? 'your suites\' results and the gate before\'s of the others' : 'the gate before\'s results of every suite') + '. Append to it, in this order: the atomic lines (' + (again.atomic ? 'yours: cat ' + LOG_DIR + '/atomic-again.txt' : 'the gate before\'s: grep \'^# atomic \' ' + KEEP + '/summary.txt') + '); step 7\'s lines (' + (sc ? 'yours: each line of ' + LOG_DIR + '/suite-compiled-again.txt but EXIT=, each prefixed "# suite-compiled "' : 'the gate before\'s: grep \'^# suite-compiled \' ' + KEEP + '/summary.txt') + '); ' + (count || dist
    ? [count ? 'the checker count\'s, checker_compare "$(last_landed_checker_count)" ' + GATE_OUT + '/checker-count.txt' + checkerDeclared(expectedChecker) + ', each line prefixed "# checker "' : 'the checker count\'s, grep \'^# checker \' ' + KEEP + '/summary.txt',
       dist ? 'the distance\'s, ' + DIST_COMPARE + ' "$(last_landed_distance)" ' + GATE_OUT + '/distance.txt, each line prefixed "# distance "' : 'the distance\'s, grep \'^# distance \' ' + KEEP + '/summary.txt'].join('; ')
    : 'the checker count\'s and the distance\'s, grep -E \'^# (checker|distance) \' ' + KEEP + '/summary.txt') + '; and last one line, tab-separated: "# suites-again", the stages you ran' + (taken.length ? ' and those you took, each with "taken from the <kind>\'s repair" and its hash' : '') + ', "after the repair (' + kind + ')", git rev-parse --short HEAD, and "the other stages\' lines are the gate before\'s". Then gate_compare "$(last_landed_summary)" ' + GATE_OUT + '/summary.txt. A COUNT DOWN or SUITE GONE line is red, with the suite named.',
'',
'## What green means',
'',
'What it means for the gate, read on the summary you wrote: zero failures and zero errors in every suite row, BUILD SUCCESSFUL at the end of each suite you ran, no COUNT DOWN and no SUITE GONE line, every # atomic line PASS, no # suite-compiled FAIL or MISSING line (a program a rung declared leaving the list prints LEAVES), and no # checker line the gate reads as red (CRASH CHANGED, SHADOW STALE, NO TOTAL). Declared leaving the list:',
'',
declaredText(expectedMoves),
'',
'Return the structured result; for a stage you did not run, give the gate before\'s figures and say it stands, and for one you took, the repair\'s and say so. If red, name every failing test and copy the first failure\'s output lines into it.',
'',
  ].join('\n')
}

// The push is held only by a step taken that cannot be undone, or that still acts against a
// decision on record after the repairs (POSITIONS.md, "Reversible stops do not hold a batch."; the
// curator's comment of 2026-10-06: points to report, not stops; and of 2026-11-07, on climb batch
// 27's demo that its repair made run again: "When it was fixed, then it should land."). The points
// are read from each landed rung's last worker and its skeptic, the review, and the repairs on the
// merged tree; an entry that is not an object with a boolean holdsPush holds too. Each repair on the
// merged tree, in order, is given the points that still hold and can be undone (cannotBeUndone
// false), each by its id, and returns in holdsSettled whether it settled each, with the evidence: a
// point a landed repair settled with evidence no longer holds. One that cannot be undone, or is not
// marked false, is never dropped. A gate red after its repair stops the batch before this.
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

// The repairs whose tests, or whose paths no gate stage reads, stand beside the gate's summary
// instead of a second gate: each { kind, runs, answered, ungated, commits }.
function besideStep(beside) {
  if (!beside.length) return []
  const cases = [].concat.apply([], beside.map(b => b.runs || [])).reduce((n, t) => n + (Number(t.cases) || 0), 0)
  const runs = beside.some(b => (b.runs || []).length)
  const ungated = beside.some(b => strings(b.ungated).length)
  return [
'1a. The gate below ran on the tree before a repair on the merged tree, or the review\'s corrections, that changed no path the gate reads (' + GATE_READS + ') but test files the repair ran, so it did not run again (POSITIONS.md, "A tests-only repair does not rerun the gate."): its tables stand. Record that beside the summary, in step 1\'s commit, after the gate\'s own lines, tab-separated:'
  + ' ' + [ungated ? 'for each entry below with ungated paths, a line "# repair-ungated" with its kind, its commits and those paths, saying that the tables above are of the tree before them' : '',
           runs ? 'one line per run below, prefixed "# repair-tests", with the repair\'s kind, the summary row it adds to, its JUnit cases, its verdict and the file; then, for each line the gate failed on that the repair answered, a line "# repair-tests answered", the gate\'s line and the file whose run answers it; and last "# repair-tests total" with ' + cases + ', the cases these runs add' : ''].filter(Boolean).join('; then ')
  + '. Do not change the gate\'s own rows. The entries:',
'',
JSON.stringify(beside, null, 2),
'',
  ]
}

// The closes a landed repair on the merged tree owes (rowsOwedStep), each with its commit: the repair's last
// commit where it returned its hash, else the last commit that touched its report.
function closesOwedOf(repairs) {
  return [].concat.apply([], ['review', 'gate'].map(k => {
    const r = (repairs || {})['repair:' + k]
    if (!r || r.landed !== true || r.stopped === true || !Array.isArray(r.rowsOwed)) return []
    const commit = isHash(r.headAfter) ? r.headAfter.trim() : '"$(git log -1 --format=%h -- ' + BATCH_DIR + '/REPAIR-' + k + '.md)"'
    return r.rowsOwed.filter(o => o && Number.isInteger(o.row) && o.row > 0 && typeof o.test === 'string' && o.test.trim() && !/["\x60$\\\n]/.test(o.test))
      .map(o => ({ kind: k, row: o.row, command: 'python3 ' + LEDGER + ' close ' + o.row + ' --commit ' + commit + ' --test "' + o.test.trim() + '"' }))
  }))
}
// The landed runs of the two stages that had nothing of the gate beside them: taken from a repair's run (the repair
// runs the distance stage, then the count stage, alone), or run again by a partial gate after its other steps, so that
// F-240 keeps their figures without the words that the distance stage ran beside testFast and without step 7's test.
function aloneStep(again, taken) {
  const fromRepair = (taken || []).map(t => ({ stage: t.stage, how: 'taken from the ' + t.kind + '\'s repair\'s run on ' + t.head + ', with ' + stageRunDir(t.kind) + '/ copied into the gate\'s paths' }))
  const rerun = (again && again.stages ? again.stages : []).filter(k => MEASURED.includes(k) && !fromRepair.some(t => t.stage === k)).map(k => ({ stage: k, how: 'run again by the gate after its other steps' }))
  const alone = fromRepair.concat(rerun)
  if (!alone.length) return []
  return [
'1c. In F-240, read the seconds of ' + alone.map(a => STAGES[a.stage].name + ' (' + a.how + ')').join(' and ') + ' as runs with nothing of the gate beside them: ' + (alone.some(a => a.stage === 'distance') ? 'the distance stage\'s figure goes in without the words that it ran beside the first minutes of testFast, which hold only for a run that the gate\'s step 2 started; ' : '') + (alone.some(a => a.stage === 'checker-count') ? 'the count stage\'s figure goes in without step 7\'s test, whose log is older or newer than that run for another reason; ' : '') + 'say in the entry where each run came from, as this step names it. Step 1 does the rest as it says.',
  ]
}
function closesOwedStep(owed) {
  if (!owed.length) return []
  return [
'1b. Close the ledger rows that the repairs on the merged tree fixed and could not close in their own commit (ledger.py close takes a commit already in HEAD), one command each, from ' + MAIN + ':',
'',
...owed.map(o => '        ' + o.command + '        # R-' + o.row + ', the ' + o.kind + '\'s repair'),
'',
'   Then ' + LEDGER + ' landing-check ' + BASE + ' prints no finding. A close that the tool refuses you leave open and name in your summary with what it printed. One commit, after step 1\'s, titled "Close the rows the repairs of climb batch ' + BATCH + ' fixed", the ledger and its history file. Climb batch 38\'s review repair left R-1285 open so (reviews/batch-38-review.md, finding 2).',
  ]
}

const COMMIT_TITLE = 'Record the gate\'s tables and the microGPT walk check'
// The first commit before the batch's own, which the commit stage's step 2 reads from: the HEAD the
// gather started from (its headBefore); the base only where the gather returned no hash.
const batchFrom = (gather) => (gather && typeof gather.headBefore === 'string' && /^[0-9a-f]{7,40}$/.test(gather.headBefore.trim())) ? gather.headBefore.trim() : BASE
const MG_LOG = LOG_DIR + '/microgpt-walk.txt'
const MG_DIR = LOG_DIR + '/microgpt-walk'
// The compiled check of the same three programs, step 0b: started only once the walk check has ended (P-30 times each walk
// program against its own last run), its jars from ONELIB_JARS, the parent of its work folder.
const MG_COMPILED_LOG = LOG_DIR + '/microgpt-compiled.txt'
const MG_COMPILED_DIR = LOG_DIR + '/microgpt-compiled'
// The one push of main to its three refs, the fortress-repo skill's (committing.md, "Pushing"): with --atomic they update
// together or not at all, and a retry runs the same command whole. Climb batch 33b's commit stage pushed them one at a
// time, and its third push printed an error and still updated its ref (reviews/batch-33b-review.md, section 7 and
// process finding 3). PUSH_REFS reads the three on origin.
const PUSH_COMMAND = 'git push --atomic origin main ' + PUSH_BRANCHES.map(b => 'main:' + b).join(' ')
const PUSH_REFS = 'git ls-remote origin ' + ['main'].concat(PUSH_BRANCHES).map(b => 'refs/heads/' + b).join(' ')
const isHash = (h) => typeof h === 'string' && /^[0-9a-f]{7,40}$/.test(h.trim())

// The commit stage. The gather already put every hash where it belongs and closed the rows the
// batch fixed through ledger.py, so this stage lands the gate's outputs, writes FACTS.md's landed
// figures, runs the microGPT walk check, three quick programs one after another, each right after the base build's run of it on
// the same host, in about 160 to 220 s on the 2.30 GHz host (P-30: the landed three under two minutes, each program timed against
// its base on this host and against its last landing), then, once that check has ended and never beside it, the
// compiled check of the same three programs on the one library, report-only (step 0b; compile-ladder/plan-41/gate-step.md),
// pushes main to its three branches, and removes the worktrees.
function commitRole(gather, gate, heldBy, beside, again, repairs, taken) {
  const held = heldBy.length > 0
  const from = batchFrom(gather)
  beside = beside || []
  // The builds of the specification a stage kept, newest first: a landed repair's on the merged tree, the gate's then
  // the review's, each on the text of its last commit, and the gather's on the text of its head.
  const keptPdfs = ['gate', 'review'].map(k => ({ k, r: (repairs || {})['repair:' + k] }))
    .filter(x => x.r && x.r.landed === true && x.r.stopped !== true && isHash(x.r.headAfter))
    .map(x => repairPdf(x.k) + ', kept by the ' + x.k + '\'s repair on the merged tree, on the text of its last commit, ' + x.r.headAfter.trim())
    .concat([SPEC_PDF + ', kept by the gather, on the text of its head (head in its result below)'])
  const answered = beside.some(b => strings((b.answered || []).map(a => a && a.failing)).length)
  const tree = beside.length
    ? 'The gate ran on the tree before a repair, or the review\'s corrections, that changed no path the gate reads but test files the repair ran, and did not run again; its tables stand, ' + (answered ? 'the lines it was red on answered by the repair\'s passing runs' : 'green') + ' (step 1a).'
    : again
      ? 'The gate is green on the tree as it stands: after a repair that changed test files or the stages\' tools and no other path the gate reads, the stages those changes reach (' + partText(again) + ', and step 7 where testSystem ran) ran again on this tree or were taken from the repair\'s runs on it, and its other stages stand from the gate before, since no path they read changed (the summary\'s "# suites-again" line).'
      : 'The gate is green on the tree as it stands.'
  return MAIN_TREE_ROLE + [
'# Your role: commit',
'',
tree + (held ? ' Land it on the local main; the script holds the push (step 3).' : ' Land it.'),
'',
...resumedStep(RESUMED_ANY, recoverCommit(held)),
'0. Start the microGPT walk check on the landed tree in the background, first, so that it runs while you work, and only if no earlier attempt started it (its log exists once it is started):',
'',
'        [ -e ' + MG_LOG + ' ] || nohup bash -c \'( MG_BASE=' + BASE_BUILD + ' ' + TOOLS + '/mg-run.sh ' + MG_DIR + ' batch-' + BATCH + ' ) > ' + MG_LOG + ' 2>&1; echo EXIT=$? >> ' + MG_LOG + '\' >/dev/null 2>&1 &',
'',
'   The tool runs the three quick checks, MicroGptFlatQuick (C4), MicroGptAplQuick (the APL program) and MicroGptQuick (the Fable form of C5), under walk, one after another, each at one thread from an empty private cache: the forward and backward passes of two documents against the reference values, the Fable form also against the values of C4 on the same inputs. With MG_BASE, each program first runs on the base build, ' + BASE_BUILD + ', its own code and program, the landed program right after it, so that each pair is taken on one host in one session (review queue item 662, (c)): about 160 to 220 s in all on the 2.30 GHz host (219 s at its trial, explorations/coordinator/process-engineering/mg-same-host-2026-12-12.md), the landed three about 80 to 110 s of it, the more with other JVMs beside it, and up to about 1.9 times that on a slower placement (explorations/perf-probes/walk-check-time/REPORT.md, section 6). Each program\'s rc= line gives its time and host, the base\'s time on this host with the ratio of the two, then its line at the last landing, with a ratio there only on the same host, and SLOWER where the time is twice the base\'s or the last\'s or more: that is reported, and holds nothing (P-30). P-30\'s two minutes apply to the landed three, the secs= of the log\'s all 3 line. Never pass it full.',
'0b. As soon as step 0\'s check has ended, and never beside it, start the compiled check of the same three programs in the background, only if no earlier attempt started it (its log exists once it is started). Step 0\'s check has ended once ' + MG_LOG + ' holds its EXIT= line (wait_for ' + MG_LOG + '); take this step there at the latest, in step 1\'s wait for step 0. Where step 0\'s check has not ended when that wait gives up, do not start it, and say so in microgptCompiled:',
'',
'        [ -e ' + MG_COMPILED_LOG + ' ] || nohup bash -c \'( ' + TOOLS + '/mg-compiled.sh ' + MG_COMPILED_DIR + ' batch-' + BATCH + ' ) > ' + MG_COMPILED_LOG + ' 2>&1; echo EXIT=$? >> ' + MG_COMPILED_LOG + '\' >/dev/null 2>&1 &',
'',
'   The tool compiles microGPT\'s three quick checks on the one library and runs them, one after another, at one thread, each laid out in its own folder with its own copy of the one library\'s fourteen jars, which the gate left in ' + ONELIB_JARS + ' (where they are missing, it compiles them itself, about 3 to 7.5 minutes, and says so): about 2 to 4 minutes on a quiet 2.30 GHz host, the more under load. Each program\'s rc= line gives its link\'s exit, its time and host beside its line at the last landing, and, where the program does not pass, its wall, the failing step\'s first message line. It is report-only: it turns nothing red and holds nothing. It never runs beside step 0\'s check, since P-30 times each walk program against its own last run, and a compiled run beside it would load the host (climb batch 40b\'s review, finding 1).',
'1. Copy the gate\'s outputs into the tree: mkdir -p ' + GATE_DIR + ' && cp -R ' + GATE_OUT + '/. ' + GATE_DIR + '/, and ' + LOG_DIR + '/distance/errors.tsv to ' + SITES + ' (mkdir -p its folder), the per-site list the next batch\'s rungs read as their before, and ' + GATE_OUT + '/suite-compiled/list.tsv to ' + SUITE_LIST + ', the list that the next gate\'s step 7 runs (where step 7 wrote none, leave the list as it is). Write the landed figures into explorations/coordinator/FACTS.md, numbers only, by python3 ' + TOOLS + '/record.py set N FILE (its header gives the form), FILE the entry\'s whole new line under ' + LOG_DIR + '/, one call per entry, with --by "climb batch ' + BATCH + ' commit stage" and a --note naming the lines read; the tool writes FACTS-history.md beside it, and python3 ' + TOOLS + '/record.py check --base <the commit before your edits> prints 0 failures before the commit. In F-53, from ' + GATE_DIR + '/distance.txt and checker-count.txt: every figure it gives of the last landed gate, the lines of distance.txt it cites and the batch number in its title and in the paths it cites. In F-240, in its own form, the two stages\' seconds at the last landed gate: the count stage\'s, which its table does not record, from the gate\'s log, echo $(( $(stat -c %Y ' + LOG_DIR + '/checker-count/run.txt) - $(stat -c %Y ' + LOG_DIR + '/checker-count/javac.txt) )), the stage\'s start to its last write, written "about N s" to the nearest 5 s (where F-240 names the gate\'s call times as that figure\'s source, name the file times of the gate\'s log; where the two files are gone, leave the figure and say so in your summary), and where step 7\'s log was written after the stage\'s start ([ $(stat -c %Y ' + LOG_DIR + '/suite-compiled.txt) -gt $(stat -c %Y ' + LOG_DIR + '/checker-count/javac.txt) ]), step 7 ran beside the stage: write the figure with the words that step 7 ran beside it, since a figure that F-240 keeps without such words is one with nothing beside it (climb batch 36b\'s 140 s went in without them); the distance stage\'s from distance.txt, its #seconds line\'s total and FortressLibrary figure, the first load of its #machine line and the components its first line counts, and never without the load of the whole stage: the gate starts the stage beside its library order and its suites (the gate\'s step 2), so the entry\'s words that the stage ran beside the first minutes of testFast, and that its time is one under that load, stay in it with this gate\'s figures; and the batch number in its title and in the path it cites. Into neither entry write the figures of an earlier gate or a pointer to a skill, and where one holds such words, take them out: an entry states the present and names no skill. Change no other word; a sentence the new figures make false you name in your summary for the coordinator. When a landed commit changed a file under Specification/ (git diff --name-only ' + BASE + '..HEAD -- Specification/), Specification/fortress.pdf takes the PDF of the landed text. Of the builds a stage kept, listed newest first, take the first whose file exists and for which git diff --name-only <the commit of its text> HEAD -- Specification/ prints nothing: copy that file to Specification/fortress.pdf and build nothing, since it is the same text. The builds: ' + keptPdfs.map((t, i) => '(' + (i + 1) + ') ' + t).join('; ') + '. Where none is so, build the PDF once, in Specification/fortress/, ./ant genSource then ./ant tex, each logged under ' + LOG_DIR + '/, and copy Specification/fortress/fortress.pdf to Specification/fortress.pdf. Then wait for step 0 with wait_for ' + MG_LOG + ', called again until it prints EXIT= (or 10 minutes have passed, which you then report), take step 0b if you have not, and append to ' + GATE_DIR + '/summary.txt its verdict lines, each prefixed "# microgpt-walk ": grep -h "VERDICT\\|^rc=" ' + MG_DIR + '/*.txt for the run\'s folder. Then wait for step 0b with wait_for ' + MG_COMPILED_LOG + ', called again until it prints EXIT= (or 15 minutes have passed, which you then report), and append to the summary its lines, each prefixed "# microgpt-compiled ": grep -h "VERDICT\\|^rc=" ' + MG_COMPILED_DIR + '/*.txt, then grep -h "^all 3" ' + MG_COMPILED_LOG + '. A FAIL or a wall in either is reported, and holds nothing. One commit, titled "' + COMMIT_TITLE + '": the summary, the two tables, suite-compiled/ and the list, the per-site list, FACTS.md with FACTS-history.md, and the PDF; the logs under ' + LOG_DIR + '/ are never committed. When the PDF is in it, its message carries the line "historical: Specification/fortress.pdf, built from the landed text", which step 2 asks of a commit that touches a path outside explorations/ (climb batches 25 and 26 amended their commit for it).',
...besideStep(beside),
...aloneStep(again, taken),
...closesOwedStep(closesOwedOf(repairs)),
'2. Check the batch\'s own commits, from the HEAD the gather started from, ' + from + ', to yours (git log ' + from + '..HEAD --format=%B): each ends with the skill\'s two footer lines, a model\'s name in its Co-Authored-By line being fine and never reported, and each whose diff touches a path outside explorations/ and .claude/ carries a historical: line. Then run git diff --name-only ' + from + ' HEAD -- .claude/: it should print nothing, since a batch writes no skill text (the skill writer writes the skill from ' + BATCH_DIR + '/RECORD.md after the landing). Return every path it prints in skillTouched, and no other, for the coordinator; it holds nothing. Read no commit before ' + from + ' for either check: a commit between the base and the gather is not the batch\'s, and a skill update that landed on main then is the skill writer\'s (climb batch 31b\'s commit stage listed six such paths).',
held
  ? '3. Do NOT push: not main and no other branch. The script holds the push, because the batch took steps that cannot be undone or that act against a decision on record, and only the curator lifts them:\n\n' + heldBy.map(h => '- ' + h).join('\n') + '\n\n   Append to ' + BATCH_DIR + '/RECORD.md a paragraph headed "Not pushed." naming each, with its rung and evidence and the hash origin/main stays at; commit it locally.'
  : '3. Push main to its three branches in the one command of the skill\'s committing.md, "Pushing", and wait for it to end: ' + PUSH_COMMAND + '. With --atomic the three refs update together or not at all. Do not pipe it into another command: a pipe hides a refusal, which shows as a line that starts with ! and as a non-zero exit. Then ' + PUSH_REFS + ' prints the three, each at the hash of HEAD. Where the push failed with no refusal, as a network error fails, or a ref is short of HEAD after a push that printed no refusal, run that same command again, whole, never one ref alone, up to four times, 2, 4, 8 and 16 seconds apart. After a refusal, push nothing more, as the skill says, and return the refused ref and the message git printed. Return in pushed the refs that ls-remote shows at HEAD.',
held
  ? '4. Keep every wip/ worktree and its local branch: their removal follows the push.'
  : '4. For each rung\'s worktree (' + RUNGS.map(r => r.path).join(', ') + ', where it exists): confirm git -C <worktree> status -sb shows nothing ahead of its origin; then git worktree remove <worktree>, without --force (its ignored tmp/, the old code\'s private caches among it, goes with it), and git branch -D <branch>. A worktree git refuses to remove holds uncommitted or untracked work: keep it and its branch, and name it in your result with its git status --short. The base build, ' + BASE_BUILD + ', is the coordinator\'s and stays. Leave the remote wip/ branches.',
'',
'The gather stage returned:',
'',
JSON.stringify(gather, null, 2),
'',
'The gate stage returned:',
'',
JSON.stringify(gate, null, 2),
'',
'Return the structured result: the hash main is at, the branches pushed (empty when held), pushHeld and heldBy, what was cleaned up, in skillTouched the paths of step 2\'s check of .claude/, in microgptWalk the verdict lines of the three programs, and in microgptCompiled the VERDICT and rc= lines of step 0b\'s three programs, their walls among them, or why it did not run or finish.',
'',
  ].join('\n')
}

const COMMIT_SCHEMA = {
  type: 'object',
  properties: {
    mainHead: { type: 'string' },
    pushed: { type: 'array', items: { type: 'string' }, description: 'the branches pushed; empty when the push is held' },
    cleanedUp: { type: 'array', items: { type: 'string' } },
    pushHeld: { type: 'boolean' },
    heldBy: { type: 'array', items: { type: 'string' } },
    microgptWalk: { type: 'string', description: 'each program\'s VERDICT and rc= lines, or why the check did not finish' },
    microgptCompiled: { type: 'string', description: 'step 0b, the compiled check: each program\'s VERDICT and rc= lines, its wall among them, and its all 3 line, or why the check did not run or finish' },
    skillTouched: { type: 'array', items: { type: 'string' }, description: 'every path git diff --name-only <the gather\'s headBefore> HEAD -- .claude/ prints, step 2\'s command; empty if none' },
    summary: { type: 'string' },
  },
  required: ['mainHead', 'pushed', 'pushHeld', 'microgptWalk', 'microgptCompiled', 'skillTouched', 'summary'],
}

// ---------------------------------------------------------------------------
// An agent that comes back with nothing, and the retry (climb-batch-workflow.md, "An agent that
// comes back with nothing"; "A usage limit stops the run and decides nothing").
//
// agent() returns null for an agent the harness marked failed, even after it delivered its
// result (FACTS.md, "agent() in a Workflow returns null ..."), and throws on a malformed call, a
// spent budget or an abort. callAgent is the one door to agent(): it treats null, undefined and a
// thrown error alike, runs the role again up to two more times, each retry's prompt opening with
// what the earlier attempt may have left (the recover functions below) and its label ending
// ":attempt<n>", so that no two attempts share a journal key; attempt 1 is the call unchanged.
// A usage or rate limit (LIMIT_ERROR), or a role whose nothing would be read as a decision (a
// rung worker, a skeptic or a judge: needed), stops the run and decides nothing; resumeFromRunId
// with the same script and args then runs the stopped role again. The gather, the review, the
// gate, the commit and a repair on the merged tree that come back with nothing keep their
// paths. A rung worker whose branch lacks its REPORT.md or record.md counts as one that returned
// nothing (rungFilesMissing, below): it runs again as its next attempt (from), and after ATTEMPTS
// attempts the run stops and decides nothing.
// ---------------------------------------------------------------------------

const ATTEMPTS = 3
const LIMIT_ERROR = /usage limit|rate limit|rate_limit|ratelimit|weekly limit|daily limit|hit your .{0,30}limit|limit reached|reached your .{0,30}limit|too many requests|\b429\b/i
let runStop = null
let runStopNext = null   // how to go on, where a resume would not run the stopped role again (rungFilesMissing)

function stopRun(why, next) {
  if (!runStop) {
    runStop = why
    runStopNext = next || null
    log('The run stops here, nothing decided: ' + why + '. No agent starts after this. ' + (next || 'Resume it with resumeFromRunId, the same script and the same args, once the cause is gone (a usage limit reset): the agents that finished come back from the journal, and this role runs again.'))
  }
  return new Error('Run stopped, nothing decided: ' + runStop + '. ' + (runStopNext || 'Resume it with resumeFromRunId, the same script and the same args, once the cause is gone; the agents that finished come back from the journal, and the role that stopped it runs again.'))
}

// cause: what the earlier attempt did, where it returned a result that counts as none (filesCause).
function retryHead(role, attempt, recovery, cause) {
  const earlier = attempt === 2 ? 'The first attempt' : 'The first ' + ['', 'one', 'two', 'three', 'four'][attempt - 1] + ' attempts'
  return [
'# Attempt ' + attempt + ' of ' + ATTEMPTS + ' at the role ' + role + ': read this first',
'',
earlier + ' at this same role ' + (cause || 'ended without returning a result to the script: a false positive of the API\'s safety filter, or an agent that died') + '. What came before you may have done none of this role\'s work, part of it, or all of it. What it left is yours: read it first, continue from where it stopped rather than redo it, and return the result your role asks for. Say in your summary that you are attempt ' + attempt + ', what you found, and what you took over.',
'',
'What ' + (attempt === 2 ? 'the earlier attempt' : 'the earlier attempts') + ' may have left, and how to take it over:',
'',
...recovery.map(s => '- ' + s),
'',
'The brief below is the one the first attempt received, word for word. Where it assumes a fresh start, read it as continuing from the state you found.',
'',
  ].join('\n')
}

// The attempts each role has used, by its label, so that a rung worker run again for its files goes on from them.
const attemptsOf = {}
// from: { attempt, cause }, the attempt to start at and what the attempt before it did (rungFilesMissing).
async function callAgent(prompt, opts, recovery, needed, from) {
  if (FABLE_WEEK && !opts.effort) opts = Object.assign({}, opts, { effort: 'medium' })
  const role = opts.label
  const first = (from && from.attempt) || 1
  for (let attempt = first; attempt <= ATTEMPTS; attempt++) {
    if (runStop) throw stopRun()
    const retry = attempt > 1
    let result = null
    let why = 'no result (null: the agent died, was blocked, or was skipped)'
    try {
      result = await agent(retry ? retryHead(role, attempt, recovery, attempt === first && from ? from.cause : null) + prompt : prompt,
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
      return result
    }
    log(role + ': attempt ' + attempt + ' of ' + ATTEMPTS + ' ended with ' + why
        + (attempt < ATTEMPTS ? '; running the role again as attempt ' + (attempt + 1) + ', told to take over what this one left'
          : needed ? '; no attempt left' : '; no attempt left, so the script takes its path for a dead agent'))
  }
  if (needed) throw stopRun(role + ' returned nothing after ' + ATTEMPTS + ' attempts, and a rung worker, skeptic or judge that returns nothing is read neither as a dead worker, a refusal nor a drop')
  return null
}

const bgCheck = (tree) => 'A command the earlier attempt started in the background with nohup may still be running. Before you start a build, a test or any long run, list what runs (ps -eo pid,etime,args | grep -E "ant|java|fortress" | grep -v grep, and readlink /proc/<pid>/cwd for the tree each runs in) and, as the skill\'s session.md says, wait for a step still running in ' + tree + ' and use its result; never start the same step beside it.'

function recoverRung(rung) {
  return [
    'Your worktree is ' + rung.path + ', on ' + rung.branch + '; if it does not exist, make it by step 1. Read git log --oneline ' + BASE + '..HEAD, git status --short, git status -sb (commits not pushed show as ahead) and ls -lt tmp/ | head -20, and what exists of explorations/compile-ladder/' + rung.slug + '/ and of tmp/' + rung.slug + '/.',
    'Committed work is yours to verify, not to redo; uncommitted edits are yours once you have read them; a log that ends in its EXIT= line, or whose verdict or table is whole, stands unless the tree changed after it, and one cut off or failed is a step still to do (the skill\'s session.md). The earlier attempt\'s transcript is in this run\'s directory, under your own label: ' + runDirLine('rung:' + reId(rung.id)).trim() + ', then grep for your label in "$D"/agent-*.meta.json; read it with jq, never whole.',
    'Test first still holds where step 3 asks for it: if the earlier attempt made the edit before its test was seen failing, see the test fail on the base\'s code with the old code tool (the skill\'s worktrees.md, "Running the old code"), never by reverting and rebuilding your worktree, and say so in REPORT.md.',
    bgCheck(rung.path),
    'Commit what you took over once you have read it, push it, and go on from the first step not done.',
  ]
}

function recoverRungRepair(rung) {
  return [
    'Your worktree is ' + rung.path + ', on ' + rung.branch + '. Read git log --oneline ' + BASE + '..HEAD, git status --short, git status -sb, and explorations/compile-ladder/' + rung.slug + '/JUDGE.md, SKEPTIC.md and REPORT.md. The commits after the one that carries the judge\'s ruling, and uncommitted edits, are the earlier attempt\'s.',
    'Take the judge\'s instructions one at a time and check each against the tree before acting: a step done is not done again, an assertion in place is not added twice, a harness run made after the edit is not made again unless it was cut off.',
    bgCheck(rung.path),
    'Commit what you took over, push it, and finish as the ruling below says, with REPORT.md and record.md on the branch describing the rung as it now stands.',
  ]
}

function recoverSkeptic(rung) {
  const dir = 'explorations/compile-ladder/' + rung.slug + '/'
  return [
    'The worktree is ' + rung.path + ', on ' + rung.branch + '. Read git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short, git status -sb and ls -lt tmp/' + rung.slug + '/skeptic/. A commit whose title begins "Skeptic\'s fix:", and a commit of ' + dir + 'SKEPTIC.md, after the worker\'s last commit, are the earlier attempt\'s.',
    'A fix already committed is not made again: read its diff, and confirm in its transcript (this run\'s directory, your own label with :attempt) that its test, where a program can observe its goal, was seen failing before it and passing after; a fix whose test was not is finished, not redone. Uncommitted edits are a fix in progress: read them, and finish or discard them.',
    'If SKEPTIC.md is committed and complete, it is your verdict: return it, with skepticText the word committed, headJudged the worker\'s head and headAfter the branch\'s. If it is partial, finish the checks it has not done and complete it in place, never a second copy of a section. A program whose output exists and is whole is not run again.',
    bgCheck(rung.path),
  ]
}

function recoverJudgeRung(rung, kind) {
  const f = 'explorations/compile-ladder/' + rung.slug + '/JUDGE.md'
  return [
    'The worktree is ' + rung.path + ', on ' + rung.branch + '. Read git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short and git status -sb, and ' + f + '.',
    'JUDGE.md may hold an earlier ruling on this rung on another question (a stop comes before a skeptic\'s verdict). The earlier attempt\'s is a ruling on this question, the ' + kind + ', written after the skeptic\'s last commit; a revert commit after it is the earlier attempt\'s too, and a fix already reverted is not reverted again.',
    'If that ruling is complete, it is yours: commit and push it if it is not, and return the decision it records. If it is partial, complete it in place, then commit and push once.',
  ]
}

function recoverJudgeMain(kind) {
  const f = BATCH_DIR + '/JUDGE-' + kind + '.md'
  return [
    'You are in the main tree, ' + MAIN + '. Read git log --oneline ' + BASE + '..HEAD and git status --short, and ' + f + '. Whatever that file holds is the earlier attempt\'s.',
    'If its ruling is complete, it is yours: commit it locally if it is not, and return the decision it records. If it is partial, complete it in place and commit once. Do not push.',
  ]
}

// A resume after a kill is not a retry: resumeFromRunId runs an unfinished agent again from its start, with its first
// brief and as attempt 1, so no retryHead and no recover lines reach it (the coordinator skill's references/delegating.md,
// "Interrupts and process stops"; climb-batch-workflow.md, "An agent that comes back with nothing"). So each role in
// the main tree carries its recover lines in its first brief too, as the rung worker's and the skeptic's briefs carry
// their own line for that case: when says how the role tells that a launch of it ran before.
const RESUMED_ANY = 'Where the tree holds what the lines below name as the earlier attempt\'s, a launch of this role ran before you, and its work is yours to take over; where it holds none of it, this is the first launch, and you start as the brief says.'
function resumedStep(when, recovery) {
  return [
'When the run is resumed after a kill, you run again from your start, with this brief, as attempt 1, and with no retry\'s head. ' + when + ' Take that work over first, as a retry would, by these lines, in which the earlier attempt is that launch:',
'',
...recovery.map(s => '- ' + s),
'',
  ]
}

function recoverGather() {
  return [
    'You are in the main tree, ' + MAIN + ', and it need not be clean: a dirty tree now is the earlier attempt\'s work in progress and your starting point. Check only that ' + BASE + ' is still an ancestor of HEAD.',
    'Read git log --format="%h %s" ' + BASE + '..HEAD, git status --short, git diff --cached --stat and git diff --stat. ' + GATHER_HEAD + ' holds the HEAD the first attempt started from: never write it again, and return it as headBefore. An approved rung whose commit is already on main is done: never apply its patch again. Before you apply another, regenerate it and run git apply --reverse --check on it: if that succeeds, it is applied and not committed; continue that rung after the apply. A file with conflict markers is a 3-way apply left half resolved.',
    'The record may already carry a rung\'s fold. Before you fold, grep FACTS.md and the ledger (' + LEDGER + ' find with the row\'s words, and for each placeholder its claim) for its lines, and fold only what is missing: never a line or a row twice. A row closed already is not closed again (' + LEDGER + ' show N). The same holds for PLAN.md\'s entries and RECORD.md.',
    'Retry a git command that fails on index.lock.',
  ]
}

function recoverReview() {
  return [
    'You are in the main tree, ' + MAIN + ', with the gate running beside you or finished. A commit titled "Fold the review\'s corrections" after the gather\'s last commit is the earlier attempt\'s: then headBefore is that commit\'s parent, so that pathsOutsideExplorations covers both attempts\' corrections.',
    'Uncommitted edits under explorations/, or of a clause under Specification/ that a finding names, are the earlier attempt\'s corrections in progress: keep what is right and commit them with your own, in one more commit of the same title. Do not fix a finding twice. Never touch ' + GATE_OUT + '/ or ' + LOG_DIR + '/.',
  ]
}

function recoverMergedRepair(kind) {
  return [
    'You are in the main tree, ' + MAIN + ', and it need not be clean. Read git log --format="%h %s" ' + BASE + '..HEAD, git status --short, git diff --stat, ' + BATCH_DIR + '/JUDGE-' + kind + '.md and ' + BATCH_DIR + '/REPAIR-' + kind + '.md if it exists. A commit after the one that carries JUDGE-' + kind + '.md is the earlier attempt\'s repair, and uncommitted edits its repair in progress.',
    'Take the judge\'s instructions one at a time and check each against the tree: a step done is not done again. If the earlier attempt made its commit, what you finish goes in one more commit; headBefore is then the parent of its first commit, and a test run it captured under ' + LOG_DIR + '/repair-' + kind + '-tests/ on the tree as it still is stands, as does a run of the two stages under ' + stageRunDir(kind) + '/ whose log ends in EXIT= and that started on that tree. Do not push.',
    bgCheck(MAIN),
  ]
}

// The repair sent back for its two stages (stagesAgainRole): its own refresh and runs, after the repair's last commit.
function recoverStagesAgain(kind, repair) {
  const last = isHash(repair && repair.headAfter) ? repair.headAfter.trim() : null
  const D = stageRunDir(kind)
  return [
    'You are in the main tree, ' + MAIN + '. Read git log --format="%h %s" ' + BASE + '..HEAD and git status --short. ' + (last ? 'A commit after the repair\'s last, ' + last + ',' : 'A commit after the one that carries ' + BATCH_DIR + '/JUDGE-' + kind + '.md whose message says that no file of the original tree changes') + ' is the earlier attempt\'s refresh, and uncommitted edits under ' + TOOLS + '/checker-count/, ' + TOOLS + '/distance/ or of REPAIR-' + kind + '.md its refresh in progress: finish it in one commit, and refresh no copy, checksum or anchor twice; headBefore is then ' + (last || 'that commit\'s parent') + '.',
    'A run of a stage under ' + D + '/ whose log (distance-run.txt, count-run.txt) ends in EXIT= and is newer than HEAD\'s commit (git log -1 --format=%ci) is done: compare it, and do not run it again; one cut off runs again by the same command, with nothing beside it.',
    bgCheck(MAIN),
  ]
}

function recoverGate() {
  return [
    'You are in the main tree, ' + MAIN + '. The earlier attempt\'s logs are under ' + LOG_DIR + '/ and its outputs under ' + GATE_OUT + '/: ls -lt both. A log counts only if it is newer than the newest commit that touches a path outside explorations/ and .claude/ (git log -1 --format=%ci -- . ":(exclude)explorations" ":(exclude).claude").',
    bgCheck(MAIN),
    'A step whose log ends in EXIT=0 with BUILD SUCCESSFUL is done: do not run it again, and above all do not repeat step 2 once step 4 has finished, since its rm -rf ProjectFortress/TEST-RESULTS deletes the suites\' results. Step 3\'s copies stand only if both exist. The distance stage: when its log ends in EXIT= it finished; when not and a java DistanceMulti runs in ' + MAIN + ', it still runs; either way do not start it again. Only when its log has no EXIT= line and no such process runs, remove the log and start it again.',
    'Steps 5 to 9 write into summary.txt, step 5 anew and the later ones appending: continue at the first whose lines are not there; if one stopped partway, run again from step 5, so that no line lands twice (the distance stage itself is not run again for that, only its comparison, nor step 7 once its log ends in EXIT=: its lines are appended again from that log; a step 7 cut off partway runs again whole, by the same command, and builds the one library again only if its pristine copy lacks it).',
  ]
}

function recoverGateSuites(kind) {
  const KEEP = keptBefore(kind)
  return [
    'You are in the main tree, ' + MAIN + '. If ' + KEEP + '/ exists, the earlier attempt\'s step 1 kept the gate before you there: never copy over it again, and read the gate before\'s summary there, not in ' + GATE_OUT + '/, which step 5 rewrites. Never remove ProjectFortress/TEST-RESULTS.',
    bgCheck(MAIN),
    'A suite whose log in ' + LOG_DIR + '/ is newer than ' + KEEP + '/ and ends in its BUILD line and EXIT= is done: do not run it again. Remove an atomic-again.txt or suite-compiled-again.txt that a step left partway, and run that step again. Where your brief runs the checker count or the distance stage again, a table of it in ' + GATE_OUT + '/ newer than ' + KEEP + '/, with a #total row, is done; one whose run was cut off runs again by the same command. Where it takes a stage\'s run from a repair, copy it again whole. Step 5 writes the summary anew, so run it whole once the steps before it are done.',
  ]
}

function recoverCommit(held) {
  return [
    'You are in the main tree, ' + MAIN + '. Read git log --format="%h %s" ' + BASE + '..HEAD and git status --short. A commit titled "' + COMMIT_TITLE + '" is the earlier attempt\'s step 1: do not make it again, and finish what it left in one more commit. Lines "# repair-tests", "# repair-ungated", "# microgpt-walk" or "# microgpt-compiled" already in ' + GATE_DIR + '/summary.txt are the earlier attempt\'s: do not copy the gate\'s summary over the file again, and do not append them twice.',
    'If ' + MG_LOG + ' exists, step 0 was taken: do not start the check again; wait for it. If ' + MG_COMPILED_LOG + ' exists, step 0b was taken: do not start the compiled check again; wait for it.',
    held
      ? 'The push is held: a "Not pushed." paragraph in ' + BATCH_DIR + '/RECORD.md is the earlier attempt\'s; do not append it again. Push nothing.'
      : 'Check what is pushed: git rev-parse HEAD, then ' + PUSH_REFS + '. Where any of the three is short of HEAD, run step 3\'s one command again, whole, never one ref alone, as its retry does: a ref already at HEAD is left as it is. git worktree list and git branch --list "wip/*" show what step 4 has already removed.',
  ]
}

// ---------------------------------------------------------------------------
// The disk before the scatter (climb-batch-workflow.md, "The disk before the scatter"). The script
// cannot run a command, so one agent reads df -P and returns its output; the script reads the
// Available column of the line for /home/user and decides. Under the floor (DISK_FLOOR_G) the run
// stops before any rung starts: the coordinator frees disk and launches again. A launch, not a
// resume: a resume would return this reading from the journal.
// ---------------------------------------------------------------------------

const DISK_PATH = '/home/user'
const DISK_COMMAND = 'df -P ' + DISK_PATH
const DISK_SCHEMA = { type: 'object', properties: { dfOutput: { type: 'string', description: 'everything the command printed, word for word' } }, required: ['dfOutput'] }
const diskPrompt = () => 'You are the disk check of climb batch ' + BATCH + ' of the Fortress revival, which runs before any rung starts. Run this one command, alone, and nothing else: no skill, no file, no other command.\n\n    ' + DISK_COMMAND + '\n\nReturn in dfOutput everything it printed, word for word. Delete nothing and free nothing: the script reads the figure and decides.'
// The Available column, in 1024-blocks, of the line of df -P's output for the mount; null if no such line.
function dfAvailableKB(out) {
  for (const l of String(out || '').split('\n')) {
    const m = /^\S+\s+(\d+)\s+(\d+)\s+(\d+)\s+\d+%\s+(\/\S*)\s*$/.exec(l.trim())
    if (m) return { kb: Number(m[3]), line: l.trim() }
  }
  return null
}

// ---------------------------------------------------------------------------
// The run.
// ---------------------------------------------------------------------------

{
  const floorG = DISK_FLOOR_G.perRung * RUNGS.length + DISK_FLOOR_G.mainTree
  const floorText = floorG + ' G (' + DISK_FLOOR_G.perRung + ' G for each of the ' + RUNGS.length + ' rungs and ' + DISK_FLOOR_G.mainTree + ' G for the main tree)'
  const disk = await callAgent(diskPrompt(), { label: 'disk', phase: 'Disk', schema: DISK_SCHEMA, model: OPUS, effort: 'low' }, ['Nothing is left to take over: run the one command again and return its output.'])
  const read = dfAvailableKB(disk && disk.dfOutput)
  const relaunch = ' No rung has started. Free disk by the cloud-container skill\'s machine.md, "The disk allowance", then launch the batch again with the same args: a new launch, not resumeFromRunId, which would return this reading from the journal.'
  if (!read) throw new Error('Run stopped before the scatter: the disk check of ' + DISK_PATH + ' returned no line of ' + DISK_COMMAND + ' to read (' + JSON.stringify(String((disk && disk.dfOutput) || 'nothing').slice(0, 200)) + '), and the run needs ' + floorText + ' free.' + relaunch)
  const freeG = Math.round(read.kb / 1048576 * 10) / 10
  if (read.kb < floorG * 1048576) throw new Error('Run stopped before the scatter: ' + DISK_PATH + ' has ' + freeG + ' G free, under the floor of ' + floorText + '; ' + DISK_COMMAND + ' printed "' + read.line + '".' + relaunch)
  log('The disk: ' + DISK_PATH + ' has ' + freeG + ' G free, at or above the floor of ' + floorText + ' ("' + read.line + '")')
}

log('Climb batch ' + BATCH + ': ' + RUNGS.length + ' rungs (' + RUNGS.map(r => r.id).join(', ') + '), two agents at a time, the workers in the order '
    + SCATTER.map(r => r.id).join(', ') + '; each rung checked by a skeptic that fixes what it finds; then gather, review beside the gate, commit. Base ' + BASE + '.')

// A rung worker's call, its brief, options and recover lines: the scatter's first pass ('first'), and the
// continuation after a stop that a judge ruled none ('resume'). A worker whose branch lacks its files runs the
// same call again (rungFilesMissing).
function workerCall(rung, mode, stopJudge) {
  return mode === 'first'
    ? { prompt: head('rung worker') + rungRole(rung, 'first') + rungTail(rung, true),
        opts: { label: 'rung:' + rung.id, phase: 'Rung', schema: RUNG_SCHEMA, model: OPUS }, recovery: recoverRung(rung) }
    : { prompt: head('rung worker') + rungRole(rung, 'resume') + repairPrompt(rung, null, stopJudge, 'stop') + rungTail(rung, true),
        opts: { label: 'resume:' + rung.id, phase: 'Rung', schema: RUNG_SCHEMA, model: OPUS }, recovery: recoverRungRepair(rung) }
}

// A worker's REPORT.md and record.md are on its branch or nowhere: its result carries neither text, and no stage
// composes them (the journal fallback removed on 2026-12-08, at the curator's word: the comment "A rung's files
// come from its branch", above the gather's role). So a branch that lacks either at the worker's head is a fault
// of the rung, which the script reports as it reports a rung worker that returned nothing (callAgent): its
// skeptic finds the file missing first and returns at once, with the file in missing; the worker runs again as
// its next attempt, its head naming the file, and a skeptic after it; after ATTEMPTS attempts of the worker the
// run stops and decides nothing. A resume would return the skeptic's finding from the journal and stop again, so
// the stop names a new launch, as the disk check's does.
const rungFilesMissing = (verdict) => strings(verdict && verdict.missing)
const filesCause = (rung, missing, attempt) => 'ended without what the script reads: ' + (attempt === 2 ? 'it' : 'the last of them') + ' returned its result, but its branch lacked ' + missing.join(' and ') + ' at its head, as its skeptic found. The script, the skeptic and the gather read a rung\'s REPORT.md and record.md from its branch only, and no stage composes them, so that attempt counts as one that returned nothing. Before you return, write each file the branch lacks in explorations/compile-ladder/' + rung.slug + '/, as the brief\'s "What you write" says, from the branch, tmp/' + rung.slug + '/ and the earlier attempt\'s transcript, and commit and push it'
const FILES_NEXT = 'Launch the batch again with the same args once the cause is gone: a new launch, not resumeFromRunId, which would return the skeptic\'s finding from the journal and stop here again; its rung workers and skeptics take over the branches this launch pushed.'

const results = await pipeline(
  SCATTER,

  // Stage 1: the rung worker.
  (rung) => { const w = workerCall(rung, 'first'); return callAgent(w.prompt, w.opts, w.recovery, true) },

  // Stage 2: the skeptic, which fixes what it finds; a judge only on a contested fix, a refusal
  // or a worker's stop; one repair round only on the judge's word.
  async (worker, rung) => {
    let stopJudge = null
    let call = workerCall(rung, 'first')
    const out = (state, extra) => Object.assign({ rung: rung.id, slug: rung.slug, branch: rung.branch, state, stopJudge }, extra)
    if (!worker) return out('worker-died', { worker: null, verdict: null })

    if (worker.stopped) {
      log(rung.id + ' stopped: ' + (worker.stopReason || '(no reason given)') + '; the judge rules whether it is a step that cannot be undone')
      stopJudge = await callAgent(head('judge') + judgeRole('stop', rung, worker, null, null), Object.assign({
        label: 'judge:' + rung.id + ':stop', phase: 'Judge', schema: JUDGE_SCHEMA }, judgeTier(null)), recoverJudgeRung(rung, 'stop'), true)
      if (stopJudge.decision !== 'repair') return out('stopped', { worker, verdict: null, judge: stopJudge })
      call = workerCall(rung, 'resume', stopJudge)
      const resumed = await callAgent(call.prompt, call.opts, call.recovery, true)
      if (resumed.stopped || !resumed.landed) return out('stopped', { worker: resumed, verdict: null, judge: stopJudge })
      worker = resumed
    }

    let verdict = await callAgent(head('skeptic') + skepticRole(rung, worker), {
      label: 'skeptic:' + rung.id, phase: 'Skeptic', schema: SKEPTIC_SCHEMA, model: OPUS,
    }, recoverSkeptic(rung), true)
    // A branch that lacks the worker's REPORT.md or record.md: the worker's attempt counts as one that returned nothing.
    for (let missing = rungFilesMissing(verdict); missing.length; missing = rungFilesMissing(verdict)) {
      const role = call.opts.label
      const next = (attemptsOf[role] || 1) + 1
      const what = missing.join(' and ') + ' missing from its branch at the worker\'s head' + (isHash(verdict.headJudged) ? ', ' + verdict.headJudged.trim() : '')
      if (next > ATTEMPTS) throw stopRun(role + ' left ' + what + ', after ' + ATTEMPTS + ' attempts, as its skeptic found: a fault of the rung, read as a rung worker that returned nothing', FILES_NEXT)
      log(rung.id + ': its skeptic found ' + what + ': a fault of the rung, read as a worker that returned nothing; ' + role + ' runs again as attempt ' + next + ' of ' + ATTEMPTS + ', told to write ' + (missing.length > 1 ? 'them' : 'it') + ', and a skeptic after it')
      worker = await callAgent(call.prompt, call.opts, call.recovery, true, { attempt: next, cause: filesCause(rung, missing, next) })
      verdict = await callAgent(head('skeptic') + skepticRole(rung, worker), {
        label: 'skeptic:' + rung.id + ':attempt' + next, phase: 'Skeptic', schema: SKEPTIC_SCHEMA, model: OPUS,
      }, recoverSkeptic(rung), true)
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
    const decision = await callAgent(head('judge') + judgeRole(kind, rung, worker, verdict, null), Object.assign({
      label: 'judge:' + rung.id, phase: 'Judge', schema: JUDGE_SCHEMA }, judgeTier(stopJudge)), recoverJudgeRung(rung, kind), true)
    if (decision.decision === 'stands') return out('approved-after-ruling', { worker, verdict, judge: decision })
    if (decision.decision !== 'repair') return out(decision.decision === 'stop' ? 'stopped' : 'dropped', { worker, verdict, judge: decision })

    const repaired = await callAgent(head('rung worker') + rungRole(rung, 'repair') + repairPrompt(rung, verdict, decision, kind) + rungTail(rung, false), {
      label: 'repair:' + rung.id, phase: 'Rung', schema: RUNG_SCHEMA, model: OPUS,
    }, recoverRungRepair(rung), true)
    return out((repaired.landed && !repaired.stopped) ? 'approved-after-repair' : 'dropped', { worker: repaired, verdict, judge: decision, repaired: true })
  },
)

// A run stopped inside the scatter has a rung whose stage threw: nothing is read from it, so no
// rung is marked dropped, withheld or not landed, and the gather does not start.
if (runStop) throw stopRun()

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
// A gate step an approved rung brings (testSpecData with W), or one the last landed summary
// already carries, which the gate then runs from that batch on.
const joins = [].concat.apply([], approvedEntries.map(m => (m.gateJoins || []).map(j => j + ' (rung ' + m.id + ')')))
const specData = joins.some(j => /^testSpecData /.test(j))
  ? 'rung ' + joins.filter(j => /^testSpecData /.test(j)).map(j => j.replace(/^.*\(rung |\)$/g, '')).join(', ') + ' brings it into the gate in this batch (POSITIONS.md, "The specification\'s examples join the gate at zero red.")'
  : 'run it only if the last landed summary has a specdata/ row, which makes it a step of every gate after the batch that brought it'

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
const report = { batch: BATCH, base: BASE, rungs, checking }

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

const gather = await callAgent(head('gather') + gatherRole(approved, notLanded, rungItems), { label: 'gather', phase: 'Gather', schema: GATHER_SCHEMA, model: OPUS }, recoverGather())
report.gather = gather
routers.push(gather)
if (!gather || gather.unresolved) {
  log('Gather stopped: ' + ((gather && gather.summary) || 'agent died'))
  return finish({ landed: false, reason: 'gather unresolved' })
}
// A file that a rung's branch lacked at the gather, as after a repair round or in a rung that did not land: a fault
// of that rung, composed by no stage, logged and returned with the result.
const filesMissing = strings(gather.filesMissing)
if (filesMissing.length) {
  log('The gather found ' + filesMissing.length + ' file(s) missing on the rungs\' branches, each a fault of its rung and composed by no stage: ' + filesMissing.join('; '))
  report.filesMissing = filesMissing
}
if (batchFrom(gather) === BASE) log('The gather returned no headBefore: the commit stage reads every commit since the base for its check of footers and .claude/')
// The reserved points the gather listed in RECORD.md, each by its id (<rung>.reserved.<n>).
const reservedItems = (Array.isArray(gather.reservedFiled) ? gather.reservedFiled : [])
  .filter(e => e && typeof e.id === 'string' && e.id.trim() && typeof e.text === 'string').map(e => ({ id: e.id.trim(), text: e.text }))
mergedItems.push(...numbered('gather', gather.forCurator), ...reservedItems)
const reviewItems = rungItems.concat(numbered('gather', gather.forCurator), reservedItems)

// The commits each rung's branch holds after its worker's: the skeptic's fixes and a repair round,
// which the review reads, there being no second skeptic.
const checkingByRung = approved.map(r => ({ rung: r.rung, branch: r.branch, state: r.state,
  skepticFixes: (r.verdict && r.verdict.fixes) || [], rulings: (r.judge && r.judge.rulings) || [],
  repairRound: r.repaired ? { judgeInstructions: (r.judge && r.judge.instructions) || [], summary: (r.worker && r.worker.summary) || '' } : null }))

// The review beside the gate: the review reads and never builds, the gate builds and never reads
// the record; the gate commits nothing, so the two never commit at once.
const gateRun = callAgent(head('gate') + gateRole(expectedMoves, expectedChecker, specData, null, 'gate'), { label: 'gate', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS }, recoverGate())
gateRun.catch(() => null)
let review = await callAgent(head('merged-diff reviewer') + reviewRole(gather, 'review', reviewItems, checkingByRung), { label: 'review', phase: 'Review', schema: REVIEW_SCHEMA, model: OPUS }, recoverReview())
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
  reviewDecision = await callAgent(head('judge') + judgeRole('review', null, null, null, review), Object.assign({ label: 'judge:review', phase: 'Judge', schema: REVIEW_JUDGE_SCHEMA }, judgeTier(null)), recoverJudgeMain('review'), true)
  report.reviewJudge = reviewDecision
  mergedItems.push(...numbered('judge-review', reviewDecision && reviewDecision.forCurator))
}
let gate = await gateRun
report.gate = gate

const reviewPaths = strings(review && review.pathsOutsideExplorations)
const reviewGated = reviewPaths.map(repoPath).filter(gateReads)
const reviewUngated = ungatedOf(reviewPaths)
let gateIsStale = reviewGated.length > 0
const beside = []
if (gateIsStale) log('The review\'s corrections touched ' + reviewGated.length + ' path(s) the gate reads (' + reviewGated.join(', ') + '); the gate runs again')
else if (reviewUngated.length) log('The review\'s corrections touched ' + reviewUngated.length + ' path(s) outside explorations/ that no gate stage reads (' + reviewUngated.join(', ') + '); the gate stands, and the commit stage records why')
const redBeside = !!(gate && !gate.stopped && !gate.green && !gateIsStale)
let redAnswered = false
let suitesAfterReview = null   // the review's repair changed test files its runs did not answer for: those stages again
let suitesRan = null           // the last gate that ran only the stages a repair's test files or tools reach, for the commit stage
let takenAfterReview = []      // the review's repair's green runs of the two stages, which the whole gate after it takes
let stagesTaken = []           // the stage runs the last gate took from a repair, for the commit stage

if (reviewBlocks) {
  const decision = reviewDecision
  if (decision && decision.decision === 'land') {
    log('The review\'s judge ruled land: its ' + strings(decision.instructions).length + ' step(s) of tests and records go to the next batch, listed for the curator (' + BATCH_DIR + '/JUDGE-review.md); no repair runs')
    report.reviewRouted = { findings: routedFindings.concat(strings(review.blockingCode)), instructions: strings(decision.instructions), ruling: BATCH_DIR + '/JUDGE-review.md' }
    mergedItems.push(...numbered('judge-review-land', decision.instructions))
  } else if (!decision || decision.decision !== 'repair') {
    return finish({ landed: false, reason: 'review blocking, judge did not order a repair' })
  } else {
    report.repairReview = await callAgent(head('repair on the merged tree') + mergedRepairRole(decision, 'review', redBeside ? gate.failing : undefined, settleable(approved, review, {})), { label: 'repair:review', phase: 'Review', schema: MERGED_REPAIR_SCHEMA, model: OPUS }, recoverMergedRepair('review'))
    report.repairReview = await stagesAfterRepair('review', report.repairReview, 'Review')
    routers.push(report.repairReview)
    const rr = report.repairReview
    if (!rr || rr.stopped || rr.landed === false) {
      log('The review\'s repair ' + (!rr ? 'returned nothing' : rr.stopped ? 'stopped (' + (rr.stopReason || 'no reason given') + ')' : 'did not land') + ': its code finding(s) go to the next batch as review-unrepaired, listed for the curator; they do not hold the push')
      report.reviewUnrepaired = strings(review.blockingCode)
      mergedItems.push(...numbered('review-unrepaired', review.blockingCode))
    }
    const after = repairRerun(report.repairReview, reviewPaths, null, 'review')
    report.repairReviewRerun = after
    if (after.rerun) {
      log('After the review\'s repair the gate runs again' + (after.rerun === 'suites' ? ', only the stages its changes reach (' + partText(after) + '): ' : (after.taken.length ? ', taking ' + after.taken.map(t => STAGES[t.stage].name).join(' and ') + ' from the repair\'s runs on its last commit: ' : ': ')) + after.why)
      gateIsStale = true
      if (after.rerun === 'suites') suitesAfterReview = after
      else takenAfterReview = after.taken
    } else {
      const red = redBeside ? repairRerun(report.repairReview, reviewPaths, gate, 'review') : null
      if (red) report.repairReviewRed = red
      if (red && !red.rerun) {
        redAnswered = true
        log('The review\'s repair changed ' + red.why + ' and its runs answer the line(s) the gate beside the review was red on; the gate does not run again, and no gate judge or gate repair runs')
        beside.push({ kind: 'review', runs: red.runs, answered: red.answered, ungated: red.ungated, commits: (rr.headBefore || '?') + '..' + (rr.headAfter || '?') })
      } else {
        if (red) log('The gate beside the review was red, and the review\'s repair does not answer it (' + red.why + '); the gate judge rules on it')
        if (strings(rr && rr.pathsChanged).length) {
          log('The review\'s repair changed ' + after.why + '; the gate does not run again and its tables stand')
          beside.push({ kind: 'review', runs: after.runs, answered: [], ungated: after.ungated, commits: (rr.headBefore || '?') + '..' + (rr.headAfter || '?') })
        }
      }
      gateIsStale = false
    }
  }
}

if (!gateIsStale && reviewUngated.length && !beside.some(b => b.kind === 'review')) {
  beside.push({ kind: 'review-corrections', runs: [], answered: [], ungated: reviewUngated, commits: ((review && review.headBefore) || '?') + '..' + ((review && review.headAfter) || '?') })
}

if (gateIsStale || !gate) {
  if (suitesAfterReview && gate && !gate.stopped) {
    gate = await callAgent(head('gate') + gateSuitesRole(suitesAfterReview, 'review', expectedMoves), { label: 'gate:' + partLabel(suitesAfterReview) + '-after-review', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS }, recoverGateSuites('review'))
    report.gateSuitesAfterReview = gate
    suitesRan = suitesAfterReview
    stagesTaken = suitesAfterReview.taken || []
  } else {
    gate = await callAgent(head('gate') + gateRole(expectedMoves, expectedChecker, specData, takenAfterReview, 'gate:after-review'), { label: 'gate:after-review', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS }, recoverGate())
    stagesTaken = takenAfterReview
    report.gateAfterReview = gate
  }
  beside.length = 0
}

if (!gate || gate.stopped) return finish({ landed: false, reason: 'gate could not run' })
if (!gate.green && !redAnswered) {
  log('Gate red: ' + strings(gate.failing).length + ' failing; the judge diagnoses on the merged tree')
  const decision = await callAgent(head('judge') + judgeRole('gate', null, null, null, gate), Object.assign({ label: 'judge:gate', phase: 'Judge', schema: GATE_JUDGE_SCHEMA }, judgeTier(report.reviewJudge)), recoverJudgeMain('gate'), true)
  report.gateJudge = decision
  mergedItems.push(...numbered('judge-gate', decision && decision.forCurator))
  if (decision.decision !== 'repair') return finish({ landed: false, reason: 'gate red, judge did not order a repair' })
  report.repairGate = await callAgent(head('repair on the merged tree') + mergedRepairRole(decision, 'gate', gate.failing, settleable(approved, review, { 'repair:review': report.repairReview })), { label: 'repair:gate', phase: 'Gate', schema: MERGED_REPAIR_SCHEMA, model: OPUS }, recoverMergedRepair('gate'))
  report.repairGate = await stagesAfterRepair('gate', report.repairGate, 'Gate')
  routers.push(report.repairGate)
  const after = repairRerun(report.repairGate, [], gate, 'gate')
  report.repairGateRerun = after
  if (after.rerun) {
    const only = after.rerun === 'suites'
    log('After the gate\'s repair the gate runs again' + (only ? ', only the stages its changes reach (' + partText(after) + '): ' : (after.taken.length ? ', taking ' + after.taken.map(t => STAGES[t.stage].name).join(' and ') + ' from the repair\'s runs on its last commit: ' : ': ')) + after.why)
    gate = await callAgent(head('gate') + (only ? gateSuitesRole(after, 'gate', expectedMoves) : gateRole(expectedMoves, expectedChecker, specData, after.taken, 'gate2')),
      { label: only ? 'gate2:' + partLabel(after) : 'gate2', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS }, only ? recoverGateSuites('gate') : recoverGate())
    stagesTaken = after.taken || []
    report.gate2 = gate
    suitesRan = only ? after : null
    beside.length = 0
    if (!gate || !gate.green) {
      log('Gate red after one repair: the batch stops here, nothing pushed')
      return finish({ landed: false, reason: 'gate red twice' })
    }
  } else {
    log('The gate\'s repair changed ' + after.why + ' and its runs answer the line(s) the gate was red on; the gate does not run again and its tables stand beside the runs')
    beside.push({ kind: 'gate', runs: after.runs, answered: after.answered, ungated: after.ungated, commits: ((report.repairGate && report.repairGate.headBefore) || '?') + '..' + ((report.repairGate && report.repairGate.headAfter) || '?') })
  }
}

const notInPlan = curatorStatus().filter(i => !i.inPlan)
if (notInPlan.length) log('Items for the curator not in PLAN.md, for the coordinator: ' + notInPlan.map(i => i.id).join(', ')
    + ((gather && Array.isArray(gather.curatorUnrouted) && gather.curatorUnrouted.length) ? '; the gather says why: ' + gather.curatorUnrouted.map(u => u && (u.id + ': ' + u.why)).join('; ') : ''))

const mergedRepairs = { 'repair:review': report.repairReview, 'repair:gate': report.repairGate }
const heldBy = pushHeldBy(approved, review, mergedRepairs)
const holdsSettled = holdsSettledBy(approved, review, mergedRepairs)
if (holdsSettled.length) log('Settled by a repair on the merged tree, so no longer holding the push: ' + holdsSettled.join('; '))
if (heldBy.length) log('Push held: ' + heldBy.length + ' step(s) that cannot be undone or still act against a decision on record: ' + heldBy.join('; '))
const commit = await callAgent(head('commit') + commitRole(gather, gate, heldBy, beside, suitesRan, mergedRepairs, stagesTaken), { label: 'commit', phase: 'Commit', schema: COMMIT_SCHEMA, model: OPUS }, recoverCommit(heldBy.length > 0))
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
// The compiled check of the same three programs on the one library (step 0b) is report-only: where its lines do not show
// all three passing, the item names each failing program's first wall, as its rc= line gives it, and holds nothing.
if (commit && !mgPassed(commit.microgptCompiled)) mergedItems.push(...numbered('microgpt-compiled', ['The compiled microGPT check on the landed tree, on the one library, did not show all three quick programs passing; each failing program\'s first wall is the wall: segment of its rc= line: ' + ((commit.microgptCompiled || '').trim() || 'no lines returned')]))
return finish({ landed: !!(commit && commit.pushed && commit.pushed.length), pushHeld: heldBy.length > 0, heldBy, holdsSettled, besideGate: beside, microgptWalk: commit && commit.microgptWalk, microgptCompiled: commit && commit.microgptCompiled })
