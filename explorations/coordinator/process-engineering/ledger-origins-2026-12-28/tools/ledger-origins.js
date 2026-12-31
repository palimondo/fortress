export const meta = {
  name: 'ledger-origins',
  description: 'Is our way of working too loose? For each gap of the ledger: a bug of ours, a bug of the team\'s or a missing thing, and who worked right beside it and left it. First a pilot in two rounds of 40 rows, judged by Sonnet and by Opus',
  phases: [
    { title: 'Judge', detail: '20 rows an agent; in the pilot each row by Sonnet and by Opus, neither seeing the other' },
    { title: 'Our own faults', detail: 'the faults of our rungs and the check that found each, from the list of 25 December and the reviews', model: 'opus' },
    { title: 'Report', detail: 'a reader who tries to refute, the report, and a fresh reader who tries to break it', model: 'opus' },
  ],
}

// args: what draw.py prints: { dir: the study's folder, old: the built original tree, work: a scratch folder, round: 'second'|'whole',
//       models: ['sonnet', 'opus'] in the pilot, else the one that the pilot bore out, rows: [{ n, sort, beside: [commit, ...] }],
//       in the pilot also owed: rows of the first round, with the commits that Opus had left out there, and first_round: rounds.py's table of it,
//       in the whole run batches: [['11','12',...], ...] }
// The judges write into dir/judged/, one file each. tools/numbers.py makes the numbers from these files, and tools/rounds.py the pilot's table.
const A = args, D = A.dir + '/', J = D + 'judged/'
const MODELS = { sonnet: 'claude-sonnet-5-6', opus: 'claude-opus-5-6' }
const WHOSE = { enum: ['theirs', 'ours'] }
const BESIDE = { type: 'array', items: { type: 'object', required: ['commit', 'how', 'why'], properties: { commit: { type: 'string' }, how: { enum: ['kept', 'missed', 'elsewhere'] }, briefed: { type: 'boolean' }, why: { type: 'string' } } } }
const ROW = { type: 'object', required: ['n', 'kind', 'seen', 'beside'], properties: {
  n: { type: 'integer' }, kind: { enum: ['bug', 'missing', 'aside'] }, whose: WHOSE, seen: { type: 'string' }, beside: BESIDE,
  check: { enum: ['found', 'own-test', 'other-path', 'old-new', 'suite', 'merged', 'none'] },
  open_because: { enum: ['decision', 'order', 'hard', 'unplanned', 'done'] }, leftover: { type: 'boolean' } } }
const OWED = { type: 'object', required: ['rows'], properties: { rows: { type: 'array', items: { type: 'object', required: ['n', 'beside'], properties: { n: { type: 'integer' }, beside: BESIDE } } } } }
const ROWS = { type: 'object', required: ['rows'], properties: { rows: { type: 'array', items: ROW } } }
const chunk = (xs, k) => Array.from({ length: Math.ceil(xs.length / k) }, (_, i) => xs.slice(i * k, i * k + k))

// Four agents that build or run programs at a time: a gate of our own, since the harness lets eight run.
let free = 4; const queue = []
const lane = async f => { if (free > 0) free--; else await new Promise(go => queue.push(go)); try { return await f() } finally { const go = queue.shift(); go ? go() : free++ } }

const brief = name => `Read your brief and follow it: ${D}tools/origin.md\nFOLDER: ${D}. OLD: ${A.old}. MY, your own folder: ${A.work}/${name}. Your file: ${J}${name}.jsonl. Open no other file of ${J}.`
const judgeOnce = (rows, name, model, extra) => lane(() => agent(
  `${brief(name)}${extra}\nYour rows, with what a script saw when it ran their tests on the original code:\n${rows.map(r => `R-${r.n}: ${r.sort}`).join('\n')}\nReturn every row that stands in your file.`,
  { label: name, phase: 'Judge', model: MODELS[model], effort: 'high', schema: ROWS }))
// An agent that ends without an answer is asked once more; its file keeps what it had.
const judge = async (rows, name, model) => await judgeOnce(rows, name, model, '') || judgeOnce(rows, name, model, ' An earlier judge was cut off: look first at what stands in your file.')
// The packet lists the commits that worked beside a row. Whichever the answer leaves out are asked for once more, by themselves.
const short = c => c.slice(0, 7)
const lacking = (listed, r) => listed.filter(c => !r.beside.some(x => short(x.commit) === short(c)))
const askAgain = async (owed, prefix, model) => (await parallel(chunk(owed, 20).map((c, i) => () => lane(() => { const name = `${prefix}-${model}-again-${i + 1}`; return agent(
  `${brief(name)}\nThese rows have their verdict already, by another judge, who left out some of the commits that the packet lists. Answer only for these commits, by what the brief says under "Did we work beside it and leave it?". So a line of your file holds only \`n\` and \`beside\`, with an object for each commit named here.\nYour rows:\n${c.map(r => `R-${r.n}: ${r.beside.join(', ')}`).join('\n')}\nReturn every line that stands in your file.`,
  { label: name, phase: 'Judge', model: MODELS[model], effort: 'high', schema: OWED }) })))).filter(Boolean).flatMap(g => g.rows)
