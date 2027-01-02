# Sending workers

You load this part at every boot, so that work goes to somebody else at the moment when you are about to do it yourself. `SKILL.md` says what goes to a clone and what to a fresh worker.

**archaeology**
: Search of the past conversation and of git for how something came about. Somebody else does it, so that the search and its wrong turns stay out of your context. It brings back what stands there, with its place, and no judgement.

**scout**
: Worker that does archaeology.

**tier**
: Size of a model. From small to large: Haiku, Sonnet, Opus, Fable.

## Before you send somebody

**Look first who has the answer already.** A report on file may hold it, or you read it this morning. A worker that has read the material still has it after it finished: send it the new question, and it answers without a new search.

**Cut the job where the judgement changes and a finished piece can be handed on.** To find what was said, measured or built takes little judgement. To make a report, a page or a program from it takes much more. To weigh what it means for the design takes the most, and whoever weighs should find the material ready. So a large job is often three pieces, and each goes to the smallest model that does it well. A strong model that gathers is paid for a search that a small one does as well. A small one that writes or programs leaves something that must be done again. If you doubt that the smaller one can do a piece, let it try a sample, and look at the result. A loop of several steps, such as a skill change's cold read, fixes and page, goes to one worker whole.

**Let the pieces run side by side.** The curator wants the work done sooner, and his week's tokens spent on valuable work. So ask of each step what it needs from the one before. If it needs nothing, it starts now. The machine's memory limits the work that builds or runs programs. Work that reads and writes runs beside it, as wide as it has pieces.

**A judge is somebody who did not make the thing.** The maker sees what was meant. A fresh worker sees what is there. You are a maker too, of plans and of your own conduct, so the question how well you did goes to somebody else. If the evidence and the three principles do not decide between two designs, have each built as working code to the same point, and have a third worker try both on the same cases. Ask whoever looks for faults which of them would change a decision.

**Before a large run, ask first whether it is the right job.** Its plan can be sound and serve something that the curator never asked for. You wrote it, so you are the last to see that. A reader who was not in the talk can see it, from his own words, which lie ready for it, and not from your account of them. By his standing order this reader is Fable, for the plan of each batch and of each run of several million tokens.

**Take past words from the conversation, not from an account of it.** Each retelling loses something: a scout picks, a summary shortens, an entry rewords. So a scout reads the messages themselves, also where the record quotes them, and brings back their IDs, so that others can look. What it did not find, it reports with the places that it searched, because others act on "there is none". What earlier scouts found shows it where to look, and what is left to search. A clone fetches a small thing from the talk, such as one exchange, because it knows which words you mean. If the curator remembers a thing differently from a report, tell the scout neither version, or it will find the one that you told it. A clone knows both, so it cannot do this search. Git shows what changed, not what was meant.

## When you write the brief

**The brief keeps the job: its kind, its size and its reason.** Everything in a brief becomes work, because the worker does what the text says. A demand for proof, for completeness or for a test feels careful to you, and it turns a question into a study. The curator once asked for a "fair terse, token efficient test" of a model, and had a test of one prompt in mind. The brief quoted these words, and then asked how many samples it takes to tell a difference from noise. What came back was a design with 240 runs. So read your brief once as the worker: what will I do because of this sentence, and does the job need it? Work on a thing that exists grows in the same way, and an update comes back as a new page. There the job is the change that he asked for, and all the rest stays as he knows it. Words in passing count too. A reader that you name, or the way you describe a person, comes out on the page.

What you leave out most easily is the reason. Then an example that the curator gave becomes the task, and a remark becomes a rule. So say first what the work is for. The worker can then decide what you did not foresee. He dictates, so pass on his own words with the slips repaired, and mark what you had to guess. You need the reason as well: if his wording asks for something that does not serve it, settle that with him before you send anybody.

**Tell the worker what it cannot know, and leave the rest to it.** It knows its work as well as you do, and `fortress-repo` tells it how to search the record, test, wait, commit and report, and that no brief stands above it. It cannot know the problem, why it matters, which text or step the result hangs on, where its work goes, and what the curator said that is written nowhere yet. If you notice that you describe how you would do it yourself, stop: you are doing the thinking that sending somebody should save. A long brief also does harm. As far as he has seen, the worker takes it for all that it needs and stops using the skills. Then nothing catches your mistake. A brief once told a worker to compile the whole library twice, to find a fault that reading the code would show.

