export const meta = {
  name: 'overnight-mends-cold-read',
  description: 'Two fresh readers read the mended process texts as those who will work by them',
  phases: [{ title: 'Cold read' }],
}
phase('Cold read')
const T = '/home/user/fortress-overnight'
const head = `Read your standing brief first: ${T}/explorations/coordinator/skill-cold-read-brief.md. Two things in it differ for you. The tree is ${T}, a worktree on the branch wip/overnight-mends: where the brief names /home/user/fortress, take the same path in ${T}, and open nothing under /home/user/fortress itself, where a batch is being tested. And the only thing you write is your report, with a Bash heredoc, at the path below. Change no file of the tree and commit nothing. Start no agents.

# Your task

`
const coordinator = head + `The skill: \`coordinator\`. The commit before the change: ac3255ea00. The changed parts: \`.claude/skills/coordinator/SKILL.md\` ("The boot", step 4), \`references/batch.md\` ("Planning it", "The workflow", "Before the launch", "The landing", "What the post-batch review is asked"), \`references/record.md\` ("The pass"), \`references/consolidation.md\` (its first lines). \`references/sources.md\` is not yours.

You are the coordinating session. Say for each changed section at which moment it comes to mind and what you would do because of it. For the paragraph "A remedy is a guess until somebody has seen it work", say at which moments of your work you would have \`references/batch.md\` in front of you, and whether you would write that line in a commit that mends a skill or a script on an ordinary evening between two batches.

Your report: /tmp/claude-0/s/118795807115/scratchpad/overnight/cold-read-coordinator.md. Your final message is the same report in short, under 400 words.`
const roles = head + `The texts here are no skill. They are the files that tell each agent of a batch what its role is, so read them in place of a skill's parts, and leave out the brief's step 1. The commit before the change: ac3255ea00. Read each file whole, in the role that it is written for:

1. \`explorations/coordinator/batch-roles/planner.md\` (new). You are a fresh worker that was told: "Plan climb batch 47, by \`explorations/coordinator/batch-roles/planner.md\`. The target is PLAN's next one." You have the \`fortress-repo\` skill and nothing else. After it read what it names in \`explorations/coordinator/climb-batch-workflow.md\`, since you would. Don't carry out the load, and plan nothing. Say what you would do in your first ten calls, and what you would put on a worker's list and what not.
2. \`explorations/coordinator/batch-roles/rung.md\`. You are a worker that repaired one defect of the compiler: printing a whole array used to crash and now it prints. What do you hand in under "For FACTS"? And if on the way you had learned that a size read as a value is a \`ZZ32\`?
3. \`explorations/coordinator/batch-roles/record.md\`, steps 1 to 8 and "The pass". You keep the record of a batch in which that worker's two drafts arrive, and in which the code moved by 40 lines under a fact that cites \`CodeGen.java:6379\`. What do you do with each?
4. \`explorations/coordinator/batch-roles/reviewer.md\`, point 3.

Where two of these files rule on one moment and pull apart, say so.

Your report: /tmp/claude-0/s/118795807115/scratchpad/overnight/cold-read-roles.md. Your final message is the same report in short, under 400 words.`
const r = await parallel([
  () => agent(coordinator, { label: 'reads-as-the-coordinator', phase: 'Cold read', model: 'opus', effort: 'high' }),
  () => agent(roles, { label: 'reads-as-the-roles', phase: 'Cold read', model: 'opus', effort: 'high' }),
])
return r