# Facts for changing a skill, analysis and the workbench

For the writer of `references/skill-rewrite.md`, `references/analysis.md` and `references/workbench.md`. These are the things that a strong model needs here and cannot know. The purposes are in `../coordinator-purposes/skills.md`.

- The place in the old text stands in brackets: **SR** is `skill-rewrite.md`, **AN** `analysis.md`, **WB** `workbench.md`, with the section or the step.
- "looked at" means that it was checked for this file on 12-25 between 01:00 and 01:20 UTC.
- **new** marks a fact that the old text does not hold. **changed** marks one that differs from it.
- Paths without a leading `/` start at `/home/user/fortress`. `T` is `explorations/coordinator/tools`, `S` is `.claude/skills/coordinator/scripts`, `B` is `explorations/coordinator/process-engineering/workbench`. The three letters are only for this file: write the paths out.

## What other files count on

Keep these headings, or list the change for the landing:

- `skill-rewrite.md`, "The method", and in it a **step 7** on the page of landed changes. Cited by `SKILL.md` (three places in "The curator's role and decisions"), and by `T/record-landing/README.md:73`, `T/record-landing/page.md:13` and `T/record-landing/record-landing.js:194`. `page.md` tells its worker to **read step 7 for the form of the page**, though it holds the form itself too.
- `analysis.md`, "Finding out what happened". Cited by `SKILL.md`, "The record: what goes where", and by `workbench.md`.
- `analysis.md` as a whole: cited by `record.md`, "The consolidation tools".
- `workbench.md` as a whole: cited by `S/annotate/README.md`, which sends its reader there for "workbench" and "lens". So these two terms must be defined in it.
- The orientation workflow's judge writes "run the cold read of the installed part (`coordinator/references/skill-rewrite.md`)" into its results. So the part must say how a cold read is run.
- `SKILL.md`, "The parts", says when each is loaded. `skill-rewrite.md`: "when a skill is to change". `analysis.md`: "to measure the work, or find out what happened". `workbench.md`: "before you plan a study of how you work, build or change a lens over the conversation, or work on the project's memory".

---

# Part A. `skill-rewrite.md`

## Terms (SR, opening)

- **writer:** headless session that makes every edit of the project skills. `T/skill-writer.sh` starts and resumes it, with its standing brief `explorations/coordinator/skill-writer-brief.md`.
- **cold read:** reading of a rewritten part by a worker given only the skill, by the brief `explorations/coordinator/skill-cold-read-brief.md`. It flags each passage that would send it wrong or make it search, with its confidence, and each undefined term.
- **draft:** item under "Proposed changes" that waits for the curator's yes. (SR, step 7)
- **folded item:** item of the page into which a later change to the same passage was added. (SR, step 7; `SKILL.md`, "Pages")
- **page of skill drafts:** page for the coordinator skill. **page of `fortress-repo` changes:** page for that skill.

## The skill writer

- `T/skill-writer.sh new TASKFILE`: a fresh writer. It gets the standing brief, then the task. `T/skill-writer.sh resume TASKFILE`: the next task to the same writer. (SR, the list after the steps)
- Resume it within the hour: its prompt cache lives one hour. (SR; the script's head)
- A fresh writer after a pass over a whole skill, or after the coordinator's compaction. (SR)
- The writer edits and commits the skill files, and does not push. The coordinator pushes. Inside the record-landing workflow, the workflow pushes. (SR; the brief, section 5)
- The script prints the writer's report, its session ID and its tokens, and keeps them under `tmp/skill-writer/`, which git ignores. (**new**; the script's head)
- Its report gives the commits, the new text of each changed sentence, and the decisions that it did not take, with their alternatives. (**new**; the brief, section 6)
- It runs on Opus. The model and effort stand in `T/tiers.sh`. (**new**, looked at)
- Its standing brief sends it to the seven principles, `explorations/reviews/skills-writing-principles.md`. The curator approved these on 10-08. (SR, step 2)
- It puts the source of each change into the skill's `references/sources.md`. A line there is no rule: it needs no cold read. (the brief, section 5; `SKILL.md`)

## The cold read