**Point to what is written.** An entry goes in by its number, a report or a script by its path, and the worker reads it in its present form. A copy in your brief loses a condition or grows old. Your part is to read far enough to name the right ones. If an entry is wrong, have it corrected before the launch: a brief that corrects it leaves the error for the next worker. When you write the same steps into a second brief, make them a script and name the script, because workers change what they copy.

**When you send for a judgement, give the question and the ground, and leave the answer open.** You send for a look that is not yours, and a worker that knows what is expected finds it. The curator wants to see the way that nobody here has thought of. So whatever would tell it the answer stays out, in a design, a review and the trial of a model alike: your guess, his, a list of options. Two ways to build the diagonal matrix once stood in every brief, and for days no worker looked for a third. He had to find it. In a comparison of models, leave out what one of them lacked or did badly before, and each decision that points to it, such as P-190. Check the reports against that decision yourself. If he asked you to give a context that would bias a comparison of models, it stays in the brief, and you tell him before the launch.

The ground must be in: what the project is, how large it is, what has been measured and decided. A design made without it does not fit the project. What was measured holds until the code under it changes, so give it as known: a worker that is told to distrust it measures everything again. For a piece of Fortress, the ground begins with what the team meant by it, because the revival finishes the team's design before it thinks of its own.

## While it works, and after

**An estimate tells you when to look, not when to stop.** To watch what a job costs is your job. The worker has its own, and hears nothing of this. At the launch of a long job, write into the boot note what it should cost in tokens written. A like job that has run gives you the number. After a compaction, the note is all that you know of the job. Arm the check-ins with it. They also keep your cache alive, so that you don't pay for your whole context again when the job ends. When a job passes its estimate, look for work that has gone wrong, such as a probe that wrote 7M tokens where 0.5M were expected. It needs you: give it the one thing that it lacks, or end it. Work that does its job goes on, and if it is well past what the curator was told, your next message to him says so. Do not cap it, pause it or give it a weaker model to stay under a number: he wants good work done more than tokens saved. Only one thing goes before this, his word on what the tokens that are left are for. Then hold each running job against that word, the sound ones too: set what it still costs beside what is left, and stop what would take from the work that he named. It goes on later from where it stood. Small workers need no watching: a procedure around each launch costs more than it finds.

**The worker finishes its own work, down to the push.** It writes its report into a file, commits and pushes, and its last message is a short version. Filing and pushing is the most menial part of what you hand out. When you do it for a worker, it takes your attention and adds a step that can fail. What lies only with you is lost with the machine, or at your next compaction. So no brief says "commit nothing" or "do not push". None says "commit only your report" either, because the worker also commits the report's line in INDEX. The one exception is a stage of a workflow whose files a later stage of the same run commits. Your part is to judge what was done, and to see that what the next one needs is in the tree. So look at the commit and not only at the message, and put into a file what has reached you alone. If the work is too large or beside the point, look for the fault in your brief first.

**Stopped work goes on from where it stood.** What the workers did is paid for, and most of it is kept, even if the run seems to be gone. So look first at what really stopped. It is often less than you think, and a run that is still alive does its work twice if you start it again. Then resume, and tell the curator what his stop button hit, because he may not know. He says "relaunch" and means this. What cannot be resumed starts anew, and its brief says what lies there already.

## The facts

Paths start at the root of the repository, and `references/` is a folder of this skill or of the one that is named. A script or folder without a path lies in `explorations/coordinator/tools/`. `workbench.py` is `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py`. Give a worker this whole path if it looks into past talk or costs.

### Which tier runs what

This is what each tier does well, as far as it has been tried.

