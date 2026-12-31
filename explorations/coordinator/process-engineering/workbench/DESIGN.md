<!-- The design of the workbench for process engineering, 2026-12-24, as built, to REQUIREMENTS.md: the whole in three stages; what a transcript gives us; stage 1, the filter, with the list of the fields that a line keeps and what became of the fields of the first form; stage 2, the lenses, their first line, trial and permanent, the four that a script makes, the lens flow over the workers' transcripts with its index, how a study stores its own; the pass after each backup, which appends what is new, and when it makes a part anew; stage 3, the outputs, each with its command; how near a piece of knowledge was; the levels above, not built; the test of the base; the steps and their state; the practices of a study. The earlier forms are in git before this one. -->

# The workbench: the design

`REQUIREMENTS.md` says what the workbench has to do; the numbers in brackets are its points. `STUDIES.md` lists the earlier studies. `README.md` says how a study starts. Numbers marked (m) were measured on 2026-12-24. The scripts are in `.claude/skills/coordinator/scripts/`.

## 1. The whole in three stages

1. **Filter.** A script takes a transcript, drops what we don't need and splits it at the compactions. The fields stay those of the transcript. The result is the conversation, kept on disk as a cache, which can be made again at any time.
2. **Lenses.** Tools go over the conversation and store what they find in files of their own, one folder for each lens, tied to the conversation by the IDs. A script makes some of them, a model makes others. A lens can be built on other lenses.
3. **Outputs.** Scripts join the conversation and the lenses into something useful: an answer to a question, a page, the shares for a study's readers, the older parts of our talk that belong to what we are talking about now. An output is not stored, unless it is a report.

Each stage reads only what the stages before it wrote, and changes nothing there. Each has a file: `conversation.py`, `lenses.py`, `workbench.py`. Beside them, `grow.py` appends to the first two stages what a backup brought, `rows.py` reads the lines of the conversation for the stages 2 and 3, and `touched.py` reads a shell command for the lenses `files` and `flow`. `flow.py` makes the lens `flow` with its index, and `trace_flow.py` asks it.

    projects/-home-user-fortress/     the raw transcripts, as Claude Code and the backup name them
    workbench/
      .gitignore                      the list of the permanent lenses
      .index/                         the index behind the lens flow, on this machine alone
      conversation/GUID.PART.jsonl    stage 1
      files/ commits/ runs/ workers/  stage 2, the lenses of a script, each GUID.PART.jsonl
      annotations/ glosses/           stage 2, two lenses of readers, for the parts that were read
      <lens>/GUID.PART.jsonl          stage 2, what a study adds

One thing is neither a filter nor a view of the conversation, and is stored all the same: the lens **workers**, whose sums come from 9 GB of transcripts of their own. The pages for a phone (15.5 MB) were stored at first. They are an output, and `--page` makes one when it is asked for.

## 2. What a transcript gives us

- **Each record has an ID,** a random uuid. We refer to a record by the first twelve digits, `631d76d4-0faf`, an exact prefix (13). So one `grep` finds it in the transcript, in the conversation and in every lens.
- **A compaction starts no new file.** It writes two records: the cut (`compact_boundary`), whose `logicalParentUuid` names the last record before it, and the summary.
- **A `/clear` starts a file with a new GUID.** The cloud session's transcript takes in its records, with the same IDs, some hours later: after the clear of 14 December, 20:17, they were missing from it at 21:59 and there at 23:19 (m). Until then, the part stands under the new GUID, afterwards under the session's.
- **A transcript over 64 MiB lies in pieces,** `GUID.jsonl.parts/000.jsonl` and so on, cut at line ends and at no compaction. Of the main session there are also three older copies, `GUID.until-TIME.jsonl.parts/`, kept when a container was rebuilt and the platform gave back a shorter transcript. They overlap: 12,784 records stand twice (m).
- **A worker has a transcript of its own.** The workers' files come later (42).

## 3. Stage 1: the filter

**Its input is one session:** all copies and pieces of a GUID, joined in order, each uuid once (9). The same set of raw files gives the same bytes. Whether it reads them all at once or only the end, after each turn, makes no difference (section 5).

**The name** is `GUID.PART.jsonl` (10). GUID stands whole, as in the raw file's name. PART says how the part opened, and by which record: `start`, `comp-6359723c-6400` or `clear-c9df225a-c3e8`. There are 3, 239 and 15 (m). A context is what a part holds, and its twelve digits alone name it.

