<!-- The plan of the study of the coordinator's failures: its question, its steps, the model and effort of each step with the reasons, how it is launched, the reading that it shares with Understudy, and the trial of both studies on five contexts against a key of known cases. Fitted to the workbench's base. Not run yet: it waits for the curator's go. -->

# The coordinator's failures

**The question:** which mistakes does the coordinator make, how often, and why? The answer is one page for the curator, `KINDS.md`, and the full record, `REPORT.md`. Both will stand in this folder.

**State, 24 December 2026:** the scripts rest on the workbench's base and are checked with stand-in agents. Every command of `study.py` ran on the trial's contexts with made-up marks. One real reader, Sonnet at medium, read one short context: it kept the form, and all its ids and quotes were right at the first try. No other prompt has met a real agent. The run waits for the curator's go, first for the trial, then for the whole.

**The files:**

- `../reading/`, shared with Understudy (`../understudy/README.md`):
  - `read.js`: the run that reads the conversation.
  - `study.py`: what plain code does for all three runs. Its head lists the commands.
  - `scenarios.js`: runs the three scripts with stand-in agents, starts them with every args file, and tries the check and the scoring. It launches nothing. Run `node scenarios.js` after each edit; its last line has to be `0 problems`. With `--prompt` it prints what one agent of a launch would be told.
- `failures.js`: the run of this study.
- `args-trial.json` and `args-whole.json` in each of the three folders: what a launch gives to the script.
- `marks/<run>.<stage>.jsonl`, once a run has made them: the results as marks.

## The steps

The reading, `read.js`:

1. **Read.** A reader gets whole contexts, several in a row up to 250,000 characters, and a longer one alone. A context is what lies between two starts, clears or compactions. The text is the blind share of `workbench.py`: the words, the work and the time since the context opened, with no date, model, effort or size. The reader marks where the curator corrects the coordinator, and which questions the curator asks. Every fifth share goes to a second reader too.
2. **Check.** One checker for each share holds every mark against the words, and looks at every message that nobody marked.
3. **Collect.** `study.py` puts the contexts together, counts what each reader found, and writes the marks.

This study, `failures.js`:

4. **Sort.** Two workers sort all cases into kinds, apart from each other. They see no date and no model. A third makes one set of the two.
5. **What was in hand.** Some kinds come up where the coordinator could have known better. For each of these, a worker takes up to 30 cases and names the piece of knowledge that would have kept the coordinator from the mistake: an entry of the record, or a file and its words. `study.py hand` then works out how near that piece was at that moment:
   - it was not written yet, or it stands nowhere;
   - it stood unread, and whether INDEX, a skill or the record would have led to it;
   - it was read, but only before the last compaction;
   - it had been read since, or perhaps, where the coordinator saw only a part of the file.
6. **Causes.** For each kind with five cases or more, one worker proposes causes. It compares the cases with turns of the same sort in which nothing went wrong. Then two others try to break each cause, one with the numbers and one with the words.
7. **History.** Beside the causes, other workers open the 18 earlier studies and the held list: what was known, what was done against it, and whether it helped. Nobody who sorts, proposes a cause or attacks one is pointed to these files.
8. **Page.** One worker writes, another checks every sentence against the files, and the writer corrects.

What a cause needs beyond this, a replay of a moment with one thing changed, is not part of the run. The page names the moments that are worth it.

If the fifth that is read twice shows many misses, the same script reads the rest a second time.

## Models and efforts

Each script holds them in its table `ROLE`, with the reason beside each. `args.roles` changes them for one run. The grounds:

- **Medium is the start for both models.** Anthropic's page on effort says of both: "Start with `medium`, the default". Low is for "simpler tasks".
- **Sonnet reads.** Anthropic's page on cost and intelligence gives work that is larger than one context to one subagent for each part. There, Opus with Sonnet subagents cost about a third less than Opus alone, and scored about the same.
- **Opus takes the judgements on fault and cause.** The page on choosing a model gives it "nuanced understanding".
- **More effort helps Sonnet and hardly helps Opus.** The system card shows this on real repairs. So Opus stays at medium, and Sonnet goes to high where it judges.
- **No model checks only itself.** The system card finds that Opus as a judge bends to the verdict that it takes for expected, and judges its own model more kindly. So a checker is of another model than the worker, and no prompt says what we expect.

What the system card says is in `explorations/reviews/opus-5-6-system-card-2026-12-24.md`. The pages stand under `platform.claude.com/docs/en/`: `build-with-claude/effort`, `about-claude/models/choosing-a-model`, `about-claude/models/optimizing-for-cost-and-intelligence`.

