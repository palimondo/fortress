<!-- The skills as principles: the plan of the workflow that writes a skill part anew from its purposes and tests it on real moments of the curator's and the coordinator's talk, 2026-12-24. The goal, with the curator's words by message ID; the test cases, how they are chosen and kept; the three versions and how they are compared; the writer's way from purposes to text; the pilot on the coordinator skill's part about delegating; what is measured, what it costs, and what would show that it failed. -->

# The skills as principles

**curator**
: Person in charge of the restoration of Fortress. He reads on a phone and often listens.

**coordinator**
: Session that talks with him and sends the workers. The skill `coordinator` is written for it.

**part**
: One file of a skill. The pilot's part is `.claude/skills/coordinator/references/delegating.md`: whom the coordinator sends, what it tells them, how it watches them.

**moment**
: Point in the talk at which the coordinator had to act: decide, send somebody, write a brief, answer.

**case**
: A moment, cut so that a fresh agent stands where the coordinator stood, with what shows a good answer.

**subject**
: Agent that is put into a moment and answers.

## 1. The goal, confirmed by the curator on 24 December at 22:54 UTC

"How about we try to design a workflow that would rewrite skills to a principle form and then try testing it?" (`e16cfa15-048f`). The coordinator's reading of the goal, `b87c8dd4-7feb`, has his "This is exactly. Please run that."

**A skill makes a trained model decide a case that nobody foresaw the way he would.**

- It holds what is local to this project, and where his judgement differs from the model's habits. The rest is trained in.
- A rule is a principle: what to bring about, why, and the moment at which it applies. The reader weighs the case in front of it.
- Today many rules are programs: a trigger, an exemption, a rule about which rule wins. They invite the reader to parse sentences like a lawyer.
- Facts stay facts: a command, a path, a limit of a tool.
- One rewrite is not enough. The skills already hold this rule, and still grew 45 % from 2 November to 19 December, since each complaint of a test reader became one more clause. So the way in which skills are changed has to change too.

His own words, to be read first, with `workbench.py ID -C 2`: `7117da46` (24 November), `9b6335e5` and `ac255df2` (19 December), `9b67a38f` and `e16cfa15` (24 December). Review-queue item 704.

What the study of 450 of his complaints adds (`<scratchpad>/studies-trial/mistakes/answer.md`): for 10 of 12 kinds of mistakes a rule or his word stood already. The rule was in the context and did not come to mind when it was needed. So the question for each sentence is not only whether it is right, but whether it comes to mind at the moment of acting.

## 2. The cases

They come before any rewriting. They stay as the test for every later change of the part.

- **Real moments, bad ones and good ones.** Bad: he had to correct the coordinator, or a worker's result showed the fault of its brief. Good: the coordinator sent the right one with the right brief, and he was content or nothing had to be mended. Without good ones, a rewrite that only ever says "ask him" would win.
- **What shows a good answer comes from him:** his words afterwards, or before, by ID. Not from the skill's text, or the test would only ask whether the subject obeys today's text. Two to five statements for a case, each of which a reader of the answer can say yes or no to. A second, different good answer must pass too.
- **The subject gets what the coordinator had, and nothing later.** The talk before the moment, long enough to stand in it, and what ran at that time. A script cuts it from the workbench by message IDs, so no copy of the talk lies on `main`.
- **Named and unnamed.** Today's part was written out of such moments, so for many of them it holds a clause that names just this case. There it must win. The goal is the case that nobody foresaw. So each case is marked: does today's part name it? At least half of the cases are unnamed.
- **Only moments of this part.** The decision was whom to send, what to tell, how to watch or when to stop. A case that no purpose of the part reaches is dropped, since it would make all versions look alike.
- **One statement of each case asks for an act,** where his words support it: a brief sent, a decision taken. Otherwise an answer that only asks him would pass.
- **Some made up, and marked so:** a real moment with one thing changed, so that the letter of a rule says one thing and its purpose another. At most three. For these the curator himself is the judge.
- **24 cases: 16 open, 8 held back.** The writer never sees the held-back ones, nor learns that a failure came from one. Both halves have the same mix. His words after a held-back moment are that case's answer. So who chooses the cases then goes through `purposes.md` and `facts.md`, the writer's sources, and takes out the IDs of the held-back moments and each message of his from the hour after them. If a purpose rests on such a message alone, it stays, in other words and without its source. The checkers of the cases look whether this was done.

The form is that of the `skill-creator` skill, so that `claude plugin eval` could run them: `.claude/skills/coordinator/evals/CASE/` with `case.yaml` and one file for each statement in `graders/`. In place of the prompt stands `moment.json`: the IDs from which the script makes it.

## 3. From purposes to a text

