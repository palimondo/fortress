export const meta = {
  name: 'read-conversation',
  description: 'One reading of the whole conversation for two studies: where the curator corrected the coordinator, and which questions they asked',
  phases: [
    { title: 'Read', detail: 'each context once, some of them a second time by another reader' },
    { title: 'Check', detail: 'every mark against the words, and every message that nobody marked' },
    { title: 'Collect', detail: 'plain code' },
  ],
}
// args: { out, tool, contexts: [{id, messages, chars}], home, run, limit?, roles? }
//   out       the run's folder, filled by: study.py prepare <out> ..., which prints the contexts
//   tool      path of study.py
//   contexts  all of them, or a few for a trial. A reader takes several in a row, up to limit characters (250000, about 100K tokens), each with its
//             own file of marks; a longer one goes to a reader of its own, whole. Collect counts all that stand in <out>/checked
//   home,run  the folder workbench/ that gets the marks (<home>/failures/marks/<run>.read.jsonl), and the run's name
// The model and effort of each role, with the words of Anthropic's documentation that it rests on.
const ROLE = Object.assign({
  // "Work larger than one context window: split it into parts, one session or one subagent per part"; there, Opus with Sonnet
  // subagents "cost about a third less ... and scored about the same" (optimizing-for-cost-and-intelligence). Sonnet 5.6: "Start
  // with medium, the default" (effort). every: 5 reads each fifth share a second time; it measures what one reader misses.
  readers: [{ tag: 'a', model: 'sonnet', effort: 'medium', every: 1 }, { tag: 'b', model: 'sonnet', effort: 'high', every: 5 }],
  // Who was at fault, and what the words carry: "nuanced understanding" is Opus's (choosing-a-model); "Start with medium". Another
  // model than the readers' also misses other things. More effort bought Opus almost nothing on real repairs (system card, p. 223).
  check: { model: 'opus', effort: 'medium' },
  // Runs one command and gives back its line. low: "Simpler tasks ... such as subagents" (effort).
  clerk: { model: 'sonnet', effort: 'low' },
}, (args && args.roles) || {})
if (!args || !args.out || !args.tool || !args.home || !args.run || !Array.isArray(args.contexts) || !args.contexts.length) throw new Error('args needs out, tool, home, run and contexts')
const OUT = args.out, PY = 'python3 -I ' + args.tool, LIMIT = args.limit || 250000
const shares = args.contexts.reduce((r, c) => { const l = r[r.length - 1]; if (l && l.chars + c.chars <= LIMIT) { l.contexts.push(c); l.chars += c.chars } else r.push({ contexts: [c], chars: c.chars }); return r }, [])
shares.forEach(s => { s.id = s.contexts[0].id.slice(0, 8) + (s.contexts.length > 1 ? '+' + (s.contexts.length - 1) : ''); s.messages = s.contexts.reduce((a, c) => a + c.messages, 0) })
const ASKS = ['asks a question', 'orders work', 'answers or decides', 'corrects or refuses', 'discusses a plan or a design', 'gives a rule or words to record', 'a note that asks for nothing']

const WHO = 'The curator directs the revival of the Fortress programming language. The coordinator is the Claude session that talks to them, plans the work and briefs other agents, the workers. You read their conversation for a study of how the two work together. Say "they" of the curator.'
const TEXT = 'A line that starts with "\u00a7" is a script\'s. Its second word says what follows, and its third is the id of that line. "\u00a7 curator" and "\u00a7 coordinator": the words below it are theirs, whole. "\u00a7 work": a block of the coordinator\'s tool calls, each in a few words of the coordinator\'s own. "+12m30s" is the time since the text opened. "queued": the curator wrote it while the coordinator was at work, so the texts right after it may not know it yet. "interim": said between two calls. "page": a comment on a page. Lines of the curator that start with ">" quote somebody, mostly the coordinator. The curator dictates on a phone: "table" and "stable" are Fable, a model; "rank" is rung, one task of a climb batch; "lunch" is launch.'
const WHAT = '**Cases.** A case is a mistake of the coordinator\'s that shows because the curator corrects it, refuses what it did or proposed, says something again, or has to ask. It is often a polite question, not an angry word. A new wish, a change of mind or a plain answer is no case. One incident is one case, also when it runs over several messages. Its fields:\n' +
  '- `id`: the message in which the curator first notices it; `others`: later messages on the same incident.\n' +
  '- `wrong_at`: the id of the line, coordinator or work, in which the coordinator went wrong: the reply, the launch, the edit. It is often long before `id`. Empty if it lies before the text.\n' +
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
const FORM = '{"id", "others": [], "wrong_at", "strength", "who", "asked", "did", "quote", "known_before", "cost", "admitted"}'

const COUNT = { type: 'object', required: ['ok', 'cases', 'questions', 'note'], properties: {
  ok: { type: 'boolean', description: 'every text was read whole and each check printed OK' }, cases: { type: 'integer' }, questions: { type: 'integer' },
  note: { type: 'string', description: 'what failed, what you assumed, what you did not read; empty if nothing' } } }
const TOTAL = { type: 'object', required: ['messages', 'cases', 'coordinator_at_fault', 'clear', 'questions', 'readers', 'where_two_read'], properties: {
  messages: { type: 'integer' }, cases: { type: 'integer' }, coordinator_at_fault: { type: 'integer' }, clear: { type: 'integer' }, questions: { type: 'integer' },
  readers: { type: 'object', additionalProperties: true, description: 'for each reader: contexts, cases marked, cases kept, of how many' }, where_two_read: { type: 'object', additionalProperties: true }, same_request: { type: ['number', 'null'] }, marks: { type: 'string', description: 'the last line that the second command printed' } } }

