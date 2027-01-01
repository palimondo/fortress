<!-- The arcs, the lens on top of the episodes: one file for each subject that kept coming back, told through all the months, as the latest input for the last rewrite of the skills before the next climb batch. Talked through with the curator on the evening of 31 December 2026. The first arc, on FACTS, has the curator's go of 1 January 2027 and is made by `make.py`. -->

# The arcs

**arc**
: One subject of our work that kept coming back, followed through all the months across the episodes, in one file. In a television series, a story arc runs across many episodes, and each episode adds a piece to it.

An episode ends with its days. The arcs are built on top of the episodes. An arc is no episode: episodes are what it is made from. The curator chose the name on 1 January 2027 at 00:42 UTC, "Arc it is." (`b6a281a2-174d`), from four that the coordinator had put to him: arc, case history, thread and lesson.

**What an arc tells:** what was tried, how long it held, why the trouble came back, and what was different the time that it held. At its end stands what we know now: what works, what does not, and what nobody has tried. Each sentence names the episodes on which it rests, so that one can go down from a lesson to the episode, and from there to the messages.

**The principle that it is held to:** each lesson is paid for once, and every stretch of work starts from what the last one learned. So at each step the arc asks whether the next one started from what was known, or paid for it again.

**The example that the curator confirmed, FACTS.** It was cut six times in September and grew back; the cause was found on 2 October; the large cut came on 13 October; on 25 December it stood at 955K characters, and the same kind of cause was found again. To it belongs how a fact reaches the one who needs it, such as when the coordinator began to load FACTS by its openings.

**The subjects of the arcs,** a list of the coordinator's that the curator called "roughly right": the record; briefs; the climb batch; how the curator's words become rules in the skills, and get lost; how the coordinator talks with the curator; the coordinator's own context. FACTS is the trial, and the texts of the record come next (below).

**Taken back:** the coordinator then cut the lens by six "handovers" in place of the subjects. The curator: "That's not what it is."

**What the curator said on the order of the work, on 1 January 2027 at 00:39 UTC** (`83f5b8f4-6e93`, slips of the dictation mended in brackets):

- **FACTS is the trial, and the skills don't wait for the whole lens.** "Facts should be used as trial. We don't have to finish the lens before we use [it] to improve the skills and prompts."
- **Then the texts of the record, as one flow of information.** "After facts, other focus of trial should be text of the record. Our whole information flow (ledger, positions, boot, plan, held and review lists, reports, workflows and their prompts… did I forget something?) should be mapped again with full history, motivations, analysis of process leaks and issues."
- **What it must bring about:** "Process improvement, kaizen should bring about solution to recurring problems. Where prompts alone are not sufficient we must build harnesses (workflows, hooks)." So where a subject's history shows that a written rule was tried and the trouble came back, the arc says so, since there the remedy may have to be a harness.
- **The mid-term goal:** "And probably another level of the memory hierarchy on top of everything that gets to level of compression seen in Claude.ai memory files. That's mid term goal."
- **The short-term goal:** "get ready for launching the next batch from solidly improved grounds."

**What he said on the two steps, at 01:08 UTC on the same day** (`75e7710a-6bc7`), once he had heard what his list lacks (below):

- **He takes the list up.** "Good list. Crucial part of mapping our information flow."
- **First what the next batch needs:** "Let's focus on what's on critical path to launching next climb batch first." That path stands in `PLAN.md`, "The way to the next batch".
- **Then the systematic review of the whole flow, by both lists:** "Then Systematic review of this list of yours as well as what I mentioned already on my list."
- **Episodes and arcs are the means, and for each piece there are four questions:** how and why it came about, what it is for, how well it works, and how to improve it. "It seems complex and complicated, but I think that episodes and arcs will help [us] holistically understand how and why these pieces came about, what is their purpose and how well they work and how to improve them."

## How the arc on FACTS is made, by the curator's order

The coordinator had proposed one writer with the episodes and the earlier studies together, and two readers (`6dd2ae09-7d60`). The curator, at 01:29 UTC on 1 January 2027 (`c86b0554-8fc5`): "I'd prefer we work first on the workbench from episodes to arc only. Simultaneously and independently from reports on index. Then combine them to see how these methods compare/complement/replace each other. And do synthesis from both for the next step on the critical [path]." And on the question whether it shall start: "Yes. You have a go for these while tokens last and after the reset as well (schedule a notification in case we run out of quota)."

So two arcs are written first, and the trial also tries the two ways against each other. **`make.py go`,** in the background, goes through the steps, and after a stop or the week's limit the same command goes on where it stood. `make.py status` says how far it is. Each step is a headless Opus session, and what it is told stands in files here:

1. **Two writers at the same time,** who don't know of each other. Both get `write.md` word for word, which says what an arc is and what it has to answer, `facts/subject.md`, which says what belongs to the subject, and `alone.md`. None of these says what the coordinator or the curator believes to have happened to FACTS.
   - One has all the episodes with their list and `later.yaml` (`facts/sources-episodes.md`).
   - The other has INDEX and the reports that it names, with the evidence beside each study (`facts/sources-reports.md`). The record itself, such as FACTS, PLAN and the held list, is not among them, and neither is anything of the workbench.
   - Each works in a folder of its own, with no tool that leaves it. A small model tried it (`make.py trial`): to read, search or write outside of the folder is refused, and no instruction of the project reaches it.
