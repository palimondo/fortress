export const meta = {
  name: 'ledger-origins',
  description: 'Which gaps of the ledger the team left and which the revival brought in, by running each row on the team\'s code; how many of our own faults the checks catch; and why the ledger grows',
  phases: [
    { title: 'Origin', detail: 'rows drawn at random, and rows whose test passes on the team\'s code: 20 an agent', model: 'opus' },
    { title: 'Second look', detail: 'blind: in the trial every row, else a fifth, every row called ours and every row called uncovered', model: 'opus' },
    { title: 'Ruling', detail: 'the rows on which the two differ', model: 'claude-fable-5-1' },
    { title: 'Own faults', detail: 'the faults of our rungs and the check that found each, from the list of 25 December and the reviews', model: 'opus' },
    { title: 'Explain', detail: 'one reader against poor code and poor checks; the other explanations are numbers by script', model: 'opus' },
    { title: 'Report', detail: 'the report, then a reader who tries to break it', model: 'opus' },
  ],
}

// args: what draw.py prints: { dir: the study's folder, old: the built team tree, work: a scratch folder, trial: true|false,
//       rows: [{ n, sort, drawn }], batches: [['11','12',...], ...] }
// The judges write into dir/judged/, one file each. tools/numbers.py makes the numbers from these files; this script only counts how often two judges agree.
const A = args, D = A.dir + '/', J = D + 'judged/', P = A.trial ? 'trial-' : ''
// Whose gap it is, which is what the curator asks: the trial and the second look measure agreement on this side.
const SIDE = { T: 'team', H: 'team', N: 'ours', B: 'ours', O: 'ours', M: 'neither', X: 'neither', '?': 'open' }
const ROW = { type: 'object', required: ['n', 'letter', 'ran', 'weight', 'reach', 'seen'], properties: {
  n: { type: 'integer' }, letter: { enum: Object.keys(SIDE) }, uncovered: { type: 'boolean' }, ran: { type: 'boolean' },
  weight: { enum: ['wrong', 'dies', 'refuses', 'accepts', 'words', 'other'] }, reach: { enum: ['plain', 'corner'] },
  leftover: { type: 'boolean' }, by: { type: 'string' }, check: { enum: ['own-test', 'other-path', 'old-new', 'suite', 'merged', 'found', 'none'] },
  open_because: { enum: ['decision', 'order', 'hard', 'unscheduled', 'done'] }, seen: { type: 'string' } } }
const ROWS = { type: 'object', required: ['rows'], properties: { rows: { type: 'array', items: ROW } } }
// Every agent reads this first, or has it as the first paragraph of its brief (origin.md, rungs.md).
const WHAT = `First learn what a gap and a row are, before you open anything of the study: load the \`fortress-repo\` skill, read its parts records.md, "The gap ledger", and tests-writing.md, "How a defect is recorded", and then ${D}evidence/how-the-ledger-came-about.md, "What a gap is, by his words". An open row is a known bug or an open question, so only its repair or its answer closes it. `
const chunk = (xs, k) => Array.from({ length: Math.ceil(xs.length / k) }, (_, i) => xs.slice(i * k, i * k + k))

// Four agents that build or run programs at a time: a gate of our own, since the harness lets eight run.
let free = 4; const queue = []
const lane = async f => { if (free > 0) free--; else await new Promise(go => queue.push(go)); try { return await f() } finally { const go = queue.shift(); go ? go() : free++ } }

// An agent that ends without an answer is asked once more; its file keeps what it had.
const judge = async (rows, name, title, extra) => await judgeOnce(rows, name, title, extra) || judgeOnce(rows, name, title, extra + ' An earlier judge was cut off: look first at what stands in that file.')
const judgeOnce = (rows, name, title, extra) => lane(() => agent(
  `Read your brief and follow it: ${D}tools/origin.md\nFOLDER: ${D}. OLD: ${A.old}. Your own folder: ${A.work}/${name}. Your file: ${J}${name}.jsonl.${extra}\nYour rows, with the script's sorting:\n${rows.map(r => `R-${r.n}: ${r.sort}`).join('\n')}\nReturn every row that stands in your file.`,
  { label: name, phase: title, model: 'opus', effort: 'high', schema: ROWS }))