**No line of ours stands at the head.** The first line is the record that opened the part, so `head -qn1 conversation/*.jsonl | jq` gives the order of all parts. The last line gives the end. These two times are the file's dates, set by two calls of `os.utime`: on macOS the first one moves the date of creation back, on Linux only the date of change can be set. The files are written oldest first (12). Git stores no dates: `workbench.py --dates` sets them again after a checkout.

**What a line keeps,** each under the transcript's own name:

| Record | Kept |
|---|---|
| each | `type`, `uuid`, `timestamp` |
| `user`, a message of the curator's | `message.content`, whole |
| `user`, the read of a page | the comments that were not read before, theirs and the coordinator's: the `tool_result` with the words, `toolUseResult.threads` with `id`, `created_at`, `role` |
| `user`, a call that failed | the `tool_result` with `is_error`, `parentUuid`, which is the call's line, and `toolDenialKind` |
| `attachment`, a message during a turn | `attachment.type`, `prompt`, `timestamp` |
| `assistant` | the `text` blocks, whole; each `tool_use` with `name` and of its `input`: `description`, `file_path`, `path`, `pattern`, `glob`, `offset`, `limit`, `subagent_type`, `model`, `skill`, `url`, `to`, `summary`, `query`, `action`, `name`, `scriptPath` |
| the last record of an answer | `message.model`, `effort`, and the four numbers of `message.usage` |
| `system`, a compaction | `subtype`, `logicalParentUuid`, `compactMetadata.trigger` and `preTokens` |

**One field is ours, `workbench`,** with two uses. `sent` says when a message was sent that waited for the end of a turn, and how many characters it has. Several that waited come joined in one record, and `sent` is what takes them apart again. `after` stands on the first line of a part whose link to the part before the transcript lacks: after a `/clear`, and at 6 compactions whose parent stands in no raw file (11). It holds the last record before the part, as the filter found it. Of the 254 parts after the first of a session, 21 needed it (m).

**What goes:** the harness's words (notices, reminders, skills, summaries, reports), results, commands, thinking, and records that a headless session wrote into this transcript (154, on 22 October).

**The size:** 28.9 MB for all sessions, where the first form took 54.6 MB for the same. The part 27561e72, a morning of four hours, has 6,253 KB raw, 402 KB in the first form, and 229 KB now (m).

**What became of the fields of the first form:**

| Field | Now |
|---|---|
| a message's text, ID, time of sending and of reading | stand |
| how it came (typed, during a turn, on a page) | computed from the kind of record |
| a page's thread and place | stand, in the comment |
| `final`, `after notice`, the answer of a text or call | computed: an answer without a call ends a turn; a turn that no message opened was opened by something else |
| a block of work, how long it took | computed, up to the next line. The first form ended it at the last result, some seconds earlier |
| a call's tool, description, kind of agent, failure | stand |
| its command and whole input | raw: `--calls`, `--raw` |
| the size and the exact time of its result, the characters new to an answer | raw: `--sum` |
| the lines that came back, the entries of the record | the lens `files` |
| the worker or run that it started | the lenses `workers` and `runs` |
| an answer's tokens, model, effort | stand; why it stopped is computed |
| reports, notices, slash commands, interrupts, restarts, what the harness gave | raw. Files among them stand in `files` |
| entries that were only mentioned, hashes that a commit printed, the saved result's file, the count of what was left out | raw only |

## 4. Stage 2: the lenses

**The first line of a lens's file says what it is:**

    {"lens": "files", "of": "fe616d40-a9c6-56d7-9da1-7168a172765d", "part": "comp-86e5b6fa-5b32",
     "on": {"conversation": "71f33e1a492a"}, "by": "lenses.py@417da182cc", "made": "2026-12-24T13:40Z"}

- **`on`** names the lenses that it was built on, each with git's hash of its file for this part. If a file below has another hash now, the lens is stale (15). While a part has not ended, `"open"` stands there, since the hash would change with each turn. The hash comes in when the part closes.
- **`by`** is the script and its commit, or the model, its effort and the prompt's path and commit.

**Every other line starts with the ID of the record that it is about:** `{"id": "631d76d4-0faf", …}`. With `to`, it is about a stretch, both ends in it. `words` are the exact words that are meant, `nth` which of them if they occur more than once. `about` holds the IDs of other records, in any transcript. Several lines can have one ID. Where a lens says again what a transcript says, it uses the transcript's name, such as `timestamp` or `usage`.