2. **Two readers,** by `hold.md`. Each first reads the raw trail, how the file grew and shrank in git and the curator's messages on it, and writes down what it shows. Only then do they open both arcs, each in another order: what one has that the other lacks, where they contradict each other and who is right, and whether one could stand in for the other.
3. **The hardest check goes to the end,** "What we know now", by a worker of its own and `ends.md`, claim by claim: is it shown, or only said? It also looks for what is in force today and stands in neither end.
4. **One arc of both,** by `join.md`, from a fresh writer to whom every source is open. Three texts come out of it: the arc, how the two ways compare, and what follows for the skills, the role files and the planner's brief, which are next on the way to the batch.
5. **The first reader holds these three against the trail** (`again.md`), and the writer mends them and cuts them to some 2,500 words for the arc (`mend.md`).
6. **The curator reads it.** If it is good, the arcs on the other texts of the record are made in the way that has shown itself to be the better one.

**Where it lands:** `facts/arc.md`, `facts/ways.md` and `facts/next.md` are for the curator. `facts/evidence/` has the two arcs, the readers' pages, the check of the ends, and what each worker said at its end. Each step is committed and pushed when it is done.

**The cost,** an estimate: some 2.5M tokens, 0.6 to 0.7 percent of the curator's week, and some two hours. `test_make.py` tries the runner without a model.

## The reader who finds the subjects

**A step before the arcs, to which the curator agreed: a reader who finds the subjects.** Proposed by the coordinator at 01:13 UTC on 1 January 2027 (`b6a6348d-ff98`); the curator at 01:15, on "That would test the lens and our lists at the same time": "Agreed." (`c9e4f9b7-0ad3`). The curator hoped that the subjects "should come up as arcs unprompted if that workbench lens works well" (`f6f9f11b-7d50`). In the coordinator's plan somebody names the subject first, so nothing would come up that nobody had thought of. So before the arcs, a fresh reader goes through all the episodes in short form, without having seen any of the lists on this page, and names the subjects that keep coming back, each with its episodes. Its result is then held against the lists. What it finds and the lists lack, they missed. What the lists have and it does not find is either missing from the episodes (next section) or never gave any trouble.

It is ready and waits for the last old episodes to be written anew. `subjects.sh`, in the background, starts one headless Opus session at the highest effort but one. It gets `subjects.md`, its brief, and below it all the episodes in short form, the first line, the matter, the outcome and what stood open (`../accounts/episode.py --short`), and no tools, no skills and nothing else of the repository. The short form leaves out the kinds of the episodes, since they are a sorting of ours. The script refuses to start as long as an episode is of the first form; `--size` says which are. The text has some 440,000 characters, so the reader should write some 130,000 tokens. Its answer lands in `evidence/subjects/answer.md`, and the script prints which episodes it does not name. Then somebody holds it against the lists on this page.

## Where the pieces came from, and which beginnings no episode tells

The curator remembered: "All of them came about during some kaizen episodes, IIRC." (`f6f9f11b-7d50`) A clone held both lists against `record-origins-evidence.md`, the timeline of the rounds, git and the episodes, at 01:14 UTC on 1 January 2027. That holds for about half of the pieces. It searched the episodes by commit, date and words and did not read each one, and some of them were still in their old form, since the rewriting was running.

- **Born in a round of improvement, and told by an episode:** the three skills (3 October) and the coordinator's own (12 October); the boot note and the held list (20 September: `09-19-own-reading`, and for their own files `10-10-boot-note-and-held-list`); the batch's script and record (17 and 18 September); the roles and prompts in files (22 and 23 December); the review after each batch; the profile of what he knows; the model check, the workbench, the inventory and the probe session.
- **Born in the middle of other work, and told by an episode:** the gap ledger (8 September), into which the gaps that the microGPT runs had found were merged.
- **Born in the middle of other work, and told by no episode:**
  - FACTS and POSITIONS (15 September, 10:44 UTC), since he was tired of hearing again what he knew: "We need to get some preamble somewhere so that we do not rehash stuff that I know."
  - INDEX (the same evening), after the coordinator had missed the note on boxing. He had not asked for an index.
  - PLAN (17 September) and the map of the repository the night before, since he asked for an honest state of things with concrete steps.
  - The review queue (2 October), since he wanted to work through lists that lay in several places.
  - `CLAUDE.md`, the habit of reports, the first backup of the transcripts and the first pages (August).
- **Small pieces whose beginning is hardly told anywhere:** the history files, which appeared one by one from 19 September to 25 December; `Closes:`, which no episode names, and `Remedy-test:`, which two name; the headers of our tools; the app's compaction summary, which one episode names.

The later troubles of all but the small pieces are told, often several times.

