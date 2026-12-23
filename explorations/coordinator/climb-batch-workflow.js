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
// the review reads the whole. The landing puts the results in place and pushes. Every agent runs on Opus but a judge's second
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
// then 1). args.base and args.baseBuild may not, and this file has to be the one of the launch. The files of batch-roles/ may be corrected, since only their names are in a message.

export const meta = {
  name: 'climb-batch-44',
  description: 'One run of a climb batch: its rungs side by side, then the merged tree, its gate and its landing',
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
// Generated by explorations/compile-ladder/plan-44/manifest/gen44.py --run 1 from
// CLIMB-BATCH-44.md and lists44.py; check44.js checks it.
// Climb batch 44: rungs C, J, D, the manifest's order.
// Per rung: phase is read by the record-landing, not by this script; expectedMinutes
// orders the start only.
// ===========================================================================

const BATCH = '44'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-44.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-44/manifest/lists44.py'

const C_SECTION = [
"**Wrong today.** fortress compile judges a kept result by the dates of files, and never looks at the class file. Edit, typecheck, compile, run: the old text prints (R-757). Two programs of one name in two folders: the other one runs (R-1612). A source replaced by an older file: the replaced program runs (R-1613). A result of an earlier phase is taken as finished (R-1614). An interface that a root interface of the library imports is edited, and nobody reads it again (R-1615). A half-written result stops every later run (R-1616). A renamed method of a Java helper is not seen (R-1617). Two scripts and the compiler work out the folder apart (R-1618). One folder used with two libraries keeps the wrong class file (R-1619). And the code generator takes facts out of other components' results and tells nobody: a program keeps the constant that a changed coercion gave it (R-1611), and one source gives two sets of class files (R-1576, R-1667, R-1540).",
"",
"**Right after.** A finished component or interface is a thing that never changes. It is named by the hash of all that it was made from: the text, each interface that it refers to at any depth, the compiler, the library, the settings, and each fact that its code took from another component. A compile looks whether that thing is there. Nobody asks any more whether something is still good. This is the team's own store of components, the specification's \"fortress\", finished as far as today's commands need it. The curator chose to extend the team's work (17:15 UTC on 23 December).",
"",
"**The patches,** nine, in explorations/coordinator/evidence/climb-batch-44-rehearsal/C/, in the order of their numbers, with git apply --index: 0001-the-store.patch, 0002-the-folder-by-one-rule.patch, 0003-a-linked-program-keeps-its-parts.patch, 0004-no-place-on-the-disk.patch, 0005-a-component-publishes-its-facts.patch, 0006-opened-names-numbered-in-a-component.patch, 0007-a-jar-that-was-written-over.patch, 0008-unfinished-work-under-its-own-name.patch, 0009-what-one-jvm-keeps.patch. The seventh and the eighth bring what our own repair had and the store lacked: a class file that something wrote over is made again, and the result of a typecheck is kept. The ninth comes from the rehearsal: a check of another component in the midst of a compile gives back the count of the fresh names too. The first eight are those of explorations/reviews/component-store-design-2026-12-23/patches/, unchanged, and NOTES.md there is the probe's report: section 2 for what the team left open and what stands there now, section 5 for the parts, section 6 for the tests. The report of the comparison with our own repair: explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md.",
"",
"The tests are in the patches: repository/ComponentStoreJUTest, 23 methods, and compiler/codegen/ComponentFactsJUTest, three. The first patch holds the tests of its own rows, so its test file goes on first, alone, for the failing run. Three of the 23 come from the rehearsal, in the ninth patch: an interface of one name in another folder, an interface that is edited between two compiles of one JVM, and the names of opened types from one compile to the next (R-1667).",
"",
"**The word.** The file beside a kept result is its fingerprint, the curator's word (14:39 UTC on 23 December). \"Record\" is the project's memory and nothing else. A comment or a message of the patches that still says record for that file is mended here.",
"",
"**Already shown.** On main's code before this batch: the prelude's five jars the same byte for byte; of 5,158 classes of 410 test programs two differ, by the numbers of opened names; in the one library's fourteen jars one class of List differs so, and 63 of FortressBuiltin by 90 numerals that are constants now. 177 compiled tests named for numerals, coercions, opened types and apis pass. Two trees built apart from the same sources share one store. These ran on the first six patches; on all eight the 20 methods of ComponentStoreJUTest pass. On the rehearsal's tree, with all nine and J and D on it: ComponentStoreJUTest 23, ComponentFactsJUTest 3 and NumeralCoercionFoldJUTest 10 pass; the prelude's 583 class files are main's byte for byte; of the one library's 3,478, 64 differ, 63 of FortressBuiltin by the 90 numerals and the one of List. On main with C alone ComponentStoreJUTest passes too. The rehearsal found one defect where C and J meet, which no class file or message had shown, and the ninth patch repairs it.",
"",
"**Checks left.** None. The gate runs the interpreter's suite, the atomic runs, microGPT, the count and the distance on it for the first time.",
"",
"**What a user notices,** and so what the skeptic tries. A touch compiles nothing. A text that comes back is there at once. A program that was linked keeps its library until it is linked or compiled again. A compile that is refused leaves the last good program in place. A jar that a tool wrote over is made again by the next compile or link of its component. A command that stops at an earlier phase, as typecheck does, keeps its result under a name of its own: the same command finds it again, and nothing takes it for a finished one (R-1614).",
"",
"**Its known limits,** which are no findings: run looks at no jar's content, and a compile of a program does not look at the library's jars, where link does. Four old entries of a unit are kept, so six variants of one name in one shared folder make each other again.",
"",
"**Not in this rung.** A check, at the run of a program that was only compiled, that its parts fit together: run judges nothing, so such a program can meet another library's interface, and ends in a NoSuchMethodError. Until that check is built, the build goes on emptying the caches folders. The class headers behind R-1610. R-342 with R-1520: the interpreter refuses a pair of operators only on the run that analyses their component. The team's HygienicRenamer, JavaDBRepository, linker/ and bin/comp/ stay (P-210); of the linker only the lines change that the third patch names.",
"",
"**Rows.** Closes 757, 1612 to 1619, 1576, 1611, 1667, 1684 and 1540. A note on 1242: a compile that leaves no class file now fails.",
].join('\n')

const J_SECTION = [
"**Wrong today.** A second compile in one JVM can give something else than in a JVM of its own. After one program with a wrong variance annotation, every later one is refused with that program's error (R-1607). After one refused Java import, every program that imports from the same package is refused (R-1299). After a walk, each compile dies. After a compile, parse refuses a native that it accepts alone (R-882). And a class name holds a piece of the folder's name if the folder's path begins with the tree's own (R-1668). So the gate's last step starts a new JVM for each of its 500 programs, and takes 52 minutes.",
"",
"**Right after.** A compile gives the same class files and the same messages, whatever the JVM compiled before it. The gate's last step compiles its programs one after another in one JVM, and then runs them two at a time. It takes about 15 minutes with the same verdicts. Nothing is cleared between two programs, and a program that fails is not tried again: a leftover is a defect of the compiler, and it is repaired there (the curator, 16:44 UTC on 23 December).",
"",
"**The patches,** four, in explorations/coordinator/evidence/climb-batch-44-rehearsal/J/, in the order of their numbers, with git apply --index, each a commit of its own. 0001-ten-kinds-of-state.patch: the ten leaks, with compiler/codegen/NeighbourCompilesJUTest. 0002-r-1668-the-separator.patch: R-1668, with SiblingFolderJUTest. 0003-the-driver.patch: the driver suite-compiled/CompileSuite.java with its run.sh and run-subset.sh. 0004-the-longest-track-first.patch: testFast starts its longest track, the one library's, first. The first three were made on the branch wip/step7-one-jvm, and BUILT.md in explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/ is their report; the patches in the folder beside it have other numbers. explorations/reviews/workflow-redesign-2026-12-23/REPORT.md, section 10, point 10, has the measurement that the series began with.",
"",
"**It lands only with C.** Two of the twelve leaks are C's to cure: an interface of the same name in another folder, and the numbers of opened types. C's ninth patch holds their two tests. Without C the driver could give a wrong verdict.",
"",
"**Already shown.** Each leak's test red on the code before and green after it. The driver tried with a time limit, a full heap, a kill and a stack overflow: the program that was compiling fails, and the others go on. The whole list of step 7, compiled in one JVM in the list's order, in one JVM in the reverse order, and in a JVM for each: every exit code, every message, each of the 4,663 files of the 431 jars and every analyzed tree the same. The step itself ran once by the new driver, on a machine under load: 495 verdicts as they were, and one time-out, CrossComponentDispatchWalk in its link, which passes alone. BUILT.md, \"The proof\", has the numbers. On the rehearsal's tree, with C and D on it, and on main alone: NeighbourCompilesJUTest 10 and SiblingFolderJUTest 1 pass, and no class file of either library changes.",
"",
"The whole step 7 ran there once by this driver, with C and D under it, where a component's jar is a link: all 496 programs of the list pass, the last landed gate's 495 and tests/IntSemanticsRungI.fss, which joined there, with no line SLOW, JVM-ENDED or COMPILER-JVM-FAILED. It took 988 s at a load of 15 to 20; one JVM compiled 494 of the programs in 256 s, in at most 1,580 MiB.",
"",
"**Checks left.** None. No program can show the order of testFast's tracks: the gate's log does.",
"",
"**Rows.** Closes 1607, 1299, 882 and 1668.",
].join('\n')

const D_SECTION = [
"**Wrong today.** The checker asks the same question again at every call. In tests/RationalTest.fss it asks 3,030 times which declaration a call runs, and only a few hundred of the questions differ. For a numeral it works out every number type that the numeral can become, to find the one whose name it knew before. That program's check takes 25 to 31 seconds of CPU in a new JVM. Any program with many calls of an overloaded name pays the same way.",
"",
"**Right after.** Each question is answered once in its scope. The choice of a declaration is a module of its own, DeclarationChoice, that takes types, returns its choice as a value and reports no error itself. The curator's target is less than a second (09:20 UTC on 23 December). In a warm JVM RationalTest's check reaches it, 0.9 s for 18. In a new JVM it does not, 3 to 4 s for 25 to 31, of which about 2.5 s are the JVM's warm-up. The program's whole compile among 1,540 others in one JVM takes 3.8 s of CPU for 28.5. No step is added here to reach the target; what is left is said as it is.",
"",
"**The programs that are accepted and refused, and every message, stay the same.**",
"",
"**The patches,** eight, in explorations/coordinator/evidence/climb-batch-44-rehearsal/D/, in the order of their numbers, with git apply --index, each a file 000N-*.patch: 0001, a numeral's default by its name; 0002, the module; 0003, the kept answers; 0004, the function that a coercion calls; 0005, a receiver, a type's coercions and their targets; 0006, walks that pass over types; 0007, two lists of parameter types compared type by type; 0008, a test alone, from the rehearsal: declarations in another order give the same choice. The first seven are the probe's, unchanged. Its report is explorations/perf-probes/rational-compile/REPORT.md: sections 5 and 6 for the design, section 8 for the series, 8.3 for what is kept and 8.4 for what each step could break.",
"",
"The tests are in the patches: DeclarationChoiceJUTest, KeptChoiceJUTest, and two programs whose refusal must come each time, compiler_tests/XXXRefusedEachTime and XXXCoercionTieEachTime. These two are refusals that are right, not expected failures of a defect.",
"",
"**Already shown.** On 2,796 compiles, 1,256 on the compiler's prelude and 1,540 on the one library: each verdict, each message and each of 18,032 classes as main's, but for two texts that vary on main too, the order of two lines before an internal error (compiler_tests/XXXImportExceptOperator; with J in the tree it no longer varies) and the number in a made name (tests/XXXGenericBoundObjectOverlapWalk). The count stage's total is 0, and its output is the same text; its JVM takes 186.6 s of CPU with the patches and 201.3 s on main's build, as a pair, so nobody times it again. In 86 programs each of 5,848 kept choices and of some 320,000 other kept answers was worked out again, and none differs. KeptChoiceJUTest fails on each of four builds that were broken on purpose. The library with the 82 = back, once, as the curator asked (09:20 UTC on 23 December): RationalTest's check from 24.5 to 3.3 s. On the rehearsal's tree, with C and J on it: DeclarationChoiceJUTest 4, KeptChoiceJUTest 7, the two refusals and the four classes of the older memories pass, and no class file of the prelude or of the one library's fourteen changes by D.",
"",
"**Checks left.** One, by reading: two small changes that were made after the audit of the kept answers, the words of a refusal that is given again, which XXXRefusedEachTime holds, and the last change of patch 0007. Read these two in the code.",
"",
"**Where to attack it.** An answer that was kept where it read something that has changed since: a second scope with another bound for the same name; a second component in one JVM; a component checked in the midst of another; a call that is refused, asked again; two declarations of one type at two places. The key names a declaration by its place in the list of the reference, so also a list in another order.",
"",
"**Rows.** None: the slowness has no row.",
].join('\n')

const C_ENTRY = { id: 'C', slug: 'rung-store-of-components', path: '/home/user/fortress-store-of-components', branch: 'wip/rung-store-of-components', expectedMinutes: 80, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [], finishedPatch: true,
    title: "The disk caches as the team's store of components, by nine patches",
    blurb: "the disk caches become the team's store of components: a finished component never changes and is named by the hash of all that it was made from, so no old program, constant or half-written result is taken for a good one (R-757, R-1611 to R-1619, R-1576, R-1667); finished patches.",
    section: C_SECTION,
    pointsToReport: [
      "Each piece of the team's code that a patch takes away or renames, with the place where its idea lives on.",
      "A command that compiles again where it did not, or the other way round, in a use that a script or a test relies on.",
      "A sentence of the skill or of a tool's header that the store makes false.",
    ],
    briefing: [
      "P-211",
      "P-210",
      "ledger:757",
      "ledger:1611",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#1. The team",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#2. The gaps, and what is put there",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#5. What is built",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#6. The tests",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#8. Decisions, each mine, each can be undone",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#9. Hand-overs",
    ],
    reasons: [
      "An incremental build is right by design, and what a repair must never do.",
      "The team's code is studied and kept, and when a piece may go.",
      "The old program that runs, which closes.",
      "The constant that outlives its source, which closes.",
      "What the store is by the team's texts and code.",
      "Where the team's design is silent, and what stands there now.",
      "The patches, the parts, a fingerprint, and what a user notices.",
      "Each test with its row, and what has run.",
      "The choices that the patches hold.",
      "What the rehearsal found between the three rungs, and the test of each place.",
      "The rows, the facts and the sentences of the skills, for your record.md.",
    ],
    checks: [
      "P-211",
      "P-210",
      "ledger:757",
      "ledger:1611",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#2. The gaps, and what is put there",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#5. What is built",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#6. The tests",
      "doc:explorations/reviews/component-store-design-2026-12-23/NOTES.md#8. Decisions, each mine, each can be undone",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
    ] }

const J_ENTRY = { id: 'J', slug: 'rung-one-compile-after-another', path: '/home/user/fortress-one-compile-after-another', branch: 'wip/rung-one-compile-after-another', expectedMinutes: 50, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [], finishedPatch: true, landsOnlyWith: ["C"],
    title: "A compile leaves nothing for the next one, and the gate's last step compiles in one JVM",
    blurb: "a compile leaves nothing for the next one in its JVM (R-1607, R-1299, R-882), a class name holds no part of its folder's name (R-1668), and the gate's last step compiles its 500 programs in one JVM, in about 15 minutes for 52; finished patches, and the order of testFast's tracks.",
    section: J_SECTION,
    pointsToReport: [
      "A kept thing that a neighbour could still see, beyond BUILT.md's section \"What stays from one compile to the next, and why it is right\".",
      "A verdict of the last step that differs between the two drivers.",
    ],
    briefing: [
      "P-211",
      "ledger:1299",
      "ledger:882",
      "ledger:1668",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/RESULT.md#What a program can still see of its neighbours",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#What one compile left for the next",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#What stays from one compile to the next, and why it is right",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#The driver",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#The proof",
    ],
    reasons: [
      "Nothing is cleared or compiled again in place of a repair.",
      "The refused import that outlives its compile, which closes.",
      "The switch of the natives' rewrite, which closes.",
      "The folder's name in a class, which closes.",
      "The trial that found the first of them.",
      "The twelve leaks, each with its repair.",
      "What was looked at and left.",
      "What the driver does at a time-out, a full heap and a death.",
      "What the rehearsal found between the three rungs, and the test of each place.",
      "The whole list in two orders and alone, and what was not run.",
    ],
    checks: [
      "P-211",
      "ledger:1299",
      "ledger:882",
      "ledger:1668",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#What one compile left for the next",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#What stays from one compile to the next, and why it is right",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#The driver",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
      "doc:explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md#The proof",
    ] }

const D_ENTRY = { id: 'D', slug: 'rung-checker-choice-of-declaration', path: '/home/user/fortress-checker-choice-of-declaration', branch: 'wip/rung-checker-choice-of-declaration', expectedMinutes: 55, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [], finishedPatch: true,
    title: "The checker's choice of a call's declaration, a module whose answers are kept, by eight patches",
    blurb: "the checker asks the same question at every call, 3,030 times in RationalTest for a few hundred different ones; the choice of a call's declaration becomes a module whose answers are kept, with every verdict and message the same; finished patches.",
    section: D_SECTION,
    pointsToReport: [
      "An answer or a message of the checker that changes; none is expected.",
    ],
    briefing: [
      "P-148",
      "P-204",
      "P-173",
      "P-174",
      "F-235",
      "F-586",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#5. Which work the language asks for",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#6. The ways, and the target of one second",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#8.3 What is kept",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#8.4 What each step could break",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#8.6 The degenerate case",
    ],
    reasons: [
      "A rung that changes the checker makes its change fast.",
      "Each decision of the compiler in one place first.",
      "The numeral's rule, which the choice holds.",
      "A numeral's type exists only at compile time.",
      "The rule for every kept answer of the checker.",
      "The answers that are kept already.",
      "What may be asked once and what may not.",
      "The design, the evidence that it is right, and the three answers that differed by their scope.",
      "The one rule that keeps every answer, and what is not kept.",
      "Each step with the run that shows that it does not, and the audit.",
      "What the rehearsal found between the three rungs, and the test of each place.",
      "The case that the curator asked to be run once.",
    ],
    checks: [
      "P-148",
      "P-204",
      "P-173",
      "P-174",
      "F-235",
      "F-586",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#5. Which work the language asks for",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#6. The ways, and the target of one second",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#8.3 What is kept",
      "doc:explorations/perf-probes/rational-compile/REPORT.md#8.4 What each step could break",
      "doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet",
    ] }

const RUNGS = [C_ENTRY, J_ENTRY, D_ENTRY]
const BATCH_INTRO = "This run is climb batch 44, run 1 of the record CLIMB-BATCH-44.md. Its three rungs, C, J and D, bring finished patches onto the batch's code. The rehearsal had them on one tree, in the order C, J, D, built, with their tests, and its results stand in each section. Nobody repeats them, and nobody designs a patch again.\n\nThree of these rungs change what the compiler remembers, so what they do to each other matters more than what each does alone. If you see that one of them keeps something that another one empties, or the other way round, report it, whichever rung is yours.\n\nC, J and D carry changes of the tools under explorations/coordinator/tools/ in their patches. Those files are theirs to change here, though rung.md keeps the folder from a rung.\n\nWith C in a tree, a file's date decides nothing. A touch compiles nothing. To force a compile, change the text, or remove the unit's entries, analyzed_cache/P-*. fortress compile -debug repository 1 P.fss says for each unit whether it is in the store.\n\nC renames a Java class, and no step of the build removes the class file of a source that is gone (ledger R-1680). So C's worker runs ant clean once after its patches and before its build, and the gather does the same once in the main tree, after it has applied the rungs and before it builds.\n\nFor the gather. The order is C, J, D. Two patches meet at the end of the case of a reference in Functionals.scala: J's first makes a reference keep its overloadings in the order of their declarations, and D's third makes the types of a reference once and keeps them. git stops there when D comes after J, and nowhere else. Both hold on the merged tree: D's lines, with the one call addOverloadings(fn, byPlace, false) in the place of the two nested ones. The rehearsal's file holds the lines as they were tested: explorations/coordinator/evidence/climb-batch-44-rehearsal/functionals-c-j-d.txt."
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
// kind: 'review', 'gate', or 'gate2' for the gate after a repair. red: the gate's red lines that the judge has to rule on, by their numbers.
const judgeTreeBrief = (kind, extra, red) => brief('judge of the merged tree, for the ' + kind, ['main-tree.md', 'judge-tree.md'], { KIND: kind }, [
  ['Your question', kind === 'review' ? 'The review sent you. It returned:' : 'The gate sent you' + (kind === 'gate2' ? ', the one after a repair' : '') + '. Its red lines:\n\n' + red.map(l => l.n + '. ' + l.text).join('\n') + '\n\nAll that it returned:'], ['The result', json(extra)]])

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
const gateBrief = (name, expectedMoves, expectedChecker, specData, cleared) => brief('the gate', ['main-tree.md', 'gate.md'],
  { GATE: name, LEAVING: [].concat.apply([], expectedMoves.map(m => m.match(/\btests\/[A-Za-z0-9_.]+\.fss\b/g) || [])).join(' ') }, [
  ['What this batch adds to the steps', '- Step 4, testSpecData: ' + specData + '.\n- Step 7, declared to leave the list: ' + (expectedMoves.join('; ') || 'none') + '.\n- Step 8, CHECKER_DECLARED: ' + checkerDeclared(expectedChecker)],
  cleared && cleared.length > 0 && ['Red lines of the gate before, which its judge cleared', json(cleared)]])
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
const REVIEW_JUDGE_SCHEMA = judgeSchema(['repair', 'land', 'drop', 'stop'], {})
// The gate's judge may show that a red line is no fault: then the batch lands with nothing changed and nothing run again
// (the curator, 2026-12-23: "allow the judge to apply common sense reasoning"; the study, section 8.8). After a repair
// there is no second one, so the judge of that gate can only clear its lines or stop.
const CLEARED = { cleared: LIST_OF('each red line that you have shown to be no fault, by its number; empty if none', { line: { type: 'integer' }, proof: TEXT('what shows that nothing is wrong, with where it stands') }) }
const GATE_JUDGE_SCHEMA = judgeSchema(['land', 'repair', 'drop', 'stop'], CLEARED)
const GATE2_JUDGE_SCHEMA = judgeSchema(['land', 'stop'], CLEARED)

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
  green: FLAG('every step ran on this code, and nothing is red'), failing: LIST('one entry for each red line, with the first lines of output that show the failure; empty if green'),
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
  rowsOwed: LIST_OF('each ledger row that your commit fixes; empty if none', { row: { type: 'integer' }, test: TEXT('as ledger.py close --test takes it') }),
  holdsSettled: LIST_OF('one entry for each point that holds the push, if your message holds any', { id: TEXT(), settled: FLAG('the repaired tree keeps the decision again'), evidence: TEXT('the command and the lines that show it, or why not') }),
}), ['slug', 'landed', 'stopped', 'filesChanged', 'pointsReached', 'summary', 'headBefore', 'headAfter', 'pathsChanged', 'reached', 'testRuns', 'countChanges', 'answered', 'rowsOwed', 'holdsSettled'])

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
// stage; anything else that the gate reads runs the whole gate. The script decides by the changed paths and by the runs
// that the repair returns, and where it is not sure, the whole gate runs.
const AFTER_REPAIR = TOOLS + '/after-repair'   // tests-reached.py, step7-again.py, stages-fit.sh
const repoPath = (p) => p.trim().replace(/^\.\//, '')
const TEST_FILE = /^ProjectFortress\/([A-Za-z_]+_tests|tests|test_library)\/[^/]+\.(fss|fsi|test)$/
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
// lines that this repair has to answer.
function runsAgain(repair, others, red) {
  const whole = (why) => ({ whole: true, why })
  if (!repair) return whole('the repair returned nothing')
  if (!Array.isArray(repair.pathsChanged)) return whole('the repair did not say which paths it changed')
  const changed = strings(repair.pathsChanged).concat(strings(others)).map(repoPath).filter((p, i, a) => a.indexOf(p) === i)
  const of = (kind) => changed.filter(p => kindOf(p) === kind)
  if (of('code').length) return whole('it changed what the gate reads and is no test file: ' + of('code').join(', '))
  const failed = (Array.isArray(repair.testRuns) ? repair.testRuns : []).filter(r => !r || r.verdict !== 'pass')
  if (failed.length) return whole('a run of the repair did not pass: ' + failed.map(r => r && r.test).join(', '))
  const passed = (how, test) => passingRuns(repair).some(r => r.how === how && repoPath(String(r.test)) === test)
  const reached = strings(repair.reached).map(l => l.split('\t').map(x => x.trim()))
  const unseen = of('test').filter(p => !reached.some(l => l[0] === 'FILE' && l[1] === p))
  if (unseen.length) return whole('no answer of tests-reached.py on ' + unseen.join(', '))
  const owed = reached.filter(l => l[0] !== 'FILE' && !passed(l[0], l[1])).map(l => l.join(' ')).concat(of('demo').filter(p => !passed('demo', p)))
  if (owed.length) return whole('no passing run for ' + owed.join('; '))
  const stages = Object.keys(STAGE_TOOLS).filter(k => of(k).length), stale = stages.filter(k => !passed('stage', k))
  if (stale.length) return whole('it changed the tools of ' + stale.join(' and ') + ' and returned no passing run of ' + (stale.length > 1 ? 'them' : 'it'))
  const open = (red || []).filter(l => !answeredBy(repair, l))
  if (open.length) return whole('no passing run answers ' + open.map(l => l.text).join('; '))
  return { whole: false, runs: passingRuns(repair), paths: changed.filter(p => !p.startsWith('explorations/') || kindOf(p)),
    why: (of('test').length ? 'test files' : stages.length ? 'the tools of ' + stages.join(' and ') : outside(changed).length ? 'only what no step of the gate reads' : 'records alone') + (passingRuns(repair).length ? ', and its own ' + passingRuns(repair).length + ' run(s) of what that reaches pass' : '') }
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

// ---------------------------------------------------------------------------
// The landing.
// ---------------------------------------------------------------------------

const isHash = (h) => typeof h === 'string' && /^[0-9a-f]{7,40}$/.test(h.trim())
// The first commit before the batch's own: the HEAD that the gather started from; the base only where it returned no hash.
const batchFrom = (gather) => (gather && isHash(gather.headBefore)) ? gather.headBefore.trim() : BASE
// The closes that a landed repair on the merged tree owes: ledger.py close takes a commit that is already in HEAD, so a
// repair cannot close in its own commit.
const closesOwedOf = (repairs) => [].concat.apply([], ['review', 'gate'].map(k => {
  const r = repairs[k]
  if (!r || r.landed !== true || r.stopped === true || !Array.isArray(r.rowsOwed)) return []
  const commit = isHash(r.headAfter) ? r.headAfter.trim() : '"$(git log -1 --format=%h -- ' + BATCH_DIR + '/REPAIR-' + k + '.md)"'
  return r.rowsOwed.filter(o => o && Number.isInteger(o.row) && o.row > 0 && typeof o.test === 'string' && o.test.trim() && !/["\x60$\\\n]/.test(o.test))
    .map(o => 'python3 ' + LEDGER + ' close ' + o.row + ' --commit ' + commit + ' --test "' + o.test.trim() + '"')
}))
// The specification's PDFs that a stage kept, newest first, each with the commit whose text it shows.
const keptPdfs = (record, repairs) => ['gate', 'review'].filter(k => repairs[k] && repairs[k].landed === true && repairs[k].stopped !== true && isHash(repairs[k].headAfter))
  .map(k => 'tmp/repair-' + k + '/fortress-batch-' + BATCH + '.pdf, on the text of ' + repairs[k].headAfter.trim())
  .concat(record && isHash(record.headAfter) ? ['tmp/gather/fortress-batch-' + BATCH + '.pdf, on the text of ' + record.headAfter.trim()] : [])
// after: what was done after the gate's run and stands beside its tables, { kind, commits, paths, runs, countChanges } each.
// cleared: the red lines that the gate's judge has shown to be no fault, { line, proof } each.
function landingBrief(gather, record, gate, heldBy, after, repairs, cleared) {
  const owed = closesOwedOf(repairs)
  return brief('the landing', ['main-tree.md', 'landing.md'], { FROM: batchFrom(gather), TESTED: isHash(gate.testedHead) ? gate.testedHead.trim() : gather.head }, [
    ['The push', heldBy.length ? 'The push is HELD: do not push. Only the curator lifts these:\n\n' + heldBy.map(h => '- ' + h).join('\n') : 'The push is not held.'],
    ['After the gate\'s run', after.length ? 'The gate ran before these changes and did not run again: it reads nothing of them, or their own runs passed. Its tables stand.\n\n' + json(after) : 'Nothing: the gate ran on the tree as it stands.'],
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
const commitsOf = (r) => ((r && r.headBefore) || '?') + '..' + ((r && r.headAfter) || '?')
const standBeside = (kind, r, what) => afterGate.push({ kind, commits: commitsOf(r), paths: what.paths, runs: what.runs, countChanges: Array.isArray(r.countChanges) ? r.countChanges : [] })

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
    const again = runsAgain(rr, besideGate)
    report.repairReviewRerun = again
    if (again.whole) stale = again.why
    else {
      log('After the review\'s repair the gate does not run again: it changed ' + again.why)
      standBeside('review', rr, again)
      const open = red.filter(l => !answeredBy(rr, l))
      if (open.length < red.length) log('Its runs answer ' + (red.length - open.length) + ' of the ' + red.length + ' line(s) that the gate beside the review was red on')
      red = open
    }
  }
}
if (!stale && outside(recordPaths).length) afterGate.push({ kind: 'record', commits: commitsOf(record), paths: outside(recordPaths), runs: [], countChanges: [] })
if (!stale && outside(correctedPaths).length) afterGate.push({ kind: 'review-corrections', commits: commitsOf(review), paths: outside(correctedPaths), runs: [], countChanges: [] })

if (stale || !gate) {
  log('The whole gate runs again: ' + (stale || 'the first returned nothing'))
  gate = await callAgent(gateBrief('gate-after-review', expectedMoves, expectedChecker, specData), { label: 'gate:after-review', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
  report.gateAfterReview = gate
  afterGate.length = 0
  red = redOf(gate)
}

if (!gate || gate.stopped) return finish({ landed: false, reason: 'gate could not run' })
const cleared = []    // the red lines that a judge has shown to be no fault, { line, proof } each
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
if (red.length) {
  log('Gate red on ' + red.length + ' line(s); the judge looks what is really the case')
  const decision = await callAgent(judgeTreeBrief('gate', gate, red), Object.assign({ label: 'judge:gate', phase: 'Judge', schema: GATE_JUDGE_SCHEMA }, judgeTier(report.reviewJudge)), true)
  report.gateJudge = decision
  mergedItems.push(...numbered('judge-gate', decision.forCurator))
  if (decision.decision !== 'repair' && decision.decision !== 'land') return finish({ landed: false, reason: 'gate red, and its judge ruled ' + decision.decision })
  red = clearBy(decision, red)
  if (cleared.length) log('The judge cleared ' + cleared.length + ' red line(s), with proof: ' + cleared.map(c => c.line).join('; '))
  if (decision.decision === 'repair') {
    const rg = await callAgent(repairBrief('gate', decision, red, settleable(approved, review, { 'repair:review': report.repairReview })), { label: 'repair:gate', phase: 'Gate', schema: MERGED_REPAIR_SCHEMA, model: OPUS })
    report.repairGate = rg
    routers.push(rg)
    const again = runsAgain(rg, [], red)
    report.repairGateRerun = again
    if (!again.whole) {
      log('After the gate\'s repair nothing else runs again: it changed ' + again.why)
      standBeside('gate', rg, again)
    } else {
      log('After the gate\'s repair the whole gate runs again: ' + again.why)
      gate = await callAgent(gateBrief('gate2', expectedMoves, expectedChecker, specData, cleared), { label: 'gate2', phase: 'Gate', schema: GATE_SCHEMA, model: OPUS })
      report.gate2 = gate
      afterGate.length = 0
      if (!gate || gate.stopped) return finish({ landed: false, reason: 'the gate after the repair could not run' })
      red = redOf(gate)
      if (red.length) {
        log('The gate after the repair is red on ' + red.length + ' line(s): no second repair; the judge clears them or the batch stops')
        const last = await callAgent(judgeTreeBrief('gate2', gate, red), Object.assign({ label: 'judge:gate2', phase: 'Judge', schema: GATE2_JUDGE_SCHEMA }, judgeTier(decision)), true)
        report.gate2Judge = last
        mergedItems.push(...numbered('judge-gate2', last.forCurator))
        if (last.decision !== 'land') return finish({ landed: false, reason: 'gate red twice' })
        clearBy(last, red)
      }
    }
  }
}
if (cleared.length) report.cleared = cleared

const notInPlan = curatorStatus().filter(i => !i.inPlan)
if (notInPlan.length) log('Items for the curator not in PLAN.md, for the coordinator: ' + notInPlan.map(i => i.id).join(', ')
    + ((Array.isArray(record.curatorUnrouted) && record.curatorUnrouted.length) ? '; the record\'s writer says why: ' + record.curatorUnrouted.map(u => u && (u.id + ': ' + u.why)).join('; ') : ''))

const mergedRepairs = { 'repair:review': report.repairReview, 'repair:gate': report.repairGate }
const heldBy = pushHeldBy(approved, review, mergedRepairs).concat(noWord.map(l => 'the gate was red on "' + l + '", and its judge let the batch land without a word on that line'))
const holdsSettled = holdsSettledBy(approved, review, mergedRepairs)
if (holdsSettled.length) log('Settled by a repair on the merged tree, so no longer holding the push: ' + holdsSettled.join('; '))
if (heldBy.length) log('Push held: ' + heldBy.length + ' step(s) that cannot be undone or still act against a decision on record: ' + heldBy.join('; '))
const commit = await callAgent(landingBrief(gather, record, gate, heldBy, afterGate, { review: report.repairReview, gate: report.repairGate }, cleared), { label: 'commit', phase: 'Commit', schema: COMMIT_SCHEMA, model: OPUS })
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
