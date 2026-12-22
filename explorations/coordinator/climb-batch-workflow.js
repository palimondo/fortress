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
  name: 'climb-batch-42d',
  description: 'Climb batch 42d, run 4 of batch 42: V, I2, N, Z4, K3, C6, D4, W4, G3, A3 and J',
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
// Generated by explorations/compile-ladder/plan-42/manifest/gen42.py --run 4 from
// CLIMB-BATCH-42.md (section 4, each rung's section word for word; section 1, the
// manifest fields; section 6, the intro of run 4) and the briefings of lists42.py;
// check42.js checks it.
// The record holds runs: run 1, climb batch 42 (H, A, C, Z, F, D, L, T, E, U, W1); run 2, climb batch 42b
// (K1, Q, G, S, B, W2, Z2, M1, M2); run 3, climb batch 42c (I, D2, D3, K2, K4, W3, Z3, G2, Q2, A2, P); run 4, climb batch 42d
// (V, I2, N, Z4, K3, C6, D4, W4, G3, A3, J, since its amendment).
// Climb batch 42d: rungs V, I2, N, Z4, K3, C6, D4, W4, G3, A3, J, the manifest's order; none lands only with another.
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
// args.baseBuild. The rungs run in lanes, one for each CPU, first come first served (LANES, below), and the
// scatter starts the longest expected worker first. args.holdSkeptics ends the run once every
// rung's worker has returned, before the first skeptic (HOLD_SKEPTICS, below).
// ===========================================================================

const BATCH = '42d'
// The lanes: one for each CPU (args.lanes, else this machine's 4), at the curator's word of 10:2x UTC
// on 2026-12-21; how they run is at the scatter, below.
const LANES = (args && Number.isInteger(args.lanes) && args.lanes > 0) ? args.lanes : 4
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-42.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-42/manifest/lists42.py'

const V_SECTION = [
"**The mission.** Review-queue item 708, settled by research on 2026-12-20 (reviews/items-707-708-2026-12-20.md, section 3.4; its Fable read, reviews/items-research-fable-read-2026-12-20.md, section 2.2, with its addition): the four asserts of the team's ComparisonTest1 that read asDebugString (ProjectFortress/one_library_tests/ComparisonTest1.fss:33-36) are respelled once to the one library's article text, and the test runs, a change from the landed default, by which the test is linked and not run (one_library_tests/ComparisonTest1OneLibrary.test, link alone). P-91 makes the article form the debug rendering on both paths; the prelude's self.asString is a stand-in of 2011-01-05 beside the article body that the team refined later (the research, section 3.3). Three rows stand between the test and its run, each test first. R-1600: the one library's Object.asDebugString (ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:41-46) compares the type name's first character with the lowercase a, e, i and o only, so it writes a EqualTo: EqualTo on both paths; the Fable read's addition fixes it here, so that :35 is respelled once, to \"an EqualTo: EqualTo\", while :33 becomes \"a Unordered: Unordered\". R-1559: the one library's Comparison (Library/FortressLibrary.fss:133-148) declares no asExprString, so LessThan.asExprString is no expression for LessThan on both paths, where the prelude answers LessThan (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1451, getter asExprString(): String = self.asString) and the api's contract says that the expression \"will equal self\" (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:36); the team's test stops at :28. R-1561: the api's Comparison (Library/FortressLibrary.fsi:101-110) declares the lazy LEXICO but not the lazy meet, opr SQCAP(self, other:()->Comparison): Comparison, which the component declares (Library/FortressLibrary.fss:146, :156) and the prelude's api exports (CompilerBuiltin.fsi:672), so the compiled checker refuses a SQCAP (fn (): Comparison => b) and a SQCAP: b under the one library, where walk runs them. R-363, the prelude's own debug rendering, stays until the prelude is deleted. The four lines of the team's test change beyond P-38's list: a point to report, with the research's table of their before and after. With them, two designs of the prelude that the harvest's research of 2026-12-20 carries into the one library, landing as defaults under the same rule (reviews/harvest-items-2026-12-20.md, sections 8, 9 and 12, \"The other piece\"; P-37's gate): item 668, the names of the character categories and directionalities, the numbers that Char's getType and getDirectionality answer, completed to JDK 25's table, 57 declarations in the default-imported prelude beside Char (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:470, .fss:906) as the compiler's prelude had them (section 8.5); and item 669, String's backto, before and lastIndexOf, the second half of the family whose first half, upto and beyond, the one library has (Library/FortressLibrary.fsi:2744-2745), lastIndexOf answering Maybe[\\ZZ32\\] (P-90), and String's indexOf answering the first index, where the one library's answers an index on a string that is not flat (section 9.3, 9.5). The three methods read String's own index operations and do no index arithmetic of their own, so that the later rung on whether a String counts code points (review-queue item 689, its research of 2026-12-20) changes their unit with the rest. Item 665, the floats' pairs, is I2's, beside RR64's other declarations.",
"",
"**The decisions this rung builds.** Review-queue items 708, 668 and 669 as the research of 2026-12-20 settled them; P-37 (a design of the prelude carried is made correct); P-90 (an absent answer is Nothing); P-91 (the article form on both paths); P-189 (the meet's name, and the team's ComparisonTest1 on the one library); P-38, the team's lines that a piece of the prelude moving makes correct; P-180. Section 3's forks X3 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first.** R-1600: a case in the debug rendering's family home, tests/AnyNativesIntrinsicWalk.fss (its :26 asserts \"a ZZ32: 3\"), an object whose name opens with a capital vowel asserted to read \"an ...: ...\", red under walk on the base; step 7 lists the program under the one library, so the driver over your own list shows it red compiled too (explorations/coordinator/tools/suite-compiled/run.sh). R-1561: an assert of the lazy meet in tests/ComparisonSqcapWalk.fss, which walk passes and the driver shows red under the one library on the base, the checker refusing the call. R-1559 and the four asserts: run with run_out_WIcontains=PASS added to one_library_tests/ComparisonTest1OneLibrary.test, red at :28 on the base. Echo each failure you expect, and see it.",
"2. **R-1600:** the article chosen by the type name's first character lowercased; one commit.",
"3. **R-1559:** the one library's Comparison gives getter asExprString(): String = self.asString, as the prelude's does, in the api and the component, in the library's form for a getter; one commit. The team's test then stops at :33.",
"4. **The four asserts respelled once** (ComparisonTest1.fss:33-36): \"a Unordered: Unordered\", \"a LessThan: LessThan\", \"an EqualTo: EqualTo\" and \"a GreaterThan: GreaterThan\"; the test passes compiled, and walk runs the file too, by a walk .test where the harness can name a file of one_library_tests/, else by its command and lines in your report; one commit.",
"5. **R-1561:** the lazy meet declared in the api's Comparison, beside the lazy LEXICO (FortressLibrary.fsi:107); one commit.",
"6. **The harvest's two designs, tests first,** each case written from the report's receipts, since its probe programs are not in the tree (its Fable read, reviews/harvest-items-fable-read-2026-12-20.md, F1): the names' cases in tests/NativeHelperFamilyCharWalk.fss, whose bare numbers then read by name, and the three methods' and indexOf's in tests/StringTests.fss (P-203), each red on the base where the name is not declared or indexOf answers another index; then the 57 names, the four isolate directionalities (19 to 22) among them the revival's addition and not a carried design, said so in your report and in record.md (the read's F6); then the three methods; then indexOf's first index, a step of its own beyond item 669's carry (the read's F7); one commit each.",
"7. **The stages** once on your final tree, with no checker timing: the one library's api and components change, which both stages read; the checker does not.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch an article still wrong before a capital vowel, an expression still missing, a lazy meet that the compiled checker still refuses, and an assert left spelled the prelude's way. Nothing runs the team's test today, and no case asserts the article before a capital vowel or the lazy meet compiled. The smallest thing is one case in each family home and the test's run key.",
"- *The harvest's cases (step 6).* They catch a name or a method missing or answering otherwise than the prelude's design, and indexOf answering an index that is not the first. Only the prelude's tests use them. The smallest thing is a few cases in each family file.",
"- *The stages (step 7).* They catch a declaration of the one library that the checker refuses or that a new declaration makes ambiguous, which the gate's count stage shows, reported and never red. The smallest thing is one count stage and one distance stage on your final tree.",
"- *No whole track asked here.* The suites that the skill asks of an edit of the one library are its rule. Nothing is put in.",
"",
"**The stages.** Both, once, with no checker timing: the one library's api and components changed, the checker did not.",
"",
"**For the skeptic.** The drift check (section 3): after your change the article is decided in Object.asDebugString alone, and a comparison's expression by the trait Comparison; an article chosen elsewhere, or an asExprString declared at each comparison object in place of the trait, is a finding, found by the search that section 3 asks.",
"",
"**Rows.** The gather closes 1600, 1559 and 1561 with your tests. R-363 stays, with the prelude.",
"",
"**Specification.** The article form is P-91's; report any sentence that your change makes false.",
"",
"**For the landing.** P-188's and P-189's sentences on the test's run and F-567's limits, quoted in record.md with the words that make them true; the team's four lines, each before and after, for the curator's sight; edit none.",
"",
"**Files.** ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss (Object.asDebugString; the names beside Char); Library/FortressLibrary.fsi and .fss (the trait Comparison; String); tests/NativeHelperFamilyCharWalk.fss, tests/StringTests.fss; ProjectFortress/one_library_tests/ComparisonTest1.fss (:33-36) and ComparisonTest1OneLibrary.test; tests/AnyNativesIntrinsicWalk.fss, tests/ComparisonSqcapWalk.fss. Not: the prelude's files (R-363); the number types' declarations, I2's.",
"",
"**Reserved points.** A program of the tracks or a demo whose printed debug rendering spells the article before a capital vowel the old way. A declaration of the one library that the lazy meet's api declaration makes ambiguous. A program of the tracks or a demo that declares one of the 57 names, or that reads indexOf's answer on a string that is not flat.",
"",
"**Overlaps by file.** I2 shares Library/FortressLibrary.fsi and .fss and ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss, each at declarations of its own: yours the trait Comparison (.fsi:101-110, .fss:133-158), String (.fsi:2691 and on), Object.asDebugString (FortressBuiltin.fss:41-46) and the names beside Char (FortressBuiltin.fsi:470, .fss:906), I2's Integral, the integer types, RR64 (.fsi:294-325), RR32 (FortressBuiltin.fsi:41), the constants, the array factories and the norm (.fss:3005-3060, :3434). No declaration is shared.",
].join('\n')

const I2_SECTION = [
"**The mission.** Two answers of the research of 2026-12-20 under the curator's rule of about 10:0x UTC that day, each reviewed by a Fable read, and the settled fixes that run 3's rung I left on the same types. First, review-queue items 21 and 281 (reviews/items-21-281-2026-12-20.md; its Fable read, reviews/items-research-fable-read-2026-12-20.md, section 3): P-75 is withdrawn, and P-74's sentence on exact conversions reads anew, \"Into a float, an exact conversion is a coercion into RR64, declared where it leaves the promotion below one narrowest type, and no integer type coerces into RR32\". So ZZ8, ZZ16, NN8 and NN16 coerce into RR64, none into RR32, and NN32 into RR64 only when written, u.asRR64 (R-1565). The change in full is the research's section 6: in value object RR64 (Library/FortressLibrary.fsi:294-299), coerce(x: ZZ8), coerce(x: ZZ16), coerce(x: NN8) and coerce(x: NN16) beside coerce(x: ZZ32) (:296), each = x.asRR64 in the component as ZZ32's is (Library/FortressLibrary.fss:388); and = both ways by F-324's pattern (P-165): RR64's opr =(self, b: ZZ8): Boolean and its three twins beside its = at ZZ32 (.fsi:325), and each of the four types' opr =(self, b: RR64): Boolean in ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss, as ZZ32 declares it (Library/FortressLibrary.fsi:636). The code generator's NUMBER_CONVERSIONS (compiler/codegen/CodeGen.java:9825-9837), which the research left to this rung to read, converts a numeral coercion's number into its target type and holds RR64's row already (read at this amendment); the four coercions are library code, = x.asRR64, so the table needs no row. Second, the prelude harvest's undecided designs that carry into the one library (reviews/harvest-items-2026-12-20.md, sections 3 to 6 and 12, \"The integer piece\"; P-37's gate; P-202, each conversion at every width): item 663's <<<, the shift that raises on overflow, its meaning the specification's shift made fixed-width under P-73's raising rule (Specification/basic-lib/basic-integers.tex:762-773), declared abstract in Integral beside LSHIFT (Library/FortressLibrary.fsi:512) and on each of the nine integer types, opr <<<(self, b: ZZ32) bound by builtinPrimitive to its type's checked helper and opr <<<(self, b: AnyIntegral) clamping the count into a ZZ32 as LSHIFT's does, on ZZ the plain shift(self, b), with four new helpers for the small types beside rung I's (the harvest, section 3.7); item 664's floorAverage and ceilingAverage, one body in Integral, functional as the prelude's are, which does not risk overflow (section 4.6); item 666's sixteen constants ZZ32_MIN to NN64_MAX at the eight fixed widths, in the default-imported FortressLibrary, the getters kept (section 6.6); and item 665's MINNUMMAX and MINMAXNUM on RR64 and RR32, the pairs of the two lattices that the library's own comment names (FortressLibrary.fsi:382-384; section 5.5). Item 663's other half, << and >>, and item 667 are declines that wait for the curator's word, which only the prelude's deletion rung needs (the harvest, section 11): this rung builds neither and respells no shift line of a team test. Third, rung I's settled fixes (run 3's RECORD.md, \"Items for the curator\"): I.worker.1, array1, array2 and the vector norm give the four types no rows (Library/FortressLibrary.fss:3005-3016, :3434 and on, :3053-3060), so a vector at each of them is a plain array, not a Vector, settled by P-165's norm at each number type and P-196; and I.worker.3, the library chapters' sentences that name the integer types as five, which rung I's REPORT.md, section 11, lists with the words that make each true. The team's AverageTest then runs on the one library as written; library_tests/Integer.test, which also runs ShiftTest and ShiftTest2, stays where it is until item 663's decline is answered (the harvest, section 3.7).",
"",
"**The decisions this rung builds.** P-74 as read anew on 2026-12-20; review-queue items 21, 281, 663 (its carry), 664, 665 and 666 as the research of 2026-12-20 settled them; P-37 (a design of the prelude carried into the one library is made correct); P-196, P-202, P-165, P-73, P-69 (the bit shifts' count rule, which <<< does not change), P-58 (each operation a builtinPrimitive binding of a helper), F-324's pattern, P-180. Section 3's forks X3 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first,** each in its family's home (P-203). In rung I's family file of the four types, tests/SmallIntegerTypes.fss, the research's cases of R-1565 (its section 6, \"Tests\"): with z16: ZZ16, n16: NN16, z32: ZZ32 and r: RR64, z16 + r, SQRT z16 and n16 + 1.5 each an RR64, z16 = r and r = z16 true at equal values; z16 + n16, pick(z16, n16) and n16 + z32 each a ZZ32; and the refusal of x: RR32 = z16 in the refusal family of the number types' coercions where one is (form R). <<< at the nine types in the shifts' family file, tests/NativeHelperShiftPowerWalk.fss, at each bound and one shift that overflows, raising; the averages at the nine types and the constants at the eight, in the integers' family files; MINNUMMAX and MINMAXNUM at a value that is not a number and at two numbers, on RR64 and RR32, in tests/IntegerMaxNumMinNum.fss or the floats' file. The vectors: array1 and array2 at each of the four types giving a Vector and a Matrix, and the norm of such a vector an RR64, in the family of array1's number types where one is. Each red on the base, the operations and names not declared, the RR64 cases refused with no applicable declaration and the vectors plain arrays; echo the failure you expect, and see it. The gate's step 7 compiles each walk program on the one library.",
"2. **R-1565:** the library's coercions and =, as the research's section 6 gives them; none into RR32, none from NN32; one commit.",
"3. **The harvest's integer piece:** <<< with its helpers, under the glyph (fork X36), the averages and the constants, at every width that the harvest names, each case written from the report's receipts, since its probe programs P1 to P3 are not in the tree (its Fable read, reviews/harvest-items-fable-read-2026-12-20.md, F1); one commit each.",
"4. **The floats' pairs:** MINNUMMAX and MINMAXNUM on RR64 and RR32; one commit.",
"5. **The four types' rows** in array1, array2 and the norm, as each of the eight number types has its own; one commit.",
"6. **The specification,** in the revision form (the skill's form of a revision): the research's sentences, Specification/basic/conversions-coercions.tex:64-68 and :81-82, Specification/basic-lib/numbers.tex:43, and Appendix I's \"Integers in floating-point expressions\" (Specification/appendices/changes.tex:1154-1178), its Change naming the four beside ZZ32 and its Rationale for NN32 read by the promotion; <<<, the averages and the constants in basic-lib/basic-integers.tex beside shift, and the operators appendix's rows for VERY MUCH LESS-THAN and VERY MUCH GREATER-THAN (appendices/operators.tex:457-476, which class <<< as a less-than operator that chains) told that on the integer types <<< is the checked shift (fork X36), with their Appendix I entry, a new subsection placed right after \"Shifts and narrowing on the integer types\" (changes.tex:1806-1877), its neighbour, and not at the appendix's end, where D4's new entry goes; and rung I's REPORT.md, section 11, basic-integers.tex:19-20, :23, :25, :27, :29, :31, :39-41, :46-49, :64, :65-71 and :78-80, numbers.tex:27-29, :41 and :47, and appendices/future.tex:270-272 as step 5 makes it, each with the words that make it true; one commit.",
"7. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch a coercion into RR64 missing, one into RR32 built, = one way only, P-74's promotion broken at a mixed pair (z16 + n16 not a ZZ32), a shift that overflows without raising or a width without <<<, an average that overflows, a constant's value wrong, a pair that answers a value that is not a number where a number is at hand, and a vector at the four still a plain array. Nothing that runs holds them: rung I's file asserts the integer edges only, and only the prelude's tests use the carried names. The smallest thing is one case of each at its widths in its family file.",
"- *The team's tests that run as written.* AverageTest runs on the one library once the averages and the constants are in; a run of it by the driver on your tree, in your report, shows that the carried names keep the team's meaning, and nothing is put in beside it.",
"- *The stages with the checker's timing (step 7).* They catch a declaration of the one library that the checker refuses, a pair that the four new coercions make ambiguous inside the library, and a slowdown of the checker, whose count stage rung I raised 1.4 to 1.6 times on one host with 257 declarations (run 3's review, section 5); this rung adds more. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): the one library's api gains declarations that the checker reads.",
"",
"**For the skeptic.** The drift check (section 3): a coercion into RR32, or from NN32 into RR64, in either library or in a test's expectation, is a finding against P-74; each new helper's binding compiles as LSHIFT's does, and a binding that the compiled path rewrites otherwise, or a width given a shift's count rule of its own, is a finding; << or >>, or IntegerDomainError, declared in the one library is a finding against the harvest's declines, which wait for the curator.",
"",
"**Rows.** The gather closes 1565 with your walk test. R-381 and R-383, the prelude's own shift defects, close with the prelude (the harvest, section 3.7).",
"",
"**Specification.** Step 6's sentences, before and after; report any other sentence that your change makes false.",
"",
"**For the landing.** Quote in record.md each sentence of FACTS and of the skill that names the four types' coercions into the floats as none, the integer types as five, or the carried names as the prelude's alone, with the words that make it true (F-131, F-571 and F-79 among them); edit none. The harvest's carried designs, each by item, for the queue's items 663 to 666.",
"",
"**Files.** Library/FortressLibrary.fsi and .fss (Integral; ZZ32, ZZ64, NN64, ZZ; RR64's coercions, = and pairs; the sixteen constants; array1, array2 and the norm); ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss (NN32, the four types, RR32); the native helpers that <<< binds; the specification's files of step 6; your tests. Not: CodeGen.java, which K3 and C6 edit in this run and whose NUMBER_CONVERSIONS needs no row; the numerals' range tables, N's; <<, >> and IntegerDomainError; the team's ShiftTest, ShiftTest2 and library_tests/Integer.test; the trait Comparison, String, Object.asDebugString and the names beside Char, V's.",
"",
"**Reserved points.** A call of the tracks or of the library that the four coercions make ambiguous. A program whose result changes because an 8- or 16-bit value now reaches RR64's operator. A program whose vector at one of the four changes its type. A program of the tracks or a demo that declares a name that the carried designs now reserve.",
"",
"**Overlaps by file.** V shares Library/FortressLibrary.fsi and .fss and ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi and .fss, at declarations of its own: V's the trait Comparison, String, Object.asDebugString and the character categories' names beside Char, yours Integral, the integer types, RR64, RR32, the constants, the factories and the norm. D4 shares Specification/appendices/changes.tex, at entries of its own: yours \"Integers in floating-point expressions\" (:1154-1178) and the entry of step 6, placed after \"Shifts and narrowing on the integer types\" (:1806-1877); D4's entry on the reach of an operator parameter's rule, placed before \"Passages not yet revised\" (:7542), so that the two new entries are not added at one place. No declaration is shared.",
].join('\n')

