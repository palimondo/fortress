# Facts for whoever sends workers

For the writer of the coordinator's part on sending workers. These are the things that a strong model needs here and cannot know: tools, models, paths, commands, limits. The purposes are in `purposes.md`.

- What a fact rests on stands in brackets: a file, an entry of the record (`F-…`), a message by its ID, or "looked at on 12-24", which means that it was checked for this file.
- Paths without a leading `/` start at `/home/user/fortress`.
- `T` stands for `explorations/coordinator/tools`.
- **new** marks a fact that the coordinator skill does not hold today. **changed** marks one that differs from what the skill says today.

## 1. Three ways to start a worker

**The Agent tool**

- Fields: `description`, `prompt`, `subagent_type`, `model`, `effort`, `run_in_background`. (looked at on 12-24)
- `subagent_type: "general-purpose"` is a fresh worker. `"fork"` is a clone, with the whole conversation. It takes no model.
- `model` knows only the short names: `haiku`, `sonnet`, `opus`, `fable`. It can't name a version. (`sources.md`, section of 12-02)
- In the background, the call returns at once. A notice comes when the worker is done, with its last message whole. That message lands in the coordinator's context.
- `SendMessage` reaches such a worker by its ID, while it runs and after it has finished. It then goes on from its own transcript.

**The Workflow tool**

- It runs a JavaScript file. Each `agent(prompt, {label, phase, model, effort, schema})` in it is one worker. The script itself can't read files or run commands.
- `model` takes a short name or a full identifier.
- `scriptPath` must be a file that the session may read: the main tree, an added folder or the scratchpad. A script in another worktree is refused. Copy it to the scratchpad, or pass its text as `script`. (**new**; refused on 12-24 at 22:57)
- An agent inside a run can't get a message. (**new**; `fb660cbd-dfa6`)
- The curator sees a run in his app, with its phases and agents. He looks there for what he ordered. Sessions that a program starts show as one background command. He missed the workers and asked why (`f6c724ae-f104`, `aeb8c2ac-2bcc`, 12-24). (**new**)
- Parse check of a script: `T/workflow-scenarios.js` reads it as the tool does, as the body of an async function. `node --check` lets faults pass that the tool then refuses. (F-209)

**A headless session: `claude -p` from the shell**

- `--model` takes a short name or a full identifier, `--effort` takes `low`, `medium`, `high`, `xhigh` or `max`. (`claude --help`)
- Give it `--session-id` with a new UUID. Without that it writes under the coordinator's own session, and its prompts look like messages of the curator. (F-205)
- `--resume ID` goes on with it, from the folder in which it was started.
- `--tools` names the tools that exist for it. `--allowedTools` only spares it the permission question. Three sessions that had only the second started 24 workers of their own, 6.8M tokens. (`sources.md`, 12-24)
- With the repository's settings loaded, a hook raises an alarm on the curator's phone if the session runs on neither Opus nor Fable. `FORTRESS_HEADLESS=1` in its environment turns that off. (`.claude/hooks/model-check.sh`)
- A bare session, for reading and answering only: `--tools '' --strict-mcp-config --disable-slash-commands --setting-sources ''`, a short `--system-prompt`, and an empty folder as the working directory. It then has no tools, no skills, no hooks and no `CLAUDE.md`. It costs about 2,000 tokens before its text, where a worker with tools costs 66,000 to 77,000. (**new**; `.claude/skills/coordinator/scripts/annotate/README.md`)
- It is no subagent, so its cache lives an hour, and the refusal of report files (section 4) does not reach it.

## 2. Models

