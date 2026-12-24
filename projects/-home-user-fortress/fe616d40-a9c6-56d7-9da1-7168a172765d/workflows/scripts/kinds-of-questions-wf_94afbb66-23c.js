export const meta = {
  name: 'kinds-of-questions',
  description: "Sort the curator's marked questions by kind, from the marks alone: 112 questions out of the reading's trial",
  phases: [{ title: 'Kinds', detail: 'one Opus reader finds the kinds in the questions themselves' }, { title: 'Sort', detail: 'two readers sort apart from each other' }],
}
const F = '/tmp/claude-0/s/942566632896/scratchpad/reading-trial/questions'
const GROUND = `The curator of a software project directs an AI coordinator by dictated messages. A reading of the whole conversation has marked each separate point in it. A script took out the points that are questions of the curator's: ${F}/questions.jsonl, 112 lines, each with an ID, the exact words, a plain sentence, the subject, the tie (what it does to what was said before) and the passage that set it off. The curator wants to know which kinds of questions they ask when they decide, and above all those about the way of working: "you take the pointers marked as question and you categorize them, what kind of questions they are, which are about the process. Like, I don't know the correct vocabulary". Later the coordinator is to ask itself these questions before a thing reaches the curator, and scripts are to count and fetch them. You read the file and nothing else of the conversation.`
phase('Kinds')
const kinds = await agent(`${GROUND}

Find the kinds. Work from the questions, not from a scheme brought along; then borrow the names where research has them (Graesser's question types, Eris's deep-reasoning and generative design questions), so that other readers know them. A kind says what the curator wants from the answer, not what it is about: the subject has its own field. Two things are to be told apart in each question and kept in two fields: what is asked for (the kind), and what it is about (the language, the program, the machine or tools, or the way of working). Seven to ten kinds, each: a name of one or two plain words, one sentence, two real examples by ID, its nearest neighbour and how to tell them apart, and what somebody would do before the question is asked, so that it need not be asked.`,
  { label: 'the kinds, from the questions', phase: 'Kinds', model: 'opus', effort: 'high', schema: { type: 'object', required: ['kinds', 'note'], properties: { kinds: { type: 'array', items: { type: 'object', required: ['name', 'meaning', 'examples', 'neighbour', 'before'], properties: { name: { type: 'string' }, meaning: { type: 'string' }, examples: { type: 'array', items: { type: 'string' } }, neighbour: { type: 'string' }, before: { type: 'string' } } } }, note: { type: 'string', description: 'at most 600 characters: what stands out, what the marks lack for this' } } } })
phase('Sort')
const SORT = { type: 'object', required: ['lines'], properties: { lines: { type: 'array', items: { type: 'object', required: ['id', 'kind', 'about'], properties: { id: { type: 'string' }, kind: { type: 'string' }, about: { type: 'string', enum: ['language', 'program', 'machine', 'way of working'] } } } } } }
const sort = (model, effort) => agent(`${GROUND}

Give each of the 112 questions one kind from this list and say what it is about. Take the name as it stands in the list; use "none" where no kind fits. Every ID exactly once.

${JSON.stringify(kinds.kinds, null, 1)}`, { label: `sort all, ${model}`, phase: 'Sort', model, effort, schema: SORT })
const [a, b] = await parallel([() => sort('opus', 'medium'), () => sort('sonnet', 'medium')])
const B = new Map((b?.lines || []).map(l => [l.id, l])), rows = (a?.lines || []).map(l => ({ ...l, other: B.get(l.id)?.kind, otherAbout: B.get(l.id)?.about }))
const n = f => rows.filter(f).length, count = {}
for (const r of rows) (count[`${r.about}: ${r.kind}`] = (count[`${r.about}: ${r.kind}`] || 0) + 1)
return { kinds: kinds.kinds, note: kinds.note, sorted: rows.length, sameKind: n(r => r.kind === r.other), sameAbout: n(r => r.about === r.otherAbout), count, rows }