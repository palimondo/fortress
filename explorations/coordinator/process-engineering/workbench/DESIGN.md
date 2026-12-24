<!-- The design of the workbench for process engineering, 2026-12-24, checked against the earlier studies, REQUIREMENTS.md and Fable's review: the layers and where each lies, what the base covers and lacks, three studies tried on it with a number of each made again, how near a piece of knowledge was, the form of a mark, the blind share, the step behind the backup, the first version, what can't be changed later, what can wait, and how a study is done. -->

# The workbench: the design

`REQUIREMENTS.md` says in plain words what the workbench has to do. `evidence/requirements-list.md` holds the numbered requirements (W-1 and on). `STUDIES.md` lists the earlier studies and what each needed. `README.md` says how to start one. `evidence/fable-review.md` is the review that this text has taken in. Numbers marked (m) were measured on 2026-12-24.

## 1. The layers

1. **Raw transcripts.** Live under `~/.claude/projects/`, backed up on the branches `transcripts-blinded` and `transcripts`. 165 of the 406 sessions lie in folders of other worktrees and scratch (m).
2. **The base**, in `workbench/` on the backup branch. The coordinator skill's `scripts/workbench.py` makes it from the backup, never from the live files. It holds:
   - the conversation, one file for each context, as rows and as a page for a person;
   - a row for each answer of the model, each tool call, and each thing that the harness put in;
   - a row for each worker with its sums;
   - `sessions.json`, below.
3. **Marks**, in each study's own folder on `main`. They are originals. A script makes the base again; nothing makes a reader's judgement again (W-11).

Topics and connections are marks. They need no fourth layer.

**No derived number is stored** (W-8). A script works out how full the context was, what a stretch cost, how many turns until something. The page is a print of the rows, in Markdown, since GitHub does not wrap plain text on a phone. A link to `<page>.md#ID` opens at one message (W-24). It shows no model, effort or size of the context.

**A context is named by the id of the record that opened it** (W-1). The file's name puts the time in front, for the order. A mark names the id, never the file.

**Which sessions are coordinating** (W-3). The script decides, by a person's typed messages. It writes `sessions.json`: each coordinating session with the transcripts that belong to it, and each session with typed messages that it left out, with the reason. A list kept by hand would miss the next `/clear`, which starts a transcript of its own.

**Nothing is missing in silence** (W-4). The row that opens a context counts its records: read, not parsed, left out by kind.

## 2. What the studies need, against the base

The letters are those of `STUDIES.md`.

| Need | Covered? |
|---|---|
| **C** the words of both sides | Yes. Each message that waited stands alone, with the times of sending and reading |
| **P** comments on pages | Yes. All 404 reads of comments since October carry the harness's own id and the second for each comment (m): use both |
| **T** context and tokens of a moment | Yes, computed |
| **K** the coordinator's calls | Yes, with the command as sent |
| **W** a worker's totals and times | Yes: 5,620 rows, 2.4 MB. A normal pass takes 1.4 seconds with them, by the builder's measure |
| **B** briefs and reports | Yes: `--brief` and `--report`, from the raw transcript |
| **w** calls inside a worker (W-18) | Yes, on demand: `--inside`, for a worker or a run |
| **J** which run is which batch (W-20) | Yes, as marks: `batches/marks.jsonl` |
| **G** a skill or the record at a moment (W-19) | Yes: `--file-at PATH TIME`, from git. It can't see uncommitted edits |
| **G** who made a commit (W-20) | Later: joined by the time and the subject in the command |
| **M** judgements | Section 5 |

**Tokens stand on the answer, not on the call.** In the live session (m), 1,980 of 8,372 answers made no call and 839 made several. Summed over calls, 32.6M written tokens become 41.9M. Each call names its answer. The answer's row says why it stopped: without that, the output count is only a snapshot.

**A study still fetches from the raw transcripts** what a call printed, what an edit wrote, the text of a brief, a report or a summary, and the calls inside a worker. The model's reasoning stands nowhere.

## 3. Three studies tried on it