- The task for the reader follows the standing brief. It names the skill, the base commit (the one before the writer's change) and the changed parts. (**new**; the brief, "Your task")
- The brief already tells it to read `fortress-repo` as a worker new to the repository, and `coordinator` as the coordinating session. (SR, "The coordinator skill", last bullet; the brief)
- The brief already has it run the lint: `python3 T/skills-lint.py --since BASE PART...` (**new**)
- Its report says for each section what the reader would do differently after reading it. That answer shows whether the meaning came across. (**new**; the brief, "Two questions")
- As a headless session, it or a test of a skill needs `FORTRESS_HEADLESS=1` in its environment and a new UUID as `--session-id`. The reasons stand in `delegating.md`, in its section on headless sessions: without the first, an alarm goes to the curator's phone, and without the second it writes under the coordinator's session. On 12-23 a worker forgot the first. (SR, step 3) The heading that SR names, "Which tier runs what", does not hold this any more in the new `delegating.md`: there it is under "Ways to start a worker". (**changed**)
- The writer's fixes of the flags need no second cold read. (`SKILL.md`)
- Nobody reads cold again when old words are put back. (`SKILL.md`)

## The order of a change (SR, "The method", steps 2 to 7)

1. The writer writes. 2. The cold read. 3. The coordinator goes through the flags. 4. The writer mends. 5. The change lands, or, if it waits for the curator's yes, it goes on the page of skill drafts. 6. After the landing, a worker updates that skill's page.

- What waits for his yes stands in `SKILL.md`, "The curator's role and decisions". Nothing of `fortress-repo` or `cloud-container` waits.
- Before an approved draft lands, the writer runs `T/skills-lint.py` and checks the draft's paths and section names. (SR, step 7; approved by the curator on 11-06)

## The two pages

- **Coordinator skill:** the page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr , source `explorations/coordinator/pages/skill-drafts.html`. Two sections: "Landed changes" and "Proposed changes". (SR, step 7; link and source **new**, looked at)
- **`fortress-repo`:** the page of its changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P , source `explorations/coordinator/pages/fortress-repo-changes.html`. Landed changes only.
- `cloud-container` has no page. A change is told in the chat. (`SKILL.md`)
- The boot note, `explorations/coordinator/BOOT.md`, holds both links in its line "Pages". The same line holds the newest word of the curator's on how far he has read, with its time. The page's worker and the record-landing workflow read it there. (SR, step 7) So the links need not stand in the skill.
- The worker publishes by the page's URL. Without the URL, a new page comes into being. (SR, step 7; `SKILL.md`, "Pages")
- For `fortress-repo`, the record-landing workflow updates the page after a landing, by `T/record-landing/page.md`. (`SKILL.md`)
- `page.md` holds the page's form and the rules on what stays, the numbers, the folding, the comments and the publishing. For the page of skill drafts no such brief exists.
- The form of an item, its Select button and its marks: `SKILL.md`, "Pages".
- The ArtifactComments tool lists a page's threads in portions, with a cursor. The newest comment can be in the last portion. (**new**; `page.md`; seen on 11-06, when the first portion held 6 of 16 threads)
- By his yes of 12-25, 01:05 UTC (`5c26b273-57d3`), the new texts of this rewriting land without his reading. The coordinator told him (`c6e9511c-0ec9`): the two pages stay as they are, and a new page shows old against new, after 10:00 UTC. (**new**)

What the old text prescribes for the landed section, if the writer wants it (SR, step 7):

- Items oldest first, numbered on from the page's last item.
- His word that he read up to an item, on the page or in chat, removes it and all older ones. Every comment thread is read before each update, sent to Claude or not. A comment such as "LGTM" on a landed item is such a word. A comment on an item says that all above it is read, unless he says otherwise. Any other comment, also a yes on a draft, leaves its item, and the worker quotes it to the coordinator.
- A folded item goes only if the fold was published before the word's time.
- No item for: the landing of approved words; a change of citation form.
- A reason says what was wrong and what stands there now, not who found it.

## For the coordinator skill alone (SR, "The coordinator skill")

- The baseline interview: `explorations/coordinator/baseline-interview/README.md`, run by `run.sh` beside it. It asks a fresh model what it would do by itself. To be run for each new model of this session. Its answers lie in `answers/`: Fable 5.1 and Opus 5.5. **There is none for Opus 5.6, on which the session runs now.** (the last two sentences **new**, looked at)
- "Name the session's modes first: here, the six parts." The skill has seven parts since the workbench's was added, `sources.md` not counted. (**changed**)
- The writer's task holds the list of rules that must survive. The writer does not read the old skill. A worker checks the draft against the list, then comes the cold read.
- The curator approved a rewritten part? Then a Fable reviewer compares the old and the new one. (SR, the list after the steps) Where it finds something worse, a synthesis is written. `delegating.md` lists this use of Fable among those with a go in advance.

---

# Part B. `analysis.md`

## Where the measures lie (AN, "Measuring")

- The spend of each batch: its own record, `explorations/coordinator/CLIMB-BATCH-N.md`.
- The spend by stage until 29 September: `explorations/coordinator/postmortem-2026-09-29/characterization.md`. By role: `explorations/coordinator/process-engineering/README.md`.
- `T/transcript-study/README.md`: how to split a batch's tokens by role and by kind of work.
- `python3 T/turn-spend.py --short`: for each turn of the coordinating session, what the curator's messages, the reports, the check-ins and each tool added to its context. `--short` gives one line a turn, `--since T` and `--until T` a span. Without a time it starts at the last compaction or clear. The file is not executable, so it needs `python3`. (the last three **new**, looked at)
- A read costs one token for 2.5 to 3 bytes of a file. So a boot is reckoned from the files' sizes. `/context` shows what the last call held.
- **Weights of the models against the week's limit.** By list price, with Opus as 1: Sonnet one half, Haiku 1/40, Fable 2.5 (`6de2643b-90b4`, 12-24). By the curator's usage panel, Fable takes three to four times Opus, and uses up the limit of all models as well as its own (F-212). Take the panel's number for Fable. (**changed**: the old text knows only the list prices. The skill `claude-api` has them.)
- To check a weight: the curator reads his usage panel before and after a stretch of work with one model. (AN)
- The week starts anew on Friday at 10:00 UTC. (`delegating.md`)
- `workbench.py --week` reckons how much of the week is used, how fast and by what. **It is not on `main`.** It lies on the branch `wip/week-spend`. (**new**, looked at)
- Cached reads: how much they count against the limit is not known. (**new**; `6de2643b-90b4`)
- The four kinds of work of a batch: the specification, the checker, the interpreter, the library.

## Finding out what happened (AN)

- `/home/user/fortress/S/workbench.py` prints what the curator and the coordinator wrote in every session since the first (August 2026), the work between two messages, the state at a moment, what the workers did, and sums. Without arguments it prints an overview, with `--help` every form.
- Times are UTC. Run it from the root of the tree.
- **context** (or **part** of a session): stretch from a session's start, a compaction or a `/clear` to the next one. Between two of them the context was lost.
- An ID is the first twelve digits of the record's own `uuid`, with one dash: `631d76d4-0faf`. A search for it finds the record in the raw transcript, in the conversation and in every lens. The first eight digits are enough to ask the script. In a file, write all twelve. (`806c0bd8-ab6a`, 12-24, the curator's word)

