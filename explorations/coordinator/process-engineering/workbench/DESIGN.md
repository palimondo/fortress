<!-- The design of the workbench for process engineering, 2026-12-24, second form, to REQUIREMENTS.md: one family of files for each transcript, named by its GUID and joined by the records' own IDs; what each file holds, with a line of each; the first line that says what a lens is built on; how a lens is made, checked and made again; the link from files to contexts; what stays outside the families; the steps to build it, each with its test; what can wait; the practices of a study. The first form, with three folders and marks on main, is in git before this one. -->

# The workbench: the design

`REQUIREMENTS.md` says what the workbench has to do; the numbers in brackets are its points. `STUDIES.md` lists the earlier studies. `README.md` says how a study starts. Numbers marked (m) were measured on 2026-12-24.

## 1. The idea in short

- **A transcript is the root.** Its file is named by its GUID, and nothing changes it.
- **Everything known about it is a file beside it,** with the same name and an ending of its own. Together they are its family.
- **Each such file is made by a step** that runs over the files below it and stores what it found, each line tied by ID to a record. That is a lens. The clean conversation is the first of them.
- **To use it, take the files that you need and join them by ID.** To add to it, write one more file. No step changes the file of another.

## 2. What the transcript gives us

- **Each record has an ID,** a random uuid. We refer to a record by the first twelve digits, `631d76d4-0faf`, an exact prefix. So one `grep` finds the record in the transcript and in every file of the family (8).
- **A compaction starts no new file.** It writes two records into the same transcript: the cut (`compact_boundary`), whose `logicalParentUuid` names the last record before it, and the summary. The live transcript holds 39 (m).
- **A `/clear` does start a new file, with a new GUID.** The cloud session's transcript then takes in all its records, with the same IDs, and the talk can go on in either. So one context can lie in two transcripts, but the session's transcript holds it whole: 11 of 11 since 30 November (m). That is where the 1% of lines with another GUID come from.
- **A process stop changes nothing:** the same transcript goes on.
- **A worker has a transcript of its own,** `GUID/subagents/agent-ID.jsonl`, or under its workflow run. A copy's opens with a line that names the record of ours from which it split.

## 3. The names

**A context** is the part between two cuts. **CUT** is the ID of the record that opened it: the compaction's cut, the `/clear`, or the first record. The file of a context lies beside the transcript, in the same folder of the branch `transcripts-blinded`:

    projects/-home-user-fortress/
      GUID.jsonl                      raw (a large one: GUID.jsonl.parts/)
      GUID.contexts.jsonl             its contexts, one line each
      GUID.CUT.conversation.jsonl     what was said, and the work between
      GUID.CUT.conversation.md        the same, to read and listen to
      GUID.CUT.tokens.jsonl           each answer of the model, and its tokens
      GUID.CUT.calls.jsonl            each call, and what the harness put in
      GUID.CUT.files.jsonl            which files came into the context
      GUID.CUT.<lens>.jsonl           what a study or a later step adds

- **GUID is the session's transcript,** the one that holds the context whole. A transcript that was taken in gets no family. `contexts.jsonl` names it.
- **A worker's family** has the same names, with `agent-ID` in place of GUID, beside its own transcript.
- **A lens name** is one word or several with `-`. A trial with three readers makes three lenses: `reading-sonnet-medium`, `reading-sonnet-high`, `reading-opus-low`. So they can be compared, and dropped, one by one.
- **Raw is known by its name:** a GUID, perhaps `.until-TIME`, then `.jsonl` or `.jsonl.parts`. Everything with a further part is ours. The backup deletes no file that it does not know (read in `backup_transcripts.py`), so the family is safe beside it.
- **One file for a context, not one for a transcript,** since each turn then writes small files only, and a context that has ended never changes again (4).

## 4. The lines

**The first line of every file says what it is:**

    {"lens": "files", "of": "fe616d40-a9c6-56d7-9da1-7168a172765d", "cut": "6359723c-6400",
     "on": {"calls": "9c1f…"}, "by": "workbench.py@6553ef9ff7", "made": "2026-12-24T12:40Z"}

- **`on`** names the files that it was built on, each with its git hash. If a file below has another hash now, the lens is stale. `workbench.py --stale` lists these.
- **`by`** is the script and its commit, or the model, its effort and the prompt's path and commit.

