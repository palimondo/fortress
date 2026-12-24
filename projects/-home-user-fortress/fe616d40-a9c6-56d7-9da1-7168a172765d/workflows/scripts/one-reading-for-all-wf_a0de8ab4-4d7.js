export const meta = {
  name: 'one-reading-for-all',
  description: 'The one reading of our conversation that leaves building blocks: points, ties, episodes; designed, attacked, tried on days with known marks',
  phases: [
    { title: 'Design', detail: 'the vocabulary, the lines, the reader\'s prompt, the lens of quotes by script' },
    { title: 'Attack', detail: 'against the curator\'s words: what would force a second reading, what is too much' },
    { title: 'Trial', detail: 'readers in cheap sessions on a few days that have marks from earlier studies' },
    { title: 'Use', detail: 'what scripts alone can now answer from the blocks, and the verdict on each block' },
  ],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad'
const WORDS = `The curator directs the Fortress revival by dictating on a phone. Their words on this, today, UTC, slips of dictation mended:
14:12 "We need now to design these workflows so that their processing produces useful, reusable lenses. If we now have workers read each and every message between you and me, we need to extract topics. Imagine we are doing the memory lens, hierarchical, associative, whatever. You need to start here to think what building blocks can I decompose this problem into, which produce another layer of the substrate that can feed other parts of this vision."
14:2x "That idea with message kind: messages will have multiple tags like these. So would the lens extract the relevant part, or give some kind of a pointer of how to extract it from the conversation's message, like a substring range? Will it get an identifier, so that we can then tie it between the user's questions, the model's answer, or idea, proposal, position? We need to get some kind of NLP vocabulary in place, so that we can start doing serious analysis on top of this."
then "I'm often quoting to you things from before compaction. And interesting questions are like how you are looking up that context. Are you reaching through the transcript in that case? Are you answering from the compaction summary? How would we approach analyzing a question like that?"
then "When we are running the Sonnet that is supposed to do the inventory check of your promises, a result from such a check should be like a set of open questions, and when we later handle them, we should be able to connect those."
then "When I am quoting you using markdown syntax, that is something that we could detect in script. But when I am talking using dictation, it was harder to do it by script. But if we have a lens that stores those quotations linking back to the passage correctly, the next mechanical step is enabled by that."
Earlier: it is a filter, then lenses, then outputs; never the same information under two names; a pointer in place of a copy; a small set of kinds; cheap models for the reading; the pilot on places where the truth is known.`
const COMMON = `${WORDS}

Read first: explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md and DESIGN.md on the branch wip/copy-hook (git -C /home/user/fortress show wip/copy-hook:PATH), which is the workbench, and ${S}/fable-building-blocks.md, an independent reading of the curator's words with a plan that the coordinator has accepted: points, ties and episodes from one reading; topics made afterwards from the points' free words; everything else derived. What was settled with the curator after it:
- A point is a part of a message: a line with the message's ID and a number, such as 7e569e82-d6fc.1, a range of characters in the message, a kind, the free words for its subject, one plain sentence. The model quotes the words; the script turns the quote into the range and does not store the words.
- A tie leads from a point to what it answers: a record, a point, or nothing. A quote marked with ">" is found by a script; a reference in the curator's own words is found by the reader; both are stored in one form, so that every later step is mechanical.
- The vocabulary is borrowed, since models know it: dialogue acts (ISO 24617-2), issue, position and argument (IBIS), questions, options and criteria (QOC). About ten kinds and a handful of ties, no more.
- Both sides are read: of the coordinator's texts the points that can go wrong later, what it asks, proposes, takes as a default, promises, claims done, admits.
- Open points: a point is open until a tie closes it, and a closing tie must lead to a commit or to the curator's own word, not to the coordinator's claim.

Rules: the main tree /home/user/fortress is held by a batch, change nothing in it. Work in your own worktree /home/user/fortress-reading on the branch wip/reading, cut from wip/copy-hook, sparse (only .claude and explorations/coordinator/process-engineering); the first of you makes it, the next go on in it. Another worker changes workbench.py, lenses.py and conversation.py on wip/copy-hook, and the pilots run from /home/user/fortress-workbench-studies: touch neither worktree; put new code into files of your own. The conversation: /home/user/fortress-transcripts-blinded/workbench/conversation/. New lenses are on trial and lie in ${S}/reading-trial/ until the coordinator takes them over. Commit by named paths on wip/reading and push it; the footer is "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB", no model's name in a commit. The repository is public: nothing of the curator's health, home or other people in a report. The machine runs a gate until about 15:00 UTC: nice -n 19, at most four sessions at once. Texts for the curator: plain short sentences, no table, no codes, to be listened to.`

phase('Design')
const design = await agent(`Design the one reading of our conversation that leaves the building blocks behind.

${COMMON}

Your part: the design, ready to be run.
1. READING.md in explorations/coordinator/process-engineering/workbench/reading-blocks/: the kinds and the ties, each with its source in the borrowed vocabularies, one real example from the conversation and the nearest kind that it is not; the lines of the lenses points, ties and episodes; what is not marked and why; how topics, open points and the two studies follow from them.
2. The lens of quotes by script, for the marked quotes and for word-for-word ones without a mark: which passage of the coordinator's, how far back, whether a compaction lies between. ${S}/filter/quotes.py is a first sketch: of 671 messages it left 93 whose source it did not find; see why.
3. The reader's prompt and its form, for a session without tools that gets one part of the conversation (workbench.py --share shows the form of such a text), and the script that starts the sessions, checks the answers (every ID, every quote, every tie) and writes the lenses. Look at reading/read.py and sessions.py of the pilots and take over what works. A session without tools starts at 3,600 tokens; an agent at 70,000.
4. The trial's plan: which stretches, with the marks that exist for them: explorations/coordinator/process-engineering/conversation-inventory-2026-12-23/ (663 points, 45 topics), text-spirals-2026-12-23/ (1,001 remarks, 798 tied by hand), ${S}/studies-key/known.jsonl (80 mistakes and decisions), explorations/reviews/project-memory-2026-12-24/QUESTIONS.md (28 questions), ${S}/inventory-2026-12-24.md and inventory-workbench.md (today's two checks of promises, with IDs). Two or three readers to compare, in tokens at most 600K in all; what a block must reach to be good; how a reader with many tasks is compared with one that has fewer.
Try the prompt yourself on one short part with one cheap session before you hand it on.

Final message: what stands where, the kinds and ties in one line each, and what you are unsure of.`, { label: 'design the reading', phase: 'Design', model: 'opus' })

phase('Attack')
const attack = await agent(`Attack a design, and mend what you find.

${COMMON}

The design stands in the worktree. Its author says:
${design}

Test it, do not praise it:
- Against the curator's words, one by one: what did they ask for that is missing, what is in it that they did not want?
- Against the vision: the study of the coordinator's mistakes, the study of how the curator decides, topics, episodes, a memory, older talk that comes back, open work, the way out of a wall of text, how a quote from before a compaction was looked up. For each, write the query or the step over the lenses in three lines. Where it can't be written, something is missing that would cost a second reading of everything.
- By marking: take ten messages of today, among them long ones, mark them by the design yourself without looking at its examples, and give the same ten to a cheap session with the prompt. Where you two differ, is it the kind list, the prompt or the message? Merge kinds that can't be told apart; cut what nobody uses.
- The scripts: a wrong quote, a quote that occurs twice, a tie to a later message, a message that is only a quote, a comment on a page, an interrupted part.
Mend the design, the prompt and the scripts in place, commit, and list each change with its reason. Leave the trial itself to the next.

Final message: what you changed and why, what you left though you doubt it, and whether the trial may run.`, { label: 'attack the design', phase: 'Attack', model: 'opus' })

phase('Trial')
const trial = await agent(`Run the trial of the reading, as planned in the worktree, and measure it.

${COMMON}

The design was attacked and mended:
${attack}

Run the readers on the planned stretches in cheap sessions: each with FORTRESS_HEADLESS=1, its own --session-id, no tools, none may start workers; log what each costs; at most 600K tokens written for all readers together, stop there. Look at the first real answers of each reader before the rest runs.
Measure against the marks that exist: of the hand points how many were found, merged, missed; what was marked that is none; of the hand ties how many lead to the same record, by distance; the known mistakes and decisions; how alike two readers cut the episodes; where the kinds are confused. Read twenty disagreements yourself: who is right, the hand or the reader? The hand marks are not the truth.
Then say which reader and effort to take, whether one reading carries all the tasks or should be two passes over the same text, and what the whole conversation (257 parts) would cost, with the parts that hold no word of the curator's left out.
Write TRIAL.md beside READING.md, commit and push.

Final message: the numbers in plain sentences, the reader you would take, the cost of the whole, what surprised you.`, { label: 'run the trial', phase: 'Trial', model: 'opus' })

phase('Use')
const use = await agent(`Show what scripts alone can now answer from the building blocks, and judge each block.

${COMMON}

The trial is done:
${trial}

With the lenses that the trial left in ${S}/reading-trial/ and those that scripts made (files, commits, runs, workers, quotes), and with no model, answer real questions on the stretches that were read, each by a short script in the worktree:
1. Where did this thread begin? For one message in a wall of text, the chain of ties back to its start.
2. Which points of the curator's never got an answer?
3. What did the coordinator promise, and what closed it? Take today's two checks of promises (${S}/inventory-2026-12-24.md, inventory-workbench.md) in as open points, and close what a commit or the curator's own word has closed since. What is open now?
4. When the curator quoted something from before a compaction, what did the coordinator do before it answered: transcript, record, a worker, nothing? Was the thing in the compaction's summary? Did a correction follow?
5. The corrections, each with what was in hand and how full the context was: the raw material of the study of mistakes.
6. Two of the 28 questions of QUESTIONS.md.
Where the answer is wrong or can't be given, say which block is at fault: the kinds, the ranges, the ties, the episodes, or the reader.

Then BLOCKS.md beside READING.md, and as your final message the same text for the curator, at most 5,000 characters, to be listened to: what the reading leaves behind, with one real line of each block in plain words; what scripts could answer from it, with three real answers; which block holds, which does not and what to change; how the two studies would now run on it; what the whole would cost and in which order; what is the curator's to decide. Commit and push.`, { label: 'use the blocks', phase: 'Use', model: 'opus' })

return { design, attack, trial, use }