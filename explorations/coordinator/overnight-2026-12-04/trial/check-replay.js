// check-replay.js SCRIPT ARGS.json (node check-replay.js replay-landing.js replay-37b.json): the trial's replay copy, parsed as the harness does and run with stubbed agents.
const fs = require('fs')
const [target, argFile] = process.argv.slice(2)
const orig = fs.readFileSync(target, 'utf8')
const AF = Object.getPrototypeOf(async function () {}).constructor
let bad = 0
const say = (ok, line) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + line) }
const fn = new AF('args', 'agent', 'pipeline', 'parallel', 'phase', 'log', 'workflow', orig.replace(/^export const meta/m, 'const meta'))
say(true, 'the harness parse: accepted')
const stub = { sort: { counts: [{ home: 'F-1', changes: 1 }], orientation: ['F-1'], curator: [], summary: 's' }, land: { landed: true, how: 'x', commits: [], pushed: [], facts: [], stopped: '', summary: 's' } }
const run = async (args) => {
  const calls = []
  const agent = async (p, o) => { calls.push({ label: o.label, prompt: String(p), model: o.model }); return stub[o.label] || 'text' }
  let result = null, error = null
  try { result = await fn(args, agent, null, async (fs) => Promise.all(fs.map(f => f())), () => {}, () => {}, async () => { throw new Error('no child') }) } catch (e) { error = e }
  return { calls, result, error }
}
;(async () => {
  const args = JSON.parse(fs.readFileSync(argFile, 'utf8'))
  const r = await run(args)
  const labels = r.calls.map(c => c.label).join(', ')
  say(!r.error && labels === 'sort, write, check, cold read, fix, judge', 'the replay of climb batch ' + args.batch + ': ' + (r.error ? r.error.message : labels))
  const p = r.calls[0].prompt
  say(p.includes('Read your brief and follow it: /home/user/fortress-workflow-drafts/explorations/coordinator/tools/record-landing/sort.md') &&
      p.includes('First run, exactly: /home/user/fortress-workflow-drafts/explorations/coordinator/tools/record-landing/prepare.sh 37b 39d771869 d56b64bcb fc9b75abb /home/user/fortress-trial-L02/landing-37b-replay trial-L02/landing-37b-replay'),
      'the sort: the branch\'s brief and prepare.sh, the trial\'s worktree and branch at at:\n       ' + p.split('\n').filter(l => /^(Read|Your batch|First)/.test(l)).join('\n       '))
  say(r.calls.every(c => !/\/home\/user\/fortress\/explorations\/coordinator\/tools\/record-(landing|clarity)\//.test(c.prompt)), 'no agent is given a brief or tool of the main tree')
  say(r.calls.filter(c => /^(write|fix)$/.test(c.label)).every(c => c.prompt.includes('/home/user/fortress-workflow-drafts/explorations/coordinator/tools/record-landing/drive.sh') && c.prompt.includes('/home/user/fortress-workflow-drafts/explorations/coordinator/tools/record-clarity/wait.py')), 'the drivers run the branch\'s drive.sh and wait.py')
  say(r.result && !r.result.land && r.result.worktree === '/home/user/fortress-trial-L02/landing-37b-replay' && /climb-batch-37b\/record-landing\/diff\.md$/.test(r.result.diff), 'it returns after the judge, with no land: ' + (r.result ? r.result.diff : ''))
  say(r.calls.find(c => c.label === 'judge').model === 'opus' && r.calls.find(c => c.label === 'write').model === 'sonnet', 'the tiers: the judge Opus, the drivers Sonnet')
  const r2 = await run({ batch: '37b', base: '39d771869', landing: 'd56b64bcb' })
  say(!!r2.error && r2.calls.length === 0, 'without at: refused before any agent (' + (r2.error && r2.error.message) + ')')
  const r3 = await run({ batch: '37b', base: '39d771869', landing: 'd56b64bcb', late: true })
  say(!!r3.error && r3.calls.length === 0, 'late: refused before any agent')
  console.log(bad + ' problem(s)')
})()