const N_SECTION = [
"**The mission.** A numeral's range at each integer type is written three times: walk's constants (interpreter/evaluator/values/Numerals.java:244-255), the checker's CoercionOracle.integerRanges (scala_src/typechecker/CoercionOracle.scala:677-685) and the desugarer's CoercionDesugarer.ranges (compiler/desugarer/CoercionDesugarer.scala:39-46), each with its own nine rows since run 3's rung I gave the four new types theirs. Run 2's rung Z2 routed the consolidation here once rung I had landed (Z2.worker.3, Z2.skeptic.4; section 5), and run 3's review named the three as one decision written in several places (its section 7, site 3). You make them one table of the nine integer types' ranges in runtimeSystem/Naming, beside sizeOutOfKind (runtimeSystem/Naming.java:1333-1341), the run time's place where Z2 put a size's one fit, which the checker, walk and the class loader already call (fork X32); the three read it, and their copies go. It changes no program's result.",
"",
"**The decisions this rung builds.** P-204 (a decision made in several places made one), the curator's rulings on tests written first and his rule that a consolidation deletes every copy that it replaces and every piece that it leaves without a caller, P-180. Section 3's forks X3 and X32, and its drift check.",
"",
"**What you build, in order.**",
"1. **The one table,** in runtimeSystem/Naming, of the nine integer types' least and greatest values, with a reader that the three call; sizeOutOfKind's bounds of NN32 and ZZ32 read from it where they are the same numbers; one commit.",
"2. **The three readers,** walk's Numerals, the checker's CoercionOracle and the desugarer's CoercionDesugarer, each made a call of the table, each copy deleted with the code that it leaves without a caller; one commit.",
"3. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *No test first.* A consolidation has no wrong behaviour that a test written first could catch (the curator's rulings of 16 December). The wrong outcome is a numeral at a bound accepted or refused otherwise on a path, or folded into another value by the desugarer; rung I's cases at each bound of the four types and the numerals' range tests of the five older types, in the suites that the skill asks of a change of walk, the checker and the desugarer, run every such case.",
"- *The stages with the checker's timing (step 3).* They catch a numeral of the one library that the checker now reads otherwise, and a slowdown of the checker from a reader that it calls at every numeral. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala.",
"",
"**For the skeptic.** The drift check (section 3): after your change an integer type's numeral range is read from the one table alone by walk, the checker and the desugarer; a range left elsewhere among them is a finding, found by the search that section 3 asks; the native helpers' own MIN and MAX, which the arithmetic reads, stay for rung C1's table (I.skeptic.5) and are no finding here.",
"",
"**Rows.** None closes: a consolidation.",
"",
"**Specification.** None: no rule of the language changes.",
"",
"**For the landing.** F-140 names where a size's range is decided, and F-571 the four types' ranges; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none. Revival change: none.",
"",
"**Files.** runtimeSystem/Naming.java (the table, beside sizeOutOfKind); walk's interpreter/evaluator/values/Numerals.java; scala_src/typechecker/CoercionOracle.scala (integerRanges); compiler/desugarer/CoercionDesugarer.scala (ranges). Not: the native helpers' MIN and MAX; sizeOp and showSizeOp, which Z4 calls.",
"",
"**Reserved points.** A numeral at a bound that one path reads otherwise after your change.",
"",
"**Overlaps by file.** None: no other rung of run 4 edits a file of yours.",
].join('\n')

const Z4_SECTION = [
"**The mission.** Run 1's rung Z computed the size conditions where their sizes are numerals, run 2's Z2 made a size's fit one function, and run 3's Z3 decided a written call's condition and made walk's size operations and the loader's display the shared ones; its skeptic filed the rest, each a place where a path still decides a size condition apart from the others, each settled by the default on record or the specification (run 3's RECORD.md, \"Items for the curator\": Z3.worker.1, Z3.worker.2, Z3.skeptic.3). R-1584: the compiled checker does not hold an object's size condition as stated inside its own coercions, as it does inside its methods: in a coercion of object Box[\\nat k\\](w: ZZ32) where { k < 4 }, g(x) for g[\\nat n\\](v: Vec[\\n\\]): ZZ32 where { n < 4 } is refused, 'k < 4, which nothing here states', where the same call in a method compiles and walk runs the program (Functionals.unmetCondition, scala_src/typechecker/impls/Functionals.scala:235-259, reads the conditions around the call from analyzer.env.conditions, which a coercion's body lacks). R-1585: the checker decides an object's condition at a constructor call whose static arguments it infers, Box(v) refused, 'j < 4, which nothing here states', and leaves it to the instance at one that writes them, Box[\\j\\](v) compiled, since the constructor's arrow carries the object's where clause in the type environment (scala_src/typechecker/staticenv/STypeEnv.scala:249-267) and the arrow of a written call does not (STypesUtil.makeArrowFromFunctional, scala_src/useful/STypesUtil.scala:138-180); walk runs both. R-1586: the checker does not decide a generic function's condition at a reference whose static arguments are written and that is passed as a value, app(g[\\1\\]) for g[\\nat n\\](): ZZ32 where { n > 1 }, which compiles and prints 1 where walk refuses it, 'Function g is not applicable: its where clause requires 1 > 1.' (R-1539's sibling; clearStaticParams keeps the conditions since Z3, STypesUtil.scala:494-506, and no reference decides them). R-1595: the class loader stops with NumberFormatException, 'Illegal embedded sign character', where it stamps an instance that reads as a value a size that is a power at a negative exponent, isz[\\2^e\\] at e = -1, since its stamp parses the instance's size as a number before Naming.sizeOutOfKind fits it (runtimeSystem/MethodInstantiater.java:225-235, in visitMethodInsn, :208-294); walk refuses the program. And Z3.worker.3: ErrorMsgMaker.forIntBinaryOp (nodes_util/ErrorMsgMaker.java:230-232) displays a size's operation by its own spelling beside the one display, Naming.showSizeOp (runtimeSystem/Naming.java:1297-1301). R-1587 and R-1588, a call among overloads whose chosen declaration's condition is false on the compiled path and under walk, are a defect fix by P-180, not Step 4's, by the research of review-queue item 685 (reviews/items-685-689-690-2026-12-20.md): a probe of the compiled dispatch first, then one rung of a later run (section 5).",
"",
"**The decisions this rung builds.** F-547 (the size conditions as built), F-140 (a size's range), review-queue item 685 as its research of 2026-12-20 settled it (Steps 2 and 3 and Step 4's static half parked at their triggers: this rung builds within Step 1), item 682 at its default (an open condition at a call met where a clause around it states it alike, which a coercion's body inside its object is), item 701 at its default (the loader's refusal a java.lang.Error), P-180, P-148, P-204. Section 3's forks X3, X23 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first,** each in its family's home: R-1584's coercion, accepted, since the object's where clause states its condition around it; R-1585's two constructor calls, each refused as the default on record reads an open condition (review-queue item 682), the inferred one as today and the written one as your fix makes it; and R-1586's reference, refused, in the size conditions' compiled family (compiler_tests/SizeConditions*, its accepting SizeConditionsCompiled or a refusal program of the form XXX, fork X18) where the compiled path alone is wrong; R-1595's instance in the compiled run family of a size read as a value (compiler_tests/NatArithBeyondRun or its sibling), its key naming the loader's refusal. Each red on the base; echo the failure you expect, and see it.",
"2. **R-1584:** a coercion's body inside an object read with the object's where clause, as a method's body is; one commit.",
"3. **R-1585:** a constructor call whose static arguments are written decides the object's condition on the instantiated arrow, as an inferred one does, by the one evaluator; one commit.",
"4. **R-1586:** a reference whose static arguments are written decides its declaration's conditions where it is made, as a call does; one commit.",
"5. **R-1595:** the loader's stamp of a size read as a value computes the size by Naming.sizeOp and fits it by sizeOutOfKind, refusing it there in the default's form; one commit.",
"6. **One display of a size:** ErrorMsgMaker.forIntBinaryOp a call of Naming.showSizeOp, its own spelling deleted; one commit, no test first, a consolidation whose proof is the size families' keys that spell the display.",
"7. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch a coercion's call still refused, a written constructor call or reference still accepted where its condition fails, and the loader's crash. No gated test holds any of the four. The smallest thing is one case each in its family's home.",
"- *No test first for step 6.* A rewording of one display by the shared one: the wrong outcome is a message that spells a size otherwise than the checker and the loader; the size families' keys that name the display run it in the suites.",
"- *The stages with the checker's timing (step 7).* They catch a declaration of the one library whose written call or coercion the checker now refuses, which the gate's count stage shows, reported and never red, and a slowdown. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala.",
"",
"**For the skeptic.** The drift check (section 3): after your change a size condition is decided by the one evaluator at an inferred call, a written call, a written constructor call and a written reference alike, and a size's operation is displayed by showSizeOp alone; a place that decides or displays one apart, left in the checker, the loader or ErrorMsgMaker, is a finding, found by the search that section 3 asks. A declaration of either library that a new refusal meets goes by fork X31.",
"",
"**Rows.** The gather closes 1584, 1585, 1586 and 1595 with your tests.",
"",
"**Specification.** basic/trait-parameters.tex, \"Where Clauses\", and Appendix I's \"Size conditions\" (appendices/changes.tex:7359-7469) say that a condition is decided wherever its sizes are numerals; report any sentence that your change makes false.",
"",
"**For the landing.** F-547 and F-140 name where a size condition is decided; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** The checker's typing of a coercion's body inside an object (where its methods' bodies take the object's where clause), scala_src/typechecker/staticenv/STypeEnv.scala (the constructor's arrow), scala_src/useful/STypesUtil.scala (makeArrowFromFunctional, clearStaticParams) and the checker's reading of a reference with written static arguments, in scala_src/typechecker/impls/Functionals.scala (inside the FunctionalRef case of checkExprFunctionals); runtimeSystem/MethodInstantiater.java (visitMethodInsn, its size read as a value); nodes_util/ErrorMsgMaker.java (forIntBinaryOp); your tests. Not: runtimeSystem/Naming.java, which N holds in this run, whose sizeOp, sizeOutOfKind and showSizeOp you call; nodes_util/SizeConditions.java; walk's choice and the compiled dispatch, R-1587 and R-1588's, a later run's.",
"",
"**Reserved points.** A declaration of either library or a team test whose written call, constructor call or reference the checker now refuses (fork X31). A size that one path accepts or refuses otherwise after your change.",
"",
"**Overlaps by file.** D4 and C6 share scala_src/useful/STypesUtil.scala, and C6 shares scala_src/typechecker/impls/Functionals.scala, each at declarations of its own: in STypesUtil.scala yours makeArrowFromFunctional (:138-180) and clearStaticParams (:494-506), D4's gatherMethods (:1870-1897), C6's rewriteApplicand (:1458-1504); in Functionals.scala yours R-1586's reading inside the FunctionalRef case of checkExprFunctionals and, where R-1584's fix lands there, unmetCondition (:235-259), C6's a clause of checkExprFunctionals of its own between its SMethodInvocation clause (:2431-2432) and that FunctionalRef clause (:2434), which lets a typed reference with static arguments stand at its second check, so a condition that your reference decides at its first check is decided once. No declaration is shared but checkExprFunctionals, which C6 and you both edit, thirty lines apart (fork X37).",
].join('\n')

