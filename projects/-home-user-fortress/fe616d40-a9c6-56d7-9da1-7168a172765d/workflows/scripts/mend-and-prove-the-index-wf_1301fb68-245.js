export const meta = {
  name: 'mend-and-prove-the-index',
  description: 'The index of our conversation: mend the reader and the scripts where the pilot failed, prove them on a morning they never saw, try the old talk, and put the questions and the marks on a page',
  phases: [
    { title: 'Mend', detail: 'the instruction, the scripts, the two known stretches again; beside it the page of the questions and the marks' },
    { title: 'Prove', detail: 'an unseen morning, judged by somebody who mended nothing; old talk from August, October and November' },
    { title: 'Second round', detail: 'only where the proof still fails' },
  ],
}
const S = '/tmp/claude-0/s/942566632896/scratchpad', RB = '/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks', W = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py'
const G = `The curator of the Fortress revival wants the whole conversation with the AI coordinator marked once by models, so that scripts can ask it: "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts." A pilot has run and its proof failed. A review in the curator's place then said: read a part, the newest third, after three mendings: ${S}/fable-big-run-review.md. Read it whole, it is the plan of this work.
What there is: the queries, ${S}/index-requirements.md; the scheme, the readers and what the pilot showed, ${RB}/ (SCHEME.md, PILOT.md, PILOT-PLAN.md, instruction.py, marker.py, marks.py, pilot.py, pilot.json; branch wip/reading, worktree /home/user/fortress-reading); the curator's words on it with what was tried, ${S}/two-studies-on-blocks.md. Print their messages with ${W} (--help).
The machine is shared with a batch that builds and tests in four lanes: at most eight reader sessions at once, and look at the free memory (free -m) before each step; under 2 GB wait. No model names in files that are pushed. Push wip/reading only; the main tree is not yours. Readers are compared by list price. The price is no reason to leave a step out; a run that costs far more than its step can need has gone wrong: stop it and say so.`
const RULE = `The curator confirmed one rule for what is owed, word for word: "A line stays open until a commit or your own word closes it" ("I'm confirming this is the correct understanding."). So a statement of the coordinator's that something is done closes nothing by itself: such a line shows as said to be done, with the words and their ID, and stays open until a commit or the curator's own word closes it. Hold the scheme, the instruction and the scripts to that rule first; the pilot's wrong closings (776a5446.1, 90394fdb.3, 90394fdb.5, c0bc903d.9) look like breaches of it.`
const mendP = extra => `${G}

${RULE}
${extra}
Mend what section 4 of the review names as blocking: (1) instruction.py: one point for each separable thing, a statement beside a question and each step of a promise its own point; a tie only where the words name the same thing. Prefer one clear principle with its purpose to a list of cases, since the reader has to decide cases that nobody listed. Then the two chosen readers once more on the two known stretches: the share of the curator's points with a line of their own, and closings newly wrong. (2) marks.py: the rule that closes promises through other work for the same request, and the rule that dropped corrections that the coordinator had admitted; and what the first judge named for queries 3 and 4: the curator's own words in place of paraphrases, a yes that brings the text it answers, every offer listed as covered, put off, refused or untouched. Test the scripts in test_marks.py on made examples, not on the days of the proof. (3) No step that closes by a model's guess. (4) PILOT.md corrected as the review says: misses came from the reading too, and the numbers of the fresh repeat.
Prepare also the program that reads the newest third, December first and then back to mid-November: parts that each finish, at most eight sessions, able to go on after a stop, the script's proof on the days it knows after each part. Try it on one stretch only. Do not start the reading.
Commit and push. Your final message, at most 2,500 characters: what changed, the numbers before and after, the command that starts the reading of the newest third with its price and time, and what still worries you.`
phase('Mend')
const [mend, page] = await parallel([
  () => agent(mendP(''), { label: 'mends the reader and the scripts', phase: 'Mend', model: 'opus', effort: 'xhigh' }),
  () => agent(`${G}

The curator was promised to see two lists before anybody reads the whole conversation with them, and hasn't: the questions that the index is to answer, and the names of the marks. Make one private page of them with the Artifact tool. The curator reads on a phone and listens to it read aloud at a fast rate. Load the coordinator skill with the Skill tool and follow "Pages" and the register under "Talking to the curator" there: short plain sentences, no internal shorthand, no citation inside an item, a Select button at each section and item, the house style of the page that it names.
The page holds, in this order: what the index is, in three sentences; the nineteen questions, each as one plain question that the curator could ask, with one line on what comes back and, where the question comes from words of theirs, those words quoted; the names of the marks, each with a short meaning and a made one-line example, the names from the published standards apart from those that the coordinator's workers coined, and marked as such; what the pilot showed, in five short points: which size of model reads and why, what two readers agree on, what the failed proof was, what is being mended, and that nothing older than mid-November is read before a sample of it holds. Say "the coordinator" for the coordinating session. No model names are needed beyond small, middle and large with the model behind each named once. Nothing of the curator's health, home or other people.
Write the source to ${S}/index-page.html. Your final message: the link, and the nineteen questions as one short line each.`, { label: 'the page: the questions and the marks', phase: 'Mend', model: 'opus', effort: 'high' }),
])
phase('Prove')
const PROOF = { type: 'object', required: ['holds', 'wronglyClosed', 'report'], properties: { holds: { type: 'boolean', description: 'the scripts can be trusted on an unseen day for what is owed, with nothing wrongly closed' }, wronglyClosed: { type: 'integer' }, missing: { type: 'integer' }, report: { type: 'string', description: 'at most 2,500 characters: day chosen, what was found, wrongly closed, missing, noise, each with IDs; the cause of each fault: reading, script or scheme; the smallest mend' } } }
const proofP = (m, n) => `${G}

${RULE}

The mending: ${m}

You mended nothing. Prove it on talk that neither the instruction nor the rules have seen: choose a morning of December yourself, with orders, promises and questions in it, not 19 or 24 December${n ? ', nor the day of the proof before (its report: ' + n + ')' : ''}. First read that morning whole yourself and write down, before any script runs, what was owed at its end, by the curator's rule, with IDs. Then have the chosen readers mark it, run the scripts for queries 1, 3 and 4, and compare. For query 3 start one fresh agent-like headless session with only what the script gives, and see whether it can say what the talk settled; the coordinator skill's references/delegating.md says how such a session is started. A wrongly closed line is the worst fault. Don't mend anything; say what the smallest mend is.`
const [proof, old] = await parallel([
  () => agent(proofP(mend, ''), { label: 'proves it on an unseen morning', phase: 'Prove', model: 'opus', effort: 'xhigh', schema: PROOF }),
  () => agent(`${G}

The mending: ${mend}

The reader was tuned on December. August to October hold two thirds of the conversation and nobody has tried it there. Take one stretch each from August, October and November, of the size that the reader takes, with real discussion in it. Have the middle and the large reader mark each with the mended instruction. Read the three stretches yourself, and hold the two readings against each other and against the talk. The bars: the two give the same act for 80 of 100 common points, and find 85 of 100 of the curator's points that you count yourself. Say for each stretch whether the old talk can be read with this instruction as it stands, and if not, what in the old talk differs. Write OLD-TALK.md beside PILOT.md, commit and push. Your final message, at most 2,000 characters.`, { label: 'tries the talk of August, October and November', phase: 'Prove', model: 'opus', effort: 'high' }),
])
let last = proof, second = null
if (proof && !proof.holds) {
  phase('Second round')
  second = await agent(mendP(`
A first mending was proved on an unseen morning and does not hold yet. Its report: ${proof.report}
What it had changed: ${mend}
Mend the causes that the report names, not that morning's cases.`), { label: 'mends once more', phase: 'Second round', model: 'opus', effort: 'xhigh' })
  last = await agent(proofP(second, proof.report), { label: 'proves it on another morning', phase: 'Second round', model: 'opus', effort: 'xhigh', schema: PROOF })
}
return { page, mend, proof, old, second, last }