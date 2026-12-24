# Sending workers

`SKILL.md` says what goes to a clone and what to a fresh worker. This part is for what comes next: whom you send, what you tell them, and what you do while they work. The principles come first, by the moment that calls for them. The facts of models, tools, limits and stops come after them.

**archaeology**
: Search of the past conversation and of git for how something came about. It brings back what stands there, with its place, and no judgement.

**scout**
: Worker that does archaeology.

**tier**
: Size of a model. From small to large: Haiku, Sonnet, Opus, Fable.

## Before you send somebody

**Look first who has the answer already.** The curator's first question about a launch is what exists already. Ask it yourself before you send anybody. A report on file may hold the answer, or you read it this morning. A worker that has read the material still has it after it finished: send it the new question, and it answers without a new search. A workflow that has done such a job well holds what was learned when the job went badly, and a way that you make up now does not. What the record has measured is given as known, because a worker that is told to distrust it measures everything again. New work has a reason that you can name, such as code that has changed since.

**Cut the job where the judgement changes.** To find what was said, measured or built takes little judgement. To make a report, a page or a program from it takes much more. To weigh what it means for the design takes the most, and then on material that lies ready. So a large job is often three pieces, and each goes to the smallest model that does it well. A strong model that gathers is paid for a search that a small one does as well. A small one that writes or programs leaves something that must be done again. If you doubt that the smaller one can do a piece, let it try a sample, and look at the result.

**Let the pieces run side by side.** The curator wants the work done sooner, and wants the week's tokens spent on good work, since what is left at the end of the week is lost. So ask of each step what it needs from the one before. If it needs nothing, it starts now. The machine's memory sets the limit, and that concerns the work that builds or runs programs. Workers that read and write run beside it, as many as the job has pieces that are worth a worker's start.

**Whoever made a thing does not judge it.** The maker sees what was meant. A fresh worker sees what is there. That holds for a patch, for a design, and for the question how well you did. Two designs are compared by a third worker, once both have been taken equally far. A worker that is asked for faults always finds some, so ask it which of them would change a decision.

It matters most for the plan of a run of several million tokens. The plan can be sound and serve something that the curator never asked for, and you, who wrote it, are the last to see that. So the first question is whether it is the right job, and a reader who was not in the talk answers it, from the curator's own words and not from your account of them. By a standing order of the curator's, Fable does this review before every large, expensive run.

**Take past words from the conversation, not from an account of it.** Each retelling loses something: a scout picks, a summary shortens, an entry rewords. So a scout reads the messages themselves, also where the record quotes them, and brings back their IDs, so that others can look. It begins with what earlier scouts found, and searches on from there. If the curator remembers a thing differently from a report, tell the scout neither version, or it will find the one that you told it. A clone knows both, so it cannot do this search. Git shows what changed, not what was meant.

## What a brief holds

**The brief keeps the curator's job: its kind, its size and its reason.** Everything in a brief becomes work, because the worker does what the text says. A demand for proof, for completeness or for a test feels careful to you, and it turns a question into a study. The curator once asked for a "fair terse, token efficient test" of a model, and had one prompt in mind. The brief quoted these words, and then asked how many samples it takes to tell a difference from noise. What came back was a design with 240 runs. So read your brief once as the worker: what will I do because of this sentence, and does the curator want that done? Words in passing count too. A brief named a second reader for a page, and the whole page came back rewritten for that reader.

What you leave out most easily is the reason. Then an example that the curator gave becomes the task, and a remark becomes a rule. So say first what the work is for. The worker can then decide what you did not foresee. The curator dictates, so pass on what was meant, with the slips repaired, and mark what you had to guess. You need the reason as well: if the curator's wording asks for something that does not serve it, say so before you send anybody. If the work comes back too large or beside the point, look for the fault in your brief first.

**Tell the worker what it cannot know, and leave the rest to it.** It knows its work as well as you do, and `fortress-repo` tells it how to search the record, test, wait, commit and report. It cannot know the problem, why it matters, and what the curator said that is written nowhere yet. That is often five lines. If you notice that you describe how you would do it yourself, stop: you are doing the thinking that sending somebody should save. A long brief also does harm. As far as the curator has seen, the worker takes it for all that it needs and stops using the skills. Then nothing catches your mistake. A brief once told a worker to compile the whole library twice, to find a fault that reading the code would show. Sometimes the result depends on one step or one text, and the worker has no way to see that. Then this is a thing that it cannot know: say it, with the reason.

For what is written, give the place. An entry goes in by its number, a report or a script by its path. The worker prints it in its present form, and your brief holds no second version of it. Your part is to read far enough to name the right ones. If an entry is wrong, have it corrected before the launch: a brief that corrects it leaves the error for the next worker. What every worker must do in exactly the same way goes into a script, and the brief names the script, because workers change what they copy.

