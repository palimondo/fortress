// make-templates.js SCRIPT OUT_DIR: run once on 2026-12-23, on the batch script of f39d660f13.
// Turns the text-making functions of the batch script into files, word for word: each function is run with names in
// place of the values, once for each of its cases, and the cases are merged line by line.
const fs = require('fs')
const SRC = process.argv[2], OUT = process.argv[3]
const src = fs.readFileSync(SRC, 'utf8')
const cut = (s, a, b) => { const i = s.indexOf(a), j = s.indexOf(b, i); if (i < 0 || j < 0) throw new Error('not found: ' + a + ' .. ' + b); return [s.slice(0, i), s.slice(i, j), s.slice(j)] }
let [pre, , rest] = cut(src, "const BATCH = '", '// =========================== END MANIFEST')
let defs = pre + "const BATCH = '{{BATCH}}'\nconst BATCH_RECORD = '{{BATCH_RECORD}}'\nconst RUNGS = [{ id: '{{RUNG}}', slug: '{{SLUG}}', path: '/WORKTREE', branch: 'wip/{{SLUG}}', section: '{{SECTION}}', blurb: '{{BLURB}}', title: '{{TITLE}}', pointsToReport: ['{{POINTS}}'], briefing: ['k'], reasons: ['r'], checks: ['k'], phase: '1' }]\nconst BATCH_INTRO = '{{BATCH_INTRO}}'\n" + rest
defs = defs.slice(0, defs.indexOf('// The run.\n')).replace(/^export const meta/m, 'const meta')
const swap = (a, b) => { if (defs.indexOf(a) < 0) throw new Error('no ' + a); defs = defs.replace(a, () => b) }
swap("const lookupCommand = (keys) =>", "const lookupCommand = (keys) => ['{{LOOKUP}}']; const lookupCommandOld = (keys) =>")
swap("RUNGS.length + ' rungs, each in its own worktree on its own branch, at most ' + Math.min(LANES, RUNGS.length) + '", "'{{RUNG_COUNT}} rungs, each in its own worktree on its own branch, at most {{AGENTS}}")
swap("RUNGS.map(r => '- ' + r.id + ', slug ' + r.slug + ', worktree ' + r.path + ', branch ' + r.branch + ': ' + r.blurb).join('\\n')", "'{{RUNG_TABLE}}'")
swap("...(rung.pointsToReport || []).map(p => '- ' + p),", "'{{POINTS}}',")
swap("...(rung.pointsToReport || []).map(p => '- ' + p),", "'{{POINTS}}',")
swap("const landsAfterText = (approved) =>", "const landsAfterText = (approved) => '{{LANDS_AFTER}}'; const landsAfterOld = (approved) =>")
swap("const suiteCommand = (expectedMoves, log) =>", "const suiteCommand = (expectedMoves, log) => '{{SUITE_COMMAND}}'; const suiteCommandOld = (expectedMoves, log) =>")
swap("const declaredText = (expectedMoves) =>", "const declaredText = (expectedMoves) => '{{DECLARED}}'; const declaredTextOld = (expectedMoves) =>")
swap("const checkerDeclared = (ec) =>", "const checkerDeclared = (ec) => '{{CHECKER_DECLARED}}'; const checkerDeclaredOld = (ec) =>")
swap("(climb batches 25 and 26 amended their commit for it).',\n...besideStep(beside),\n...aloneStep(again, taken),\n...closesOwedStep(closesOwedOf(repairs)),", "(climb batches 25 and 26 amended their commit for it).{{STEPS_MORE}}',")
swap("...sliceStep(RUNGS, 'the main tree (' + MAIN + ')', 'First, for the rungs the ruling\\'s instructions name and no other (by letter, slug or a path a rung\\'s commit changed),'),", "'{{LOOKUP}}',")
swap("' + (items.length ? items.length + ' of them' : 'none') + '", "{{ITEM_COUNT}}")
swap("const batchFrom = (gather) =>", "const batchFrom = (gather) => '{{FROM}}'; const batchFromOld = (gather) =>")
swap("heldBy.map(h => '- ' + h).join('\\n')", "'{{HELD_BY}}'")
swap("keptPdfs.map((t, i) => '(' + (i + 1) + ') ' + t).join('; ')", "'{{KEPT_PDFS}}'")
swap("RUNGS.map(r => r.path).join(', ')", "'{{WORKTREES}}'")
swap("  return MAIN_TREE_ROLE + [\n'# Your role: commit',\n'',\ntree +", "  return MAIN_TREE_ROLE + [\n'# Your role: commit',\n'',\n'{{TREE}}' +")
// The checker's declared totals and crash, inline in the gate's step 8.
swap(" \"' + ((expectedChecker && expectedChecker.counts && expectedChecker.counts.length) ? expectedChecker.counts.join(', ') : 'none') + '\"' + ((expectedChecker && expectedChecker.crashes && expectedChecker.crashes.length) ? ' \"' + expectedChecker.crashes[0].replace(/^[^:]*: /, '') + '\"' : '') + '", "{{CHECKER_DECLARED}}")
swap("const started = LOG_DIR + '/started-' + String(label || 'gate').replace(/[^A-Za-z0-9-]+/g, '-')", "const started = LOG_DIR + '/started-{{GATE_NAME}}'")
defs = defs.replace(/\bexpectedChecker\)/g, 'null)')
const names = ['head', 'rungRole', 'skepticRole', 'judgeRole', 'repairPrompt', 'gatherRole', 'reviewRole', 'gateRole', 'mergedRepairRole', 'commitRole', 'STAGES']
let jsonNames = null
const J = { stringify: (v, a, b) => { if (jsonNames) { if (!jsonNames.length) throw new Error('a JSON text without a name'); return '{{' + jsonNames.shift() + '}}' } return JSON.stringify(v, a, b) }, parse: JSON.parse }
const F = new Function('args', 'log', 'JSON', defs + '\nreturn {' + names.join(', ') + '}')({ base: '{{BASE}}', baseBuild: '/BASE_BUILD' }, () => {}, J)
const R = { id: '{{RUNG}}', slug: '{{SLUG}}', path: '/WORKTREE', branch: 'wip/{{SLUG}}', section: '{{SECTION}}', pointsToReport: [], briefing: ['k'], checks: ['k'] }
const text = (f, names) => { jsonNames = names; const t = f(); if (jsonNames.length) throw new Error('unused names ' + jsonNames); jsonNames = null; return t.replace(/\.\.RUNG\.\./g, '{{RUNG}}').replace(/\/BASE_BUILD/g, '{{BASE_BUILD}}').replace(/\/WORKTREE/g, '{{WORKTREE}}') }