- **The light boot of 16 November** (messages and judgements). Take the messages of its span, count them by the model that answered before each, sort those with a mark of blame, and set beside them the documents loaded since the boot. *Made again:* 605 messages (m), the study's own number. The base splits messages that arrived joined, and so shows 618. A study must say which it counts.
- **Where a batch's tokens go** (`labor.md`, workers only). Take the workers of the two runs and sum by the first word of the title, the role. *Made again:* 7,720,668 and 6,883,532 tokens, the study's 7.72M and 6.88M; rung workers 36.7%, as there (m). The kinds of work inside a worker were not tried.
- **How FACTS regrew** (the record). Take the sizes from git, then the commits, the briefs and the curator's words. *Made again:* 90,179 and 427,301 characters, the study's 90K and 427K (m). Git is the source here, and the base adds only the words.

**These numbers are the base's test** (W-4), run at each change of the script. The harness changes its form without a word: a new order of fields made an older reader skip 466 of 499 messages.

## 4. How near a piece of knowledge was (W-33)

Most reading goes through the shell. In the live session (m), 365 calls used Read, but 3,143 of 5,231 shell commands named a file of the record or a skill, 974 of them several.

**The base stores what this needs:**

- **The command as sent**, up to 2,000 characters. What it read, searched, wrote or committed is a reading of it, made when asked, so a better rule needs no new base. Don't cut this for size.
- **What came back:** the result's size as the model saw it, whether it was cut, and the path where the harness saved the rest. The numbers of the entries that lead a printed line (`F-87`, `R-307`) are stored too.
- **What the harness put in:** a skill attached again after a compaction, a file, an instruction, a hook's text, with its size.

**The saved results matter.** Above 30,000 characters the model sees about 2,000 and a path. That happened 48 times in the live session, 36 of them on the record (m). At the boot of 06:36 today, three commands that should print the decisions showed only their beginnings, and the coordinator then read them with Read. Without the cut, the base would say that they were in the context. A later call that names the saved path belongs to the first one.

`--hand ID` lists what stood in the context by then. **The rest of the table is still to be built**, for a piece named by an entry's number, or by a file and words:

| How near | From |
|---|---|
| Not there yet, or only in the conversation | The first message, and the first commit, that hold it |
| In a file | The file's text at the moment, from git |
| Reachable by a list or a query | INDEX and the search tool, run on that commit |
| In the context, since when, whole or cut | The rows since the context opened |
| Gone with a compaction | The rows of the contexts before, and the summary |

That a text was read and not used, it can't see. If the words differed, a reader must find the place, and that is a mark.

## 5. The form of a mark (W-12)

One JSON object on a line:

    {"id": "failures.r1.17", "kind": "case", "made": "2026-12-27T10:02Z",
     "at": [{"ref": "9498cfd2-ab10", "ts": "2026-12-23T19:28:38Z", "words": "the first words", "nth": 2}],
     "to": [{"ref": "P-48"}], "values": {"cost": "two messages"},
     "by": "Sonnet, high, reader 3", "brief": "PATH@COMMIT", "over": null}

- **`at`** is what the mark is about, **`to`** what it is tied to, and **`kind`** the one relation between them. Two relations are two marks.
- **A `ref`** is an id of the base with all its twelve digits, and `.2` where a record holds several messages; `A..B` for a stretch; or `call:`, `answer:`, `worker:`, `run:`, `commit:`, `mark:`, `file:PATH@COMMIT#HEADING`, or an entry's number. A worker is named by its agent id, a headless one by its session's id.
- **A stretch lies inside one context,** in the base's order. An episode over a compaction is a list of stretches in `at`.
- **`words`** are copied exactly, only from a message. They say which part, and let a script see that a pointer is wrong. `nth` counts, if the words occur more than once. A block of work is named by its id alone, since its line is the script's text.
- **`ts`** is the time of sending for the curator's messages, and the record's time for all else.
- **`over`** names the mark that this one replaces. No mark is changed or deleted, also a wrong one: it shows what that reader found.
- **Shared kinds:** `answers`, `topic`, `name`, `pasted`. More are only added. A `topic` holds a term and its list, `"terms": "PATH@COMMIT"` (W-34).

**Pasted text (W-3).** Lines after ">" are quotes, and a script finds them. Nothing else marks a pasted text, so where a study meets one, it is a mark.