**On trial or permanent** (17). Git ignores everything in `workbench/` but what `workbench/.gitignore` names. A new lens is on trial. One line, `!/NAME/`, makes it permanent. The backup's own `git add` passes over an ignored folder and does not fail, and nothing in the backup deletes it.

**The four that a script makes,** all permanent:

- **`files`:** a line for each load, a moment at which a file's text came into the context (18).

      {"id": "dff5e8ad-a03e", "file": "explorations/coordinator/POSITIONS.md", "version": "9e6d109e5dac", "how": "read", "part": "1-122"}

  `how` is read, loaded (a skill), given (by the harness) or searched (the hits brought lines). `part` holds the lines that came. `entries` are the entries of the record that came back whole, `entries_cut` those that did not. `version` is git's hash of the text that `main` held at that moment. Of 1,665 reads by the Read tool, 1,635 gave exactly that text (m): the lens checks this by the number of lines and characters. Where it does not fit, `tree` says `fortress` in place of a version: the text of the main tree was not on `main` yet. For a shell command it can't be checked. A file in another worktree has no version, and `tree` names the worktree. `at` is the commit that the command named. `HEAD` and `main` mean what `main` held at that moment; another branch leads to where it stands when the line is written.

  The time of a call and its description stand in the conversation under the same ID, so the line does not repeat them. Only 1,357 of 23,328 lines have a `timestamp`, those whose record the conversation does not hold: a skill's text and a worker's report (m). A call that ran a program, whose files its command hides, has no line. `--hand` finds these calls in the raw transcript, 60 in the part 27561e72, and names each by its description.
- **`commits`:** each hash that a message or a call's description names, with the full one, if git knows it as a commit (19). Of 1,838 hashes, git knows 1,572; 266 it does not, and none is ambiguous (m).
- **`runs`:** which Workflow run was which climb batch. The batch's name stands in the script as it was launched. For the runs until 23 December, a study's table settles it, since the first scripts did not hold it.
- **`workers`:** the sums of each worker, with the call that launched it (20). A headless session's call is not known. The line is written when the worker ends: by its report, by a last answer, when you stop it, or by three hours without a word. A worker that ended can be sent on. Then a second line says what it spent since the first, so no line ever changes, and `--workers` and `--sum` add the lines of one worker up. 5,866 workers have 7,002 lines (m).

**A fifth, on trial: `entries`,** the places at which a message names an entry of the record (`entries.py`):

    {"id": "1c75d639-78b9", "at": [1026, 1033], "entry": "R-64", "form": "row"}

- `at` counts characters in the text of the message that `id` names, as `rows.py` gives it. `entry` has today's form. `form` stands only where the message has another: row, gap, item, loose ("P86"), title, short ("7b"), range (an entry between two ends).
- The rows of the older talk are read by `citations.py`, and doubted by the rules of `rewrite-row-citations.py`, the scripts that turned the repository's "row 307" into R-307 on 2026-12-02. Two doubts are the talk's own. Until 2026-09-15 the runs and the APL side quest numbered gaps in lists of their own, and got new numbers in the ledger. And two tables of up to 48 rows were discussed by row number, in September and on 30 November. So a number up to 48 is unsure, unless the text names the ledger with it or the entry was named shortly before.
- A bare "item 35" is sure if the message, or one of the thirty before it, names its list, or if only the review queue had reached that number. The field `unsure` says why the words do not tell, the field `or` what else it can be. What nothing tells is left out: a rung's letter without its batch, an "item 3" without a list.
- No line says where an entry went, since that changes later. `workbench.py --named` reads it from the history files when it is asked.

**A sixth, on trial: `screens`,** the usage and context screens of the Claude app that the curator pastes into a message (`screens.py`, whose head lists the fields):

    {"id": "8422ddb3-df3d", "at": [22, 117], "screen": "usage", "offer": 2, "offer_until": "Jan 4", "reset": "at 11:00", "all": 81, "fable": 7}

- A screen has a fixed form, so a script reads it and no reader. 116 weekly screens, 82 of the context, 4 of credits, and 15 times a percent of the weekly limit told in a sentence, up to 25 December. Of the messages with a weekly screen it cannot read two, `fb19ba5e-6d13` and `cce96178-5c6e`: there the numbers of both limits stand together after both headings.
- `workbench.py --week` rests on it. `week.py` sets each weekly screen beside what all sessions had spent until then, fits what a percent is, and says how much is used now. `week-points.tsv` holds these sums since September.

