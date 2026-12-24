export const meta = {
  name: 'the-pilot-of-the-index',
  description: 'Which model, at which effort and piece size, marks our conversation well enough for its price; do scripts then answer three real questions; and Fable on whether the big run is the right job',
  phases: [{ title: 'Pilot', detail: 'nine readings of one text, compared by price; then the proof' }, { title: 'Judge', detail: 'two who had no part in it' }, { title: 'Fable', detail: 'is the big run the right job, in this form' }],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad', RB = '/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks', W = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py'
const G = `The curator of the Fortress revival wants the whole conversation with the AI coordinator marked once by models, so that scripts can ask it: "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts." They left for the evening with these words: "you can run whatever pilots you need before you do the big run. Make sure you are doing the right job first. Have it also be reviewed by Fable. That's a standing order for large, expensive runs." On the pilot: "We need to know which model can do it, whether it's better to run 2 cheaper workers with specific questions, or do one larger model do the annotation"; readers are compared by list price, not raw tokens.
What there is: the queries, ${S}/index-requirements.md; the scheme, the readers and the plan, ${RB}/ (SCHEME.md, PILOT-PLAN.md, instruction.py, marker.py, marks.py, pilot.py, pilot.json; branch wip/reading, worktree /home/user/fortress-reading); all of the curator's words on it with what was tried, ${S}/two-studies-on-blocks.md. Print their messages with ${W} (--help).
The machine is shared with a batch that builds and tests in four lanes: at most eight cheap sessions at once, and look at the free memory (free -m) before each step; under 2 GB wait. No model names in files that are pushed. Push wip/reading only.`
phase('Pilot')
const pilot = await agent(`${G}

Run the pilot by PILOT-PLAN.md, whole: step 1 (all readings), the stops, a mending of the instruction where a value is under its bar and the cases show why, step 2, step 3, step 4 (the proof). Start:
    cd ${RB}
    python3 marker.py pilot.json --with small=haiku middle=sonnet large=opus
    python3 pilot.py pilot.json --step 1
in the background with a log. The cap of the plan, 17 dollars at list price, holds; past it, stop and say so. A value that two readers cannot agree on after one mending goes, or becomes a step over the points; say which query loses by it. Don't bend a bar to let something pass. Where the plan turns out wrong, change it and write why.
Beside the plan's comparison, answer in plain numbers, each with its price for the whole conversation: the same question asked twice of one model against once; big pieces against stretches and single turns; one reader for all layers against two questions; a small model with a larger one checking.
Write PILOT.md in the same folder, commit, push. Your final message, at most 3,500 characters: the reader and the form that you would take for the whole and its price and time, what each value reached, what went, what the three proofs gave, what is weak.`, { label: 'runs the pilot', phase: 'Pilot', model: 'opus', effort: 'xhigh' })
phase('Judge')
const judges = await parallel([
  () => agent(`${G}

The pilot has run: ${pilot}

You had no part in it. Judge the proof: the answers that scripts gave from the marks to queries 1 (what is owed), 3 (what a worker needs on a subject) and 4 (what a yes covered and where it fell apart), on the days with known answers. Read the talk of these days yourself where an answer looks thin. Would the coordinator have gone wrong with this answer in hand? Would an agent have had to go back to the talk? What is wrongly closed, what is missing, what is noise? At most 2,500 characters, with a clear word for each query: holds, holds with a named mend, does not hold.`, { label: 'judge: do the scripts answer', phase: 'Judge', model: 'opus', effort: 'high' }),
  () => agent(`${G}

The pilot has run: ${pilot}

You had no part in it. Judge its ground: take thirty points of the key at random, across the three texts, and thirty where the chosen reader and the key differ, and read each beside the talk. Is the key right? Did the pilot count fairly, by its own plan, and does the choice of the reader follow from the numbers, by price? Is one text of three days enough for what is claimed of the whole? At most 2,500 characters, with a clear word: the choice stands, or another one.`, { label: 'judge: the key and the choice', phase: 'Judge', model: 'opus', effort: 'high' }),
])
phase('Fable')
// claude-fable-5-1 is Fable 5.1; the Agent tool can start only 5.2
const fable = await agent(`${G}

You review the big run before it starts, in the curator's place: their standing order for large, expensive runs. First their own messages on it, from 08:36 on 24 December (above all 09:21 to 09:26, 14:05 to 14:35, 15:13, 15:22, 15:33 to 16:32). Then the queries, the scheme, the pilot and the two judges:
### The pilot
${pilot}
### Do the scripts answer
${judges[0]}
### The key and the choice
${judges[1]}

Is this the right job, as they gave it? What will they have in hand afterwards that they lack now, and what not? Is marking the whole talk worth its price against marking a part (the newest third, or the days that the four uses need), and what would be lost by waiting for their return? They were told that they would see the queries and the list of values before the wide reading, and have seen neither; then they said the words above. Weigh that. What has to change before the start? Write ${S}/fable-big-run-review.md; your final message, at most 3,500 characters, plain, for the coordinator and for the curator's ear: first one of these: start; start with named changes; start with a part, and which; wait. Then why.`, { label: 'Fable 5.1 on the big run', phase: 'Fable', model: 'claude-fable-5-1', effort: 'high' })
return { pilot, judges, fable }