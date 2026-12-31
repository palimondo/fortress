export const meta = {
  name: 'episodes',
  description: 'Write each episode of work on our own process down as a piece of memory in YAML: one worker writes it from the talk, the reports and what an earlier run found, a second one checks it at the sources',
  phases: [{ title: 'Write' }, { title: 'Check' }],
}
// What the workers are asked to do stands in write.md and check.md beside this file, and not here. args.ids: the ids of rounds.json.
const HERE = '/home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/'
const brief = (file, id) => 'Your brief is ' + HERE + file + '. Read it first, whole.\n\nYour stretch is the entry "' + id + '" of ' + HERE + 'rounds.json.\nYour scratch folder: /tmp/claude-0/s/942566632896/scratchpad/accounts/' + id + '/'
const list = (what) => ({ type: 'array', items: { type: 'string' }, description: what })
const later = list('what came up about the days after an episode, each with the episode, the day and the IDs, for later.yaml')
const WRITTEN = { type: 'object', additionalProperties: false, required: ['files', 'doubts', 'later'], properties: { later, files: list('the files written, by name'), doubts: list('what the sources do not settle, or where the matter reaches beyond the stretch') } }
const CHECKED = { type: 'object', additionalProperties: false, required: ['files', 'learned', 'changed', 'weak', 'later', 'commit'], properties: { later, learned: list('for each file as committed, what one would do or avoid next time because of it'), files: list('the files as committed, by name'), changed: list('what was wrong or missing, in a line each'), weak: list('what is still weak in them'), commit: { type: 'string' } } }
const results = await pipeline(args.ids,
  (id) => agent(brief('write.md', id), { label: 'write ' + id, phase: 'Write', schema: WRITTEN }),
  (written, id) => written && agent(brief('check.md', id) + '\n\nWhat the writer returned:\n' + JSON.stringify(written), { label: 'check ' + id, phase: 'Check', schema: CHECKED }).then(checked => ({ id, written, checked })))
const lost = args.ids.filter((id, i) => !results[i] || !results[i].checked)
if (lost.length) log('No checked episode for: ' + lost.join(', '))
return { results: results.filter(Boolean), lost }
