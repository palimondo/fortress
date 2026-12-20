// check42.js for climb batch 42, made from plan-41/manifest/check41.js.
// Checks the MANIFEST block of one run of climb batch 42 (gen42.py's output under $OUT42, manifest<BATCH>.js) spliced
// into a scratch copy of the workflow script, $OUT42/wf-spliced-<BATCH>.js, and with --write splices it into the
// tracked script. As check41.js: node --check on the original and the spliced copy; both parsed as the body of an
// async function, as the Workflow harness parses them, their export made const; the block evaluated with the script's
// own load checks and scatter order; the run's rungs (lists42.py's RUNS, in that order, less any that --without
// names), their fields, no rung bringing a gate step, landing only with another, or declaring a checker count, a crash
// or a program leaving the gate's compiled list; each section equal to the rung's section of the record (backticks
// dropped, the ellipsis character as three full stops, the minus sign as a hyphen-minus); briefing, reasons and
// checks equal to lists42.py's, one reason per key, checks a sub-list of the briefing; no rung's test the stage; no
// backtick in any string the agents read; no text asking a skeptic to see a failure again or a stage re-run without a
// code change (the coordinator skill's references/batch.md, "The workflow"); no LEDGER_FROM; the record holding no copy
// of the block; the slug, path, expected minutes, phase, blurb and points of each rung against section 1; no string the
// agents read, nor the spliced script, holding a character outside ASCII; the briefings against section 1's bullets key
// by key, each key in order, its (check) mark and its reason (its first letter either case), and the bullet's counts;
// no string the agents read naming a path under .claude/skills/ or revival-changes.md, which
// tools/workflow-scenarios.js refuses in every brief, nor the curator by name.
// Changed from check41.js for this record (CLIMB-BATCH-42.md, section 6, "The generator"):
// - Runs again: --run N (1 by default) checks run N's block, BATCH 42, 42b or 42c; section 1's table has a run column
//   and a phase column, and each entry carries its phase.
// - writesState: false for every rung (section 1's common fields).
// - Section 4's rule, run by run: the files that two rungs of the run share, each at declarations of its own (SHARERS);
//   each sharing rung's "Overlaps by file." names every rung of the run that shares a file with it, and says that no
//   declaration is shared or that each is at declarations of its own; a rung that shares none opens it with "None".
// - The stages, in four kinds (section 1's common fields): a rung whose section names them in a numbered step, "once on
//   your final tree", and says "Both, once" under "The stages.", with P-148's timing or with none; a rung that applies
//   a finished probe patch and cites the probe's runs, whose skeptic runs the count stage (C and Z), or runs them only
//   where its finished patch's report leaves them (A); a rung that runs neither and lists its files (STAGE_BLIND).
// - Section 3: every briefing holds the record's keys "Forks the batch takes" and "The drift check, for every
//   skeptic", each once and as a check; the forks are a numbered list led by their labels, X1 onward, and every fork
//   that a section names is there.
// - The gate's comparand, for run 1: climb batch 41's gate, its figures as the record reads them; gate_compare, run on
//   the comparand and on the comparand with the tracks that gain tests raised and a new suite in the misc track, finds
//   nothing red. For a later run, the comparand is read again at its amendment, and the check notes which it is.
// Changed at run 2's amendment (the record's section 9, "Run 2's amendment"): run 2 holds nine rungs, Z2 with the stages
// and the checker's timing; its intro's sentences as amended; its comparand, run 1's gate, read as run 1's was, its one
// red program answered by the gate's repair, and gate_compare run on it and on it with the moves' tracks changed.
// Changed at run 3's amendment (the record's section 9, "Run 3's amendment"): run 3 holds eleven rungs, I, D2, D3, K2,
// K4, W3, Z3, G2, Q2, A2 and P, eight with the stages and the checker's timing and K4, W3 and P with neither; its shared
// files and their rungs; its intro's sentences; its comparand, run 2's gate, read as run 1's was, with gate_compare run on
// it and on it with the tracks that gain tests raised; the common field of the stages with run 3's sentence; the shared
// files' pattern with Coercions.java, OverloadedFunction.java, Constructor.java and CoercionOracle.scala.
// Changed at run 4's amendment (the record's section 9, "Run 4's amendment"): run 4 holds ten rungs, V, I2, N, Z4, D4,
// W4, G3, A3, K3 and J, seven with the stages and the checker's timing, V and K3 with the stages and none, J with neither, K3
// naming the distance stage's shadow patch; its shared files and their rungs, the shared files' pattern with
// FortressBuiltin and Appendix I's changes.tex; its intro's sentences; its comparand, run 3's gate, read as run 3's was,
// with gate_compare run on it and on it with the tracks that gain tests raised; the common field of the stages with run
// 4's sentence. Changed at run 4's addendum (section 9, "Run 4's addendum: C6"): C6, the eleventh rung, with the stages
// and the checker's timing, sharing STypesUtil.scala with Z4 and D4, Functionals.scala with Z4 and CodeGen.java with K3.
// - The intro is section 6's "What every agent of run N reads first", up to the next ### heading.
// - The keys that lists42.py's PENDING holds, the two sections "The patch, finished" that the finish-ups write before
//   the launch, are noted: lists42.py --run N says whether each is written yet.
// The script's paths built from the batch's name (BATCH_DIR climb-batch-<BATCH>, GATE_DIR, LOG_DIR, GATE_OUT, SPEC_PDF)
// take the name whole, and every other use of BATCH after the block is a concatenation or a field, never a number; the
// record and the lists the block names are on disk. Its last lines say whether the tracked script's block equals the
// generated one, and count the problems; it exits 1 on any, and --write then writes nothing.
//   node check42.js [--run N] [--without <rung>]... [--write] [RECORD]
// --without <rung> checks the block that gen42.py writes with the same arguments. The check reads the block that
// gen42.py last wrote under $OUT42 for the run, so the two run in pairs with the same arguments; a block written for
// other rungs stops the check before its first line.
const fs = require('fs')
const cp = require('child_process')
const path = require('path')
const ROOT = process.env.FORTRESS_HOME || path.resolve(__dirname, '../../../..')
const HERE = process.env.OUT42 || path.join(ROOT, 'tmp')
const SRC = path.join(ROOT, 'explorations/coordinator/climb-batch-workflow.js')
const argv = process.argv.slice(2)
const USAGE = 'usage: node check42.js [--run N] [--without <rung>]... [--write] [RECORD]'
const WRITE = argv.includes('--write')
const WITHOUT = argv.map((a, i) => argv[i - 1] === '--without' ? a : null).filter(a => a !== null)
const RUN = argv.includes('--run') ? argv[argv.indexOf('--run') + 1] : '1'
if (argv.includes('--with')) { console.log(USAGE); process.exit(2) }
const RECORD_PATH = 'explorations/coordinator/CLIMB-BATCH-42.md'
const LISTS_PATH = 'explorations/compile-ladder/plan-42/manifest/lists42.py'
const idsPy = cp.spawnSync('python3', ['-B', '-c', 'import json, sys; sys.path.insert(0, sys.argv[1]); from lists42 import IDS, RUNS, KEY_FIXES, PENDING, FORKS_SECTION, DRIFT_SECTION; print(json.dumps({"ids": IDS, "runs": RUNS, "fixes": {k: v[0] for k, v in KEY_FIXES.items()}, "pending": PENDING, "forks": FORKS_SECTION, "drift": DRIFT_SECTION}))', __dirname], { encoding: 'utf8' })
if (idsPy.status !== 0) { console.log('lists42.py not read: ' + idsPy.stderr.trim().slice(0, 300)); process.exit(2) }
const PY = JSON.parse(idsPy.stdout)
const ALL_IDS = PY.ids, RUNS = PY.runs, KEY_FIXES = PY.fixes, PENDING = PY.pending
if (!RUNS[RUN]) { console.log('no such run: ' + RUN + '; ' + USAGE); process.exit(2) }
const THIS_RUN = RUNS[RUN]
const RUN_IDS = THIS_RUN.filter(x => !WITHOUT.includes(x))
if (WITHOUT.some(x => !THIS_RUN.includes(x))) { console.log('--without names a rung not in the run'); process.exit(2) }
// Each run, as the record gives it (section 1's common fields; section 4, "The rule the rungs keep, and how they
// meet"; section 6, "What every agent of run N reads first").
const PER_RUN = {
  '1': {
    batch: '42', ordinal: 'first',
    // The stages: in a numbered step of the section (D with P-148's timing, L without); cited from a finished patch's
    // probe (C and Z), or run only where the finished patch's report leaves them (A); neither, the files listed.
    stepStages: ['D', 'L'], timed: ['D'], cited: ['C', 'Z'], citedOrRun: ['A'],
    // The rungs whose section names the distance stage's shadow patch: none.
    shadow: [],
    // The files that two rungs of the run share: CodeGen.java (H, Z, C, F), Functionals.scala and
    // ApplicationError.scala (C, Z), NamingCzar.java (Z, L, T), InstantiatingClassloader.java (F, Z),
    // OverloadingChecker.scala (C, D), Library/FortressLibrary.fsi and .fss (A, C).
    sharers: { H: ['C', 'Z', 'F'], A: ['C'], C: ['H', 'Z', 'F', 'D', 'A'], Z: ['H', 'C', 'F', 'L', 'T'], F: ['H', 'C', 'Z'], D: ['C'], L: ['T', 'Z'], T: ['L', 'Z'] },
    ruleFiles: ['`CodeGen.java` (H, Z, C, F)', '`Functionals.scala` and `ApplicationError.scala` (C, Z)', '`NamingCzar.java` (Z, L, T)', '`InstantiatingClassloader.java` (F, Z)', '`OverloadingChecker.scala` (C, D)', '`Library/FortressLibrary.fsi` and `.fss` (A, C)'],
    introSay: ["No two rungs edit one declaration; the files that two rungs share, each at declarations of its own, are named in each section's Overlaps by file.",
      'Every skeptic makes the drift check of section 3.',
      "No rung takes a timing of a program; D, and A where its patch's report leaves it, take the checker's smoke timing that P-148 asks, and nothing more.",
      "The gather applies the rungs in the script's order, expected H, A, C, Z, F, D, L, T, E, U, W1."],
  },
  '2': {
    batch: '42b', ordinal: 'second',
    stepStages: ['Q', 'G', 'S', 'B', 'Z2'], timed: ['Q', 'G', 'Z2'], cited: [], citedOrRun: [],
    shadow: ['K1'],
    // STypesUtil.scala (Q, G), Library/FortressLibrary.fsi and .fss (S, B).
    sharers: { Q: ['G'], G: ['Q'], S: ['B'], B: ['S'] },
    ruleFiles: ['`STypesUtil.scala` (Q, G)', '`Library/FortressLibrary.fsi` and `.fss` (S, B)'],
    introSay: ["No two rungs edit one declaration; K1 alone edits the code generator and the class loader; the files that two rungs share are named in each section's Overlaps by file.",
      'Every skeptic makes the drift check of section 3, with its search of the tree for each thing that a named site decides.',
      "No rung takes a timing of a program; Q, G and Z2 take the checker's smoke timing that P-148 asks, and nothing more.",
      "The gather applies the rungs in the script's order, expected K1, Q, G, S, B, W2, Z2, M1, M2."],
  },
  '3': {
    batch: '42c', ordinal: 'third',
    stepStages: ['I', 'D2', 'D3', 'K2', 'Z3', 'G2', 'Q2', 'A2'], timed: ['I', 'D2', 'D3', 'K2', 'Z3', 'G2', 'Q2', 'A2'], cited: [], citedOrRun: [],
    shadow: [],
    // CodeGen.java, NamingCzar.java and CoercionOracle.scala (I, K2), OverloadingChecker.scala (D2, D3, K2), Coercions.java
    // (K2, W3), OverloadedFunction.java and Constructor.java (W3, G2), STypesUtil.scala (Z3, G2), Functionals.scala (Z3, Q2).
    sharers: { I: ['K2'], D2: ['D3', 'K2'], D3: ['D2', 'K2'], K2: ['I', 'D2', 'D3', 'W3'], W3: ['K2', 'G2'], Z3: ['G2', 'Q2'], G2: ['W3', 'Z3'], Q2: ['Z3'] },
    ruleFiles: ['`CodeGen.java`, `NamingCzar.java` and `CoercionOracle.scala` (I, K2)', '`OverloadingChecker.scala` (D2, D3, K2)', '`Coercions.java` (K2, W3)', '`OverloadedFunction.java` and `Constructor.java` (W3, G2)', '`STypesUtil.scala` (Z3, G2)', '`Functionals.scala` (Z3, Q2)'],
    introSay: ["No two rungs edit one declaration; K2 alone edits OverloadSet.java, and CodeGen.java but for I's two tables of the number types; the files that two rungs share are named in each section's Overlaps by file.",
      'Every skeptic makes the drift check of section 3, with its search of the tree for each thing that a named site decides.',
      "No rung takes a timing of a program; I, D2, D3, K2, Z3, G2, Q2 and A2 take the checker's smoke timing that P-148 asks, and nothing more.",
      "The gather applies the rungs in the script's order, expected I, D2, D3, K2, K4, W3, Z3, G2, Q2, A2, P."],
  },
  '4': {
    batch: '42d', ordinal: 'fourth',
    stepStages: ['V', 'I2', 'N', 'Z4', 'K3', 'C6', 'D4', 'W4', 'G3', 'A3'], timed: ['I2', 'N', 'Z4', 'C6', 'D4', 'W4', 'G3', 'A3'], cited: [], citedOrRun: [],
    shadow: ['K3'],
    // Library/FortressLibrary.fsi and .fss and FortressBuiltin.fsi and .fss (V, I2), Specification/appendices/changes.tex (I2, D4),
    // STypesUtil.scala (Z4, C6, D4), Functionals.scala (Z4, C6), CodeGen.java (K3, C6), OverloadingChecker.scala (D4, W4).
    sharers: { V: ['I2'], I2: ['V', 'D4'], Z4: ['D4', 'C6'], K3: ['C6'], C6: ['Z4', 'D4', 'K3'], D4: ['I2', 'Z4', 'C6', 'W4'], W4: ['D4'] },
    ruleFiles: ['`Library/FortressLibrary.fsi` and `.fss` and `FortressBuiltin.fsi` and `.fss` (V, I2)', '`Specification/appendices/changes.tex` (I2, D4)', '`STypesUtil.scala` (Z4, C6, D4)', '`Functionals.scala` (Z4, C6)', '`CodeGen.java` (K3, C6)', '`OverloadingChecker.scala` (D4, W4)'],
    introSay: ["No two rungs edit one declaration; K3 alone edits VarCodeGen.java, and C6 alone OverloadSet.java and OverloadRewriteVisitor.java; the files that two rungs share are named in each section's Overlaps by file.",
      'Every skeptic makes the drift check of section 3, with its search of the tree for each thing that a named site decides.',
      "No rung takes a timing of a program; I2, N, Z4, C6, D4, W4, G3 and A3 take the checker's smoke timing that P-148 asks, and nothing more.",
      "The gather applies the rungs in the script's order, expected V, I2, N, Z4, K3, C6, D4, W4, G3, A3, J."],
  },
}
const PR = PER_RUN[RUN]
const BATCH_NAME = PR.batch
const SHARED_FILES = /FortressBuiltin\.fs[is]|changes\.tex|CodeGen\.java|Functionals\.scala|ApplicationError\.scala|NamingCzar\.java|InstantiatingClassloader\.java|OverloadingChecker\.scala|FortressLibrary\.fs[is]|STypesUtil\.scala|CoercionOracle\.scala|Coercions\.java|OverloadedFunction\.java|Constructor\.java/
// The characters outside ASCII that a section keeps from the record, as gen42.py's KEPT: none (section 6, "The
// generator").
const KEPT = ''
const nonAscii = (t, keep) => [...t].filter(c => c.charCodeAt(0) > 127 && !(keep || '').includes(c))
const REC = argv.filter((a, i) => !a.startsWith('--') && argv[i - 1] !== '--without' && argv[i - 1] !== '--run')[0] || path.join(ROOT, RECORD_PATH)
const blockPath = path.join(HERE, 'manifest' + BATCH_NAME + '.js')
if (!fs.existsSync(blockPath)) { console.log('no block at ' + blockPath + ': run gen42.py --run ' + RUN + ' first, with OUT42 the same'); process.exit(2) }
const block = fs.readFileSync(blockPath, 'utf8')
{
  // The block's own line of rungs, "// Climb batch <BATCH>: rungs H, A, ..., the manifest's order; ...", which gen42.py
  // writes for the rungs it was given: a block written with other --without arguments than this check's is not this
  // check's, so the check stops here, before it reports each difference as a problem of the record.
  const m = block.match(/^\/\/ Climb batch \S+: rungs (.+?), the manifest's order;/m)
  const gen = m ? m[1].split(', ') : []
  if (JSON.stringify(gen) !== JSON.stringify(RUN_IDS)) {
    console.log('the block under ' + HERE + ' was written for the rungs ' + (gen.join(', ') || '(none read)') + ', not this check\'s ' + RUN_IDS.join(', ') + ': run gen42.py with the same --run and --without first')
    process.exit(2)
  }
}
const orig = fs.readFileSync(SRC, 'utf8')
const recText = fs.readFileSync(REC, 'utf8')
let bad = 0
const say = (ok, text) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + text) }
const note = (text) => console.log('note ' + text)

