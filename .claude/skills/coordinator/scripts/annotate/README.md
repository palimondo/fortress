<!-- How the annotations of the conversation are made, stored, asked and tested, for whoever has to run or mend them and has never seen them: the form of a line, the passes with reader and price, how a session is started, the commands for new talk, after a stop and after a change, the backup, the queries, the tests, what is weak. -->

# The annotations

The curator and the coordinator have talked since August 2026. Much of what was asked, promised or agreed is in no file, and nobody can read it all again. So models read the talk once and leave a mark on each stretch of it: what the speaker does there, what it goes back to, what it is about. Scripts then answer questions from the marks: what does the coordinator still owe, what did a yes cover, what must a worker know.

**mark, point**
: One stretch of a message with its values. "Point" is the word in the files.

**gloss**
: One sentence by the reader that says what a point means.

**reader**
: Model session that marks. It has a size: small is Haiku, middle is Sonnet, large is Opus. The names are kept in the run's folder (`--with`), not in the code.

**part**
: The talk from one compaction, or `/clear`, to the next. Each part has a file.

**episode, matter**
: Points that belong together, from when a thing comes up until it is settled or left. An episode is named after its first point.

**workbench, lens**
: The folder with the filtered conversation, and a folder in it that holds what somebody found in the conversation. `references/workbench.md` of the coordinator skill explains both.

## What is stored

Two lenses of the workbench, beside `conversation/` in `/home/user/fortress-transcripts-blinded/workbench/`, with the same file names.

`annotations/PART.jsonl`, a line for each message:

    {"id":"c2622ea3-8415","episode":"e78661dc-91fa.1","subject":"copy hook","topic":"hook that prompts delegation to a copy",
     "points":[{"n":1,"at":[0,64],"act":"accept","to":["cd095b97-1d78.3","b508899c-34d7.6"],"replaces":["aee3b6aa-e847.4"]},
               {"n":2,"at":[65,114],"act":"question+autoPositive+deferred","to":["cd095b97-1d78.3"],"restates":["68f28ffe-4a81.2"]}]}

- The message said: "Of course, switch it on. Like you can put it into your settings. It starts working and you commit it later, right?" `at` counts its characters. So point 1 is the first two sentences, and point 2 is the third.
- `act` is what the speaker does, with extras behind "+": a question, which also says back what the curator understood, and names something to be done later. `to` is what it goes back to. `c2622ea3-8415.2` is the name of point 2, and its number never changes.
- What the points share stands beside the ID.
- `annotations/topics.json` has the wide topics, each with its narrow ones.

`glosses/PART.jsonl`, by the same numbers:

    {"id":"c2622ea3-8415","glosses":{"1":"The curator agrees to switch the hook on in the coordinator's settings.","2":"The curator asks whether …"}}

`SCHEME.md`, section 2, has every field, and sections 3 to 6 every value.

## The passes

`annotate.py` does them for one group of parts after another, the newest first. Only the first pass reads the talk. The others read the points.

| Pass | Reader, effort | Reads | Writes | Dollars for a million characters of talk |
|---|---|---|---|---|
| `quotes` | a script | the talk | which words of a message repeat an earlier one | 0 |
| `read` | middle, medium | the talk, in pieces of about 38,000 characters, each with the end of the piece before | points with act, `to`, gloss, subject; episodes; explained names | 6.20 |
| `cut` | small, medium | each point of several sentences | two points where one held two things | 0.11 |
| `extras` | small, medium | the points beside what they answer | how a point is meant, whether it got across | 0.49 |
| `claims` | small, medium | the coordinator's statements | whether a claim is somebody else's | 0.07 |
| `again` | middle, medium | the points of a part in order, with some before it | which point says an earlier one again, or takes its place | 1.46 |
| `topics` | large, low | the new subjects, and the topics that exist | a narrow and a wide topic for each subject | 0.63 |
| join | a script | the files of all passes | the two lenses | 0 |

Together some 9 dollars at list price, and about 19 minutes with fourteen sessions at once, measured on 24 December over 6.7 million characters. `--plan` reckons with the prices in the settings, which are higher on purpose: a dense day costs up to 12 dollars, and a pass that costs twice its price stops the run.

A pointer between two points is made where both are seen: `to` by the reader of the talk, `restates` and `replaces` by `again`. If the passage lies before the reader's piece, it gives words, and a script looks for them. The topics join what lies further apart. The model never counts: it copies the first and the last words of a point, and a script finds the range and gives the number.

