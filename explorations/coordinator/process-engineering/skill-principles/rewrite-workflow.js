export const meta = {
  name: 'skills-as-principles-3',
  description: 'Both skills written anew in the style of the page: the coordinator skill and fortress-repo, each part from its purposes and its facts',
  phases: [
    { title: 'Read: coordinator', detail: 'what each rule is for, in his words, and the facts' },
    { title: 'Read: fortress-repo', detail: 'the facts word for word, the rules taken out with their purposes' },
    { title: 'Write', detail: 'one writer for each skill' },
    { title: 'Check', detail: 'old against new, and cold readers' },
    { title: 'Mend' },
    { title: 'Whole', detail: 'one fresh reader for each skill, and the last mending' },
    { title: 'Pages', detail: 'each new skill whole, for him' },
  ],
}

// args: tree (the worktree), scratch (the folder skill-principles outside git), base (the commit of the old texts),
//       lanes (agents at once, 4 if left out), skills (both if left out)
const D = `${args.tree}/explorations/coordinator/process-engineering/skill-principles`
const S = args.scratch
const R = `${S}/rewrite`
const OLD = `${R}/old`                 // both skills at args.base, written by skills_check.py old
const NEW = `${D}/new`
const CHECK = `python3 ${D}/skills_check.py`
const WB = '/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py'
const LANES = args.lanes || 4
const FOR = (s) => `${R}/read/${s}-purposes`   // apart from the copies of the parts, which the script compares

const SKILLS = {
  'coordinator': {
    title: 'The coordinator skill, written anew',
    reader: 'the coordinating session, which talks with the curator and sends the workers',
    with: ` --with references/delegating.md=${D}/delegating.md`,
    groups: [
      { id: 'core-1', files: 'SKILL.md, from its glossary to the end of "The facts of this environment"' },
      { id: 'core-2', files: 'SKILL.md, the section "Talking to the curator" with all that stands under it' },
      { id: 'core-3', files: 'SKILL.md, from "The record: what goes where" to its end, and references/record.md' },
      { id: 'batch', files: 'references/batch.md and references/road.md' },
      { id: 'skills', files: 'references/skill-rewrite.md, references/analysis.md and references/workbench.md' },
    ],
    cold: [
      { id: 'core', files: 'SKILL.md' },
      { id: 'record', files: 'references/record.md, references/batch.md and references/road.md' },
      { id: 'skills', files: 'references/skill-rewrite.md, references/analysis.md and references/workbench.md' },
    ],
  },
  'fortress-repo': {
    title: 'The worker skill, written anew',
    reader: 'a worker that was sent to build, test, change, measure or review something in this repository, knows Java and Scala, and has never seen the project',
    with: '',
    groups: [
      { id: 'core', files: 'SKILL.md and references/exploring.md' },
      { id: 'record', files: 'references/records.md, references/committing.md, references/session.md and references/build-and-caches.md' },
      { id: 'compiler', files: 'references/compiler.md' },
      { id: 'interpreter', files: 'references/interpreter.md and references/toolchain.md' },
      { id: 'library', files: 'references/library.md, references/specification.md and references/worktrees.md' },
      { id: 'tests', files: 'references/tests-writing.md, references/tests-running.md and references/gate.md' },
    ],
    cold: [
      { id: 'core', files: 'SKILL.md, references/exploring.md, references/records.md, references/committing.md and references/session.md' },
      { id: 'compiler', files: 'references/compiler.md' },
      { id: 'areas', files: 'references/interpreter.md, references/library.md, references/specification.md and references/toolchain.md' },
      { id: 'tests', files: 'references/tests-writing.md, references/tests-running.md, references/gate.md, references/build-and-caches.md and references/worktrees.md' },
    ],
  },
}
const names = args.skills || Object.keys(SKILLS)

const say = { type: 'object', required: ['done', 'summary'], properties: {
  done: { type: 'boolean' }, summary: { type: 'string', description: 'what you made or found, at most 200 words' },
  open: { type: 'array', items: { type: 'string' }, description: 'only what the coordinator has to decide' } } }