**A seventh, on trial: `flow`,** the joints of the chain from the curator over the coordinator to the workers and back, taken from the workers' transcripts too (`flow.py`, whose head lists the fields). The other lenses of a script stop at the coordinator's transcript; `workers` reads the workers' too, but keeps only sums.

    {"id": "ca2a297c-d6f6", "agentId": "a97ab1ee45703a9e3", "timestamp": "2026-10-02T21:14:42.118Z", "how": "wrote", "file": "explorations/compile-ladder/plan-9/manifest/gen9.py"}

- A line is one moment at which something passed from hand to hand: an agent was told its task, launched another, got a report, sent a message, reported; it read a file or a web page, wrote a file, committed, or published a page for the curator. `id` is the record in the agent's own transcript, `about` the record of the other side, such as the call that launched it.
- What a field of the transcript or git says stands without a word on it. Where only equal words, a title or the time make a link, `sure` says so. Most workers commit with `git commit -q`, which prints no hash: the commit of that second with that title is theirs. So 90 of 100 commits of the revival have their hand (m, 31 December). For the rest, which a script or a background command made, a question names who typed the title, or whose tool printed it first, and 3 of 100 stay without one.
- **Beside it lies an index, `workbench/.index/`,** on this machine alone, and never in the backup: a database that is filled from the transcripts (42). It holds the same joints, the commits of all branches with the versions of each file, and every passage of text that went through a transcript, each once, with all records in which it stands and which way it went. A passage ends at an empty line. The words are indexed without marks, breaks and capitals. So a sentence is found in a JavaScript string, a brief, a report and a file alike.
- The questions that it answers stand in section 6. `trace_flow.py` asks it.

**Two that readers made,** permanent by the curator's word of 24 December (22:01 UTC):

- **`annotations`:** a line for each message of the curator's and the coordinator's, with its points: the stretches of it, what the speaker does with each, what it goes back to, its subject and topic. `topics.json` beside the parts has the wide topics, each with its narrow ones.
- **`glosses`:** a line for each message, with a reader's sentence on each of its points.

`reading-blocks/SCHEME.md` says what each value means and how a line is built. The programs lie in `annotate/` beside `workbench.py`: `annotate.py` has readers mark the talk part after part and stores each part once it is read, `new_talk.py` does so for new talk, stretch by stretch, `annotations.py` joins and checks, `marks.py` asks. The pass after each backup leaves both lenses alone and only pushes them. Behind it stands the start of `new_talk.py`, which its settings switch on and off. These two lenses are the only ones of a model that hold a part that goes on.

**A study's lens, from its making to its end:**

1. **Make.** A reader answers with lines and never writes a file.
2. **Put.** `workbench.py --put NAME LINES --by "MODEL at EFFORT, PROMPT@COMMIT"` checks them and stores them under the names of their parts. It refuses an ID that does not exist, words that do not stand there, a part that has not ended, the name of a script's lens, and a file that another step made. One fault, and nothing is written. PART after LINES names a part that was read and gave nothing.
3. **Make again.** The same step runs again. If it finds other lines, `--again` replaces the file, on purpose only, since a model never gives the same twice. Git keeps the one before, if the lens is permanent.
4. **Remove.** Delete the folder. Nothing else changes.

A trial with three readers makes three lenses, such as `reading-sonnet-medium`. So they can be compared, and dropped, one by one.

**To add a script's lens:**

1. Write into `lenses.py` what it finds, and add its name to `SCRIPTS`. A long one has a file of its own, as `entries.py`, which `lenses.py` calls.
2. Give `Sources` in `grow.py` a method of that name. It gives the lines from a record's ID on, in the order in which they could first be known, and no later record may change one.
3. Add a test to `test_workbench.py`.
4. Make its folder in `workbench/`, and run `workbench.py --write` by hand under the backup's lock. That fills it for all parts. It is on trial, and the pass after each backup appends to it from then on. A line in `.gitignore` makes it permanent.

**Two that write take turns:** `--put` and `--dates` take the backup's lock, and the step after the backup runs under it. After a change of a script, empty the folder of its lens and run `--write` by hand: the step after the backup stops after 90 seconds, and all parts take longer.

## 5. The pass after each backup

`grow.py` keeps the files up to date (41). It writes no file again. It looks at what a file ends with, and appends what came since.

