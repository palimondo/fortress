export const meta = {
  name: 'fable-reviews-the-studies',
  description: "Fable reviews the two studies' plan from the curator's own words",
  phases: [{ title: 'Review', detail: 'one Fable 5.1 worker' }],
}
phase('Review')
// claude-fable-5-1 is Fable 5.1; the Agent tool can start only 5.2
return await agent(`Review a plan from the words of the one it is for. The curator of the Fortress revival (/home/user/fortress), who directs it by dictating on a phone, does not know whether the coordinator has understood what the two studies of our way of working are for: "I still don't understand whether you have redesigned them around the workbench substrate that they leave behind useful work. So there, I would prefer a Fable review of those plans before they start. From my words, of course. And what I would like to hear back is a reflection of what those goals are."

First their words, before the plan. Print them with
python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py 2026-12-24T08:39 2026-12-24T15:35 --who curator
(--help gives the rest; -C 1 on an ID shows what a message answers). They speak of the two studies from 08:39 on, of the workbench from 09:03, of lenses, topics, memory and building blocks from 09:21 and again from 14:12, of the pilots, the parallel runs and the scouts after that. Go back further where a study's origin lies earlier. Then write down for yourself, before you open the plan, what each study is to change in the daily work and what it is to leave behind.

Then the plan: /tmp/claude-0/s/942566632896/scratchpad/two-studies-on-blocks.md, and what it rests on: /tmp/claude-0/s/942566632896/scratchpad/one-reading-parallel.js (the workflow, above all its stages Read, Check and Use), READING.md in /home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks/ if it is there, the workbench's REQUIREMENTS.md and the two PILOT.md under explorations/coordinator/process-engineering/workbench/ in /home/user/fortress. Change nothing and commit nothing but your own file.

Judge: does the plan meet the goals as the curator gave them, or as the coordinator retold them? What will the curator have in hand a week later that they lack now? Does each study leave a lens that others can use, and which use? What in it is study for its own sake? What is missing that they asked for? Is the reading of the whole conversation worth its cost for this, and what is the least of it that would do? In which order, what in parallel?

Write to /tmp/claude-0/s/942566632896/scratchpad/fable-studies-review.md, and as your final message the same text, at most 7,000 characters, for the curator to hear: plain short sentences, no table, no codes.
1. The goal of each study, in your own words, with the one or two sentences of theirs that show it best.
2. Where the coordinator's plan meets it and where it does not.
3. What each leaves behind, and who uses it next.
4. What to change before it starts.
5. What only the curator can decide.`, { label: 'Fable 5.1 on the two studies', phase: 'Review', model: 'claude-fable-5-1', effort: 'high' })