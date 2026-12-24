<!-- The design of the workbench for process engineering, checked on 2026-12-24 against the earlier studies and against REQUIREMENTS.md: what the base covers, what it misses, what nobody needs, three studies tried on it with a number of each made again, the form of a mark, what must be right from the first day, what can wait, and how a study is done. -->

# The workbench: the design, checked against the earlier studies

`REQUIREMENTS.md` holds the requirements, W-1 to W-33. `STUDIES.md` lists the earlier studies and what each needed. `README.md` says how to start one. Numbers marked (m) were measured for this check on 2026-12-24.

## 1. The answer

The base fits. It gives the studies of the conversation nearly all that they took out by hand, and the studies of the batches their totals. Six changes make it whole:

1. **Marks are originals, not a layer to throw away.** A script makes the conversation and the rows again. Nothing makes a reader's judgement again. Marks are only added to, and kept like a source (W-11).
2. **A mark must point at more than a message** (W-12): at a part of one, a stretch, a call, a worker, a commit, an entry of the record, a file at a commit, or another mark.
3. **Tokens stand on the model's answer, not on the tool call** (W-8). One answer can make several calls, or none.
4. **Topics and connections are marks**, with kinds of their own. They need no fourth layer and no database (W-26, W-32).
5. **A worker's brief and report need a direct way** (W-18).
6. **A call must say what it brought into the context**, and so must the harness (W-33): section 5.

## 2. The layers

1. **Raw transcripts.** Live under `~/.claude/projects/`, backed up on the branches `transcripts-blinded` and `transcripts`. Not only the folder `-home-user-fortress`: 165 of the 406 sessions lie in folders of other worktrees and scratch (m).
2. **The base**, made by the coordinator skill's `scripts/workbench.py`. It holds what was measured, and nothing derived:
   - the conversation, one file for each context;
   - a row for each answer of the model, and one for each tool call;
   - a row for each worker.
3. **Marks**, one file for each round of a study.

The base and the marks lie in `workbench/` on the backup branch. A script works out the rest: how full the context was, what a stretch cost, how many turns until something, and the readable text.

## 3. What the studies need, against the design

The letters are those of `STUDIES.md`.

| Need | Covered? |
|---|---|
| **C** the words, with speaker and time | Yes. Each message that waited stands alone, with the time of sending and of reading |
| **P** comments on pages | Yes, 497 of them (m). Earlier studies collected them by hand or went without |
| **T** context and tokens of a moment | Yes, computed from the answers' rows |
| **K** the coordinator's calls | Yes: tool, description, documents named, sizes, seconds, failure, what it launched. The command's text is missing: section 5 |
| **W** a worker's totals and times | Yes, 5,620 workers, headless sessions among them (m) |
| **B** briefs and reports | Only the first words of a report. **Missing: `--brief WORKER` and `--report WORKER`**, which print them from the raw transcript |
| **w** calls inside a worker (W-18) | Not in the base, and rightly: the studies needed them for a few runs. **Missing: the same rows made on demand**, for a worker or a run |
| **J** a run's journal | In part, by the worker's title and run. **Missing: which run is which batch** (W-20), still kept by hand |
| **G** a skill or the record at a moment (W-19) | From git, by time. **Missing: `--file-at PATH TIME`**. It can't see uncommitted edits, or a worker's older base |
| **G** who made a commit (W-20) | **Missing.** The commits don't name the agent. A script can join them, by the time and the subject in the command |
| **M** judgements | The idea is there. **The form was missing**: section 6 |

**Tokens and sizes from the first day?**

- **For the conversation, yes.** The state of a moment is computed from them, and at least six studies needed them.
- **For the workers, only the sums.** One row each: launch, tier, effort, times, calls, four token sums, first and last context. Studies of waits, reading and waste need each call, and get it on demand.

**The row for each call.** The decision of this morning puts the four token numbers on a call's row. That would go wrong. In the live session (m), 1,980 of 8,372 answers made no call, and 839 made several. Those without a call wrote 5.5M of 32.6M tokens. A sum over call rows gives 41.9M. So the numbers belong in a row for each answer, and each call names its answer. The builder's version of 09:30 does this. Keep also why the answer stopped: without that field the output count is only a snapshot, as in 62 of 63 answers of one worker of climb batch 8 (m).

**What a study still fetches from the raw transcripts:**

- what a call printed, and what an edit wrote;
- the text of a brief, a report or a compaction's summary;
- everything inside a worker, call by call.

