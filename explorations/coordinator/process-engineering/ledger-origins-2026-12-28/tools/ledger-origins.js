export const meta = {
  name: 'ledger-origins',
  description: 'Which gaps of the ledger the team left and which the revival brought in, by running each row on the team\'s code; how many of our own faults each check catches; and why the ledger grows',
  phases: [
    { title: 'Origin', detail: 'a random sample of rows and every row whose test passes on the team\'s code: 20 rows an agent', model: 'opus' },
    { title: 'Second look', detail: 'blind: a fifth of the sample, and every row judged ours', model: 'opus' },
    { title: 'Ruling', detail: 'the rows on which the two differ', model: 'claude-fable-5-1' },
    { title: 'Own faults', detail: 'the faults of the rungs themselves and the check that found each, six runs of batches an agent', model: 'opus' },
    { title: 'Explain', detail: 'three readers, each against one explanation', model: 'opus' },
    { title: 'Report', detail: 'the report, then a reader who tries to break it', model: 'opus' },
  ],
}

// args: { dir: '<the study\'s folder>', old: '<the built sealed tree>', work: '<scratch folder>', pilot: true|undefined,
//         sample: [{ n, sort }], suspects: [{ n, sort }], runs: [['11','12',...], ...], flow: '<text of flow.txt>' }
// sample: drawn by draw.py from the population, at random; suspects: every row that run_on_old.py sorts as `works`.
const A = args, D = A.dir + '/', J = D + 'judged/'
const LETTERS = ['T', 'H', 'N', 'B', 'M', 'X', '?']
const ROW = { type: 'object', required: ['n', 'letter', 'weight', 'reach', 'seen'], properties: {
  n: { type: 'integer' }, letter: { enum: LETTERS }, weight: { enum: ['wrong', 'dies', 'refuses', 'accepts', 'words', 'other'] },
  reach: { enum: ['plain', 'corner'] }, cause: { type: 'array', items: { type: 'integer' } }, by: { type: 'string' }, check: { type: 'string' },
  open_because: { type: 'string' }, seen: { type: 'string' } } }
const ROWS = { type: 'object', required: ['rows'], properties: { rows: { type: 'array', items: ROW } } }
const chunk = (xs, k) => xs.length ? Array.from({ length: Math.ceil(xs.length / k) }, (_, i) => xs.slice(i * k, i * k + k)) : []
const list = rows => rows.map(r => `R-${r.n}: ${r.sort}`).join('\n')

// Four agents that build or run programs at a time: a gate of our own, since the harness lets eight run.
let free = 4; const queue = []
const lane = async f => { if (free > 0) free--; else await new Promise(go => queue.push(go)); try { return await f() } finally { const go = queue.shift(); go ? go() : free++ } }

// An agent that ends without an answer is asked once more; its file keeps what it had.
const judge = async (rows, name, title, extra) => await judgeOnce(rows, name, title, extra) || judgeOnce(rows, name, title, (extra || '') + ' An earlier judge was cut off: look first at what stands in that file.')
const judgeOnce = (rows, name, title, extra) => lane(() => agent(
  `Read your brief and follow it: ${D}tools/origin.md\nFOLDER: ${D}. OLD: ${A.old}. Your own folder: ${A.work}/${name}. Your file: ${J}${name}.jsonl.${extra || ''}\nYour rows, with the script's sorting:\n${list(rows)}\nReturn every row that stands in your file.`,
  { label: name, phase: title, model: 'opus', effort: 'high', schema: ROWS }))

const all = [...A.sample.map(r => ({ ...r, drawn: true })), ...A.suspects.filter(s => !A.sample.some(r => r.n === s.n))]
const byN = new Map(all.map(r => [r.n, r]))
log(`${A.sample.length} rows drawn, ${all.length - A.sample.length} more whose test passes on the team's code`)

