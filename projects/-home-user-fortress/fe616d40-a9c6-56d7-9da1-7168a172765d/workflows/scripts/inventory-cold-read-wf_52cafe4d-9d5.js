export const meta = {
  name: 'inventory-cold-read',
  description: 'A fresh reader reads the new text on the inventory in the coordinator skill',
  phases: [{ title: 'Read' }],
}
phase('Read')
return await agent(`Read your standing brief first and work by it: /home/user/fortress/explorations/coordinator/skill-cold-read-brief.md

Your task. The skill: coordinator. The commit before the change: 78e62a3ec2. The changed parts: .claude/skills/coordinator/SKILL.md, references/analysis.md ("Asking what is owed"), and the two texts of a hook, .claude/skills/coordinator/scripts/inventory/session.md (what the coordinating session is told when a list comes; the four parts are used one by one, never all together) and reader.md (what a fresh small model is asked, so read this one as that reader). Sources.md is not yours.

Your final message is the report, under 500 words.`, { label: 'cold-read', phase: 'Read', model: 'opus', effort: 'high' })