const K3_SECTION = [
"**The mission.** The rung table's K3, a consolidation before the representation program (representation-design/00-rungs.md, its row K3; reviews/compiler-architecture-review-2026-12-14.md, section 1.11): the eight lines that give a generated class its static parameters and its translation data are written three times, in function expressions (compiler/codegen/CodeGen.java:4975-4983, forFnExpr), local functions (:5130-5138, forLetFn) and tasks (:6918-6925, delegate); one function. With it the settled fixes that run 3's rungs K4 and K2 routed to the code generator's line (run 3's RECORD.md, \"Items for the curator\"; PLAN, phase 4, the code generator's line), each a consolidation that changes no class file. K4.skeptic.5: BaseTask's internal name written as text at nine sites of CodeGen.java (:632, :732, :755, :764, :2969, :2989, :3006, :3009, :6868) and in VarCodeGen.BaseTaskVar (compiler/codegen/VarCodeGen.java:685-695), beside NamingCzar.fortressBaseTask, which the rest read. K4.worker.4: the cell class's internal name, com/sun/fortress/compiler/runtimeValues/MutableFValue, written as text at VarCodeGen.java:229, :479, :513 and :516 beside NamingCzar.descFortressMutableFValueInternal, and the transaction class's at :467, each from the naming table. K4.worker.3: whether a transaction runs, decided in four places of the run time, BaseTask.inATransaction (runtimeSystem/BaseTask.java:371-379), FortressTaskRunner.inATransaction (runtimeSystem/FortressTaskRunner.java:102-104), which has no caller and goes, FortressArrayStore.transaction() (compiler/runtimeValues/FortressArrayStore.java:35-37) and runtime.abort() (nativeHelpers/runtime.java:38); one answer. K4.worker.2: the cast after a cell's read, decided twice, generalizedCastTo in MutableStaticBinding (VarCodeGen.java:333, its type name computed in CodeGen) and castCellValue in the other two (:405-410), which differ at a union and an arrow type, no run showing a program that they treat differently. K4.skeptic.6: LocalMutableVar.printString (:535), which nothing calls, deleted. K2.skeptic.4: a top-level variable's field descriptor written as Naming.internalToDesc(jvmTypeDesc(ty, CLASS)) (CodeGen.java:8176-8178, generateVarDeclInnerClass; addTopLevelVarBinding, :8298-...) and read at the FIELD role since R-1556's fix, one answer by two spellings; the writer moved to FIELD, by F-561's rule that a position takes a role. The curator's words, which the consolidations carry out: \"I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate.\" (P-204).",
"",
"**The decisions this rung builds.** P-204, P-191 and P-192, F-561 (a position takes a role), P-180, the curator's rulings on tests written first and his rule that a consolidation deletes every copy that it replaces and every piece that it leaves without a caller. Section 3's forks X3 and X4, and its drift check.",
"",
"**What you build, in order.** Each step changes no class file, so no test comes first (the curator's rulings of 16 December).",
"1. **The template-parameter rule, once:** one function that gives a generated class its static parameters and translation data, which forFnExpr, forLetFn and delegate call; the three copies deleted; one commit.",
"2. **The naming table's names:** BaseTask's at the nine sites and in BaseTaskVar read from NamingCzar.fortressBaseTask; the cell class's and the transaction class's from the table, their texts deleted; one commit.",
"3. **Whether a transaction runs, once:** one answer that the three callers read, FortressTaskRunner.inATransaction deleted; one commit.",
"4. **The cast after a cell's read, once,** where a program shows that the two readings agree: a program of a cell at a union type and at an arrow type first, compiled on the base and on your tree; where it shows them differ, the step stops and your report gives the program, for the batch after; else one cast, its copy deleted; one commit.",
"5. **LocalMutableVar.printString deleted,** and a top-level variable's field descriptor written at FIELD; one commit.",
"6. **The byte oracle** on your final tree: the byte oracle's standing tool, explorations/coordinator/tools/byte-oracle/oracle.sh, K1's script moved there at 2489c1ab0b (the K1 folder's oracle/README.md points to it), which takes the base build, the tree and a work folder under your tmp/ as its arguments, its base side the run's base build /home/user/fortress-base42d, compiling its own tree, each side cold into empty caches (F-570's limits): zero class files differing, every class compared, with the negative control; and the gate's atomic programs' jars compared the same way, since they alone emit the transaction route and a task's cell (F-570; run 3's K4, by hand).",
"7. **The stages** once on your final tree, with no checker timing: the distance stage's anchors of CodeGen.java your edits may reach, and the checker is unchanged.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *No test first.* A consolidation has no wrong behaviour that a test written first could catch (the curator's rulings of 16 December). The wrong outcome is a generated class with other static parameters or names, a transaction read otherwise, a cast that differs, or a field written at another descriptor, each a different class file; the byte oracle of step 6 catches each in the corpus that it compiles and the atomic programs' jars beside it, and the atomic runs at the gate catch a transaction read otherwise at run time.",
"- *The program of step 4.* It catches a cast that the two readings give differently at a union or an arrow type, which no program of the oracle's corpus holds. The smallest thing is the one program.",
"- *The stages (step 7).* They catch an anchor of the distance stage's shadow patch that your edits of CodeGen.java move, which the gate's distance stage would show as a crash. The smallest thing is one count stage and one distance stage on your final tree.",
"",
"**The stages.** Both, once, with no checker timing: your edits are in the code generator, whose anchors the distance stage reads, and the checker is unchanged.",
"",
"**For the skeptic.** The drift check (section 3): after your change a generated class's static parameters are given by one function, a run-time class's internal name by the naming table, whether a transaction runs by one answer, and a cell's cast by one cast; a copy of the eight lines, a run-time class's name written as text, or a second test of a transaction, left anywhere in the tree, is a finding, found by the search that section 3 asks. The byte oracle is run once by you and once by your skeptic, as K1's was.",
"",
"**Rows.** None closes: a consolidation. A program of step 4 that shows the two casts differ files a draft row in record.md.",
"",
"**Specification.** None: no rule of the language changes.",
"",
"**For the landing.** F-570 is the oracle's rule of work, and F-575 and F-561 name the sites that you change; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none. Revival change: none.",
"",
"**Files.** compiler/codegen/CodeGen.java, which you share with C6 in this run at declarations of your own; compiler/codegen/VarCodeGen.java; compiler/NamingCzar.java where a name joins the table; runtimeSystem/BaseTask.java, runtimeSystem/FortressTaskRunner.java, compiler/runtimeValues/FortressArrayStore.java (transaction()), nativeHelpers/runtime.java. Not: runtimeSystem/MethodInstantiater.java, Z4's in this run, with the call's opcode chosen once (N4) after it (section 5); OverloadSet.java, C6's in this run; forFnRef, forFunctionalRef and for_RewriteFnOverloadDecl, C6's; the representation's table.",
"",
"**Reserved points.** A class file that differs in the oracle, with the ladder's step that explains it. A program of step 4 that shows the two casts differ.",
"",
"**Overlaps by file.** C6 shares compiler/codegen/CodeGen.java, at declarations of its own: yours forFnExpr, forLetFn, delegate and the run time's names (:632, :732-764, :2969-3009, :6796-6870, :8176-8178, :8298), C6's forFnRef (:5412), forFunctionalRef (:5550) and for_RewriteFnOverloadDecl (:10368-10448), the template that a reference names, where yours is the class that a closure is written as. No declaration is shared.",
].join('\n')

const C6_SECTION = [
"**The mission.** The dispatch suite's C6 (reviews/dispatch-edge-suite-2026-12-17.md), settled by its mechanism probe of 2026-12-20 with no question for the curator (compile-ladder/plan-42/probes/c6-mechanism/REPORT.md, 6e4badb803). At a compiled call whose chosen declaration takes inferred static arguments, the checker keeps the call's applicable set, the generic alone (STypesUtil.rewriteApplicand, scala_src/useful/STypesUtil.scala:1484-1487: !bestSargs.isEmpty in the guard), so the call names the generic's owner's template, the owner's own dispatch over its own declarations of the name, and reaches no other owner's more specific plain declaration: not the caller's own (R-1492, ident(s) at s: Object = Sq(1) printing sq1 where walk prints sq101), not a third component's (R-1306, q(o) at o: Object = 3 printing generic where walk prints ZZ32). One mechanism for both rows, reproduced on both libraries at 8d7128af67 (the report, sections 2 and 3). What runs is the more specific plain declaration, as walk runs it: the specification's resolution chooses among the declarations applicable at run time, \"so the declaration to which a call dispatches may be one that the static call did not select\" (Specification/basic/overloading.tex:298-315, :378-387), an imported function overloads with the component's own (basic/components/source-code.tex:505-509), P-181 makes a compiled call dispatch over every visible declaration that its arguments reach as walk does, and P-46 chooses on the declared parameter types, a generic declaration applying where an instance takes the arguments (the report, section 5). The guard keeps out a caller's set with a generic member because that set does not load: the probe found four obstacles and a fifth at a loose juxtaposition's second check, one change at a time (the report, section 3.3), and built way A, which runs every probe program as walk does on both libraries, changes no suite verdict but R-1306's expected failure, and changes no class file of either library, the CC64 programs or microGPT's quick checks (the byte oracle, 'TOTAL jars 267, entries 33275, classes 25904, jars differing 0'; section 7). By P-204 you first bring into one place the decision that the change adds to: how a set with a generic member is named, typed and written is decided in five places, two of them pairs of copies (the report, section 4, N1 to N5), and way A' reads the template's identity in one place (fork X37).",
"",
"**The decisions this rung builds.** P-181, P-46, P-45, P-190 (no code keyed to a library name: each step reads only a set's shape and its members' schemas), P-204, P-205 (the probe's prototype, c6-prototype.patch, is the design), P-203, P-180, P-148, and R-538's reading, which you keep: the selected generic runs at the instance inferred for the call (basic/overloading.tex:335-357). Section 3's forks X3, X18, X31 and X37, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first,** each in its family's home (the report, section 8; the suite's rule, reviews/dispatch-edge-suite-2026-12-17.md, section 5; P-203), from the probe's programs (compile-ladder/plan-42/probes/c6-mechanism/, C6Own.fss, C6Three.fss, C6Ctx.fss with C6Plain and C6Str, and the review's GenTab programs that run-probes.sh copies): into tests/CrossComponentDispatchWalk.fss, the family of form W7, with the generic and plain declarations in the family's own test_library/CrossDispWalkA and CrossDispWalkB apis and components where their names allow, else one new pair beside them: R-1492's case, ident(s) at s: Object holding the home's own Sq, giving the home's own body's result; the caller's own generic above another component's plain declaration (pick); two parameters (two); an operator that no library declares (CIRCLEDAST); three owners at two instances (C6Three); the same call as a loose juxtaposition's operand (println(\"juxt \" pick(o)), which holds the second check); and in each case a second call where no plain declaration applies, which must still run the generic. The home is on step 7's list under the one library (compile-ladder/gate/suite-compiled.tsv:66): compile and run it on your tree before your change, see each new case fail as you echo it, under the one library, which step 7 runs it under, and under the prelude too where the home and its components compile there, as the probe's programs did, and see walk pass it. R-1306's compiler_tests/XXXCrossComponentDispatchGenericReach.test is green today as an expected failure, and is the second test: after step 2 the compiler track reports 'Did not see expected failure' for it, and you promote it by git mv, its .fss, its .test and the tests= line of CrossComponentDispatchGenericReachLink.test.",
"2. **Way A, from the probe's patch** (c6-prototype.patch, which applies to 8d7128af67; 3 files): the static-arguments clause leaves rewriteApplicand's guard (site D1), so a call whose chosen declaration takes static arguments reaches the plain declarations below its instance through reachedOverloadings, as any other call does; a reference that the checker has typed, with static arguments, stands as it is when checked again, a clause of checkExprFunctionals of its own between its SMethodInvocation clause (scala_src/typechecker/impls/Functionals.scala:2431-2432) and its FunctionalRef clause (:2434), as the probe's patch places it (site D3, the filter inside that clause, :2464-2478); and the overload rewrite's two copies, forFnRefOnly and forOpRefOnly (compiler/OverloadRewriteVisitor.java:101-149, :152-213, sites N1 and N2), made one helper that names a call's set, its members parted by a middle dot and each . of a member's name made _ after Naming.withoutFolders, the name a function of the members alone, since walk binds one set for each list of members by its name (OverloadRewriter.java:74-93, interpreter/evaluator/BuildTopLevelEnvironments.java:128-134; the report, section 6, tests/SumSignAccumulator.fss). The tests of step 1 pass on both libraries and under walk; one commit, with step 1's promotion of R-1306's test.",
"3. **Way A': the template's identity read in one place.** The code generator's two readings of the template that a reference with static arguments names, forFnRef's generic branch and forFunctionalRef (compiler/codegen/CodeGen.java:5435-5460, :5602-5631, sites N3 and N4, the first marked \"TODO refactor against else-arm and against forFunctionalRef\"), become one function that asks the caller's set, built once from its members as for_RewriteFnOverloadDecl builds it (CodeGen.java:10368-10448), for the template class and the closure field's type, which OverloadSet decides from its principal member's schema (compiler/OverloadSet.java:2316-2436, generateAnOverloadDefinition, site N5); the rewrite's helper then names the set and gives the reference no type or schema of its own for the template; the two copies deleted; one commit, no test first, a consolidation whose proof is step 1's tests and the byte oracle of step 5. The set that the one function asks is the one that the reference names: its _RewriteFnOverloadDecl stands after the component's own declarations, where the rewrite appends it (OverloadRewriter.java:81, :92), and for_RewriteFnOverloadDecl builds it into an OverloadSet.AmongApis for each count of parameters and splits it for its principal (CodeGen.java:10420-10446); so the one function reaches the set by its name, built once on demand or by a pass before the bodies, and your report says which, since no probe built this step. Where the one reading changes a class of the oracle's corpus, or a test of step 1 or a suite, and the cause is not found within the step, or the step turns out not to be small, the step stops: you land steps 1 and 2, way A, and your report gives what step 3 leaves, N3, N4 and the rewrite's reading of the one generic member, as a settled fix for run 5's amendment on PLAN's code generator line (fork X37).",
"4. **R-537's first failure:** compiler_tests/XXXOverloadTwoGenericBare (two generic members, which way A leaves at today's name), compiled on your tree, and its output in your report beside the probe's (the report, section 10: at the principal's schema name(Circle) passes and name(Square) runs round); its key stays an expected failure, rewritten only if the failure it names changes; R-537 stays open, a later run's.",
"5. **The byte oracle** on your final tree: explorations/coordinator/tools/byte-oracle/oracle.sh with the run's base build /home/user/fortress-base42d, your tree and a work folder under your tmp/, each side cold (F-570's limits): zero class files differing, every class compared, with the negative control, as the probe found for way A.",
"6. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch a call that still runs the generic where a more specific plain declaration of the caller, of a third component or of the generic's owner applies, at one or two parameters, at an operator, at two instances, and as a juxtaposition's operand, which the guard's second check alone would leave wrong; and a call that runs a plain declaration where none applies. No gated test holds them: the family's home passes today because it has none of them, and R-1306's test holds only the third component's case. The smallest thing is one case of each shape in the family's home, each with its second call.",
"- *No test first for step 3.* A consolidation: the wrong outcome is a template class or closure type named otherwise than the set is written, which step 1's tests catch as a load failure, and a class of the corpus that differs, which the byte oracle catches.",
"- *R-537's program (step 4).* It shows what the one reading does to a set of two generic members, which no test of step 1 holds; the smallest thing is the one compile and run of its existing test.",
"- *The byte oracle (step 5).* It catches a class of either library, the CC64 programs or microGPT's quick checks that the wider reach or the one reading changes, which no suite compares byte for byte; the probe ran it on way A, so the run on your final tree is the one that covers step 3.",
"- *The stages with the checker's timing (step 6).* They catch a declaration of the one library whose call the wider set now refuses, which the gate's count stage shows, reported and never red, and a slowdown of the checker from the wider sets. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage, whose anchors of CodeGen.java your step 3 may move.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala and the code generator.",
"",
"**For the skeptic.** The drift check (section 3): after your change, which declarations a compiled call dispatches over is decided at the probe's four sites D1 to D4 and no new one, and how a caller's set with one generic member is named, typed and written is decided once: its name by the rewrite's one helper, its template's identity by OverloadSet from its principal, read by the code generator's one function; a copy of either left in the rewrite, the code generator or the checker is a finding, found by the search that section 3 asks, but the code generator's two readings where step 3 stopped and the report says so (fork X37). Your skeptic also reads each other compiled call of either library, the team's tests and the demos that now gets a caller's template, and runs one of each kind on both paths (the report, section 9), and runs the byte oracle once more, as K1's was run.",
"",
"**Rows.** The gather closes 1492 and 1306 with your tests. Before it closes them, it writes with ledger.py, from your record.md: R-1492's last sentence of notes replaced by the probe's line, \"It runs through R-1306's mechanism: at inferred static arguments the checker keeps the applicable set, the generic alone (STypesUtil.scala:1484-1487 at 8d7128af67), so the call names the generic's owner's template (compile-ladder/plan-42/probes/c6-mechanism/REPORT.md, section 3).\"; and R-1306's note, \"The guard's cause (c6-mechanism probe, section 3.3): a caller's set with a generic member is named by the call at its members' intersection schema and written at its generic member's; its name's comma and dot break the class loader; a loose juxtaposition's second check reads inferred static arguments as written.\" (the report, section 10, each checked to fit). R-537 stays open with its notes as rewritten at this record's addendum (efd4893f49).",
"",
"**Specification.** basic/overloading.tex:298-315 and :378-387 and basic/components/source-code.tex:505-509 say what your change builds; none is made false. Report any sentence that your change makes false.",
"",
"**For the landing.** Three facts that the probe found for FACTS (the report, section 10, \"For FACTS\"), each as your change leaves it, quoted in record.md with the words that make each true; edit none. F-444's limit, which says that another component's more specific declaration is not reached, is narrower than the base was: the call reached no owner's but the generic's, the caller's own included, and after your change it reaches each; a caller's overload set with a generic member does not load on the base, and after your change it loads for one generic member and not for two or more (R-537); the checker checks a loose juxtaposition's operands twice, and after your change a reference that it has typed, with static arguments, stands at the second check. Revival change: a compiled call whose chosen declaration takes inferred static arguments dispatches over every visible declaration of the name that its arguments reach.",
"",
"**Files.** scala_src/useful/STypesUtil.scala (rewriteApplicand); scala_src/typechecker/impls/Functionals.scala (a clause of checkExprFunctionals of its own, before its FunctionalRef clause, which Z4 edits inside: fork X37); compiler/OverloadRewriteVisitor.java (forFnRefOnly, forOpRefOnly and their one helper); compiler/codegen/CodeGen.java (forFnRef, forFunctionalRef, for_RewriteFnOverloadDecl and the one function); compiler/OverloadSet.java (the template's identity from its principal); tests/CrossComponentDispatchWalk.fss with the family's test_library/CrossDispWalkA and CrossDispWalkB apis and components or one new pair beside them; compiler_tests/XXXCrossComponentDispatchGenericReach.fss and .test and CrossComponentDispatchGenericReachLink.test. Not: OverloadSet.generateCall's arms, the suite's C1's in run 5, which lands after you (section 5); the class loader's encoding of a name, NC's in run 5, whose encoder decodes your set's name (the report, section 9; way (n3)); Operators.scala, D4's in this run, whose loose juxtaposition your case of step 2 covers without an edit (way (r1)); runtimeSystem/MethodInstantiater.java, Z4's; walk, which runs every case already; R-537's and R-1489's sets of two or more generic members.",
"",
"**Reserved points.** A compiled call of either library, a team test or a demo that now gets a caller's template, and what it runs against walk. A class of the oracle's corpus that differs. A set of two or more generic members whose failure changes. A declaration of either library whose call the wider set now refuses (fork X31).",
"",
"**Overlaps by file.** Z4 shares scala_src/useful/STypesUtil.scala and scala_src/typechecker/impls/Functionals.scala, D4 shares STypesUtil.scala, and K3 shares compiler/codegen/CodeGen.java, each at declarations of its own: in STypesUtil.scala yours rewriteApplicand (:1458-1504), Z4's makeArrowFromFunctional (:138-180) and clearStaticParams (:494-506), D4's gatherMethods (:1870-1897); in Functionals.scala yours a clause of checkExprFunctionals of its own between its SMethodInvocation clause (:2431-2432) and its FunctionalRef clause (:2434), Z4's R-1586 reading inside that FunctionalRef clause (rewriteOverloading, :2464-2478) and, where R-1584's fix lands there, unmetCondition (:235-259); in CodeGen.java yours forFnRef (:5412), forFunctionalRef (:5550) and for_RewriteFnOverloadDecl (:10368-10448), K3's forFnExpr, forLetFn, delegate and the run time's names (:632, :732-764, :2969-3009, :6796-6870, :8176-8178, :8298). No declaration is shared but checkExprFunctionals, which you and Z4 both edit, at a clause and a nested def thirty lines apart with unchanged lines between, the one method of run 4 that two rungs edit (fork X37). By meaning: Z4's written reference decides its conditions at its first check, and your clause lets its second check stand.",
].join('\n')