const origin = () => pipeline(chunk(all, 20),
  (rows, _, i) => judge(rows, `first-${i + 1}`, 'Origin'),
  async (got, rows, i) => {
    if (!got) return { first: [], second: [], lost: rows.map(r => r.n) }
    const first = got.rows.filter(r => byN.has(r.n))
    // Who looks again: every fifth drawn row, and every row judged ours. The second judge hears no verdict and no reason.
    const again = first.filter((r, k) => 'NB?'.includes(r.letter) || k % 5 === 0).map(r => byN.get(r.n))
    const b = again.length ? await judge(again, `second-${i + 1}`, 'Second look', ' Do not open the other files of that folder.') : { rows: [] }
    return { first, second: b ? b.rows : [], lost: rows.filter(r => !first.some(f => f.n === r.n)).map(r => r.n) }
  },
  async (x, _, i) => {
    const two = new Map(x.second.map(r => [r.n, r]))
    const differ = x.first.filter(r => two.has(r.n) && two.get(r.n).letter !== r.letter)
    if (!differ.length) return { ...x, ruled: [] }
    const v = await agent(`Two judges read the same rows of the gap ledger by the brief ${D}tools/origin.md and differ on their letter. Read the brief, then each row and the ground that each judge names, and rule. packet.py of that folder prints what is on file. Open the code or run a program only where their grounds do not settle it (OLD: ${A.old}; your own folder: ${A.work}/ruling-${i + 1}). Return each row with the letter that holds and, in \`seen\`, why the other does not.\n${JSON.stringify(differ.map(r => ({ n: r.n, first: r, second: two.get(r.n) })))}`,
      { label: `ruling-${i + 1}`, phase: 'Ruling', model: 'claude-fable-5-1', effort: 'xhigh', schema: ROWS })
    return { ...x, ruled: v ? v.rows : [] }
  })

const FAULTS = { type: 'object', required: ['faults', 'rungs'], properties: {
  faults: { type: 'array', items: { type: 'object', required: ['batch', 'rung', 'weight', 'found_by', 'what'], properties: { batch: { type: 'string' }, rung: { type: 'string' }, area: { type: 'string' }, what: { type: 'string' }, weight: { type: 'string' }, found_by: { enum: ['skeptic', 'judge', 'gather', 'gate', 'merged-review', 'post-review', 'later'] } } } },
  rungs: { type: 'array', items: { type: 'object', required: ['batch', 'rung', 'kind'], properties: { batch: { type: 'string' }, rung: { type: 'string' }, kind: { type: 'string' }, patch: { type: 'boolean' }, java_scala_lines: { type: 'integer' }, fortress_lines: { type: 'integer' } } } } } }
const ownFaults = () => parallel(A.runs.map((runs, i) => () => agent(
  `Read your brief and follow it: ${D}tools/rungs.md\nYour runs: ${runs.join(', ')}. Your file: ${J}rungs-${i + 1}.jsonl. Return what stands in it.`,
  { label: `batches ${runs[0]} to ${runs[runs.length - 1]}`, phase: 'Own faults', model: 'opus', effort: 'high', schema: FAULTS })))

const [judged, counted] = await Promise.all([origin(), A.pilot ? [] : ownFaults()])

// The numbers, by code alone. A share comes with its 95 % interval (Wilson).
const wilson = (k, n) => { if (!n) return null; const z = 1.96, p = k / n, d = 1 + z * z / n, c = p + z * z / (2 * n), h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return [k, n, +(100 * p).toFixed(0), +(100 * (c - h) / d).toFixed(0), +(100 * (c + h) / d).toFixed(0)] }
const final = new Map(), pairs = []
for (const x of judged.filter(Boolean)) {
  for (const r of x.first) final.set(r.n, { ...r, drawn: !!byN.get(r.n).drawn })
  for (const r of x.second) { const f = x.first.find(q => q.n === r.n); if (f && f.letter !== r.letter) pairs.push([r.n, f.letter, r.letter]) }
  for (const r of x.ruled) if (final.has(r.n)) final.set(r.n, { ...final.get(r.n), letter: r.letter, ruled: r.seen })
}
const rows = [...final.values()], drawn = rows.filter(r => r.drawn)
const share = (xs, f) => wilson(xs.filter(f).length, xs.length)
const cut = xs => Object.fromEntries([...LETTERS.map(l => [l, share(xs, r => r.letter === l)]), ['ours', share(xs, r => 'NB'.includes(r.letter))], ['plain', share(xs, r => r.reach === 'plain')]])
const twice = judged.filter(Boolean).reduce((s, x) => s + x.second.length, 0)
const faults = counted.filter(Boolean).flatMap(x => x.faults), rungs = counted.filter(Boolean).flatMap(x => x.rungs)
const tally = (xs, k) => xs.reduce((m, x) => ({ ...m, [x[k]]: (m[x[k]] || 0) + 1 }), {})
const numbers = {
  how: 'a share is [count, of, percent, low, high] at 95 %',
  sample: cut(drawn), by_age: chunk([...drawn].sort((a, b) => a.n - b.n), Math.ceil(drawn.length / 4)).map(q => ({ from: q[0].n, to: q[q.length - 1].n, ...cut(q) })),
  broken_in_all: rows.filter(r => r.letter === 'B').map(r => r.n), new_and_ours: rows.filter(r => r.letter === 'N').map(r => r.n),
  weight: tally(drawn, 'weight'), weight_ours: tally(rows.filter(r => 'NB'.includes(r.letter)), 'weight'),
  check_that_would_have_shown_it: tally(rows.filter(r => 'NB'.includes(r.letter)), 'check'), open_because: tally(drawn.filter(r => r.open_because), 'open_because'),
  looked_at_twice: twice, differed: pairs, lost: judged.map((x, i) => x ? x.lost : `chunk ${i + 1} failed`).flat(),
  rungs: rungs.length, faults: faults.length, found_by: tally(faults, 'found_by'), fault_weight: tally(faults, 'weight'),
}
log(`Judged ${rows.length} rows; ours ${JSON.stringify(numbers.sample.ours)}; own faults of the rungs ${faults.length} in ${rungs.length}`)
if (A.pilot) return { numbers, rows }