The model's reasoning stands nowhere.

**What nobody needs:**

- a stored table of facts or a stored readable text;
- a number for each context: a month missing from the backup came back on 23 December, and would have moved every number after it;
- a database: the largest study read 283,429 calls with a script;
- topics as a layer of their own.

## 4. Three studies tried on it

**A. The light boot of 16 November** (conversation and judgements).
1. Take the messages from 28 October 05:56 to 16 November 13:36.
2. Count them by the model that answered before each.
3. Find those with a mark of blame by a pattern, and sort them into kinds: marks.
4. Take the documents loaded since the boot from the calls' rows, and what each held then from git.
5. For the question on briefs, print the workers' briefs and make their rows on demand.

*Made again:* 605 messages (m), the study's own number; by model 403, 127 and 75 against 404, 127 and 74. The base splits messages that arrived joined, and so shows 618. A study must say which it counts.

**B. Where a batch's tokens go** (`labor.md`, workers only).
1. Take the workers of runs `wf_603242ca-111` and `wf_f747fd3e-9e4`.
2. Sum by the first word of the title, which is the role.
3. For the kinds of work, make the rows on demand, and sort the commands by the study's own script.

*Made again:* 21 agents with 7,720,668 tokens and 22 with 6,883,532, the study's 7.72M and 6.88M. Rung workers 36.7% of both, as there (m). The totals come from the builder's trial base, the shares from the raw files. Step 3 was not tried.

**C. How FACTS regrew** (the record).
1. Take the sizes at each commit from git.
2. Find who brought the text: commits, then briefs.
3. Search the conversation for the curator's words on it, and mark each rule.

*Made again:* 90,179 and 427,301 characters, the study's 90K and 427K (m). The base gives nothing for step 1, and should not: git is the source. Steps 2 and 3 were not tried.

**Smaller checks (m):** 46 copies in the span of the copy study; 683 records on Haiku in October, which are 325 answers.

**Keep these numbers as the base's test** (W-4), and run it at each change of the script. The harness changes its form without a word: one changed order of fields made an older reader skip 466 of 499 messages.

## 5. How near a piece of knowledge was (W-33)

Did it know, or could it have known? Most of the answer goes through the shell. In the live session (m), 365 calls used Read, but 3,143 of 5,231 shell commands named a file of the record or a skill, 974 of them several.

**The base stores three things for it**, all taken by script when it is made:

- **The command, as it was sent**, up to 2,000 characters. That is 2.5M characters for the live session (m). Which file a command read, searched, wrote or committed, and with which words, is a reading of it. So a script does that when asked, and a better rule needs no new base.
- **What came back**, on the call's row: the numbers that lead a printed line (`F-87`, `P-48`, `R-307`, items), and whether the result was cut. 510 queries of the record printed 16,700 such numbers (m).
- **A row for each thing that the harness put in**: a skill attached again after a compaction, a file, an instruction, a hook's text, with its size. No call shows these, and a skill comes back cut at 20,000 characters.

**A script works out the rest**, for a piece named by an entry's number, or by a file and words:

| How near | From |
|---|---|
| Not there yet, or only in the conversation | The first message, and the first commit, that hold it |
| In a file | Git: the file's text at the moment |
| Reachable by a list or a query | INDEX and the search tool, run on the commit of that moment |
| In the context, since when, whole or cut | The rows since the context opened |
| Gone with a compaction | The same rows of the contexts before, and the summary |

Its limits: it can't see uncommitted edits, or that a text was read and not used. If the words differed, a reader must find the place, and that is a mark. None of this was tried yet.

## 6. The form of a mark

One JSON object on a line (W-12):

    {"id": "failures.r1.17", "kind": "case",
     "at": [{"ref": "9498cfd2-ab10-4c1e", "ts": "2026-12-23T19:28:38Z", "words": "the first words"}],
     "to": [{"ref": "P-48"}], "values": {"cost": "two messages"},
     "by": "Sonnet, high, reader 3", "brief": "PATH@COMMIT", "over": null}

- **`at`** is what the mark is about, and **`to`** what it connects it with. A `ref` is an id of the base, `A..B` for a stretch, `worker:`, `run:`, `commit:`, `mark:`, `file:PATH@COMMIT#HEADING`, or an entry's number.
- **`words`** are copied exactly. For a part of a message they say which part: 634 messages held 1,001 points. A script checks them, so that a wrong pointer shows, and one that moved can be tied again.
- **`by` and `brief`** say who judged, on which tier and effort, by which text. In the light boot's study, the model under review had sorted the cases.
- **`over`** names the mark that this one replaces. No mark is changed or deleted.
- **`kind` and `values`** are the study's own. Shared kinds: `answers` (a message and the text that it answers), `topic`, `name` (run `wf_…` is run 2 of climb batch 44), and `pasted` (words in a message that are not the curator's).

