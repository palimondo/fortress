export const meta = {
  name: 'failure-study',
  description: 'The coordinator\'s failures, steps 1 to 4: sorted twice, counted against the good moments, each cause attacked before the curator sees it',
  phases: [
    { title: 'Sort', detail: 'two sorters without date or model in view, then one set of kinds' },
    { title: 'Causes', detail: 'what the coordinator had in hand, one proposer for each kind, then two who try to break it' },
    { title: 'History', detail: 'the earlier studies, their remedies and the held lines' },
    { title: 'Page', detail: 'written, checked against the numbers, corrected' },
  ],
}
// args: { out, tool, report, home, run, studies: [{id, files}], sample?, needs?, roles?, history? }
//   out, tool   as in ../reading/read.js, whose run has filled <out>/cases.json, turns.json and blind.json; reading: that run's 'total'
//   report      the folder for REPORT.md and KINDS.md; home, run: as in read.js, for the marks
//   needs       for how many cases of a kind a worker names the knowledge that was missing (30)
//   studies     the earlier studies, a few files for each reader; no one opens them before the kinds stand
//   history     false leaves the earlier studies out (the pilot)
const ROLE = Object.assign({
  // "Start with medium, the default" for both models (effort). More effort bought Opus almost nothing on real repairs, and Sonnet
  // much (system card, p. 223, 226): so Opus stays at medium, and Sonnet goes to high where it judges.
  // Two models sort, so that where they agree it is not one model's habit. Each sees all cases, about 900, in one context.
  sort: [{ model: 'opus', effort: 'medium' }, { model: 'sonnet', effort: 'high' }],
  join: { model: 'opus', effort: 'medium' },
  needs: { model: 'sonnet', effort: 'medium' },       // a search in named places, one case at a time, checked by a script: "well-scoped" (choosing-a-model)
  cause: { model: 'opus', effort: 'medium' },         // "complex reasoning tasks ... nuanced understanding" (choosing-a-model)
  // Opus as a judge bends to the verdict that it thinks expected (card, p. 160): one attacker of each model, and no prompt says
  // what we expect.
  numbers: { model: 'opus', effort: 'medium' },
  words: { model: 'sonnet', effort: 'high' },
  history: { model: 'sonnet', effort: 'medium' },     // finds a remedy and its date in named files: "well-scoped" (choosing-a-model), and git checks the date
  write: { model: 'opus', effort: 'medium' },         // "knowledge work", at the default
  proof: { model: 'sonnet', effort: 'high' },         // another model than the writer; its lead shows in long lists of findings (card, p. 267)
  clerk: { model: 'sonnet', effort: 'low' },          // "simpler tasks ... such as subagents" (effort)
}, (args && args.roles) || {})
if (!args || !args.out || !args.tool || !args.report || !args.home || !args.run) throw new Error('args needs out, tool, report, home and run')
const OUT = args.out, PY = 'python3 -I ' + args.tool, N = args.sample || 12, NEEDS = args.needs || 30, STUDIES = args.history === false ? [] : (args.studies || [])

const WHO = 'The curator directs the revival of the Fortress language. The coordinator is the Claude session that talks to them, plans the work and briefs the workers. This study asks which mistakes the coordinator makes, how often, and why. Say "they" of the curator.'
const BLIND = 'Read only what is named here. The project keeps earlier studies of these mistakes, post-mortems and a held list; do not open them, since they would lead your eye. What the coordinator says of its own mistakes is a claim, no evidence.'
const PLAIN = 'Write plain short sentences, one word for one thing, no label that you coined. Change and delete nothing but the files that you are asked to write.'
const opt = (role, label, phase, schema) => Object.assign({ label: label, phase: phase, model: ROLE[role].model, effort: ROLE[role].effort }, schema ? { schema: schema } : {})

const DONE = { type: 'object', required: ['ok', 'note'], properties: { ok: { type: 'boolean' }, note: { type: 'string', description: 'what failed, what you assumed, what you did not read; empty if nothing' } } }
const KINDS = { type: 'object', required: ['kinds', 'sorted_alike', 'note'], properties: { sorted_alike: { type: 'number' }, note: { type: 'string' },
  kinds: { type: 'array', items: { type: 'object', required: ['key', 'name', 'definition', 'knowledge', 'cases'], properties: { key: { type: 'string' }, name: { type: 'string' }, definition: { type: 'string' }, knowledge: { type: 'boolean' }, cases: { type: 'integer' } } } } } }
