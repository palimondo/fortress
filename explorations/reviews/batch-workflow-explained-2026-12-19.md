# The climb batch workflow, explained, and where its roles' rules live

For the curator, at your request of 09:34 UTC on 2026-12-19. Written from the tree at `0adc43b36e`: the batch script `explorations/coordinator/climb-batch-workflow.js` with batch 42b's block spliced in, its manual `climb-batch-workflow.md`, the skills, and the transcript scout's timeline `explorations/reviews/p102-test-first-2026-12-18.md`. "Script:N" below is a line of the batch script. Corrected later that day, after your correction of 10:45 UTC ("Corrected on 2026-12-19", below).

## Where it stands, 2026-12-23

- **This describes the batch script as it was up to climb batch 43.** Since then the script was rebuilt: each role's instructions stand in a file of their own under `explorations/coordinator/batch-roles/`, cut to what the role needs, and the script holds only the course of a run (`workflow-redesign-2026-12-23/REPORT.md`, section 8). For how a run goes today, read the manual, `coordinator/climb-batch-workflow.md`.
- **The question of this report, where the roles' rules live, is answered:** in those files, by the curator's word of 12-23. What no skill holds stands there; what the skill holds is not said again.
- What still helps here: the plain account of what a workflow, an agent and a role are, and the count of the rules that the old texts had added.

## Corrected on 2026-12-19

*This report gave as yours a "hold" of 17 December: that every change to the batch script waits for your yes to its exact words. It was the coordinator's reading of your answer to one ask. At 10:45 UTC today you corrected it: "I don't recall stating such a thing"; a launch go covers the whole batch, and only a serious issue stops it between runs. At 10:34 you had called the script's improvement "fully delegated to the coordinator", and said that the workflow prompts should not restate what the fortress-repo skill holds (`coordinator/HELD.md`, the line of 00:0x on 12-17 and the first line of 10:34 on 12-19). The lines below that rested on the hold are corrected in place.*

- The fixes that edit the script (findings 2 and 5) are the coordinator's to make between runs. They wait for no word of yours.
- Your question stands, narrowed. Your rule of 10:34 settles, under every option, that the role texts do not restate what the skill holds; what stays is where the rules that no skill holds go. Its side point, whether the hold follows the rules to a new home, falls away. The process map puts the question as the batch script's case of its question 2 (`reviews/process-map-2026-12-19.md`).

## The answer in plain words

- The batch workflow is one JavaScript file. A tool of Claude Code, the Workflow tool, runs it.
- The script starts agents. An agent is one Claude instance with its own context. The script gives each agent a written brief, and waits for its answer.
- The roles (worker, skeptic, judge and the others) are not part of the tool. Each role is a function in our script. The function writes the role's brief as text.
- Your picture is mostly right. It is wrong in three points. The tool has no ready-made roles or prompts. The agents hand over through two channels, not one. And our script is not built per task: it is reused, and one block of it changes per batch.
- The role briefs do add their own rules. By my count, they hold about 180 rules of work that the fortress-repo skill does not hold. About 145 of them belong to this pipeline: what one stage leaves for the next, the gate's measures, the numbering of new ledger rows. About 35 are general rules of work. Most of those 35 are the skeptic's way to review a change. No skill holds them. That is the gap.
- Test first shows the problem. A worker that fixes a defect reads the rule in five texts, and its skeptic in six. The rule's reason is in one clause of the skill. None of the script's own passages on test first gives the reason. When P-102 changed, 22 passages of the script and 9 of its manual had to change.
- I recommend a mix. Put the 35 general rules into the fortress-repo skill. Every agent already loads it, and so does every worker outside a batch. Keep the pipeline's rules and its wiring in the script. Do not use agent types now.

The project's terms that this report uses:

