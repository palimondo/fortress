// Checks the MANIFEST block that gen43.py wrote for one run of climb batch 43 in a scratch copy of the workflow script,
// and with --write splices it into explorations/coordinator/climb-batch-workflow.js. Shorter than
// plan-42/manifest/check42.js: gen43.py asserts the record's form, lists43.py the keys, and this file what only the
// spliced script shows: every line outside the block unchanged, the script parsed as the harness parses it, the script's
// own load checks passed, the rungs, slugs and scatter order, each rung's fields, the text rules of the briefs that
// tools/workflow-scenarios.js holds, the batch's folder new, and the record, the lists and each path that a section
// names on disk.
//   node check43.js [--run N] [--write]
const fs = require('fs'), cp = require('child_process'), path = require('path')
const ROOT = process.env.FORTRESS_HOME || path.resolve(__dirname, '../../../..')
const OUT = process.env.OUT43 || path.join(ROOT, 'tmp')
const SRC = path.join(ROOT, 'explorations/coordinator/climb-batch-workflow.js')
const argv = process.argv.slice(2)
const RUN = argv.includes('--run') ? argv[argv.indexOf('--run') + 1] : '1'
const BATCH = { 1: '43', 2: '43b' }[RUN]
const block = fs.readFileSync(path.join(OUT, 'manifest' + BATCH + '.js'), 'utf8')
const orig = fs.readFileSync(SRC, 'utf8')
let bad = 0
const say = (ok, text) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + text) }
const bounds = (ls) => {
  const m = ls.findIndex(l => l.startsWith('// MANIFEST - the coordinator replaces')), e = ls.findIndex(l => l.startsWith('// =========================== END MANIFEST'))
  if (m < 1 || !/^\/\/ =+$/.test(ls[m - 1]) || e < m) throw new Error('the MANIFEST lines are not found')
  return [m - 1, e]
}
const ols = orig.split('\n'), [os, oe] = bounds(ols)
const spliced = ols.slice(0, os).join('\n') + '\n' + block + ols.slice(oe).join('\n')
const zls = spliced.split('\n'), [zs, ze] = bounds(zls)
say(JSON.stringify([zls.slice(0, zs), zls.slice(ze)]) === JSON.stringify([ols.slice(0, os), ols.slice(oe)]), 'every line outside the block is unchanged')
const copy = path.join(OUT, 'wf-spliced-' + BATCH + '.js')
fs.writeFileSync(copy, spliced)
say(cp.spawnSync('node', ['--check', copy]).status === 0, 'node --check of the spliced script')
try { new (Object.getPrototypeOf(async function () {}).constructor)('args', 'agent', 'pipeline', 'parallel', 'log', 'phase', 'budget', 'workflow', spliced.replace(/^export const meta/m, 'const meta')); say(true, "the harness's parse") } catch (e) { say(false, "the harness's parse: " + e.message) }
const from = (p) => zls.findIndex(l => l.startsWith(p))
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
  say(r.RUNGS.every(x => x.phase && x.expectedMinutes > 0 && x.pointsToReport.length && x.briefing.length && x.checks.length && !x.writesState && !x.testIsStage && !x.gateJoins.length && !x.expectedMoves.length), "each rung's fields")
  const texts = [['the intro', r.BATCH_INTRO]].concat(r.RUNGS.flatMap(x => [x.section, x.blurb, x.title].concat(x.pointsToReport, x.reasons).map(t => [x.id, t])))
  const wrong = texts.filter(([, t]) => /[^\x00-\x7f]|\x60|@@|\.claude\/skills\/|revival-changes\.md|Pavol/.test(t))
  say(!wrong.length, 'no text holds a character outside ASCII, a backtick, an open place, a path of the skills or a name' + wrong.map(([i, t]) => ' | ' + i + ': ' + t.slice(0, 80)).join(''))
  const files = [...new Set(r.RUNGS.flatMap(x => x.section.match(/explorations\/[A-Za-z0-9_.\/-]*[A-Za-z0-9_\/-]/g) || []))]
  const gone = files.filter(f => !fs.existsSync(path.join(ROOT, f)))
  say(!gone.length, files.length + ' paths under explorations/ that the sections name are on disk' + (gone.length ? '; not: ' + gone.join(', ') : ''))
}
const same = ols.slice(os, oe).join('\n') + '\n' === block
console.log(same ? "the script's block is this one" : "the script's block is another")
console.log('problems ' + bad)
if (bad) process.exit(1)
if (argv.includes('--write') && !same) { fs.writeFileSync(SRC, spliced); console.log('written into ' + path.relative(ROOT, SRC)) }
