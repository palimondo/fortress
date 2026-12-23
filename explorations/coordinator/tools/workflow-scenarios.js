// workflow-scenarios.js [SCRIPT] [--sizes RUN_DIR] [--dump DIR] [--skill SKILL_DIR]
//
// The scenario checker of the batch workflow script, explorations/coordinator/climb-batch-workflow.js
// (its manual: explorations/coordinator/climb-batch-workflow.md; the practice it builds:
// explorations/coordinator/process-engineering/batch-redesign.md). SCRIPT defaults to the working copy.
// Nothing is launched and nothing is built: the script runs as the Workflow harness runs it, its text with
// "export const meta" made "const meta" as the body of an async function, its globals (args, agent,
// pipeline, parallel, log) stubbed, once per scenario; each run's agents, in the order they are called,
// and its result are compared with what the scenario expects. Its last line counts the problems; exit 1 if
// any.
//
// Before the runs: node --check, and the harness's parse (FACTS.md, "node --check does not check the batch
// script as the Workflow harness parses it ..."); no backtick and no non-ASCII character; the gate's shell
// functions file, tools/gate-functions.sh, parsed by bash and defining its six functions. The scenarios name rungs by their place in the manifest the script carries (R0 is the first
// rung of RUNGS, R1 the second; S0 the first in the scatter's order), so they run on any batch's block of
// the redesigned form.
//
// The scenarios (rewritten for the redesign of 2026-10-08; the earlier checker's are in git at
// cd2393a08): every agent approving; a skeptic that fixes and approves (no judge); a fix contested and
// upheld, contested and repaired, an earlier launch's contested fixes and ruling that a skeptic took over, counted in the
// result's checking (climb batch 38b's review, finding 2), a refusal ruled to stand, repaired, dropped; a worker that stops; a rung withheld
// where a scenario drops or stops a rung it lands only with (landsOnlyWith), nothing gathered if none is left; the
// merged tree's paths carried over from the earlier checker (the review routing, a code finding repaired
// with and without a second gate, a red gate and its repair, a review that returns nothing, the judge's
// land, the paths no gate stage reads); the push held by a step that cannot be undone and not by a
// reversible point, nor by a point against a decision that the review's repair settled with its evidence (climb
// batch 27's demo), but by one marked as one that cannot be undone or settled with no evidence; the disk under its
// floor, or no reading of it, stopping the run before the scatter; no skill text written and no cold read in any run (the batch's revival-change material
// goes into its RECORD.md for the skill writer: reviews/skills-agenda-audit.md), a path under .claude/ that
// changed listed as skill-touched, and a gather's stray deltaEntries routed nowhere; the commit stage's checks of
// footers and .claude/ over the batch's own commits, from the gather's headBefore, and from the base only where the
// gather gave none, and no item of a path outside .claude/; a reserved point the gather listed in RECORD.md listed
// for the curator; after a repair of tests only that its runs do not answer for, the gate's stages that read those files
// again (testFast, testSystem, the atomic runs) and the whole gate where a red line names no file it changed, a
// red stage-only run stopping the batch; a repair of the two stages' tools only, after which only those stages run again or
// are taken from the repair's green runs, and a repair that changes a file the stages copy or anchor, sent back to run
// them where it did not, the gate after it taking its runs (climb batch 38's review, process findings 2 and 3); a row a
// repair fixed closed by the commit stage after it; testSpecData in the gate
// when the rung that brings it lands, and not when it is dropped; the stops on a usage limit and the resumes, a process
// stop mid-commit (A18) and mid-gather (A21), the resumed gather taking over, as attempt 1, its earlier launch's tree;
// a worker whose branch lacks its REPORT.md, a fault of the rung read as a worker that returned nothing: run again as
// its next attempt, told to write the file, and the rung landing (W1), or the run stopped after its three attempts,
// naming a new launch (W2); a file missing on a rung's branch at the gather, logged as a fault of the rung (W3).
// And in every scenario, each brief: each role in the main tree's take-over of an earlier launch on a resume after a
// kill; no undefined, NaN or object rendered; the head and the skill named; the
// skill's revival-changes part named by none; the worker's "Revival change" section in its two labelled parts,
// the gather's copy of it into RECORD.md, the review's check of it, the commit stage's check of .claude/; the
// gather's record of the HEAD it starts from, its historical: lines from its staged diff, its reserved points; no
// global.map restore, no copy of the base, no one-thread pin, no
// stopsMet, no run_bg (the permission check refuses it; the literal nohup form instead), no person named but
// in PLAN.md's heading; the worker's seed command, and its result carrying no text of its REPORT.md or record.md;
// the skeptic's old-code tool, its check of the worker's REPORT.md and record.md on the branch and "You build
// nothing to check"; no brief naming the journal fallback removed on 2026-12-08 (reportText, recordText,
// journal-text.py, textCommands); the commit's one atomic push of
// the three refs, its retry the same command whole (C6), and the quick microGPT check, the base build passed to it as MG_BASE so that
// each program runs right after the base's run of it on the same host (review queue item 662, (c)); the compiled check of the same
// three programs (step 0b, compile-ladder/plan-41/gate-step.md), started only after the walk check's EXIT=, never twice on a
// resume (A18), its jars copied by the gate between testFast and testSystem, and a failure of it listed as microgpt-compiled.1
// with the push not held (MC1 to MC3); a merged-tree repair's
// build of the specification kept, and taken by the commit stage only from a repair that landed (D5, D6).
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
// script's own block is run once beside them, at the end.
const spliced = (() => {
  const s = given.indexOf("const BATCH = '"), e = given.indexOf('// =========================== END MANIFEST')
  if (s < 0 || e < s) throw new Error('the MANIFEST block of ' + target + ' is not found')
  const fixture = fs.readFileSync(path.join(__dirname, 'workflow-fixture.js'), 'utf8')
  return given.slice(0, s) + fixture.slice(fixture.indexOf("const BATCH = '")) + given.slice(e)
})()
const orig = spliced
// The roles' texts, files that a brief names and the agent reads. A brief as the agent has it, its files read and the
// names in them filled in, is what the checks below read (whole).
const ROLE_DIR = path.join(ROOT, 'explorations/coordinator/batch-roles')
const roleText = {}
const roleFile = (f) => { if (!(f in roleText)) { const p = path.join(ROLE_DIR, f); roleText[f] = fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null } return roleText[f] }
const caseFaults = []
function filePart(file, kase) {
  const text = roleFile(file)
  if (text === null) { caseFaults.push('no file ' + file); return '' }
  const out = [], cases = new Set()
  let on = true
  for (const l of text.split('\n')) {
    const w = /^<!-- when (.*) -->$/.exec(l)
    if (w) { w[1].split(', ').forEach(c => cases.add(c)); on = w[1].split(', ').includes(kase); continue }
    if (l === '<!-- end -->') { on = true; continue }
    if (on) out.push(l)
  }
  return out.join('\n')
}
function whole(p) {
  const m = /^([\s\S]*?)Your brief is in files of the main tree\.[\s\S]*?\n\n((?:- \S+, your case: \S+\n)+)\n[\s\S]*?\n\n(=== [\s\S]*?\n)?=== END ===\n([\s\S]*)$/.exec(p)
  if (!m) return p
  const values = {}
  let name = null
  for (const l of (m[3] || '').replace(/\n$/, '').split('\n')) { const h = /^=== ([A-Z_]+) ===$/.exec(l); if (h) { name = h[1]; values[name] = [] } else values[name].push(l) }
  const text = m[2].trim().split('\n').map(l => /^- (\S+), your case: (\S+)$/.exec(l)).map(([, f, c]) => filePart(path.basename(f), c)).join('')
  return m[1] + text.replace(/\{\{([A-Z_]+)\}\}/g, (w, n) => values[n] ? values[n].join('\n') : 'undefined') + m[4]
}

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
  const GATE_FNS = ['gate_summary', 'gate_compare', 'last_landed_summary', 'last_landed_checker_count', 'last_landed_distance', 'checker_compare']
  const fnFile = path.join(ROOT, 'explorations/coordinator/tools/gate-functions.sh')
  const g = cp.spawnSync('bash', ['-c', 'source "$1" && declare -F ' + GATE_FNS.join(' ') + ' && declare -f gate_summary', 'x', fnFile], { encoding: 'utf8' })
  say(g.status === 0 && /machine\.sh/.test(g.stdout), 'the gate\'s functions file sources and defines ' + GATE_FNS.join(', ') + ', its gate_summary writing the machine line' + (g.status ? ': exit ' + g.status + ' ' + g.stderr.trim().slice(0, 200) : ''))
}
const body = orig.replace(/^export const meta/m, 'const meta')