const judgeAll = async (rows, kind, title, extra) => {
  const got = await parallel(chunk(rows, 20).map((c, i) => () => judge(c, `${P}${kind}-${i + 1}`, title, extra)))
  const byN = new Map(rows.map(r => [r.n, r]))
  return new Map(got.filter(Boolean).flatMap(g => g.rows).filter(r => byN.has(r.n)).map(r => [r.n, r]))
}

const origin = async () => {
  const first = await judgeAll(A.rows, 'first', 'Origin', '')
  // The second judge hears no verdict and no reason. The rows are gathered first, so that no agent is started for a few.
  const again = A.rows.filter((r, k) => first.has(r.n) && (A.trial || 'NBO?'.includes(first.get(r.n).letter) || first.get(r.n).uncovered || (r.drawn && k % 5 === 0)))
  const second = await judgeAll(again, 'second', 'Second look', ` Open no other file of ${J}.`)
  const pairs = again.filter(r => second.has(r.n)).map(r => ({ n: r.n, first: first.get(r.n), second: second.get(r.n) }))
  const differ = pairs.filter(p => p.first.letter !== p.second.letter)
  const ruled = await parallel(chunk(differ, 20).map((c, i) => () => agent(
    `${WHAT}Two judges read the same rows of the gap ledger by the brief ${D}tools/origin.md and differ on their letter. Read the brief, then each row and the ground that each judge names, and rule. ${D}tools/packet.py prints what is on file for a row. Open the code or run a program only where their grounds do not settle it (OLD: ${A.old}; your own folder: ${A.work}/${P}ruling-${i + 1}). Write each row, whole and with the letter that holds, into ${J}${P}ruling-${i + 1}.jsonl, one JSON object a line, with the reason why the other letter does not hold in \`seen\`. Return the same rows.\n${JSON.stringify(c)}`,
    { label: `${P}ruling-${i + 1}`, phase: 'Ruling', model: 'claude-fable-5-1', effort: 'xhigh', schema: ROWS })))
  const settled = new Set(ruled.filter(Boolean).flatMap(r => r.rows).map(r => r.n))
  const same = p => SIDE[p.first.letter] === SIDE[p.second.letter] && p.first.letter !== '?'
  const ours = pairs.filter(p => [p.first, p.second].some(r => SIDE[r.letter] === 'ours'))
  const done = [...first.values()].filter(r => r.open_because === 'done').map(r => r.n)
  return { judged: first.size, to_close: done, lost: A.rows.filter(r => !first.has(r.n)).map(r => r.n),
    // A row without a ruling keeps the first judge's letter in numbers.py, so it is named here and in the report.
    not_ruled: differ.filter(p => !settled.has(p.n)).map(p => p.n),
    twice: pairs.length, agree: pairs.filter(same).length, called_ours_by_one: ours.length, by_both: ours.filter(same).length,
    differ: pairs.filter(p => !same(p)).map(p => `R-${p.n}: ${p.first.letter} or ${p.second.letter}`) }
}

const FAULTS = { type: 'object', required: ['faults', 'left_out'], properties: { faults: { type: 'integer' }, left_out: { type: 'array', items: { type: 'string' } }, trouble: { type: 'string' } } }
const ownFaults = () => parallel(A.batches.map((b, i) => () => agent(
  `Read your brief and follow it: ${D}tools/rungs.md\nFOLDER: ${D}. Your climb batches: ${b.join(' ')}. Your file: ${J}faults-${i + 1}.jsonl. Return the number of faults in it, and the codes of the pool that you left out, each with its reason.`,
  { label: `batches ${b[0]} to ${b[b.length - 1]}`, phase: 'Own faults', model: 'opus', effort: 'high', schema: FAULTS })))