- Sonnet, low: the steps that only run a script.
- Sonnet, medium: the readers, the search for the knowledge that was missing, and the history.
- Sonnet, high: the second reader, one of the two sorters, the attack with the words, the check of the page.
- Opus, medium: the checker of the readers, the other sorter, the one set of kinds, the causes, the attack with the numbers, the page.

This departs from `references/delegating.md` of the `coordinator` skill in one point: there every Opus worker runs at `xhigh`.

## The marks

`study.py marks` turns each finished stage into marks, in the form of `DESIGN.md`, section 5, and has `workbench.py` check them. A mark points from one permanent id to another. A file of marks is never written over.

- From the reading, here: `case`, from the message that notices a mistake to the line in which the coordinator went wrong; `draft case`, the same as a reader left it before the check; `request`, what each message of the curator asks.
- From the reading, in `../understudy/marks/`: `question` and `draft question`.
- From this study: `sorted`, a case and its kind; `in hand`, a case and the piece of knowledge, with how near it was; `cause`, with its cases and what the attacks left of it.

## The trial, for both studies

The trial tells which readers and which efforts are good enough, before the long run. Three readers read the same five contexts: Sonnet at medium, Sonnet at high, and Opus at low. Of four contexts we know what happened. In the fifth, next to nothing went wrong.

1. `7c04c386-d766-4ef2`, 23 December, 03:19 to 07:56 UTC, 40 messages: the first context of the bad stretch from 03:24 to 17:15.
2. `98a3548e-69fb-4a0d`, 19 December, 09:34 to 11:25, 24 messages.
3. `641893c5-415f-41f6`, 8 November, 13:22 to 23:33, 55 messages: the design of the numerals.
4. `465a56bf-6e09-444c`, 14 December, 10:37 to 19:32, 76 messages: many decisions on the benchmark, the switch-over and the monitor, and many mistakes.
5. `3327139c-3b12-4da3`, 27 September, 15:44 to 28 September, 04:48, 23 messages: the calm one, for the false alarms.

The times are those of the curator's first and last message. The five go to each reader in three shares, as in the whole run.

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

Then `failures.js` and `understudy.js` can run on what the trial's checker kept, with their own `args-trial.json`. That tests their steps and prompts, not their results: five contexts hold too few cases for a cause.

## What it costs

Tokens written: new input and output. What is read again from the cache is not counted. The figures rest on the one measured reader. Its start took 69,000 tokens before it had read a word of the conversation, since each agent gets the tools, the list of skills and `CLAUDE.md`. The text took a token for each 2.45 characters. Its output was 445 tokens a message, in a context with many mistakes. For an ordinary context 250 is a guess. It gives the lower figure of each pair. The checkers and all later steps are estimates from the same figures; none of them has run.

- **The trial's reading:** 13 agents, 2.2M to 2.5M. The two scripts after it, on the trial's marks: 20 agents and 2.3M, 23 agents and 2.4M.
- **The whole reading**, 196 contexts and 4,402 messages since 8 September: 149 agents, 25M to 29M.
- **A third of it**, every third context, 1,547 messages: 54 agents, 9M to 10M. For the kinds, their rates and their causes, a third should do, by my judgement. The held list can then be checked only for the days that were read.
- **This study after the reading:** about 48 agents and 8M. **Understudy:** about 51 agents and 6M. Both hardly depend on how much was read.

The first estimate, 13M for the reading and this study together, was too low. It counted too little for the start of each agent, and it had the readers read a shortened text of 8 million characters. The blind share holds the whole words, 14 million.

## How to launch it

A run starts from the coordinator's own session, since a worker can start no agent.

1. `python3 -I ../reading/study.py prepare <out> 2026-09-08` fills `out` and prints the list for `contexts` in the args file. With `every=3` before the date it takes every third context. `out` is a folder for the run's files. It holds conversation text, so it stays outside the repository. The trial's contexts stand in its args file: `prepare <out>` with their five ids.
2. Do what `fill_in` in the args file says. For the whole run, make a worktree, put its folder `workbench/` into `home`, and this folder in it into `report`.
3. Launch with the Workflow tool: `scriptPath` and `args` from `../reading/args-trial.json`, after the go from `../reading/args-whole.json`.
4. Put the field `total` of its result into `reading` of this folder's args file, and launch `failures.js` with it. `understudy.js` can run beside it.
5. The marks of the causes come from the run's result: save it as a JSON file, and run the command that the result gives in `marks.then`.
