# Facts for the coordinator's sections on the record and the boot

For the writer of the coordinator skill: what the reader needs and cannot know. The purposes are in `../coordinator-purposes/core-3.md`.

- Paths without a leading `/` start at `/home/user/fortress`. `C` stands for `explorations/coordinator`, `T` for `explorations/coordinator/tools`.
- In brackets: the place in the old text. **S** is `SKILL.md`, with the section. **R** is `references/record.md`, with the section.
- **checked** marks what was looked at in the tree on 25 December. **new** marks what the old text doesn't hold.
- `fortress-repo`'s "records part" is `.claude/skills/fortress-repo/references/records.md`.

## 1. The files of the record (S, "The record: what goes where")

Under `explorations/coordinator/`:

- `FACTS.md`: facts of the language and of the original tree as the revival changes it, and measurements of them. The original tree is the specification, the papers, the library, the implementation with its build and its test harness (R, "What an entry is"). **checked:** 916K characters, 515 entries.
- `POSITIONS.md`: the curator's decisions about the project. **checked:** 166K characters, 135 entries. Its section "History he knows (do not re-explain)" is cited by other parts.
- `FACTS-history.md` and `POSITIONS-history.md`: where each entry came from, and its earlier lines.
- `INDEX.md`: one line for each note under `explorations/`. **checked:** 426K characters.
- `PLAN.md`: the phases, each with the numbers of the review-queue items that it needs, and the parked items. Its first section, "Where we stand", says where the work stands. **checked:** the line that gives each phase's state ("States") stands in its third section, "The phases".
- `PLAN-history.md`: the items moved out of PLAN, word for word, under a heading for the change that moved them.
- `BOOT.md`: the boot note. `HELD.md`: the held list. `review-queue.md`: the review queue.

Elsewhere:

- The reports and notes, under `explorations/`, hold the detail.
- `explorations/fortress-gap-ledger.md`: the gap ledger, one numbered row for each known gap between the team's design and the tree. Its earlier rows: `explorations/fortress-gap-ledger-history.md`.
- The skills: `coordinator` holds how the coordinator works with the curator and the workers, `fortress-repo` the rules that bind workers, `cloud-container` the platform.
- Facts of the platform go to `cloud-container`. Facts and rules of the revival's own process, such as its tools under `T`, its hooks and workflows, go to `coordinator` or `fortress-repo` (S; R, "What an entry is").

## 2. The boot note, the held list, the principle candidates (S, "The record", "The boot")

**What the boot note holds:**

- what runs, with each run's ID and estimate, and what to do when it ends;
- the ask that waits for the curator's answer, marked deferred if he deferred it, or else the next question, both by review-queue number;
- the session's model; the one next process stop; the armed check-ins, by name; the URLs of live pages;
- during a batch, the name of the check-in file, `<scratchpad>/batch<N>/checkins.txt`, which holds the run's ID and the check-ins' IDs (`references/batch.md`, "While it runs").

**Who else writes or reads it, or counts on it:**

- `references/delegating.md`: the estimate of a long job, written at its launch.
- `references/batch.md`, "While it runs": the check-in file is named before the launch. From the gather's start to the batch's push, the main tree isn't changed, the boot note included, and a compaction waits for the push.
- `references/skill-rewrite.md`, "The method", step 7: the note's part "Pages" holds the URLs of the page of skill drafts and the page of `fortress-repo` changes, and up to which item he has read. The record-landing workflow reads that line (`T/record-landing/README.md`, "The skill update").
- S: a rule that the skill doesn't hold yet at a compaction is quoted into it. The first question of a new order of work is written into it.
- Between two whole rewrites, only an instruction in the skill to write into it changes it.
- The coordinator writes it, not a clone. It is pushed before the answer to "can you be compacted or cleared?". `/clear` empties the context.

**The held list** holds:

- the points of a reading that the curator hasn't ended, each one line in the coordinator's words with the UTC time of his message. **new:** since 24 December `workbench.py` prints a message by its ID of twelve digits and a dash;
- the principle candidates;
- the points for `fortress-repo` that wait while the record-landing workflow runs;
- in its last section, "Smaller items he still owns", the smaller items that the curator owns.

