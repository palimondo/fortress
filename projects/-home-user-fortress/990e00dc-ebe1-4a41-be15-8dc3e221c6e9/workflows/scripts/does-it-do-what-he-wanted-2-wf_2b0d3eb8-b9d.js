export const meta = {
  name: 'does-it-do-what-he-wanted-2',
  description: 'Fable looks at the two orders added later, and at how its own objections were met',
  phases: [{ title: 'Check' }],
}
phase('Check')
const O = '/tmp/claude-0/s/118795807115/scratchpad/overnight'
const prompt = `Earlier tonight a Fable worker checked the night's mends to a project's way of working against the words of its curator, who is asleep and asked for Fable as insurance: "Try to fix whatever is broken so that it is as I wanted it to have it." Its report is ${O}/fable2/REPORT-check.md. You take over where it ended. Two things are open: two orders of the curator's that were added to the branch while it read, and whether its own objections were met.

THE PROJECT. /home/user/fortress revives Fortress, an experimental language of Sun Labs. A coordinating session (an AI model) plans batches of changes with the curator, sends workers, and keeps a record. In a batch each change, a rung, has a worker, then a skeptic who attacks and mends it. Then comes one big test, the gate, and a judge rules on its red lines.

THE TWO ORDERS, by the curator's words (dictated):
- 18 November, 15:49 UTC: "I would like to have that addition you proposed for the skeptic, that it first judges the diff from code. Is it like before running? And then it, since we allowed the skeptic to fix the issues, it would then like first compress or minimize the worker's implementation and also focus on the correctness, right? So that seemed harmless. And I think that covers also the minimal tests. [...] I don't want to add additional ceremony. If the skeptic sees the edit case that was covering some branch, like that [...] the worker is adding some kind of safety net around the case that it is modifying, I think that's fine. We do not need to force the worker to perform some kind of ablation testing."
- 23 December, 17:03 UTC, on the proposal that a plan names beforehand each test that goes away: "do we really need to plan losses declared? Like, it is part of the, I don't know whether it's section of a report that the worker writes or its skeptic writes. The whole reasoning is there, so the judge can just read it. We do not need to declare it somehow up front. And yes, allow the judge to apply common sense reasoning. Oh my god, this is such a stupid lawyerly shit."
To see one in its place: python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ada22f19-5d31 -C 2 --who both (the first), 95bddde2-18ce -C 3 --who both (the second).

READ with the Read tool: ${O}/fable2/REPORT-check.md; ${O}/fable2/since-the-check.diff, all that changed on the branch since that check; ${O}/for-his-yes.md, what waits for the curator; then whole, in the worktree /home/user/fortress-overnight: explorations/coordinator/batch-roles/skeptic.md, rung.md and judge-tree.md, and .claude/skills/coordinator/references/batch.md, "The landing".

ANSWER, in this order:
1. The skeptic, and the losses: does each text, as the agent will read it, bring about what the curator wanted? Yes, partly or no, with the words that decide it. Did more come in than was asked for?
2. The objections of REPORT-check.md, sections 1, 2, 3 and 5, one line each: met, met in another way, or still open. Two were not followed. On its fault (c) the writer found that the sentence in tools/record-landing/routing.md speaks of citations of PLAN by line and not of code: check it. And the entries under the threshold wait for a pass over the whole file that no text plans.
3. What do the last changes break?
4. Would you let the branch in as it stands? If not, name the one thing that has to change first.

It is a judgement and no survey. Plain, complete sentences. Write your report to ${O}/fable2/REPORT-check-2.md with a Bash heredoc, under 900 words. Change nothing else, anywhere: a batch is being tested in /home/user/fortress, so write no file there, commit nothing, run no build and no suite. Start no agents. Your final message is the report in short, under 300 words.`
return await agent(prompt, { label: 'fable-second-look', phase: 'Check', model: 'claude-fable-5-1', effort: 'high' })