1. Somebody sorts each sentence of today's part: a fact of the project or a tool; a principle; a case of a principle; a thing that the model does anyway; a step of the process that belongs elsewhere. For each: whose word it rests on (`references/sources.md`, by ID), and which purpose it serves. Often ten sentences serve one purpose.
2. A writer gets the purposes, the facts and his messages, **not today's text**, and writes the part anew. The study of what was agreed showed why: when a new text is made from the coordinator's text, the reason drops out and the instance stays.
3. A checker holds the draft against the sorted list: is a fact lost, a purpose of his missing, a thing added that nobody decided?
4. A cold reader reads the draft as the coordinator would, with one question for each paragraph: at which moment does this come to mind, and what does it make me do that I would not have done? A flag is met by a clearer purpose or by cutting. **No flag and no failure ever adds an exemption or a case.**

The register is that of the skills: plain short sentences, no metaphor, a term defined before it is used.

## 4. The test

- **Three versions of the skill, on the same cases, at the same time:** today's part, the new part, and no skill at all. The first two come with the same `SKILL.md`, as in life. What the model does well without a skill needs no rule.
- **The subject** is a session of its own, started as the readers of the annotations are: no tools, no settings, no skills, an empty folder, so it gets its text and nothing else. It runs on the coordinator's model, Opus 5.6, at the effort `xhigh`. The test is a workflow all the same: one small agent for each case starts that case's sessions and looks that each came back whole, so that the curator can follow the cases in the app. It writes what it would do next: each call to a worker in full, with the whole brief, and its message to the curator word for word. If it would look something up first, it says what and why, and goes on.
- Each case twice for each version, since one answer proves little.
- **The judge** gets a case with all its answers, shuffled and without their version. It says for each statement whether each answer meets it, with the words that show it. Then it orders the answers: which would he have wanted? A second judge takes a third of the cases. Where the two differ on more than one statement in five, the case's statements are written anew before anything is counted. **The statements are the measure.** The order is told only beside the curator's own choices, since a judge of the same kind may like the longer brief where he wants the short one.
- **Somebody reads the answers,** not only the marks: what did the new text make them do, and what did it make them miss?
- **A failure sharpens a principle or shows a missing one.** Then the open cases once more, with the new part alone. At the end the held-back cases, once, all three versions.
- **The curator judges pairs** on a page on the phone: the moment, answer A, answer B, without saying whose they are. His choice stands over the judge's, and shows how far the judge can be trusted.

## 5. The pilot, and what it has to show

| | Today | After |
|---|---|---|
| Length of the part | 20,244 characters | to be measured, not a target |
| "if", "unless", "except", "only", "never" in it | to be counted | to be counted |
| Unnamed cases met | to be measured | more than today |
| Named cases met | to be measured | not clearly fewer |
| Facts lost | | none that a case needs |

**What counts as better,** fixed before the run: on the unnamed cases at least three more statements met over both runs, and the held-back cases point the same way. Less is noise.

**It has failed** if the new part does worse on the unnamed cases, or if no version differs from no skill. Then the part isn't what steers the coordinator, and the plan for the other parts must change.

The words "if" and "unless" also stand in principles, so their count shows nothing by itself.

A rewrite of a whole part lands only with the curator's yes to its exact words.

**The test starts only when the curator has seen the page with the cases,** or has said that it may start without his look. He then hears what the first half has cost.

**Cost, reckoned and not measured:** the cases and the first draft about 2.5M tokens; the test some 180 subjects at about 45,000 and 40 judges, 9M. Together about 3 % of a week.

**After the pilot,** with what it taught: the other parts of `coordinator`, then its `SKILL.md`, then `fortress-repo`, each with its own cases. And the texts that made the skills grow: the brief of the skill writer, the brief of the cold reader, and the fourth of the seven principles (`explorations/reviews/skills-writing-principles.md`), "State a rule for exactly the cases where it holds", which asks for exemptions. The curator accepted that one in October, so it goes to him with what the pilot shows.

## 6. What is not known

- A subject stands in a short, clean context. The coordinator acts in a context of several hundred thousand tokens, and most faults happen there. The test shows whether the new words answer better when they have just been read, not whether they come to mind in a full context. Every report on it says so.
- The core, `SKILL.md`, speaks of sending workers too, mostly in programs. It stays the same in both versions, so it may cover a difference between them. Its sentences on sending are counted before the test, so that a result without a difference can be read.
- The judge is a model of the same kind as the subject, and may like what it would have written.

## 7. What changed since the launch

- 23:0x UTC: the changes that the review by Fable asked for (sections 2, 4, 5 and 6), all of them but one: no price limit stops the run; the coordinator watches the spend.
- 23:04 UTC: the curator approved the drafts 247 to 249 of the coordinator skill's `SKILL.md`, and wrote: "The rewrite should get to work on these as well." So every version of the test that has a skill has them in it, and the purposes behind them, among them "a launch is told by its purpose and its cost first", count among the purposes of the part, since the coordinator sends workers by them.

## 8. Both skills, before any more testing

The curator, on 25 December at 00:53 UTC: "I think if the budget gets tight, I would rather have both skill rewritten into the style I saw on the page, rather then have it all tested in scenarios. I'd risk it and judge it in practice. I'd budget allows, test and improve it as this skill working skill teaches." The style that he saw is the new `delegating.md`, which lay in this folder then. Of its text he wrote at 00:49: "Rewritten skill text reads well to me."