const ALIKE = { type: 'object', required: ['cases', 'sorted_alike', 'pairs_of_kinds', 'apart'], properties: { cases: { type: 'integer' }, sorted_alike: { type: 'number' }, pairs_of_kinds: { type: 'array', items: { type: 'string' } }, apart: { type: 'integer' } } }
const CAUSES = { type: 'object', required: ['causes'], properties: { causes: { type: 'array', items: { type: 'object', required: ['cause', 'evidence', 'predicts', 'replay'], properties: {
  cause: { type: 'string' }, evidence: { type: 'string', description: 'case ids and numbers that carry it' }, predicts: { type: 'string', description: 'what else would have to show in the data if it is true, and what would deny it' },
  replay: { type: 'string', description: 'the moment (message id) and the one thing to change that would decide it' } } } } } }
const VERDICTS = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['n', 'verdict', 'why'], properties: {
  n: { type: 'integer', description: 'the number of the cause' }, verdict: { type: 'string', enum: ['stands', 'falls', 'only a replay can tell'] }, why: { type: 'string' } } } } } }
const HIST = { type: 'object', required: ['ok', 'remedies', 'note'], properties: { ok: { type: 'boolean' }, remedies: { type: 'integer' }, note: { type: 'string' } } }
const HELD = { type: 'object', required: ['lines', 'found', 'missed', 'note'], properties: { lines: { type: 'integer' }, found: { type: 'integer' }, missed: { type: 'array', items: { type: 'string', description: 'number of the line and why no reader marked it' } }, note: { type: 'string' } } }
const PAGE = { type: 'object', required: ['page', 'note'], properties: { page: { type: 'string', description: 'KINDS.md as it stands in the file' }, note: { type: 'string' } } }
const FLAGS = { type: 'object', required: ['wrong', 'missing'], properties: { wrong: { type: 'array', items: { type: 'string', description: 'the sentence, what is wrong with it, and what the files say' } }, missing: { type: 'array', items: { type: 'string' } } } }

// ---- Sort. A barrier: the kinds have to come from all cases at once, and the two sorters have to be done before they are compared.
phase('Sort')
const sortPrompt = (i) => WHO + '\n\n' + OUT + '/blind.json holds the mistakes of the coordinator that the curator noticed: what they had asked, what the coordinator did, a few words of theirs, and whether it had been said before. Read all of them with the Read tool and allow_large. They stand in no order, without date or model.\n\n' +
  'Find the kinds of mistake in them. A kind is a thing that the coordinator does, named so that somebody could recognise the next one: what happens, not why. Take as many kinds as the cases need, at most 12, that do not overlap; one of them may hold what fits nowhere. Then give each case the one kind that fits best.\n\n' +
  'Write ' + OUT + '/sort/' + i + '.json: {"kinds": [{key, name, definition}], "of": {"k0001": "<key>", ...}} with every case of the file. Another worker does the same apart from you; do not look at their file. ' + PLAIN + '\n' + BLIND
const sorted = await parallel([1, 2].map(i => () => agent(sortPrompt(i), Object.assign({ label: 'sort:' + i, phase: 'Sort', schema: DONE }, ROLE.sort[(i - 1) % ROLE.sort.length]))))
if (!sorted.every(s => s && s.ok)) return { stopped: 'a sorter did not end well', sorted }
const alike = await agent('Run `' + PY + ' compare ' + OUT + '` and give back the JSON line that it prints, unchanged. If it prints NOT OK, give 0 for sorted_alike and apart, and its message as the only entry of pairs_of_kinds.', opt('clerk', 'compare', 'Sort', ALIKE))
const kinds = await agent(WHO + '\n\nTwo workers sorted the same cases apart from each other: ' + OUT + '/sort/1.json and ' + OUT + '/sort/2.json. The cases are in ' + OUT + '/blind.json. A script compared them: ' + JSON.stringify(alike) + '\n\n' +
  'Make one set of kinds of the two. Where both see the same kind, keep it. Where they part, read the cases and decide which cut lets a reader recognise the next case; do not average. Give each case one kind, and read again each case of ' + OUT + '/sort/apart.json, where the two parted. For each kind say in `knowledge`, true or false, whether its mistakes come up where the coordinator could have known better: from a rule, a decision, a fact, an earlier result. Write ' + OUT + '/kinds.json: {"kinds": [{key, name, definition, knowledge}], "of": {...}}, run `' + PY + ' kinds ' + OUT + '` until it prints the numbers, and then `' + PY + ' count ' + OUT + ' > ' + OUT + '/counts.md`. ' +
  'Give back the kinds with their number of cases, the largest first. ' + PLAIN + '\n' + BLIND, opt('join', 'one set of kinds', 'Sort', KINDS))