function bounds(text) {
  const ls = text.split('\n')
  const m = ls.findIndex(l => l.startsWith('// MANIFEST - the coordinator replaces'))
  if (m < 1 || !/^\/\/ =+$/.test(ls[m - 1])) throw new Error('no rule above the MANIFEST line')
  const e = ls.findIndex(l => l.startsWith('// =========================== END MANIFEST'))
  if (e < m) throw new Error('no END MANIFEST line after the MANIFEST line')
  return { ls, start: m - 1, end: e }
}
const o = bounds(orig)
const pre = o.ls.slice(0, o.start).join('\n'), post = o.ls.slice(o.end).join('\n')
const current = o.ls.slice(o.start, o.end).join('\n') + '\n'
const spliced = pre + '\n' + block + post
const out = path.join(HERE, 'wf-spliced-' + BATCH_NAME + '.js')
fs.writeFileSync(out, spliced)
console.log('run ' + RUN + ', climb batch ' + BATCH_NAME + '; the script\'s MANIFEST block is lines ' + (o.start + 1) + ' to ' + o.end + ' of ' + o.ls.length + '; the generated block has ' + block.split('\n').length + ' lines')
{
  const a = orig.split('\n'), z = spliced.split('\n')
  const head = a.slice(0, o.start), tail = a.slice(o.end)
  say(JSON.stringify(z.slice(0, o.start)) === JSON.stringify(head) && JSON.stringify(z.slice(z.length - tail.length)) === JSON.stringify(tail) && block.endsWith('\n') &&
    !block.split('\n').some(l => l.startsWith('// =========================== END MANIFEST')),
    'every line outside the block is byte-identical, the atomic lists among them; the block ends before END MANIFEST')
}

