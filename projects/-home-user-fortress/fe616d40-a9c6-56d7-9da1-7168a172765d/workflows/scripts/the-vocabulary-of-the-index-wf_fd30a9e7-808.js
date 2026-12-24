export const meta = {
  name: 'the-vocabulary-of-the-index',
  description: "Fable holds the 18 queries against the curator's words; then the vocabulary is made from them, out of the standards' own texts, and two critics attack it",
  phases: [{ title: 'Check the queries' }, { title: 'Make the vocabulary' }, { title: 'Attack' }, { title: 'Mend' }],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad', RB = '/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks', W = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py'
const G = `The curator of the Fortress revival wants the whole conversation with the AI coordinator marked once by models, so that scripts can ask it: "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts." They are away this evening: "Make sure you are doing the right job first."
Their words, step by step, with what was tried: ${S}/two-studies-on-blocks.md (the coordinator's file; it can be wrong about what they meant: their messages are printed by ${W}, for example ${W} 2026-12-24T14:05 2026-12-24T16:32 --who curator, and 08:36 to 09:26 the same day). The queries that the index must answer: ${S}/index-requirements.md. The reader as it stands, tried twice: ${RB}/ (READING.md, TRIAL.md, reader.py), branch wip/reading. The standards' own texts: ${S}/vocab/.
The coordinator's present kinds and ties are no given: they were made before the queries. No model names in files. Work on wip/reading in /home/user/fortress-reading; commit by named paths and push that branch only.`
phase('Check the queries')
// claude-fable-5-1 is Fable 5.1; the Agent tool can start only 5.2
const checked = await agent(`${G}

Hold the queries against the curator's own messages, from 08:36 on that day and wherever an older message says more. Is this the job as they gave it? What do they ask for that no query holds; what is in the list that they never wanted; where is a query put so narrowly that the answer would miss what they are after? They said of three layers "I guess, yes, and probably more", and "I'm not yet sure you get it". One reading of their words is open: whether "the requirements for the job" also means what each reader has to find and mark, and how reliably; if so, say what of it is still missing. Correct ${S}/index-requirements.md in place, each change with its ground in their words, and order the queries by what they are worth to them. Your final message, at most 2,500 characters: what you changed and why, and which three queries decide whether the index is worth its cost.`, { label: 'Fable 5.1 on the queries', phase: 'Check the queries', model: 'claude-fable-5-1', effort: 'high' })
phase('Make the vocabulary')
const made = await agent(`${G}

A Fable reader has checked the queries: ${checked}

Make the vocabulary (the annotation scheme) from the queries back.
1. For each query: which marks answer it, which of them a script can set without a model, and what comes back. A table for the makers, in the file.
2. The marks: layers, their fields, the values of each. A field stays only if a query needs it. Its values are the standard's own names with the standard's definition, from the texts and not from memory: ISO 24617-2 (the communicative functions, the dimensions, the qualifiers), Graesser and Person's question categories, IBIS, questions-options-criteria. One of ours only where none has it, marked as ours, with the reason. One stretch of words may have a function in each of several dimensions: the curator's "multiple tags". Among the layers they agreed to: whether a message got across; how the coordinator knows what it states as fact; where a name was really explained; and "probably more" if a query needs it.
3. Each value with one sentence of definition, two real examples by ID, its nearest neighbour and how to tell them apart. Keep it small enough that a cheap reader can hold it: say which layers one reader can mark in one go and which want a question of their own.
4. How the marks of TRIAL.md carry over: known trouble spots (opens against takes up, argument, criterion, reproaches put as questions, decisions made by a question, several questions in one mark, words that no mark holds).
5. The pilot's plan: one and the same text for all readers, some 200 known points of three kinds of days, one from September; readers and piece sizes as the coordinator's file lists them, compared by list price; two different readers for the agreement on each new value; what each value must reach to stay; at most 2.5M tokens.
Files: SCHEME.md and PILOT-PLAN.md in reading-blocks/. Your final message, at most 3,000 characters: the layers with their values, what is ours, what you left out of the queries and why.`, { label: 'the vocabulary, from the queries', phase: 'Make the vocabulary', model: 'opus', effort: 'xhigh' })
phase('Attack')
const attacks = await parallel([
  () => agent(`${G}

A worker has made the vocabulary, SCHEME.md, and the pilot's plan, PILOT-PLAN.md. Its account: ${made}

Attack it with the queries. Take ten of them, and for each two real cases from the conversation (${W}); mark the passages by hand as SCHEME.md says, then write what a script would get back. Does it answer, with the exact words and what stands around them? Where would somebody have to read the talk again? Is a value used by no query? At most 3,000 characters, worst first, each with its mend. Change nothing.`, { label: 'critic: the queries', phase: 'Attack', model: 'opus', effort: 'high' }),
  () => agent(`${G}

A worker has made the vocabulary, SCHEME.md. Its account: ${made}

Attack it with the marking. Mark thirty messages of three days with it yourself, then let two cheap readers of different models do the same (headless: claude -p, FORTRESS_HEADLESS=1, own --session-id, no tools, short system prompt; Sonnet at low, Haiku at medium; one message at a time; at most 250,000 tokens). Which values do they confuse, which definition is to blame, which layer is too much for one go? And hold each name that the scheme gives as the standard's against the texts in ${S}/vocab/. At most 3,000 characters, worst first, each with its mend. Change nothing but your own folder ${S}/small/scheme/.`, { label: 'critic: the marking', phase: 'Attack', model: 'opus', effort: 'high' }),
])
phase('Mend')
const mended = await agent(`${G}

Two critics have tried SCHEME.md and PILOT-PLAN.md in ${RB}/.
On the queries: ${attacks[0]}
On the marking: ${attacks[1]}

Judge each point, mend what is right, leave what is not and say why. Then bring the reader's instruction to the scheme (reader.py or a file beside it), for a big piece and for one turn at a time, so that the pilot can start by its plan; test that it runs on one small stretch. Commit and push the branch. Your final message, at most 2,500 characters: what stands now, what you did not follow, how the pilot is started.`, { label: 'mended, ready for the pilot', phase: 'Mend', model: 'opus', effort: 'xhigh' })
return { checked, made, attacks, mended }