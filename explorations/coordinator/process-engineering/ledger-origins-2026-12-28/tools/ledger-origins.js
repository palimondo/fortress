export const meta = {
  name: 'ledger-origins',
  description: 'Which gaps of the ledger the team left and which the revival brought in, by running each row on the team\'s code; how many of our own faults the checks catch; and why the ledger grows',
  phases: [
    { title: 'Origin', detail: 'rows drawn at random, and rows whose test passes on the team\'s code: 20 an agent', model: 'opus' },
    { title: 'Second look', detail: 'blind: in the trial every row, else a fifth and every row called ours', model: 'opus' },
    { title: 'Ruling', detail: 'the rows on which the two differ', model: 'claude-fable-5-1' },
    { title: 'Own faults', detail: 'the faults of our rungs and the check that found each, from the list of 25 December and the reviews', model: 'opus' },
    { title: 'Explain', detail: 'two readers, each against one explanation', model: 'opus' },
    { title: 'Report', detail: 'the report, then a reader who tries to break it', model: 'opus' },
  ],
}

// args: what draw.py prints: { dir: the study's folder, old: the built team tree, work: a scratch folder, trial: true|false,
//       rows: [{ n, sort, drawn }], batches: [['11','12',...], ...] }
// The judges write into dir/judged/, one file each. tools/numbers.py makes the numbers from these files; this script only counts how often two judges agree.
const A = args, D = A.dir + '/', J = D + 'judged/', P = A.trial ? 'trial-' : ''
const LETTERS = ['T', 'H', 'N', 'B', 'M', 'X', '?']
const SIDE = { T: 'team', H: 'team', N: 'ours', B: 'ours', M: 'neither', X: 'neither', '?': 'open' }
const CHECKS = ['own-test', 'other-path', 'old-new', 'suite', 'merged', 'found', 'planned', 'none']
const ROW = { type: 'object', required: ['n', 'letter', 'lines', 'weight', 'reach', 'seen'], properties: {
  n: { type: 'integer' }, letter: { enum: LETTERS }, lines: { enum: ['team', 'revival', 'both', 'none'] },
  weight: { enum: ['wrong', 'dies', 'refuses', 'accepts', 'words', 'other'] }, reach: { enum: ['plain', 'corner'] },
  cause: { type: 'array', items: { type: 'integer' } }, by: { type: 'string' }, check: { enum: CHECKS },
  open_because: { enum: ['decision', 'order', 'hard', 'unscheduled', 'done'] }, seen: { type: 'string' } } }