const head = `You work on "the skills as principles". Read the plan first, whole: ${D}/PLAN.md; your work is its section 8, and section 1 says what it is for. ` +
  `The example of the style is ${D}/delegating.md: the curator read it and said "Rewritten skill text reads well to me". ` +
  `Work only in the worktree ${args.tree}, branch wip/principles, and in ${R}, which you share with others: write only the files that are yours. Change nothing in /home/user/fortress and commit nothing on main. ` +
  `If your files lie there already, an earlier start of you was cut off: read them and go on from there. ` +
  `A test of the style runs beside you. So that it stays fair, don't open .claude/skills/coordinator/evals, nor in ${S} the files chosen.md, moments-*.md, sorted.md or the folder run. ` +
  `What you commit: by named paths only (git add -- PATHS, git commit -- PATHS), since others commit in the same worktree; then push the branch. If git says that index.lock exists, or that the push is behind, wait some seconds, take in the branch and try again. Commit messages end with the lines "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB", and name no model. ` +
  `The repository is public: no passages of the talk go into it, and nothing of anybody's health, home or family. ${R} is not public. ` +
  `CLAUDE.md asks for the skill fortress-repo before an edit or a commit. In this job don't load it, nor the skill coordinator: their texts are what is being replaced, and what you need for a commit stands above. ` +
  `Start no agents. Plain short sentences, no label that you coined.\n\nYOUR TASK: `

let free = LANES
const queue = []
async function lane(work) {                 // at most LANES agents at once, over both skills
  if (free > 0) free--
  else await new Promise(go => queue.push(go))
  try { return await work() } finally { const next = queue.shift(); if (next) next(); else free++ }
}
const O = (label, phase, effort, prompt) => lane(() => agent(head + prompt, { label, phase, model: 'opus', effort, schema: say }))

const lessons = `If ${S}/round-1.md is there, read it: it tells what this style made agents do and miss in the test. Take what holds for your skill. If it is not there, go on without it. `

const purposeForm = `For each purpose: what the rule brings about and why; the moment at which its reader should think of it; what it protects against, from what really happened; and on whose word it rests. ${S}/purposes.md is such a file for another part, as an example of the form. ` +
  `Often ten sentences serve one purpose: then it is one purpose. The file ${OLD}/SKILL/references/sources.md (grep it, it is long) says where a rule came from. Where that is a message of the curator's, read it in its place with ${WB} (run --help first; ID -C 2, or a time) and quote the sentence that carries the reason, with its ID. Where it is an entry of the record, /home/user/fortress/explorations/coordinator/tools/facts-extract.sh 'P-102' prints it, and 'history:P-102' his words behind it. Where the rule rests on the coordinator's or a worker's word alone, say so. Don't search for more than the sources name. ` +
  `Say also which rules a strong model follows without being told, and which only name one case of a purpose. A step that belongs to a tool's README or a role's file: say so. `

const readCoordinator = (g) => O(`coordinator, read: ${g.id}`, 'Read: coordinator', 'high',
  `Take apart this text of ${OLD}/coordinator: ${g.files}. Two files, which are all that the writer will get of it, so they must stand without it and must not carry its sentences over:\n` +
  `- ${FOR('coordinator')}/${g.id}.md: what each rule is for. ${purposeForm.replace('SKILL', 'coordinator')}\n` +
  `- ${R}/read/coordinator/${g.id}.md: what the reader needs and cannot know: terms and their definitions, commands, paths, links, limits, numbers, names of files, sections and people, forms that other programs or the curator rely on, and who does which step where a program or a role file counts on it. Exact, each with its place in the old text. ${S}/facts.md is an example of the form. ` +
  `The curator approved some of these sentences word for word on his page of drafts; where sources.md says so, mark the purpose as approved by him and give the sentence, so that the writer does not bend it. ` +
  `If a rule contradicts another or something that you know from the sources to be out of date, say it in the purposes file and in "open".`)

