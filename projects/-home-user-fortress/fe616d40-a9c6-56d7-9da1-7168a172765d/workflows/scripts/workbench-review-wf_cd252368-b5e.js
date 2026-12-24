export const meta = {
  name: 'workbench-review',
  description: 'Review of the workbench, the substrate for our process studies: are its requirements the right ones, and does the design meet them? One Fable reader',
  phases: [{ title: 'Review' }],
}
const R = '/tmp/claude-0/s/942566632896/scratchpad/workbench-review'
const C = '/tmp/claude-0/s/942566632896/scratchpad/transcript-tool/copy/conversation'
phase('Review')
// claude-fable-5-1 is Claude Fable 5.1
const out = await agent(`You review the requirements and the design of a system before it is built. It is called the workbench. The project is the Fortress revival (repository /home/user/fortress), where one person, the curator, directs a coordinating Claude session, which briefs many workers. They study their own way of working again and again: post-mortems, costs, what the curator asked and decided. Each study took what it needed out of the session transcripts with a script of its own. The workbench is to be the common ground of all such studies, and of a memory of the project that may later rest on it.

Read whole:
- ${R}/REQUIREMENTS.md, ${R}/DESIGN.md, ${R}/README.md, ${R}/STUDIES.md
- the two studies that will be the first on it: ${R}/study-failures.md, ${R}/study-understudy.md
- the curator's own words of today, from which the requirements were drawn, in the prototype's text form: ${C}/2026-12-24T06-36.c252.fe616d40.txt. Lines that start with § are the script's. It is also a sample of what the system produces; the .jsonl beside it is its base.
Look into the repository where a claim needs it: explorations/coordinator/process-engineering/, the postmortem folders beside it, explorations/reviews/project-memory-2026-12-24/ (the earlier attempts at a memory, and 28 real questions). Read only; a batch runs on this machine, so run no build and nothing heavy, and leave every file of the repository as it is.

Judge:
1. The requirements: do they say what the curator asked for and what the studies need? What is missing, what is there that nobody needs, which two contradict each other, and which one is a solution in disguise?
2. The design: does it meet each requirement of the first day? Go through them by number. Where would it fail in use? Take three questions of your own that a study could ask next month, one of them about what the coordinator had in hand at a moment, and walk them through the design.
3. What can't be changed later once data and studies rest on it: are these decisions right, and are they all named?
4. The size of the first version: what is the least that would already serve the two waiting studies, and what in the plan can wait?
5. The way to a memory (episodes, topics, connections, something that brings the related past up by itself): does anything here close it, or make it needlessly hard?

For each finding give the place, the evidence, what goes wrong because of it, and the smallest change that repairs it. Sort them: must change before anything is built; should change in the first version; can wait; a question that only the curator can answer, with its options and what each gives up. Say also what is right and should be kept as it is, where a later editor might be tempted to change it. If you find nothing in a part, say so.

Write the review with a Bash heredoc to ${R}/fable-review.md. Your final text is its short form for the coordinator, at most 400 words.`, { label: 'review', phase: 'Review', model: 'claude-fable-5-1', effort: 'high' })
return out