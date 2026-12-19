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
// Generated by explorations/compile-ladder/plan-42/manifest/gen42.py --run 1 from
// CLIMB-BATCH-42.md (section 4, each rung's section word for word; section 1, the
// manifest fields; section 6, the intro of run 1) and the briefings of lists42.py;
// check42.js checks it.
// The record holds runs: run 1, climb batch 42 (H, A, C, Z, F, D, L, T, E, U, W1); run 2, climb batch 42b
// (K1, Q, G, S, B, W2, M1, M2); run 3, climb batch 42c (I and the rungs of its amendment).
// Climb batch 42: rungs H, A, C, Z, F, D, L, T, E, U, W1, the manifest's order; none lands only with another.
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

const BATCH = '42'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-42.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-42/manifest/lists42.py'

const H_SECTION = [
"**The mission.** R-1490 and R-1496: two caches of generic instances in the run time return the entry for a key and never check it (explorations/reviews/jvm-name-collisions-2026-12-17/RANKED.md, items 2 and 9; loader-runtime-verified.md, findings 1 and 2). Line citations are of the base. First, a generic method's instances. At each call the code generator pushes a 64-bit hash of the static arguments' text, MagicNumbers.hashStringLong (compiler/codegen/CodeGen.java:9246, in emitFindGenericMethodClosure), and the text. The finder that it writes for the method (generateGenericMethodClosureFinder, :4027-4113) reads the method's table by the hash (:4068) and returns any entry. Only on a miss does it call RTHelpers.findGenericMethodClosure (runtimeSystem/RTHelpers.java:87-120), whose loadClosureClass(long, BAlongTree, String) (:128-157) loads the class wanted and then returns the table's entry, never comparing the two (:136-141). Two calls whose texts hash alike run one instance: the probe LoaderMethodHash.fss prints the first call's instance for the second, on both libraries, and walk prints RIGHT. Every compiled generic method call goes through this cache, microGPT's among them. Second, a dispatch method's generic arm and an opened-size call: RTHelpers.loadClosureClass(BAlongTree, String, RTTI[]) (:160-182) keys the instance by a sum of each static argument's serial number times a constant for its place (:164), and returns any entry under the sum (:168-170). Two instances whose sums meet share one: the probe LoaderSumKey.fss dies with a ClassCastException between two instances of Box, on both libraries, and walk prints RIGHT. Each call names its own instance (Specification/basic/trait-parameters.tex, \"Type Parameters\"), and the paths must agree (P-180). You check each hit, and keep the keys.",
"",
"**The decisions this rung builds.** P-180. Section 3's forks X3, X11 and X12.",
"",
"**What you build, in order.**",
"1. **The tests first.** Two compiled run tests in one_library_tests/ (link, run, run_out_contains=PASS), each program asserting each call's instance inside, written into the file of an existing family of generic-instance run tests there where one is, else into one new family file for both, one_library_tests/GenericInstanceCacheCollisions.fss (the curator's rule for test files, section 3, X18): one case from the probe LoaderMethodHash.fss, one from LoaderSumKey.fss, both in explorations/reviews/jvm-name-collisions-2026-12-17/probes/. The hashed text holds the component's name, so the probe's two names collide only in the probe's component: make two names whose texts hash alike in your test's component with HashCollide.java, beside the probe (its head gives the command), and check them with its check before you write them. The sum's collision rests on the order in which the probe makes its twenty types, not on names: keep that order. Each case fails on the base; echo the failure you expect, and see it.",
"2. **The check** (fork X12). On a hit, each cache compares what the entry was made for with what the call wants, and on a mismatch makes or finds the instance wanted. The tables and their keys stay. A hit costs one comparison more and builds no string. Both cases pass.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The two cases first (step 1).* They catch a call that runs another call's instance, a wrong value or a ClassCastException. Nothing that runs makes two keys collide: the review's probes found it. The smallest thing is one program with two colliding names and one with two colliding sums.",
"- *No atomic run asked here.* A check that races under four threads fails the gate's atomic runs; the four-thread runs that the skill asks of a change of the run time are its rule (tests-running.md, \"When to run a whole suite\"), not this section's. Nothing is put in.",
"- *No walk test.* Walk keeps no such cache and prints RIGHT today, so a walk copy of the cases catches nothing. Nothing is put in.",
"",
"**The stages.** None: your edits are in the code generator's finder and the run time. List your files (STAGE_BLIND).",
"",
"**For the skeptic.** The drift check (section 3): the instance that a cache returns is a dispatch choice; a check that decides the instance otherwise than by what the entry was made for, or a second cache beside these, is a finding.",
"",
"**Rows.** The gather closes 1490 and 1496 with your test file, each by its case.",
"",
"**Specification.** No sentence names a cache. Report any sentence that your change makes false.",
"",
"**For the landing.** No FACTS entry and no passage of the skill names these caches (the review's search). Quote in record.md any sentence that your change makes false, with the words that make it true.",
"",
"**Files.** runtimeSystem/RTHelpers.java (the two loadClosureClass that read a table, and the two findGenericMethodClosure where the check needs them), compiler/codegen/CodeGen.java (generateGenericMethodClosureFinder alone), runtimeSystem/BAlongTree.java where an entry must carry what it was made for; your test file. Not: CodeGen.emitFindGenericMethodClosure and useful/MagicNumbers.java, since the keys stay; runtimeSystem/MethodInstantiater.java, whose visitMethodInsn writes the hash into a stamped instance (:232), K1's file in run 2; compiler/OverloadSet.java, whose generic arm calls the sum's cache, K1's; CodeGen.openedSizeCall (:10081) and the tables' creation; runtimeSystem/Naming.java. These call the caches or make them, and need no edit while the keys and the signatures stay.",
"",
"**Reserved points.** A caller of the caches outside your files that the check needs. A hit whose check needs more than a comparison.",
"",
"**Overlaps by file.** CodeGen.java with C (forMethodInvocation and the owner helpers, :8768-9189), Z (forObjectDeclPrePass's end and forTraitDecl) and F (the numeral places from :9623), each patch at declarations far from yours (:4027-4113); no declaration is shared, and the gather applies the rungs of a shared file by their lowest edited lines, you first in this file.",
].join('\n')

const A_SECTION = [
"**The mission.** R-18: a type alias, type Idx = ZZ32, stops both paths at the index builder (scala_src/typechecker/IndexBuilder.scala:187, 'Not yet implemented: TypeAlias'). The Working Draft defines aliases (Specification/basic/types-vals-vars.tex, \"Type Aliases\"): static parameters allowed, recursion refused, no new type, every use expanded before type checking. The curator's P-197 builds them, and the one library declares the double-struck spelling of each of its number types as an alias (P-197; the specification's rendering rule, basic/lexical-structure.tex:1533). The alias probe (explorations/compile-ladder/plan-42/probes/type-aliases/: REPORT.md, patch.diff, its programs) expands every alias in one pass, compiler/TypeAliasExpander.java, run from compiler/PreTypeCheckDesugarer.java, the phase that both paths run before the checker; its finish-up, done at f168f04eae, adds the export check of an api's aliases that fork X21 settles, the trait table's fix with its test, the one library's double-struck aliases and the rung's tests, each seen red on the base, ran the suites, step 7, the demo driver and both stages with the checker's timing on the final code, and tried the aliases of a where clause and those with bool, int or opr parameters. Its report's section \"The patch, finished\" is your list: what the patch holds, what it ran on its last code state, and what it leaves. Its export check compares an api's alias with the component's after expansion (its decision 2); the specification compares the text (basic/components/source-code.tex, \"Export Statements\", the footnote: \"compared after ASCII conversion and scanning\"), so a component's type A = B, B its own alias of ZZ32, satisfies the api's type A = ZZ32 on the patch where the text refuses it: a departure that lands with the patch, recorded as a row (step 3), and that rung A2 of run 3 fixes (fork X21). You apply the finished patch to the base, take the steps that section leaves to the rung, and land it through the gate.",
"",
"**The decisions this rung builds.** P-197, P-148, P-180, P-181 (two overloads that differ only by an alias are one declaration twice, a static error). Section 3's forks X3, X21, X22 and X24.",
"",
"**What you build, in order.**",
"1. **The patch.** git apply --check of patch.diff on your worktree, then git apply, one commit; git diff --stat of its paths against the base names its files and no other.",
"2. **The build** once, ant compileAll and the library order, for your skeptic's programs. Run again no test, suite or stage that \"The patch, finished\" reports on the patch's last code state, which your tree's source is (step 1): cite it.",
"3. **What \"The patch, finished\" leaves to the rung,** each a step of its own, in its order. The suites that the skill's rule asks for a change of a phase that both paths share (ant testFast, which holds testQuick's tracks, and ant testSystem), step 7, the demo driver, the count stage with the checker's timing (P-148) and the distance stage were run by the finish-up on the final code: cite them, run none again. (a) The where-clause alias (WhereTypeAlias), the one kind that the finish-up's run shows as a gap (its draft row W; fork X24): build it here, test first, where the change is small, in the expander and the disambiguator's where scope; else it goes to rung A2 of run 3 (section 5), and the gather files row W. (b) The int and opr aliases, which work on every path: one case each into tests/TypeAliasExpansion.fss, the family's home, no test first, since they pass today (fork X18). A bool alias is no gap of aliases (R-763, R-764): nothing is built. (c) The export check's comparison (fork X21): write one program beside the probe's, explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss with its api AliasExportTextApi.fsi, the api declaring type A = ZZ32 and the component type B = ZZ32 and type A = B; run it once on your tree under walk and compiled on the one library, where the patch accepts it and the specification's text refuses it; give the gather the row's draft in record.md, in the ledger's form: the departure as its claim, the program as its reproducer, basic/components/source-code.tex, \"Export Statements\" as its citation, and A2 as its fix. Change the comparison here in no way: it needs an api's alias declarations kept unexpanded, which reaches TypeWellFormedChecker.scala, Z's file in this run.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The apply and the paths' list (step 1).* It catches a patch that applies to another tree than the finish-up's. Nothing that runs compares the rung's tree with that state. The smallest thing is git apply --check and one git diff --stat.",
"- *The build (step 2).* It catches a tree that does not build in a fresh worktree. The gather's build catches it too, but only after the whole run has composed, and your skeptic's programs need a build of your tree. The smallest thing is one ant compileAll with the library order.",
"- *No suite, stage or timing by the rung.* A program that the new pass breaks, a new refusal in the one library or a slowdown of the pass before the checker are already measured: the finish-up ran ant testFast, ant testSystem, step 7, the demo driver and both stages with the checker's timing on this code state, and the gate runs the suites and the stages again on the merged tree. Nothing is put in.",
"- *The where-clause alias, where step 3 (a) builds it.* Its test catches that kind still refused or expanded wrongly. Nothing runs such an alias today: the finish-up's AliasWhere.fss is refused. The smallest thing is one case in the family's file of alias tests, under walk and compiled.",
"- *The int and opr cases (step 3 (b)), no test first.* They catch a later change that stops either kind on a path. Nothing that runs holds one: the finish-up ran them as probe programs, not tests. The smallest thing is one case each in the family's home.",
"- *The export comparison's program (step 3 (c)).* It shows the departure that the row records, a component accepted on both paths where the specification's text refuses it. Nothing that runs holds such a component: the patch's tests declare each alias again the same. The smallest thing is one program, run once on each path, which the row cites.",
"",
"**The stages.** Both, once, with the checker's timing, only where step 3 asks them; else none by you, and you cite the finish-up's run. Your skeptic runs the count stage itself, as for every change of the checker.",
"",
"**For the skeptic.** The drift check (section 3): an alias makes no new type and chooses no representation (P-197); a place that keeps an alias's name past the expansion, for a layout, a mangled name or a dispatch arm, is a finding (the probe's report, \"Questions for the curator\", question 3).",
"",
"**Rows.** The gather closes R-18 with your tests; its line for TypeAnalyzer.scala (:716) is current since the record pass of 2026-12-18. It adds the finish-up's draft row W (the where-clause alias; REPORT.md, \"Defects\") unless step 3 (a) builds it, the row of the export comparison from your record.md (step 3 (c)), both for rung A2, and the finish-up's note N to R-764.",
"",
"**Specification.** basic/types-vals-vars.tex, \"Type Aliases\", and basic/components/source-code.tex, \"Export Statements\", give the rules that you build; the footnote of \"Export Statements\" is departed from until A2 (step 3 (c)), and the finish-up lists three sentences that the patch makes false (\"Sentences of the specification made false\"): report them, and any other.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none. The finish-up's section \"For FACTS\" drafts the entries; its limit \"compared with aliases expanded\" is the row of step 3 (c).",
"",
"**Files.** The files of patch.diff, as \"The patch, finished\" lists them: compiler/PreTypeCheckDesugarer.java, the new compiler/TypeAliasExpander.java, compiler/disambiguator/TypeDisambiguator.java, scala_src/typechecker/IndexBuilder.scala, TraitTable.scala and ExportChecker.scala; Library/FortressLibrary.fsi and .fss, the double-struck aliases after ZZ's declaration (.fsi:781, .fss:1286); the tests, in tests/, test_library/ and one_library_tests/. For step 3 (a), the expander and the disambiguator's where scope; for (b), tests/TypeAliasExpansion.fss; for (c), the program and its api beside the probe's programs under explorations/compile-ladder/plan-42/probes/type-aliases/. Not: TypeWellFormedChecker.scala, Z's in this run.",
"",
"**Reserved points.** A difference between your tree's source and the finished patch's state. A test that fails in your tree. A program of the tracks or of step 7's list whose verdict changes. A slowdown of the count stage of several times.",
"",
"**Overlaps by file.** Library/FortressLibrary.fsi and .fss with C (holds at Maybe and UniqueItem from .fsi:1080, isEmpty at a range trait, .fss:4476), at declarations of their own; none other in this run. B, whose integer types' declarations end just above your aliases, is run 2's.",
].join('\n')

