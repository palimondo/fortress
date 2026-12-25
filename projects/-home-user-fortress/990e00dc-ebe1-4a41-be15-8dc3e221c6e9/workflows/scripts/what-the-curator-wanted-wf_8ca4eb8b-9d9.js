export const meta = {
  name: 'what-the-curator-wanted',
  description: 'Fable reads the talk of 25 December by itself: what you ordered, why, and what is not so',
  phases: [{ title: 'Read', detail: 'Fable 5.1 reads the talk and checks the tree' }],
}
phase('Read')
const prompt = `You are the second pair of eyes that the curator of this project asked for. Work alone and form your own judgement: nobody tells you here what others think is broken.

THE PROJECT. /home/user/fortress revives Fortress, an experimental language of Sun Labs. The curator directs it from a phone, by dictation, and reads little code. A coordinating session (the "coordinator", an AI model with a long context) talks with the curator, plans batches of changes, sends workers, and keeps a record: FACTS (what is so in the tree and the language), POSITIONS (what the curator decided), a gap ledger, PLAN, and two skills, one for the coordinator and one for the workers. The curator designed this process over four months.

WHAT HAPPENED. On 25 December the curator asked the coordinator for eight hours, one question at a time, why the record keeps growing and why the process doesn't run as designed. Late in the evening the curator wrote that the steering wheel seems connected to nothing, and gave this order before going to sleep (dictated, slips and all):

"I wanted to ask what are the corrective measures and that you should apply them by yourself. But I'd rather have some insurance. Have a fable. Get that context from the chat and you two collaborate on something. And you should always go from the workbench using annotations and get what I really wanted. Like apply the questions. Go to sources. Why did I design it the way I designed it? Try to fix whatever is broken so that it is as I wanted it to have it. And then in the morning, I'll see where we go from there. [...] You have serious instruction following issues."

THE TALK, in full, both sides, lies ready. Read both files whole, first, with the Read tool:
- /tmp/claude-0/s/118795807115/scratchpad/overnight/fable/talk-1-before-the-compaction.txt ("HE" is the curator, "I" the coordinator; times are UTC)
- /tmp/claude-0/s/118795807115/scratchpad/overnight/fable/talk-2-after-the-compaction.txt
Take the curator's intent from the curator's words there, and not from the coordinator's restatements, which are often wrong.

THEN look at the texts that people act by today, as far as your questions need them:
- the coordinator's skill: /home/user/fortress/.claude/skills/coordinator/SKILL.md and its references/ (batch.md, record.md, delegating.md, consolidation.md)
- the workers' skill: /home/user/fortress/.claude/skills/fortress-repo/SKILL.md and references/records.md
- how a batch is prepared and run: /home/user/fortress/explorations/coordinator/climb-batch-workflow.md (the manual) and /home/user/fortress/explorations/coordinator/batch-roles/ (one file for each role)
- the update of the record after a batch: /home/user/fortress/explorations/coordinator/tools/record-landing/ (README.md and the briefs)
- the process that rewrites single facts: /home/user/fortress/explorations/coordinator/tools/record-clarity/README.md
- the evidence of the day's questions: /home/user/fortress/explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/ (WALKTHROUGH.md, evidence/)
For older words of the curator's: python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py (run it bare for its help; --grep WORDS --short, and ID -C 2 for the place). Write what it prints to a file in your folder and read it from there with the Read tool.

YOUR REPORT answers these, in this order:
1. What did the curator want this process to do, and why, by the curator's own words? Say it in ten lines at most, each with a quote and its time.
2. What in it is not so today? For each: the words that ordered it, what the texts or the practice say instead, where, and how sure you are. Rank them by what it costs the curator, not by how easy they are to mend.
3. For each of the first few: the smallest change that would make it so, in which file, and what could go wrong with it. Where the coordinator already announced a mend in the talk, look at the mended text itself and say whether it does what was wanted.
4. What has the coordinator still not understood of what the curator said on this day? Quote the curator's sentence and the coordinator's reading beside it.
5. What would you leave alone, though it was called broken?

It is a judgement and no survey: a few things seen rightly are worth more than a full list. Write plain, complete sentences. Write the report to /tmp/claude-0/s/118795807115/scratchpad/overnight/fable/REPORT-fable.md with a Bash heredoc. Change nothing else, anywhere: a batch of code changes is being tested in /home/user/fortress at this moment, so write no file there, commit nothing, run no build and no suite. Other agents work on the same question in /tmp/claude-0/s/118795807115/scratchpad/overnight/; don't open their files, so that your reading stays your own. Start no agents.

Your final message: the report's five answers in short, under 500 words.`
const r = await agent(prompt, { label: 'fable-reads-the-talk', phase: 'Read', model: 'claude-fable-5-1', effort: 'xhigh' })
return r