if (!kinds || !kinds.kinds.length) return { stopped: 'no kinds', alike }
const big = kinds.kinds.filter(k => k.cases >= 5), small = kinds.kinds.filter(k => k.cases < 5)
log(kinds.kinds.length + ' kinds; the two sorters agreed on ' + Math.round(100 * (alike ? alike.sorted_alike : 0)) + ' % of the cases')
if (small.length) log('too few cases for a cause, told as such on the page: ' + small.map(k => k.name + ' (' + k.cases + ')').join('; '))

// ---- Causes and History side by side. No one in Causes hears of the earlier studies.
const kindText = (k) => '"' + k.name + '" (key ' + k.key + ', ' + k.cases + ' cases): ' + k.definition
const needsPrompt = (k) => WHO + '\n\nThe kind ' + kindText(k) + '\n\nFor each case of this kind: which piece of knowledge would have kept the coordinator from the mistake, and where was it written down? A script then works out from its place whether the coordinator had it in hand at that moment. Leave that judgement to the script.\n\n' +
  'Run `' + PY + ' cases ' + OUT + ' ' + k.key + ' ' + NEEDS + '`: it prints the cases with the time (UTC) of the mistake. The knowledge can be a rule of a skill (/home/user/fortress/.claude/skills), an entry of the record (explorations/coordinator/POSITIONS.md and FACTS.md, explorations/fortress-gap-ledger.md), a line of a report or of explorations/coordinator/INDEX.md. Look for the place where it stood at that time; `git log -S` and `git show` tell, since a rule may have been worded otherwise then. If a case is not clear from its line, its conversation is ' + OUT + '/share/<context>.txt.\n\n' +
  'Write ' + OUT + '/needs/' + k.key + '.json: [{"id": "k0001", "pieces": [{"entry": "P-48"} or {"file": "<path in the repository>", "words": "<three words or more that stood there, word for word>"}], "note": ""}], every case once, at most two pieces, the most direct first. If the knowledge was never written down, or if it was no matter of knowledge, leave `pieces` empty and say in `note` what was missing. A piece that was written down only after the mistake is given too. Then run `' + PY + ' hand ' + OUT + ' ' + k.key + '` and correct the file until it prints OK. ' + PLAIN + ' ' + BLIND
const causePrompt = (k) => WHO + '\n\nThe kind ' + kindText(k) + '\n\nFind why it happens. Run `' + PY + ' count ' + OUT + ' > ' + OUT + '/counts-' + k.key + '.md`. Read its part of that file, and the part "any kind" for comparison. Then run `' + PY + ' sample ' + OUT + ' ' + k.key + ' ' + N + '`: it prints up to ' + N + ' cases with what came before, and as many turns with the same kind of request in which nobody marked a mistake. The difference between the two is what you look for. ' + (k.knowledge ? 'The counts and each case also say how near the missing knowledge was: read since the last boot, read before the compaction, unread, or not yet written. ' : '') + 'All cases are in ' + OUT + '/cases.json (`turn` is the message whose answer went wrong), the state in which each message was answered (tokens in the context, model, effort, time of the last boot, documents read since) in ' + OUT + '/turns.json; a script of your own may ask them more.\n\n' +
  'Give at most three causes, the best first, each one that the coordinator, its rules, its tools or the way of working could change. "It did not pay attention" is no cause. If the data show none, give an empty list. ' + PLAIN + '\n' + BLIND
const ATTACKS = [
  { id: 'numbers', how: 'You work with the numbers. Test what each cause predicts, with a script over ' + OUT + '/cases.json and ' + OUT + '/turns.json. Look for a third thing that explains both sides: the month, the model, the kind of request, the length of the curator\'s message, how long they had been at it. Say how large the difference is and whether chance would do as much. Work every number out with a tool.' },
  { id: 'words', how: 'You work with the words. Run `' + PY + ' sample ' + OUT + ' KEY ' + (2 * N) + '` with the key of the kind and read what happened. Look for cases that the cause does not explain, for good moments in which the same cause was at work and nothing went wrong, and for a simpler explanation, also one on the curator\'s side.' },
]
const attackPrompt = (k, cs, a) => WHO + '\n\nThe kind ' + kindText(k) + '\n\nA worker proposes these causes:\n' + cs.map((c, i) => (i + 1) + '. ' + c.cause + '\n   Evidence: ' + c.evidence + '\n   It predicts: ' + c.predicts).join('\n') + '\n\nTry to break each of them. ' + a.how + (k.knowledge ? ' How near the missing knowledge was in each case that was looked up stands in ' + OUT + '/hand/' + k.key + '.json.' : '') + '\n\n' +
  'Verdicts: "stands" if your best attack failed, "falls" if the data deny it or another explanation carries the same facts at least as well, "only a replay can tell" if the data decide neither. ' + PLAIN + '\n' + BLIND