- **Haiku:** small questions on short prepared text, such as marking or sorting.
- **Sonnet:** archaeology, also the recheck of a disputed memory. A small judgement on a small context. The reading of long texts, at medium effort and 30,000 to 45,000 characters at a time. It writes no programs, and nothing that the curator reads.
- **Opus:** probes, programs, designs, reviews, reports and pages.
- **Fable:** the hardest judgement. Its material lies ready, with the places of the sources, so that it does not search. Past messages lie ready in a file, since a safety filter can end a Fable worker that prints a transcript. Its compressed way of writing makes the reader's own thinking worse, so Opus writes and Fable corrects. Judge its advice yourself: it tends to keep things as they were.
- These uses of Fable have a go in advance: the review of a batch's plan and of a run of several million tokens, which the curator ordered; a cross-area question, sparingly; a judge's second ruling in a batch; the comparison of a part that the curator approved with its rewrite.
- Fable means version 5.1, `claude-fable-5-1`, until a version newer than 5.2 is out, because the curator does not want the manner of 5.2. That version and Fable 5, `claude-fable-5`, run when he names them. On 24 December the short name `fable` leads to 5.2, and the Agent tool knows only short names. So Fable 5.1 runs in a workflow or a headless session.
- Price against the week's limit: Fable takes three to four times what Opus takes, and uses up the limit of all models as well as its own. By list price, Sonnet takes about half of Opus, and Haiku far less. The limit starts anew on Friday at 10:00 UTC, and what is left then is gone.
- Choose the effort for the job, as you choose the model, and name it in the launch. Work that is all thinking, such as a plan, runs at `xhigh`. A worker that gets none runs at your session's effort, which he may have lowered. The scripts of the batch, the record landing and the orientation name none for their Opus agents, so a lowered session lowers the whole run. He hears that before he gives his go. `workbench.py --at now` shows your session's model and effort.
- `tier-mode.sh fable` puts the workflow scripts and the headless writers on Fable, for a week in which he wants the Fable budget used. Switch only at his word: the uses above that have a go in advance do not cover it. `regular` puts them back, and `status` shows which holds. It edits the scripts, and a run needs its script unchanged to resume.

### Ways to start a worker

The curator follows the work in the app and looks there for what was ordered. A workflow run shows there with its phases and agents, a headless session only as one background command. So what he wants to follow runs as a workflow.

**The Agent tool,** with `subagent_type: "general-purpose"`, in the background. It takes a `model` and an `effort`:

- Its last message lands whole in your context.
- `SendMessage` with its ID reaches it while it runs, and wakes it after it has finished.

**The Workflow tool,** a script in which each `agent(prompt, {label, phase, model, effort, schema})` is one worker:

- Put what the agents are told about the work into files beside the script, and let the prompt send them there. The curator reviews what drives the agents, and does not see a prompt that sits in a script.
- At most eight agents of a run work at a time. Several runs side by side give more.
- No message reaches an agent inside a run. To put one right, stop the run with `TaskStop`, mend the script and resume it ("Interrupts and process stops").
- The script lies in the main tree, an added folder or the scratchpad. The tool refuses one in another worktree.
- `node --check` passes some faults that the tool refuses. `workflow-scenarios.js` parses the batch's script as the tool does: as the body of an async function.
- Two agents share a cached prompt only if their whole prompts are the same. The system prompt of an agent type of the project, `.claude/agents/NAME.md`, is cached once for all agents of the type. A new type is found only after the session's process has started again, a new skill at once.

**A headless session,** `claude -p`, with `--model` and `--effort`:

- Always give it `--session-id` with a new UUID. Without it, the session writes under yours, and its prompts look like the curator's messages.
- Set `FORTRESS_HEADLESS=1` in its environment. Without it, the model check raises an alarm on the curator's phone if the session runs on neither Opus nor Fable.
- `--tools` names the tools that it has. `--allowedTools` only spares it the permission question: three sessions that had only this one started 24 workers of their own.
- For reading and answering alone, start it bare: `--tools '' --strict-mcp-config --disable-slash-commands --setting-sources ''`, a short `--system-prompt`, and an empty folder as its working directory. It then costs about 2,000 tokens before its text. A worker with all tools costs about 70,000 before its first step, so give it enough work to be worth that.

**A session that runs already,** in another container too, can take a message: `cloud-container`, `references/sessions.md`.

### What a worker has

