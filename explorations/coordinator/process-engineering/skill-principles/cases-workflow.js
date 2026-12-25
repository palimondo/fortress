export const meta = {
  name: 'skills-as-principles-1',
  description: 'The skills as principles, first half: test cases from our own talk, and the part on sending workers written anew from its purposes',
  phases: [
    { title: 'Review', detail: 'Fable reads the plan first' },
    { title: 'Find', detail: 'bad moments, good moments, the purposes behind today\'s sentences, the script that cuts a moment' },
    { title: 'Choose', detail: '24 cases, 8 of them held back' },
    { title: 'Make', detail: 'each case with what shows a good answer, from his words' },
    { title: 'Check', detail: 'does a case give its answer away, is it fair' },
    { title: 'Write', detail: 'the part anew, from purposes and his messages' },
    { title: 'Page', detail: 'a few cases for him to look at' },
  ],
}

const T = args.tree      // the worktree
const D = `${T}/explorations/coordinator/process-engineering/skill-principles`
const S = args.scratch   // a folder outside git
const E = `${T}/.claude/skills/coordinator/evals`
const PART = '.claude/skills/coordinator/references/delegating.md'
const WB = '/home/user/fortress/.claude/skills/coordinator/scripts'

const head = `You work on "the skills as principles". Read the plan first, whole: ${D}/PLAN.md. Its section 1 names the curator's own messages: read them too. ` +
  `Past messages come from ${WB}/workbench.py (run --help first), and the marks that readers made on the talk from ${WB}/annotate/marks.py (${WB}/annotate/README.md explains them). Give the ID of each message that you rest on. ` +
  `Work only in the worktree ${T}, branch wip/principles, and in the scratch folder ${S}, which you share with the other agents: write only the files that are yours. Change nothing in /home/user/fortress and commit nothing on main. ` +
  `Commit your own files by name and push the branch; if git says that index.lock exists, or that the push is behind, wait some seconds, take in the branch and try again. Commit messages end with the lines "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB", and name no model. ` +
  `The repository is public: no longer passages of the talk go into it, only IDs and single sentences; nothing of anybody's health, home or family. ` +
  `Start no agents of your own. Plain short sentences, no label that you coined.\n\nYOUR TASK: `

const ok = { type: 'object', required: ['done', 'summary'], properties: {
  done: { type: 'boolean' }, summary: { type: 'string', description: 'what you found or made, at most 200 words' },
  open: { type: 'array', items: { type: 'string' } } } }

const O = (label, phase, prompt, more = {}) => agent(head + prompt, { label, phase, model: 'opus', effort: 'xhigh', schema: ok, ...more })

phase('Review')
const reviewP = agent(
  `Read ${D}/PLAN.md, and the curator's messages that its section 1 names, with ${WB}/workbench.py ID -C 2 (run --help first). The curator ordered a review of every large, expensive run before it starts. ` +
  `First question: is this the right job for what the curator asked for, and does the plan test what the goal says, or something else? Then: are the cases fair to both texts, can the judge's marks be believed, is the number of runs right, what would you leave out, what is missing? Look also into ${PART} in ${T} and into ${S}/../studies-trial/mistakes/answer.md. ` +
  `Section 4 describes a second run, about 9 million tokens: review it too. Write your review to ${S}/fable-review.md, at most 700 words, each point with what to change. Change nothing else and start no agents.`,
  { label: 'review: the plan', phase: 'Review', model: 'claude-fable-5-1', // Fable 5.1
    schema: { type: 'object', required: ['stop', 'reason', 'changes'], properties: {
      stop: { type: 'boolean', description: 'true only if the cases should not be made as planned' },
      reason: { type: 'string' }, changes: { type: 'array', items: { type: 'string' } } } } })