const judgeAll = async (kind, model) => {
  const got = await parallel(chunk(A.rows, 20).map((c, i) => () => judge(c, `${kind}-${model}-${i + 1}`, model)))
  const listed = new Map(A.rows.map(r => [r.n, r.beside])), first = new Map(got.filter(Boolean).flatMap(g => g.rows).filter(r => listed.has(r.n)).map(r => [r.n, r]))
  const owed = [...first.values()].map(r => ({ n: r.n, beside: lacking(listed.get(r.n), r) })).filter(r => r.beside.length)
  const rows = new Map(first)
  for (const x of await askAgain(owed, kind, model)) if (rows.has(x.n)) rows.set(x.n, { ...rows.get(x.n), beside: [...rows.get(x.n).beside, ...x.beside] })
  const still = [...rows.values()].flatMap(r => lacking(listed.get(r.n), r).map(c => `R-${r.n}: ${c}`))
  return { first, rows, asked_again_for: owed.reduce((k, r) => k + r.beside.length, 0), no_answer: still }
}
const lost = got => A.rows.filter(r => !got.has(r.n)).map(r => r.n)

if (A.round === 'second') {
  const [S, O, late] = await Promise.all([judgeAll('second', 'sonnet'), judgeAll('second', 'opus'), askAgain(A.owed, 'pilot', 'opus')])
  const s = S.first, o = O.first, verdict = r => r.kind === 'missing' ? 'missing' : `${r.kind} of ${r.whose || '?'}`
  const left = r => r.beside.filter(x => x.how !== 'elsewhere').map(x => `${short(x.commit)} ${x.how}`).sort().join(', ')
  const two = A.rows.map(r => r.n).filter(n => s.has(n) && o.has(n)), alike = f => two.filter(n => f(s.get(n)) === f(o.get(n)))
  const same = alike(verdict), tally = m => two.reduce((t, n) => { const v = verdict(m.get(n)); return { ...t, [v]: (t[v] || 0) + 1 } }, {})
  const listed = A.rows.filter(r => two.includes(r.n)), all = listed.reduce((k, r) => k + r.beside.length, 0), answered = m => `${all - listed.reduce((k, r) => k + lacking(r.beside, m.get(r.n)).length, 0)} of ${all}`
  const field = k => { const x = two.filter(n => s.get(n)[k] !== undefined && o.get(n)[k] !== undefined); return `${x.filter(n => s.get(n)[k] === o.get(n)[k]).length} of ${x.length}` }
  const now = { 'judged by both': two.length, 'the same verdict': same.length, 'the same on who left it': alike(left).length, 'Sonnet said': tally(s), 'Opus said': tally(o),
    'listed commits that Sonnet answered for at once': answered(s), 'listed commits that Opus answered for at once': answered(o) }
  log(`${two.length} rows judged by both, the same verdict on ${same.length}, the same on who left it for ${alike(left).length}`)
  return { rounds: Object.fromEntries(Object.keys(now).map(k => [k, { first: A.first_round[k], second: now[k] }])),
    lost: { sonnet: lost(s), opus: lost(o) }, no_answer_for: { sonnet: S.no_answer, opus: O.no_answer }, late_answers_for_the_first_round: `${late.reduce((k, r) => k + r.beside.length, 0)} of ${A.owed.reduce((k, r) => k + r.beside.length, 0)}`,
    the_same_otherwise: { check: field('check'), open_because: field('open_because'), leftover: field('leftover') },
    differ: two.filter(n => !same.includes(n)).map(n => ({ n, sonnet: `${verdict(s.get(n))}: ${s.get(n).seen}`, opus: `${verdict(o.get(n))}: ${o.get(n).seen}` })),
    differ_on_who_left_it: two.filter(n => left(s.get(n)) !== left(o.get(n))).map(n => ({ n, sonnet: S.rows.get(n).beside, opus: O.rows.get(n).beside })) }
}

const FAULTS = { type: 'object', required: ['faults', 'left_out'], properties: { faults: { type: 'integer' }, left_out: { type: 'array', items: { type: 'string' } }, trouble: { type: 'string' } } }
const [whole, counted] = await Promise.all([judgeAll('whole', A.models[0]), parallel(A.batches.map((b, i) => () => agent(
  `Read your brief and follow it: ${D}tools/rungs.md\nFOLDER: ${D}. Your climb batches: ${b.join(' ')}. Your file: ${J}faults-${i + 1}.jsonl. Return the number of faults in it, and the codes of the pool that you left out, each with its reason.`,
  { label: `batches ${b[0]} to ${b[b.length - 1]}`, phase: 'Our own faults', model: MODELS.opus, effort: 'high', schema: FAULTS })))])