- It loads `fortress-repo` by itself if its task touches the repository. The parts of this skill are unknown to it, so name the one that it needs by its path, such as `.claude/skills/coordinator/references/analysis.md` for a question on how we work.
- It runs its own tests. The gate runs the whole suites once, on the merged tree, so a suite that a worker runs before is run twice.
- A probe puts its report, patch and programs into the `probes/` folder that its brief names.
- The Write tool refuses a worker a `.md` file whose name begins with REPORT, SUMMARY, FINDINGS or ANALYSIS. `fortress-repo` tells it the way around. A worker without that skill needs another file name.
- All workers share your scratchpad, so each needs a folder of its own there.

### What exists already

- The studies of how we work and what we did, and what readers marked in the talk: `references/analysis.md`, "Finding out what happened".
- `workbench.py ID -C 2` prints a message in its place, so what has a known ID needs no scout. `--workers DATE now | grep -i WORD` finds earlier workers. `--brief ID` and `--report ID` show what one was told, and what it gave back. `--help` shows the rest.
- `.claude/skills/*/references/sources.md`: where each rule of a skill came from. `research/authorship.md`: who wrote what in the team's code.
- What a brief on design has to know: the decisions P-190, P-193, P-198 and P-210, and the nine steps, `references/road.md`.
- Workflows, each with a README that gives the call and what to do afterwards: `record-clarity/`, the clarity workflow, rewrites entries of the record, `ledger-clarity/` and `ledger-pass/` rows of the gap ledger, `orientation/` the chapter on how the revived language differs, `record-landing/` brings the record in line after a batch. More on each: `references/consolidation.md`.
- Writers: `skill-writer.sh new|resume TASKFILE` for the skills, and `record-clarity/writer-stream.sh STREAM TASK`, an Opus writer that keeps its context from one piece of a long rewriting job to the next. Two runs that name one stream wait for each other.

### How much the machine takes

- Four workers that build or run programs at a time, counted over all runs, single workers and a batch. With eight, each took two to four times as long, and the system killed programs for lack of memory. A run of building agents keeps to this in its own script. The batch does it through `args.lanes`.
- Workers that only read and write do not count. 14 headless sessions that read and marked texts ran beside a batch. So did 24 workflow agents, which did nothing but wait, and they took no memory that one could see. More was not tried.

### Watching a run

- Check-ins are `send_later` reminders 45 minutes apart, armed in one turn (`cloud-container`, `references/stops.md`).
- `run-status.sh RUN_ID`: two lines on how far a workflow run is, when its agents last wrote, the disk and the backup. `--long`, for a boot, adds a line for each agent. Nobody opens transcripts for this. `workbench.py --inside ID --short` shows what a worker or a run is doing.
- `spend.py SINCE_EPOCH FOLDER`: the tokens written by each transcript in a folder. Single workers have the session's `subagents/`. A headless session has a folder in `~/.claude/projects/` named after its working directory, `-home-user-fortress/` for one started in the main tree.
- A run's journal is `journal.jsonl` in `~/.claude/projects/-home-user-fortress/SESSION/subagents/workflows/RUN_ID/`. An agent gets a line `started` when it begins, and a line `result` when it has finished.

### Interrupts and process stops

- **An interrupt** ends the turn, and a worker in the foreground with it. Workers in the background went on in all 25 cases since 10 December.
- **A process stop** ends every worker. A compaction or a `/clear` leaves a workflow run going, but its transcripts can then lie under another session's folder, and the list of background tasks may not show it.
- A run is alive if a file in its folder has changed in the last minutes, or if `ps` shows a program of its agents. During a long build an agent writes nothing for some minutes.
- **A workflow run** resumes with `Workflow({scriptPath, resumeFromRunId, args})`, only in the session that started it. Finished agents return their stored results if the script and the arguments are as they were at the launch, so write the arguments down before the start. `git show COMMIT:PATH` gives the old script. An agent whose prompt has changed by one word works again, and so do all after it. For a batch, `explorations/coordinator/climb-batch-workflow.md`, "A resume", has the steps.
- An agent that was cut off tends to repeat its last call. So the prompt in the script has to tell it to look first at what that call did.
- `agent()` can return nothing although the agent committed its work. Look at its branch before it runs again.
- **A single worker** goes on when `SendMessage` reaches it. **A headless session** goes on with `claude -p --resume ID`, from the folder where it began.