The commands, all looked at:

    W=.claude/skills/coordinator/scripts/workbench.py      set in each Bash call
    $W 2026-12-22T08:01 2026-12-22T09:30      who said what, and when, with the work in between
    $W --grep 'nine questions' --short        the messages that hold the words
    $W 16e74bff -C 3                          a message, by its ID, with its neighbours
    $W --raw 16e74bff --next 2                raw records of the transcript, also what a tool printed
    $W --at 16e74bff                          the state then: size of the context, tokens written since the context opened, turns, model, effort
    $W --hand 16e74bff --grep POSITIONS       what the coordinator had read, loaded and searched in that context by then
    $W --sum 2026-12-22 --by tool             the coordinator's own tokens (input, written, cached, output) and tool calls, also by model, day or context
    $W --sum 2026-12-22 --by worker           the same for the workers, by their kind, model and effort
    $W --workers 2026-12-22                   a line for each worker: its ID, description, tokens, tool calls, start and end
    $W --inside a18717b01acbdde99 --short     what one worker, by its ID, or one run (wf_...) did

Forms that the old text does not show, or shows only in passing:

    $W --who curator                          only his messages, with a time, a span or --grep
    $W --brief ID, --report ID                what a worker was told, and what it gave back
    $W --named P-58                           all that the two said about an entry of the record, in order (WB)
    $W --file-at PATH TIME                    a file as main held it then
    $W --parts 2026-12-22 now                 the contexts with their dates (WB)
    $W --rows FROM TO                         the lines of a span in the transcript's own fields, for jq (AN)

