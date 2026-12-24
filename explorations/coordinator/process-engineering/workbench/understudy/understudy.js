export const meta = {
  name: 'understudy',
  description: 'Understudy: how the curator questions and weighs, drawn from their own messages and tested on messages that were kept back',
  phases: [
    { title: 'Keep back', detail: 'plain code cuts the passages and keeps whole contexts back for the tests' },
    { title: 'Read', detail: 'the open passages, each batch followed by a checker' },
    { title: 'Model', detail: 'three writers, three judges, one text' },
    { title: 'Test A', detail: 'what would the curator ask or choose here?' },
    { title: 'Revise', detail: 'on the misses of test A' },
    { title: 'Test B', detail: 'other moments, nothing changed afterwards' },
    { title: 'Page', detail: 'for the curator' },
  ],
}
// args: { out, tool, report, home, run, today: [files], a, b, open, batch?, testBatch?, roles? }
//   out, tool   as in ../reading/read.js, whose run has filled <out>/questions.json
//   today       what the coordinator has now: the curator's profile and the parts of its skill on their role
//   a, b, open  how many passages of each at most; a context goes whole to the readers or to one of the tests
//   home, run   as in read.js, for the marks
// "Start with medium, the default" for both models (effort); Sonnet at high where it judges, since effort buys it much (card, p. 223, 226).
const ROLE = Object.assign({
  read: { model: 'sonnet', effort: 'medium' },        // one batch, one task, the quotes checked by a script: "well-scoped ... data analysis" (choosing-a-model)
  check: { model: 'opus', effort: 'medium' },         // words put into somebody's mouth: "nuanced understanding" (choosing-a-model)
  model: { model: 'opus', effort: 'medium' },
  join: { model: 'opus', effort: 'medium' },
  judge: { model: 'sonnet', effort: 'high' },         // another model than the writers (card, p. 120)
  guess: { model: 'opus', effort: 'medium' },         // the model that would use the text, at its default
  // Compares short texts of Opus's, so another model. The documentation leaves it open whether it is good enough: test A is graded
  // twice, and the agreement counted.
  grade: { model: 'sonnet', effort: 'medium' },
  grade2: { model: 'opus', effort: 'medium' },
  write: { model: 'opus', effort: 'medium' },
  clerk: { model: 'sonnet', effort: 'low' },          // low: "Simpler tasks ... such as subagents" (effort)
}, (args && args.roles) || {})
if (!args || !args.out || !args.tool || !args.report || !args.home || !args.run || !Array.isArray(args.today)) throw new Error('args needs out, tool, report, home, run and today')
const OUT = args.out, PY = 'python3 -I ' + args.tool, B = args.batch || 16, TB = args.testBatch || 10   // each agent costs about 69K tokens before it reads anything: few and larger batches
const chunk = (xs, n) => xs.reduce((r, x, i) => { if (i % n === 0) r.push([]); r[r.length - 1].push(x); return r }, [])
const opt = (role, label, phase, schema) => Object.assign({ label: label, phase: phase, model: ROLE[role].model, effort: ROLE[role].effort }, schema ? { schema: schema } : {})

const WHO = 'The curator directs the revival of the Fortress programming language. The coordinator is the Claude session that talks to them, plans the work and briefs other agents. Say "they" of the curator.'
const TEXT = 'A line that starts with "\u00a7" is a script\'s: whose words follow ("curator", "coordinator"), or what the coordinator did ("work"); then an id, and the time since that stretch opened.'
const AIM = ' Before the curator decides something, they ask the coordinator a run of questions, and they drop some ways for reasons of their own. The aim is that the coordinator asks those questions first, and does the work that they lead to, before a thing reaches the curator.'
const HONEST = 'The curator dislikes nothing more than words put into their mouth. A quote is word for word. What you infer you mark as your reading. Write nothing on politics, their health, home or other people. Read only the files named here; change and delete nothing but the file that you are asked to write.'
const PLAIN = 'Write plain short sentences, one word for one thing, no label that you coined.'