The questions to the models are in `instruction.py`. `marker.py` asks them and checks each answer.

## How a session is started

`claude -p`, one for each piece, by `sessions.py` (`explorations/coordinator/process-engineering/workbench/reading/`) and the wrapper in `marker.py`:

- `--tools '' --strict-mcp-config --disable-slash-commands`: no tools, no MCP servers, no skills.
- `--setting-sources ''`: no settings, so no hooks.
- `--system-prompt`: our own few lines in place of Claude Code's.
- An empty folder as the working directory, so no CLAUDE.md.

Such a session costs about 2,000 tokens before its text, where a worker with tools costs 66,000 to 77,000. Each call is a line in `log.tsv` in its folder: time, step, model, effort, session, new and cached and written tokens, seconds, state, dollars. The transcripts of the sessions go to `~/.claude/projects/`, and the backup takes them along.

## How to run it

A run spends real tokens: it needs the curator's go. The settings are a file. Copy `explorations/coordinator/process-engineering/workbench/reading-blocks/newest.json`, and leave the copy beside it. Change `out`, the run's own folder, `base`, the folder for the files of the passes, and `from`: parts that began on this day or later are read. The head of `annotate.py` explains the other fields.

    A=.claude/skills/coordinator/scripts/annotate
    python3 $A/annotate.py ARGS.json --with small=haiku middle=sonnet large=opus     once for each run's folder
    python3 $A/annotate.py ARGS.json --plan       what it would read, with price and time. It writes the plan and starts no session
    python3 $A/annotate.py ARGS.json              the run. Start it in the background, with a log
    python3 $A/annotate.py ARGS.json --state      how far it is, and what it has cost

- **New talk:** the same command. It adds the parts that have ended since, and leaves out what is stored, also if the run's folder is gone. A part that goes on is never read.
- **After a stop:** the same command. Every answer is kept in `out`, so only the sessions that were running are paid again. If `base` is lost, the program stops and says so.
- **After a change of an instruction:** the same command makes that pass and all later ones anew, **for every part of its plan**, and for no other part. Look at `--plan` first. To try the change on one part, use another `out` and `base`, a `name`, and `--context ID`: that stores `annotations-NAME` beside the rest.
- **If a run was started without storing,** or by an older program: `--store` stores what is read. `--store --follow` does so while the run goes on.

After each group a proof runs by script (`proof-*.txt`). It looks whether what is known to have been owed on 19 and 24 December (`known.json`) is on the list, and whether the reading left too many words out. If the proof fails, the run stops. Read why before you go on with `--go-on`.

**If a mark is wrong:** correct its line in `marks-talk/PART.jsonl` in `base`, keep the number, and run `--store`. If `base` is gone, correct the line in `annotations/PART.jsonl` itself. Then run `annotations.py --check`. If many marks are wrong in the same way, the instruction is wrong.

**On a new machine:** the `cloud-container` skill brings the branch of the backup back, and the stored lenses with it. Everything under "How to ask" then works. For new talk, make new folders and give `--with` again.

## How it is stored and backed up

`annotations.py` joins the files of the passes and writes the two lenses under the backup's lock. It writes everything or nothing. It refuses a number that stands twice, that had fallen away or that now means other words, a pointer to no point, a word that is neither the reader's own nor in the talk, and a conversation that has changed since it was read. A second time it changes nothing.

`workbench/.gitignore` lets both lenses through (`!/annotations/`, `!/glosses/`), and ignores every folder that it does not name. So the step after each backup commits and pushes them to the branch `transcripts-blinded`, which is public. `workbench.py --stale` tells if a conversation file has changed under them.

The files of the passes are not backed up. Without them the stored lenses stay whole, but no pass can be made again for these parts, and `again` does not see them when it looks for repetitions in newer talk.

## How to ask

    A=.claude/skills/coordinator/scripts/annotate
    python3 $A/marks.py --owed                    what the coordinator owes, by matters. --matter ID opens one, --waits what waits for the curator
    python3 $A/marks.py --yes ID                  what a yes covered, and what became of each offer
    python3 $A/marks.py --context 'WORDS'         what a worker has to know of the talk on a matter
    python3 $A/marks.py --back ID                 how it came to this: the way back from a message
    python3 $A/marks.py --topics                  the topics. --topic 'WORDS' gives the points of one
    python3 $A/marks.py --kind standing           all points of a kind: here the standing rules
    python3 $A/marks.py --offers                  every offer of the coordinator's, and what became of it
    python3 $A/marks.py --unanswered              offers and questions that the curator never reacted to