**Every other line starts with the ID of the record that it is about:**

    {"id": "631d76d4-0faf", …}                          about one record
    {"id": "631d76d4-0faf", "to": "8b475cf7-5178", …}   about a stretch, both ends in it

- `words`: the exact words that are meant, if it is not the whole message; `nth`, if they occur more than once.
- `about`: the IDs of other records, in any transcript, since an ID occurs once in all of them.
- `kind`, and what else the lens needs.
- Several lines can have one ID. To point to a line of a lens: `failures:631d76d4-0faf`, or `failures:631d76d4-0faf.2`.

**What the files of the script hold:**

| File | One line for | With |
|---|---|---|
| `contexts` | a context | its cut, how it opened, the summary's ID, the context before it (also in another transcript), its last record, the transcripts that hold parts of it, the records left out by kind |
| `conversation` | a message, or a stretch of work | whose, sent and read when, how (typed, queued, page), the text; the descriptions of the calls |
| `tokens` | an answer of the model | input, written, cached, output, model, effort, why it stopped |
| `calls` | a call, or a thing that the harness put in | its answer, tool, description, input, size of the result, time, failure, the worker that it started |
| `files` | a file that a call touched | section 6 |

**Tokens stand on the answer, not on the call.** In the live session (m), 1,980 of 8,372 answers made no call and 839 made several. Summed over calls, 32.6M written tokens become 41.9M. Each call names its answer. The answer's row says why it stopped: without that, the output count is only a snapshot.

**No derived number is stored** (12). A script works out how full the context was, what a stretch cost, how many turns until something.

**A study still fetches from the raw transcripts** what a call printed, what an edit wrote, the text of a brief, a report or a summary, and the calls inside a worker. The model's reasoning stands nowhere.

## 5. A lens from its making to its end

1. **Take.** `workbench.py --take conversation,files CUT` prints the layers of a context joined, in order of time. `--share` prints the same for a reader who must not be swayed: no date, model, effort or size, and no line of another study (20).
2. **Make.** A script or a reader answers with lines. A reader never writes a file.
3. **Put.** `workbench.py --put NAME LINES` checks them and writes them into the families. It refuses an ID that does not exist, words that do not stand there, and a file that another step makes. It adds the first line.
4. **Use.** Lenses join by ID, with `grep` and `jq` or with `--take`.
5. **Make again.** The same step runs again and replaces its file. Git keeps the one before. A lens that a model made can't be made again the same, so it is never replaced by the way, only on purpose.
6. **Remove.** Delete `*.NAME.jsonl`. Nothing else changes (9).

**Nothing is changed in silence.** Only ended contexts get the lens of a model. The files of the script for the open context are written anew after each turn.

**Two that write take turns:** the step after the backup and `--put` hold the backup's lock.

## 6. The link from files to contexts (10, 11)

    {"id": "5936352a-ef46", "file": "explorations/coordinator/POSITIONS.md", "version": "9f2c…",
     "part": "1-122", "how": "read", "entries": ["P-7", "P-8"]}

- **`how`:** read, loaded (a skill), given (by the harness), searched (only hits came back), listed (only names), written.
- **`version`** is git's hash of the file's text at that moment, from the history of `main`. One pass over that history takes 1.4 seconds (m). If the file differed from `main`, or lay in another worktree, it is empty and the worktree is named.
- **`part`** says which lines came back, and `cut` that the harness showed only the beginning. Above 30,000 characters the model sees about 2,000 and a path. That happened 48 times in the live session (m).
- **From a moment to what was in hand:** the lines of the context up to that record. **From a file to the contexts that held it:** `grep -l '"file": "…/POSITIONS.md"' *.files.jsonl`. The names of the hits are the contexts.
- **The four cases:** in the context (this lens); in the index (`INDEX.md` at that commit names the file, or the search tool finds the entry); in the repository (git at that commit); not known (no commit and no message before). `--hand` gives the first today. The other three are git and a search, to be added to it.
- **Limits:** a file that a program opens by itself shows only as `named`. Whether a text that was read was also used, only a reader can say.

## 7. Outside the families

- **`projects/-home-user-fortress/topics.terms.jsonl`:** the vocabulary of the topic map, one for the project, each term with what it means (6).
- **The memory of the project** (7) is a text on `main`, whose lines name the topics that they rest on.
- **A study's plan, prompts, scripts and report** stay on `main`, in its folder here. Its lenses lie in the families.

## 8. The levels above