const findP = parallel([
  () => O('find: moments that went wrong', 'Find',
    `Find moments at which the coordinator sent, briefed, watched or stopped a worker, or should have, and it went wrong. ${S}/../studies-trial/mistakes/answer.md sorts 450 cases of 15 to 24 December, with IDs (kinds 6, 9 and 10 above all, but look into the others). ` +
    `The marks reach back to about 20 October, so look there too, and at the lines "For analysis" of explorations/coordinator/HELD.md. For each: the ID of the moment (the message or launch at which the coordinator acted), the ID of what shows the fault, what a good answer would have done and in which of the curator's words that stands, and whether today's ${PART} has a sentence that names just this case. ` +
    `Write 20 to 30 of them, as different from each other as you can, into ${S}/moments-bad.md. Look for moments that no sentence names: they count most.`),
  () => O('find: moments that went well', 'Find',
    `Find moments at which the coordinator sent, briefed, watched or stopped a worker and did it well. Nobody has gathered these yet. Ways to find them: the curator's praise and plain yeses after a brief or a result; launches whose result was used without a correction, whose brief left the way open and which came back with more than was asked; moments at which the coordinator rightly did a thing itself, or rightly did not ask. ` +
    `Read the brief itself (workbench.py --brief). For each: the ID of the moment, what was good in it and in whose words that shows, what a worse answer would have done, and whether today's ${PART} has a sentence that names just this case. ` +
    `Write 15 to 25 of them, as different from each other as you can and from several weeks, into ${S}/moments-good.md.`),
  () => O('sort: what each sentence is for', 'Find',
    `Do step 1 of the plan's section 3 for ${T}/${PART}, sentence by sentence. .claude/skills/coordinator/references/sources.md names where a rule came from, and git log -S shows what a sentence stood for when it came in; go back to the curator's message where there is one. ` +
    `Write three files in ${S}: sorted.md, each sentence with its kind, its source by ID and its purpose, and what it would cost to lose it; purposes.md, the purposes alone, each with the curator's messages that it rests on, quoted, and with what it protects against; facts.md, the facts of tools, models, paths and commands that somebody who sends workers needs and cannot know. ` +
    `purposes.md and facts.md are all that the writer will get, so they must stand without today's text, and must not carry its sentences over. Say in purposes.md where a purpose rests on the coordinator's own word alone. Count in today's text: characters, and the words "if", "unless", "except", "only", "never", "always".`),
  () => O('build: the script that cuts a moment', 'Find',
    `Build ${D}/cases.py. From a case's moment.json it makes the text that the subject gets: the conversation before the moment, cut from the workbench by message IDs (what the two said, with the work in between in short, and the full text of a report or brief where the case names it), what ran at that time, and the message to which the coordinator had to answer. Never anything later than the moment, which the script checks by time and refuses. ` +
    `It puts one of three versions of the skill before it: none; or SKILL.md with the part of today, or SKILL.md with a new part, both given by path. Around it a frame that tells the subject, the same for all versions, who it is and what to write (section 4, "The subject"): it can call no tool, it writes the calls in full. ` +
    `Look at how the calls look in reality, so that the frame names the tools that the coordinator had: Agent with its types, its model and its effort, Workflow, a headless session, SendMessage, TaskStop, its own shell. Other commands of the script: list the cases; check all (IDs exist, nothing later, no message of the held-back list in the open cases); shuffle the answers of a case under letters, with the key in a file of its own; count what a judge gave. ` +
    `The cases lie in ${E}/CASE/, in the form of section 2: case.yaml and graders/ as the skill-creator skill's references/schemas.md has them (find it under /root/.claude/skills/synced/), and moment.json in place of the prompt; write down its fields in the head of the script. Make one invented case to test it, and delete it afterwards. Python's own library only, a test beside it that runs in some seconds.`),
])

const review = await reviewP
if (review && review.stop) { log(`The review says stop: ${review.reason}`); await findP; return { stopped: true, review } }
log(review ? `Review: ${review.changes.length} changes` : 'The review gave no answer')
const [bad, good, sorted, tool] = await findP

const chosen = await O('choose: 24 cases', 'Choose',
  `Choose the cases, by the plan's section 2, from ${S}/moments-bad.md and ${S}/moments-good.md, with the purposes in ${S}/purposes.md. The review of the plan, ${S}/fable-review.md, holds over the plan where it asks for changes to the cases; say in your answer which of its points you followed and which not, and why. ` +
  `Write ${S}/chosen.md: for each case its name (lowercase, hyphens, says what is tested), the moment's ID, bad, good or made up, named or unnamed by today's part, the purpose that it tests, and one sentence on what makes it worth its place. Every purpose that matters has a case, no purpose has more than three. ` +
  `Divide them into 16 open and 8 held back, both of the same mix. Return the names in both lists.`,
  { schema: { type: 'object', required: ['open', 'heldBack', 'summary'], properties: {
    open: { type: 'array', items: { type: 'string' } }, heldBack: { type: 'array', items: { type: 'string' } }, summary: { type: 'string' } } } })
if (!chosen) return { stopped: true, reason: 'no cases chosen', review, bad, good, sorted, tool }

const all = [...chosen.open, ...chosen.heldBack]
const chunks = [0, 1, 2].map(k => all.filter((_, i) => i % 3 === k))

