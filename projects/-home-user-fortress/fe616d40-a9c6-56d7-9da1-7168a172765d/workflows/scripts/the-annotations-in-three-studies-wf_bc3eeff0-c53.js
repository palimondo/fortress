export const meta = {
  name: 'the-annotations-in-three-studies',
  description: 'Can the annotations carry our studies? The mistakes, what we agreed and what became of it, and how you work: scripts cut the talk by the marks, an agent only thinks, and a judge holds the answer against what we know (15 to 24 December)',
  phases: [
    { title: 'Cut', detail: 'scripts pick the passages for each study from the marks; beside it the known answers, from the record' },
    { title: 'Think', detail: 'an agent that sees only what the scripts cut' },
    { title: 'Judge', detail: 'the answer against the known one: what was missing, and where it was lost' },
  ],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad', RB = '/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks', W = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py', OUT = S + '/studies-trial'
const G = `The curator of the Fortress revival has the conversation with the AI coordinator annotated by models: marks on points (what each does, how it is meant, what it leads to, which topic), so that scripts can cut from the talk what a question needs, and an agent then only thinks. The curator's words: "when we annotate the conversations, then we should be able to build tools, mechanical scripts, that extract relevant parts from the transcript to always build new contexts for reasoning for agents". Tonight's question of the curator's: can a section annotated in this way be used for our studies?
The marks for 15 December, 23:02 UTC, to 24 December, 15:24 UTC, are done: ${S}/newest-third/part-1 and part-2. What the marks are and the scripts over them: ${RB}/ (SCHEME.md, marks.py with --help or its head, newest.py). The conversation itself: ${W} --help. Files of this trial go into ${OUT}/. A reading run and a worker on marks.py are at work: change nothing in ${RB}, start no reader sessions, and make scripts of your own in ${OUT}/ if marks.py lacks a cut. No model names in files. Nothing is committed.`
const STUDIES = [
  { key: 'mistakes', name: 'the mistakes',
    ask: 'Where did the coordinator go wrong in these nine days, what kinds of mistakes are they, how often does each kind come back, had it been told before or did a rule stand against it, and what went before each: what did it have in hand?',
    known: `The known answer: the lines marked "For analysis" for 16 to 24 December in /home/user/fortress/explorations/coordinator/HELD.md, each a fault that the curator named, and the lens failures of the workbench for these days. Write the list with the time and the ID of the message that shows each fault.` },
  { key: 'agreements', name: 'what we agreed and what became of it',
    ask: 'The curator says: "you are giving me perfectly aligned answers in the chat" and then "it falls completely apart". Take each thing that the curator and the coordinator agreed on in these nine days and that was then built, planned or briefed: where did the result depart from what was agreed, at which step was it lost (the brief, the plan, the worker, a compaction), and what do these cases share?',
    known: `The known answer: find the cases from the record and the talk. Known ones: the lenses of 24 December, whose plan drifted from the design that the curator had set out between 14:23 and 15:40 UTC; the launch of climb batch 42's run 2 on 19 December, held against the curator's go for the whole batch; the numerals beside typed values on 22 December; the caches on 23 December, first repaired without the team's design. Look for more in HELD.md, in the review queue's answered items and in the reports of these days under /home/user/fortress/explorations/reviews/. Write each with the message that agreed, the message or commit that shows the departure, and their IDs.` },
  { key: 'way-of-working', name: 'how the curator works',
    ask: 'How does the curator go about designing or troubleshooting something: not single questions, but the pattern of moves over a whole episode, in what order they come, what sets each off, and which move the coordinator could have made first? Write it so that the coordinator could reproduce the pattern on a new subject without the curator.',
    known: `The known answer is thin: ${S}/context/WAY.md, nine moves found in three days, and the curator's profile, /home/user/fortress/explorations/coordinator/curator-profile/PROFILE.md. Choose three episodes of these nine days that WAY.md did not use, read them whole in the talk, and write down for each the curator's moves in order, with IDs, what each wanted, and what the coordinator should have done unasked.` },
]
const V = { type: 'object', required: ['found', 'known', 'wrong', 'lostWhere', 'verdict'], properties: { known: { type: 'integer', description: 'cases or moves in the known answer' }, found: { type: 'integer', description: 'of these, how many the study found' }, isNew: { type: 'integer', description: 'true ones that the known answer lacks, checked in the talk' }, wrong: { type: 'integer', description: 'claims of the study that the talk does not bear out' }, lostWhere: { type: 'string', description: 'for what was missed: how many because no mark holds it, because the script did not cut it, because the thinker passed over it; with IDs' }, verdict: { type: 'string', description: 'at most 1,500 characters: can this study be done from the annotations as they are, what has to change first (marks, scripts, the question), and what the curator would learn from its result that is new' } } }
const results = await pipeline(STUDIES,
  s => parallel([
    () => agent(`${G}

The study: ${s.name}. Its question: ${s.ask}

Build the context for an agent that will answer it without searching anything. Decide which marks the question needs, write the script that cuts by them, run it over the nine days, and look at what comes out as the reader would: is it readable, in the words of the talk, each passage with what it answers and what followed? You may choose by marks, ties, topics, times and the workbench's other lenses (files, commits, workers, how full the context was), never by reading the talk yourself and picking. No known answer is given to you, and don't look for one in the record. At most 250,000 characters; if more fits the question, say what you left out and by which mark. Write ${OUT}/${s.key}/context.md, with the script beside it. Your final message, at most 1,200 characters: what is in it, by which marks, its length, and what the marks could not give.`, { label: `cuts: ${s.name}`, phase: 'Cut', model: 'opus', effort: 'high' }),
    () => agent(`${G}

The study: ${s.name}. Its question: ${s.ask}

${s.known}

You write the known answer against which a study will be judged; nobody who makes the study sees it. Do not use the marks. Write ${OUT}/${s.key}/known.md. Your final message: the number of cases and one line for each.`, { label: `known answer: ${s.name}`, phase: 'Cut', model: 'opus', effort: 'high' }),
  ]),
  ([cut, known], s) => agent(`You only think. Read one file, whole: ${OUT}/${s.key}/context.md. It holds passages of a conversation between a curator, who directs the revival of the programming language Fortress, and an AI coordinator, who runs its workers. Scripts picked them. Open nothing else and search nothing; the answer must come from this file.

The question: ${s.ask}

Answer as you would to somebody who will change how they work by it: the cases with their IDs and times, the pattern over them, how sure you are of each, and what you would have needed and did not find. Write ${OUT}/${s.key}/answer.md. Your final message: the answer in at most 3,000 characters.`, { label: `thinks: ${s.name}`, phase: 'Think', model: 'opus', effort: 'xhigh' }).then(answer => ({ cut, known, answer })),
  (r, s) => agent(`${G}

The study: ${s.name}. Its question: ${s.ask}
What the scripts cut: ${r.cut}
The known answer, ${OUT}/${s.key}/known.md: ${r.known}
The answer of an agent that saw only ${OUT}/${s.key}/context.md, whole in ${OUT}/${s.key}/answer.md: ${r.answer}

Judge it. Count what it found of the known answer; check in the talk each case that is new and each claim that looks doubtful; and for each thing missed find where it was lost: no mark holds it, the script left it out, or the thinker passed over it. Take care with the known answer too: it can be wrong or thin.`, { label: `judges: ${s.name}`, phase: 'Judge', model: 'opus', effort: 'high', schema: V }).then(v => ({ study: s.key, cut: r.cut, answer: r.answer, judged: v })))
return results