export const meta = {
  name: 'fable-checks-the-later-changes',
  description: 'Fable checks the later changes of the night against your words, which I had promised and not done',
  phases: [{ title: 'Check' }],
}
phase('Check')
const r = await agent(`You check changes of text against what the curator of a project ordered. The project is /home/user/fortress, the revival of the programming language Fortress. A coordinating session (an AI) runs it for the curator, who directs it from a phone. On the night of 25 to 26 December 2026 the coordinator changed the texts by which its agents work, at the curator's order: "Try to fix whatever is broken so that it is as I wanted it to have it", with Fable as "insurance". A Fable worker has checked the first part of the changes. The later part went in without that, although the coordinator had promised that Fable checks every change against the curator's words. You do it now.

The changes: /tmp/claude-0/s/942566632896/scratchpad/fable3/skills-and-roles.diff (in the skills, the roles of a batch and its manual, from 3d82b9173c to f6a317f1b7). Part of it is the routine update of the worker skill after a batch, commits bc7448f2fb and f2141b89ad: look at those only where they touch how somebody works. The others are 0bb2a38eca, 1833f2d8dc, d645cc493b, 0a7ae31dfb, 67f93112f2, 1b064c017e, 3fd82b4d99, d6a4eb1686, 7b7dde9871, 518625eb91; git show gives each with its message.
The curator's words, collected with their times: /tmp/claude-0/s/942566632896/scratchpad/fable3/what-he-ordered.md and carried-today.md beside it. They are another agent's collection: where a change hangs on a word, look the message up at its source (python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2; write its output to a file in your folder and read it from there).

For each change that alters how somebody works: does it do what the curator wanted, by which words? Did something drop out that the curator had ordered or that protected something real (compare with the text before AND with the orders)? Does it ask more than was wanted? Then say what has to be mended, in which file, with the smallest change. Look also at one loss that the writer itself named: nobody asks a worker outside a batch any more whether a trial build favoured library code (decision P-190).

Judge, don't survey. Plain, complete sentences. Write /tmp/claude-0/s/942566632896/scratchpad/fable3/REPORT-check-3.md with a Bash heredoc. Change nothing else, commit nothing, start no agents. Your final message: what has to be mended, in under 250 words, or that nothing has.`, { label: 'fable-later-changes', phase: 'Check', model: 'claude-fable-5-1', effort: 'xhigh' })
return r