const readFortress = (g) => O(`fortress-repo, read: ${g.id}`, 'Read: fortress-repo', 'high',
  `Take apart this text of ${OLD}/fortress-repo: ${g.files}. Most of it is facts: how the system works, commands, paths, limits, symptoms and their causes. They were checked against the tree, so they stay word for word. What tells the reader how to work comes out.\n` +
  `- For each file, copy it to the same place under ${R}/read/fortress-repo/ and edit the copy. Headings and facts stay as they are, in their places, also each condition under which a command or a step is right, where the tool, the tree or a decision of the curator's sets it: such a condition is a fact, however much it sounds like a rule. Take each rule out, and put a line [[GROUP n]] where it stood (GROUP is ${g.id}, n the number of its purpose). Rules that stand together get one line with all their numbers. If a rule holds a fact, the fact stays as a plain sentence. Mark a fact with [[twice: FILE]] before it if another file of the skill holds it too. Then \`${CHECK} kept ${OLD}/fortress-repo ${R}/read/fortress-repo FILE\` shows what fell out: look at each.\n` +
  `- ${FOR('fortress-repo')}/${g.id}.md: the numbered purposes of the rules that you took out, without their sentences. ${purposeForm.replace('SKILL', 'fortress-repo')}` +
  `Where a rule only says how to use a command, it is a fact, and stays. Don't check facts against the tree. If you see that one is wrong, say it in "open".`)

const reread = (s) => O(`${s}: are the purposes whole?`, `Read: ${s}`, 'high',
  `Several readers took the skill ${s} apart, and a writer who will not see the old text writes it anew from their files alone. So what is thin or wrong there is lost. Read the old text, ${OLD}/${s} (without references/sources.md${s === 'coordinator' ? ' and references/delegating.md' : ' and references/revival-changes.md'}), beside the purposes in ${FOR(s)}/, and look into ${R}/read/${s}/ where you doubt that a fact got there. ` +
  `What is missing, what is bent, which purpose is too thin to write from, which two files say the same purpose twice or against each other? A purpose carries its reason and its moment, not the rule's cases. Mend the files yourself, shortly, where you can do it from the old text and its sources; the messages of the curator's are read with ${WB} ID -C 2. Say in the summary what you mended.`)

const registers = `Read explorations/reviews/skills-writing-principles.md for the register; its fourth principle asks for a rule's exact cases, and that one does not hold here. `

const writeRules = `Think first, for a long time: what does a strong model do wrong here by itself, and what one sentence would make it weigh the case as the curator would? A few principles that come to mind at the moment of acting are worth more than a complete list. Each with its why, at the place where it is read at that moment. An example where it carries more than a sentence. No exemptions, no rule about which rule wins, no list of cases. What a strong model does anyway is not said. Each thing stands in one place. Facts stand apart from principles, exact, and easy to look up. ` +
  `${lessons}`

const keep = (s) => `The names of the files stay. A heading that another file cites stays: ${R}/cited.md lists them. If a better order needs such a heading gone, do it and name it in "open". SKILL.md begins with the lines of ${R}/frontmatter-${s}.txt, unchanged. `

const tools = (s) => `\`${CHECK} kept ${OLD}/${s} ${NEW}/${s}${SKILLS[s].with}\` (what of the old text's commands, paths and names is nowhere in the new one; a question, not a fault), \`${CHECK} pointers ${OLD}/${s} ${NEW}/${s}${SKILLS[s].with}\` (what leads nowhere) and \`${CHECK} size ${OLD}/${s} ${NEW}/${s}${SKILLS[s].with}\``

const rests = (s) => `Keep ${R}/rests-on-${s}.md up to date: for each section of the new text, the purposes and sources (IDs, entries) that it rests on, in a line or two. The skill's sources.md is made from it later. `

