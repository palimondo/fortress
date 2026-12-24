export const meta = {
  name: 'failure-study',
  description: 'The coordinator\'s failures: the steps that need tools, one part for each launch',
  phases: [
    { title: 'Knowledge', detail: 'which knowledge was missing, and by script how near it was; the earlier studies; the held list' },
    { title: 'Numbers', detail: 'one attack on the causes of each kind, with the numbers' },
    { title: 'Page', detail: 'written, checked against the numbers, corrected' },
  ],
}
// args: { part, out, tool, report, home, run, kinds: [{key, name, definition, knowledge, cases}], studies: [{id, files}], needs?, roles?, history?, reading? }
//   part        'knowledge' after "failures.py sort", 'page' after "failures.py causes"
//   out, tool   the run's folder, and the path of study.py
//   kinds       what "failures.py sort" printed
//   report      the folder for REPORT.md and KINDS.md; home, run: the folder workbench/ and the run's name, for the marks
//   needs       for how many cases of a kind a worker names the knowledge that was missing (30)
//   studies     the earlier studies, a few files for each reader; no one opens them before the kinds stand
//   history     false leaves the earlier studies out (the trial)
//   reading     what read.py printed at its end
// The steps that only read what a script can hand to them run without tools: ../reading/read.py and failures.py.
const ROLE = Object.assign({
  // "Start with medium, the default" for both models (effort). More effort bought Opus almost nothing on real repairs, and Sonnet
  // much (system card, p. 223, 226): so Opus stays at medium, and Sonnet goes to high where it judges.
  needs: { model: 'sonnet', effort: 'medium' },       // a search in named places, one case at a time, checked by a script: "well-scoped" (choosing-a-model)
  history: { model: 'sonnet', effort: 'medium' },     // finds a remedy and its date in named files: "well-scoped" (choosing-a-model), and git checks the date
  // Opus as a judge bends to the verdict that it thinks expected (card, p. 160): the other attacker is Sonnet, and no prompt says
  // what we expect.
  numbers: { model: 'opus', effort: 'medium' },
  write: { model: 'opus', effort: 'medium' },         // "knowledge work", at the default
  proof: { model: 'sonnet', effort: 'high' },         // another model than the writer; its lead shows in long lists of findings (card, p. 267)
}, (args && args.roles) || {})
if (!args || !['knowledge', 'page'].includes(args.part) || !args.out || !args.tool || !args.report || !args.home || !args.run || !Array.isArray(args.kinds) || !args.kinds.length) throw new Error('args needs part, out, tool, report, home, run and kinds')
const OUT = args.out, PY = 'python3 -I ' + args.tool, NEEDS = args.needs || 30, STUDIES = args.history === false ? [] : (args.studies || [])

const WHO = 'The curator directs the revival of the Fortress language. The coordinator is the Claude session that talks to them, plans the work and briefs the workers. This study asks which mistakes the coordinator makes, how often, and why. Say "they" of the curator.'
const BLIND = 'Read only what is named here. The project keeps earlier studies of these mistakes, post-mortems and a held list; do not open them, since they would lead your eye. What the coordinator says of its own mistakes is a claim, no evidence.'
const PLAIN = 'Write plain short sentences, one word for one thing, no label that you coined. Change and delete nothing but the files that you are asked to write.'
const opt = (role, label, phase, schema) => Object.assign({ label: label, phase: phase, model: ROLE[role].model, effort: ROLE[role].effort }, schema ? { schema: schema } : {})

const DONE = { type: 'object', required: ['ok', 'note'], properties: { ok: { type: 'boolean' }, note: { type: 'string', description: 'what failed, what you assumed, what you did not read; empty if nothing' } } }
const HIST = { type: 'object', required: ['ok', 'remedies', 'note'], properties: { ok: { type: 'boolean' }, remedies: { type: 'integer' }, note: { type: 'string' } } }
const HELD = { type: 'object', required: ['lines', 'found', 'missed', 'note'], properties: { lines: { type: 'integer' }, found: { type: 'integer' }, missed: { type: 'array', items: { type: 'string', description: 'number of the line and why no reader marked it' } }, note: { type: 'string' } } }
const PAGE = { type: 'object', required: ['page', 'note'], properties: { page: { type: 'string', description: 'KINDS.md as it stands in the file' }, note: { type: 'string' } } }
const FLAGS = { type: 'object', required: ['wrong', 'missing'], properties: { wrong: { type: 'array', items: { type: 'string', description: 'the sentence, what is wrong with it, and what the files say' } }, missing: { type: 'array', items: { type: 'string' } } } }

const kindText = (k) => '"' + k.name + '" (key ' + k.key + ', ' + k.cases + ' cases): ' + k.definition
const allKinds = args.kinds.map(kindText).join('\n')
const name = (r) => r.model[0].toUpperCase() + r.model.slice(1) + ', ' + r.effort

