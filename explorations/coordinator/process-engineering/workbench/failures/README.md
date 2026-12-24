<!-- The plan of the study of the coordinator's failures: its question, its steps, the model and effort of each step with the reasons, how it is launched, the reading that it shares with Understudy, and the trial of both studies on five contexts against a key of known cases. Not run yet: it waits for the workbench's base and the curator's go. -->

# The coordinator's failures

**The question:** which mistakes does the coordinator make, how often, and why? The answer is one page for the curator, `KINDS.md`, and the full record, `REPORT.md`. Both will stand in this folder.

**State:** the scripts are written and checked with stand-in agents. No prompt has met a real agent. The run waits for the workbench's base and for the curator's go, first for the trial, then for the whole.

**The files:**

- `../reading/`, shared with Understudy (`../understudy/README.md`):
  - `read.js`: the run that reads the conversation.
  - `study.py`: what plain code does for all three runs. Its head lists the commands.
  - `scenarios.js`: runs the three scripts with stand-in agents, starts them with every args file, and tries the scoring. It launches nothing. Run `node scenarios.js` after each edit; its last line has to be `0 problems`.
- `failures.js`: the run of this study.
- `args-trial.json` and `args-whole.json` in each of the three folders: what a launch gives to the script.

## The steps

The reading, `read.js`:

1. **Read.** Each part of the conversation goes to one reader. It marks where the curator corrects the coordinator, and which questions the curator asks. Every fifth part goes to a second reader too.
2. **Check.** One checker for each part holds every mark against the words, and looks at every message that nobody marked.
3. **Collect.** `study.py` puts the parts together, and counts what each reader found.

This study, `failures.js`:

4. **Sort.** Two workers sort all cases into kinds, apart from each other. They see no date and no model. A third makes one set of the two.
5. **Causes.** For each kind with five cases or more, one worker proposes causes. It compares the cases with turns of the same sort in which nothing went wrong. Then two others try to break each cause, one with the numbers and one with the words.
6. **History.** Beside the causes, other workers open the 18 earlier studies and the held list: what was known, what was done against it, and whether it helped. Nobody who sorts, proposes a cause or attacks one is pointed to these files.
7. **Page.** One worker writes, another checks every sentence against the files, and the writer corrects.

What a cause needs beyond this, a replay of a moment with one thing changed, is not part of the run. The page names the moments that are worth it.

If the fifth part that is read twice shows many misses, the same script reads the rest a second time.

## Models and efforts

Each script holds them in its table `ROLE`, with the reason beside each. `args.roles` changes them for one run. The grounds:

- **Medium is the start for both models.** Anthropic's page on effort says of both: "Start with `medium`, the default". Low is for "simpler tasks".
- **Sonnet reads.** Anthropic's page on cost and intelligence gives work that is larger than one context to one subagent for each part. There, Opus with Sonnet subagents cost about a third less than Opus alone, and scored about the same.
- **Opus takes the judgements on fault and cause.** The page on choosing a model gives it "nuanced understanding".
- **More effort helps Sonnet and hardly helps Opus.** The system card shows this on real repairs. So Opus stays at medium, and Sonnet goes to high where it judges.
- **No model checks only itself.** The system card finds that Opus as a judge bends to the verdict that it takes for expected, and judges its own model more kindly. So a checker is of another model than the worker, and no prompt says what we expect.

What the system card says is in `explorations/reviews/opus-5-6-system-card-2026-12-24.md`. The pages stand under `platform.claude.com/docs/en/`: `build-with-claude/effort`, `about-claude/models/choosing-a-model`, `about-claude/models/optimizing-for-cost-and-intelligence`.

- Sonnet, low: the steps that only run a script.
- Sonnet, medium: the readers, and the history.
- Sonnet, high: the second reader, one of the two sorters, the attack with the words, the check of the page.
- Opus, medium: the checker of the readers, the other sorter, the one set of kinds, the causes, the attack with the numbers, the page.