const D4_SECTION = [
"**The mission.** Review-queue item 698, settled by research on 2026-12-20 (reviews/run3-questions-2026-12-20.md, section 2.4; its Fable read, reviews/run3-questions-fable-read-2026-12-20.md, section 1): the rule that an opr-parameter method satisfies the overloading rules with its unit's operators is read as run 3's rung D3 landed it on the compiled checker (F-573), the default (b): at each instance that the unit makes, at the operator that the instance passes, and over the type's parameters at every operator of the unit only where no instance fixes the operator, so that an api, which makes no instance, is held to the letter at every operator that it declares. The team's note \"This restriction will be relaxed.\" (Specification/basic/overloading.tex:98, kept by the 2012 restart) marks the letter as unfinished, and the letter refuses the team's other_compiler_tests/OprPa3.fss. The work it leaves, on PLAN's phase 4 for run 4 (its line of item 698), is this rung. R-1596, walk's half: walk holds no opr-parameter method of a type that its unit instantiates nowhere to the rule, so opr OP(self, y: ZZ32): ZZ32 in trait Baz[\\opr OP\\] beside opr OTIMES(a: Any, b: ZZ32): String loads and runs, where the checker refuses it at OTIMES; walk checks such a method only through the instances that it makes by rewriting, and its stand-in for a generic type makes none for a declaration with an opr parameter (BuildEnvironments.symbolicInstance, interpreter/evaluator/BuildEnvironments.java:1184-1206, beside checkGenericFunctionalMethodMeets, :1170-1173). And the rows that the research met on the way, each with the research's programs (OprA2.fsi, OprA2.fss, OprB3.fss, OprB5.fss, OprB6.fss; its section 5): R-1597, under walk a component that imports an api declaring a trait with an opr-parameter method stops at its first call, also with no instance of the trait, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl' (interpreter/evaluator/BuildTopLevelEnvironments.java:128-194, :175); R-1598, the compiled checker crashes, OptionUnwrapException in STypesUtil.gatherMethods (scala_src/useful/STypesUtil.scala:1870-1897), from OverloadingChecker.providedBy (scala_src/typechecker/OverloadingChecker.scala:779-782), which D3 added, on a component that instantiates a trait with an opr parameter that an imported api declares, a regression of D3 (the base before D3 exits 0); R-1599, the checker refuses a valid importer that declares a top-level operator of its own, 'Operator not found', at the api's method (scala_src/typechecker/impls/Operators.scala:49-68, :58). With them the specification's text of the rule's reach, in the revision form, Specification/basic/trait-parameters.tex:278-284 and Specification/basic/overloading.tex:89-98, the team's sentence kept as the original and its note \"This restriction will be relaxed.\" the reading's ground, with its Appendix I entry; the worked example's words state the letter with an instance in view (the Fable read's correction). Walk's refusal of such a method against the library's operators, beyond its unit's, is R-1520, a later run's; the compiled path's other opr rows (R-1569 with R-1243, R-1570, R-1571, R-1568, R-1572) are a later run's rung (section 5).",
"",
"**The decisions this rung builds.** Review-queue item 698 as answered, (b); F-573 (the checker's reading as built); P-181, P-180, P-148, P-198 (dispatch and the checker's rules a structure that every case the team's sources specify fits). Section 3's forks X3 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first.** R-1596's set in a refusal program of its own beside walk's family of opr-parameter methods, tests/OprParamOverloadRefused.fss, since that family is of the form RF and walk shows one refusal a program, so that its first pair would hide the new case (fork X18); its key names walk's words and the checker's (form R), red under walk on the base; R-1597's importer, an api and a component under walk, in the family of imported generic declarations where one is, red on the base at its first call; R-1598's and R-1599's importers compiled on the one library, the first crashing and the second refused on the base, each in a compiled test of the import family where one is. Echo each failure you expect, and see it.",
"2. **R-1598:** the checker reads an imported api's trait where D3's providedBy gathers a type's methods, so that the component that instantiates it is checked, not crashed on; one commit.",
"3. **R-1599:** the operator that an api's opr-parameter method names is found where the importer declares an operator of its own; one commit.",
"4. **R-1597:** walk loads an importer of such an api and runs its first call; one commit.",
"5. **R-1596:** walk holds an opr-parameter method of a type that its unit instantiates nowhere to the rule at every operator of the unit, by a check of its own beside checkGenericFunctionalMethodMeets that calls the load check's pair rules and edits none of them; one commit.",
"6. **The text,** in the revision form, with its Appendix I entry, a new subsection placed before \"Passages not yet revised\" (changes.tex:7542), the appendix's end, where I2's new entry does not go; one commit.",
"7. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch the crash, the valid importer still refused, walk's importer still stopped, and walk's method still unheld with no instance. Nothing that runs holds an importer of an opr-parameterised api on either path, and walk's family holds only the forms that an instance reaches. The smallest thing is the research's programs as cases of their families.",
"- *ant testSpecData beside ant testSystem.* Step 5 widens walk's load check, and the specification's examples are the only programs that met run 3's widening of it (judge-gate.1: Trait.Method.e, which only testSpecData runs); the smallest thing is that suite, about a minute and a half, on your final tree.",
"- *The stages with the checker's timing (step 7).* They catch a declaration of the one library that the checker now refuses or reads otherwise, and a slowdown. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala.",
"",
"**For the skeptic.** The drift check (section 3): what an operator parameter names at an instance is decided where D3's restrictions read it and where the overloading check pairs the method with the unit's operators; walk's new check reads the same pairs by the load check's rules; a third reading of an instance's operators, or walk's own copy of a pair rule, is a finding, found by the search that section 3 asks. A declaration of either library that the widened check refuses goes by fork X31.",
"",
"**Rows.** The gather closes 1596, 1597, 1598 and 1599 with your tests.",
"",
"**Specification.** Step 6's sentences and their Appendix I entry, before and after; report any other sentence that your change makes false.",
"",
"**For the landing.** F-573 and F-376 name the checker's reading and an opr arm; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** scala_src/useful/STypesUtil.scala (gatherMethods), scala_src/typechecker/OverloadingChecker.scala (providedBy), scala_src/typechecker/impls/Operators.scala (checkOperators); walk's interpreter/evaluator/BuildTopLevelEnvironments.java (for_RewriteFnOverloadDecl) and BuildEnvironments.java (a check beside checkGenericFunctionalMethodMeets); Specification/basic/trait-parameters.tex, Specification/basic/overloading.tex, Specification/appendices/changes.tex; your tests. Not: walk's load check's pair rules in OverloadedFunction.java, which you call and do not edit; OverloadingChecker.scala's atOneParameter, W4's; R-1520; the code generator.",
"",
"**Reserved points.** A declaration of either library or a team test that walk's widened check refuses (fork X31). A program of the tracks whose import of an opr-parameterised api now loads where it stopped.",
"",
"**Overlaps by file.** I2 shares Specification/appendices/changes.tex, at entries of its own: I2's \"Integers in floating-point expressions\" (:1154-1178) and its new entry after \"Shifts and narrowing on the integer types\" (:1806-1877), yours the entry of step 6, before \"Passages not yet revised\" (:7542), so that the two new entries are not added at one place. Z4 and C6 share scala_src/useful/STypesUtil.scala, at declarations of their own: Z4's makeArrowFromFunctional and clearStaticParams, C6's rewriteApplicand (:1458-1504), yours gatherMethods. W4 shares scala_src/typechecker/OverloadingChecker.scala, at declarations of its own: W4's atOneParameter (:1118-1151), yours providedBy (:779-782). No declaration is shared.",
].join('\n')

