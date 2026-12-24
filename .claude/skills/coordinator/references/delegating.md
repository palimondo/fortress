# Delegating: briefing, launching, watching and resuming workers

**Workflow run**
: Run of a script by the Workflow tool, which launches one agent for each `agent()` call.

**journal**
: Workflow run's log, `journal.jsonl` in `~/.claude/projects/<project>/<session>/subagents/workflows/<run>/`: one `launched` line, then a `started` line for each agent call and a `result` line with its structured result.

**headless session**
: `claude -p` session started from your shell.

**archaeology**
: Search of git and the transcripts for how something came about. It returns cited evidence, not a judgement.

**writer stream**
: Headless Opus session that writes a long writing pass in chunks, one slice of its entries or sections at a time, started and resumed by `explorations/coordinator/tools/record-clarity/writer-stream.sh`.

## Which tier runs what

- Name an Opus or Sonnet worker's tier by its alias: `model: 'opus'` or `'sonnet'`.
- Run every Fable worker on Fable 5.1 until a Fable newer than 5.2 is released. Run one on Fable 5 only where the curator names Fable 5. The curator did so on 2026-12-18. Run a worker on Fable 5.2 only when the curator asks for Fable 5.2 by name. When a Fable newer than 5.2 is released, this rule lapses. Then put the alias `'fable'` back in the scripts.
- The alias `'fable'` selects Fable 5.2. Select Fable 5.1 by its model identifier, `claude-fable-5-1`, and Fable 5 by `claude-fable-5`, in a script and in a headless session. Write the full name in a comment beside the identifier. The batch, landing and orientation scripts and `tier-mode.sh` hold the identifier and this comment. The Agent tool's `model` option takes only the aliases. Run a Fable 5.1 or Fable 5 worker as a Workflow agent or as a headless session.
- `explorations/coordinator/tools/tier-mode.sh fable` puts every agent of the workflow scripts and the headless writers on Fable. `regular` puts them back on this section's tiers, and `status` prints the setting. Switch only at the curator's word, and only while no workflow runs. Under the `fable` setting every worker runs on Fable, and this section's rules on which tier runs what do not apply.
- Choose the tier by the task:
  - Sonnet: make a small judgement on a small context, such as whether one hunk of a diff is right, or what one reference or one ledger row means; do archaeology; fetch exact words, except in a small fetch (below).
  - Opus: turn evidence into a report; condense a long report into a summary, or into the exact quotes that you need.
- For a small fetch of past words, such as one exchange, send a clone of you (`SKILL.md`, "The standing goal"). It knows which words you mean.
- To recheck a point at its source, have a fresh Sonnet scout fetch the exact words from the transcript or the commits. Do the same if your own summary is in doubt: a clone would share your reading. Have an Opus worker set those words against the curator's memory and against the report, entry or summary that it differs from. Leave that report, entry or summary out of the scout's brief. Until the recheck ends, state neither side as right, and take no step that rests on the point.
- Whenever a scout or a clone fetches the curator's words, have it take them from the transcripts only, also where the record quotes them. Have it take from the commits only what a commit changed. Have either one use `workbench.py` ("What a brief holds", below), and give the ID of each message that it found.
- Except in a recheck, name in a scout's brief the earlier work on its subject, so that it starts from the messages found then. `facts-extract.sh 'index:WORDS'` finds the record's reports. `workbench.py --workers 2026-08-19 now | grep -i WORD` finds an earlier scout by its description, and `workbench.py --report ID` prints its answer.
- Run every Opus worker at `xhigh` effort. The curator sets this session's effort and can lower it, and a worker that sets no effort inherits it. The batch, landing and orientation scripts set none for their Opus agents, except the batch script's disk check, at `low`. Set a worker's effort with the Agent tool's `effort` option, `agent()`'s `opts.effort`, or `--effort xhigh` for a headless session.
- Before you launch one of these scripts, check this session's effort, for a batch in the batch record's step "The agents' effort". Check it again when this session's model changes. If it reads lower than `xhigh`, tell the curator.
- Run every writer on Opus: of skill text, of record entries, and of each longer report or page for the curator, also when this session runs on Fable. Fable writes no text that goes as written into the record, since its compressed register degrades the reasoning. A Fable worker may give corrections to a text that Opus writes, and Opus words them into the text. A Fable review may edit a batch record in place.
- The rules on Fable's text hold for a worker on Fable 5 or Fable 5.1. They hold also for a Fable 5.2 worker that the curator asks for. `explorations/coordinator/tools/model-now.sh` prints this session's model.
- For a cross-area question, Opus workers first gather cited evidence or a list of ways. Then, if neither the record nor the three principles (`SKILL.md`) settle it, run a Fable judgement, sparingly. If the fork is still the curator's to decide, put it to the curator as an ask.
- Before a large, expensive run starts, one of several million tokens, have a Fable worker review its plan. Quote in the brief the curator's words that asked for the work. The first question is whether the run is the right job, before how well it is planned. For a batch, the Fable review of its batch record does this.
- Four kinds of Fable work have a go in advance:
  - reviewing the plan of a large, expensive run, or a batch record;
  - the Fable judgement on a cross-area question;
  - a judge's second ruling in a batch;
  - the comparison of a rewritten skill part with the version that the curator approved.

  Ask first for any other Fable worker, such as one on your own conduct, one whose answer would reverse the curator's decision, or a Fable and an Opus worker run apart on one question.