const judged = whole.rows, looked = { judged: judged.size, lost: lost(judged), commits_that_nobody_answered_for: whole.no_answer, to_close: [...judged.values()].filter(r => r.open_because === 'done').map(r => r.n) }
log(`${looked.judged} rows judged, ${looked.lost.length} lost`)

const WHY = 'What the study is for: the curator wants to know if our way of working is too loose, and where he has to constrain it, so that there are fewer bugs before the work on speed begins. His rule for whose bug it is: "We wrote it, it has a bug in it, it\'s ours." And: "Theirs is only bug in the original code." A missing thing, which nobody has built yet, is counted by itself. Offer no excuse for a bug of ours.'
const base = `First learn what a gap and a row are: load the \`fortress-repo\` skill and read its part records.md, "The gap ledger". ${WHY}\nThen read ${D}PLAN.md, sections 1 to 4. \`python3 ${D}tools/numbers.py\` prints the numbers of the run, and its header says how each is made. The judged rows and the faults lie in ${J}, the ledger's flow in ${D}evidence/flow.txt, and what scripts alone can say in ${D}evidence/factors.txt.\n`
const view = await agent(
  `${base}Follow the bugs of ours, and the known rows that somebody worked beside and left, through the steps of our work: the planning and the briefing of a rung, the rung's worker, its skeptic, the judge, the merge and its review, the gate, the review after the landing (explorations/coordinator/climb-batch-workflow.md says what each does). For each step, say how much passed it that it could have stopped, how much it did stop, and how both changed over the months; and for the rungs with a finished patch and those without. Then try to refute what you found: could the numbers come from something else, such as harder looking, or rungs of another size? Then name the constraints that would have stopped the most, each with the number of bugs or rows that it would have stopped, by counting the cases one by one, and with what it would cost the work. Say which rule existed already and was not followed, since another rule does not help there. Count with scripts of your own in ${A.work}/view, and keep to what the data can carry: name each interval that is too wide. Write your findings, each with its count and how you got it, to ${D}evidence/view.md, and return them in at most 900 words.`,
  { label: 'where our work lets bugs through', phase: 'Report', model: MODELS.opus, effort: 'xhigh' })
const report = await agent(`${base}A reader followed the bugs of ours through the steps of our work:\n${view || 'no answer; say so in the report'}\n\nThe judges: ${JSON.stringify(looked)}. The counters of our own faults: ${JSON.stringify(counted)}. How far the judges' model can be trusted: ${D}evidence/pilot-of-the-judges.md.\n\nWrite the report for the curator, an experienced programmer who reads on a phone and is not in the details: ${D}SUMMARY.md, with Bash (\`cat > FILE <<'EOF'\`), plain short sentences, lists and no wide tables. First the answer to what the study is for: is our way of working too loose, at which step, how much passed there, and which constraint would have stopped it, each with its number. Then what the ledger holds: bugs of ours, bugs of the team's, missing things, and wrong tests, tools or texts, for the open rows and for the closed ones, each with one example that he can picture. Then, under a heading of its own, the rows that somebody of ours worked beside and left: how many were kept with a reason and how many were missed, and of the missed ones how many had the row in their briefing, which is the worker's failure, and how many had not, which is the planner's. List these rows. A commit that a judge calls "elsewhere" didn't work at the place, and is no such case. Then why the ledger still grows, by the readings that section 4 of the plan fixed before the run, each shown, not shown or mixed, with its number: numbers.py gives them, and a mixed one stays mixed. The numbers count rows, not gaps: say so where it matters. A constraint mends gaps, or keeps them from coming; one that only makes the count smaller is none. Then the rows to close, since a judge saw them gone on main. Then the limits.`,
  { label: 'report', phase: 'Report', model: MODELS.opus, effort: 'xhigh' })
const checked = await agent(`${base}You made nothing of this study. Draw 20 of the judged rows at random with a script, take their numbers alone, and judge them yourself by ${D}tools/origin.md (OLD: ${A.old}; your folder: ${A.work}/checker) before you look at what the judges said. Then read ${D}SUMMARY.md, put your share of other answers into it as the judges' rate of error, and hold every claim of it against ${D}evidence/, ${J} and the numbers. Take five of the rows that the report calls missed, and see for yourself if that commit worked at the place and if the row was on file. Find each sentence that says more than its number shows, each interval left out, each other explanation that the data allow, and what the study has not looked at. Mend the report's sentences where you are sure, and list the rest under "What a second reader doubts". Then commit the folder ${D} by its path and push, by the \`fortress-repo\` skill, references/committing.md. Return what you changed, what you doubt, on which rows you differ from the judges, and the commit.`,
  { label: 'fresh reader', phase: 'Report', model: MODELS.opus, effort: 'xhigh' })
return { looked, counted, report, checked }