// ---- After the kinds, before the causes. Whoever proposes or attacks a cause hears nothing of the earlier studies.
const needsPrompt = (k) => WHO + '\n\nThe kind ' + kindText(k) + '\n\nFor each case of this kind: which piece of knowledge would have kept the coordinator from the mistake, and where was it written down? A script then works out from its place whether the coordinator had it in hand at that moment. Leave that judgement to the script.\n\n' +
  'Run `' + PY + ' cases ' + OUT + ' ' + k.key + ' ' + NEEDS + '`: it prints the cases with the time (UTC) of the mistake. The knowledge can be a rule of a skill (/home/user/fortress/.claude/skills), an entry of the record (explorations/coordinator/POSITIONS.md and FACTS.md, explorations/fortress-gap-ledger.md), a line of a report or of explorations/coordinator/INDEX.md. Look for the place where it stood at that time; `git log -S` and `git show` tell, since a rule may have been worded otherwise then. If a case is not clear from its line, its conversation is ' + OUT + '/share/<context>.txt.\n\n' +
  'Write ' + OUT + '/needs/' + k.key + '.json: [{"id": "k0001", "pieces": [{"entry": "P-48"} or {"file": "<path in the repository>", "words": "<three words or more that stood there, word for word>"}], "note": ""}], every case once, at most two pieces, the most direct first. If the knowledge was never written down, or if it was no matter of knowledge, leave `pieces` empty and say in `note` what was missing. A piece that was written down only after the mistake is given too. Then run `' + PY + ' hand ' + OUT + ' ' + k.key + '` and correct the file until it prints OK. ' + PLAIN + ' ' + BLIND
const histPrompt = (s) => WHO + ' The study has found these kinds of mistake:\n' + allKinds + '\n\nThe project has studied its mistakes before. Read these files: ' + s.files.join(', ') + '. For each of them: which of the kinds above did it already describe, what did it name as the cause, and what was done against it? A remedy is a sentence in a skill, a tool or hook, or something else. Find the date on which it took effect from git (`git log -S\'words of the rule\' --format=\'%cI %h\' -- <file>` in /home/user/fortress), not from the report.\n\n' +
  'Write ' + OUT + '/history/' + s.id + '.json: {"studies": [{file, date, kinds: [key], cause}], "remedies": [{kind: "<key>", remedy: "<a few words>", form: "sentence in a skill" | "tool or hook" | "other", date: "<UTC time as 2026-11-16T14:20>", file: "<for a sentence in a skill: its path in the repository, else empty>", words: "<a few of its words that stood in it unchanged since then, word for word, else empty>", source: "<the study>"}]}. Only state what the files and git show, and say what you could not find. ' + PLAIN
const heldPrompt = WHO + ' The study has found these kinds of mistake:\n' + allKinds + '\n\nIt now checks what its readers missed. Run `' + PY + ' held ' + OUT + '`: it prints the lines that the coordinator had kept for an analysis like this one, in its own words, with their day. For each line, look in ' + OUT + '/cases.json for the case or cases of that day that it is about (`noticed_ts`), by the curator\'s words and the subject. If there is none, look into the conversation of that day, and say why no reader marked it: ' + OUT + '/contexts.json says when each context opened, and ' + OUT + '/share/<id>.txt is its text. Lines from before the first context, or from a day of which no context was read, do not count.\n\n' +
  'Write ' + OUT + '/history/held.json: {"lines": [{n, day, cases: [ids], why_missed}], "remedies": []}. ' + PLAIN
if (args.part === 'knowledge') {
  phase('Knowledge')
  const known = args.kinds.filter(k => k.knowledge && k.cases >= 5)
  const [hands, history, held] = await parallel([
    () => parallel(known.map(k => () => agent(needsPrompt(k), opt('needs', 'needs:' + k.key, 'Knowledge', DONE)))),
    () => parallel(STUDIES.map(s => () => agent(histPrompt(s), opt('history', 'history:' + s.id, 'Knowledge', HIST)))),
    () => args.history === false ? null : agent(heldPrompt, opt('history', 'held lines', 'Knowledge', HELD))])
  const lost = known.filter((k, i) => !(hands || [])[i] || !hands[i].ok).map(k => k.name)
  if (lost.length) log('what was in hand is not known for: ' + lost.join('; '))
  return { hand: { asked: known.map(k => k.name), lost, notes: (hands || []).filter(Boolean).map(h => h.note).filter(Boolean) }, history: STUDIES.map((s, i) => s.id + ': ' + (history && history[i] ? (history[i].ok ? history[i].remedies + ' remedies' : 'not whole') + (history[i].note ? ', ' + history[i].note : '') : 'no answer')),
    held: held || 'not checked', then: 'failures.py ARGS causes; and the marks: ' + PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " hand '" + JSON.stringify({ needs: name(ROLE.needs) }) + "'" }
}