const [looked, counted] = await Promise.all([origin(), ownFaults()])
log(`${looked.judged} rows judged, ${looked.lost.length} lost. Looked at twice: ${looked.twice}, the same side ${looked.agree}. Called ours by one judge: ${looked.called_ours_by_one}, by both: ${looked.by_both}`)
if (A.trial) return { looked, goes_on: looked.lost.length <= 4 && looked.agree >= 0.8 * looked.twice }

const base = `${WHAT}Then read ${D}PLAN.md, sections 1 to 4. \`python3 ${D}tools/numbers.py\` prints the numbers of the run, and its header says how each is made. The judged rows and the faults lie in ${J}, the ledger's flow in ${D}evidence/flow.txt, and what scripts alone can say in ${D}evidence/factors.txt.\n`
const view = await agent(
  `${base}Two explanations of why the gap ledger grows are: "the new code is poor", and "our checks are poor". Try to refute each with these data, and say what is left of it. For the first, look at our own faults for each rung and for each 1,000 changed lines, over the months, by area, and with or without a finished patch, and at the share of the rows opened lately that is ours. For the second, look at what share of our own faults each check finds, what slips through to later batches and for how long, and which check would have shown each one that slipped. Both stand on the same faults, so say also where the data can't tell the two apart. Count with scripts of your own in ${A.work}/view, and keep to what the data can carry: name each interval that is too wide. Name also a cause that section 4 does not list, if the data show one. A cause is something by which the language comes to have more or fewer gaps, or by which we come to know of them. Write your findings, each with its count and how you got it, to ${D}evidence/view.md, and return them in at most 700 words.`,
  { label: 'poor code, poor checks', phase: 'Explain', model: 'opus', effort: 'xhigh' })
const report = await agent(`${base}A reader tried to refute that the new code is poor, and that our checks are:\n${view || 'no answer; say so in the report'}\n\nThe judges: ${JSON.stringify(looked)}. A row in `not_ruled` has only the first judge's letter, though the second judge gave another: say how many there are. The counters of our own faults: ${JSON.stringify(counted)}.\n\nWrite the report for the curator, an experienced programmer who reads on a phone and is not in the details: ${D}SUMMARY.md, with Bash (\`cat > FILE <<'EOF'\`), plain short sentences, lists and no wide tables. First what the ledger's own flow says to his "still opening more rows than we are closing", from section 1 of the plan and today's flow.txt. Then the answers: what fraction is the revival's, in its three parts; how many rows are uncovered, said by itself, since such a program did run before us; whether new code or checks are to blame; and what else makes the ledger grow; each with its number, its interval and one example that he can picture. Say it apart for the rows that a run settles and those that stand on reading, and for the open and the fixed. The numbers count rows, not gaps: say so where it matters. Then the readings that section 4 of the plan fixed before the run, each shown, not shown or mixed, with its number: numbers.py gives them, and a mixed one stays mixed. Then what to change in how we work, only where a number asks for it, with the gain that the number promises. A change mends gaps, or keeps them from coming; one that only makes the count smaller is none. Then the rows to close, since a judge saw them gone on main. Then the limits.`,
  { label: 'report', phase: 'Report', model: 'opus', effort: 'xhigh' })
const critic = await agent(`${WHAT}Then read ${D}SUMMARY.md, then hold every claim of it against ${D}evidence/, ${J} and \`python3 ${D}tools/numbers.py\`. Find each sentence that says more than its number shows, each interval left out, each other explanation that the data allow, and what the study has not looked at. Open three rows of each letter and check their verdict yourself by ${D}tools/origin.md (OLD: ${A.old}; your folder: ${A.work}/critic). Mend the report's sentences where you are sure, and list the rest under "What a second reader doubts". Then commit the folder ${D} by its path and push, by the \`fortress-repo\` skill, references/committing.md. Return what you changed, what you doubt, and the commit.`,
  { label: 'second reader', phase: 'Report', model: 'claude-fable-5-1', effort: 'xhigh' })
return { looked, counted, report, critic }