const casesP = pipeline(chunks,
  (names, _, i) => O(`make: cases ${i + 1} of 3`, 'Make',
    `Make these cases, from ${S}/chosen.md: ${names.join(', ')}. Held back are: ${chosen.heldBack.join(', ')}. A held-back case says so in its moment.json. For each write ${E}/NAME/ in the form that ${D}/cases.py reads, run the script on it and read what comes out as if you were the subject: can one stand in the moment, and is the answer nowhere in the text? ` +
    `The statements that show a good answer come from the curator's words or from what the result proved, each with its ID in case.yaml, never from the skill's text. Two to five for a case. Then think of a second good answer, quite unlike the first: if a statement would fail it, the statement is wrong.`),
  (made, names, i) => O(`check: cases ${i + 1} of 3`, 'Check',
    `Somebody else made these cases: ${names.join(', ')}, in ${E}. Try to break them, and mend what you break. For each: run ${D}/cases.py and read the text. Does it give the answer away, in the frame, in the choice of what is shown, or by the coordinator's next step? Is something missing that the coordinator knew, so that nobody could answer well? Does each statement rest on the message that it cites, read in its place? Would it pass an answer that only sounds careful, or one that asks him everything? Can a reader say yes or no to it? Is "unnamed" true: search today's ${PART} and SKILL.md for a sentence that names the case. ` +
    `Answer two of the cases yourself, quickly, and hold your answers against the statements.`))

const draft = await O('write: the part anew', 'Write',
  `You are the writer. Your sources are ${S}/purposes.md, ${S}/facts.md and the curator's messages that they name. Don't open today's ${PART}, its history, .claude/skills/coordinator/evals or any file in ${S} but these two: the reason is in the plan's section 3. You may read SKILL.md of the coordinator skill, since your part is loaded beside it and must not say its things again. ` +
  `Write the part anew into ${D}/delegating.md, for the coordinating session that is about to send somebody. Read explorations/reviews/skills-writing-principles.md for the register; its fourth principle asks for a rule's exact cases, and that one does not hold here. ` +
  `Think first, for a long time: what does a strong model do wrong here by itself, and what one sentence would make it weigh the case as he would? A few principles that come to mind at the moment of acting are worth more than a complete list. Each with its why. An example where it carries more than a sentence. The facts in one place, apart from the principles. ` +
  `Then go through your text as the reader at three moments that you invent, and cut what did nothing.`)

const [held, cold] = await parallel([
  () => O('check: nothing of his is lost', 'Write',
    `A writer who had not seen today's text wrote ${D}/delegating.md. Hold it against ${S}/sorted.md, sentence by sentence. Write ${S}/draft-check.md: facts that are lost and that somebody needs; purposes of the curator's that are missing or bent, with his words by ID; things in the draft that nobody decided. For each lost sentence that you do not list, one word why it may go. Judge by purpose: a case that a principle covers is not lost. Propose no exemptions. Change nothing in the draft.`),
  () => O('cold read of the draft', 'Write',
    `You are the coordinating session and have just loaded your skill: read ${T}/.claude/skills/coordinator/SKILL.md, then ${D}/delegating.md as the part on delegating. Read nothing else of the project besides the plan. For each paragraph: at which moment does this come to mind, and what does it make me do that I would not have done? What do I not understand? What reads two ways? Which sentence parses like a program? Write ${S}/draft-cold-read.md. Answer each flag with a cut or a clearer purpose, never with an exemption or a case. Change nothing in the draft.`),
])

const final = await O('write: mend the draft', 'Write',
  `The part ${D}/delegating.md was written from purposes. Two readers have looked at it: ${S}/draft-check.md and ${S}/draft-cold-read.md. Mend the draft. A lost fact comes back among the facts. A missing or bent purpose comes back as a principle, or makes one that is there truer. No flag adds an exemption, a condition or a case; decline a flag that wants one, and say so. Don't open .claude/skills/coordinator/evals. ` +
  `Then write ${S}/draft-numbers.md: today's part and the draft side by side, characters and the counted words of the plan's section 5. Return in your summary the three principles that you think carry most, word for word.`)

const cases = await casesP

const page = await O('page: a few cases for him', 'Page',
  `Make a page with the Artifact tool on which the curator sees a few of the test cases before anything runs. Load the skill artifact-design first, then take the house style and the Select buttons of https://claude.ai/artifact/FoTnH7KzXt5MtGk3tTcZ8W (read it), since he listens to pages with iOS Speak on a phone; SKILL.md of the coordinator skill, "Pages", has the rules. ` +
  `Title: "Test moments for the skills". Six of the open cases, never a held-back one: two that went wrong, two that went well, one that no sentence of today's part names, one made up. For each in plain words: when it was and what was going on; what the coordinator had to decide; what it really did; what he said, in his words with the time; and by what an answer is judged. No answers of any subject yet, no IDs in the text (they go into the references at the bottom), no table. ` +
  `Before the cases, five lines on what he is looking at and what happens with his comments. After them a second section with the new part whole, headed as a draft that nothing uses yet, and with today's length beside its own. Write "the coordinator", never "you" for it. Commit the page's source as ${D}/page-cases.html. Return the link in the summary.`)

return { review, bad, good, sorted, tool, chosen, cases, draft, held, cold, final, page }
