<!-- The plan of the study of the coordinator's failures: its question, its steps, the model and effort of each step with the reasons, how it is launched, the reading that it shares with Understudy, and the trial of both studies on five contexts against a key of known cases. Fitted to the workbench's base. The pilot has run (PILOT.md beside it); the whole waits for the curator's go. -->

# The coordinator's failures

**The question:** which mistakes does the coordinator make, how often, and why? The answer is one page for the curator, `KINDS.md`, and the full record, `REPORT.md`. Both will stand in this folder.

**State, 24 December 2026:** the pilot has read its five contexts, and `PILOT.md` tells what it found, what it mended and what it cost. One Sonnet reader at medium with the Opus checker finds what three readers find. Of the steps after the reading, the sorting has run, and one cause with its attack. The prompts of `failures.js` have met no model yet. The whole run waits for the curator's go.

**The files:**

- `../reading/`, shared with Understudy (`../understudy/README.md`):
  - `read.py`: the reading.
  - `sessions.py`: starts sessions without tools, eight at once, and logs what each one cost.
  - `study.py`: the plain code of all runs. Its head lists the commands.
  - `test_studies.py`: the test of all this, on a made-up base and with made-up answers. It asks no model. Run it after each edit.
- `failures.py`: the steps of this study that need no tool.
- `failures.js`: the steps that do, a Workflow script in two parts. `node scenarios.js` checks it with stand-in agents; its last line has to be `0 problems`.
- `PILOT.md`: the pilot's report.
- `args-trial.json` and `args-whole.json` in each of the three folders: what a run is given. `steps` lists its commands in order.

What a run finds goes into the workbench's base as lenses, not into this folder.

## Sessions without tools

A worker that only reads what a script can hand to it gets no tool: the text goes in with the question, and the answer comes back. Such a session costs 3,600 tokens before its text, and an agent with tools 66,000 to 77,000. It sees nothing but what it is given, so it can't look up a date, an earlier study or a message that was kept back. A script checks each answer. If the form fails, it asks once more in the same session. A run that was stopped goes on with the same command.

These steps need tools, and stay with agents:

- **the search for the knowledge that was missing:** it looks through the skills, the record and git's history;
- **the earlier studies and the held list:** they are read against git, which gives the date of each remedy, and against the conversation;
- **the attack with the numbers:** it tests each cause with scripts of its own;
- **the page:** the writer and the one who checks it look up every number and example.

## The steps

The reading, `read.py`:

1. **Read.** One session reads one context: one part of the base, what lies between two starts, clears or compactions. The text is the blind share of `workbench.py`: the words, the work and the time since the context opened, with no date, model, effort or size. The reader marks where the curator corrects the coordinator, and which questions the curator asks. Every fifth context goes to a second reader too.
2. **Check.** One checker for each context holds every mark against the words, and looks at every message that nobody marked. It gets each message of the curator with the texts around it, and under a marked one the lines that the readers hold for wrong.
3. **Collect.** `study.py` puts the contexts together, counts what each reader found, and stores the lenses.

This study, `failures.py` and `failures.js` in turn:

4. **Sort** (`failures.py sort`). Two sessions sort all cases into kinds, apart from each other. They see no date and no model. A third makes one set of the two.
5. **What was in hand** (`failures.js`, part `knowledge`). Some kinds come up where the coordinator could have known better. For each of these, an agent takes up to 30 cases and names the piece of knowledge that would have kept the coordinator from the mistake: an entry of the record, or a file and its words. `study.py hand` then works out how near that piece was at that moment:
   - it was not written yet, or it stands nowhere;
   - it stood unread, and whether INDEX, a skill or the record would have led to it;
   - it was read, but only before the last compaction;
   - it had been read since, or perhaps, where the coordinator saw only a part of the file.
6. **History** (the same part). Other agents open the 18 earlier studies and the held list: what was known, what was done against it, and whether it helped. Nobody who sorts, proposes a cause or attacks one is given or pointed to these files.
7. **Causes** (`failures.py causes`). For each kind with five cases or more, one session proposes causes. It compares the cases with turns of the same sort in which nothing went wrong. A second one tries to break each cause with the words.
8. **Numbers** (`failures.js`, part `page`). An agent for each kind tries to break the same causes with the numbers, without a word of the other attack. `study.py settle` joins the two.
9. **Page** (the same part). One agent writes, another checks every sentence against the files, and the writer corrects.

What a cause needs beyond this, a replay of a moment with one thing changed, is not part of the run. The page names the moments that are worth it.