const AGAINST = [
  ['the new code is poor', 'faults for each rung and for each 1,000 changed lines, over the months, by area and by kind of rung; what share of the rows opened lately is ours'],
  ['our checks are poor', 'what share of our own faults each check finds, what slips through to later batches and for how long, and which check would have shown each one that slipped'],
  ['we only look harder, and count more finely', 'rows found by each kind of finder and its number of runs; rows with one cause; rows split; rows that never close; the jumps between two batches, when reviews and probes ran'],
]
const base = `Read ${D}PLAN.md, sections 1 to 4. The numbers of the run:\n${JSON.stringify(numbers)}\nThe judged rows and faults lie in ${J}. The ledger's flow, landing by landing:\n${A.flow}\n`
const views = await parallel(AGAINST.map(([claim, look], i) => () => agent(
  `${base}One explanation of why the gap ledger grows is: "${claim}". Try to refute it with these data, and say what is left of it. Look at ${look}. Count with scripts of your own in ${A.work}/view-${i + 1}, and keep to what the data can carry: name each interval that is too wide. Name also a cause that nobody has listed, if the data show one. Write your findings, each with its count and how you got it, to ${D}evidence/view-${i + 1}.md, and return them in at most 500 words.`,
  { label: claim, phase: 'Explain', model: 'opus', effort: 'xhigh' })))
const report = await agent(`${base}Three readers each tried to refute one explanation:\n${views.map((v, i) => `${AGAINST[i][0]}:\n${v || 'no answer; say so in the report'}`).join('\n\n')}\n\nWrite the report for the curator, an experienced programmer who reads on a phone and is not in the details: ${D}SUMMARY.md, with Bash (\`cat > FILE <<'EOF'\`), plain short sentences, lists and no wide tables. First the answers: what fraction is the revival's, whether new code or checks are to blame, what else makes the ledger grow, each with its number, its interval and one example that he can picture. Then the readings that section 4 of the plan fixed before the run, each met or not. Then what to change in how we work, only where a number asks for it, with the gain that the number promises. Then the limits. Put the numbers into ${D}evidence/numbers.json.`,
  { label: 'report', phase: 'Report', model: 'opus', effort: 'xhigh' })
const critic = await agent(`Read ${D}SUMMARY.md, then hold every claim of it against ${D}evidence/ and ${J}. Find each sentence that says more than its number shows, each interval left out, each other explanation that the data allow, and what the study has not looked at. Open three rows of each letter and check their verdict yourself by ${D}tools/origin.md (OLD: ${A.old}; your folder: ${A.work}/critic). Mend the report's sentences where you are sure, and list the rest under "What a second reader doubts". Then commit the folder ${D} by its path and push, by the \`fortress-repo\` skill, references/committing.md. Return what you changed, what you doubt, and the commit.`,
  { label: 'second reader', phase: 'Report', model: 'claude-fable-5-1', effort: 'xhigh' })
return { numbers, report, critic }