- If you start a headless session on a tier other than Opus or Fable, set `FORTRESS_HEADLESS=1` in its environment. Otherwise the model check's alarm stops its work (`SKILL.md`, "The boot").
- Start every headless session with `--session-id` and a new UUID. Without it, its prompts read as the curator's messages in your own transcript.
- To keep a headless session from starting workers of its own, name the tools that it needs in `--tools`, without Agent and Workflow. `--allowedTools` does not do this: it only lets the tools that it names run without a permission prompt.
- A Fable token also uses the all-models limits, at three to four times an Opus token's share of the session limit.

## What a brief holds

A brief holds what only you know: the problem, the question, what the answer is for, and where the sources are. Give the readings that the task needs and no more, and an order or steps only where they matter. A worker on the repository has `fortress-repo` loaded, and that skill loads the parts that the work needs. So leave the choice of those parts to the worker. Each extra reading costs your context, and the worker chooses well without it.

- The problem, never the expected answer. For a design, or a repair of a part that the team built, give none of our notes or options. Ask in this order: what the team built and meant, from the code, the specification and the history; how to finish it; every way that the language and the library offer; the ways of other compilers.
- If the evidence and the three principles do not decide between two designs, have each built as working code to the same point. Then have a third worker try both on the same cases.
- If a rule blocks an option, ask how the library gets around it.
- If a probe may change the compiled path to treat a named library class or function unlike a program's own, ask its report to say:
  - which build did so;
  - that P-190 rules out such a build as a design;
  - which general change would give every program the same effect, or that none is known.
- If a review or a probe may offer an option that P-193 rules out, ask its report to name it as against P-193. Such an option does one of these:
  - makes a value's representation observable to a program;
  - gives programs a store's identity;
  - puts knowledge of representations outside the representation table.
- A comparison is a brief whose question, from the curator, is about the models, not about the work. It takes one of two forms:
  - One model gets another model's task or work, after the curator complained about that model.
  - Several models do one task, so that their results compare.

  Give a comparison brief nothing of what a model lacked or was criticised for. This holds over the bullet above: P-190 stays out. Check the reports against the withheld rules yourself. A review whose question is about the work is no comparison. Its brief keeps the known defects and the record's rules.