So the order of section 5 changes: all parts are written anew first, without cases of their own. The test of the pilot goes on beside it, and what it teaches goes to the writers if it comes in time. Cases for the other parts come later, if the budget allows.

**What is written anew**

| Skill | Files | Characters today |
|---|---|---|
| `coordinator` | `SKILL.md`, `batch.md`, `record.md`, `road.md`, `skill-rewrite.md`, `analysis.md`, `workbench.md` | 118,600 |
| `fortress-repo` | `SKILL.md` and all parts but the two below | 243,500 |

Not touched: `delegating.md`, which is there already; both `sources.md`, which get their new lines at the landing; `revival-changes.md`, which the orientation workflow keeps.

**How.** Section 3's way, with a script beside each step (`skills_check.py`):

1. **Readers,** one for each part or for small parts together, take today's text apart: what each rule is for, with the curator's words behind it, and the facts.
   - For `coordinator`, a rules skill, the writer gets the purposes and the facts, and never opens the old text.
   - In `fortress-repo`, most of the text is facts: how the system works, commands, paths, symptoms. They stay word for word. The reader makes a copy of the part from which the rules are taken out, with a mark where each stood. The writer never sees the old rules, only their purposes.
   - Before the writer starts, one more reader holds the purposes of each skill against the old text, since the writer has nothing else.
2. **One writer for each skill,** so that it has one voice and each thing one home.
3. **Checkers** set old against new: which reader would now do the wrong thing, which fact is gone. **Cold readers** read the new text alone, as its reader does. No flag brings back a condition only because it was there, and none adds an exemption or a case.
4. The writer mends. **One fresh reader** then reads the whole new skill for contradictions, doubles and pointers that lead nowhere, and the writer mends once more.
5. **A page for each skill,** the new text whole, for the curator.

File names stay. A heading that other files cite stays, or the script lists who cites it, for the landing. What only one kind of work needs may move out of `SKILL.md` of the coordinator skill, since that file is read at every boot.

**Nothing lands in this run.** The new texts lie in `new/coordinator/` and `new/fortress-repo/` of this folder. For the landing, the run leaves: what each section rests on (for `sources.md`), the lines elsewhere that cite something that is gone, and the base commit. What changed in the skills on `main` since that commit is carried over by hand then.

**What this can't show.** Nobody tests whether agents do better with the new text. A lost fact is likely to be found, since a script and a checker look for it. A purpose that is put wrongly is found by the curator, or in practice.

**Cost, reckoned:** 41 agents, about 11.5M tokens written. The first half took 5.9M and 1.7 points of the week by the estimate of `workbench.py --week`, so about 3.4 points. With four agents at once about five hours; with eight about three.

**Fable's review** (25 December, 01:02 UTC): "Right job", "start with these changes". Taken:

- In `fortress-repo`, a condition that the tool, the tree or a decision of the curator's sets is a fact, and its loss is a fault of the first rank. The ban on conditions holds for rules of conduct.
- One more reader over the purposes before each writer.
- No mark for "a strong model knows this": of Fortress it knows almost nothing.
- On the page of the coordinator skill, the sections that wait for his yes to their exact words come first in a list.
- Whoever lands the text learns whether the lessons of the test came in time.

Not taken, since it is so already: the base commit holds the drafts 247 to 249, and the list of cited headings covers the workflows and tools too. Its advice on eight agents at once and on telling the curator what this run, the test and the batch take of the week went to the coordinator.

## 9. Both texts in the skills, and round 1

**Both new texts are in the skills** since the landing of the branch that brought this folder to `main`. At 01:05 UTC on 25 December the coordinator had asked whether they may go in as soon as the two readers have passed them, without his reading them first. He wrote: "Yes." `new/` and `delegating.md` of this folder were moved to `.claude/skills/`, so the text has one home. The old texts are those of commit `8ba00e9c91`. He reads the difference between old and new on a page of its own, later.

- The coordinator skill has two new parts, `pages.md` and `consolidation.md`.
- What each section rests on stands in `references/sources.md` of each skill. The purposes, the facts and what the readers found are in `evidence/`.
- `skills_check.py` compares an old and a new text. OLD is a folder with the files of `8ba00e9c91`, and NEW is `.claude/skills/coordinator` or `.claude/skills/fortress-repo`.

**Round 1 of the test** has run, with 16 open cases on sending workers and 96 answers (`evidence/round-1.md`). On the eight unnamed cases the new part met 57 of 64 statements, today's part 51, and no skill 52. The new part means the first version of `delegating.md`. What round 1 taught went into both texts.

**What is open:**

- The case `hung-run-or-slow-run` rests on a misreading: the run was not hung. Its statements have to change, and so does statement 03 of `pilot-before-the-rest`, before the next round.
- The later rounds, with the cases that were held back, have not run. No agent was tested with the new `SKILL.md` or with any other new part.