- On 12-24 the short names lead to: `opus` Opus 5.6, `sonnet` Sonnet 5.6, `haiku` Haiku 5.5, `fable` Fable 5.2. (looked at in the workers' transcripts)
- Fable 5.1 is `claude-fable-5-1`, Fable 5 is `claude-fable-5`. Only a workflow or a headless session can run them, since the Agent tool has no way to name a version.
- The curator's rule on versions (`b9eb4bcd-68a3`, 11-30): Fable means 5.1. 5.2 runs only when he asks for it. The rule ends when a newer Fable is out. On 12-18 he had Fable 5 run (`fc5993e5-faf2`).
- A committed script may hold an identifier, with the model's name in a comment beside it. No other committed text may hold one. (`fortress-repo`, `references/committing.md`)
- Price, as measured on his usage panel: Fable costs three to four times what Opus costs, counted in the limits. It uses up the limit for all models as well as its own. (F-212, `9b67a38f-1e86`) By list price, with Opus as 1, the coordinator counted Fable 2.5 and Sonnet one half; Haiku is far below. (`6de2643b-90b4`, 12-24) Cached reads seem to count little. How much is not known.
- For reading long texts, a trial found: Sonnet at medium effort on 30,000 to 45,000 characters at a time, then Haiku at medium for small questions on what Sonnet had marked. A second reading by the same model found nothing more. (**new**; `e3f80ba2-9373`, 12-24, and `annotate/README.md`)
- `T/model-now.sh` prints the model of the coordinator's session.
- A worker that gets no effort takes the coordinator's session's effort. The curator sets that, and may lower it. The scripts of the batch, the record landing and the orientation set no effort for their Opus agents, but for the batch's small disk check. So a lower session lowers them all.
- `T/tier-mode.sh fable` puts all workflow scripts and headless writers on Fable. `regular` undoes that, `status` tells which one holds. The curator asked for it for a week with spare Fable budget (`f0c7016b-f093`, 11-10). It edits the scripts, so not while a run goes on, or that run can't be resumed. On 12-24 it stands on `regular`.

## 3. What a worker has and does by itself

- It gets the repository's `CLAUDE.md` and the list of skills. If its task touches the repository, it loads `fortress-repo` as its first step. (F-206) That skill opens its own chapters, and tells the worker which decisions are its own and how to commit.
- If the brief says nothing about commits, it commits its own files on its branch and pushes them. (`references/committing.md`)
- It does not load the coordinator skill. A chapter of that skill must be named by its path, such as `.claude/skills/coordinator/references/analysis.md` for a study.
- It finds an entry of the record by its number alone, and prints it with `T/facts-extract.sh`. A test in November found that a worker that got only numbers used `grep` on the files. So name the script if it needs what the entry cites, or its history. (`sources.md`, 11-02)
- The scratchpad folder is one for all: the coordinator and every worker write there. On 12-23 a worker emptied half of it. `fortress-repo` now tells it to make a folder of its own.
- A worker's cache lives five minutes, the main session's an hour. After a longer silence the next step pays for the whole context again. `T/wait.sh LOG` waits for 240 seconds at most, and says whether the job has ended.

## 4. Reports and where they go

- Claude Code refuses it when a subagent uses the Write tool for a `.md` file whose name begins with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case. It did so in every one of 186 cases until 12-08, and still on 12-24 (version 2.1.357). The same file written by a shell command passes: `cat > FILE <<'EOF'`. `fortress-repo`, `references/committing.md`, says so. A worker that doesn't load that skill has to hear it from its brief.
- A probe's report, patch and programs lie in the `probes/` folder that its brief names.
- A report that another report draws on lies in an `evidence/` folder beside that one, and gets no line in the index. Every other note gets one line in `explorations/coordinator/INDEX.md`.
- If a report exists only in a worker's last message, it is lost at the next compaction.

## 5. Where to look before sending somebody

- `T/facts-extract.sh 'index:WORDS'`: the reports on file whose line holds the words. `'P-190'`, `'F-87'`, `'R-307'`: an entry or a row. `'F-87+'`: with all that it cites and all that cites it. `'history:P-190'`: how it came about.
- `.claude/skills/coordinator/scripts/workbench.py`: the whole conversation, the workers and what they cost. `--help` shows all forms. The main ones here:
  - `--grep 'WORDS' --who curator --short`: his messages with the words
  - `ID -C 3`: a message with its neighbours
  - `--workers 2026-08-19 now | grep -i WORD`: earlier workers by their description
  - `--brief ID` and `--report ID`: what a worker was told, and what it gave back
  - `--inside ID --short`: what a worker or a run (`wf_…`) is doing
- Give a worker that looks into past talk or costs this path: `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py`. Some 60 scripts of the tree had each read the transcripts in their own way before it was named. (`sources.md`, 12-24)
- `.claude/skills/*/references/sources.md`: where each rule of a skill came from.
- `research/authorship.md`: who wrote what in the original code.
- Commits say what changed, not what the curator said.

**Workflows that exist.** Each has a README beside it with the call, the arguments, what each chunk writes, and what to do after a run.

- `T/record-clarity/`: rewrites entries of the record, in chunks of about ten. Arguments `kind`, `out`, `stream`, `chunks`.
- `T/ledger-clarity/`: rewrites rows of the gap ledger, in chunks of about twelve. Arguments `out`, `chunks`.
- `T/orientation/`: the chapter on how the revived language differs. No chunks, so one run.
- `T/record-landing/`: brings the record in line after a batch.
- `explorations/coordinator/climb-batch-workflow.js`: the batch, with its manual `climb-batch-workflow.md` (the skill's `references/batch.md`).
- `T/skill-writer.sh new|resume TASKFILE`: the headless Opus writer of the skills.
- `T/record-clarity/writer-stream.sh STREAM TASK`: a headless Opus writer that keeps its context from one chunk to the next, for as long as its cache is warm and its context small. Two runs with the same stream name wait for each other, so each run gets its own.
- Several runs of one long rewriting job side by side: each takes its share of the chunks, no two chunks share a name, and the arguments of each run are written down before the start, since a resume needs them.

## 6. How much the machine carries

- Four processors, about 13 GB of memory for all programs. Workers that build or run programs share it, over all runs, all single workers and a running batch. Four at once fit: 12.2 of 13.7 GB at the peak. (`sources.md`, 12-23; `a5263a64-468a`, `235201fd-a127`) With eight, the same commands took two to four times as long, and the system killed at least 18 programs for lack of memory. (`explorations/coordinator/process-engineering/parallel-lanes-2026-12-22.md`)
- One workflow run has at most eight agents working at a time. A run whose agents build must hold itself to fewer, in its own script. The batch does so through `args.lanes`, four if nothing is given.
- Workers that only read and write text do not count towards the four. **changed:** a trial on 12-24 at 19:15 ran three workflows side by side, 24 agents at once beside a batch, with no more memory used that one could see. These agents only waited. More than 24 was not tried. The skill still names nine as the most. (`ed0157e8-5006`)
- Headless sessions take about 165 MB each. Fourteen at once ran beside a batch on 12-24. (`b89e01e6-b760`, `a5f33960-fcae`)
- Every worker costs something before it begins: about 16,000 tokens in that trial, on Haiku with a short prompt, and 66,000 to 77,000 for a worker with all tools. So a very small task is not worth a worker of its own.
- The week's budget is counted until Friday, 10:00 UTC. What is left then is gone.

## 7. Watching

- `T/run-status.sh RUN_ID`: two lines on a workflow run, how far it is and when each agent last wrote. With `--long`, a line for each agent.
- A run's folder: `~/.claude/projects/-home-user-fortress/SESSION/subagents/workflows/RUN_ID/`. In it, `journal.jsonl` gets a line `started` when an agent begins and a line `result` when it has finished.
- `T/spend.py SINCE_EPOCH FOLDER`: tokens written by each transcript in a folder. For single workers the folder is the session's `subagents/`, for headless sessions the project's folder `~/.claude/projects/-home-user-fortress/`.
- A probe once wrote 7.0M tokens against an estimate of 0.5M.
- The boot note, `explorations/coordinator/BOOT.md`, holds what runs, with its ID and its estimate. After a compaction it is all that the coordinator knows of a run.
- `send_later` wakes the session. Reminders 45 minutes apart keep its cache alive. They are armed in one turn, ten a minute at most. (F-207) `Monitor` can wait for a condition.
- `TaskStop` ends a worker or a run in the middle of its work.

## 8. Stops, and how work goes on

- **changed: An interrupt, his press on stop, no longer ends the workers in the background.** In September it ended all of them. (F-200) Since 12-10 there were ten interrupts while workers ran. In all 25 cases of a worker in the background it went on, single workers and workflow agents alike. One ended: a clone that ran in the foreground (`run_in_background: false`), so that the turn itself was waiting for it. (looked at in the transcripts on 12-24, versions 2.1.341 to 2.1.357; the coordinator saw the same on 12-24, `a1c50789-62ef`) The skills still say that it ends every one. So look first at what still writes.
- The end of the session's process ends every worker. It comes about every 13 hours, and the same session starts again. A compaction or a `/clear` between turns leaves a workflow running. Its agents' transcripts can then lie under another session's folder, and the list of background tasks may not show it.
- A run is alive if a file in its folder has changed in the last minutes, or if `ps` shows a program of its agents. A long build writes nothing for some minutes. To resume a run that is alive starts its unfinished agents twice.
- **A workflow run** goes on with `Workflow({scriptPath, resumeFromRunId, args})`. Agents that had finished return their stored results. The script and the arguments must be the same as at the start: an agent whose prompt has changed by one word works again, and so do all after it. `git show COMMIT:PATH` gives the old script. In a batch, `args.lanes` and `args.holdSkeptics` may differ.
- An agent that was cut off keeps its conversation at a resume. It tends to repeat its last call, so it has to look first what that call did.
- A batch that was stopped at its merge or later has its work lying in the main tree. The resumed agent finds it there. Nobody else touches that tree.
- **A single worker** that ended with the process goes on when it gets a message by `SendMessage`. Whether one that an interrupt ended does so has been denied since September and not been tried again.
- **A headless session** goes on with `claude -p --resume ID`. Within an hour its cache still holds what it read.
- Another session can't resume a run. (F-201)
- `agent()` can return nothing although the agent did its work and committed it. Look at its branch before it runs again. (F-208)
- A Fable worker that prints a transcript can be ended by a safety filter. So a new Fable worker is pointed to the files that its predecessor left, not to its transcript.

## 9. Small facts of the Workflow tool's cache

- Two agents share the cached prompt only if their whole prompts are the same.
- The system prompt of an agent type of the project (`.claude/agents/NAME.md`) is cached once for all agents of the type. A new type is found only after the process has started again, a new skill at once. (F-195)

## 10. Decisions of the project that a brief on design meets

They stand in the record. `T/facts-extract.sh 'P-190' 'P-193' 'P-198' 'P-210'` prints them.

- P-190: no function of the library gets a speed that other code can't get by the same general rule.
- P-193: a program can never see how a value is stored, and no step closes a later way to speed.
- P-210: the team's work is kept. A piece of it is studied before it is replaced or removed.
- Three things settle most design questions before anybody is asked: the team's later word, the library as the team wrote it, and what similar languages do. (`SKILL.md`, "The curator's role and decisions")

## 11. What other texts look for in this part

These places point to `references/delegating.md` of the coordinator skill, most of them by the title of a section. If a title goes, the pointer has to be changed with it, which is not the writer's work.

- `SKILL.md`: what "archaeology" means. It is the curator's word: a search of git and of the past conversation for how something came about, which brings back evidence with its places, and no judgement.
- `SKILL.md`, twice, under "Which tier runs what": how a disputed memory is checked at its source, and who fetches a message of his that is no longer in the context.
- `references/skill-rewrite.md`, under the same title: `FORTRESS_HEADLESS=1` and `--session-id`.
- `references/batch.md`: what a run's journal is.
- The batch's manual, under "What a brief holds" and "Watching a run": no whole test suite in a brief, and check-ins 45 minutes apart.
- `T/ledger-pass/README.md`, under "A long writing pass" and "Interrupts and process stops": several runs at once, and a resume from the script as it was launched.
