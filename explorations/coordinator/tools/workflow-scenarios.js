// workflow-scenarios.js [SCRIPT] [--sizes RUN_DIR] [--dump DIR] [--skill SKILL_DIR]
//
// The scenario checker of the batch workflow script, explorations/coordinator/climb-batch-workflow.js (its manual: the .md
// beside it). SCRIPT defaults to the working copy. Run it after every edit of the script or of a file of batch-roles/. Its
// last line counts the problems; exit 1 if there are any.
//
// Nothing is launched and nothing is built. The script runs as the Workflow harness runs it, as the body of an async
// function, with its globals (args, agent, pipeline, parallel, log) replaced: each agent gives a fixed answer after a
// while of its own. It runs on the manifest of workflow-fixture.js, whose rungs meet each case, and once on its own, if a batch stands in it. R0 is
// the first rung of the manifest, S0 the first in the scatter's order.
//
// Before the runs: node --check, and the harness's own parse, which refuses more; no backtick and no non-ASCII character;
// the gate's shell functions parsed and all there; and, where a batch stands
// in the script, its name and its line for the curator in the script's meta: that batch's and that run's, no other's.
//
// Each line of SCEN is a case: what an agent answers (over), and what has to follow: the agents after the scatter in the
// order of their start (after), whether the batch lands (landed) and points stand open (open), the state of each rung
// (states), the items for the curator (items), and words that a brief or the log has to hold. The names say what each case
// is. After them come the stops: in the commit (A18), in each role of the main tree (A21), in the gate together with the
// agent beside it (A22), among rungs that run side by side, with the resume on another number of lanes (A23), and at the
// usage limit (L4).
//
// In every case, what runs beside what in the main tree: nothing but the gate with the record, the review or its judge. And
// each brief, which is the message with the files that it names: its files are there; each name that they use has its value
// in the message; its shell commands parse; it says how the agent knows what an earlier launch left; it names wait.sh and
// holds no waiting program of its own; it does not say how many agents run at once; it names no person, but in PLAN.md's
// heading, and no path of the skills; nothing undefined is rendered into it.
//
// With --sizes RUN_DIR (a batch run's directory, journal.jsonl and agent transcripts beside it, such as
// climb batch 10's): renders every role's brief with that run's real agent results as the stubs' returns
// (mapped onto the script's rungs in order, their fields renamed to the redesign's), and prints each brief's
// size in characters beside that run's own first message of the same role, and the first call's tokens by
// the fit of process-engineering/checking-roles-cost.md (41.7K + 0.425 tokens a character of brief).
const fs = require('fs')
const path = require('path')
const cp = require('child_process')
const crypto = require('crypto')

const ROOT = process.env.FORTRESS_HOME || path.resolve(__dirname, '../../..')
const argv = process.argv.slice(2)
const sizesAt = argv.indexOf('--sizes'), dumpAt = argv.indexOf('--dump'), skillAt = argv.indexOf('--skill')
const SIZES_DIR = sizesAt >= 0 ? argv[sizesAt + 1] : null
const DUMP_DIR = dumpAt >= 0 ? argv[dumpAt + 1] : null   // writes every brief of every scenario there, one file each, for reading
const SKILL_DIR = skillAt >= 0 ? argv[skillAt + 1] : path.join(ROOT, '.claude/skills/fortress-repo')   // the skill whose sections the script cites
const valued = new Set([sizesAt, dumpAt, skillAt].filter(i => i >= 0).map(i => i + 1))
const target = argv.filter((a, i) => !/^--(sizes|dump|skill)$/.test(a) && !valued.has(i))[0] || path.join(ROOT, 'explorations/coordinator/climb-batch-workflow.js')
const BASE_BUILD = '/home/user/fortress-base'
const given = fs.readFileSync(target, 'utf8')
// The scenarios run on a manifest of their own, tools/workflow-fixture.js, spliced in the place of the script's; the
// script's own block, if it holds a batch, is run once beside them, at the end.
const spliced = (() => {
  const s = given.indexOf("const BATCH = '"), e = given.indexOf('// =========================== END MANIFEST')
  if (s < 0 || e < s) throw new Error('the MANIFEST block of ' + target + ' is not found')
  const fixture = fs.readFileSync(path.join(__dirname, 'workflow-fixture.js'), 'utf8')
  return given.slice(0, s) + fixture.slice(fixture.indexOf("const BATCH = '")) + given.slice(e)
})()
const orig = spliced
// The roles' texts, files that a message names and the agent reads. A brief as the agent has it is the message and its files.
const ROLE_DIR = path.join(ROOT, 'explorations/coordinator/batch-roles')
const roleText = {}
for (const f of fs.existsSync(ROLE_DIR) ? fs.readdirSync(ROLE_DIR).filter(f => /\.md$/.test(f)) : []) roleText[f] = fs.readFileSync(path.join(ROLE_DIR, f), 'utf8')
const filesOf = (p) => [...p.matchAll(/^- \/home\/user\/fortress\/explorations\/coordinator\/batch-roles\/(\S+)$/gm)].map(m => m[1])
const whole = (p) => p + filesOf(p).map(f => '\n\n=== ' + f + ' ===\n\n' + (roleText[f] || '')).join('')

let bad = 0
const say = (ok, line) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + line) }
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
{
  const r = cp.spawnSync('node', ['--check', target], { encoding: 'utf8' })
  say(r.status === 0, 'node --check: exit ' + r.status + (r.stderr.trim() ? ' ' + r.stderr.trim().slice(0, 300) : ''))
  let err = null
  try { new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'log', orig.replace(/^export const meta/m, 'const meta')) } catch (e) { err = e }
  say(!err, 'the harness\'s parse: ' + (err ? 'refused, ' + err.message : 'accepted as an async function body, its export made const'))
  const ticks = given.match(/\x60/g) || []
  say(!ticks.length && !/[^\x00-\x7f]/.test(given), 'the script holds ' + ticks.length + ' backtick(s) and ' + ((given.match(/[^\x00-\x7f]/g) || []).length) + ' non-ASCII character(s)')
  // The app titles a run's card by the script's file name, so meta.description is where the curator sees which batch runs.
  const id = (given.match(/^const BATCH = '([0-9]+)([a-z]?)'/m) || []), name = (given.match(/^  name: '([^']*)',$/m) || [])[1], line = (given.match(/^  description: '([^']*)',$/m) || [])[1] || ''
  if (id[1] && !/^const RUNGS = \[\]$/m.test(given)) {
    const nth = id[2] ? id[2].charCodeAt(0) - 96 : 1, told = line.match(/^Climb batch ([0-9]+)(?:, run ([0-9]+) of [0-9]+)?: \S.{9,}$/) || []
    say(name === 'climb-batch-' + id[1] + id[2] && told[1] === id[1] && Number(told[2] || 1) === nth && line.length <= 110,
      'the card of batch ' + id[1] + id[2] + ', in the script\'s meta: ' + name + ', "' + line + '"' + (told[1] ? '' : '; the line has to read "Climb batch ' + id[1] + ', run ' + nth + ' of <runs>: <what the run brings>", in 110 characters'))
  }
  const GATE_FNS = ['gate_summary', 'gate_compare', 'last_landed_summary', 'last_landed_checker_count', 'last_landed_distance', 'checker_compare']
  const fnFile = path.join(ROOT, 'explorations/coordinator/tools/gate-functions.sh')
  const g = cp.spawnSync('bash', ['-c', 'source "$1" && declare -F ' + GATE_FNS.join(' ') + ' && declare -f gate_summary', 'x', fnFile], { encoding: 'utf8' })
  say(g.status === 0 && /machine\.sh/.test(g.stdout), 'the gate\'s functions file sources and defines ' + GATE_FNS.join(', ') + ', its gate_summary writing the machine line' + (g.status ? ': exit ' + g.status + ' ' + g.stderr.trim().slice(0, 200) : ''))
}
const body = orig.replace(/^export const meta/m, 'const meta')