- **rung**: one piece of work in a batch, done by one worker on its own branch. The climb is a ladder of such pieces.
- **batch**: one run of the workflow over several rungs, with one merge and one gate at the end. Climb batch 42b runs now.
- **batch record**: the planner's document for a batch, `explorations/coordinator/CLIMB-BATCH-<N>.md`. Its rung sections become the workers' briefs.
- **manifest**: the block of the script that holds one batch's data: the rungs, their sections, their fields, their briefing lists, and the batch's intro.
- **base**: the commit on `main` that every rung starts from.
- **base build**: one built copy of the tree at the base. The coordinator makes it before the launch. Each rung's copy is seeded from it, and the old code runs from it.
- **worktree**: a second checkout of the repository in its own folder, on its own branch. Each rung has one, on a branch named `wip/<slug>`.
- **the record**: the project's memory under `explorations/`. FACTS holds what is established, POSITIONS your decisions, the gap ledger the known gaps (one row each), and PLAN the order of work.
- **Opus** and **Fable**: two tiers of Claude model. Every batch agent runs on Opus, except a judge's second ruling on the same rung, which runs on Fable.

## Part 1. How the workflow is built

### The Workflow tool

This is what the workflow-authoring skill says. That skill is the tool's own reference. It comes with Claude Code, and it is not a file of this repository.

- A workflow script is plain JavaScript. It opens with a `meta` block: a name, a one-line description, and the titles of its phases.
- `agent(prompt, options)` starts one agent. The prompt is the agent's first message. Without a schema, the call returns the agent's last text. With a schema (a JSON Schema), the agent must return an object of that shape, and the tool checks it. This report calls that object the agent's **structured result**.
- The options also set the model, the effort, a label, the phase box in the progress display, a fresh worktree, or `agentType`. `agentType` names a custom agent type from the same list that the Agent tool uses.
- `pipeline(items, stage1, stage2, ...)` runs each item through the stages on its own. One item can be in stage 2 while another is still in stage 1. `parallel(...)` runs tasks together and waits for all of them.
- On this machine, at most two agents run at once in one workflow run. The others wait in a queue.
- The script itself cannot read a file or run a command. It has no clock and no random numbers. It can only start agents and read what they return. So all that the script must know is written into it before the launch, and each look at the disk is an agent's job.
- The agents get the same CLAUDE.md that the main session gets. Ours tells each agent to load the fortress-repo skill.
- A run can resume. `resumeFromRunId`, with the same script and the same arguments, takes the finished agents' results from the run's journal (its log). The first agent call that changed, failed or never finished runs again, and so does every call after it.
- The skill calls the tool opt-in: Claude writes a workflow for a task that the user has opted into. Ultracode is a mode. When it is on, that opt-in stands, and Claude writes and runs a workflow for every substantive task. So the tool does not come from ultracode. Ultracode makes its use the default.

I did not look for a public page of documentation. The coordinator can give you that link.

### What our script is

The script has 2,992 lines. Its manual has 375 lines and about 104,000 characters.

- Lines 1 to 75 and 819 to 2,992 are the same for every batch. They hold the functions that write each role's brief, the schemas of the structured results, the retry and resume logic, the rules for when the gate runs again, and the rule that holds the push. That part has about 273,000 characters.
- Lines 76 to 818 are the manifest. A generator script writes them from the batch record (`explorations/compile-ladder/plan-<N>/manifest/gen<N>.py`). A check script checks them, and the coordinator splices them in. For batch 42b they have about 138,000 characters: nine rung sections copied word for word from the record, one entry of fields per rung, and the batch intro.
- At the launch the coordinator gives two arguments: the base's full hash and the base build's path.
- Between batches the coordinator improves the fixed part where a batch showed a problem. 181 commits changed the script since 2026-09-19, 41 of them in December. The splices count among them.

So your aim of reuse is met. About two thirds of the script's text is reused, and a new batch is mostly a new manifest.

### The stages, in order

A picture:

```
disk check
   |
9 rungs, longest first,
two agents at a time:
  worker -> skeptic
   (judge -> repair,
    only when needed)
   |
(wait for every rung)
   |
gather onto main
   |
review  +  gate,
side by side
   |
(judge -> repair,
 only when needed)
   |
commit stage -> push
```

