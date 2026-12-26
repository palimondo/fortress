export const meta = {
  name: 'cold-read-after-46',
  description: 'A fresh reader reads the changed parts of the workers\' skill as a worker would',
  phases: [{ title: 'Cold read' }],
}
phase('Cold read')
return await agent(`Read your brief and follow it: /home/user/fortress/explorations/coordinator/skill-cold-read-brief.md

Your task: the skill \`fortress-repo\`. The commit before the change is 851458d0ff, and the change ends at 67f93112f2. The changed parts: references/tests-writing.md ("Where a test goes, and how it passes", and what the section says of a new file elsewhere in the part), references/records.md ("What every report holds", "Timings and citations", "Writing to the record"), references/gate.md ("The suite on the compiled path"), references/compiler.md ("Before an edit", "What the code generator does", "The runtime", "The checker's time"). The diff shows each place. You are a worker who repairs a defect of the compiled path in a tree of your own, writes its test, and hands over what you found out.

Write your report with a Bash heredoc to /tmp/claude-0/s/942566632896/scratchpad/after-46/cold-read.md, and return its flags in short, the weightiest first. Change nothing else.`, { label: 'cold read: fortress-repo', phase: 'Cold read', model: 'opus', effort: 'high' })