// Every section that the script cites by name, of a fortress-repo part ("the skill's tests-writing.md, "The
// order"") or of the batch workflow's manual or the redesign's synthesis, is a heading of that file, its
// backticks and any section number dropped, equal to the name or opening with it. The parts are read from
// SKILL_DIR.
{
  const refs = path.join(SKILL_DIR, 'references')
  const files = {}
  if (fs.existsSync(refs)) for (const f of fs.readdirSync(refs)) if (/\.md$/.test(f) && f !== 'sources.md') files[f] = path.join(refs, f)
  files['climb-batch-workflow.md'] = path.join(ROOT, 'explorations/coordinator/climb-batch-workflow.md')
  files['batch-redesign.md'] = path.join(ROOT, 'explorations/coordinator/process-engineering/batch-redesign.md')
  const text = [orig.replace(/\n\s*\/\/ ?/g, ' ')].concat(Object.values(roleText)).join('\n').replace(/\x60/g, '')
  const cited = new Map()
  const re = /\b([a-z][a-z-]*\.md)(?:\s+says)?(?:,\s*|\s*\()((?:"[^"]+"(?:;\s*|\s+and\s+|,\s*)?)+)/g
  let m
  while ((m = re.exec(text))) {
    if (!files[m[1]]) continue
    for (const q of m[2].match(/"[^"]+"/g)) { const name = q.slice(1, -1).replace(/\\'/g, "'"); cited.set(m[1] + ' "' + name + '"', [m[1], name]) }
  }
  files['every-role.md'] = path.join(ROLE_DIR, 'every-role.md')
  for (const f of Object.keys(roleText)) files[f] = path.join(ROLE_DIR, f)
  while ((m = re.exec(text))) if (files[m[1]]) for (const q of m[2].match(/"[^"]+"/g)) cited.set(m[1] + ' ' + q, [m[1], q.slice(1, -1).replace(/\\'/g, "'")])
  const missing = []
  for (const [key, [file, name]] of cited) {
    const heads = fs.existsSync(files[file]) ? fs.readFileSync(files[file], 'utf8').split('\n').filter(l => /^#+ /.test(l)).map(l => l.replace(/^#+\s+/, '').replace(/^\d+(\.\d+)*\.?\s+/, '').replace(/\x60/g, '')) : []
    if (!heads.some(h => h === name || h.startsWith(name))) missing.push(key)
  }
  say(Object.keys(files).length > 2 && !missing.length, 'the sections the script and the role files cite by name, ' + cited.size + ' of them, are headings of their files (the skill at ' + SKILL_DIR + ')' + (missing.length ? '; not found: ' + missing.join('; ') : ''))
}

// The commands in the role files, each block of lines indented by four, are shell that bash can read, once a <place> in
// them stands for a word.
{
  const wrong = []
  let n = 0
  for (const [f, text] of Object.entries(roleText)) for (const block of text.match(/(?:^ {4,}\S.*\n)+/gm) || []) {
    const r = cp.spawnSync('bash', ['-n', '-c', block.replace(/<[a-z][^<>\n]*>/g, 'X')], { encoding: 'utf8' })
    n++
    if (r.status !== 0) wrong.push(f + ': ' + r.stderr.trim().split('\n')[0])
  }
  say(n > 10 && !wrong.length, n + ' blocks of commands in the role files parse' + (wrong.length ? '; not: ' + wrong.join('; ') : ''))
}

// The manifest's rungs, in order, and the one that brings a gate step.
const runsLine = (orig.match(/^const RUNGS = \[([^\]]*)\]/m) || [])[1] || ''
const IDS = runsLine.split(',').map(s => s.trim()).filter(Boolean).map(e => (orig.match(new RegExp('^const ' + e + ' = \\{ id: \'([A-Za-z0-9]+)\'', 'm')) || [])[1])
const JOINS = IDS.filter(id => new RegExp('^const ' + id + '_ENTRY = [^\\n]*\\n[^\\n]*gateJoins: \\["testSpecData"\\]', 'm').test(orig))
say(IDS.length >= 2 && IDS.every(Boolean), 'the manifest\'s rungs: ' + IDS.join(', ') + (JOINS.length ? '; ' + JOINS.join(', ') + ' brings testSpecData into the gate' : ''))
const R = (i) => IDS[i]
const subst = (s) => s.replace(/\bR(\d)\b/g, (m, d) => IDS[Number(d)])

// ---------------------------------------------------------------------------
// The stubs.
const worker = (x) => () => Object.assign({ slug: 's', landed: true, stopped: false, filesChanged: [], recordedFailure: 'r', decisions: ['d'], pointsReached: [], forCurator: [], summary: 'stub' }, x || {})
const skeptic = (x) => () => Object.assign({ slug: 's', verdict: 'approved', fixes: [], contested: [], failureWasRecorded: true, differentialsRun: [], pointsReached: [], forCurator: [], headJudged: 'abc1234', skepticText: 'committed', summary: 'stub' }, x || {})
const FIX = { commit: 'f1x0001', finding: 'stub finding', kind: 'defect', settledBy: '', test: 't', paths: ['ProjectFortress/src/X.java'] }
const contested = skeptic({ verdict: 'contested', fixes: [FIX], contested: [{ commit: 'f1x0001', finding: 'stub finding', why: 'worker-argued', workerArgument: 'w', skepticArgument: 's' }] })
const refused = skeptic({ verdict: 'refused', refusalReason: 'stub refusal', fixes: [] })
// A skeptic that finds the worker's REPORT.md missing at its head and returns at once.
const reportMissing = skeptic({ verdict: 'refused', refusalReason: 'REPORT.md is missing at the worker\'s head', missing: ['REPORT.md'] })
const judge = (decision, x) => () => Object.assign({ kind: 'k', decision, rulings: [], instructions: decision === 'repair' ? ['1. stub instruction'] : [], ruling: 'stub ruling', forCurator: [], summary: 's' }, x || {})
const STUB_TEST = 'ProjectFortress/compiler_tests/XXXStub.test'
const RUN_OK = { how: 'compiled', test: STUB_TEST, verdict: 'pass', lines: 'OK (1 test)' }
const REPAIR_RECORD = 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md'
const TESTS_ONLY = [STUB_TEST, 'ProjectFortress/compiler_tests/XXXStub.fss', REPAIR_RECORD]
const CODE = TESTS_ONLY.concat(['ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Stub.scala'])
const isTest = (p) => /^ProjectFortress\/([A-Za-z_]+_tests|tests|test_library)\//.test(p)
// A repair on the merged tree: what tests-reached.py says of its paths is made from its runs, unless a scenario gives it. As the
// tool does, it names each path that is no test file as well, once a test file has changed.
const repairStub = (paths, runs, answered, extra) => () => Object.assign({ slug: 'm', landed: true, stopped: false, filesChanged: [], recordedFailure: 'r', decisions: [], summary: 'stub', pointsReached: [], forCurator: [], curatorItems: [], headBefore: 'a', headAfter: 'b', pathsChanged: paths, testRuns: runs, answered: answered || [], countChanges: [], rowsOwed: [], openSettled: [],
  reached: paths.filter(isTest).map(p => 'FILE\t' + p + '\tchanged\t1').concat(runs.filter(r => /^(walk|compiled|step7)$/.test(r.how)).map(r => r.how + '\t' + r.test + '\tchanged'))
    .concat(paths.some(isTest) ? paths.filter(p => !isTest(p) && !p.startsWith('explorations/')).map(p => 'NOT-A-TEST\t' + p + '\tno test file') : []) }, extra || {})
const review = (x) => () => Object.assign({ approved: true, blockingCode: [], routed: [], fixed: [], fixesChecked: [], respelled: [], pathsOutsideExplorations: [], pointsReached: [], forCurator: [], curatorItems: [], summary: 's' }, x)
const codeFinding = { review: review({ approved: false, blockingCode: ['stub code finding'] }), 'judge:review': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'review', summary: 's' }) }
const red = (lines) => () => gateStub({ green: false, failing: lines || ['XXXStub.test: stub'] })()
const HEAD_BEFORE = 'abc0123'   // the gather's headBefore, the first commit before the batch's own
const gatherStub = (x) => () => Object.assign({ unresolved: false, built: true, summary: 'stub', headBefore: HEAD_BEFORE, head: 'abc9999', commits: [], conflicts: [] }, x || {})
const recordStub = (x) => () => Object.assign({ summary: 'stub', headBefore: 'abc9999', headAfter: 'def9999', pathsOutsideExplorations: [], pointsFiled: [], curatorItems: [], curatorUnrouted: [] }, x || {})
const gateRepair = () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' })
// The count stage red on a fault of its tool, and a repair of its tools alone (climb batch 38's gate repair).
const COUNT_RED = 'checker count (step 8): NO TOTAL   the table has no #total row'
const COUNT_TOOLS = ['explorations/coordinator/tools/checker-count/run.sh', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md']
// The class check red on a defect that the base has too: the repair gives it a row and a line of known.tsv.
const CLASS_NEW = 'class check: NEW NO METHOD: help of T$Helper, fast-compiler 1'
const CLASS_KNOWN = ['explorations/coordinator/tools/link-check/known.tsv', 'explorations/fortress-gap-ledger.md', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md']
const CLASS_RUN_OK = { how: 'stage', test: 'class check', verdict: 'pass', lines: '0 new; 0 new; 0 new' }
const COUNT_RUN_OK = { how: 'stage', test: 'checker count', verdict: 'pass', lines: 'COUNT SAME 0' }
// A repair that withdraws the compiled test the gate was red on.
const WITHDRAWN = [STUB_TEST, 'ProjectFortress/compiler_tests/XXXStub.fss', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md']
const GONE = { reached: WITHDRAWN.slice(0, 2).map(p => 'FILE\t' + p + '\tdeleted\t0') }
// A repair of one test of ProjectFortress/tests/, run under walk and on the compiled path.
const ONE_TEST = 'ProjectFortress/tests/StubWalk.fss'
const ONE_TEST_RUNS = [{ how: 'walk', test: ONE_TEST, verdict: 'pass', lines: 'OK (1 test)' }, { how: 'step7', test: ONE_TEST, verdict: 'pass', lines: 'JOINS one' }]
// A ruling that lets the named steps stand, and says of the others that they run again.
const STEPS = ['testFast', 'testSystem', 'testSpecData', 'atomic', 'suite-compiled', 'distance', 'from-nothing', 'count-run', 'microgpt-compiled', 'demos']
const ruled = (stand, x) => judge('repair', Object.assign({ gateAgain: STEPS.map(step => stand.includes(step) ? { step, again: false, why: 'walk runs no code generator' } : { step, again: true, why: 'it runs the changed class' }) }, x || {}))
const LONELY = 'ProjectFortress/test_library/Lonely.fss'
const ON_WALK = ['testSystem', 'testSpecData', 'demos']
const CODEGEN = ['ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md']
const WALK_CODE = ['ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java']
const AGAIN_BUT_WALK = 'Run again, by gate.md, "When only some steps run again": testFast, atomic, suite-compiled, distance, from-nothing, count-run, microgpt-compiled.'
const stands = (step, gate) => '# stands\t' + step + '\t' + gate + '\tabc9999\twalk runs no code generator'
const SKILL_PATH = '.claude/skills/fortress-repo/references/revival-changes.md'
// What the compiled check's three programs print when all pass (tools/mg-compiled.sh): each VERDICT, then its rc= line.
const MGC_PASS = 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=48 MicroGptFlatQuick link=0\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=52 MicroGptAplQuick link=0\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=28 MicroGptQuick link=0\nall 3: secs=128 passed=3 of 3'
const commitStub = (x) => () => Object.assign({ mainHead: 'h', pushed: ['main', 'claude/worker-brief-fable-vnnuv8', 'blinded-fable'], microgptWalk: MG_PASS, untested: [], candidatesRouted: [], skillTouched: [], summary: 's' }, x || {})
const nul = () => null
const gateStub = (x) => () => Object.assign({ green: true, failing: [], stopped: false, countsDown: [], fromNothing: '4061 compared, 0 differ', microgptCompiled: MGC_PASS, testedHead: 'abc9999', summary: 's' }, x || {})
// df -P's output: 38 G free, over the floor of any batch of up to 22 rungs, and 2 G free.
const DF_OK = 'Filesystem     1024-blocks     Used Available Capacity Mounted on\n/dev/vda         264212084 25456108  40000000      39% /'
const DF_LOW = 'Filesystem     1024-blocks     Used Available Capacity Mounted on\n/dev/vda         264212084 25456108   2000000      93% /'
const OPEN = { point: 'a team demo that reached its end stops on the merged tree, against P-79', evidence: 'x:1', staysOpen: true, cannotBeUndone: false }
const settles = (x) => Object.assign({ openSettled: [{ id: 'open.1', settled: true, evidence: 'demos: 52 run, 52 reached their end' }] }, x || {})
const LIMIT_MESSAGE = 'You\'ve hit your weekly limit, resets Oct 2, 10am (UTC)'
// The fortress-repo skill's one push of main (committing.md, "Pushing").
const ATOMIC_PUSH = 'git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable'
// A review repair that edits only the specification's text, with the hash of its last commit.
const SPEC_ONLY = ['Specification/appendices/changes.tex', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md']

// after: the agents after the scatter, in order. agentsPrefix: every agent, in order (S<n> is the n-th rung of the
// scatter). landed, open, items, states: the result; inPlan: whether each item named counts as routed.
const SCEN = [
  { name: 'R1 every agent approves; no skill text, no cold read', over: {}, after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved', R1: 'approved' }, itemsLack: ['microgpt-walk.1', 'microgpt-compiled.1', 'skill-touched.1'],
    // What each role has to have before it, whatever else changes in its text.
    promptHas: { gate: ['never two at once', 'gate-beside.sh', '$T/class-check.py $L suites', 'SUITE_KEEP=1 $T/suite-compiled/run.sh', '$T/class-check.py $L step7', 'Last, that nobody changed the code under you', 'export BATCH=0 BASE=BASE BASE_BUILD=' + BASE_BUILD + ' GATE=gate'],
      review: ['## What the record\'s writer returned', 'List each such line in `respelled`', 'landing-check $BASE', 'You are the first to read the changes together'],
      commit: ['return each program in `candidatesRouted`', 'has to run with nothing beside it', ' TESTED=abc9999',  'git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable', '## Points that stand open\n\nNone.'],
      gather: ['ant compileAll', 'that row gets its number now', 'tools/expected-failures.sh'],
      record: ['goes in twice', 'ledger.py close N --commit', 'under "Left for the coordinator"', 'grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md', 'A value that walk prints.', '**The gate runs beside you on this same tree,**', '## What the gather returned'],
      ['skeptic:' + R(0)]: ['You attack rung', 'run `FORTRESS_LIBRARY=one bin/fortress typecheck` on it once', 'What the worker returned'],
      ['rung:' + R(0)]: ['Expected failure:', 'Why the first.', 'If it warns that the build is the base\'s'] } },
  { name: 'X1 somebody else committed on main while the gather worked: said, and in the result', over: { gather: gatherStub({ foreignCommits: ['fff1111 PLAN: a line'] }) },
    after: 'gather, gate, record, review, commit', landed: true, logHas: 'Commits on main that no agent of the batch made' },
  { name: 'X2 code changed after the gate\'s run that no run answers for: the batch lands, and the point stands open', over: { commit: commitStub({ untested: ['Library/List.fss'] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: true, logHas: 'Open after the landing: code changed after the gate\'s run' },
  { name: 'Z1 a demo is red and nobody knows how to respell it: the repair\'s ledger row answers the line, and nothing runs again', over: { gate: red(['demos: trips stopped']), 'judge:gate': gateRepair, 'repair:gate': repairStub(['explorations/fortress-gap-ledger.md', 'explorations/compile-ladder/climb-batch-0/REPAIR-gate.md'], [], [{ line: 1, row: 1700 }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true },
  { name: 'Z2 a ledger row answers no line but a demo\'s', over: { gate: red(['system-0/SystemJUTest: Foo failed']), 'judge:gate': gateRepair, 'repair:gate': repairStub(['explorations/fortress-gap-ledger.md'], [], [{ line: 1, row: 1700 }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true },
  { name: 'X4 a compile of step 7 came near its limit: told as a point of its own, and nothing stands open', over: { gate: gateStub({ nearTheLimit: ['SLOW\tone\ttests/RationalTest.fss\t108 s'] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, items: ['near-the-limit.1'] },
  { name: 'X3 the review\'s repair changes a program of microGPT, which the gate runs: the whole gate again', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['explorations/run-c5/fable/src/MicroGpt.fss'], []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true },
  { name: 'Y1 the system killed programs while the run was at work: said once for each rise, in the log and the result, and in no message', over: { disk: () => ({ dfOutput: DF_OK + '\nkilled 1766000000 4' }), 'rung:S0': worker({ killed: '1766000001 4' }), gather: gatherStub({ killed: '1766000000 6' }), record: recordStub({ killed: '1766000000 6' }), gate: gateStub({ killed: '1766000000 7' }) },
    after: 'gather, gate, record, review, commit', landed: true, kills: [{ seenAtTheEndOf: 'gather', killedSinceTheRunBegan: 2 }, { seenAtTheEndOf: 'gate', killedSinceTheRunBegan: 3 }], logHas: 'The system has killed 2 program(s) since the run began', promptLacks: { record: ['1766000000'] } },
  { name: 'Y2 the machine started again while the run was at work: its count begins at 0', over: { disk: () => ({ dfOutput: DF_OK + '\nkilled 1766000000 4' }), gather: gatherStub({ killed: '1766009000 0' }), record: recordStub({ killed: '1766009000 1' }) },
    after: 'gather, gate, record, review, commit', landed: true, kills: [{ seenAtTheEndOf: 'record', killedSinceTheRunBegan: 1 }] },
  { name: 'Y3 a system that counts no kills, as macOS: nothing is said', over: { disk: () => ({ dfOutput: DF_OK + '\nkilled' }), gather: gatherStub({ killed: '' }) },
    after: 'gather, gate, record, review, commit', landed: true, kills: [] },
  { name: 'Y4 the base build holds no compiled one library: said before the first rung', over: { disk: () => ({ dfOutput: DF_OK + '\nthe base build holds no compiled one library\nkilled 1766000000 4' }) },
    after: 'gather, gate, record, review, commit', landed: true, logHas: 'The base build holds no compiled one library' },
  { name: 'Q1 a rung whose patch is finished: its worker gets the short text, and its skeptic stays', over: {}, agentsHas: ['rung:R3', 'skeptic:R3'],
    after: 'gather, gate, record, review, commit', landed: true, promptHas: { ['rung:' + R(3)]: ['# A change that is finished as a patch', 'Run nothing that the probe ran', '## It lands only with FA', 'the base lacks that change'], ['skeptic:' + R(3)]: ['## It lands only with FA'], ['rung:' + R(0)]: ['# A change that you work out'] }, promptLacks: { ['rung:' + R(3)]: ['# A change that you work out'] } },
  { name: 'Q2 a judge orders a round on such a rung: a repair is new work', over: { 'skeptic:R3': refused, 'judge:R3': judge('repair') }, agentsHas: ['repair:R3'],
    after: 'gather, gate, record, review, commit', landed: true, promptHas: { ['repair:' + R(3)]: ['# A change that you work out'] } },
  { name: 'M1 the microGPT walk check fails one program: listed', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], microgptWalk: MG_PASS.split('\n')[0] + '\nVERDICT: 6 PASS, 1 FAIL of 7 -- FAILED\nrc=0', summary: 's' }) },
    after: 'gather, gate, record, review, commit', landed: true, items: ['microgpt-walk.1'], itemsLack: ['microgpt-compiled.1'] },
  { name: 'M2 the microGPT walk check did not finish: listed', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], microgptWalk: 'the run was refused', summary: 's' }) },
    after: 'gather, gate, record, review, commit', landed: true, items: ['microgpt-walk.1'] },
  { name: 'M3 the microGPT walk check shows two programs passing and no lines of the third: listed', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], microgptWalk: MG_PASS.split('\n').slice(0, 4).join('\n'), summary: 's' }) },
    after: 'gather, gate, record, review, commit', landed: true, items: ['microgpt-walk.1'] },
  // gate-step.md (compile-ladder/plan-41/): the compiled check of the same three programs, step 0b, report-only: a failing
  // program, a wall at its link, or a check that did not run lists microgpt-compiled.1 with the program's wall.
  { name: 'MC1 the compiled microGPT check fails one program at its link: listed with its wall', over: { gate: gateStub({ microgptCompiled: MGC_PASS.split('\n').slice(0, 4).join('\n') + '\nrc=255 secs=40 MicroGptQuick link=255 total=- step2=- threads=1 load=1.00 jvms-beside=0 | host | no ratio | wall: link: MicroGptQuick.fss:9:1-20: some checker message' }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, items: ['microgpt-compiled.1'], itemsLack: ['microgpt-walk.1'], itemText: { 'microgpt-compiled.1': 'wall: link: MicroGptQuick.fss:9:1-20' } },
  { name: 'MC2 the compiled microGPT check did not run: listed', over: { gate: gateStub({ microgptCompiled: 'the check did not end' }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, items: ['microgpt-compiled.1'], itemsLack: ['microgpt-walk.1'] },
  { name: 'MC3 the compiled microGPT check runs a program that fails a check: listed', over: { gate: gateStub({ microgptCompiled: MGC_PASS.split('\n').slice(0, 2).join('\n') + '\nVERDICT: 6 PASS, 1 FAIL of 7 -- FAILED\nrc=0 secs=52 MicroGptAplQuick link=0\n' + MGC_PASS.split('\n').slice(4).join('\n') }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, items: ['microgpt-compiled.1'] },
  { name: 'F1 R0\'s skeptic fixes two findings, none contested: no judge, no repair', over: { 'skeptic:R0': skeptic({ fixes: [FIX, Object.assign({}, FIX, { commit: 'f1x0002', kind: 'correction' })] }) },
    agentsHas: ['skeptic:R0'], agentsLack: ['judge:R0', 'repair:R0'], after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved' } },
  { name: 'F2 a contested fix the judge upholds: the rung stands, no repair', over: { 'skeptic:R0': contested, 'judge:R0': judge('stands', { rulings: [{ commit: 'f1x0001', ruling: 'uphold', why: 'w' }] }) },
    agentsHas: ['judge:R0'], agentsLack: ['repair:R0', 'skeptic2:R0'], after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved-after-ruling' }, contestedBrief: 'R0',
    checking: { R0: { contested: 1, judge: 'stands', earlierLaunch: null } }, promptHas: { ['judge:' + R(0)]: ['name every such line of the rung'] } },
  // climb batch 38b's review, finding 2: a relaunch's skeptic took over rung T's pushed SKEPTIC.md and JUDGE.md, and the
  // result gave no contest and no judge
  { name: 'F7 a skeptic that took over an earlier launch whose skeptic contested two fixes and whose judge upheld both: the result counts them, and no judge runs again',
    over: { 'skeptic:R0': skeptic({ fixes: [FIX], earlierLaunch: { verdict: 'contested', fixes: 3, contested: 2, judge: 'stands', reverted: 0, evidence: 'SKEPTIC.md at 5ce0001, JUDGE.md at 1d90001' } }) },
    agentsLack: ['judge:R0', 'repair:R0'], after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved' },
    checking: { R0: { skepticVerdict: 'approved', skepticFixes: 1, contested: 2, judge: 'stands', reverted: 0 } },
    logHas: 'took over an earlier launch whose skeptic contested it with 3 fix(es), 2 contested, and whose judge ruled stands (SKEPTIC.md at 5ce0001',
    promptHas: { ['skeptic:' + R(0)]: ['return what it recorded in `earlierLaunch`'] } },
  { name: 'F3 a contested fix the judge rules a repair for: one repair round, no second skeptic', over: { 'skeptic:R1': contested, 'judge:R1': judge('repair') },
    agentsHas: ['judge:R1', 'repair:R1'], agentsLack: ['skeptic2:R1'], after: 'gather, gate, record, review, commit', landed: true, states: { R1: 'approved-after-repair' } },
  { name: 'F4 a refusal the judge drops: the rung does not land, the others do', over: { 'skeptic:R1': refused, 'judge:R1': judge('drop') },
    after: 'gather, gate, record, review, commit', landed: true, states: { R1: 'dropped' }, notLanded: ['R1'] },
  { name: 'F5 a refusal the judge rules wrong: the rung stands', over: { 'skeptic:R0': refused, 'judge:R0': judge('stands') },
    after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved-after-ruling' } },
  { name: 'F6 a refusal repaired, the repair not landing: dropped', over: { 'skeptic:R0': refused, 'judge:R0': judge('repair'), 'repair:R0': worker({ landed: false }) },
    after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'dropped' } },
  { name: 'S1 a worker that stops, the judge rules it no stop, the continuation lands', over: { 'rung:R1': worker({ stopped: true, stopReason: 'stub' }), 'judge:R1:stop': judge('repair') },
    agentsHas: ['judge:R1:stop', 'resume:R1', 'skeptic:R1'], after: 'gather, gate, record, review, commit', landed: true, states: { R1: 'approved' } },
  { name: 'S2 a worker that stops, and the judge stops the rung for another reason than a step that is the curator\'s', over: { 'rung:R1': worker({ stopped: true, stopReason: 'stub' }), 'judge:R1:stop': judge('stop', { forCurator: ['the fork'] }) },
    after: 'gather, gate, record, review, commit', landed: true, states: { R1: 'stopped' }, items: ['R1.judge-stop.1'] },
  { name: 'A3 every rung dropped: nothing to gather', over: Object.fromEntries(IDS.map(id => ['skeptic:' + id, refused]).concat(IDS.map(id => ['judge:' + id, judge('drop')]))),
    after: '', landed: false },
  { name: 'C1 a gather that still returns deltaEntries, folded or not: no cold read, nothing routed from them', over: { gather: gatherStub({ deltaEntries: [{ rung: 'R0', title: 't', folded: true }, { rung: 'R1', title: 't', folded: false }] }) },
    after: 'gather, gate, record, review, commit', landed: true, itemsLack: ['coldread.1', 'delta-unfolded.1', 'skill-touched.1'] },
  { name: 'C2 the commit stage finds two paths under .claude/ changed since the base: each listed as skill-touched', over: { commit: commitStub({ skillTouched: [SKILL_PATH, '.claude/skills/fortress-repo/references/sources.md'] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, items: ['skill-touched.1', 'skill-touched.2'] },
  { name: 'C3 the commit stage returns no skillTouched: nothing listed, the batch lands', over: { commit: () => { const c = commitStub()(); delete c.skillTouched; return c } },
    after: 'gather, gate, record, review, commit', landed: true, itemsLack: ['skill-touched.1'] },
  { name: 'C4 a gather that returns no headBefore: the commit stage reads every commit since the base, and the run says so', over: { gather: () => { const g = gatherStub()(); delete g.headBefore; return g } },
    after: 'gather, gate, record, review, commit', landed: true, commitFrom: 'BASE', logHas: 'returned no headBefore' },
  { name: 'C5 the commit stage returns a path under .claude/ given whole and one outside it: one item, of the batch\'s own commits', over: { commit: commitStub({ skillTouched: ['/home/user/fortress/' + SKILL_PATH, 'Library/FortressLibrary.fss'] }) },
    after: 'gather, gate, record, review, commit', landed: true, items: ['skill-touched.1'], itemsLack: ['skill-touched.2'], itemText: { 'skill-touched.1': 'The batch changed ' + SKILL_PATH + ', though a batch writes no skill text' } },
  { name: 'C6 the commit stage pushes the three refs in the skill\'s one atomic command, and its first attempt returns nothing: the retry runs that command again whole', over: { commit: nul, 'commit:attempt2': commitStub() },
    after: 'gather, gate, record, review, commit, commit:attempt2', landed: true,
    promptHas: { commit: [ATOMIC_PUSH, 'run the same command again, whole'], 'commit:attempt2': ['You are attempt 2 of 3 at the role commit', 'Compare what `git ls-remote` shows with `HEAD` before you push', ATOMIC_PUSH] } },
  { name: 'P1 the record lists a point to report that R0 reached: listed for the curator, and the review checks its entry', over: { record: () => recordStub({ pointsFiled: [{ id: R(0) + '.point.1', text: 'which + runs for (3.0 asif RR64) + 17, x.fss:1' }] })() },
    after: 'gather, gate, record, review, commit', landed: true, items: ['R0.point.1'], promptHas: { review: ['"id": "' + R(0) + '.point.1"'] } },
  { name: 'G1 the rung that brings testSpecData lands: the gate runs it', over: {}, after: 'gather, gate, record, review, commit', landed: true, specData: true },
  { name: 'G2 the rung that brings testSpecData is dropped: the gate runs it only if the landed summary has it', over: JOINS.length ? { ['skeptic:' + JOINS[0]]: refused, ['judge:' + JOINS[0]]: judge('drop') } : {},
    after: 'gather, gate, record, review, commit', landed: true, specData: false },
  { name: 'H1 a rung took a step that cannot be undone: it waits for the curator, and the others land', over: { 'skeptic:R0': skeptic({ pointsReached: [{ point: 'a test deleted', evidence: 'x:1', staysOpen: true }] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, states: { R0: 'waits-for-curator' } },
  { name: 'H1b a worker took such a step, and its skeptic took it back: nothing waits', over: { 'rung:R0': worker({ pointsReached: [{ point: 'a test deleted', evidence: 'x:1', staysOpen: true }] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false, states: { R0: 'approved' }, promptLacks: { gather: ['a test deleted'], record: ['a test deleted'] } },
  { name: 'H2 a reversible point to report: listed', over: { 'skeptic:R0': skeptic({ pointsReached: [{ point: 'a value walk prints changed', evidence: 'x:1', staysOpen: false }] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: false },
  { name: 'H3 a malformed point stands open', over: { review: review({ pointsReached: ['not an object'] }) },
    after: 'gather, gate, record, review, commit', landed: true, open: true },
  { name: 'H4 the review\'s point against a decision, settled by its repair with evidence: nothing stands open', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [OPEN] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles()) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, open: false, promptHas: { 'repair:review': ['## Points that stand open', '"id": "open.1"'] } },
  { name: 'H5 as H4, the point marked as one that cannot be undone: not given to the repair, and it stands open', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [Object.assign({}, OPEN, { cannotBeUndone: true })] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles()) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, open: true, promptLacks: { 'repair:review': ['## Points that stand open'] } },
  { name: 'H6 as H4, the repair says settled with no evidence: it stands open', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [OPEN] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles({ openSettled: [{ id: 'open.1', settled: true, evidence: ' ' }] })) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, open: true },
  { name: 'H7 the review\'s point against a decision, settled by the gate\'s repair: nothing stands open', over: { review: review({ pointsReached: [OPEN] }), gate: red(), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK], [], settles()) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, open: false },
  { name: 'K1 the disk under its floor: the run stops before the scatter', over: { disk: () => ({ dfOutput: DF_LOW }) }, agents: 'disk', threwWith: 'under the floor of' },
  { name: 'K2 the disk check returns nothing three times: the run stops before the scatter', over: { disk: nul }, agents: 'disk, disk:attempt2, disk:attempt3', threwWith: 'returned no line of df -P' },
  // The merged tree's paths, as the earlier checker had them.
  { name: 'R3 the record\'s writer gives one item as settled by an entry, one as done and one as a question of form: all three routed, none in PLAN.md',
    over: { record: recordStub({ forCurator: ['settled fix: a point P-180 settles', 'a rewording made', 'form: a question of the record\'s form'], curatorItems: [{ id: 'record.1', section: 'settled by P-180', entry: 'P-180' }, { id: 'record.2', section: 'done in abc1234', entry: 'abc1234' }, { id: 'record.3', section: 'left for the coordinator', entry: 'RECORD.md' }] }) },
    after: 'gather, gate, record, review, commit', landed: true, items: ['record.1', 'record.2', 'record.3'], inPlan: { 'record.1': true, 'record.2': true, 'record.3': true } },
  { name: 'R2 the review routes a tests-only finding, no judge', over: { review: review({ routed: ['XXXFoo owed'] }) }, after: 'gather, gate, record, review, commit', landed: true, items: ['review-routed.1'] },
  // climb batch 38's review, process finding 1: a judge's repair lists every respelled test line, not only the worker's
  { name: 'R5 a code finding, its repair changes a checker source: the gate runs again', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]) }), after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true,
    promptHas: { 'judge:review': ['name every such line of the batch', 'the review\'s `respelled`'], 'repair:review': ['## What runs again after you'] } },
  { name: 'A5 a red gate the judge cannot answer (stop)', over: { gate: red(), 'judge:gate': () => ({ decision: 'stop', forCurator: ['fork'], instructions: [], ruling: 'r', kind: 'gate', summary: 's' }) },
    after: 'gather, gate, record, review, judge:gate', landed: false, items: ['judge-gate.1'] },
  { name: 'A5b the gate\'s judge stops for a step that is the curator\'s: the merged code is pushed, so the batch lands and the step stands open', over: { gate: red(), 'judge:gate': judge('stop', { curatorsStep: true, summary: 'a step against a decision' }) },
    after: 'gather, gate, record, review, judge:gate, commit', landed: true, open: true, logHas: 'a step against a decision' },
  { name: 'A5c the review\'s judge stops for such a step: the same', over: { review: review({ approved: false, blockingCode: ['stub code finding'] }), 'judge:review': judge('stop', { curatorsStep: true, summary: 'a step against a decision' }) },
    after: 'gather, gate, record, review, judge:review, commit', landed: true, open: true, logHas: 'a step against a decision' },
  { name: 'A6 a red gate whose judge returns nothing three times: the run stops', over: { gate: red(), 'judge:gate': nul },
    after: 'gather, gate, record, review, judge:gate, judge:gate:attempt2, judge:gate:attempt3', halts: 'judge:gate' },
  { name: 'A7 a code finding whose repair turns the gate red; the gate repair fixes code; the second gate is green', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]), 'gate:after-review': red(['CompilerJUTest: Foo failed']), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK]) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, judge:gate, repair:gate, gate2, commit', landed: true, gateJudgeTier: 'claude-fable-5-1' },
  { name: 'A8 as A7 but the second gate is red too', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]), 'gate:after-review': red(['CompilerJUTest: Foo failed']), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK]), gate2: red(['still']) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, judge:gate, repair:gate, gate2, judge:gate2', landed: false },
  { name: 'A8b as A7, the judge of the gate after the review\'s repair is told of that repair', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]), 'gate:after-review': red(['a line that the first gate had shown']), 'judge:gate': gateRepair, 'repair:gate': repairStub(CODE, [RUN_OK]) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, judge:gate, repair:gate, gate2, commit', landed: true, promptHas: { 'judge:gate': ['the one after 1 repair(s)', '"repair": "review"'] } },
  { name: 'A8c the gate red after its repair: a second repair, and the third gate is green; the landing closes the rows of both', over: { gate: red(['one']), 'judge:gate': gateRepair, 'repair:gate': repairStub(CODE, [RUN_OK], [], { rowsOwed: [{ row: 1601, test: 'compiler_tests/One.test' }] }), gate2: red(['two']), 'judge:gate2': gateRepair, 'repair:gate2': repairStub(CODE, [RUN_OK], [], { rowsOwed: [{ row: 1602, test: 'compiler_tests/Two.test' }] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, judge:gate2, repair:gate2, gate3, commit', landed: true, open: false, promptHas: { 'repair:gate2': ['1. two', 'KIND=gate2'], gate3: ['GATE=gate3'], commit: ['close 1601', 'close 1602', 'REPAIR-gate2.md'] } },
  { name: 'A8d as A8c, the second repair is of one test alone: no third gate', over: { gate: red(['one']), 'judge:gate': gateRepair, 'repair:gate': repairStub(CODE, [RUN_OK]), gate2: red(['system-2/SystemJUTest: StubWalk']), 'judge:gate2': gateRepair, 'repair:gate2': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, judge:gate2, repair:gate2, commit', landed: true, step1a: true },
  { name: 'A8e a gate that never turns green: the rounds end at their last, and the batch does not land', over: Object.assign({ gate: red(['one']), 'judge:gate': gateRepair, 'repair:gate': repairStub(CODE, [RUN_OK]) }, ...[2, 3, 4, 5, 6, 7, 8, 9].map(n => ({ ['gate' + n]: red(['still']), ['judge:gate' + n]: gateRepair, ['repair:gate' + n]: repairStub(CODE, [RUN_OK]) }))),
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2' + [2, 3, 4, 5, 6, 7, 8].map(n => ', judge:gate' + n + ', repair:gate' + n + ', gate' + (n + 1)).join(''), landed: false },
  { name: 'A9 a red gate beside a code finding, its tests-only repair answers the line', over: Object.assign({}, codeFinding, { gate: red(), 'repair:review': repairStub(TESTS_ONLY, [RUN_OK], [{ line: 1, test: RUN_OK.test }]) }),
    after: 'gather, gate, record, review, judge:review, repair:review, commit', landed: true, step1a: true },
  // The gate's judge may show that a red line is no fault (the study of 2026-12-23, section 8.8). Climb batch 43's gate was red
  // on one line, a count that a rung had lowered on purpose; its judge proved that no test was lost, had no such ruling, and
  // ordered a test that put the count back, and the second gate took an hour.
  { name: 'N1 a red count that the judge clears: the batch lands, nothing changed and nothing run again', over: { gate: red(['COUNT DOWN system/SystemJUTest 1122 -> 1121']), 'judge:gate': judge('land', { cleared: [{ line: 1, proof: 'the assertion stands in tests/Other.fss:12' }] }) },
    after: 'gather, gate, record, review, judge:gate, commit', landed: true, open: false, promptHas: { 'judge:gate': ['1. COUNT DOWN system/SystemJUTest 1122 -> 1121', 'Never order a change whose only use is to turn the gate green'], commit: ['the assertion stands in tests/Other.fss:12', '# judge-cleared'] } },
  { name: 'N2 the judge lands the batch without a word on one of two red lines: that line stands open', over: { gate: red(['COUNT DOWN x', 'CompilerJUTest: Foo failed']), 'judge:gate': judge('land', { cleared: [{ line: 1, proof: 'p' }] }) },
    after: 'gather, gate, record, review, judge:gate, commit', landed: true, open: true, promptHas: { commit: ['the gate was red on "CompilerJUTest: Foo failed"'] } },
  { name: 'N3 the judge clears one line and has a test repaired for the other: the repair answers that one alone, no second gate', over: { gate: red(['COUNT DOWN x', 'system-2/SystemJUTest: StubWalk']), 'judge:gate': judge('repair', { cleared: [{ line: 1, proof: 'p' }] }), 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 2, test: ONE_TEST }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true, promptLacks: { 'repair:gate': ['1. COUNT DOWN x'] } },
  { name: 'N4 as N3, the repair is of the compiler: the second gate is told of the cleared line, and is red on it all the same; the judge clears it again', over: { gate: red(['COUNT DOWN x', 'CompilerJUTest: Foo failed']), 'judge:gate': judge('repair', { cleared: [{ line: 1, proof: 'the proof' }] }), 'repair:gate': repairStub(CODE, [RUN_OK]), gate2: red(['COUNT DOWN x']), 'judge:gate2': judge('land', { cleared: [{ line: 1, proof: 'the proof' }] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, judge:gate2, commit', landed: true, open: false, promptHas: { gate2: ['"proof": "the proof"'], 'judge:gate2': ['the one after 1 repair(s)', '"repair": "gate"'] } },
  // What runs again after a repair: only what it can change (the study of 2026-12-23, section 8.8).
  { name: 'T1 a repair of one test: its own runs answer the red line, and nothing else runs', over: { gate: red(['system-2/SystemJUTest: StubWalk']), 'judge:gate': gateRepair, 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }], { countChanges: [{ suite: 'system-2/SystemJUTest', by: 1, why: 'StubWalk is new' }] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true, promptHas: { 'repair:gate': ['1. system-2/SystemJUTest: StubWalk', 'tools/after-repair/tests-reached.py'], commit: ['# after-gate', '# tests-after-gate', 'StubWalk is new'] } },
  { name: 'T2 a repair of the compiler: the whole gate runs again', over: { gate: red(['system-2/SystemJUTest: StubWalk']), 'judge:gate': gateRepair, 'repair:gate': repairStub(['ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java', ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'it changed what the gate reads and is no test file: ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java' },
  { name: 'T3 as T1, a test that imports the changed one was not run: the whole gate', over: { gate: red(), 'judge:gate': gateRepair, 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }], { reached: ['FILE\t' + ONE_TEST + '\tchanged\t3', 'walk\t' + ONE_TEST + '\tchanged', 'step7\t' + ONE_TEST + '\tchanged', 'walk\tProjectFortress/tests/Importer.fss\tuses StubWalk'] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'no passing run for walk ProjectFortress/tests/Importer.fss' },
  { name: 'T4 as T1, its compiled run fails: the whole gate, and that one red: the batch stops', over: { gate: red(), 'judge:gate': gateRepair, 'repair:gate': repairStub([ONE_TEST], [ONE_TEST_RUNS[0], Object.assign({}, ONE_TEST_RUNS[1], { verdict: 'fail' })], [{ line: 1, test: ONE_TEST }]), gate2: red(['still']) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, judge:gate2', landed: false },
  { name: 'T5 the ruling takes the red test away: nothing else runs', over: { gate: red(['compiler_tests/XXXStub: Saw wrong failure']), 'judge:gate': gateRepair, 'repair:gate': repairStub(WITHDRAWN, [], [{ line: 1, test: STUB_TEST }], GONE) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true },
  { name: 'T6 as T5, a second red line that nothing answers: the whole gate', over: { gate: red(['compiler_tests/XXXStub: Saw wrong failure', 'compiler_tests/XXXOther: Saw wrong failure']), 'judge:gate': gateRepair, 'repair:gate': repairStub(WITHDRAWN, [], [{ line: 1, test: STUB_TEST }], GONE) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'no passing run answers compiler_tests/XXXOther' },
  { name: 'T7 the review\'s repair changes a walk test and returns nothing of what it reaches: the whole gate', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['ProjectFortress/tests/XXXStubWalk.fss', REPAIR_RECORD], [], [], { reached: [] }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, logHas: 'no answer of tests-reached.py on ProjectFortress/tests/XXXStubWalk.fss' },
  { name: 'T8 the review\'s repair changes a start script under bin/: the whole gate', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['bin/fortress', REPAIR_RECORD], []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true },
  { name: 'T9 the review\'s repair respells a demo and runs it: nothing else runs', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['ProjectFortress/demos/trips.fss', REPAIR_RECORD], [{ how: 'demo', test: 'ProjectFortress/demos/trips.fss', verdict: 'pass', lines: 'demos: 1 run, 1 reached their end' }]) }),
    after: 'gather, gate, record, review, judge:review, repair:review, commit', landed: true, step1a: true },
  { name: 'T10 a red gate beside the review: its repair answers one line of two, the judge rules on the gate', over: Object.assign({}, codeFinding, { gate: red(['XXXStub.test: stub', 'another line']), 'repair:review': repairStub(TESTS_ONLY, [RUN_OK], [{ line: 1, test: STUB_TEST }]), 'judge:gate': gateRepair, 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 2, test: ONE_TEST }]) }),
    after: 'gather, gate, record, review, judge:review, repair:review, judge:gate, repair:gate, commit', landed: true, step1a: true, promptLacks: { 'repair:gate': ['1. XXXStub.test: stub'] } },
  // What the judge lets stand after a repair of code (the curator, 2026-12-24: "make the judge use common sense and run only what
  // changed after such repair in a gate").
  { name: 'J1 a repair of the code generator, the judge lets what runs under walk stand: the gate runs the rest again', over: { gate: red(['CompilerJUTest: Foo failed']), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN, []) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, open: false, logHas: 'These stand: testSystem (walk runs no code generator); testSpecData',
    promptHas: { 'judge:gate': ['## What runs again after the repair'], 'repair:gate': ['"step": "testSystem"'], gate2: ['GATE=gate2', AGAIN_BUT_WALK].concat(ON_WALK.map(k => stands(k, 'gate'))) }, promptLacks: { gate2: ['Red lines of the gate before'] } },
  { name: 'J2 as J1, the repair changed walk too and says so: testSystem and the demos run again', over: { gate: red(), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN.concat(WALK_CODE), [], [], { gateAgain: [{ step: 'testSystem', why: 'Evaluator.java' }, { step: 'demos', why: 'Evaluator.java' }] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, promptHas: { gate2: [stands('testSpecData', 'gate')] }, promptLacks: { gate2: [stands('testSystem', 'gate'), stands('demos', 'gate')] } },
  { name: 'J3 as J1, but two entries are missing and one gives no reason: these run again', over: { gate: red(), 'judge:gate': judge('repair', { gateAgain: [{ step: 'demos', again: false, why: 'walk runs no code generator' }, { step: 'testSystem', again: false, why: ' ' }] }), 'repair:gate': repairStub(CODEGEN, []) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, promptHas: { gate2: [stands('demos', 'gate'), ': testFast, testSystem, testSpecData, atomic,'] } },
  { name: 'J4 as J1, the repair changes a walk test too, and its run fails: testSystem runs again all the same', over: { gate: red(), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN.concat([ONE_TEST]), [Object.assign({}, ONE_TEST_RUNS[0], { verdict: 'fail' }), ONE_TEST_RUNS[1]]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, promptHas: { gate2: [stands('demos', 'gate')] }, promptLacks: { gate2: [stands('testSystem', 'gate')] } },
  { name: 'J5 as J1, the repair mends a walk test too, and its runs pass: testSystem stands, its red line answered; the landing is told of the walk run and its count, not of the one whose step ran again', over: { gate: red(['system-2/SystemJUTest: StubWalk', 'CompilerJUTest: Foo failed']), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN.concat([ONE_TEST]), ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }], { countChanges: [{ suite: 'system-2/SystemJUTest', by: 1, why: 'StubWalk is new' }, { suite: 'fast-compiler/CompilerJUTest', by: 1, why: 'counted again' }] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, step1a: true, promptHas: { gate2: ['a repair\'s own run answers', '"line": "system-2/SystemJUTest: StubWalk"', stands('testSystem', 'gate')], commit: ['StubWalk is new', '"how": "walk"'] }, promptLacks: { commit: ['counted again', '"how": "step7"'] } },
  { name: 'J6 two repairs, each with its ruling: a step that stood at the second gate stands at the third by the gate that it ran in', over: { gate: red(['one']), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN, []), gate2: () => Object.assign(red(['two'])(), { testedHead: 'def8888' }), 'judge:gate2': ruled(ON_WALK.concat(['atomic'])), 'repair:gate2': repairStub(CODEGEN, []) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, judge:gate2, repair:gate2, gate3, commit', landed: true, promptHas: { gate3: [stands('demos', 'gate'), '# stands\tatomic\tgate2\tdef8888\t'] } },
  { name: 'J7 the review\'s repair changes the code generator, and its judge lets what runs under walk stand', over: Object.assign({}, codeFinding, { 'judge:review': ruled(ON_WALK), 'repair:review': repairStub(CODEGEN, []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, promptHas: { 'gate:after-review': [AGAIN_BUT_WALK, stands('demos', 'gate')] } },
  { name: 'J8 as J7, but the record\'s writer changed what the gate reads as well, which no ruling covers: the whole gate', over: Object.assign({}, codeFinding, { 'judge:review': ruled(ON_WALK), 'repair:review': repairStub(CODEGEN, []), record: recordStub({ pathsOutsideExplorations: ['Library/List.fss'] }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, logHas: 'The whole gate runs again', promptLacks: { 'gate:after-review': ['# stands\t'] } },
  { name: 'J9 a repair of tests alone leaves a red line open, and its judge let every step stand: that cannot be, and the whole gate runs', over: { gate: red(['one', 'two']), 'judge:gate': ruled(STEPS), 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'the whole gate runs again: no passing run answers two', promptLacks: { gate2: ['# stands\t'] } },
  { name: 'J10 as J1, the first gate could not run beside the review\'s repair: the whole gate', over: Object.assign({}, codeFinding, { gate: () => gateStub({ green: false, stopped: true })(), 'judge:review': ruled(ON_WALK), 'repair:review': repairStub(CODEGEN, []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, promptLacks: { 'gate:after-review': ['# stands\t'] } },
  { name: 'J11 as J1, the repair adds a test file that no test reaches: the suites that read test files run again beside the rest, and what else runs under walk stands', over: { gate: red(), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub(CODEGEN.concat([LONELY]), [], [], { reached: ['FILE\t' + LONELY + '\tchanged\t0', 'NOT-A-TEST\t' + CODEGEN[0] + '\tno test file', 'NO-RUN\t' + LONELY + '\tno test reaches it'] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'no answer of tests-reached.py on ' + LONELY, promptHas: { gate2: [stands('testSpecData', 'gate'), stands('demos', 'gate')] }, promptLacks: { gate2: [stands('testSystem', 'gate')] } },
  { name: 'J12 a repair of a test and of the specification, which no step of the gate reads: nothing else runs', over: { gate: red(), 'judge:gate': gateRepair, 'repair:gate': repairStub([ONE_TEST].concat(SPEC_ONLY), ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true },
  { name: 'J13 as J12, tests-reached.py names a source that the repair left out of its paths: a gate runs', over: { gate: red(), 'judge:gate': ruled(ON_WALK), 'repair:gate': repairStub([ONE_TEST], ONE_TEST_RUNS, [{ line: 1, test: ONE_TEST }], { reached: ['FILE\t' + ONE_TEST + '\tchanged\t2', 'NOT-A-TEST\t' + CODEGEN[0] + '\tno test file'] }) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, step1a: true, logHas: 'it changed what the gate reads and is no test file: ' + CODEGEN[0], promptHas: { gate2: [stands('testSystem', 'gate')] } },
  { name: 'A11 the review repair returns nothing three times: lands, its finding listed', over: Object.assign({}, codeFinding, { 'repair:review': nul }),
    after: 'gather, gate, record, review, judge:review, repair:review, repair:review:attempt2, repair:review:attempt3, gate:after-review, commit', landed: true, items: ['review-unrepaired.1'] },
  { name: 'A13 the review returns nothing three times: lands on its gate, listed', over: { review: nul },
    after: 'gather, gate, record, review, review:attempt2, review:attempt3, commit', landed: true, items: ['review-missing.1'] },
  { name: 'A14 the review fixes a test file itself: the gate runs again', over: { review: review({ pathsOutsideExplorations: ['ProjectFortress/compiler_tests/Foo.fss'], fixed: ['Foo.fss'] }) },
    after: 'gather, gate, record, review, gate:after-review, commit', landed: true },
  { name: 'A15 routed and code findings, the judge rules land', over: { review: review({ approved: false, blockingCode: ['c'], routed: ['r1', 'r2'] }), 'judge:review': () => ({ decision: 'land', forCurator: [], instructions: ['1. step'], ruling: 'r', kind: 'review', summary: 's' }) },
    after: 'gather, gate, record, review, judge:review, commit', landed: true, items: ['review-routed.1', 'review-routed.2', 'judge-review-land.1'] },
  { name: 'A17 the merged code does not build: no gate starts', over: { gather: gatherStub({ built: false }) }, after: 'gather', landed: false, logHas: 'Gather stopped' },
  { name: 'E1 the record\'s writer returns nothing three times: the gate comes to its end, and the run stops with nothing pushed', over: { record: nul },
    after: 'gather, gate, record, record:attempt2, record:attempt3', halts: 'record' },
  { name: 'E2 the record\'s writer changed a file that the gate reads: the whole gate runs again', over: { record: recordStub({ pathsOutsideExplorations: ['Specification/basic/types.tex', 'explorations/compile-ladder/gate/suite-compiled.tsv'] }) },
    after: 'gather, gate, record, review, gate:after-review, commit', landed: true, logHas: 'The whole gate runs again: the record or the review\'s corrections touched what the gate reads: explorations/compile-ladder/gate/suite-compiled.tsv' },
  { name: 'E3 the record corrects the specification\'s text beside the gate: nothing runs again, and the landing is told', over: { record: recordStub({ pathsOutsideExplorations: ['Specification/basic/types.tex'] }) },
    after: 'gather, gate, record, review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/basic/types.tex' },
  { name: 'A16 the gather is unresolved', over: { gather: gatherStub({ unresolved: true }) }, after: 'gather', landed: false },
  { name: 'A20 the gate cannot run', over: { gate: () => ({ green: false, failing: [], stopped: true, countsDown: [], summary: 's' }) }, after: 'gather, gate, record, review', landed: false },
  { name: 'D1 a code finding whose repair changes only the specification\'s text: no second gate, recorded beside it', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['Specification/appendices/changes.tex', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md'], []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/appendices/changes.tex' },
  { name: 'D2 the repair changes a library source: the gate runs again', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['Library/CompilerLibrary.fss'], []) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true },
  { name: 'D4 the review\'s corrections touch the specification\'s text and, against its brief, the skill: the gate stands, the text recorded beside it, the skill path listed', over: { review: review({ pathsOutsideExplorations: ['Specification/basic/types.tex', SKILL_PATH], fixed: ['types.tex'], headBefore: 'h1', headAfter: 'h2' }), commit: commitStub({ skillTouched: [SKILL_PATH] }) },
    after: 'gather, gate, record, review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/basic/types.tex', notIn1a: '.claude/', items: ['skill-touched.1'] },
  { name: 'D5 the review\'s repair changes only the specification\'s text and keeps its build: the commit stage takes it first, by its commit, then the gather\'s', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(SPEC_ONLY, [], [], { headAfter: 'def4567' }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/appendices/changes.tex',
    promptHas: { 'repair:review': ['tmp/repair-$KIND/fortress-batch-$BATCH.pdf'], commit: ['- tmp/repair-review/fortress-batch-0.pdf, on the text of def4567\n- tmp/gather/fortress-batch-0.pdf, on the text of '] } },
  { name: 'D6 as D5, the repair does not land: the commit stage takes only the gather\'s build', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(SPEC_ONLY, [], [], { headAfter: 'def4567', landed: false }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, commit', landed: true, step1a: true, items: ['review-unrepaired.1'],
    promptLacks: { commit: ['tmp/repair-review/'] } },
  // climb batch 38's review, finding 2 and process finding 5: a row a repair on the merged tree fixed, which ledger.py close
  // cannot close in the repair's own commit, is closed by the commit stage after it, with the repair's commit.
  { name: 'D7 the review\'s repair fixes a row and returns it owed: the commit stage closes it with the repair\'s commit', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK], [], { headAfter: 'def4567', rowsOwed: [{ row: 1285, test: 'XXXGenericMethodBoundsInheritedNoMeetCompiled' }] }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true,
    promptHas: { 'repair:review': ['Return it in `rowsOwed`'], commit: ['## Rows that a repair fixed', 'ledger.py close 1285 --commit def4567 --test "XXXGenericMethodBoundsInheritedNoMeetCompiled"', 'ledger.py landing-check $BASE'] } },
  { name: 'D8 as D7, the repair does not land: no row closed', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK], [], { headAfter: 'def4567', landed: false, rowsOwed: [{ row: 1285, test: 'XXXStub' }] }) }),
    after: 'gather, gate, record, review, judge:review, repair:review, gate:after-review, commit', landed: true, items: ['review-unrepaired.1'],
    promptLacks: { commit: ['## Rows that a repair fixed', 'close 1285'] } },
  // A repair of one stage's own tools runs that stage, and nothing else runs (climb batch 38's gate repair changed only such
  // tools, and the whole gate ran again, 54 minutes).
  { name: 'G3 the gate red on a fault of the count\'s tool, the repair mends it and runs the stage: nothing else runs', over: { gate: red([COUNT_RED]), 'judge:gate': gateRepair, 'repair:gate': repairStub(COUNT_TOOLS, [COUNT_RUN_OK], [{ line: 1, test: 'checker count' }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true },
  { name: 'G4 as G3, the repair returns no run of the stage: the whole gate', over: { gate: red([COUNT_RED]), 'judge:gate': gateRepair, 'repair:gate': repairStub(COUNT_TOOLS, []) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'it changed the tools of checker count and returned no passing run of it' },
  { name: 'G5 the gate red on a finding of the class check that the base has too, the repair gives it its row and its line, and runs the stage: nothing else runs', over: { gate: red([CLASS_NEW]), 'judge:gate': gateRepair, 'repair:gate': repairStub(CLASS_KNOWN, [CLASS_RUN_OK], [{ line: 1, test: 'class check' }]) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, commit', landed: true, step1a: true, promptHas: { 'judge:gate': ['A line NEW of the class check'], 'repair:gate': ['three parts, `suites`, `models` and `step7`'] } },
  { name: 'G6 as G5, the repair returns no run of the stage: the whole gate', over: { gate: red([CLASS_NEW]), 'judge:gate': gateRepair, 'repair:gate': repairStub(CLASS_KNOWN, []) },
    after: 'gather, gate, record, review, judge:gate, repair:gate, gate2, commit', landed: true, logHas: 'it changed the tools of class check and returned no passing run of it' },
  { name: 'B1 launched without args.baseBuild', over: {}, args: { base: 'BASE' }, agents: '', threwWith: 'args.baseBuild is required' },
  { name: 'L1 the weekly limit as a null from the second rung\'s skeptic on', over: {}, limitAt: 'skeptic:S1', limitAs: 'null',
    agentsPrefix: 'disk, rung:S0, skeptic:S0, rung:S1, skeptic:S1, skeptic:S1:attempt2, skeptic:S1:attempt3', halts: 'skeptic:S1' },
  { name: 'L2 a usage limit thrown at a skeptic: no second attempt', over: {}, limitAt: 'skeptic:S1', limitAs: 'throw',
    agentsPrefix: 'disk, rung:S0, skeptic:S0, rung:S1, skeptic:S1', halts: 'skeptic:S1' },
  { name: 'L3 a usage limit thrown at the gate, beside the review', over: {}, limitAt: 'gate', limitAs: 'throw', after: 'gather, gate, record', halts: 'gate' },
  { name: 'A19 the first worker returns nothing three times: the run stops', over: { 'rung:S0': nul }, agentsPrefix: 'disk, rung:S0, rung:S0:attempt2, rung:S0:attempt3', halts: 'rung:S0' },
  // The journal fallback removed on 2026-12-08: a branch that lacks the worker's REPORT.md is a fault of the rung, which
  // the script reports as it reports a worker that returned nothing (A19), and no stage composes the file.
  { name: 'W1 R0\'s branch lacks REPORT.md at its worker\'s head: a fault of the rung, read as a worker that returned nothing; the worker runs again as attempt 2, told to write it, the skeptic after it finds both files, and the rung lands',
    over: { 'skeptic:R0': reportMissing, 'skeptic:R0:attempt2': skeptic() },
    agentsHas: ['rung:R0:attempt2', 'skeptic:R0:attempt2'], agentsLack: ['rung:R0:attempt3', 'judge:R0', 'repair:R0'], after: 'gather, gate, record, review, commit', landed: true, states: { R0: 'approved' },
    logHas: 'REPORT.md missing from its branch at the worker\'s head, abc1234: a fault of the rung, read as a worker that returned nothing; rung:' + R(0) + ' runs again as attempt 2 of 3',
    promptHas: { ['rung:' + R(0) + ':attempt2']: ['You are attempt 2 of 3 at the role rung:' + R(0), 'its branch lacked REPORT.md at its head, as its skeptic found', 'Write each file that is missing'] } },
  { name: 'W2 as W1, the branch lacks REPORT.md after each of the worker\'s three attempts: the run stops, nothing decided, and names a new launch', over: { 'skeptic:R0': reportMissing },
    agentsHas: ['rung:R0:attempt2', 'skeptic:R0:attempt2', 'rung:R0:attempt3', 'skeptic:R0:attempt3'], agentsLack: ['rung:R0:attempt4', 'judge:R0'], halts: 'rung:R0',
    logHas: 'a new launch, not resumeFromRunId, which would return the skeptic\'s finding from the journal' },
  { name: 'W3 the gather finds a rung\'s record.md missing on its branch: logged as a fault of the rung, composed by no stage, the batch lands', over: { gather: gatherStub({ filesMissing: [R(1) + ': record.md'] }) },
    after: 'gather, gate, record, review, commit', landed: true, logHas: 'each a fault of its rung and composed by no stage: ' + R(1) + ': record.md',
    promptHas: { gather: ['name it in `filesMissing`, and write none yourself'] } },
]

// landsOnlyWith: a scenario that drops or stops a rung expects every rung that lands only with it, in the
// closure, withheld (the script's applyLandsOnlyWith); and where no rung is left to land, nothing gathered.
const NEEDS = {}
for (const id of IDS) {
  const m = new RegExp('^const \\w+ = \\{ id: \'' + id + '\'[\\s\\S]*?(?=^const |^\\]|$(?![\\s\\S]))', 'm').exec(orig)
  const lw = m && /landsOnlyWith: \[([^\]]*)\]/.exec(m[0])
  NEEDS[id] = lw ? lw[1].split(',').map(s => s.trim().replace(/^["']|["']$/g, '')).filter(Boolean) : []
}
for (const sc of SCEN) {
  if (!sc.states) continue
  const gone = new Set(Object.entries(sc.states).filter(([, st]) => st === 'dropped' || st === 'stopped').map(([k]) => subst(k)))
  const withheld = new Set()
  for (let moved = true; moved;) {
    moved = false
    for (const id of IDS) if (!gone.has(id) && !withheld.has(id) && NEEDS[id].some(n => gone.has(n) || withheld.has(n))) { withheld.add(id); moved = true }
  }
  if (!withheld.size) continue
  for (const id of withheld) sc.states[id] = 'withheld'
  if (IDS.every(id => gone.has(id) || withheld.has(id))) { sc.after = ''; sc.landed = false; delete sc.states }
  sc.name += ' (with ' + [...withheld].join(', ') + ' withheld by landsOnlyWith)'
}

let SCATTER_IDS = []
const subst2 =(s) => subst(s).replace(/\bS(\d)\b/g, (m, d) => SCATTER_IDS[Number(d)])

// An agent's time, in turns of the event loop: the gate runs longer than the record and the review together, as it does.
const turnsOf = (label) => /^gate/.test(label) ? 40 : /^(record|review)/.test(label) ? 6 : /^(rung|skeptic)/.test(label) ? 3 : 1
const turns = async (n) => { for (let i = 0; i < n; i++) await new Promise(res => setImmediate(res)) }
const never = () => new Promise(() => {})

// The journal knows a call by a key, which takes in its message, its options and the calls before it. Two trials and the journals
// of thirteen resumed runs show how (reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md, section 9). In the main
// line of the script "before it" means every earlier call, finished or not. In the pipeline each item has a line of its own,
// which begins with what was called before the pipeline: skeptics that ended in another order than their rungs were called
// in came back all the same. The arguments of the run are no part of a key, but what they change in a message is.
// A call whose key the journal holds with a result comes back at once. One that had started and not ended goes on, as the
// same agent, from its own transcript (goesOn): it has read its files and does not see a correction of them by itself.
const { AsyncLocalStorage } = require('async_hooks')
const line = new AsyncLocalStorage()
const branch = (f) => line.run({ before: line.getStore().before }, f)
function mkAgent(sc, calls, journal, replay) {
  return async (prompt, opts) => {
    const L = opts.label, at = line.getStore()
    const key = at.before = crypto.createHash('sha256').update(at.before + '\0' + prompt + '\0' + JSON.stringify(opts)).digest('hex').slice(0, 16)
    if (sc.killed && !replay) return never()
    const call = { label: L, prompt: whole(prompt), raw: prompt, opts, from: sc.clock = (sc.clock || 0) + 1, to: Infinity }
    calls.push(call)
    if (journal && !journal.has(key)) journal.set(key, { started: L })
    const kept = replay && replay.get(key)
    if (kept && 'result' in kept) { call.fromJournal = true; call.to = call.from; return JSON.parse(JSON.stringify(kept.result)) }
    call.goesOn = !!kept
    if (sc.killAt && L === subst2(sc.killAt) && !replay) { sc.killed = true; return never() }   // a process stop while this agent runs
    const r = await answer(sc, L, prompt, replay)
    await turns(turnsOf(L))
    if (sc.killed && !replay) return never()       // the stop ends every agent that is at work
    call.to = sc.clock = sc.clock + 1
    if (journal && r !== null && r !== undefined) journal.set(key, { started: L, result: JSON.parse(JSON.stringify(r)) })
    return r
  }
}
function answer(sc, L, prompt, replay) {
    const lim = sc.limitAt && subst2(sc.limitAt)
    if (lim && !replay && (L === lim || L.startsWith(lim + ':'))) sc.limited = true
    if (sc.limited && !replay) {
      if (sc.limitAs === 'throw') throw new Error(LIMIT_MESSAGE)
      return null
    }
    const over = sc.overResolved
    let r
    if (over[L]) r = over[L]()
    else if (/:attempt\d$/.test(L) && over[L.replace(/:attempt\d$/, '')]) r = over[L.replace(/:attempt\d$/, '')]()
    else if (/^disk(:attempt\d)?$/.test(L)) r = { dfOutput: DF_OK }
    else if (/^repair:(review|gate)/.test(L)) r = repairStub([], [])()
    else if (/^(rung|resume|repair):/.test(L)) r = worker()()
    else if (L.startsWith('judge:')) r = judge('stop')()
    else if (L.startsWith('skeptic')) r = skeptic()()
    else if (L === 'gather') r = gatherStub()()
    else if (L.startsWith('record')) r = recordStub()()
    else if (L.startsWith('gate')) r = gateStub()()
    else if (L.startsWith('review')) r = review({})()
    else if (L.startsWith('commit')) r = commitStub()()
    else r = {}
    return r
}

// The stubbed pipeline runs one item at a time, each through all its stages, and drops to null an item
// whose stage throws, as the harness's does.
const stagesOf = async (it, stages) => {
  let v
  try { for (const [i, st] of stages.entries()) v = await (i ? st(v, it) : st(it)) } catch (e) { v = null }
  return v
}
const together = (items, ...stages) => Promise.all(items.map(it => branch(() => stagesOf(it, stages))))   // as the harness runs them
const pipeline = async (items, ...stages) => {
  const out = []
  for (const it of items) out.push(await branch(() => stagesOf(it, stages)))
  return out
}

async function run(sc, journal, replay, text) {
  const calls = [], logs = []
  sc.overResolved = Object.fromEntries(Object.entries(sc.over || {}).map(([k, v]) => [subst2(k), v]))
  const agent = mkAgent(sc, calls, journal, replay)
  let result, threw = null
  try {
    const pr = line.run({ before: 'root' }, () => new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'log', text || body)(sc.args || { base: 'BASE', baseBuild: BASE_BUILD }, agent, sc.together ? together : pipeline, null, (s) => logs.push(String(s))))
    result = await Promise.race([pr, new Promise(res => setTimeout(() => res(sc.killed ? '__STOPPED__' : '__HUNG__'), 600))])
    if (result === '__STOPPED__') { threw = new Error('process stopped in the ' + sc.killAt + ' stage'); result = null }
    else if (result === '__HUNG__') { threw = new Error('the run did not finish (a stall)'); result = null }
  } catch (e) { threw = e }
  return { result, calls, logs, threw }
}

const HALT_TEXT = /nothing decided/i
const MAIN_TREE_LABEL = /^(gather|record|review|judge:(review|gate\d*)|repair:(review|gate\d*)|gate|commit)/
const SCATTER_LABEL = /^(disk|rung|skeptic|resume|repair:(?!review|gate)|judge:(?!review|gate))/
// What the three quick programs print when all pass (MicroGptFlatQuick.fss:57, MicroGptAplQuick.fss:59, run-c5/fable/check/MicroGptQuick.fss:81).
const MG_PASS = 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=31\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=33\nVERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS\nrc=0 secs=112'
const PERSON = /Pavol/g
const PLAN_HEADING = /Pavol\\?'s answers, in the order they are needed/g

// What runs beside what: in the main tree nothing but the gate with the record, the review or its judge, so that no two
// agents ever commit there at once; and no agent of the main tree beside a rung's.
const MAY = (a, b) => /^gate/.test(a) && /^(record|review|judge:review)/.test(b)
const overlap = (a, b) => a.from < b.to && b.from < a.to
function besideOf(calls) {
  const probs = [], live = calls.filter(c => !c.fromJournal)
  live.forEach((a, i) => live.slice(i + 1).forEach(b => {
    const main = [a, b].filter(c => MAIN_TREE_LABEL.test(c.label)).length
    if (main && overlap(a, b) && !(MAY(a.label, b.label) || MAY(b.label, a.label))) probs.push(a.label + ' and ' + b.label + ' run at once')
  }))
  return probs
}
// The most agents of the rungs at work at once.
const mostAtOnce = (calls) => Math.max(0, ...calls.filter(c => !c.fromJournal && /^(rung|skeptic|resume|judge|repair):/.test(c.label)).map(c => calls.filter(d => !d.fromJournal && /^(rung|skeptic|resume|judge|repair):/.test(d.label) && d.from <= c.from && c.from < d.to).length))

function check(sc, out) {
  const { result, calls, logs, threw } = out
  const probs = []
  const labels = calls.map(c => c.label)
  const after = labels.filter(l => !SCATTER_LABEL.test(l)).join(', ')
  const commit = calls.find(c => c.label === 'commit')
  probs.push(...besideOf(calls))
  if (sc.threwWith) {
    if (!threw || threw.message.indexOf(sc.threwWith) < 0) probs.push('expected the script to refuse to start with "' + sc.threwWith + '": ' + (threw ? threw.message.slice(0, 200) : 'it did not'))
  } else if (sc.halts) {
    const h = subst2(sc.halts)
    if (!threw) probs.push('the run did not stop')
    else if (!HALT_TEXT.test(threw.message) || threw.message.indexOf(h) < 0 || threw.message.indexOf('resumeFromRunId') < 0) probs.push('stopped with an error that does not name ' + h + ', say nothing was decided and name resumeFromRunId: ' + threw.message.slice(0, 200))
    if (labels.includes('gather') && !/^gather/.test(sc.after || '')) probs.push('the gather ran')
    if (logs.some(l => /\(dropped\)|takes its path for a dead agent/.test(l))) probs.push('a log line reads an empty agent as a decision')
  } else if (threw) probs.push('THREW ' + threw.message.slice(0, 300))
  if (sc.after !== undefined && after !== sc.after) probs.push('agents after the scatter: ' + (after || '(none)') + ' (expected ' + (sc.after || '(none)') + ')')
  if (sc.agents !== undefined && labels.join(', ') !== sc.agents) probs.push('agents: ' + labels.join(', ') + ' (expected ' + sc.agents + ')')
  if (sc.agentsPrefix !== undefined && labels.join(', ') !== subst2(sc.agentsPrefix)) probs.push('agents: ' + labels.join(', ') + ' (expected ' + subst2(sc.agentsPrefix) + ')')
  for (const a of (sc.agentsHas || [])) if (!labels.includes(subst(a))) probs.push('no agent ' + subst(a))
  for (const a of (sc.agentsLack || [])) if (labels.includes(subst(a))) probs.push('an agent ' + subst(a) + ' ran')
  for (const [l, ts] of Object.entries(sc.promptHas || {})) { const c = calls.find(x => x.label === l); for (const t of ts) if (!c || c.prompt.indexOf(t) < 0) probs.push(l + '\'s brief lacks ' + JSON.stringify(t)) }
  for (const [l, ts] of Object.entries(sc.promptLacks || {})) { const c = calls.find(x => x.label === l); for (const t of ts) if (c && c.prompt.indexOf(t) >= 0) probs.push(l + '\'s brief holds ' + JSON.stringify(t)) }
  if (sc.landed !== undefined && (!result || !!result.landed !== sc.landed)) probs.push('landed ' + (result && result.landed) + ' (expected ' + sc.landed + ')')
  if (sc.open !== undefined && result && !!(result.openPoints || []).length !== sc.open) probs.push('openPoints ' + JSON.stringify(result.openPoints) + ' (expected ' + (sc.open ? 'some' : 'none') + ')')
  if (commit && /Each of these came after the gate's run/.test(commit.raw) !== !!sc.step1a) probs.push('what was done after the gate ' + (sc.step1a ? 'is not' : 'is') + ' in the landing\'s message')
  if (sc.ungatedIn1a && !(commit && commit.raw.indexOf(sc.ungatedIn1a) >= 0)) probs.push('the landing\'s message does not hold ' + sc.ungatedIn1a)
  if (sc.notIn1a && commit && /"paths": \[[^\]]*\.claude\//.test(commit.raw)) probs.push('the landing\'s message holds ' + sc.notIn1a + ' as a path changed after the gate')
  if (labels.some(l => /^coldread/.test(l))) probs.push('a cold reader ran: the batch writes no skill text, and the cold read follows the skill writer after the landing')
  if (sc.states) for (const [k, st] of Object.entries(sc.states)) {
    const r = (result && result.rungs || []).find(x => x.rung === subst(k))
    if (!r || r.state !== st) probs.push(subst(k) + ' state ' + (r && r.state) + ' (expected ' + st + ')')
  }
  if (sc.notLanded) { const g = calls.find(c => c.label === 'record'); for (const k of sc.notLanded) if (!g || g.prompt.indexOf('"rung": "' + subst(k) + '"') < 0 || g.prompt.indexOf('Not landed') < 0) probs.push('the record\'s prompt does not fold ' + subst(k) + ' as not landed') }
  if (sc.items) { const ids = (result && result.forCurator || []).map(i => i.id); for (const id of sc.items) if (!ids.includes(subst(id))) probs.push('item ' + subst(id) + ' not in the result (' + ids.join(', ') + ')') }
  if (sc.itemsLack) { const ids = (result && result.forCurator || []).map(i => i.id); for (const id of sc.itemsLack) if (ids.includes(subst(id))) probs.push('item ' + subst(id) + ' is in the result, where it should not be') }
  for (const [id, v] of Object.entries(sc.inPlan || {})) { const it = (result && result.forCurator || []).find(i => i.id === subst(id)); if (!it || !!it.inPlan !== v) probs.push('item ' + subst(id) + ' routed ' + (it && it.inPlan) + ' (expected ' + v + ')') }
  for (const [id, t] of Object.entries(sc.itemText || {})) { const it = (result && result.forCurator || []).find(i => i.id === subst(id)); if (!it || String(it.text).indexOf(t) < 0) probs.push('item ' + subst(id) + ' does not say ' + JSON.stringify(t) + ': ' + JSON.stringify(it && it.text)) }
  if (sc.logHas && !logs.some(l => l.indexOf(sc.logHas) >= 0)) probs.push('no log line says ' + JSON.stringify(sc.logHas))
  for (const [k, want] of Object.entries(sc.checking || {})) {
    const got = result && result.checking && result.checking[subst(k)]
    for (const [f, v] of Object.entries(want)) if (!got || JSON.stringify(got[f]) !== JSON.stringify(v)) probs.push('the result\'s checking.' + subst(k) + '.' + f + ' is ' + JSON.stringify(got && got[f]) + ' (expected ' + JSON.stringify(v) + ')')
  }
  if (sc.kills && JSON.stringify(result && result.killedBySystem) !== JSON.stringify(sc.kills)) probs.push('the kills told: ' + JSON.stringify(result && result.killedBySystem))
  if (sc.gateJudgeTier) { const j = calls.find(c => c.label === 'judge:gate'); if (!j || String(j.opts.model) !== sc.gateJudgeTier) probs.push('judge:gate model ' + (j && j.opts.model) + ' (expected ' + sc.gateJudgeTier + ')') }
  if (sc.specData !== undefined && JOINS.length) {
    const g = calls.find(c => c.label === 'gate')
    const runs = !!(g && /testSpecData: run it: rung \S+ brings it/.test(g.raw))
    if (runs !== sc.specData) probs.push('the gate ' + (runs ? 'runs' : 'does not run') + ' testSpecData (expected ' + sc.specData + ')')
  }
  if (sc.contestedBrief) {
    const s = calls.find(c => c.label === 'skeptic:' + subst(sc.contestedBrief)), j = calls.find(c => c.label === 'judge:' + subst(sc.contestedBrief))
    if (!j || j.prompt.indexOf('git revert --no-edit') < 0 || j.raw.indexOf('"workerArgument"') < 0) probs.push('the contested judge\'s brief lacks the revert or the contested fixes')
    if (s && j && j.prompt.length >= s.prompt.length) probs.push('the contested judge\'s brief, ' + j.prompt.length + ' characters, is not shorter than its skeptic\'s, ' + s.prompt.length)
  }
  // Every brief: the message, and with its files.
  for (const c of calls) {
    const p = c.prompt, raw = c.raw
    const m = /.{0,60}((?<!\bis )\bundefined\b(?! name)|\[object Object\]|(?:[:=]\s*|\bis\s+)NaN\b|\bNaN\s+(?:minutes|min|tokens|K|M)\b).{0,60}/.exec(raw)   // a templating slip. The manifest's own text may speak of an undefined name or of the value NaN in prose.
    if (m) probs.push(c.label + '\'s message holds: ' + JSON.stringify(m[0]))
    const persons = (p.replace(PLAN_HEADING, '').match(PERSON) || []).length
    if (persons) probs.push(c.label + ' names the curator by name ' + persons + ' time(s) outside PLAN.md\'s heading')
    if (/\.claude\/skills\//.test(p)) probs.push(c.label + ' names a path of the skills')
    if (/^disk/.test(c.label)) { if (raw.indexOf('df -P /home/user') < 0) probs.push(c.label + ' does not run df -P /home/user') ; continue }
    // Its files are there, every-role.md first, main-tree.md for each role in the main tree and for no other.
    if (!/\/home\/user\/fortress\/explorations\/coordinator\/tools\/wait\.sh <log>/.test(raw) || /wait_for \(\)|sleep 5|while !/.test(p)) probs.push(c.label + '\'s brief does not name wait.sh, or holds a waiting program of its own')
    if (/\b(lanes?|at a time|at most \d+ of their agents)\b/i.test(raw.split('## This batch')[0]) || /of their agents/.test(raw)) probs.push(c.label + '\'s message says how many agents run at once')
    const files = filesOf(raw)
    const gone = files.filter(f => !roleText[f])
    if (files[0] !== 'every-role.md' || files.length < 2 || gone.length) probs.push(c.label + '\'s files: ' + files.join(', ') + (gone.length ? '; missing: ' + gone.join(', ') : ''))
    if (files.includes('main-tree.md') !== MAIN_TREE_LABEL.test(c.label)) probs.push(c.label + (files.includes('main-tree.md') ? ' has' : ' lacks') + ' main-tree.md')
    if (!files.slice(1).some(f => /earlier launch/.test(roleText[f] || ''))) probs.push(c.label + '\'s files do not say how it knows what an earlier launch left')
    // Each name that its files use is given by the message's export line, or set in the file itself.
    const given = new Set((/^ {4}export (.*)$/m.exec(raw) || ['', ''])[1].match(/\b[A-Z_]+(?==)/g) || [])
    for (const f of files) {
      const own = new Set(((roleText[f] || '').match(/(?:^|[\s;(])[A-Z][A-Z_]*(?==)/gm) || []).map(x => x.trim().replace(/^[;(]/, '').trim()))
      for (const n of new Set((roleText[f] || '').match(/\$[A-Z][A-Z_]*/g) || [])) if (!given.has(n.slice(1)) && !own.has(n.slice(1)) && n !== '$PWD') probs.push(c.label + ': ' + f + ' uses ' + n + ', which the message does not give')
    }
    if (/^(rung|resume|repair):/.test(c.label) && !/^repair:(review|gate)/.test(c.label)) {
      if (raw.indexOf('facts-extract.sh') < 0 || raw.indexOf('## The section of the batch\'s record') < 0) probs.push(c.label + ' lacks its briefing or its section')
      if (/^repair:/.test(c.label) !== (raw.indexOf('You repair:') >= 0) || /^resume:/.test(c.label) !== (raw.indexOf('You go on after a stop') >= 0)) probs.push(c.label + '\'s message does not say what it is called for')
    }
    if (c.label === 'commit') {
      const from = sc.commitFrom || HEAD_BEFORE
      if (!new RegExp(' FROM=' + from + '\\b').test(raw)) probs.push('the landing does not read the batch\'s own commits from ' + from)
    }
    if (c.label === 'record' && raw.indexOf('"pointsToReport":') < 0) probs.push('the record\'s message lacks the rungs\' points to report')
  }
  return probs
}

;(async () => {
  // The scatter order, from a plain run: the order of the rung: labels.
  const plain = await run({ name: 'order', over: {} })
  SCATTER_IDS = plain.calls.filter(c => /^rung:/.test(c.label)).map(c => c.label.split(':')[1])
  if (SIZES_DIR) return sizes(SIZES_DIR)
  for (const sc of SCEN) {
    const o = await run(sc)
    if (DUMP_DIR) {
      fs.mkdirSync(DUMP_DIR, { recursive: true })
      for (const c of o.calls) for (const [end, text] of [['.txt', c.prompt], ['.message.txt', c.raw]]) fs.writeFileSync(path.join(DUMP_DIR, sc.name.split(' ')[0] + '--' + c.label.replace(/[^A-Za-z0-9-]+/g, '_') + end), text)
    }
    const probs = check(sc, o)
    const ids = (o.result && o.result.forCurator || []).map(i => i.id)
    const what = o.threw ? 'stopped: ' + o.threw.message.slice(0, 120) : 'landed ' + (o.result && o.result.landed) + (o.result && (o.result.openPoints || []).length ? '; points open' : '') + (ids.length ? '; items ' + ids.join(', ') : '')
    say(!probs.length, sc.name + ': ' + (o.calls.map(c => c.label).filter(l => !SCATTER_LABEL.test(l)).join(', ') || '(no stage after the scatter)') + '; ' + what + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // The script's own manifest, once, every agent approving; or, where no batch stands in the script, that it does not start.
  if (/^const RUNGS = \[\]$/m.test(given)) {
    const o = await run({ name: 'own', over: {} }, null, null, given.replace(/^export const meta/m, 'const meta'))
    say(!!o.threw && /no batch stands in this script/.test(o.threw.message) && !o.calls.length, 'no batch stands in the script: it does not start')
  } else {
    const ids = ((given.match(/^const RUNGS = \[([^\]]*)\]/m) || [])[1] || '').split(',').map(x => x.trim()).filter(Boolean)
      .map(e => (given.match(new RegExp('^const ' + e + ' = \\{ id: \'([A-Za-z0-9]+)\'', 'm')) || [])[1])
    const o = await run({ name: 'own', over: {} }, null, null, given.replace(/^export const meta/m, 'const meta'))
    const probs = check({ name: 'own', after: 'gather, gate, record, review, commit', landed: true, own: true }, o)
    if (o.calls.filter(c => /^rung:/.test(c.label)).map(c => c.label.slice(5)).sort().join() !== ids.slice().sort().join()) probs.push('its rungs did not all run')
    say(ids.length > 0 && !probs.length, 'the script\'s own manifest, rungs ' + ids.join(', ') + ', every agent approving' + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // Q3: a finished patch whose section does not say what its probe left to run: refused before anything starts.
  {
    const o = await run({ name: 'Q3', over: {} }, null, null, body.replace('**Checks left.** The count.', ''))
    const probs = o.threw && /section does not name a paragraph "\*\*Checks left\.\*\*"/.test(o.threw.message) && !o.calls.length ? [] : ['not refused: ' + (o.threw && o.threw.message)]
    say(!probs.length, 'Q3 a finished patch whose section lacks "Checks left": the script refuses to start' + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // ST1 to ST3: finished patches that were merged one on another before the launch (stackedOn): FD stands on FC. Each works
  // from its own start, and the gather learns the stack, also what of it stays out.
  {
    const START = 'a'.repeat(40)
    const stacked = body.replace("section: '**Wrong today.** FC writes a field.'", "finishedPatch: true, section: 'The patch 1-code.patch of explorations/fixture/REPORT.md. **Checks left.** None.'")
      .replace('landsOnlyWith: ["FA"], finishedPatch: true,', "finishedPatch: true, stackedOn: { start: '" + START + "', rungs: ['FC'] },")
    const raw = (o, l) => (o.calls.find(c => c.label === l) || { raw: '' }).raw
    const k1 = await run({ name: 'ST1', over: {} }, null, null, stacked)
    const probs = []
    for (const l of ['rung:FD', 'skeptic:FD']) if (raw(k1, l).indexOf('BASE=' + START + ' ') < 0 || raw(k1, l).indexOf('## What your tree holds already') < 0) probs.push(l + ' does not start at its own commit')
    for (const l of ['rung:FC', 'skeptic:FC', 'gather', 'record', 'gate']) if (raw(k1, l).indexOf('BASE=BASE ') < 0) probs.push(l + ' does not have the batch\'s base')
    if (raw(k1, 'gather').indexOf('- FC, wip/rung-fixture-state, starts at BASE\n- FD, wip/rung-fixture-tied, starts at ' + START + '\n') < 0) probs.push('the gather is not told the stack')
    if (!k1.result || !k1.result.landed) probs.push('did not land')
    say(!probs.length, 'ST1 a stack of finished patches: each rung works from its own start, and the gather is told the stack' + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
    const k2 = await run({ name: 'ST2', over: { 'skeptic:FC': skeptic({ verdict: 'refused', refusalReason: 'stub' }), 'judge:FC': judge('drop') } }, null, null, stacked)
    const st = Object.fromEntries((k2.result && k2.result.rungs || []).map(r => [r.rung, r.state]))
    say(st.FC === 'dropped' && st.FD === 'approved' && raw(k2, 'gather').indexOf('- FC, wip/rung-fixture-state, starts at BASE: NOT APPROVED, it stays out') >= 0 && k2.result.landed,
      'ST2 a piece of the stack is dropped: the one above it lands without it, and the gather is told: ' + JSON.stringify(st))
    const tied = stacked.replace("rungs: ['FC'] },", "rungs: ['FC'] }, landsOnlyWith: ['FC'],")
    const k3 = await run({ name: 'ST4', over: { 'skeptic:FC': skeptic({ verdict: 'refused', refusalReason: 'stub' }), 'judge:FC': judge('drop') } }, null, null, tied)
    const s3 = Object.fromEntries((k3.result && k3.result.rungs || []).map(r => [r.rung, r.state]))
    say(tied !== stacked && raw(k3, 'rung:FD').indexOf('are in your tree already') >= 0 && raw(k3, 'rung:FD').indexOf('the base lacks that change') < 0 && s3.FC === 'dropped' && s3.FD !== 'approved' && k3.result.landed,
      'ST4 as ST2, and the one above lands only with it: it stays out too, and its worker is not told that its tree lacks the change: ' + JSON.stringify(s3))
    const refused = []
    for (const [why, text] of [['a rung that stands after it', stacked.replace("rungs: ['FC']", "rungs: ['FD']")], ['no full hash', stacked.replace(START, 'abc1234')], ['a rung without a finished patch', stacked.replace("rungs: ['FC']", "rungs: ['FA']")]]) {
      const o = await run({ name: 'ST3', over: {} }, null, null, text)
      if (!o.threw || !/rung FD: stackedOn is for a finished patch/.test(o.threw.message) || o.calls.length) refused.push(why)
    }
    say(!refused.length, 'ST3 a stack that names a later rung, no full hash or a rung without a patch: the script refuses to start' + (refused.length ? '; not refused: ' + refused.join('; ') : ''))
  }
  // ST5 to ST8: rungs that stand one on another, FC on FB, FD on FC, FE on FD, and FB is dropped. The judge knew what a drop
  // takes along, the run ends before the gather, and a resume goes on with FB mended by hand, or with FA alone.
  {
    const five = body.replace('const RUNGS = [FA_ENTRY, FB_ENTRY, FC_ENTRY, FD_ENTRY]', "const FE_ENTRY = Object.assign({}, FC_ENTRY, { id: 'FE', slug: 'rung-fixture-above', path: '/home/user/fortress-fixture-above', branch: 'wip/rung-fixture-above', landsOnlyWith: ['FD'] })\nFC_ENTRY.landsOnlyWith = ['FB']\nFD_ENTRY.landsOnlyWith = ['FC']\nconst RUNGS = [FA_ENTRY, FB_ENTRY, FC_ENTRY, FD_ENTRY, FE_ENTRY]")
    const over = { 'skeptic:FB': skeptic({ verdict: 'refused', refusalReason: 'stub' }), 'judge:FB': judge('drop') }
    const states = (o) => Object.fromEntries((o.result && o.result.rungs || []).map(r => [r.rung, r.state]))
    const live = (o) => o.calls.filter(c => !c.fromJournal).map(c => c.label)
    const raw = (o, l) => (o.calls.find(c => c.label === l) || { raw: '' }).raw
    const args = (x) => Object.assign({ base: 'BASE', baseBuild: BASE_BUILD }, x)
    const journal = new Map()
    const o5 = await run({ name: 'ST5', over }, journal, null, five)
    say(five !== body && o5.result && o5.result.landed === false && /more than half of the rungs are withheld by FB/.test(o5.result.reason) && !o5.calls.some(c => c.label === 'gather') && o5.logs.some(l => l.includes('args.mended ["FB"]') && l.includes('land FA alone')),
      'ST5 the drop of one rung withholds three of five: the run ends before the gather, and its log says how to go on: ' + JSON.stringify(states(o5)))
    say(/3 of the 5 rungs of this run land only with this one, directly or through another: FC, FD, FE\./.test(raw(o5, 'judge:FB')) && raw(o5, 'judge:FB').indexOf('## What a drop takes along') >= 0, 'ST6 the judge of a rung is told how many rungs a drop takes along')
    const o7 = await run({ name: 'ST7', over, args: args({ mended: ['FB'] }) }, null, journal, five)
    say(o7.result && o7.result.landed && live(o7)[0] === 'gather' && /"mendedByHand":\s*"it was dropped/.test(raw(o7, 'gather')) && states(o7).FE === 'approved', 'ST7 resumed with args.mended: no rung works again, and all five go on: ' + JSON.stringify(states(o7)))
    const o8 = await run({ name: 'ST8', over, args: args({ gatherAnyway: true }) }, null, journal, five)
    say(o8.result && o8.result.landed && live(o8)[0] === 'gather' && states(o8).FE === 'withheld', 'ST8 resumed with args.gatherAnyway: the approved rung goes on alone: ' + JSON.stringify(states(o8)))
    const o9 = await run({ name: 'ST9', over: {}, args: args({ mended: ['FX'] }) }, null, null, five)
    say(!!o9.threw && /args.mended names no rung/.test(o9.threw.message) && !o9.calls.length, 'ST9 args.mended with a rung that the run does not have: the script refuses to start')
    // ST10 to ST14: a skeptic reports a step against a decision. That rung waits for the curator with what lands only with it, and the others land.
    const against = { 'skeptic:FD': skeptic({ pointsReached: [OPEN] }) }, waits = new Map()
    const o10 = await run({ name: 'ST10', over: against }, waits, null, five)
    say(o10.result && o10.result.landed && states(o10).FD === 'waits-for-curator' && states(o10).FE === 'withheld' && ['FA', 'FB', 'FC'].every(x => states(o10)[x] === 'approved') && (o10.result.heldBy || []).length === 1 && !(o10.result.openPoints || []).length && o10.logs.some(l => l.includes('args.answered ["FD"]')),
      'ST10 a rung\'s step against a decision: it stays on its branch with the rung above it, the other three land, and the result and the log name the step: ' + JSON.stringify(states(o10)))
    const g10 = o10.calls.find(c => c.label === 'gather')
    say(!!g10 && !/"rung": ?"F[DE]"/.test(g10.prompt) && /"rung": ?"FC"/.test(g10.prompt), 'ST10 the gather is given the three rungs that land, and not the two that wait')
    const o11 = await run({ name: 'ST11', over: against, args: args({ answered: ['FD'] }) }, null, waits, five)
    say(o11.result && o11.result.landed && live(o11)[0] === 'gather' && states(o11).FD === 'approved' && states(o11).FE === 'approved' && !o11.result.heldBy, 'ST11 resumed with args.answered: no rung works again, all five land, and the step is not put to the curator a second time')
    const o13 = await run({ name: 'ST13', over: { 'skeptic:FB': skeptic({ pointsReached: [OPEN] }) } }, null, null, five)
    say(o13.result && o13.result.landed && states(o13).FB === 'waits-for-curator' && states(o13).FE === 'withheld' && states(o13).FA === 'approved', 'ST13 a rung that waits takes more than half of the run along: the one that is left lands all the same: ' + JSON.stringify(states(o13)))
    const all = {}
    for (const x of ['FA', 'FB']) all['skeptic:' + x] = skeptic({ pointsReached: [OPEN] })
    const o14 = await run({ name: 'ST14', over: all }, null, null, five)
    say(o14.result && o14.result.landed === false && /every approved rung waits for the curator/.test(o14.result.reason) && o14.result.heldBy.length === 2 && !o14.calls.some(c => c.label === 'gather'), 'ST14 nothing is left that could land: the run ends before the gather, and names both steps')
    // ST15 to ST17: a worker stops before such a step, and the judge rules that it is the curator's.
    const before = (x) => ({ 'rung:FB': worker({ stopped: true, landed: false, stopReason: 'stub' }), 'judge:FB:stop': judge('stop', x) }), stops = new Map()
    const o15 = await run({ name: 'ST15', over: before({ curatorsStep: true }) }, stops, null, five)
    say(o15.result && o15.result.landed && states(o15).FB === 'waits-for-curator' && states(o15).FE === 'withheld' && states(o15).FA === 'approved' && (o15.result.heldBy || []).length === 1 && o15.logs.some(l => l.includes('args.answered ["FB"]')),
      'ST15 a rung that stopped before such a step waits like one that took it, and the one that is left lands: ' + JSON.stringify(states(o15)))
    const o16 = await run({ name: 'ST16', over: before({ curatorsStep: false }) }, null, null, five)
    say(o16.result && o16.result.landed === false && states(o16).FB === 'stopped' && !o16.result.heldBy, 'ST16 a judge stops it for another reason: it counts as fallen, and the run ends before the gather: ' + JSON.stringify(states(o16)))
    const o17 = await run({ name: 'ST17', over: before({ curatorsStep: true }), args: args({ answered: ['FB'] }) }, null, stops, five)
    say(o17.result && o17.result.landed && live(o17)[0] === 'gather' && states(o17).FB === 'approved-after-repair' && states(o17).FE === 'approved' && !o17.result.heldBy, 'ST17 resumed with args.answered, its work finished on its branch: all five land: ' + JSON.stringify(states(o17)))
    const o12 = await run({ name: 'ST12', over: {}, args: args({ answered: ['FX'] }) }, null, null, five)
    say(!!o12.threw && /args.answered names no rung/.test(o12.threw.message) && !o12.calls.length, 'ST12 args.answered with a rung that the run does not have: the script refuses to start')
  }
  // CD1: gate_compare. A class with fewer tests is red, and the summary has no word that makes it less: the gate's judge reads
  // the reason in the rung's report (the curator's word of 2026-12-23, "We do not need to declare it somehow up front").
  {
    const os = require('os'), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'counts-')), was = path.join(dir, 'was'), now = path.join(dir, 'now')
    const table = (stub, other) => 'fast-misc/StubJUTest\t' + stub + '\t0\t0\t0\nfast-misc/OtherJUTest\t' + other + '\t0\t0\t0\n'
    fs.writeFileSync(was, table(5, 3))
    const compared = (stub, other, more) => {
      fs.writeFileSync(now, table(stub, other) + (more || ''))
      const r = cp.spawnSync('bash', ['-c', 'source "$1" && gate_compare "$2" "$3"', 'x', path.join(ROOT, 'explorations/coordinator/tools/gate-functions.sh'), was, now], { encoding: 'utf8' })
      return r.stdout.trim().replace(/\n/g, ' | ') + ' exit ' + r.status
    }
    const got = [compared(5, 3), compared(6, 3), compared(3, 3), compared(3, 3, '# count-declared\tfast-misc/StubJUTest\t-2\tits table is gone\n')]
    fs.rmSync(dir, { recursive: true })
    const DOWN = 'COUNT DOWN\tfast-misc/StubJUTest\t5 -> 3 exit 1'
    say(JSON.stringify(got) === JSON.stringify([' exit 0', ' exit 0', DOWN, DOWN]), 'CD1 gate_compare: a class with fewer tests is red, and no line of the summary lowers what it has to reach: ' + JSON.stringify(got))
  }
  // A18: the run stopped in the commit stage and resumed from its journal.
  {
    const sc = { name: 'A18', over: {}, killAt: 'commit' }
    const journal = new Map()
    const r1 = await run(sc, journal, null)
    const r2 = await run(sc, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const commit = r2.calls.find(c => c.label === 'commit' && !c.fromJournal)
    const probs = []
    if (!r1.threw || !/commit stage/.test(r1.threw.message)) probs.push('run 1 did not stop in the commit stage')
    if (live.join(', ') !== 'commit') probs.push('live calls on resume: ' + live.join(', '))
    for (const f of ['microgpt-walk']) if (!(commit && commit.prompt.indexOf('[ -e $L/' + f + '.txt ] || nohup bash -c ') >= 0)) probs.push('the landing does not guard against a second start of ' + f)
    say(!probs.length, 'A18 a process stop mid-commit, resumed with resumeFromRunId: ' + (r2.calls.length - live.length) + ' calls from the journal, live: ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // A21: a process stop in a role that works in the main tree, resumed with resumeFromRunId. The cut agent goes on from its own
  // transcript, or, as until 22 December, a new one starts with the same message and no word of the stop. Either way its
  // message is the first one, and the tree is as it was left. So its file has to say by which sign it knows its earlier work
  // (every brief is checked for that, above).
  for (const at of ['gather', 'record', 'review', 'gate']) {
    const sc = { name: 'A21', over: {}, killAt: at }
    const journal = new Map()
    const r1 = await run(sc, journal, null)
    const r2 = await run(sc, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const before = r1.calls.find(c => c.label === at), g = r2.calls.find(c => c.label === at && !c.fromJournal)
    const probs = []
    if (!r1.threw || r1.threw.message.indexOf(at + ' stage') < 0) probs.push('run 1 did not stop in the ' + at)
    if (live.filter(l => l !== 'gate')[0] !== (at === 'gate' ? 'record' : at) || live.some(l => /:attempt/.test(l))) probs.push('live calls on resume: ' + live.join(', ') + ' (expected the ' + at + ' first, as attempt 1, with the gate where the stop cut it too)')
    if (!g || !before || g.raw !== before.raw) probs.push('the resumed ' + at + '\'s message is not its first one')
    if (r2.threw || !r2.result || !r2.result.landed) probs.push('the resume did not land: ' + (r2.threw ? r2.threw.message.slice(0, 120) : JSON.stringify(r2.result && r2.result.landed)))
    say(!probs.length, 'A21 a process stop in the ' + at + ', resumed: ' + (r2.calls.length - live.length) + ' calls from the journal, live: ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // A22: a process stop cuts the gate and the agent beside it together, the stop that hit the main tree most since December.
  for (const at of ['record', 'review']) {
    const sc = { name: 'A22', over: {}, killAt: at }
    const journal = new Map()
    const r1 = await run(sc, journal, null)
    const cut = r1.calls.filter(c => c.to === Infinity).map(c => c.label)
    const r2 = await run({ name: 'A22', over: {}, args: { base: 'BASE', baseBuild: BASE_BUILD } }, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const probs = besideOf(r2.calls)
    if (cut.join(', ') !== 'gate, ' + at) probs.push('the stop cut ' + cut.join(', '))
    if (live.slice(0, 2).join(', ') !== 'gate, ' + at) probs.push('live calls on resume: ' + live.join(', '))
    for (const l of cut) if (!r2.calls.some(c => c.label === l && c.goesOn)) probs.push('the ' + l + ' does not go on as the agent that the stop had cut')
    if (r2.threw || !r2.result || !r2.result.landed) probs.push('the resume did not land')
    say(!probs.length, 'A22 a process stop cuts the gate and the ' + at + ' together, resumed: live ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // A23: the rungs side by side, a stop among them and in the record, and the resume with another number of lanes. No message
  // says how many run at once, so what had ended comes back, and the lanes hold.
  for (const [at, first, then] of [['skeptic:S1', 4, 2], ['skeptic:S1', 1, 3], ['record', 4, 1]]) {
    const args = (lanes) => ({ base: 'BASE', baseBuild: BASE_BUILD, lanes })
    const journal = new Map()
    const r1 = await run({ name: 'A23', over: {}, killAt: at, together: true, args: args(first) }, journal, null)
    const done = r1.calls.filter(c => c.to !== Infinity).map(c => c.label)
    const r2 = await run({ name: 'A23', over: {}, together: true, args: args(then) }, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const probs = besideOf(r2.calls)
    const twice = done.filter(l => live.includes(l))
    if (!r1.threw) probs.push('run 1 did not stop')
    if (twice.length) probs.push('ran again though it had ended: ' + twice.join(', '))
    if (mostAtOnce(r1.calls) > first) probs.push(mostAtOnce(r1.calls) + ' at once on ' + first + ' lanes')
    if (mostAtOnce(r2.calls) > then) probs.push(mostAtOnce(r2.calls) + ' at once on ' + then + ' lanes')
    if (r2.threw || !r2.result || !r2.result.landed) probs.push('the resume did not land' + (r2.threw ? ': ' + r2.threw.message.slice(0, 160) : ''))
    say(!probs.length, 'A23 a stop in ' + subst2(at) + ' on ' + first + ' lane(s), at most ' + mostAtOnce(r1.calls) + ' at once, resumed on ' + then + ', at most ' + mostAtOnce(r2.calls) + ' at once: ' + (r2.calls.length - live.length) + ' from the journal, live ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // A24: a role that once came back with nothing leaves no result under its first message. A resume starts there again, and
  // what follows it in its line has new keys. That is the tool's way, and no text of ours changes it: this case says what it costs.
  {
    let first = true
    const over = { ['rung:' + R(0)]: () => { if (first) { first = false; return null } return worker()() } }
    const journal = new Map()
    const r1 = await run({ name: 'A24', over, killAt: 'record', together: true }, journal, null)
    const r2 = await run({ name: 'A24', over: {}, together: true }, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const probs = besideOf(r2.calls)
    if (live.join(', ') !== 'rung:' + R(0) + ', skeptic:' + R(0) + ', gate, record, review, commit') probs.push('live calls on resume: ' + live.join(', '))
    if (r2.threw || !r2.result || !r2.result.landed) probs.push('the resume did not land')
    say(!probs.length, 'A24 a worker that came back with nothing once, and a later stop in the record: on the resume it and its skeptic work again, live ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // L4: L1 resumed once the limit has reset: the finished agents come back from the journal.
  {
    const sc = { name: 'L4', over: {}, limitAt: 'skeptic:S1', limitAs: 'null' }
    const journal = new Map()
    const r1 = await run(sc, journal, null)
    sc.limited = false
    const r2 = await run(sc, null, journal)
    const cached = r2.calls.filter(c => c.fromJournal).map(c => c.label)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const probs = []
    if (!r1.threw || !HALT_TEXT.test(r1.threw.message)) probs.push('run 1 did not stop')
    if (live[0] !== 'skeptic:' + SCATTER_IDS[1]) probs.push('the first live call is ' + live[0] + ', not skeptic:' + SCATTER_IDS[1])
    if (r2.threw || !r2.result || !r2.result.landed || r2.result.rungs.some(x => x.state !== 'approved')) probs.push('the resume did not land every rung: ' + (r2.threw ? r2.threw.message.slice(0, 120) : JSON.stringify(r2.result && r2.result.rungs.map(x => x.state))))
    say(!probs.length, 'L4 L1 resumed once the limit has reset: from the journal ' + cached.join(', ') + '; live first ' + live[0] + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  console.log('problems: ' + bad)
  process.exit(bad ? 1 : 0)
})().catch(e => { console.log('ERROR ' + (e && e.stack || e)); process.exit(2) })

// ---------------------------------------------------------------------------
// --sizes: each role's brief rendered with a real run's results, against that run's own first messages.
async function sizes(dir) {
  const journal = fs.readFileSync(path.join(dir, 'journal.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l))
  const labelOf = {}, results = {}
  for (const e of journal) { if (e.type === 'started') labelOf[e.key] = e.label; if (e.type === 'result') results[labelOf[e.key]] = e.result }
  // That run's first messages, by role.
  const firstMsg = {}
  for (const f of fs.readdirSync(dir).filter(f => /^agent-.*\.meta\.json$/.test(f))) {
    const meta = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'))
    const lines = fs.readFileSync(path.join(dir, f.replace('.meta.json', '.jsonl')), 'utf8').split('\n').filter(Boolean)
    for (const l of lines) { const e = JSON.parse(l); if (e.type === 'user' && e.message) { const c = e.message.content; firstMsg[meta.description] = typeof c === 'string' ? c.length : c.map(x => (x.text || '').length).reduce((a, b) => a + b, 0); break } }
  }
  const role = (label) => label.replace(/:.*$/, '').replace(/^gate.*/, 'gate')
  const theirs = {}
  for (const [l, n] of Object.entries(firstMsg)) (theirs[role(l)] = theirs[role(l)] || []).push(n)
  // Their results mapped onto this script's rungs, in order, fields renamed.
  const oldIds = Object.keys(results).filter(l => /^rung:/.test(l)).map(l => l.split(':')[1])
  const rename = (r) => { if (!r || typeof r !== 'object') return r; const x = Object.assign({}, r); x.forCurator = x.forPavol || []; delete x.forPavol; delete x.reportText; delete x.recordText; x.pointsReached = []; delete x.stopsMet; delete x.pavolItems; delete x.pavolUnrouted; return x }
  const over = {}
  IDS.forEach((id, i) => {
    const o = oldIds[i % oldIds.length]
    over['rung:' + id] = () => rename(results['rung:' + o])
    over['skeptic:' + id] = () => Object.assign(rename(results['skeptic:' + o]), { verdict: i === 0 ? 'contested' : 'approved', fixes: i === 0 ? [FIX] : [], contested: i === 0 ? [{ commit: 'f1x0001', finding: String(results['skeptic:' + o].refusalReason || 'f').slice(0, 600), why: 'worker-argued', workerArgument: 'w', skepticArgument: 's' }] : [], headJudged: 'abc1234' })
    over['judge:' + id] = () => Object.assign(rename(results['judge:' + o] || results['judge:' + oldIds[0]]), { decision: 'stands', rulings: [] })
  })
  over.gather = () => Object.assign(rename(results.gather), { built: true })
  over.record = () => Object.assign(rename(results.record || results.gather), { curatorItems: [], curatorUnrouted: [] })
  over.review = () => rename(results.review)
  over.gate = () => rename(results.gate)
  over.commit = () => Object.assign(rename(results.commit), { microgptWalk: MG_PASS, untested: [] })
  const o = await run({ name: 'sizes', over })
  if (o.threw) { console.log('the sizes run stopped: ' + o.threw.message); process.exit(2) }
  const mine = {}
  for (const c of o.calls) (mine[role(c.label)] = mine[role(c.label)] || []).push(c.prompt.length)
  const mean = (a) => a && a.length ? Math.round(a.reduce((x, y) => x + y, 0) / a.length) : 0
  const tok = (ch) => Math.round((41.7e3 + 0.425 * ch) / 1000) + 'K'
  console.log('role\tthis script: agents, mean brief in characters, first call by the fit\tthat run (' + path.basename(dir) + '): agents, mean first message, first call by the fit')
  for (const r of Array.from(new Set(Object.keys(mine).concat(Object.keys(theirs))))) {
    console.log(r + '\t' + (mine[r] ? mine[r].length + ', ' + mean(mine[r]) + ', ' + tok(mean(mine[r])) : '-') + '\t' + (theirs[r] ? theirs[r].length + ', ' + mean(theirs[r]) + ', ' + tok(mean(theirs[r])) : '-'))
  }
}
