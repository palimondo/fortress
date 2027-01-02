<!-- The arcs, a lens of the workbench on top of the episodes: one file of fields for each subject that kept coming back, followed through all the months, and the commands that ask it. What an arc is, how one is asked, how one is made, and the curator's words on it since the evening of 31 December 2026. The first arc is on FACTS, by the curator's go of 1 January 2027, and what that trial taught stands here too. -->

# The arcs

**The form below is the first iteration, and the curator means something else by an arc** (2 January 2027, 08:50 UTC, `3d62365d-3f49`, and 10:31, `5130786c-2abe`). `DESIGN.md` has the second, in its third draft: how the levels build on each other, what the first arc on FACTS lacked beside the report made from it, the requirements, the technical design with the IDs, how new talk becomes episodes and arcs by itself, and the trials. His words: `evidence/his-words.md`; why the first iteration failed: `evidence/first-iteration.md`. By this draft the folders, commands and sources of the first iteration stay, and its form gets new fields and the look at the other subjects. `evidence/sample-boot.yaml` is a sample of the draft before it, whose form is out. It is a proposal. Until his word on it no arc is made or changed, and the three that exist stay as studies.

**arc**
: One subject of our work that kept coming back, followed through all the months across the episodes. In a television series, a story arc runs across many episodes, and each episode adds a piece to it. The curator chose the name on 1 January 2027 at 00:42 UTC, "Arc it is." (`b6a281a2-174d`), from four that the coordinator had put to him: arc, case history, thread and lesson.

**An arc is a lens and no report.** The curator, at 01:39 UTC on 1 January 2027 (`fbb31153-8646`), on a plan that would have made one: "keep in mind this is supposed to be a workbench lens: it works from transcript > conversation > lenses (annotations, episodes, other lenses we have built already). It is building on this substrate and leaving behind useful reusable building blocks for others. This is not [an] exercise in report writing. It is about building and improving the flexible context management toolbox to [answer] these questions. We already have been [making] reports and they ended up as dead bits on GitHub (digital equivalent of Paperpile doorstops)." So an arc is data, as an episode is, and a command asks it.

**What an arc holds,** in `SUBJECT/arc.yaml`: how the subject came about; the steps, each with what brought it up, what was known by then, what was done and in which form, what came of it, whether it held, and why; and what we know now: what works, what does not, where nobody looked, what nobody has tried. Every step and every point leads down to its episodes, messages or commits, and a remedy also to the place where it stands today. `write.md` has the fields. Beside it, `SUBJECT/subject.yaml` has the words and the file by which the subject is found.

## How one is asked

`arc.py`, with `A=explorations/coordinator/process-engineering/workbench/arcs/arc.py`:

    python3 $A                       the arcs that there are, and whether something newer has outdated them
    python3 $A facts                 one whole, to be heard; "facts end": only what we know now; "facts steps": only what was tried
    python3 $A facts NAME            a step or a point, and what it rests on, down to the messages in a sentence each
    python3 $A --steps               across all arcs: what was tried, by its form (a rule in a text, a script, a step that runs by itself, a habit, a home of its own,
                                     one-time work), and how it went. --steps 'rule in a text' 'came back' leaves only those
    python3 $A --points 'nobody looked'      across all arcs: one state of what we know; without a state, all four
    python3 $A --of 10-10-boot-note-and-held-list     the arcs, steps and points that an episode, a message, a commit or a report belongs to
    python3 $A --of .claude/skills/coordinator/references/record.md     before a skill, a role's file or a tool is changed: the remedies that stand there, and what came of them
    python3 $A --stale               new and changed episodes, the curator's messages on the subject, and the commits on its file since an arc was made, and the
                                     remedies that no longer stand where the arc says
    python3 $A --unused facts        the episodes that speak of the subject and that the arc does not name
    python3 $A --check FILE          writes an arc in its form, and says what is wrong

Two blocks that an arc needs serve every study, and stand where others look for them:
- **The episodes of a subject:** `accounts/episode.py --on 'WORDS' PATH`, by words, by the commits that changed a file, and by what was found later. `--kind 'rule lost in a rewrite'` gives those of one kind of trouble. `--sources NAME` prints what an episode rests on.
- **The raw trail of a file:** `workbench.py --trail PATH [FROM [TO]] [--grep 'WORDS']`, how it grew and shrank in git, day by day, how much of that came with new entries and how much in old ones, and between that the curator's messages that name it. `--count 'PATTERN'` gives for each day how many lines held something.

**All arcs on one page, to hear and to comment on:** https://claude.ai/artifact/GG6AnpMPUtyZMkrFuwsNzX. `page.py` writes it from the `arc.yaml` files, each arc with what we know now first, and across all of them what was tried by its form. After an arc is made or changed, run it and publish `pages/arcs.html` with that URL. **The three reports on FACTS,** the one from the talk, the one from our reports and the synthesis of both, word for word, are on a page of their own: https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke, written by `reports.py facts`. The first two were written anew on 1 January 2027 by `plain.md`, and the synthesis, `facts/reports/final.md`, on 2 January.