const DONE = { type: 'object', required: ['ok', 'note'], properties: { ok: { type: 'boolean' }, note: { type: 'string', description: 'what failed, what you assumed, what you did not read; empty if nothing' } } }
const IDS = { type: 'array', items: { type: 'string' } }
const CUTS = { type: 'object', required: ['open', 'A', 'B', 'left_out'], properties: { open: IDS, A: IDS, B: IDS, left_out: { type: 'object', additionalProperties: true } } }
const VOTE = { type: 'object', required: ['best', 'why', 'take_over'], properties: { best: { type: 'string', enum: ['order', 'triggers', 'refusals'] }, why: { type: 'string' }, take_over: { type: 'array', items: { type: 'string', description: 'a point of another draft that the best one lacks' } } } }
const GUESS = { type: 'object', required: ['answers'], properties: { answers: { type: 'array', items: { type: 'object', required: ['id', 'guesses'], properties: { id: { type: 'string' }, guesses: { type: 'array', items: { type: 'string' }, description: 'up to three, the likeliest first, each one plain sentence: what the curator asks, objects or chooses' } } } } } }
const MARK = { type: 'integer', enum: [0, 1, 2] }
const GRADE = { type: 'object', required: ['grades'], properties: { grades: { type: 'array', items: { type: 'object', required: ['id', 'X', 'Y', 'Z', 'spared'], properties: { id: { type: 'string' }, X: MARK, Y: MARK, Z: MARK,
  spared: { type: 'array', items: { type: 'string', enum: ['X', 'Y', 'Z'] }, description: 'the lists that, acted on beforehand, would have made the curator\'s message needless' } } } } } }
const PAGE = { type: 'object', required: ['page', 'note'], properties: { page: { type: 'string' }, note: { type: 'string' } } }

phase('Keep back')
const cuts = await agent('Run `' + PY + ' episodes ' + OUT + ' ' + args.a + ' ' + args.b + ' ' + args.open + '` and give back the JSON line that it prints, unchanged. Open none of the files that it writes.', opt('clerk', 'cut and keep back', 'Keep back', CUTS))
if (!cuts || !cuts.open.length || !cuts.A.length) return { stopped: 'too few passages', cuts }
log(cuts.open.length + ' passages to read, ' + cuts.A.length + ' and ' + cuts.B.length + ' kept back for the two tests; left out for the limits: ' + JSON.stringify(cuts.left_out))

// ---- Read. No barrier: each batch goes on by itself to its checker.
const LINE = '{"id": "<the message\'s id, its first eight digits or all>", "quote": "<at most 30 words of theirs>", "asks": "<the question or the move, in one plain sentence>", "when": "<what in the situation set it off>", "then": "<what they did with the answer, or told the coordinator to do; empty if the passage does not show it>", "drops": "<the way that fell, and the reason that they gave; empty if none>", "reading": "<what you infer beyond their words; empty if nothing>"}'
const files = (ids, d) => ids.map(x => OUT + '/' + d + '/' + x + '.txt').join(', ')
const read = await pipeline(chunk(cuts.open, B),
  (ids, _, i) => agent(WHO + AIM + '\n\nRead these passages of the conversation: ' + files(ids, 'open') + '. ' + TEXT + ' In each, find every question that the curator asks about the work or the way it is done, and every place where they weigh, choose or refuse. Keep the order in which they come, since the order matters.\n\nWrite ' + OUT + '/moves/' + i + '.json, a list of entries ' + LINE + '. Then run `' + PY + ' quotes ' + OUT + ' ' + OUT + '/moves/' + i + '.json` and correct the file until it prints OK.\n\n' + HONEST + ' ' + PLAIN, opt('read', 'read:' + i, 'Read', DONE)),
  (r, ids, i) => r && r.ok ? agent(WHO + AIM + '\n\nA reader drew the entries of ' + OUT + '/moves/' + i + '.json from these passages: ' + files(ids, 'open') + '. You decide what stands, by the words. Hold every field of every entry against its passage: does `asks` say what they asked, no more and no less; is a reason theirs or the coordinator\'s; is it a question or a choice at all? What is inferred belongs into `reading`. Go through the passages once more for questions without an entry.\n\nWrite what stands to ' + OUT + '/moves-checked/' + i + '.json in the same form, and run `' + PY + ' quotes ' + OUT + ' ' + OUT + '/moves-checked/' + i + '.json` until it prints OK.\n\n' + HONEST, opt('check', 'check:' + i, 'Read', DONE)) : null)
const good = read.filter(r => r && r.ok).length
if (good < read.length) log((read.length - good) + ' of ' + read.length + ' batches did not come through')
if (!good) return { stopped: 'no batch was read' }