**Why these beginnings are missing:** the episodes were cut only from the phases on how we work, 82 of some 110. The phases of plain work are left out on purpose. 10 to 16 September, the APL side quest and the climb towards the compiled microGPT, are such phases, and FACTS, POSITIONS and INDEX were born there.

**What follows for the writer of an arc:** the episodes alone would not tell why FACTS, POSITIONS, INDEX, PLAN and the review queue were made. `record-origins-evidence.md` has these beginnings with his messages: sections 12 to 22, and for `CLAUDE.md`, the backup, the pages and the reports sections 2, 5, 6 and 9. It ends on 11 October. On FACTS, the writer who has the reports finds it through INDEX, and the one who has the episodes is not told that something is missing, so the trial shows whether that one notices. The reader who finds the subjects would meet the large pieces by their troubles, and would not find the small ones.

## What his list of the flow's texts lacks

He asked "did I forget something?". A clone made this list on 1 January 2027 from the tree and the earlier studies, and did not query the index of `flow.py`. He heard it shortened, the first six points and most of the others by name, and took it up ("Good list", above): these texts join his own list for the systematic review. The notes on how each one leaks are the clone's. The most important come first.

1. **The skills with their parts, and `CLAUDE.md`.** The skill writer writes them. The coordinator and the workers read them at the start. They leak on both sides: rules of his drop out when a skill is rewritten (13 rounds since August), and a prompt can override a skill.
2. **The talk itself, with its backup and the workbench.** It is the only source of his words, and is read on demand. In the round of 26 to 31 December, 39 of 55 agents searched it, and 3 asked the annotations.
3. **The compaction summary, and beside it the inventory that a hook takes.** The app writes the summary, and the next context reads it first. On 15 December it counted batches where he wanted the state of the phases.
4. **INDEX, the way to everything else.** Workers and the coordinator write it, and it is searched on demand. 4 of the same 55 agents asked it. All nine findings of that round stood in an earlier document, and seven were found again.
5. **A batch's own record, `CLIMB-BATCH-N.md`, with a section and a reading list for each rung.** The planner writes it, and every agent of the batch reads it. Perhaps he counts it under "plan". A duty to list the open gaps vanished when the record of batch 43 was trimmed, and nobody noticed for five days.
6. **The briefs that the coordinator types by hand,** for a planner, a review, a single worker or a clone. They stand in no file. Since 8 October the facts hardly reached planners and workers.
7. **Reviews and post-mortems.** Fresh reviewers write them, and the coordinator reads them once. A proposal in one lives only if the coordinator takes it up, and the one of 23 November against the ledger's main fault was lost that way.
8. **Commit messages, with their lines `Closes:` and `Remedy-test:`.** The inventory of what is owed and the review after a batch read them. No measure was found of how well they work.
9. **The history files** of FACTS, POSITIONS, PLAN, the ledger and the review queue. They are read when a reason is asked for. Where an entry differs from his words in its history, people act on the entry.
10. **Messages between sessions, and the texts of check-ins.** They stay in the coordinator's context until somebody files them.
11. **What goes to him:** the chat, the pages with his comments, and `curator-profile/PROFILE.md`, which the light boot leaves out.
12. **What the tree itself teaches:** tests, comments in the code, and the READMEs and headers of our tools. The clarity workflow was forgotten in October and again on 25 December, though the skill named it.

Hooks carry knowledge too, in the text that they inject. He names them as harnesses.

## Which earlier work holds part of the mapping

Found by the same clone, and the ground from which the review starts. Paths start at `explorations/coordinator/process-engineering/`, unless they begin with `explorations/`.

- **Origins and motives:** `record-origins-evidence.md` traces 23 homes of knowledge in the order in which they appeared, each with his message before it and how its use changed. It ends on 11 October.
- **Every try at a memory, and why it fell short:** `explorations/reviews/project-memory-2026-12-24/HISTORY.md`, whose section 3 has nine causes that come back, and `QUESTIONS.md` beside it. It also serves the mid-term goal.
- **The processes, and who changes which text:** `explorations/reviews/process-map-2026-12-19.md`.
- **The leaks:** `kaizen-timeline-2026-12-31/`, sixteen rounds, with `evidence/what-came-back.md`, `evidence/lost-orders.md` and `evidence/reuse-in-this-round.md`; and `question-walkthrough-2026-12-25/evidence/`, with `22-where-his-word-gets-lost.md` and `10-where-the-briefings-lost-the-facts.md`.
- **Single texts:** the prompts, `prompt-layers-2026-12-30/REPORT.md`; FACTS and POSITIONS, `record-consolidations-2026-12-23/`; the ledger, `ledger-origins-2026-12-28/SUMMARY.md`; INDEX, `index-use-archaeology.md` and `index-consolidation-2026-12-23/`; the boot, `kaizen-timeline-2026-12-31/evidence/the-boot-since-summer.md`.
- **Tools, in `.claude/skills/coordinator/scripts/`:** `flow.py` says who wrote, read, launched and sent what, over all transcripts. `annotate/across.py`, which is on trial, reads all marked points of one matter over all the months and says what was repeated, replaced or not kept, so it is possible material for the arcs. `workbench/STUDIES.md` lists the studies by question.
