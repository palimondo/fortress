export const meta = {
  name: 'fable-reads-his-words',
  description: "Fable's own interpretation of the curator's words on lenses as building blocks",
  phases: [{ title: 'Interpret', detail: 'one Fable 5.1 reader, given his words and not the coordinator\'s reading of them' }],
}
phase('Interpret')
// claude-fable-5-1 is Fable 5.1
const text = await agent(`You interpret the words of the curator of the Fortress revival (/home/user/fortress), who directs the project by dictating on a phone. The coordinator, the session that talks to him, has its own reading of them and does not tell you what it is. Your independent reading is what is wanted.

His words, 14:12 UTC today, on two studies of how the project works, one of the coordinator's repeated mistakes, one of how he questions and decides:

"I dislike something about what you just said. Like, the point is, we need now to design these workflows so that their processing produces useful, reusable lenses. You know, like if we now have workers read each and every message between you and me, we need to extract topics. Like, imagine we are doing the memory lens, hierarchical, associative, whatever. Like, you need to start here to think what building blocks can I decompose this problem into, which produce another layer of the substrate that can feed other part of this vision. Do you understand the framing?"

What you need to know is in these, read them yourself and as much of them as you need:
- /home/user/fortress-workbench/explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md: the workbench, the substrate that he means, in three stages: filter, lenses, outputs. DESIGN.md and STUDIES.md beside it.
- /home/user/fortress-workbench-studies/explorations/coordinator/process-engineering/workbench/failures/README.md and understudy/README.md, and reading/read.py with the readers' prompts: the two studies as planned.
- His own messages, the best source for what he is after: python3 /home/user/fortress-workbench-studies/.claude/skills/coordinator/scripts/workbench.py 2026-12-24T06:43 now --who curator prints those of today; --help gives the rest. On the vision, above all those of 06:50 to 09:55 and 11:30 to 14:12 UTC.
- What was made by hand before: explorations/coordinator/process-engineering/conversation-inventory-2026-12-23/ (663 points, 45 topics) and text-spirals-2026-12-23/ in /home/user/fortress; explorations/reviews/project-memory-2026-12-24/QUESTIONS.md (28 real questions that a memory should answer).
Change nothing and commit nothing. Read no file of the pilots that run now.

Then write, in plain words that he can listen to, no table, no codes, at most 9,000 characters:
1. What he means: the idea under the words, and what he dislikes in the studies as planned.
2. The building blocks. If each message is read once by a model, what should that one reading leave behind, so that the most later things can be built from it and nothing is read twice? For each block: what one line of it says, with a real example from today's talk; whether a script, a cheap model or a strong one makes it; which blocks it stands on; and which parts of the vision it feeds: the study of the mistakes, the one of how he decides, the topic map, the episodes, the memory, the older talk that comes back, the open work, the way out of a wall of text. Keep the number of blocks as small as the vision allows, and say which you left out and why.
3. What each of the two studies then is, in terms of the blocks: what is left of it that no block gives.
4. What must be right from the start because it can't be added later without reading everything again, and what can wait.
5. How to try it cheaply on a few stretches before the long run, and what would show that a block is no good.
6. Where his words leave something open, or where you think that he is wrong.

Your final message is this text, and only this text.`, { label: 'Fable 5.1 on his words', phase: 'Interpret', model: 'claude-fable-5-1', effort: 'high' })
return text