- When the curator asks for a piece of work, keep its kind and its size in the brief. Keep in it the context that the curator asked you to give, over the bullets above on notes and comparisons. If that context would bias a comparison, tell the curator before the launch. Before the launch, remove each demand of the brief that changes the kind or the size of the work. A sample size and a rule against reading the repository are such demands. If the work grew anyway, give the brief as the cause, not the worker.
- For a review, an ask to sort its findings by what each needs. The reviewer names each finding that would change a decision of the curator's, or that raises a consequential question that stays open. It gives options for those findings only.
- A pointer to the research on file, found through INDEX. Do not restate it.
- For work on past messages, runs or costs, the path `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py`, with the instruction to run its `--help` first. Without it, a worker writes a script of its own.
- The record's measurements, as findings to cite, not claims to check again, even for a worker kept clean of our options. Name the one new thing to measure. Ask for a new measurement only if the tree has changed under a finding, and say what changed.
- The entries that it needs, by number. If the task needs an entry's linked entries or its history, name `facts-extract.sh`, which prints them. Quote whole, with its limit and its example, only a rule of the curator's that no entry holds yet.
- The people of the project by name and role, as the record and the authorship map `research/authorship.md` name them, never in your own words, since a worker copies your description into its text; where the task needs who wrote what, a pointer to the map.
- Before you quote the curator's words from a message, clean them. Fix the obvious typos of the phone's swipe keyboard and of dictation, and keep the meaning. Put `[?]` after each word whose reading is a guess.
- For an update of a document: a length cap against the version before. The update adds what landed.
- No second reader named in the brief, since that reframes the document.
- No request to measure or cap its own token spend. The spend is yours to watch.
- Do not tell the worker to commit nothing. Do not tell it to commit only its report either: the line that the report needs in INDEX is in another file. The worker commits and pushes its own report and work, as `fortress-repo`'s `references/committing.md` says. If the workflow that runs the worker, or this skill, sets who commits and pushes, follow that setting. Committing and pushing are the most menial part of the work that you delegate. When you do them yourself, you waste your context and only add steps that can fail.
- A probe, an analysis or a review writes its report to a file and commits it with its work. Its brief names the file and asks for a short version in the final message. A probe's file always goes in its `probes/` folder. If another report will draw on an analysis or a review, name a file in the `evidence/` folder beside that report. Tell the worker to add no INDEX line for it.
- Tell a worker without `fortress-repo` to write its report file with Bash, in a heredoc with a quoted delimiter. Claude Code refuses a subagent's Write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS.
- If a worker's final message says that its report file is not written, save the report from that message to the file. Then commit it.
- A worker that only returns text, such as a Sonnet scout that fetches exact words, writes no file. It gives its answer in its final message.
- If every agent must do a step in the same way, make it a script. Name its path in the brief: agents change a text that they copy.

`fortress-repo` tells a worker on the repository which choices are its own. A worker loads no part of this skill by itself. If it does part of your work, such as an analysis, name the parts of this skill that the work needs.

## Watching a run

- If you launch a long or large run outside a batch, such as a probe that builds and measures for an hour, write its estimate of tokens written in the boot note. A probe can write ten times its estimate.
- Watch its spend: `spend.py <since-epoch> <path>`, where the path is the session's `subagents/` folder for agents, or the project's folder for headless sessions. The estimate is there to show a run that went wrong, not to save tokens. What is unused of the weekly limit is lost at its reset. If the run passes the estimate, find out why. If it went wrong, give the worker an instruction or end it. If it does its job, let it go on. Watch no other run this way.
- If you set a token limit at which a run's script stops it, tell the curator the limit, and that you chose it. Set it far above the estimate, since a sound run can also pass its estimate. Cut no work, and take no weaker model, to stay under it.
- When an overnight or long run starts, arm its check-ins: `send_later` reminders 45 minutes apart, in one turn (`cloud-container`, its stops part).
- Keep each wait of yours under an hour. The `Monitor` tool can watch a run.
- Send a follow-up question to the worker that already read the material, also when it has finished. That worker goes on from its transcript and does not search again. Use `SendMessage` for an Agent-tool worker. Resume a headless session within the hour, before its prompt cache expires. Run `claude -p --resume <id>` from the directory where it started, with the UUID of its `--session-id` as `<id>`. If a worker waits on the curator between tasks, run it as a headless session.

## Interrupts and process stops

An interrupt or a process stop kills every running Workflow agent and Agent-tool worker (`fortress-repo`, its session part). A compaction between turns leaves a Workflow run alive.

