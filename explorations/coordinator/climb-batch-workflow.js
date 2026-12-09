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
// The shape since the redesign of 2026-10-08: each rung's worker does the rung test first;
// its skeptic checks it and fixes what it finds, test first; a judge rules only on a fix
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
  description: 'One batch of Fortress compile-ladder rungs in seeded worktrees: each rung done test first by its worker and checked by a skeptic that fixes what it finds, a judge only on a contested fix or a refusal; gathered onto main, reviewed beside one gate, landed and pushed; its revival-change material left in the batch record for the skill writer',
  phases: [
    { title: 'Disk', detail: 'df -P /home/user read before the scatter; under the floor of 1.5 G a rung and 4 G for the main tree, the run stops before any rung starts' },
    { title: 'Rung', detail: 'the rung done test first in its own seeded worktree, committed and pushed to its wip/ branch as it goes' },
    { title: 'Skeptic', detail: 'the rung checked by reading and by programs of its own on the old and new code; what it finds it fixes, test first, and it marks a fix contested when nothing on record settles it' },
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
// Generated by explorations/compile-ladder/plan-39/manifest/gen39.py --run 3 from
// CLIMB-BATCH-39.md (section 4, each rung's section word for word; section 1, the
// manifest fields; section 6, the intro of run 3) and the briefings of lists39.py; check39.js checks it.
// The record holds four runs: climb batch 39 (rungs G, P, L, K), 39b (S, N, W, B), 39c (D, O, T, V) and 39d (E, C, H, A).
// Climb batch 39c: rungs D, O, T, V, the manifest's order; none lands only with another.
// Per rung: id, slug, path, branch, expectedMinutes (the scatter's start order only),
// writesState, testIsStage, gateJoins (a gate step the rung brings), blurb (one line
// for the batch table), section (the rung's section of the record, read by every role
// on the rung), pointsToReport, briefing and reasons (the facts-extract.sh keys the
// worker reads first, each with its reason; of section 3's forks, the record's one
// key, "Forks the batch takes" whole, for every rung), checks (the sub-list the
// skeptic, a judge and a repair round read), expectedMoves (programs declared to leave
// the gate's compiled list, none here), and the optional landsOnlyWith, expectedCheckerCount and
// expectedCheckerCrash: no rung lands only with another (section 1's common fields),
// and none declares a checker count or a crash (the count is reported).
// No rung brings a gate step: every new or promoted test is in a gated folder.
// Every string here is ASCII: the record's sections hold no other character.
// No value is set at launch. The base and the base build are args.base and
// args.baseBuild. At most two agents run at once on this box, FIFO (FACTS.md, "The
// Workflow harness runs two agents at once on this box"); the scatter starts the
// longest expected worker first.
// ===========================================================================

const BATCH = '39c'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-39.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-39/manifest/lists39.py'

const D_SECTION = [
"**The mission.** Run 3's code-generator rung, on run 2's landed tree. Compiled code calls BaseTask.inATransaction() before every read and write of a mutable local, a top-level variable or a var field, outside atomic too: 64 % of a loop over an array with mutable locals (R-641). Review-queue item 635, answered on 2026-12-08: the code generator drops the check on a mutable local that no closure, local function or task captures, by the transaction-check review's way 2, since one thread alone reaches such a local and a block undoes only what existed before it began (basic/expressions/atomic.tex:63-67); a local that a task captures keeps the check until item 510. A numeral at a place whose type names a type parameter calls its coercion at each evaluation, where P-176 makes one value for each instance (R-957, item 450). A size of 2^31 or more read as a value raises a java.lang.Error that no catch sees, where the rule makes it a ZZ32 that raises IntegerOverflow where the value is made (R-962, items 34 and 461). A generic varargs call whose numerals meet at ZZ64 raises CastError (R-1329), which the audit expected rung N's meeting rule to close. And R-1130 records no defect today: it closes (the curator's list).",
"",
"Two more came at run 2's landing, by the curator's word of 15:07:33 UTC on 2026-12-09: \"so let's make it the next one, run 3, if possible. And if not, then the very next one.\" The code generator meets the candidates of a narrowing bridge in a HashSet whose order follows the JVM's identity hashes, and of two candidates neither below the other it keeps the first that it meets (compiler/codegen/CodeGen.java:1574-1577, over useful/MultiMap.java:142-145), so two compiles of one source can bridge one descriptor to two methods (R-996). So LeftRange2D's atMost at Range's descriptor calls the abstract method and dies on one compile, and runs Range2D's body on another: that took tests/Array2SliceAtNonzeroBase.fss off the compiled list at run 2's gate (reviews/batch-39b-review.md, section 6). The order alone does not bring the program back: by place, BoundedRange's abstract atMost in Library/FortressLibrary.fsi comes first, and the bridge would die on every compile. That is the library's own defect, R-1280: LeftRange2D and RightRange2D inherit BoundedRange's abstract every and atMost (Library/FortressLibrary.fsi:2406-2407) and define them only by Range2D's bodies (Library/RangeInternals.fss:221, :266), whose return types are no BoundedRange and no FullRange, where an object defines each abstract method that it inherits, at a return type below the abstract one's (Specification/basic/traits.tex:640-645, :678-679). So this rung also gives those ranges their own declarations, in the library's way for scalar ranges, and the program rejoins the list, passing on every compile.",
"",
"**The decisions this rung builds.** P-176; P-40; P-161; P-173; P-180; P-103, a listed program's own verdict as the check. Section 3's forks X3, D1 and D2.",
"",
"**What you build, in order.** Lines are cited at 2f1b01c2d1, run 2's landing, where rung S edited CodeGen.java and MethodInstantiater.java; find each place by its member too.",
"1. **R-641, the check on a local that nothing captures** (fork D1). The tests: compiler_tests/LocalRevertsInAtomicCompiled.fss with its .test, a mutable local declared outside an atomic block and written inside it, which reverts on abort and on an exception, and one written by the arms of a parallel for inside the block; it passes on the base and must pass after, the way's guard. The check's absence is shown by the bytecode: javap -c on a compiled loop over an array with mutable locals, a call of inATransaction at each access on the base and none at an uncaptured local's after, quoted in record.md, and, where it can be written in an hour, kept in a JUnit test that reads the compiled class for the call, as MethodSizeJUTest reads the build, the gated form that P-102 asks for; and the probe explorations/perf-probes/transactions/run.sh before and after, its two loops' figures reported. The fix, way 2 of reviews/transaction-checks-ways-2026-11-17.md: CodeGen keeps the depth of the atomic blocks that it is inside, around forAtomicBlock; LocalMutableVar (compiler/codegen/VarCodeGen.java:464) records the depth at its declaration; an access outside every block of its own method is the plain cell access with no check, an access inside a block that does not enclose the declaration goes to the transaction with no check, and a local declared inside the block is plain. A local that a task arm or a closure captures keeps today's code (MutableTaskVarCodeGen, :622). After the fix, run in one ladder.sh call the ladder programs whose compiled mutable locals it reaches, L03Dot, W01ParFor, W03Parse and W03bParseNoRange (compile-ladder/plan-39/probes/ladder-after-run-2.md, section 5): each runs before, and must run and print what walk prints after.",
"2. **R-957, a numeral's one value at a generic place.** The test: promote compiler_tests/XXXNumeralGenericPlaceCompiled. The fix: numeralCoercionSiteDesc (compiler/codegen/CodeGen.java:8976) leaves a place whose type names a type parameter to emitNumeralCoercionCall (:9177) at each evaluation; hold its value in a static field of each instantiated class, made once, as the component class holds one field for a place whose type names none (F-347).",
"3. **R-962, a size read as a value.** The test: compiler_tests/SizeAsValueOverflowCompiled.fss with its .test, the row's sz64[\\nat k\\](b: Box[\\k\\]): ZZ64 = k at Box[\\2147483648\\](0) inside a try whose catch takes IntegerOverflow, red on the base by the uncaught java.lang.Error. The fix: the class loader stamps a size read as a value as FZZ32.makeSize of its digits (runtimeSystem/MethodInstantiater.java:236-246), which throws past 31 bits (compiler/runtimeValues/FZZ32.java:33); raise the library's IntegerOverflow there, where the value is made (P-161). The checker's static refusal, where it knows the size, is rung C's in run 4; walk's ZZ64 is R-387's, which waits for walk's use of the checker's types.",
"4. **R-1329, a generic varargs call of numerals at ZZ64.** The test: one_library_tests/OneLibraryVarargsNumeralsWide.fss with its .test, the audit's walk/NpVarargsWide.fss compiled, vg(\"c\", 1, 3000000000) asserting the ZZ64 values. Run it first on run 2's landed tree: where N's meeting rule closes it, the row closes with this test; else trace the CastError to its site in the code generator and fix it there where small (fork X3).",
"5. **R-1130, closed.** On run 2's landed build, compile tests/OverloadSingleParamUnbounded.fss eight times into a copy of the caches that holds no analyzed entry of the api Executable, the row's own condition; where its asserts pass each time, report the row's close with those runs as its evidence, by the ledger's nearest form. A bisect for the commit that cured it is not wanted unless a run fails (the curator's list; reviews/batch-38c-review.md, Part 1, finding 1).",
"6. **R-996's probe of ties,** before any edit of the ranges or of the bridge pass (JUDGE-review.md, instruction 5). A temporary print in narrowingBridges (CodeGen.java:1548-1587) of each type, name and descriptor where two candidates of a bridge meet with neither return type below the other, with each candidate's declaring trait and place; one build and one compile of the one library's components; the print taken out again, never committed. Quote what it prints in record.md. LeftRange2D's and RightRange2D's atMost should be among it; step 7 takes each range class that it prints, of rank 2 or 3. Each other type that it prints is a library case of R-1280's kind: give for each the declaration that step 8's order takes. Where that is an abstract declaration, the class's bridge dies on every compile after step 8, where today it dies on some. Where the class is a range of the shape that step 7 repairs, and its own declaration is as small, repair it in step 7 under R-1280 and say so. Else file it as a row of its own in record.md (NEW-D-<n>), with a test where a program reaches it, and name the programs of the compiled list (compile-ladder/gate/suite-compiled.tsv) that reach it, by their text; before step 8's commit, run those through tools/suite-compiled/run.sh on a list of them in your brief's step 10's form, under the one library. One that runs on the base and dies on your tree shows that the order's fix reaches past your section (fork X3): leave step 8 uncommitted, report R-996 not small, with the class and the program, and the order goes to climb batch 40, the fallback of his word, since no rung lands a change that makes a listed program die on every compile (P-103, the gate's step 7). Each such program is a reserved point.",
"7. **R-1280, the ranges' own declarations** (fork D2). The test: a run pair in one_library_tests/, XXXOneLibraryRunRangeAtMost.fss with its .test (run, run_out_contains=REACHED) and OneLibraryRunRangeAtMostLink.test, in the form of XXXOneLibraryRunRangeEvery.fss and its two .test files: println(\"REACHED\"), then ((0,0)#).atMost(2,1), whose receiver is a LeftRange[\\(ZZ32,ZZ32)\\] (Library/FortressLibrary.fsi:2466), so that the call names BoundedRange's descriptor and dies on every compile; its bounds and extent asserted as walk answers them (basic/expressions/ranges.tex, \"Ranges\"). It fails compiled, the link passing and the run dying after REACHED, and passes under walk. The fix follows the library's way for scalar ranges: BoundedScalarRange declares every(s:ZZ32): BoundedScalarRange and atMost(n:ZZ32): FullScalarRange (Library/RangeInternals.fss:594-595), and its objects give the bodies (:699, :707, :868, :876, :1061). So BoundedRange2D (:646) declares every(s_i:ZZ32, s_j:ZZ32): BoundedRange2D and atMost(n_i:ZZ32, n_j:ZZ32): FullRange2D, and LeftRange2D (:749), RightRange2D (:919) and FullRange2D (:1131) give combine2D(self.range1.every(s_i), self.range2.every(s_j)) and combine2D(self.range1.atMost(n_i), self.range2.atMost(n_j)), whose combine2D answers a BoundedRange2D at two BoundedScalarRanges (:643) and a FullRange2D at two FullScalarRanges (:1648); then BoundedRange3D (:659), LeftRange3D (:794), RightRange3D (:964) and FullRange3D (:1197) alike, where step 6 prints them, else a row in record.md if they are not small. Each new declaration lies below both inherited ones, so the bridge pass has one narrowest candidate and no tie. After the library's rebuild: the new pair and XXXOneLibraryRunRangeEvery pass compiled and are promoted; javap -p -c of the new RangeInternals$LeftRange2D.class shows atMost at Range's and at BoundedRange's descriptors forwarding to the new declaration, quoted in record.md; walk's programs of ranges pass through harness-one.sh, since walk runs the one library; and tests/Array2SliceAtNonzeroBase.fss rejoins the compiled list by your brief's step 10, the interpreter's suite on the compiled path, its line under one in compile-ladder/gate/suite-compiled.tsv, its pass no draw, since its class has no tie left. Say whether the compiled checker accepted LeftRange2D as it stood (the count stage's total says that it did), against traits.tex:640-645, which asks of an object a body at each inherited abstract declaration's parameter type, as Range2D's atMost at (ZZ32, ZZ32) gives, and :678-679, which asks the defining declaration's return type below the abstract one's, where Range2D is not below FullRange; where the text asks a refusal, file a row with its compiled XXX test (JUDGE-review.md, instruction 4, which cites the first lines alone).",
"8. **R-996, a bridge's candidates in their declarations' places** (fork D2). The test first, failing on the base: it shows both draws, by the identity-hash mode of R-996's reproducer (-XX:+UnlockExperimentalVMOptions -XX:hashCode=0 beside the default) or by reading the order in which narrowingBridges meets the candidates; a test that one draw passes on the base is no test of this row. Its tie is a program's own, two traits whose declarations of one name at one parameter type have return types neither below the other, since step 7 takes the ranges' tie away. The fix: narrowingBridges (CodeGen.java:1548-1587) takes the candidates in their declarations' places, file then line then column, as the checker takes a tie's candidates (F-408), so that the bridge it keeps at a tie is the same on every compile; useful/MultiMap.java, which much else reads, stays. Read the passes beside it that choose among the same candidates, laterSupertraitBridges among them (CodeGen.java:1364-1372), and give each the same order where it chooses at a tie. Where two compiles still differ only in bytes that change no method a call reaches, as the order of a class's methods (F-354), report it with R-996's whole new line rather than widen the fix (fork X3). Then check the distance stage's patch tools against your hunks of CodeGen.java, a file that it anchors: python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress tmp/rung-compiled-transaction-numerals/shadow-src && python3 explorations/coordinator/tools/distance/add-patch.py tmp/rung-compiled-transaction-numerals/shadow-src; refresh in the tool each anchor that no longer matches once (JUDGE-review.md, instruction 5).",
"9. **The stages** once on your final tree, since the library's ranges change what they read and CodeGen.java is a file that the distance stage anchors.",
"10. **The whole tracks once,** ant testQuick, ant testOneLibrary and ant testSystem, on your final code: walk runs the library's ranges too.",
"",
"**The stages.** Both, once, on your final tree, after your last commit, the distance stage's patch tools checked against your hunks first (step 8). The count and the distance must stay at 0, #crash none; a site of the library that the ranges' new declarations change is a point to report.",
"",
"**Rows.** The gather closes each fixed row through ledger.py close: 641, 957, 962, 1329, 1130 and 1280, and 996 where its whole claim closes, else its whole new line. For your list under P-180: R-1368, R-1369 and R-1371, filed by run 2's skeptic of S, are the compiled path's opened sizes in your files (a dotted call at a pair's elements on a generic trait instantiated at the pair; a value returned at a size that its call opens; a tuple array at such a size): read each at its site far enough to say why it stays; you fix none of them (fork X3), their home climb batch 40's code-generator line. The open rows of Library/RangeInternals.fss beside R-1280 are section 5's.",
"",
"**Specification.** grep -rn '~641\\b\\|~957\\b\\|~962\\b\\|~1329\\b\\|~1130\\b\\|~996\\b\\|~1280\\b' Specification --include=*.tex prints appendices/changes.tex:2314 (R-962), :5712 (R-957) and :5715 (R-962), and basic/expressions/ranges.tex:59 (R-962), on run 2's landing: for each, say whether your change makes it false and give the words that make it true. Edit no file of the specification; rung A rewrites them in run 4.",
"",
"**For the landing.** FACTS entries that name your rows: F-12, F-358 and F-374 (R-641), F-347 (R-957), F-129 and F-140 (R-962), F-443 and F-455 (R-996 and R-1280), F-354 (R-996), and F-232, whose sentence that no choice among declarations follows the identity hashes the bridge pass's tie makes false until your fix, as climb batch 39b's judges asked (JUDGE-review.md, instruction 5). Quote in record.md each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** compiler/codegen/VarCodeGen.java; compiler/codegen/CodeGen.java (the depth of atomic blocks, numeralCoercionSiteDesc, emitNumeralCoercionCall, R-1329's site, narrowingBridges and the passes beside it that choose at a tie); compiler/codegen/FreeVariables.java where R-641 reads a capture; runtimeSystem/MethodInstantiater.java, runtimeSystem/InstantiatingClassloader.java where R-957's field needs it, compiler/runtimeValues/FZZ32.java; Library/RangeInternals.fss (the every and atMost of the bounded ranges of rank 2 and 3 only); the program's line in compile-ladder/gate/suite-compiled.tsv; explorations/coordinator/tools/distance/shadow-patch.py and add-patch.py where your hunks moved an anchor; your tests and the tests promoted. Not: the checker, rung O's; walk's code, rungs T's and V's; the library beyond those ranges; useful/MultiMap.java; the specification; microGPT.",
"",
"**Reserved points.** A model line: none; microGPT's compiled kernels lose the checks at their uncaptured locals, which no program of the gate times. A program of the compiled tracks whose verdict changes, besides your tests; a program of the compiled list that step 8's order makes die, which step 6's list names; a walk test of ranges whose verdict changes.",
"",
"**Overlaps by file.** None of the code, the library or the tests; rung V changes other lines of compile-ladder/gate/suite-compiled.tsv, a list of the gate, which the gather merges, as it merged run 2's S and B there.",
].join('\n')

const O_SECTION = [
"**The mission.** Run 3's checker rung. Five answers of the review queue's triage of 2026-12-08 and one item of the curator's list are settled defects of the checker's overloading. Two generic declarations whose type parameters' bounds exclude are refused, though no instance is Bottom (item 9, R-786). An object that reaches a self-typed generic trait's method along two paths, one through a trait that declares it again, is refused (item 559, R-1037). A where condition on a function's own static parameter is read as no bound, against P-151 (R-871; walk's half, R-1314, is rung V's). A call whose most specific declaration has a size that the call cannot fix passes over it to a wider one, where P-40 refuses it (item 460, R-446). A call with a numeral among operands of other declared types does not run the most specific declaration that the default fits, which the library's strToFloat met at 10^k and avoids with a typed base, ten: ZZ = 10 (item 455, P-46). And ExclusionOracle, which no code constructs, goes with its imports.",
"",
"**The decisions this rung builds.** P-46; P-48; P-40; P-151; P-157; P-181; P-180. Section 3's forks X3 and O1.",
"",
"**What you build, in order.** Lines are cited at 2f1b01c2d1, run 2's landing, where rung N rewrote the numeral functions of impls/Functionals.scala; find each place by its member and its words too.",
"1. **R-786, bounds that exclude.** The test: promote compiler_tests/XXXExclusionExcludingBoundsBox. The fix: the reduction makes of the two parameters one bounded by both, and its exclusion test reads Box[\\Bottom\\] as an instance (the row; scala_src/overloading/OverloadingOracle.scala:367 calls meetEmptyWithBounds, scala_src/types/TypeSchemaAnalyzer.scala:563-568); read a parameter whose bounds meet only at Bottom as one that no instance has, since no instance is Bottom (P-48; Papers/Variance/rules.tex:159).",
"2. **R-1037, a method redeclared on a second path.** The test: compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.fss with its .test, the row's generic form, beside TraitMethodDiamondRedeclaredCompiled, which gates the plain one; refused on the base, 'There are multiple declarations of m with the same parameter type'. The fix: the check at scala_src/typechecker/OverloadingChecker.scala:329 reads the declaration of the lower trait as strictly more specific by its receiver, as it does for the plain form (basic/traits.tex:584-590; item 559).",
"3. **R-871, a where-bounded static parameter.** The tests: compiler_tests/WhereBoundOverloadCompiled.fss with its .test, the row's pick and h pairs written with where, each given its header twin's verdict; and compiler_tests/WhereBoundBesideUnboundedCompiled.fss with its .test, R-1314's pair, f[\\T\\](x: T): ZZ32 where { T extends A } beside f[\\U\\](x: U): ZZ32, accepted and run; red on the base. The fix: the overloading check reads a where condition on a function's own static parameter as its bound, where it reads a header's (P-151).",
"4. **R-446, a size the call cannot fix.** The test: compiler_tests/SizedArmUnfixableRefused.fss with a .test keyed on the refusal, the row's ee(5) beside ee(x: Any). The fix: the retry at the end of the argument check (impls/Functionals.scala:285-291, under \"A declaration that only a numeral's default at a parameter of its default type made applicable\") passes over the sized declaration; refuse the call instead, as the check of an unfixed size does further on (:1202), since by P-46 the numeral's most specific declaration is the sized one. Run the row's ee(a), for a: Any, once after and report what it gives; the row closes only where both forms meet P-40 (fork X3).",
"5. **Item 455, a numeral's tie.** The test: one_library_tests/OneLibraryNumeralPowerTie.fss with its .test, k: ZZ32 = 3 and x = 10^k, asserting a ZZ32 1000, red on the base. The fix: the rule for a tie of a call with a numeral argument (impls/Functionals.scala, its comment \"A tie of a call with a numeral argument\", :1216) acts wherever the numeral's default fits an applicable declaration (P-46), not only where the other operands' declared types are equal. Leave strToFloat's base as run 1's rung L leaves it: it is typed ZZ, not ZZ32 (ten: ZZ = 10, Library/FortressLibrary.fss:4918 at run 2's landing), and the exact sum of a 17-digit mantissa, which tests/StrToFloatWalk.fss asserts, needs ZZ's power, where 10^k under this fix runs ZZ32's and overflows; the triage's \"ZZ32 base\" misread it. Then run W03Parse and W03bParseNoRange in one ladder.sh call: each writes 10.0^e10 for an e10 of type ZZ32 (W03Parse.fss:28-30, W03bParseNoRange.fss:33-35), the kind of place that this fix changes; each runs on both paths before (compile-ladder/plan-39/probes/ladder-after-run-2.md, section 5), and must run and print what walk prints after.",
"6. **R-1373 and R-1381, for your list under P-180, after a trace.** Two rows of impls/Functionals.scala filed after the planner's read. R-1373: numeralMeeting keeps a numeral's own type in an untyped join, or at a type parameter, beside a value whose type neither takes the numeral nor lies below its default. R-1381: the checker accepts q: QQ = idg(0.5) and u: NN32 = idg(5) for idg[\\T\\](x: T): T; its site, read in the code and not traced by a run, is checkApplicableWithCoercion (:310), whose byDefault (:378) gives no numeral its default wherever the call has an expected type, and whose constraint (:404) bounds the return type's whole-type parameter by that type, where basic/inference.tex:75-77 lets the expected type fix only a parameter that the return type mentions other than as its whole type (P-173). Trace each at its site. Where its fix is small and lies in the members that your steps edit, take it here, its test first and its own commit; else list it with its reason, its home PLAN's checker line (fork X3).",
"7. **ExclusionOracle deleted.** No code constructs it: delete scala_src/typechecker/ExclusionOracle.scala, its imports at compiler/StaticChecker.java:43 and scala_src/overloading/OverloadingJUTest.scala:20, and the import in the count stage's shadow copy, explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java. A deletion of code that nothing runs has no test of its own; the build and the whole tracks are its check.",
"8. **The stages** once on your final tree, and the checker's timing before and after (P-148).",
"9. **The whole tracks once,** ant testQuick and ant testOneLibrary, on your final code.",
"",
"**The stages.** Both, once, on your final tree, after your last commit, the count stage built from its shadow copy as you leave it. The count and the distance must stay at 0, #crash none; a pair of the library's declarations that the check now refuses or accepts otherwise is a point to report.",
"",
"**Rows.** The gather closes each fixed row through ledger.py close: 786, 1037, 871 and 446, and 1373 and 1381 where step 6 takes them. R-1366, the checker's crash at an opr static parameter, passes through TypeSchemaAnalyzer and OverloadingOracle and crashes in SNodeUtil.alphaRenameTypeSchema, which you do not edit: list it so under P-180.",
"",
"**Specification.** grep -rn '~786\\b\\|~1037\\b\\|~871\\b\\|~446\\b' Specification --include=*.tex prints appendices/changes.tex:3283 (R-786) and :6889 (R-446) on run 2's landing: for each, say whether your change makes it false and give the words that make it true; and the overloading chapter's \"Passages not yet revised\", which lists item 9's question. Edit no file of the specification; rung A rewrites them in run 4.",
"",
"**For the landing.** FACTS entries that name your rows: F-258 and F-277 (R-786), F-372 (R-1037), F-27 and F-446 (R-871), F-69 (R-446). Quote in record.md each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** scala_src/typechecker/OverloadingChecker.scala, scala_src/overloading/OverloadingOracle.scala, scala_src/types/TypeSchemaAnalyzer.scala, scala_src/typechecker/impls/Functionals.scala, scala_src/typechecker/ExclusionOracle.scala (deleted), compiler/StaticChecker.java, scala_src/overloading/OverloadingJUTest.scala, the count stage's shadow copy of StaticChecker.java; your tests and the test promoted. Not: the library, strToFloat's base among it; the checker's files of declarations, rung C's in run 4; walk, rungs T's and V's; the code generator, D's; microGPT.",
"",
"**Reserved points.** A model line: none. A program of the compiled tracks that the checker now accepts or refuses, besides your tests.",
"",
"**Overlaps by file.** None.",
].join('\n')

const T_SECTION = [
"**The mission.** Run 3's walk rung for transactions, the other half of review-queue item 635, answered on 2026-12-08, widened to walk at 09:3x UTC: \"we are fixing work for correctness and we know how to do the same thing where we would not check atomic transactions on local objects ... it seems like it goes together and can be fixed together, made correct and faster at the same time\". An atomic block does not answer at its commit for what a nested block read, so the commits of other blocks in between are lost (R-985). tryatomic inside an atomic block runs as plain code of the enclosing transaction, so that block's implicit threads lose updates through it (R-952). And walk keeps its transaction bookkeeping at every mutable local, where a local that no closure, local function or task captures is reached by one thread only: skip it for such locals, marked by a pass at load, as rung D's way 2 does for the code generator. A local that a task captures keeps it until item 510.",
"",
"**The decisions this rung builds.** P-125; P-180. Section 3's forks X3 and T1.",
"",
"**What you build, in order.** Each test runs at the suites' four threads (P-125); a race that a test shows in most runs is reported with its count of runs. Lines are cited at 2f1b01c2d1, run 2's landing, where rung W edited Evaluator.java; find each place by its member too.",
"1. **R-985, a nested block's reads.** The test: promote tests/XXXAtomicNestedReadsKeptWalk. The fix: a read records the reading transaction, the nested one (interpreter/env/ValueNode.java:66-68), and a writer aborts only active readers (:98-99), which a nested transaction that ended is not; at a nested block's commit, pass its reads to its parent, which answers for them at its own commit.",
"2. **R-952, tryatomic inside atomic.** The test: tests/TryAtomicInsideAtomicWalk.fss, the row's 400 iterations of tryatomic do c := c + 1 end in a parallel for inside atomic, each TryAtomicFailure counted, asserting that c plus the failures is 400; red on the base, 350 to 374 and no failure. The team's tests/nestedTransactions3.fss asserts the flattening, \"TryAtomic should be flattened to a noop\", count = successes over 100 parallel blocks: respell it to assert count = successes + failures, the value it checks kept, a point to report (R-952's row names it). The fix: Evaluator.forTryAtomicExpr (interpreter/evaluator/Evaluator.java:216-225) evaluates the body directly when a transaction is open, under the team's 'Why is this? It seems inconsistent'; run it as a nested transaction, as atomic runs its body, which fails rather than waits (basic/expressions/atomic.tex).",
"3. **The bookkeeping skipped** (fork T1). The tests: tests/LocalRevertsInAtomicWalk.fss, a mutable local declared outside an atomic block and written inside it, which reverts on an exception and on abort, and one written by the arms of a parallel for inside the block: it passes on the base and must pass after, the guard. The bookkeeping's absence is shown by a count, in a probe of yours, of the transaction log's entries for an uncaptured local's cell, before and after, quoted in record.md. The fix: a pass at load marks each mutable local that no closure, local function or task reads or writes; such a local's cell takes no transaction bookkeeping outside every atomic block of its own scope, and inside a block that encloses its declaration; an access inside a block that does not enclose the declaration keeps it, so the local reverts (atomic.tex:63-67). The cell is chosen where the local is declared (interpreter/evaluator/BaseEnv.java, interpreter/env/ReferenceCell.java), so that the assignment code is unchanged. No ladder program writes atomic or tryatomic; the skipped bookkeeping reaches the walk locals of L03Dot, W01ParFor, W03Parse and W03bParseNoRange, which the ladder's run after the landing reads (compile-ladder/plan-39/probes/ladder-after-run-2.md, section 5).",
"4. **The whole track once,** ant testSystem, on your final code.",
"",
"**The stages.** None: your edits are in walk. List your files (STAGE_BLIND).",
"",
"**Rows.** The gather closes each fixed row through ledger.py close: 985 and 952.",
"",
"**Specification.** grep -rn '~985\\b\\|~952\\b' Specification --include=*.tex prints nothing on the base: list any sentence that your change makes false, with the words that make it true. Edit no file of the specification; rung A rewrites them in run 4.",
"",
"**For the landing.** No FACTS entry names R-985 or R-952. Quote in record.md any sentence of FACTS on walk's transactions that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** interpreter/evaluator/Evaluator.java (forTryAtomicExpr and a local's declaration only), interpreter/env/ValueNode.java, interpreter/env/ReferenceCell.java, interpreter/evaluator/BaseEnv.java, interpreter/evaluator/tasks/BaseTask.java, interpreter/evaluator/transactions/ where its classes need it, and the class of your pass at load; your tests and the test promoted. Not: LHSEvaluator.java and values/OverloadedFunction.java, rung V's; the checker and the code generator; microGPT.",
"",
"**Reserved points.** A model line: none; microGPT's quick walk checks, at the commit stage, stay 7 of 7. A program of the system suite whose verdict changes, besides your tests.",
"",
"**Overlaps by file.** None.",
].join('\n')

const V_SECTION = [
"**The mission.** Run 3's other walk rung: answers of the review queue's triage of 2026-12-08 that walk departs from, and R-1314 of the curator's list. Walk loads a top-level function more specific than a functional method of its name, which the specification makes a static error, also within one component (item 356, R-894). It refuses a generic declaration whose where clause bounds its static parameter beside the same declaration without the clause (R-1314; the checker's half, R-871, is rung O's). It prints FlatString for a string's ilk and Ratio for a QQ's, its own native objects' names, where P-167 has the trait's name (items 466 and 469). It puts a rank-3 array literal's horizontal elements on index 1, not the last (item 539, R-323 rewritten). And it refuses m[i, j] := v against a subscripted assignment whose index is one tuple, which the read m[i, j] takes (item 579's walk half; the compiled half was run 1's rung K's, R-1174).",
"",
"Three more came with run 2's landing, routed by its review. Under walk, a call that only coercion makes applicable stops with 'Ambiguous coercion' where a generic declaration's instance has the parameter types of a declaration declared strictly inside it, since bestMatchWithCoercion and mostSpecificThroughOthers compare the instances' domains where bestMatchInternal compares the declared ones (R-1359; C5's quick check met it beside the library's sized MAX). A dotted call that writes a generic method's static argument does not read the declarations' bounds, and runs a declaration whose bound the argument breaks, or the less specific of two (R-1358, not traced). And walk refuses at load, 'fails the Meet Rule', a pair whose type parameter's bounds leave no value in both domains, which the checker accepts and runs (R-713); walk's test of the pair asserts that refusal, the defect.",
"",
"**The decisions this rung builds.** P-45; P-151; P-167; P-156; P-157; P-180. Section 3's forks X3 and V1.",
"",
"**What you build, in order.** Each test is a walk test in tests/. Lines are cited at 2f1b01c2d1, run 2's landing, where rung W edited values/OverloadedFunction.java and LHSEvaluator.java; find each place by its member too.",
"1. **R-894, a top-level function more specific than a functional method.** The test: tests/GenericInsideTraitMethodWalk.fss, which asserts that walk loads the pair, made a refusal test keyed on walk's refusal at load and renamed GenericInsideTraitMethodRefusedWalk, a point to report. The fix: walk's check at load of a generic beside a functional method (interpreter/evaluator/values/OverloadedFunction.java:968-975) refuses a top-level function more specific than any functional method of its name, by basic/components/source-code.tex:264-265, as the checker's checkFancyRule does; R-894's row is rewritten, its \"a rule that advanced/overloading.tex does not state\" gone (item 356). Then run in one ladder.sh call the ladder programs whose top-level declarations stand beside the library's functional methods of their names (compile-ladder/plan-39/probes/ladder-after-run-2.md, section 5): V05Times, V06DivArr, V07DivScalar, V08Greater, V09Sqrt, V10Exp, V11Log, V15TransposeOp, V16TransposeOp3, V15bTransposeOpApi and V16bTransposeOp3Api, which import LadderT, V23Batched, V24PlusPlanes and W04Forward. Each loads under walk before; one that walk now refuses at load is a reserved point, since microGPT declares the same operators beside the library's.",
"2. **R-1314, a where-bounded generic beside an unbounded one.** The test: promote tests/XXXGenericWhereBesideUnboundedWalk. The fix: genericPairValid (values/OverloadedFunction.java:1107) reads the where clause's bound as the first declaration's declared domain (P-151), strictly inside the second's (P-45).",
"3. **Item 466, FlatString read at String.** The test: tests/StringIlkWalk.fss, the ilk of a string literal is String; the team's lines tests/StringTests.fss:82 and :84 change with it, since CatString's ilk reads at String too (LanguageTypes.java:30), a point to report. The fix: interpreter/glue/prim/ObjectPrims.java, ilk, reads walk's native string objects at their trait, as interpreter/evaluator/types/LanguageTypes.java already does for the type text (:29-32).",
"4. **Item 469, Ratio read at QQ.** The test: tests/RatioReadAtQQWalk.fss, Cell(q) for q: QQ an instance Cell[\\QQ\\] whose ilk prints QQ, red on the base with Ratio. The fix: LanguageTypes.java reads QQ's object at QQ, as it reads the four string objects at their trait.",
"5. **Item 539, a rank-3 literal's order.** The test: tests/RankThreeLiteralOrderWalk.fss, [1 2; 3 4;; 5 6; 7 8] with cube[0,0,1] = 2 and cube[1,0,0] = 5 asserted (basic/expressions/aggregate.tex:146-148). The fix: LHSEvaluator.libraryArrayAt (interpreter/evaluator/LHSEvaluator.java:163, its swap at :169-174, which rung W took out of libraryArray) swaps only the first two extents; put the horizontal elements on the last index at every rank. Give R-323's whole new line, rewritten to what R-1023 measures (item 539).",
"6. **Item 579's walk half, a pair subscript assignment.** The test: tests/XXXSubscriptAssignTupleIndexWalk.fss, Cells[5, 6] := 7 against opr[t: (ZZ32, ZZ32)] := (e: ZZ32), the expected failure that rung K's skeptic wrote in run 1 (227259bb9d), on step 7's list; the rung promotes it to tests/SubscriptAssignTupleIndexWalk.fss, and its line in compile-ladder/gate/suite-compiled.tsv follows the rename. The fix: LHSEvaluator.forSubscriptExpr (:43) passes (i, j) as the one tuple index where the declaration takes one, as the read does (P-156). The library's two-parameter form beside it stays; say whether it is still needed.",
"7. **R-1359, a coercion's tie at a generic instance.** The test: tests/CoercedTieGenericInstanceWalk.fss, the row's program compile-ladder/plan-39/probes/c5-max/CoercedTieBox.fss made a test: pick(i, b) for i: ZZ32 and b: Box[\\RR64\\], beside pick[\\T extends Number\\](x: T, b: Box[\\T\\]) and pick(x: RR64, b: Box[\\RR64\\]), asserting the plain declaration's answer; red on the base, 'Ambiguous coercion'. The fix: bestMatchWithCoercion (values/OverloadedFunction.java:2750) and mostSpecificThroughOthers (:2815) compare the candidates by their declared domains, as bestMatchInternal does (moreSpecificDeclaration, :3094), so that the declaration declared strictly inside the generic one runs (basic/conversions-coercions.tex, \"Coercion Resolution\"). The row cites :2747-2832 at ed7fe1a9a3: give its close the lines at 2f1b01c2d1.",
"8. **R-713, the Meet Rule at two bounds.** The test: tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss, whose .test keys on walk's refusal at load, 'fails the Meet Rule', the defect: the .test goes, and the comment line states the rules' answer, the pair loading and f(A) and f(C) running their declarations, as its compiled twin compiler_tests/OverloadTwoBoundsClosedTraitExclusion runs them, a point to report; red on the base. Where the fix is small, make it: walk's Meet Rule check (values/OverloadedFunction.java, ruleFailure at :1032, reached at :543, :573 and :577) finds the two domains' meet empty where the type parameter's bounds leave no value in both, as the checker's reduction reads the bounds (TypeSchemaAnalyzer.meetEmptyWithBounds; P-157, P-45, F-277). Else rename the test XXXOverloadTwoBoundsClosedTraitExclusionWalk, the expected failure, and give R-713's whole new line (fork X3). The test is not on step 7's list.",
"9. **R-1358, a written static argument's bounds, after a trace.** The test: promote tests/XXXGenericMethodWrittenBoundsWalk.fss, which is on step 7's list, so its line in compile-ladder/gate/suite-compiled.tsv follows the rename, as step 6's does. Trace first which declarations walk admits and runs for a dotted call that writes the static argument (the row: \"Not traced\"). Read in the code, not traced: DottedMethodApplication.genericOverloadsAt (values/DottedMethodApplication.java:183) admits each generic method whose static parameters take the written arguments in number and kind (OverloadedFunction.compatible, at :193), not by their bounds, and leaves the choice among the instances to the call's arguments. Where the fix is small, make it: the call reaches only the declarations whose bounds the written argument meets, and the most specific of them runs (P-45, F-433). Else report the row not small, with the trace and its whole new line, and the test stays an expected failure (fork X3).",
"10. **The whole track once,** ant testSystem, on your final code.",
"",
"**The stages.** None: your edits are in walk. List your files (STAGE_BLIND).",
"",
"**Rows.** The gather closes each fixed row through ledger.py close: 894, 1314 and 1359, and 713 and 1358 where their fixes land, else each one's whole new line; R-323's whole new line; no row for items 466, 469, 539 and 579's walk half (the triage). For your list under P-180: R-1367, walk's dispatch of a plain declaration over a more specific generic one in a bool or opr static parameter (values/OverloadedFunction.java, not traced), which run 2's review routes to you for a trace: where its fix is small, take it after step 9, its XXX test tests/XXXGenericArmBoolOprWalk.fss promoted; else list it with its reason, its home PLAN's walk line.",
"",
"**Specification.** grep -rn '~894\\b\\|~1314\\b\\|~323\\b\\|~1359\\b\\|~1358\\b\\|~713\\b' Specification --include=*.tex prints appendices/changes.tex:3247 and :6907 (R-713) on run 2's landing: for each, and for any other sentence that your change makes false, give the words that make it true. Edit no file of the specification; rung A rewrites them in run 4.",
"",
"**For the landing.** FACTS entries that name your rows: F-318 (R-894), F-274 and F-446 (R-1314), F-433 (R-1358), F-227 and F-277 (R-713). Quote in record.md each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** interpreter/evaluator/values/OverloadedFunction.java, interpreter/evaluator/values/Coercions.java where R-1359's fix needs it, interpreter/evaluator/values/DottedMethodApplication.java where R-1358's trace leads, interpreter/evaluator/LHSEvaluator.java, interpreter/glue/prim/ObjectPrims.java, interpreter/evaluator/types/LanguageTypes.java; the two promoted programs' lines in compile-ladder/gate/suite-compiled.tsv; your tests, the tests promoted and the tests rewritten. Not: Evaluator.java, BaseEnv.java and walk's transactions, rung T's; the checker and the code generator; the library; microGPT.",
"",
"**Reserved points.** A model line: none; microGPT's quick walk checks, at the commit stage, stay 7 of 7. A program of the system suite, a team demo or a ladder program of step 1 that walk now refuses at load, besides your tests.",
"",
"**Overlaps by file.** None of the code, the library or the tests; rung D changes another line of compile-ladder/gate/suite-compiled.tsv, a list of the gate, which the gather merges, as it merged run 2's S and B there.",
].join('\n')

const D_ENTRY = { id: 'D', slug: 'rung-compiled-transaction-numerals', path: '/home/user/fortress-compiled-transaction-numerals', branch: 'wip/rung-compiled-transaction-numerals', expectedMinutes: 310,
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The code generator's transaction check, a numeral's one value, a size read as a value and a bridge's tie, with the ranges' own declarations: a mutable local that nothing captures, a numeral at a generic place, a size of 2^31 or more, a generic varargs call of numerals, two candidates of a bridge neither below the other, and a rank-2 range's atMost and every (R-641, R-957, R-962, R-1329, R-996 and R-1280, with R-1130 closed)",
    blurb: "run 3's code-generator rung: no transaction check at a mutable local that nothing captures, by the transaction-check review's way 2 (R-641, item 635); one value for a numeral at a generic place (R-957); IntegerOverflow, not a Java Error, for a size of 2^31 or more read as a value (R-962); a generic varargs call of numerals at ZZ64 (R-1329); R-1130 closed on its own condition; and, at the curator's word after run 2, a bridge's tied candidates taken in their declarations' places (R-996), with the library's ranges of rank 2 and 3 given their own every and atMost (R-1280), so that Array2SliceAtNonzeroBase rejoins the compiled list. One row at a time, each with its test first.",
    section: D_SECTION,
    pointsToReport: [
      "Each row's fix as made, by file and member.",
      "Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.",
      "Each row that turned out not to be small, with what you found and the row's whole new line.",
      "Each line of a test whose asserted value or pinned message changed, before and after; each team line respelled.",
      "The bytecode of an uncaptured local's access before and after, and the transaction probe's two loops before and after.",
      "The probe of ties: each type, name and descriptor where two candidates of a bridge tie, the declaration that the place order takes for each, and each such declaration that is abstract.",
      "R-996's test on the base, with the bridge that each of its two draws wrote; Array2SliceAtNonzeroBase's verdict on your tree and its line in the compiled list.",
      "The two stages' tables on your final tree against the comparand, and each anchor of the distance stage's patch tools that your hunks moved.",
      "Each sentence of the specification that your change makes false, before and after.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "A file edited beyond those named.",
    ],
    briefing: [
      "ledger:641", "ledger:957", "ledger:962", "ledger:1329", "ledger:1130", "ledger:1280", "ledger:996", "P-176", "P-40", "P-161", "P-180", "F-12",
      "F-358", "F-347", "F-455", "F-354", "F-408",
      "doc:explorations/reviews/transaction-checks-ways-2026-11-17.md#Way 2. A lexical rule for uncaptured locals, in the code generator",
      "doc:explorations/reviews/review-queue-triage-2026-12-08.md#The code generator and the run time",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java#public static class LocalMutableVar extends VarCodeGen {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {",
      "code:Library/RangeInternals.fss#trait BoundedScalarRange",
      "doc:explorations/compile-ladder/climb-batch-39b/JUDGE-review.md#Instructions (climb batch 40; written as for a repair worker)",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"],
    reasons: [
      "The transaction check at every mutable local, which closes for a local that nothing captures.",
      "A numeral at a generic place, coerced at each evaluation, which closes.",
      "A size of 2^31 or more read as a value raises a Java Error, which closes.",
      "A generic varargs call of numerals at ZZ64 raises CastError, which closes.",
      "A call between a generic and a plain declaration that the caches decided, which closes.",
      "A rank-2 range's every and atMost, abstract in BoundedRange and given only Range2D's bodies, which closes.",
      "A bridge's tie kept by the identity-hash order of its candidates, which closes.",
      "A numeral at a place denotes one value, made once.",
      "A size used as a value converts to ZZ32 as a numeral does.",
      "The checked integer conversions raise IntegerOverflow.",
      "A defect fixed as the work goes, and its workaround dropped.",
      "Compiled code's transaction checks, and where they are emitted.",
      "The cost of the checks in a loop over an array, measured.",
      "A place of a numeral, on the compiled path, is one value made before the program runs.",
      "The bridges of every supertrait, and the tie that R-996 and R-1280 leave in them.",
      "Two compiles need not give the same bytes, since the order follows the identity hashes.",
      "The place order of a tie's candidates in the checker, which your bridge order follows.",
      "The way you build, its rule inside atomic, and its tests.",
      "The triage's answer on a numeral's one value, item 450.",
      "R-641's site.",
      "R-996's site, where a tie keeps the first candidate that it meets.",
      "The library's way for the scalar ranges' every and atMost, which the ranges of rank 2 and 3 follow.",
      "The judges' steps for the ranges and the tie: the test of atMost, the repair, the probe, the order and the patch tools.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:641", "ledger:957", "ledger:962", "ledger:1329", "ledger:1130", "ledger:1280", "ledger:996", "P-176", "P-161", "F-347", "F-455",
      "doc:explorations/reviews/transaction-checks-ways-2026-11-17.md#Way 2. A lexical rule for uncaptured locals, in the code generator",
      "doc:explorations/reviews/review-queue-triage-2026-12-08.md#The code generator and the run time",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java#public static class LocalMutableVar extends VarCodeGen {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {",
      "doc:explorations/compile-ladder/climb-batch-39b/JUDGE-review.md#Instructions (climb batch 40; written as for a repair worker)",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"] }

const O_ENTRY = { id: 'O', slug: 'rung-checker-overloading-triage', path: '/home/user/fortress-checker-overloading-triage', branch: 'wip/rung-checker-overloading-triage', expectedMinutes: 220,
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The checker's overloading: bounds that exclude, a method redeclared on a second path, a where-bounded static parameter, a size the call cannot fix and a numeral's tie, with ExclusionOracle deleted (R-786, R-1037, R-871 and R-446, with review-queue item 455)",
    blurb: "run 3's checker rung for the triage's overloading answers: bounds that exclude (R-786), a method redeclared on a second path (R-1037), a where-bounded static parameter (R-871, with walk's R-1314 in rung V), a size the call cannot fix (R-446), a numeral's tie at 10^k (item 455), strToFloat's typed base kept; ExclusionOracle deleted with its imports. One row at a time, each with its test first.",
    section: O_SECTION,
    pointsToReport: [
      "Each row's fix as made, by file and member.",
      "Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.",
      "Each row that turned out not to be small, with what you found and the row's whole new line.",
      "Each line of a test whose asserted value or pinned message changed, before and after; each team line respelled. Each program of the library or the gated tracks that the checker now accepts or refuses.",
      "The two stages' tables on your final tree against the comparand, and the checker's timing before and after.",
      "Each sentence of the specification that your change makes false, before and after.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "A file edited beyond those named.",
    ],
    briefing: [
      "ledger:786", "ledger:1037", "ledger:871", "ledger:446", "ledger:1314", "P-46", "P-48", "P-40", "P-151", "P-157", "P-181", "P-180", "F-277", "F-372",
      "F-446", "doc:explorations/reviews/review-queue-triage-2026-12-08.md#The checker",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"],
    reasons: [
      "Two generic declarations whose bounds exclude, refused, which closes.",
      "A method redeclared on a second path of a self-typed generic trait, refused, which closes.",
      "A where constraint on a static parameter read as no bound, which closes.",
      "A call that cannot fix a sized declaration passes over it, which closes.",
      "Walk's half beside R-871, rung V's.",
      "A conversion never changes which declaration runs; the most specific that the default fits runs.",
      "A type parameter that a call does not fix takes its bound, never Bottom.",
      "A call that cannot fix a size of the declaration that it would choose is refused.",
      "A where condition on a function's own static parameters bounds them.",
      "The self type's bounds in the exclusion test.",
      "No tie among declarations that a third covers.",
      "A defect fixed as the work goes, and its workaround dropped.",
      "The exclusion test's reading of bounds.",
      "The redeclared method on two paths, in its plain form.",
      "The where clause read on each path.",
      "The triage's answers that you build: items 9, 559, 460 and 455.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:786", "ledger:1037", "ledger:871", "ledger:446", "P-46", "P-48", "P-40", "P-151",
      "doc:explorations/reviews/review-queue-triage-2026-12-08.md#The checker", "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"] }

const T_ENTRY = { id: 'T', slug: 'rung-walk-transactions', path: '/home/user/fortress-walk-transactions', branch: 'wip/rung-walk-transactions', expectedMinutes: 180,
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk's transactions: a nested block's reads kept at the outer commit, tryatomic inside atomic, and no bookkeeping for a local that nothing captures (R-985 and R-952)",
    blurb: "run 3's walk rung for transactions, item 635's walk half: a nested atomic block's reads answered at the outer commit (R-985), tryatomic inside atomic run as a nested transaction (R-952), and no transaction bookkeeping for a mutable local that nothing captures, marked by a pass at load. One row at a time, each with its test first.",
    section: T_SECTION,
    pointsToReport: [
      "Each row's fix as made, by file and member.",
      "Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.",
      "Each row that turned out not to be small, with what you found and the row's whole new line.",
      "Each line of a test whose asserted value or pinned message changed, before and after; each team line respelled.",
      "The count of the transaction log's entries for an uncaptured local, before and after; each race test's count of runs.",
      "Each sentence of the specification that your change makes false, before and after.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:985", "ledger:952", "ledger:641", "P-125", "P-180",
      "doc:explorations/reviews/transaction-checks-ways-2026-11-17.md#Way 2. A lexical rule for uncaptured locals, in the code generator",
      "doc:Specification/basic/expressions/atomic.tex#Atomic Expressions",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java#public FValue forTryAtomicExpr(TryAtomicExpr x) {",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"],
    reasons: [
      "A nested atomic block's reads not answered at the outer commit, which closes.",
      "tryatomic inside atomic run as plain code of the enclosing transaction, which closes.",
      "The code generator's half of the check at a local that nothing captures, rung D's.",
      "The suites run at four threads.",
      "A defect fixed as the work goes, and its workaround dropped.",
      "The rule that your skip of the bookkeeping follows, inside and outside atomic.",
      "What a block undoes, and how tryatomic acts.",
      "R-952's site.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:985", "ledger:952",
      "doc:explorations/reviews/transaction-checks-ways-2026-11-17.md#Way 2. A lexical rule for uncaptured locals, in the code generator",
      "doc:Specification/basic/expressions/atomic.tex#Atomic Expressions",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java#public FValue forTryAtomicExpr(TryAtomicExpr x) {",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"] }

const V_ENTRY = { id: 'V', slug: 'rung-walk-overloading-names', path: '/home/user/fortress-walk-overloading-names', branch: 'wip/rung-walk-overloading-names', expectedMinutes: 240,
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk's overloading checks and the names of its native objects: a top-level function more specific than a functional method, a where-bounded generic beside an unbounded one, FlatString and Ratio read at their traits, a rank-3 literal's order, a pair subscript assignment, a coercion's tie at a generic instance, a written static argument's bounds and the Meet Rule at two bounds (R-894, R-1314, R-323, R-1359, R-1358 and R-713, with review-queue items 466, 469, 539 and 579)",
    blurb: "run 3's walk rung for the triage's answers that walk departs from: a top-level function more specific than a functional method, refused (R-894), a where-bounded generic beside an unbounded one (R-1314), FlatString and Ratio read at String and QQ (items 466, 469), a rank-3 literal's horizontal order (item 539, R-323), and a pair subscript assignment at a tuple index (item 579); and, from run 2's landing, a call that only coercion makes applicable beside a generic instance (R-1359), a written static argument's bounds after a trace (R-1358), and the Meet Rule at two bounds, whose test asserts the defect (R-713). One row at a time, each with its test first.",
    section: V_SECTION,
    pointsToReport: [
      "Each row's fix as made, by file and member.",
      "Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.",
      "Each row that turned out not to be small, with what you found and the row's whole new line.",
      "Each line of a test whose asserted value or pinned message changed, before and after; each team line respelled.",
      "Each ladder program of step 1 that walk loads or refuses after R-894's fix.",
      "R-1358's trace: the member where walk takes a written static argument's declaration, and whether its fix was small.",
      "Each sentence of the specification that your change makes false, before and after.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:894", "ledger:1314", "ledger:1359", "ledger:1358", "ledger:713", "ledger:323", "ledger:871", "P-45", "P-151", "P-167", "P-156", "P-157",
      "P-180", "F-318", "F-274", "F-433", "F-277", "doc:explorations/reviews/review-queue-triage-2026-12-08.md#Walk",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#static private DomainReading genericPairValid(Overload o1, Overload o2, Collection<Overload> all) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#private SingleFcn bestMatchWithCoercion(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java#private static Method genericOverloadsAt(OverloadedMethod om, List<StaticArg> sargs,",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"],
    reasons: [
      "A top-level function more specific than a functional method, which walk loads, which closes.",
      "A where-bounded generic beside an unbounded one, refused at load, which closes.",
      "A call that only coercion makes applicable, stopped as ambiguous at a generic instance, which closes.",
      "A dotted call that writes a generic method's static argument and reads no bound, which closes where its trace finds it small.",
      "The Meet Rule pair of two bounds that walk refuses, whose test asserts the refusal, which closes where small.",
      "The row that item 539 rewrites to what R-1023 measures.",
      "The checker's half beside R-1314, rung O's.",
      "Overloaded declarations may differ in their static parameters.",
      "A where condition on a function's own static parameters bounds them.",
      "The ilk is the trait's name on both paths.",
      "A tuple of Index types is an Index, so m[i, j] passes one index.",
      "The bounds in the exclusion test, by which R-713's pair passes on the compiled path.",
      "A defect fixed as the work goes, and its workaround dropped.",
      "Walk's reading of a generic beside a functional method.",
      "Walk's validity of a generic pair at load.",
      "A call that writes static arguments reaches only the declarations whose static parameters take them.",
      "The checker's exclusion test reading the bounds, by which it accepts R-713's pair.",
      "The triage's answers that you build: items 356, 466, 469 and 539.",
      "R-1314's site.",
      "R-1359's site, which compares the instances' domains.",
      "Where walk admits a generic method at written static arguments, by number and kind; read in the code for R-1358, not traced.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:894", "ledger:1314", "ledger:1359", "ledger:1358", "ledger:713", "P-151", "P-167",
      "doc:explorations/reviews/review-queue-triage-2026-12-08.md#Walk",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#static private DomainReading genericPairValid(Overload o1, Overload o2, Collection<Overload> all) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#private SingleFcn bestMatchWithCoercion(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {",
      "doc:explorations/coordinator/CLIMB-BATCH-39.md#Forks the batch takes"] }

const RUNGS = [D_ENTRY, O_ENTRY, T_ENTRY, V_ENTRY]
const BATCH_INTRO = "This run is climb batch 39c, the third of the four runs of the record CLIMB-BATCH-39.md, after climb batch 39b, which landed rungs S, N, W and B: the transactions on both paths, and the review queue's triage's answers on overloading and walk's names, by the curator's word beside the target, with the code generator's bridge order and the library's ranges by the curator's word after run 2. Its rungs:\n\n- D, the code generator's transaction check, a numeral's one value, a size read as a value and a bridge's tie, with the ranges' own declarations;\n- O, the checker's overloading;\n- T, walk's transactions;\n- V, walk's overloading checks and the names of its native objects.\n\nA request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds three to nine rows or settled answers, each a defect with its cause read or traced first: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests, and no rung edits the specification; each reports the sentences that its fix makes false. O and D run the count stage and the distance stage once, O with the checker's timing; T and V run neither. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected D, O, T, V, and builds the specification once."
// =========================== END MANIFEST ==================================

const BATCH_DIR = 'explorations/compile-ladder/climb-batch-' + BATCH
const GATE_DIR = BATCH_DIR + '/gate'
const SITES = 'explorations/compile-ladder/gate/distance-sites.tsv'   // the distance stage's per-site list, one path overwritten at each landing
const SUITE_LIST = 'explorations/compile-ladder/gate/suite-compiled.tsv'   // the programs of tests/ that the gate's step 7 runs compiled, one path overwritten at each landing (P-103)
const LOG_DIR = 'tmp/gate-batch-' + BATCH          // untracked: .gitignore ignores /tmp/
const GATE_OUT = LOG_DIR + '/out'   // the gate writes here; the commit stage copies it to GATE_DIR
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
n + '. The checker count and the distance are this rung\'s test: no program can yet be compiled against the interpreter\'s library, so the failing-then-passing test of a library site is the stage, its before the landed table and its after your tree\'s (library-route-judgement.md section 2, step 1). Beside it, the walk tests your section names, each through the harness, test first as for any rung.',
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
'   When the run is resumed after a kill, you run again from your start, with this brief, on what this role\'s earlier launch left. If ' + rung.path + ' already holds ' + (mode === 'first' ? 'commits past ' + BASE : 'commits after the one that carries the judge\'s ruling') + ' or uncommitted edits, they are that launch\'s, and the head it reached is the newest of those commits (git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short, and git status -sb for what it did not push): take over from that head, its commits yours to verify, not to redo, and test first still holding. Its transcript is in this run\'s directory, ' + runDirLine((mode === 'first' ? 'rung' : mode) + ':' + reId(rung.id)).trim() + ', then grep for your label in "$D"/agent-*.meta.json; read it with jq, never whole, and put any extract of it under tmp/' + rung.slug + '/.',
'   Where the command above seeds a worktree for a branch that an earlier launch pushed, as after a container\'s loss, and warns that the copied build is the base\'s, the worktree holds the base\'s build, not the branch\'s, until it is built: build it once, as the skill\'s worktrees.md, "Seeding a worktree", says, with its step for each library source the seeding lists, before any run of it and before you return, also where you take over a rung already done and change nothing, so that its skeptic runs the rung\'s code. Climb batch 38b\'s relaunched workers built nothing, and the skeptics of its rungs M and V found the base\'s build (reviews/batch-38b-review.md, Part 3).',
...(mode === 'repair' ? [sliceStep([rung], 'your worktree', '2. Before anything else,').join('\n')] : briefingStep(rung, 2)),
rung.testIsStage
  ? '3. The test. Step 7 below is this rung\'s test for the library\'s sites; the walk tests your section names are written first, as the skill\'s tests-writing.md, "The order", says.'
  : '3. The test, first, as the skill\'s tests-writing.md says ("The order"; "Promoting an XXX test"): the essence of the defect as a clean minimal program named by its topic; how you expect the harness to report its failure, as a line that starts "Expected failure:", echoed in the shell command that first runs the test, before the harness command, also for the test that your section names, so that your transcript holds it at the run; then the test seen failing that way through the harness on the base\'s code in a run that ends before your edit is first built (under walk, before you edit a library source it reads), a failure of another kind settled before you edit the code; then the fix, then the test seen passing in your last run after your last change of code. The test and the fix may share a commit. ' + (mode === 'repair' ? 'The merged-diff review reads this order in your transcript' : 'Your skeptic reads this order in your transcript') + ' and runs nothing again, so the failing run goes through the harness, never only by hand. A rung that edits only prose has no test; its text is checked against the tree and the decisions on record.',
'4. Where the fix belongs, before you edit: explorations/coordinator/map/spec-to-implementation.md and modules-and-phases.md for the place, the skill\'s library.md for the library\'s own way. Where a precedent repaired the same defect, count the other sites in its file and give the number. List every way the language and the library offer before you choose, and put the choice in your decisions with the ways not taken.',
'5. The edit, as small as the test needs, and the build it needs (the skill\'s build-and-caches.md, "Building" and "After an edit of the library").',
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
'- REPORT.md: opening with five provenance lines, each ending in a file:line or none: problem (the measurement that made this a rung), spec (the governing passage of Specification/basic or basic-lib; none with the grep that shows it), precedent (the declaration or shape you followed), deviation (one line per way your edit departs from the precedent and the specification\'s spelling), historical (every file of the original 2012 tree you edit, for the commit message). Then what changed and why; the failing run\'s lines and the passing run\'s line, each with its command; where the fix belongs and the precedent search; what the specification settles; each program you ran old against new; the sentences your change makes false; every point to report you reached; your decisions, each with the ways not taken; every defect with its home.',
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
// context: it fixes, test first, builds its own fix once (a new code state, which POSITIONS.md,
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
'When the run is resumed after a kill, you run again from your start, with this brief, on what this role\'s earlier launch left: on the branch after the worker\'s last commit, a commit whose title begins "Skeptic\'s fix:" or "Skeptic\'s trim:", and a commit of SKEPTIC.md, and the files under tmp/' + rung.slug + '/skeptic/ (git log --format="%h %ci %s" ' + BASE + '..HEAD, git status --short, ls -lt tmp/' + rung.slug + '/skeptic/). Take over from them: a fix committed is yours to verify, not to redo, a program whose output is whole is not run again, and test first still holds. Where an earlier launch, this run\'s or a launch of the batch before this one whose pushed branch you took over, committed SKEPTIC.md, return its checking in earlierLaunch, read from SKEPTIC.md and, where a judge ruled on its contested fixes or its refusal, from JUDGE.md on the branch: its verdict, its fixes and those it marked contested, the ruling\'s decision and the fixes it reverted. The batch\'s result counts the checking from what you return, and the run\'s journal does not hold a launch that came before it: climb batch 38b\'s relaunch gave rung T no contest and no judge, where its first launch\'s skeptic had contested two fixes and its judge had upheld both (reviews/batch-38b-review.md, Part 1, finding 2). A worktree seeded for a take-over holds the base\'s build until it is built: where its worker built nothing after the seeding\'s warning that the copied build is the base\'s (its transcript; or, by cmp, a class of a changed source equal to the base build\'s), build the head once, as the skill\'s worktrees.md, "Seeding a worktree", says, before any program of the new code; that build is the take-over\'s, not one to check. Climb batch 38b\'s skeptic of rung V built so, and its skeptic of rung M quoted runs of a build that the container\'s loss had taken. That launch\'s transcript is beside yours, under your own label; read it with jq, never whole:',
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
'2. Test first, read in the worker\'s transcript, each point by its time and call id: the worker\'s "Expected failure:" line, echoed in the shell command that first ran the test, before the harness command; the test seen failing that way through the harness on the base\'s code in a run that ended before the edit was first built (under walk, before a library source it reads was edited), with the lines recordedFailure quotes; and seen passing in the worker\'s last such run, after its last change of code, with the line recordedPass quotes. The skill\'s tests-writing.md, "The order", is the rule. A test the transcript does not show failing on the base\'s code, or shows no such line in the command that first ran it, or shows it passing there or failing in another way than the line stated, with no cause found and no new line in the command of the next run, is a defect of the change, which you fix ("What you do with a finding"). A rung that edits only prose has no failure to see: its text is checked against the tree and the decisions on record.',
'3. The diff (git diff ' + BASE + '...HEAD), line by line, against the section, the specification\'s passages it cites and each decision on record your slice printed: does the edit do what the report says, only that, as small as its test needs, the decision\'s rule stated neither narrower nor broader than the decision states it? Could it be smaller in the forms the code around it uses, such as a value passed as a parameter in place of a field set before each call? Then trim it, as below.',
'4. Where the fix belongs and the library\'s way: did the worker find what the team already did here, follow the right precedent, and count the other sites of a defect a precedent repaired? A device the rung invented where the library has one is a finding, with the library\'s file:line.',
'5. The test exercises the defect; each specification citation in its messages names the file and the section, never a line, and the section says what the message says; the file carries at most one comment line and is named by its topic. Read each case that a plain test asserts, one added after the fix among them, against the specification and the decisions on record, not only against walk\'s answer; where the compiled checker judges what a case asserts (an overloading, a type, a refusal at load), run fortress typecheck once on the test with the rung\'s build, and read a refusal there against the specification (P-45: walk and the checker accept the same pairs). Climb batch 36\'s GenericMethodBoundsDifferWalk pinned as valid a set that the Meet Rule refuses, and the checker refused it.',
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
'',
'## You build nothing to check',
'',
'To check, you start no build and no library compile and leave the rung\'s build as it is: the worker built this code and ran its test, and the gate runs every suite on the merged tree (POSITIONS.md, "Nothing is built or run twice on the same code."). You compile and run your own programs only, with the lines above, and read the worker\'s runs in its transcript and its logs. Only your own fix, below, is built, once, as a new code state.',
'',
'## What you do with a finding: fix it',
'',
'- A correction: a sentence of REPORT.md or record.md, a citation, a provenance line, a FACTS entry, a missing assertion of a value the rung\'s own test already reaches, a home-2 or home-3 test, a ledger row (NEW-' + rung.id + '-n in record.md, in the row template), a sentence of the specification the change makes false. Make it, and commit it. A test of a defect you find, here or below, goes in the test folder for its kind that the skill\'s tests-writing.md, "Where a test goes, and how it passes", gives, ProjectFortress/tests/ or a compiled one such as ProjectFortress/compiler_tests/, whatever the section\'s list of files says; where that list lacks the folder, the test\'s path goes in pointsReached, as a path outside the section does (below). An assertion or a test you add is seen failing through the harness on the base\'s code, run with the old code tool (the skill\'s worktrees.md, "Running the old code"), and passing on the head: the fix is already in the tree, so the base is where it fails.',
'- A defect of the change: it is wrong, or incomplete, a sibling site its own repair owes, a crash where the text gives an error, a test not seen failing first. Fix it, test first: the program that measured it becomes a gated test or an assertion (the skill\'s tests-writing.md), seen failing through the harness on the worker\'s head before your edit, its "Expected failure:" line echoed in the command that first runs it, before the harness command; then the fix, where it belongs and in the library\'s way, after you have listed the ways; built as the skill\'s build-and-caches.md says; the test seen passing; and, when your fixes change Java or Scala of the checker, of walk or of a shared phase, the whole suite they reach once, after your last fix (the skill\'s tests-running.md). Commit each fix with its test in one commit whose title begins "Skeptic\'s fix:", and push. Run no count or distance stage after a fix: the gate\'s tables on the merged tree are the record, and SKEPTIC.md says that the report\'s tables are those of the worker\'s head.',
'- A trim: the change made smaller in the forms the code around it uses, its behaviour unchanged, so that no test can fail first. Correctness comes first: trim only code you have checked. Commit each trim apart from any fix, in a commit whose title begins "Skeptic\'s trim:", and push; it is built with your fixes as one code state; the rung\'s own tests, and the whole suite as for a fix, seen passing after your last trim or fix. A trim is settled by this brief.',
'- Settled or contested. A fix is settled when the rung\'s section, the specification or a decision on record says that what your fix makes the code do is right: cite that sentence with the fix. A fix is contested when (a) the worker\'s report argues for the behaviour your fix changes, not only for its form; or (b) nothing on record settles it and you chose among ways; or (c) it touches a path the section does not give the rung and no sentence you cite settles it. A fix that reaches a point to report, or touches a path outside the section, is not contested for that alone: when a sentence you cite settles it, it is settled, and the point or the path goes in pointsReached for the curator. Make a contested fix all the same, in a commit of its own, and list it in contested with the worker\'s argument and yours: a judge rules on it alone, and may revert it.',
'- Refuse only when the rung cannot be fixed here: its approach is wrong and a fix would redo it; the fix needs a path no rung of this batch may touch, or a decision of the curator; or it is larger than a repair round. Then make no fix for that finding, and refuse with the one thing that must change.',
'- Every point to report the rung as it stands reaches, whether or not the worker listed it, goes in pointsReached; each item the rung leaves open, in forCurator, after the test of "Points to report" and opening with its kind. Do not edit the worker\'s account of its own decisions: say where you differ in SKEPTIC.md.',
'',
'## Your verdict',
'',
'Write SKEPTIC.md in ' + dir + ': what you checked, the lines of your programs\' output each finding rests on with their commands, each fix with its finding, its test\'s failing and passing lines and its commit, each contested fix with both arguments, and your verdict. Write it ' + BY_HEREDOC + '. Commit it alone, last, and push. Set verdict to approved when the rung, with your fixes, is right and none is contested; contested when it is right with your fixes and one or more is contested; refused when it cannot be fixed here. In skepticText put the single word committed once SKEPTIC.md is committed: no stage writes it from your result. headJudged is the head the worker left, before your first commit; headAfter the head after your last. Run no suite but the one your own fix needs, as "What you do with a finding: fix it" says; the gate runs every suite on the merged tree.',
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
// No second skeptic follows it: its own test first, the merged-diff review, which reads every
// commit after the worker's, and the gate check it (batch-redesign.md, "No second skeptic").
function repairPrompt(rung, verdict, decision, kind) {
  return [
'',
'## The ruling you carry out',
'',
(kind === 'stop'
  ? 'You did this rung and stopped on what you took for a step that cannot be undone. The judge ruled that it is not one: this is the continuation, in ' + rung.path + '.'
  : 'This rung was done, checked, and ruled on: its skeptic ' + (kind === 'contested' ? 'fixed what it found and marked fixes contested' : 'refused it') + ', and the judge ordered one repair round, which is you, in ' + rung.path + '. No second skeptic follows: your own test first, the merged-diff review and the gate are its check.'),
'',
'The judge\'s decision:',
'',
JSON.stringify(decision, null, 2),
'',
'Its full ruling is explorations/compile-ladder/' + rung.slug + '/JUDGE.md on the branch' + (verdict ? ', and the skeptic\'s SKEPTIC.md is beside it' : '') + '. Carry out the instructions in order. Where one turns out wrong against a primary source, do what the source says, and say so in REPORT.md with the file:line that settles it. Every defect you repair gets its assertion in a gated test, seen failing first, as step 3 says; one you do not gets home 2 or 3. Update REPORT.md and record.md on the branch to the rung as it now stands, and commit them: they replace the earlier texts, and every stage after you reads them from the branch. Your structured result replaces the worker\'s too, so its pointsReached, forCurator, historicalFiles, newRows and rowsClosed describe the whole rung as it now stands, the worker\'s entries among them, not your round alone. Commit and push.',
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
    landed: { type: 'boolean', description: 'true if the edit is in place and its test passes' },
    stopped: { type: 'boolean', description: 'true only if the rung met a step it could not take because it cannot be undone or acts against a decision on record' },
    stopReason: { type: 'string', description: 'empty unless stopped' },
    filesChanged: { type: 'array', items: { type: 'string' }, description: 'path:line-range per changed source file, and the new test files' },
    historicalFiles: { type: 'array', items: { type: 'string' }, description: 'files of the original 2012 tree the rung edits, for the commit message; empty if none' },
    recordedFailure: { type: 'string', description: 'the harness command and the two to five lines of its run on the base\'s code that show the test failing, with the call\'s time; for a rung that edits only prose, none and why' },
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
      test: { type: 'string', description: 'for a defect, the test or assertion with its failing line on the worker\'s head and its passing line, each with its command' },
      paths: { type: 'array', items: { type: 'string' } },
    }, required: ['commit', 'finding', 'kind', 'paths'] } },
    contested: { type: 'array', description: 'each contested fix, for the judge; empty if none', items: { type: 'object', properties: {
      commit: { type: 'string' },
      finding: { type: 'string' },
      why: { type: 'string', enum: ['worker-argued', 'unsettled', 'beyond-the-rung'] },
      workerArgument: { type: 'string', description: 'the worker\'s argument for what the fix changes, cited from REPORT.md or its decisions' },
      skepticArgument: { type: 'string' },
    }, required: ['commit', 'finding', 'why', 'workerArgument', 'skepticArgument'] } },
    failureWasRecorded: { type: 'boolean', description: 'whether the worker\'s transcript shows its test failing through the harness on the base\'s code before the edit was built, and then passing; false for a rung that edits only prose' },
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
'2. Each fix above, as the gather applied it: it does what its finding says and only that; a defect fix has its test, seen failing through the harness on the worker\'s head and then passing, in its maker\'s transcript (the run\'s directory: ' + runDirLine('review').trim() + '; then grep for its label in "$D"/agent-*.meta.json and read the transcript with jq, never whole); a settled fix cites a sentence that settles it; a fix a judge reverted is gone from the tree.',
'3. The folded record as a whole: every FACTS line true as written, sourced and checkable, and each FACTS citation of a line that the batch\'s hunks moved re-mapped by the gather (its step 7), one it missed re-mapped in your corrections commit through python3 ' + TOOLS + '/record.py set; every ledger note, rewrite and new row in place (' + LEDGER + ' landing-check ' + BASE + ' prints no finding, with no allowance for a failure the base already had: each finding is a record defect you fix in your corrections commit, through ' + LEDGER + ' rewrite, close or note, or the entry reworded; no NEW- placeholder left where a row is cited: grep -rn "NEW-[A-Z]-[0-9]" explorations/fortress-gap-ledger.md explorations/coordinator/FACTS.md explorations/coordinator/PLAN.md explorations/compile-ladder/ ProjectFortress/, where a line of the batch\'s RECORD.md that gives a placeholder beside its number is not a finding, and the batch record and the synthesis under explorations/coordinator/, which name the form as an example, are not searched); every row the gather closed fixed by a landed commit; the handover\'s first section consistent; the revival-change material the gather copied into ' + BATCH_DIR + '/RECORD.md, under "Revival changes, for the skill writer", true of the code as landed. Each row filed CONTESTED and each whole new line that widens a row\'s claim, the gather\'s and your own, read by these rules: ' + ROW_RULES,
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
'4. ant testFast to ' + LOG_DIR + '/testFast.txt, then ant testSystem to ' + LOG_DIR + '/testSystem.txt, never both at once. Both run at four threads, pinned in build.xml whatever the shell exports (POSITIONS.md, "The suites run Fortress in parallel.").' + (specData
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
  : '') + 'Its full ruling is ' + BATCH_DIR + '/JUDGE-' + kind + '.md. Carry out the instructions in order; where one turns out wrong against a primary source, do what the source says and record the deviation in ' + BATCH_DIR + '/REPAIR-' + kind + '.md with the file:line that settles it. Every edit of code is test first, as the skill\'s tests-writing.md says; build what your edit needs (build-and-caches.md); commit locally, one commit, the records updated where the ruling says, a historical: line in the body if the commit touches a file of the 2012 tree. Do not run the full gate and do not push.',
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
// The one push of main to its three refs, the fortress-repo skill's (committing.md, "Pushing"): with --atomic they update
// together or not at all, and a retry runs the same command whole. Climb batch 33b's commit stage pushed them one at a
// time, and its third push printed an error and still updated its ref (reviews/batch-33b-review.md, section 7 and
// process finding 3). PUSH_REFS reads the three on origin.
const PUSH_COMMAND = 'git push --atomic origin main ' + PUSH_BRANCHES.map(b => 'main:' + b).join(' ')
const PUSH_REFS = 'git ls-remote origin ' + ['main'].concat(PUSH_BRANCHES).map(b => 'refs/heads/' + b).join(' ')
const isHash = (h) => typeof h === 'string' && /^[0-9a-f]{7,40}$/.test(h.trim())

// The commit stage. The gather already put every hash where it belongs and closed the rows the
// batch fixed through ledger.py, so this stage lands the gate's outputs, writes FACTS.md's landed
// figures, runs the microGPT walk check, three quick programs at once in about 70 s on a quiet machine (P-30: under two
// minutes), pushes main to its three branches, and removes the worktrees.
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
'        [ -e ' + MG_LOG + ' ] || nohup bash -c \'( ' + TOOLS + '/mg-run.sh ' + MG_DIR + ' batch-' + BATCH + ' ) > ' + MG_LOG + ' 2>&1; echo EXIT=$? >> ' + MG_LOG + '\' >/dev/null 2>&1 &',
'',
'   The tool runs the three quick checks, MicroGptFlatQuick (C4), MicroGptAplQuick (the APL program) and MicroGptQuick (the Fable form of C5), under walk, all three at once, each from an empty private cache: the forward and backward passes of two documents against the reference values, the Fable form also against the values of C4 on the same inputs, about 70 s in all on a quiet machine, about 110 s at a load of 5 (explorations/run-c5/fable/fast-2026-12-08.md, section 5). Never pass it full.',
'1. Copy the gate\'s outputs into the tree: mkdir -p ' + GATE_DIR + ' && cp -R ' + GATE_OUT + '/. ' + GATE_DIR + '/, and ' + LOG_DIR + '/distance/errors.tsv to ' + SITES + ' (mkdir -p its folder), the per-site list the next batch\'s rungs read as their before, and ' + GATE_OUT + '/suite-compiled/list.tsv to ' + SUITE_LIST + ', the list that the next gate\'s step 7 runs (where step 7 wrote none, leave the list as it is). Write the landed figures into explorations/coordinator/FACTS.md, numbers only, by python3 ' + TOOLS + '/record.py set N FILE (its header gives the form), FILE the entry\'s whole new line under ' + LOG_DIR + '/, one call per entry, with --by "climb batch ' + BATCH + ' commit stage" and a --note naming the lines read; the tool writes FACTS-history.md beside it, and python3 ' + TOOLS + '/record.py check --base <the commit before your edits> prints 0 failures before the commit. In F-53, from ' + GATE_DIR + '/distance.txt and checker-count.txt: every figure it gives of the last landed gate, the lines of distance.txt it cites and the batch number in its title and in the paths it cites. In F-240, in its own form, the two stages\' seconds at the last landed gate: the count stage\'s, which its table does not record, from the gate\'s log, echo $(( $(stat -c %Y ' + LOG_DIR + '/checker-count/run.txt) - $(stat -c %Y ' + LOG_DIR + '/checker-count/javac.txt) )), the stage\'s start to its last write, written "about N s" to the nearest 5 s (where F-240 names the gate\'s call times as that figure\'s source, name the file times of the gate\'s log; where the two files are gone, leave the figure and say so in your summary), and where step 7\'s log was written after the stage\'s start ([ $(stat -c %Y ' + LOG_DIR + '/suite-compiled.txt) -gt $(stat -c %Y ' + LOG_DIR + '/checker-count/javac.txt) ]), step 7 ran beside the stage: write the figure with the words that step 7 ran beside it, since a figure that F-240 keeps without such words is one with nothing beside it (climb batch 36b\'s 140 s went in without them); the distance stage\'s from distance.txt, its #seconds line\'s total and FortressLibrary figure, the first load of its #machine line and the components its first line counts, and never without the load of the whole stage: the gate starts the stage beside its library order and its suites (the gate\'s step 2), so the entry\'s words that the stage ran beside the first minutes of testFast, and that its time is one under that load, stay in it with this gate\'s figures; and the batch number in its title and in the path it cites. Into neither entry write the figures of an earlier gate or a pointer to a skill, and where one holds such words, take them out: an entry states the present and names no skill. Change no other word; a sentence the new figures make false you name in your summary for the coordinator. When a landed commit changed a file under Specification/ (git diff --name-only ' + BASE + '..HEAD -- Specification/), Specification/fortress.pdf takes the PDF of the landed text. Of the builds a stage kept, listed newest first, take the first whose file exists and for which git diff --name-only <the commit of its text> HEAD -- Specification/ prints nothing: copy that file to Specification/fortress.pdf and build nothing, since it is the same text. The builds: ' + keptPdfs.map((t, i) => '(' + (i + 1) + ') ' + t).join('; ') + '. Where none is so, build the PDF once, in Specification/fortress/, ./ant genSource then ./ant tex, each logged under ' + LOG_DIR + '/, and copy Specification/fortress/fortress.pdf to Specification/fortress.pdf. Then wait for step 0 with wait_for ' + MG_LOG + ', called again until it prints EXIT= (or 10 minutes have passed, which you then report), and append to ' + GATE_DIR + '/summary.txt its verdict lines, each prefixed "# microgpt-walk ": grep -h "VERDICT\\|^rc=" ' + MG_DIR + '/*.txt for the run\'s folder. A FAIL there is reported, and holds nothing. One commit, titled "' + COMMIT_TITLE + '": the summary, the two tables, suite-compiled/ and the list, the per-site list, FACTS.md with FACTS-history.md, and the PDF; the logs under ' + LOG_DIR + '/ are never committed. When the PDF is in it, its message carries the line "historical: Specification/fortress.pdf, built from the landed text", which step 2 asks of a commit that touches a path outside explorations/ (climb batches 25 and 26 amended their commit for it).',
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
'Return the structured result: the hash main is at, the branches pushed (empty when held), pushHeld and heldBy, what was cleaned up, in skillTouched the paths of step 2\'s check of .claude/, and in microgptWalk the verdict lines of the three programs.',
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
    skillTouched: { type: 'array', items: { type: 'string' }, description: 'every path git diff --name-only <the gather\'s headBefore> HEAD -- .claude/ prints, step 2\'s command; empty if none' },
    summary: { type: 'string' },
  },
  required: ['mainHead', 'pushed', 'pushHeld', 'microgptWalk', 'skillTouched', 'summary'],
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
    'Test first still holds: if the earlier attempt made the edit before its test was seen failing, see the test fail on the base\'s code with the old code tool (the skill\'s worktrees.md, "Running the old code"), never by reverting and rebuilding your worktree, and say so in REPORT.md.',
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
    'A fix already committed is not made again: read its diff, and confirm in its transcript (this run\'s directory, your own label with :attempt) that its test was seen failing before it and passing after; a fix whose test was not is finished, not redone. Uncommitted edits are a fix in progress: read them, and finish or discard them.',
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
    'You are in the main tree, ' + MAIN + '. Read git log --format="%h %s" ' + BASE + '..HEAD and git status --short. A commit titled "' + COMMIT_TITLE + '" is the earlier attempt\'s step 1: do not make it again, and finish what it left in one more commit. Lines "# repair-tests", "# repair-ungated" or "# microgpt-walk" already in ' + GATE_DIR + '/summary.txt are the earlier attempt\'s: do not copy the gate\'s summary over the file again, and do not append them twice.',
    'If ' + MG_LOG + ' exists, step 0 was taken: do not start the check again; wait for it.',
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
return finish({ landed: !!(commit && commit.pushed && commit.pushed.length), pushHeld: heldBy.length > 0, heldBy, holdsSettled, besideGate: beside, microgptWalk: commit && commit.microgptWalk })