const ROWS = { type: 'object', required: ['rows'], properties: { rows: { type: 'array', items: ROW } } }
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
  const again = A.rows.filter((r, k) => first.has(r.n) && (A.trial || 'NB?'.includes(first.get(r.n).letter) || (r.drawn && k % 5 === 0)))
  const second = await judgeAll(again, 'second', 'Second look', ` Open no other file of ${J}.`)
  const pairs = again.filter(r => second.has(r.n)).map(r => ({ n: r.n, first: first.get(r.n), second: second.get(r.n) }))
  const differ = pairs.filter(p => p.first.letter !== p.second.letter)
  await parallel(chunk(differ, 20).map((c, i) => () => agent(
    `First read what a gap and a row are: the \`fortress-repo\` skill, its part records.md, "The gap ledger", and tests-writing.md, "How a defect is recorded". An open row is a known bug or an open question, so only its repair or its answer closes it. Two judges read the same rows of the gap ledger by the brief ${D}tools/origin.md and differ on their letter. Read the brief, then each row and the ground that each judge names, and rule. ${D}tools/packet.py prints what is on file for a row. Open the code or run a program only where their grounds do not settle it (OLD: ${A.old}; your own folder: ${A.work}/${P}ruling-${i + 1}). Write each row, whole and with the letter that holds, into ${J}${P}ruling-${i + 1}.jsonl, one JSON object a line, with the reason why the other letter does not hold in \`seen\`. Return the same rows.\n${JSON.stringify(c)}`,
    { label: `${P}ruling-${i + 1}`, phase: 'Ruling', model: 'claude-fable-5-1', effort: 'xhigh', schema: ROWS })))
  const same = p => SIDE[p.first.letter] === SIDE[p.second.letter] && p.first.letter !== '?'
  const ours = pairs.filter(p => [p.first, p.second].some(r => SIDE[r.letter] === 'ours'))
  return { judged: first.size, lost: A.rows.filter(r => !first.has(r.n)).map(r => r.n),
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

const AGAINST = [
  ['the new code is poor', 'our own faults for each rung and for each 1,000 changed lines, over the months, by area, and with or without a finished patch; what share of the rows opened lately is ours, by what the program does and by whose lines hold the fault'],
  ['our checks are poor', 'what share of our own faults each check finds, what slips through to later batches and for how long, and which check would have shown each one that slipped'],
]
const base = `First read what a gap and a row are: the \`fortress-repo\` skill, its part records.md, "The gap ledger", and tests-writing.md, "How a defect is recorded". An open row is a known bug or an open question, so only its repair or its answer closes it. Then read ${D}PLAN.md, sections 1 to 4. \`python3 ${D}tools/numbers.py\` prints the numbers of the run, and its header says how each is made. The judged rows and the faults lie in ${J}, the ledger's flow in ${D}evidence/flow.txt.\n`
const views = await parallel(AGAINST.map(([claim, look], i) => () => agent(
  `${base}One explanation of why the gap ledger grows is: "${claim}". Try to refute it with these data, and say what is left of it. Look at ${look}. Count with scripts of your own in ${A.work}/view-${i + 1}, and keep to what the data can carry: name each interval that is too wide. Name also a cause that section 4 does not list, if the data show one. Write your findings, each with its count and how you got it, to ${D}evidence/view-${i + 1}.md, and return them in at most 500 words.`,
  { label: claim, phase: 'Explain', model: 'opus', effort: 'xhigh' })))
const report = await agent(`${base}Two readers each tried to refute one explanation:\n${views.map((v, i) => `${AGAINST[i][0]}:\n${v || 'no answer; say so in the report'}`).join('\n\n')}\n\nThe judges: ${JSON.stringify(looked)}. The counters of our own faults: ${JSON.stringify(counted)}.\n\nWrite the report for the curator, an experienced programmer who reads on a phone and is not in the details: ${D}SUMMARY.md, with Bash (\`cat > FILE <<'EOF'\`), plain short sentences, lists and no wide tables. First the answers: what fraction is the revival's, by what the programs do and by whose lines hold the fault; whether new code or checks are to blame; and what else makes the ledger grow; each with its number, its interval and one example that he can picture. Then the readings that section 4 of the plan fixed before the run, each shown, not shown or mixed, with its number: numbers.py gives them, and a mixed one stays mixed. Then what to change in how we work, only where a number asks for it, with the gain that the number promises. Then the limits.`,
  { label: 'report', phase: 'Report', model: 'opus', effort: 'xhigh' })
const critic = await agent(`First read what a gap and a row are: the \`fortress-repo\` skill, its part records.md, "The gap ledger", and tests-writing.md, "How a defect is recorded". An open row is a known bug or an open question, so only its repair or its answer closes it. Read ${D}SUMMARY.md, then hold every claim of it against ${D}evidence/, ${J} and \`python3 ${D}tools/numbers.py\`. Find each sentence that says more than its number shows, each interval left out, each other explanation that the data allow, and what the study has not looked at. Open three rows of each letter and check their verdict yourself by ${D}tools/origin.md (OLD: ${A.old}; your folder: ${A.work}/critic). Mend the report's sentences where you are sure, and list the rest under "What a second reader doubts". Then commit the folder ${D} by its path and push, by the \`fortress-repo\` skill, references/committing.md. Return what you changed, what you doubt, and the commit.`,
  { label: 'second reader', phase: 'Report', model: 'claude-fable-5-1', effort: 'xhigh' })
return { looked, counted, report, critic }