**Give the question and the ground, and keep your answer out.** A worker that knows what is expected finds it. The curator wants to see the way that nobody here has thought of. So whatever would tell it the answer stays out, in a design, a review and a test alike: your guess, the curator's, a list of options, the fault that you suspect, the entry that settles what a test asks. Two ways to build the diagonal matrix once stood in every brief, and for days no worker looked for a third. The curator had to find it. The ground must be in: what the project is, how large it is, what has been measured and decided. Three designers who were kept from that as well brought back designs that the curator called "extremely naive". For a piece of Fortress, the ground begins with what the team meant by it, because the revival finishes the team's design before it thinks of its own.

**Let the worker finish its own work.** It writes its report into a file, commits and pushes, and its last message is the short version for you and the curator. Work that waits for you to file it takes your attention, and is lost if the machine dies first. Your check is a look at the commit. Several reports of one study become one, with one line in the index.

## While it works, and after

**An estimate tells you when to look, not when to stop.** Write it into the boot note at the launch. If a long run passes it, look at what the run is doing. Often the worker lacks one thing that a message can give it. If it does its job, it goes on. Do not cap it, pause it or give it a weaker model to stay under a number: the curator wants good work done more than tokens saved. Small workers need no watching: a procedure around each launch costs more than it finds.

**Stopped work goes on from where it stood.** What the workers did is paid for, and most of it is kept, even if the run seems to be gone. So look first at what really stopped. It is often less than you think, and a run that is still alive does its work twice if you start it again. Then resume. The curator says "relaunch" and means this. What cannot be resumed starts anew, and its brief says what lies there already.

## The facts

Scripts and folders named without a path lie in `explorations/coordinator/tools/`. `workbench.py` is `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py`. Give a worker this whole path if it looks into past talk or costs.

### Which tier runs what

- **Haiku:** small questions on short prepared text, such as marking or sorting.
- **Sonnet:** archaeology. This includes the recheck of a disputed memory, and a message of the curator's that is no longer in your context. Also the reading of long texts, at medium effort and 30,000 to 45,000 characters at a time. It writes no programs.
- **Opus:** probes, programs, designs, reviews, reports and every text that stays.
- **Fable:** the hardest judgement, such as a design question that touches the specification, the library and the implementation. Its material lies ready, with the places of the sources, so that it does not search. It thinks well and writes badly, so Opus writes the text that stays and takes Fable's corrections. It tends to keep things as they were, so weigh its advice as you weigh anybody's.
- You have a yes in advance for sparing use of Fable on such design questions, for its reviews of batch plans, and for its reviews of large, expensive runs. Ask before any other use.
- Fable means version 5.1 until a version newer than 5.2 is out. Version 5.2 runs only when the curator asks for it. On 24 December the short name `fable` leads to 5.2, and the Agent tool knows only short names. So Fable 5.1 runs in a workflow or a headless session, by its full identifier, which `climb-batch-workflow.js` in `explorations/coordinator/` holds as `FABLE_MODEL`.
- Price against the week's limit: Fable takes three to four times what Opus takes, and uses up the limit of all models as well as its own. By list price, Sonnet takes about half of Opus, and Haiku far less.
- Choose the effort for the job as you choose the model: high or `xhigh` where the piece needs thinking. A worker that gets none runs at your session's effort, which the curator may have lowered.
- `tier-mode.sh fable` puts the workflow scripts and the headless writers on Fable, `regular` puts them back, and `status` shows which holds. Do not switch while a run goes on.

### Ways to start a worker

**The Agent tool,** with `subagent_type: "general-purpose"`, in the background:

- Its last message lands whole in your context.
- `SendMessage` with its ID reaches it while it runs, and wakes it after it has finished.

**The Workflow tool,** a script in which each `agent(prompt, {label, phase, model, effort, schema})` is one worker:

- The curator follows a run in the app, by its phases and agents, and looks there for what was ordered. Headless sessions show there only as one background command.
- At most eight agents of a run work at a time. Several runs side by side give more.
- No message reaches an agent inside a run.
- The script lies in the main tree, an added folder or the scratchpad. The tool refuses one in another worktree.
- `node --check` passes some faults that the tool refuses. `workflow-scenarios.js` parses the batch's script as the tool does: as the body of an async function.

**A headless session,** `claude -p`, with `--model` and `--effort`:

- Always give it `--session-id` with a new UUID. Without it, the session writes under yours, and its prompts look like the curator's messages.
- Set `FORTRESS_HEADLESS=1` in its environment. Without it, the model check raises an alarm on the curator's phone if the session runs on neither Opus nor Fable.
- `--tools` names the tools that it has. `--allowedTools` only spares it the permission question: three sessions that had only this one started 24 workers of their own.
- For reading and answering alone, start it bare: `--tools '' --strict-mcp-config --disable-slash-commands --setting-sources ''`, a short `--system-prompt`, and an empty folder as its working directory. It then costs about 2,000 tokens before its text. A worker with all tools costs about 70,000 before its first step.

### What a worker has

- It loads `fortress-repo` by itself if its task touches the repository. It does not load this skill. If it does a part of your work, name the chapter by its path, such as `.claude/skills/coordinator/references/analysis.md` for a study.
- If its brief is silent, it commits its own files on its branch and pushes them. It runs its own tests and leaves the whole suites to the gate, so no brief orders a whole suite.
- A probe puts its report, patch and programs into the `probes/` folder that its brief names. A report that only feeds another report goes into an `evidence/` folder beside it, with no line in the index.
- The Write tool refuses a worker a `.md` file whose name begins with REPORT, SUMMARY, FINDINGS or ANALYSIS. `fortress-repo` tells it the way around. A worker without that skill needs another file name.
- All workers share your scratchpad, so each needs a folder of its own there.

### What exists already

- `workbench.py --workers DATE now | grep -i WORD`: earlier workers. `--brief ID` and `--report ID` show what one was told, and what it gave back. `--help` shows the rest.
- `.claude/skills/*/references/sources.md`: where each rule of a skill came from. `research/authorship.md`: who wrote what in the team's code, and how a person is to be described.
- The decisions that a brief on design meets most often: P-190, P-193, P-198 and P-210.
- Workflows, each with a README that gives the call and what to do afterwards: `record-clarity/` rewrites entries of the record, `ledger-clarity/` and `ledger-pass/` rows of the gap ledger, `orientation/` the chapter on how the revived language differs, `record-landing/` brings the record in line after a batch. The batch has `references/batch.md`.
- Writers: `skill-writer.sh new|resume TASKFILE` for the skills, and `record-clarity/writer-stream.sh STREAM TASK`, an Opus writer that keeps its context from one chunk to the next.
- A long rewriting job is cut into chunks, and several runs share them. No two chunks have one name, and no two runs one stream. Write down each run's arguments before the start, since a resume needs them.

### How much the machine takes

- Four workers that build or run programs at a time, counted over all runs, single workers and a batch. With eight, each took two to four times as long, and the system killed programs for lack of memory. A run of building agents keeps to this in its own script. The batch does it through `args.lanes`.
- Workers that only read and write do not count. 24 workflow agents and, another time, 14 headless sessions ran beside a batch. More was not tried.
- The week's limit starts anew on Friday at 10:00 UTC.

### Watching a run

- `run-status.sh RUN_ID`: how far a workflow run is, and when each agent last wrote. `--long` gives a line for each agent. `workbench.py --inside ID --short` shows what a worker or a run is doing.
- `spend.py SINCE_EPOCH FOLDER`: the tokens written by each transcript in a folder: the session's `subagents/` for single workers, `~/.claude/projects/-home-user-fortress/` for headless sessions.
- A run's journal is `journal.jsonl` in `~/.claude/projects/-home-user-fortress/SESSION/subagents/workflows/RUN_ID/`. An agent gets a line `started` when it begins, and a line `result` when it has finished.

### Interrupts and process stops

- **An interrupt** ends the turn, and a worker in the foreground with it. Workers in the background went on in all 25 cases since 10 December.
- **A process stop** ends every worker. A compaction or a `/clear` leaves a workflow run going, but its transcripts can then lie under another session's folder, and the list of background tasks may not show it.
- A run is alive if a file in its folder has changed in the last minutes, or if `ps` shows a program of its agents. During a long build an agent writes nothing for some minutes.
- **A workflow run** resumes with `Workflow({scriptPath, resumeFromRunId, args})`, only in the session that started it. Finished agents return their stored results if the script and the arguments are as they were at the launch. An agent whose prompt has changed by one word works again, and so do all after it. `git show COMMIT:PATH` gives the old script. A batch may change `args.lanes` and `args.holdSkeptics`.
- An agent that was cut off tends to repeat its last call, so it looks first at what that call did.
- `agent()` can return nothing although the agent committed its work. Look at its branch before it runs again.
- A batch that stopped at its merge or later has its work in the main tree. The resumed agent finds it there, and nobody else touches that tree.
- **A single worker** goes on when `SendMessage` reaches it. **A headless session** goes on with `claude -p --resume ID`, from the folder where it began.
- A safety filter can end a Fable worker that prints a transcript. Point the next one to the files that it left.