A line leaves when its point is addressed and the evidence is checked. A question may move to the review queue.

**A principle candidate** (S): a principle that the coordinator drew from the talk and that the curator hasn't stated as a decision. One line on the held list with the UTC time of his message, marked as the coordinator's if it proposed it. All go to him in one message, as a list and not as an ask, before each batch's launch. The launch follows his review. If his go for that launch says to launch with no further word, the list goes with the launch message. At his yes, an Opus writer adds the entry with `record.py`. At a yes or a no, the line goes. Workers read POSITIONS, not the held list.

**The skill writer's task** (S): one task before the next compaction or clear, with all points since its last task and each fault that the curator named. For a change that waits for his yes, the order is: cold read, the writer's fixes, the exact words in chat, the same words on the page of skill drafts. During a turn-by-turn reading, live texts and the writer's task wait for its end, unless he marks a point "now". The method: `references/skill-rewrite.md`.

**Hook, new:** `.claude/hooks/curator-words-reminder.sh` runs after a call that changed `HELD.md`, `BOOT.md` or `POSITIONS.md`, at most once in a turn. It tells the coordinator to read his own messages on the subject again before the line stands. He approved it on 10 November.

## 3. Searching (S, "The record")

`T/facts-extract.sh QUERY ...` prints in parts of at most 28,000 bytes. `--part N` prints part N, `--help` gives all forms.

- `'F-87'`, `'P-48'`: an entry, whole. `'R-307'`: a row of the ledger.
- `'F-87+'`, `'R-307+'`: also what it cites, and every entry, row and file line that cites it.
- `'history:F-87'`, `'history:R-307'`: its history.
- `'index:WORDS'`: the INDEX lines that hold every one of the words. **checked:** the newest first, ten at most.
- `'doc:PATH#HEADING'`: a section of a note (R).
- `'positions:WORDS'`, `'ledger-find:WORDS'` and the title query `'WORDS'` are in `fortress-repo`'s records part. **new here**
- `git log -S'F-87' --oneline -- explorations/coordinator/FACTS.md`: the commits that touched an entry (R, "Reading and writing").

Places that can hold a thing that seems to be missing: for a rule, the `SKILL.md` and the parts of every skill; for past runs and messages, `workbench.py`, which reads both backup branches and the live transcript (`references/analysis.md`, "Finding out what happened"). The branches are `transcripts-blinded` and, before it, `transcripts`.

**Where a decision comes from** (R, "Reading and writing"):

- `python3 -I explorations/coordinator/positions-audit/tools/leads.py 190`, with the entry's number. It takes up to a minute (its README says 2.5 seconds). It prints each text that the entry had, with its commit and the reason on record; the curator's messages before each commit; his later messages that may bear on it; and each line of the record that names it. A Sonnet scout runs and reads it. For many entries: the mining workflow (section 7).
- `python3 -I explorations/coordinator/positions-audit/tools/quote.py "WORDS" 2026-12-22T12:23`: whether a message of his in that minute (UTC) holds the words. It prints EXACT, NORMALISED or NO MATCH.
- A history in depth or a passage of a report goes to a Sonnet scout. The provenance lines tell it where to dig.

## 4. Writing entries (S, "The record"; R, "Reading and writing")