const C_SECTION = [
"**The mission.** A field access is a call of a getter, and an assignment to a field a call of its setter, both dotted methods (Specification/basic/expressions/field-access.tex, \"Dotted Field Accesses\"; basic/traits.tex, \"Method Declarations\"). The compiled checker takes a getter or a setter by a path of its own, the least of the candidates by the subtyping of their self types, a partial order (scala_src/typechecker/impls/Common.scala:59-83, getGetterType, getSetterType), and the code generator picks the getter's owner a second time (compiler/codegen/CodeGen.java, forMethodInvocation and its helpers at :8768-9182). So the order of a bound's list decides a read through two bounds (R-1113), an object's own setter is taken over an inherited one that applies (R-1524), and the Meet Rule skips the getters (R-1073) and the setters (R-1534) that a trait inherits from sibling traits, which it refuses as methods. The getter probe (explorations/compile-ladder/plan-42/probes/getter-method-checking/: REPORT.md, PROTOTYPE.md, prototype.patch) built one path: a read and an assignment are judged by the comparison that every dotted call makes, the checker's getter and setter pickers and the code generator's second pick are deleted, and the one library declares holds and isEmpty at each meet that the Meet Rule then asks for. It was finished at 54b9224944 (PROTOTYPE.md, \"The finish\"): the patch holds the rung's tests, four of them seen failing on the base's code through the harness (XXXTwoBoundsMemberAmbiguousChecker, SetterTwoBoundsOneApplies, XXXGetterSetterMeetRuleInherited and XXX6at.test's respelled line) and five guards green on the base and on the patch alike (GetterReadMostSpecific, CompoundAssignFieldIntersection and the three walk copies), and on the patch ant testFast and ant testSystem pass whole, the count and the distance stay 0, and the checker's time shows no change. You apply the patch to the base, check it, and land it through the gate. The patch renames compiler_tests/XXXGetterBoundOrderChecker to XXXTwoBoundsMemberAmbiguousChecker, the test that the earlier record gave rung Q: Q keeps R-1491 alone. The patch does not close R-1071, a getter read on self in a trait with a comprises clause, whose probe gives the same two errors before and after (PROTOTYPE.md, \"The programs, before and after\"), nor R-1535, a dotted call through two unrelated bounds, which every dotted call's comparison accepts and which needs its own audit (PROTOTYPE.md, \"DR-2\"; section 5, run 3).",
"",
"**The decisions this rung builds.** P-181 (an order of declarations never decides a call: the call is refused or a rule decides it), P-180, P-148. Section 3's forks X3 and X22.",
"",
"**What you build, in order.**",
"1. **The patch.** git apply --check of prototype.patch on your worktree, then git apply, then one commit of it whole, with the generated node classes as the patch holds them (Fortress.ast grew one field of FieldRef). Your tree's source then equals the probe's last code state: git diff --stat of the patch's paths against the base names the patch's 54 files and no other.",
"2. **The build** once, ant compileAll and the library order (build-and-caches.md), for your skeptic's programs. Run no test, suite or stage again: your tree's source is the probe's last code state (step 1), on which the probe saw four of the rung's tests fail on the base and pass on the patch, its five guards pass on both, and ran the whole tracks, the count stage and the checker's timing (PROTOTYPE.md, \"The finish\" and \"The checker's time\"); cite those runs.",
"3. **The rows' notes,** for the gather, in record.md: the closes of R-1113 (both halves), R-1073, R-1524 and R-1534 by the tests that the patch holds (\"Rows\", below); a note on R-1071 that the shared lookup refuses the method on self too, 'No such method (Q & {R}).mm.' (REPORT.md, \"Ledger rows\"); and the patch's lines added and removed, from PROTOTYPE.md, \"Lines added and removed\", with the copies it deletes.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The apply and the paths' list (step 1).* It catches a patch that applies to another tree than the probe's, or a file of the probe's state that the patch does not hold. Nothing that runs compares the rung's tree with the probe's state. The smallest thing is git apply --check and one git diff --stat.",
"- *The build (step 2).* It catches a tree that does not build in a fresh worktree, a generated node class left out. The gather's build catches it too, but only after the whole run has composed, and your skeptic's programs need a build of your tree. The smallest thing is one ant compileAll with the library order.",
"- *No test, suite, stage, timing or demo run again.* A test, a track, the library's count or the checker's time that this code state fails is already measured: the probe ran each on it, and the gather and the gate run the tests, the demos and the suites again on the merged tree. So nothing is put in.",
"",
"**The stages.** None by you: the probe ran both on this code state, with the checker's timing (PROTOTYPE.md, \"The library part, built\" and \"The checker's time\"); cite them. Your skeptic runs the count stage itself, as for every change of the checker. List your files.",
"",
"**For the skeptic.** The drift check (section 3, \"The drift check, for every skeptic\"): the one path chooses a getter's and a setter's declaration, a dispatch choice; a second place that chooses one, left in the checker or the code generator, is a finding.",
"",
"**Rows.** The gather closes 1113 with XXXTwoBoundsMemberAmbiguousChecker and SetterTwoBoundsOneApplies, 1073 and 1534 with XXXGetterSetterMeetRuleInherited, and 1524 with SetterTwoBoundsOneApplies; it notes R-1071 as step 3 gives it. R-1535 stays open (section 5, run 3).",
"",
"**Specification.** basic/expressions/field-access.tex, \"Dotted Field Accesses\", and advanced/overloading.tex, \"Meet Rule\", give the rules that the patch builds. Report any sentence that your change makes false.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill (compiler.md, \"The checker's gaps\"; any passage on the code generator's choice of a getter's owner) that the patch makes false, with the words that make it true; edit none.",
"",
"**Files.** The 54 files of prototype.patch: the checker's OverloadingChecker.scala (toMethodArrows, getterArrow, deleted, checkProvider, checkOverridingReturnType, checkOverridesSomething, isSetter), impls/Functionals.scala, impls/Common.scala, impls/Misc.scala, impls/Operators.scala, disambiguator/ExprDisambiguator.scala (one line at :466), exceptions/ApplicationError.scala; the desugarers AssignmentAndSubscriptDesugarer.scala, AssignmentDesugarer.scala and DesugaringVisitor.java; astgen/Fortress.ast and the node classes generated from it, nodes_util/ExprFactory.java, tools/FortressAstToConcrete.java; compiler/codegen/CodeGen.java (forMethodInvocation and the owner helpers at :8768-9182); Library/FortressLibrary.fsi and .fss (holds at Maybe and UniqueItem, isEmpty at a range trait) and Library/RangeInternals.fsi and .fss (isEmpty at the range objects); the nine tests and compiler_tests/XXX6at.test's one line. No file beyond them.",
"",
"**Reserved points.** A difference between your tree's source and the probe's state. A test of the nine that fails in your tree.",
"",
"**Overlaps by file.** Six files are shared in this run, each at declarations of its own, and the four finished patches compose cleanly on the base in either order, no two at one declaration (section 9, \"Before the launch: the composition check on the finished patches\"): CodeGen.java with Z (forObjectDeclPrePass's end, forTraitDecl), F (the numeral places) and H (generateGenericMethodClosureFinder); Functionals.scala and ApplicationError.scala with Z (checkApplicable and an import; NotApplicableError's neighbour); OverloadingChecker.scala with D, whose declarations (checkOverloading(containingKindAndName, ...), checkBoundAny, validOverloading, validOverloadingInner, meetRule, coverageRule) are not yours, and the gather applies you first (your lowest edited line, :206, below D's); Library/FortressLibrary.fsi and .fss with A, whose aliases follow ZZ's declaration (.fsi:781, .fss:1286), far from yours. No other rung of this run edits RangeInternals: S, which renames the comparisons' meet there, is run 2's.",
].join('\n')

const Z_SECTION = [
"**The mission.** A where clause may state conditions and equations over a declaration's nat and int parameters (Specification/basic/trait-parameters.tex, \"Where Clauses\"); the binary chapter states its words' bounds so (Specification/advanced-lib/binary.tex). Today the checker decides such a condition only at a numeral's coercion, walk stops at load on any condition of a trait or object (R-1522) and forms a member's types where its condition fails (R-1523), the ASCII <= and >= of a where clause do not parse (R-1521), and the class loader makes a nat size below 0 (R-675). The design (explorations/reviews/size-conditions-design-2026-12-18.md, section 3.1, Step 1) computes each condition exactly wherever its sizes are numerals; the probe (explorations/compile-ladder/plan-43/probes/size-conditions/: REPORT.md, size-conditions.patch) built every part of it, finished at e899016721: one evaluator, nodes_util/SizeConditions.java, which the checker and walk call; the checker's conditions at calls, at a type's use and at every coercion, an open condition met only where a clause around the call states it alike (review-queue item 682's default) and any bracketed size as an exponent (item 683's default); walk deciding at each instance and leaving a member unformed where its condition fails; the class loader refusing a size outside its kind or a class whose condition fails, from data that the code generator writes; the parser taking a bracketed exponent and <= and >=; 22 gated tests, each seen red on the base and green on the change, and NatArithBeyondRun turned to assert the loader's refusal. On the patch the suites pass whole (testFast, testSystem), the four-thread atomic runs give 72 of 72, the count stage's table is the base's and its time within noise. One defect that the patch brings in was found since, by the binary-word link probe (explorations/compile-ladder/plan-43/probes/binary-word-link/REPORT.md, its draft row DR-1): walk stops at load, 'IllegalArgumentException: fromIndex(1) > toIndex(0)', where an object inherits a functional method whose size condition fails at its instance, since the patch gives the unformed member an empty parameter list and MethodClosure.adjustParameterList removes self's index from it. That probe's unformed-functional-method-guard.patch holds a one-line guard, which leaves an empty list alone, and its walk test, tests/SizeConditionFunctionalMethodUnformedWalk.fss; it applies on the patch's tree. You apply the patch to the base, then the guard, its test first, since the patch brings the defect in (P-180), write the specification's text that it owes, and land it through the gate. Steps 2 to 4 of the design are not yours (review-queue item 685), nor conditions on bool parameters, which wait on R-406.",
"",
"**The decisions this rung builds.** The curator's word of 04:59 UTC on 2026-12-18 to build Step 1 (\"I guess we should build this\"); P-55, P-173, P-180; review-queue items 682 and 683 at their defaults, which the patch builds. Section 3's forks X3, X22 and X23.",
"",
"**What you build, in order.**",
"1. **The patch.** git apply --check of size-conditions.patch on your worktree, then git apply, one commit; the two generated parsers are not in the patch, and ant compileAll makes them again from the .rats files. git diff --stat of the patch's paths against the base names its files and no other.",
"2. **The guard's test.** From explorations/compile-ladder/plan-43/probes/binary-word-link/unformed-functional-method-guard.patch, its new file alone (git apply --include of its path), tests/SizeConditionFunctionalMethodUnformedWalk.fss, one commit.",
"3. **The build,** ant compileAll, which makes the two parsers again; then the guard's test through harness-one.sh under walk, its expected failure echoed and seen: walk stops at load, 'IllegalArgumentException: fromIndex(1) > toIndex(0)'. Run no other test, suite or stage: your tree's source at step 1 is the probe's last code state, on which the probe saw the rung's tests fail on the base and pass on the patch, and ran testFast, testSystem, the four-thread atomic runs and the count stage with its time (REPORT.md, \"The gated tests\" and \"The suites, the count stage and the checker's time\"); cite those runs.",
"4. **The guard,** the rest of that patch, one line of MethodClosure.adjustParameterList (interpreter/evaluator/values/MethodClosure.java:58 on your tree), its own commit; then ant compileAll and the library order, for the test and your skeptic's programs, and the guard's test through the harness, passing.",
"5. **The specification's text,** in the revision form (specification.md), the design's part (g) less its last point, which is the word rung's: an Appendix I entry (say revival-size-conditions) and its paragraph in \"Where Clauses\" (basic/trait-parameters.tex): a size condition or equation is a boolean static expression, decided at each instance; the checker refuses a call, a coercion or a type whose condition it computes false, or, at a call, cannot show from the clauses around it; a member whose condition fails at an instance does not exist there; and the grammar's exponent of a size, any bracketed size, where the grammar gives it.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The apply and the paths' list (step 1).* It catches a patch that applies to another tree than the probe's. Nothing that runs compares the rung's tree with the probe's state. The smallest thing is git apply --check and one git diff --stat.",
"- *The builds (steps 3 and 4).* They catch a tree that does not build in a fresh worktree, the regenerated parsers among it. The gather's build catches it too, but only after the whole run has composed, and the guard's test, before and after the guard, and your skeptic's programs need a build of your tree. The smallest thing is one ant compileAll before the guard and one with the library order after it.",
"- *The guard's test (steps 2 to 4), first.* It catches walk stopping at load where an object inherits a functional method whose size condition fails at its instance, which the patch brings in; once a library type is such an object, as the word rung's integer types would be, every walk program stops. Nothing that runs catches it: the suites pass on the patch, so no test that runs makes such an object. The smallest thing is the probe's one walk test, seen failing on your tree before the guard and passing after it.",
"- *Step 5's text, with no build of the specification by the rung.* A revision box or an entry that does not typeset would be the wrong outcome. The gather builds the specification once on the merged text where a rung edited it (climb-batch-workflow.md, \"Gather\"). So nothing is put in.",
"- *No other test, suite, atomic run or stage run again.* A test, a suite, the loader under four threads or the library's count that the patch's code state fails is already measured: the probe ran each on it, and the gather and the gate run them again on the merged tree, the guard in it. So nothing is put in.",
"",
"**The stages.** None by you: the probe ran the count stage on this code state with its time; cite it. Your skeptic runs the count stage itself, as for every change of the checker. List your files.",
"",
"**For the skeptic.** The drift check (section 3): the code generator's new tag of a nat parameter and the size conditions it writes into a template's translation data are a naming-table entry, and the loader's refusal is a rewrite that the class loader makes; a second place that decides a size condition, beside SizeConditions, is a finding. With the guard, a call of such a method at such an instance fails under walk as its dispatch finding no overload, not with the condition's words, as the probe showed; a fix that keeps the condition's words at the call is not asked of this rung.",
"",
"**Rows.** The gather closes 675 with NatArithBeyondRun, 1521 with SizeConditionComparisonsWalk, 1522 with SizeConditionTypeLoadsWalk and 1523 with SizeConditionMemberUnformedWalk. R-513 and R-1237, met by the probe and not fixed, stay; walk's coercion at a generic function's declared return type is R-387's gap (the record pass of 2026-12-18), which stays. The binary-word link probe's DR-1, which the patch brings in and the guard fixes, is filed as no row.",
"",
"**Specification.** Your step 5 writes it. Report any other sentence that the patch makes false: basic/trait-parameters.tex, \"Where Clauses\", and the binary chapter's bounds first.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill that the patch makes false (F-547, what the where clause's size conditions check today, first), with the words that make it true; edit none.",
"",
"**Files.** The files of size-conditions.patch and of the guard's patch: nodes_util/SizeConditions.java, new; the checker's CoercionOracle.scala, impls/Functionals.scala (checkApplicable, an import), staticenv/KindEnv.scala, useful/STypesUtil.scala (makeArrowFromFunctional's neighbours, an import), TypeWellFormedChecker.scala, exceptions/ApplicationError.scala; walk's Numerals.java, FunctionClosure.java, EvalType.java, BuildEnvironments.java, types/FTypeGeneric.java, values/FGenericFunction.java, values/GenericMethod.java, values/MethodClosure.java (applyMethod, and the guard's adjustParameterList); runtimeSystem/Naming.java, compiler/NamingCzar.java (an import, forKindInt, genericDecoration), compiler/codegen/CodeGen.java (forObjectDeclPrePass's end, forTraitDecl), runtimeSystem/InstantiatingClassloader.java (readAndExpandGenericThing); the parser's MayNewlineHeader.rats and Symbol.rats; the tests, the guard's among them. And your text in Specification/basic/trait-parameters.tex and Specification/appendices/changes.tex.",
"",
"**Reserved points.** A difference between your tree's source at step 1 and the probe's state. A test that fails in your tree. The guard's test passing at step 3, before the guard. A sentence of the specification that the patch makes false and that step 5 does not reach.",
"",
"**Overlaps by file.** Shared in this run, each at declarations of its own, the patches composing cleanly on the base, the guard with them, no two at one declaration (section 9, \"Before the launch: the composition check on the finished patches\"): CodeGen.java with C, F and H; Functionals.scala and ApplicationError.scala with C; NamingCzar.java with T (gensymTaskName, :1001) and L (the constant at :111, four lines below your import hunk's last line of context, :106); InstantiatingClassloader.java with F (the version constant at :78, and topLevelName at :223 and genericTemplateName at :574, which F makes public; none of them yours). No other rung of this run edits walk's files of yours, the parser or the specification.",
].join('\n')