const write = {
  'coordinator': () => O('coordinator: the writer', 'Write', 'xhigh',
    `You are the writer of the whole skill coordinator, so that it has one voice. Your sources are the five files of purposes in ${FOR('coordinator')}/ and the five of facts in ${R}/read/coordinator/, and the curator's messages that they name. Don't open the old skill, in ${OLD} or anywhere else, nor its history: a text made from the old text keeps its cases and loses its reasons. ` +
    `Write into ${NEW}/coordinator/: SKILL.md, and in references/ record.md, batch.md, road.md, skill-rewrite.md, analysis.md and workbench.md. ${D}/delegating.md is the finished part on sending workers: it is read beside SKILL.md, so don't say its things again, and don't change it; another run may still do so. If it lacks or contradicts something, say it in "open". ` +
    `The reader is ${SKILLS.coordinator.reader}. ${registers}${writeRules}${keep('coordinator')}` +
    `SKILL.md, record.md and delegating.md are read at every boot, together with the record, and the curator said on 25 December: "I would prefer if we could work with smaller context from boot." So SKILL.md holds what the coordinator needs at any moment, and what only one kind of work needs goes to the part of that work, also to a new one, such as the making of pages. ` +
    `What a strong model does wrong in this place is known: ${S}/../studies-trial/mistakes/answer.md sorts 450 mistakes of nine days in December by their kinds. Read the kinds and what it says about the rules that stood already, not the lists of cases. ` +
    `Sentences that the purposes files mark as approved by him keep their meaning whole. ` +
    `At the end run ${tools('coordinator')}, and go through your text as the coordinator at five moments that you invent, one of them with the curator tired and one with a worker's report just in. Cut what did nothing. ${rests('coordinator')}Commit ${NEW}/coordinator.`),
  'fortress-repo': () => O('fortress-repo: the writer', 'Write', 'xhigh',
    `You are the writer of the whole skill fortress-repo, so that it has one voice. In ${R}/read/fortress-repo/ lies a copy of each file from which the rules were taken out, with a mark [[GROUP n]] where each stood. In ${FOR('fortress-repo')}/ lie six files, GROUP.md, with what these rules are for. Don't open the old skill, in ${OLD} or anywhere else, nor its history: a rule made from the old rule keeps its cases and loses its reason. ` +
    `Copy the files to ${NEW}/fortress-repo/ and work on them there. The facts stay word for word; you may move a fact to its one home, join two that say the same, and take out what is marked [[twice]] if you agree. In place of the marks come principles: most marks need nothing of their own, since a principle that stands in SKILL.md, or at the head of the part, covers them. SKILL.md's section "Rules for every task" is yours to write anew: it is what every worker carries through its whole task. At the end no mark is left. ` +
    `The reader is ${SKILLS['fortress-repo'].reader}. It loads SKILL.md and the parts that its task touches. ${registers}${writeRules}${keep('fortress-repo')}` +
    `references/revival-changes.md and references/sources.md stay as they are and are not copied; the first is part of the skill, and its place in "The parts" stays. ` +
    `At the end run ${tools('fortress-repo')}, and go through your text as the worker at five moments that you invent: a repair of the checker, a change to the library, a review of a diff, a probe that measures, a question that the record doesn't settle. Cut what did nothing. ${rests('fortress-repo')}Commit ${NEW}/fortress-repo.`),
}