**Pasted text (W-3).** Lines after ">" are quotes, and a script finds them. Nothing in the transcript tells any other pasted text: none of the 945 typed messages of the live session has a tag for it (m). So it is a mark, made where a study meets it.

**A blind share (W-13).** One command writes a stretch as text with ids and words alone: no time, model, effort, state or `/model` event, nothing after its end. The reader's marks carry the ids, and a script adds the rest afterwards. A text that names a model or a date still tells it. Search for such words first.

## 7. Right from the first day

The first four can't be changed later without breaking marks:

1. **The id (W-1).** Sixteen digits of the raw record's `uuid`, in place of the twelve of the trial base. Over 1.67M records, eight digits are shared 617 times and sixteen never. Twelve are shared twice, by reminders of the harness, which section 5 may give a row (m). The id names a raw record, so a call, its answer and its block of work can share one: a mark on one of them names the kind too, `call:9498cfd2-ab10-4c1e`. The script refuses two rows of one kind with one id.
2. **No mark names a file, a line or a number of a context.** Several studies pointed by line, and a resume repeats old lines further down.
3. **The rule that splits joined messages** (`.2`) and numbers a page's comments. If it changes, 118 messages and 497 comments change their ids. `words` is the safety line.
4. **The form of a mark**, above all `at`, `to` and `over`.
5. **The command, the numbers that came back and the harness's rows** (section 5). They can be added later from the raw transcripts, but the failure study needs them at its start.
6. **The raw backup stays whole.** Everything rests on it. One worker's transcript of October is in no copy, and its study's scripts are lost with it.

## 8. What can wait

- **Rows inside workers, on demand (W-18).** All 12.8 GB took 204 seconds at the lowest priority (m), so one run is quick.
- **Episodes, topics, connections (W-26 to W-30).** An episode is a mark on a stretch, with a title, a few sentences and its topic. A memory, a boot from episodes, and related places shown without a search read those marks.
- **The marks that exist:** 798 ties of message to text, the light boot's labels, 45 topics with 377 points, 107 findings, 75 runs with their batches. They point by line or time.
- **A second coordinating session (W-31).** Its files carry its own name, so two bases join without conflict. The script must then take a list of branches.
- **The base without the raw transcripts (W-23).** A clone of the backup branch without file contents took 0.6 seconds and 548 KB, and one small file came in 0.35 seconds (m). The base can be fetched the same way.

## 9. The practices (W-22)

Each comes from a study.

**Brief a reader**
- Give the question, the words themselves and a glossary, never the expected answer. Two attempts to recover a lost design failed on the coordinator's paraphrase.
- Give a form with one line for each item, and "?" where the text does not show it (`text-spirals-2026-12-23/evidence/FORM.md`).
- Let the reader describe, and name no kind. The kinds are formed from all the descriptions, and other workers sort.
- Take nothing that the coordinator says about its own conduct as evidence.
- Quote nothing of health, home or other people.

**Tune before the long run (W-21)**
- Have one stretch read with care, and write down what is really there: the key. The test of three readers had 19 real problems; they found 17, 11 and 8.
- Try tiers and efforts on that stretch. Then start the long run.

**Check the marks**
- By script: every quoted word stands in the text (`positions-audit/tools/hischeck.py`; 759 of 759 passages in the spirals' study).
- By a second sorting, blind to the first: 55 of 66 agreed on the kind.
- By a sample of what was *not* marked: 4 of 60 were corrections after all.

**Sort and grade blind**
- The material hides the model, the effort and the origin.
- Two graders that are not under test, and a key kept apart (`tools/record-test/`, `model-regression-test/`).

**Count honestly**
- Say what is counted: records or answers, tokens written or the last context. The harness's "tokens" of a run is the last context.
- Give the size of the sample, and the result without its worst day.

**Leave behind**
- a folder with `REPORT.md`: the question, the answer, the limits;
- the marks, and the script that counts from them, so that each number can be made again;
- a script that a second study would need, in the skill's `scripts/`. Four studies left theirs in scratch;
- one line in INDEX for the study.