const F_SECTION = [
"**The mission.** Three steps of one class writer, in order (P-199, P-200; the rung table's F1477a to F1477d). First, the frames fix (R-1477; F-521, F-536): to compute a frame where two types meet, ASM asks getCommonSuperClass, and the compiler's answer (compiler/codegen/ManglingClassWriter.java:39-57, FortressClassWriter.getCommonSuperClass) loads both classes; the class under construction cannot be loaded, so the answer falls back to java/lang/Object, and seven of the one library's number classes carry frames that the type-checking verifier refuses and load only by the version-50 fall-back. The fix records the class at visit and answers a join with it by ASM's rule, by name. Second, the no-load registry (P-200; F-537): one registry answers every question of two classes' common supertype from class headers, the class under construction, every class that a writer of the JVM has begun, the bytecode cache's jars and the class path, and the loader's stamped names worked out from their templates, in place of ASM's loading, so that no class is loaded, and no second copy of a library class made, while frames are computed; at compile, each jar's frames are computed again as it closes. Third, the raise (P-199; F-539, F-540): every class that the compiled path writes is written at version 69 (runtimeSystem/InstantiatingClassloader.java:78, JVM_BYTECODE_VERSION), where there is no fall-back, and since from version 53 the JVM refuses a write of a static final field outside <clinit>, which the numeral places make (R-1531), each place takes way (ii): its final field written in <clinit> alone, its value made into a private field by the place's method (perf-probes/frames-probe/raise-69/REPORT.md, section 7; raise-69-ii.patch), so that P-176's one value per place holds. The probe's patches are finished into one, explorations/perf-probes/frames-probe/rung-f.patch, after rung A's, with a section \"The patch, finished\" in explorations/perf-probes/frames-probe/REPORT.md: what the patch holds, its tests written first and seen failing, what it ran on its last code state, and what it leaves. You apply it to the base, take the steps that section leaves to the rung, and land it through the gate.",
"",
"**The decisions this rung builds.** P-199, P-200, P-176, P-180. Section 3's forks X3, X5 and X22.",
"",
"**What you build, in order.**",
"1. **The patch.** git apply --check of rung-f.patch on your worktree, then git apply, one commit; git diff --stat of its paths against the base names its files and no other.",
"2. **The build** once, ant compileAll and the library order, for your skeptic's programs. Run again no test, suite or measurement that \"The patch, finished\" reports on the patch's last code state, which your tree's source is (step 1): cite it. The patch's test of the join for the class under construction (a class that extends a run-time class, as ZZ32 extends FZZ32, with a join of this and a value of the superclass, defined at version 69 in a fresh loader and called) is among the tests it reports seen failing on the base.",
"3. **What \"The patch, finished\" leaves to the rung:** nothing to run. The finish-up compared two cold compiles of the one library's fourteen components jar by jar with jarcmp_norm.py, 14 jars, 3,321 entries, 0 differing, and the prelude's five, 583 entries, 0 differing (\"Two cold compiles compared, jar by jar\"): cite it. The whole tracks are the gate's, and the four-thread atomic runs that the skill asks of a change of the loader its rule (tests-running.md, \"When to run a whole suite\"); cite the finish-up's runs of them on the last code state. Give the gather, in record.md, the finish-up's draft row (\"Defects\": FortressBuiltin compiled alone with the other jars present differs from its cold compile in 8 of 49 classes, on the base too), as a new row.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The apply and the paths' list (step 1).* It catches a patch that applies to another tree than the finish-up's. Nothing that runs compares the rung's tree with that state. The smallest thing is git apply --check and one git diff --stat.",
"- *The build (step 2).* It catches a tree that does not build in a fresh worktree. The gather's build catches it too, but only after the whole run has composed, and your skeptic's programs need a build of your tree. The smallest thing is one ant compileAll with the library order.",
"- *The join's test, in the patch.* It catches a frame that records Object at a join with the class under construction, which at version 69 is a VerifyError (R-1477). The suites reach such a frame only through a class that a compile happens to write so. The smallest thing is the one JUnit test of the join, which the patch holds.",
"- *No whole track by the rung.* A class that the verifier refuses at 69, or a numeral place's refused write (R-1531; F-539 counted 768 tests that fail at 69 without way (ii)), fails the compiled tracks, which the gate runs on the merged tree and the finish-up on the patch. So nothing is put in.",
"- *Two cold compiles compared, by the finish-up.* It catches frames that depend on which jars the bytecode cache holds when a component compiles, the registry's forward references (F-537, its 15 of the cold library order), so that two compiles of one source differ, against F-354, and run 2's byte oracle of K1 would see differences that are F's. Nothing that runs compares two compiles of one tree; the byte oracle compares two trees. The smallest thing is the one comparison, once, which the finish-up ran on this code state: cited, not run again.",
"- *No testSystem, no testSpecData.* Walk writes no class of the compiled path, so neither suite reaches this change. Nothing is put in.",
"",
"**The stages.** None: your edits are in the class writer, the code generator's numeral places and the loader's version constant, which neither stage reads. List your files (STAGE_BLIND).",
"",
"**For the skeptic.** The drift check (section 3): the registry answers a join and chooses no value's representation, no store's layout and no mangled name; a second place that answers a join, or that loads a class while a frame is computed, is a finding; the version is one constant, and a second place that chooses a class's version is a finding, beside the native wrappers' and walk's writers, which are not this rung's (the clean-up pile's N2, section 5).",
"",
"**Rows.** The gather closes 1477 with StackMapJoinJUTest, and 1531 with none and the note that every compiled test fails at 69 without the change (F-539), as \"The patch, finished\" gives it. It adds the finish-up's draft row of the warm compile (step 3) as NEW-F-1, open, a sibling of R-1484.",
"",
"**Specification.** No sentence names a class-file version or a frame. Report any sentence that your change makes false.",
"",
"**For the landing.** FACTS entries that your change makes false or narrows: F-521 and F-536 (the fall-backs, gone), F-537 (a scratch prototype, now landed), F-539 and F-540 (the scratch patch, now landed), F-354 (its stamped counts, which the registry changes: F-537's 918 against 887 for CC64MandelbrotStored). Quote in record.md each sentence that your change makes false, with the words that make it true; edit no FACTS entry. For the skill writer: references/compiler.md, the passage that begins \"The class loader rewrites a template's bytes with ASM\", whose sentences on the seven classes, the fall-back and \"Do not raise the version.\" are false once you land.",
"",
"**Files.** The files of rung-f.patch, as \"The patch, finished\" lists them: compiler/codegen/ManglingClassWriter.java (the class under construction, the registry), compiler/codegen/CodeGenClassWriter.java where the registry holds a jar's classes until it closes, runtimeSystem/InstantiatingClassloader.java (the version constant, and topLevelName and genericTemplateName made public and static for the registry), compiler/codegen/CodeGen.java (the numeral places: NumeralCoercionSite, genericNumeralPlace's neighbours, emitNumeralSiteInitializers, emitNumeralCoercionSites), and the tests. No other file.",
"",
"**Reserved points.** A difference between your tree's source and the finished patch's state. A test that fails in your tree. A class of the tracks that the verifier refuses at 69. Two cold compiles that differ.",
"",
"**Overlaps by file.** Shared in this run, at declarations of their own, the four finished patches composing cleanly on the base in either order, no two at one declaration (section 9, \"Before the launch: the composition check on the finished patches\"): CodeGen.java with C (forMethodInvocation and the owner helpers), Z (forObjectDeclPrePass's end, forTraitDecl) and H (generateGenericMethodClosureFinder); InstantiatingClassloader.java with Z (readAndExpandGenericThing, :471), where your patch edits the version constant, topLevelName and genericTemplateName, none of them Z's, and no other finished patch calls the two that you make public. K1, whose call lines reach genericNumeralPlace, beside your numeral places, is run 2's.",
].join('\n')