for (const f of [SRC, out]) {
  const r = cp.spawnSync('node', ['--check', f], { encoding: 'utf8' })
  say(r.status === 0, 'node --check ' + path.basename(f) + ': exit ' + r.status + (r.status ? ' ' + r.stderr.trim().slice(0, 300) : ''))
}
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
for (const [name, text] of [['original', orig], ['spliced', spliced]]) {
  try { new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'log', 'phase', 'budget', 'workflow', text.replace(/^export const meta/m, 'const meta')); say(true, 'the harness\'s parse: ' + name + ' accepted as an async function body, its export made const') }
  catch (e) { say(false, 'the harness\'s parse: ' + name + ' refused: ' + e.message) }
}

// The block, evaluated with the script's load checks (const LOOKUP_TOOL ... const keysOf) and its scatter line.
const s = bounds(spliced)
const manifest = s.ls.slice(s.start, s.end).join('\n')
const vStart = s.ls.findIndex(l => l.startsWith('const LOOKUP_TOOL = '))
const vEnd = s.ls.findIndex(l => l.startsWith('const keysOf = '))
const validation = s.ls.slice(vStart, vEnd + 1).join('\n')
const scatter = s.ls.find(l => l.startsWith('const SCATTER = '))
let r = null
try {
  r = new Function("const TOOLS = 'explorations/coordinator/tools'\n" + manifest + '\n' + scatter + '\n' + validation +
    '\nreturn { BATCH, BATCH_RECORD, BRIEFING_LISTS, RUNGS, SCATTER, BATCH_INTRO, ledgerFrom: typeof LEDGER_FROM }')()
  say(true, 'the block passes the script\'s own load checks')
} catch (e) { say(false, 'the block fails the script\'s load checks: ' + e.message) }

// The paths and names the script builds from the batch's name, evaluated from its own lines with the block's BATCH:
// each takes the name whole; BATCH is only ever concatenated, never read as a number.
{
  const afterBlock = s.ls.slice(s.end)
  const pathLines = ['const BATCH_DIR = ', 'const GATE_DIR = ', 'const LOG_DIR = ', 'const GATE_OUT = ', 'const SPEC_PDF = '].map(p => afterBlock.find(l => l.startsWith(p)))
  const mainLine = s.ls.find(l => l.startsWith('const MAIN = '))
  let p = null
  try { p = new Function("const BATCH = '" + BATCH_NAME + "'\n" + mainLine + '\n' + pathLines.join('\n') + '\nreturn { BATCH_DIR, GATE_DIR, LOG_DIR, GATE_OUT, SPEC_PDF }')() } catch (e) { p = null }
  say(!!p && p.BATCH_DIR === 'explorations/compile-ladder/climb-batch-' + BATCH_NAME && p.GATE_DIR === 'explorations/compile-ladder/climb-batch-' + BATCH_NAME + '/gate' && p.LOG_DIR === 'tmp/gate-batch-' + BATCH_NAME &&
    p.GATE_OUT === 'tmp/gate-batch-' + BATCH_NAME + '/out' && p.SPEC_PDF === '/home/user/fortress/tmp/gather/fortress-batch-' + BATCH_NAME + '.pdf',
    'the script\'s paths from the batch\'s name: ' + (p ? [p.BATCH_DIR, p.GATE_DIR, p.LOG_DIR, p.GATE_OUT, p.SPEC_PDF].join(', ') : 'not evaluated'))
  // Each use of BATCH after the block: the nearest character before it a + or the colon of an object's field, and
  // after it a +, a comma, a closing parenthesis, the line's end or a comment, so it is only ever concatenated.
  const uses = [], arith = []
  for (const line of afterBlock) {
    for (const m of line.matchAll(/\bBATCH\b/g)) {
      const before = line.slice(0, m.index).trimEnd(), after = line.slice(m.index + 5).trimStart()
      const ctx = line.slice(Math.max(0, m.index - 24), m.index + 29)
      uses.push(ctx)
      if (!/[+:]$/.test(before) || !(after === '' || /^([+,)]|\/\/)/.test(after))) arith.push(ctx)
    }
  }
  say(uses.length > 0 && !arith.length, 'outside the block BATCH is read ' + uses.length + ' times, each a string concatenation or a field, never a number' + (arith.length ? '; not: ' + arith.join(' | ') : ''))
  say(!fs.existsSync(path.join(ROOT, 'explorations/compile-ladder/climb-batch-' + BATCH_NAME)), 'the batch\'s folder, explorations/compile-ladder/climb-batch-' + BATCH_NAME + '/, does not exist yet')
}

