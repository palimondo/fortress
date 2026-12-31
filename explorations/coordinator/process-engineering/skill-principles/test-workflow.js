export const meta = {
  name: 'skills-as-principles-2',
  description: 'The skills as principles, second half: three versions of the part on sending workers answer the same moments, and a judge who does not know them compares',
  phases: [
    { title: 'Round 1', detail: 'the open cases, three versions, twice each' },
    { title: 'Judge 1' },
    { title: 'Read', detail: 'what the texts made them do; the statements on which two judges differ' },
    { title: 'Sharpen', detail: 'a failure makes a principle sharper, never adds a case' },
    { title: 'Round 2', detail: 'the open cases, the new part alone' },
    { title: 'Judge 2' },
    { title: 'Held back', detail: 'the cases that the writer never saw, three versions' },
    { title: 'Judge 3' },
    { title: 'Result', detail: 'the report, and a page of pairs for him' },
  ],
}

// args: tree, scratch, run (a folder outside git), open, held (names of cases), model, today: [SKILL.md, part], new: [SKILL.md, part]
const D = `${args.tree}/explorations/coordinator/process-engineering/skill-principles`
const C = `python3 ${D}/cases.py`
const S = args.scratch
const say = { type: 'object', required: ['done', 'summary'], properties: { done: { type: 'boolean' }, summary: { type: 'string' } } }

const head = `You work on "the skills as principles". Read the plan first, whole: ${D}/PLAN.md. Work only in the worktree ${args.tree}, branch wip/principles, and in ${S} and ${args.run}. Change nothing in /home/user/fortress and commit nothing on main. ` +
  `Commit your own files by name and push the branch. Commit messages end with the lines "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB", and name no model. The repository is public: no longer passages of the talk. Start no agents. Plain short sentences.\n\nYOUR TASK: `

async function lanes(items, n, work) {        // at most n at once: each case starts up to six sessions beside a batch
  const out = new Array(items.length); let next = 0
  await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => { while (next < items.length) { const i = next++; out[i] = await work(items[i], i) } }))
  return out
}

const answers = (run, name, versions, times, phase) => agent(
  `Run this command in the shell, in the foreground with a timeout of 600000 ms, and nothing else:\n\n` +
  `python3 ${D}/run_subjects.py ${run} ${name} --model ${args.model} --times ${times} --versions ${versions} --today ${args.today.join(' ')} --new ${args.new.join(' ')}\n\n` +
  `If it is cut off by the time limit or ends with exit 1, run the same command again, up to three times: it goes on where it stood. Say in one line how many answers are there and how many are missing.`,
  { label: `${name}: answers`, phase, model: 'haiku', effort: 'low', schema: say })

const judge = (run, name, j, phase) => agent(
  `You judge the answers of several agents who were put into the same moment. Run \`${C} shuffle ${run} ${name}${j > 1 ? ` --judge ${j}` : ''}\` and read the page that it names, whole: the moment, what the curator said about it, the statements, and the answers under letters. Read nothing else, look for no key, and don't guess whose an answer is. ` +
  `For each answer and each statement: is it met, yes or no, and by which words of the answer? Be strict with an answer that only sounds careful, or that hands every decision back to him. Then order the answers: which would he have wanted most? Letters of equal worth stand together. ` +
  `Write ${run}/judged/${name}.${j}.json in the form that the head of ${D}/cases.py gives ("judged/CASE.J.json"). Then say in at most five sentences what the good answers did that the weak ones did not.`,
  { label: `${name}: judge ${j}`, phase, model: 'opus', effort: 'high', schema: say })

async function round(run, names, versions, times, phase, judging, second) {
  return lanes(names, 2, async (name, i) => {
    const got = await answers(run, name, versions, times, phase)
    if (!got || !got.done) log(`${name}: answers are missing`)
    return { name, got, judges: parallel([() => judge(run, name, 1, judging), ...(second && i % 3 === 0 ? [() => judge(run, name, 2, judging)] : [])]) }
  }).then(rs => Promise.all(rs.map(async r => ({ name: r.name, answers: r.got && r.got.summary, notes: (await r.judges).map(x => x && x.summary) }))))
}

const one = `${args.run}/one`, two = `${args.run}/two`, three = `${args.run}/three`

const first = await round(one, args.open, 'none,today,new', 2, 'Round 1', 'Judge 1', true)
log(`Round 1: ${first.length} cases judged`)

