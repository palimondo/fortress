export const meta = {
  name: 'requirements-for-the-index',
  description: "What the curator wants to ask the marked conversation: the queries first, from their own words, before anybody makes the vocabulary",
  phases: [{ title: 'Collect', detail: 'two readers apart from each other' }, { title: 'Write', detail: 'one page to be heard, and the list for the maker of the vocabulary' }],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad', W = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py'
const G = `The curator of the Fortress revival wants the whole conversation with the AI coordinator marked once by models, so that scripts can ask it: "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts." And: "first we must get the requirements for the job right. I'm not yet sure you get it."
So the requirements are the queries: what somebody wants to ask, and what they want to get back. Not the vocabulary, not the lenses, not the studies.
Sources: the curator's own messages first, printed with ${W} (--help; for example ${W} 2026-12-24T14:05 2026-12-24T16:13 --who curator, and the same day from 08:36 to 09:26); the coordinator's collection of them, ${S}/two-studies-on-blocks.md, which can be wrong about what they meant; the 28 questions that were really asked, explorations/reviews/project-memory-2026-12-24/QUESTIONS.md in /home/user/fortress; explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md there. Change and commit nothing.`
const Q = { type: 'object', required: ['queries', 'doubt'], properties: { queries: { type: 'array', items: { type: 'object', required: ['ask', 'back', 'who', 'words', 'when'], properties: { ask: { type: 'string', description: 'the query as somebody would say it' }, back: { type: 'string', description: 'what has to come back, so that they or an agent can go on at once' }, who: { type: 'string', description: 'the curator, the coordinator while it answers, a worker at its brief, or an agent of a study' }, words: { type: 'string', description: "the curator's words that ask for it, with the message's ID; or 'none, drawn from ...'" }, when: { type: 'string', description: 'over the past once, or after each turn' } } } }, doubt: { type: 'string', description: 'where their words can be read in two ways' } } }
phase('Collect')
const two = await parallel([
  () => agent(`${G}

Collect the queries out of the curator's messages, one after the other in time. Take what they want to be able to do, also where they only give an example or a complaint.`, { label: 'from the messages', phase: 'Collect', model: 'opus', effort: 'high', schema: Q }),
  () => agent(`${G}

Collect the queries from the other end: the moments at which somebody needed something out of the past conversation and did not have it. The 28 questions; the archaeology scouts (${W} --workers, and ${S}/filter/scouts.py); the coordinator's own searches (${W} --calls); the mistakes of the pilot (explorations/coordinator/process-engineering/workbench/failures/PILOT.md). Which kinds of asking come back? Then hold each against the curator's messages of 24 December: did they ask for it?`, { label: 'from what was missing', phase: 'Collect', model: 'opus', effort: 'high', schema: Q }),
])
phase('Write')
return await agent(`${G}

Two readers have collected the queries, apart from each other:
${JSON.stringify(two, null, 1)}

Make one list of them: ten to eighteen queries, each asked once, in groups by who asks. Look up in the messages what the two read differently.
1. ${S}/index-requirements.md, for whoever makes the vocabulary: each query with what must come back, the curator's words with the ID, over the past or after each turn, and what of it a script can already find without any mark (quotes with a mark, files, commits, workers, fullness of the context). No word on kinds, layers or models.
2. As your final message the same for the curator, who listens to it on a phone: at most 2,800 characters, plain short sentences, a list, each query in one or two sentences as they would say it, their own words where they have said it, no codes, no table. Mark each that they never asked for. End with what can be read in two ways, as one question at most.`, { label: 'the requirements', phase: 'Write', model: 'opus', effort: 'xhigh' })