1. **The conversation.** The last line of a session's last part holds the ID of its record. The script looks for this ID from the end of the raw transcript, filters what stands after it, and appends the lines. If a compaction or a `/clear` stands there, the part ends and the next file begins.
2. **The lenses of a script.** Each goes on from its own last line in the same way: `files` from the call that its last line names, `runs` from the launches in the part, `commits` from the lines of the conversation. So a lens that fell behind catches up. `workers` gets the lines of the workers that ended since.
3. **When a part ends,** the hash of its file comes into the first line of its lenses. Only then is a lens's file written again, once. After that, nothing touches the part's files but the line of a worker that started in it and ends later.

**The order of a lens's lines** is the order in which they could first be known: a load stands where the call's result came, a worker where it ended. Otherwise a later record could belong before a line that stands there already.

**What spans the seam.** The script reads 100 records before it again. They give nothing new, but they tell whether an answer began there, and which call a late result belongs to. For a message that waited, it takes from the twelve hours before only what was put into the queue and what you wrote. Whether a comment was shown before, the files of the conversation tell.

**When a part is made anew** from the raw transcript, and the step's log says so:

- An answer goes on after its last line was written: then its tokens move to a later line.
- The file's date is not that of its last line, or the last line is not whole: somebody changed or cut the file. A checkout does the same to the dates.
- The last ID stands nowhere in the transcript.
- The harness wrote older records again, as after each restart until October.
- A container was rebuilt, and an older copy of the transcript was kept aside. Then the session is read from its start.

If the file then only lacks its end, the rest is appended. The pass looks at the last part of each session. A file of an older part that somebody changed shows in `--stale`, and a file of the conversation that is gone comes back.

**What git knew then stays.** A line of `files` names the text that `main` held when the line was written. If `main` later takes in a commit with an older date, or a branch moves on, a base that is made anew can name another version there. In everything else the two are the same.

**The proof** (m). `test_workbench.py` lets an invented transcript grow line by line and in larger steps, and after each step holds the files against what one pass over all gives. It also changes, cuts and deletes files, and writes old records again. Then the main session grew over its whole history, with its three rebuilds of the container:

- **Turn by turn,** as the hook does it, in 8,896 passes: no line that was written had to change.
- **At random moments,** in the middle of a turn, as when a worker's session ends meanwhile: in 217 of 2,642 passes an answer was not finished yet, and its part was made anew.
- In the end all files were the same, byte for byte, as those of one pass. `workers` was tested on its own, with 518 transcripts of two days, in 166 passes: 573 lines, the same as from one pass, and none ever changed.

**The time** (m): a pass after a turn takes 0.6 s. It took 2.1 to 2.7 s when it wrote the open part anew, with its page and three lenses.

**`flow` grows by a step of its own,** and the pass after a backup does not know it while it is on trial. Each question first takes in what came since: it looks at the size of all 14,900 transcripts, reads what is new in them, and appends to the index and to the lens. That takes 0.3 s without news and about 1 s after a turn, and 5 s after half an hour in which 300 workers ran (m). While the backup works, the question is answered from what is there, and says so. Once the lens is permanent, the runner has to call this, after `workbench.py --write` and under the same lock:

    python3 .claude/skills/coordinator/scripts/flow.py --grow held

A new container has the lens from the branch, but not the index. `flow.py --build` makes both anew from all transcripts, in eight minutes, or 17 beside a full machine, and is to run in the background.

**Its size** (m, 31 December): 963,000 joints, 166 MB in the files of the lens and 21 MB packed, as git would keep them. The index takes 1.3 GB, and a copy of the first container's transcripts 0.3 GB, since the index points into files. Three quarters of the lines are what workers read or found by a search.

## 6. Stage 3: the outputs