const D_SECTION = [
"**The mission.** R-1497. In object Q[\\T\\], the checker refuses m(x: T) beside m(x: String) or m(x: ZZ32), 'Invalid overloading of m in object Q', but accepts it beside m(a: ZZ32, b: ZZ32) or m(p: (ZZ32, ZZ32)), which are one domain with m(x: T) at T = (ZZ32, ZZ32). The class loader then dies stamping Q[\\(ZZ32, ZZ32)\\], 'ClassFormatError: Duplicate method name \"m\"', since it writes the instance's element method without consulting the methods written (runtimeSystem/Instantiater.java:187-189), the refusal's late form (probe LoaderTupleDuplicate.fss; explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md, finding 3, its table of three forms). The program is invalid. A declaration with static parameters is read over every instance whose static arguments satisfy their bounds (Specification/advanced/overloading.tex, \"Declarations with Static Parameters\"); T is unbounded, so bounded by Any, which holds tuples; at (ZZ32, ZZ32) each m applies to every call that the other does, and neither is more specific, nor excludes the other, nor has a declaration at their meet. The checker's own refusal beside String reads the rule so. Walk refuses the instance only when it is made, its known departure (interpreter.md, \"What walk checks\"), which this rung leaves. Both paths already refuse a tuple parameter beside two parameters of its element types in one declaration set (CgTupleParamSameDomain.fss). The overloading check reads two domains in checkOverloading(containingKindAndName, ...) (scala_src/typechecker/OverloadingChecker.scala:720-816 at the base) through validOverloading and validOverloadingInner (:906-970): specificity, the Meet Rule, exclusion (oa.excludes), then coverage.",
"",
"**The decisions this rung builds.** P-180, P-148. Section 3's forks X3, X11 and X16.",
"",
"**What you build, in order.**",
"1. **The test first,** one family file, as the curator's rule for test files asks (section 3, X18): compiler_tests/TypeParameterBesideTupleDomain.fss, a plain component, with object Q[\\T\\] holding m(x: T) beside m(a: ZZ32, b: ZZ32), and object R[\\T\\] holding n(x: T) beside n(p: (ZZ32, ZZ32)); and compiler_tests/XXXTypeParameterBesideTupleDomain.test (tests=TypeParameterBesideTupleDomain, compile, compile_err_contains= the count of 2 errors and each refusal's words), the refusal test's form, an XXX-named .test over a plain component, since the harness reads a plain compile .test that expects errors red whatever the checker says (compiler_tests/XXXBoundCheckSameNameTwoScopes.test; ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:420). On the base it compiles; echo the failure you expect, and see it.",
"2. **The refusal** (fork X16). The test passes, and the refusal beside String stands as it is.",
"3. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first (step 1).* It catches the pair accepted, whose instance then dies in the loader. Nothing that runs holds such a pair: the review's probe found it. The smallest thing is one program of the two shapes, a count and the words.",
"- *The stages with the checker's timing (step 3).* They catch a declaration of the one library that the new refusal refuses, and a slowdown of the exclusion test, which runs for every pair of overloads. The gate's count stage shows a new refusal, reported and never red, and nothing times the checker but this step (P-148). The smallest thing is one count stage with its timing on the base and on your change.",
"- *No run of step 7's list.* A listed walk program that the new refusal refuses compiled fails the gate's step 7 on the merged tree, where the review judges whether its failure is right by the specification. Nothing is put in.",
"- *The whole suites* are the skill's rule for a change of the checker (tests-running.md, \"When to run a whole suite\"); this section asks none beyond it.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala, which both stages run.",
"",
"**For the skeptic.** The drift check (section 3): the refusal decides which overloads stand, which no other place than the overloading check may decide; a second place, in the loader or the code generator, is a finding.",
"",
"**Rows.** The gather closes 1497 with XXXTypeParameterBesideTupleDomain. The open rows that cite OverloadingChecker.scala, R-545, R-813, R-814, R-817, R-835, R-918, R-1096, R-1304, R-1438, R-1439 and R-1440, each stay unless small (fork X3); R-1073 is C's, and R-1494 rung G's, of run 2.",
"",
"**Specification.** No sentence is expected to become false: the specification refuses the pair. Report any sentence that your change makes false.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill (compiler.md, \"The checker's gaps\") that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** scala_src/typechecker/OverloadingChecker.scala (checkOverloading(containingKindAndName, ...), checkBoundAny, validOverloading, validOverloadingInner and the rules that it calls, meetRule and coverageRule among them), and the oracle's exclusion test where the rule needs it there; your test. Not: C's declarations of the same file, toMethodArrows, getterArrow, checkProvider, checkOverridingReturnType, checkOverridesSomething and the kind tests beside isGetter; runtimeSystem/Instantiater.java, whose visitMethod is K1's, of run 2; walk; the library.",
"",
"**Reserved points.** A declaration of the one library or a program of the tracks that the new refusal refuses, which the count and the tracks show. A program of step 7's list whose verdict changes. A slowdown of the count stage of several times. A rule that you cannot build without one of C's declarations.",
"",
"**Overlaps by file.** C: OverloadingChecker.scala, where C's patch edits the declarations named above and you edit yours; no declaration is shared, and the gather applies C first, its lowest edited line, :206, lying below yours (fork X1).",
].join('\n')

const L_SECTION = [
"**The mission.** R-1500. The desugarer lifts each coercion to a top-level function named coerce_ and its type's name (compiler/NamingCzar.java:111, LIFTED_COERCION_PREFIX; makeLiftedCoercionName, :1923-1925). NodeUtil.isLiftedCoercion (nodes_util/NodeUtil.java:1546-1549) takes every function whose name starts so for a lifted coercion, and the index builder makes it a Coercion (scala_src/typechecker/IndexBuilder.scala:449-451), whose constructor casts the return type to a trait type (compiler/index/Coercion.java:62-67). So a program's own function coerce_Celsius(x: ZZ32): Celsius stops walk and the compiled path alike before the checker, 'ClassCastException: ... VarType cannot be cast to ... TraitType': the probe CgCoercePrefixCall.fss; named coerceCelsius, it prints 1005 on walk and on both libraries (codegen-dispatch-verified.md). coerce_Celsius is an identifier and no reserved word (basic/lexical-structure.tex, \"Reserved Words\"). The prefix's other readers read the constant: CodeGen.java:9706, :9720 and :9946, scala_src/typechecker/CoercionOracle.scala:850, scala_src/typechecker/TypeWellFormedChecker.scala:65 through isLiftedCoercion, and walk's interpreter/evaluator/values/Coercions.java (:56, :123, :157, :253-256). Only compiler/desugarer/NumeralCoercionFoldJUTest.java:56 and :66 spell it. No library file and no test names a function coerce_... (a grep, outside Library/incomplete/, which no build reads). The index is built for both paths, so your change reaches walk.",
"",
"**The decisions this rung builds.** P-180. Section 3's forks X3, X11 and X14.",
"",
"**What you build, in order.**",
"1. **The test first,** one program on both paths, as the curator's rule for test files asks (section 3, X18): tests/OwnFunctionNamedLikeCoercionWalk.fss with its .test, the probe's program, its value 1005 asserted inside, in the file of an existing family of generated-name tests there where one is. It fails under walk on the base through the harness; echo the failure you expect, and see it. Its compiled half: the program compiled and run on the one library on the base's code by explorations/coordinator/tools/old-fortress.sh with FORTRESS_LIBRARY=one (it stops before the checker), and on your tree, after step 2, by the gate's driver over a list of your own that holds tests/OwnFunctionNamedLikeCoercionWalk.fss one (gate.md, \"The suite on the compiled path\"), where it passes; the gate then tries it and it joins step 7's list.",
"2. **The prefix** (fork X14): LIFTED_COERCION_PREFIX takes the desugarer's mark for a generated name, Naming.GENERATED (U+270E, runtimeSystem/Naming.java:190), which no identifier holds; NumeralCoercionFoldJUTest reads the constant. The test passes on both paths.",
"3. **The stages** once on your final tree, with no checker timing: the checker reads which functions are coercions, and its code does not change.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first, under walk and compiled (step 1).* It catches a program's own function named like a lifted coercion taken for one, both paths stopping before the checker. Nothing that runs declares such a function: the review's grep found none outside Library/incomplete/. The smallest thing is one walk program that the gate's step 7 also compiles, so that no compiled twin holds the case twice.",
"- *The stages (step 3).* They catch a declaration of the one library that the checker no longer reads as a coercion under the new prefix. The gate's count stage would show it, but reported and never red. The smallest thing is one count stage and one distance stage on your final tree, with no timing.",
"- *No onelibrary track and no run of step 7's list.* A compiled program on the one library whose numeral coercion the renamed prefix breaks fails the gate's onelibrary track or its step 7 on the merged tree. The whole suites that the skill asks of a change of a shared phase are its rule (tests-running.md, \"When to run a whole suite\"), not this section's. Nothing is put in.",
"",
"**The stages.** Both, once, with no checker timing.",
"",
"**For the skeptic.** The drift check (section 3): the prefix is a mangled name that the checker, walk and the code generator read to decide what a coercion is; a reader that spells the prefix rather than reading the constant is a finding.",
"",
"**Rows.** The gather closes 1500 with OwnFunctionNamedLikeCoercionWalk.",
"",
"**Specification.** No sentence names the prefix. Report any sentence that your change makes false.",
"",
"**For the landing.** F-347 names the fold's method of a numeral coercion by the old prefix: quote the sentence in record.md with the words that make it true; edit no FACTS entry. For the skill writer: references/build-and-caches.md:133, whose example coerce_ZZ32 names a missing member by the old prefix.",
"",
"**Files.** compiler/NamingCzar.java (LIFTED_COERCION_PREFIX alone), compiler/desugarer/NumeralCoercionFoldJUTest.java (:56, :66); nodes_util/NodeUtil.java (isLiftedCoercion) only if the prefix alone cannot make the name one that no program spells; your test. Not: gensymTaskName, T's; Z's import, forKindInt and genericDecoration; CodeGen.java, whose three readers read the constant (:9706, :9720, :9946); the checker's Scala and walk's Coercions.java, which read it too.",
"",
"**Reserved points.** A reader of the prefix that spells it rather than reading the constant. A cache entry or a jar outside the build that holds the old names. A program of the tracks or of step 7's list whose verdict changes.",
"",
"**Overlaps by file.** T and Z: NamingCzar.java, where T edits gensymTaskName (:1001-1005) and Z's patch an import (:101-106, three lines added after :103), forKindInt and genericDecoration, and you edit the constant at :111, four unchanged lines below Z's hunk; no declaration is shared, and either order holds, since your edit is one line in place.",
].join('\n')

const T_SECTION = [
"**The mission.** R-1499. The code generator names a component's task class <component>$task<N>, numbered within the component since R-1488's fix (compiler/NamingCzar.java:1001-1003, gensymTaskName, called at compiler/codegen/CodeGen.java:6938), and a type of the component <component>$<name> (makeInnerClassName, :1040-1042). Neither checks the other, so an object or trait named task<N>, with N below the component's count of task classes, takes a task class's name, and the compile dies: the probe explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names/TaskObjectName.fss, 'ZipException: duplicate entry: TaskObjectName$task0.class' (generated-names-verified.md, finding 1). Walk prints 9, 7. task0 is an identifier and no reserved word (basic/lexical-structure.tex, \"Reserved Words\"). The code generator's other generated class names hold a character that no identifier holds, as a function expression's $fn@ (NamingCzar.gensymArrowClassName, :1018-1024). No library type and no model program is named task<N>, and no test names a task class (the verifier's grep; a grep of the test folders for $task and task<N>).",
"",
"**The decisions this rung builds.** P-180. Section 3's forks X3, X11 and X14.",
"",
"**What you build, in order.**",
"1. **The test first.** one_library_tests/ObjectNamedLikeTaskClass.fss with its .test (link, run, run_out_contains=PASS), in the file of an existing family of generated-name tests there where one is: an object task0 beside a parallel call, as the probe has them, each value asserted inside (9 and 7), then PASS. On the base the compile dies; echo the failure you expect, and see it.",
"2. **The name** (fork X14): the task class's name takes a character that no identifier holds, in its generated part, keeping the text $task that compiler/codegen/ArmInLineJUTest.java:85 finds and R-1488's number per component. The test passes.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first (step 1).* It catches a program's type named like a task class, whose compile dies on a duplicate entry. Nothing that runs names a type task<N>: the review's grep found none. The smallest thing is one program with an object task0 beside one parallel call.",
"- *No atomic run asked here.* A renamed task class that a parallel program no longer reaches fails the gate's atomic runs, whose every program forks tasks; any four-thread runs that the skill asks of a change of the code generator are its rule, not this section's. Nothing is put in.",
"- *No run of ArmInLineJUTest by the rung.* A name that no longer holds $task fails that test, which the gate's misc track runs. Nothing is put in.",
"",
"**The stages.** None: your edit names a class of the code generator. List your files (STAGE_BLIND).",
"",
"**Rows.** The gather closes 1499 with ObjectNamedLikeTaskClass.",
"",
"**Specification.** No sentence names a task class. Report any sentence that your change makes false.",
"",
"**For the skeptic.** The drift check (section 3): a task class's name is a mangled name; a second place that makes it, or a reader that parses it by another rule, is a finding.",
"",
"**For the landing.** F-354 (<component>$task<N>, R-1488's numbering) and F-507 (a task trace that names $task1 and $task2) give the task classes' names: quote in record.md each sentence that your change makes false, with the words that make it true; edit no FACTS entry.",
"",
"**Files.** compiler/NamingCzar.java (gensymTaskName alone); your test. Not: NamingCzar's descriptor functions and extendsClauseToInterfaces, K1's in run 2; LIFTED_COERCION_PREFIX, L's; Z's import, forKindInt and genericDecoration; CodeGen.java, where the name is taken (:6938) and needs no edit; ArmInLineJUTest.java, which needs none while $task stays.",
"",
"**Reserved points.** A reader of task class names that the new character breaks: the class loader's parse of a class name, the expanded jar, a trace that a test reads.",
"",
"**Overlaps by file.** L and Z: NamingCzar.java, where L edits the constant LIFTED_COERCION_PREFIX (:111) and Z's patch an import (:101-106), forKindInt (:2040-2044) and genericDecoration (:2173-2188), and you edit gensymTaskName (:1001-1005); no declaration is shared, and the gather applies the rungs of the file by their lowest edited lines.",
].join('\n')