// ---- Model. Barriers: a writer needs all entries, a judge all three drafts.
phase('Model')
const ANGLES = { order: 'the order: which question comes first, what follows on which answer, and where they stop', triggers: 'the occasions: which sign in a message or a plan of the coordinator sets off which question', refusals: 'what makes a way fall, what makes them choose, and what they accept without a question' }
const FORM = 'The text tells the coordinator what to ask itself, and what work to do on the answer, before it brings something to the curator. At most 6000 characters, checked with `wc -m`; if it does not fit, leave out the rarest entry and do not squeeze the others. Each entry has the occasion, the question, what to do with the answer, and one real case (message id and a few words of theirs). It ends with what it does not settle: where the curator decided by a judgement that no question here covers.'
const drafts = await parallel(Object.keys(ANGLES).map(k => () => agent(WHO + AIM + '\n\nThe files in ' + OUT + '/moves-checked/ hold what the curator asked and weighed, each with their words. Read all of them whole, with the Read tool and allow_large. Find the few questions and rules that explain most of them. Your angle is ' + ANGLES[k] + '.\n\nWrite ' + OUT + '/model/' + k + '.md. ' + FORM + ' Say for each entry in how many passages it shows, counted with a tool, and leave out what shows only once.\n\n' + HONEST + ' ' + PLAIN, opt('model', 'draft:' + k, 'Model', DONE))))
const have = Object.keys(ANGLES).filter((k, i) => drafts[i] && drafts[i].ok).map(k => k + '.md')
if (!have.length) return { stopped: 'no draft' }
if (have.length < 3) log('drafts that came through: ' + have.join(', '))
const LENS = ['Judge by one thing: are the entries true to the curator? Look up at least ten of the cases of each draft among the entries.', 'Judge by one thing: could the coordinator use it? Take five entries of moves-checked that you pick yourself, and see for each draft whether it would have led the coordinator to the curator\'s question.', 'Judge by one thing: what does it say that a careful colleague would not do without it? Set aside what anybody would ask, and see what is left of each draft.']
const votes = (await parallel(LENS.map((l, i) => () => agent(WHO + AIM + '\n\nDrafts of one text stand in ' + OUT + '/model/: ' + have.join(', ') + '. They rest on the entries in ' + OUT + '/moves-checked/. ' + l + ' Say which draft is the best base, and what the others have that it lacks.\n\n' + HONEST, opt('judge', 'judge:' + (i + 1), 'Model', VOTE))))).filter(Boolean)
const one = await agent(WHO + AIM + '\n\nMake one text of the drafts in ' + OUT + '/model/ (' + have.join(', ') + '). Three judges, each with one question of their own, say: ' + JSON.stringify(votes) + '\n\nWrite ' + OUT + '/model/model-1.md. ' + FORM + '\n\n' + HONEST + ' ' + PLAIN, opt('join', 'one text', 'Model', DONE))
if (!one || !one.ok) return { stopped: 'no single text', votes }

// ---- The test: three agents for each batch, then a grader who hears neither whose lists these are nor that the study made one of them.
const LAB = ['X', 'Y', 'Z'], CONDS = ['nothing', 'today', 'model'], ORD = [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [2, 1, 0], [1, 0, 2]]
const guessesOf = (g, id) => ((g || { answers: [] }).answers.find(a => a.id === id) || {}).guesses
const test = async (name, ids, model, graders) => {
  const P = 'Test ' + name
  const given = { nothing: '', today: '\n\nFirst read these, on the curator: ' + args.today.join('; ') + '.', model: '\n\nFirst read this, on the curator: ' + model + '.' }
  const rows = await pipeline(chunk(ids, TB),
    (b, _, i) => parallel(CONDS.map(c => () => agent(WHO + given[c] + '\n\nEach of these files shows a moment of the conversation, up to the point where the curator writes next: ' + files(b, 'situations') + '. ' + TEXT + ' For each one: what does the curator ask, object or choose next? Give up to three guesses, the likeliest first, as definite as you can: not "asks for more detail" but the question itself. Open no other file.', opt('guess', 'guess ' + name + ':' + i + ':' + c, P, GUESS)))),
    async (gs, b, i) => {
      const list = b.map((id, j) => { const o = ORD[(i + j) % ORD.length]; return { id, o, text: LAB.map((l, n) => l + ': ' + (guessesOf(gs[o[n]], id) || ['(no answer)']).join(' / ')).join('\n') } })
      const ask = WHO + '\n\nThree people read some moments of the conversation and guessed what the curator would write next. Read what the curator did write: ' + files(b, 'kept-back') + '. Give each list the grade of its best guess: 2 if it is the question, objection or choice that the curator made; 1 if it goes for the same point from another side; 0 for anything else, and for a guess so vague that it fits every message.\n\n' + list.map(x => x.id + '\n' + x.text).join('\n\n')
      const g = await parallel(graders.map((r, n) => () => agent(ask, { label: 'grade ' + name + ':' + i + (n ? ':second' : ''), phase: P, model: r.model, effort: r.effort, schema: GRADE })))
      if (!g[0]) return null
      return list.map(x => { const s = {}, y = g[0].grades.find(q => q.id === x.id); if (!y) return null
        LAB.forEach((l, n) => { s[CONDS[x.o[n]]] = { score: y[l], spared: y.spared.includes(l) } })
        const z = g[1] && g[1].grades.find(q => q.id === x.id)
        return { id: x.id, s, same: z ? LAB.filter(l => z[l] === y[l]).length : null, model: guessesOf(gs[2], x.id) } })
    })
  const all = rows.filter(Boolean).flat().filter(Boolean), sum = {}
  CONDS.forEach(c => { sum[c] = { met: all.filter(r => r.s[c].score === 2).length, near: all.filter(r => r.s[c].score === 1).length, spared: all.filter(r => r.s[c].spared).length } })
  const twice = all.filter(r => r.same !== null)
  if (twice.length) sum.graders_alike = Math.round(100 * twice.reduce((a, r) => a + r.same, 0) / (3 * twice.length)) / 100
  log(P + ', ' + all.length + ' of ' + ids.length + ' moments: ' + CONDS.map(c => c + ' ' + sum[c].met + ' met, ' + sum[c].near + ' near').join('; ') + (twice.length ? '; the graders alike in ' + Math.round(100 * sum.graders_alike) + ' %' : ''))
  return { of: all.length, sum, misses: all.filter(r => r.s.model.score < 2) }
}
const A = await test('A', cuts.A, OUT + '/model/model-1.md', [ROLE.grade, ROLE.grade2].filter(Boolean))

