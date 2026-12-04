// check-landing.js SCRIPT (node check-landing.js ../../tools/record-landing/record-landing.js): parses a record-landing.js as the Workflow harness does (its text the body of an async
// function, "export const meta" made "const meta", with args, agent, pipeline, parallel, phase, log and workflow
// as parameters) and runs it with stubbed agents in each scenario below; prints ok/BAD lines and a count.
const fs = require('fs')
const target = process.argv[2]
const orig = fs.readFileSync(target, 'utf8')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
let bad = 0
const say = (ok, line) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + line) }
let fn = null
try { fn = new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'phase', 'log', 'workflow', orig.replace(/^export const meta/m, 'const meta')) } catch (e) { say(false, 'the harness parse refused: ' + e.message) }
say(!!fn, 'the harness parse: accepted as an async function body, its export made const')
say(!/[^\x00-\x7f]/.test(orig), 'no non-ASCII character')

const LAND_OK = { landed: true, how: 'fast-forward', mainBefore: 'aaa111222', commits: ['c1c1c1c1c Record after climb batch 37b\'s landing', 'c2c2c2c2c PLAN and review queue'], pushed: ['main', 'claude/worker-brief-fable-vnnuv8', 'blinded-fable'], cleanedUp: [], facts: ['F-129', 'P-174', 'R-307', 'junk'], stopped: '', summary: 's' }
const base = {
  sort: () => ({ counts: [{ home: 'F-129', changes: 2 }], orientation: ['F-129'], curator: [], summary: 'sorted' }),
  write: () => 'write driver: the last lines', fix: () => 'fix driver: the last lines',
  check: () => 'check report', 'cold read': () => 'cold read report', judge: () => 'judged: 12 applied, 1 held; commits j1, j2; diff.md',
  land: () => LAND_OK,
  landed: () => Object.assign({}, LAND_OK, { how: 'landed before', pushed: ['main'] }),
  'skill writer': () => ({ nothing: false, exit: '0', base: 'bbb000111', commits: ['s1s1s1s1s fortress-repo: after climb batch 37b\'s landing'], parts: ['.claude/skills/fortress-repo/references/revival-changes.md'], tail: 't' }),
  'skill cold read': () => 'count: 3 flags',
  'skill fixes': () => ({ nothing: false, exit: '0', base: 'bbb000111', commits: ['s1s1s1s1s fortress-repo: after', 's2s2s2s2s fortress-repo: the cold read of climb batch 37b\'s landing'], parts: ['.claude/skills/fortress-repo/references/revival-changes.md'], tail: 't' }),
  page: () => ({ published: true, url: 'https://claude.ai/artifact/page', version: 'v7', source: '/x/page.html', items: 9, newItems: 2, why: '', summary: 's' }),
  push: () => ({ committed: 'f1f1f1f1f Climb batch 37b\'s skill update after its landing', commits: ['s1s1s1s1s a', 's2s2s2s2s b', 'f1f1f1f1f c'], pushed: ['main', 'x', 'y'], stopped: '', summary: 's' }),
  'revival page': () => ({ exit: '0', message: '', url: 'https://claude.ai/artifact/revival', committed: 'r1r1r1r1r Revival page: where it stands', paths: ['a'], pushed: ['main'], stopped: '' }),
  'revival publish': () => ({ published: true, url: 'https://claude.ai/artifact/revival', version: 'v12', why: '' }),
}
async function run(args, over, wf) {
  const calls = [], logs = [], phases = [], flows = []
  const stubs = Object.assign({}, base, over || {})
  const agent = async (prompt, opts) => {
    calls.push({ label: opts.label, phase: opts.phase, model: opts.model, prompt: String(prompt) })
    const f = stubs[opts.label]
    if (!f) throw new Error('no stub for ' + opts.label)
    return f(prompt, opts)
  }
  const parallel = async (fns) => Promise.all(fns.map(f => f()))
  const pipeline = async (items, f) => Promise.all(items.map(f))
  const workflow = async (spec, a) => { flows.push({ spec, args: a }); if (wf) return wf(spec, a); return { mode: a.mode, judge: 'installed 2 sections' } }
  let result = null, error = null
  try { result = await fn(args, agent, pipeline, parallel, (t) => phases.push(t), (m) => logs.push(m), workflow) } catch (e) { error = e }
  return { calls, logs, phases, flows, result, error }
}
const labels = (r) => r.calls.map(c => c.label).join(', ')
const clean = (r) => {
  const texts = r.calls.map(c => c.prompt).concat(r.logs, [JSON.stringify(r.result || {})])
  return !texts.some(t => /undefined|NaN|\[object Object\]/.test(t))
}
const ARGS = { batch: '37b', base: '39d771869', landing: 'd56b64bcb' }
const FULL = 'sort, write, check, cold read, fix, judge, land, skill writer, skill cold read, skill fixes, page, push, revival page, revival publish'
const LATE = 'landed, skill writer, skill cold read, skill fixes, page, push, revival page, revival publish'

