export const meta = {
  name: 'the-curators-way-of-working',
  description: "Find the curator's repeated way through a design and through a fault, from the marks alone: the order of their questions and demands, tried on episodes kept back",
  phases: [
    { title: 'Find', detail: 'two readers for design, two for troubleshooting, apart from each other' },
    { title: 'Join', detail: 'what both saw, and how it stands to the nine steps of the skill' },
    { title: 'Try', detail: 'on episodes that nobody has seen, and on ordinary ones to compare' },
  ],
}
const D = '/tmp/claude-0/s/942566632896/scratchpad/context/episodes'
const GOAL = `The curator directs the revival of a programming language; an AI coordinator does the work. The curator, today: "you were supposed to identify, like, not a single question here, but a pattern of questions. Basically, your goal with that study is to recover my working pattern so that you are able to reproduce it yourself. … when we are doing design or troubleshooting stuff, I believe I am doing repeatedly the same thing. So your goal now with those markings, pointers, lenses is to confirm, like extract the relevant context and then search for a pattern and extract it."
The files hold episodes of their conversation, built by a script from marks: each move of the curator's in its order, with its kind, a sentence and their own words, and between them in short what the coordinator brought. Messages are dictated, so words can be garbled. Read only the files named; search nothing else.`
const STEPS = { type: 'object', required: ['steps', 'confirmed', 'against'], properties: {
  steps: { type: 'array', items: { type: 'object', required: ['name', 'does', 'sets_off', 'wants', 'ends', 'moves', 'episodes'], properties: {
    name: { type: 'string' }, does: { type: 'string', description: 'what the curator does here, as a thing somebody else could do in their place' }, sets_off: { type: 'string' }, wants: { type: 'string', description: 'what they want to have in hand before they go on' }, ends: { type: 'string' }, moves: { type: 'array', items: { type: 'string' }, description: 'IDs' }, episodes: { type: 'integer' } } } },
  confirmed: { type: 'string', description: 'is it the same way each time? in which episodes, in which not, and does the order hold' }, against: { type: 'string', description: 'what speaks against it; moves that no step holds' } } }
const FIND = (what, files) => `${GOAL}

Your files, six episodes of ${what}: ${files.map(f => `${D}/${f}.md`).join(', ')}.

First go through each episode alone: what is the curator testing with each move, what did the last answer lack that made them go on, what made them content or stop? A move is not the wording of a question but what it is for. Then lay the episodes beside each other. Which steps come back, in which order, what leads from one to the next? A step counts only if at least three of the six episodes show it. Don't write a list of kinds of questions, and nothing that would hold of any careful person: what is this one's own way through the matter? Five to nine steps. If there is no such pattern, say so; that is a result too.`
const DES = ['design-benchmark', 'design-guard', 'design-monitor', 'design-workbench', 'design-lenses', 'design-research'], TRO = ['trouble-suites', 'trouble-gate', 'trouble-frames', 'trouble-context', 'trouble-reports', 'trouble-launch']
phase('Find')
const found = await parallel([
  () => agent(FIND('design', DES), { label: 'design, reader 1', phase: 'Find', model: 'opus', effort: 'high', schema: STEPS }),
  () => agent(FIND('design', [...DES].reverse()), { label: 'design, reader 2', phase: 'Find', model: 'opus', effort: 'high', schema: STEPS }),
  () => agent(FIND('troubleshooting', TRO), { label: 'faults, reader 1', phase: 'Find', model: 'opus', effort: 'high', schema: STEPS }),
  () => agent(FIND('troubleshooting', [...TRO].reverse()), { label: 'faults, reader 2', phase: 'Find', model: 'opus', effort: 'high', schema: STEPS }),
])
phase('Join')
const joined = await agent(`${GOAL}

Two readers looked for the pattern in six episodes of design, two others in six of troubleshooting, none knowing of the others. Their finds:
${['design 1', 'design 2', 'faults 1', 'faults 2'].map((n, i) => `### ${n}\n${JSON.stringify(found[i], null, 1)}`).join('\n')}

All episodes lie in ${D}/ (files design-*.md and trouble-*.md); don't open those that begin with held- or other-.

1. Keep a step that both readers of a sort saw, whatever they call it; look at the moves where they differ. Is the way through a fault the same as through a design, with another entry? Then make it one.
2. The skill of the coordinator holds one way of the curator's already, the nine steps by which a question of the language's design is answered: (1) what the mathematics says; (2) what each path does today, measured; (3) what the specification says under every spelling; (4) what the library does in the same family; (5) where the designers departed from Java; (6) what peer languages do; (7) what the commits say; (8) the derivation from the curator's principles; (9) the decision. How do the two stand to each other: is this the same way in another matter, the frame around it, or another thing? Say it with the steps.
3. Write each step so that the coordinator can do it itself before it answers: what to do, what to have in hand, when to stop.`, { label: 'one way out of four finds', phase: 'Join', model: 'opus', effort: 'xhigh', schema: { type: 'object', required: ['steps', 'one_or_two', 'nine', 'weak'], properties: { steps: { type: 'array', items: { type: 'object', required: ['name', 'when', 'do', 'in_hand', 'stop', 'moves'], properties: { name: { type: 'string' }, when: { type: 'string' }, do: { type: 'string' }, in_hand: { type: 'string' }, stop: { type: 'string' }, moves: { type: 'array', items: { type: 'string' }, description: 'three to five IDs that show it best' } } } }, one_or_two: { type: 'string' }, nine: { type: 'string' }, weak: { type: 'string', description: 'which steps stand on little' } } } })
phase('Try')
const TRY = (files, sort) => agent(`${GOAL}

Somebody claims that the curator goes through designs and faults in these steps:
${JSON.stringify(joined.steps.map(({ name, when, do: d, stop }) => ({ name, when, do: d, stop })), null, 1)}

Try to refute it on ${files.length} episodes that the finders have not seen: ${files.map(f => `${D}/${f}.md`).join(', ')}. For each move of the curator's: which step is it, or none? Be strict: a step holds a move only if its purpose is the same, not if a word fits. Then: does the order hold, does one step lead to the next as claimed, which moves have no step, and which steps would fit anybody's talk with an assistant and so say nothing?`, { label: `try on ${sort}`, phase: 'Try', model: 'opus', effort: 'high', schema: { type: 'object', required: ['moves', 'held', 'order', 'none', 'empty_steps', 'verdict'], properties: { moves: { type: 'integer' }, held: { type: 'integer', description: 'moves that a step holds' }, order: { type: 'string' }, none: { type: 'string' }, empty_steps: { type: 'string' }, verdict: { type: 'string' } } } })
const [kept, plain] = await parallel([() => TRY(['held-clone', 'held-recipe', 'held-reading'], 'episodes kept back'), () => TRY(['other-boot', 'other-landing', 'other-remainder'], 'ordinary episodes')])
return { joined, kept, plain, found }