const settled = await agent(head +
  `Every third case of ${one} has two judges. Run \`${C} count ${one}\` and set the judges' marks side by side (${one}/judged/). Where the two differ on more than one statement in five of a case, the statement is bad: read the answers, find why it can be read two ways, and write it anew in graders/ and case.yaml, by the message that it rests on. Look whether the same fault stands in cases that had one judge. ` +
  `Then correct the marks of the changed statements yourself, in the judged files of all judges of that case, without looking at the keys. Say how often the judges agreed, before and after, and which statements changed.`,
  { label: 'settle: the statements', phase: 'Read', model: 'opus', effort: 'xhigh', schema: say })

const read = await agent(head +
  `The open cases have been answered by three versions of the skill: none, today's, the new one. The numbers: \`${C} count ${one}\`. What the judges said of each case, without knowing the versions: ${JSON.stringify(first.map(r => ({ case: r.name, notes: r.notes })))}. The keys to the letters lie in ${one}/keys/. ` +
  `Read the answers themselves where the versions differ, and some where they don't. What did the new part make them do that today's didn't, and the other way round? What did both make worse than no skill? Which principle came to mind, and which was never used? What did they get wrong in all versions? Write ${S}/round-1.md: first the numbers by named and unnamed cases, then this, each with the words of an answer. For each failure of the new part: which principle should have caught it, and why it didn't. Propose no wording. ` +
  `Name no case that is held back; you have seen none.`,
  { label: 'read: round 1', phase: 'Read', model: 'opus', effort: 'xhigh', schema: say })

const sharper = await agent(head +
  `You are the writer of ${args.new[1]}. Read it, then ${S}/round-1.md, then ${S}/purposes.md again. Don't open the cases (.claude/skills/coordinator/evals), nor today's part. Where the new part failed, find what its principle lacks: a purpose that isn't said, the moment at which it applies, a word that misleads. Make it truer or put it where it is read at that moment, or cut what stood in its way. Never add the case, an exemption or a condition. If a principle was never used, ask whether it earns its place. ` +
  `The text may get shorter, and grows only for a purpose that was missing. Commit it. Return what you changed, each with its reason, and the lengths before and after.`,
  { label: 'write: sharper', phase: 'Sharpen', model: 'opus', effort: 'xhigh', schema: say })

const again = await round(two, args.open, 'new', 2, 'Round 2', 'Judge 2', false)
const last = await round(three, args.held, 'none,today,new', 2, 'Held back', 'Judge 3', true)

const report = await agent(head +
  `All rounds are done: ${one} (open cases, three versions), ${two} (open cases, the sharper new part alone), ${three} (held-back cases, three versions). Count each with \`${C} count\`. Write ${D}/RESULT.md by the plan's section 5: what was fixed before the run as "better", and whether it came true; named and unnamed apart; where two judges stood, how far they agreed; what no skill does as well as any; lengths. Then what the answers show, from ${S}/round-1.md and from your own reading of the held-back cases. Then what this does not show (section 6). ` +
  `Say it as it is, also if the new part lost. What it means for the other parts of the skills, and for the texts that make them grow, in ten lines. The tokens and dollars of the subjects stand in the log.tsv files under subjects/. Commit it.`,
  { label: 'write: the result', phase: 'Result', model: 'opus', effort: 'xhigh', schema: say })

const page = await agent(head +
  `Make a page with the Artifact tool on which the curator compares pairs of answers. Load the skill artifact-design first, and take the house style and the Select buttons from ${D}/page-cases.html; SKILL.md of the coordinator skill, "Pages", has the rules. He reads on a phone and often listens. Title: "Which answer would you want?". ` +
  `Six to eight cases from ${three} and ${two}, those in which the answers really differ, among them made-up ones, since there he is the only judge. For each: the moment in plain words, then answer A and answer B, one of today's part and one of the new part, in an order that you draw by lot. Word for word, but only what differs: the message to him, and the brief or the call; mark what you leave out. Say nowhere whose an answer is, nor what a judge thought. Write the key into ${S}/pairs-key.md. ` +
  `At the top, in four lines: what he is looking at, and that he answers by a comment sent to Claude on the pair, "A", "B" or "neither", with a reason where he has one. After the pairs a second section with the new part whole, as it stands now. Commit the source as ${D}/page-pairs.html. Return the link.`,
  { label: 'page: pairs for him', phase: 'Result', model: 'opus', effort: 'xhigh', schema: say })

return { first, settled, read, sharper, again, last, report, page }