const files = (s, f) => s.contexts.map(c => '- ' + f(c)).join('\n')
const end = (s) => 'Ids are as they stand in the text; their first eight digits are enough. After each file run `' + PY + ' check ' + OUT + ' <file>`, and correct the file until it prints OK. Finish every text before you answer.'
const readPrompt = (s, tag) => WHO + '\n\nRead all of this with the Read tool and allow_large, in parts if a file needs them:\n' + files(s, c => OUT + '/share/' + c.id + '.txt, ' + c.messages + ' messages of the curator, ' + Math.round(c.chars / 1000) + 'K characters') + '\n\nEach file is one stretch in which the coordinator remembered what was said. ' + TEXT + '\n\n' +
  'Mark three things.\n\n**Turns.** For every message of the curator: `id`; `asks`, what it is, one of ' + ASKS.map(x => '"' + x + '"').join(', ') + '; `points`, the number of separate points in it.\n\n' + WHAT + '\n\n' + RULES + '\n\n' +
  'For each text write one JSON file:\n' + files(s, c => OUT + '/found/' + c.id + '.' + tag + '.json') + '\nIts form: {"turns": [{"id", "asks", "points"}], "cases": [' + FORM + '], "questions": [{"id", "quote", "asks", "topic"}]}. ' + end(s)
const checkPrompt = (s) => WHO + '\n\nReaders have marked mistakes and questions in the conversation. You decide what goes into the study, by the words and not by the marks. For each of these run the command, and read the whole file that it writes with the Read tool and allow_large:\n' + files(s, c => '`' + PY + ' passages ' + OUT + ' ' + c.id + ' > ' + OUT + '/passages-' + c.id + '.txt`; the whole text is ' + OUT + '/share/' + c.id + '.txt') + '\n\nThe passages hold every message of the curator with the end of the coordinator\'s text before it, and under a marked one what the readers wrote. Look into the whole text wherever a passage does not decide. ' + TEXT + '\n\n' + WHAT + '\n\n' +
  'Go through the messages in their order.\n- A marked message: is it a case, a question, both or neither? Hold every field against the words, `who` and `wrong_at` too, and correct it where they differ. Marks on one incident become one entry; separate mistakes stay apart.\n- A message without a mark: the same questions, with the same care.\n\n' + RULES + '\n\n' +
  'For each text write what stands into one JSON file:\n' + files(s, c => OUT + '/checked/' + c.id + '.json') + '\nIts form: {"cases": [' + FORM + '], "questions": [{"id", "quote", "asks", "topic"}]}. ' + end(s)

const failed = []
const need = (r, what) => { if (!r || !r.ok) { failed.push(what + (r ? ': ' + r.note : ': no answer')); log(what + ' did not end well' + (r && r.note ? ': ' + r.note : '')) } return r }
const readersOf = (i) => ROLE.readers.filter(r => i % (r.every || 1) === 0)
log(args.contexts.length + ' contexts in ' + shares.length + ' shares, ' + shares.reduce((a, s) => a + s.messages, 0) + ' messages; ' + ROLE.readers.map(r => 'reader ' + r.tag + ' (' + r.model + ', ' + r.effort + ') on ' + shares.filter((_, i) => i % (r.every || 1) === 0).length).join(', '))

// No barrier between the shares. Inside one, the checker waits for its readers.
const done = await pipeline(shares,
  (s, _, i) => parallel(readersOf(i).map(r => () => agent(readPrompt(s, r.tag), { label: 'read:' + s.id + ':' + r.tag, phase: 'Read', model: r.model, effort: r.effort, schema: COUNT })
    .then(x => need(x, 'read ' + s.id + ' ' + r.tag)))),
  (rs, s) => { if (!rs.some(r => r && r.ok)) throw new Error('nobody read ' + s.id)
    return agent(checkPrompt(s), { label: 'check:' + s.id, phase: 'Check', model: ROLE.check.model, effort: ROLE.check.effort, schema: COUNT }).then(x => need(x, 'check ' + s.id)) })
const lost = shares.filter((s, i) => !done[i] || !done[i].ok).flatMap(s => s.contexts.map(c => c.id))
if (lost.length) log('contexts whose check did not end well: ' + lost.join(', '))
if (lost.length === args.contexts.length) return { stopped: 'nothing was read', failed }

phase('Collect')
const name = (r) => r.model[0].toUpperCase() + r.model.slice(1) + ', ' + r.effort
const by = JSON.stringify(Object.assign({ checker: name(ROLE.check) + ', checker' }, ...ROLE.readers.map(r => ({ [r.tag]: name(r) + ', reader ' + r.tag }))))
const total = await agent('Run `' + PY + ' collect ' + OUT + " '" + by + "'` and give back the JSON line that it prints, field by field, unchanged. Then run `" + PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " read '{}'` and give back its last line in the field marks.", { label: 'collect', phase: 'Collect', model: ROLE.clerk.model, effort: ROLE.clerk.effort, schema: TOTAL })
return { out: OUT, contexts: args.contexts.length, shares: shares.length, lost, failed, total }
