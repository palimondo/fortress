// workflow-replay.js RUN_ID [SCRIPT]
//
// Says before a resume which finished agents of a batch run come back from the journal under a changed script, and which
// work again. The Workflow tool knows a finished agent by its message, its options and the calls before it, so a script may
// differ from the launch's where it changes none of these for an agent that is to be kept.
//
// It runs the script of the launch, as the run's own file holds it, and SCRIPT (default: the working copy of
// climb-batch-workflow.js) with the results of the run's journal, and starts no agent. For each call in its order: "kept"
// where both send the same message and options and all calls before it in its line are kept, else "live". A call that the
// journal has no result for ends the replay. It also holds the launch's messages against the first message in each agent's
// transcript, which shows that this replay renders what was really sent.
//
// Exit 0 if nothing that finished works again but the calls named with --live LABEL[,LABEL] and what follows them; else 1.
const fs = require('fs'), path = require('path'), os = require('os')
const argv = process.argv.slice(2), at = argv.indexOf('--live')
const wanted = at >= 0 ? argv.splice(at, 2)[1].split(',') : []
const [RUN, SCRIPT = path.resolve(__dirname, '../climb-batch-workflow.js')] = argv
const project = path.join(os.homedir(), '.claude/projects/-home-user-fortress')
const session = fs.readdirSync(project).find(d => fs.existsSync(path.join(project, d, 'workflows', RUN + '.json')))
if (!session) { console.log('no run ' + RUN + ' under ' + project) ; process.exit(2) }
const run = JSON.parse(fs.readFileSync(path.join(project, session, 'workflows', RUN + '.json'), 'utf8'))
const dir = path.join(project, session, 'subagents/workflows', RUN)
const lines = fs.readFileSync(path.join(dir, 'journal.jsonl'), 'utf8').trim().split('\n').map(l => JSON.parse(l))
const label = {}, result = {}, agentOf = {}
for (const l of lines) {
  if (l.type === 'started') { label[l.key] = l.label ; agentOf[l.label] = l.agentId }
  if (l.type === 'result') result[label[l.key]] = l.result
}
const END = '__no result in the journal__'
async function replay(src) {
  const calls = []
  const agent = async (prompt, opts) => {
    calls.push({ label: opts.label, prompt, opts: JSON.stringify(opts) })
    if (!(opts.label in result)) return new Promise(() => {})   // it would work now: nothing after it is known
    return JSON.parse(JSON.stringify(result[opts.label]))
  }
  const parallel = (fs) => Promise.all(fs.map(f => f().catch(() => null)))
  const pipeline = (items, ...stages) => Promise.all(items.map(async (item, i) => { let x = item ; for (const s of stages) { try { x = await s(x, item, i) } catch (e) { return null } } return x }))
  const body = src.replace(/^export const meta/m, 'const meta')
  const f = Object.getPrototypeOf(async function () {}).constructor('args', 'agent', 'parallel', 'pipeline', 'log', 'phase', 'budget', 'workflow', body)
  await Promise.race([f(run.args, agent, parallel, pipeline, () => {}, () => {}, { total: null, spent: () => 0, remaining: () => Infinity }, null).catch(e => calls.push({ label: 'ended', prompt: String(e), opts: '' })), new Promise(r => setTimeout(r, 3000))])
  return calls
}
const firstMessage = (id) => {
  const c = JSON.parse(fs.readFileSync(path.join(dir, 'agent-' + id + '.jsonl'), 'utf8').split('\n')[0]).message.content
  return (typeof c === 'string' ? c : c.map(b => b.text || '').join('')).replace(/^[\s\S]*?The computed task text follows:\n/, '').replace(/^ {2}/gm, '').trim()
}
const lineOf = (l) => { const m = /^(?:rung|skeptic|resume|judge|repair):([A-Z][A-Za-z0-9]*)/.exec(l) ; return m ? m[1] : 'main' }
;(async () => {
  const [was, now] = [await replay(run.script), await replay(fs.readFileSync(SCRIPT, 'utf8'))]
  const before = new Map(was.map(c => [c.label, c]))
  let faithful = 0, off = []
  for (const c of was) if (agentOf[c.label] && c.label in result) (firstMessage(agentOf[c.label]).startsWith(c.prompt.trim()) ? faithful++ : off.push(c.label))
  console.log('The launch\'s messages against the agents\' transcripts: ' + faithful + ' the same' + (off.length ? ', not: ' + off.join(', ') : ''))
  const broken = new Set(), live = []
  const order = (cs) => cs.filter(c => lineOf(c.label) === 'main').map(c => c.label)
  for (const c of now) {
    const l = lineOf(c.label), b = before.get(c.label)
    const same = b && b.prompt === c.prompt && b.opts === c.opts && (l !== 'main' || order(was).indexOf(c.label) === order(now).indexOf(c.label))
    const kept = same && c.label in result && !broken.has(l) && !(l === 'main' && [...broken].length)
    if (!kept) { broken.add(l) ; live.push(c.label) }
    console.log((kept ? 'kept  ' : 'live  ') + c.label + (kept ? '' : !(c.label in result) ? '   (never finished)' : !b ? '   (the launch had no such call)' : b.prompt !== c.prompt ? '   (its message differs)' : b.opts !== c.opts ? '   (its options differ)' : '   (a call before it is live)'))
  }
  const lost = Object.keys(result).filter(k => !now.some(c => c.label === k))
  if (lost.length) console.log('Finished, and not called up to there: ' + lost.join(', '))
  const bad = live.filter(l => l in result && !wanted.includes(l))
  console.log(bad.length ? 'Work again though they finished: ' + bad.join(', ') : 'Nothing else that finished works again.')
  process.exit(bad.length ? 1 : 0)
})()