- The tests: `python3 .claude/skills/coordinator/scripts/test_workbench.py /home/user/fortress-transcripts-blinded/workbench`. With the folder named, they also make the numbers of earlier studies again and hold the filter against the raw transcripts. That takes about two minutes. (AN; the last two sentences **new**) To be run after a change of the script, or when a number looks wrong, because Claude Code changes the form of its transcripts without notice. If one fails, the script is mended before its numbers are used.
- `T/journal-text.py [--journal PATH] --out FILE FIELD LABEL...` copies a field of an agent's result from a Workflow run's journal into a file. (AN; the form **new**)
- A new number that a second study needs goes into the script, with a test in `test_workbench.py`. (AN)
- The profile of what the curator knows: `explorations/coordinator/curator-profile/PROFILE.md`, about 8,800 characters, from 10-16, with its sources beside it. It is for the coordinating session, before it explains something to him. (**changed**: the old text still orders it.)

---

# Part C. `workbench.md`

## Terms (WB, opening)

- **workbench:** one base for every study of how the revival works, and the ground on which a memory of the project is to grow.
- **raw transcript:** file `GUID.jsonl` that Claude Code writes for a session. Nobody changes it. A worker has one of its own.
- **part:** see "context" above. The word is also used for a file of a skill, so one of the two needs another name. (**new**)
- **conversation:** files in `workbench/conversation/`: the transcript run through a filter. They hold the curator's words, the coordinator's words, and what each tool call was for.
- **lens:** step that runs over the transcripts, the conversation or other lenses, and the folder of files in which it stores what it found, tied to the records by their IDs.
- **output:** what a script joins from the conversation and the lenses for one use: an answer, a page, the texts for a study's readers. Not stored, unless it is a report.

## Where things are

- Scripts: `S/`. `conversation.py` makes the conversation, `lenses.py` the lenses of a script, `workbench.py` the outputs, `grow.py` appends after each turn. Those for the marks of readers: `S/annotate/`.
- Requirements in plain words: `B/REQUIREMENTS.md`, to be read before the workbench is changed or a study planned. How it is built: `B/DESIGN.md`. How a study starts, in five steps: `B/README.md` (**new**). The earlier studies: `B/STUDIES.md`.
- How a reader is briefed and how finds are checked: `B/DESIGN.md`, section 12, "The practices of a study". How a script lens is added, in four steps: section 4, "Stage 2: the lenses". What is not built, the topic map, the way back into the context: section 8, "The levels above, not built". The dense memory: `REQUIREMENTS.md`, point 23.
- The marks: `S/annotate/README.md` explains the whole. To be read before one of these programs is run, changed or tested.
- A study's plan, prompts, counting script and report: a folder of its own in `B/`, with one line in INDEX.
- Requirements of an extension to workers: `B/evidence/worker-requirements.md`.
- Pilots that have run: `B/failures/PILOT.md` and `B/understudy/PILOT.md`.
- The data: `/home/user/fortress-transcripts-blinded`, a worktree of the branch `transcripts-blinded`, never on `main`. The branch's name says "blinded" and means nothing: it holds full transcripts. In it `projects/` (raw transcripts) and `workbench/` with `conversation/` and a folder for each lens.

## Forms

- In every folder, the same part has the same file name: `GUID.start.jsonl`, `GUID.comp-6359723c-6400.jsonl` after a compaction, `GUID.clear-c9df225a-c3e8.jsonl` after a `/clear`. The digits open the ID of the record that opened the part. Lenses join by the file's name and the record's ID.
- A line of the conversation is the transcript's own record with fields left out. No field gets another name.
- The first line of a lens's file names what it is built on, with git's hash of each, or `open`, and who made it. Every other line begins with the `id` of its record.
- Several records can share one time, so a time is no reference.

## Which lenses there are (looked at)