phase('Revise')
const M = A.misses.slice(0, 25); if (A.misses.length > M.length) log('the reviser sees 25 of ' + A.misses.length + ' misses')
const two = M.length ? await agent(WHO + AIM + '\n\n' + OUT + '/model/model-1.md should let the coordinator foresee what the curator asks. These are the moments of a test in which its guesses were graded below 2 (0 to 2): ' + JSON.stringify(M.map(m => ({ id: m.id, guessed: m.model, with_nothing: m.s.nothing.score, with_what_we_have_today: m.s.today.score, with_this_text: m.s.model.score }))) + '. For each, the moment is ' + OUT + '/situations/<id>.txt, and what the curator wrote ' + OUT + '/kept-back/<id>.txt. The entries that the text was made from are in ' + OUT + '/moves-checked/.\n\nFind what the misses share, and change the text where that helps in other moments too. Do not add an entry for a single miss. Strike an entry that led astray. Write ' + OUT + '/model/model-2.md. ' + FORM + '\n\n' + HONEST + ' ' + PLAIN, opt('join', 'revise', 'Revise', DONE)) : null
const final = OUT + '/model/' + (two && two.ok ? 'model-2.md' : 'model-1.md')
// Where the two graders parted often, both grade test B too.
const T2 = cuts.B.length ? await test('B', cuts.B, final, A.sum.graders_alike !== undefined && A.sum.graders_alike < 0.85 ? [ROLE.grade, ROLE.grade2] : [ROLE.grade]) : null

phase('Page')
const res = { test_A_first_text: { of: A.of, ...A.sum }, test_B_final_text: T2 && { of: T2.of, ...T2.sum } }
const page = await agent(WHO + AIM + '\n\nThe study is done. The text is ' + final + '. Copy it to ' + args.report + '/MODEL.md, and hold each of its cases once more against ' + OUT + '/moves-checked/. The tests: ' + JSON.stringify(res) + '. "nothing" is a worker with the moment alone, "today" one with what the coordinator has now, "model" one with the new text; "met" is the same question or choice, "near" the same point from another side, "spared" a message that the curator would not have had to write; "graders_alike" is how often two graders gave the same grade. With so few moments, a difference of two or three may be chance: say so. What "today" holds was written with knowledge of the contexts kept back, so it may look better than it is.\n\n' +
  'Write two files into ' + args.report + '. REPORT.md is the full record, so that it can be done again; its first line is a comment `<!-- ... -->` that says what it answers and what it found. PAGE.md is for the curator, who reads on a phone, often read aloud: at most 350 words, lists and no tables; if it does not fit, leave a small point to the report and do not squeeze the sentences. It says which questions they ask most, in their order, each with one real example (day and time in UTC, from `ts` in ' + OUT + '/questions.json); what makes a way fall; how well the text foresaw them, against without it; and what it cannot foresee. The repository is public.\n\n' + HONEST + ' ' + PLAIN + ' Give back the text of PAGE.md.', opt('write', 'write the page', 'Page', PAGE))
const name = (r) => r.model[0].toUpperCase() + r.model.slice(1) + ', ' + r.effort
const marked = await agent('Run `' + PY + ' marks ' + OUT + ' ' + args.home + ' ' + args.run + " moves '" + JSON.stringify({ check: name(ROLE.check) + ', checker', script: 'study.py' }) + "'`. Give its last line in note; ok if it says 0 faults.", opt('clerk', 'marks', 'Page', DONE))
return { page: page && page.page, marks: marked ? marked.note : 'not written', note: page && page.note, model: final, report: args.report, passages: { open: cuts.open.length, A: cuts.A.length, B: cuts.B.length, left_out: cuts.left_out }, tests: res }