1. **Disk check** (script:2610-2620). One agent runs `df -P /home/user` and returns its text. The script reads the free space. Under 1.5 G a rung plus 4 G, the run stops before any rung starts.
2. **Rung worker** (`rungRole`, script:1019). One per rung, the longest expected first (script:847). It makes its worktree from the base build and reads its briefing. It states the goal of its change. Where a Fortress program can observe the goal, it writes the test first. It makes the change, and it commits and pushes on its branch as it goes.
3. **Skeptic** (`skepticRole`, script:1110). One per rung, after its worker. It did not do the work. It checks the change by reading, and by small programs of its own on the old code and the new. It fixes what it finds wrong, by the same test-first practice. It marks a fix "contested" when nothing on record settles it.
4. **Judge** (`judgeRole`, script:1210). It runs only on a contested fix, on a skeptic's refusal, or on a worker that stopped. It reads and rules. It builds and tests nothing. Its decision is stands, repair, drop or stop.
5. **Repair round** (`repairPrompt`, script:1276). Only when a judge orders it: the worker role again, with the ruling. One round at most.
6. **Gather** (`gatherRole`, script:1502). One agent in the main tree. It applies each approved rung's change as one commit on `main`. It folds each rung's record lines into FACTS, the ledger and PLAN. It closes the ledger rows that the rungs fixed, and it writes the batch's `RECORD.md`.
7. **Merged-diff review** (`reviewRole`, script:1589) and **gate** (`gateRole`, script:1703), side by side. The review reads the merged change and the folded record. It fixes defects of the record itself, and it sends defects of the code to a judge. The gate builds the tree and runs the suites, the atomic runs and the interpreter's suite on the compiled path. It also runs two measures of the compiled checker over the interpreter's library: the **checker count** (errors up to each component's first) and the **distance** (all its errors, which must reach zero before the compiled path moves onto that library). It reports green or red, and commits nothing.
8. **Judge and repair on the merged tree** (`mergedRepairRole`, script:1983). Only when the review blocks or the gate is red. Then the gate runs again, whole or in part (`repairRerun`).
9. **Commit stage** (`commitRole`, script:2302). It lands the gate's tables, and writes the measured figures into FACTS. It runs the quick microGPT checks under walk (the interpreter) and then compiled. It checks the batch's own commits, pushes `main`, and removes the worktrees. The push is held if a step that cannot be undone was taken.

### What each agent gets, and from where

Every brief but the disk check's opens with a **head** (`head()`, script:926). For batch 42b the head has about 18,800 characters. It holds:

- the batch intro, from the manifest, which the planner writes for each batch;
- a pointer to the fortress-repo skill for how to work;
- three rules on the use of tools, the rules for points to report and for items for you, how to cite, where scratch files go, and what to do after a compaction, all text of the script;
- the list of all rungs, one line each, from the manifest.

Then comes the role's own part. Its sources, role by role:

- **Worker**: the role text, from the script; its rung's points to report, its section and the reasons of its briefing, from the manifest. The worker fetches its briefing itself, as its step 2: a command (`facts-extract.sh`) prints the record entries, ledger rows, sections of the specification, notes and code that the planner listed. This is the one part of the batch record that an agent reads from disk while the run goes on. The brief for rung Q has about 47,500 characters.
- **Skeptic**: the role text; the rung's section and points; the worker's structured result, pasted in as JSON; the command for the "checks" part of the briefing. It then reads the worker's `REPORT.md` and `record.md` on the branch, and the worker's transcript with `jq`. About 47,700 characters.
- **Judge**: the role text; its question, by kind; the rung's section; the contested fixes and the worker's decisions, as JSON. About 28,700 characters.
- **Gather, review, gate, commit**: a short part on the main tree, the role text, and the earlier stages' structured results pasted in as JSON. From 32,000 to 46,000 characters.
- **Disk check**: one paragraph, with no head and no skill. 339 characters.

The sizes come from `node explorations/coordinator/tools/workflow-scenarios.js --dump <folder>`. It writes every brief as an agent would get it, with made-up results in place of real ones. Real runs paste in larger results.

Skills: every agent loads fortress-repo, because CLAUDE.md says so, and the head says it again. No agent loads the coordinator skill. No agent type is used: the script never passes `agentType`, so every agent is the tool's default subagent.

### What each agent hands to the next

There are two channels.

- **To the script: the structured result.** The script decides from it alone. The skeptic's verdict (approved, contested or refused) decides whether a judge runs (script:2692-2704). The judge's decision decides whether a repair runs. The gate's `green` decides whether a gate judge runs. The gather's `headBefore` tells the commit stage where the batch's own commits start. The script also pastes earlier results into later briefs: the worker's into its skeptic's, the gather's and the gate's into the commit stage's.
- **On disk: files, commits and branches.** The worker commits `REPORT.md` and `record.md` on its branch, the skeptic its fixes and `SKEPTIC.md`, a judge its `JUDGE.md` and any reverts. The gather reads these from the branches and lands them on `main`. The gate writes its logs and tables under `tmp/gate-batch-<N>/`, and the commit stage copies them into the tree. Later agents also read earlier agents' transcripts.

The script never sees the files. It sees only what each agent says about them. So a check that a file exists is an agent's job: the skeptic first checks that `REPORT.md` and `record.md` are on the branch, and if not, the script runs the worker again (script:2677-2687).

### What runs at once

- At most two agents at a time, in the order in which they were queued.
- The rungs run as a pipeline. All nine workers are queued at the start, the longest first. A rung's skeptic is queued when its worker returns. So one rung's skeptic can run beside another rung's worker. Each rung's chain goes on its own way.
- The script waits for every rung's chain before the gather. The gather runs alone.
- Then the review and the gate run side by side. A judge or a repair on the review's findings can run while the gate goes on.
- The commit stage runs alone.

### How a run resumes

- **A retry inside the run.** Every agent call goes through one function, `callAgent` (script:2428). An agent that returns nothing runs again, up to three attempts in all. The retry's brief opens with what the earlier attempt may have left, and how to take it over.
- **A stop that decides nothing.** A usage limit stops the whole run. So does a worker, a skeptic or a judge that returns nothing after three attempts. No rung is marked dropped.
- **A resume after a stop or a kill.** The coordinator relaunches with `resumeFromRunId`, with the same script and arguments, byte for byte. The finished agents' results come from the journal. An unfinished agent starts again from its first brief, as attempt 1, with no retry header. So each brief holds its own lines for that case: what an earlier launch of the role may have left on its branch or in the main tree, and how to take it over.
- If the script changed after the launch, the resume uses a copy of the script as launched. A changed brief would run that agent and every later one again (the coordinator skill, `references/delegating.md`, "Interrupts and process stops").
- Two cases need a new launch, not a resume: the disk check's stop, and a rung whose branch still lacks its files after three attempts. A resume would only return the same result from the journal.

### Your picture, point by point

- "Some kind of API built around agentic systems": right. It is a tool with a small API: start an agent, run stages in a pipeline or side by side, log, and resume.
- "Constructed from pre-made prompts and roles": not quite. The tool has no roles. Our roles are functions of our script that return text. The tool's one feature like a role is `agentType`, which we do not use.
- "Agents handing over thematic deliverables in the pipeline": right, through two channels: a structured result to the script, and files and commits on disk for the next agent.
- "Generally constructed per task": the tool's reference expects a script per task. Ours is the exception that you aimed for: a reused script with a block per batch.
- "Comes from Ultra Code": the Workflow tool is a standing tool of Claude Code, used when asked. Ultracode is a mode that makes Claude use it by default.

## Part 2. Where the roles' rules live

### How I counted

- I read each role's text in the script, and put each rule in it into one of three groups.
  - **Restated**: the fortress-repo skill already says it, in other words or by a pointer.
  - **Wiring**: what ties the role to this pipeline: paths, branches, labels, the files the next stage reads, the fields of the result, how to take over an earlier launch. This is not a rule of work in your sense.
  - **Beyond the skill**: a rule of how to do the work that no skill the agent loads holds.
- A rule is one instruction that a reader can follow or break. I counted by reading, not by a program. Another reader would draw some lines elsewhere, by perhaps a fifth either way.
- The coordinator skill's `references/batch.md` also holds about 12 of these rules, as the coordinator's account. Examples: "the skeptic builds nothing to check"; "a judge rules only on a contested fix, a refusal or a stop"; "do not bisect". The batch agents do not load that skill (`references/delegating.md`: "A worker loads no part of this skill by itself"). So for them the script is the only source of those rules. I count them as beyond the skill, and I name the twin.

### The counts, role by role

- **Every agent (the head)**: about 8 beyond the skill, 4 restated. Examples: open each part of the skill in a call of its own; send each `wait_for` alone in its message; run each probe program under a timeout of 120 seconds; never write scratch in the session's scratchpad; before an item goes to you, ask whether two defensible answers remain, and give it its kind (fork, ask, settled fix or form).
- **The batch intro (per batch, in the manifest)**: about 9 beyond, 3 restated. Examples for 42b: answer three questions before any test or check; take each step as its own commit, and report a step that is not small instead of widening it; no two rungs edit one declaration; every skeptic makes the drift check.
- **Rung worker**: about 29 beyond, about 10 restated. Examples: where a precedent repaired the same defect, count the other sites in its file and give the number; list every way the language and the library offer before you choose; grep both test corpora and the source for a competing declaration of each new name; open `REPORT.md` with five lines of provenance; never run `ledger.py add` (the gather numbers new rows, so that two branches cannot collide); run neither compiler measure when every changed path is one that they do not read.
- **Skeptic**: about 30 beyond, about 8 restated, and 5 with a twin in `batch.md`. Examples: read the diff line by line against the decisions, the rule stated neither narrower nor broader than the decision states it; read each case that a test asserts against the specification, not only against walk's answer; search the sibling types, the widths and the other path for the same defect; ask whether the change turned a loud failure into a quiet value; answer your three criteria (no needless slowdown, the smallest change, correct); build nothing to check; a fix is contested in three named cases only.
- **Judge**: about 13 beyond, 2 restated, and 4 with a twin in `batch.md`. Examples: rule on each contested fix alone, and revert it yourself; write instructions that a worker can carry out without working out the ruling again; say which claims of each side were right; list every test line that was respelled, not only the one ruled on.
- **Repair round**: the worker's rules, and 3 more: carry out the ruling in order; where a step is wrong against a primary source, follow the source and say so; leave `REPORT.md` and `record.md` describing the whole rung.
- **Gather**: about 35, nearly all tied to the pipeline. Examples: the order of the rungs (a rung after those that it lands only with, then by the lowest edited line in a shared file); a conflict in the same logic is returned, never guessed; the `historical:` line is written from what was staged, not from the worker's list; one test run per test corpus, never a whole track.
- **Merged-diff review**: about 15. Examples: its eight checks, one of them each respelled test line; corrections only inside `explorations/`; each finding it routes names its owner.
- **Gate**: about 12 beyond the skill's `gate.md`, about 6 restated from it. The two measures, the checker count and the distance, are only here. That is by design: the skills leave the ladder's measures out.
- **Merged-tree repair**: about 10. **Commit stage**: about 12. **Disk check**: 1.
- **In all**: about 180 rules beyond the skill. The brief text of the fixed part also cites past batches as reasons 46 times, such as "climb batch 26's gate, with two waits in one message, went 481 s without a request".

### Which rules are general

About 35 of the 180 hold for any work of their kind, in a batch or not. Most of them are the skeptic's way to review a change (about 18). The others: the three questions; the worker's count of sibling sites; its list of ways before a choice; the check for competing declarations; reading a test's cases against the specification; four of the head's rules (on the use of tools, and on a compaction). The other 145 belong to this pipeline.

The 35 general rules reach an agent only inside a batch. A worker that the coordinator briefs by hand gets none of them. The three-question rule shows this. At 01:24 UTC on 2026-12-16 you said yes to holding it for the skill writer (`HELD.md`, its line of 01:24). It landed in the coordinator skill (`SKILL.md`, lines 85 to 90), which no worker loads. It is not in fortress-repo. Batch agents get it only because batch 42's record and the 42b intro restate it (script:817).

### Test first, as the example

Where a batch agent reads the test-first rule, for rung Q, which fixes a defect:

1. fortress-repo, `SKILL.md`, "Rules for every task";
2. fortress-repo, `references/tests-writing.md`, "The order";
3. the batch intro in the head (per batch);
4. the worker's step 3 (the script, script:1033);
5. the rung's own section, its step 1 and "The checks, and why each" (per rung).

The skeptic also reads its check 2 and its rules for a fix (the script, script:1162 and 1187-1188). In all, the brief text of the script's fixed part names test first, `Expected failure:` or a test seen failing 25 times, in 17 of its paragraphs.

Where the rule's reason is written:

- P-102 holds it: "the suite grows with each change and every later build checks it". No rung of batch 42b is briefed P-102. The manual keeps process positions out of the briefings (`climb-batch-workflow.md:43`).
- The skill's rule holds one clause of it, "so that the gate runs it for every later change", and the words "a pragmatic practice, not a dogmatic religion".
- From batch 42 on, each rung section says what each of its checks catches, and whether anything already catches it. That is per batch, written by the planner.
- None of the script's 17 paragraphs gives the reason. They give the steps: the `Expected failure:` line, the failing run before the first build, and the check by time and call id in the transcript.

What the timeline shows. Each time from 12-16 to 12-19 that you called test first a ritual or a cargo cult, the text at fault was one of these:

- the coordinator's own plan or brief for a one-off fix (12-16, 00:17 to 00:47);
- the batch record's text for rungs K1, S, M1 and M2 (12-16, 01:12 to 01:42);
- the script's worker and skeptic prompts (12-17, 00:05; and the draft of 12-18 and 12-19);
- the coordinator's proposed rewording of P-102 (12-18, 11:51).

The timeline names no text of a skill as the source. I did not check what the skill said on those dates.

So the rule is written again in texts that are made per task, per batch or per role. Each one keeps the steps, and few keep the purpose. Each is one more place where the letter can drift from the purpose. The cost of a change shows it: on 2026-12-19, 22 passages of the script and 9 of the manual changed (`b052d72a28`), after a first draft that you found not readable.

### The ways the role definitions could live

**Way 1. As now: in the script.**

- Gains: every rule is in the agent's first message, so no step of loading can be skipped. The journal holds the exact brief that each agent got. The scenario checker tests the briefs, and can print each one. A run's rules stay fixed for the whole run.
- Costs: the rules are written inside JavaScript strings, mixed with wiring and with stories of past batches. The general rules reach no worker outside a batch. Some rules are written twice: test first in five or six texts; the list of 24 atomic-run programs in both the script and `gate.md`. Six brief passages cite POSITIONS entries that were removed on 2026-10-13 (below).
- Resume: a change to a role's text after the launch makes that agent and every later one run again. So a resume uses the script as launched, and a fixed rule waits for the next batch.
- Prompt cache (the API's copy of a context, which makes a repeated prompt cheaper): across agents, the cache serves the first message only when the whole prompt is the same (`delegating.md:103`). No two briefs are the same, so nothing of a brief is shared. Each agent writes its whole brief into the cache once.
- Who reads and reviews: the coordinator, who changes the script between runs on its own (your words of 10:34 and 10:45 on 2026-12-19; the "hold" of 12-17 that this report gave as yours was the coordinator's reading, `HELD.md`, the line of 00:0x on 12-17). The manual explains the rules, but it has 104,000 characters, history included.

**Way 2. A skill of their own** (for example a "batch roles" skill, one part per role), which each agent loads by name. The script keeps the wiring.

- Gains: one home per rule, in prose, readable on your phone. It is written and checked as the other skills are: by the skill writer, with a cold read, and shown on a page of changes. A rule can carry its purpose in place of stories of past batches. A worker outside a batch can load the skeptic's part.
- Costs: the agent must load the part, and agents skip loads. In climb batch 25, with no part named in the head, 9 of 20 agents read the part on revival changes. In climb batch 24, with the part named, it had 20 reads in 18 agents (`climb-batch-workflow.md:92`). Naming the part helps, but it is still a step. A new skill needs a description that triggers only for these roles. The journal no longer shows the rules that an agent got; its transcript does.
- Resume: the briefs stay the same when the skill changes. So a resume keeps every finished agent, and the agents that run live read the new text. A fix can then take effect in the middle of a run, but one batch can run under two versions of a rule.
- Prompt cache: a loaded part of a skill is a tool result inside the conversation. It is not shared across agents, as now.
- Who reads and reviews: you, as a page; the skill writer and a cold reader. By the coordinator skill (`SKILL.md:137`), a change to any skill but the coordinator's lands without your yes.

**Way 3. Project agent types** (`.claude/agents/<role>.md`), named by `agentType` in each call. The file becomes the agent's system prompt.

- Gains: the rules are always there, with no step of loading. The workflow-authoring skill confirms that a custom type works with a schema: the type's system prompt gets the instruction for the structured result added. The project's own trial found a type's system prompt shared through the cache: the first agent of the type writes it, and later agents of the type read it (run `wf_e2382567-828`: 17,250 tokens read and 3,820 written by each of the next two agents; `process-engineering/README.md:24`).
- Costs: a type written during a session is found only after the session's process restarts (`delegating.md:104`, from the same trial). So each change of a role needs a restart, and a restart kills the agents that are running. The fortress-repo skill says not to commit `.claude/agents/` (`references/committing.md:16`), so that line would change. No method exists for writing or reviewing such files.
- Resume: the workflow-authoring skill does not say whether a changed type file breaks the resume's match. I did not find out. If it does not, a resume could mix two versions, as with a skill.
- Prompt cache: the gain needs two agents of one type to start within five minutes of each other, the cache's life for an agent (fortress-repo, `references/session.md`). Here the agents of one role start when a slot frees, often an hour or more apart. So the gain would be small, and nobody has measured it. The tool's reference says nothing about the cache; the claim rests on the project's trial.
- Who reads and reviews: anyone can read the files; no path for review exists yet. The commit stage flags a change under `.claude/`, as it does now.

**Way 4. A mix.**

- The general rules of work go into fortress-repo, which every agent already loads: the three questions; a short part on reviewing a change, with the skeptic's general checks; and the reviewer's side of test first (a guard test that passes before and after is no defect; an observable goal with no test is one).
- The script's role texts then point to those parts. They keep the wiring and the pipeline's own rules.
- No agent types.
- Gains: one home for each general rule, with its purpose. It reaches every worker, in a batch or not. The pipeline's rules keep the gains of Way 1. Fewer copies can drift.
- Costs: the general rules follow the method of the skills, which lands without your yes. The pipeline's rules stay as hard to read as now.
- Resume and cache: as Way 1 for the pipeline's rules, and as Way 2 for the general ones.

### Findings that need no decision

1. The manual lists 11 checks of the skeptic (`climb-batch-workflow.md:136-148`). The script has 12. Check 12, your three criteria, came in on 2026-12-17 (script:1179). The manual's list needs the twelfth.
2. Six brief passages cite POSITIONS entries that the coordinator's rewrite of 2026-10-13 removed, when it moved their rules into the skills: "Reversible stops do not hold a batch." (script:946), "No re-measuring what the record holds." (script:992), "Nothing is built or run twice on the same code." (script:1183), "The specification stays the standard." (script:1256), "A tests-only repair does not rerun the gate." (script:2233), and "The specification's examples join the gate at zero red." (script:2758). About eight comments do the same, and two comments cite FACTS entries that the same rewrite removed (script:919 and 2380). An agent that looks one up finds nothing. Each citation needs the rule's present home, or no citation. The scenario checker checks the skills' headings but not these titles; it could. These fixes are the coordinator's to make between runs.
3. The three-question rule is in the coordinator skill, but not in fortress-repo. Give it to the skill writer for fortress-repo. Your yes of 01:24 on 12-16 covers holding it for the skill writer, and the coordinator skill (`SKILL.md:137`) lands a change of fortress-repo after its cold read.
4. The coordinator skill's `references/batch.md` defines **repair round** as "One round of fixes after the merged-diff review or the gate". The manual and the script call that a repair on the merged tree. Their repair round is the rung's, after a judge. The definition needs both.
5. The list of 24 atomic-run programs is in the script (script:1658-1660) and in fortress-repo's `gate.md`, "The atomic runs". One home would do, such as a function in `explorations/coordinator/tools/gate-functions.sh`, which both already use. This is an edit of the script, the coordinator's to make between runs.

### Your question, with its options

Where do the batch roles' rules of work live?

1. As now, in the script, with the fixes above.
2. In a skill of their own, which each batch agent loads, with the wiring left in the script.
3. In project agent types, one per role.
4. A mix: the general rules in fortress-repo, the pipeline's rules and the wiring in the script, and no agent types.

Your rule of 10:34 UTC on 2026-12-19, that the workflow prompts do not restate what the fortress-repo skill holds, settles one part under every option: the role texts cut what the skill already holds, test first among it. The question is where the rules that no skill holds go. The point that stood here, whether a hold of 12-17 covers the role rules in their new home, falls away: the hold was the coordinator's reading, not yours. Today a change to any skill but the coordinator's lands without your yes.

Item 163 of the coordinator's work file is still open: "A project agent type per role. Per-role agent types under `.claude/agents/`: register them at a planned restart of the session's process, or drop the idea." (`explorations/coordinator/coordinator-work-2026-11-05.md:71`). Options 1, 2 and 4 each answer it: drop the idea.

### What I recommend, and why

Option 4, the mix.

- It closes the gap where the gap is. The gap is not that the roles live in the script. It is that about 35 general rules of work, most of them on how to review a change, have no home in a skill. And the three questions landed in the coordinator's skill, not in the workers'.
- It reaches where the timeline points. Of the texts that you called a ritual from 12-16 to 12-19, two were the coordinator's own briefs to a one-off worker. A rule in fortress-repo reaches such a worker. A skill for the batch roles, or agent types, would not.
- It cuts the copies. A rule written once, with its reason beside its steps, gives the agent the purpose to judge by. Each copy is one more chance to keep the steps and lose the reason.
- It keeps what the script does well. The pipeline's rules stay in the first message, fixed for the run, tested by the scenario checker, and kept in the journal.
- Agent types cost a restart for each change and a change of the committing rule, and their gain in the cache is small here.

The first step is a change of fortress-repo: the three questions, and a part on reviewing a change. After that, with your yes to the words, the script's passages on test first can point to the skill instead of restating it.

## What I read and ran, and what I did not

- Read whole: the batch script's fixed part, one rung's manifest entry and two rung sections, the manual, the coordinator skill's `references/batch.md` and `references/delegating.md`, fortress-repo's `SKILL.md`, `tests-writing.md`, `session.md`, `committing.md`, `exploring.md` and most of `gate.md`, P-102, the transcript scout's timeline, and the earlier notes on agent types (`process-engineering/batch-redesign.md:298`, `design-batch10-ultra-opus.md`, D7, `process-engineering/README.md:24`, F-195 in `FACTS-history.md`).
- Ran: `node explorations/coordinator/tools/workflow-scenarios.js --dump` into the session's scratchpad, to measure the briefs ("problems: 0"); greps of the script, the skills and the record.
- Not done: I launched and resumed no workflow. I did not search the web for the tool's public documentation. The counts of rules are mine, by reading. I did not find out whether a changed agent-type file breaks a resume's match.
