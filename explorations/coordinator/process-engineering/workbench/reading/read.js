export const meta = {
  name: 'read-conversation',
  description: 'One reading of the whole conversation for two studies: where the curator corrected the coordinator, and which questions they asked',
  phases: [
    { title: 'Read', detail: 'each period once, some of them a second time by another reader' },
    { title: 'Check', detail: 'every mark against the words, and every message that nobody marked' },
    { title: 'Collect', detail: 'plain code' },
  ],
}
// args: { out, tool, periods: [{id, from, to, messages, chars}], roles? }
//   out      the studies' folder, filled by: study.py slim <folder of the clean text> <out>, which prints the periods
//   tool     path of study.py
//   periods  all of them, or a few for a pilot; a later run takes the rest, and Collect counts all that stand in <out>/checked
// The model and effort of each role, with the words of Anthropic's documentation that it rests on.
const ROLE = Object.assign({
  // "Work larger than one context window: split it into parts, one session or one subagent per part"; there, Opus with Sonnet
  // subagents "cost about a third less ... and scored about the same" (optimizing-for-cost-and-intelligence). Sonnet 5.6: "Start
  // with medium, the default" (effort). every: 5 reads each fifth period a second time; it measures what one reader misses.
  readers: [{ tag: 'a', model: 'sonnet', effort: 'medium', every: 1 }, { tag: 'b', model: 'sonnet', effort: 'high', every: 5 }],
  // Who was at fault, and what the words carry: "nuanced understanding" is Opus's (choosing-a-model); "Start with medium". Another
  // model than the readers' also misses other things. More effort bought Opus almost nothing on real repairs (system card, p. 223).
  check: { model: 'opus', effort: 'medium' },
  // Runs one command and gives back its line. low: "Simpler tasks ... such as subagents" (effort).
  clerk: { model: 'sonnet', effort: 'low' },
}, (args && args.roles) || {})
if (!args || !args.out || !args.tool || !Array.isArray(args.periods) || !args.periods.length) throw new Error('args needs out, tool and periods')
const OUT = args.out, PY = 'python3 -I ' + args.tool
const ASKS = ['asks a question', 'orders work', 'answers or decides', 'corrects or refuses', 'discusses a plan or a design', 'gives a rule or words to record', 'a note that asks for nothing']

const WHO = 'The curator directs the revival of the Fortress programming language. The coordinator is the Claude session that talks to them, plans the work and briefs other agents, the workers. You read their conversation for a study of how the two work together. Say "they" of the curator.'
const TEXT = 'In the text, each message of the curator starts with a line "##### C0123 | time", then "CURATOR (...)", then the coordinator\'s answers. Lines that start with ". " are its tool calls and notices. Long answers are cut in the middle. The curator dictates on a phone: "table" and "stable" are Fable, a model; "rank" is rung, one task of a climb batch; "lunch" is launch. A message marked as sent before it was delivered does not answer the text right above it.'
const WHAT = '**Cases.** A case is a mistake of the coordinator\'s that shows because the curator corrects it, refuses what it did or proposed, says something again, or has to ask. It is often a polite question, not an angry word. A new wish, a change of mind or a plain answer is no case. One incident is one case, also when it runs over several messages. Its fields:\n' +
  '- `id`: the message in which the curator first notices it; `others`: later messages on the same incident.\n' +
  '- `mistake_at`: the UTC time of the reply, launch or edit that was wrong, as 2026-09-29T08:16. It is often long before `id`.\n' +
  '- `strength`: "A" if they correct, refuse or repeat in so many words; "B" if they have to ask, or put up with it.\n' +
  '- `who`: "coordinator"; "curator" if they misremembered or changed their mind; "garbled words" for dictation; "platform" if the tools failed.\n' +
  '- `asked`: what the curator had asked for, in a few words, or "-".\n' +
  '- `did`: what the coordinator did, in at most 15 words, so that a reader without the conversation understands it. No reason, and no name for the kind of mistake.\n' +
  '- `quote`: at most 12 words of the curator\'s that show it, word for word.\n' +
  '- `known_before`: starts with "yes" or "no": whether the text shows that the curator, or a rule, had said it before, and where.\n' +
  '- `cost`: messages, work or waiting that it cost, as the text shows. `admitted`: "yes" or "no", whether the coordinator called it its mistake.\n\n' +
  '**Questions.** Each message in which the curator works on how the work is done: they ask why something happened, whether a premise is true, how we would know, whether it was tried before, what a practice is for; or they weigh ways, set a direction, or say what makes a way fall. Fields: `id`; `quote`, at most 30 words, word for word; `asks`, the question or the move in one plain sentence; `topic`, a few words. One message can hold a case and a question.'
const RULES = 'Rules:\n' +
  '- What the coordinator says about its own mistake is a claim of the one who is studied. Put it into `admitted`, and judge by what each of them did.\n' +
  '- Write nothing as the curator\'s that they did not say.\n' +
  '- Quote and mark nothing about politics, health, home or other people.\n' +
  '- Change and delete nothing but the file that you are asked to write.\n' +
  '- Read only the files named here. The project keeps its rules, a held list and earlier studies of these mistakes; they would lead your eye.'
const FORM = '{"id", "others": [], "mistake_at", "strength", "who", "asked", "did", "quote", "known_before", "cost", "admitted"}'