| Command | Gives |
|---|---|
| `workbench.py FROM TO`, `--who`, `--short`, `--grep` | the conversation, for a span or whole, with the work or without (24) |
| `--parts` | the parts in order: start, end, how each opened, the tokens before, the part before (25) |
| `--at`, `--state`, `--sum` | the numbers at a moment and for a span (26) |
| `--hand` | what had come into the context, and how near a piece of knowledge was (27) |
| `--commit` | from a commit to the talk that names it; from a moment to the state of `main` |
| `--share` | a part for a blind reader (34) |
| `--page` | a part as a page to read on a phone (24); it is not stored |
| `--take` | lenses joined with the conversation, by ID and in order of time |
| `--rows` | the lines themselves, for `jq` |
| `--calls`, `--raw`, `--inside`, `--brief`, `--report` | what only the raw transcripts hold |
| `--stale` | the lenses whose ground has changed |
| `--origin` | of a sentence: who first typed it, on whose order, from which words, and each later place that took it over, changed or dropped it |
| `--agent` | of a worker or a run: what it was told and by whom, what it had in hand, what it wrote, and where that went |
| `--touched` | of a file or a commit: who wrote it, and who read it afterwards |
| `--up`, `--down` | from words, a record, an agent, a file or a commit to the curator's message at the top, or on to those who received it |

**The life of a sentence** (`--origin`). The sentence is looked up as it stands. Then the script goes up: the commit that brought it in took other words out, and the ones most like it are its older wording. It goes down in the same way. So each wording gets a part of its own, with its writer, the chain of launches up to the curator's message, the commits, the briefs that carried it, and whether the coordinator told him in these words. What a script cannot tell:

- **Whether he was told in other words.** The answer covers the same words only. A file that the chat linked to counts as not told.
- **Why somebody wrote a sentence.** The nearest words that the writer had in hand are named, with the share of the words that they hold. Below 60 in 100 it is mostly chance.
- **An older wording that shares too few words.** It shows as a new sentence.
- **Which message of the curator's stood behind a launch.** The last one before it is named, by the time alone. Since 22 December the harness copies his last messages to each new worker, and the answer says when that one was among them.
- **Who launched a headless session.** No field tells it, so the shell call that ran when it began is named.
- **What a program wrote or read by itself.** The index has the command, and what the program printed, but not its files.

**From a file to the contexts that held it:** `grep -l '"file": "explorations/coordinator/POSITIONS.md"' files/*`. The names of the hits are the contexts.

**How near a piece of knowledge was** (27). `--hand MOMENT PIECE` takes an entry of the record, a file, or words, and says one of these:

- **in the context,** or perhaps, where only a cut part of the lines came;
- **the index led to it:** `INDEX.md` at that commit names the file, or it is a file of the record or a skill, where the search tool finds the entry;
- **in the repository,** and nothing led to it;
- **only in the conversation:** a message had said it, and no commit held it;
- **nobody knew it yet.**

If the context before had read it, and the compaction then closed that context, the answer names that call too. The case of the equals sign, 23 December, 19:07, comes out so (m): the rule (P-165) was in the context, read at 18:13. That it had landed (item 715 of the review queue) was not, but the index led to it, and at 19:06 another line of the same file was read.

Whether a text that was read was also used, only a reader can say.

## 7. Outside the lenses

- **The vocabulary of the topic map:** one file for the project, each term with what it means (22).
- **The memory of the project** (23) is a text on `main`, whose lines name the topics that they rest on.
- **A study's plan, prompts, scripts and report** stay on `main`, in its folder here.

## 8. The levels above, not built

- **`episodes`:** each line a stretch, with what was wanted, done, reached and left open. A stretch may end at a call, so that a long piece of work can be split (21).
- **`topics`:** each line an episode, its terms, and `about` with a kind: goes on from, overturns, answers. It is built on `episodes` and the terms.
- **The way back into the context** (29): the terms of the current talk give the topics, these the episodes, these the conversation. A cheap model drops what does not matter, and a clone of the coordinator thinks with the rest.
- **For you, while we talk** (30 to 33): where a thread began is a walk along `about`. Promises, defaults and open work are lines of `episodes` with their state, `open` or closed by which record.

## 9. The test of the base

`test_workbench.py` runs on invented transcripts. With the path of `workbench/`, it also makes the numbers of earlier studies again, and holds the conversation against the raw transcripts beside it. Run it so at each change of a script, since the harness changes its form without a word: a new order of fields made an older reader skip 466 of 499 messages.

