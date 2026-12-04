export const meta = {
  name: 'overnight-fanout-1204',
  description: 'One agent per chunk of a list, all on one brief: each reads the brief named in the arguments, does its chunk, writes one output file and ends with a line DONE; nothing is applied, committed or pushed by the script',
  phases: [
    { title: 'Chunks', detail: 'one agent per chunk, the brief named in args.brief, the tier named in args.model' },
  ],
}

// args: { name: 'scen', brief: '/abs/brief.md', out: '/abs/folder/', model: 'sonnet' | 'opus' | 'fable',
//         effort: 'high' (optional), ext: 'md' (the output file's extension, default md),
//         chunks: [{ name: 'runtime', items: ['F-9', 'F-11'] }] }
// The night of 2026-12-04 (PLAN.md beside this script) launches it for the scenario authors and the Fable
// judgements. It is the fan-out of the night of 2026-12-02 (overnight-2026-12-02/fanout.js) with one change:
// model 'fable' runs Fable 5.1 by its identifier. Each agent writes only its output file, out + chunk name +
// '.' + ext. A chunk whose output file already ends with a line DONE is not run again only if the agent says
// so: the brief tells it to check first, so a resume of the run costs one short turn per finished chunk.
// A run gives data, never rules: the rules are the brief's.
const FABLE_MODEL = 'claude-fable-5-1'   // Claude Fable 5.1, by the curator's rule of 2026-11-30, until a newer Fable is released; then 'fable' again
if (!args || !args.name || !args.brief || !args.out || !Array.isArray(args.chunks) || !args.chunks.length) {
  throw new Error('args: { name, brief, out, model, effort, ext, chunks: [{ name, items }] }')
}
const NAME = String(args.name)
const OUT = String(args.out).endsWith('/') ? String(args.out) : String(args.out) + '/'
const MODEL = args.model === 'opus' ? 'opus' : args.model === 'fable' ? FABLE_MODEL : 'sonnet'
const EXT = args.ext ? String(args.ext) : 'md'
const seen = new Set()
for (const c of args.chunks) {
  if (!c.name || !Array.isArray(c.items) || !c.items.length) throw new Error('each chunk needs a name and a list of items')
  if (seen.has(c.name)) throw new Error('two chunks are named ' + c.name)
  seen.add(c.name)
}
const cut = (s, n) => (s ? String(s).slice(0, n) : null)
const opts = (c) => {
  const o = { label: NAME + ' ' + c.name, phase: 'Chunks', model: MODEL }
  if (args.effort) o.effort = String(args.effort)
  return o
}
const prompt = (c) => [
  'Read your brief and follow it: ' + args.brief,
  '',
  'Your run: ' + NAME + '.',
  'Your chunk: ' + c.name + '.',
  'Its items: ' + c.items.map(String).join(', ') + '.',
  'Your output file: ' + OUT + c.name + '.' + EXT,
  'If that file already exists and its last line is DONE, end at once with the final message that your brief names, from the file.',
].join('\n')
const res = await pipeline(args.chunks, async (c) => {
  const r = await agent(prompt(c), opts(c))
  return { chunk: c.name, result: cut(r, 600) }
})
const ok = res.filter(x => x && x.result && /(^|\n)DONE/.test(x.result))
const failed = res.filter(x => !x || !x.result || !/(^|\n)DONE/.test(x.result)).map(x => (x ? x.chunk : '?'))
log(NAME + ': ' + ok.length + ' chunks done, ' + failed.length + ' not')
return { run: NAME, out: OUT, done: ok.length, failed, results: res.map(x => (x ? x.chunk + ': ' + cut(x.result, 400) : '?')) }
