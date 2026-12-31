# Facts for the first half of the coordinator's `SKILL.md`

For the writer. What the reader of that file needs and can't know. The purposes are in `<scratchpad>/skill-principles/rewrite/read/coordinator-purposes/core-1.md`.

- The place in the old file stands in brackets: **G** the glossary, **S** "The standing goal", **R** "The curator's role and decisions", **E** "The facts of this environment".
- Paths start at `/home/user/fortress`. `references/` is a folder of the coordinator skill, unless another skill is named.
- **new** marks what the old text does not hold. **changed** marks what differs from it. **elsewhere** marks a fact that another file holds as well.

## 1. What other files rely on

- **Headings.** "The standing goal", "The curator's role and decisions" and "The facts of this environment". The first two are cited:
  - "The curator's role and decisions": `explorations/coordinator/climb-batch-workflow.md` line 80, `explorations/coordinator/review-queue.md` line 1, `references/batch.md`, `references/road.md` (three times), `references/skill-rewrite.md`, the batch records from 19 to 42 (`explorations/coordinator/CLIMB-BATCH-<N>.md`, each with a copy of the definition of "consequential"), and `SKILL.md` itself, also in "Talking to the curator" and its "An ask".
  - "The standing goal": `HELD.md`, and `SKILL.md`, "An ask", for the search into why a design exists.
  - "The facts of this environment": no live file was found that cites it.
- **The word "consequential"**, with the four signs in section 4. The record-landing workflow uses it (`explorations/coordinator/tools/record-landing/`: `README.md`, `check.md`, `judge.md`, `routing.md`, `sort.md`), and `climb-batch-workflow.md`, lines 80 and 159. They open an item in the review queue only for a consequential decision.
- **The order in which his answers are asked for** (the question on which the most later work rests comes first): `references/road.md` points to "The curator's role and decisions" for it.
- **When the peer languages weigh** (section 4): `references/road.md` and "An ask" point there for it.
- **What of the skill waits for his yes** (section 6): `references/skill-rewrite.md`, step 4, points there for it.
- **The clone's prompt**, "You are a clone. Finish the ask and inform the main coordinator.": the same words stand in `.claude/hooks/clone-question.sh` and `.claude/hooks/after-compaction.sh`.

## 2. Terms

All from **G**, unless marked.

- **curator**: the person in charge of this restoration. For what he refused as a description, see the purposes file, "What contradicts", 2.
- **coordinator**: the coordinating session. The record and the pages call it so.
- **worker**: an agent that the coordinator launches for one task. It is a subagent of the Agent tool, an agent of a workflow, or a headless `claude -p` session.
- **clone**: a copy of the coordinator with the whole conversation. The Agent tool calls it `fork`, `subagent_type: "fork"`. In this project, "fork" means something else.
- **fork**: a design question with more than one way forward.
- **cross-area question**: a fork that touches at least two of the specification, the library and the implementation.
- **record**: the project's memory in the repository. "The record: what goes where" lists its files.
- **entry**: a line of `FACTS.md` or `POSITIONS.md` with a permanent number, such as `F-87` or `P-48`.
- **PLAN**: `explorations/coordinator/PLAN.md`, the order of the work in phases, and the parked items. It numbers its items anew in each section, so whoever points to one names section and item.
- **review queue**: `explorations/coordinator/review-queue.md`. It is the one home of every question that waits for his word, numbered, sorted by theme, and cited by number. It takes three kinds: a decision for him, a re-approval row that the work has reached (`references/road.md` defines the row), and a landed decision to which he objected.
- **default**: the option that stands unless he picks another. It is what a question to him recommends, or what an agent landed without his word.
- **batch**: one or more runs of the batch workflow (`references/batch.md`) that are planned together, change the tree in several rungs and land merged. The record calls it a climb batch, with a number. Its folder is `explorations/compile-ladder/climb-batch-<N>/`.
- **rung**: one task of a batch, with a worker and a worktree of its own. Its brief is its section in `explorations/coordinator/CLIMB-BATCH-<N>.md`.
- **go**: his approval to start a named piece of work. "Go" with nothing named starts the background work that the coordinator proposed, and never a batch. A **standing go** covers a named series, and stands in the skill.
- **ask**: a message that puts one decision to him.
- **hold**: a decision for which the work waits until he answers.
- **interrupt**: the stop of a turn by the stop button.
- **process stop**: the end of the session's process, by the platform's cap, by idleness or by a restart of the machine. The platform starts it again in the same session.
- **tokens written**: input tokens plus tokens written to the prompt cache, without cached reads, as `explorations/coordinator/tools/spend.py` counts them.
- **boot note**: `explorations/coordinator/BOOT.md`, what is in flight now.
- **held list**: `explorations/coordinator/HELD.md`, points that wait for him or for the skill writer, a line each.
- **model check**: the Stop hook `.claude/hooks/model-check.sh`. It raises an alarm if the turn ran on neither Opus nor Fable. **new:** the same hook also raises "BOOT CHECK" if the session was compacted and has not loaded both skills since.
- **git-check switch**: the hook `.claude/hooks/git-check-off.sh`, which keeps the platform's hook for uncommitted work off.
- **peers** (R): comparable languages. The word is used and not defined in the old text.
- **archaeology**, **scout**, **tier**: `references/delegating.md` defines them.
- **writer** (the skill writer) and **cold read**: `references/skill-rewrite.md` defines them. The old core uses both without a pointer to the definition.