- Permanent, as listed in `/home/user/fortress-transcripts-blinded/workbench/.gitignore`: `conversation`, `files`, `commits`, `runs`, `workers`, made by script; `annotations` and `glosses`, made by readers.
  - `files`: which file's text came into the context, which version, which lines, and how. A program that opened files by itself has no line. `--hand` names these calls.
  - `commits`: each commit that a message or a call's description names, with its full hash.
  - `runs`: which Workflow run was which climb batch.
  - `workers`: a line for each worker when it ends, with its call, model, effort and tokens. One that was sent on has a further line each time. One that runs has none yet. One that was killed gets it after three hours.
  - `annotations`: the points of each message. A point is a stretch that does one thing, such as ask or promise, with what it goes back to and its topic.
  - `glosses`: a reader's sentence on each point.
- On trial: `entries`, by script: each place at which one of the two names an entry of the record. `workbench.py --named` uses it. Older forms count: "row 307" as R-307, "P86" as P-86, "review-queue item 326" as Q-326. The curator has not yet said whether it stays. (looked at in the boot note)
- Also on trial lie folders of studies on this machine: `failures`, `failure-kinds`, `kept-back`, `moves`, `questions`, `reading-*`. (**new**)
- To make a lens permanent: the line `!/NAME/` in `workbench/.gitignore`. The backup then saves it with the transcripts. Until then it is on this machine only.
- To store what a model found: `workbench.py --put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"`. It refuses an ID or quoted words that do not stand in the conversation. `--check` looks without storing.
- For a study's reader: `workbench.py --share PART` gives a part without date, model and size, and warns of words that tell them.
- `workbench.py --take conversation,annotations,glosses ID` joins lenses. `--page PART` makes a page to read on a phone. `--stale` lists the files whose ground has changed.

## What runs by itself

- After each turn, the backup's hook saves the transcripts. `grow.py` then appends what is new to the conversation and to each script lens that has a folder. Its log: `/home/user/fortress-transcripts-blinded/.backup.workbench.log`. So nobody edits these files by hand: a changed file is made anew.
- To make a script's lens again: empty its folder, then in the backup's worktree `flock .backup.lock python3 PATH/workbench.py --write .`, since the step after the backup stops after 90 seconds. (also in `DESIGN.md`, section 4)
- **changed:** the marking of new talk is **on** since 12-24, 23:52 UTC, at the curator's yes (`30c77626-cc1b`). `S/annotate/new_talk.py` has readers mark a stretch of about 38,000 characters as soon as it is full, or when a part has ended.
- `python3 S/annotate/new_talk.py --state`: the second line says "ALL WELL" or "TROUBLE", with the reason. By the boot note, it is run at every boot. The switch is `"on"` in `S/annotate/new-talk.json`.
- **changed:** the older talk is read, back to August. The run ended on 12-25 at 00:44 UTC.

## Asking the marks

`python3 .claude/skills/coordinator/scripts/annotate/marks.py` with:

- `--owed`: what the coordinator still owes, by matters. `--owed --waits`: what waits for the curator. `--owed --matter ID` opens one, `--owed --in FROM TO` keeps to a stretch. The whole list is long: 1,874 matters on 12-25. (the options and the number **new**)
- `--yes`: each yes of the curator's, the text that it answers, and what became of each offer.
- `--context 'WORDS'`: what a worker has to know from the talk on a matter.
- Also `--back ID` (how it came to this), `--topic 'WORDS'`, `--unanswered`. (**new**; `S/annotate/README.md`)
- The last lines of each answer name the talk that is not marked yet, at most some 38,000 characters, with the command that prints it.
- Two things close a line of `--owed`: the curator's own word, or a commit on `origin/main` with the line `Closes: ID.n` in its message. `ID.n` is the point's ID, as the list prints it. The coordinator's "done" does not close it.

`S/annotate/annotate.py` has readers mark much talk at once. It spends real tokens, and each run waits for the curator's go. (WB; the README says the same)

## What is open (WB, "Where it stands"; for the boot note or PLAN, not for the skill)

- No full reading for the two studies of their own. Both use the marks.
- The topic map exists only as the topics of the points.
- `marks.py --context` is a first form of what workers get from the talk.
- Not begun: the way back into the context, and the dense memory.