// ---- After the causes: the attack with the numbers, then the page.
const big = args.kinds.filter(k => k.cases >= 5), small = args.kinds.filter(k => k.cases < 5)
const attackPrompt = (k) => WHO + '\n\nThe kind ' + kindText(k) + '\n\nA worker proposes causes for it: ' + OUT + '/causes.json, the entry with key "' + k.key + '", its list `causes`, numbered from 1. If the list is empty, write the file named below with an empty list and end.\n\n' +
  'Try to break each of them. You work with the numbers. Test what each cause predicts, with a script over ' + OUT + '/cases.json (`turn` is the message whose answer went wrong) and ' + OUT + '/turns.json (the state in which each message was answered: tokens in the context, model, effort, the last boot, messages since).' + (k.knowledge ? ' How near the missing knowledge was in each case that was looked up stands in ' + OUT + '/hand/' + k.key + '.json.' : '') + ' Look for a third thing that explains both sides: the month, the model, the kind of request, the length of the curator\'s message, how long they had been at it. Say how large the difference is and whether chance would do as much. Work every number out with a tool.\n\n' +
  'Verdicts: "stands" if your best attack failed, "falls" if the data deny it or another explanation carries the same facts at least as well, "only a replay can tell" if the data decide neither. Write them to ' + OUT + '/attacks/' + k.key + '.numbers.json: {"verdicts": [{"n": <the number of the cause>, "verdict", "why"}]}. ' + PLAIN + '\n' + BLIND
phase('Numbers')
const hit = await parallel(big.map(k => () => agent(attackPrompt(k), opt('numbers', 'numbers:' + k.key, 'Numbers', DONE))))
const lost = big.filter((k, i) => !hit[i] || !hit[i].ok).map(k => k.name)
if (lost.length) log('no attack with the numbers on: ' + lost.join('; '))

phase('Page')
const material = 'The material, all in ' + OUT + ': cases.json, kinds.json, causes.json (each cause with its two attacks and what they left of it: `state`), counts-all.md, hand/ (how near the missing knowledge was in each case)' + (STUDIES.length ? ', history/ (the earlier studies, their remedies, and in held.json the held lines)' : '') + '. What the readers found: ' + JSON.stringify(args.reading || 'not given') + '\nKinds with too few cases for a cause: ' + JSON.stringify(small.map(k => k.name)) + (lost.length ? '\nKinds whose causes nobody attacked with the numbers, for a fault of the run: ' + JSON.stringify(lost) : '')
const FIRST = 'First run `' + PY + ' settle ' + OUT + '`, which joins the attacks to the causes, and `' + PY + ' count ' + OUT + (STUDIES.length ? ' ' + OUT + '/history' : '') + ' > ' + OUT + '/counts-all.md`.\n\n'
const writePrompt = (flags) => WHO + '\n\n' + (flags ? 'You correct two texts in ' + args.report + ', REPORT.md and KINDS.md. A checker found:\n' + JSON.stringify(flags) + '\nFollow each point that the files bear out, and say in `note` which ones you did not take, and why.\n\n' : FIRST + 'Write two files into ' + args.report + ':\n\n') + material + '\n\n' +
  '**KINDS.md** is one page for the curator, who reads on a phone, often read aloud. At most 350 words. If it does not fit, leave a small kind to the report and say so; do not squeeze the sentences. First each kind that matters, the most frequent first: what happens in it, how often, and in how many of the turns in which it could, one real example with its day and time in UTC, whether the coordinator had the knowledge in hand, could have found it or could not, where that was looked up, the cause in plain words and how sure it is. A cause that fell is not told as one. Then what the rules against it changed, if the data show it. Then which of the readers missed what. Last, which kinds are worth a replay. Lists, no tables. Name nothing by a key or an id.\n\n' +
  '**REPORT.md** is the full record: how it was read, sorted and counted, so that it can be done again; the numbers; for each kind its causes with the attacks and what they left; what the earlier studies had found and what became of their remedies; the limits. Keep apart what the data show, what is inferred and what only a replay could show. Do not leave out a point to keep it short. Its first line is a comment `<!-- ... -->` that says in one or two sentences what the report answers and what it found.\n\n' +
  'The repository is public: quote at most a short phrase of the curator for a case, nothing on their health, home or other people. ' + PLAIN + ' Give back the text of KINDS.md.'
const first = await agent(writePrompt(null), opt('write', 'write the page', 'Page', PAGE))
if (!first) return { stopped: 'no page', lost }
const flags = await agent(WHO + '\n\nCheck two texts against their material before the curator reads them: ' + args.report + '/KINDS.md and REPORT.md. ' + material + '\n\nTake every sentence that states a number, an example, a cause or how sure it is, and look it up in the files; run a script where a number needs one. `wrong`: what the files do not bear out, or bear out less firmly than the text says, or a time or an example that belongs to another case. `missing`: what the curator would have to know to judge the result and is not told, such as a context that was not read, a kind that is too small, a difference that chance would explain, a cause that nobody attacked. Report everything that you find, also what seems small.', opt('proof', 'check the page', 'Page', FLAGS))
const last = flags && (flags.wrong.length || flags.missing.length) ? await agent(writePrompt(flags), opt('write', 'correct the page', 'Page', PAGE)) : first
return { page: (last || first).page, note: (last || first).note, report: args.report, lost, checker: flags ? flags.wrong.length + ' wrong, ' + flags.missing.length + ' missing' : 'the page was not checked',
  then: 'the marks: ' + PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " causes '" + JSON.stringify({ cause: 'Opus, medium, after an attack by Sonnet, high, and one by ' + name(ROLE.numbers) }) + "'" }
