export const meta = {
  name: 'skill-changes-page-after-46',
  description: 'The page of the changes to the workers\' skill gets the changes made after climb batch 46\'s landing',
  phases: [{ title: 'Page' }],
}
phase('Page')
return await agent(`Read your brief and follow it: /home/user/fortress/explorations/coordinator/tools/record-landing/page.md

It is written for a record landing. This is a round of changes after climb batch 46's landing, so some of its terms read so:
- The base before the changes is 851458d0ff, and the end is main's head. Only .claude/skills/fortress-repo/ is shown. The commits that touch it: 67f93112f2, 3fd82b4d99, d6a4eb1686.
- The writer's tasks and reports and the cold read are in /home/user/fortress/tmp/after46-skills/ (task-1.md, writer-1.md, cold-read.md, task-2.md, writer-2.md, task-3.md). Point 7 of the first task and the commits 1b064c017e and 518625eb91 are not of this skill.
- The page: https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P, its source /home/user/fortress/explorations/coordinator/pages/fortress-repo-changes.html.
- Two of the changes bring back words of the curator's, who asked for them on 17 December 2026 (tests of one kind in one file) and on 1 November and 28 October 2026 (the record-keeping of the workers without special forms). Say so in the reasons of these items, with the day; the words are in task-1.md.
- The page is long and has many items that the curator has not read. Fold where your brief says to fold.

Commit nothing. Return what your brief asks for, in short.`, { label: 'page: fortress-repo changes', phase: 'Page', model: 'opus', effort: 'high' })