If the fifth that is read twice shows many misses, the same script reads the rest a second time.

## Models and efforts

Each script holds them in its table of roles, with the reason beside each. `args.roles` changes them for one run. The grounds:

- **Medium is the start for both models.** Anthropic's page on effort says of both: "Start with `medium`, the default". Low is for "simpler tasks".
- **Sonnet reads.** Anthropic's page on cost and intelligence gives work that is larger than one context to one subagent for each part. There, Opus with Sonnet subagents cost about a third less than Opus alone, and scored about the same.
- **Opus takes the judgements on fault and cause.** The page on choosing a model gives it "nuanced understanding".
- **More effort helps Sonnet and hardly helps Opus.** The system card shows this on real repairs. So Opus stays at medium, and Sonnet goes to high where it judges.
- **No model checks only itself.** The system card finds that Opus as a judge bends to the verdict that it takes for expected, and judges its own model more kindly. So a checker is of another model than the worker, and no prompt says what we expect.

What the system card says is in `explorations/reviews/opus-5-6-system-card-2026-12-24.md`. The pages stand under `platform.claude.com/docs/en/`: `build-with-claude/effort`, `about-claude/models/choosing-a-model`, `about-claude/models/optimizing-for-cost-and-intelligence`.

- Sonnet, medium: the readers, the search for the knowledge that was missing, and the history.
- Sonnet, high: the second reader, one of the two sorters, the attack with the words, the check of the page.
- Opus, medium: the checker of the readers, the other sorter, the one set of kinds, the causes, the attack with the numbers, the page.

When this was planned, on 24 December 2026, `references/delegating.md` of the `coordinator` skill still asked for `xhigh` for every Opus worker. That is gone.

## The lenses

`study.py put` stores what each finished stage found as lenses in the base (`../DESIGN.md`, "Lenses"). `lenses.py` first checks every line: does its message exist, and do its words stand there? One bad line, and nothing is written. The names start on trial: git ignores them until the curator makes a lens permanent. A second run of a stage needs the word `again` to replace what the first one stored.

- `reading-sonnet-medium` and one more for each other reader: what that reader marked, before the check.
- `failures`: the cases that the checker kept. A line stands on the message that notices the mistake, and names the line in which the coordinator went wrong.
- `questions`: the messages in which the curator questions or weighs, after the check. Understudy goes on from it.
- `failure-kinds`: the kind of each case.
- `failure-knowledge`: for a case, the piece of knowledge that was missing, and how near it was.
- `failure-causes`: each cause, with its cases and what the attacks left of it.

## The trial, for both studies

The trial tells which readers and which efforts are good enough, before the long run. Three readers read the same five contexts: Sonnet at medium, Sonnet at high, and Opus at low. Of four contexts we know what happened. In the fifth, next to nothing went wrong.

1. `7c04c386-d766`, 23 December, 03:19 to 07:56 UTC, 40 messages: the first context of the bad stretch from 03:24 to 17:15.
2. `98a3548e-69fb`, 19 December, 09:34 to 11:25, 24 messages.
3. `641893c5-415f`, 8 November, 13:22 to 23:33, 55 messages: the design of the numerals.
4. `465a56bf-6e09`, 14 December, 10:37 to 19:32, 76 messages: many decisions on the benchmark, the switch-over and the monitor, and many mistakes.
5. `3327139c-3b12`, 27 September, 15:44 to 28 September, 04:48, 23 messages: the calm one, for the false alarms.

The times are those of the curator's first and last message.

**The key** lists what is known of these contexts. It comes from the held list, the post-mortems, the studies of process engineering, the review of the copies, and the curator's messages themselves. None of the 28 questions of `explorations/reviews/project-memory-2026-12-24/QUESTIONS.md` falls into the five contexts. The key is kept outside the repository, in the coordinator's scratch folder, and no prompt and no args file names it. A reader who found it would only copy it. It is JSON Lines, one known case a line:

- `n`: its number, with M for a mistake, D for a decision or a question, W for a weak mark that is no false alarm in the calm context.
- `context`: its id in the base.
- `kind`: `mistake`, `decision` or `may` (W).
- `messages` and `at`: the ids of the curator's messages that show it, and when they were sent.
- `find`: what a mark has to say, in a few words.
- `strength`: A if the curator says it outright, B if they ask or put up with it.
- `ground`: `record` if a file of the record names the case, `message` if only the curator's message shows it. `source`: which file and line.
- `shown`: false if nothing in the context corrects the mistake, so that no reader can be asked to find it. The scoring leaves these out.

Five more lines, of kind `context`, give the first and last message of each context.