## 3. Clones, workers, tools

- A clone is launched with the Agent tool, `subagent_type: "fork"`. Its prompt is the sentence in section 1 and nothing more. Several can run at once. Then each prompt gets its own question, in a few words. (S)
- The Agent tool's own description advises to do small jobs oneself and not to launch when in doubt. The skill overrides this. (S)
- **The hook** `.claude/hooks/clone-question.sh` stops the second tool call of a turn, once. The same call, made again, passes, and so does the rest of the turn. (S) **changed**, read from the script:
  - It counts only Bash, Read, Write, Edit, NotebookEdit, Glob, Grep, WebFetch, WebSearch and the three Artifact tools. The launch of a clone, the loading of a skill and the arming of a reminder don't count.
  - Also free: reading the record and the skills (all under `explorations/coordinator/`, each `.md` under `explorations/`, `.claude/skills/`), the tools under `explorations/coordinator/tools/`, `workbench.py --at` and `--sum`, writing and editing, `git add`, `commit` and `push`, and a shell command of more than 1,000 characters or with a here-document. Reading transcripts or logs, and other uses of `workbench.py`, count.
  - The turn that boots is not asked.
- **To pass it knowingly:** the comment `# no-clone:` and a reason, in a shell command of that turn. (S) **new:** the reason is required, and `explorations/coordinator/tools/clone-hook-stops.py` lists the reasons.
- When a worker outside a batch finishes, the pass over the record is the coordinator's own step, or a clone's: `references/record.md`, "The pass". (S) In general, a step that a part of this skill gives to the coordinator stays with it or goes to a clone.
- The way to find why a thing exists is archaeology, `references/delegating.md`. (S)
- `explorations/coordinator/tools/facts-extract.sh 'index:NAME'` finds the reports of a tool's trial and its post-mortems. `'history:P-NN'` prints the history of an entry. (S, R)
- A promise goes into PLAN, an item of the review queue, or a brief. The boot note is not such a place, since it is written anew. (S) For a promised question, the item is opened in the same turn. While a batch's gather runs, nobody writes in the main tree until the push, so the item comes in the first turn after it. Its number then goes into the file from which the work starts. (S; **elsewhere**: `references/batch.md` has the freeze.)
- A script that is used a second time is committed. The skill writer names it in the skill for whose work it serves. (S)
- **The three questions before a test, check or measurement** (S; a Fable reader's words, with his yes, `943382c8-f654`), for each change on its own:
  1. What concrete wrong outcome would it catch in this change?
  2. Does something that already runs, such as the build, a suite or the gate, catch it?
  3. If nothing does, what is the smallest thing that would?

## 4. Decisions

All from **R**.

- **A decision is consequential if it**
  - reverses, bends or reads anew a decision of his;
  - touches microGPT: a line of its three programs, its speed or its readability;
  - chooses among ways that the record does not settle, where the three principles split or are silent;
  - or can't be undone.

  The three programs are C4, C5 and the APL form.
- **The three principles:** the team's later word (P-26), the library as the team wrote it, what the peers do. The peers weigh only where the team's earlier and later word conflict, or where neither the team's text nor its library speaks. A fork is settled when those that speak point the same way. If it is not consequential, the coordinator then decides it.
- **The evidence:** the specification (`Specification/`), the papers (`Papers/`), the library and the code.
- **Where a decision is written:** in FACTS, when it lands, and in one line to him. A rung's small decisions become rows of the gap ledger, `explorations/fortress-gap-ledger.md`. A decision with a default that landed and that is consequential also gets its item in the review queue, with the work that needs the answer. It stays there until he answers. If he objects to a landed decision, it gets an item and is the next ask. It is not a hold.
- **P-190:** no fast path for specific library functions. **P-198:** the language is made fast as a whole, by general structure. **P-210:** the revival keeps the team's work as its custodian. A worker's report has to mark the options that such an entry rules out. If it doesn't, the coordinator does.
- What he knows and is not told again: `explorations/coordinator/POSITIONS.md`, section "History he knows (do not re-explain)", and every decision in that file. (S)

## 5. What waits for his go

All from **R**.

- **Without asking:** a probe, an Opus worker.
- **With his go:** each batch, a new deliverable, and a Fable worker beyond the uses that have a go in advance. Those uses are in `references/delegating.md`, "Which tier runs what".
- One go covers all runs of a batch. A standing go covers only the batches and pushes that it names: `references/batch.md`.
- A method of timing speed: it is put to him first, with how the runs are taken, repeated and compared. For an approved one, the review that holds it is cited. No benchmark suite existed when the rule was written.
- If his yes, or the message that it answers, has left the context, a Sonnet scout fetches both from the transcript. `workbench.py ID -C 2` prints them if the ID is known (`references/delegating.md`).

## 6. How the skills change

All from **R**. The steps are in `references/skill-rewrite.md`, "The method".

- **Waits for his yes to its exact words, with no default:** a change that touches his role and decisions, the asks, the held list, the review queue, the one line for each landed decision, or the register towards him (the bullets at the head of "Talking to the curator"). Also each rewrite of the coordinator skill's `SKILL.md`, or of a whole part of it. In doubt, it waits. It goes on the page of skill drafts, under "Proposed changes", after its cold read and the writer's fixes.
- **Lands after its cold read, without his yes:** every other change of the coordinator skill, and every change of `fortress-repo` and `cloud-container`, `SKILL.md` files and new rules included.
- **Who:** the skill writer makes each change of a rule. A line of a `references/sources.md` is not a rule.
- **What he sees afterwards:**

| Skill | Page | Line in the talk |
|---|---|---|
| `coordinator` | page of skill drafts, updated by a worker after the landing | one line when the worker is done, with the commit, or the first and last of several, and the link |
| `fortress-repo` | page of `fortress-repo` changes, updated by a worker, or by the record-landing workflow after a landing of its own | the same |
| `cloud-container` | none | what changed, why, what it fixes, which risk to watch |

- The boot note holds the links of both pages. The coordinator watches both for comments sent to Claude.
- **A reversal** is made when he asks, in the talk or by a comment on the item. The skill writer puts the old words back, with no cold read.
- A new rule, or a changed meaning, in `fortress-repo` or `cloud-container` is named as such at the head: of the item's reason, or of the line in the talk.
- The next four are procedure, and `references/skill-rewrite.md` is their place. A fix of a path or a section name is a change, except at the landing of an approved draft. The writer's fixes after a cold read need no second one. A draft that is revised on his comments is read once more before it goes back on the page, unless it only takes over his words. The worker's update of the page comes after each landing.

## 7. The place

From **E**, unless marked.

- He reads on an iPhone, often with iOS Speak reading aloud at a fast rate, and he writes by dictation.
- A path of the repository doesn't open on the phone. The link of a page does, and so does a pushed file on GitHub: `https://github.com/palimondo/fortress/blob/main/<path>`.
- His app can show an old state. What is in flight is read from the tree.
- He is on Central European time. The container's clock is UTC.
- The session runs in auto mode, and its permission check can refuse a step for which he has given his go: `fortress-repo`, `references/session.md`, "When the automatic permission check refuses a call".
- The prompt cache lives an hour for the main session and for a headless one, and five minutes for a subagent.
- A process stop comes about every 13 hours. Check-ins are reminders armed with `send_later`, 45 minutes apart, which wake the session while its cache lives: `cloud-container`, `references/stops.md`. **elsewhere:** `references/delegating.md`, "Watching a run".
- A message that he sends during a turn is queued, and stops nothing.
- **changed:** an interrupt ends the turn, and a worker in the foreground with it. Workers in the background go on. **elsewhere:** `references/delegating.md`, "Interrupts and process stops".
- The git-check switch runs at each start of the process and at the end of each turn: `cloud-container`, `references/hooks.md`. If a reminder of the git check still comes, the switch has missed that one turn.
- Cached reads are almost free on his plan, so a cost is given in tokens written. (`ca793f4f-5f77`, 09-30: "Token counts, always report only writes.")
- A worker runs on Opus, unless `references/delegating.md` names another tier. Sonnet writes nothing that he reads (`48533437-2f43`, 10-10).
- He picks the model of the coordinator's session, for its register and for Fable's weekly limit.
