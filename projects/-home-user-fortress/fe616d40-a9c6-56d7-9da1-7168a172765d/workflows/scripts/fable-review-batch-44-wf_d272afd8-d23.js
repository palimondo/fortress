export const meta = {
  name: 'fable-review-batch-44',
  description: 'One Fable 5.1 read of the record of climb batch 44 before its launch',
  phases: [{ title: 'Review' }],
}
phase('Review')
// Fable 5.1
const r = await agent(`You are the last fresh reader of a batch record before its launch, in the Fortress revival repository, /home/user/fortress. Load the \`fortress-repo\` skill first, and the parts that your reading needs; read \`references/revival-changes.md\` whole.

Read \`explorations/coordinator/CLIMB-BATCH-44.md\` whole. It is the plan of one batch in two runs. Section 1 is for the curator, the person who directs the revival; section 2 says how it is run; section 3 holds one section for each rung, and that section is, word for word, the brief of the worker who does it. The curator has approved the contents and given the go, on condition of this review. He will not read the record: your review stands in place of his reading. He wants no question put to him; what is open, the coordinator decides.

What the batch must bring: repairs with a known cause and a known answer, no new design, no step that needs his judgement, nothing of the original team's work lost, both paths giving one answer, and no fault that a run would discover late and at great cost.

Look for what would go wrong. In particular:
1. Is the answer of each step really given by the specification, the team's text or code, or a decision in \`explorations/coordinator/POSITIONS.md\`? Check it at the source, not in the record's own words. Name each step that is really a matter of judgement, or that goes against a decision or against his words on file (\`explorations/coordinator/HELD.md\`, the sections of 21 to 23 December).
2. Is a step's repair at the right place, or does it cure the symptom beside the cause? Read the code at the places that decide it.
3. Would a worker who has only its section and the text named "What every agent of run N reads first" do the right thing? Name what would mislead it, what is missing, and what it would needlessly do.
4. Do two rungs undo each other, or need each other, where "How the rungs meet" does not say so?
5. Section 1, "Decided without you" and "What it deletes": is each default that changes what a user sees, and each piece of the team's code that goes, really there, in words that he understands, and true?
6. "What is refused from now on": which of these refusals would hit a program that is right?

Known and in work, so no finding: places between two @@ signs, which wait for reports; the rehearsal of run 1's patches on one tree; five trials for run 2 (W5, M1, E1, F1, A3); the choice for \`=\` where no type holds both numbers, which has a study and a review of its own.

You may run small programs on both paths with the finished build in /home/user/fortress-base43b, read only, with private caches in your scratch space (the skill says how), one process at a time at \`nice -n 19\`: the machine is shared. No build and no suite. Do not edit the record.

Write your review with Bash, in a heredoc with a quoted delimiter, to \`explorations/coordinator/evidence/climb-batch-44-fable-review.md\`: first ten lines at most that say whether the batch may start and what must change before; then the findings, the gravest first, each with its place in the record, what is wrong, the evidence at file:line, and the change that you propose, in words that can go into the record; then what you checked and found right, in a few lines. Sort them: must change before run 1; must change before run 2; a wording only. Few and sure findings are worth more than many. Commit that one file by its path on \`main\` (footer lines: "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB"; no model name in the commit) and push it: \`git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable\`, in a call of its own. The checkout is shared: touch nothing else in it.

Your final message: the first lines of the review and the list of findings, one line each.`, { label: 'fable-review', phase: 'Review', model: 'claude-fable-5-1' })
return r