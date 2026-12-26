export const meta = {
  name: 'cold-read-of-the-leftovers',
  description: 'A fresh reader looks at five small changes to the coordinator skill and the batch roles',
  phases: [{ title: 'Read' }],
}
phase('Read')
return await agent(`Your standing brief: /home/user/fortress-leftovers/explorations/coordinator/skill-cold-read-brief.md. Read it and follow it, in the worktree /home/user/fortress-leftovers (sparse; branch wip/overnight-leftovers).

The commit before the change: 0bb2a38eca. The changes: git -C /home/user/fortress-leftovers diff 0bb2a38eca HEAD. Two readers' roles are in it, so read each change as its own reader:
- .claude/skills/coordinator/references/ (batch.md "The landing" step 4, pages.md, delegating.md): the coordinating session, at the moment when it does that step.
- explorations/coordinator/batch-roles/judge-tree.md: the agent that rules on a red gate, with its message and its role's files alone.
- explorations/coordinator/tools/suite-compiled/README.md: whoever repairs or runs that step.
Hold what the last two say about the tool against explorations/coordinator/tools/suite-compiled/judge.py and explorations/coordinator/batch-roles/landing.md, step 2.

Change and commit nothing. It is a small change: answer in under 300 words, only what somebody would do wrongly because of the new words.`, { label: 'cold-read', phase: 'Read', model: 'opus', effort: 'high' })