export const meta = {
  name: 'accounts-of-episodes',
  description: 'Tell each episode of work on our own process fairly: one worker tells it from the talk and the reports, a witness lists what the curator would remember, a third one checks and writes it better',
  phases: [{ title: 'Tell' }, { title: 'Witness' }, { title: 'Check' }],
}
// What the workers are asked to do stands in teller.md, witness.md and checker.md beside this file, and not here. args.ids: the ids of rounds.json.
const HERE = '/home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/'
const brief = (file, id) => 'Your brief is ' + HERE + file + '. Read it first, whole.\n\nYour stretch is the entry "' + id + '" of ' + HERE + 'rounds.json. The documents in it lie under /home/user/fortress/explorations/.\nYour scratch folder: /tmp/claude-0/s/942566632896/scratchpad/accounts/' + id + '/' + file.replace('.md', '') + '/'
const place = (id) => '\nThe file of the account: ' + HERE + 'told/' + id + '.md'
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
  properties: { entry: TOLD, missing: list("the witness's moments that the account had left out, and whether they came in"), changed: list('what you changed, and why'),
    objection: { type: 'string', description: 'what the curator could still object to in the final text' }, commit: { type: 'string' } } }
const results = await pipeline(args.ids,
  (id) => parallel([
    () => agent(brief('teller.md', id) + place(id), { label: 'tell ' + id, phase: 'Tell', schema: TOLD }),
    () => agent(brief('witness.md', id), { label: 'witness ' + id, phase: 'Witness' })]),
  ([told, witness], id) => {
    if (!told) throw new Error('no account of ' + id)
    return agent(brief('checker.md', id) + place(id) + '\n\nThe witness:\n' + (witness || 'gave no answer: make that picture yourself, by witness.md, before you open the account.') + '\n\nWhat the teller returned beside the account:\n' + JSON.stringify(told), { label: 'check ' + id, phase: 'Check', schema: CHECKED })
      .then(checked => ({ id, checked })) })
const lost = args.ids.filter((id, i) => !results[i] || !results[i].checked)
if (lost.length) log('No checked account for: ' + lost.join(', '))
return { results: results.filter(Boolean), lost }