- After an accidental interrupt, tell the curator, and resume the run.
- Resume a Workflow run, never relaunch it: `resumeFromRunId`, with the script as at launch, byte for byte, and the same arguments. Of a batch's arguments, only `args.lanes` and `args.holdSkeptics` may differ. If the script has changed since, write the launch's copy to a scratch file: `git show <launch commit>:<path>`.
- One changed word in an early message makes every later agent work again.
- If the stop killed a batch in its gather or later, leave the main tree as it is. The resumed agent takes up its own work there.
- A new session cannot resume another session's run.
- If the harness's notice does not list a Workflow run that the boot note names as running, look at the run's folder. That folder, `subagents/workflows/<run>/`, can be under more than one `<session>` folder of `~/.claude/projects/<project>/`. If a file there changed in the last few minutes, the run runs. Then do not stop its task with TaskStop, which kills its agents mid-work. Do not resume it, which starts its unfinished agents a second time. Resume it only when no file there has changed for some minutes and `ps` lists no process of its agents.
- An Agent-tool worker that a process stop killed goes on from its transcript on a `SendMessage`. One that an interrupt killed cannot. Relaunch it only at the curator's explicit ask, and tell the new worker its predecessor's leftovers.
- Give a Fable successor the leftovers in the tree, never the transcript: the safety filter can end a Fable worker that prints one.

## The Workflow tool

- The tool can start eight agents of a run at once. If they build or run programs, that is more than this machine's memory carries. Have the script of such a run set its number of lanes. A lane runs one agent at a time, and the other agents wait for a free lane. The batch script takes one number for the whole run, `args.lanes`, else 4.
- The agents of all the runs and the Agent-tool workers share the memory. Count together those that build or run programs, and keep the sum at four or fewer. An agent that only reads and writes text does not count.
- Across agents, the cache serves the first message only when the whole prompt is identical. A project agent type's system prompt is cached for every agent of the type, so put text that every agent needs there.
- A project agent type written during the session is found only after a process stop. A project skill appears at once.
- `agent()` can return null for an agent that the harness marks failed after it delivered its result. Read its branch before you run it again.
- At a resume, a killed agent goes on in its own conversation, and tends to send the interrupted call again. Have the script's instructions tell it to check first what that call did, and to read its files again.
- Check a script by parsing it as an async function body, not with `node --check`: `explorations/coordinator/tools/workflow-scenarios.js`.

## A long writing pass

A long writing pass, such as a run of the record or ledger clarity workflow, rewrites many entries or rows in chunks. To make it fast, run several Workflow runs side by side. Start at most nine writing agents in all: more has not been tried on this machine. A clarity script sets no lanes, so its run can start one agent for each of its chunks. The orientation workflow takes no chunks, so it runs as one run.

- Split the items into chunks of about ten, or of the size that the workflow's README gives.
- Share the chunks evenly among the runs. Pass each run its share in its `chunks` argument.
- Give the chunks names that differ across all the runs. Each chunk writes only into its own folder, the run's `out` plus the chunk's name.
- If the workflow writes with writer streams, give each run its own `stream` name. Runs that share a stream take turns.
- Before the launch, write each run's exact arguments into a `runs.json` file in the pass's folder, and name that file in the boot note. After the launch, add each run's ID to it.
- The script resumes a stream while its context is small and its prompt cache is warm. Its header gives the limits. Otherwise it starts a fresh session.
- So the round that fixes a chunk after its checks resumes the session that wrote it, with its evidence still in the cache. A fresh writer would read everything again.
- End each round with one judge. For each item that a chunk's checks raise, it rules apply or hold, and lists the held items for you. Decide each as any decision: only one that is the curator's goes in the review queue. No chunk goes through a second fix round.
- Only you write the record files, so the runs do not conflict.
- As each run ends, apply its judged chunks to the record, check the record, commit and push, by "After a chunk" in the workflow's README. Then take the next run that has ended.
- If a chunk splits or merges an entry that another chunk also changes, apply that chunk first.
- If an interrupt or a process stop kills the runs, resume each one from its ID in `runs.json`, as "Interrupts and process stops" says.

## A second session

A second coordinating session contributes reviews and their commits, on a branch of its own from `main`. It runs no batch and does not change PLAN's order.