Two things close a line of `--owed`: the curator's own word, or a commit on `origin/main` with the line `Closes: ID.n` in its message. A later commit can name what an earlier one settled. The coordinator's own "done" closes nothing.

`--in FROM TO` keeps to a stretch of time. `workbench.py --take conversation,annotations,glosses ID` shows a message with its marks.

## One matter over all parts (on trial)

The marks tie a point to an earlier one only within a part. `across.py` reads all points of one matter in the order in which they were said, and says which one says an earlier one again, takes its place, shows that it was not kept, or finishes it. `ACROSS.md` in `reading-blocks/` has the trial, the price and two matters as they come out. No run over all matters has been made: it needs the curator's go.

    X=explorations/coordinator/process-engineering/workbench/reading-blocks/across.json       copy it, and give "out" a folder of its own
    python3 $A/across.py $X --with small=haiku middle=sonnet large=opus
    python3 $A/across.py $X --matters                          which topics are one matter. Copy across-matters.json to OUT/matters.json first: then only the new topics are asked about
    python3 $A/across.py $X --plan                             the matters, the most telling first, with the price up to each
    python3 $A/across.py $X --read across 'NAME OF A MATTER'   one matter: a minute or two, some 36 cents. A number takes so many from the top of the plan
    python3 $A/across.py $X --rules across                     after that: complaints and admissions that nothing was tied to, against all rules of the curator's
    python3 $A/across.py $X --show across 'NAME OF A MATTER'   what holds, what never came, what was said again and what had been agreed before it, what was not kept
    python3 $A/across.py $X --show across 'NAME OF A MATTER' steps       its way in order of time
    python3 $A/across.py $X --store across DIR                 the ties as a lens of their own, "across"

## How to test a change

`R` is `explorations/coordinator/process-engineering/workbench/reading-blocks`.

1. **Any change of a program:** `python3 $R/test_marks.py`, `python3 $R/test_reading.py` and `python3 $R/test_across.py`. They use an invented talk and no model. Only the last line, "all well", counts.
2. **A change of the form:** store the new form under a name on trial (`annotations.py --join STEPS NAME`). Then `python3 $R/check_forms.py annotations annotations-NAME SCRIPT...` asks both forms nineteen queries, holds both against what was owed on seven days (`proof-keys.json`, `known.json`), and runs the scripts of studies on both. Nothing may differ. The scripts of the first three studies are in `$R/studies/`.
3. **A new value, or a change of an instruction:** change `instruction.py`, where the lists of the values stand at the head, and `SCHEME.md`. Then read a few stretches whose points are known, with the old and the new text. `pilot.py` and `score.py` do that. Two readings of one text differ by some points in 100, so one reading each proves little. `test_marks.py` compares the names of the values in both files.

## What is weak

- **Finished work without a tie.** A reader does not always find the wish that a report settles. So a third of `--owed` can be things that are done, and two thirds on a day on which nearly all was done.
- **Almost nothing closes,** since commits have named no points so far. So `--owed` only grows.
- **Some points hold two things:** 6 to 8 of 100 of the curator's.
- **`again` misses repetitions** that lie far apart, and two runs of it agree on 70 of 100. Topics are steadier: 91 of 100 pairs stay together.
- **Some rules of `marks.py` go by word patterns,** such as what counts as "put on a list" or "settled, if you don't object".
- **The keys were written by models,** and few cases stand behind some values.
- **New talk is not marked by itself.** Somebody has to start the run.

## The evidence behind it

All in `reading-blocks/`:

- `SCHEME.md`: the values and the rules of the queries.
- `PILOT.md`: how the readers, the passes and the prices were chosen; the proofs of the queries on days that nobody had looked at.
- `ACROSS.md`: the pass over one matter through all parts, on trial.
- `OLD-TALK.md`: whether the talk of August to November can be read by the same instruction.
- `READING.md`, `TRIAL.md`: the first form of the marks, which this one replaced. Only `reader.py` and `quotes.py` still go back to them.