- **The light boot of 16 November:** 605 messages in its span, the study's own number. The base splits messages that arrived joined, and so shows 618.
- **Where a batch's tokens go** (`labor.md`): 7,720,668 and 6,883,532 tokens of the workers of two runs, and 36.7% for the rung workers.
- **How FACTS regrew:** 90,179 and 427,301 characters, from git alone.
- **The clones of 22 to 24 December:** 46, with 329 answers.
- **Nothing is lost at a border.** 16 parts cross from one raw file into the next, two of them from an older copy into the next one, and each is whole. No record of ours stands twice or in no raw file, and no message, text or call is missing. In the raw records, 6 name a parent that stands nowhere, all 6 of them compactions; the filter adds no such break.
- **`test_flow.py`** does the same for the lens `flow`: an invented chain from a message of the curator's over two workers, a clone, a run and a headless session, grown minute by minute, gives the same lens and index as at once. With `--known` it asks the real index what was found by hand in the last week of December 2026.
- **Ten `jq` queries** give the same on the raw records and on ours. For your messages, the raw side needs a test of `origin`, since the harness's words stand there too. The tokens of an answer stand in each of its raw records, so a sum has to take the last one.

## 10. The steps to build it

| Step | What | State |
|---|---|---|
| 1 | The filter, the names, the dates; the old folders go | done. `--at` and `--sum` give what they gave before; the texts are the same, without notices, reports and events |
| 2 | `files`, `commits`, `runs`; the cases in `--hand` | done. The case of the equals sign is sorted |
| 3 | `--take`, `--put`, `--stale`; the two studies store lenses | done. A made-up lens was put, joined, found stale and removed, and nothing else had changed |
| 4 | The step after each backup, for the conversation and the permanent lenses of a script | switched on, 24 December. It appends what is new (section 5). Broken on purpose, and hanging, it did not keep the next backup from its push |
| 5 | The pilots, once the inventory of the curator's points is clean (37) | run on 24 December but for the steps with tools: `failures/PILOT.md`, `understudy/PILOT.md` |
| Later | The workers' files; `episodes` on the contexts that the pilots have read, tested against the 28 questions; then `topics`; then the way back into the context | |

The base got its first form on that day too, with stored pages and with lenses that each pass wrote again. This line brings it into the form that the step appends to, once `grow.py` stands on `main`. It makes the four lenses anew and drops the pages. The conversation and the lenses of the studies stay. It holds the backup's lock for three to five minutes, so no study may be storing a lens then.

    cd /home/user/fortress-transcripts-blinded && flock .backup.lock bash -c 'rm -rf workbench/{files,commits,runs,workers} workbench/conversation/*.md .backup.workbench && python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py --write . && git add -A workbench/ && git commit -q -m "The workbench in the form that the step after the backup appends to" -m "$(printf "Co-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB")" -- workbench/ && git push -q origin HEAD'

The step runs `scripts/backup.sh` of the backup's worktree, a copy of `explorations/coordinator/transcript-backup/backup.sh`. After a change there, this line puts it in place. `install` makes a new file, so a pass that runs is not disturbed. Then commit `scripts/` on the backup's branch by hand.

    cd /home/user/fortress-transcripts-blinded && flock .backup.lock install -m 755 /home/user/fortress/explorations/coordinator/transcript-backup/backup.sh scripts/backup.sh

## 11. What can wait

- The marks of earlier studies as lenses: 798 ties of message to text, the light boot's labels, 45 topics, 107 findings.
- A second session: its transcript has its own GUID, so its files lie in the same folders beside ours, on its own branch until the two are brought together (42).
- GitHub lists only 1,000 files of a folder. `conversation/` holds 257, one more with each compaction. A link to a file still opens it.

## 12. The practices of a study

**Brief a reader**
- Give the question, the words themselves and a glossary, never the expected answer or the coordinator's paraphrase. Two attempts to recover a lost design failed on that paraphrase.
- Give a form with one line for each item, and "?" where the text does not show it.
- Let the reader describe, and name no kind. Other workers sort.
- Take nothing that the coordinator says about its own conduct as evidence.

**Tune before the long run**
- Write the key of one stretch, what is really there, and keep it from the readers. Of 19 real problems, three readers found 17, 11 and 8.
- Try tiers and efforts on it.

**Check the finds**
- By `--check` or `--put`, which refuse a wrong ID or wrong words.
- By a second sorting, blind to the first: 55 of 66 agreed.
- By a sample of what was *not* found: 4 of 60 were corrections after all.

**Grade blind:** two graders that are not under test, and a key kept apart (`tools/record-test/`).

**Count honestly:** say what is counted, records or answers, tokens written or the last context. Give the sample's size, and the result without its worst day.

**Leave behind:** `REPORT.md` and the script that counts, in the study's folder; its lenses in `workbench/`; a script that a second study would need, in the skill's `scripts/`; one line in INDEX. Quote little, and nothing of health, home or others.