const check = (s, g) => O(`${s}, old against new: ${g.id}`, 'Check', 'high',
  `The skill ${s} was written anew, by somebody who had not seen its old rules. Old: ${OLD}/${s}, of it your share: ${g.files}. New: ${NEW}/${s}, whole, since things have moved${s === 'coordinator' ? `, with ${D}/delegating.md as its part on sending workers` : ', with references/revival-changes.md of the old folder, which stays'}. ` +
  `The reader is ${SKILLS[s].reader}. Go through your share of the old text and ask of each thing: would the reader of the new text now do the wrong thing, or stand without a fact that it needs? \`${CHECK} kept ${OLD}/${s} ${NEW}/${s}${SKILLS[s].with} FILE\` helps with commands, paths and names, and not with meaning. ${FOR(s)}/${g.id}.md says what the rules were for, and in whose words. ` +
  `Write ${R}/check/${s}/${g.id}.md, the worst first: facts that are lost or changed and that somebody needs, each with its old words; purposes of the curator's that are missing or bent, with his words by ID; statements in the new text that nobody decided or that are false. For each: what goes wrong without it, for whom. ` +
  `Judge by purpose: a case that a principle covers is not lost, and a condition on how to behave is not missed because it was there. ${s === 'fortress-repo' ? "A condition that the tool, the tree or a decision of the curator's sets is a fact, and its loss is a fault of the first rank: the reader has never seen this project. " : ''}Propose no exemptions. At the end one line on what went and may go. Change nothing in the new text.`)

const cold = (s, g) => O(`${s}, cold read: ${g.id}`, 'Check', 'high',
  `Read as ${SKILLS[s].reader}. You have just loaded your skill: read ${NEW}/${s}/SKILL.md${s === 'coordinator' ? ` and ${D}/delegating.md` : ''}, then your share: ${g.files}, in ${NEW}/${s}. Read nothing else of the project besides the plan, and not the old skill. ` +
  `For each paragraph of your share that says how to work: at which moment does it come to mind, and what does it make me do that I would not have done? What do I not understand, or would have to look up? What reads two ways? What contradicts another place? Which sentence parses like a program? Of the facts: which can I not find when I need it, which stands twice? ` +
  `Write ${R}/cold/${s}/${g.id}.md, the worst first. Answer each flag with a cut or a clearer purpose, never with an exemption or a case. Change nothing in the new text.`)

const mend = (s) => O(`${s}: the writer mends`, 'Mend', 'xhigh',
  `The skill ${s} was written anew into ${NEW}/${s}, from purposes (${FOR(s)}) and facts (${R}/read/${s}). Readers have looked at it: ${R}/check/${s}/*.md held it against the old text, ${R}/cold/${s}/*.md read it as its reader. You are its writer now. Read the new text whole first, then all their files, and mend it in one voice. ` +
  `A lost fact comes back among the facts, in its old words. A missing or bent purpose comes back as a principle, or makes one that is there truer. No flag adds an exemption, a condition on how to behave or a case; decline a flag that wants one. ${s === 'fortress-repo' ? "A condition that the tool, the tree or a decision of the curator's sets is a fact, and comes back. " : ''}Don't open the old skill: the checkers quote what you need of it. ${lessons}${registers}${keep(s)}` +
  `The text should not grow by the mending more than the lost facts take. Write ${R}/mended-${s}.md: each flag of weight with what you did, in a line. Run ${tools(s)}. ${rests(s)}Commit ${NEW}/${s}.`)

const whole = (s) => O(`${s}: a fresh reader over the whole`, 'Whole', 'high',
  `Read the skill ${s} whole, as it was written anew: ${NEW}/${s}${s === 'coordinator' ? `, with ${D}/delegating.md as its part on sending workers` : `, with ${OLD}/fortress-repo/references/revival-changes.md, which stays as it is`}. The reader is ${SKILLS[s].reader}. Don't read the old text. ` +
  `Look only for what shows over the whole: two places that contradict each other, a thing said twice, a term used before or without its definition or with two meanings, a pointer that leads nowhere or to the wrong place, a part that its reader would load too late, a principle that stands where nobody reads it at its moment, a passage in another voice. \`${CHECK} pointers ${OLD}/${s} ${NEW}/${s}${SKILLS[s].with}\` and \`${CHECK} lint ${NEW}/${s}\` help. ` +
  `Try it at six moments that you invent, as different as you can: which passage decides, and does it decide as the skill's purpose wants? Write ${R}/whole-${s}.md, the worst first, each with what to cut or make clearer. Change nothing in the new text.`)