- `T/record.py` is the only way to write FACTS and POSITIONS. Commands that write: `add`, `set`, `merge`, `split`, `remove`, `apply`, and `note` (**new here**: adds a block to an entry's history and leaves the entry). Each needs `--from PATH#HEADING` or `--note WHY`; `note` always needs `--note`. The tool stamps the time and copies the earlier line to the history. It commits nothing. Its header gives the usage.
- `record.py check --base COMMIT`, with the commit before the edits, runs before every commit. It shows that nothing was lost. It also lists the entries over 600 characters. That list is a measure and asks for nothing.
- `record.py split` with `--dry-run` lists each pointer to the entry, `--repoint FILE` takes the judgement of each. The steps are in `fortress-repo`'s records part, as for a row.
- The record file and its history go into one commit.
- A decision goes into POSITIONS in the next commit after he states it. A proposal of the coordinator's enters only at his yes.
- An entry is one line, `- F-87 **Title.** Text.` Its number is permanent and never used again. Its title and text are free to change.
- A skill is changed by the skill writer's method (`references/skill-rewrite.md`), a workflow's brief by the order in section 7 below. A skill change that waits for his yes goes to the page of skill drafts (S, "The curator's role and decisions").
- Live texts, in which a corrected premise is put right: the record, PLAN, the review queue, the boot note; the page sources under `explorations/coordinator/pages/`; the skills; the briefs of tools and workflows. Not live: a history file, a `sources.md`, a finished report.
- The record is public.

**Committing** (S, "The record"): a tracked file with `git commit -- PATHS`. A new file first with `git add -- PATHS`, then the same. Never `git add -A`, `git add .`, `git commit -a`, or a commit without paths. The main tree is the checkout at `/home/user/fortress`, not a worktree. A batch's gather stages its files there, so while a batch runs `references/batch.md`, "While it runs", says what may be changed. Push after every commit, in the order of `fortress-repo`'s committing part (`references/committing.md`). A session in a cloud container can't delete a branch on GitHub and doesn't try it with another tool (`cloud-container`, `SKILL.md`, "Rules for every agent").

## 5. The form of an entry (R, "What an entry is")

**Terms** (R, head):

- **history**: `FACTS-history.md` or `POSITIONS-history.md`. Under each number, one block for each change: a provenance line (the time, the kind of change, the report's section, the commit, who, why) and the line as it stood before.
- **pointer**: an entry's or a row's number in the sentence that needs it, with a few words: "It builds P-48, on a type parameter that a call does not fix."
- **pass**: the coordinator's rewrite of what a worker wrote into entries of the right form.
- **rule of work**: a rule of how to do a task, which holds whatever the facts are: how to build, test, brief, record or plan.
- **opening**: a FACTS entry's bold title.

**A FACTS entry:**

- The opening is one sentence: the main claim, or what all its claims share, in the words that a search would use (the construct, the operator, the class, the test, the path). No example, limit, defect or second claim, and no number of a row or an entry.
- The body doesn't repeat the opening. Its parts, in this order, only those that it has:
  1. further claims on the subject;
  2. limits: conditions, exceptions, what no run or test covers;
  3. how it works;
  4. what it means for the work, only where a reader would act otherwise without it, and only as the report or the hand-over states it;
  5. open defects;
  6. a choice made without the curator's word, or the decision that it builds, as "It builds P-48", with its subject;
  7. its evidence;
  8. the report's section that holds the detail.
- The kinds of evidence: observed in a run or a test, read in the code, read in the git history, inferred. That a form runs, or that a program gives a value, needs a run or a test.
- It names no skill, and cites none as its ground or for its detail.
- A rule of work is cut from it, and its facts stay. If no skill has the rule, it stays and goes on the list for the skill writer in the pass's report.

**A POSITIONS entry,** after its number and bold title: what he decided about the project, and why, in one or two sentences; where it applies; what it requires of the work. His exact words stand there only where they are the decision. His dictated words go to the history with their time.

**Both:**

- No plan and no status: no "Built." or "Still to build:", no PLAN phase or item, no review-queue item, no word that it waits for his review. "The curator's to decide" is not status.
- The words for a worker's choice: "a worker's choice, which the curator has not decided (`rung-walk-elements/REPORT.md` section 1)", or the ledger row whose kind is `deliberate`. When he decides, "It builds P-N" with its subject takes their place in each entry that `git grep` of the words or `facts-extract.sh 'R-589+'` finds.
- A gap is a row in the ledger. The entry cites it with a few words on the symptom: "refused (R-507)". The gap's message, cause and workaround stand only in the row. A row cites no entry of FACTS or POSITIONS, and says in words each decision that it needs.
- Other pointers: "the identity's fallback (F-59)", "its repair the curator's to decide (R-589)", "deliberate (R-N)". Never a row's status, such as `NEGATIVE-VERIFIED`. A bare list of numbers goes to the history.
- A count that each landing changes stands in one entry: its value, what it counts, the kinds with the largest share, how to read a move. The others give that entry's number. A count of a single measurement says so.
- A term that a reader of the skills lacks isn't explained in the entry. It goes into the pass's report, or a chunk's `concepts.md`. The orientation workflow's next consolidate run brings it into `fortress-repo`. A term that belongs to one entry alone is defined there.
- No size is a target. The register is halfway to ASD-STE100.

**The six questions** to each sentence and claim. Other texts cite them by number (section 9):

1. Does a row, a POSITIONS entry, a test or another entry hold it already? Its number or the test's name takes its place, with a few words.
2. Would a worker or the coordinator act otherwise without it: what to change, which path, call form or value to use, which test to write or trust, which row to file or fix, what to ask the curator? It stays.
3. Would the reader misread another sentence without it? It stays.
4. Is it the evidence, or the report's section? It stays.
5. Is it detail needed only while doing the work: a line number, a list of sites, a timing? The report keeps it.
6. Does none of these keep it? It goes, a whole entry too. The history keeps the text.

**Before a claim or an entry goes:** `facts-extract.sh 'F-87+'`, and `git grep -n -F` of the claim's own words. If a row, a skill, a test, a tool, PLAN or the review queue cites or restates a fact of the tree, the claim moves to the entry that owns its subject and the line is repointed, or the claim stays. A line that cites a cut rule of work is repointed: a skill's text or a tool to the skill's passage, a `sources.md` line to where the rule came from. The removal's provenance names the task in which a reader meets the claim, and why the reader acts the same without it.

**The six checks,** for a consolidation of FACTS. Only a check that fails or can't be settled is written down, with the passage quoted:

- scope: title and text agree on the path, the conditions and the limits, and claim no more than the evidence shows;
- present meaning: a reader can tell the property of today, or a measurement tied to its day, without a batch's history;
- evidence: the cited support exists and holds the claim; the entry says its kind and its uncertainty;
- comprehension: a reader can say the fact and what it means in own words;
- ownership: one subject; no repair history or copied count hides it;
- consistency: entries on the same subject agree, or say how their scopes differ, or that they conflict.

**The four dispositions,** one for each entry. The clarity workflow uses these words:

- keep: every check passes;
- reword: the meaning holds, the wording or the stated scope fails;
- reorganize: detail moves out, the entry is merged into its owner, or split;
- investigate: the support or the consistency isn't settled. That question is settled first, and the fact isn't deleted meanwhile.

An entry that fails scope, evidence or consistency doesn't stay as it is. No score is given.

**Worked examples,** five entries, read before the first entries of a consolidation: `T/facts-extract.sh 'doc:explorations/coordinator/process-engineering/record-rule-draft.md#Worked examples'`. **checked:** 22,535 bytes, about 9,300 tokens.

## 6. The pass (R, "The pass")

- When: a worker has finished, and before the next boot or batch reads FACTS. On POSITIONS: at each landing, and when he replaces a decision.
- Who: after a single worker outside a batch, the coordinator (S, "The standing goal", names it as an example of a step that is the coordinator's own, or a clone's). In a batch, the record's writer, by `explorations/coordinator/batch-roles/record.md`, which has its own text of the pass. After a landing, the record-landing workflow.
- What it starts from: a rung writes its findings as draft lines in `record.md` in its worktree, with the parts that `fortress-repo`'s hand-over lists (records part, "Writing to the record"). They are added with `record.py apply`.
- What is checked against the source, beyond the form: the path (walk or the compiled path); the form of call (a dotted method call or a top-level call); the range of values; the conditions; every other entry that states a behaviour that changed, linked or not.
- P-190: an entry that rests on a compiled path which treats a named library class or function unlike a program's own says so. It says that P-190 rules out such a build as a design, and names the general rule that would give every program the same gain, or says that none is known.
- If a cut text named an item of PLAN or the review queue, that item must name the entry.
- The report gives each sentence that the pass added, with the question that keeps it. **The landing's roles cite "The pass", step 3** (the search before a removal) **and step 5** (this report).

## 7. Consolidations and their workflows (R, "A consolidation", "The consolidation tools")

- A pilot of three or four entries first, their new texts on a page beside the old ones (S, "Pages"), then the rest on his go. The record-landing workflow takes no pilot.
- FACTS: chunks of 20 to 32 entries, through the clarity workflow. **checked:** its README says "about ten entries", and for the re-sort twelve chunks of the whole of FACTS. So the README is the place for the size.
- Chunks may run side by side, each a run of its own that writes only its own entries. A claim that moves into another chunk stays in its old entry until that chunk has landed. Two entries may hold it meanwhile, never none.
- The test of a chunk before it goes in: a worker writes a quiz of the choices that the entries bear on, with its key. Fresh Opus workers answer it, two at least from the old entries and two from the new. The new ones score at least what the old ones score. A lost point is the new text's fault where its sentences drop or change what the reader needed. A point that all readers of the new text lost and all of the old kept points to that. Such a chunk stays off `main` until it is mended and passes.
- A chunk that passes is applied on `main` by the steps of the README, then committed and pushed.

**The workflows,** each with a README that says how to run it and what to do with its output. Only the arguments and the input files that the README names go in.

- `T/record-landing/`: brings the record in line with a landing. It lands and pushes its own commits (`references/batch.md`, "The landing").
- `explorations/coordinator/positions-audit/`: the mining workflow. It finds whether a POSITIONS entry comes from his words or from an agent's summary or default. Its writer changes only a sentence that is false, stale or not his. It runs before the clarity workflow on entries that it hasn't traced.
- `T/record-clarity/`: the clarity workflow. It makes entries read on their own, with their meaning kept. For FACTS it first judges each entry by the six checks, and rewrites only those marked reword or reorganize.
  - Re-sort mode, when a chunk's folder holds `plan.md`: it also moves each claim to the entry that owns it.
  - With `findings.md` in a chunk's folder: it corrects what a review found, and only that.
- `T/orientation/`: keeps `fortress-repo`'s part on what the revival changed (`references/revival-changes.md`) short enough to read whole. Update mode runs after each landing. Consolidate mode runs when a cold read or the quiz shows that the part no longer reads whole, or when an update can't keep it within the README's budget. **checked:** the budget is 8K to 12K characters.
- **new here:** `T/ledger-clarity/` and `T/ledger-pass/` for rows of the ledger, `T/plan-consolidate/` for PLAN.

**The order when a workflow fails its job** (R; cited by name in two files of `T/record-landing/evidence/` as steps 1 to 3 of "The consolidation tools"):

1. A worker finds out why, from its runs and its post-mortems (`references/analysis.md`).
2. The correction is proven in a pilot, and proposed to the curator with the result.
3. The corrected workflow runs over the whole record.
4. Every later landing runs the same corrected briefs and checks.

The curator decides only those open questions of the runs that are his. These go to the review queue.

## 8. INDEX and the gap ledger (R, "INDEX and the gap ledger")

- A line in INDEX: ``- `PATH`: `` and the note's header comment. The comment says what the note answers and what it found, in the words of a search.
- A run's working files (briefs, chunks, checks, the reports that the result draws on) go into an `evidence/` folder beside its results file, by `git mv`, done by the worker that writes the results file. Only the results file gets a line.
- `explorations/coordinator/check-index.sh` lists new notes: first the studies with three new notes or more, then the notes without a line. It skips folders named `evidence` and some others from a list in the script. That list isn't extended to let a folder pass.
- The ledger's rows stand in topic sections and keep their numbers for good. `T/ledger.py` is the only way to write it. Its `split` divides a row (`fortress-repo`'s records part). `explorations/apl/lessons.md` and other views are derived from it.
- Scripts for a check of the ledger, in `explorations/coordinator/ledger-health-2026-10-22/scripts/`, each run with `python3 -I`:
  - `signals.py`: rows that may be out of date, such as one that cites a file that is gone, or whose defect a commit says is fixed. About a minute.
  - `unpinned.py`: rows of open defects that cite a line of the tree and give no commit for it.
  - `sizes.py COMMIT`: rows near the length that `ledger.py` allows, and the ledger's growth since that commit.
- The length that `ledger.py` allows is 1,200 characters for a row (`fortress-repo`'s records part).

## 9. Headings, numbers and words that other files rely on (checked)

**`references/record.md`:**

- "What an entry is" is read as a brief by `T/record-landing/` (`sort.md`, `entries.md`, `routing.md`, `check.md`, `judge.md`), `T/record-clarity/` (`assess.md`, `writer.md`, `resort.md`) and `positions-audit/full/evidence/briefs/writer.md`. `C/review-queue.md:1266` cites it, and the headers of `FACTS.md` and `POSITIONS.md` cite the file.
- They count on these things being said there: one subject for each entry; the opening; the body's parts in their order; the pointers and their one direction, with no skill named; no plan, no status and no account of how the fact came about; rule of work; the six questions (question 2 in `routing.md` and `sort.md`; "question 5" in `resort.md:65`, which doesn't fit today's question 5; question 1, on pointers, is the nearest); the search before a removal; the check of consistency; that before a split the claim moves to the entry whose opening would lead a searcher to it; the term that is kept out of an entry.
- "The pass": `entries.md`, `check.md` (step 3), `entries.md:50` (step 5), `judge.md`.
- "The consolidation tools": `C/HELD.md:195` and the two files of evidence. "A consolidation": one file of evidence and `C/postmortem-2026-09-27-record-keeping-REPORT.md:61`. "INDEX and the gap ledger": `C/review-queue.md:1172` and `:1179`. "Reading and writing": S only.

**`SKILL.md`:**

- "The boot": `C/README.md` ("its one home"), `C/INDEX.md:111`, `T/positions-facts.sh`, the hook `.claude/hooks/after-compaction.sh` ("follow the coordinator skill's section The boot, step by step"), and `references/delegating.md` in its old form.
- "The record: what goes where": `C/CLIMB-BATCH-42.md:3273`.
- "The parts": `C/HELD.md:231`.
- `T/skills-lint.py` holds an old sentence on the pass as a sample of good text. It doesn't ask for it in the skill.

## 10. The boot (S, "The boot")

When: at session start and after each compaction. If the curator names another form of the boot, that form holds.

After a compaction, before anything else: load `fortress-repo`, then `coordinator`, both with the Skill tool. **new:** the Stop hook `model-check.sh` looks for exactly these two loads since the last compaction. If one is missing, it stops the turn with a message that starts `BOOT CHECK`. The hook `after-compaction.sh` gives the order to boot.

The steps by number, as other texts count them:

0. The serving model: `T/model-now.sh` prints the model of this turn's reply. If it prints nothing: the tool `get_session` without a session ID, its fields `session_context.model` and `external_metadata.last_served_model` (about 6K tokens). Neither Opus nor Fable: section 11. Then the transcript backup: section 11.
1. Load `references/record.md` and `fortress-repo`'s `references/records.md`. Run `T/positions-facts.sh --boot`: it prints FACTS section by section, whole for each entry that POSITIONS cites, and every other entry by its opening. It prints part 1 and the number of parts; `--boot --part N` prints the others. **checked:** 8 parts of at most 28,000 bytes, 68 entries whole, 447 by their opening. Then `POSITIONS.md` whole, in pages, since it exceeds one page of the Read tool.
2. `PLAN.md`, its first section.
3. The boot note, then the held list.
4. `git log --oneline -15`, for a worker's commit newer than the boot note.
5. If the boot note says that a batch runs: load `references/batch.md` and read what its "While it runs" names. Nothing is said about the batch before that.
6. Load `references/delegating.md`.
7. `explorations/coordinator/check-index.sh | head -30`: the new notes. For the notes of one study, do what it says. Every other note without a line gets one.
8. After a compaction, if the curator isn't away (S, "Quiet times"): the calibration check, a few short lines:
   - the current goals;
   - where the work stands, with each phase's state, from PLAN and not from the history of the batches;
   - the ask that waits, by review-queue number, marked deferred if it is; or else the boot note's next question, by its number;
   - the next moves;
   - the coordinator's picture of the project's history;
   - a running batch in one line: its stage, as step 5 read it, and whether its run has stopped.

**new:** at every boot also `python3 .claude/skills/coordinator/scripts/annotate/new_talk.py --state`, which says whether the readers of new talk run. If its second line says `TROUBLE`, somebody looks into it. The boot note asks for it, and lists it for the skill writer. (`skills.md` has the rest.)

"To read FACTS whole" means every entry's opening, as in step 1. INDEX is never read whole, except in the full boot.

**The full boot,** only at the curator's word: `FACTS.md` in pages, every entry whole, in place of step 1's script, and `INDEX.md` whole after step 1.

Size, **new:** the coordinator puts a boot at about 230K tokens (late December).

**After an interrupt or a process stop** (S, "The boot"): whether a worker runs is read from the harness's notice at the top of the turn, for a Workflow agent from its `result` line in the run's journal. An output file is complete if it holds the last part that its brief asks for. How to go on: `references/delegating.md`, "Interrupts and process stops", which has the newer facts.

## 11. The model check and the backup (S, "The boot")

**The model check** is the Stop hook `.claude/hooks/model-check.sh`. It runs at every turn's end, in every session that loads the repository's settings, headless ones included unless `FORTRESS_HEADLESS=1` is set. Its messages:

- `MODEL ALARM`: the turn ran on neither Opus nor Fable. The session gets one more turn. The hook's text asks for: the alarm as the first line of the reply; the same line as a push notification; no other work until the model is Opus or Fable again or the curator says to go on.
- `MODEL CHECK FAILED`: the check couldn't read the model. Then `get_session`, and a word to the curator in the first line of the reply.
- `BOOT CHECK` (**new here**): see section 10.
- Said in the skill only: the alarm goes over "Quiet times", also over the "." at a check-in. His "go on" holds until the model changes again. After it, each later alarm stands in the first line of the reply, with no push notification.

**The transcript backup** is a worktree, `/home/user/fortress-transcripts-blinded`, on its branch `transcripts-blinded`. Checked at every boot and after every restart of the machine, since it fails without a message.

- Worktree missing or not on its branch: re-arm it before the rest of the boot (`cloud-container`, `references/container-loss.md`, "Re-arming the backup").
- Otherwise the last line of its `.backup.log`. Sound: it ends `push=ok`, or reads `ahead=0 push=none`. `push=failed` or `push=left`, or older than the machine's last start (`uptime -s`): run `scripts/backup.sh --run` in the worktree, and read the new last line.
- The backup runs only at a turn's end. So at the first boot after a restart its last snapshot, a commit of the transcripts, is older than the restart, and that is no fault. Only a missing or broken worktree is re-armed.

## 12. The parts, and when each is loaded (S, "The parts")

- `references/delegating.md`: before a worker is briefed, launched, watched or resumed. Also at every boot.
- `references/batch.md`: a batch, from its preparation to its review.
- `references/road.md`: the order of the curator's questions, a fork, a failure to put into PLAN or into a batch's target, idle time, a plan to make the workers' commands faster.
- `references/record.md`: before FACTS, POSITIONS, INDEX or a history file is edited. Also at every boot.
- `references/skill-rewrite.md`: when a skill is to change.
- `references/analysis.md`: to measure the work, or to find out what happened.
- `references/workbench.md`: before a study of how the coordinator works, a new or changed lens over the conversation, or work on the project's memory.
- `references/sources.md`: each rule's source, for maintenance only.

## 13. Who does which step, where a program or a role counts on it

- Opus writes what goes into the record. A Sonnet scout digs in histories and reports.
- The planner plans batches from PLAN's phases, so PLAN is rewritten before the planner starts. The coordinator does it or has a worker do it.
- The record-landing workflow, not the coordinator, brings the record in line after a batch. It needs no step of the coordinator's before its push.
- The worker that writes a study's results file moves the other files into `evidence/`.
- The clarity workflow leaves two files for the coordinator: `queue.md`, whose questions go to the review queue, and `concepts.md`, which goes to the orientation workflow (its README, "After a chunk").