const E_SECTION = [
"**The mission.** R-1493. The code generator writes into each component class a static method main, descriptor ()V: the springboard that makes the task pool and runs the component's compute, which calls run (compiler/codegen/CodeGen.java:707-765, generateMainMethod). MainWrapper.main finds it by name and parameters alone, cl.getDeclaredMethod(\"main\") (runtimeSystem/MainWrapper.java:96). A program that declares its own top-level main() compiles it to a second static method main of that class, whose descriptor returns FVoid, and the lookup may return either. The probe explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names/MainName.fss prints its own main's line under the prelude, and under the one library dies before run, 'ClassCastException: class java.lang.Thread cannot be cast to class ...FortressTaskRunner': the program's main runs outside any task (generated-names-verified.md, finding 2). Walk prints run. Execution calls run. The specification's executable component calls its run (Specification/basic/components/basic.tex:171-191, which writes run(args: String...)). The team's later word, run(): () in both Executable apis, Library/Executable.fsi in the one library and CompilerLibrary/Executable.fsi beside the prelude, drops the arguments and keeps the name; by P-26 the later word wins. No text or code of the team makes main a Fortress entry point, and main is no reserved word (basic/lexical-structure.tex, \"Reserved Words\"): it is the JVM name of the springboard, which no program sees. No model program, library file or test declares a top-level main (the verifier's grep). A refusal would refuse a valid program, so the springboard must be found by a form that no program can declare.",
"",
"**The decisions this rung builds.** P-26, P-180. Section 3's forks X3, X11 and X13.",
"",
"**What you build, in order.**",
"1. **The test first.** one_library_tests/OwnMainBesideRun.fss with its .test (link, run, run_out_contains=PASS, and run_out_does_not_contain= the line that its own main prints), in the file of an existing family of entry-point tests there where one is: a top-level main(): () that prints a line of its own, and run(): () that prints PASS. On the base the run dies before run, 'ClassCastException'; echo the failure you expect, and see it.",
"2. **The lookup** (fork X13): MainWrapper.main takes the component class's static main whose descriptor is ()V. The test passes.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The test first (step 1).* It catches a program's own main run in place of run, or the run dying before run. Nothing that runs declares a top-level main: the review's grep found none in the tests, the library or the model programs. The smallest thing is one program with its own main beside run, on the one library, which the switch-over keeps.",
"- *No prelude twin and no walk test.* Under the prelude the same lookup takes the same method, so one test on the one library catches the defect; walk prints run today and has no such lookup. Nothing more is put in.",
"",
"**The stages.** None: your edit is in the run time. List your files (STAGE_BLIND).",
"",
"**Rows.** The gather closes 1493 with OwnMainBesideRun.",
"",
"**Specification.** basic/components/basic.tex:171-191 writes run's arguments, which both apis drop; your change does not touch that sentence. Report any sentence that your change makes false.",
"",
"**For the skeptic.** The drift check (section 3): the run time's choice of the method that starts a program decides which code runs first; a second place that chooses it by name is a finding.",
"",
"**For the landing.** F-348 names MainWrapper.main as where a program's classes are initialized before run; it stays true. Quote in record.md any sentence that your change makes false.",
"",
"**Files.** runtimeSystem/MainWrapper.java (main, at its lookup); your test. Not: CodeGen.generateMainMethod, whose springboard keeps its name; only where the lookup cannot take the springboard by its descriptor, rename the springboard there, in generateMainMethod alone, which holds no call line of K1's, and report it.",
"",
"**Reserved points.** A caller of the springboard by its name other than MainWrapper. A program of the tracks whose run changes.",
"",
"**Overlaps by file.** None: no other rung edits MainWrapper.java, and generateMainMethod, the fall-back's, is in no other rung's declarations of this run.",
].join('\n')

const U_SECTION = [
"**The mission.** The curator's words of 2026-12-17 on a designed suite of boundary tests for dispatch and overloading: families of cases, each family in one file beside the existing tests of its kind; each case tested once; an existing test that checks a case is its home; a home whose name does not describe its family is renamed. The design, reviewed and improved in place by Fable 5.2, is explorations/reviews/dispatch-edge-suite-2026-12-17.md: sixteen dimensions, 100 cases, each with its expected answer and its source, its form, its home, and what walk, the prelude and the one library give today (its section 4), its probes beside it (probes/, section 6). Its rung S writes the cases that every path already answers as the specification says, and fixes nothing. This rung is that rung S, narrowed by this batch (fork X17): the argument's-shape home and its cases A13, A14 and A15 are K1's guard, of run 2; tests/NumeralMostSpecificWalk.fss and its case N6 are W2's, of run 2; compiler_tests/XXXGetterBoundOrderChecker and its case B4 are rung C's, whose patch renames the file XXXTwoBoundsMemberAmbiguousChecker; the four refusals that walk misses (K4, A9, V7, K9), which the design writes here as XXX tests, are W1's tests, since W1 fixes them in this run and a rung cannot promote another rung's test. What stays is yours: the families No Duplicates over shapes and bounds (A1, A6, V6, B2), Meet Rule refusals (M2, M3), bounds of two types (B1), dotted methods' scope (K2, K10, K11), function values (F5, F7), operator parameters (O1, O2, O3) and shadowing (K3's first pair); and the suite's L1, a local function named like a top-level one, which the sources settle as a static error on both paths, as both refuse it today, 'Local function f is already declared.' (explorations/reviews/operator-diamond-local-function-2026-12-18.md, \"L1: a local function named like a top-level one\"), a refusal case with no fix. Each of these passes under walk and on both compiled libraries today, or is a refusal that walk already makes (the design's section 6; its probes ran on the base's code). The cases that a defect still breaks wait for the rung that fixes them, test first, and their rows carry the probes (fork X18).",
"",
"**The decisions this rung builds.** The curator's words of 2026-12-17 on the suite: families in one file, each case once, an existing test its home, poor names renamed. P-181 and the specification for each case's answer, as the design cites them. The curator's word of 2026-12-16 that a test written first and seen failing belongs only where it detects a wrong outcome: these cases detect none today, so none fails first. Section 3's forks X3, X17 and X18.",
"",
"**What you build, in order.**",
"1. **The renames,** in one commit, each a git mv of the .fss and of its .test where it has one, and an edit of its component line (the design's section 5, \"The renames, and every file that names each\"): tests/XXXtupleTypeParam3.fss, the team's, to tests/NoDuplicatesShapesRefused.fss, with a new .test; tests/TwoTraitsNoMeetWalk.fss and .test to tests/MeetRuleOverlapRefused.fss and .test; tests/InheritedMethod.fss, the team's, to tests/DottedMethodScopeInheritance.fss, its component line alone changed. No live file names the first two. Step 7's list names InheritedMethod.fss and needs no edit: the step drops a listed program whose file is gone and tries the new name (gate.md, \"The suite on the compiled path\"); the list is M2's file.",
"2. **No Duplicates over shapes and bounds,** form RF, in NoDuplicatesShapesRefused.fss: the team's pair g (A1), and A6 (u() beside u(x: ())), V6 (v(xs: ZZ32...) beside v(p: (ZZ32, ZZ32))) and B2 (w[\\T extends {A, B}\\](x: T) beside w[\\U extends {B, A}\\](x: U)), each pair under its own name; its key load_exception_matches=(?s).*(<walk's words>|NoDuplicatesShapesRefused\\.fss has 4 errors\\.).*, the form that the design checked on probes/DeNoDuplicatesFamily.fss (its section 2). The team's valid declarations in that file, trait A, object B, the two h and their calls, which never ran, since the program is refused at its first pair, are removed: they are the design's A13, which K1 writes, with assertions, into its guard. List each of the team's lines before and after.",
"3. **Meet Rule refusals,** form RF, in MeetRuleOverlapRefused.fss: M2, the file's own pair, and M3, f(g: ZZ32 -> ZZ32) beside f(g: String -> ZZ32), since arrow types never exclude; its key widened to the alternation with the checker's count.",
"4. **Bounds of two types,** form W7, in tests/GenericBesidePlainTwoBounds.fss: B1, v[\\T extends {A, B}\\](x: T) beside v(x: A), and w with the bound written {B, A}, at Both, at OnlyA and at ab: A = Both, each call's declaration asserted.",
"5. **Dotted methods' scope and inheritance,** form W7, in DottedMethodScopeInheritance.fss: K2, K10's first form and K11 (the design's section 4, K), each call's declaration asserted.",
"6. **Function values,** form W7, in compiler_tests/OverloadedFnValue.fss where it stands: F5 and F7. Its home runs compiled only until the design's rung T moves it to tests/; it runs under walk too (the design: PASS). M1 does not move it (the move's rule, clauses 2 and 5).",
"7. **Operator parameters,** form RF, a new tests/OprParamOverloadRefused.fss and .test: O1, O2 and O3 (the design's section 4, O), on OTIMES, which no library declares (a comment of Library/incomplete/, which no build reads, names it), in place of the probes' BOXTIMES, which rung B declares in the one library, and of O3's +. Walk refuses each today, so the key names walk's words; the compiled path does not refuse them yet (R-1502, R-1512, R-1366), so step 7 only counts the file until the checker's rung adds its count to the key. O3's instance is made in a top-level initialiser: walk refuses it when it is made, and a failure while a top-level variable is initialised counts as a refusal at load.",
"8. **Shadowing,** form R, a new tests/DottedMethodShadowsRefused.fss and .test: K3's first pair, a trait's dotted m(x: String) beside a top-level m(x: ZZ32) and the trait's inner(n: ZZ32) = m(n), the call in a top-level initialiser; its key walk's words, 'Unification error' with m param 1 (x:String) got arg. The compiled path runs the shadowed function (R-1511): step 7 counts the file until the checker's rung adds the checker's words and K3's second pair.",
"9. **L1,** form R, a new tests/LocalFunctionNamedLikeTopLevelRefused.fss and .test: a top-level f(x: Any) and, in run, a local f(x: ZZ32), keyed on 'Local function f is already declared.', one message on both paths; its second form, a local f(x: ZZ32) beside a top-level f(x: ZZ32), is the same refusal and needs no second program.",
"10. **The runs.** Each test of tests/ that you renamed, changed or wrote, through the harness under walk (harness-one.sh); OverloadedFnValue through junit.sh and under walk by a direct run; each key of form R and RF read against the compile output of both libraries, as step 7's judge reads it (the design's section 9, \"Commands\"). Then the two listed programs that you changed, compiled on their libraries by the gate's driver over a list of your own, with - for its base: tests/DottedMethodScopeInheritance.fss one (the list's InheritedMethod.fss line) and tests/GenericBesidePlainTwoBounds.fss prelude (gate.md, \"The suite on the compiled path\"), each passing.",
"",
"Write each case as the design's tables give it: in form W7 each declaration returns a label and the program asserts it (assert(f(x), \"label\", \"...\")); in a family of form RF, put first the pair whose refusal walk reaches by the least common route (the design's section 2). A case whose answer on a path differs from the design's tables is a reserved point: leave it out, and report the run.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *Each case written in (steps 2 to 9).* A case catches a later change that makes a path answer it otherwise than the specification does. Nothing that runs holds these cases: the design counts them among the 42 not covered. The smallest thing is each case once, in its family's home.",
"- *The harness runs and the keys read against both libraries (step 10).* They catch a case that does not pass as written, or a refusal key that a library's compile output does not meet. The gate runs the walk tests, but its step 7 only counts a new program that fails compiled, so a key that one library does not meet would go unseen. The smallest thing is each test once through the harness and each key read once against each library's output.",
"- *The two listed programs compiled (step 10).* It catches a renamed or changed listed program that no longer passes compiled on its library. The gate's step 7 drops the renamed program as gone and only tries and counts it under its new name, and judges the changed one only on the merged tree. The smallest thing is the gate's driver once over a list of your own that holds the two, not the whole list, whose other 406 programs the gate runs (41 minutes, the alias finish-up's run).",
"- *No ant testSystem.* A walk test that a rename breaks is caught by the gate's system suite, and the skill asks no whole suite of a change of test files alone. Nothing is put in.",
"",
"**The stages.** None: your paths are test files. List your files (STAGE_BLIND).",
"",
"**Rows.** None closes. No row's reproducer changes: the rows whose programs your new files hold under walk, R-1502, R-1511 and R-1512, keep their probes for their compiled halves until the checker's rung.",
"",
"**Specification.** None: no line of it changes. Report any sentence that a case shows false.",
"",
"**For the landing.** F-473, the compiled overloaded function value, which F5 and F7 extend: quote in record.md any sentence that a case shows false. For the skill writer, from the design's section 9, \"Rules for the skills\": the alternation key and the count key that judge one refusal program on both paths; and a case added to a program on step 7's list must pass compiled on the list's library. Quote them in record.md.",
"",
"**Files.** The three renamed homes and their .test files; tests/GenericBesidePlainTwoBounds.fss; compiler_tests/OverloadedFnValue.fss; your three new programs and their .test files. Not: tests/OverloadSingleParamUnbounded.fss, K1's in run 2; tests/NumeralMostSpecificWalk.fss and tests/XXXVarargsBesidePlainWalk.fss, W2's in run 2; W1's refusal programs; compiler_tests/XXXGetterBoundOrderChecker, which C's patch renames; explorations/compile-ladder/gate/suite-compiled.tsv, M2's in run 2; any code.",
"",
"**Reserved points.** A case whose answer on a path differs from the design's tables. A refusal key that one library's compile output does not meet. A listed program that fails compiled after your edit.",
"",
"**Overlaps by file.** None in this run. In run 2, K1 writes the design's A13 into its guard, tests/DispatchArgumentShape.fss, while you remove the team's dead copy of it from NoDuplicatesShapesRefused.fss: two files, one each; M1's list leaves out OverloadedFnValue (the move's rule, clauses 2 and 5); M2 edits step 7's list, which your renames need no edit of.",
].join('\n')