This departs from `references/delegating.md` of the `coordinator` skill in one point: there every Opus worker runs at `xhigh`.

The whole takes about 120 agents for the reading and 42 for this study, and about 13M tokens for both, by my estimate from the length of the text (11M to 16M).

## What waits for the base

The base is described in the `README.md` and `DESIGN.md` of the folder above. Decided so far: JSON Lines with permanent ids, one file for each context; the rows of every call and every worker beside it; everything derived computed by a script; and the results of a study as **marks**, one line each, that point from one id to another.

The scripts still work on the clean text of the first attempt (branch `wip/failure-study`), in which the parts are 54 periods and the messages are numbered. When the base stands, three things change:

- **What is read.** A reader gets whole contexts, several short ones in a row up to about 150,000 characters. Each context gets its own marks. A context is cut only where it is too long, at a pause. `study.py slim` then takes the text from the base.
- **The state of each moment** (tokens in the context, model, effort, time of the last boot, documents read since) comes from the base's script, and `study.py` no longer keeps it.
- **What comes out becomes marks:**
  - from the reading: each message to its sort of request; the message that notices a mistake to the reply in which it was made; each message that holds a question.
  - from this study: each case to its kind; each cause to its cases; each verdict to its cause.

What the scripts need of the base: the curator's words unchanged, the work between two messages marked as such, and no model, effort or size of context inside the text, since a reader is not to see them.

## The trial, for both studies

The trial tells which readers and which efforts are good enough, before the long run. Three readers read the same five contexts: Sonnet at medium, Sonnet at high, and Opus at low. A context is what lies between two starts, clears or compactions. Four are contexts of which we know what happened. In the fifth, next to nothing went wrong.

1. 23 December, 03:19 to 07:56 UTC, 40 messages: the first context of the bad stretch from 03:24 to 17:15.
2. 19 December, 09:34 to 11:25, 24 messages.
3. 8 November, 13:22 to 23:33, 54 messages: the design of the numerals.
4. 14 December, 10:37 to 19:32, 76 messages: many decisions on the benchmark, the switch-over and the monitor, and many mistakes.
5. 27 September, 15:44 to 28 September, 04:50, 23 messages: the calm one, for the false alarms.

The times are those of the curator's first and last message.

**The key** lists what is known of these contexts. It comes from the held list, the post-mortems, the studies of process engineering, the review of the copies, and the curator's messages themselves. None of the 28 questions of `explorations/reviews/project-memory-2026-12-24/QUESTIONS.md` falls into the five contexts. The key is kept outside the repository, in the coordinator's scratch folder, and no prompt and no args file names it. A reader who found it would only copy it. It is JSON Lines, one known case a line:

- `n`: its number, with M for a mistake, D for a decision or a question, W for a weak mark that is no false alarm in the calm context.
- `context`: the time of the context's first message.
- `kind`: `mistake`, `decision` or `may` (W).
- `messages` and `at`: the messages of the curator that show it, and their times. The times find them again when the ids change.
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

Then `failures.js` and `understudy.js` run on what the trial's checker kept, with their own `args-trial.json`. That tests their steps and prompts, not their results: five contexts hold too few cases for a cause.

The trial's reading has 21 agents, and `failures.js` and `understudy.js` about 16 and 33. My estimate for the reading is about 1.2M tokens.

## How to launch it

A run starts from the coordinator's own session, since a worker has no Workflow tool.

1. Fill in what `fill_in` in the args file names. `out` is a folder for the run's files. It holds conversation text, so it stays outside the repository until the base has a place for the marks. For the whole run, make a worktree and put this folder in it into `report`.
2. `python3 -I ../reading/study.py slim <folder of the clean text> <out>` fills `out` and prints the list of the parts.
3. Launch with the Workflow tool: `scriptPath` and `args` from `../reading/args-trial.json`, after the go from `../reading/args-whole.json`.
4. Put the field `total` of its result into `reading` of this folder's args file, and launch `failures.js` with it. `understudy.js` can run beside it.