- **`episodes`:** each line a stretch, with what was wanted, done, reached and left open. It is built on `conversation` and `calls`. A stretch may end at a call, so that a long piece of work can be split (5).
- **`topics`:** each line an episode, its terms, and `about` with a kind: goes on from, overturns, answers. It is built on `episodes` and the terms.
- **The way back into the context** (15): the terms of the current talk give the topics, these the episodes, these the conversation. A cheap model drops what does not matter, and a copy of the coordinator thinks with the rest.
- **For the curator** (16 to 19): where a thread began is a walk along `about`. Promises, defaults and open work are lines of `episodes` with their state, `open` or closed by which record.

## 9. The test of the base: three earlier studies

- **The light boot of 16 November** (messages and judgements). Take the messages of its span, count them by the model that answered before each, sort those with a mark of blame, and set beside them the documents loaded since the boot. *Made again:* 605 messages (m), the study's own number. The base splits messages that arrived joined, and so shows 618. A study must say which it counts.
- **Where a batch's tokens go** (`labor.md`, workers only). Take the workers of the two runs and sum by the first word of the title, the role. *Made again:* 7,720,668 and 6,883,532 tokens, the study's 7.72M and 6.88M; rung workers 36.7%, as there (m). The kinds of work inside a worker were not tried.
- **How FACTS regrew** (the record). Take the sizes from git, then the commits, the briefs and the curator's words. *Made again:* 90,179 and 427,301 characters, the study's 90K and 427K (m). Git is the source here, and the base adds only the words.

**These numbers are run at each change of the script.** The harness changes its form without a word: a new order of fields made an older reader skip 466 of 499 messages.

## 10. The steps to build it

| Step | What | Met when |
|---|---|---|
| 1 | The names of section 3 and the first lines. The readers of `workbench.py` take the new names. `workbench/` goes from the branch | Every command of the help prints the same as before, for 20 questions; the numbers of section 9 stand; the IDs are unchanged |
| 2 | `files`, with version and the way back; the four cases in `--hand` | It sorts the case of the equals sign, 23 December, 19:07 |
| 3 | `--take`, `--put`, `--stale`; the two studies write lenses in place of `marks/`; `batches/` becomes the lens `runs` | A made-up lens is put, joined, found stale and removed, and nothing else has changed |
| 4 | The step after each backup is switched on | It is broken on purpose, and the next backup is pushed |
| 5 | The workers' families, 5,300 transcripts, once each when they end | `--raw`, `--check` and a lens reach a worker's record |

Steps 1 to 3 are one worker's work, in this order. Step 5 can run beside the studies.

**The pilots don't wait for them.** Their readers get prepared texts, which are made already, and the IDs in these stay the same. Only the putting of the results needs step 3.

**After the pilots:** `episodes` on the contexts that the pilots have read, tested against the 28 questions; then `topics`; then the way back into the context.

## 11. What can wait

- Who made a commit: joined by the time and the subject.
- The marks of earlier studies as lenses: 798 ties of message to text, the light boot's labels, 45 topics, 107 findings.
- A second session: its transcript has its own GUID, so its families lie beside ours, on its own branch until the two are brought together (26).
- GitHub lists only 1,000 files of a folder, and this one will hold about 1,600. A link to a file still opens it.

## 12. The practices of a study

**Brief a reader**
- Give the question, the words themselves and a glossary, never the expected answer or the coordinator's paraphrase. Two attempts to recover a lost design failed on that paraphrase.
- Give a form with one line for each item, and "?" where the text does not show it.
- Let the reader describe, and name no kind. Other workers sort.
- Take nothing that the coordinator says about its own conduct as evidence.

**Tune before the long run **
- Write the key of one stretch, what is really there, and keep it from the readers. Of 19 real problems, three readers found 17, 11 and 8.
- Try tiers and efforts on it.

**Check the marks**
- By `--put`, which refuses a wrong ID or wrong words.
- By a second sorting, blind to the first: 55 of 66 agreed.
- By a sample of what was *not* marked: 4 of 60 were corrections after all.

**Grade blind:** two graders that are not under test, and a key kept apart (`tools/record-test/`).

**Count honestly:** say what is counted, records or answers, tokens written or the last context. Give the sample's size, and the result without its worst day.

**Leave behind:** `REPORT.md` and the script that counts, in the study's folder; its lenses in the families; a script that a second study would need, in the skill's `scripts/`; one line in INDEX. Quote little, and nothing of health, home or others.