const W4_SECTION = [
"**The mission.** Run 3's rung W3 left two dotted methods of different lengths unread at an object or an instance, since so read they refuse the library's trait Map (fork X29's narrower reading; R-1577, R-1578), and the gather filed the question for the curator. The research of 2026-12-20 settled it under his rule (reviews/run3-questions-2026-12-20.md, section 3.4; its Fable read, reviews/run3-questions-fable-read-2026-12-20.md, section 2), a change from the landed default, in two steps that this rung takes in order. First the library. R-1578: Map declares member(x: Key): Maybe[\\Val\\] beside member(x: Key, v: Val): Val (Library/Map.fsi:32-35, Library/Map.fss:63, :68-74), which the rules refuse over every instance, since where Key holds a pair the second is more specific and Val is not below Maybe[\\Val\\]; the checker refuses Map.fss ('Invalid overloading of member in trait Map'), and walk runs the second for a one-argument call, m.member(p) answering 7 for a pair key absent from a Map[\\Any, ZZ32\\] (the research's MapPairKey). The two-argument member goes, and its callers take the library's own idiom, m.member(k).getDefault(v) (Maybe.getDefault): Library/Relation.fss:34, :171, :176, :183, Library/QuickCheck.fss:1082, the team tests' ProjectFortress/tests/MapTest.fss:63 and tests/WordCountSmall.fss:25 (inside a comment), and the demos wordcount.fss:24, wordcount2.fss:23 and the 17 BirdCount demos that call it (P-79); IntMap and PrefixMap follow Map, their valid two-argument member (Library/IntMap.fsi:34-35, Library/PrefixMap.fsi:51-52) removed the same way with its bodies and callers, by the library's consistency across its types (the coordinator's ruling on the point that the Fable read left open; PLAN, phase 4, its line of Map). Then the reading, on both paths, since the defect shows on both and one rung fixes both (fork X33). R-1577, walk's half: an object's two dotted methods of different numbers of parameters are not read by the Subtype Rule, so m(x: Any): String beside m(a: ZZ32, b: ZZ32): ZZ32 in object O loads and O.m(n, n) runs the second, where a dotted call's argument is one tuple, below Any (Specification/basic/overloading.tex, \"Applicability to Dotted Method Calls\"); W3's first form read them at every object and instance (b21c822cc6), and its three testSystem programs, tests/QuickCheckTest.fss, tests/ReflectiveQuickCheckTest.fss and tests/CovariantCollectionArmsWalk.fss, stop at Map until it is repaired (OverloadedFunction.acrossLengths, interpreter/evaluator/values/OverloadedFunction.java:1401-1422, and refuseOverInstances, :1454-1473; Constructor.java's checks of an object's own and inherited dotted methods). R-1577's compiled half and R-1567: the compiled checker accepts the same object, and accepts m(x: Any): String beside m(): ZZ32 too, since OverloadingChecker.atOneParameter (scala_src/typechecker/OverloadingChecker.scala:1118-1151) groups a lone parameter of type Any with no declaration of another length (W3.worker.3, settled by advanced/overloading.tex, \"Subtype Rule\"). And judge-gate.3, from run 3's gate: walk's stand-in check of a generic object's own dotted methods, Constructor.checkGenericObjectDottedMethods (interpreter/evaluator/values/Constructor.java:825-849), builds them from their declarations and so reads a parameter type that a method leaves out at Any, where the specification gives it the type of the declaration that it implements (Specification/basic/traits.tex:695-706), as the gate's repair made checkTraitDottedMethods read a trait's (Constructor.java:774-779, typedFromImplemented); read in the code, no run shows it, a probe first. The wider reading goes through that check, so it comes here.",
"",
"**The decisions this rung builds.** The research's answer to run 3's Map question, (a); the Subtype Rule and the Return Type Rule as advanced/overloading.tex gives them, a dotted call's argument read as one tuple; P-79 (every team demo kept running); P-181, P-180, P-148. Section 3's forks X3, X31 and X33, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first.** The research's MapPairKey: m.member(p) answers Nothing for a pair key absent from a Map[\\Any, ZZ32\\], in a revision test of the library's maps where one is, else a walk program of its own, red under walk on the base (walk answers 7). R-1577 and R-1567: the object's two sets, m(x: Any) beside m(a: ZZ32, b: ZZ32) and beside m(), refused, in the family home of two declarations across lengths where one is (run 3's tests/NullaryBesideLoneParameterRefused.fss for the set beside m() and tests/ReturnRuleAnyBesideTwoParamsRefused.fss for the set beside m(a, b), each keyed on walk's words and the checker's, where its key reads the new case), else one walk program whose key names walk's words and the checker's (form R; fork X18), red on the base on each path that accepts a set today, which the gate's step 7 compiles. judge-gate.3: a generic object whose own dotted method leaves out a parameter type that it implements, beside a second own method of its name, refused under walk on the base where it is valid; a program first, and where none shows the defect, no test is made up and your report says what the program showed. Echo each failure you expect, and see it.",
"2. **R-1578:** the two-argument member removed from Map, IntMap and PrefixMap, its bodies and every caller respelled, the demos among them; FORTRESS_LIBRARY=one fortress typecheck accepting Map.fss on a copy; one commit.",
"3. **judge-gate.3,** where step 1's program shows it: the stand-in check's own methods typed from the declarations that they implement, by typedFromImplemented, as a trait's are; one commit.",
"4. **R-1577's walk half:** two dotted methods of different lengths read by the Subtype Rule at every object and instance, W3's first form; its three testSystem programs green; one commit.",
"5. **R-1577's compiled half and R-1567:** the overloading check reads a lone parameter whose type holds tuples and () beside a declaration of another length, at that length; one commit.",
"6. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch Map still answering the wrong member, the object's sets still loaded or compiled, and the stand-in check reading a left-out type at Any. Nothing that runs holds them: W3's tests read lengths only over a generic object's instances. The smallest thing is one case each in its family's home.",
"- *The respelled callers and demos (step 2).* They catch a caller left on the removed member, which the suites and the gather's demos run; nothing is put in beside them.",
"- *ant testSpecData beside ant testSystem.* Steps 3 and 4 widen walk's load check, and the specification's examples are the only programs that met run 3's widening of it (judge-gate.1); the smallest thing is that suite on your final tree.",
"- *The stages with the checker's timing (step 6).* They catch a declaration of the one library that step 5 refuses, which the gate's count stage shows, reported and never red, and a slowdown. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): step 5 is in the checker's Scala.",
"",
"**For the skeptic.** The drift check (section 3): after your change two declarations across lengths are read by acrossLengths on walk and by the overloading check's one reading of a lone parameter on the compiled path, and a stand-in's or a trait's own method is typed by typedFromImplemented; a reading of two lengths, or a typing of a left-out parameter, left elsewhere is a finding, found by the search that section 3 asks. A declaration of either library or a team test that the wider reading refuses, beyond Map, goes by fork X31.",
"",
"**Rows.** The gather closes 1578, 1577 and 1567 with your tests; judge-gate.3 files a row only where step 1's program shows it, and closes it with step 3.",
"",
"**Specification.** None to edit: the library part's api listings (Specification/library/apis/, Map.tex, IntMap.tex and PrefixMap.tex among them, which list the two-argument member) are generated from the .fsi files when the specification is built and are not in the tree (the skill's part on the specification), so they follow the api with no text change and no Appendix I entry, and no tracked chapter names member; report any sentence that your change makes false.",
"",
"**For the landing.** F-435 describes walk's load check, its stand-in among it; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; the team's api, its callers, one live line and one commented line of a team test, and the demos respelled, for the curator's sight; edit none.",
"",
"**Files.** Library/Map.fsi and .fss, Library/IntMap.fsi and .fss, Library/PrefixMap.fsi and .fss, Library/Relation.fss, Library/QuickCheck.fss, the team tests' tests/MapTest.fss and tests/WordCountSmall.fss, the demos that call the two-argument member; walk's interpreter/evaluator/values/OverloadedFunction.java (acrossLengths, refuseOverInstances, validOnDeclaredDomains, methodPairValid) and Constructor.java (the object's checks, checkGenericObjectDottedMethods); scala_src/typechecker/OverloadingChecker.scala (atOneParameter); your tests. Not: BuildEnvironments.java, D4's in this run, whose calls of your checks stand; walk's choice at a call; OverloadingChecker.scala's providedBy, D4's.",
"",
"**Reserved points.** A declaration of either library or a team test, beyond Map, that the wider reading refuses on either path (fork X31). A demo that a respelled call stops.",
"",
"**Overlaps by file.** D4 shares scala_src/typechecker/OverloadingChecker.scala, at declarations of its own: D4's providedBy (:779-782), yours atOneParameter (:1118-1151). No declaration is shared.",
].join('\n')

const G3_SECTION = [
"**The mission.** Run 3's rung G2 made name binding, which both paths run, refuse a type with a dotted and a functional method of one name where the members come from two bodies or more, and load such a pair declared in one body (fork X29's narrower reading), so that the team's compiler_tests/Compiled9.c.fss:77-88, pinned valid by XXX9c.test (2009), stayed valid against the specification's letter, \"A trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance\" (Specification/advanced/overloading.tex:51-54); the gather filed the ask for the curator (R-1516). The research of 2026-12-20 settled it under his rule (reviews/run3-questions-2026-12-20.md, section 4.4; its Fable read, reviews/run3-questions-fable-read-2026-12-20.md, section 3), a change from the landed default: the letter. R-1516: checkDottedBesideFunctional (scala_src/disambiguator/ExprDisambiguator.scala:1096-1134) refuses a pair declared in one body, and a field whose accessor has the name of a functional method, by the condition of 3f7d8ea903 (git diff 3f7d8ea903 55114c94f4 -- ProjectFortress/src, reversed, with its comment), keeping the clause that leaves a type below a refused trait unrefused where one supertrait alone provides both; the team's XXX9c.test gains the two errors at Compiled9.c.fss:77:8 and counts 'has 38 errors.', its program and its table unchanged. With it G2's skeptic's F3, settled by the desugarer's and the index's rule (run 3's RECORD.md, G2.skeptic.5), and the row it leaves, R-1589: three places decide which fields declare a getter or a setter, the desugarer's makeGetterSetters (compiler/desugarer/DesugaringVisitor.java:294-328) and the index (scala_src/typechecker/IndexBuilder.scala:360-363, :398-401, :416-419), which give none to a hidden field's getter or a varargs object parameter, and name binding, whose own-field predicate in checkDottedBesideFunctional (ExprDisambiguator.scala:1105-1113) counts a varargs parameter and whose checkAccessorsBesideInherited (:1033-1082) counts every field as a getter; so both paths refuse an object whose hidden field x stands beside an inherited method x(s: String), 'Getter/setter declarations should not be overloaded with method declarations.', though a hidden field has no getter (Specification/basic/traits.tex:763-765). One predicate first, since step 3's letter reads fields by it (P-204).",
"",
"**The decisions this rung builds.** The research's answer to run 3's XXX9c question, (a), the letter; advanced/overloading.tex, \"Principles of Overloading\"; basic/traits.tex, \"hidden\"; P-204, P-180, P-148, and the curator's rule that a consolidation deletes every copy that it replaces. Section 3's forks X3 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first:** R-1516's one-body pair and a field beside a functional method of its name, in tests/DottedAndFunctionalOneNameRefused.fss, its cases the probes explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss and explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss, its key naming name binding's words on both paths; the team's compiler_tests/XXX9c.test counting 'has 38 errors.', red on the base at 36; R-1589's hidden field beside an inherited method, accepted, in the getter rule's family home where one is, red on both paths on the base. Echo each failure you expect, and see it.",
"2. **One predicate for which fields declare a getter or a setter,** in a place that the desugarer, the index and name binding all reach (nodes_util/NodeUtil.java), the rule the desugarer and the index give; the three places call it, each copy deleted; one commit, no test first, a consolidation for the desugarer and the index, whose proof is the suites.",
"3. **R-1589:** checkAccessorsBesideInherited reads a field's accessors by the predicate; one commit.",
"4. **R-1516:** checkDottedBesideFunctional refuses the one-body pair and the field by the letter, its own-field reading the predicate; XXX9c.test's count respelled to 38, the program and its table unchanged; one commit.",
"5. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch a one-body pair still loaded, a field beside a functional method still loaded, and a hidden field still refused. G2's family holds the two-body cases only. The smallest thing is the probes as cases of the family and one case of the hidden field.",
"- *No test first for step 2.* A consolidation: the wrong outcome is a field that a path now gives a getter or a setter otherwise. The suites that the skill asks of a change of name binding, a phase that both paths run, run every such case.",
"- *The stages with the checker's timing (step 5).* They catch a declaration of the one library that the letter refuses, which the gate's count stage shows, reported and never red, and a slowdown. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in name binding and the checker's Scala.",
"",
"**For the skeptic.** The drift check (section 3): after your change which fields declare a getter or a setter is decided by one predicate, and the rule on a dotted and a functional method of one name by name binding alone; a fourth reading of a field's accessors, or a copy of the rule elsewhere, is a finding, found by the search that section 3 asks. A declaration of either library or a team test that the letter refuses, beyond XXX9c's pinned list, goes by fork X31.",
"",
"**Rows.** The gather closes 1516 and 1589 with your tests.",
"",
"**Specification.** None needs a revision (the research, section 4.4): the letter is the specification's; report any sentence that your change makes false.",
"",
"**For the landing.** F-580 and F-563 describe the rule and the getter rule; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; XXX9c.test's pinned count, before and after, a team test's list changed, for the curator's sight; edit none.",
"",
"**Files.** scala_src/disambiguator/ExprDisambiguator.scala (checkDottedBesideFunctional, checkAccessorsBesideInherited); nodes_util/NodeUtil.java (the predicate); compiler/desugarer/DesugaringVisitor.java (makeGetterSetters); scala_src/typechecker/IndexBuilder.scala (its three readings); tests/DottedAndFunctionalOneNameRefused.fss and .test, compiler_tests/XXX9c.test, your R-1589 case. Not: STypesUtil.scala, Z4's and D4's in this run, whose readings of what a type provides wait for item 707's design (fork X34); Compiled9.c.fss, the team's program.",
"",
"**Reserved points.** A declaration of either library or a team test, beyond XXX9c's two errors, that the letter refuses (fork X31). A field to which a path now gives an accessor otherwise after step 2.",
"",
"**Overlaps by file.** None: no other rung of run 4 edits a file of yours.",
].join('\n')

const A3_SECTION = [
"**The mission.** Run 3's rung A2 compared an exported alias with the component's by its text and bound a where clause's alias; its skeptic filed the rest, each settled by the specification (run 3's RECORD.md: A2.worker.1, A2.skeptic.2 to A2.skeptic.4). R-1590: both paths refuse an exported alias of an array type that the component declares the same, 'due to a different declaration of the type alias', type V3 = RR64[3] in an api and its component, since ExportChecker.equalTypes (scala_src/typechecker/ExportChecker.scala:543-578) has no case for an ArrayType or a MatrixType and answers false, its comment calling them removed after type checking, which the export check precedes (settled by source-code.tex:324-325). R-1591: both paths compare an exported alias with the component's as parsed, its names as resolved, not as scanned text, so a component's type P = ZZ32 satisfies an api's type P = (ZZ32), and one text type X = T that names NameA.T in the api and NameB.T in the component is refused (equalTypeAliases, :512-578), where the footnote compares the two \"after ASCII conversion and scanning\" (settled by the footnote and fork X21's reading). R-1592: neither path refuses a type declaration whose name a type declaration of overlapping reach declares, f[\\A\\] beside a trait A, or a where clause's alias A beside a trait A, which also replaces the A that another alias names; the text makes two declarations of one name in one namespace with overlapping reaches a static error unless one shadows the other, and no type declaration shadows (Specification/basic/declarations.tex:427-431, :533), where the disambiguator lets a static parameter (compiler/disambiguator/LocalStaticParamEnv.java) and a where alias (LocalTypeAliasEnv.java, :27-84) hide a type of the enclosing scope. R-1593: the compiled export check ignores an exported trait's or object's header's where clause, so a component's trait Lab[\\T\\] satisfies an api's trait Lab[\\T\\] where { type L = T }, since equalTraitTypeHeaders (ExportChecker.scala:874-899) compares no where clause (the comment at :78), where the text satisfies a declaration only by one with the same header.",
"",
"**The decisions this rung builds.** P-197, the export rule as basic/components/source-code.tex, \"Export Statements\", and its footnote word it, basic/declarations.tex, \"Reach and Scope of Declarations\", P-180, P-148. Section 3's forks X3, X21 and X31, and its drift check.",
"",
"**What you build, in order.**",
"1. **The tests first,** in the alias family's homes (tests/ExportTypeAlias*, tests/TypeAlias*; one_library_tests/ExportTypeAliasSame): R-1590's array alias accepted; R-1591's two pairs, the parenthesis refused and the one text accepted; R-1592's two declarations refused, in a refusal program of the reach where one is; R-1593's header refused. Each red on the base, on each path that the case runs; echo the failure you expect, and see it.",
"2. **R-1590:** equalTypes compares an array type and a matrix type by their element types and sizes; one commit.",
"3. **R-1591:** the export check compares an exported alias with the component's by its scanned text, the tokens of each declaration's source after ASCII conversion, the characters within whitespace free; one commit.",
"4. **R-1592:** the disambiguator refuses a type declaration whose name a type declaration of overlapping reach declares, as the text makes it a static error; one commit.",
"5. **R-1593:** equalTraitTypeHeaders compares the two headers' where clauses, by the same comparison as the rest of the header; one commit.",
"6. **The stages** once on your final tree, with the checker's timing (P-148; compiler.md, \"The checker's time\", its steps 1 to 6).",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The tests first (step 1).* They catch an array alias still refused, an alias compared as parsed, a name declared twice in one reach still accepted, and a header's where clause still ignored. A2's tests hold the text comparison of a plain alias only. The smallest thing is one case each in the family's homes.",
"- *The stages with the checker's timing (step 6).* They catch a declaration of the one library, whose api declares its number types' double-struck aliases (P-197), that the new comparisons or the refusal of a name in its reach refuse, which the gate's count stage shows, reported and never red, and a slowdown. The smallest thing is one count stage with its timing on the base and on your change, and one distance stage.",
"",
"**The stages.** Both, once, with the checker's timing (compiler.md, \"The checker's time\"): your change is in the checker's Scala and in the front end that both paths run.",
"",
"**For the skeptic.** The drift check (section 3): an exported alias is compared by one comparison, of the scanned text, and a type declaration's name in its reach is decided by the disambiguator; a second comparison of two aliases, or a scope that hides a type declaration elsewhere, is a finding, found by the search that section 3 asks. A declaration of either library or a team test that a new refusal reaches goes by fork X31.",
"",
"**Rows.** The gather closes 1590, 1591, 1592 and 1593 with your tests.",
"",
"**Specification.** The footnote and the reach's rule are the text that you build; report any sentence that your change makes false.",
"",
"**For the landing.** F-549 and F-550 describe the aliases and the export check as built; quote in record.md each sentence of FACTS and of the skill that your change makes false, with the words that make it true; edit none.",
"",
"**Files.** scala_src/typechecker/ExportChecker.scala (equalTypes, equalTypeAliases, equalTraitTypeHeaders); the disambiguator's type scopes, compiler/disambiguator/LocalStaticParamEnv.java, LocalTypeAliasEnv.java and TypeDisambiguator.java; your tests. Not: ExprDisambiguator.scala, G3's in this run; TypeWellFormedChecker.scala, unless the text comparison reaches it, which your report then names.",
"",
"**Reserved points.** A declaration of either library or a team test that the text comparison, the header's where clause or the reach's refusal refuses (fork X31).",
"",
"**Overlaps by file.** None: no other rung of run 4 edits a file of yours.",
].join('\n')