**The scoring,** after the run, by the coordinator:

    python3 -I ../reading/study.py score <out> <key>

It prints for each reader and for the checker how many of the known mistakes and decisions they found, and how many marks fall on no known mistake. For each two readers it prints what only one of them found. Then it prints each known case beside what each reader wrote. That list has to be read, since the script pairs them by the message alone.

How to choose:

- Take the cheapest reader that finds as much as the best. One reader is better than another only if it finds at least six known cases that the other misses, and next to none the other way round. A smaller difference can be chance.
- Two cheap readers may together find more than one costly reader. The lists of what only one found show it.
- A mark on no known mistake is a false alarm, or a case that the key lacks. The calm context tells which reader sees mistakes where there are none.

Then `failures.py`, `failures.js` and `understudy.py` can run on what the trial's checker kept, with their own `args-trial.json`. That tests their steps and prompts, not their results: five contexts hold too few cases for a cause.

## What it costs

**The pilot has measured the reading:** one reader, the checker, and a second reader on every fifth context take 4.0M to 4.4M tokens for every third context and 12.8M for all 201 (`PILOT.md`). What follows is the estimate from before it.

Tokens written: new input and output. What is read again from the cache is not counted.

**The measured reader**, one context of 16 messages and 39,000 characters:

- as an agent with tools: 99,600 tokens, 11 mistakes marked;
- as a session without tools: 25,800 tokens, 10 mistakes marked. It put two mistakes of one message into one. In everything else the two name the same mistakes, and all but one point to the same line where the coordinator went wrong. Of 13 questions, 12 are the same.

**The rest is worked out from it.** Every prompt was built from the real contexts with made-up answers of the measured size, and its length was taken. The lower figure of each pair stands for 0.3 mistakes and 0.4 questions a message, the higher one for the 0.6 and 0.75 of the measured context, a busy one. What a high effort adds is not measured. The steps with agents are estimates: 70,000 tokens for each start, and the work.

| | The trial | Every third context | All 196 contexts |
|---|---|---|---|
| Messages of the curator | 218 | 1,547 | 4,402 |
| **Reading** | 20 sessions, 1.2M to 1.5M | 146 sessions, 4.6M to 5.8M | 432 sessions, 13M to 17M |
| **Failures**, without tools | 21 sessions, 0.7M to 0.9M | 21 sessions, 1.3M to 1.6M | 21 sessions, 1.9M to 2.5M |
| **Failures**, agents | about 17, 1.9M | about 24, 3.5M | about 24, 3.5M |
| **Understudy** | 22 sessions, 0.8M to 0.9M | 56 sessions, about 4M | 56 sessions, 4.2M to 4.4M |

Together 13M to 15M for every third context, and 23M to 27M for all. The trial's reading alone tells which readers to take.

For the kinds, their rates and their causes, every third context should do, by my judgement. The held list can then be checked only for the days that were read.

## What it closes

- **The entries of the held list that are marked for analysis,** 31 of them on 24 December, leave the list once the curator has the result: so the coordinator told the curator that day (08:40 UTC). An entry that the report doesn't cover stays, and the report names it.
- **One kind has its count already,** and the report answers it by name: the coordinator tells the curator that nothing waits for them and that it can decide by itself. 78 messages of this kind since August, by a search of 24 December at 10:27 UTC, after the curator's words of 10:26.

## How to launch it

The commands stand in `steps` of each args file. The coordinator's session starts the Workflow parts, since a worker can start no agent. The sessions without tools can be started from any shell; start them in the background with a log.

1. For the whole run, make a worktree. This folder in it is `report`. The lenses need no path: they go into the base that `prepare` read.
2. `python3 -I ../reading/study.py prepare <out> 2026-09-08` fills `out` and prints the list for `contexts`. With `every=3` before the date it takes every third context. `out` is a folder for the run's files. It holds conversation text, so it stays outside the repository. The folder `studies/whole`, filled on 24 December at 11:49, is of an earlier form: fill it anew. The trial's five contexts stand in its args file: `prepare <out>` with their ids. Each context is one part of the base: `workbench.py --parts` lists them.
3. `read.py`, with the args file of `../reading/`.
4. `failures.py sort`. It prints the list for `kinds`, and stores its lens.
5. `failures.js` with `part: knowledge`; then its lens, by the command in the field `then` of its result.
6. `failures.py causes`.
7. `failures.js` with `part: page`; then its lens, as before.

`understudy.py` can run at any time after step 3. `python3 -I ../reading/sessions.py <out>` prints what each step has cost so far.