const W1_SECTION = [
"**The mission.** The dispatch edge-case suite's walk rung W1 (reviews/dispatch-edge-suite-2026-12-17.md, section 8), narrowed to four rows (fork X17), and R-1525 beside them. Walk loads, and runs, four kinds of overload set that the specification refuses (the design's cases K4, A9, V7 and K9; each probe ran on the base's code at d90e35fd11):",
"- **K4, R-444.** trait T with m(x: ZZ32); object O extends T with its own m(x: Any), no override. Neither is more specific with its receiver read, (O, Any) beside (T, ZZ32), and nothing is declared at their meet: the Meet Rule for dotted methods refuses it (Specification/advanced/overloading.tex, \"Meet Rule\"), and both libraries do, 'Invalid overloading of m in object O'. Walk runs T.m (the design's probes/DeOwnWiderMethodNoMeet.fss). One OverloadedMethod compares an object's inherited and own m without the receiver (interpreter/evaluator/values/Constructor.java:396), save two generic dotted methods, which OverloadedFunction.methodPairValid reads with theirs (F-435).",
"- **A9, R-1515.** f[\\T\\](x: T): Box[\\T\\] beside f(a: ZZ32, b: ZZ32): Box[\\ZZ32\\]. T, unbounded, holds tuples, and at T = (ZZ32, ZZ32) the generic returns Box[\\(ZZ32, ZZ32)\\], which Box[\\ZZ32\\] is not below: the Return Type Rule over every instance refuses the pair (advanced/overloading.tex, \"Declarations with Static Parameters\"), and both libraries do. Walk loads it (probes/DeReturnRuleTupleInstance.fss).",
"- **V7, R-1518.** f(x: ZZ32...) beside f(y: String...), and g(xs: ZZ32...) beside g(ys: Any...): each pair is one function of no arguments, so the expansion makes each pair duplicates (basic/overloading.tex, \"Applicability for Functionals with Varargs and Keyword Parameters\"). Walk's check for a pair with a rest parameter, 'fails because of ambiguity in overlapping rest (...) parameters' (interpreter/evaluator/values/OverloadedFunction.java:692), refuses f(x: ZZ32...) beside f() but loads both pairs (compile-ladder/fix-deterministic-compile/probes/VarargsTwoEmpty.fss; probes/RvVarargsSubtypeMeetEmpty.fss). The compiled half, R-1501, is the checker's, a later rung's.",
"- **R-1525, the varargs fix's skeptic's draft row, filed by the record pass of 2026-12-18.** m(x: ZZ32, y: ZZ32) in trait T beside m(x: ZZ32...) in trait U extends T: the expansion at two arguments has the receiver U, below T's, so the Subtype Rule accepts the pair (basic/overloading.tex, \"Applicability for Functionals with Varargs and Keyword Parameters\"), and the compiled checker accepts it; walk's check for a pair with a rest parameter reads no receiver (OverloadedFunction.java:692, the check of V7's above) and refuses it at load, 'ambiguity in overlapping rest (...) parameters' (explorations/compile-ladder/fix-deterministic-compile/probes/VarDotInherit.fss). The same check that V7 changes, read with the receivers.",
"- **K9, R-1517.** A trait with dotted m(x: String) and functional m(self, x: ZZ32), and an object that inherits the two from two traits: \"A trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance\" (basic/overloading.tex, \"Principles of Overloading\"). Walk loads both and runs each method (probes/RvDottedAndFunctionalOneName.fss, RvDottedAndFunctionalOneBody.fss). The compiled half, R-1516, waits for the checker's rung.",
"The design gives its W1 two more cases, which are not yours: V8's walk half (R-1514), whose home is on step 7's list and is W2's file in this batch while the compiled path refuses the set too (R-1504), so the design's own rule puts it with the checker's rung, both halves at once; and V9's walk side (R-1503), the Meet Rule message's crash, whose only home is a compiled test, so that a walk test of it would be its second home. The design writes K4, A9, V7 and K9 as XXX tests in its rung S, for its W1 to promote; in this batch that rung is U, and a rung cannot build on another rung's test, so you write them, as tests that fail first and pass with your fix.",
"",
"**The decisions this rung builds.** P-180, P-181. Section 3's forks X3, X17 and X19.",
"",
"**What you build, in order.**",
"1. **The tests first.** Refusal programs in tests/, each with a .test whose key names walk's words and, where the checker refuses the program today, the checker's: load_exception_matches=(?s).*(<walk's words>|<the checker's words>).* (the design's section 2, form R), so that step 7 holds the compiled path to them when it tries them:",
"   - tests/DottedMethodMeetOwnWiderWalk.fss (K4), named as the dotted Meet Rule's walk tests are (tests/XXXDottedMethodMeetBothBodiesWalk.fss, XXXDottedMethodMeetInheritedWalk.fss); the checker's words 'Invalid overloading of m in object O'.",
"   - tests/ReturnRuleTupleInstanceRefused.fss (A9); the checker's words 'should be a subtype of the return type of'.",
"   - tests/VarargsExpansionsMeetEmptyRefused.fss (V7's pair of excluding element types, f) and tests/VarargsExpansionsMeetEmptyNestedRefused.fss (its pair of nesting ones, g): two programs, since walk shows one refusal a program and a fix that reads the element types alone passes one of the two (fork X19); walk's words alone, since the compiled path stops in the code generator (R-1501).",
"   - tests/DottedAndFunctionalOneNameRefused.fss (K9, the inherited pair); walk's words alone (R-1516).",
"   Each loads under walk on the base; echo the failure you expect, and see it. And R-1525's case, form W7, written into the walk home of the dotted varargs family where one is that no other rung of this run edits, else a new file named for its family: x.m(1, 2) at x: U runs U's varargs m, its label asserted; on the base walk refuses it at load; echo the failure you expect, and see it.",
"2. **The refusals** (fork X19), in walk's load check, each with words that name its rule: K4's pair read with its receivers by the Meet Rule for dotted methods, as methodPairValid already reads two generic dotted methods; the Return Type Rule at every instance that the generic's bound admits, a tuple among them; two varargs declarations compared at their expansions at each number of arguments where both reach, none included, a dotted pair read with its receivers, so that R-1525's pair loads; a dotted and a functional method of one name in one type, declared or inherited. The tests pass.",
"3. **The neighbours,** under walk on the base and on your final code: R-735's expected failures tests/XXXDottedMethodMeetBothBodiesWalk and XXXDottedMethodMeetInheritedWalk; tests/GenericMethodObjectWiderBoundNoMeetWalk; the one-body form of K9 (probes/RvDottedAndFunctionalOneBody.fss, refused after); and V8's set (compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss, R-1514, refused before and after). An expected failure that your check turns red is promoted, and its row closed by the gather, where the specification refuses its program as your check does; otherwise narrow the check.",
"4. **One run with an empty cache** (COLD_CACHE=1 with harness-one.sh; interpreter.md, \"What walk checks\"), so that the load check reads the library's declarations: a refusal of a declaration of the library is a reserved point.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* Each catches walk loading a set that the specification refuses, or refusing R-1525's valid pair. Nothing that runs holds these sets under walk: the design's probes and the varargs fix's skeptic found them. The smallest thing is one program a refusal, two for V7's two pairs since walk shows one refusal a program (fork X19), and one case for R-1525.",
"- *The neighbours (step 3).* They catch an expected failure of the system suite that your check turns red, or a set near yours whose answer changes. The gate's system suite shows a red expected failure, but only on the merged tree, and only the rung can promote it or narrow its check. The smallest thing is each named neighbour once under walk, on the base and on your code.",
"- *The run with an empty cache (step 4).* It catches a declaration of the library that the widened check refuses, which a warm cache hides, since walk checks the library only when it loads it from source. Nothing that runs loads walk's library cold under a new check. The smallest thing is one COLD_CACHE=1 run of harness-one.sh over your tests.",
"- *The system suite* is the skill's rule for a change of walk (tests-running.md, \"When to run a whole suite\"); this section asks none beyond it.",
"",
"**The stages.** None: your edits are walk's, which neither stage reads. List your files (STAGE_BLIND).",
"",
"**For the skeptic.** The drift check (section 3): which overloads walk lets stand is a dispatch choice that the specification's rules make; a rule written a second time beside the one that it widens, rather than widening it, is a finding.",
"",
"**Rows.** The gather closes 444, 1515, 1518, 1517 and 1525 with your tests, and notes on 1501 and 1516, their compiled halves, the test of yours that holds their program under walk.",
"",
"**Specification.** Each rule that you build is the specification's. Report any sentence that your change makes false.",
"",
"**For the landing.** F-435, walk's load check reading two generic dotted methods with their receivers, which your check widens; interpreter.md, \"What walk checks\": quote in record.md each sentence that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** interpreter/evaluator/values/OverloadedFunction.java, the load check only: finishInitializingSecondPart and the pair rules that it calls, from singleParameterBoundAny to meetProvided (:224-2600 at d90e35fd11); interpreter/evaluator/values/Constructor.java, where an object's overloaded methods are made (:385-400) and its methods gathered; your tests. Not: OverloadedFunction.java's choice at a call, from addOverload (:2617) on, W2's; parameterName (:766), R-1503's crash, which waits; the disambiguator, G's; the checker's Scala, G's, D's and Q's; the compiled path.",
"",
"**Reserved points.** A declaration of the library that your check refuses. An expected failure of the system suite that your check turns red where the specification does not refuse its program as your check does. A walk program of the suite whose output changes.",
"",
"**Overlaps by file.** None in this run: Z's patch edits other files of walk (FunctionClosure, MethodClosure, GenericMethod, FGenericFunction, EvalType, BuildEnvironments, FTypeGeneric, Numerals). W2, which edits OverloadedFunction.java's choice at a call, is run 2's.",
].join('\n')