;(async () => {
  if (!fn) { console.log(bad + ' problem(s)'); process.exit(1) }
  {
    const r = await run(ARGS)
    say(!r.error && labels(r) === FULL, 'one landing: every stage in one run, in order: ' + (r.error ? r.error.message : labels(r)))
    say(r.flows.length === 1 && /orientation\/orientation\.js$/.test(r.flows[0].spec.scriptPath) && JSON.stringify(r.flows[0].args.facts) === '["F-129","P-174"]' && r.flows[0].args.mode === 'update' && r.flows[0].args.stream === 'orientation-b37b',
      'one landing: the orientation update runs as a child workflow, after the land, on the landed facts list: ' + JSON.stringify(r.flows.map(f => f.args)))
    say(r.result && r.result.land && r.result.orientation && !r.result.next && !r.result.stopped && !r.result.late, 'one landing: the result holds land and orientation, no next, no stop')
    say(r.result && /the page: https:\/\/claude\.ai\/artifact\/page/.test(r.result.line) && /The revival page: r1r1r1r1r/.test(r.result.line) && /published at/.test(r.result.line), 'one landing: the line names the skill commits, the page and the revival page: ' + (r.result ? r.result.line : ''))
    const iL = r.calls.findIndex(c => c.label === 'land'), iS = r.calls.findIndex(c => c.label === 'skill writer')
    say(iL >= 0 && iS > iL, 'one landing: the skill update starts after the land, in the same run')
    say(clean(r), 'one landing: no undefined, NaN or object rendered in a prompt, a log line or the result')
    const rv = r.calls.find(c => c.label === 'revival page')
    say(rv && /aaa111222\.\.main/.test(rv.prompt), 'one landing: the revival page\'s take-over reads from the commit before the landing')
    say(r.calls.find(c => c.label === 'sort').prompt.includes('prepare.sh 37b 39d771869 d56b64bcb main /home/user/fortress-landing-37b record/landing-37b'), 'one landing: the sort runs prepare.sh on main\'s head in the worktree of the landing')
  }
  {
    const r = await run(Object.assign({ at: 'fc9b75abb' }, ARGS))
    say(!r.error && labels(r) === 'sort, write, check, cold read, fix, judge', 'one replay: Sort to Judge, then it returns: ' + (r.error ? r.error.message : labels(r)))
    say(r.flows.length === 0 && r.result && !r.result.land && /fortress-landing-37b-replay$/.test(r.result.worktree) && r.result.branch === 'record/landing-37b-replay', 'one replay: no land, no update, its own worktree and branch')
    say(r.calls[0].prompt.includes('prepare.sh 37b 39d771869 d56b64bcb fc9b75abb /home/user/fortress-landing-37b-replay record/landing-37b-replay'), 'one replay: the worktree made at at')
    say(clean(r), 'one replay: no undefined, NaN or object rendered')
  }
  {
    const r = await run(Object.assign({ late: true }, ARGS))
    say(!r.error && labels(r) === LATE, 'the late stages alone: what landed read from main, then the orientation update and the stages after it: ' + (r.error ? r.error.message : labels(r)))
    const p = r.calls[0] ? r.calls[0].prompt : ''
    say(/--grep="By the climb batch 37b landing workflow \("/.test(p) && p.includes('/home/user/fortress/explorations/compile-ladder/climb-batch-37b/record-landing/diff.md') && r.calls[0].phase === 'Land' && r.calls[0].model === 'sonnet',
      'the late stages alone: a Sonnet agent finds the landed commits by their message and the facts list in the landed diff.md')
    say(r.flows.length === 1 && JSON.stringify(r.flows[0].args.facts) === '["F-129","P-174"]', 'the late stages alone: the orientation update on the landed facts list')
    say(r.result && r.result.late && r.result.land && r.result.land.how === 'landed before' && !r.result.stopped && /The revival page/.test(r.result.line), 'the late stages alone: the result opens with late and land and ends with the line')
    say(!r.calls.some(c => /^(sort|write|check|cold read|fix|judge|land)$/.test(c.label)), 'the late stages alone: no Sort to Land')
    say(clean(r), 'the late stages alone: no undefined, NaN or object rendered')
  }
  {
    const r = await run(ARGS, { land: () => Object.assign({}, LAND_OK, { pushed: ['main'], stopped: 'git push origin main:blinded-fable was refused' }) })
    say(!r.error && labels(r) === 'sort, write, check, cold read, fix, judge, land' && r.flows.length === 0 && /late: true/.test(r.result.stopped), 'a landing not all pushed: no update, and the stop names the late run: ' + (r.result ? r.result.stopped : r.error))
  }
  {
    const r = await run(ARGS, {}, () => { throw new Error('the child could not start') })
    say(!r.error && labels(r) === 'sort, write, check, cold read, fix, judge, land' && /failed to start/.test(r.result.stopped) && /late: true/.test(r.result.stopped), 'an update that fails to start: the run stops, landed and pushed, and names the late run')
  }
  {
    const r = await run(ARGS, { land: () => Object.assign({}, LAND_OK, { landed: false, how: 'none', commits: [], pushed: [], facts: [], stopped: 'mech-final.md: a check fails' }) })
    say(!r.error && labels(r) === 'sort, write, check, cold read, fix, judge, land' && /^nothing landed/.test(r.result.stopped), 'nothing landed: the run stops at the land')
  }
  {
    const r = await run(Object.assign({ late: true }, ARGS), { landed: () => ({ landed: false, how: 'none', commits: [], pushed: [], facts: [], stopped: 'no commit found', summary: 's' }) })
    say(!r.error && labels(r) === 'landed' && /^no landed record of climb batch 37b/.test(r.result.stopped), 'the late stages alone with nothing landed: nothing runs')
  }
  {
    const r = await run(Object.assign({ late: true }, ARGS), { landed: () => Object.assign({}, LAND_OK, { how: 'landed before', pushed: [], stopped: 'the record is not pushed' }) })
    say(!r.error && labels(r) === 'landed' && /not all pushed/.test(r.result.stopped), 'the late stages alone on an unpushed record: nothing runs')
  }
  {
    const r = await run(Object.assign({ late: true }, ARGS), { landed: () => Object.assign({}, LAND_OK, { how: 'landed before', pushed: ['main'], facts: [] }) })
    say(!r.error && r.flows.length === 0 && r.result.orientation && r.result.orientation.skipped && labels(r) === LATE, 'the late stages alone with no facts: the update skipped, the skill update still runs')
  }
  {
    const r = await run(Object.assign({ after: { land: LAND_OK } }, ARGS))
    say(!!r.error && /args\.after is gone/.test(r.error.message) && r.calls.length === 0, 'the old second run\'s args.after: refused before any agent')
    const r2 = await run(Object.assign({ late: true, at: 'fc9b75abb' }, ARGS))
    say(!!r2.error && r2.calls.length === 0, 'late with at: refused before any agent')
  }
  console.log(bad + ' problem(s)')
  process.exit(bad ? 1 : 0)
})()