const last = (s) => O(`${s}: the last mending`, 'Whole', 'xhigh',
  `The skill ${s} was written anew into ${NEW}/${s}, and a fresh reader has read it whole: ${R}/whole-${s}.md. You are its writer now. Read the new text whole, then the reader's file, and mend it: cut a double, settle a contradiction by the purpose behind it (${FOR(s)}), repair a pointer. No exemptions, no cases, and nothing new. Don't open the old skill. ${lessons}` +
  `Run ${tools(s)} and \`${CHECK} lint ${NEW}/${s}\`. ${rests(s)}Then write ${R}/landing-${s}.md for whoever lands it: the lines of live files that cite something that is gone, with what they should say; the pointers to this skill in the other one that must change; what of the old text went on purpose and might be missed, at most fifteen lines; and that the old text is that of commit ${args.base}, so what changed in it on main since then has to be carried over. Say there too whether round-1.md of the test was there for you or for the mender. Commit ${NEW}/${s}.`)

const page = (s) => O(`${s}: the page`, 'Pages', 'high',
  `Make a page with the Artifact tool on which the curator reads the skill ${s} as it was written anew: ${NEW}/${s}. Load the skill artifact-design first, and take the house style and the Select buttons from ${D}/page-cases.html; the section "Pages" of ${OLD}/coordinator/SKILL.md has the rules for pages. He reads on a phone and often listens. Title: "${SKILLS[s].title}". ` +
  `At the top, in five lines: what he is looking at, that nothing uses it yet, the lengths of old and new, how it was checked and that no scenario test was run on it, and that his comments sent to Claude come to the coordinator, who has them worked in. Then a list of the parts that leads to each. Then the text whole and word for word, part by part, SKILL.md first, each section with its Select button. ` +
  (s === 'fortress-repo'
    ? `Most of this skill is facts that stand word for word as before. So mark each section "written anew", "in part" or "facts as before" (compare with ${OLD}/${s} by script), and put a list of the sections written anew at the top, since these are what he will want to read. `
    : `${D}/delegating.md is a part of it that he has seen: name it in the list, with a link to https://claude.ai/artifact/2U7LkvDZ83sU28yY8ENA4h, and leave its text out. Put a short list at the top of the sections that wait for his yes to their exact words, each with its link: his role and decisions, how to put an ask, the held list and the review queue, and the register in which the coordinator writes to him, wherever they stand now. These he will want to read first. `) +
  `Build the page with a script from the files, so that no word changes; leave the lines of the front matter out. Make it readable: headings, lists, code, definitions. Write "the coordinator", never "you" for it, in your own words on the page. Commit the page's source as ${D}/page-new-${s}.html. Return the link in the summary.`)

const readers = { 'coordinator': readCoordinator, 'fortress-repo': readFortress }

async function one(s) {
  const k = SKILLS[s]
  const read = await parallel(k.groups.map(g => () => readers[s](g)))
  if (read.some(r => !r || !r.done)) throw new Error(`${s}: a reader came back without its files (${k.groups.filter((g, i) => !read[i] || !read[i].done).map(g => g.id).join(', ')}). Resume the run.`)
  const again = await reread(s)
  log(`${s}: taken apart, the writer starts`)
  const written = await write[s]()
  if (!written || !written.done) throw new Error(`${s}: the writer came back without a whole text. Resume the run.`)
  const looked = await parallel([...k.groups.map(g => () => check(s, g)), ...k.cold.map(g => () => cold(s, g))])
  log(`${s}: ${looked.filter(Boolean).length} of ${looked.length} readers have looked at it`)
  const mended = await mend(s)
  const over = await whole(s)
  const done = await last(s)
  const shown = await page(s)
  log(`${s}: ${shown && shown.summary}`)
  return { read, again, written, looked, mended, over, done, shown }
}

const out = await Promise.all(names.map(s => one(s).catch(e => ({ stopped: String(e && e.message || e) }))))
return Object.fromEntries(names.map((s, i) => [s, out[i]]))