const settle = (vs) => { const v = vs.filter(Boolean); if (v.length < ATTACKS.length) return 'not fully attacked'
  if (v.every(x => x.verdict === 'falls')) return 'fell'
  if (v.some(x => x.verdict === 'falls')) return 'the two attacks disagree'
  return v.some(x => x.verdict !== 'stands') ? 'only a replay can tell' : 'stands' }
// The counts are made again only by the worker that needs them, since the kinds do not wait for one another.
const causesRun = () => pipeline(big,
  (k) => !k.knowledge ? k : agent(needsPrompt(k), opt('needs', 'needs:' + k.key, 'Causes', DONE)).then(r => { if (!r || !r.ok) log('what was in hand is not known for: ' + k.name + (r ? ': ' + r.note : '')); return k }, () => k),
  (k) => agent(causePrompt(k), opt('cause', 'cause:' + k.key, 'Causes', CAUSES)),
  (r, k) => !r ? Promise.reject(new Error('no proposer for ' + k.key)) : !r.causes.length ? { kind: k, causes: [] } : parallel(ATTACKS.map(a => () => agent(attackPrompt(k, r.causes, a), opt(a.id, 'attack:' + k.key + ':' + a.id, 'Causes', VERDICTS)))).then(vs => ({ kind: k,
    causes: r.causes.map((c, i) => { const v = vs.map(x => x && x.verdicts.find(y => y.n === i + 1)); return Object.assign({}, c, { state: settle(v), attacks: v.map((x, j) => ATTACKS[j].id + ': ' + (x ? x.verdict + ', ' + x.why : 'no answer')) }) }) })))
const allKinds = kinds.kinds.map(kindText).join('\n')
const histPrompt = (s) => WHO + ' The study has found these kinds of mistake:\n' + allKinds + '\n\nThe project has studied its mistakes before. Read these files: ' + s.files.join(', ') + '. For each of them: which of the kinds above did it already describe, what did it name as the cause, and what was done against it? A remedy is a sentence in a skill, a tool or hook, or something else. Find the date on which it took effect from git (`git log -S\'words of the rule\' --format=\'%cI %h\' -- <file>` in /home/user/fortress), not from the report.\n\n' +
  'Write ' + OUT + '/history/' + s.id + '.json: {"studies": [{file, date, kinds: [key], cause}], "remedies": [{kind: "<key>", remedy: "<a few words>", form: "sentence in a skill" | "tool or hook" | "other", date: "<UTC time as 2026-11-16T14:20>", file: "<for a sentence in a skill: its path in the repository, else empty>", words: "<a few of its words that stood in it unchanged since then, word for word, else empty>", source: "<the study>"}]}. Only state what the files and git show, and say what you could not find. ' + PLAIN
const heldPrompt = WHO + ' The study has found these kinds of mistake:\n' + allKinds + '\n\nIt now checks what its readers missed. Run `' + PY + ' held ' + OUT + '`: it prints the lines that the coordinator had kept for an analysis like this one, in its own words, with their day. For each line, look in ' + OUT + '/cases.json for the case or cases of that day that it is about (`noticed_ts`), by the curator\'s words and the subject. If there is none, look into the conversation of that day, and say why no reader marked it: ' + OUT + '/contexts.json says when each context opened, and ' + OUT + '/share/<id>.txt is its text. Lines from before the first context, or from a day of which no context was read, do not count.\n\n' +
  'Write ' + OUT + '/history/held.json: {"lines": [{n, day, cases: [ids], why_missed}], "remedies": []}. ' + PLAIN
const [causes, history, held] = await parallel([causesRun,
  () => parallel(STUDIES.map(s => () => agent(histPrompt(s), opt('history', 'history:' + s.id, 'History', HIST)))),
  () => args.history === false ? null : agent(heldPrompt, opt('history', 'held lines', 'History', HELD))])
const found = (causes || []).filter(Boolean)
const lostKinds = big.filter(k => !found.some(f => f.kind.key === k.key)); if (lostKinds.length) log('no answer on the causes of: ' + lostKinds.map(k => k.name).join('; '))