const H_ENTRY = { id: 'H', slug: 'rung-runtime-instance-caches-checked', path: '/home/user/fortress-runtime-instance-caches-checked', branch: 'wip/rung-runtime-instance-caches-checked', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The run time's two instance caches checked on a hit: a generic method's instances kept under a hash of its static arguments' text, and a dispatch method's generic arm's under a sum of serial numbers, so that each call runs its own instance (R-1490, R-1496)",
    blurb: "the review of colliding JVM names found two caches of generic instances in the run time that return the entry for a key and never check it. A generic method's instances are kept under a 64-bit hash of the static arguments' text, so a call whose text hashes like another's runs the other's instance, a wrong result (R-1490); every compiled generic method call goes through this cache. A dispatch method's generic arm keeps its instances under a sum of serial numbers, so two instances whose sums meet share one and the run dies with ClassCastException (R-1496). Walk runs each call's own instance. Two compiled cases first, in one family file of one_library_tests, from the review's probes; then a check on each hit, one comparison, the keys and the tables kept.",
    section: H_SECTION,
    pointsToReport: [
      "Each case, failing on the base with its expected failure echoed, and passing after; the two names that you made to collide in your test's component, with their hash; the family file that holds them.",
      "The check as made, by file and member: what a hit compares, and what a mismatch does.",
      "What a hit costs now against before: the instructions that the check adds on the hit's path.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:1490", "ledger:1496",
      "doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 1 (site 1): a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text. Confirmed.",
      "doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 2 (site 2): a dispatch method's generic arm keeps its instances by a sum of serial numbers. Confirmed.",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java#    public static Object loadClosureClass(BAlongTree t, String stem, RTTI[] params) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    public void generateGenericMethodClosureFinder(String method_name, final String table_name, String template_class_name, final String class_file, boolean savedInATrait) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The hash's unchecked hit, the gap that closes.",
      "The sum's unchecked hit, the gap that closes.",
      "The probe, its control, the hash and the sites.",
      "The probe, its control and the reach.",
      "The sum's cache.",
      "The finder that the code generator writes, whose hit is unchecked.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1490", "ledger:1496",
      "doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 1 (site 1): a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text. Confirmed.",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/RTHelpers.java#    public static Object loadClosureClass(BAlongTree t, String stem, RTTI[] params) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const A_ENTRY = { id: 'A', slug: 'rung-front-type-aliases', path: '/home/user/fortress-front-type-aliases', branch: 'wip/rung-front-type-aliases', expectedMinutes: 120, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Type aliases, as the Working Draft defines them, expanded once before the checker on both paths, by the alias probe's finished patch (R-18; P-197)",
    blurb: "a type alias stops both paths at the index builder today (Not yet implemented: TypeAlias, R-18), though the Working Draft defines aliases and P-197 builds them. The alias probe expands every alias in one pass that both paths run before the checker; its finish-up adds the export check of an api's aliases, the trait table's fix, the one library's double-struck aliases of its number types and the rung's tests, each seen red on the base. Apply the finished patch, build once for the skeptic, cite its runs (the suites, step 7, the demo driver and both stages with the checker's timing, all run on the final code), and take the steps that its report's section The patch, finished leaves: the where-clause alias where it shows the change small, the int and opr cases, and one program that shows the export check comparing expansions where the specification compares the text, for the row that rung A2 fixes.",
    section: A_SECTION,
    pointsToReport: [
      "The apply: git apply --check, and the git diff --stat of the patch's paths against the base.",
      "The build, its verdict lines.",
      "The finish-up's runs that you cite for this code state, and each step of The patch, finished that you took, with its result.",
      "Each kind of alias among a where clause's and those with bool, int or opr parameters: built here, with its test, or left to rung A2 with its row; the int and opr cases written into the family's home.",
      "The export comparison's program, its run on each path, and the row's draft for the gather.",
      "The count stage's tables and the checker's timing, where you ran them.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file of the patch, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that the change makes false, before and after.",
    ],
    briefing: [
      "ledger:18", "P-197", "P-181", "doc:Specification/basic/types-vals-vars.tex#Type Aliases",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The answer",
      "doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The patch, finished",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes: an alias stops both paths at the index builder.",
      "Aliases as the Working Draft defines them, and the double-struck aliases.",
      "Two overloads that differ only by an alias are one declaration twice.",
      "What an alias is, may take and may not be.",
      "An api's alias satisfied only by the same declaration.",
      "The probe's answer, and where the change goes.",
      "The finished patch: what it holds, ran and leaves to the rung.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:18", "P-197", "doc:Specification/basic/types-vals-vars.tex#Type Aliases",
      "doc:Specification/basic/components/source-code.tex#Export Statements",
      "doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The patch, finished",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const C_ENTRY = { id: 'C', slug: 'rung-checker-dotted-member-path', path: '/home/user/fortress-checker-dotted-member-path', branch: 'wip/rung-checker-dotted-member-path', expectedMinutes: 90, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "One dotted-member path in the checker: a getter read and a setter assignment judged as the dotted method calls that they are, by the getter probe's finished patch (R-1113, R-1073, R-1524, R-1534)",
    blurb: "the compiled checker takes a getter or a setter by a path of its own, the least of the candidates by a partial order, so the order of a bound's list decides a read through two bounds (R-1113), an object's own setter is taken over an inherited one that applies (R-1524), and the Meet Rule skips the getters and setters that a trait inherits (R-1073, R-1534); the code generator then picks the getter's owner a second time. The getter probe's finished patch judges a read and an assignment as the dotted method calls that they are, deletes both pickers and the second pick, and declares holds and isEmpty at the one library's meets; four of its tests were seen failing on the base (three refusal and behaviour tests and XXX6at's respelled line), five guards green on both, and the whole tracks pass on it. Apply it, check the tree against the probe's state, build once for the skeptic, and cite the probe's runs.",
    section: C_SECTION,
    pointsToReport: [
      "The apply: git apply --check, and the git diff --stat of the patch's paths against the base, naming the patch's 54 files and no other.",
      "The build, its verdict lines.",
      "The probe's runs that you cite for this code state: the four tests seen failing on the base and passing, the five guards green on both, the whole tracks, the count stage and the checker's time.",
      "The rows' notes for the gather: the closes of R-1113, R-1073, R-1524 and R-1534, the note on R-1071, and the patch's lines added and removed with the copies it deletes.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file of the patch, and why it stays (P-180; fork X3).",
      "Each sentence of FACTS and of the skill that the patch makes false, with the words that make it true.",
    ],
    briefing: [
      "ledger:1113", "ledger:1073", "ledger:1534", "ledger:1524", "ledger:1071", "P-181",
      "doc:Specification/basic/expressions/field-access.tex#Dotted Field Accesses",
      "doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The finish: the rung's tests, the open cases, the whole tracks",
      "doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The consolidated shape: one place, the copies deleted",
      "doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#New refusals in the one library",
      "doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/REPORT.md#Ledger rows",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The read through two bounds that the order of the list decides, which closes, both halves.",
      "The getters inherited from sibling traits that the Meet Rule skips, which closes.",
      "The setters so inherited, DR-1, which closes.",
      "The object's own setter taken over an inherited one that applies, which closes.",
      "The shared lookup on self in a comprises trait, which the patch leaves and which gains a note.",
      "An order of declarations never decides a call: it is refused, or a rule decides it.",
      "A field access is a call of a getter, a dotted method.",
      "The patch as finished: its tests, the runs on it, and what it leaves to the rung.",
      "The one path, the copies deleted, and the lines added and removed.",
      "The holds and isEmpty declarations at the library's meets.",
      "Which row each difference is, and the note owed to R-1071.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1113", "ledger:1073", "ledger:1534", "ledger:1524", "P-181", "doc:Specification/basic/expressions/field-access.tex#Dotted Field Accesses",
      "doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The finish: the rung's tests, the open cases, the whole tracks",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const Z_ENTRY = { id: 'Z', slug: 'rung-size-conditions-step-one', path: '/home/user/fortress-size-conditions-step-one', branch: 'wip/rung-size-conditions-step-one', expectedMinutes: 90, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The size conditions' Step 1: each size condition and equation of a where clause computed exactly wherever its sizes are numerals, on both paths and in the class loader, by one shared evaluator and the probe's finished patch (R-675, R-1521, R-1522, R-1523)",
    blurb: "a where clause's size conditions and equations are decided today only at a numeral's coercion; walk stops at load on any condition of a trait or object (R-1522) and forms a member's types where its condition fails (R-1523), the ASCII <= and >= of a where clause do not parse (R-1521), and the class loader makes a nat size below 0 (R-675). The probe's finished patch computes each condition exactly wherever its sizes are numerals, by one evaluator that the checker and walk share, in the checker, walk, the class loader and the parser, with 22 gated tests seen red on the base, and the suites, the atomic runs and the count stage pass on it. Apply it, check the tree against the probe's state, build once for the skeptic, cite the probe's runs, and write the specification's text that it owes. The binary-word link probe found one defect that the patch brings in: walk stops at load where an object inherits a functional method whose size condition fails at its instance. Apply that probe's one-line guard of walk after the patch, its test seen failing first.",
    section: Z_SECTION,
    pointsToReport: [
      "The apply: git apply --check, and the git diff --stat of the patch's paths against the base.",
      "The build, its verdict lines.",
      "The probe's runs that you cite for this code state: the tests seen red on the base and green, the suites, the atomic runs, the count stage and its time.",
      "The guard's test seen failing on the patch's tree, its failure echoed, and passing with the guard.",
      "The specification's text as written: the Appendix I entry and the paragraph of Where Clauses, before and after, and the grammar's exponent.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file of the patch, and why it stays (P-180; fork X3).",
      "Each sentence of FACTS and of the skill that the patch makes false, with the words that make it true.",
    ],
    briefing: [
      "ledger:675", "ledger:1521", "ledger:1522", "ledger:1523", "P-55", "F-547", "doc:Specification/basic/trait-parameters.tex#Where Clauses",
      "doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals",
      "doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#What was built",
      "doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#The gated tests",
      "doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#Not built",
      "doc:explorations/compile-ladder/plan-43/probes/binary-word-link/REPORT.md#Defects, as draft rows@DR-1",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The loader that makes a nat size below 0, which closes.",
      "The ASCII <= and >= of a where clause that do not parse, which closes.",
      "Walk stopping at load on a size condition of a trait or object, which closes.",
      "Walk forming a member's types where its condition fails, which closes.",
      "Sizes equal by their written form, which Step 1 keeps.",
      "What the where clause's size conditions check today, which the patch widens.",
      "The clause that the patch decides, and where your text goes.",
      "The design of Step 1, its parts (a) to (g).",
      "The patch, part by part, and its sites.",
      "The tests, seen red on the base and green on the patch.",
      "What the patch leaves: the specification's text among it.",
      "The walk crash at load that the patch brings in, and the guard that fixes it.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:675", "ledger:1521", "ledger:1522", "ledger:1523", "F-547", "doc:Specification/basic/trait-parameters.tex#Where Clauses",
      "doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals",
      "doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#What was built",
      "doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#Not built",
      "doc:explorations/compile-ladder/plan-43/probes/binary-word-link/REPORT.md#Defects, as draft rows@DR-1",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const F_ENTRY = { id: 'F', slug: 'rung-compiled-frames-registry-69', path: '/home/user/fortress-compiled-frames-registry-69', branch: 'wip/rung-compiled-frames-registry-69', expectedMinutes: 120, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Stack-map frames without the fall-back: the frames fix, then the no-load frames registry, then every class written at class-file version 69 with the numeral places' way (ii), by the frames probe's finished patch (R-1477, R-1531; P-199, P-200)",
    blurb: "the class writer answers java/lang/Object for a join with the class it is writing, so seven of the one library's number classes carry frames that the verifier refuses and load only by the version-50 fall-back (R-1477). P-199 and P-200 decide the way: the frames fix, then one registry that answers every common-supertype question from class headers without loading a class, then every class written at class-file version 69, where the numeral places' final fields are written in their initializer alone, way (ii), since from version 53 the JVM refuses the write that they make today (R-1531). The frames probe's patches are finished into one, rung-f.patch, with its tests. Apply it, build once for the skeptic, and cite its runs, the comparison of two cold compiles of the one library among them.",
    section: F_SECTION,
    pointsToReport: [
      "The apply: git apply --check, and the git diff --stat of the patch's paths against the base.",
      "The build, its verdict lines.",
      "The finish-up's runs that you cite for this code state, the join's test among them, seen failing on the base.",
      "The finish-up's comparison of two cold compiles, jar by jar, that you cite: its jars and entries compared and the count that differs.",
      "The finish-up's draft row (FortressBuiltin compiled warm against cold, 8 classes, on the base too), for the gather.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file of the patch, and why it stays (P-180; fork X3).",
      "Each sentence of FACTS and of the skill that the patch makes false, with the words that make it true.",
    ],
    briefing: [
      "ledger:1477", "ledger:1531", "P-199", "P-200", "P-176", "F-536", "F-537", "F-539",
      "doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished",
      "doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#7. Round 3: way (ii)",
      "doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@OneLibraryComponents",
      "doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@jars",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The frames that record Object at a join, which closes.",
      "The numeral places' final fields written outside their initializer, which closes with the raise.",
      "Every class at version 69, once the frames fix has removed the fall-backs.",
      "One registry that loads no class answers every common-supertype question.",
      "One value per numeral place, which way (ii) keeps.",
      "The frames fix's measure: no fall-back, 8 classes changed.",
      "The registry's measure, and its costs and limits.",
      "Every class loads at 69 once the numeral places change.",
      "The finished patch: what it holds, ran and leaves to the rung.",
      "Way (ii), its change and its runs at 69.",
      "The cold compile of the one library into a private caches folder.",
      "The comparison of two trees' jars.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1477", "ledger:1531", "P-199", "P-200", "F-537", "doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished",
      "doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#7. Round 3: way (ii)",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const D_ENTRY = { id: 'D', slug: 'rung-checker-type-parameter-beside-tuple', path: '/home/user/fortress-checker-type-parameter-beside-tuple', branch: 'wip/rung-checker-type-parameter-beside-tuple', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "A method over a type parameter beside one over a tuple domain refused by the checker, as it is beside one over String (R-1497)",
    blurb: "in a generic object Q with a type parameter T, the checker refuses a method m over T beside a method m over String, but accepts it beside a method m of two ZZ32 parameters or of one pair parameter, which is one domain at T a pair of ZZ32; the class loader then dies stamping that instance with ClassFormatError, a duplicate method (R-1497). The program is invalid: a declaration with static parameters is read over every instance that its bounds admit, and T, bounded by Any, admits a tuple. One compiled refusal test first, holding both forms; then the checker refuses them. The loader's late form is in K1's file, which this rung leaves. The count stage and the distance stage once, with the checker's timing (P-148).",
    section: D_SECTION,
    pointsToReport: [
      "The test, failing on the base with its expected failure echoed, and passing after.",
      "The refusal as made, by file and member, and its words; the refusal beside String unchanged.",
      "The count's and the distance's tables after your change, against the last landed gate's; each new refusal in the one library, by place.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1497",
      "doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 3 (site 3): stamping an instance at a tuple writes a duplicate method. Confirmed, narrowed: the first fault is the checker's, which accepts an invalid set; the loader's missing check is the second.",
      "doc:Specification/advanced/overloading.tex#Declarations with Static Parameters",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala#    private def validOverloadingInner(first: (ArrowType,Option[Int],Option[JavaFunctional]),",
      "P-148", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes.",
      "The forms, the refusals today, and why the checker refuses.",
      "A declaration read over every instance.",
      "The rules that read two domains.",
      "The checker's speed, timed before and after.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1497",
      "doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 3 (site 3): stamping an instance at a tuple writes a duplicate method. Confirmed, narrowed: the first fault is the checker's, which accepts an invalid set; the loader's missing check is the second.",
      "doc:Specification/advanced/overloading.tex#Declarations with Static Parameters", "P-148",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const L_ENTRY = { id: 'L', slug: 'rung-lifted-coercion-name', path: '/home/user/fortress-lifted-coercion-name', branch: 'wip/rung-lifted-coercion-name', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The lifted coercion's name: the prefix that marks a coercion lifted by the desugarer given a character that no identifier holds, so that a program's own function named coerce_X runs on both paths (R-1500)",
    blurb: "the desugarer lifts each coercion to a top-level function named by the prefix coerce_ and its type's name, and any function whose name starts with that prefix is taken for a lifted coercion. A program's own function coerce_Celsius is then indexed as a coercion, and walk and the compiled path both stop before the checker with ClassCastException (R-1500). coerce_Celsius is an identifier. One walk program first, which the gate's step 7 also compiles; then the prefix takes the tree's own mark for a generated name, which no identifier holds; its readers read the constant. The count stage and the distance stage once, with no checker timing.",
    section: L_SECTION,
    pointsToReport: [
      "The test, failing on the base under walk and compiled with its expected failure echoed, and passing after on each path.",
      "The prefix as made; each reader of the prefix, reading the constant or not; the JUnit test lines that spelled the old prefix, before and after.",
      "The count's and the distance's tables after your change, against the last landed gate's.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1500", "code:ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java#    public static boolean isLiftedCoercion(Decl d) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    public static String makeLiftedCoercionName(Id traitName) {",
      "doc:Specification/basic/lexical-structure.tex#Reserved Words", "F-347",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes.",
      "The test by the prefix.",
      "The lifted name, made from the prefix.",
      "coerce_Celsius is no reserved word.",
      "The fold's method of a numeral coercion, named by the prefix, which your change renames.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1500", "code:ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java#    public static boolean isLiftedCoercion(Decl d) {",
      "doc:Specification/basic/lexical-structure.tex#Reserved Words", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const T_ENTRY = { id: 'T', slug: 'rung-compiled-task-class-names', path: '/home/user/fortress-compiled-task-class-names', branch: 'wip/rung-compiled-task-class-names', expectedMinutes: 90, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Task class names that no type can take: a component's task class named with a character that no identifier holds, so that an object or trait named task0 no longer collides with it (R-1499)",
    blurb: "the code generator names a component's task classes by the component, the word task and a number, and a type of the component by the component and the type's name; neither checks the other, so an object named task0 beside the component's first task takes the task class's name, and the compile dies with a duplicate entry in the jar (R-1499). task0 is an identifier and no reserved word. The code generator's other generated class names hold a character that no identifier holds. Walk runs the program. A compiled test first; then the task class's name takes such a character, keeping its number per component and the text that the JUnit test of the in-line arm finds.",
    section: T_SECTION,
    pointsToReport: [
      "The test, failing on the base with its expected failure echoed, and passing after.",
      "The new name as made, and each reader of task class names that you checked: the class loader, ArmInLineJUTest.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:1499", "F-354",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    public static String gensymTaskName(String packageAndClassName, int[] count) {",
      "doc:Specification/basic/lexical-structure.tex#Reserved Words", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes.",
      "The task classes numbered within the component since R-1488, which stays.",
      "The name you change.",
      "Task0 is no reserved word.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1499",
      "code:ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java#    public static String gensymTaskName(String packageAndClassName, int[] count) {",
      "doc:Specification/basic/lexical-structure.tex#Reserved Words", "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const E_ENTRY = { id: 'E', slug: 'rung-compiled-entry-point', path: '/home/user/fortress-compiled-entry-point', branch: 'wip/rung-compiled-entry-point', expectedMinutes: 90, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The compiled entry point: a program's own top-level main() no longer taken for the code generator's springboard, so that execution calls run (R-1493)",
    blurb: "the code generator writes into each component class a static method main, of no parameters and no result, the springboard that starts the task pool and calls run; the run time finds it by its name alone. A program that declares its own top-level main() has a second static method of that name, and the lookup may take it: under the prelude the run prints main's output, under the one library it dies before run (R-1493). Execution calls run, by the specification and by both Executable apis, the team's later word, alike beside the prelude and in the one library; main is no reserved word. Walk prints run's output. One compiled test first, on the one library; then the lookup takes the springboard by its descriptor, which no Fortress function has.",
    section: E_SECTION,
    pointsToReport: [
      "The test, failing on the base with its expected failure echoed, and passing after.",
      "The lookup as made, and the springboard's name, kept or renamed.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
    ],
    briefing: [
      "ledger:1493", "P-26", "code:Library/Executable.fsi#  run(): ()",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java#    public static void main(String[] args) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    private void generateMainMethod() {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The gap that closes.",
      "The team's later word wins; both Executable apis keep run's name.",
      "The one library's Executable, the same line as the prelude's beside it.",
      "The run time's entry, whose lookup you change.",
      "The springboard that the code generator writes.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1493", "P-26", "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java#    public static void main(String[] args) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const U_ENTRY = { id: 'U', slug: 'rung-tests-dispatch-edge-suite', path: '/home/user/fortress-tests-dispatch-edge-suite', branch: 'wip/rung-tests-dispatch-edge-suite', expectedMinutes: 150, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The dispatch edge-case suite's families: three homes renamed for their families, three new refusal programs, and fifteen cases that pass on every path today written into their homes, with no fix (the design's rung S, and its L1)",
    blurb: "the curator's word of 2026-12-17: a designed suite of boundary cases for dispatch and overloading, each family in one file beside the existing tests of its kind, each case tested once, an existing test its home, a poorly named home renamed; the design was reviewed and improved by Fable 5.2. U writes the design's cases that every path already answers as the specification says: refusal families, one program holding several refused pairs, judged on walk by its first refusal and on the compiled path by the checker's count; programs that assert which declaration each call runs; and two new refusal programs that walk already refuses. It fixes nothing, so no test fails first: its proof is each test passing through the harness under walk, each refusal key met by both libraries' compile output, and step 7's run. The cases that a defect still breaks wait for the rung that fixes it, their rows carrying the probes. With them, the suite's L1, a local function named like a top-level one, a refusal case that the sources settle as a static error on both paths.",
    section: U_SECTION,
    pointsToReport: [
      "Each rename and its test file, and each line of the team's files that changed, before and after.",
      "Each family's cases as written, by the design's case number, with the key of each refusal program.",
      "Each test through the harness under walk; each refusal key read against the compile output of both libraries, as step 7's judge reads it.",
      "Step 7's run on your tree: each renamed or changed listed program on its library, and each new program tried, passing or counted.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each case whose answer on a path differs from the design's tables, with its run, as a reserved point.",
      "The files you renamed, edited or added, for STAGE_BLIND.",
    ],
    briefing: [
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#2. How to read the cases",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The homes, and what goes into each",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The renames, and every file that names each",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#New files",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The rule for when a case goes in",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#O. Operator parameters", "P-181",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The forms W7, R and RF, and the keys that judge one refusal program on both paths.",
      "The homes and their families.",
      "The renames and every file that names each.",
      "The two refusal programs that are yours.",
      "A case goes in only where its home's runs stay green.",
      "The operator family, on an operator that no library declares.",
      "The order of declarations never decides a call.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#2. How to read the cases",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The homes, and what goes into each",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The renames, and every file that names each",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The rule for when a case goes in",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const W1_ENTRY = { id: 'W1', slug: 'rung-walk-load-check-overloads', path: '/home/user/fortress-walk-load-check-overloads', branch: 'wip/rung-walk-load-check-overloads', expectedMinutes: 240, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Walk's load check: an object's own dotted method beside an inherited one read with its receiver, the Return Type Rule at a tuple instance, two varargs declarations whose expansions meet, and a dotted and a functional method of one name, each refused as the specification refuses it, and a subtrait's dotted varargs method no longer refused beside an inherited plain one (R-444, R-1515, R-1518, R-1517, R-1525)",
    blurb: "the dispatch edge-case suite's walk rung W1, narrowed to four rows: walk loads, and runs, four kinds of overload set that the specification refuses. An object's own m over Any beside an inherited m over ZZ32, which the Meet Rule for dotted methods refuses with the receivers read, as both compiled libraries do (R-444); a generic declaration of one unbounded parameter whose result breaks the Return Type Rule at a tuple instance, beside a declaration of two parameters, as both libraries refuse (R-1515); two varargs declarations whose expansions are both a function of no arguments (R-1518; the checker's half, R-1501, waits); a type with a dotted and a functional method of one name (R-1517; the checker's half, R-1516, waits). Refusal tests first, each loading on the base; then walk's load check refuses each, with words that name the rule. The design wrote these four as expected failures for this rung to promote; in one batch a rung cannot promote another's test, so they are this rung's own. With them, R-1525: walk refuses a subtrait's dotted varargs method beside an inherited plain one, though its receiver makes it more specific; the same check, read with the receivers.",
    section: W1_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after.",
      "Each refusal as made, by file and member, and its words.",
      "The neighbours before and after: R-735's two expected failures, the dotted Meet Rule's walk tests, the one-body form of a dotted and a functional method of one name, and the set of R-1514.",
      "The run with an empty cache: the library's declarations under your check.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "The files you edited, for STAGE_BLIND; a file edited beyond those named.",
      "R-1525's case, failing on the base with its expected failure echoed, and passing after.",
    ],
    briefing: [
      "ledger:444", "ledger:1515", "ledger:1518", "ledger:1517", "ledger:1525",
      "doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#K. Kinds of method and their scope",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    public synchronized boolean finishInitializingSecondPart() {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java#                new OverloadedMethod(ent.getKey(), s, getWithin());",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "An object's own dotted method beside an inherited one, the gap that closes.",
      "The Return Type Rule at a tuple instance, the gap that closes.",
      "Two varargs declarations whose expansions meet, walk's half, the gap that closes.",
      "A dotted and a functional method of one name, walk's half, the gap that closes.",
      "A subtrait's dotted varargs method refused beside an inherited plain one, which closes.",
      "The cases K4 and K9, their forms and answers.",
      "Walk's load check.",
      "An object's overloaded methods, compared without the receiver.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:444", "ledger:1515", "ledger:1518", "ledger:1517", "ledger:1525",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    public synchronized boolean finishInitializingSecondPart() {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const RUNGS = [H_ENTRY, A_ENTRY, C_ENTRY, Z_ENTRY, F_ENTRY, D_ENTRY, L_ENTRY, T_ENTRY, E_ENTRY, U_ENTRY, W1_ENTRY]
const BATCH_INTRO = "This run is climb batch 42, the first run of the record CLIMB-BATCH-42.md: the house-cleaning before the representation program, eleven rungs, four of them finished probe patches that the rung applies, and no timing of a program in any rung. Its rungs:\n\n- H, the run time's two instance caches checked on a hit;\n- A, type aliases expanded once before the checker on both paths, by the alias probe's finished patch;\n- C, one dotted-member path in the checker, by the getter probe's finished patch;\n- Z, the size conditions' Step 1, by the probe's finished patch;\n- F, stack-map frames without the fall-back: the frames fix, the no-load registry and every class at version 69;\n- D, a method over a type parameter beside one over a tuple domain refused;\n- L, the lifted coercion's name that no program can spell;\n- T, task class names that no type can take;\n- E, the compiled entry point no longer taken from a program's own main;\n- U, the dispatch edge-case suite's families, their homes renamed, and the cases that pass on every path written in;\n- W1, walk's load check: four overload sets that the specification refuses, and one that it accepts.\n\nA request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. C, Z, A and F apply a finished patch, check the tree against its last code state, build once for the skeptic, cite the probe's runs on that state and take only the steps that the patch's report leaves, and Z then applies the binary-word link probe's one-line guard of walk, its test first; D, H, E, T and L each fix a defect of the review of colliding JVM names, with its test first; W1 fixes walk's load check, with its tests first; U writes the suite's cases that pass on every path today into the files of their families, renaming three, with no test first and no fix. Each test, check or measurement that a section asks answers three questions in the section: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does; ask nothing beyond it but what the fortress-repo skill asks. A new case goes into the file of its family where one is, and one case into one file only. Take each step in its section's order, each test with its expected failure echoed and seen before its change, each step its own commit, and report a step that turns out not to be small instead of widening it. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one declaration; the files that two rungs share, each at declarations of its own, are named in each section's Overlaps by file. Z alone edits the specification; no rung edits a line of microGPT; each reports the sentences that its change makes false. No rung takes a timing of a program; D, and A where its patch's report leaves it, take the checker's smoke timing that P-148 asks, and nothing more. The JVMs of this run write every class at version 69 once F lands; until then the base writes 50. Every skeptic makes the drift check of section 3. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected H, A, C, Z, F, D, L, T, E, U, W1."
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
