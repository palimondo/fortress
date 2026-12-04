// check-trial.js SCRIPT ARGS.json... (node check-trial.js trial.js test-1.json test-2.json test-3.json): parses trial.js as the Workflow harness does and runs it with stubbed agents
// on each arguments file; prints each run's agents, checks and a count.
const fs = require('fs')
const [target, ...argFiles] = process.argv.slice(2)
const orig = fs.readFileSync(target, 'utf8')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
let bad = 0
const say = (ok, line) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + line) }
let fn = null
try { fn = new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'phase', 'log', 'workflow', orig.replace(/^export const meta/m, 'const meta')) } catch (e) { say(false, 'the harness parse refused: ' + e.message) }
say(!!fn, 'the harness parse: accepted as an async function body, its export made const')
say(!/[^\x00-\x7f]/.test(orig), 'no non-ASCII character in the script')

async function run(args, over) {
  const calls = [], logs = []
  const agent = async (prompt, opts) => {
    calls.push({ label: opts.label, phase: opts.phase, model: opts.model, prompt: String(prompt) })
    const kind = opts.label.split(' ')[0]
    if (over && over[kind]) return over[kind](prompt)
    if (kind === 'setup') { const n = (String(prompt).match(/^\d+\. /gm) || []).length; return { ready: Array.from({ length: n }, (_, i) => '/wt' + i), failed: '', output: 'READY ...' } }
    if (kind === 'sort') return { counts: [{ home: 'F-1', changes: 1 }], orientation: ['F-1'], curator: [], summary: 's' }
    if (kind === 'admission') return { admitted: ['F-1'], summary: 's' }
    if (kind === 'fixes') return 'report'
    throw new Error('no stub for ' + opts.label)
  }
  const parallel = async (fns) => Promise.all(fns.map(f => f()))
  let result = null, error = null
  try { result = await fn(args, agent, async (i, f) => Promise.all(i.map(f)), parallel, () => {}, (m) => logs.push(m), async () => { throw new Error('no child workflow in the trial') }) } catch (e) { error = e }
  return { calls, logs, result, error }
}
const forbidden = /undefined|NaN|\[object Object\]/
;(async () => {
  if (!fn) { console.log(bad + ' problem(s)'); process.exit(1) }
  const expectWords = /asFloat|L93|L112|L116|R-1052|reflect|R-307|flag(ged)? the|expected\.md|compiled test of it|workaround/i
  for (const f of argFiles) {
    const args = JSON.parse(fs.readFileSync(f, 'utf8'))
    const r = await run(args)
    const stages = ['sort', 'admission', 'fixes'].filter(k => args[k])
    say(!r.error && r.result && !r.result.stopped, args.name + ': ran: ' + (r.error ? r.error.message : r.calls.map(c => c.label + ' (' + c.model + ')').join(', ')))
    say(r.calls.length === 1 + stages.length && r.calls[0].label === 'setup ' + args.name && r.calls[0].model === 'sonnet', args.name + ': one setup agent, then one agent per stage: ' + stages.join(', '))
    const setupLines = r.calls[0].prompt.split('\n').filter(l => /^\d+\. /.test(l))
    say(setupLines.length === stages.length && setupLines.every(l => /setup\.sh (sort|admission|fixes) \/home\/user\/fortress-trial-L02\/[a-z0-9-]+\/(sort|admission|fixes) trial-L02\//.test(l)), args.name + ': setup.sh per stage, each worktree under /home/user/fortress-trial-L02/:\n       ' + setupLines.join('\n       '))
    for (const c of r.calls.slice(1)) {
      const k = c.label.split(' ')[0]
      say(c.model === 'opus', args.name + ' ' + k + ': on Opus')
      const briefs = k === 'fixes' ? /tmp\/trial\/skill-writer-brief\.md/.test(c.prompt) && /skills\/task-2\.md/.test(c.prompt)   // setup.sh writes both from the branch's files
                                   : c.prompt.includes('/home/user/fortress-workflow-drafts/')
      say(briefs && !/\/home\/user\/fortress\/explorations/.test(c.prompt), args.name + ' ' + k + ': the briefs are the branch\'s' + (k === 'fixes' ? ' (the standing brief and task-2.md that setup.sh writes from them)' : '') + ', and no path of the main tree is named')
      say(/Commit nothing and push nothing/.test(c.prompt) && /\/home\/user\/fortress-trial-L02\//.test(c.prompt), args.name + ' ' + k + ': works in its trial worktree and commits nothing')
      say(!expectWords.test(c.prompt), args.name + ' ' + k + ': blind: its launch message names nothing that the test expects')
      say(!forbidden.test(c.prompt), args.name + ' ' + k + ': no undefined, NaN or object rendered')
    }
    const sortCall = r.calls.find(c => c.label.startsWith('sort'))
    if (sortCall) say(/First run, exactly: \/home\/user\/fortress-workflow-drafts\/explorations\/coordinator\/tools\/record-landing\/prepare\.sh /.test(sortCall.prompt), args.name + ' sort: prepare.sh from the branch, as record-landing.js launches it:\n       ' + sortCall.prompt.split('\n').filter(l => /^(Your batch|First run)/.test(l)).join('\n       '))
    say(!forbidden.test(JSON.stringify(r.result)), args.name + ': the result renders no undefined or NaN; it names ' + JSON.stringify(Object.keys(r.result || {})))
    const failed = await run(args, { setup: () => ({ ready: [], failed: 'setup.sh: exit 1', output: '' }) })
    say(failed.calls.length === 1 && /did not make every worktree/.test(failed.result.stopped), args.name + ': a failed setup stops before any stage')
  }
  {
    let threw = 0
    for (const a of [{ name: 'x' }, { name: 'X Y', sort: {} }, { name: 'x', out: '/home/user/fortress/tmp/x/', sort: { batch: '1', base: 'a', landing: 'b', at: 'c' } }, { name: 'x', admission: { batch: '1', at: 'c', facts: ['junk'] } }]) {
      const r = await run(a); if (r.error && !r.calls.length) threw++
    }
    say(threw === 4, 'bad arguments refused before any agent (no stage, a bad name, an out in the main tree, no facts): ' + threw + ' of 4')
  }
  console.log(bad + ' problem(s)')
  process.exit(bad ? 1 : 0)
})()