**An arc grows old.** When new episodes speak of a subject, `--stale` names them, and the arc gets its new steps from them, by `write.md`. No command does that yet.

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

## The first arc, on FACTS, and the control sample beside it

The coordinator had proposed one writer with the episodes and the earlier studies together, and two readers (`6dd2ae09-7d60`). The curator, at 01:29 UTC on 1 January 2027 (`c86b0554-8fc5`): "I'd prefer we work first on the workbench from episodes to arc only. Simultaneously and independently from reports on index. Then combine them to see how these methods compare/complement/replace each other. And do synthesis from both for the next step on the critical [path]." And on the question whether it shall start: "Yes. You have a go for these while tokens last and after the reset as well (schedule a notification in case we run out of quota)."

At 01:46 UTC (`2e8a25a0-6b2c`), when the coordinator called the side of the reports a second arc: "This isn't second arc. This is a control sample using the existing record artifacts: index and reports. The two ways are then feeding our process improvement. You can in the end write reports from both paths and synthesize a final report for process improvement of how we handle facts and where do we plug our process holes. But it leaves behind new workbench lens, live tool."

**It ran on 1 January 2027 from 01:57 to 02:40 UTC,** and wrote 2.7M tokens, some 0.8 percent of the curator's week. The runner and the briefs as they were then: `git show a892e6d740:explorations/coordinator/process-engineering/workbench/arcs/make.py`.

- **Two answered the same questions at the same time,** and neither was told of the other, or of what the coordinator or the curator believes to have happened to FACTS. The arc's writer had the workbench and no report. The control sample had INDEX and the reports in a folder that no tool leaves, which is the way that the record offers today, and nothing of the record itself or of the workbench.
- **Two readers** went through the raw trail first and then held both against it, and a third worker took apart, claim by claim, what both say one knows.
- **The arc's writer mended the arc** and took in only what leads down to the talk or to git. A fresh writer made the final report, the first reader held both against the trail once more, and the writers mended and cut them.

**What came of it:** `facts/arc.yaml` stays and is asked. `facts/reports/final.md` is for the curator: how we handle facts, where it leaks, and what plugs each hole. It feeds the skills, the role files and the planner's brief, which are next on the way to the batch. `control.md` and `workbench.md` beside it are the reports of the two ways, and `facts/evidence/` has the readers' pages, the check, and what the workbench lacked. These are of this one time.

**What the trial taught, and what was changed for the next arc:**

- **The two ways complete each other, and the second need not run each time.** The talk shows why a remedy came, how it was lost and what the curator wants. The reports have the careful counts. So the next arc takes the counts from the reports, by way of its reader, and the full control sample runs only if the subject asks for it (`with: control sample`). The same holds for the final report (`with: final report`).
- **One reader does,** since both found the same four main gaps. The reader looks again at the end, where faults of the mended texts were found.
- **The check claim by claim stays.** Four claims would have misled somebody.
- **The writer's faults stand in the brief now** (`write.md`): episodes that were listed and not opened, a remedy that worked and that the curator had refused since, "nobody has tried" without a look at today's instruction, a number from a later retelling, and refusals that fell away while the text was shortened.

**What the workbench lacked, and what became of it** (`facts/evidence/what-the-workbench-lacked.md`, section 2):

- **Built:** `arc.py --unused`, the episodes that an arc leaves out. `workbench.py --trail FILE FROM TO --count 'PATTERN'`, how often something stood in a file, day by day. In `--trail`, how much of a day's growth came with new entries and how much in old ones, for every file whose entries have numbers. The field `today`, where a remedy stands now, by which `--of PATH` and `--stale` work. And the earlier texts of one entry are open to the arc's writer (`facts-extract.sh history:F-35`).
- **Left out: a search of `episode.py --on` through the kinds of the episodes,** since `episode.py --kind 'rule lost in a rewrite'` does that already. The writer did not know it, so the brief names it now.
- **Left out: a lens `counts`,** a line for each count that a report holds. It would take a reading of some hundreds of reports, for a need that came up once. The next reader finds the counts of one subject through INDEX. If that fails on the next arc, it is worth another look.

## How an arc is made

**A new subject** is a folder with a `subject.yaml`, as `facts/` has one: the title, the words and the file, or several files with commas, by which it is found, the time at which its talk ends, and a text for all its workers. That text says what belongs to the subject, and nothing of what we believe to have happened to it.

**`make.py go SUBJECT`,** in the background, goes through the steps, and after a stop or the week's limit the same command goes on where it stood. `make.py status SUBJECT` says how far it is. Each step is a headless session, and what it is told stands in files here:

1. **The arc's writer** (`write.md`) works on the workbench: the episodes as the way in, and from there every lens, the conversation, the raw trail and the commits. No report: the commands that it may run are named to it one by one, and everything else outside its folder is refused. `make.py` counts which it used, and names a report that it opened all the same by way of git. A small model tries what it can reach (`make.py trial SUBJECT`).
2. **The reader** (`hold.md`) first goes through the raw trail and writes down what it shows. Only then does the reader open the arc, and then the reports for their counts: what the arc lacks, where it is wrong, and for each gap whether the workbench could have told it.
3. **A check, claim by claim, of what the arc says one knows** (`ends.md`), at the same time: is it shown, or only said? It also looks for what is in force today and does not stand in the arc.
4. **The arc's writer mends the arc** (`lens.md`), and says what the workbench lacked and what is worth building.
5. **The reader holds the mended arc against the trail** (`again.md`), and the writer mends and cuts it (`mend.md`).

With a control sample (`control.md`) and a final report (`final.md`), these run beside steps 1 and 4, and the other steps look at them too.

**Where it lands:** `SUBJECT/arc.yaml` stays. `SUBJECT/evidence/` and `SUBJECT/reports/` are of the one time. Each step is committed and pushed when it is done. **The cost:** some 1.4M tokens by the steps of the trial that remain, an estimate. `test_make.py` tries the runner without a model, and `test_arc.py` the commands.

## The second and the third arc

**What reaches a worker of a batch** (`worker-ground/`), and **orders and rules when their texts are written anew** (`rewritten-texts/`). The first is step 3 of `PLAN.md`, "The way to the next batch". The second came from the reader who finds the subjects: 17 episodes tell of orders that fell out when a text was written anew, and the next step of that way writes skills and role files anew. Neither asks for a control sample or a final report. Each `subject.yaml` was tried with `--on`, `--trail` and `make.py desks` on 1 January 2027 at 02:54 UTC.

**Who decided that they start:** the coordinator, in the night of 1 January 2027, on the curator's "Continue autonomously. See you in the morning." (`abadae0c-425b`, 01:48 UTC), since the tokens that were left of the week lapse at its reset at 10:00 UTC. The curator had agreed to the critical path, which has the first of them. They had heard at 01:44 UTC (`76d3f287-0ab8`) that the coordinator would take the second one next, and had not answered. When these two start, the curator has seen neither the arc on FACTS nor these subjects.

**Both stand** since 03:41 and 04:14 UTC that night. What the next batch needs from the three arcs is proposed in `../../next-steps-2026-12-31/step-4-from-the-arcs.md`, which also looks at the count of `--steps` by form, step by step: two of the steps tell one event.

## The reader who finds the subjects

**A step before the arcs, to which the curator agreed: a reader who finds the subjects.** Proposed by the coordinator at 01:13 UTC on 1 January 2027 (`b6a6348d-ff98`); the curator at 01:15, on "That would test the lens and our lists at the same time": "Agreed." (`c9e4f9b7-0ad3`). The curator hoped that the subjects "should come up as arcs unprompted if that workbench lens works well" (`f6f9f11b-7d50`). In the coordinator's plan somebody names the subject first, so nothing would come up that nobody had thought of. So before the arcs, a fresh reader goes through all the episodes in short form, without having seen any of the lists on this page, and names the subjects that keep coming back, each with its episodes. Its result is then held against the lists. What it finds and the lists lack, they missed. What the lists have and it does not find is either missing from the episodes (next section) or never gave any trouble.

It ran on 1 January 2027 at 01:34 UTC, when the last old episodes were in place, and named 54 subjects (`evidence/subjects/answer.md`; held against our lists in `against-our-lists.md` beside it). `subjects.sh`, in the background, starts one headless Opus session at the highest effort but one. It gets `subjects.md`, its brief, and below it all the episodes in short form, the first line, the matter, the outcome and what stood open (`../accounts/episode.py --short`), and no tools, no skills and nothing else of the repository. The short form leaves out the kinds of the episodes, since they are a sorting of ours. The script refuses to start as long as an episode is of the first form; `--size` says which are. The text has some 440,000 characters, so the reader should write some 130,000 tokens. Its answer lands in `evidence/subjects/answer.md`, and the script prints which episodes it does not name. Then somebody holds it against the lists on this page.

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

**What follows for the writer of an arc:** the episodes alone would not tell why FACTS, POSITIONS, INDEX, PLAN and the review queue were made, but the talk of those days does, and `write.md` says so and sends the writer below the episodes. `record-origins-evidence.md` has these beginnings with his messages: sections 12 to 22, and for `CLAUDE.md`, the backup, the pages and the reports sections 2, 5, 6 and 9. It ends on 11 October. On FACTS, the control sample finds it through INDEX, and the arc's writer has to find the beginning in the talk, so the trial shows whether the workbench leads there. The reader who finds the subjects would meet the large pieces by their troubles, and would not find the small ones.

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
