// Checks the MANIFEST block that gen46.py wrote for climb batch 46 in a scratch copy of the workflow script, and with
// --write splices it into explorations/coordinator/climb-batch-workflow.js, with the run's name and its line for the
// curator in the script's meta. The app titles every run's card by the script's file name, so that line, CARD below, is
// where the curator sees which batch runs. gen46.py asserts the record's form, lists46.py the keys, and this file what
// only the spliced script shows: every line outside the block, the name and the line for the curator unchanged, the script
// parsed as the harness parses it, the script's own load checks passed, each rung's fields against lists46.py, the text
// rules of the briefs, the batch's folder new, and the record, the lists and each path that a section names on disk. Then
// tools/workflow-scenarios.js runs on the copy. Made from plan-45/manifest/check45.js.
//   node check46.js [--only E,J,P] [--without F] [--open] [--write]     the flags that stack46.py and gen46.py had
// --open lets an open place (@@) and a path that is not there yet pass, and tells them. It splices nothing.
const fs = require('fs'), cp = require('child_process'), path = require('path')
const ROOT = process.env.FORTRESS_HOME || path.resolve(__dirname, '../../../..')
const OUT = process.env.OUT46 || path.join(ROOT, 'tmp')
const SRC = path.join(ROOT, 'explorations/coordinator/climb-batch-workflow.js')
const argv = process.argv.slice(2), OPEN = argv.includes('--open')
const BATCH = '46'
const CARD = 'Climb batch 46: ten finished pieces, so that the compiler decides each thing in one place, shows all errors at once, and runs some thirty programs more'
const block = fs.readFileSync(path.join(OUT, 'manifest' + BATCH + '.js'), 'utf8')
const orig = fs.readFileSync(SRC, 'utf8')
let bad = 0
const say = (ok, text) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + text) }
const bounds = (ls) => {
  const m = ls.findIndex(l => l.startsWith('// MANIFEST - the coordinator replaces')), e = ls.findIndex(l => l.startsWith('// =========================== END MANIFEST'))
  if (m < 1 || !/^\/\/ =+$/.test(ls[m - 1]) || e < m) throw new Error('the MANIFEST lines are not found')
  return [m - 1, e]
}
const NAME = /^  name: 'climb-batch(-[0-9a-z]+)?',$/
const LINE = /^  description: '[^']*',$/
const ols = orig.split('\n'), [os, oe] = bounds(ols)
const NAMED = "  name: 'climb-batch-" + BATCH + "',", TOLD = "  description: '" + CARD + "',"
const head = ols.slice(0, os).map(l => NAME.test(l) ? NAMED : LINE.test(l) ? TOLD : l)
const spliced = head.join('\n') + '\n' + block + ols.slice(oe).join('\n')
const zls = spliced.split('\n'), [zs, ze] = bounds(zls)
const rest = (ls, s, e) => JSON.stringify([ls.slice(0, s).filter(l => !NAME.test(l) && !LINE.test(l)), ls.slice(e)])
say(rest(zls, zs, ze) === rest(ols, os, oe) && [NAMED, TOLD].every(x => head.filter(l => l === x).length === 1), "the run's name and its line for the curator are in the script's meta, and every other line outside the block is unchanged")
const copy = path.join(OUT, 'wf-spliced-' + BATCH + '.js')
fs.writeFileSync(copy, spliced)
say(cp.spawnSync('node', ['--check', copy]).status === 0, 'node --check of the spliced script')
try { new (Object.getPrototypeOf(async function () {}).constructor)('args', 'agent', 'pipeline', 'parallel', 'log', 'phase', 'budget', 'workflow', spliced.replace(/^export const meta/m, 'const meta')); say(true, "the harness's parse") } catch (e) { say(false, "the harness's parse: " + e.message) }
const from = (p) => { const i = zls.findIndex(l => l.startsWith(p)); if (i < 0) throw new Error('no line "' + p + '" in the script'); return i }
let r = null
try {
  r = new Function("const TOOLS = 'explorations/coordinator/tools'\n" + zls.slice(zs, ze).join('\n') + '\n' + zls[from('const SCATTER = ')] + '\n' +
    zls.slice(from('const LOOKUP_TOOL = '), from('const keysOf = ') + 1).join('\n') + '\nreturn { BATCH, BATCH_RECORD, BRIEFING_LISTS, RUNGS, SCATTER, BATCH_INTRO }')()
  say(true, "the block passes the script's own load checks")
} catch (e) { say(false, "the script's load checks: " + e.message) }
if (r) {
  console.log('batch ' + r.BATCH + ', rungs ' + r.RUNGS.map(x => x.id).join(', ') + ', started in the order ' + r.SCATTER.map(x => x.id).join(' '))
  say(r.BATCH === BATCH && fs.existsSync(path.join(ROOT, r.BATCH_RECORD)) && fs.existsSync(path.join(ROOT, r.BRIEFING_LISTS)), 'the batch, its record and its lists')
  say(!fs.existsSync(path.join(ROOT, 'explorations/compile-ladder/climb-batch-' + BATCH)), "the batch's folder does not exist yet")
  say(new Set(r.RUNGS.map(x => x.slug)).size === r.RUNGS.length && r.RUNGS.every(x => !fs.existsSync(x.path) && !fs.existsSync(path.join(ROOT, 'explorations/compile-ladder', x.slug))), 'each slug, worktree and rung folder is new')
  const lists = JSON.parse(cp.execFileSync('python3', ['-B', '-c', 'import json, sys; sys.path.insert(0, sys.argv[1]); from lists46 import R, chosen; print(json.dumps([[r, bool(R[r].get("finished")), R[r].get("lands_only_with", [])] for r in chosen(sys.argv[2:])]))', __dirname, ...argv], { encoding: 'utf8' }))
  say(JSON.stringify(lists) === JSON.stringify(r.RUNGS.map(x => [x.id, x.finishedPatch === true, x.landsOnlyWith || []])), 'the finished patches (' + (r.RUNGS.filter(x => x.finishedPatch).map(x => x.id).join(', ') || 'none') + ') and the tied landings (' + (r.RUNGS.filter(x => x.landsOnlyWith).map(x => x.id + ' with ' + x.landsOnlyWith.join(', ')).join('; ') || 'none') + ') are those of lists46.py')
  say(r.RUNGS.every(x => x.phase && x.expectedMinutes > 0 && x.pointsToReport.length && x.briefing.length && x.checks.length && !x.writesState && !x.testIsStage && !x.gateJoins.length && !x.expectedMoves.length), "each rung's fields; points to report: " + r.RUNGS.map(x => x.id + ' ' + x.pointsToReport.length).join(', '))
  const beneath = r.RUNGS.filter(x => x.stackedOn), starts = [...new Set(beneath.map(x => x.stackedOn.start))]
  say(beneath.length === starts.length && starts.every(c => cp.spawnSync('git', ['-C', ROOT, 'cat-file', '-e', c + '^{commit}']).status === 0), 'the stack, each start a commit that is here: ' + (beneath.map(x => x.id + ' on ' + x.stackedOn.rungs.join(', ') + ' at ' + x.stackedOn.start.slice(0, 12)).join('; ') || 'none'))
  const texts = [['the intro', r.BATCH_INTRO]].concat(r.RUNGS.flatMap(x => [x.section, x.blurb, x.title].concat(x.pointsToReport, x.reasons).map(t => [x.id, t])))
  const wrong = texts.filter(([, t]) => /[^\x00-\x7f]|\x60|\.claude\/skills\/|revival-changes\.md|Pavol/.test(t))
  say(!wrong.length, 'no text holds a character outside ASCII, a backtick, a path of the skills or a name' + wrong.map(([i, t]) => ' | ' + i + ': ' + t.slice(0, 80)).join(''))
  const open = texts.reduce((n, [, t]) => n + (t.match(/@@/g) || []).length / 2, 0)
  say(!open || OPEN, open ? open + ' open places (@@)' : 'no open place')
  const before = path.join(ROOT, 'explorations/compile-ladder/plan-46/before-the-launch.md')
  const owed = fs.existsSync(before) ? (fs.readFileSync(before, 'utf8').replace(/<!--[^]*?-->/, '').match(/@@/g) || []).length / 2 : 1
  say(!owed || OPEN, 'before-the-launch.md: ' + (owed ? owed + ' open places' : 'filled'))
  const files = [...new Set(texts.flatMap(([, t]) => t.match(/explorations\/[A-Za-z0-9_.\/-]*[A-Za-z0-9_\/-]/g) || []))]
  const gone = files.filter(f => !fs.existsSync(path.join(ROOT, f)))
  say(!gone.length || OPEN, files.length + ' paths under explorations/ that the texts name, ' + (gone.length ? 'not on disk: ' + gone.join(', ') : 'all on disk'))
}
const run = cp.spawnSync('node', [path.join(ROOT, 'explorations/coordinator/tools/workflow-scenarios.js'), copy], { encoding: 'utf8', maxBuffer: 1 << 28 })
say(run.status === 0, 'workflow-scenarios.js on the copy: ' + (run.stdout || run.stderr).trim().split('\n').slice(-1)[0] + (run.status ? '\n' + run.stdout.split('\n').filter(l => l.startsWith('BAD')).slice(0, 12).join('\n') : ''))
const same = spliced === orig
console.log(same ? "the script's block is this one" : "the script's block is another")
console.log('problems ' + bad)
if (bad) process.exit(1)
if (argv.includes('--write') && OPEN) { console.log('--open: nothing written'); process.exit(1) }
if (argv.includes('--write') && !same) { fs.writeFileSync(SRC, spliced); console.log('written into ' + path.relative(ROOT, SRC)) }
