export const meta = {
  name: 'overnight-mends-cold-read-2',
  description: 'A fresh reader reads the skeptic\'s mended instructions and the rule on lost tests',
  phases: [{ title: 'Cold read' }],
}
phase('Cold read')
const T = '/home/user/fortress-overnight'
const p = `Read your standing brief first: ${T}/explorations/coordinator/skill-cold-read-brief.md. Two things in it differ for you. The tree is ${T}, a worktree on the branch wip/overnight-mends: where the brief names /home/user/fortress, take the same path in ${T}, and open nothing under /home/user/fortress itself, where a batch is being tested. And the only thing you write is your report, with a Bash heredoc, at the path below. Change no file of the tree and commit nothing. Start no agents.

# Your task

The texts here are no skill. They are the files that tell each agent of a batch what its role is, so read them in place of a skill's parts, and leave out the brief's step 1. The commit before the change: 3e084b5fc2. Read each file whole, in the role that it is written for:

1. \`explorations/coordinator/batch-roles/skeptic.md\`. You are the skeptic of a rung whose worker has moved a value from a parameter into a field, repaired the defect, and added five test cases. Say what you would do, call by call, from your start until the first program of your own runs. When do you read the report? When do you trim, and when do you build?
2. \`explorations/coordinator/batch-roles/rung.md\`. You are a worker whose change makes a JUnit test pointless, so you delete it. What do you write, and where?
3. \`explorations/coordinator/batch-roles/judge-tree.md\`. The gate is red on two lines: a unit-test class has one test fewer, and a program that passed compiled before now fails. A rung's report gives a reason for each. What do you read, and what do you rule?
4. The list of a rung's fields in \`explorations/coordinator/climb-batch-workflow.md\`, "The manifest and the scatter". You are the planner. A rung will take a test away. What do you write into the manifest?

Where two of these files rule on one moment and pull apart, say so.

Your report: /tmp/claude-0/s/118795807115/scratchpad/overnight/cold-read-2.md. Your final message is the same report in short, under 300 words.`
return await agent(p, { label: 'reads-as-skeptic-worker-judge', phase: 'Cold read', model: 'opus', effort: 'high' })