// Lines common to every case stand once; the rest under the cases that have them.
function merge(variants) {
  const vs = variants.map(([name, t]) => ({ name, lines: t.split('\n') }))
  const lcs = (a, b) => { const n = a.length, m = b.length, T = Array.from({ length: n + 1 }, () => new Int32Array(m + 1)); for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) T[i][j] = a[i] === b[j] ? T[i + 1][j + 1] + 1 : Math.max(T[i + 1][j], T[i][j + 1]); const r = []; for (let i = 0, j = 0; i < n && j < m;) if (a[i] === b[j]) { r.push(a[i]); i++; j++ } else if (T[i + 1][j] >= T[i][j + 1]) i++; else j++; return r }
  let common = vs[0].lines; for (const v of vs.slice(1)) common = lcs(common, v.lines)
  const at = vs.map(() => 0), out = []
  const segment = (upto) => {
    const segs = vs.map((v, k) => { let j = at[k]; if (upto === null) j = v.lines.length; else while (v.lines[j] !== upto) j++; const s = v.lines.slice(at[k], j); at[k] = j; return s })
    const done = new Set()
    segs.forEach((s, k) => { if (!s.length || done.has(k)) return; const same = segs.map((t, i) => t.join('\n') === s.join('\n') && t.length === s.length ? i : -1).filter(i => i >= 0); same.forEach(i => done.add(i)); out.push('<!-- when ' + same.map(i => vs[i].name).join(', ') + ' -->', ...s, '<!-- end -->') })
  }
  for (const c of common) { segment(c); out.push(c); at.forEach((_, k) => at[k]++) }
  segment(null)
  return out.join('\n')
}
const files = {}
const only = (m, kase) => { const out = []; let on = true; for (const l of m.split('\n')) { const w = /^<!-- when (.*) -->$/.exec(l); if (w) on = w[1].split(', ').includes(kase); else if (l === '<!-- end -->') on = true; else if (on) out.push(l) } return out.join('\n') }
files['every-role.md'] = [['all', text(() => F.head('{{ROLE}}'), [])]]
files['rung-worker.md'] = [].concat(...['first', 'resume', 'repair'].map(m => [false, true].map(s => [m + (s ? '-stage' : ''), text(() => F.rungRole(Object.assign({}, R, { testIsStage: s }), m), [])])))
files['repair-round.md'] = [['stop', null], ['contested', {}], ['refusal', {}]].map(([k, v]) => [k, text(() => F.repairPrompt(R, v, {}, k), ['DECISION'])])
files['skeptic.md'] = [].concat(...[false, true].map(s => [false, true].map(w => [(s ? 'stage' : 'plain') + (w ? '-state' : ''), text(() => F.skepticRole(Object.assign({}, R, { testIsStage: s, writesState: w }), {}), ['WORKER_RESULT'])])))
files['judge.md'] = [
  ['contested', text(() => F.judgeRole('contested', R, {}, {}, null), ['CONTESTED', 'WORKER_DECISIONS'])],
  ['refusal', text(() => F.judgeRole('refusal', R, {}, {}, null), ['REFUSAL'])],
  ['stop', text(() => F.judgeRole('stop', R, {}, null, null), ['STOP'])],
  ['review', text(() => F.judgeRole('review', null, null, null, {}), ['ESCALATED'])],
  ['gate', text(() => F.judgeRole('gate', null, null, null, {}), ['ESCALATED'])]]
