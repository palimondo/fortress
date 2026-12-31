export const meta = {
  name: 'episodes',
  description: 'Write each episode of work on our own process down as a piece of memory in YAML: one worker writes it from the talk, the reports and what the workers did, a reader who has nothing else says what it tells, a second worker checks it at the sources and mends it, and after a second cold read the last points are settled',
  phases: [
    { title: 'Write' },
    { title: 'ColdRead', detail: 'a reader with only the file and the worker skill', model: 'sonnet' },
    { title: 'Check' },
    { title: 'Reread', detail: 'a second cold read, of the mended file', model: 'sonnet' },
    { title: 'Settle', detail: 'what the second cold read found, once' },
  ],
}
// What the workers are asked to do stands in write.md, check.md and settle.md beside this file, and the cold read's brief in the clarity workflow, not here.
// args.ids: ids of rounds.json, each from the writing on; or { id, files: ['11-24-held-list'] } for episodes that stand already, from the cold read on.
const HERE = '/home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/'
const COLD = '/home/user/fortress/explorations/coordinator/tools/record-clarity/coldread.md'
const scratch = (id) => '/tmp/claude-0/s/942566632896/scratchpad/accounts/' + id + '/'
const brief = (file, x) => 'Your brief is ' + HERE + file + '. Read it first, whole.\n\nYour stretch is the entry "' + x.id + '" of ' + HERE + 'rounds.json.\nYour scratch folder: ' + scratch(x.id)
const names = (x) => x.files.map(f => f.replace(/^.*\//, '').replace(/\.yaml$/, ''))
const list = (what) => ({ type: 'array', items: { type: 'string' }, description: what })
const later = list('what came up about the days after an episode, each with the episode, the day and the IDs, for later.yaml')
const WRITTEN = { type: 'object', additionalProperties: false, required: ['files', 'doubts', 'later'], properties: { later, files: list('the files written, by name'), doubts: list('what the sources do not settle, or where the matter reaches beyond the stretch') } }
const CHECKED = { type: 'object', additionalProperties: false, required: ['files', 'understood', 'changed', 'weak', 'later', 'commit'], properties: { later, understood: list('for each point on which the cold reader stumbled or took it otherwise: what was wrong in the sentence, and what became of it'), files: list('the files as committed, by name'), changed: list('what else was wrong or missing, in a line each'), weak: list('what is still weak in them'), commit: { type: 'string' } } }
const SETTLED = { type: 'object', additionalProperties: false, required: ['learned', 'mended', 'left', 'commit'], properties: { learned: list('for each file, what the cold reader would do or avoid next time because of it'), mended: list('each place, before and after'), left: list('each place left as it is, with the reason'), commit: { type: 'string' } } }
const cold = (x, n) => agent('Read your brief and follow it: ' + COLD + '\n\nWhat to read, episodes: what this command prints, and not the files themselves: python3 ' + HERE + 'episode.py --text ' + names(x).join(' ') + '\nYour report: ' + scratch(x.id) + 'cold-read-' + n + '.md (make the folder if it is not there)', { label: (n === 1 ? 'cold read ' : 'reread ') + x.id, phase: n === 1 ? 'ColdRead' : 'Reread', model: 'sonnet', effort: 'high' })
const results = await pipeline(args.ids,
  (a) => typeof a !== 'string' ? a : agent(brief('write.md', { id: a }), { label: 'write ' + a, phase: 'Write', schema: WRITTEN }).then(w => w && { id: a, files: w.files, written: w }),
  async (x) => x && x.files.length ? { ...x, read: await cold(x, 1) } : null,
  async (x) => x && { ...x, checked: await agent(brief('check.md', x) + '\nThe files: ' + names(x).join(', ') + '\nThe cold reader\'s report: ' + (x.read ? scratch(x.id) + 'cold-read-1.md' : 'none, since the reader failed; read the files alone first, as it would have') + (x.written ? '\n\nWhat the writer returned:\n' + JSON.stringify(x.written) : ''), { label: 'check ' + x.id, phase: 'Check', schema: CHECKED }) },
  async (x) => x && x.checked ? { ...x, files: x.checked.files, reread: await cold({ ...x, files: x.checked.files }, 2) } : x,
  async (x) => x && x.reread ? { ...x, settled: await agent(brief('settle.md', x) + '\nThe files: ' + names(x).join(', ') + '\nThe cold reader\'s report: ' + scratch(x.id) + 'cold-read-2.md', { label: 'settle ' + x.id, phase: 'Settle', schema: SETTLED }) } : x)
const lost = args.ids.map(a => a.id || a).filter((id, i) => !results[i] || !results[i].settled)
if (lost.length) log('Not through to the end: ' + lost.join(', '))
return { results: results.filter(Boolean), lost }