const J_SECTION = [
"**The mission.** R-1069 turned a gate red a second time at run 3's first gate with no defect of the batch (run 3's review, section 6; compile-ladder/climb-batch-42c/JUDGE-gate.md, section 2). ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic (compiler/runtimeValues/ArrayStoreJUTest.java:192-226) forks four tasks from the primordial task of a pool of exactly four threads (FortressTaskRunnerGroup(TASKS), a plain ForkJoinPool, runtimeSystem/FortressTaskRunnerGroup.java:31-34), has each wait at a CyclicBarrier(4) with a 60-second limit, and joins the four in order from the primordial task. The barrier passes only if all four run at once on four threads while the primordial task holds one of them, blocked in its join; a fork/join pool promises no such schedule, and the row's own untried cause names the one that times out: the primordial task joins a stolen task while a fourth stays queued, leaving three at the barrier (R-1069's notes). What the case means to show, four tasks adding into one array element and one cell inside atomic blocks with no lost write, is a real property of the run time, which the other seven cases and the 72 four-thread atomic runs also hold. The test is written wrong; a failing test is never written off as a flake, and the remedy is its repair (run 3's review, process finding 6).",
"",
"**The decisions this rung builds.** P-102 (the suite's verdict is the check), P-180, and the review's reading of the schedule (its section 6). Section 3's fork X3, and its drift check.",
"",
"**What you build, in order.**",
"1. **The schedule first:** a probe, under your worktree's tmp/, that forces the schedule the row names, the primordial task joining a stolen task while the fourth stays queued, and shows the test's barrier time out under it deterministically, at a limit short enough for the probe; its command and lines in your report. Echo the failure you expect, and see it.",
"2. **The test repaired,** so that the four tasks meet whatever schedule the pool chooses, by one of the review's three ways, the one that keeps the case's meaning plainest: the barrier's wait through ForkJoinPool.managedBlock, a pool of five threads for the four tasks, or the forking task running the fourth itself; the probe's forced schedule then passes, and the case still asserts no lost write; one commit.",
"",
"**The checks, and why each.** Each check that this section asks answers three questions: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does.",
"- *The probe first (step 1).* It catches a repair that does not remove the cause, which a passing run cannot show, since the test passes alone in 0.08 seconds and timed out at two gates only. Nothing that runs forces the schedule. The smallest thing is the one probe, run on the test before and after.",
"- *No stages.* You edit a JUnit test of the run time, which neither stage reads (STAGE_BLIND). Nothing is put in.",
"",
"**The stages.** None: your edit is in a JUnit test, which neither stage reads (STAGE_BLIND: compiler/runtimeValues/ArrayStoreJUTest.java).",
"",
"**For the skeptic.** The drift check (section 3) finds no decision site in a test; it checks that the repaired case still asserts the element's and the cell's sums with no lost write, and that the probe's forced schedule passes on your tree.",
"",
"**Rows.** The gather closes 1069 with the repaired test and the probe's lines; its claim names the schedule, the review's finding 7.",
"",
"**Specification.** None changes.",
"",
"**For the landing.** R-1069's claim rewritten to the schedule, in record.md for the gather; edit none.",
"",
"**Files.** compiler/runtimeValues/ArrayStoreJUTest.java alone. Not: the run time's pool or its barrier, which are right.",
"",
"**Reserved points.** A forced schedule under which the repaired test still waits past its limit.",
"",
"**Overlaps by file.** None: no other rung of run 4 edits a file of yours.",
].join('\n')