files['gather.md'] = [['all-land', text(() => F.gatherRole([], [], []), ['APPROVED', 'ITEMS'])], ['some-not', text(() => F.gatherRole([], [{}], []), ['NOT_LANDED', 'APPROVED', 'ITEMS'])]]
files['reviewer.md'] = [['all', text(() => F.reviewRole({}, 'review', [], []), ['GATHER_RESULT', 'CHECKING', 'ITEMS'])]]
const T = (stage) => ({ kind: '{{TAKEN_FROM}}', stage, head: '{{TAKEN_HEAD}}' })
files['gate.md'] = [].concat(...[['', []], ['count', [T('checker-count')]], ['distance', [T('distance')]], ['both', [T('checker-count'), T('distance')]]].map(([n, t]) => [['', ''], ['spec', '{{SPEC_DATA}}']].map(([sn, sd]) => ['take-' + (n || 'none') + (sn ? '-' + sn : ''), text(() => F.gateRole([], null, sd, t, 'x'), []).replace(/^(9\. .*Last, one line, tab-separated: "# stages-taken", ).*?(, and git rev-parse --short HEAD\.)$/m, '$1{{TAKEN}}$2')])))
files['repair.md'] = [].concat(...['review', 'gate'].map(k => [].concat(...[false, true].map(cur => [].concat(...[false, true].map(red => [false, true].map(h => [k + (cur ? '-items' : '') + (red ? '-red' : '') + (h ? '-holds' : ''),
  text(() => F.mergedRepairRole({ forCurator: cur ? ['x'] : [] }, k, red ? ['x'] : [], h ? [{ s: {} }] : []), ['DECISION'].concat(cur ? ['JUDGE_ITEMS'] : [], (red || k === 'gate') ? ['FAILING'] : [], h ? ['HOLDING'] : []))])))))))
files['landing.md'] = [false, true].map(held => [held ? 'held' : 'push', text(() => F.commitRole({}, {}, held ? ['x'] : [], [], null, {}, null), ['GATHER_RESULT', 'GATE_RESULT'])])
fs.mkdirSync(OUT, { recursive: true })
for (const [f, vs] of Object.entries(files)) { const m = merge(vs); for (const [k, t] of vs) if (only(m, k) !== t) throw new Error(f + ', case ' + k + ': the merged file does not give its text back'); fs.writeFileSync(OUT + '/' + f, m); console.log(f + '\t' + vs.length + ' cases\t' + m.length + ' characters\t' + [...new Set(m.match(/\{\{[A-Z_]+\}\}/g) || [])].join(' ')) }