if (r) {
  const ids = r.RUNGS.map(x => x.id).join(', ')
  const order = r.RUNGS.slice().sort((a, b) => b.expectedMinutes - a.expectedMinutes).map(x => x.id).join(' ')
  console.log('batch ' + r.BATCH + ', rungs ' + ids + ', scatter ' + r.SCATTER.map(x => x.id).join(' ') + ', intro ' + r.BATCH_INTRO.length + ' characters')
  say(r.BATCH === BATCH_NAME && r.BATCH_RECORD === RECORD_PATH && r.BRIEFING_LISTS === LISTS_PATH && ids === RUN_IDS.join(', ') && r.SCATTER.map(x => x.id).join(' ') === order, 'batch ' + BATCH_NAME + ', its record and lists, the rungs ' + RUN_IDS.join(', ') + ' and the scatter by expected minutes, ' + order)
  say(fs.existsSync(path.join(ROOT, r.BATCH_RECORD)) && fs.existsSync(path.join(ROOT, r.BRIEFING_LISTS)), 'the record and the lists the block names are on disk: ' + r.BATCH_RECORD + ', ' + r.BRIEFING_LISTS)
  say(r.ledgerFrom === 'undefined', 'no LEDGER_FROM: the gather numbers the new rows through ledger.py')
  say(r.RUNGS.every(x => Array.isArray(x.gateJoins) && !x.gateJoins.length), 'no rung brings a gate step: every new or moved test is in a gated folder, and testSpecData runs from the last landed summary')
  say(r.RUNGS.every(x => x.landsOnlyWith === undefined), 'no rung lands only with another, as section 1\'s common field gives it')
  say(r.RUNGS.every(x => x.expectedCheckerCrash === undefined && Array.isArray(x.expectedMoves) && !x.expectedMoves.length), 'no rung declares a crash or a program leaving the gate\'s compiled list (expectedMoves)')
  say(r.RUNGS.every(x => x.expectedCheckerCount === undefined), 'no rung declares a checker count: it is reported, never red')
  say(r.RUNGS.every(x => x.writesState === false), 'writesState false for every rung, as section 1\'s common field gives it')
  say(r.RUNGS.every(x => x.testIsStage === false), 'no rung\'s test is the stage')

  // The record's section 4, rung by rung, as gen42.py reads it.
  const rec = recText
  const s4 = rec.slice(rec.indexOf('\n## 4. The rungs\n'), rec.indexOf('\n## 5. '))
  const asAscii = (t) => t.replace(/`/g, '').replace(/…/g, '...').replace(/−/g, '-')
  function heading(id) {
    const m = new RegExp('^### (' + id + '\\. .*)$', 'm').exec(s4)
    return m ? asAscii(m[1]) : null
  }
  function sectionRaw(id) {
    const m = new RegExp('^### ' + id + '\\. .*$', 'm').exec(s4)
    if (!m) return null
    const rest = s4.slice(m.index + m[0].length)
    const nx = rest.search(/^### /m)
    return (nx < 0 ? rest : rest.slice(0, nx)).replace(/^\n+|\n+$/g, '')
  }
  const section = (id) => { const t = sectionRaw(id); return t === null ? null : asAscii(t) }
  // The record's section 1: the abbreviations of its opening paragraph, the table's row of one rung, and its ### block.
  const s1 = rec.slice(rec.indexOf('\n## 1. The manifest, rung by rung\n'), rec.indexOf('\n## 2. '))
  const ABBR = {}
  for (const m of s1.slice(0, s1.indexOf('\n|')).matchAll(/\b(REC|SPEC|SRC) (?:stands )?for `([^`]+)`/g)) ABBR[m[1]] = m[2]
  say(['REC'].every(k => ABBR[k] && /^doc:[^#]+#$/.test(ABBR[k]) && fs.existsSync(path.join(ROOT, ABBR[k].slice(4, -1)))) && ABBR.REC === 'doc:' + RECORD_PATH + '#' && ABBR.SPEC === 'doc:Specification/' && ABBR.SRC === 'code:ProjectFortress/src/com/sun/fortress/',
    'section 1 spells out REC, SPEC and SRC, the record on disk: ' + Object.entries(ABBR).map(([k, v]) => k + ' ' + v).join(', '))
  const REC_KEY = ABBR.REC || 'doc:' + RECORD_PATH + '#'
  function tableRow(id) {
    const m = new RegExp('^\\| ([0-9]) \\| ' + id + ' \\| `([a-z0-9-]+)` \\| (.*) \\| ([0-9]|2b|process) \\| ([0-9]+) \\|$', 'm').exec(s1)
    return m ? { run: m[1], slug: m[2], title: asAscii(m[3]), phase: m[4], minutes: +m[5] } : null
  }
  function rungBlock(id) {
    const m = new RegExp('^### ' + id + '$', 'm').exec(s1)
    if (!m) return null
    const rest = s1.slice(m.index + m[0].length)
    const nx = rest.search(/^### /m)
    const text = nx < 0 ? rest : rest.slice(0, nx)
    const field = (k) => { const f = new RegExp('^- \\*\\*' + k + ':\\*\\*\\s*(.*)$', 'm').exec(text); return f ? asAscii(f[1].trim()) : null }
    const lines = text.split('\n')
    const sub = (head) => { const i = lines.findIndex(l => l.startsWith(head)); if (i < 0) return null; const out = []; for (let j = i + 1; j < lines.length && lines[j].startsWith('  - '); j++) out.push(lines[j].slice(4)); return { head: lines[i], items: out } }
    const pts = sub('- **points to report:**')
    const br = sub('- **briefing**')
    const cm = br && /^- \*\*briefing\*\* \(([0-9]+) keys, ([0-9]+) checks\):$/.exec(br.head)
    const keys = br ? br.items.map(it => {
      const k = /^(`[^`]+`|(REC|SPEC|SRC) `([^`]+)`|ledger:[0-9]+|[PF]-[0-9]+)( \(check\))?: (.*)$/.exec(it)
      if (!k || (k[2] && !ABBR[k[2]])) return { bad: it }
      const recKey = k[2] ? ABBR[k[2]] + k[3] : k[1].replace(/`/g, '')
      const key = KEY_FIXES[recKey] || recKey
      return { key, recKey, check: !!k[4], reason: k[5] }
    }) : []
    return { slug: field('slug'), worktree: field('worktree'), run: field('run'), phase: field('phase'), section: field('section'), blurb: field('blurb'), landsOnlyWith: field('lands only with'),
      points: pts ? pts.items.map(p => asAscii(p.trim())) : [], counts: cm ? [+cm[1], +cm[2]] : null, keys }
  }
  const common = (() => { const a = s1.indexOf('\nFields common to the rungs:\n'); return a < 0 ? '' : s1.slice(a, s1.indexOf('\n### ', a)) })()
  say(/\*\*writes state:\*\* none: no rung changes how a program reads or writes mutable state\./.test(common) && /\*\*its test is the stage:\*\* no\./.test(common) && /\*\*joins the gate:\*\* none: every new or moved test is in a gated folder/.test(common) &&
    /\*\*expected moves:\*\* none: no program leaves step 7's list/.test(common) && /\*\*expected checker count:\*\* none declared/.test(common) && /\*\*expected checker crash:\*\* none\./.test(common) &&
    /^- \*\*lands only with:\*\* none\. Every rung lands on its own/m.test(common) && /^- \*\*phase:\*\* the column above, a field of its own in each manifest entry/m.test(common) &&
    /\*\*the stages:\*\* a rung runs the count stage and the distance stage only where its section asks them, with the checker's timing where its section names P-148: in run 1, D with the timing, L without; A where its finished patch's report leaves them; C and Z cite their probes' runs on the same code state, and their skeptics run the count stage, as for every change of the checker; F, H, E, T, U and W1 run neither \(`STAGE_BLIND` or no edit that the stages read\)\. In run 2, Q, G and Z2 with the timing, S and B without; K1, W2, M1 and M2 neither\. In run 3, I, D2, D3, K2, Z3, G2, Q2 and A2 with the timing; K4, W3 and P neither\. In run 4, I2, N, Z4, C6, D4, W4, G3 and A3 with the timing, V and K3 without; J neither\./.test(common),
    'the record\'s fields common to the rungs: no rung writing state, no stage as the test, no gate step (every new or moved test in a gated folder), no move, no count or crash declared, no rung landing only with another, the phase a field of each entry, and the stages run by run')
  say(ALL_IDS.every(x => !!tableRow(x)), 'section 1\'s table holds a row for each rung: ' + ALL_IDS.map(x => x + ' ' + ((tableRow(x) || {}).minutes || '?')).join(', '))
  say(Object.entries(RUNS).every(([n, rs]) => rs.every(x => (tableRow(x) || {}).run === n)), 'section 1\'s run column gives each rung the run that lists42.py\'s RUNS gives it')
  // lists42.py's briefings, reasons and checks, for the rungs of the block.
  const py = cp.spawnSync('python3', ['-B', '-c', 'import json, sys; sys.path.insert(0, sys.argv[1]); from lists42 import lists; ' +
    'L, R = lists(tuple(sys.argv[2].split(","))); print(json.dumps({r: {"briefing": L[r][0], "checks": L[r][1], "reasons": [x for _, x in R[r]]} for r in L}))', __dirname, RUN_IDS.join(',')], { encoding: 'utf8' })
  const lists = py.status === 0 ? JSON.parse(py.stdout) : null
  say(!!lists, 'lists42.py read' + (lists ? '' : ': ' + py.stderr.trim().slice(0, 300)))
  // Section 3: the forks, a numbered list led by each fork's label, X1 onward; the drift check's own heading.
  const FORKS_HEAD = 'Forks the batch takes', DRIFT_HEAD = 'The drift check, for every skeptic'
  const FORKS_KEY = REC_KEY + FORKS_HEAD, DRIFT_KEY = REC_KEY + DRIFT_HEAD
  say(FORKS_KEY === PY.forks && DRIFT_KEY === PY.drift, 'lists42.py\'s two keys of section 3 are the record\'s: ' + FORKS_HEAD + '; ' + DRIFT_HEAD)
  const sub3 = (head) => { const a = rec.indexOf('\n### ' + head + '\n'); if (a < 0) return ''; const rest = rec.slice(a + 1); const e = rest.slice(1).search(/\n#{1,3} /); return e < 0 ? rest : rest.slice(0, e + 1) }
  const fs3 = sub3(FORKS_HEAD), drift = sub3(DRIFT_HEAD)
  const leadOf = (l) => { const t = l.replace(/^[0-9]+\. /, ''); if (!t.startsWith('**')) return null; const c = t.indexOf('**', 2); return c > 2 ? t.slice(2, c) : null }
  const leads = fs3.split('\n').filter(l => /^[0-9]+\. /.test(l)).map(leadOf).filter(Boolean)
  const labels = leads.map(l => (/^(X[0-9]+)\. /.exec(l) || [])[1]).filter(Boolean)
  say(!!fs3 && labels.length === leads.length && labels.length > 0 && labels.every((l, i) => l === 'X' + (i + 1)), 'section 3\'s "' + FORKS_HEAD + '": ' + leads.length + ' forks led by their labels, ' + (labels[0] || '?') + ' to ' + (labels[labels.length - 1] || '?') + ', in order')
  say(!!drift && /^### The drift check, for every skeptic\n/.test(drift), 'section 3\'s "' + DRIFT_HEAD + '" is a heading of its own, ' + drift.length + ' characters')
  // Section 4's rule, run by run, and each section's "Overlaps by file.", for this run.
  const rule = (() => { const a = s4.indexOf('\n### The rule the rungs keep'); return a < 0 ? '' : s4.slice(a) })()
  const ruleRun = (/^- \*\*The batch rules, run by run\.\*\* ([^\n]*)$/m.exec(rule) || [, ''])[1]
  const gatherLine = (/^- \*\*The gather's order\*\* is the script's: ([^\n]*)$/m.exec(rule) || [, ''])[1]
  say(/^In a run no two rungs edit one declaration of the code, the library or the tests, and no rung builds on another/.test(ruleRun) && PR.ruleFiles.every(f => ruleRun.includes(f)) &&
    gatherLine.includes('Run ' + RUN + ': expected ' + THIS_RUN.join(', ') + '.'),
    'section 4\'s rule: no two rungs of a run on one declaration, none building on another; run ' + RUN + '\'s shared files ' + (PR.ruleFiles.join(', ') || 'to be named at its amendment') + '; the gather\'s order is the script\'s, expected ' + THIS_RUN.join(', '))
  const overlaps = (id) => (/\*\*Overlaps by file\.\*\* ([^\n]*)/.exec(sectionRaw(id) || '') || [, ''])[1]
  for (const x of RUN_IDS) {
    const ov = overlaps(x)
    const sharers = PR.sharers[x] || []
    const plain = ov.replace(/`[^`]*`/g, '')
    const named = [...new Set([...plain.matchAll(/\b([A-Z][0-9]?)\b(?![-0-9])/g)].map(m => m[1]))].filter(n => ALL_IDS.includes(n) && n !== x)
    const ok = sharers.length ? (SHARED_FILES.test(ov) && sharers.every(n => named.includes(n)) && /no declaration is shared|at declarations of (its|their) own/.test(ov)) : /^None[ .:]/.test(ov)
    say(ok, x + ': its "Overlaps by file." ' + (sharers.length ? 'names ' + sharers.join(', ') + ', each sharing a file with it, and the file, at declarations of their own' : 'opens with None' + (ok ? '' : ': ' + ov.slice(0, 160))))
    const extra = named.filter(n => THIS_RUN.includes(n) && !sharers.includes(n))
    if (extra.length) note(x + ': its "Overlaps by file." also names ' + extra.join(' and ') + ', of this run, sharing no file with it by section 4\'s rule')
  }
  const forkNames = (t) => [...t.matchAll(/\bforks? ((?:X[0-9]+(?:, | and )?)+)/g)].flatMap(m => m[1].split(/, | and /)).filter(Boolean)
  const rerun = /sees? it fail again|re-?run by the skeptic|skeptic re-?runs|run the stage yourself|skeptic rebuilds|re-anchor/i
  for (const x of r.RUNGS) {
    const want = section(x.id)
    say(want !== null && x.section === want, x.id + ': its section is the record\'s section 4 for ' + x.id + ' word for word (' + x.section.length + ' characters)')
    const b = rungBlock(x.id), row = tableRow(x.id)
    say(!!b && !!row && x.slug === row.slug && b.slug === row.slug && x.path === b.worktree && x.path === '/home/user/fortress-' + x.slug.replace(/^rung-/, '') &&
      x.expectedMinutes === row.minutes && x.phase === row.phase && b.phase === row.phase && b.run === RUN && row.run === RUN && x.blurb === b.blurb && JSON.stringify(x.pointsToReport) === JSON.stringify(b.points),
      x.id + ': slug, worktree, run ' + RUN + ', phase ' + x.phase + ', ' + x.expectedMinutes + ' minutes, blurb and ' + x.pointsToReport.length + ' points as section 1 gives them')
    say(!!b && b.landsOnlyWith === null, x.id + ': its block names no rung that it lands only with')
    say(!!b && b.section === heading(x.id) && x.title === heading(x.id).slice(x.id.length + 2) && !!row.title, x.id + ': its section field and title are its section 4 heading; the table\'s short name: ' + row.title)
    const l = lists && lists[x.id]
    say(!!l && JSON.stringify(x.briefing) === JSON.stringify(l.briefing) && JSON.stringify(x.checks) === JSON.stringify(l.checks) &&
      JSON.stringify(x.reasons) === JSON.stringify(l.reasons.map(asAscii)), x.id + ': briefing ' + x.briefing.length + ' keys, reasons ' + x.reasons.length + ', checks ' + x.checks.length + ', as lists42.py has them')
    say(x.checks.every(k => x.briefing.includes(k)), x.id + ': checks a sub-list of the briefing')
    say(x.branch === 'wip/' + x.slug && /^\/home\/user\/fortress-[a-z0-9-]+$/.test(x.path) && x.expectedMinutes > 0 && !fs.existsSync(x.path), x.id + ': ' + x.path + ' on ' + x.branch + ', ' + x.expectedMinutes + ' minutes; the worktree does not exist yet')
    say(Array.isArray(x.pointsToReport) && x.pointsToReport.length > 0 && x.pointsToReport.every(p => typeof p === 'string' && p.trim()), x.id + ': ' + x.pointsToReport.length + ' points to report')
    const texts = [x.title, x.blurb].concat(x.pointsToReport, x.reasons, x.briefing)
    const kept = nonAscii(x.section, '')
    say(!texts.concat([x.section]).some(t => /`/.test(t)) && !texts.some(t => nonAscii(t).length) && !nonAscii(x.section, KEPT).length,
      x.id + ': no backtick, and no character outside ASCII' + (kept.length ? ' but the section\'s ' + kept.length + ' kept from the record (' + [...new Set(kept)].map(c => 'U+' + c.charCodeAt(0).toString(16).toUpperCase().padStart(4, '0')).join(' ') + ')' : ''))
    say(!texts.concat([x.section]).some(t => rerun.test(t)), x.id + ': nothing asks a skeptic to see a failure again, rebuild, re-run or re-anchor')
    // As tools/workflow-scenarios.js refuses every brief that names one (climb-batch-workflow.md, "The brief"; "No skill text").
    const skillPath = /revival-changes\.md|\.claude\/skills\//
    const named = texts.concat([x.section]).filter(t => skillPath.test(t)).map(t => { const i = t.search(skillPath); return '"' + t.slice(Math.max(0, i - 60), i + 40).replace(/\n/g, ' ') + '"' })
    say(!named.length, x.id + ': no string the agents read names a path under .claude/skills/ or revival-changes.md, which the scenario checker refuses' + (named.length ? '; the record\'s ' + named.join(' | ') : ''))
    say(!texts.concat([x.section]).some(t => /Pavol/.test(t)), x.id + ': no string the agents read names the curator by name, which the scenario checker refuses')
    // The stages, by the kind that section 1's common fields give the rung.
    const speed = /speed pass|pass for speed/
    const stages = /^\*\*The stages\.\*\* ([^\n]*)/m.exec(x.section)
    const step = /^([0-9]+)\. \*\*The stages\*\* once on your final tree([^\n]*)$/m.exec(x.section)
    let kind, ok
    if (PR.stepStages.includes(x.id)) {
      const timed = PR.timed.includes(x.id)
      kind = 'in its step ' + (step ? step[1] : '?') + ', ' + (timed ? 'with the checker\'s timing (P-148)' : 'with no checker timing')
      ok = !!step && !!stages && /^Both, once/.test(stages[1]) && !/STAGE_BLIND/.test(stages[1]) &&
        (timed ? /^, with the checker's timing \(P-148[;)]/.test(step[2]) && /^Both, once, with the checker's timing/.test(stages[1])
               : !/checker's timing \(P-148/.test(step[2]) && /^Both, once, with no checker timing/.test(stages[1]))
    } else if (PR.cited.includes(x.id)) {
      kind = 'none by the worker, the probe\'s runs cited, the skeptic running the count stage'
      ok = !step && !!stages && /^None by you: the probe ran /.test(stages[1]) && /Your skeptic runs the count stage itself, as for every change of the checker\./.test(stages[1])
    } else if (PR.citedOrRun.includes(x.id)) {
      kind = 'both with the checker\'s timing only where its finished patch\'s report leaves them, else cited; the skeptic running the count stage'
      ok = !step && !!stages && /^Both, once, with the checker's timing, only where step [0-9]+ asks them; else none by you, and you cite the finish-up's run\./.test(stages[1]) && /Your skeptic runs the count stage itself, as for every change of the checker\./.test(stages[1])
    } else {
      kind = 'neither, its files listed (STAGE_BLIND)'
      ok = !step && !!stages && /^None[.:]/.test(stages[1]) && /STAGE_BLIND/.test(stages[1]) && !/count stage/.test(stages[1])
    }
    say(ok, x.id + ': the stages ' + kind + (ok ? '' : '; its "The stages." says ' + (stages ? '"' + stages[1].slice(0, 120) + '"' : 'nothing')))
    say(!speed.test(x.section), x.id + ': its section names no pass for speed')
    say(/shadow.patch/.test(x.section) === PR.shadow.includes(x.id), x.id + ': its section ' + (PR.shadow.includes(x.id) ? 'names' : 'does not name') + ' the distance stage\'s shadow patch')
    // Section 3's forks that the section names, each a fork of the list.
    const forks = [...new Set(forkNames(want || ''))]
    const missing = forks.filter(f => !labels.includes(f))
    say(!missing.length, x.id + ': the forks its section names are section 3\'s: ' + (forks.join(', ') || 'none named') + (missing.length ? '; not there: ' + missing.join(', ') : ''))
    // The record's section 1: the rung's briefing bullets, key by key, and their counts; the forks key and the drift
    // check's key each once and a check.
    const bk = b ? b.keys : []
    for (const [key, head] of [[FORKS_KEY, FORKS_HEAD], [DRIFT_KEY, DRIFT_HEAD]]) {
      const fi = bk.findIndex(k => k.key === key)
      say(fi >= 0 && bk.filter(k => k.key === key).length === 1 && x.briefing.filter(k => k === key).length === 1 && x.checks.includes(key) && bk[fi].check,
        x.id + ': the record\'s briefing names "' + head + '" once, as a check, and the block holds that key whole')
    }
    const pend = x.briefing.filter(k => PENDING.includes(k))
    if (pend.length) note(x.id + ': ' + pend.length + ' key of a section that a finish-up writes before the launch (lists42.py\'s PENDING): ' + pend.map(k => k.replace(/^doc:explorations\//, '')).join(' | ') + '; lists42.py --run ' + RUN + ' says whether it is written')
    say(!!b && !!b.counts && b.counts[0] === bk.length && b.counts[1] === bk.filter(k => k.check).length && x.briefing.length === bk.length && x.checks.length === b.counts[1],
      x.id + ': the record\'s briefing gives ' + (b && b.counts ? b.counts[0] + ' keys and ' + b.counts[1] + ' checks' : 'no counts') + ', lists ' + bk.length + ' and marks ' + bk.filter(k => k.check).length + ' (check); lists42.py ' + x.briefing.length + ' and ' + x.checks.length)
    const lc = (t) => t.charAt(0).toLowerCase() + t.slice(1)
    const diff = []
    if (bk.some(k => k.bad)) diff.push('unread bullets: ' + bk.filter(k => k.bad).map(k => k.bad.slice(0, 80)).join(' | '))
    if (JSON.stringify(bk.map(k => k.key)) !== JSON.stringify(x.briefing)) diff.push('the keys differ: ' + x.briefing.filter((k, i) => !bk[i] || bk[i].key !== k).map(k => k.slice(0, 80)).join(' | '))
    if (JSON.stringify(bk.filter(k => k.check).map(k => k.key)) !== JSON.stringify(x.checks)) diff.push('the checks differ')
    bk.forEach((k, i) => {
      const got = x.reasons[i]
      if (got === undefined || k.bad) return
      if (lc(asAscii(k.reason)) !== lc(got)) diff.push(k.key.slice(0, 60) + ' -> ' + got)
    })
    const fixed = bk.filter(k => k.recKey && k.recKey !== k.key)
    say(!!b && !diff.length, x.id + ': every key, its (check) mark and its reason are the record\'s, in its order' + (fixed.length ? ', ' + fixed.length + ' key read through KEY_FIXES (' + fixed.map(k => k.key).join(' | ') + ')' : '') + (diff.length ? '; ' + diff.join('; ') : ''))
  }
  say(!/[^\x00-\x7f]|`/.test(r.BATCH_INTRO) && !rerun.test(r.BATCH_INTRO) && !/revival-changes\.md|\.claude\/skills\/|Pavol/.test(r.BATCH_INTRO), 'the intro: ASCII, no backtick, no re-run, no skill path, no name')
  const introSentences = r.BATCH_INTRO.split(/(?<=[.;])\s+|\n+/)
  say(introSentences.filter(t => /speed pass|pass for speed/.test(t)).length === 0, 'the intro names no pass for speed')
  const introLines = [...r.BATCH_INTRO.matchAll(/^- ([A-Z][0-9]?), /mg)].map(m => m[1])
  say(new RegExp('^This run is climb batch ' + BATCH_NAME + ', the ' + PR.ordinal + ' run of the record CLIMB-BATCH-42\\.md').test(r.BATCH_INTRO) && JSON.stringify(introLines) === JSON.stringify(RUN_IDS),
    'the intro: run ' + RUN + ' of the record, a line for each of its rungs and for no other (' + introLines.join(', ') + ')')
  say(PR.introSay.every(t => r.BATCH_INTRO.includes(t)), 'the intro: ' + (PR.introSay.join(' ') || 'nothing asked of it'))
  // The atomic runs and the gate's comparand (section 6, "The gate, and what it should show").
  const gateSec = (() => { const a = rec.indexOf('\n### The gate, and what it should show\n'); if (a < 0) return ''; const rest = rec.slice(a + 1); const e = rest.slice(1).search(/\n#{1,3} /); return e < 0 ? rest : rest.slice(0, e + 1) })()
  const listOf = (name) => { const l = s.ls.find(l => l.startsWith('const ' + name + ' = ')); const m = l && /= '([^']*)'/.exec(l); return m ? m[1].split(' ').filter(Boolean) : [] }
  const atomicCompiler = listOf('ATOMIC_COMPILER'), atomicOther = listOf('ATOMIC_OTHER')
  const programs = atomicCompiler.length + atomicOther.length
  const atomicSaid = /^- The atomic runs: unchanged, the script's two lists;[^\n]* ([0-9]+) of ([0-9]+),/m.exec(gateSec)
  say(!!atomicSaid && +atomicSaid[1] === 3 * programs && +atomicSaid[2] === 3 * programs && new Set(atomicCompiler.concat(atomicOther)).size === programs && programs > 0,
    'the atomic runs unchanged, as the record\'s gate section gives them: the spliced script\'s two lists hold ' + programs + ' programs, each once, ' + 3 * programs + ' runs')
  const atomicLine = s.ls.find(l => l.includes('Run atomic_runs ')) || ''
  say(atomicLine.includes("(3 * (ATOMIC_COMPILER + ' ' + ATOMIC_OTHER).split(' ').length) + ' lines."), 'the gate role counts the atomic runs\' lines from the two lists, three for each program: ' + 3 * programs + ' here')
  {
    const sh = (cmd) => cp.spawnSync('bash', ['-c', cmd], { encoding: 'utf8', cwd: ROOT, env: Object.assign({}, process.env, { FORTRESS_HOME: ROOT }) })
    const gf = 'explorations/coordinator/tools/gate-functions.sh'
    const last = sh('source ' + gf + ' && last_landed_summary').stdout.trim()
    if (RUN === '1') {
      const wantDir = 'climb-batch-41'
      const named = /^Run 1's comparands are climb batch 41's, in `compile-ladder\/climb-batch-41\/gate\/`, its figures read there: ([0-9,]+) tests in ([0-9]+) suites, none failing, among them `CompilerJUTest` ([0-9,]+), `OneLibraryJUTest` ([0-9,]+), `OtherCompilerJUTest` ([0-9,]+), `LibraryJUTest` ([0-9,]+), the four system shards ([0-9,]+) and `SpecDataJUTest` ([0-9,]+) \(`summary\.txt`\); ([0-9]+) of ([0-9]+) atomic runs `PASS`/m.exec(gateSec)
      const landed = last === 'explorations/compile-ladder/' + wantDir + '/gate/summary.txt'
      say(!!named && landed, 'the gate\'s comparand: the record names ' + wantDir + '\'s gate for run 1, and last_landed_summary, which the gate role compares with, names ' + (last || 'nothing') +
        (named && !landed ? '; climb batch 41 is not the last landed gate, so the record\'s comparand is to be read again before the launch' : ''))
      if (landed && named) {
        const text = fs.readFileSync(path.join(ROOT, last), 'utf8')
        const rows = text.split('\n').map(l => l.split('\t')).filter(f => f.length === 5 && !f[0].startsWith('#'))
        const n = (k) => rows.filter(f => f[0].endsWith('/' + k)).reduce((a, f) => a + +f[1], 0)
        const got = [rows.reduce((a, f) => a + +f[1], 0), rows.length, n('CompilerJUTest'), n('OneLibraryJUTest'), n('OtherCompilerJUTest'), n('LibraryJUTest'), n('SystemJUTest'), n('SpecDataJUTest'),
          text.split('\n').filter(l => /^# atomic .* PASS$/.test(l)).length]
        const said = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => +named[i].replace(/,/g, ''))
        const failing = rows.filter(f => +f[2] || +f[3]).length
        say(JSON.stringify(got) === JSON.stringify(said) && failing === 0 && +named[10] === said[8],
          'the comparand\'s figures as the record reads them: ' + said.join(', ') + (JSON.stringify(got) !== JSON.stringify(said) ? '; the summary: ' + got.join(', ') : '') + '; ' + failing + ' suites failing')
      }
      // The tracks that gain tests (the record's testFast and testSystem lines): the compiler and onelibrary tracks and
      // the system suite (its first shard) raised by one each, and F's JUnit test a new suite of the misc track.
      const tracksNamed = /^- `testFast`, at version 69 once F lands: the compiler track gains [^\n]*; the onelibrary track gains [^\n]*; the misc track gains F's JUnit test; none failing\./m.test(gateSec) &&
        /^- `testSystem`: [^\n]*$/m.test(gateSec)
      const gateText = (s.ls.find(l => l.includes('A count that went up is the batch') && l.includes('s new tests.')) || '')
      const tmpA = path.join(HERE, 'gate-comparand-' + BATCH_NAME + '.txt'), tmpB = path.join(HERE, 'gate-with-tests-' + BATCH_NAME + '.txt')
      let ok = false, said = ''
      if (last && fs.existsSync(path.join(ROOT, last))) {
        const base = fs.readFileSync(path.join(ROOT, last), 'utf8')
        fs.writeFileSync(tmpA, base)
        const TRACKS = /^((?:fast-compiler\/CompilerJUTest|fast-onelibrary\/OneLibraryJUTest|system-0\/SystemJUTest)\t)([0-9]+)\t/mg
        const raised = base.replace(TRACKS, (m, k, n) => k + (+n + 1) + '\t').replace(/^(#suite[^\n]*\n)/, '$1fast-misc/NewSuiteOfTheRunJUTest\t1\t0\t0\t0\n')
        fs.writeFileSync(tmpB, raised)
        if ((base.match(TRACKS) || []).length !== 3) said = 'the 3 tracks not found in the comparand; '
        const g = sh('source ' + gf + ' && gate_compare ' + JSON.stringify(tmpA) + ' ' + JSON.stringify(tmpB))
        const lines = g.stdout.trim().split('\n').filter(Boolean)
        ok = !said && g.status === 0 && lines.every(l => /^COUNT SUMMED\t/.test(l))
        said += 'exit ' + g.status + (lines.length ? ', ' + lines.join(' | ').slice(0, 300) : ', no line')
      }
      say(tracksNamed && !!gateText && ok, 'the record\'s gate section names the tracks that gain tests; gate_compare on the comparand and on the comparand with CompilerJUTest, OneLibraryJUTest and the system suite one test more each and a new misc suite: ' + said + '; the gate role says a count that went up is the batch\'s new tests')
    } else if (RUN === '2') {
      // Run 2's comparand, read again at its amendment: run 1's gate, red at its one run on one program that the gate's
      // repair answered (its # repair-tests lines), which gate_compare does not read, since it reads a comparand's
      // counts and not its failures.
      const wantDir = 'climb-batch-42'
      const named = /^Run 2's comparands are run 1's, in `compile-ladder\/climb-batch-42\/gate\/`, its figures read there: ([0-9,]+) tests in ([0-9]+) suites, ([0-9]+) failing in one program, `([^`]+)`, which the gate's repair answered[^\n]*among them `CompilerJUTest` ([0-9,]+), `OneLibraryJUTest` ([0-9,]+), `OtherCompilerJUTest` ([0-9,]+), `LibraryJUTest` ([0-9,]+), the four system shards ([0-9,]+) and `SpecDataJUTest` ([0-9,]+) \(`summary\.txt`\); ([0-9]+) of ([0-9]+) atomic runs `PASS`/m.exec(gateSec)
      const landed = last === 'explorations/compile-ladder/' + wantDir + '/gate/summary.txt'
      say(!!named && landed, 'the gate\'s comparand: the record names ' + wantDir + '\'s gate for run 2, and last_landed_summary, which the gate role compares with, names ' + (last || 'nothing') +
        (named && !landed ? '; run 1 is not the last landed gate, so the record\'s comparand is to be read again before the launch' : ''))
      let tmpA = null
      if (landed && named) {
        const text = fs.readFileSync(path.join(ROOT, last), 'utf8')
        const rows = text.split('\n').map(l => l.split('\t')).filter(f => f.length === 5 && !f[0].startsWith('#'))
        const n = (k) => rows.filter(f => f[0].endsWith('/' + k)).reduce((a, f) => a + +f[1], 0)
        const got = [rows.reduce((a, f) => a + +f[1], 0), rows.length, rows.reduce((a, f) => a + +f[2] + +f[3], 0), n('CompilerJUTest'), n('OneLibraryJUTest'), n('OtherCompilerJUTest'), n('LibraryJUTest'), n('SystemJUTest'), n('SpecDataJUTest'),
          text.split('\n').filter(l => /^# atomic .* PASS$/.test(l)).length]
        const said = [1, 2, 3, 5, 6, 7, 8, 9, 10, 11].map(i => +named[i].replace(/,/g, ''))
        const failingRows = rows.filter(f => +f[2] || +f[3])
        const answered = failingRows.every(f => text.split('\n').some(l => l.startsWith('# repair-tests answered\t' + f[0] + ':') && l.includes(named[4])))
        say(JSON.stringify(got) === JSON.stringify(said) && failingRows.length === 1 && answered && +named[12] === said[9],
          'the comparand\'s figures as the record reads them: ' + said.join(', ') + (JSON.stringify(got) !== JSON.stringify(said) ? '; the summary: ' + got.join(', ') : '') + '; ' + failingRows.length + ' suite failing, ' + (answered ? 'answered by the repair\'s line, naming ' + named[4] : 'not answered by a # repair-tests line'))
        tmpA = text
      }
      // The tracks that run 2's moves change (the record's testFast line): tests move from the compiler, othercompiler and
      // library tracks into the onelibrary track, their sum rising by the new test files only; gate_compare on the
      // comparand and on the comparand so moved, with the system suite one test more, finds only COUNT SUMMED.
      const tracksNamed = /^- `testFast`: the compiler track loses M1's moved tests[^\n]*the othercompiler and library tracks lose M2's moved tests; the onelibrary track gains the moved tests[^\n]*the four compiled tracks' sum rises by the new test files only; none failing\./m.test(gateSec) &&
        /^- `testSystem`: [^\n]*$/m.test(gateSec)
      let ok = false, said = ''
      if (tmpA) {
        const pa = path.join(HERE, 'gate-comparand-' + BATCH_NAME + '.txt'), pb = path.join(HERE, 'gate-moved-' + BATCH_NAME + '.txt')
        const base = tmpA.replace(/^(fast-onelibrary\/OneLibraryJUTest\t[0-9]+)\t[0-9]+\t/m, '$1\t0\t')
        fs.writeFileSync(pa, base)
        const move = (k, d) => (s) => s.replace(new RegExp('^(' + k.replace('/', '\\/') + '\\t)([0-9]+)\\t', 'm'), (m, a, n) => a + (+n + d) + '\t')
        let moved = base
        for (const f of [move('fast-compiler/CompilerJUTest', -400), move('fast-othercompiler/OtherCompilerJUTest', -40), move('fast-library/LibraryJUTest', -8), move('fast-onelibrary/OneLibraryJUTest', 455), move('system-0/SystemJUTest', 1)]) moved = f(moved)
        fs.writeFileSync(pb, moved)
        const g = sh('source ' + gf + ' && gate_compare ' + JSON.stringify(pa) + ' ' + JSON.stringify(pb))
        const lines = g.stdout.trim().split('\n').filter(Boolean)
        ok = g.status === 0 && lines.length > 0 && lines.every(l => /^COUNT SUMMED\t/.test(l))
        said = 'exit ' + g.status + (lines.length ? ', ' + lines.join(' | ').slice(0, 300) : ', no line')
      }
      say(tracksNamed && ok, 'the record\'s gate section names the tracks that run 2\'s moves change; gate_compare on the comparand (its answered failures cleared) and on the comparand with 448 compiled tests moved into the onelibrary track and seven more, and the system suite one more: ' + said)
    } else if (RUN === '3') {
      // Run 3's comparand, read again at its amendment: run 2's gate, green at its one run, read as run 1's comparand
      // was, and gate_compare on it and on it with the tracks that gain tests raised finding nothing red.
      const wantDir = 'climb-batch-42b'
      const named = /^Run 3's comparands are run 2's, in `compile-ladder\/climb-batch-42b\/gate\/`, its figures read there: ([0-9,]+) tests in ([0-9]+) suites, none failing, among them `CompilerJUTest` ([0-9,]+), `OneLibraryJUTest` ([0-9,]+), `OtherCompilerJUTest` ([0-9,]+), `LibraryJUTest` ([0-9,]+), the four system shards ([0-9,]+) and `SpecDataJUTest` ([0-9,]+) \(`summary\.txt`\); ([0-9]+) of ([0-9]+) atomic runs `PASS`/m.exec(gateSec)
      const landed = last === 'explorations/compile-ladder/' + wantDir + '/gate/summary.txt'
      say(!!named && landed, 'the gate\'s comparand: the record names ' + wantDir + '\'s gate for run 3, and last_landed_summary, which the gate role compares with, names ' + (last || 'nothing') +
        (named && !landed ? '; run 2 is not the last landed gate, so the record\'s comparand is to be read again before the launch' : ''))
      if (landed && named) {
        const text = fs.readFileSync(path.join(ROOT, last), 'utf8')
        const rows = text.split('\n').map(l => l.split('\t')).filter(f => f.length === 5 && !f[0].startsWith('#'))
        const n = (k) => rows.filter(f => f[0].endsWith('/' + k)).reduce((a, f) => a + +f[1], 0)
        const got = [rows.reduce((a, f) => a + +f[1], 0), rows.length, n('CompilerJUTest'), n('OneLibraryJUTest'), n('OtherCompilerJUTest'), n('LibraryJUTest'), n('SystemJUTest'), n('SpecDataJUTest'),
          text.split('\n').filter(l => /^# atomic .* PASS$/.test(l)).length]
        const said = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => +named[i].replace(/,/g, ''))
        const failing = rows.filter(f => +f[2] || +f[3]).length
        say(JSON.stringify(got) === JSON.stringify(said) && failing === 0 && +named[10] === said[8],
          'the comparand\'s figures as the record reads them: ' + said.join(', ') + (JSON.stringify(got) !== JSON.stringify(said) ? '; the summary: ' + got.join(', ') : '') + '; ' + failing + ' suites failing')
      }
      // The tracks that gain tests (the record's testFast and testSystem lines for run 3): the compiler and onelibrary
      // tracks and the system suite raised by one each.
      const tracksNamed = /^- `testFast`: the compiler track gains D2's[^\n]*; the onelibrary track gains [^\n]*; the four compiled tracks' sum rises by the new test files only; none failing\./m.test(gateSec) &&
        /^- `testSystem`: I's walk tests[^\n]*$/m.test(gateSec)
      const tmpA = path.join(HERE, 'gate-comparand-' + BATCH_NAME + '.txt'), tmpB = path.join(HERE, 'gate-with-tests-' + BATCH_NAME + '.txt')
      let ok = false, said = ''
      if (last && fs.existsSync(path.join(ROOT, last))) {
        const base = fs.readFileSync(path.join(ROOT, last), 'utf8')
        fs.writeFileSync(tmpA, base)
        const TRACKS = /^((?:fast-compiler\/CompilerJUTest|fast-onelibrary\/OneLibraryJUTest|system-0\/SystemJUTest)\t)([0-9]+)\t/mg
        const raised = base.replace(TRACKS, (m, k, n) => k + (+n + 1) + '\t')
        fs.writeFileSync(tmpB, raised)
        if ((base.match(TRACKS) || []).length !== 3) said = 'the 3 tracks not found in the comparand; '
        const g = sh('source ' + gf + ' && gate_compare ' + JSON.stringify(tmpA) + ' ' + JSON.stringify(tmpB))
        const lines = g.stdout.trim().split('\n').filter(Boolean)
        ok = !said && g.status === 0 && lines.every(l => /^COUNT SUMMED\t/.test(l))
        said += 'exit ' + g.status + (lines.length ? ', ' + lines.join(' | ').slice(0, 300) : ', no line')
      }
      say(tracksNamed && ok, 'the record\'s gate section names the tracks that run 3 adds to; gate_compare on the comparand and on the comparand with CompilerJUTest, OneLibraryJUTest and the system suite one test more each: ' + said)
    } else if (RUN === '4') {
      // Run 4's comparand, read again at its amendment: run 3's gate, green at its second run after its repair, read as run
      // 3's comparand was, and gate_compare on it and on it with the tracks that gain tests raised finding nothing red.
      const wantDir = 'climb-batch-42c'
      const named = /^Run 4's comparands are run 3's, in `compile-ladder\/climb-batch-42c\/gate\/`, its figures read there: ([0-9,]+) tests in ([0-9]+) suites, none failing, among them `CompilerJUTest` ([0-9,]+), `OneLibraryJUTest` ([0-9,]+), `OtherCompilerJUTest` ([0-9,]+), `LibraryJUTest` ([0-9,]+), the four system shards ([0-9,]+) and `SpecDataJUTest` ([0-9,]+) \(`summary\.txt`\); ([0-9]+) of ([0-9]+) atomic runs `PASS`/m.exec(gateSec)
      const landed = last === 'explorations/compile-ladder/' + wantDir + '/gate/summary.txt'
      say(!!named && landed, 'the gate\'s comparand: the record names ' + wantDir + '\'s gate for run 4, and last_landed_summary, which the gate role compares with, names ' + (last || 'nothing') +
        (named && !landed ? '; run 3 is not the last landed gate, so the record\'s comparand is to be read again before the launch' : ''))
      if (landed && named) {
        const text = fs.readFileSync(path.join(ROOT, last), 'utf8')
        const rows = text.split('\n').map(l => l.split('\t')).filter(f => f.length === 5 && !f[0].startsWith('#'))
        const n = (k) => rows.filter(f => f[0].endsWith('/' + k)).reduce((a, f) => a + +f[1], 0)
        const got = [rows.reduce((a, f) => a + +f[1], 0), rows.length, n('CompilerJUTest'), n('OneLibraryJUTest'), n('OtherCompilerJUTest'), n('LibraryJUTest'), n('SystemJUTest'), n('SpecDataJUTest'),
          text.split('\n').filter(l => /^# atomic .* PASS$/.test(l)).length]
        const said = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => +named[i].replace(/,/g, ''))
        const failing = rows.filter(f => +f[2] || +f[3]).length
        say(JSON.stringify(got) === JSON.stringify(said) && failing === 0 && +named[10] === said[8],
          'the comparand\'s figures as the record reads them: ' + said.join(', ') + (JSON.stringify(got) !== JSON.stringify(said) ? '; the summary: ' + got.join(', ') : '') + '; ' + failing + ' suites failing')
      }
      // The tracks that gain tests (the record's testFast and testSystem lines for run 4): the compiler and onelibrary
      // tracks and the system suite raised by one each.
      const tracksNamed = /^- `testFast`: the compiler track gains Z4's[^\n]*; the onelibrary track [^\n]*; the four compiled tracks' sum rises by the new test files only; none failing\./m.test(gateSec) &&
        /^- `testSystem`: V's[^\n]*$/m.test(gateSec)
      const tmpA = path.join(HERE, 'gate-comparand-' + BATCH_NAME + '.txt'), tmpB = path.join(HERE, 'gate-with-tests-' + BATCH_NAME + '.txt')
      let ok = false, said = ''
      if (last && fs.existsSync(path.join(ROOT, last))) {
        const base = fs.readFileSync(path.join(ROOT, last), 'utf8')
        fs.writeFileSync(tmpA, base)
        const TRACKS = /^((?:fast-compiler\/CompilerJUTest|fast-onelibrary\/OneLibraryJUTest|system-0\/SystemJUTest)\t)([0-9]+)\t/mg
        const raised = base.replace(TRACKS, (m, k, n) => k + (+n + 1) + '\t')
        fs.writeFileSync(tmpB, raised)
        if ((base.match(TRACKS) || []).length !== 3) said = 'the 3 tracks not found in the comparand; '
        const g = sh('source ' + gf + ' && gate_compare ' + JSON.stringify(tmpA) + ' ' + JSON.stringify(tmpB))
        const lines = g.stdout.trim().split('\n').filter(Boolean)
        ok = !said && g.status === 0 && lines.every(l => /^COUNT SUMMED\t/.test(l))
        said += 'exit ' + g.status + (lines.length ? ', ' + lines.join(' | ').slice(0, 300) : ', no line')
      }
      say(tracksNamed && ok, 'the record\'s gate section names the tracks that run 4 adds to; gate_compare on the comparand and on the comparand with CompilerJUTest, OneLibraryJUTest and the system suite one test more each: ' + said)
    } else {
      note('run ' + RUN + '\'s comparand is the gate of the run before, read again at its amendment (section 6, "Before each later run"); last_landed_summary names ' + (last || 'nothing'))
    }
  }
  const paths = r.RUNGS.map(x => x.path), slugs = r.RUNGS.map(x => x.slug)
  const allSlugs = ALL_IDS.map(x => (tableRow(x) || {}).slug)
  say(new Set(paths).size === paths.length && new Set(slugs).size === slugs.length && new Set(allSlugs).size === allSlugs.length, 'every rung has its own worktree and branch, across the runs')
  say(!/[^\x00-\x7f]/.test(spliced) && !/[^\x00-\x7f]/.test(block), 'the block and the spliced script hold no character outside ASCII')
  say(!rec.includes('const RUNGS') && !rec.includes('_ENTRY = {') && rec.includes('compile-ladder/plan-42/manifest/'), 'the record names the generator\'s folder, compile-ladder/plan-42/manifest/, and holds no copy of the block')
}

const same = current === block
console.log((same ? 'the tracked script\'s block equals the generated one' : 'the tracked script\'s block differs from the generated one') + (WRITE ? '' : '; --write splices it'))
if (WRITE) {
  if (bad) console.log('not written: ' + bad + ' problem(s)')
  else if (same) console.log('nothing to write')
  else { fs.writeFileSync(SRC, spliced); console.log('wrote the block into ' + path.relative(ROOT, SRC)) }
}
console.log('problems: ' + bad)
process.exitCode = bad ? 1 : 0