const COUNT = { type: 'object', required: ['ok', 'cases', 'questions', 'note'], properties: {
  ok: { type: 'boolean', description: 'the whole period was read and the check printed OK' }, cases: { type: 'integer' }, questions: { type: 'integer' },
  note: { type: 'string', description: 'what failed, what you assumed, what you did not read; empty if nothing' } } }
const TOTAL = { type: 'object', required: ['messages', 'cases', 'coordinator_at_fault', 'clear', 'questions', 'readers', 'where_two_read'], properties: {
  messages: { type: 'integer' }, cases: { type: 'integer' }, coordinator_at_fault: { type: 'integer' }, clear: { type: 'integer' }, questions: { type: 'integer' },
  readers: { type: 'object', additionalProperties: true, description: 'for each reader: periods, cases marked, cases kept, of how many' }, where_two_read: { type: 'object', additionalProperties: true }, same_request: { type: ['number', 'null'] } } }

const finish = (f) => 'Then run `' + PY + ' check ' + OUT + ' ' + f + '` and correct the file until it prints OK. Finish the whole period before you answer.'
const readPrompt = (p, tag) => WHO + '\n\n<text>' + OUT + '/slim/' + p.id + '.txt</text> holds ' + p.messages + ' messages of the curator, from ' + p.from + ' to ' + p.to + ' (' + Math.round(p.chars / 1000) + 'K characters). Read all of it with the Read tool and allow_large, in parts if it needs them. ' + TEXT + ' Where you need the rest of a cut answer, look it up in ' + OUT + '/text/' + p.id + '.txt. The messages marked CONTEXT ONLY belong to the period before: give no line for them.\n\n' +
  'Mark three things.\n\n**Turns.** For every message of the curator: `id`; `asks`, what it is, one of ' + ASKS.map(s => '"' + s + '"').join(', ') + '; `points`, the number of separate points in it.\n\n' + WHAT + '\n\n' + RULES + '\n\n' +
  'Write one JSON file, ' + OUT + '/marks/' + p.id + '.' + tag + '.json: {"turns": [{"id", "asks", "points"}], "cases": [' + FORM + '], "questions": [{"id", "quote", "asks", "topic"}]}. ' + finish(OUT + '/marks/' + p.id + '.' + tag + '.json')
const checkPrompt = (p) => WHO + '\n\nReaders have marked mistakes and questions in one period. You decide what goes into the study, by the words and not by the marks. Run `' + PY + ' passages ' + OUT + ' ' + p.id + ' > ' + OUT + '/passages-' + p.id + '.txt` and read the whole file with the Read tool and allow_large. It holds every message of the curator with the end of the answer before it, and under a marked one what the readers wrote. ' + TEXT + ' The whole text is ' + OUT + '/text/' + p.id + '.txt; look there wherever the passage does not decide.\n\n' + WHAT + '\n\n' +
  'Go through the messages in their order.\n- A marked message: is it a case, a question, both or neither? Hold every field against the words, `who` and `mistake_at` too, and correct it where they differ. Marks on one incident become one entry; separate mistakes stay apart.\n- A message without a mark: the same questions, with the same care.\n\n' + RULES + '\n\n' +
  'Write what stands into ' + OUT + '/checked/' + p.id + '.json: {"cases": [' + FORM + '], "questions": [{"id", "quote", "asks", "topic"}]}. ' + finish(OUT + '/checked/' + p.id + '.json')

const failed = []
const need = (r, what) => { if (!r || !r.ok) { failed.push(what + (r ? ': ' + r.note : ': no answer')); log(what + ' did not end well' + (r && r.note ? ': ' + r.note : '')) } return r }
const readersOf = (i) => ROLE.readers.filter(r => i % (r.every || 1) === 0)
log(args.periods.length + ' periods, ' + args.periods.reduce((a, p) => a + p.messages, 0) + ' messages; ' + ROLE.readers.map(r => 'reader ' + r.tag + ' (' + r.model + ', ' + r.effort + ') on ' + args.periods.filter((_, i) => i % (r.every || 1) === 0).length).join(', '))

// No barrier between the periods. Inside one, the checker waits for its readers.
const done = await pipeline(args.periods,
  (p, _, i) => parallel(readersOf(i).map(r => () => agent(readPrompt(p, r.tag), { label: 'read:' + p.id + ':' + r.tag, phase: 'Read', model: r.model, effort: r.effort, schema: COUNT })
    .then(x => need(x, 'read ' + p.id + ' ' + r.tag)))),
  (rs, p) => { if (!rs.some(r => r && r.ok)) throw new Error('nobody read ' + p.id)
    return agent(checkPrompt(p), { label: 'check:' + p.id, phase: 'Check', model: ROLE.check.model, effort: ROLE.check.effort, schema: COUNT }).then(x => need(x, 'check ' + p.id)) })
const lost = args.periods.filter((p, i) => !done[i] || !done[i].ok).map(p => p.id)
if (lost.length) log('periods without a checked file: ' + lost.join(', '))
if (lost.length === args.periods.length) return { stopped: 'no period was read', failed }

phase('Collect')
const total = await agent('Run `' + PY + ' collect ' + OUT + '` and give back the JSON line that it prints, field by field, unchanged.', { label: 'collect', phase: 'Collect', model: ROLE.clerk.model, effort: ROLE.clerk.effort, schema: TOTAL })
return { out: OUT, periods: args.periods.length, lost, failed, total }
