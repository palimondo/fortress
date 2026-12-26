export const meta = {
  name: 'does-it-do-what-he-wanted',
  description: 'Fable checks the night\'s mends against your words before anything goes in',
  phases: [{ title: 'Check' }],
}
phase('Check')
const O = '/tmp/claude-0/s/118795807115/scratchpad/overnight'
const prompt = `The curator of this project asked for you as insurance: "I'd rather have some insurance. Have a fable. Get that context from the chat and you two collaborate on something. And you should always go from the workbench using annotations and get what I really wanted. [...] Why did I design it the way I designed it? Try to fix whatever is broken so that it is as I wanted it to have it."

Earlier tonight a Fable worker read the curator's talk of 25 December and wrote what the curator wanted, what is not so, and the smallest mends. A second reader did the same from older messages. The coordinating session then decided what is mended tonight, and a writer worded it. Nothing has gone in yet. You say whether each change does what the curator wanted, and what it broke.

THE PROJECT. /home/user/fortress revives Fortress, an experimental language of Sun Labs. The curator directs it from a phone, by dictation, and reads little code. A coordinating session (an AI model with a long context) plans batches of changes with the curator, sends workers, and keeps a record: FACTS, POSITIONS (the curator's decisions), a gap ledger, PLAN, and two skills.

READ, in this order, with the Read tool:
1. ${O}/fable/REPORT-fable.md: the first Fable's report, with the curator's words and times.
2. ${O}/what-he-ordered.md: the second reader's, from the curator's older messages, with their IDs.
3. ${O}/DECISIONS.md: what the coordinator decided for tonight, and what it left.
4. ${O}/fable2/the-night.diff: all changes, seven commits on the branch wip/overnight-mends.
5. ${O}/for-his-yes.md: one more change, only drafted, which waits for the curator's yes.
Then the changed files whole, where a change can only be judged in its place. They stand in the worktree /home/user/fortress-overnight. The talk itself: ${O}/fable/talk-1-before-the-compaction.txt ("HE" is the curator) and talk-2-after-the-compaction.txt, for any sentence of the curator's that you want to see in its place. Take the curator's intent from those words, and not from anybody's restatement.

Two facts from tonight that the reports don't have. The script that lists the facts for the clarity workflow, run on climb batch 46's record, gives 94 of the batch's own (13 new, 81 reworded beyond their numbers) and 41 older ones from beside the batches. An entry cost 130K to 300K tokens on 4 and on 25 December, and a whole batch costs 12 to 13 million. DECISIONS.md was written when the estimate was some 20 entries for a landing.

ANSWER, in this order:
1. For each of the changes 1 to 6 in DECISIONS.md: does the text, as an agent will read it, bring about what the curator wanted? Yes, partly, or no, with the curator's sentence that decides it. Read it as the agent will: at what moment does it have this text before it, and what does it then do?
2. What did a change break, or what does it now contradict, in the changed files or in another text that the same agent reads? Look for it: search the skill, the role files, the manual, the tools' READMEs and briefs for what still says the old thing.
3. Point 1 costs more than was thought. What would the curator want here, by the curator's own words on cost, on quality and on "one process"? Say what you would do at climb batch 46, and which sentence of the text has to change for it, if any.
4. The drafted sentence in for-his-yes.md: is it what the curator needs? If not, what is?
5. Which single change of tonight would you take back, if you had to take back one, and why? If none, say so.

It is a judgement and no survey. For each fault give the file, the words, what goes wrong because of them, and what the text has to bring about. You need not word it: a writer does that. Write plain, complete sentences.

Write your report to ${O}/fable2/REPORT-check.md with a Bash heredoc. Change nothing else, anywhere: a batch is being tested in /home/user/fortress at this moment, so write no file there, commit nothing, run no build and no suite. Start no agents.

Your final message: the five answers in short, under 500 words.`
return await agent(prompt, { label: 'fable-checks-the-mends', phase: 'Check', model: 'claude-fable-5-1', effort: 'xhigh' })