// The files the script says the gate's two stages copy or anchor (STAGE_COPIED, STAGE_ANCHORED), against the tools
// themselves: the count stage's copies under tools/checker-count/shadow-src/, and the files that the distance stage's
// shadow-patch.py and add-patch.py edit and its run.sh reads (Shell.java). A tool that copies or anchors a new file
// makes this check fail until the script's lists name it, so that a repair that changes the file runs both stages.
{
  const T = path.join(ROOT, 'explorations/coordinator/tools')
  const listed = (name) => { const m = orig.match(new RegExp('^const ' + name + ' = \\[([^\\]]*)\\]', 'm')); return m ? (m[1].match(/'([^']+)'/g) || []).map(q => 'ProjectFortress/src/com/sun/fortress/' + q.slice(1, -1)).sort() : null }
  const walk = (d) => fs.existsSync(d) ? fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]) : []
  const shadow = path.join(T, 'checker-count/shadow-src')
  const copied = walk(shadow).map(f => 'ProjectFortress/src/' + path.relative(shadow, f)).sort()
  const read = (f) => fs.existsSync(path.join(T, f)) ? fs.readFileSync(path.join(T, f), 'utf8') : ''
  const anchored = [...new Set([].concat(
    [...read('distance/shadow-patch.py').matchAll(/^patch\("([^"]+)"/gm)].map(m => m[1]),
    [...read('distance/add-patch.py').matchAll(/^copy_patch\("([^"]+)"/gm)].map(m => m[1]),
    /os\.path\.join\(shadow, "com\/sun\/fortress\/compiler\/StaticChecker\.java"\)/.test(read('distance/add-patch.py')) ? ['compiler/StaticChecker.java'] : [],
    /ProjectFortress\/src\/com\/sun\/fortress\/Shell\.java/.test(read('distance/run.sh')) ? ['Shell.java'] : []))].map(p => 'ProjectFortress/src/com/sun/fortress/' + p).sort()
  const c = listed('STAGE_COPIED'), a = listed('STAGE_ANCHORED')
  say(!!c && !!a && JSON.stringify(c) === JSON.stringify(copied) && JSON.stringify(a) === JSON.stringify(anchored) && copied.length > 0 && anchored.length > 0,
    'the files the script says the two stages copy (' + (c || []).length + ') and anchor (' + (a || []).length + ') are those the tools copy (' + copied.join(', ') + ') and anchor (' + anchored.length + ')' + (JSON.stringify(a) === JSON.stringify(anchored) ? '' : '; the tools anchor ' + anchored.join(', ') + ', the script lists ' + (a || []).join(', ')))
}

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
  const text = [orig.replace(/\n\s*\/\/ ?/g, ' ')].concat(fs.existsSync(ROLE_DIR) ? fs.readdirSync(ROLE_DIR).filter(f => /\.md$/.test(f)).map(roleFile) : []).join('\n')
  const cited = new Map()
  const re = /\b([a-z][a-z-]*\.md)(?:\s+says)?(?:,\s*|\s*\()((?:"[^"]+"(?:;\s*|\s+and\s+|,\s*)?)+)/g
  let m
  while ((m = re.exec(text))) {
    if (!files[m[1]]) continue
    for (const q of m[2].match(/"[^"]+"/g)) { const name = q.slice(1, -1).replace(/\\'/g, "'"); cited.set(m[1] + ' "' + name + '"', [m[1], name]) }
  }
  const missing = []
  for (const [key, [file, name]] of cited) {
    const heads = fs.existsSync(files[file]) ? fs.readFileSync(files[file], 'utf8').split('\n').filter(l => /^#+ /.test(l)).map(l => l.replace(/^#+\s+/, '').replace(/^\d+(\.\d+)*\.?\s+/, '').replace(/\x60/g, '')) : []
    if (!heads.some(h => h === name || h.startsWith(name))) missing.push(key)
  }
  say(Object.keys(files).length > 2 && !missing.length, 'the sections the script and the role files cite by name, ' + cited.size + ' of them, are headings of their files (the skill at ' + SKILL_DIR + ')' + (missing.length ? '; not found: ' + missing.join('; ') : ''))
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
const RUN_OK = { file: 'ProjectFortress/compiler_tests/XXXStub.test', paths: ['ProjectFortress/compiler_tests/XXXStub.test', 'ProjectFortress/compiler_tests/XXXStub.fss'], suite: 'fast-compiler/CompilerJUTest', cases: 1, verdict: 'pass', capture: 'tmp/gate-batch-x/stub.txt' }
const TESTS_ONLY = ['ProjectFortress/compiler_tests/XXXStub.test', 'ProjectFortress/compiler_tests/XXXStub.fss', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md']
const CODE = TESTS_ONLY.concat(['ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Stub.scala'])
const repairStub = (paths, runs, answered, extra) => () => Object.assign({ slug: 'm', landed: true, stopped: false, filesChanged: [], recordedFailure: 'r', decisions: [], summary: 'stub', pointsReached: [], forCurator: [], curatorItems: [], headBefore: 'a', headAfter: 'b', pathsChanged: paths, testRuns: runs, failingAnswered: answered || [] }, extra || {})
const review = (x) => () => Object.assign({ approved: true, blockingCode: [], routed: [], fixed: [], fixesChecked: [], pathsOutsideExplorations: [], pointsReached: [], forCurator: [], curatorItems: [], summary: 's' }, x)
const codeFinding = { review: review({ approved: false, blockingCode: ['stub code finding'] }), 'judge:review': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'review', summary: 's' }) }
const red = (lines) => () => ({ green: false, failing: lines || ['XXXStub.test: stub'], countsDown: [], stopped: false, summary: 's' })
const HEAD_BEFORE = 'abc0123'   // the gather's headBefore, the first commit before the batch's own
const gatherStub = (x) => () => Object.assign({ unresolved: false, summary: 'stub', headBefore: HEAD_BEFORE, commits: [], conflicts: [], reservedFiled: [], curatorItems: [], curatorUnrouted: [] }, x || {})
const gateRepair = () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' })
// The count stage red on its stale copy, and a repair of the two stages' tools only (climb batch 38's gate repair).
const COUNT_STALE = 'checker count (step 8): SHADOW STALE   the instrumented StaticChecker copy no longer matches the tracked one'
const STAGE_TOOLS_ONLY = ['explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java', 'explorations/coordinator/tools/checker-count/run.sh',
  'explorations/coordinator/tools/distance/add-patch.py', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md', 'explorations/coordinator/PLAN.md']
const STATIC_CHECKER = ['ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java', 'ProjectFortress/compiler_tests/XXXStub.test', 'ProjectFortress/compiler_tests/XXXStub.fss', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md']
const GREEN = (stage, head) => ({ stage, head, verdict: 'green', compare: stage === 'distance' ? 'DISTANCE SAME   0' : 'COUNT SAME   0, declared none' })
// A repair that withdraws the compiled test the gate was red on: two test files gone, no run of them.
const WITHDRAWN = ['ProjectFortress/compiler_tests/XXXStub.test', 'ProjectFortress/compiler_tests/XXXStub.fss', 'explorations/compile-ladder/climb-batch-x/REPAIR-gate.md']
const SKILL_PATH = '.claude/skills/fortress-repo/references/revival-changes.md'
// What the compiled check's three programs print when all pass (tools/mg-compiled.sh): each VERDICT, then its rc= line.
const MGC_PASS = 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=48 MicroGptFlatQuick link=0\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=52 MicroGptAplQuick link=0\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=28 MicroGptQuick link=0\nall 3: secs=128 passed=3 of 3'
const commitStub = (x) => () => Object.assign({ mainHead: 'h', pushed: ['main', 'claude/worker-brief-fable-vnnuv8', 'blinded-fable'], pushHeld: false, microgptWalk: MG_PASS, microgptCompiled: MGC_PASS, skillTouched: [], summary: 's' }, x || {})
const nul = () => null
// df -P's output: 38 G free, over the floor of any batch of up to 22 rungs, and 2 G free.
const DF_OK = 'Filesystem     1024-blocks     Used Available Capacity Mounted on\n/dev/vda         264212084 25456108  40000000      39% /'
const DF_LOW = 'Filesystem     1024-blocks     Used Available Capacity Mounted on\n/dev/vda         264212084 25456108   2000000      93% /'
const HOLD = { point: 'a team demo that reached its end stops on the merged tree, against P-79', evidence: 'x:1', holdsPush: true, cannotBeUndone: false }
const settles = (x) => Object.assign({ holdsSettled: [{ id: 'hold.1', settled: true, evidence: 'demos: 52 run, 52 reached their end' }] }, x || {})
const LIMIT_MESSAGE = 'You\'ve hit your weekly limit, resets Oct 2, 10am (UTC)'
// The fortress-repo skill's one push of main (committing.md, "Pushing").
const ATOMIC_PUSH = 'git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable'
// A review repair that edits only the specification's text, with the hash of its last commit.
const SPEC_ONLY = ['Specification/appendices/changes.tex', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md']

// after: the agents after the scatter, in order. agentsPrefix: every agent, in order (S<n> is the n-th rung of the
// scatter). landed, held, items, states: the result; inPlan: whether each item named counts as routed.
const SCEN = [
  { name: 'R1 every agent approves; no skill text, no cold read', over: {}, after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved', R1: 'approved' }, itemsLack: ['microgpt-walk.1', 'microgpt-compiled.1', 'skill-touched.1'],
    // climb batch 36's review, process findings 1 to 5: step 7's failing candidates listed by the gate and routed by the
    // review; a plain test's cases read against the text, with fortress typecheck; the gather's cycle rule and its one-library
    // tests in one junit.sh call; the review's own clause of the specification
    // climb batch 36b's review, process findings 1 to 7: the count stage after step 7, and F-240's figure with what ran
    // beside it; probes under timeout; the rules before CONTESTED and before a widening rewrite; routed work on the list
    // for the batch after; a FACTS entry's detail at SKEPTIC.md; a one-library run test with its compile test
    // climb batch 38's review, process finding 7: the gather greps PLAN.md and the review queue for every row the batch closed
    // climb batch 37's review, process findings 2, 3 and 5: an item that the record settles or that asks for work done is
    // filed for him under no heading; the FACTS citations the batch's hunks moved re-mapped at the gather; a routed step's owner named
    // climb batch 38c's review, process findings 1, 4 and 5: the test before an item goes to him, and its kind named; a home for
    // each new row; a defect known only by reading left for the coordinator with its probe
    promptHas: { gate: ['whose kind is candidate and whose verdict is FAIL', 'Start it only once step 7\'s log has printed EXIT=', 'under timeout at 120 s or less'],
      review: ['Return each in candidatesRouted', 'no stage of the gate reads Specification/', 'never under a heading "listed for his review"', 'find --open on the new words',
        'the section "settled by <the entry>"', 'where it gives the item as settled or done', 'its owner by name', 'each FACTS citation of a line that the batch\'s hunks moved',
        '8. Each respelled test line', 'Return each in respelled', 'do two defensible answers remain?', 'that is no fork or ask by that test'],
      commit: ['step 7 ran beside the stage'],
      gather: ['gives way first', 'run none of the rungs\' tests again, and no stage', 'points to the section of SKEPTIC.md', 'run nothing but a program that a skeptic left for the merged tree',
        'the section "settled by <the entry>"', 'give it the section "done in <the commit>"', 'First the FACTS citations that the batch\'s own edits moved',
        'PLAN.md and review-queue.md lines that name a closed row', 'grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md',
        'under the heading "Left for the coordinator", each item that explorations/coordinator/CLIMB-BATCH-', 'do two defensible answers remain?',
        'give it the section "left for the coordinator"', 'Give each new row that stays open a home', 'grep -n "no run shows it" in both'],
      // climb batch 38b's review, process finding 2: a walk rung's skeptic runs the compiled tests of its mechanism under walk
      ['skeptic:' + R(0)]: ['run fortress typecheck once on the test', 'Each row that record.md or you file CONTESTED', 'the programs of ProjectFortress/compiler_tests/ whose names name the mechanism of the rung\'s rows',
        'A worktree seeded for a take-over holds the base\'s build until it is built',
        'after the test of "Points to report" and opening with its kind'],
      // climb batch 38b's review, Part 3: a takeover launch's worktree holds the base's build until it builds
      ['rung:' + R(0)]: ['run fortress typecheck on it once with your build', 'Before a row is filed CONTESTED', 'the worktree holds the base\'s build, not the branch\'s, until it is built',
        'each opening with its kind: a fork or an ask for the curator'] } },
  { name: 'M1 the microGPT walk check fails one program: listed, the push not held', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], pushHeld: false, microgptCompiled: MGC_PASS, microgptWalk: MG_PASS.split('\n')[0] + '\nVERDICT: 6 PASS, 1 FAIL of 7 -- FAILED\nrc=0', summary: 's' }) },
    after: 'gather, gate, review, commit', landed: true, items: ['microgpt-walk.1'], itemsLack: ['microgpt-compiled.1'] },
  { name: 'M2 the microGPT walk check did not finish: listed', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], pushHeld: false, microgptCompiled: MGC_PASS, microgptWalk: 'the run was refused', summary: 's' }) },
    after: 'gather, gate, review, commit', landed: true, items: ['microgpt-walk.1'] },
  { name: 'M3 the microGPT walk check shows two programs passing and no lines of the third: listed', over: { commit: (p) => ({ mainHead: 'h', pushed: ['main'], pushHeld: false, microgptCompiled: MGC_PASS, microgptWalk: MG_PASS.split('\n').slice(0, 4).join('\n'), summary: 's' }) },
    after: 'gather, gate, review, commit', landed: true, items: ['microgpt-walk.1'] },
  // gate-step.md (compile-ladder/plan-41/): the compiled check of the same three programs, step 0b, report-only: a failing
  // program, a wall at its link, or a check that did not run lists microgpt-compiled.1 with the program's wall and holds no push.
  { name: 'MC1 the compiled microGPT check fails one program at its link: listed with its wall, the push not held', over: { commit: commitStub({ microgptCompiled: MGC_PASS.split('\n').slice(0, 4).join('\n') + '\nrc=255 secs=40 MicroGptQuick link=255 total=- step2=- threads=1 load=1.00 jvms-beside=0 | host | no ratio | wall: link: MicroGptQuick.fss:9:1-20: some checker message' }) },
    after: 'gather, gate, review, commit', landed: true, held: false, items: ['microgpt-compiled.1'], itemsLack: ['microgpt-walk.1'], itemText: { 'microgpt-compiled.1': 'wall: link: MicroGptQuick.fss:9:1-20' } },
  { name: 'MC2 the compiled microGPT check did not run: listed, the push not held', over: { commit: commitStub({ microgptCompiled: 'not started: the walk check printed no EXIT= in 10 minutes' }) },
    after: 'gather, gate, review, commit', landed: true, held: false, items: ['microgpt-compiled.1'], itemsLack: ['microgpt-walk.1'] },
  { name: 'MC3 the compiled microGPT check runs a program that fails a check: listed', over: { commit: commitStub({ microgptCompiled: MGC_PASS.split('\n').slice(0, 2).join('\n') + '\nVERDICT: 6 PASS, 1 FAIL of 7 -- FAILED\nrc=0 secs=52 MicroGptAplQuick link=0\n' + MGC_PASS.split('\n').slice(4).join('\n') }) },
    after: 'gather, gate, review, commit', landed: true, held: false, items: ['microgpt-compiled.1'] },
  { name: 'F1 R0\'s skeptic fixes two findings, none contested: no judge, no repair', over: { 'skeptic:R0': skeptic({ fixes: [FIX, Object.assign({}, FIX, { commit: 'f1x0002', kind: 'correction' })] }) },
    agentsHas: ['skeptic:R0'], agentsLack: ['judge:R0', 'repair:R0'], after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved' } },
  { name: 'F2 a contested fix the judge upholds: the rung stands, no repair', over: { 'skeptic:R0': contested, 'judge:R0': judge('stands', { rulings: [{ commit: 'f1x0001', ruling: 'uphold', why: 'w' }] }) },
    agentsHas: ['judge:R0'], agentsLack: ['repair:R0', 'skeptic2:R0'], after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved-after-ruling' }, contestedBrief: 'R0',
    checking: { R0: { contested: 1, judge: 'stands', earlierLaunch: null } },
    promptHas: { ['judge:' + R(0)]: ['every such line of the rung, the worker\'s, its skeptic\'s and a repair round\'s'] } },
  // climb batch 38b's review, finding 2: a relaunch's skeptic took over rung T's pushed SKEPTIC.md and JUDGE.md, and the
  // result gave no contest and no judge
  { name: 'F7 a skeptic that took over an earlier launch whose skeptic contested two fixes and whose judge upheld both: the result counts them, and no judge runs again',
    over: { 'skeptic:R0': skeptic({ fixes: [FIX], earlierLaunch: { verdict: 'contested', fixes: 3, contested: 2, judge: 'stands', reverted: 0, evidence: 'SKEPTIC.md at 5ce0001, JUDGE.md at 1d90001' } }) },
    agentsLack: ['judge:R0', 'repair:R0'], after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved' },
    checking: { R0: { skepticVerdict: 'approved', skepticFixes: 1, contested: 2, judge: 'stands', reverted: 0 } },
    logHas: 'took over an earlier launch whose skeptic contested it with 3 fix(es), 2 contested, and whose judge ruled stands (SKEPTIC.md at 5ce0001',
    promptHas: { ['skeptic:' + R(0)]: ['return its checking in earlierLaunch', 'reviews/batch-38b-review.md, Part 1, finding 2'] } },
  { name: 'F3 a contested fix the judge rules a repair for: one repair round, no second skeptic', over: { 'skeptic:R1': contested, 'judge:R1': judge('repair') },
    agentsHas: ['judge:R1', 'repair:R1'], agentsLack: ['skeptic2:R1'], after: 'gather, gate, review, commit', landed: true, states: { R1: 'approved-after-repair' } },
  { name: 'F4 a refusal the judge drops: the rung does not land, the others do', over: { 'skeptic:R1': refused, 'judge:R1': judge('drop') },
    after: 'gather, gate, review, commit', landed: true, states: { R1: 'dropped' }, notLanded: ['R1'] },
  { name: 'F5 a refusal the judge rules wrong: the rung stands', over: { 'skeptic:R0': refused, 'judge:R0': judge('stands') },
    after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved-after-ruling' } },
  { name: 'F6 a refusal repaired, the repair not landing: dropped', over: { 'skeptic:R0': refused, 'judge:R0': judge('repair'), 'repair:R0': worker({ landed: false }) },
    after: 'gather, gate, review, commit', landed: true, states: { R0: 'dropped' } },
  { name: 'S1 a worker that stops, the judge rules it no stop, the continuation lands', over: { 'rung:R1': worker({ stopped: true, stopReason: 'stub' }), 'judge:R1:stop': judge('repair') },
    agentsHas: ['judge:R1:stop', 'resume:R1', 'skeptic:R1'], after: 'gather, gate, review, commit', landed: true, states: { R1: 'approved' } },
  { name: 'S2 a worker that stops on a step that cannot be undone', over: { 'rung:R1': worker({ stopped: true, stopReason: 'stub' }), 'judge:R1:stop': judge('stop', { forCurator: ['the fork'] }) },
    after: 'gather, gate, review, commit', landed: true, states: { R1: 'stopped' }, items: ['R1.judge-stop.1'] },
  { name: 'A3 every rung dropped: nothing to gather', over: Object.fromEntries(IDS.map(id => ['skeptic:' + id, refused]).concat(IDS.map(id => ['judge:' + id, judge('drop')]))),
    after: '', landed: false },
  { name: 'C1 a gather that still returns deltaEntries, folded or not: no cold read, nothing routed from them', over: { gather: gatherStub({ deltaEntries: [{ rung: 'R0', title: 't', folded: true }, { rung: 'R1', title: 't', folded: false }] }) },
    after: 'gather, gate, review, commit', landed: true, itemsLack: ['coldread.1', 'delta-unfolded.1', 'skill-touched.1'] },
  { name: 'C2 the commit stage finds two paths under .claude/ changed since the base: each listed as skill-touched, the push not held', over: { commit: commitStub({ skillTouched: [SKILL_PATH, '.claude/skills/fortress-repo/references/sources.md'] }) },
    after: 'gather, gate, review, commit', landed: true, held: false, items: ['skill-touched.1', 'skill-touched.2'] },
  { name: 'C3 the commit stage returns no skillTouched: nothing listed, the batch lands', over: { commit: () => { const c = commitStub()(); delete c.skillTouched; return c } },
    after: 'gather, gate, review, commit', landed: true, itemsLack: ['skill-touched.1'] },
  { name: 'C4 a gather that returns no headBefore: the commit stage reads every commit since the base, and the run says so', over: { gather: () => { const g = gatherStub()(); delete g.headBefore; return g } },
    after: 'gather, gate, review, commit', landed: true, commitFrom: 'BASE', logHas: 'returned no headBefore' },
  { name: 'C5 the commit stage returns a path under .claude/ given whole and one outside it: one item, of the batch\'s own commits', over: { commit: commitStub({ skillTouched: ['/home/user/fortress/' + SKILL_PATH, 'Library/FortressLibrary.fss'] }) },
    after: 'gather, gate, review, commit', landed: true, items: ['skill-touched.1'], itemsLack: ['skill-touched.2'], itemText: { 'skill-touched.1': 'The batch changed ' + SKILL_PATH + ' (git diff --name-only ' + HEAD_BEFORE + ' HEAD -- .claude/' } },
  { name: 'C6 the commit stage pushes the three refs in the skill\'s one atomic command, and its first attempt returns nothing: the retry runs that command again whole', over: { commit: nul, 'commit:attempt2': commitStub() },
    after: 'gather, gate, review, commit, commit:attempt2', landed: true,
    promptHas: { commit: [ATOMIC_PUSH, 'run that same command again, whole, never one ref alone', 'git ls-remote origin refs/heads/main refs/heads/claude/worker-brief-fable-vnnuv8 refs/heads/blinded-fable'],
      'commit:attempt2': ['run step 3\'s one command again, whole, never one ref alone', ATOMIC_PUSH] },
    promptLacks: { 'commit:attempt2': ['push only what a branch lacks', 'git fetch origin'] } },
  { name: 'P1 the gather lists a reserved point R0 reached: listed for the curator, and the review checks its entry', over: { gather: () => gatherStub({ reservedFiled: [{ id: R(0) + '.reserved.1', text: 'which + runs for (3.0 asif RR64) + 17, x.fss:1' }] })() },
    after: 'gather, gate, review, commit', landed: true, items: ['R0.reserved.1'], promptHas: { review: ['"id": "' + R(0) + '.reserved.1"'] } },
  { name: 'G1 the rung that brings testSpecData lands: the gate runs it', over: {}, after: 'gather, gate, review, commit', landed: true, specData: true },
  { name: 'G2 the rung that brings testSpecData is dropped: the gate runs it only if the landed summary has it', over: JOINS.length ? { ['skeptic:' + JOINS[0]]: refused, ['judge:' + JOINS[0]]: judge('drop') } : {},
    after: 'gather, gate, review, commit', landed: true, specData: false },
  { name: 'H1 a worker took a step that cannot be undone: the push is held', over: { 'rung:R0': worker({ pointsReached: [{ point: 'a test deleted', evidence: 'x:1', holdsPush: true }] }) },
    after: 'gather, gate, review, commit', landed: false, held: true },
  { name: 'H2 a reversible point to report: listed, the push not held', over: { 'skeptic:R0': skeptic({ pointsReached: [{ point: 'a value walk prints changed', evidence: 'x:1', holdsPush: false }] }) },
    after: 'gather, gate, review, commit', landed: true, held: false },
  { name: 'H3 a malformed point holds the push', over: { review: review({ pointsReached: ['not an object'] }) },
    after: 'gather, gate, review, commit', landed: false, held: true },
  { name: 'H4 the review\'s point against a decision, settled by its repair with evidence: the push not held', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [HOLD] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles()) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true, held: false, promptHas: { 'repair:review': ['## The points that hold the push', '"id": "hold.1"'] } },
  { name: 'H5 as H4, the point marked as one that cannot be undone: not given to the repair, the push held', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [Object.assign({}, HOLD, { cannotBeUndone: true })] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles()) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: false, held: true, promptLacks: { 'repair:review': ['## The points that hold the push'] } },
  { name: 'H6 as H4, the repair says settled with no evidence: the push held', over: Object.assign({}, codeFinding, { review: review({ approved: false, blockingCode: ['stub code finding'], pointsReached: [HOLD] }), 'repair:review': repairStub(CODE, [RUN_OK], [], settles({ holdsSettled: [{ id: 'hold.1', settled: true, evidence: ' ' }] })) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: false, held: true },
  { name: 'H7 a rung\'s point against a decision, settled by the gate\'s repair after the review\'s left it: the push not held', over: { 'rung:R0': worker({ pointsReached: [HOLD] }), gate: red(), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK], [], settles()) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2, commit', landed: true, held: false },
  { name: 'K1 the disk under its floor: the run stops before the scatter', over: { disk: () => ({ dfOutput: DF_LOW }) }, agents: 'disk', threwWith: 'under the floor of' },
  { name: 'K2 the disk check returns nothing three times: the run stops before the scatter', over: { disk: nul }, agents: 'disk, disk:attempt2, disk:attempt3', threwWith: 'returned no line of df -P' },
  // The merged tree's paths, as the earlier checker had them.
  { name: 'R3 the gather gives one item as settled by an entry, one as done and one as a question of form: all three routed, none in PLAN.md',
    over: { gather: gatherStub({ forCurator: ['settled fix: a point P-180 settles', 'a rewording made', 'form: a question of the record\'s form'], curatorItems: [{ id: 'gather.1', section: 'settled by P-180', entry: 'P-180' }, { id: 'gather.2', section: 'done in abc1234', entry: 'abc1234' }, { id: 'gather.3', section: 'left for the coordinator', entry: 'RECORD.md' }] }) },
    after: 'gather, gate, review, commit', landed: true, items: ['gather.1', 'gather.2', 'gather.3'], inPlan: { 'gather.1': true, 'gather.2': true, 'gather.3': true } },
  { name: 'R2 the review routes a tests-only finding, no judge', over: { review: review({ routed: ['XXXFoo owed'] }) }, after: 'gather, gate, review, commit', landed: true, items: ['review-routed.1'] },
  // climb batch 38's review, process finding 1: a judge's repair lists every respelled test line, not only the worker's
  { name: 'R5 a code finding, its repair changes a checker source: the gate runs again', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]) }), after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true,
    promptHas: { 'judge:review': ['your instructions list every such line of the batch', 'the review\'s respelled list', 'your instructions name the two stages', 'checker-count/shadow-src/'], 'repair:review': ['## The checker count and the distance'] } },
  { name: 'A5 a red gate the judge cannot answer (stop)', over: { gate: red(), 'judge:gate': () => ({ decision: 'stop', forCurator: ['fork'], instructions: [], ruling: 'r', kind: 'gate', summary: 's' }) },
    after: 'gather, gate, review, judge:gate', landed: false, items: ['judge-gate.1'] },
  { name: 'A6 a red gate whose judge returns nothing three times: the run stops', over: { gate: red(), 'judge:gate': nul },
    after: 'gather, gate, review, judge:gate, judge:gate:attempt2, judge:gate:attempt3', halts: 'judge:gate' },
  { name: 'A7 a code finding whose repair turns the gate red; the gate repair fixes code; the second gate is green', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]), 'gate:after-review': red(['CompilerJUTest: Foo failed']), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK]) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, judge:gate, repair:gate, gate2, commit', landed: true, gateJudgeTier: 'claude-fable-5-1' },
  { name: 'A8 as A7 but the second gate is red too', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK]), 'gate:after-review': red(['CompilerJUTest: Foo failed']), 'judge:gate': () => ({ decision: 'repair', forCurator: [], instructions: ['1. fix'], ruling: 'r', kind: 'gate', summary: 's' }), 'repair:gate': repairStub(CODE, [RUN_OK]), gate2: red(['still']) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, judge:gate, repair:gate, gate2', landed: false },
  { name: 'A9 a red gate beside a code finding, its tests-only repair answers the line', over: Object.assign({}, codeFinding, { gate: red(), 'repair:review': repairStub(TESTS_ONLY, [RUN_OK], [{ failing: 'XXXStub.test: stub', file: RUN_OK.file }]) }),
    after: 'gather, gate, review, judge:review, repair:review, commit', landed: true, step1a: true },
  // After a repair of tests only that its runs do not answer for: the gate's stages that read those files again.
  { name: 'T1 the gate\'s repair withdraws the compiled test the gate was red on: only testFast runs again, the other stages stand', over: { gate: red(['compiler_tests/XXXStub: Saw wrong failure']), 'judge:gate': gateRepair, 'repair:gate': repairStub(WITHDRAWN, []) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2:suites, commit', landed: true,
    promptHas: { 'gate2:suites': ['rm -rf ProjectFortress/TEST-RESULTS/fast-*, then ant testFast to ', '3. The atomic runs stand', 'grep -E \'^# (checker|distance) \'', '"# suites-again"', '"ProjectFortress/compiler_tests/XXXStub.fss"'], commit: ['the stages those changes reach (testFast,'] },
    promptLacks: { 'gate2:suites': ['ant testSystem to ', 'rm -rf ProjectFortress/TEST-RESULTS,', 'ant compileAll to ', 'checker-count/run.sh', 'distance/run.sh', 'atomic_runs ()'] } },
  { name: 'T2 as T1, the red line naming a test the repair did not change: the whole gate again', over: { gate: red(['compiler_tests/XXXOther: Saw wrong failure']), 'judge:gate': gateRepair, 'repair:gate': repairStub(WITHDRAWN, []) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2, commit', landed: true },
  { name: 'T3 the review\'s repair changes a walk test it does not run: only testSystem runs again after the review', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['ProjectFortress/tests/XXXStubWalk.fss', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md'], []) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:suites-after-review, commit', landed: true,
    promptHas: { 'gate:suites-after-review': ['rm -rf ProjectFortress/TEST-RESULTS/system-*, then ant testSystem to ', 'before-suites-review'] }, promptLacks: { 'gate:suites-after-review': ['ant testFast to '] } },
  { name: 'T4 the gate\'s repair changes an atomic program and its run fails: testFast and the atomic runs again', over: { gate: red(['# atomic AtomicExprCompiled run2 threads=4 FAIL']), 'judge:gate': gateRepair,
      'repair:gate': repairStub(['ProjectFortress/compiler_tests/AtomicExprCompiled.fss'], [Object.assign({}, RUN_OK, { file: 'ProjectFortress/compiler_tests/AtomicExprCompiled.fss', paths: ['ProjectFortress/compiler_tests/AtomicExprCompiled.fss'], verdict: 'fail' })]) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2:suites, commit', landed: true,
    promptHas: { 'gate2:suites': ['ant testFast to ', 'atomic_runs ()', 'atomic-again.txt'] }, promptLacks: { 'gate2:suites': ['ant testSystem to ', '3. The atomic runs stand'] } },
  { name: 'T5 as T1, and the stages run again are red: the batch stops, nothing pushed', over: { gate: red(['compiler_tests/XXXStub: Saw wrong failure']), 'judge:gate': gateRepair, 'repair:gate': repairStub(WITHDRAWN, []), 'gate2:suites': red(['still']) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2:suites', landed: false },
  { name: 'A11 the review repair returns nothing three times: lands, its finding listed', over: Object.assign({}, codeFinding, { 'repair:review': nul }),
    after: 'gather, gate, review, judge:review, repair:review, repair:review:attempt2, repair:review:attempt3, gate:after-review, commit', landed: true, items: ['review-unrepaired.1'] },
  { name: 'A13 the review returns nothing three times: lands on its gate, listed', over: { review: nul },
    after: 'gather, gate, review, review:attempt2, review:attempt3, commit', landed: true, items: ['review-missing.1'] },
  { name: 'A14 the review fixes a test file itself: the gate runs again', over: { review: review({ pathsOutsideExplorations: ['ProjectFortress/compiler_tests/Foo.fss'], fixed: ['Foo.fss'] }) },
    after: 'gather, gate, review, gate:after-review, commit', landed: true },
  { name: 'A15 routed and code findings, the judge rules land', over: { review: review({ approved: false, blockingCode: ['c'], routed: ['r1', 'r2'] }), 'judge:review': () => ({ decision: 'land', forCurator: [], instructions: ['1. step'], ruling: 'r', kind: 'review', summary: 's' }) },
    after: 'gather, gate, review, judge:review, commit', landed: true, items: ['review-routed.1', 'review-routed.2', 'judge-review-land.1'] },
  { name: 'A16 the gather is unresolved', over: { gather: gatherStub({ unresolved: true }) }, after: 'gather', landed: false },
  { name: 'A20 the gate cannot run', over: { gate: () => ({ green: false, failing: [], stopped: true, countsDown: [], summary: 's' }) }, after: 'gather, gate, review', landed: false },
  { name: 'D1 a code finding whose repair changes only the specification\'s text: no second gate, recorded beside it', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['Specification/appendices/changes.tex', 'explorations/compile-ladder/climb-batch-x/REPAIR-review.md'], []) }),
    after: 'gather, gate, review, judge:review, repair:review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/appendices/changes.tex' },
  { name: 'D2 the repair changes a library source: the gate runs again', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(['Library/CompilerLibrary.fss'], []) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true },
  { name: 'D4 the review\'s corrections touch the specification\'s text and, against its brief, the skill: the gate stands, the text recorded beside it, the skill path listed', over: { review: review({ pathsOutsideExplorations: ['Specification/basic/types.tex', SKILL_PATH], fixed: ['types.tex'], headBefore: 'h1', headAfter: 'h2' }), commit: commitStub({ skillTouched: [SKILL_PATH] }) },
    after: 'gather, gate, review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/basic/types.tex', notIn1a: '.claude/', items: ['skill-touched.1'] },
  { name: 'D5 the review\'s repair changes only the specification\'s text and keeps its build: the commit stage takes it first, by its commit, then the gather\'s', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(SPEC_ONLY, [], [], { headAfter: 'def4567' }) }),
    after: 'gather, gate, review, judge:review, repair:review, commit', landed: true, step1a: true, ungatedIn1a: 'Specification/appendices/changes.tex',
    promptHas: { 'repair:review': ['specification.md, "Building it"', 'copy Specification/fortress/fortress.pdf to /home/user/fortress/tmp/repair-review/fortress-batch-'],
      commit: ['git diff --name-only <the commit of its text> HEAD -- Specification/', '(1) /home/user/fortress/tmp/repair-review/fortress-batch-', 'on the text of its last commit, def4567; (2) /home/user/fortress/tmp/gather/fortress-batch-'] } },
  { name: 'D6 as D5, the repair does not land: the commit stage takes only the gather\'s build', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(SPEC_ONLY, [], [], { headAfter: 'def4567', landed: false }) }),
    after: 'gather, gate, review, judge:review, repair:review, commit', landed: true, step1a: true, items: ['review-unrepaired.1'],
    promptHas: { commit: ['(1) /home/user/fortress/tmp/gather/fortress-batch-'] }, promptLacks: { commit: ['tmp/repair-review/'] } },
  // climb batch 38's review, finding 2 and process finding 5: a row a repair on the merged tree fixed, which ledger.py close
  // cannot close in the repair's own commit, is closed by the commit stage after it, with the repair's commit.
  { name: 'D7 the review\'s repair fixes a row and returns it owed: the commit stage closes it with the repair\'s commit', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK], [], { headAfter: 'def4567', rowsOwed: [{ row: 1285, test: 'XXXGenericMethodBoundsInheritedNoMeetCompiled' }] }) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true,
    promptHas: { 'repair:review': ['## The rows your commit fixes', 'under "Rows owed"'], commit: ['1b. Close the ledger rows that the repairs on the merged tree fixed', 'ledger.py close 1285 --commit def4567 --test "XXXGenericMethodBoundsInheritedNoMeetCompiled"', 'landing-check BASE prints no finding'] } },
  { name: 'D8 as D7, the repair does not land: no row closed', over: Object.assign({}, codeFinding, { 'repair:review': repairStub(CODE, [RUN_OK], [], { headAfter: 'def4567', landed: false, rowsOwed: [{ row: 1285, test: 'XXXStub' }] }) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true, items: ['review-unrepaired.1'],
    promptLacks: { commit: ['1b. Close the ledger rows', 'close 1285'] } },
  // climb batch 38's review, process findings 2 and 3 (judge-gate.2): a repair that changes a file the two stages copy or
  // anchor runs both stages, or is sent back to; a gate after a repair takes its green runs of them on its last commit;
  // after a repair of the stages' tools only, only those stages run again, or are taken.
  { name: 'G3 the gate\'s repair changes only the two stages\' tools and runs both green on its last commit: the gate takes them, no suite runs again', over: { gate: red([COUNT_STALE]), 'judge:gate': gateRepair,
      'repair:gate': repairStub(STAGE_TOOLS_ONLY, [], [], { headAfter: 'abc1234', stageRuns: [GREEN('checker-count', 'abc1234'), GREEN('distance', 'abc1234')] }) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2:stages, commit', landed: true,
    promptHas: { 'repair:gate': ['## The checker count and the distance', 'tmp/repair-gate/checker-count.txt'],
      'judge:gate': ['your instructions name the two stages'],
      'gate2:stages': ['The checker count stands from the gate\'s repair\'s run on this code, abc1234', 'The distance stage stands from the gate\'s repair\'s run on this code, abc1234', 'cp -p tmp/repair-gate/checker-count.txt', '2. No suite runs again', '3. The atomic runs stand', '4. Step 7, the interpreter\'s suite on the compiled path, stands', '"# suites-again"'],
      commit: ['1c. In F-240', 'taken from the gate\'s repair\'s run on abc1234'] },
    promptLacks: { 'gate2:stages': ['ant testFast to ', 'ant testSystem to ', 'ant compileAll to ', 'atomic_runs ()', '4a. The distance stage again'] } },
  { name: 'G4 as G3, the repair returns no run of the stages: only the two stages run again, alone, after the gate\'s other steps', over: { gate: red([COUNT_STALE]), 'judge:gate': gateRepair, 'repair:gate': repairStub(STAGE_TOOLS_ONLY, [], [], { headAfter: 'abc1234' }) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2:stages, commit', landed: true,
    promptHas: { 'gate2:stages': ['4a. The distance stage again', '4b. The checker count again', 'checker_compare "$(last_landed_checker_count)"'], commit: ['1c. In F-240', 'run again by the gate after its other steps'] },
    promptLacks: { 'gate2:stages': ['ant testFast to ', 'stands from the gate\'s repair'] } },
  { name: 'G5 the gate red on a test and on the count, the repair changes only the count\'s tools: the whole gate again', over: { gate: red([COUNT_STALE, 'CompilerJUTest: Foo failed']), 'judge:gate': gateRepair, 'repair:gate': repairStub(STAGE_TOOLS_ONLY, [], [], { headAfter: 'abc1234' }) },
    after: 'gather, gate, review, judge:gate, repair:gate, gate2, commit', landed: true },
  { name: 'G6 the review\'s repair changes StaticChecker.java and runs neither stage: sent back for them, and the whole gate after it takes their runs', over: Object.assign({}, codeFinding, {
      'repair:review': repairStub(STATIC_CHECKER, [RUN_OK], [], { headAfter: 'abc1234' }),
      'repair:review:stages': () => ({ headBefore: 'abc1234', headAfter: 'def4567', pathsChanged: STAGE_TOOLS_ONLY.slice(0, 3), stageRuns: [GREEN('checker-count', 'def4567'), GREEN('distance', 'def4567')], summary: 's' }) }),
    after: 'gather, gate, review, judge:review, repair:review, repair:review:stages, gate:after-review, commit', landed: true,
    promptHas: { 'repair:review:stages': ['ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java', 'returned no green run of the checker count and the distance stage', 'tmp/repair-review/checker-count.txt'],
      'gate:after-review': ['The checker count stands from the review\'s repair\'s run on this code, def4567', 'The distance stage stands from the review\'s repair\'s run on this code (step 9): do not start it here', '"# stages-taken"'],
      commit: ['1c. In F-240', 'taken from the review\'s repair\'s run on def4567'] } },
  { name: 'G7 as G6, the repair runs both stages green itself: not sent back, and the gate takes them', over: Object.assign({}, codeFinding, {
      'repair:review': repairStub(STATIC_CHECKER, [RUN_OK], [], { headAfter: 'abc1234', stageRuns: [GREEN('checker-count', 'abc1234'), GREEN('distance', 'abc1234')] }) }),
    after: 'gather, gate, review, judge:review, repair:review, gate:after-review, commit', landed: true,
    promptHas: { 'gate:after-review': ['The checker count stands from the review\'s repair\'s run on this code, abc1234'] } },
  { name: 'G8 as G6, the repair sent back returns nothing three times: the gate after it runs both stages itself', over: Object.assign({}, codeFinding, {
      'repair:review': repairStub(STATIC_CHECKER, [RUN_OK], [], { headAfter: 'abc1234', stageRuns: [GREEN('checker-count', 'abc1234'), Object.assign(GREEN('distance', 'abc1234'), { verdict: 'red' })] }), 'repair:review:stages': nul }),
    after: 'gather, gate, review, judge:review, repair:review, repair:review:stages, repair:review:stages:attempt2, repair:review:stages:attempt3, gate:after-review, commit', landed: true,
    promptHas: { 'repair:review:stages': ['returned no green run of the distance stage on its last commit'], 'gate:after-review': ['The checker count stands from the review\'s repair\'s run on this code, abc1234', 'At once, before step 3, start the distance stage'] } },
  { name: 'B1 launched without args.baseBuild', over: {}, args: { base: 'BASE' }, agents: '', threwWith: 'args.baseBuild is required' },
  { name: 'L1 the weekly limit as a null from the second rung\'s skeptic on', over: {}, limitAt: 'skeptic:S1', limitAs: 'null',
    agentsPrefix: 'disk, rung:S0, skeptic:S0, rung:S1, skeptic:S1, skeptic:S1:attempt2, skeptic:S1:attempt3', halts: 'skeptic:S1' },
  { name: 'L2 a usage limit thrown at a skeptic: no second attempt', over: {}, limitAt: 'skeptic:S1', limitAs: 'throw',
    agentsPrefix: 'disk, rung:S0, skeptic:S0, rung:S1, skeptic:S1', halts: 'skeptic:S1' },
  { name: 'L3 a usage limit thrown at the gate, beside the review', over: {}, limitAt: 'gate', limitAs: 'throw', after: 'gather, gate, review', halts: 'gate' },
  { name: 'A19 the first worker returns nothing three times: the run stops', over: { 'rung:S0': nul }, agentsPrefix: 'disk, rung:S0, rung:S0:attempt2, rung:S0:attempt3', halts: 'rung:S0' },
  // The journal fallback removed on 2026-12-08: a branch that lacks the worker's REPORT.md is a fault of the rung, which
  // the script reports as it reports a worker that returned nothing (A19), and no stage composes the file.
  { name: 'W1 R0\'s branch lacks REPORT.md at its worker\'s head: a fault of the rung, read as a worker that returned nothing; the worker runs again as attempt 2, told to write it, the skeptic after it finds both files, and the rung lands',
    over: { 'skeptic:R0': reportMissing, 'skeptic:R0:attempt2': skeptic() },
    agentsHas: ['rung:R0:attempt2', 'skeptic:R0:attempt2'], agentsLack: ['rung:R0:attempt3', 'judge:R0', 'repair:R0'], after: 'gather, gate, review, commit', landed: true, states: { R0: 'approved' },
    logHas: 'REPORT.md missing from its branch at the worker\'s head, abc1234: a fault of the rung, read as a worker that returned nothing; rung:' + R(0) + ' runs again as attempt 2 of 3',
    promptHas: { ['rung:' + R(0) + ':attempt2']: ['# Attempt 2 of 3 at the role rung:' + R(0) + ': read this first', 'it returned its result, but its branch lacked REPORT.md at its head, as its skeptic found', 'Before you return, write each file the branch lacks'],
      ['skeptic:' + R(0) + ':attempt2']: ['for f in REPORT.md record.md ; do git cat-file -e HEAD:explorations/compile-ladder/'] } },
  { name: 'W2 as W1, the branch lacks REPORT.md after each of the worker\'s three attempts: the run stops, nothing decided, and names a new launch', over: { 'skeptic:R0': reportMissing },
    agentsHas: ['rung:R0:attempt2', 'skeptic:R0:attempt2', 'rung:R0:attempt3', 'skeptic:R0:attempt3'], agentsLack: ['rung:R0:attempt4', 'judge:R0'], halts: 'rung:R0',
    logHas: 'a new launch, not resumeFromRunId, which would return the skeptic\'s finding from the journal' },
  { name: 'W3 the gather finds a rung\'s record.md missing on its branch: logged as a fault of the rung, composed by no stage, the batch lands', over: { gather: gatherStub({ filesMissing: [R(1) + ': record.md'] }) },
    after: 'gather, gate, review, commit', landed: true, logHas: 'each a fault of its rung and composed by no stage: ' + R(1) + ': record.md',
    promptHas: { gather: ['No stage composes them, and you compose none', 'name it in filesMissing, as <rung>: <file>'] } },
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

function mkAgent(sc, calls, journal, replay) {
  let prevKey = 'root'
  return async (prompt, opts) => {
    const L = opts.label
    const key = crypto.createHash('sha256').update(prevKey + '\0' + prompt + '\0' + JSON.stringify(opts)).digest('hex').slice(0, 16)
    prevKey = key
    if (replay && replay.has(key)) { calls.push({ label: L, prompt: whole(prompt), raw: prompt, opts, fromJournal: true }); return replay.get(key) }
    calls.push({ label: L, prompt: whole(prompt), raw: prompt, opts })
    if (sc.killAt === L && !replay) { sc.killed = true; return new Promise(() => {}) }   // a process stop while this agent runs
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
    else if (L.startsWith('gate')) r = { green: true, failing: [], stopped: false, countsDown: [], summary: 's' }
    else if (L.startsWith('review')) r = review({})()
    else if (L.startsWith('commit')) r = /Do NOT push/.test(whole(prompt)) ? commitStub({ pushed: [], pushHeld: true })() : commitStub()()
    else r = {}
    if (journal && r !== null && r !== undefined) journal.set(key, r)
    return r
  }
}

// The stubbed pipeline runs one item at a time, each through all its stages, and drops to null an item
// whose stage throws, as the harness's does.
const pipeline = async (items, ...stages) => {
  const out = []
  for (const it of items) {
    let v
    try { for (const [i, st] of stages.entries()) v = await (i ? st(v, it) : st(it)) } catch (e) { v = null }
    out.push(v)
  }
  return out
}

async function run(sc, journal, replay, text) {
  const calls = [], logs = []
  sc.overResolved = Object.fromEntries(Object.entries(sc.over || {}).map(([k, v]) => [subst2(k), v]))
  const agent = mkAgent(sc, calls, journal, replay)
  let result, threw = null
  try {
    const pr = new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'log', text || body)(sc.args || { base: 'BASE', baseBuild: BASE_BUILD }, agent, pipeline, null, (s) => logs.push(String(s)))
    result = await Promise.race([pr, new Promise(res => setTimeout(() => res(sc.killed ? '__STOPPED__' : '__HUNG__'), 300))])
    if (result === '__STOPPED__') { threw = new Error('process stopped in the ' + sc.killAt + ' stage'); result = null }
    else if (result === '__HUNG__') { threw = new Error('the run did not finish (a stall)'); result = null }
  } catch (e) { threw = e }
  return { result, calls, logs, threw }
}

const HALT_TEXT = /nothing decided/i
// A resume after a kill runs an unfinished agent again as attempt 1, with its first brief and no retry's head: the line
// by which each role in the main tree takes over what an earlier launch of it left (the script's resumedStep).
const RESUMED = 'When the run is resumed after a kill, you run again from your start, with this brief, as attempt 1'
const MAIN_TREE_LABEL = /^(gather|review|judge:(review|gate)|repair:(review|gate)|gate|commit)/
const SCATTER_LABEL = /^(disk|rung|skeptic|resume|repair:(?!review|gate)|judge:(?!review|gate))/
// What the three quick programs print when all pass (MicroGptFlatQuick.fss:57, MicroGptAplQuick.fss:59, run-c5/fable/check/MicroGptQuick.fss:81).
const MG_PASS = 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=31\nVERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS\nrc=0 secs=33\nVERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS\nrc=0 secs=112'
const PERSON = /Pavol/g
const PLAN_HEADING = /Pavol\\?'s answers, in the order they are needed/g

function check(sc, out) {
  const { result, calls, logs, threw } = out
  const probs = []
  const labels = calls.map(c => c.label)
  const after = labels.filter(l => !SCATTER_LABEL.test(l)).join(', ')
  const commit = calls.find(c => c.label === 'commit')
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
  if (sc.held !== undefined && result && !!result.pushHeld !== sc.held) probs.push('pushHeld ' + result.pushHeld + ' (expected ' + sc.held + ')')
  if (commit && /1a\. The gate below ran/.test(commit.prompt) !== !!sc.step1a) probs.push('step 1a ' + !sc.step1a)
  if (sc.ungatedIn1a && !(commit && commit.prompt.indexOf(sc.ungatedIn1a) >= 0 && commit.prompt.indexOf('# repair-ungated') >= 0)) probs.push('step 1a does not record ' + sc.ungatedIn1a)
  if (sc.notIn1a && commit && /"ungated": \[[^\]]*\.claude\//.test(commit.prompt)) probs.push('step 1a records ' + sc.notIn1a + ' as an ungated path')
  if (labels.some(l => /^coldread/.test(l))) probs.push('a cold reader ran: the batch writes no skill text, and the cold read follows the skill writer after the landing')
  if (sc.states) for (const [k, st] of Object.entries(sc.states)) {
    const r = (result && result.rungs || []).find(x => x.rung === subst(k))
    if (!r || r.state !== st) probs.push(subst(k) + ' state ' + (r && r.state) + ' (expected ' + st + ')')
  }
  if (sc.notLanded) { const g = calls.find(c => c.label === 'gather'); for (const k of sc.notLanded) if (!g || g.prompt.indexOf('"rung": "' + subst(k) + '"') < 0 || g.prompt.indexOf('"Not landed"') < 0) probs.push('the gather\'s prompt does not fold ' + subst(k) + ' as not landed') }
  if (sc.items) { const ids = (result && result.forCurator || []).map(i => i.id); for (const id of sc.items) if (!ids.includes(subst(id))) probs.push('item ' + subst(id) + ' not in the result (' + ids.join(', ') + ')') }
  if (sc.itemsLack) { const ids = (result && result.forCurator || []).map(i => i.id); for (const id of sc.itemsLack) if (ids.includes(subst(id))) probs.push('item ' + subst(id) + ' is in the result, where it should not be') }
  for (const [id, v] of Object.entries(sc.inPlan || {})) { const it = (result && result.forCurator || []).find(i => i.id === subst(id)); if (!it || !!it.inPlan !== v) probs.push('item ' + subst(id) + ' routed ' + (it && it.inPlan) + ' (expected ' + v + ')') }
  for (const [id, t] of Object.entries(sc.itemText || {})) { const it = (result && result.forCurator || []).find(i => i.id === subst(id)); if (!it || String(it.text).indexOf(t) < 0) probs.push('item ' + subst(id) + ' does not say ' + JSON.stringify(t) + ': ' + JSON.stringify(it && it.text)) }
  if (sc.logHas && !logs.some(l => l.indexOf(sc.logHas) >= 0)) probs.push('no log line says ' + JSON.stringify(sc.logHas))
  for (const [k, want] of Object.entries(sc.checking || {})) {
    const got = result && result.checking && result.checking[subst(k)]
    for (const [f, v] of Object.entries(want)) if (!got || JSON.stringify(got[f]) !== JSON.stringify(v)) probs.push('the result\'s checking.' + subst(k) + '.' + f + ' is ' + JSON.stringify(got && got[f]) + ' (expected ' + JSON.stringify(v) + ')')
  }
  if (sc.gateJudgeTier) { const j = calls.find(c => c.label === 'judge:gate'); if (!j || String(j.opts.model) !== sc.gateJudgeTier) probs.push('judge:gate model ' + (j && j.opts.model) + ' (expected ' + sc.gateJudgeTier + ')') }
  if (sc.specData !== undefined && JOINS.length) {
    const g = calls.find(c => c.label === 'gate')
    const runs = !!(g && /Then ant testSpecData to /.test(g.prompt) && /brings it into the gate in this batch/.test(g.prompt))
    if (runs !== sc.specData) probs.push('the gate ' + (runs ? 'runs' : 'does not run') + ' testSpecData (expected ' + sc.specData + ')')
  }
  if (sc.contestedBrief) {
    const s = calls.find(c => c.label === 'skeptic:' + subst(sc.contestedBrief)), j = calls.find(c => c.label === 'judge:' + subst(sc.contestedBrief))
    if (!j || j.prompt.indexOf('git revert --no-edit') < 0 || j.prompt.indexOf('"workerArgument"') < 0) probs.push('the contested judge\'s brief lacks the revert or the contested fixes')
    if (s && j && j.prompt.length >= s.prompt.length) probs.push('the contested judge\'s brief, ' + j.prompt.length + ' characters, is not shorter than its skeptic\'s, ' + s.prompt.length)
  }
  // Every brief.
  for (const c of calls) {
    const p = c.prompt
    const m = /.{0,60}((?<!\bis )\bundefined\b(?! name)|\[object Object\]|(?:[:=]\s*|\bis\s+)NaN\b|\bNaN\s+(?:minutes|min|tokens|K|M)\b).{0,60}/.exec(p)   // a templating slip: an undefined or NaN where a value or a count was. The manifest's own text speaks of an undefined name, quotes the checker's 'X is undefined.' and names the float value NaN in prose, which passes.
    if (m) probs.push(c.label + ' prompt holds: ' + JSON.stringify(m[0]))
    if (/global\.map/.test(p)) probs.push(c.label + ' still restores or names global.map')
    if (/-base - |WORKTREE-base|private copy of the base/.test(p)) probs.push(c.label + ' still names a per-rung copy of the base')
    if (/pinned to one thread/.test(p)) probs.push(c.label + ' says the gate is pinned to one thread')
    if (/\brun_bg\b/.test(p)) probs.push(c.label + ' names run_bg, which the permission check refuses: the skill\'s session.md, "Long commands", gives the nohup form')
    if (/stopsMet|liftedBy|second judgement/.test(p)) probs.push(c.label + ' names the old stops or the second skeptic')
    const persons = (p.replace(PLAN_HEADING, '').match(PERSON) || []).length
    if (persons) probs.push(c.label + ' names the curator by name ' + persons + ' time(s) outside PLAN.md\'s heading')
    if (/^disk/.test(c.label)) {
      if (p.indexOf('df -P /home/user') < 0) probs.push(c.label + ' does not run df -P /home/user')
      continue
    }
    if (MAIN_TREE_LABEL.test(c.label) && p.indexOf(RESUMED) < 0) probs.push(c.label + ' lacks the take-over of what an earlier launch of its role left, which a resume after a kill reaches with no retry\'s head')
    if (p.indexOf('# Fortress climb batch ') < 0 || p.indexOf('The fortress-repo skill says how to work in this repository') < 0 || p.indexOf('## Points to report') < 0) probs.push(c.label + ' lacks the head, its pointer to the skill, or the points to report')
    if (/revival-changes\.md|\.claude\/skills\//.test(p)) probs.push(c.label + ' names the skill\'s revival-changes part or a skill path: no stage of a batch writes skill text')
    if (/\b(reportText|recordText|textCommands)\b|journal-text\.py/.test(p)) probs.push(c.label + ' still names the journal fallback (reportText, recordText, journal-text.py or textCommands), removed on 2026-12-08')
    if (/^(rung|resume|repair):/.test(c.label) && !/^repair:(review|gate)/.test(c.label)) {
      if (p.indexOf(BASE_BUILD + '/explorations/coordinator/tools/seed-worktree.sh ' + BASE_BUILD + ' ') < 0) probs.push(c.label + ' lacks the seed command')
      if (p.indexOf('Your result carries no text of REPORT.md or record.md: you write both on your branch') < 0) probs.push(c.label + ' does not say that its result carries no text of REPORT.md or record.md, which it commits on its branch')
      if (p.indexOf('NEW-') < 0 || p.indexOf('ledger.py') < 0) probs.push(c.label + ' lacks the ledger placeholders or ledger.py')
      if (p.indexOf('a section headed "Revival change"') < 0 || p.indexOf('"The change"') < 0 || p.indexOf('"Provenance"') < 0 || p.indexOf('Name no question, item, batch, rung or record file in the change, and give no decision\'s status there; provenance goes in its own part.') < 0) probs.push(c.label + ' does not ask for the "Revival change" section in its two labelled parts, with the rule on the change part')
    }
    if (/^skeptic:/.test(c.label)) {
      if (p.indexOf('## You build nothing to check') < 0 || p.indexOf(BASE_BUILD + '/explorations/coordinator/tools/old-fortress.sh ' + BASE_BUILD + ' ') < 0 || p.indexOf('/tmp/old-caches') < 0) probs.push(c.label + ' lacks "You build nothing to check" or the old-code tool with the rung\'s caches folder')
      if (p.indexOf('for f in REPORT.md record.md ; do git cat-file -e HEAD:explorations/compile-ladder/') < 0 || p.indexOf('return at once, with each file it names MISSING in missing') < 0) probs.push(c.label + ' lacks the check of the worker\'s REPORT.md and record.md on its branch, or its return at once with a missing one in missing')
      if (p.indexOf('## What you do with a finding: fix it') < 0 || p.indexOf('Skeptic\'s fix:') < 0) probs.push(c.label + ' does not have the skeptic fix what it finds')
      const chk = p.slice(p.indexOf('## What you check'), p.indexOf('## You build nothing to check'))
      if (/(^|[^A-Za-z])ant compileAll|rebuil|git (checkout|switch|stash|reset)/.test(chk)) probs.push(c.label + ' asks for a build or a checkout in its checks')
    }
    if (c.label === 'commit') {   // step 2 reads the batch's own commits: from the gather's headBefore, the base only where it gave none
      const from = sc.commitFrom || HEAD_BEFORE
      if (p.indexOf('git diff --name-only ' + from + ' HEAD -- .claude/') < 0 || p.indexOf('git log ' + from + '..HEAD --format=%B') < 0 || p.indexOf('skillTouched') < 0) probs.push('the commit stage does not check .claude/ and the footers over the batch\'s own commits, from ' + from + ', or return skillTouched')
      if (from !== 'BASE' && /git (diff --name-only BASE HEAD|log BASE\.\.HEAD --format=%B)/.test(p)) probs.push('the commit stage still checks .claude/ or the footers from the base')
    }
    if (c.label === 'commit') {
      if (p.indexOf('Do NOT push') < 0 && p.indexOf(ATOMIC_PUSH) < 0) probs.push('the commit stage does not push the three refs in the skill\'s one atomic command')
      if (/git push origin main(:|,)/.test(p)) probs.push('the commit stage still pushes a ref alone')
      const mg = p.match(/mg-run\.sh[^']*'/)   // step 0's line, to the end of its nohup bash -c '...'
      if (!mg || / full/.test(mg[0])) probs.push('the commit stage does not run the quick microGPT check')
      if (!/\[ -e \S*microgpt-walk\.txt \] \|\| nohup bash -c '\( MG_BASE=\S+ \S*\/mg-run\.sh \S*microgpt-walk batch-\S+ \)/.test(p) || p.indexOf("'( MG_BASE=" + BASE_BUILD + ' ') < 0) probs.push('the commit stage\'s step 0 does not pass the base build, ' + BASE_BUILD + ', to the walk check as MG_BASE, so no program is timed against the base on the same host (review queue item 662, (c))')
      const mgc = p.indexOf('/mg-compiled.sh '), walkEnd = p.search(/0b\. As soon as step 0's check has ended, and never beside it[^\n]*holds its EXIT= line \(wait_for \S*microgpt-walk\.txt\)/)
      if (mgc < 0 || !/\[ -e \S*microgpt-compiled\.txt \] \|\| nohup bash -c '\( \S*\/mg-compiled\.sh \S*microgpt-compiled batch-\S+ \)/.test(p)) probs.push('the commit stage does not start the compiled microGPT check, guarded against a second start (step 0b)')
      if (walkEnd < 0 || walkEnd > mgc || p.indexOf('/mg-run.sh') > walkEnd) probs.push('the commit stage does not start the compiled check only after the walk check\'s EXIT= (step 0b after step 0)')
      if (p.indexOf('take step 0b if you have not') < 0 || p.indexOf('prefixed "# microgpt-compiled "') < 0 || p.indexOf('microgptCompiled') < 0) probs.push('the commit stage does not wait for the compiled check, append its lines to the summary, or return them')
      if (p.indexOf('<short hash>') >= 0) probs.push('the commit stage still replaces hash placeholders')
    }
    if (c.label === 'gather' && (p.indexOf('/ledger.py add FILE') < 0 || p.indexOf('/ledger.py close N --commit') < 0 || p.indexOf('"Revival changes, for the skill writer"') < 0 || p.indexOf('Write nothing under .claude/') < 0)) probs.push('the gather lacks ledger.py add, close, the copy of the revival-change material into RECORD.md, or the rule to write nothing under .claude/')
    if (c.label === 'gather') {
      if (!/\[ -s tmp\/gather\/head-before-batch-\S+ \] \|\| git rev-parse HEAD > tmp\/gather\/head-before-batch-/.test(p) || p.indexOf('as headBefore') < 0) probs.push('the gather does not record, once, the HEAD it starts from as headBefore')
      if (p.indexOf('git diff --cached --no-renames --name-only | while read -r p ; do git cat-file -e a874948ac:"$p"') < 0) probs.push('the gather does not write the historical: line from its staged diff against the team\'s last commit')
      if (p.indexOf('"reservedPoints":') < 0 || p.indexOf('<rung>.reserved.<n>') < 0 || p.indexOf('the landing names it in one line: list it in RECORD.md') < 0 || p.indexOf('reservedFiled') < 0) probs.push('the gather does not list the rungs\' reserved points in RECORD.md for the landing\'s one line, with each rung\'s reserved points and the ids')
    }
    if (/^gate/.test(c.label) && (p.indexOf('source explorations/coordinator/tools/gate-functions.sh') < 0 || !/gate_summary \S+ \S+ "gate batch [^"]+"/.test(p) || (p.indexOf('four threads') < 0 && p.indexOf('2. No suite runs again') < 0))) probs.push(c.label + ' lacks the source of the gate\'s functions, gate_summary\'s machine label or the four threads')
    if (c.label === 'gate' && !/ant testFast to \S+, then rm -rf (\S+\/onelib-jars) && cp -a ProjectFortress\/test-caches\/fast-onelibrary \1, then ant testSystem/.test(p)) probs.push('the gate does not copy the onelibrary track\'s jars between testFast and testSystem, for the compiled microGPT check')
    if (/^gate/.test(c.label) && /\b(gate_summary|gate_compare|last_landed_summary|last_landed_checker_count|last_landed_distance|checker_compare) \(\) \{/.test(p)) probs.push(c.label + ' defines a gate function inline, which tools/gate-functions.sh holds')
    if (/^gate/.test(c.label) && /log --name-only --pretty=format: -- /.test(p)) probs.push(c.label + ' picks a landed table by every commit that touched it, where last_landed_checker_count and last_landed_distance read the commits that added it (reviews/batch-38-review.md, finding 3)')
    if (c.label === 'gate' && (p.indexOf('tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv ') < 0 || /ladder_compare|mg_phases|baseline-2026-09-19/.test(p))) probs.push('the gate does not run step 7 by tools/suite-compiled/run.sh on the list, or still compares the ladder with its baseline')
    if (c.label === 'review' && (p.indexOf('NEW-[A-Z][0-9]*-[0-9]') < 0 || p.indexOf('skepticFixes') < 0)) probs.push('the review does not check the placeholders or the skeptics\' fixes')
    if (c.label === 'review' && !/revival-change material the gather copied into [^ ]*RECORD\.md, under "Revival changes, for the skill writer", true of the code as landed/.test(p)) probs.push('the review does not check the revival-change material in RECORD.md against the landed code')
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
      for (const c of o.calls) fs.writeFileSync(path.join(DUMP_DIR, sc.name.split(' ')[0] + '--' + c.label.replace(/[^A-Za-z0-9-]+/g, '_') + '.txt'), c.prompt)
    }
    const probs = check(sc, o)
    const ids = (o.result && o.result.forCurator || []).map(i => i.id)
    const what = o.threw ? 'stopped: ' + o.threw.message.slice(0, 120) : 'landed ' + (o.result && o.result.landed) + (o.result && o.result.pushHeld ? '; push held' : '') + (ids.length ? '; items ' + ids.join(', ') : '')
    say(!probs.length, sc.name + ': ' + (o.calls.map(c => c.label).filter(l => !SCATTER_LABEL.test(l)).join(', ') || '(no stage after the scatter)') + '; ' + what + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // The script's own manifest, once, every agent approving.
  {
    const ids = ((given.match(/^const RUNGS = \[([^\]]*)\]/m) || [])[1] || '').split(',').map(x => x.trim()).filter(Boolean)
      .map(e => (given.match(new RegExp('^const ' + e + ' = \\{ id: \'([A-Za-z0-9]+)\'', 'm')) || [])[1])
    const o = await run({ name: 'own', over: {} }, null, null, given.replace(/^export const meta/m, 'const meta'))
    const probs = check({ name: 'own', after: 'gather, gate, review, commit', landed: true, own: true }, o)
    if (o.calls.filter(c => /^rung:/.test(c.label)).map(c => c.label.slice(5)).sort().join() !== ids.slice().sort().join()) probs.push('its rungs did not all run')
    say(ids.length > 0 && !probs.length, 'the script\'s own manifest, rungs ' + ids.join(', ') + ', every agent approving' + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  say(!caseFaults.length, 'every file that a brief names is in ' + path.relative(ROOT, ROLE_DIR) + '/' + (caseFaults.length ? ': ' + [...new Set(caseFaults)].join(', ') : ''))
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
    if (!(commit && /\[ -e [^\]]*microgpt-walk\.txt \] \|\| nohup bash -c /.test(commit.prompt))) probs.push('step 0 does not guard against a second microGPT start')
    if (!(commit && /\[ -e [^\]]*microgpt-compiled\.txt \] \|\| nohup bash -c /.test(commit.prompt) && /microgpt-compiled\.txt exists, step 0b was taken: do not start the compiled check again/.test(commit.prompt))) probs.push('step 0b does not guard against a second start of the compiled check on a resume')
    say(!probs.length, 'A18 a process stop mid-commit, resumed with resumeFromRunId: ' + (r2.calls.length - live.length) + ' calls from the journal, live: ' + live.join(', ') + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
  }
  // A21: a process stop mid-gather, resumed with resumeFromRunId. The gather runs again as attempt 1, with its first brief
  // and no retry's head, on the main tree as its earlier launch left it, dirty or not (the coordinator skill's
  // references/delegating.md, "Interrupts and process stops"). So that brief carries every line of take-over that a
  // retry's head gives the gather (recoverGather), under its own check of the file of the HEAD it started from, and
  // checks a clean tree only where no launch ran. Until the fix, only a retry's head carried them, and the first brief
  // checked first that git status --porcelain is empty (climb-batch-workflow.md, "An agent that comes back with nothing").
  {
    const retried = await run({ name: 'A21 retry', over: { gather: nul, 'gather:attempt2': gatherStub() } })
    const head2 = retried.calls.find(c => c.label === 'gather:attempt2')
    const m = head2 && /What the earlier attempt may have left, and how to take it over:\n\n([\s\S]*?)\n\nThe brief below is the one/.exec(head2.prompt)
    const retryLines = m ? m[1].split('\n').filter(Boolean) : []
    const sc = { name: 'A21', over: {}, killAt: 'gather' }
    const journal = new Map()
    const r1 = await run(sc, journal, null)
    const r2 = await run(sc, null, journal)
    const live = r2.calls.filter(c => !c.fromJournal).map(c => c.label)
    const before = r1.calls.find(c => c.label === 'gather'), g = r2.calls.find(c => c.label === 'gather' && !c.fromJournal)
    const p = g ? g.prompt : ''
    const file = (/\[ -s (tmp\/gather\/head-before-batch-\S+) \] \|\| git rev-parse HEAD/.exec(p) || [])[1]
    const probs = []
    if (!r1.threw || !/gather stage/.test(r1.threw.message)) probs.push('run 1 did not stop in the gather')
    if (live[0] !== 'gather' || live.some(l => /^gather:attempt/.test(l))) probs.push('live calls on resume: ' + live.join(', ') + ' (expected the gather first, as attempt 1)')
    if (!g || !before || p !== before.prompt) probs.push('the resumed gather\'s brief is not its first brief')
    if (/^# Attempt \d+ of \d+ at the role/m.test(p)) probs.push('the resumed gather\'s brief opens with a retry\'s head')
    if (retryLines.length < 3) probs.push('no take-over lines read from the retry\'s head (' + retryLines.length + ')')
    for (const t of [RESUMED, 'Where [ -s ' + file + ' ] was true at your first check, a launch of the gather ran before you, and the main tree is as it left it, dirty or not', 'Where it is false, check that git status --porcelain is empty'].concat(retryLines))
      if (!file || p.indexOf(t) < 0) probs.push('the resumed gather\'s brief lacks ' + JSON.stringify(t.slice(0, 110)))
    if (/check that git status --porcelain is empty and that/.test(p)) probs.push('the resumed gather\'s brief checks a clean tree whether or not a launch ran before it')
    if (r2.threw || !r2.result || !r2.result.landed) probs.push('the resume did not land: ' + (r2.threw ? r2.threw.message.slice(0, 120) : JSON.stringify(r2.result && r2.result.landed)))
    say(!probs.length, 'A21 a process stop mid-gather, resumed with resumeFromRunId: ' + (r2.calls.length - live.length) + ' calls from the journal, live: ' + live.join(', ') + '; the gather, as attempt 1, takes over its earlier launch\'s tree by the ' + retryLines.length + ' lines a retry\'s head gives it' + (probs.length ? '\n     ' + probs.join('\n     ') : ''))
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
  over.gather = () => Object.assign(rename(results.gather), { curatorItems: [], curatorUnrouted: [] })
  over.review = () => rename(results.review)
  over.gate = () => rename(results.gate)
  over.commit = () => Object.assign(rename(results.commit), { microgptWalk: MG_PASS, microgptCompiled: MGC_PASS })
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