const V_ENTRY = { id: 'V', slug: 'rung-library-comparison-test-both-paths', path: '/home/user/fortress-library-comparison-test-both-paths', branch: 'wip/rung-library-comparison-test-both-paths', expectedMinutes: 180, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The team's ComparisonTest1 run on both paths, the debug rendering's article before a capital vowel fixed, the comparisons' expression and the lazy meet declared in the one library and the four asserts respelled once; with the prelude's character categories' names and String's backto, before and lastIndexOf carried (R-1600, R-1559, R-1561; review-queue items 708, 668 and 669)",
    blurb: "review-queue item 708, settled by research on 2026-12-20: the four asserts of the team's ComparisonTest1 that read asDebugString respelled once to the one library's article text, and the test run on both paths. Three rows first, each test first: the article before a type name that opens with a capital vowel, a EqualTo for an EqualTo (R-1600); the one library's Comparison with no asExprString, where the test stops at its line 28 (R-1559); and the lazy meet missing from the api's Comparison, so that the compiled checker refuses it (R-1561). With them the prelude harvest's carries, items 668 and 669: the 57 names of the character categories and directionalities beside Char, and String's backto, before and lastIndexOf with indexOf answering the first index. The stages once, with no checker timing.",
    section: V_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path.",
      "Each declaration as made, by file and member, the harvest's carried designs among them, the four isolate directionalities named as the revival's addition and indexOf's first index as a step beyond item 669's carry.",
      "The team's four lines, each before and after, a team test changed beyond P-38's list.",
      "The count's and the distance's tables after your change.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1600", "ledger:1559", "ledger:1561", "ledger:363",
      "doc:explorations/reviews/items-707-708-2026-12-20.md#3.4 Recommendation (the default): (a), respell the four asserts",
      "doc:explorations/reviews/items-research-fable-read-2026-12-20.md#2.2 Item 708", "P-91", "P-189", "F-567",
      "code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    getter asDebugString(): String  = do",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#8.5 Cost",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#9.3 The specification and the one library",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The article before a type name that opens with a capital vowel, which closes.",
      "The one library's Comparison with no asExprString, where the team's test stops, which closes.",
      "The lazy meet missing from the api's Comparison, which closes.",
      "The prelude's own debug rendering, which stays until the prelude goes.",
      "Item 708 settled: the four asserts respelled once and the test run, and why.",
      "The read's addition: the article fixed first, so that one assert is respelled once.",
      "The article form, the debug rendering on both paths.",
      "The comparisons' meet named SQCAP, and the team's ComparisonTest1 on the one library.",
      "The team's ComparisonTest1 on the one library: linked and unrun, and why.",
      "The article, which R-1600 fixes.",
      "The character categories carried: 57 names beside Char and their tests.",
      "String's three methods and indexOf's first index, against the one library's today.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1600", "ledger:1559", "ledger:1561",
      "doc:explorations/reviews/items-707-708-2026-12-20.md#3.4 Recommendation (the default): (a), respell the four asserts",
      "doc:explorations/reviews/items-research-fable-read-2026-12-20.md#2.2 Item 708",
      "code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    getter asDebugString(): String  = do",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#9.3 The specification and the one library",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const I2_ENTRY = { id: 'I2', slug: 'rung-library-small-integers-rr64-ranges', path: '/home/user/fortress-library-small-integers-rr64-ranges', branch: 'wip/rung-library-small-integers-rr64-ranges', expectedMinutes: 300, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The integer and float types' library, its second rung: the 8- and 16-bit types' coercions into RR64, the prelude's checked shift, averages and constants and the floats' MINNUMMAX and MINMAXNUM carried at every width, the four types' vectors, and the integer chapters' sentences (R-1565; review-queue items 21, 281, 663, 664, 665 and 666; P-74, P-196, P-202)",
    blurb: "the number types' library, its second rung, from the research of 2026-12-20. Items 21 and 281: P-75 withdrawn and P-74 read anew, so ZZ8, ZZ16, NN8 and NN16 coerce into RR64 and none into RR32, with = both ways (R-1565). The prelude harvest's carries, items 663, 664, 665 and 666: the checked shift <<< at the nine integer types, floorAverage and ceilingAverage in Integral, the sixteen constants ZZ32_MIN to NN64_MAX, and MINNUMMAX and MINMAXNUM on RR64 and RR32. Rung I's settled fixes: the four types' rows in array1, array2 and the norm, and the integer chapters' sentences. Tests first; the stages once with the checker's timing.",
    section: I2_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path; AverageTest's run on the one library.",
      "Each declaration as made, by file and member, the helpers that <<< binds among them, and the rows in the array factories and the norm.",
      "Each sentence of the specification as revised, before and after, with its Appendix I entry, and any other that your change makes false.",
      "The count's and the distance's tables after your change; each ambiguity that the four coercions make, by place.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "ledger:1565", "P-74", "P-196", "P-202", "P-165", "doc:explorations/reviews/items-21-281-2026-12-20.md#6. The change in full",
      "doc:explorations/reviews/items-research-fable-read-2026-12-20.md#3.3 The four small types into RR64 only",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#3.7 What carrying costs",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#12. The pieces for batch 42",
      "doc:Specification/basic/conversions-coercions.tex#Principles of Coercion",
      "doc:Specification/appendices/changes.tex#Integers in floating-point expressions",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The four types' coercions into RR64, missing, which closes.",
      "Exact conversions implicit; into a float, a coercion into RR64 where it leaves one narrowest type, the four types among them.",
      "The four types built as NN32 is, the table later.",
      "Each conversion at every width of the integer family, or at none.",
      "Each type's = with each type it coerces into, and the norm at each number type.",
      "The change line by line: the library, the specification and the tests.",
      "Why RR64 only, of the ways that keep the promotion.",
      "The checked shift carried: its declarations, helpers, text and tests, and the team tests that wait.",
      "The harvest's integer piece and its files.",
      "The automatic conversions into RR64, which the four join.",
      "The Appendix I entry whose change and rationale you revise.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1565", "P-74", "P-165", "doc:explorations/reviews/items-21-281-2026-12-20.md#6. The change in full",
      "doc:explorations/reviews/harvest-items-2026-12-20.md#3.7 What carrying costs",
      "doc:Specification/basic/conversions-coercions.tex#Principles of Coercion",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const N_ENTRY = { id: 'N', slug: 'rung-numerals-ranges-one-table', path: '/home/user/fortress-numerals-ranges-one-table', branch: 'wip/rung-numerals-ranges-one-table', expectedMinutes: 150, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The numerals' three range tables made one, in the run time's Naming, which walk, the checker and the desugarer read (run 2's Z2's settled fix)",
    blurb: "run 2's Z2's settled fix, which waited for rung I to give each new integer type its row: a numeral's range at each of the nine integer types is written three times, walk's constants in Numerals, the checker's CoercionOracle.integerRanges and the desugarer's CoercionDesugarer.ranges. One table in the run time's Naming, beside sizeOutOfKind, which the three read; their copies deleted. A consolidation: no test first, its proof the gated tests at the bounds and the suites; the stages once with the checker's timing.",
    section: N_SECTION,
    pointsToReport: [
      "The table as made: its name, signature and file; each reader before and after; each copy deleted, and the lines added and removed.",
      "The suites that the skill asks of a change of walk, the checker and the desugarer, their verdict lines.",
      "The count's and the distance's tables after your change; the checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "P-204", "F-140", "F-571", "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala#  private val integerRanges",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java#    private static final BigInteger ZZ8_MIN",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala#  private val ranges = Map(",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "A decision made in several places made one before new design lands on it.",
      "A size's range decided by Naming.sizeOutOfKind, beside which the table goes.",
      "The four types' ranges as rung I wrote them into each table.",
      "The checker's copy of the integer types' ranges, one of three.",
      "Walk's copy of the ranges, one of three.",
      "The desugarer's copy of the ranges, one of three.",
      "The one fit of a size to its kind, beside which the ranges' one table goes.",
      "No test first for a consolidation, which deletes every copy that it replaces.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "P-204", "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala#  private val integerRanges",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java#    private static final BigInteger ZZ8_MIN",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala#  private val ranges = Map(",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const Z4_ENTRY = { id: 'Z4', slug: 'rung-sizes-coercion-written-loader', path: '/home/user/fortress-sizes-coercion-written-loader', branch: 'wip/rung-sizes-coercion-written-loader', expectedMinutes: 240, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Sizes, their fourth rung: an object's size condition inside its own coercions, a constructor call and a reference that write their static arguments, the loader's power at a negative exponent, and one display of a size (R-1584, R-1585, R-1586, R-1595; Z3's settled fix)",
    blurb: "the sizes' leftovers that run 3's Z3 filed, each a place where a path decides a size condition apart from the others. The checker does not hold an object's condition inside its own coercions as inside its methods (R-1584), decides it at an inferred constructor call and not at a written one (R-1585), and not at a written reference passed as a value (R-1586); the class loader crashes at a power of a negative exponent read as a value (R-1595); and ErrorMsgMaker displays a size by its own spelling beside the shared one. Tests first; the display a consolidation; the stages once with the checker's timing.",
    section: Z4_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on its path.",
      "Each change as made, by file and member; the display's copy deleted.",
      "The count's and the distance's tables after your change, against the last landed gate's; each new refusal in the one library, by place.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each declaration of either library or team test that a new refusal reaches, and what fork X31 did with it.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of FACTS, of the skill and of the specification that your change makes false, with the words that make it true.",
    ],
    briefing: [
      "ledger:1584", "ledger:1585", "ledger:1586", "ledger:1595", "F-547", "F-140",
      "doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def clearStaticParams(typ: Type, sparams: List[StaticParam], keepConditions: Boolean = false): Type = {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/staticenv/STypeEnv.scala#              // Generic arrow type for constructor.",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java#    public void visitMethodInsn(int opcode, String owner, String name,",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java#    public static String showSizeOp(String op, String left, boolean leftIsOp, String right, boolean rightIsOp) {",
      "code:ProjectFortress/src/com/sun/fortress/nodes_util/ErrorMsgMaker.java#    public String forIntBinaryOp(IntBinaryOp node) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "An object's condition inside its own coercions, which closes.",
      "A constructor call whose static arguments are written, which closes.",
      "A reference whose static arguments are written, passed as a value, which closes.",
      "The loader's crash at a power of a negative exponent read as a value, which closes.",
      "The size conditions as built, and where each path decides them.",
      "A size's range, decided by Naming.sizeOutOfKind.",
      "Step 1, within which you build, and its default for an open condition.",
      "A written call's conditions kept, which a reference does not decide.",
      "The constructor's arrow, which carries the object's where clause.",
      "The loader's stamp of a size read as a value.",
      "The one display of a size, which ErrorMsgMaker calls.",
      "ErrorMsgMaker's own display of a size, which goes.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1584", "ledger:1585", "ledger:1586", "ledger:1595", "F-547",
      "doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def clearStaticParams(typ: Type, sparams: List[StaticParam], keepConditions: Boolean = false): Type = {",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java#    public void visitMethodInsn(int opcode, String owner, String name,",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const K3_ENTRY = { id: 'K3', slug: 'rung-compiled-template-rule-cell-names', path: '/home/user/fortress-compiled-template-rule-cell-names', branch: 'wip/rung-compiled-template-rule-cell-names', expectedMinutes: 240, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "One template-parameter rule, K4's settled cell sites and a top-level variable's field written at FIELD, each decided once and proved byte for byte (the rung table's K3; K4's and K2's settled fixes)",
    blurb: "the rung table's K3, a consolidation before the representation program: the lines that give a generated class its static parameters and translation data, written three times, in function expressions, local functions and tasks, made one. With it run 3's settled fixes on the code generator's line: BaseTask's and the cell's class names read from the naming table, whether a transaction runs decided once, the cast after a cell's read once where a program shows the two agree, a dead printString deleted, and a top-level variable's field written at FIELD. No test first; K1's byte oracle with the atomic programs' jars; the stages once, no checker timing.",
    section: K3_SECTION,
    pointsToReport: [
      "The function as made: its name, signature and file; each of the three sites before and after; each copy deleted, and the lines added and removed.",
      "Each name read from the table, each answer made one, by file and member, before and after.",
      "The cast's program, its run on the base and on your tree, and the step taken or stopped.",
      "The byte oracle's lines, base build against your tree: jars and entries compared, the differing count, each side cold, the atomic programs' jars, and the negative control.",
      "The count's and the distance's tables after your change.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, and why it stays (P-180; fork X3).",
      "The files you edited, and each sentence of FACTS and of the skill that your change makes false, with the words that make it true.",
    ],
    briefing: [
      "doc:explorations/representation-design/00-rungs.md#The table@K3, one template-parameter rule",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.11 Cells and generated classes' template parameters", "F-570", "F-575",
      "F-561",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    public String delegate(Expr x, String result, String init, List<VarCodeGen> freeVars, BASet<VarType> fvts) {",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java#    static void castCellValue(MethodVisitor mv, Type fortressType, APIName ifNone) {",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java#    public static boolean inATransaction() {",
      "doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/SKEPTIC.md#The drift check",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The rung table's K3: the one function and its proof.",
      "The three copies, and the cells beside them.",
      "The byte oracle across two builds, its rule of work and its limits, the atomic programs among them.",
      "K4's one cell emitter, as built.",
      "A position takes a role, the field written at FIELD.",
      "One of the three sites of the template-parameter lines.",
      "One of the two casts after a cell's read.",
      "One of the four answers to whether a transaction runs.",
      "K4's skeptic's places, from which the settled fixes come.",
      "No test first for a consolidation, which deletes every copy that it replaces.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "doc:explorations/representation-design/00-rungs.md#The table@K3, one template-parameter rule",
      "doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.11 Cells and generated classes' template parameters", "F-570",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    public String delegate(Expr x, String result, String init, List<VarCodeGen> freeVars, BASet<VarType> fvts) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The rulings on tests written first, and the principles held for his review",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const C6_ENTRY = { id: 'C6', slug: 'rung-compiled-generic-call-reaches-plain', path: '/home/user/fortress-compiled-generic-call-reaches-plain', branch: 'wip/rung-compiled-generic-call-reaches-plain', expectedMinutes: 300, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The dispatch suite's C6: a compiled call whose chosen declaration is generic reaches a more specific plain declaration of any owner, as walk does, the caller's set with a generic member written as a template and its identity read in one place (R-1492, R-1306; the C6 mechanism probe, way A'; fork X37)",
    blurb: "the dispatch suite's C6, settled by its mechanism probe of 2026-12-20 with no question for the curator: at a compiled call whose chosen declaration takes inferred static arguments the checker keeps the generic alone, so the call runs neither the caller's own (R-1492) nor a third component's (R-1306) more specific plain declaration, where walk does, as the specification, P-181 and P-46 say. Way A' (fork X37): the probe's patch, the checker's static-arguments guard dropped, a typed reference standing at its second check, the set's name and type in one helper of the overload rewrite; then the template's identity read in one place, the code generator's two reference sites one function asking the caller's set. Tests first in the suite's family homes, R-1306's expected failure promoted; R-537's program run; the byte oracle with zero classes differing; the checker's timing.",
    section: C6_SECTION,
    pointsToReport: [
      "Each test, failing compiled on the base with its expected failure echoed, and passing after, on each library; walk's output beside each.",
      "Each site of the probe's two tables (its section 4) as your change leaves it, by file and declaration, each copy deleted.",
      "The byte oracle's TOTAL line and its negative control on your final tree.",
      "Each compiled call of either library, a team test or a demo that now gets a caller's template, and what it runs against walk.",
      "R-537's program's output after your change, and its key.",
      "The checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "ledger:1492", "ledger:1306", "ledger:537", "P-181", "P-46", "P-204", "F-444",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#3.3 What the guard keeps out: the obstacles, one change at a time",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#4. Where the decision is made, and in how many places (P-204)",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#6. Every way to fix it",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#8. The tests that observe the goal first",
      "doc:Specification/basic/overloading.tex#Overloading Resolution",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def rewriteApplicand(fn: Expr,",
      "code:ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java#    public Node forFnRefOnly(FnRef that, ExprInfo info,",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    public void forFnRef(FnRef x) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The caller's own more specific plain declaration never reached at a generic call, which closes.",
      "A third component's more specific plain declaration never reached at a generic call, which closes.",
      "A set of two generic members, whose first failure the one reading reaches; it stays open.",
      "A compiled call dispatches over every visible declaration that its arguments reach, as walk does.",
      "The declaration that runs is chosen on declared parameter types; a generic one applies where an instance takes the arguments.",
      "The places that decide a set with a generic member made one before the change adds to them.",
      "The compiled reach at a generic call, whose limit the probe found narrower than the base.",
      "The four obstacles and the second check, one change at a time.",
      "The four sites that choose the set and the five that name and type it.",
      "Way A and way A', and the ways not taken.",
      "The tests first and their homes.",
      "The declarations applicable at run time, a generic one by some instance.",
      "The guard whose static-arguments clause goes.",
      "The rewrite's first copy of a set's name and type.",
      "The first of the two readings of a template that a reference names.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1492", "ledger:1306", "P-181", "P-204", "F-444",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#3.3 What the guard keeps out: the obstacles, one change at a time",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#4. Where the decision is made, and in how many places (P-204)",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#6. Every way to fix it",
      "doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#8. The tests that observe the goal first",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def rewriteApplicand(fn: Expr,",
      "code:ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java#    public Node forFnRefOnly(FnRef that, ExprInfo info,",
      "code:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java#    public void forFnRef(FnRef x) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const D4_ENTRY = { id: 'D4', slug: 'rung-operator-parameters-second', path: '/home/user/fortress-operator-parameters-second', branch: 'wip/rung-operator-parameters-second', expectedMinutes: 300, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Operator parameters, their second rung: walk holding an opr-parameter method to its unit's operators where no instance fixes one, an api's opr-parameterised trait imported on both paths, and the specification's text of the rule's reach (R-1596, R-1597, R-1598, R-1599; review-queue item 698)",
    blurb: "review-queue item 698, settled by research on 2026-12-20: the rule for an opr-parameter method read at each instance at the operator that it passes, as run 3's D3 landed it on the checker, and over the type's parameters where no instance fixes one. Walk holds no such method of a type that its unit instantiates nowhere (R-1596); an api's opr-parameterised trait imported stops walk at the first call (R-1597), crashes the checker in gatherMethods, D3's regression (R-1598), and is refused beside the importer's own operator (R-1599). Tests first; then the text in the revision form; the stages once with the checker's timing.",
    section: D4_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path.",
      "Each change as made, by file and member, and its words; walk's new check and the pair rules that it calls.",
      "The text, before and after, with its Appendix I entry.",
      "ant testSpecData's and ant testSystem's verdict lines on your final tree.",
      "The count's and the distance's tables after your change; the checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each declaration of either library or team test that walk's widened check refuses, and what fork X31 did with it.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "ledger:1596", "ledger:1597", "ledger:1598", "ledger:1599",
      "doc:explorations/reviews/run3-questions-2026-12-20.md#2.4 Recommendation (the default): (b)",
      "doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#1. Question (a)", "F-573",
      "doc:Specification/basic/trait-parameters.tex#Operator Parameters", "doc:Specification/basic/overloading.tex#Principles of Overloading",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def gatherMethods(tt: TraitType, analyzer: TypeAnalyzer, includeSelf: Boolean):",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala#    private def providedBy(ti: TraitIndex): List[(JavaFunctional, StaticTypeReplacer, TraitType)] = {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Operators.scala#  def checkOperators(node: Node): Node = node match {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java#    public Boolean for_RewriteFnOverloadDecl(_RewriteFnOverloadDecl x) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java#    public static void checkGenericFunctionalMethodMeets(FTypeGeneric g, HasAt at) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "Walk's method of a type instantiated nowhere, unheld, which closes.",
      "Walk's importer of an opr-parameterised api, stopped at its first call, which closes.",
      "The checker's crash in gatherMethods at an imported trait, D3's regression, which closes.",
      "A valid importer with its own operator, refused, which closes.",
      "Item 698 settled: the rule read at each instance, D3's reading, and the work it leaves.",
      "The read's check of the reading, and its correction of the worked example's words.",
      "The checker's reading as D3 built it.",
      "The rule and its restrictions, whose text you revise.",
      "The rule's reach and the team's note that it will be relaxed.",
      "Where the checker crashes at an imported trait.",
      "D3's reading of a type's methods, which calls it.",
      "Where Operator not found is raised.",
      "Where walk's importer stops.",
      "Walk's check of a generic type's methods, beside which your check goes.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1596", "ledger:1597", "ledger:1598", "ledger:1599",
      "doc:explorations/reviews/run3-questions-2026-12-20.md#2.4 Recommendation (the default): (b)",
      "doc:Specification/basic/trait-parameters.tex#Operator Parameters",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala#  def gatherMethods(tt: TraitType, analyzer: TypeAnalyzer, includeSelf: Boolean):",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const W4_ENTRY = { id: 'W4', slug: 'rung-walk-map-member-two-lengths', path: '/home/user/fortress-walk-map-member-two-lengths', branch: 'wip/rung-walk-map-member-two-lengths', expectedMinutes: 300, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "The library's Map and its two members, then two dotted methods of different lengths read by the Subtype Rule on both paths, with the stand-in check's methods typed from the declarations they implement (R-1578, R-1577, R-1567; run 3's Map question; judge-gate.3)",
    blurb: "run 3's Map question, settled by research on 2026-12-20: the library's trait Map declares member of one key beside member of a key and a default, which the rules refuse over every instance; the two-argument member goes from Map, IntMap and PrefixMap, its callers and the demos respelled to getDefault (R-1578). Then two dotted methods of different lengths read by the Subtype Rule at every object and instance under walk (R-1577) and in the compiled checker (R-1577's compiled half, R-1567), and walk's stand-in check of a generic object typed from the declarations that its methods implement (judge-gate.3), a program first. Tests first; the stages once with the checker's timing.",
    section: W4_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path; judge-gate.3's program and what it showed.",
      "The removed member, each caller and demo respelled, by file and line; typecheck of Map.fss on the one library.",
      "Each widening of the reading as made, by file and member, and its words.",
      "ant testSpecData's and ant testSystem's verdict lines on your final tree, the three programs that stopped at Map among them.",
      "The count's and the distance's tables after your change; the checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each declaration of either library or team test, beyond Map, that the wider reading refuses, and what fork X31 did with it.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "ledger:1578", "ledger:1577", "ledger:1567",
      "doc:explorations/reviews/run3-questions-2026-12-20.md#3.4 Recommendation (the default): (a), repair Map and land the wider reading",
      "doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#2. Question (b)", "F-435", "P-79",
      "doc:Specification/advanced/overloading.tex#Subtype Rule", "doc:Specification/basic/overloading.tex#Applicability to Dotted Method Calls",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java#    public static void checkGenericObjectDottedMethods(FTypeObject t) {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala#    private def atOneParameter(first: (ArrowType,Option[Int],Option[JavaFunctional]),",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "Map's two members, refused over every instance, which closes.",
      "Two dotted methods of different lengths unread under walk, which closes on both paths.",
      "The compiled checker grouping a lone Any parameter with no other length, which closes.",
      "The Map question settled: the library first, then the wider reading.",
      "The read's check, and the point it left open on IntMap and PrefixMap.",
      "Walk's load check as built, its stand-in and its limit at a left-out parameter type among it.",
      "Every team demo kept running, so the demos that call the removed member are respelled.",
      "The rule that reads two declarations across lengths.",
      "A dotted call's argument read as one tuple.",
      "Walk's reading of two declarations across lengths.",
      "The stand-in check, which reads a left-out parameter type at Any.",
      "The checker's reading of a lone parameter, R-1567's site.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1578", "ledger:1577", "ledger:1567",
      "doc:explorations/reviews/run3-questions-2026-12-20.md#3.4 Recommendation (the default): (a), repair Map and land the wider reading", "F-435",
      "doc:Specification/advanced/overloading.tex#Subtype Rule",
      "code:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala#    private def atOneParameter(first: (ArrowType,Option[Int],Option[JavaFunctional]),",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const G3_ENTRY = { id: 'G3', slug: 'rung-names-one-body-accessors', path: '/home/user/fortress-names-one-body-accessors', branch: 'wip/rung-names-one-body-accessors', expectedMinutes: 200, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Names, their third rung: a dotted and a functional method of one name refused in one body too, by the letter, and one predicate for which fields declare a getter or a setter, so that a hidden field declares none (R-1516, R-1589; run 3's XXX9c question; G2's settled fix)",
    blurb: "run 3's XXX9c question, settled by research on 2026-12-20: the specification's letter, a dotted and a functional method of one name refused directly or by inheritance, so name binding refuses a pair declared in one body and a field beside a functional method of its name too, and the team's XXX9c gains two errors (R-1516). With it G2's skeptic's F3: three places decide which fields declare a getter or a setter, and name binding counts a hidden field as a getter, refusing it beside an inherited method (R-1589); one predicate first. Tests first; the stages once with the checker's timing.",
    section: G3_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path.",
      "The predicate as made: its name, signature and file; each reader before and after; each copy deleted.",
      "Each refusal as made, by file and member, and its words; XXX9c's pinned count, before and after.",
      "The suites that the skill's rule asks of a change of name binding, a phase that both paths run, their verdict lines.",
      "The count's and the distance's tables after your change; the checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each declaration of either library or team test that the letter refuses, beyond XXX9c, and what fork X31 did with it.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
    ],
    briefing: [
      "ledger:1516", "ledger:1589", "doc:explorations/reviews/run3-questions-2026-12-20.md#4.4 Recommendation (the default): (a), the letter",
      "doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#3. Question (c)",
      "doc:Specification/advanced/overloading.tex#Principles of Overloading", "doc:Specification/basic/traits.tex#hidden", "F-580",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def checkDottedBesideFunctional(params: Option[List[Param]], decls: List[Decl],",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def checkAccessorsBesideInherited(params: Option[List[Param]], decls: List[Decl],",
      "code:ProjectFortress/src/com/sun/fortress/compiler/desugarer/DesugaringVisitor.java#    private LinkedList<Decl> makeGetterSetters(final Id owner,",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "A dotted and a functional method of one name in one body, loaded, which closes.",
      "A hidden field refused beside an inherited method, which closes.",
      "The XXX9c question settled: the letter, the condition to restore and the test.",
      "The read's check of the letter against the team's XXX9c.",
      "One name for a dotted and a functional method, directly or by inheritance.",
      "A hidden field has no implicit getter.",
      "The refusal as run 3 built it, by name binding on both paths.",
      "The refusal that the letter widens, with its own reading of fields.",
      "The getter rule, which counts every field as a getter.",
      "The desugarer's rule for which fields declare accessors.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1516", "ledger:1589", "doc:explorations/reviews/run3-questions-2026-12-20.md#4.4 Recommendation (the default): (a), the letter",
      "doc:Specification/advanced/overloading.tex#Principles of Overloading",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def checkDottedBesideFunctional(params: Option[List[Param]], decls: List[Decl],",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala#  private def checkAccessorsBesideInherited(params: Option[List[Param]], decls: List[Decl],",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const A3_ENTRY = { id: 'A3', slug: 'rung-front-alias-export-third', path: '/home/user/fortress-front-alias-export-third', branch: 'wip/rung-front-alias-export-third', expectedMinutes: 200, phase: '6',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "Type aliases and exports, their third rung: an array alias compared, an alias compared by its scanned text, a type declaration's name in an overlapping reach refused, and an exported header's where clause compared (R-1590, R-1591, R-1592, R-1593; run 3's A2)",
    blurb: "what run 3's A2 left, each settled by the specification. Both paths refuse an exported alias of an array type declared the same (R-1590), compare an exported alias as parsed with its names resolved, not as scanned text (R-1591), and refuse no type declaration whose name a type declaration of overlapping reach declares (R-1592); the compiled export check ignores an exported header's where clause (R-1593). Tests first; the stages once with the checker's timing.",
    section: A3_SECTION,
    pointsToReport: [
      "Each test, failing on the base with its expected failure echoed, and passing after, on each path.",
      "Each change as made, by file and member, and its words.",
      "The count's and the distance's tables after your change; the checker's timing: each run's seconds, the diff of the base and change tables, the comparison of their run.txt files, and the second pass.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "Each declaration of either library or team test that a new refusal reaches, and what fork X31 did with it.",
      "Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).",
      "Each sentence of the specification that your change makes false, before and after.",
    ],
    briefing: [
      "ledger:1590", "ledger:1591", "ledger:1592", "ledger:1593", "P-197", "doc:Specification/basic/components/source-code.tex#Export Statements",
      "doc:Specification/basic/declarations.tex#Reach and Scope of Declarations", "F-550",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala#  private def equalTypeAliases(inAPI: TypeAlias, inComp: TypeAlias): Boolean =",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala#  private def equalTraitTypeHeaders(inAPI:  TraitTypeHeader,",
      "code:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/LocalTypeAliasEnv.java#public class LocalTypeAliasEnv extends DelegatingTypeNameEnv {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "An exported alias of an array type refused, which closes.",
      "An exported alias compared as parsed, not as scanned text, which closes.",
      "A type declaration in the reach of another of its name, accepted, which closes.",
      "An exported header's where clause ignored, which closes.",
      "Aliases as the Working Draft defines them.",
      "A declaration satisfied only by the same one, its footnote on the scanned text.",
      "Two declarations of one name in one reach, a static error unless one shadows the other.",
      "The export check of an alias as built.",
      "The export check's comparison of two aliases.",
      "The comparison of two headers, which reads no where clause.",
      "A where clause's alias scope, which hides a type of the enclosing scope.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1590", "ledger:1591", "ledger:1592", "ledger:1593", "P-197", "doc:Specification/basic/components/source-code.tex#Export Statements",
      "code:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala#  private def equalTypeAliases(inAPI: TypeAlias, inComp: TypeAlias): Boolean =",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const J_ENTRY = { id: 'J', slug: 'rung-tests-array-store-barrier', path: '/home/user/fortress-tests-array-store-barrier', branch: 'wip/rung-tests-array-store-barrier', expectedMinutes: 120, phase: '4',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: "R-1069's barrier test written so that the pool's schedule cannot time it out, the schedule shown first (R-1069; run 3's review, its list for run 4, item 8)",
    blurb: "R-1069 turned run 3's first gate red with no defect of the batch: ArrayStoreJUTest's case forks four tasks from the primordial task of a pool of exactly four threads and waits for all four at a CyclicBarrier, a schedule that the fork/join pool need not give, so the test is written wrong, not the run time. A probe first that forces the schedule the row names and shows the barrier time out; then the test repaired by one of the review's three ways, the case still asserting no lost write. No stages.",
    section: J_SECTION,
    pointsToReport: [
      "The probe: its command, the forced schedule, and the barrier timing out before the repair and passing after.",
      "The repair as made, and why that way of the three.",
      "The case's assertions, before and after.",
      "The drift check's places (section 3, \"The drift check, for every skeptic\").",
      "The files you edited, for STAGE_BLIND.",
    ],
    briefing: [
      "ledger:1069", "doc:explorations/reviews/batch-42c-review.md#6. The gate, its red run judged, and microGPT",
      "doc:explorations/compile-ladder/climb-batch-42c/JUDGE-gate.md#2. ArrayStoreJUTest",
      "code:ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java#    public void testFourTasksAddIntoOneElementInsideAtomic() {",
      "code:ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunnerGroup.java#    public FortressTaskRunnerGroup(int groupSize) {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"],
    reasons: [
      "The barrier that a schedule of the pool times out, which closes.",
      "The reading of the schedule, and the three ways to repair the test.",
      "The gate judge's ruling on the test.",
      "The case that you repair.",
      "The pool of exactly four threads.",
      "The decision sites that your skeptic names, and where to look in your rung.",
      "The defaults you build.",
    ],
    checks: [
      "ledger:1069", "doc:explorations/reviews/batch-42c-review.md#6. The gate, its red run judged, and microGPT",
      "code:ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java#    public void testFourTasksAddIntoOneElementInsideAtomic() {",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#The drift check, for every skeptic",
      "doc:explorations/coordinator/CLIMB-BATCH-42.md#Forks the batch takes"] }

const RUNGS = [V_ENTRY, I2_ENTRY, N_ENTRY, Z4_ENTRY, K3_ENTRY, C6_ENTRY, D4_ENTRY, W4_ENTRY, G3_ENTRY, A3_ENTRY, J_ENTRY]
const BATCH_INTRO = "This run is climb batch 42d, the fourth run of the record CLIMB-BATCH-42.md, on run 3's landed tree: five pieces that the research of 2026-12-20 settled under the curator's rule, four of them a change from a landed default and the fifth, item 698's, at its default brought to walk (the team's ComparisonTest1 run on both paths, the 8- and 16-bit types into RR64, the library's Map repaired with two dotted methods of different lengths read on both paths, a dotted and a functional method of one name refused in one body too, and an opr-parameter method held to its unit's operators under walk with an imported trait on both paths), the prelude's designs that the same research carries into the one library, the sizes' and the aliases' leftovers, two more consolidations before the representation program, R-1069's barrier test, and the dispatch suite's C6, which its mechanism probe settled, eleven rungs, and no timing of a program in any rung. Its rungs:\n\n- V, the team's ComparisonTest1 on both paths, the article, the expression, the lazy meet, the character names and String's three methods;\n- I2, the number types' library: the small types into RR64, the prelude's shift, averages, constants and pairs carried, vectors, chapters;\n- N, the numerals' three range tables made one, in the run time's Naming;\n- Z4, sizes, their fourth rung: a coercion's condition, a written constructor call and reference, a negative exponent, one display;\n- K3, one template-parameter rule, K4's settled cell sites and a variable's field at FIELD, proved byte for byte;\n- C6, the dispatch suite's C6: a generic call reaches a more specific plain declaration of any owner, the template's identity read once;\n- D4, operator parameters, their second rung: walk held to the rule where no instance fixes one, an imported trait, the text;\n- W4, Map's two members, then two dotted methods of different lengths read by the Subtype Rule on both paths;\n- G3, names, their third rung: the letter for one body, and one predicate for which fields declare accessors;\n- A3, type aliases and exports, their third rung: an array alias, the scanned text, a name in its reach, a header's where clause;\n- J, R-1069's barrier test written so that the pool's schedule cannot time it out.\n\nA request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. K3 changes no class file and proves it by K1's byte oracle, with no test first, and C6's step that reads a template's identity once changes none either, proved by the same oracle; N's one table of the numerals' ranges, Z4's one display of a size and G3's one predicate for a field's accessors have no test first, each with its proof stated; J shows the schedule that times its test out by a probe before it repairs the test; V, I2, Z4, C6, D4, W4, G3 and A3 fix defects, with their tests first, since a Fortress program observes each fix. Each test, check or measurement that a section asks answers three questions in the section: the wrong outcome that it catches in this change, whether something that already runs catches it, and the smallest thing that would where nothing does; ask nothing beyond it but what the fortress-repo skill asks. A new case goes into the file of its family where one is, and one case into one file only. Take each step in its section's order, each step its own commit, and report a step that turns out not to be small instead of widening it. Where a Fortress program can observe a step's goal, the test that observes it comes first, its expected failure echoed and seen before its change; where none can, no test is made up for it, and your report says what shows the goal met (P-102). A test file that you write holds one comment line, which says what the test checks. No two rungs edit one declaration; K3 alone edits VarCodeGen.java, and C6 alone OverloadSet.java and OverloadRewriteVisitor.java; the files that two rungs share are named in each section's Overlaps by file. Where a refusal that your rung widens meets a declaration of either library or a team test, section 3's fork X31 says what you do; where the research of 2026-12-20 settled the reading, as for the library's Map and the team's XXX9c, the research's reading holds. No rung builds a pinning program or a timing half, by the curator's hold of 09:50 UTC on 2026-12-20. The prelude's designs that the research of 2026-12-20 carries are built as it gives them, and the two that it declines, the shifts << and >> and IntegerDomainError, are built by no rung. No rung edits a line of microGPT; I2 and D4 edit the specification, each its own sentences and a new Appendix I entry at a place of its own, and W4 edits none, since the library part's api listings are generated from the api files at the build; each reports the sentences that its change makes false. No rung takes a timing of a program; I2, N, Z4, C6, D4, W4, G3 and A3 take the checker's smoke timing that P-148 asks, and nothing more. Every class is written at version 69 since run 1's rung F. Every skeptic makes the drift check of section 3, with its search of the tree for each thing that a named site decides. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected V, I2, N, Z4, K3, C6, D4, W4, G3, A3, J."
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
'6. Your tests, after your last edit of code: your own, and those that name or use the mechanism that you changed, as the skill\'s tests-running.md says ("In a climb batch"). Run no whole suite, and not the demo driver ("Outside the gate"): the gate runs the suites and the gather the driver, once, on the merged tree.',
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
'9. The report: its five provenance lines, each cited line opened with sed -n and saying what the line claims; the sentences of the specification the change makes false, listed; the runs of its own tests and of those that name or use the mechanism that it changed, their commands, verdicts and commit those of the head; every point to report the rung reaches; record.md\'s FACTS entry, notes, rows and Revival change section true as written.',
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
'- A defect of the change: it is wrong, or incomplete, a sibling site its own repair owes, a crash where the text gives an error, a test not seen failing first where the worker\'s step 3 asks for one. Fix it, test first where a program can observe your fix\'s goal: the program that measured it becomes a gated test or an assertion (the skill\'s tests-writing.md), seen failing through the harness on the worker\'s head before your edit, its "Expected failure:" line echoed in the command that first runs it, before the harness command; then the fix, where it belongs and in the library\'s way, after you have listed the ways; built as the skill\'s build-and-caches.md says; the test seen passing; and, once after your last fix, the rung\'s own tests and those that name or use the mechanism that your fixes changed (the skill\'s tests-running.md, "In a climb batch"). Where no program can observe your fix\'s goal, make up no test for it, and say in SKEPTIC.md what shows the fix right. Commit each fix with its test in one commit whose title begins "Skeptic\'s fix:", and push. Run no count or distance stage after a fix: the gate\'s tables on the merged tree are the record, and SKEPTIC.md says that the report\'s tables are those of the worker\'s head.',
'- A trim: the change made smaller in the forms the code around it uses, its behaviour unchanged, so that no test can fail first. Correctness comes first: trim only code you have checked. Commit each trim apart from any fix, in a commit whose title begins "Skeptic\'s trim:", and push; it is built with your fixes as one code state; the rung\'s own tests, and those of the mechanism as for a fix, seen passing after your last trim or fix. A trim is settled by this brief.',
'- Settled or contested. A fix is settled when the rung\'s section, the specification or a decision on record says that what your fix makes the code do is right: cite that sentence with the fix. A fix is contested when (a) the worker\'s report argues for the behaviour your fix changes, not only for its form; or (b) nothing on record settles it and you chose among ways; or (c) it touches a path the section does not give the rung and no sentence you cite settles it. A fix that reaches a point to report, or touches a path outside the section, is not contested for that alone: when a sentence you cite settles it, it is settled, and the point or the path goes in pointsReached for the curator. Make a contested fix all the same, in a commit of its own, and list it in contested with the worker\'s argument and yours: a judge rules on it alone, and may revert it.',
'- Refuse only when the rung cannot be fixed here: its approach is wrong and a fix would redo it; the fix needs a path no rung of this batch may touch, or a decision of the curator; or it is larger than a repair round. Then make no fix for that finding, and refuse with the one thing that must change.',
'- Every point to report the rung as it stands reaches, whether or not the worker listed it, goes in pointsReached; each item the rung leaves open, in forCurator, after the test of "Points to report" and opening with its kind. Do not edit the worker\'s account of its own decisions: say where you differ in SKEPTIC.md.',
'',
'## Your verdict',
'',
'Write SKEPTIC.md in ' + dir + ': what you checked, the lines of your programs\' output each finding rests on with their commands, each fix with its finding, its test\'s failing and passing lines, or what shows it right where no program can observe its goal, and its commit, each contested fix with both arguments, and your verdict. Write it ' + BY_HEREDOC + '. Commit it alone, last, and push. Set verdict to approved when the rung, with your fixes, is right and none is contested; contested when it is right with your fixes and one or more is contested; refused when it cannot be fixed here. In skepticText put the single word committed once SKEPTIC.md is committed: no stage writes it from your result. headJudged is the head the worker left, before your first commit; headAfter the head after your last. Run no whole suite, and not the demo driver: the gate runs the suites and the gather the driver, once, on the merged tree.',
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
'The team demos, which no rung and no stage of the gate runs whole: where the landed rungs change what the skill\'s tests-running.md, "Outside the gate", names, run its demo driver once, on the merged tree, after your last edit of code, its last line quoted in RECORD.md. Where a demo stopped because its text breaks a rule that a rung changed on purpose, respell it in a commit of its own, run that demo again and quote its result beside the driver\'s last line; where the rung is at fault, or you know no repair, report it as that part says.',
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

log('Climb batch ' + BATCH + ': ' + RUNGS.length + ' rungs (' + RUNGS.map(r => r.id).join(', ') + '), ' + LANES + ' agents at a time, the workers in the order '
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

// The lanes. The Workflow tool ran at most two agents at once, first come first served, in every
// batch run from 2026-09-18 to 2026-12-19, and eight at once in climb batch 42d's first launch
// (2026-12-20), on the same machine of 4 CPUs and 15 GB. So the script sets the number of lanes
// itself, one for each CPU, at the curator's word of 10:2x UTC on 2026-12-21 (eight was too many,
// two too few for 4 cores): args.lanes where the launch passes it (the coordinator passes nproc's
// count), else 4, this machine's (LANES, at the head). Each lane holds one agent's work at a time: a
// rung's worker, and later its skeptic with its judge and repair; a freed lane goes to the next one
// waiting, in the order asked. Every worker asks for its lane at the start and
// each skeptic only when its worker returns, so the workers run in the scatter's order before any
// skeptic, as in 70 of the 74 earlier runs, and a resume replays them in that order.
let lanesFree = LANES
const laneQueue = []
const inLane = async (work) => {
  if (lanesFree > 0) lanesFree--
  else await new Promise(resolve => laneQueue.push(resolve))
  try { return await work() } finally { const next = laneQueue.shift(); if (next) next(); else lanesFree++ }
}

// args.holdSkeptics: the run ends once every rung's worker has returned, before any skeptic, judge
// or later stage, at the curator's word of 01:4x UTC on 2026-12-21 (the weekly limit near; run 4's
// skeptics wait for its reset). A resume without it replays the workers and goes on.
const HOLD_SKEPTICS = !!(args && args.holdSkeptics)

const results = await pipeline(
  SCATTER,

  // Stage 1: the rung worker, in a lane.
  (rung) => inLane(() => { const w = workerCall(rung, 'first'); return callAgent(w.prompt, w.opts, w.recovery, true) }),

  // Stage 2: the skeptic, which fixes what it finds; a judge only on a contested fix, a refusal
  // or a worker's stop; one repair round only on the judge's word. It runs in a lane, or not at
  // all where args.holdSkeptics holds it.
  async (worker, rung) => {
    if (HOLD_SKEPTICS) return { rung: rung.id, slug: rung.slug, branch: rung.branch, state: 'held', worker }
    return inLane(async () => {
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