## 6. The blind share (W-13)

One command writes a stretch or a context for a reader: the ids, the words, the work, and the time since the context opened. It shows no date, model, effort or size, and no `/model` event. It warns of words that tell a date or a model. It refuses a context that has not ended. A study gives its readers this text and no other. The plain print also reads the conversation that still goes on (W-34).

## 7. The step behind the backup (W-16)

The step runs as a process of its own, after the backup's push, with a limit of time. It commits only `workbench/`. The backup ignores how it ends. Both run under the backup's lock, one after the other, since two writers at one git index block each other. It writes each file beside its place and then renames it. Test: break the step on purpose, and see the next backup pushed.

## 8. The first version

Built on the branch `wip/transcript-tool`. Only the step of section 7 is not armed.

1. The base of section 1, with ids of twelve digits.
2. The commands: print, `--raw`, `--at`, the sums, the blind share, and `--check MARKS`.
3. `--check` refuses a `ref` that does not resolve, `words` that do not stand there, two marks with one id, and a missing `made`, `by` or `brief`.
4. The numbers of section 3 as a test.
5. The step of section 7.
6. The first file of marks, `batches/marks.jsonl` in this folder: kind `name`, 75 runs of batches and 38 landings, by `make.py` beside it. The two runs of climb batch 44 are not in its sources, and have no mark yet.
7. The skills' pointers to the script: `coordinator` in `references/analysis.md`, "Finding out what happened", and `references/delegating.md`, its lines on scouts and transcripts; `cloud-container` in `references/container-loss.md`, "Reading another session's transcript".

## 9. What can't be changed later

- **The id:** the first twelve digits of the record's own uuid, with its dash, as `631d76d4-0faf`. It is an exact prefix of the uuid, so one search finds the record in the raw transcript, in the base and in the marks. The curator chose it (`806c0bd8-ab6a`). Random uuids share at most ten digits over 1,677,033 records (m). Only the platform's notices about GitHub share more, up to thirteen, and none of them is a row. The curator's messages have had uuids of version 8 since 15 December. In the base, no two records share more than eight digits (m). If two ever share twelve, the script stops. A session is named by twelve digits too. The first eight are only for a question to the script, never for a file. An answer, its call and its block can come from one record, so a mark on one names the kind too.
- **The rule that splits joined messages** (`.2`).
- **The form of a mark**, its shared kinds, and which time it takes.
- **The folder of the base**, once a text cites it.
- **The raw backup stays whole.** One worker's transcript of October is in no copy, and its study's scripts are lost with it.

## 10. What can wait

- The table of section 4, and who made a commit.
- Episodes and topics, after the first two studies. The questions of `QUESTIONS.md` test them.
- The marks that exist: 798 ties of message to text, the light boot's labels, 45 topics, 107 findings.
- A second coordinating session (W-31): its files carry its own name, and the script takes a list of branches.
- Fetching the base alone (W-23): a clone of the branch without file contents took 0.6 seconds (m).

## 11. The practices (W-22)

**Brief a reader**
- Give the question, the words themselves and a glossary, never the expected answer or the coordinator's paraphrase. Two attempts to recover a lost design failed on that paraphrase.
- Give a form with one line for each item, and "?" where the text does not show it.
- Let the reader describe, and name no kind. Other workers sort.
- Take nothing that the coordinator says about its own conduct as evidence.

**Tune before the long run (W-21)**
- Write the key of one stretch, what is really there, and keep it from the readers. Of 19 real problems, three readers found 17, 11 and 8.
- Try tiers and efforts on it.

**Check the marks**
- By `--check`.
- By a second sorting, blind to the first: 55 of 66 agreed.
- By a sample of what was *not* marked: 4 of 60 were corrections after all.

**Grade blind:** two graders that are not under test, and a key kept apart (`tools/record-test/`).

**Count honestly:** say what is counted, records or answers, tokens written or the last context. Give the sample's size, and the result without its worst day.

**Leave behind:** `REPORT.md`, the marks and the script that counts from them, in the study's folder; a script that a second study would need, in the skill's `scripts/`; one line in INDEX. Quote little, and nothing of health, home or others.