// ---- Page. A barrier: the page needs everything.
phase('Page')
const counted = await agent('Run `' + PY + ' count ' + OUT + (STUDIES.length ? ' ' + OUT + '/history' : '') + ' > ' + OUT + '/counts-all.md; tail -3 ' + OUT + '/counts-all.md`. Say ok if the last lines are counts and no error.', opt('clerk', 'count again', 'Page', DONE))
const material = 'The material, all in ' + OUT + ': cases.json, kinds.json, ' + (counted && counted.ok ? 'counts-all.md' : 'counts.md, made before anyone looked at what was in hand') + ', hand/ (how near the missing knowledge was in each case)' + (STUDIES.length ? ', history/' : '') + '. What the readers found (from the run that read the conversation): ' + JSON.stringify(args.reading || 'not given') + '\n\nThe causes with the attacks on them:\n' + JSON.stringify(found.map(f => ({ kind: f.kind.name, causes: f.causes }))) + '\n\nHeld lines: ' + JSON.stringify(held || 'not checked in this run') + '\nKinds with too few cases for a cause: ' + JSON.stringify(small.map(k => k.name)) + (lostKinds.length ? '\nKinds whose cause nobody looked at, for a fault of the run: ' + JSON.stringify(lostKinds.map(k => k.name)) : '')
const writePrompt = (flags) => WHO + '\n\n' + (flags ? 'You correct two texts in ' + args.report + ', REPORT.md and KINDS.md. A checker found:\n' + JSON.stringify(flags) + '\nFollow each point that the files bear out, and say in `note` which ones you did not take, and why.\n\n' : 'Write two files into ' + args.report + ':\n\n') + material + '\n\n' +
  '**KINDS.md** is one page for the curator, who reads on a phone, often read aloud. At most 350 words. If it does not fit, leave a small kind to the report and say so; do not squeeze the sentences. First each kind that matters, the most frequent first: what happens in it, how often, and in how many of the turns in which it could, one real example with its day and time in UTC, whether the coordinator had the knowledge in hand, could have found it or could not, where that was looked up, the cause in plain words and how sure it is. A cause that fell is not told as one. Then what the rules against it changed, if the data show it. Then which of the readers missed what. Last, which kinds are worth a replay. Lists, no tables. Name nothing by a key or an id.\n\n' +
  '**REPORT.md** is the full record: how it was read, sorted and counted, so that it can be done again; the numbers; for each kind its causes with the attacks and what they left; what the earlier studies had found and what became of their remedies; the limits. Keep apart what the data show, what is inferred and what only a replay could show. Do not leave out a point to keep it short. Its first line is a comment `<!-- ... -->` that says in one or two sentences what the report answers and what it found.\n\n' +
  'The repository is public: quote at most a short phrase of the curator for a case, nothing on their health, home or other people. ' + PLAIN + ' Give back the text of KINDS.md.'
const first = await agent(writePrompt(null), opt('write', 'write the page', 'Page', PAGE))
if (!first) return { stopped: 'no page', kinds: kinds.kinds, found }
const flags = await agent(WHO + '\n\nCheck two texts against their material before the curator reads them: ' + args.report + '/KINDS.md and REPORT.md. ' + material + '\n\nTake every sentence that states a number, an example, a cause or how sure it is, and look it up in the files; run a script where a number needs one. `wrong`: what the files do not bear out, or bear out less firmly than the text says, or a time or an example that belongs to another case. `missing`: what the curator would have to know to judge the result and is not told, such as a context that was not read, a kind that is too small, a difference that chance would explain, a cause that nobody attacked. Report everything that you find, also what seems small.', opt('proof', 'check the page', 'Page', FLAGS))
const last = flags && (flags.wrong.length || flags.missing.length) ? await agent(writePrompt(flags), opt('write', 'correct the page', 'Page', PAGE)) : first
const name = (r) => r.model[0].toUpperCase() + r.model.slice(1) + ', ' + r.effort, by = JSON.stringify({ join: name(ROLE.join) + ', after two sorters', needs: name(ROLE.needs), cause: name(ROLE.cause) + ', after two attacks' })
const marked = await agent('Run `' + PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " sort '" + by + "'`. Give its last line in note; ok if it says 0 faults.", opt('clerk', 'marks', 'Page', DONE))
return { page: (last || first).page, note: (last || first).note, report: args.report, kinds: kinds.kinds.map(k => k.name + ': ' + k.cases), sorted_alike: alike && alike.sorted_alike,
  marks: { sorted: marked ? marked.note : 'not written', then: PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " causes '" + by + "' <this result as a JSON file>" },
  causes: found.flatMap(f => f.causes.map(c => ({ kind: f.kind.name, cause: c.cause, state: c.state, evidence: c.evidence, predicts: c.predicts, attacks: c.attacks, replay: c.replay }))), held: held && { lines: held.lines, found: held.found }, checker: flags ? flags.wrong.length + ' wrong, ' + flags.missing.length + ' missing' : 'the page was not checked' }
