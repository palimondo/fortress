export const meta = {
  name: 'accounts-of-episodes',
  description: 'Tell each round of work on our own process fairly: one worker reads the talk and the reports and tells it, a second one checks and writes it better',
  phases: [{ title: 'Tell' }, { title: 'Check' }],
}
// What the workers are asked to do stands in teller.md and checker.md beside this file, and not here.
const HERE = '/home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/'
const place = (r) => HERE + 'told/' + r.id + '.md'
const about = (r) => 'The stretch: ' + r.from + ' to ' + r.to + ' (UTC).\nIts working name: ' + r.name
  + '\nDocuments known to belong to it, under /home/user/fortress/explorations/:\n' + r.documents.map(d => '- ' + d).join('\n')
  + '\nThe file of the account: ' + place(r)
  + '\nYour scratch folder: /tmp/claude-0/s/942566632896/scratchpad/accounts/' + r.id + '/'
const list = (what) => ({ type: 'array', items: { type: 'string' }, description: what })
const TOLD = { type: 'object', additionalProperties: false,
  required: ['name', 'line', 'from', 'to', 'turns', 'documents', 'commits', 'open', 'shape', 'doubts'],
  properties: {
    name: { type: 'string', description: 'the name of the episode, as the curator would call it' },
    line: { type: 'string', description: 'what it was, in one sentence' },
    from: { type: 'string', description: 'UTC time of its first message' }, to: { type: 'string', description: 'UTC time of its last' },
    turns: { type: 'array', description: 'the messages on which it turns, in order', items: { type: 'object', additionalProperties: false, required: ['id', 'what'], properties: { id: { type: 'string' }, what: { type: 'string', description: 'a few words' } } } },
    documents: list('paths of the reports and notes that belong to it'), commits: list('hash and a few words, of what changed because of it'),
    open: list('what was left open, dropped or came back'), shape: { type: 'string', description: 'if the stretch holds more than one episode, or a part of one: which; else empty' },
    doubts: list('what the sources do not settle') } }
const CHECKED = { type: 'object', additionalProperties: false, required: ['entry', 'missing', 'changed', 'objection', 'commit'],
  properties: { entry: TOLD, missing: list('moments of your own picture that the account had left out'), changed: list('what you changed, and why'),
    objection: { type: 'string', description: 'what the curator could still object to in the final text' }, commit: { type: 'string' } } }
const results = await pipeline(args.rounds,
  (r) => agent('Your brief is ' + HERE + 'teller.md. Read it first, whole.\n\n' + about(r), { label: 'tell ' + r.id, phase: 'Tell', schema: TOLD }),
  (told, r) => agent('Your brief is ' + HERE + 'checker.md. Read it first, whole.\n\n' + about(r) + '\n\nWhat the teller returned beside the account:\n' + JSON.stringify(told), { label: 'check ' + r.id, phase: 'Check', schema: CHECKED })
    .then(c => ({ id: r.id, told, checked: c })))
const lost = args.rounds.filter((r, i) => !results[i] || !results[i].checked).map(r => r.id)
if (lost.length) log('No checked account for: ' + lost.join(', '))
return { results: results.filter(Boolean), lost }
