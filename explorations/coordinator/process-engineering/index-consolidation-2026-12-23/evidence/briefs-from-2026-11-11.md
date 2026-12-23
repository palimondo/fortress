<!-- Evidence of the index study, a scout's collection of 2026-12-23: for each group of INDEX lines whose files date from 2026-11-11 to 2026-12-23, who added each file and line, what the worker's brief said about its report, what skill the worker had read, whether a gathering report was announced, and what the coordinator had loaded. It judges nothing. -->

# What the briefs said about reports, 2026-11-11 to 2026-12-23

31 groups, 237 files (each a line of INDEX.md at `8325b03c80`). 229 of the files come from 208 workers and sessions, and the brief of each of these was found. The coordinator wrote 7 files itself and 1 is the curator's upload: those have no brief.

## How to read it

- **Scope.** Each folder below `explorations/` with three or more such lines, and each family of one name stem in `explorations/reviews/` and `explorations/coordinator/`, pairs included. Two pairs that share the end of a name, not its start, are added. Not covered: files that share a topic but no folder or stem.
- **C** is the coordinating session `fe616d40-a9c6-56d7-9da1-7168a172765d`. Times are UTC, month-day. A worker's transcript is `subagents/agent-<id>.jsonl` under C's folder; a headless session's is `<id>….jsonl`. Sources: the live folder, the checkout `/home/user/fortress-transcripts-blinded`, and for C from 11-07 to 12-06 commit `e7b6ece3f9` of `origin/transcripts-blinded`.
- **Printing a brief.** An Agent-tool brief is the `prompt` of the `Agent` call in C at the time given. This prints it (give the time to the minute):

```
python3 - 2026-11-13T22:27 <<'EOF'
import glob,json,subprocess,sys
P='projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl'
def lines():
    for f in glob.glob('/root/.claude/'+P)+glob.glob('/home/user/fortress-transcripts-blinded/'+P+'.parts/*'): yield from open(f)
    for i in range(4): yield from subprocess.run(['git','-C','/home/user/fortress','show',f'e7b6ece3f9:{P}.parts/00{i}.jsonl'],capture_output=True,text=True).stdout.splitlines()
seen=set()
for l in lines():
    if sys.argv[1] in l and '"Agent"' in l:
        for b in json.loads(l)['message']['content']:
            if b.get('type')=='tool_use' and b['name']=='Agent' and b['id'] not in seen:
                seen.add(b['id']); print(b['input']['prompt'])
EOF
```

- **Quotes** stand between « » and are exact. Each is tagged: `where` (where the report goes), `INDEX`, `beside` (other reports or workers beside it), `together` (who reads or joins it), `evidence folder`. «brief file», «common brief» and «later message» say where the sentence stands.
- **How the sentences were picked.** A word filter ran over every sentence of the launch text, the brief file and common brief that the worker read, and later messages to the worker; I checked parts of its output by eye. It can pass over a sentence worded without its words, and it lets through some that only name a report to be read, or a file or worker near the report. "Nothing said" means that no sentence matched.
- **Models** by the record's names: the coordinator's is that of the message that holds the launch; the worker's, that of its first message.
- **Worker's skill** lists the parts that the worker loaded by the Skill tool or read with Read, `cat`, `sed` or `head`, in order; a part that it only searched is not listed. The labels after the arrow point at the texts below.
- **Coordinator then** gives the last reset of the coordinator's context before the launch (a compaction or a `/clear`), the boot after it, and whether `references/record.md`, which holds the rule on `evidence/` folders, was read since.

## The skill texts, one quote for each version

**Worker skill, `fortress-repo`.** No part of it, on any day of the period, says anything about `evidence/` folders (its `sources.md`, a list of sources that workers are told not to load, names such paths).
- **F1**, `SKILL.md`, "The record", from `ca492993f7` (10-07) on: «- `explorations/coordinator/INDEX.md`: one line for each note under `explorations/`.»
- **F2**, `references/records.md`; these lines stood unchanged from `9a9c30d954` (10-08 23:30) to 12-23:
  - «Your brief says where your report goes: a file that it names, your final message, or both. If it names no file, your report is your final message.»
  - «- Put new files of the work under `explorations/`. If you add a note directly in `explorations/` or `explorations/reviews/`, add its line to INDEX: ``- `PATH`: `` and the first sentence of the note's header comment.»
  - «- `$T 'index:WORDS'` prints the INDEX lines that hold the words. Run it to find the notes on a topic.»
- **F3**, `references/exploring.md`, from `ca492993f7` on: «5. Before you write that something does not exist, search the record for it, INDEX included (`index:WORDS`).»

**Coordinator skill.** Some workers read parts of it.
- **C1a**, `SKILL.md` before `a0535eb9a8` (11-16 23:09): «- `INDEX.md`: one line for each note.» «2. Run `explorations/coordinator/check-index.sh`. Add an INDEX line for each note that it reports.»
- **C1b**, `SKILL.md` from `a0535eb9a8` to `ba5d9ad23c` (12-22 21:40), from then without its last four words: «- `INDEX.md`: one line for each note.» «7. Run `explorations/coordinator/check-index.sh | head -30`: it prints first the notes that lack an INDEX line. Add a line for each, without reading INDEX whole.»
- **C2**, `references/record.md`, "INDEX and the gap ledger", from `5427e7208f` (10-23 00:37) to 12-23:
  - «- Give each new note under `explorations/` one line in INDEX, from its header comment's first sentence.»
  - «- Put a run's working files in an `evidence/` folder beside its results file: its briefs, chunks and checks, and the worker reports that the results draw on. Move them there with `git mv` once the results are judged. Only the results file gets an INDEX line. `check-index.sh` skips evidence folders. Do not add a folder's name to its list to let the folder pass.»
- **C3**, `references/batch.md`, "The landing", step 4: «It brings FACTS, POSITIONS, INDEX, PLAN and the review queue in line with the landing.»
- `references/delegating.md`, on report files. Before 12-22 it says nothing of INDEX or `evidence/`; it is here because it bears on how many report files there are. Before 12-08 16:51 it had no rule on a report file.
  - **C4a**, `06a75965cd` (12-08 16:51): «- For an Agent-tool worker: its report in its final message. The harness refused such a worker's Write of `REPORT.md`: 'Subagents should return findings as text, not write report files'. Save the report where the record needs it.»; `979ac74797`, six minutes later: «- For an Agent-tool worker: its report in its final message, and no report file, also where the brief names a probes folder. The harness can refuse such a worker's Write of a report file: 'Subagents should return findings as text, not write report files'. You save the report where the record needs it.»
  - **C4b**, `a8bb299b2e` (12-08 20:40): «- A worker whose report the record keeps, such as a probe, an analysis or a review, writes the report to a file and commits it with its work. Its brief names the file, for a probe inside its `probes/` folder, and asks for a short version in the final message.»
  - **C4c**, `35815f5752` (12-08 21:14) on: «- A probe, an analysis or a review writes its report to a file and commits it with its work. Its brief names the file and asks for a short version in the final message. A probe's file goes in its `probes/` folder.»
  - **C4d**, `ba5d9ad23c` (12-22 21:40) on, added: «- A pointer to the research on file, found through INDEX. Do not restate it.»

## The groups at a glance

"Briefs" counts the workers and sessions. "Ordered": their briefs told them to add an INDEX line. "Forbade": told them to add none, or took the order back. "Silent": no sentence that orders or forbids one. Counted by a pattern over the sentences quoted below.

| # | Group (below `explorations/`) | Files | Briefs | Ordered | Forbade | Silent | A report that brings the group together |
|---|---|---|---|---|---|---|---|
| 1 | reviews/workflow-redesign-2026-12-23/ | 8 | 7 | 7 | 0 | 0 | announced by the coordinator: yes. Exists: yes, `REPORT.md`, after the brief of this collection was written. |
| 2 | reviews/jvm-name-collisions-2026-12-17/ | 11 | 10 | 0 | 0 | 10 | announced by the coordinator: yes, a ranked list. Exists: yes, `RANKED.md`. |
| 3 | reviews/architecture-debt-2026-12-22/ | 5 | 5 | 1 | 4 | 0 | announced by the coordinator: yes. Exists: yes, `RANKED.md`. |
| 4 | reviews/model-comparison/ | 3 | 2 | 2 | 0 | 0 | announced: the pilot's gradings side by side (exists, `blind-pilot-2026-11-18.md`); no report over the three files was announced or exists. |
| 5 | representation-design/ | 6 | 3 | 2 | 0 | 1 | announced: a rung table over documents 1 to 3 (exists, `00-rungs.md`) and a consistency review of four (exists, in `reviews/`); no one report of the documents was announced. |
| 6 | perf-probes/ | 13 | 13 | 8 | 1 | 4 | none announced and none exists for the folder as a whole; each file has its own brief. |
| 7 | run-c5/ (and run-c5/fable/) | 8 | 4 | 0 | 0 | 4 | no report over the files was announced or exists. |
| 8 | compile-ladder/plan-31/ | 3 | 3 | 3 | 0 | 0 | the batch record `coordinator/CLIMB-BATCH-31.md` is what the probes feed; no report of the three files was announced. |
| 9 | compile-ladder/plan-41/ | 4 | 4 | 0 | 0 | 4 | no report of the four probes was announced or exists; the batch record `coordinator/CLIMB-BATCH-41.md` was planned from them. |
| 10 | compile-ladder/ (the other plan and suite folders) | 9 | 9 | 8 | 0 | 1 | one file in each plan's folder; nothing announced. |
| 11 | coordinator/postmortem-2026-11-24-record-regrowth/ | 9 | 7 | 3 | 1 | 3 | `REPORT.md` is the report that brought the scouts' `evidence/` together; the later files are separate asks of the same day; no closing report over them was announced or exists. |
| 12 | process-engineering/week-review-2026-12-18/ | 9 | 8 | 0 | 0 | 8 | no combined report was announced or exists; two workers carried the six reports' findings into the record and PLAN (`CORRECTIONS-record.md`, `CORRECTIONS-plan.md`). |
| 13 | process-engineering/record-test/ | 7 | 2 | 2 | 0 | 0 | two dated test folders, each with its `README.md`; no report across the two dates was announced. |
| 14 | process-engineering/row-mentions-2026-12-02/ | 3 | 3 | 3 | 0 | 0 | no report of the three was announced or exists; the night's plan names no reader that joins them. |
| 15 | process-engineering/ (the other notes, flat and in one-off subfolders) | 44 | 41 | 26 | 1 | 14 | the folder's `README.md` gathered the study of 10-03 and was closed on 10-10; nothing that brings these later notes together was announced or exists. |
| 16 | family reviews/batch-NN-review | 27 | 27 | 27 | 0 | 0 | a series, one per batch; no report over them was announced or exists. |
| 17 | family reviews/export-rule-616* | 4 | 4 | 3 | 0 | 1 | yes: one evidence file was announced by the coordinator and exists (`export-rule-616-evidence-2026-12-06.md`); two more files came after it, one of which folded corrections back into it. |
| 18 | family reviews/items-* and harvest-items* | 8 | 8 | 5 | 0 | 3 | no report file over them was announced or exists; the outcomes went into the review queue and PLAN. |
| 19 | family reviews/run3-questions* | 2 | 2 | 1 | 0 | 1 | a report and its second read; no third file. |
| 20 | family reviews/sized-bounds* | 2 | 2 | 0 | 0 | 2 | two reads kept apart on purpose; no file joins them. |
| 21 | family reviews/representation-design* | 2 | 2 | 1 | 0 | 1 | two reviews nine days apart; nothing announced. |
| 22 | family reviews/array* | 5 | 5 | 2 | 0 | 3 | nothing announced that joins them; each file has its own brief. |
| 23 | family reviews/numeral* | 3 | 3 | 3 | 0 | 0 | nothing announced. |
| 24 | family reviews/c4-* | 2 | 2 | 1 | 0 | 1 | nothing announced. |
| 25 | family reviews/small-* | 2 | 2 | 1 | 0 | 1 | nothing announced. |
| 26 | family reviews/process-* | 2 | 2 | 1 | 0 | 1 | nothing announced. |
| 27 | family coordinator/CLIMB-BATCH-NN | 14 | 13 | 6 | 0 | 7 | a series of batch records; nothing that joins them was announced. |
| 28 | family coordinator/climb-batch-NN-review | 16 | 16 | 10 | 2 | 4 | a series of checks, one per record; nothing that joins them was announced. |
| 29 | family coordinator/*-docket | 2 | 2 | 1 | 0 | 1 | two dockets; the later one starts from the earlier. |
| 30 | suffix pair reviews/*-benchmarking-method | 2 | 2 | 1 | 0 | 1 | nothing announced. |
| 31 | suffix pair reviews/*-intent | 2 | 2 | 2 | 0 | 0 | nothing announced. |
| | all | 237 | 215 | 130 | 9 | 76 | |

A worker who wrote files of two groups counts in each.

The same briefs, each once, by the coordinator's model at the launch and the worker's:

| Coordinator | Worker | Briefs | Ordered | Forbade | Silent |
|---|---|---|---|---|---|
| Fable 5 | Fable 5.1 | 1 | 0 | 0 | 1 |
| Fable 5 | Opus 5.5 | 17 | 11 | 0 | 6 |
| Fable 5.2 | Fable 5.2 | 15 | 13 | 0 | 2 |
| Fable 5.2 | Opus 5.5 | 12 | 7 | 1 | 4 |
| Fable 5.2 | Sonnet 5.5 | 2 | 1 | 0 | 1 |
| Opus 5.5 | Fable 5 | 1 | 0 | 0 | 1 |
| Opus 5.5 | Fable 5.1 | 14 | 3 | 2 | 9 |
| Opus 5.5 | Fable 5.2 | 6 | 4 | 0 | 2 |
| Opus 5.5 | Opus 5.5 | 115 | 69 | 1 | 45 |
| Opus 5.5 | Sonnet 5.5 | 2 | 1 | 0 | 1 |
| Opus 5.6 | Opus 5.6 | 22 | 13 | 5 | 4 |
| not recorded | Opus 5.5 | 1 | 1 | 0 | 0 |

## 1. reviews/workflow-redesign-2026-12-23/ (8 files)

**A report that brings them together:** announced by the coordinator: yes. Exists: yes, `REPORT.md`, after the brief of this collection was written.
- State: at `8325b03c80` (04:34) the folder held 8 INDEX lines; `d10fdc8f8f` (04:43) moved 01 to 07 into `evidence/0N/` and left one line. The paths below are the older ones.
- The study's entry `README.md` (by the coordinator, added 03:45): «- `REPORT.md`, written last: the constraints of the design in one map, each with its reason and whether the reason still holds; what was decided with the curator, and why; what changed in the workflow, and what each change saved.»
- «- At the end, one report sets out the constraints, what we decided and why, and what each change saved.» (coordinator's reply, C 12-23 03:46:43)
- «**The last report is in, so the research is finished.** A worker is now writing all seven up as one report, starting with a page you can read on the phone.» (coordinator's reply, C 12-23 04:28:15)
- The curator's words, 03:44, sent on to the running workers (their blocks below quote the message): «[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time.»
- The gathering report: `reviews/workflow-redesign-2026-12-23/REPORT.md`, commit `2ba739112a` 12-23 04:42; brief: Agent call "One report from the workflow study", C 12-23 04:28:08; coordinator Opus 5.6 → worker Opus 5.6. Its sentences: «The curator, Pavol, wants one report in the end, "so that we don't have to go archeology next time".» «You write it: REPORT.md in that folder.» «Move, rename or delete nothing: the seven reports stay where they are until the coordinator says so; cite them by path.» «Give it no INDEX line: the index is being rearranged.»

#### `reviews/workflow-redesign-2026-12-23/README.md`
- added `2bcca76dd3` 12-23 03:45 by the coordinator; INDEX line in the same commit
- written by the coordinator itself: no brief. Its model then: Opus 5.6. Its skill then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.

#### `reviews/workflow-redesign-2026-12-23/06-first-changes-held.md`
- added `35b394cd33` 12-23 04:00 by this worker; INDEX line in the same commit
- brief: Agent call "Shorten the batch gate's tail" in C at 12-23 03:25:58, worker `a2832d286f35990a5`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «REPORT.»
  - [where] «Write it to explorations/reviews/batch-tail-parallel-2026-12-23.md with a Bash heredoc: the timeline of run 4's tail, what changed, the expected minutes and how sure each is, the proof, what was left out and why, and F's design.»
  - [where, INDEX] «Add its line to explorations/coordinator/INDEX.md, and one line to PLAN.md's list for the next planning (the section "Climb batch 42's content") that points to F's design.»
  - [where] «Your final message: at most 2,000 characters, with the letters landed, the minutes expected, and anything that the coordinator must do at the launch.»
  - [where] (later message 12-23 03:36) «Put the comparison above, with its script, into your report.»
  - [where] (later message 12-23 03:39) «Finish your report, now at explorations/reviews/workflow-redesign-2026-12-23/06-first-changes-held.md, and not at the earlier path: for each letter what it changes, what you checked in the code that it depends on, what you assumed and did not check, and what a proof would have to show; the comparison of the two library builds with its script; F's design on the simpler form.»
  - [INDEX] (later message 12-23 03:39) «Add its INDEX line, and no PLAN line.»
  - [where] (later message 12-23 03:39) «Give me those first in your final message, at most 2,000 characters.»
  - [where] (later message 12-23 03:45) «The study's folder now has a README.md and evidence/00-start/, which holds the comparison of the gate's two library builds with its script: cite it in your report instead of writing it again.»
  - [where, evidence folder] (later message 12-23 03:45) «If you have output that shows a hidden dependency, put the deciding lines into explorations/reviews/workflow-redesign-2026-12-23/evidence/06/ and commit it with your report.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/workflow-redesign-2026-12-23/07-builds-and-caches.md`
- added `7e5124e10c` 12-23 04:03 by this worker; INDEX line in the same commit
- brief: Agent call "Builds and caches across the workflow" in C at 12-23 03:41:43, worker `a9b714a3423dad4e9`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- read with it: the common brief research-common.md.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, worktrees, committing, gate, records, session, tests-running → saw F1, F2.
- the brief's sentences:
  - [where] «The report: explorations/reviews/workflow-redesign-2026-12-23/07-builds-and-caches.md.»
  - [where] (common brief) «THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter.»
  - [where, INDEX] (common brief) «Add its line to explorations/coordinator/INDEX.md.»
  - [where] (common brief) «Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/07/, committed with the report: the list of each slow build with its inputs, products and users, the log lines that give a cost where git does not hold them, and any script that you write to compare or count.»
- Nothing said on: other reports beside it.

#### `reviews/workflow-redesign-2026-12-23/02-the-gate.md`
- added `1c5d581f90` 12-23 04:09 by this worker; INDEX line in the same commit
- brief: Agent call "Why the gate is built as it is" in C at 12-23 03:39:58, worker `a3c7168ff77933c94`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- read with it: the common brief research-common.md.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, sources, tests-running; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «The report: explorations/reviews/workflow-redesign-2026-12-23/02-the-gate.md.»
  - [where] (common brief) «THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter.»
  - [where, INDEX] (common brief) «Add its line to explorations/coordinator/INDEX.md.»
  - [where] (common brief) «Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.»
  - [where] (later message 12-23 03:41) «In your report, name for each gate step the caches folders that it reads, writes and deletes, and which other step shares them, and leave their history and the copying techniques to that report.»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/02/, committed with the report: extracts of logs that git does not hold (tmp/gate-batch-*/ is deleted sooner or later), what each step reads and writes as a list, the cases in which one step alone turned red.»
- Nothing said on: other reports beside it.

#### `reviews/workflow-redesign-2026-12-23/03-around-the-gate.md`
- added `44edb103e0` 12-23 04:10 by this worker; INDEX line in the same commit
- brief: Agent call "Why the stages around the gate are so" in C at 12-23 03:40:06, worker `a6f8aca5b9d5d2a57`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- read with it: the common brief research-common.md.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, gate, session, committing; `coordinator`: batch, delegating, sources; `workflow-authoring`: SKILL; `cloud-container`: SKILL, stops, machine → saw F1, C3, C4c, C4d.
- the brief's sentences:
  - [where] «The report: explorations/reviews/workflow-redesign-2026-12-23/03-around-the-gate.md.»
  - [where] (common brief) «THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter.»
  - [where, INDEX] (common brief) «Add its line to explorations/coordinator/INDEX.md.»
  - [where] (common brief) «Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/03/, committed with the report: quoted messages with their times, the lines of run journals that show a resume or a killed stage, and the like, wherever git does not hold the source already.»
- Nothing said on: other reports beside it.

#### `reviews/workflow-redesign-2026-12-23/04-what-went-wrong.md`
- added `55c3e899d1` 12-23 04:11 by this worker; INDEX line in the same commit
- brief: Agent call "What went wrong in the workflow's runs" in C at 12-23 03:40:13, worker `a21d9a11d611e0d55`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- read with it: the common brief research-common.md.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, records, committing, gate, session, tests-running, worktrees, build-and-caches, sources; `cloud-container`: SKILL, machine, stops, container-loss, sources; `coordinator`: batch, delegating, sources → saw F1, F2, C3, C4c, C4d.
- the brief's sentences:
  - [where] «The report: explorations/reviews/workflow-redesign-2026-12-23/04-what-went-wrong.md.»
  - [where] (common brief) «THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter.»
  - [where, INDEX] (common brief) «Add its line to explorations/coordinator/INDEX.md.»
  - [where] (common brief) «Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/04/, committed with the report: one short file for each event, with the quoted messages and log lines that show it, their times, and the commit of its guard.»
  - [where, beside] (later message 12-23 04:01) «A finding for your report, measured now: `nice -n 19` has no effect between two agents' commands on this machine, since the kernel shares the processors by session.»
  - [beside] (later message 12-23 04:05) «On main and pushed, in the study's evidence/00-start/: documents.md, complete, with its part on failures; rules-of-the-workflow.md and rules-of-the-gate-and-builds.md, each rule with its source. 06-first-changes-held.md lists four defects of the workflow as it stands, and process-engineering/parallel-lanes-2026-12-22.md the eighteen programs killed when eight agents ran at once.»

#### `reviews/workflow-redesign-2026-12-23/01-words-and-choices.md`
- added `cfe804c2cf` 12-23 04:15 by this worker; INDEX line in the same commit
- brief: Agent call "Archaeology of the batch workflow's design" in C at 12-23 03:32:28, worker `a44386bfc8cf4e9a4`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, tests-running, sources, committing → saw F1.
- the brief's sentences:
  - [where] «You only read and write a report: start no build, suite or timing.»
  - [where, INDEX, beside] «Add its line to explorations/coordinator/INDEX.md, commit both by path and push, by the skill's committing part; other workers push to main too, so bring their commits in first.»
  - [where] «YOUR FINAL MESSAGE, at most 3,500 characters: the answer in plain words for him; the five or six moments that decided the shape, each with his quoted words and the choice made; who decided that step 7 runs one program at a time, and on what ground; each ask of his that was not carried out.»
  - [where] (later message 12-23 03:39) «The curator widened the question; your report becomes the first of a set that the workflow's redesign will rest on.»
  - [where] (later message 12-23 03:39) «Write the report to explorations/reviews/workflow-redesign-2026-12-23/01-words-and-choices.md, not at the earlier path.»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/01/, committed with the report: for you, every message of his on the workflow, whole where it is short and the passage where it is long, in order of time, each with its UTC time, its session, and the coordinator's answer in a line or two.»
  - [beside] (later message 12-23 03:50) «Three workers now make a catalogue of these sources and of the existing documents, in the study's evidence/00-start/.»
  - [beside] (later message 12-23 04:01) «Please begin each Bash call that runs a script or a git grep over the transcripts with `echo 19 > /proc/self/autogroup` (`nice` alone has no effect between two agents' commands here), tell your scouts the same, and run one such search at a time.»

#### `reviews/workflow-redesign-2026-12-23/05-where-the-time-went.md`
- added `3122fb694f` 12-23 04:26 by this worker; INDEX line in the same commit
- brief: Agent call "Each stage's time in every batch" in C at 12-23 03:40:19, worker `a85510088f4b19510`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- read with it: the common brief research-common.md.
- coordinator then: compaction 12-23 03:19; `coordinator` loaded at the boot 12-23 03:19; `references/record.md` read 12-23 03:19.
- worker's skill: `fortress-repo`: SKILL, sources → saw F1.
- the brief's sentences:
  - [beside] «Numbers go in a tab-separated file beside the report, times.tsv, with one line for each batch and step; the report's text gives few, each with its meaning.»
  - [where] «The report: explorations/reviews/workflow-redesign-2026-12-23/05-where-the-time-went.md.»
  - [where] (common brief) «THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter.»
  - [where, INDEX] (common brief) «Add its line to explorations/coordinator/INDEX.md.»
  - [where] (common brief) «Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.»
  - [INDEX] (common brief) «INDEX.base.md»
  - [INDEX] (common brief) «INDEX.both.md»
  - [INDEX] (common brief) «INDEX.mine.md»
  - [where, evidence folder, together] (later message 12-23 03:45) «The curator's words: "[Gather] inputs into evidence folders and produce a report at the end as well, so that we don't have to go archeology next time."»
  - [where, evidence folder, beside] (later message 12-23 03:45) «Put what your report rests on into explorations/reviews/workflow-redesign-2026-12-23/evidence/05/, committed with the report: the scripts that read the times out of the summaries, journals and transcripts, so that the next batch's times can be added by running them, and the raw lines that they read where git does not hold them. times.tsv stays beside the report.»
  - [where, beside] (later message 12-23 04:01) «A finding for your report, measured now: `nice -n 19` has no effect between two agents' commands on this machine, since the kernel shares the processors by session.»

## 2. reviews/jvm-name-collisions-2026-12-17/ (11 files)

**A report that brings them together:** announced by the coordinator: yes, a ranked list. Exists: yes, `RANKED.md`.
- The plan `README.md` (by the coordinator, 12-16 23:30): «2. As each report lands, one Opus verifier tries to refute each finding by its probe and the code, and ranks the survivors: wrong result, then crash, then bytes only; within each, nearest to microGPT and the representation work first. Its verdicts go in `<area>-verified.md`.»
- «3. The confirmed findings are packed into climb batch 42 as fix rungs where they edit no declaration that another rung edits; the rest get ledger rows for the next batch.»
- The brief of the worker that wrote `RANKED.md` (below): «**One ranked list**, deduplicated across the four areas, to `explorations/reviews/jvm-name-collisions-2026-12-17/RANKED.md`, plain short sentences, no tables: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first; each with its row number, what the program should do and on what ground (or that it is the curator's to decide, with the question in one line), and its rough size in rungs.»
- `SETTLED.md`, added after `RANKED.md`, is not in the plan.

#### `reviews/jvm-name-collisions-2026-12-17/README.md`
- added `abc2778730` 12-16 23:30 by the coordinator; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- written by the coordinator itself: no brief. Its model then: Opus 5.5. Its skill then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.

#### `reviews/jvm-name-collisions-2026-12-17/checker-handoff.md`
- added `f7a2751a93` 12-16 23:45 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Collision review: checker hand-off" in C at 12-16 23:30:06, worker `a1d07be30e67eab66`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file b3.md.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] (brief file) «**Report**, with Bash in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/checker-handoff.md`, plain short sentences, no tables: each site with file:line; its kind (wrong result, crash, bytes only, suspicion); the probe program's path (keep probes under `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`) and its output; whether microGPT's programs or the representation work could reach it.»
  - [where] (brief file) «Commit the report and the probes by named paths and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/jvm-name-collisions-2026-12-17/codegen-dispatch.md`
- added `64fb81acd3` 12-16 23:53 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Collision review: codegen dispatch" in C at 12-16 23:30:03, worker `a0d57ac3527a2aba0`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file b1.md.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, build-and-caches, worktrees, session, compiler, committing, records, tests-writing → saw F1, F2.
- the brief's sentences:
  - [where] (brief file) «**Report**, with Bash in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/codegen-dispatch.md`, plain short sentences, no tables: each site with file:line; its kind (wrong result, crash, bytes only, suspicion); the probe program's path (keep probes under `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`) and its output; whether microGPT's programs or the representation work could reach it.»
  - [where] (brief file) «Commit the report and the probes by named paths and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/jvm-name-collisions-2026-12-17/generated-names.md`
- added `82fbf3a617` 12-16 23:54 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Collision review: generated names" in C at 12-16 23:30:07, worker `ae95f2b0e6946467e`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file b4.md.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, tests-running → saw F1.
- the brief's sentences:
  - [where] (brief file) «**Report**, with Bash in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/generated-names.md`, plain short sentences, no tables: each site with file:line; its kind (wrong result, crash, bytes only, suspicion); the probe program's path (keep probes under `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`) and its output; whether microGPT's programs or the representation work could reach it.»
  - [where] (brief file) «Commit the report and the probes by named paths and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/jvm-name-collisions-2026-12-17/loader-runtime.md`
- added `333465d07d` 12-16 23:58 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Collision review: loader and runtime" in C at 12-16 23:30:05, worker `aaebbbfd73ce50e5c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file b2.md.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] (brief file) «**Report**, with Bash in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime.md`, plain short sentences, no tables: each site with file:line; its kind (wrong result, crash, bytes only, suspicion); the probe program's path (keep probes under `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`) and its output; whether microGPT's programs or the representation work could reach it.»
  - [where] (brief file) «Commit the report and the probes by named paths and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/jvm-name-collisions-2026-12-17/checker-handoff-verified.md`
- added `2156e00673` 12-16 23:58 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Verify area 3 collision findings" in C at 12-16 23:45:56, worker `a3562899b4f2d2e33`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records → saw F1, F2.
- the brief's sentences:
  - [together] «Then rank the confirmed ones: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first.»
  - [where] «Write the verdicts with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/checker-handoff-verified.md`, plain short sentences; commit by named path and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
  - [where] «End with the ranked list in your final message.»
- Nothing said on: an INDEX line; other reports beside it.

#### `reviews/jvm-name-collisions-2026-12-17/codegen-dispatch-verified.md`
- added `63cad56694` 12-17 00:05 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Verify area 1 collision findings" in C at 12-16 23:54:23, worker `a69aa5c1f3d8d69ed`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records → saw F1, F2.
- the brief's sentences:
  - [together] «Then rank the confirmed ones: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first.»
  - [where] «Write the verdicts with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/codegen-dispatch-verified.md`, plain short sentences; commit by named path and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
  - [where] «End with the ranked list in your final message.»
- Nothing said on: an INDEX line; other reports beside it.

#### `reviews/jvm-name-collisions-2026-12-17/generated-names-verified.md`
- added `4da8288703` 12-17 00:06 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Verify area 4 collision findings" in C at 12-16 23:54:57, worker `a6d53856236e796f2`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing → saw F1.
- the brief's sentences:
  - [together] «Then rank the confirmed ones: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first.»
  - [where] «Write the verdicts with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/generated-names-verified.md`; commit by named path and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it.

#### `reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md`
- added `2a995cfa23` 12-17 00:12 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Verify area 2 collision findings" in C at 12-16 23:59:18, worker `a28f3967eab9c2c0d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, interpreter → saw F1.
- the brief's sentences:
  - [together] «Then rank the confirmed ones: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first.»
  - [where] «Write the verdicts with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md`; commit by named path and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it.

#### `reviews/jvm-name-collisions-2026-12-17/RANKED.md`
- added `99bf8f96d5` 12-17 00:31 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "File rows and rank collision findings" in C at 12-17 00:13:25, worker `ae7038c2a422b5fcb`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, records, build-and-caches, committing → saw F1, F2.
- the brief's sentences:
  - [beside] «Read `explorations/reviews/jvm-name-collisions-2026-12-17/README.md` and the four verified files beside it: `checker-handoff-verified.md`, `codegen-dispatch-verified.md`, `generated-names-verified.md`, `loader-runtime-verified.md` (and the four reports they verify where you need the probe details).»
  - [beside] «For every finding the verifiers confirmed, write what they ask: new rows (each with its probe as reproducer, after you rerun the probe on current `main` as the skill says), the rewrite of R-1310 (inside one component too), the new runs on R-1113, the fifth route on R-559, R-1306's sibling.»
  - [where, together] «**One ranked list**, deduplicated across the four areas, to `explorations/reviews/jvm-name-collisions-2026-12-17/RANKED.md`, plain short sentences, no tables: wrong result first, then crash, then bytes only; within each, nearest to microGPT and the representation work (P-191, P-192) first; each with its row number, what the program should do and on what ground (or that it is the curator's to decide, with the question in one line), and its rough size in rungs.»
- Nothing said on: an INDEX line.

#### `reviews/jvm-name-collisions-2026-12-17/SETTLED.md`
- added `c035ec0c10` 12-17 01:06 by this worker; INDEX line `1a3cc164a6` 12-17 07:37 by the coordinator
- brief: Agent call "Research: do the papers settle these" in C at 12-17 00:49:09, worker `a95b816f9a3ede613`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring, specification, worktrees, build-and-caches, committing → saw F1, F2, F3.
- the brief's sentences:
  - [where] «Find out, from the team's sources in this order: the specification (`Specification/`, and `Specification-1.0-frozen/` for the Working Draft), the team's later texts on types (`Documentation/Specification/Prose/Language/types.tick`, the restart), the papers in `Papers/` (the OOPSLA 2011 overloading paper and its type-checking text, `Papers/Types/`; Naden's 2012 write-up; the POPL 2019 paper and its technical report, `research/extracts/ParkPOPL2019-extract.md`; Welterweight, `Papers/Welterweight/`), the library's own practice, and the curator's decisions in POSITIONS (P-45, P-46, P-48, P-49, P-51, P-60, P-146, P-152, P-181).»
  - [where] «Write the report with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md`, plain short sentences, with a short answer first; commit by named path and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge if refused).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 3. reviews/architecture-debt-2026-12-22/ (5 files)

**A report that brings them together:** announced by the coordinator: yes. Exists: yes, `RANKED.md`.
- «I'll merge the four reports into one ranked list for you.» (coordinator's reply, C 12-22 07:20:36)
- Done by a worker: «Make one ranked list out of them, from which the curator decides what the next batch holds.»

#### `reviews/architecture-debt-2026-12-22/phases.md`
- added `d16ad5ccb9` 12-22 07:24 by this worker; INDEX line `2362245a6e` 12-22 07:54 by worker a847a145 ("Merge the four debt reviews")
- brief: Agent call "Technical debt: phases and driver" in C at 12-22 07:19:33, worker `abd28149d28277cee`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [INDEX] «What stands before, between and around the checker and the code generator, under ProjectFortress/src/com/sun/fortress/: the phases and their order (compiler/phases/), name binding and the index of declarations (compiler/disambiguator/, compiler/index/, IndexBuilder), the desugarers (compiler/desugarer/, and those written in Scala), the syntax tree and its helpers (nodes_util/, the generated nodes and walkers), the caches and the repository of compiled units, the static state that a compile keeps, and the driver (Shell).»
  - [together] «Rank the findings by what they are worth, not by how easy they are to spot.»
  - [where] «Change nothing outside your report.»
  - [where] «Write it to explorations/reviews/architecture-debt-2026-12-22/phases.md, with Bash, in a heredoc with a quoted delimiter, and save it as you go, since the session may be paused by a usage limit and you will be told to go on from where you were.»
  - [INDEX] «Do not edit INDEX.md: the coordinator adds one line for the folder.»
  - [where] «Your final message, at most 40 lines in plain sentences for a software engineer who has not read this code: the findings that matter most, in order, each with its cost and the design that you propose; what must come before the optimization work; what is sound; and the commit.»
- Nothing said on: other reports beside it.

#### `reviews/architecture-debt-2026-12-22/checker.md`
- added `2764d14097` 12-22 07:30 by this worker; INDEX line `2362245a6e` 12-22 07:54 by worker a847a145 ("Merge the four debt reviews")
- brief: Agent call "Technical debt: the checker" in C at 12-22 07:19:02, worker `a020db550f78cf194`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, compiler, records, committing → saw F1, F2.
- the brief's sentences:
  - [together] «Rank the findings by what they are worth, not by how easy they are to spot.»
  - [where] «Change nothing outside your report.»
  - [where] «Write it to explorations/reviews/architecture-debt-2026-12-22/checker.md, with Bash, in a heredoc with a quoted delimiter, and save it as you go, since the session may be paused by a usage limit and you will be told to go on from where you were.»
  - [INDEX] «Do not edit INDEX.md: the coordinator adds one line for the folder.»
  - [where] «Your final message, at most 40 lines in plain sentences for a software engineer who has not read this code: the findings that matter most, in order, each with its cost and the design that you propose; what must come before the optimization work; what is sound; and the commit.»
- Nothing said on: other reports beside it.

#### `reviews/architecture-debt-2026-12-22/codegen.md`
- added `493d964302` 12-22 07:33 by this worker; INDEX line `2362245a6e` 12-22 07:54 by worker a847a145 ("Merge the four debt reviews")
- brief: Agent call "Technical debt: code generator" in C at 12-22 07:19:12, worker `a4fc41bc9deca3d45`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, compiler, session, gate → saw F1.
- the brief's sentences:
  - [together] «Rank the findings by what they are worth, not by how easy they are to spot.»
  - [where] «Change nothing outside your report.»
  - [where] «Write it to explorations/reviews/architecture-debt-2026-12-22/codegen.md, with Bash, in a heredoc with a quoted delimiter, and save it as you go, since the session may be paused by a usage limit and you will be told to go on from where you were.»
  - [INDEX] «Do not edit INDEX.md: the coordinator adds one line for the folder.»
  - [where] «Your final message, at most 40 lines in plain sentences for a software engineer who has not read this code: the findings that matter most, in order, each with its cost and the design that you propose; what must come before the optimization work; what is sound; and the commit.»
- Nothing said on: other reports beside it.

#### `reviews/architecture-debt-2026-12-22/runtime.md`
- added `cd7ab29a49` 12-22 07:40 by this worker; INDEX line `2362245a6e` 12-22 07:54 by worker a847a145 ("Merge the four debt reviews")
- brief: Agent call "Technical debt: run time and loader" in C at 12-22 07:19:22, worker `afe35e2ec668f21b5`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, records, build-and-caches → saw F1, F2.
- the brief's sentences:
  - [together] «Rank the findings by what they are worth, not by how easy they are to spot.»
  - [where] «Change nothing outside your report.»
  - [where] «Write it to explorations/reviews/architecture-debt-2026-12-22/runtime.md, with Bash, in a heredoc with a quoted delimiter, and save it as you go, since the session may be paused by a usage limit and you will be told to go on from where you were.»
  - [INDEX] «Do not edit INDEX.md: the coordinator adds one line for the folder.»
  - [where] «Your final message, at most 40 lines in plain sentences for a software engineer who has not read this code: the findings that matter most, in order, each with its cost and the design that you propose; what must come before the optimization work; what is sound; and the commit.»
- Nothing said on: other reports beside it.

#### `reviews/architecture-debt-2026-12-22/RANKED.md`
- added `2362245a6e` 12-22 07:54 by this worker; INDEX line in the same commit
- brief: Agent call "Merge the four debt reviews" in C at 12-22 07:40:42, worker `a847a145d0731ec78`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, records, committing → saw F1, F2.
- the brief's sentences:
  - [together] «Make one ranked list out of them, from which the curator decides what the next batch holds.»
  - [where] «Write the list to explorations/reviews/architecture-debt-2026-12-22/RANKED.md, with Bash, in a heredoc with a quoted delimiter, and save it as you go, since a usage limit may pause the session.»
  - [where, INDEX] «Then add to explorations/coordinator/INDEX.md the lines that explorations/coordinator/check-index.sh asks for in this folder.»
  - [where] «Your final message, at most 35 lines: the top items in order, each with what is wrong, what it costs and its size; the proposed batch in one line a rung; what you changed against the four reviews' own rankings and why; and the questions that are left for him.»
- Nothing said on: other reports beside it.

## 4. reviews/model-comparison/ (3 files)

**A report that brings them together:** announced: the pilot's gradings side by side (exists, `blind-pilot-2026-11-18.md`); no report over the three files was announced or exists.
- «Then I'll bring you the four gradings side by side.» (coordinator's reply, C 11-18 12:40:06)
- The metrics brief (below) orders the pair for the pilot; the probe's brief starts from the pilot's two points. The fourth file, the data `metrics-2026-11-18.csv`, has no INDEX line.

#### `reviews/model-comparison/metrics-2026-11-18.md`
- added `dc3fdd969c` 11-18 09:53 by this worker; INDEX line in the same commit
- brief: Agent call "Cheap metrics: Fable vs Opus rungs" in C at 11-18 09:37:18, worker `a58023b71b6296835`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file model-metrics-brief.md.
- coordinator then: compaction 11-18 01:57; `coordinator` loaded at the boot 11-18 01:58; `references/record.md` read 11-18 01:58.
- worker's skill: `fortress-repo`: SKILL, records, committing, session; `coordinator`: analysis → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] (brief file) «You write one note and its data file, and one INDEX line.»
  - [together] (brief file) «Rank them, at most four, with your reason for each, and name the one pair that you recommend for a pilot of the blind grading.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/model-comparison/metrics-2026-11-18.md`, with a header comment in the form of the reviews beside it, and its data as `metrics-2026-11-18.csv` beside it, and add the note's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 14 lines: the tiers as found; the comparable and the not comparable; the per-tier figures that differ most, each with its count of rungs; the ranked pairs and the recommended one, with its commits; the commit and the push.»
- Nothing said on: other reports beside it.

#### `reviews/model-comparison/blind-pilot-2026-11-18.md`
- added `f421722098` 11-18 12:54 by the coordinator; INDEX line in the same commit
- written by the coordinator itself: no brief. Its model then: Opus 5.5. Its skill then: compaction 11-18 12:35; `coordinator` loaded at the boot 11-18 12:36; `references/record.md` read 11-18 12:36 (last 11-18 12:36).

#### `reviews/model-comparison/probe-2026-11-18.md`
- added `d0f94cc60a` 11-18 15:25 by this worker; INDEX line in the same commit
- brief: Agent call "Probe two cast points" in C at 11-18 15:18:37, worker `ae31b6e9769021074`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-18 12:35; `coordinator` loaded at the boot 11-18 12:36; `references/record.md` read 11-18 12:36 (last 11-18 12:36).
- worker's skill: `fortress-repo`: SKILL, revival-changes → saw F1.
- the brief's sentences:
  - [where, evidence folder] «- Write your report as `explorations/reviews/model-comparison/probe-2026-11-18.md`, with a header comment in the form of `metrics-2026-11-18.md` beside it, and put your programs in `explorations/reviews/model-comparison/evidence/probe-2026-11-18/`.»
  - [where, INDEX] «Add the report's line to `explorations/coordinator/INDEX.md`.»
  - [where] «Your final message, at most 10 lines: each point's verdict with its one decisive output line, the rows you added, your commit and the push.»
- Nothing said on: other reports beside it; bringing them together.

## 5. representation-design/ (6 files)

**A report that brings them together:** announced: a rung table over documents 1 to 3 (exists, `00-rungs.md`) and a consistency review of four (exists, in `reviews/`); no one report of the documents was announced.
- «Everything else above slots into one organizing frame: fork decisions → four design documents → batches, with the switch-over tail scheduled around them by your fork 6 answer.» (coordinator's reply, C 12-13 21:30:53)
- A later message to the writer of documents 1 and 2 (12-13 23:21): «- B1: you own the unified rung table — write it as a new file `explorations/representation-design/00-rungs.md`, resolving the duplicates the review names (L4 with S2/S3, L5 with S2, L3 with C5 and C7) and L3's dependency mismatch; documents keep their rung sections but point to the table as authoritative.»
- Document 5 was added on 12-22 as a note of its own.

#### `representation-design/03-store-and-semantics.md`, `representation-design/04-parallelism-and-memory-rules.md`
- `03-store-and-semantics.md`: added `817e7d62e5` 12-13 22:46 by this worker; INDEX line in the same commit
- `04-parallelism-and-memory-rules.md`: added `817e7d62e5` 12-13 22:46 by this worker; INDEX line in the same commit
- brief: Agent call "Write design docs 3 and 4" in C at 12-13 22:24:42, worker `aa0aeb5c3f95f19ff`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, records → saw F1, F2.
- the brief's sentences:
  - [INDEX] «You write design documents only: no code, no edits outside the two new files and INDEX.»
  - [beside] «**Write two documents, in the folder `explorations/representation-design/` (another worker creates it in parallel; make the directory if it is not there yet):**»
  - [where, INDEX] «**Landing:** add one INDEX line per document in `explorations/coordinator/INDEX.md`.»
  - [where] «Final message: each document's one-paragraph summary, the plain-against-opaque recommendation, and the open questions left.»
  - [together] (later message 12-13 23:21) «A4 — mark Q4's answer as folded into the held strong-atomicity question (review-queue items 504 and 510), which reaches the curator before rung S3; one answer is to cover elements, cells and fields.»
  - [where] (later message 12-13 23:21) «Another writer fixes documents 1 and 2 in parallel and owns the new unified rung table (`00-rungs.md`); point your documents' rung sections at it once it exists, or in your final message note the pointer is owed.»
  - [where] (later message 12-13 23:21) «Final message: one line per item fixed, and any review point you dispute, with your reason.»
  - [where] (later message 12-13 23:36) «Final message: the three closures in one line each.»

#### `representation-design/01-table-and-codegen.md`, `representation-design/02-loader-pass.md`, `representation-design/00-rungs.md`
- `01-table-and-codegen.md`: added `52ee3ddd04` 12-13 22:54 by this worker; INDEX line in the same commit
- `02-loader-pass.md`: added `52ee3ddd04` 12-13 22:54 by this worker; INDEX line in the same commit
- `00-rungs.md`: added `1b782b9775` 12-13 23:34 by this worker; INDEX line in the same commit
- brief: Agent call "Write design docs 1 and 2" in C at 12-13 22:24:14, worker `a8dc0919f402287eb`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing → saw F1, F2.
- the brief's sentences:
  - [INDEX] «You write design documents only: no code, no edits outside the two new files and INDEX.»
  - [where, INDEX] «**Landing:** add one INDEX line per document in `explorations/coordinator/INDEX.md` (form per the records part).»
  - [where] «Final message: each document's one-paragraph summary and the open questions it leaves, with your layout recommendation named.»
  - [where] (later message 12-13 23:21) «- B1: you own the unified rung table — write it as a new file `explorations/representation-design/00-rungs.md`, resolving the duplicates the review names (L4 with S2/S3, L5 with S2, L3 with C5 and C7) and L3's dependency mismatch; documents keep their rung sections but point to the table as authoritative.»
  - [where] (later message 12-13 23:21) «Final message: one line per item fixed, and any review point you dispute, with your reason.»
  - [where] (later message 12-14 08:45) «The compiler architecture review landed (`explorations/reviews/compiler-architecture-review-2026-12-14.md`, commit a2922dc052): read it whole, then update your rung table `explorations/representation-design/00-rungs.md` as its owner:»
  - [where] (later message 12-14 08:45) «Add batch B0 before B1, holding K1 alone (flatten v0 as one descriptor function, descriptors by role; 1.5 rungs, soft) — the review's reason: K1 touches dozens of CodeGen and OverloadSet methods and would share a declaration with almost any compiler rung; SA may ride in B0 only if it shares no declaration with K1 (check and state which).»
  - [where] (later message 12-14 08:45) «Leave the clean-up pile (N1 to N5) out of the table; add one line at the table's foot pointing to the review's section for them.»
  - [where] (later message 12-14 08:45) «Final message: the new batch lettering B0 to B9 with each batch's rungs, and your K5/SA and C2a/C8 calls.»
- Nothing said on: other reports beside it; bringing them together.

#### `representation-design/05-variance.md`
- added `5cf1bfe2fb` 12-22 11:39 by this worker; INDEX line in the same commit
- brief: Agent call "Design note on covariant static parameters" in C at 12-22 11:05:10, worker `ab4135608cd5fe542`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 11:01; `coordinator` loaded at the boot 12-22 11:01; `references/record.md` read 12-22 11:01.
- worker's skill: `fortress-repo`: SKILL, build-and-caches → saw F1.
- the brief's sentences:
  - [INDEX] «Print P-25, P-62, P-80, P-97, P-190 to P-193, P-198, P-205, F-18, F-44, F-46, F-497 and R-404 with `explorations/coordinator/tools/facts-extract.sh`; INDEX finds the rest.»
  - [INDEX] «INDEX's lines, and any ledger row or FACTS entry that your work establishes.»
  - [beside] «Another worker edits documents 00 to 04 at the same time, so do not edit those: list the sentences that you would add to them in your note.»
  - [where] «If it prints more, leave the main tree alone, keep the files in that folder with the exact commit steps in a `LAND.md`, and say so in your final message.»
  - [where] «Write report files with Bash heredocs, not the Write tool.»
  - [where] «Your final message is a short version for the coordinator, at most 400 words: the answer to the question, what the representation rungs must do or leave open, what is still open, and the commit.»
  - [beside] (later message 12-22 11:40) «Finish the loop yourself: the other worker is done with documents 00 to 04, so they are free (its corrections landed in `3fa93f7391` and `87eb9ce3fe`: read those diffs first).»
- Nothing said on: bringing them together.

## 6. perf-probes/ (13 files)

**A report that brings them together:** none announced and none exists for the folder as a whole; each file has its own brief.
- Within the folder: `probe-x`'s brief starts from `switchover-inventory/REPORT.md`.

#### `perf-probes/walk-check-time/REPORT.md`
- added `1e7a2313d0` 12-10 15:24 by this worker; INDEX line `d76a841abb` 12-10 16:46 by the coordinator
- brief: Agent call "Investigate walk check slowdown" in C at 12-10 14:29:06, worker `a45c62b4580399d8e`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 12:44; `coordinator` loaded at the boot 12-10 12:44; `references/record.md` read 12-10 12:44.
- worker's skill: `fortress-repo`: SKILL, compiler; `cloud-container`: SKILL, machine → saw F1.
- the brief's sentences:
  - [where] «Remove your own worktrees when you are done with them (`git worktree remove --force`), after your report is committed.»
  - [where] «## The report»
  - [where] «Write `explorations/perf-probes/walk-check-time/REPORT.md` in your worktree `/home/user/fortress-walktime-b`, with Bash in a heredoc with a quoted delimiter (`cat > FILE <<'EOF'`), not with the Write tool.»
  - [together] «Commit it there on a new local branch `walk-time-2026-12-10` (`git switch -c walk-time-2026-12-10`, then commit by its path only), and do not push: the coordinator merges it.»
  - [where] «End with a short version in your final message: the cause, the evidence in three to five lines, and the fix or the next measurement needed.»
  - [where] (later message 12-10 15:03) «On your build at `f7f7f7edc4`, for each of the three quick programs, measure and report:»
  - [where] (later message 12-10 15:07) «Put this in its own section of your report.»
- Nothing said on: an INDEX line; other reports beside it.

#### `perf-probes/microgpt-compiled/REPORT.md`
- added `4db74d73cc` 12-11 07:10 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Probe compiled C4 and C5 time breakdown" in C at 12-11 06:27:10, worker `af9f04b17db29eed8`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «## The report»
  - [where] «- Write it to `explorations/perf-probes/microgpt-compiled/REPORT.md` with Bash, in a heredoc with a quoted delimiter (`cat > FILE <<'EOF'`), not with the Write tool.»
  - [where] «- Your final message, short: the time per step of each program and of Java, the breakdown's main shares, the walls met, and the commit.»
  - [where] (later message 12-11 07:37) «Add a section to your REPORT.md with the before and after numbers, the patches beside it, commit and push your branch.»
  - [where] (later message 12-11 07:37) «Final message short: each path's times before and after at each grain, and whether the checks still pass.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `perf-probes/unboxed-store/REPORT.md`
- added `765b820619` 12-11 09:33 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Probe an unboxed double store for RR64" in C at 12-11 08:01:53, worker `ae075af6060f1106c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [beside] «The matrix product's split down to single elements took two thirds of the time; another probe measures a leaf for it.»
  - [where] «## The report»
  - [where] «- Write `explorations/perf-probes/unboxed-store/REPORT.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where] «- Your final message, short: the ways, the prototype's gain on each program's step and on allocation, and the commit.»
- Nothing said on: an INDEX line; bringing them together.

#### `perf-probes/readbit-cost/REPORT.md`
- added `acd40089d5` 12-13 23:29 by this worker; INDEX line in the same commit
- brief: Agent call "Java probe: read-bit cost" in C at 12-13 23:21:38, worker `aba528f654bede613`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, committing, records → saw F1, F2.
- the brief's sentences:
  - [INDEX] «A baseline loop: sequential reads of a `double[]` of about 2^20 elements, summed; and a strided/gather variant (read through an index array), since microGPT's and the Mandelbrot programs' access is not all sequential.»
  - [beside] «Run at `nice -n 19`, name the machine per the records part's timing rules (nproc, CPU model lines, boot time, load at start, JDK), note the load and that other agents may share the machine; pool two runs.»
  - [where] «**Report** `explorations/perf-probes/readbit-cost/REPORT.md` (write it with Bash, heredoc with a quoted delimiter): the steady medians, the per-read overhead in per cent and in nanoseconds for each variant and pattern, the write-side overhead, the vectorisation note, the machine lines, and the standing report items of the records part (For FACTS hand-over; this is a Java model, not Fortress — say so as F-11 does).»
  - [where, INDEX] «Add the report's INDEX line in `explorations/coordinator/INDEX.md`.»
  - [INDEX, beside] «Commit your folder and the INDEX line by name, footer per `references/committing.md`, push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; on rejection `git fetch origin main && git merge --no-edit FETCH_HEAD`, then push again, up to three times (other workers push in parallel).»
  - [where] «Final message: the overhead figures in a few lines.»
- Nothing said on: bringing them together.

#### `perf-probes/switchover-inventory/REPORT.md`
- added `fed68d9ed8` 12-14 08:05 by this worker; INDEX line in the same commit
- brief: Agent call "Inventory the remaining switch-over" in C at 12-14 07:33:35, worker `aca2a8efb63de5f5b`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, build-and-caches, session, records, compiler, worktrees, committing, gate, library → saw F1, F2.
- the brief's sentences:
  - [where] «You are a measuring probe: you change no source; your deliverables are a report, counts and estimates.»
  - [where] «**Report:** `explorations/perf-probes/switchover-inventory/REPORT.md` (write with Bash heredoc), with the standing report items of the records part (For FACTS hand-overs — the F-290 re-measurement is one; defects met get ledger-row drafts only if a run shows them).»
  - [INDEX] «One INDEX line.»
  - [INDEX] «Commit your folder and INDEX by name, footer per `references/committing.md`, push `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch+merge on rejection, retry).»
  - [where] «Final message: the headline counts (now against F-290's), the three ways priced in rungs/batches, and your one-line read of which way the evidence favors.»
- Nothing said on: other reports beside it; bringing them together.

#### `perf-probes/switchover-inventory/probe-x/REPORT.md`
- added `b9fbdab3a2` 12-14 08:52 by this worker; INDEX line in the same commit
- brief: Agent call "Probe X: prelude tests on one library" in C at 12-14 08:06:34, worker `a613fb9edba56db79`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «**Report:** `explorations/perf-probes/switchover-inventory/probe-x/REPORT.md` (Bash heredoc), with the standing report items of the records part (For FACTS; defects as draft rows with their runs).»
  - [INDEX] «One INDEX line.»
  - [INDEX] «Commit your folder and INDEX by name, footer per `references/committing.md`, push `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch+merge on rejection, retry).»
  - [where] «Final message: what ran, the pass count, the per-class failure counts, and the sized move in rungs and batches.»
- Nothing said on: other reports beside it; bringing them together.

#### `perf-probes/valhalla-ea/REPORT.md`
- added `42e51a33cc` 12-14 09:32 by this worker; INDEX line in the same commit
- brief: Agent call "Valhalla EA probe E0-E2" in C at 12-14 08:47:06, worker `a47a970f9b9980836`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, build-and-caches, session, records, committing, compiler; `cloud-container`: SKILL → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] «**Report:** `explorations/perf-probes/valhalla-ea/REPORT.md` (Bash heredoc), standing report items of the records part; keep the JDK under `tmp/` (gitignored) and say its sha256 and re-fetch URL in the report; commit your probe folder and one INDEX line by name, footer per `references/committing.md`, push `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch+merge on rejection, retry).»
  - [where] «Final message: the five layouts' results in a line each, E2's conversion list and outcome, the three answers, and anything that should reorder the batches.»
- Nothing said on: other reports beside it; bringing them together.

#### `perf-probes/frames-probe/REPORT.md`
- added `70d6769c1d` 12-14 21:48 by this worker; INDEX line in the same commit
- brief: Agent call "Frames probe: getCommonSuperClass fix" in C at 12-14 20:23:06, worker `a142de680cfb115bb`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-14 20:17; `coordinator` loaded at the boot 12-14 20:17; `references/record.md` read 12-14 20:17.
- worker's skill: `fortress-repo`: SKILL, build-and-caches, session, worktrees, compiler, records, toolchain, tests-running, committing → saw F1, F2.
- the brief's sentences:
  - [where] «Rules: this is a probe — change one thing at a time; no timing (functional questions only; the machine is shared); do not land anything on main except your report and patches.»
  - [where] «Write the report with Bash (heredoc with quoted delimiter, `cat > FILE <<'EOF'`), never the Write tool, to `explorations/perf-probes/frames-probe/REPORT.md`, with your scratch patches beside it (`frames-probe/*.patch`).»
  - [where, INDEX] «Add an INDEX line for the report (records part says how).»
  - [where] «Commit report and patches with named paths only; end the commit message with:»
  - [where] «Give a short version of the report in your final message.»
- Nothing said on: other reports beside it; bringing them together.

#### `perf-probes/valhalla-mixed/REPORT.md`
- added `182e7fd4b8` 12-17 08:32 by this worker; INDEX line in the same commit
- brief: Agent call "Valhalla probe: mixed and sub-word value classes" in C at 12-17 08:13:18, worker `af9c04e39a698c4db`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-17 07:36; `coordinator` loaded at the boot 12-17 07:36; `references/record.md` read 12-17 07:36.
- worker's skill: `fortress-repo`: SKILL, committing, session, records; `cloud-container`: SKILL, machine → saw F1, F2.
- the brief's sentences:
  - [where] «The representation design (`explorations/representation-design/`, documents 01 to 03 and the rung table 00) stores a program's value type in an array as one Java array per primitive kind; the earlier probe found that JDK 28 EA flattens a value-class array only as whole elements, one after another (`explorations/perf-probes/valhalla-ea/REPORT.md`; F-530 to F-533; `explorations/reviews/valhalla-state-2026-12-14.md`; the summary in `explorations/reviews/value-types-overview-2026-12-17.md`, sections 2.8 and 3.3 to 3.4, with its probes P2, P3 and R1).»
  - [where, INDEX] «Write the report with Bash in a heredoc (`cat > FILE <<'EOF'`) to `explorations/perf-probes/valhalla-mixed/REPORT.md`, with a header comment of one sentence that says what it is; add its line to `explorations/coordinator/INDEX.md`; commit the report, the probe sources and the INDEX line by named paths (`git commit -- <paths>`, never `git add -A`), and push as the skill's committing part says (`git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`).»
  - [beside, together] «Another worker writes an inventory of the specification's types at the same time and may commit; if a push is refused, fetch and merge as the skill says.»
  - [where] «Your final message: a short version of the findings, under 500 words.»

#### `perf-probes/checker-library-growth/REPORT.md`
- added `0555cf163b` 12-22 08:20 by the coordinator; INDEX line in the same commit
- brief: Agent call "Probe the checker's slowdown" in C at 12-22 06:41:03, worker `a8f0e20a05de5b0cf`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, tests-running, records, committing → saw F1, F2.
- the brief's sentences:
  - [where] «- The rung's report: explorations/compile-ladder/rung-library-small-integer-types/REPORT.md, section 8, and its SKEPTIC.md.»
  - [where] «# What the answer needs»
  - [where] «- Write the report to explorations/perf-probes/checker-library-growth/REPORT.md in your worktree, and the patches and counting tools beside it.»
  - [where] «Write the report file with Bash, in a heredoc with a quoted delimiter.»
  - [together] «Do not push, and do not commit to main: the coordinator brings it to main.»
  - [where] «Your final message is a short version, at most 40 lines, in plain sentences for a software engineer who has not read the checker: the causes in order of size with their numbers, the fix that you recommend and what it gained, what is still unexplained, and the branch and commit of the report.»
- Nothing said on: an INDEX line; other reports beside it.

#### `perf-probes/component-summary/REPORT.md`
- added `c0ff4f3ef3` 12-22 20:06 by this worker; INDEX line `a4f76e4627` 12-22 21:45 by worker abde4204 ("Record his decisions and the probes' debts")
- brief: Agent call "Probe the component summary's design" in C at 12-22 19:07:41, worker `a68eac1c69dae333d`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 18:06; `coordinator` loaded at the boot 12-22 18:06; `references/record.md` read 12-22 18:06.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Put the report, the patches and the programs in `explorations/perf-probes/component-summary/`; write the report file with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [INDEX] «Add its INDEX line, commit by path to `main` and push, as the skill's committing part says.»
  - [where] «In the final message, at most 2,500 characters: the answer to the question; the ways not taken, one line each with the reason; what the prototype showed; the rung that it makes, its size in rungs and the files that it touches; any decision that is the curator's, with options, or none; the commit.»
  - [INDEX] (later message 12-22 19:26) «One change to your brief: the record-landing workflow owns INDEX, FACTS, POSITIONS, PLAN, the review queue and fortress-repo until it ends.»
  - [where, INDEX] (later message 12-22 19:26) «Do not add your INDEX line yourself; give it to me in your final message, with any new row or fact.»
  - [beside] (later message 12-22 19:26) «A second probe builds in a worktree of its own beside you (compiled dispatch).»
- Nothing said on: bringing them together.

#### `perf-probes/dispatch-functional-methods/REPORT.md`
- added `66cf6eb45c` 12-22 21:29 by this worker; INDEX line `a4f76e4627` 12-22 21:45 by worker abde4204 ("Record his decisions and the probes' debts")
- brief: Agent call "Probe compiled dispatch to other components' methods" in C at 12-22 19:26:21, worker `a7ed8d7e59c2e52fb`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 19:11; `coordinator` not loaded again since that reset (last load 12-22 18:06); `references/record.md` not read since that reset (last read 12-22 18:06).
- worker's skill: `fortress-repo`: SKILL, gate → saw F1.
- the brief's sentences:
  - [INDEX] «Look in INDEX for more.»
  - [beside] «Work in a worktree of your own, seeded from the built main tree by `explorations/coordinator/tools/seed-worktree.sh`; other workers commit in the main tree and another probe builds at the same time.»
  - [where] «Put the report, the patch and the programs in `explorations/perf-probes/dispatch-functional-methods/`; write the report file with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where, INDEX] «The record files (FACTS, POSITIONS, INDEX, PLAN, the review queue) and `fortress-repo` belong to a landing workflow until it ends: change none of them, and give me the report's INDEX line and any new row or fact in your final message.»
  - [where, INDEX] «In the final message, at most 2,500 characters: the design, and why; the ways not taken, one line each; what the prototype showed; the rung that it makes, its size and the files and declarations that it touches; any decision that is the curator's, with options, or none; the INDEX line; the commit.»
- Nothing said on: bringing them together.

#### `perf-probes/generic-equals/REPORT.md`
- added `24bdfead8e` 12-23 02:02 by this worker; INDEX line `75a28c0a3c` 12-23 02:33 by worker a4db95d5 ("Record what the numeral probe found")
- brief: Agent call "Probe the numeral rule and the generic equals" in C at 12-22 20:58:44, worker `ae0c47e3673870dd5`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 19:11; `coordinator` not loaded again since that reset (last load 12-22 18:06); `references/record.md` not read since that reset (last read 12-22 18:06).
- worker's skill: `fortress-repo`: SKILL, specification, worktrees → saw F1.
- the brief's sentences:
  - [where] «- A patch series on `main`'s head, in the order in which a rung commits it, without the switch: the numeral's default decided in one function first (P-204; the review of climb batch 42d lists it as ready), then the rule in the checker and in walk, then the repair that a compiled `i = 2.0` for a `ZZ32` 2 needs (R-1444), then the clean-up of the library.»
  - [beside] «R-1307 (`=/=` reaching another component's functional method) is another probe's, running now: say only what your change makes of it.»
  - [beside] «Work in a worktree of your own, seeded from the built main tree by `explorations/coordinator/tools/seed-worktree.sh`; other workers commit in the main tree and another probe builds at the same time.»
  - [where] «Put the report, the patches and the programs in `explorations/perf-probes/generic-equals/`; write the report file with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [INDEX] «The record files (FACTS, POSITIONS, INDEX, PLAN, the review queue, the gap ledger) and `fortress-repo` belong to a landing workflow for now: change none of them, and give me the INDEX line, new rows and facts in the report.»
  - [where] «In the final message, at most 3,500 characters: whether the November problem comes back anywhere, and how you know; the answers that change, in short Fortress cases, on each path; the gaps, fixed or not; the patches with their sizes, and the size of the rung that applies them; what is left for the curator, with options; the commit.»
  - [where] (later message 12-23 02:34) «Add to your report and its folder, commit and push.»
  - [where] (later message 12-23 02:34) «Final message, at most 1,200 characters: whether it holds, its size, where the two ways differ, the commit.»
  - [where] (later message 12-23 02:51) «If your context is near its limit, write down where you stand in the report's folder first.»
  - [where] (later message 12-23 02:51) «Final message, at most 2,500 characters: does the whole hold; for the ten pairs the ways with their cases, and the choice with its reason; the answers that change since your last message, in short Fortress cases on each path; what is left that is a decision of his, if anything; the series' size; the commit.»
  - [together] (later message 12-23 03:09) «Until I write to you that it has landed: run no whole suite, no count stage and no build of the whole tree beyond what you have running now; go on with the design of the ten pairs, the search for harm at (Any, Any), your text and single small programs, one JVM at a time.»
  - [where] (later message 12-23 03:09) «If you come to a point where only a suite or a full build takes you further, write where you stand into your report's folder, commit it, and end with a short message; I resume you after the landing.»
  - [together] (later message 12-23 03:12) «After that go on with SEQV and the ten pairs as I asked, with no suite and no full build until I write that the batch has landed.»
  - [together] (later message 12-23 03:57) «Until I write that they have ended, run no whole suite: single tests with harness-one or junit, under the lock, are fine, and design and writing always.»
  - [beside] (later message 12-23 04:01) «One correction to my rule: `nice` has no effect between two agents' commands here, since the kernel shares the processors by session (evidence/00-start/nice-between-commands.md in the workflow study).»
  - [together] (later message 12-23 04:01) «The planner's checks have priority until I write that they have ended.»

## 7. run-c5/ (and run-c5/fable/) (8 files)

**A report that brings them together:** no report over the files was announced or exists.
- The coordinator's note to itself at the Fable launch (a boot-note write, C 12-08 19:59:38): «When it ends: save its report as `explorations/run-c5/fable/REPORT.md`, merge its branch (renumber any draft rows through `ledger.py` after a rerun), give him its model text, principles and gaps.»

#### `run-c5/REPORT.md`
- added `5c1bf3021c` 12-08 19:49 by the coordinator; INDEX line in the same commit. Note: the worker's final message, saved by the coordinator word for word (the file's header says so).
- brief: Agent call "Draft a concise C5 microGPT" in C at 12-08 18:31:41, worker `acc2b800bcdbe856c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-08 14:45; `coordinator` loaded at the boot 12-08 14:47; `references/record.md` read 12-08 14:47.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Return your report in your final message, not in a file: C5's model text in full; the measurements; the quick check's result; the checker's sites; each place where walk forced an extra static argument and why; and the three choices in C5 that most changed its length, each with the alternative.»
  - [where] (later message 12-08 18:34) «In your final report add a section, "The gaps", one item per gap: the short form, the error or refusal (path, message), the longer form you had to write, its cost in characters, and the ledger row (an existing one, or a new one that you file with `ledger.py` where a run shows it).»
  - [where] (later message 12-08 19:04) «Then write this second variant beside it, in `explorations/run-c5/split/`, on your vocabulary as far as it serves.»
  - [where] (later message 12-08 19:04) «Your final message reports both variants: each one's model text and sizes, and one list of gaps, sorted by the text that each costs, with each gap marked as found in the flat variant, the split variant or both.»
  - [where] (later message 12-08 19:21) «The curator asked at 19:2x UTC: "Can it then try a hybrid form if that could find some balance resulting in a shorter canonical form?" After the split variant, write a hybrid in `explorations/run-c5/hybrid/`.»
  - [where] (later message 12-08 19:21) «Your final message reports all three variants, side by side, with one list of gaps marked by variant.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `run-c5/fable-brief.md`
- added `3f0c210d84` 12-08 19:59 by the coordinator; INDEX line `6ad79954d0` 12-08 20:14 by the coordinator
- written by the coordinator itself: no brief. Its model then: Opus 5.5. Its skill then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.

#### `run-c5/fable/check-brief.md`
- added `286c26f546` 12-08 22:29 by the coordinator; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- written by the coordinator itself: no brief. Its model then: Opus 5.5. Its skill then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.

#### `run-c5/fable/REPORT.md`, `run-c5/fable/fast-2026-12-08.md`
- `REPORT.md`: added `7a1128872f` 12-08 21:11 by this worker; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- `fast-2026-12-08.md`: added `1fa0e584ca` 12-09 00:25 by this worker; INDEX line `9dfd246034` 12-09 06:54, maker not found in the transcripts
- brief: Agent call "Fable: canonical shortest microGPT" in C at 12-08 19:59:31, worker `a9133cc9aa2d6b1a6`. Models: coordinator Opus 5.5 → worker Fable 5.2.
- read with it: the brief file fable-brief.md.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, committing → saw F1.
- the brief's sentences:
  - [where] «- Your report goes in your final message.»
  - [where] «The harness can refuse a subagent's Write of a report file; the program files are the work itself, so write and commit those on your branch.»
  - [where] (brief file) «Write the shortest canonical form of the whole of microGPT, forward, backward, Adam, data loading and the training loop, in `explorations/run-c5/fable/`.»
  - [where] (brief file) «For each gap between them: the short form's text, the refusal with its path and message, the longer form, its cost in characters, and the ledger row that holds it, or a draft row in your report.»
  - [where] (brief file) «- Your report goes in your final message; the harness refuses a subagent's report file.»
  - [where] (later message 12-08 20:05) «**Your report goes in a file.»
  - [where] (later message 12-08 20:05) «Write it as `explorations/run-c5/fable/REPORT.md` and commit it on your branch with the code.»
  - [where] (later message 12-08 20:05) «If the Write tool refuses a report file, write it with Bash (a heredoc).»
  - [where] (later message 12-08 20:05) «Your final message is then a short version for the coordinator and the curator: the file's path, your commit, the measurements against C4 and C5 in a few lines, and the three largest gaps.»
  - [where] (later message 12-08 20:32) «A correction to my earlier message on your report file.»
  - [where] (later message 12-08 20:32) «Claude Code refuses on purpose a subagent's Write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (`explorations/coordinator/process-engineering/report-file-refusal-2026-12-08.md`).»
  - [where] (later message 12-08 20:32) «Try the Write of `explorations/run-c5/fable/REPORT.md` once.»
  - [where] (later message 12-08 20:32) «If it is refused, put the whole report in your final message and say that the file is not written; the coordinator saves it.»
  - [where] (later message 12-08 20:55) «The curator's decision (21:0x UTC), which replaces my last message on the report: write `explorations/run-c5/fable/REPORT.md` with Bash (a heredoc), not the Write tool, and commit it on your branch with your code.»
  - [where] (later message 12-08 20:55) «Your final message stays a short version: the path, the commit, the measurements in a few lines, and the three largest gaps.»
  - [beside] (later message 12-08 22:38) «`explorations/coordinator/tools/mg-run.sh` now runs your check in place beside C4's and the APL program's (`fdf26a6c05`; another worker changed `explorations/run-c5/fable/check/MicroGptQuick.fss` to run from its own folder; read `explorations/run-c5/fable/check-in-place-2026-12-08.md`).»
  - [where] (later message 12-08 22:38) «Write your report with a Bash heredoc with a quoted delimiter, `explorations/run-c5/fable/fast-2026-12-08.md`, on the branch.»
  - [where] (later message 12-08 22:38) «Final message: at most 8 lines, with the characters and multiply-adds before and after, and the times.»
  - [where] (later message 12-09 00:27) «Your brief stands: C5's quick check in C4's shape, attention doing C4's work in the shortest form, the three checks timed together, your report in explorations/run-c5/fable/fast-2026-12-08.md written with a Bash heredoc, committed and pushed on branch c5-fable-fast-2026-12-08.»
- Nothing said on: an INDEX line; bringing them together.

#### `run-c5/fable/page/README.md`, `run-c5/fable/page/notes.md`
- `README.md`: added `fc45a9ec97` 12-08 22:05 by this session; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- `notes.md`: added `fc45a9ec97` 12-08 22:05 by this session; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- brief: the first message of headless session f26f636a, started 12-08 21:51 from C. Models: coordinator Opus 5.5 → session Opus 5.5.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [where] «Put the source and its build script in `explorations/run-c5/fable/page/`.»
  - [where] «Final message, at most 5 lines: the artifact's URL, the commit, the check's result.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `run-c5/fable/check-in-place-2026-12-08.md`
- added `fdf26a6c05` 12-08 22:34 by this worker; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- brief: Agent call "Add Fable C5 to the walk check" in C at 12-08 22:10:24, worker `ab32ec31075022345`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, interpreter → saw F1.
- the brief's sentences:
  - [where] «Write your report with a Bash heredoc with a quoted delimiter to `explorations/run-c5/fable/check-in-place-2026-12-08.md` and commit it.»
  - [where] «Final message: at most 6 lines, the commit, the timings, the three verdicts.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 8. compile-ladder/plan-31/ (3 files)

**A report that brings them together:** the batch record `coordinator/CLIMB-BATCH-31.md` is what the probes feed; no report of the three files was announced.
- The planner's brief: «- Commit as you go, the record and your probe notes under `explorations/compile-ladder/plan-31/` (its `probes/` folder holds the reports above: add beside them, change nothing of them), on `main`, by named paths only (`git add -- <new files>`, then `git commit -m MSG -- <paths>`), each message ending with exactly these two lines, whatever footer the harness suggests, with no model name:»

#### `compile-ladder/plan-31/probes/probe-y.md`
- added `a5257f232c` 11-13 22:55 by this worker; INDEX line in the same commit
- brief: Agent call "Probe Y: two libraries, one build" in C at 11-13 22:27:11, worker `a731751b6b2063942`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` not read since that reset (last read 11-09 17:20).
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «## What the answer is for»
  - [where] «Your only commits are the report and the patch (below).»
  - [beside] «- The machine has 4 CPUs and another workflow runs beside you (it reads and writes text, and does not build).»
  - [where] «- what the second set costs: source files and lines added, the build's time, and your estimate of what a second library order would add to a gate (the rehearsal's report and the plan review give the figures on file; cite them, and measure only what is new);»
  - [where, INDEX] «- One line for the report in `explorations/coordinator/INDEX.md`, in the same commit.»
  - [where] «Commit a first version of the report as soon as the first result stands (the one-line program on both libraries, or the wall that stops it), and update it as you go, so that a stop of the machine loses little.»
  - [where] «Your final message is read by the coordinator: give the result in a few lines, the commit, the walls, the estimate in rungs, and the questions for the curator.»
  - [where] (later message 11-13 22:48) «A note for your report, not a change of your task: a ways review of the built-in types' run-time classes is committed at `explorations/reviews/carriers-ways-2026-11-13.md` (`2bd37056c7`, on local `main`, not yet on `origin`).»
  - [where] (later message 11-13 22:48) «Then, where your report says what the proper form of the second set would be, read that review's section on way C and say whether your tree's evidence agrees with that point, contradicts it, or cannot tell.»
- Nothing said on: bringing them together.

#### `compile-ladder/plan-31/probes/number-object-merge.md`
- added `7943035ca0` 11-13 23:05 by this worker; INDEX line `657772b454` 11-13 23:27 by this worker
- brief: Agent call "Probe: number traits merged with objects" in C at 11-13 22:49:56, worker `aa0603a158d6da9b3`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` not read since that reset (last read 11-09 17:20).
- worker's skill: `fortress-repo`: SKILL, interpreter, library, compiler → saw F1.
- the brief's sentences:
  - [where] «## What the answer is for»
  - [beside] «About 19G of disk are free; another probe builds in its own worktree beside you, and a text workflow runs.»
  - [where, INDEX] «Your only commits are the report, the patch and the INDEX line.»
  - [where, INDEX] «- One line for the report in `explorations/coordinator/INDEX.md`, in the same commit.»
  - [where] «Commit a first version of the report as soon as the first result stands, and update it as you go.»
  - [where] «Your final message is read by the coordinator: the result in a few lines, the commit, the obstacles, the two measures, the estimate in rungs, and the questions for the curator.»
- Nothing said on: bringing them together.

#### `compile-ladder/plan-31/PROBES.md`
- added `98dbf519ed` 11-13 23:25 by this worker; INDEX line in the same commit
- brief: Agent call "Planner: climb batch 31 record" in C at 11-13 22:59:50, worker `a0f7b4446e8a86e41`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` not read since that reset (last read 11-09 17:20).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, records, committing; `coordinator`: batch, SKILL → saw F1, F2, C1a, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-31.md`, and run the probes that it needs.»
  - [beside] (brief file) «A probe of merging the five number traits with their objects in the interpreter's library runs beside you (`explorations/compile-ladder/plan-31/probes/number-object-merge.md`, when it is committed).»
  - [where] (brief file) «Of the ways review's three ways that answer `true` he said: "I think one is fine and I don't think I have categorically excluded it before." Way 1 of that message is the ways review's way B: a numeral goes to the most specific declaration that takes it, by its own conversion if need be, and its default is the last resort.»
  - [where] (brief file) «P-46 and P-49 do not hold this case yet; a record writer adds it before the launch, so cite the review and these words, and plan the rung by them.»
  - [where] (brief file) «If a rung of yours cannot be designed without one of these, say so at the head of your final message.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch, so put each one at the head of your final message, with its options and what each costs.»
  - [beside] (brief file) «Leave `/home/user/fortress-base32` and `/home/user/fortress-probe-y` in place: another probe's worktree was seeded from the first, and the second is kept for the curator's decision.»
  - [beside] (brief file) «A probe that builds and runs suites, and two workers that write pages, run beside you.»
  - [where] (brief file) «- Commit as you go, the record and your probe notes under `explorations/compile-ladder/plan-31/` (its `probes/` folder holds the reports above: add beside them, change nothing of them), on `main`, by named paths only (`git add -- <new files>`, then `git commit -m MSG -- <paths>`), each message ending with exactly these two lines, whatever footer the harness suggests, with no model name:»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measure before, and what the batch should take off it; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

## 9. compile-ladder/plan-41/ (4 files)

**A report that brings them together:** no report of the four probes was announced or exists; the batch record `coordinator/CLIMB-BATCH-41.md` was planned from them.
- The planner of batch 41 (below, family CLIMB-BATCH): «- **Today's probes,** each with its patch and test beside its report:»

#### `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`
- added `d0293735c5` 12-11 08:48 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Harvest the prelude before the switch-over" in C at 12-11 08:01:32, worker `ab137db0ec92febc1`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, library, committing, exploring, worktrees, build-and-caches → saw F1, F2, F3.
- the brief's sentences:
  - [where] «## The report»
  - [where] «- Write `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where] «- Your final message, short: the harvest's items that microGPT needs, the rest by count, the switch-over's size in rungs, the decisions it needs, and the commit.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `compile-ladder/plan-41/probes/r1436/REPORT.md`
- added `6d88d3426d` 12-11 09:23 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Probe C5's compiled wall R-1436" in C at 12-11 08:01:12, worker `a97edec02faf740dc`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [beside] «That probe went around the wall by moving `Blocks`' product to a top-level operator (`c5-r1436-hack.patch` beside the report).»
  - [where] «## The report»
  - [where] «- Write `explorations/compile-ladder/plan-41/probes/r1436/REPORT.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where] «- Your final message, short: the cause, the fix's size, whether C5 then runs 7 of 7 compiled, the next wall if any, and the commit.»
- Nothing said on: an INDEX line; bringing them together.

#### `compile-ladder/plan-41/probes/r1435/REPORT.md`
- added `9bdc321f71` 12-11 09:25 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Probe C4's compiled wall R-1435" in C at 12-11 08:01:04, worker `ae7e7227cd0125be2`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL, revival-changes, build-and-caches, session, worktrees, compiler, library, tests-writing, tests-running, committing, records → saw F1, F2.
- the brief's sentences:
  - [beside] «That probe went around the wall with a vocabulary hack (`c4-r1435-hack.patch` beside the report).»
  - [where] «## The report»
  - [where] «- Write `explorations/compile-ladder/plan-41/probes/r1435/REPORT.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where] «- Your final message, short: the cause, the fix's size, whether C4 then runs 7 of 7 compiled, the next wall if any, and the commit.»
- Nothing said on: an INDEX line; bringing them together.

#### `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`
- added `f25633a1c8` 12-11 09:51 by this worker; INDEX line `9f5ddbc478` 12-11 10:43 by worker ae5b54ca ("Correct the record on boxing and STM")
- brief: Agent call "Probe the APL program's compiled walls" in C at 12-11 08:01:21, worker `a210c9578beccfb62`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL, exploring → saw F1, F3.
- the brief's sentences:
  - [where] «## The report»
  - [where] «- Write `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where] «- Your final message, short: R-1063's cause and fix size, the walls in order, whether the APL program reached 7 of 7 compiled, and the commit.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 10. compile-ladder/ (the other plan and suite folders) (9 files)

**A report that brings them together:** one file in each plan's folder; nothing announced.

#### `compile-ladder/plan-32/PROBES.md`
- added `2545c8e43a` 11-15 18:19 by this worker; INDEX line in the same commit
- brief: Agent call "Planner: climb batch 32, the model's notation" in C at 11-15 18:05:18, worker `abf52bf474c0a9741`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file planner-32-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, records, build-and-caches, library; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-32.md`, and run the probes that it needs.»
  - [where] (brief file) «If you find that one of them is a gap after all, say so at the head of your final message with the specification's sentence.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch: put each one at the head of your final message, with its options and what each costs.»
  - [beside] (brief file) «Four CPUs; two workers that write pages run beside you.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork; then the runs and their rungs, with the line of the model that each frees and its reproducer; what the batch shares with climb batch 31 and whether the order matters; the measure before and after; what is left out; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `compile-ladder/plan-32/probes/model-diffs.md`
- added `b7a00e5698` 11-16 07:20 by the coordinator; INDEX line in the same commit. Note: the worker wrote it in scratch, the coordinator copied it in.
- brief: Agent call "Probe: model diffs on landed tree" in C at 11-16 06:01:45, worker `a45903a636ee4e0d1`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file model-diffs-probe-brief.md.
- coordinator then: compaction 11-16 02:20; `coordinator` loaded at the boot 11-16 02:21; `references/record.md` not read since that reset (last read 11-16 01:41).
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Your final message follows the brief's last paragraph.»
  - [INDEX] (brief file) «- Commit nothing, push nothing, and write nothing in the main tree `/home/user/fortress`: the other workflow lands commits there and checks that every note has an INDEX line.»
  - [where] (brief file) «- Write your report as `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch32/model-diffs/model-diffs.md`, and beside it `model-diffs.patch`, the four diffs as one patch against `c0c35b4f9e`.»
  - [together] (brief file) «The coordinating session commits both later.»
  - [where] (brief file) «Your final message, at most 15 lines: for each of the four diffs, walk's answer and the checker's sites before and after; the counts for F-58 on the landed tree; each failure with its cause; the base build's path, commit and whether it is whole; the free disk at the end.»
- Nothing said on: other reports beside it.

#### `compile-ladder/plan-33/PROBES.md`
- added `db0ba4d1d9` 11-17 16:09 by this worker; INDEX line `91029fdea7` 11-17 16:18 by this worker
- brief: Agent call "Plan climb batch 33" in C at 11-17 15:32:20, worker `a7cbdd74bf621a350`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-33-brief.md.
- coordinator then: compaction 11-17 15:26; `coordinator` loaded at the boot 11-17 15:26; `references/record.md` read 11-17 15:27 (last 11-17 15:27).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, tests-running; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-33.md`, and run the probes that it needs.»
  - [where] (brief file) «It reaches the curator only if the probe shows a real fork: then put it at the head of your final message with its options.»
  - [where] (brief file) «Probe it first, in scratch, on both libraries, far enough to size its rungs and to show whether form 2 holds; if the probe shows that it fails, or that another of the review's forms is clearly better, say so at the head of your final message with the evidence.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch, so put each one at the head of your final message, with its options and what each costs, in the terms of its source (for the carriers, the review's ways and forms).»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measures before, and what the batch should move; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
  - [where] (later message 11-17 17:07) «The record has changed since your commits: the Fable review made 12 corrections (`explorations/coordinator/climb-batch-33-review.md`), and the coordinator took fork N4 the other way, so read it again before you edit.»
  - [where] (later message 11-17 17:07) «Final message at most 10 lines.»
- Nothing said on: other reports beside it; bringing them together.

#### `compile-ladder/plan-34/probes/rehearsal.md`
- added `24cf1621df` 11-18 09:20 by this worker; INDEX line `1e6d3a7d54` 11-18 09:35 by this worker
- brief: Agent call "Plan climb batch 34 with rehearsal probe" in C at 11-18 08:45:27, worker `abcfa3fd019879d8e`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-34-brief.md.
- coordinator then: compaction 11-18 01:57; `coordinator` loaded at the boot 11-18 01:58; `references/record.md` read 11-18 01:58.
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, tests-writing; `coordinator`: batch, SKILL → saw F1, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-34.md`, and run the probes that it needs.»
  - [where] (brief file) «Commit the probe's report and patch under `explorations/compile-ladder/plan-34/probes/` as you go, so that a stop of the usage limit loses nothing.»
  - [where] (brief file) «Put each consequential fork at the head of your final message, with its options and what each costs.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [beside] (brief file) «A record-landing workflow runs beside you until its end; touch none of its files (FACTS, POSITIONS, PLAN, the review queue, the ledger's rows that it writes).»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md` only after the record-landing has ended (`git log -1 --format=%s` on `main` naming its revival page commit), else name it in your final message.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the probe's walls, in order, each with its row and its rung or its batch; the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measures before, and what the batch should move; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `compile-ladder/plan-35/probes/fixes-35.md`
- added `414a1aef42` 11-23 09:25 by this worker; INDEX line `2fcf2a0acb` 11-23 09:36 by this worker
- brief: Agent call "Plan climb batch 35, housekeeping" in C at 11-23 09:05:59, worker `aa3656c46b59d0ca2`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-35-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, worktrees, session, build-and-caches, tests-running, tests-writing, specification, compiler; `coordinator`: batch, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-35.md`, and run the probes that it needs.»
  - [where] (brief file) «Group the fixes into rungs by the file and the declaration they edit, so that the gather merges the rungs cleanly: several small fixes in one file, such as walk's load check of overloads in `OverloadedFunction.java`, make one rung, with one test each.»
  - [where] (brief file) «Put each consequential fork at the head of your final message.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [beside] (brief file) «A skill writer edits `.claude/skills/fortress-repo/references/revival-changes.md`, `compiler.md` and `tests-running.md` beside you, in the main tree; touch none of the skill's files, and cite the skill by section, not line, in the rungs' sections.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision; then the runs and their rungs, each rung with its rows and what it fixes; the fixes you dropped after checking, and why; the forks of group (b), in order, in one line each; the skill passages that go; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `compile-ladder/suite-compiled-2026-11-24/REPORT.md`
- added `2815f426ec` 11-24 00:52 by the coordinator; INDEX line in the same commit
- brief: Agent call "Count suite programs run compiled" in C at 11-23 23:50:00, worker `a4a7daf197747f318`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-23 21:30; `coordinator` loaded at the boot 11-23 21:30; `references/record.md` read 11-23 21:31.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «- Write your report to `explorations/compile-ladder/suite-compiled-2026-11-24/REPORT.md`, with a one-sentence header comment, and the per-program table beside it as `programs.tsv` (program, library, phase, pass).»
  - [where, INDEX] «Add the report's line to `explorations/coordinator/INDEX.md`.»
  - [where] «Your final message, at most 12 lines: for each library, the count that compiles and passes now against the 85, and the count left out as walk-only; any of the 85 that no longer pass; the phases where the rest stop, with the three most common first errors and their rows; your commit and the push.»
- Nothing said on: other reports beside it; bringing them together.

#### `compile-ladder/plan-36/probes/fixes-36.md`
- added `acb1298b4a` 11-24 01:02 by this worker; INDEX line `fb9cabb6b5` 11-24 01:13 by this worker
- brief: Agent call "Plan climb batch 36" in C at 11-24 00:21:33, worker `ac60b4333b8bb07fb`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-36-brief.md.
- coordinator then: compaction 11-23 21:30; `coordinator` loaded at the boot 11-23 21:30; `references/record.md` read 11-23 21:31.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, worktrees, session, build-and-caches, compiler, tests-running; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-36.md`, and run the probes that it needs.»
  - [where] (brief file) «Put each such fork at the head of your final message.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each fork whose default would reverse a decision of his, and each consequential fork with its default; then the runs and their rungs, each rung with its rows and what it fixes; the fixes you dropped after checking, and why; the skill passages that go; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: other reports beside it; bringing them together.

#### `compile-ladder/plan-39/probes/ladder.md`
- added `d47293ff7c` 12-08 12:39 by this worker; INDEX line in the same commit
- brief: Agent call "Base build and compiled ladder" in C at 12-08 12:17:28, worker `a342af75b8592b8a4`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 10:48; `coordinator` loaded at the boot 12-08 10:48; `references/record.md` read 12-08 10:48.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «**The report.»
  - [where] «Write `explorations/compile-ladder/plan-39/probes/ladder.md` in the form of the plan-38 note's results: per program the verdict at `f9aca7fa2d` and now; the walls in the order that they stand, each with its row, the programs and model lines behind it (as the plan-38 note's section 3 counts them); what moved since the last run.»
  - [INDEX] «Give it a header comment and its INDEX line.»
  - [where] «Your final message: the walls in order with their counts, what moved, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `compile-ladder/plan-42/probes/type-aliases/REPORT.md`
- added `4548a43c34` 12-17 08:39 by this worker; INDEX line in the same commit
- brief: Agent call "Probe: implement type aliases" in C at 12-17 08:20:28, worker `aa15fff5a281cef21`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-17 07:36; `coordinator` loaded at the boot 12-17 07:36; `references/record.md` read 12-17 07:36.
- worker's skill: `fortress-repo`: SKILL, worktrees, build-and-caches, tests-running → saw F1.
- the brief's sentences:
  - [where] «This is a probe: you implement in a scratch worktree, and nothing lands on `main` but your report and the probe's patch.»
  - [INDEX] «Type aliases do not define new types nor nominal equivalence relations among types." Today both paths stop at `type Idx = ZZ32` with "Not yet implemented: TypeAlias" (the index builder, `scala_src/typechecker/IndexBuilder.scala:187`); the checker has expansion code that nothing reaches (`scala_src/types/TypeAnalyzer.scala` near :716, `compiler/index/TypeAliasIndex.java`).»
  - [where] «Report, with Bash in a heredoc (`cat > FILE <<'EOF'`), to `explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md`, a header comment of one sentence: where the change goes (file:line), what works on each path, what does not and why, what it costs (lines, files), what it would take to finish as a rung with its tests, and any defect or question for the curator (with options; name any option that P-190 or P-193 rules out).»
  - [where, INDEX, beside] «Commit both and the INDEX line (`explorations/coordinator/INDEX.md`) by named paths, `git commit -- <paths>`, and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; other workers commit beside you, so on a refused push fetch and merge as the skill says.»
  - [where] «Final message: the short version, under 400 words.»
  - [where] (later message 12-17 08:27) «One more point for your report, from the curator: weigh the option of letting walk run the compiled type checker now, so that aliases are expanded as part of the checker and walk reads the checked tree, instead of an expansion that walk needs on its own.»
  - [where] (later message 12-17 08:27) «Keep it to a section of your report.»
- Nothing said on: bringing them together.

## 11. coordinator/postmortem-2026-11-24-record-regrowth/ (9 files)

**A report that brings them together:** `REPORT.md` is the report that brought the scouts' `evidence/` together; the later files are separate asks of the same day; no closing report over them was announced or exists.
- The report writer's brief: «You write one report for the Fortress revival's curator, the person in charge.»

#### `coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md`
- added `d6e501708b` 11-24 08:17 by the coordinator; INDEX line `23a6de54ea` 11-24 09:22 by worker a0eafc70 ("Record after P-181: rows, queue, review")
- brief: Agent call "Writer: why FACTS regrew, report" in C at 11-24 08:01:56, worker `a5bfdbbe949976cf0`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 07:37; `coordinator` loaded at the boot 11-24 07:39; `references/record.md` read 11-24 07:40 (last 11-24 07:42).
- worker's skill: `fortress-repo`: SKILL, records; `coordinator`: record, analysis → saw F1, F2, C2.
- the brief's sentences:
  - [where] «You write one report for the Fortress revival's curator, the person in charge.»
  - [beside] «Five scouts gathered the evidence this morning.»
  - [where] «## What the report holds»
  - [where] «Write `explorations/coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md`, with a first line `<!-- ... -->` that says in one sentence what it is, for whom, when and from what.»
  - [where] «- The whole report: at most 16K characters.»
  - [where] «- Write only `REPORT.md`.»
  - [where, together] «Do not edit or commit anything else, and do not commit `REPORT.md`: the coordinator commits it.»
  - [INDEX] «Write none of `FACTS.md`, `POSITIONS.md`, their histories, `INDEX.md`, `PLAN.md`, `review-queue.md` or the gap ledger: another run is writing them now, so read the record's states with `git show COMMIT:PATH`, the present one at `9de4c69bc8`.»
  - [where] «Your final message: the report's path, its section "The answer in short" copied whole, the claims that you checked at their source, and each place where two evidence files disagree.»

#### `coordinator/postmortem-2026-11-24-record-regrowth/pilot/pilot.md`
- added `92056a787e` 11-24 13:04 by the coordinator; INDEX line `675781c53a` 11-24 13:04 by the coordinator
- brief: Agent call "Pilot of FACTS consolidation" in C at 11-24 12:37:19, worker `a65114793472b7715`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 12:35; `coordinator` loaded at the boot 11-24 12:35; `references/record.md` not read since that reset (last read 11-24 07:42).
- worker's skill: `fortress-repo`: SKILL, records, compiler, library; `coordinator`: record, batch → saw F1, F2, C2, C3.
- the brief's sentences:
  - [where] «## What to deliver»
  - [together] «Do not commit; the coordinator commits.»
  - [where] «Your final message: the two paths, the four lengths before and after, each finding of an unsupported or stale claim in one line, and anything that you could not do.»
- Nothing said on: an INDEX line; other reports beside it.

#### `coordinator/postmortem-2026-11-24-record-regrowth/pilot/chunk-harness-gate.md`
- added `f33bbf5549` 11-24 13:11 by the coordinator; INDEX line in the same commit
- brief: Agent call "Judge one FACTS chunk" in C at 11-24 12:55:43, worker `a4a2bf20fe8241f00`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 12:35; `coordinator` loaded at the boot 11-24 12:35; `references/record.md` not read since that reset (last read 11-24 07:42).
- worker's skill: `fortress-repo`: SKILL, records, gate, build-and-caches, tests-running, tests-writing, interpreter, compiler, session, worktrees, sources; `coordinator`: record, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [where] «## The report»
  - [where] «Write `explorations/coordinator/postmortem-2026-11-24-record-regrowth/pilot/chunk-harness-gate.md`, with a header comment whose first sentence says what the file is.»
  - [where] «Your final message: the file's path and the summary of point 1, in at most 15 lines.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/postmortem-2026-11-24-record-regrowth/RESTATEMENT.md`
- added `97b2d7fb39` 11-24 14:16 by the coordinator; INDEX line in the same commit
- written by the coordinator itself: no brief. Its model then: Fable 5.2. Its skill then: compaction 11-24 12:35; `coordinator` loaded at the boot 11-24 12:35; `references/record.md` read 11-24 13:26.

#### `coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, `coordinator/postmortem-2026-11-24-record-regrowth/LANDING-FIX-BRIEF-DRAFT.md`
- `HIS-WORDS.md`: added `6660542a07` 11-24 15:08 by the coordinator; INDEX line in the same commit
- `LANDING-FIX-BRIEF-DRAFT.md`: added `6660542a07` 11-24 15:08 by the coordinator; INDEX line in the same commit
- brief: Agent call "His words into rules and a brief" in C at 11-24 14:47:48, worker `af75394c583e8eff9`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 12:35; `coordinator` loaded at the boot 11-24 12:35; `references/record.md` read 11-24 13:26.
- worker's skill: `fortress-repo`: SKILL, records; `coordinator`: SKILL, record, batch, delegating → saw F1, F2, C1b, C2, C3.
- the brief's sentences:
  - [where] «Your final message, in at most 20 lines: the two paths; the rules that he stated most often, each in one line with its count; the open questions that only he can answer; and anything in his words that contradicts what the coordinator's `RESTATEMENT.md` says.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/postmortem-2026-11-24-record-regrowth/WORKFLOW-DIFF.md`
- added `1cd713f5d2` 11-24 20:56 by this worker; INDEX line in the same commit
- brief: Agent call "Diff October method vs landing workflow" in C at 11-24 20:47:11, worker `ae5d1a6d43660bdc1`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 15:02; `coordinator` loaded at the boot 11-24 15:02; `references/record.md` read 11-24 15:02 (last 11-24 15:40).
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record, batch → saw F1, F2, C2, C3.
- the brief's sentences:
  - [where] «You only read and write one report: edit no tool, no brief, no skill and no entry of the record, and run no workflow.»
  - [INDEX] «The project keeps its memory in a record: `explorations/coordinator/FACTS.md` (339 entries, 427K characters), `POSITIONS.md`, their history files, INDEX, PLAN and the review queue.»
  - [where] «- What it does to an entry in practice: `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/landing-workflow-traced.md` (twelve entries traced, every check by what it can fail) and `evidence/f63-traced.md` (how an entry is born in a batch, before the workflow sees it: the batch brief's "The FACTS.md entry the rung earns" and the gather, in `explorations/coordinator/climb-batch-workflow.js`).»
  - [where] «One file, `explorations/coordinator/postmortem-2026-11-24-record-regrowth/WORKFLOW-DIFF.md`, with a header comment whose first sentence says what the file is.»
  - [where] «Write it in plain short sentences, halfway to ASD-STE100, for a reader who was not in the conversation.»
  - [where, INDEX] «Add the file's line to `explorations/coordinator/INDEX.md` (the form is in `references/records.md`, "Writing to the record"), commit both by their paths with the skill's footer, and push the three refs as `references/committing.md` says for work on `main`.»
  - [where] «Your final message, at most 20 lines: the file's path and commit; the count of steps that are the same, differ and are missing; the five largest differences in one line each; the gaps; and what you could not check.»
  - [where] (later message 11-24 21:55) «Your final message, at most 20 lines: the commit; what changed in the diff since the first pass; the later changes that you would take back, one line each; the findings on the run's length; the final count of adjustments by size; and what you could not check.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/postmortem-2026-11-24-record-regrowth/ADJUSTMENTS.md`
- added `95ae93fdff` 11-24 22:34 by this worker; INDEX line in the same commit
- brief: Agent call "Adjustments as a patch" in C at 11-24 22:12:01, worker `a27be040b94e5f7eb`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 15:02; `coordinator` loaded at the boot 11-24 15:02; `references/record.md` read 11-24 15:02 (last 11-24 22:11).
- worker's skill: `fortress-repo`: SKILL, records, worktrees, committing; `coordinator`: record, delegating; `cloud-container`: SKILL → saw F1, F2, C2.
- the brief's sentences:
  - [evidence folder] «- For the wording of a restored rule, use the source that the diff names: the October briefs under `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/october-briefs/`, the definition in `explorations/coordinator/process-engineering/record-rule-draft.md` (lines 117 to 256), the clarity briefs at commit `913ba1cbfc`, and the brief of the pass of 2026-10-14 (the diff's section 0.1, item 4, gives its transcript line; print it with the script in `evidence/briefs-compared.md`, "Sources, and how to print them", from the transcript part that the diff's "B/001" names).»
  - [where] «**Write the patch and the report on `main`'s tree, in the post-mortem folder,** and nothing else:»
  - [where] «Then prepare, but do not start, a trial of your adjusted workflow on the landing of climb batch 36's run 1 (the record's commits of that landing are named in `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/landing-workflow-traced.md`):»
  - [INDEX] «**Commit** `ADJUSTMENTS.md`, the patch and an INDEX line for `ADJUSTMENTS.md` (the form is in `references/records.md`, "Writing to the record") on `main`, by their paths, with the skill's footer, and push the three refs as `references/committing.md` says.»
  - [where] «Your final message, at most 20 lines: the commit; which adjustments are in the patch and which are not, with the reason; the choices that you made; what the checks showed; and for the trial: whether it is safe to run, the exact call, and each risk with how it is closed.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/postmortem-2026-11-24-record-regrowth/adjustments/record-batch/README.md`
- added `43e8cdcbf4` 11-24 22:48 by this worker; INDEX line in the same commit
- brief: Agent call "Batch mode as a workflow draft" in C at 11-24 22:28:11, worker `afa7e56c92d8910c2`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- read with it: the brief file scout-brief.md.
- coordinator then: compaction 11-24 15:02; `coordinator` loaded at the boot 11-24 15:02; `references/record.md` read 11-24 15:02 (last 11-24 22:11).
- worker's skill: `fortress-repo`: SKILL, records, committing; `workflow-authoring`: SKILL; `coordinator`: record, delegating, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [where] «You write a draft for review.»
  - [INDEX] «Add one INDEX line for the README (`references/records.md`, "Writing to the record").»
  - [INDEX] «Commit the folder, `brief-map.md` and the INDEX line by their paths, with the skill's footer, and push the three refs as the committing part says for work on `main`.»
  - [where] «Your final message, at most 15 lines: the commit; the stages and what each reuses; the ways in; what stays the coordinator's; what is new and not from October; and what a first run must prove.»
  - [where] (brief file) «Its number is its line number in the file at commit `715641924` (`git show 715641924:explorations/coordinator/FILE.md`), whether or not the line already carries `F-n` or `P-n` in the working tree.»
  - [where] (brief file) «The commit that first wrote the entry's title and the last commit that changed its line: `git log --format='%h %ad %s' --date=short -S'<a distinctive phrase of the title>' -- explorations/coordinator/FILE.md`, first and last lines.»
  - [where] (brief file) «Your final message is one line: the path and the number of entries.»
  - [where] (brief file) «Write the blocks, in the chunk's order, to `explorations/coordinator/postmortem-2026-11-24-record-regrowth/consolidation/scout-CHUNK.md`, with a header comment whose first sentence says what the file is.»
  - [where] (brief file) «Your final message, in at most four lines: the file's path, the number of entries done, and the numbers of the entries with something not found or in disagreement.»
  - [where] (later message 11-24 22:53) «Final message, at most 15 lines: the clone's commit; how the map reaches the writer, and whether the clarity writer can split, merge and move a claim; what you changed in the draft; the two exact calls; where the results land; and the open risks.»
- Nothing said on: other reports beside it; bringing them together.

## 12. process-engineering/week-review-2026-12-18/ (9 files)

**A report that brings them together:** no combined report was announced or exists; two workers carried the six reports' findings into the record and PLAN (`CORRECTIONS-record.md`, `CORRECTIONS-plan.md`).
- «Launching the first wave: the week's review in six windows, the sources check, the size-conditions finish and rung A's finish.» (coordinator's reply, C 12-18 10:06:02)

#### `coordinator/process-engineering/week-review-2026-12-18/w6.md`
- added `1fcf814ddd` 12-18 10:20 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 6 (12-18)" in C at 12-18 10:07:00, worker `aed841fc2877dd82d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w6.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/w1.md`
- added `d659d77ff9` 12-18 10:21 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 1 (12-11/12)" in C at 12-18 10:06:19, worker `a12532aa6641d036a`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL, sources, delegating → saw F1, F2, C1b, C4c.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w1.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/w2.md`
- added `08413aee8e` 12-18 10:22 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 2 (12-13)" in C at 12-18 10:06:28, worker `ac4ab1cb4395c80f4`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL → saw F1, F2, C1b.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w2.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/w5.md`
- added `ab81d5f326` 12-18 10:22 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 5 (12-17)" in C at 12-18 10:06:52, worker `acfea9aa1d2a7166c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing, sources; `coordinator`: delegating, sources → saw F1, F2, C4c.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w5.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/w4.md`
- added `2758932319` 12-18 10:23 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 4 (12-15/16)" in C at 12-18 10:06:44, worker `ae9e2945fa3714464`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL → saw F1, F2, C1b.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w4.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
  - [where] (later message 12-18 10:24) «No action needed: your report is pushed with the others (2758932319 on origin/main).»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/w3.md`
- added `f4fa5b22af` 12-18 10:24 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review window 3 (12-14)" in C at 12-18 10:06:36, worker `a5b415fe999c27bf0`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: batch, SKILL, delegating; `cloud-container`: machine, SKILL → saw F1, F2, C1b, C3, C4c.
- the brief's sentences:
  - [beside] «You are one of six reviewers of the past week of the Fortress revival's coordinating session.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/w3.md`.»
  - [where] «Your final message: a short version, the counts by kind and the findings that matter most.»
  - [where] (later message 12-18 10:24) «Your messages file leaves out the curator's messages that he sent while a turn was running (the transcript's queued_command entries).»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/context-scouts-2026-12-18.md`, `coordinator/process-engineering/week-review-2026-12-18/CORRECTIONS-record.md`
- `context-scouts-2026-12-18.md`: added `37c466b0bf` 12-18 10:43 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- `CORRECTIONS-record.md`: added `962632bc06` 12-18 11:01 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review: correct the record" in C at 12-18 10:26:59, worker `a89452764cfd5d083`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records; `coordinator`: record, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [beside] «Six reviewers checked the past week's messages between the curator (Pavol) and the coordinator against the record: `explorations/coordinator/process-engineering/week-review-2026-12-18/w1.md` to `w6.md`.»
  - [beside] «Not yours, since two other workers own them now: `PLAN.md`, `PLAN-history.md`, `review-queue.md`, `CLIMB-BATCH-42.md`, `BOOT.md`, and the skills under `.claude/skills/`.»
  - [where] «Where he stated a decision that no entry holds, write it in his meaning, condensed so that the part that cuts stays.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/CORRECTIONS-record.md`: each finding you carried out, by its id, with the file and the change in one line; each POSITIONS change with its old and new words; the findings you left, each with why; "Would change a decision of his"; and "For the skill writer".»
  - [where] «Final message: a short version, with the POSITIONS changes listed by entry and what changed.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/week-review-2026-12-18/CORRECTIONS-plan.md`
- added `7f435b8af1` 12-18 10:55 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Week review: review queue and PLAN consolidated" in C at 12-18 10:27:15, worker `a8e913eed05b503a7`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, committing → saw F1, F2.
- the brief's sentences:
  - [beside] «Six reviewers checked the past week's messages between the curator (Pavol) and the coordinator against the record and PLAN: `explorations/coordinator/process-engineering/week-review-2026-12-18/w1.md` to `w6.md`.»
  - [beside] «Another worker corrects the rest of the record from the same reports at the same time; do not edit FACTS, POSITIONS, HELD, the ledger, the skills, `BOOT.md` or `CLIMB-BATCH-42.md`.»
  - [where] «## The report»
  - [where] «Write it with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/week-review-2026-12-18/CORRECTIONS-plan.md`: the items you opened or corrected, by number and subject; what moved in PLAN and why; batch 42's content in short; the findings you left, each with why.»
  - [where] «Final message: a short version.»
- Nothing said on: an INDEX line; bringing them together.

## 13. process-engineering/record-test/ (7 files)

**A report that brings them together:** two dated test folders, each with its `README.md`; no report across the two dates was announced.

#### `coordinator/process-engineering/record-test/2026-11-24/README.md`, `coordinator/process-engineering/record-test/2026-11-24/key.md`, `coordinator/process-engineering/record-test/2026-11-24/questions.md`
- `README.md`: added `71583b36cb` 11-24 22:21 by this worker; INDEX line in the same commit
- `key.md`: added `71583b36cb` 11-24 22:21 by this worker; INDEX line `d80c8ced23` 11-24 23:05 by the coordinator
- `questions.md`: added `71583b36cb` 11-24 22:21 by this worker; INDEX line `d80c8ced23` 11-24 23:05 by the coordinator
- brief: Agent call "Scenarios for the test of decisions" in C at 11-24 22:12:15, worker `a330378fd5d92c15d`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 15:02; `coordinator` loaded at the boot 11-24 15:02; `references/record.md` read 11-24 15:02 (last 11-24 22:11).
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «Write each scenario from the entries' text as it stands today, with their cited report sections where the right answer needs them.»
  - [where, INDEX] «Add one line to `explorations/coordinator/INDEX.md` for the new `README.md` (the form is in `references/records.md`, "Writing to the record").»
  - [INDEX] «Commit the folder and the INDEX line by their paths, with the skill's footer, and push the three refs as the committing part says for work on `main`.»
  - [where] «Your final message, at most 10 lines: the folder and its commit; the entries by scenario; and anything that the kit's briefs would need changed to run on today's record.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/record-test/2026-12-03/README.md`, `coordinator/process-engineering/record-test/2026-12-03/brief-grader.md`, `coordinator/process-engineering/record-test/2026-12-03/key.md`, `coordinator/process-engineering/record-test/2026-12-03/questions.md`
- `README.md`: added `5efc43139a` 12-03 23:50 by this worker; INDEX line in the same commit
- `brief-grader.md`: added `5efc43139a` 12-03 23:50 by this worker; INDEX line in the same commit
- `key.md`: added `5efc43139a` 12-03 23:50 by this worker; INDEX line in the same commit
- `questions.md`: added `5efc43139a` 12-03 23:50 by this worker; INDEX line in the same commit
- brief: Agent call "Correct the clarity workflow for the re-sort pilot" in C at 12-03 23:20:25, worker `a2304e15947fe287c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31 (and again 12-03 23:19); `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record, delegating → saw F1, F2, C2.
- the brief's sentences:
  - [where] «Commit only the tool and test files you change and your report, with `git add -- <paths>` and `git commit -- <paths>`; never amend a commit on `main`; push `main` as the committing part says.»
  - [where] «## Your report»
  - [where, INDEX] «Write it to `explorations/coordinator/process-engineering/resort-pilot-prep-2026-12-03.md`, with a one-sentence header comment and its INDEX line.»
  - [where] «If the harness refuses your write of the report, put the whole report in your final message instead.»
  - [where] «Your final message: the commits, and the "For the coordinator" text.»
- Nothing said on: other reports beside it; bringing them together.

## 14. process-engineering/row-mentions-2026-12-02/ (3 files)

**A report that brings them together:** no report of the three was announced or exists; the night's plan names no reader that joins them.
- `overnight-2026-12-02/PLAN.md`: «- **S06, the tests' row mentions** (item 7). Agent, Opus, medium. Waits on: nothing. Verifier: none, as S03. About 0.2M.»

#### `coordinator/process-engineering/row-mentions-2026-12-02/tests.md`
- added `956dea9b24` 12-02 00:24 by this worker; INDEX line in the same commit
- brief: Agent call "S06 tests' row mentions" in C at 12-02 00:20:39, worker `aebbcd7a57c37fd74`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file 06-tests-row-mentions.md; the common brief 00-common.md.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] (brief file) «You read and write a report; you edit no test.»
  - [where] (brief file) «## Output»
  - [INDEX] (brief file) «`explorations/coordinator/process-engineering/row-mentions-2026-12-02/tests.md`, with an INDEX line: the counts first (mentions, files, by suite or outside, by the row's status), then the answer to his question, then the findings.»
  - [evidence folder] (brief file) «The full list in `evidence/tests-mentions.tsv` beside it.»
  - [INDEX] (brief file) «Commit both with the INDEX line, and push.»
  - [where] (brief file) «## Your final message»
  - [where] (brief file) «The report's path and commit; the counts; the answer in two lines; the findings, one line each.»
  - [where] (common brief) «The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else.»
  - [where] (common brief) «Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.»
  - [INDEX] (common brief) «While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file.»
  - [INDEX] (common brief) «- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;»
  - [where, INDEX] (common brief) «A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/row-mentions-2026-12-02/skills.md`
- added `a6189bd161` 12-02 00:29 by this worker; INDEX line in the same commit
- brief: Agent call "S05 skills' row mentions" in C at 12-02 00:20:38, worker `a984fbd0c2ee71ef7`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file 05-skills-row-mentions.md; the common brief 00-common.md.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, sources → saw F1.
- the brief's sentences:
  - [where] (brief file) «You read and write a report; you edit no skill.»
  - [where] (brief file) «## Output»
  - [INDEX] (brief file) «`explorations/coordinator/process-engineering/row-mentions-2026-12-02/skills.md`, with an INDEX line: the counts first (mentions, unique rows, open and closed, by skill and by part, the passages by kind), then the answer to his question with the evidence that carries it, then the passages that teach a workaround, each with its row and what a fix of the row would remove.»
  - [evidence folder] (brief file) «Put the full list of mentions, with each judgement, in `evidence/skills-mentions.tsv` beside it.»
  - [INDEX] (brief file) «Commit both with the INDEX line, and push.»
  - [where] (brief file) «## Your final message»
  - [where] (common brief) «The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else.»
  - [where] (common brief) «Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.»
  - [INDEX] (common brief) «While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file.»
  - [INDEX] (common brief) «- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;»
  - [where, INDEX] (common brief) «A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/row-mentions-2026-12-02/spec.md`
- added `19126f7b2c` 12-02 00:33 by this worker; INDEX line in the same commit
- brief: Agent call "S08 specification row mentions analysis" in C at 12-02 00:23:40, worker `a377c56f6c49d0025`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file 08-spec-mentions-analysis.md; the common brief 00-common.md.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, specification, committing → saw F1, F2.
- the brief's sentences:
  - [where] (brief file) «You write an analysis and a draft; you change no rule, skill or specification file.»
  - [INDEX] (brief file) «The rule covers every part of the record and of the tree that points to another: the specification, the gap ledger, FACTS, POSITIONS, PLAN, the review queue, the held list, INDEX, the reports under `explorations/`, the skills and the tests.»
  - [where] (brief file) «## Output»
  - [INDEX] (brief file) «`explorations/coordinator/process-engineering/row-mentions-2026-12-02/spec.md`, with an INDEX line: how the practice emerged, with the commits and passages that carry it; the draft guard rule, marked as the coordinator's proposal; what the cleanup pass would face, by kind of mention; your decisions; the questions for the curator, in the form of `fortress-repo`'s `references/records.md`.»
  - [evidence folder] (brief file) «Copy the scout's two files into `evidence/` beside it as `spec-mentions.tsv` and `spec-sources.md`.»
  - [INDEX] (brief file) «Commit them with the INDEX line, and push.»
  - [where] (brief file) «## Your final message»
  - [where] (common brief) «The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else.»
  - [where] (common brief) «Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.»
  - [INDEX] (common brief) «While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file.»
  - [INDEX] (common brief) «- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;»
  - [where, INDEX] (common brief) «A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.»
- Nothing said on: other reports beside it; bringing them together.

## 15. process-engineering/ (the other notes, flat and in one-off subfolders) (44 files)

**A report that brings them together:** the folder's `README.md` gathered the study of 10-03 and was closed on 10-10; nothing that brings these later notes together was announced or exists.
- Files in it whose names or briefs pair them: `opus48-review` and `opus48-chat-review`; `ledger-splits-coverage` and `-followup`; `orientation-growth` and `-placement`; `plan-consolidation-2026-12-07/REPORT.md` and `moves.md`; `row-citations/REPORT.md` and `review/REVIEW.md`; `report-file-refusal-brief.md` and `report-file-refusal-2026-12-08.md`.

#### `coordinator/process-engineering/queue-triage-2026-11-23.md`
- added `14fc69873f` 11-23 11:50 by this worker; INDEX line in the same commit
- brief: Agent call "Triage the review queue once" in C at 11-23 11:29:09, worker `adb051ed4833fcaec`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file queue-triage-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, records, sources; `coordinator`: SKILL, record → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [INDEX] (brief file) «- its line in `explorations/coordinator/INDEX.md`.»
  - [together] (brief file) «The coordinator merges your branch after the batch lands.»
  - [where] (brief file) «- Your final message, at most 12 lines: the counts by verdict; the consequential items that stay, grouped by the work that needs them, with their numbers; the missing FACTS entries and rows, by count; the two cleanup files' counts; the branch and its commits.»
- Nothing said on: other reports beside it.

#### `coordinator/process-engineering/output-comparisons-2026-11-23.md`
- added `4ae3c24021` 11-23 23:15 by this worker; INDEX line in the same commit
- brief: Agent call "Inventory output comparisons" in C at 11-23 23:00:23, worker `a24d49445afa02d22`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-23 21:30; `coordinator` loaded at the boot 11-23 21:30; `references/record.md` read 11-23 21:31.
- worker's skill: `fortress-repo`: SKILL, gate, records, committing, tests-running, compiler, build-and-caches, interpreter, sources; `coordinator`: SKILL, batch, sources → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] «You only read and write one report; you build nothing and run no test, no `ant` and no `bin/fortress`.»
  - [where] «- Write one report: `explorations/coordinator/process-engineering/output-comparisons-2026-11-23.md`, with a header comment of one sentence on what it is, as the files beside it carry.»
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md` (``- `PATH`: `` and that sentence).»
  - [where] «Your final message, at most 15 lines: the number of places by disposition (delete, reword, keep); the progress measure's readers and the count of the 85 programs that no compiled suite test runs; any finding that would change a decision of his, with its options; your commit and the push.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/revival-page-review-2026-11-23.md`
- added `4b0e3abd6a` 11-23 23:22 by this worker; INDEX line in the same commit
- brief: Agent call "Check the revival page" in C at 11-23 23:12:53, worker `af428dfd1f6f7dc44`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-23 21:30; `coordinator` loaded at the boot 11-23 21:30; `references/record.md` read 11-23 21:31.
- worker's skill: `fortress-repo`: SKILL, records, committing; `dataviz`: SKILL → saw F1, F2.
- the brief's sentences:
  - [where] «You only read and write one report: you change no file of the page and publish nothing.»
  - [where, INDEX] «- Write your report to `explorations/coordinator/process-engineering/revival-page-review-2026-11-23.md`, with a one-sentence header comment as the files beside it carry, and add its line to `explorations/coordinator/INDEX.md` (``- `PATH`: `` and that sentence).»
  - [where] «Your final message, at most 12 lines: the number of stale statements and the three most visible; the chart's main problems and your proposed fix in two lines; the lingo in one line; any finding that would change a decision of his; your commit and the push.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/push-refusals-2026-11-30.md`
- added `3e60d005f6` 11-30 05:03 by this worker; INDEX line `15b7896324` 11-30 05:07 by the coordinator
- brief: Agent call "Scout: the permission check's refusals of pushes" in C at 11-30 04:48:07, worker `ad858c8c581a00b2b`. Models: coordinator Fable 5.2 → worker Sonnet 5.5.
- coordinator then: compaction 11-24 23:03; `coordinator` loaded at the boot 11-24 23:03; `references/record.md` read 11-24 23:04.
- worker's skill: `fortress-repo`: SKILL, committing → saw F1.
- the brief's sentences:
  - [where] «You judge nothing and you write one file.»
  - [where] «**What to produce,** in `explorations/coordinator/process-engineering/push-refusals-2026-11-30.md`, with a header comment that says what the file is:»
  - [beside] «**What differs, as counts only:** between the refused pushes and the passed ones, the model of the agent (the meta file or the transcript's model field), whether its brief said that it "only reads" or "writes no file", whether the push was the agent's first write to the remote, the time of day, and whether other agents ran at the same time.»
  - [where] «Your final message: the table of point 2 for the last fourteen days, the counts of point 3 (passed, refused, not attempted), and the two refused pushes' refusal texts, whole.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/landing-skill-update-2026-11-30.md`
- added `b89631ca10` 11-30 09:28 by this worker; INDEX line in the same commit
- brief: Agent call "Scout: how the landing lost its skill update" in C at 11-30 09:17:56, worker `a75e7066b9f516f48`. Models: coordinator Fable 5.2 → worker Sonnet 5.5.
- coordinator then: compaction 11-30 05:05; `coordinator` loaded at the boot 11-30 05:05; `references/record.md` read 11-30 05:06.
- worker's skill: `fortress-repo`: SKILL, committing; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «## The output»
  - [where] «Write `explorations/coordinator/process-engineering/landing-skill-update-2026-11-30.md`: a header comment in one sentence that says what the file is; then one section per point above, each a list of quotes with their sources in order of time; then "The dates in order", one line per event; then "Not found", with the searches.»
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md`.»
  - [where] «Your final message: the commit, "The dates in order" whole, and the quotes for point 2's words of 2026-11-24 and for point 4's answer to "did anything that he was shown say so".»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/orientation-growth-2026-11-30.md`
- added `79ffbe832b` 11-30 20:39 by this worker; INDEX line in the same commit
- brief: Agent call "Analyze the orientation's growth" in C at 11-30 20:21:08, worker `a88cb62c3295bc9e5`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-30 19:07; `coordinator` loaded at the boot 11-30 19:07; `references/record.md` read 11-30 19:07.
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes → saw F1, F2.
- the brief's sentences:
  - [together] «- Astra's review, `explorations/reviews/revival-record-synthesis.md`, defines the purpose and the admission test: an entry earns its place only by correcting a worker's default mental model of revived Fortress.»
  - [where] «Write the report to `explorations/coordinator/process-engineering/orientation-growth-2026-11-30.md`, with a one-sentence header comment that says what it is.»
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md`, as `fortress-repo`'s records part says.»
  - [where] «If writing or pushing is refused, return the whole report in your final message instead, between a line `<<<REPORT` and a line `REPORT>>>`.»
  - [where] «Your final message also gives, in at most ten lines, the totals by kind and the three largest findings.»
- Nothing said on: other reports beside it.

#### `coordinator/process-engineering/orientation-placement-2026-11-30.md`
- added `f911c637ad` 11-30 21:45 by this worker; INDEX line in the same commit
- brief: Agent call "Placement of area-specific orientation text" in C at 11-30 21:27:02, worker `aeb55fdf9fa270d61`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-30 19:07; `coordinator` loaded at the boot 11-30 19:07; `references/record.md` read 11-30 19:07.
- worker's skill: `fortress-repo`: SKILL, revival-changes, compiler, interpreter, library, specification, tests-writing, records, committing, build-and-caches → saw F1, F2.
- the brief's sentences:
  - [where] «Write the report to `explorations/coordinator/process-engineering/orientation-placement-2026-11-30.md`, with a one-sentence header comment, so that it can be shown to the curator as a page, item by item.»
  - [where, INDEX] «Add its INDEX line (`explorations/coordinator/INDEX.md`, as `fortress-repo`'s records part says).»
  - [where] «If writing or pushing is refused, return the report in your final message between `<<<REPORT` and `REPORT>>>`.»
  - [where] «Your final message also gives the totals in at most eight lines.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/workflow-correction-map-2026-12-02.md`
- added `bed763c17c` 12-01 23:49 by this worker; INDEX line in the same commit
- brief: Agent call "Map decisions onto workflow adjustments" in C at 12-01 23:33:37, worker `a7db00877f191c9d3`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, committing, revival-changes, sources; `coordinator`: record, batch → saw F1, C2, C3.
- the brief's sentences:
  - [where, INDEX] «You write one report, commit it with an INDEX line, and push.»
  - [where] «A line marked as the coordinator's reading or proposal is not his decision; keep that distinction in your report.»
  - [where] «## The report»
  - [where] «Write it to `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md`.»
  - [INDEX] «Start with a header comment of one sentence (it becomes the INDEX line), then "For the coordinator", at most 2K characters: the few points that decide what to correct first.»
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md` in the form of the lines around it.»
  - [where] «Your final message: the commit hash and the "For the coordinator" text.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/row-citations/REPORT.md`
- added `c6820ae17e` 12-02 00:42 by session 0271871b; INDEX line in the same commit
- brief: Agent call "Build ledger row citation and split tools" in C at 12-01 23:44:17, worker `a5bd576a53441befd`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record → saw F1, F2, C2.
- the brief's sentences:
  - [where, beside, together] «Another worker commits a report on `main` meanwhile; touch nothing outside your paths.»
  - [where] «- Put the dry run's output and your report in `explorations/coordinator/process-engineering/row-citations/`.»
  - [where, INDEX] «The report, `REPORT.md`, opens with a header comment of one sentence; add its INDEX line to `explorations/coordinator/INDEX.md`.»
  - [where] «- Your final message: the commit hashes, and the dry run's counts in a few lines.»
  - [where] (later message 12-01 23:46) «In your report, give the branch, its commit and the diff's size (files, lines), beside the counts by form and directory.»

#### `coordinator/process-engineering/positive-rows-2026-12-02.md`
- added `299a02e229` 12-02 00:50 by this worker; INDEX line in the same commit
- brief: Agent call "S10 positive rows analysis" in C at 12-02 00:27:11, worker `a19dc3d1801efd18a`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file 10-positive-rows-analysis.md; the common brief 00-common.md.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, committing, exploring, build-and-caches, interpreter, revival-changes, library, sources → saw F1, F2, F3.
- the brief's sentences:
  - [where] (brief file) «- Name what a move to FACTS would cost: the entries it adds, and the references to each row that would need repointing (the tools worker's query that lists who cites a row, from `explorations/coordinator/process-engineering/row-citations/REPORT.md`).»
  - [where] (brief file) «## Output»
  - [INDEX] (brief file) «`explorations/coordinator/process-engineering/positive-rows-2026-12-02.md`, with an INDEX line: the answers to his four questions; the counts by disposition; the process gap, if any, with the passage that causes it and the smallest change of its words; your decisions; the questions for the curator, in the form of `fortress-repo`'s `references/records.md`.»
  - [INDEX] (brief file) «Commit them with the INDEX line, and push.»
  - [where] (brief file) «## Your final message»
  - [where] (common brief) «The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else.»
  - [where] (common brief) «Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.»
  - [INDEX] (common brief) «While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file.»
  - [INDEX] (common brief) «- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;»
  - [where, INDEX] (common brief) «A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/row-citations/review/REVIEW.md`
- added `97c24bf787` 12-02 01:23 by this worker; INDEX line in the same commit
- brief: Agent call "S16 apply reverts and run checks" in C at 12-02 01:07:21, worker `a4fbc8b7127b33277`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «S13's part-B final message, the parts you need:»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/workflow-correction-drafts-2026-12-02.md`
- added `b306813edd` 12-02 01:52 by session 0271871b; INDEX line in the same commit. Note: written into the file by session 0271871b from the worker's final message (the worker's message says it was not to write report files).
- brief: Agent call "S26 workflow correction drafts" in C at 12-02 01:35:23, worker `a83db4ca7ce30b1c6`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file briefs/26-workflow-correction-drafts.md.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31; `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, committing, sources; `coordinator`: record → saw F1, F2, C2.
- the brief's sentences:
  - [where] (brief file) «You commit one report on `main`.»
  - [INDEX] (brief file) «`tools/record-landing/evidence.py` writes `cites.md`: each entry, queue item and INDEX line that names a changed entry or row.»
  - [where] (brief file) «## The report»
  - [INDEX] (brief file) «`explorations/coordinator/process-engineering/workflow-correction-drafts-2026-12-02.md`, on `main`, with an INDEX line.»
  - [where] (brief file) «## Your final message»
  - [where] (brief file) «The branch, its base and head; one line per draft with its commit; the report's commit; the questions for the curator, one line each.»
  - [where] (brief file) «The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else.»
  - [where] (brief file) «Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.»
  - [INDEX] (brief file) «While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file.»
  - [INDEX] (brief file) «- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;»
  - [where, INDEX] (brief file) «A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/resort-pilot-prep-2026-12-03.md`
- added `5efc43139a` 12-03 23:50 by this worker; INDEX line in the same commit
- brief: Agent call "Correct the clarity workflow for the re-sort pilot" in C at 12-03 23:20:25, worker `a2304e15947fe287c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-01 23:31; `coordinator` loaded at the boot 12-01 23:31 (and again 12-03 23:19); `references/record.md` read 12-01 23:32.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record, delegating → saw F1, F2, C2.
- the brief's sentences:
  - [where] «Commit only the tool and test files you change and your report, with `git add -- <paths>` and `git commit -- <paths>`; never amend a commit on `main`; push `main` as the committing part says.»
  - [where] «## Your report»
  - [where, INDEX] «Write it to `explorations/coordinator/process-engineering/resort-pilot-prep-2026-12-03.md`, with a one-sentence header comment and its INDEX line.»
  - [where] «If the harness refuses your write of the report, put the whole report in your final message instead.»
  - [where] «Your final message: the commits, and the "For the coordinator" text.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/ledger-splits-coverage-2026-12-04.md`
- added `bb4aaba70e` 12-04 11:07 by this worker; INDEX line in the same commit
- brief: Agent call "Check the ledger splits' coverage" in C at 12-04 10:51:19, worker `ac7750b0aeec67bb6`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-03 23:35; `coordinator` loaded at the boot 12-03 23:36; `references/record.md` read 12-03 23:37.
- worker's skill: `fortress-repo`: SKILL, records, committing → saw F1, F2.
- the brief's sentences:
  - [where] «In the night of 2026-12-01 to 12-02, rows of the gap ledger (`explorations/fortress-gap-ledger.md`) were split to one defect per row: the plan `explorations/coordinator/overnight-2026-12-02/PLAN.md` and its briefs 13, 14 and 14b, the check `explorations/coordinator/row-splits-2026-12-02/CHECK.md` and its `evidence/`, and the commits (`git log --oneline --grep=split -- explorations/fortress-gap-ledger.md`, and 38a6ea0d1).»
  - [where, INDEX] «Write the answer to `explorations/coordinator/process-engineering/ledger-splits-coverage-2026-12-04.md`, with its INDEX line, commit and push by `fortress-repo`'s committing part.»
  - [where] «Your final message: the three answers in short bullets, the count of multi-defect rows left and the entries affected, and what you would recommend, with its cost in tokens written.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/ledger-splits-followup-2026-12-04.md`
- added `d6090000c5` 12-04 11:16 by this worker; INDEX line in the same commit
- brief: Agent call "Split the four clear multi-defect rows" in C at 12-04 11:08:08, worker `af8a24b6d40dc45f3`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-03 23:35; `coordinator` loaded at the boot 12-03 23:36; `references/record.md` read 12-03 23:37.
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes, sources, tests-running, build-and-caches → saw F1, F2.
- the brief's sentences:
  - [where] «Add the rule, in a sentence or two, to `explorations/coordinator/tools/record-clarity/resort.md`, "Defects and ledger rows" (a row that the writer adds or rewrites holds one defect that can be fixed, tested and closed apart), and to the checker's part there, so that the checker checks it.»
  - [where] «**The night's verdicts as evidence**: copy the split verdicts and the reasons for the 128 rejections from the gitignored `/home/user/fortress/tmp/overnight/` (the report names the files) into `explorations/coordinator/row-splits-2026-12-02/evidence/verdicts/`, so that a restart cannot lose them.»
  - [where, INDEX] «Write a short report, `explorations/coordinator/process-engineering/ledger-splits-followup-2026-12-04.md`, with its INDEX line.»
  - [where] «Final message: each row split with its new numbers and the repoints, the POSITIONS change with old and new words, the three rewrites, the evidence path, and the commits.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/facts-rules-of-work-2026-12-04.md`
- added `eb486e0945` 12-04 21:46 by this worker; INDEX line in the same commit
- brief: Agent call "Move rules of work out of FACTS" in C at 12-04 21:38:55, worker `a2b38e5c696e905a8`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-03 23:35; `coordinator` loaded at the boot 12-03 23:36; `references/record.md` read 12-03 23:37 (last 12-04 13:39).
- worker's skill: `fortress-repo`: SKILL, records, build-and-caches, specification, committing, toolchain, sources; `coordinator`: record, batch → saw F1, F2, C2, C3.
- the brief's sentences:
  - [where] «Check first that the skill states each rule (it should: `references/specification.md`, citing it, and `references/tests-writing.md`); if a rule or its one real fact (for F-162: the build generates the library listings from the `.fsi` files, and the listings are not in the tree) is missing from the skill, say so in your report and do not remove that entry.»
  - [where, INDEX] «Report: `explorations/coordinator/process-engineering/facts-rules-of-work-2026-12-04.md`, with its INDEX line: each entry judged, with its class and a line of reason; the removals with their commits; the rules the skill lacks.»
  - [where] «Final message: the same in short.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/landing-rules-of-work-draft-2026-12-04.md`
- added `3edc901147` 12-04 21:56 by the coordinator; INDEX line in the same commit
- brief: the first message of headless session f79d4532, started 12-04 21:47 from C. Models: coordinator Opus 5.5 → session Opus 5.5.
- coordinator then: compaction 12-03 23:35; `coordinator` loaded at the boot 12-03 23:36; `references/record.md` read 12-03 23:37 (last 12-04 13:39).
- worker's skill: `fortress-repo`: SKILL, records, sources, tests-writing; `coordinator`: record, road, skill-rewrite, SKILL, sources → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [INDEX] «You are not the coordinating session: do not follow the boot order in `CLAUDE.md`, and do not read `FACTS.md`, `POSITIONS.md` or `INDEX.md` unless a task names an entry.»
  - [where] «Your report»
  - [where] «The cleanup that the rule called for has run: `explorations/coordinator/process-engineering/facts-rules-of-work-2026-12-04.md` lists the entries removed and the rules of work that the skills lack; put each such rule into the skill part where that report places it.»
  - [where] «Then run the skills' lint, commit the skill and tool changes on this worktree's branch, and report: each change with its old and new words, and the path of the landing draft.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/rows-by-reading-run-2026-12-04.md`
- added `3b4d8cfefb` 12-04 22:03 by this worker; INDEX line in the same commit
- brief: Agent call "Run reproducers for rows known by reading" in C at 12-04 21:45:59, worker `ad65f8838a798ea08`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-03 23:35; `coordinator` loaded at the boot 12-03 23:36; `references/record.md` read 12-03 23:37 (last 12-04 13:39).
- worker's skill: `fortress-repo`: SKILL, tests-running → saw F1.
- the brief's sentences:
  - [where, beside] «Do not edit FACTS: another worker edits it now; your report carries those sentences for the next pass.»
  - [where, INDEX] «Report: `explorations/coordinator/process-engineering/rows-by-reading-run-2026-12-04.md`, with its INDEX line: each row, the program, the command, the output, and the verdict.»
  - [where] «Final message: the same in short.»
- Nothing said on: bringing them together.

#### `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`
- added `2d0c4ada70` 12-05 11:53 by this worker; INDEX line in the same commit
- brief: Agent call "Two owed checks before the next batch" in C at 12-05 11:30:45, worker `a95825c4bfa7335de`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, build-and-caches, compiler, interpreter, tests-writing, exploring, specification, committing; `coordinator`: record → saw F1, F2, F3, C2.
- the brief's sentences:
  - [where, INDEX] «Write your report to `explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, with a header comment of one sentence and an INDEX line in `explorations/coordinator/INDEX.md`, and commit those two paths only (`git add -- <paths>`, `git commit -- <paths>`), then push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge `origin/main` with no edit if refused).»
  - [where] «Final message: each finding's verdict and what follows, in a few lines each.»
  - [where] (later message 12-05 11:54) «Apply your report's record changes now, in the main tree on main.»
  - [where] (later message 12-05 11:54) «Rewrite R-744 and R-1120 with `ledger.py rewrite`, in your report's words; add the new row for the compiled run time with `ledger.py add` (its run is your section 4's).»
  - [where] (later message 12-05 11:54) «PLAN: the two lines at `PLAN.md:795` and `:798` become defaults that inform him, each in one line with what settles it and a pointer to your report; cut no other line.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/skills-residue-2026-12-06.md`
- added `2a146e3643` 12-06 07:11 by this worker; INDEX line in the same commit
- brief: Agent call "Cross-check removed FACTS against the skills" in C at 12-06 06:57:37, worker `add8ee00861dcc429`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, sources, revival-changes, interpreter, compiler, gate, build-and-caches, tests-writing, library, specification, committing; `coordinator`: record, skill-rewrite, road, sources; `cloud-container`: sources → saw F1, F2, C2.
- the brief's sentences:
  - [where] «Do this, reading only, and write one report:»
  - [where, INDEX] «Write the report to `explorations/coordinator/process-engineering/skills-residue-2026-12-06.md`, with a header comment of one sentence and an INDEX line in `explorations/coordinator/INDEX.md`; each candidate with its file and line, the passage quoted, its source, and the reason.»
  - [where] «Final message: the counts by class, the candidate cuts in a few lines each, and the orientation's size against its budget.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/held-audit-2026-12-07.md`
- added `64d9dda55c` 12-07 00:06 by this worker; INDEX line `cc2c4646f7` 12-07 01:03 by the coordinator
- brief: Agent call "Audit the held list's lines" in C at 12-06 23:51:56, worker `a9b695ce25d8abb24`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-06 23:50; `coordinator` not loaded again since that reset (last load 12-06 23:39); `references/record.md` not read since that reset (last read 12-06 23:39).
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes; `coordinator`: SKILL, delegating, record, batch, skill-rewrite, analysis, road, sources; `cloud-container`: SKILL, stops → saw F1, F2, C1b, C2, C3.
- the brief's sentences:
  - [where] «- a question or decision: the review-queue item (`explorations/coordinator/review-queue.md`), the POSITIONS or FACTS entry, or the ledger row that now holds it, or the commit or report that answered it;»
  - [where] «- a task: the commit or report that did it.»
  - [where] «Write your report to `explorations/coordinator/process-engineering/held-audit-2026-12-07.md`, with a one-sentence header comment saying what it audits and finds, then one entry per line in the list's order: the section and time, the line's first words, the verdict (addressed / partly / open), the evidence with file:line or commit, and for "partly" the words that should stay.»
  - [where] «Your final message: the totals, the path, the commit, and any line whose verdict you could not settle.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/plan-consolidation-2026-12-07/REPORT.md`, `coordinator/process-engineering/plan-consolidation-2026-12-07/moves.md`
- `REPORT.md`: added `394fac7795` 12-07 18:48 by this worker; INDEX line in the same commit
- `moves.md`: added `394fac7795` 12-07 18:48 by this worker; INDEX line in the same commit
- brief: Agent call "Consolidate PLAN; landing keeps it so" in C at 12-07 18:15:48, worker `a9a8c1893502e4c0d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-07 17:38; `coordinator` loaded at the boot 12-07 17:38; `references/record.md` read 12-07 17:47 (last 12-07 17:47).
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL, batch → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [together] «After every landing, the record-landing workflow (`explorations/coordinator/tools/record-landing/`, its `README.md`, `routing.md`, `sort.md`, `plan-moves.py`) brings PLAN in line with the landing.»
  - [together] «So yes, consolidate the plan now and update the workflows or whatever needs the landing workflow to do the plan consolidation after every landing." ("The review" is the post-batch review, `explorations/reviews/batch-N-review.md`, written after each landing and before the record-landing workflow runs.)»
  - [together] «Make the record-landing workflow keep PLAN consolidated after every landing: the landed batch's lines, every line the landing built, answered or made stale, moved word for word to PLAN-history under the landing's heading, so that no landed-batch line and no finished item stays in PLAN.»
  - [where, INDEX] «Write your report in `explorations/coordinator/process-engineering/plan-consolidation-2026-12-07/REPORT.md`, with a header comment whose first sentence says what it is, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] «## Your final message»
- Nothing said on: other reports beside it.

#### `coordinator/process-engineering/rebuild-cost-2026-12-08/REPORT.md`
- added `75ebeead1e` 12-08 00:41 by the coordinator; INDEX line in the same commit
- brief: Agent call "Write the rebuild-cost report" in C at 12-08 00:32:00, worker `a723cb01ee470b57b`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 00:14; `coordinator` loaded at the boot 12-08 00:18; `references/record.md` read 12-08 00:19.
- worker's skill: `fortress-repo`: SKILL, committing; `cloud-container`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Write a short report for the curator of the Fortress revival: what the cloud container's rebuild of 23:35:24 UTC on 2026-12-07 cost in tokens.»
  - [where] «## What the report says»
  - [where] «- Write it as `explorations/coordinator/process-engineering/rebuild-cost-2026-12-08/REPORT.md` in the worktree `/home/user/fortress-rebuild-cost`.»
  - [INDEX] «Do not edit INDEX.md.»
  - [where] «- End with a two-line final message: the headline figure and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/report-file-refusal-brief.md`
- added `8cf2597302` 12-08 20:26 by the coordinator; INDEX line `d503b733f2` 12-08 23:03 by the coordinator
- written by the coordinator itself: no brief. Its model then: Opus 5.5. Its skill then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.

#### `coordinator/process-engineering/report-file-refusal-2026-12-08.md`
- added `f3a8804f33` 12-08 20:32 by this session; INDEX line in the same commit
- brief: the first message of headless session ab48f15f, started 12-08 20:26 from C. Models: coordinator Opus 5.5 → session Opus 5.5.
- read with it: the brief file report-file-refusal-brief.md.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, records, committing → saw F1, F2.
- the brief's sentences:
  - [where] (brief file) «# The report-file refusal: the analysis»
  - [where] (brief file) «The refusal to write report, you should try to trace evidence for what could have triggered it, because I don't recall this ever being a problem, or infrequently.»
  - [where] (brief file) «So if this is a recurring problem, we should try to analyze the root cause." His rule, 20:0x UTC: a worker writes its report to a file and commits it, and its final message is a short version of it.»
  - [where] (brief file) «At least: a worker that writes its report through Bash in place of the Write tool; a report-writing worker run as a headless session, which the refusal does not reach; a report file named outside the refused pattern; the parent saving the report from the final message.»
  - [where, INDEX] (brief file) «Your report: `explorations/coordinator/process-engineering/report-file-refusal-2026-12-08.md`, in plain short sentences, with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «End with a final message of at most 10 lines: the path, the commit, the root cause and the proposed wording.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/batch-fallback-removal-2026-12-08.md`
- added `181c45215e` 12-08 21:59 by this worker; INDEX line in the same commit
- brief: Agent call "Remove the batch's journal fallback" in C at 12-08 21:39:49, worker `a151353d41a10546a`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: batch, delegating → saw F1, F2, C3, C4c.
- the brief's sentences:
  - [where] «Since 2026-10-31 a batch's Workflow workers write `REPORT.md`, `record.md` and their decision record with a Bash heredoc (`explorations/coordinator/climb-batch-workflow.js:545`, used at `:597`; the manual `climb-batch-workflow.md:119`), and the curator decided at 20:55 UTC that workers write report files with Bash.»
  - [beside] «The older journal fallback (`3c36c7ba19`, 2026-09-29) stays beside it: each worker also returns the full texts, `reportText` and `recordText`, in its result (`:607`), and the skeptic and the gather write a missing file from the journal with `journal-text.py` (`:672-676`, `:999-1012`).»
  - [beside] «So each worker writes each text twice.»
  - [where, beside] «Correct two wrong statements in the script and its manual (`:543-545`, `:607`, `:672`; manual `:119-120`): the refusal is not "four of climb batch 24's seven workers"; Claude Code refuses every subagent's Write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case.»
  - [where] «Check with `node explorations/coordinator/tools/workflow-scenarios.js` (its header gives the usage): update each scenario that tests the removed fallback, and add one that shows a rung with no `REPORT.md` on its branch reported as a fault.»
  - [where, INDEX] «Write your report with a Bash heredoc with a quoted delimiter to `explorations/coordinator/process-engineering/batch-fallback-removal-2026-12-08.md`, commit it with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Your final message: at most 8 lines, the commit, what changed, the checks' last lines.»
- Nothing said on: bringing them together.

#### `coordinator/process-engineering/mg-same-host-2026-12-12.md`
- added `3cf70eb5ee` 12-12 12:44 by this worker; INDEX line in the same commit
- brief: Agent call "Same-host base timing for P-30" in C at 12-12 12:23:43, worker `a258aca9b937f672f`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-12 12:21; `coordinator` loaded at the boot 12-12 12:21; `references/record.md` read 12-12 12:21.
- worker's skill: `fortress-repo`: SKILL, interpreter → saw F1.
- the brief's sentences:
  - [where] «Do not write FACTS, POSITIONS, PLAN or the review queue: another workflow writes them now.»
  - [where] «## Commit and report»
  - [where] «Commit your changes and your report there, by named paths only.»
  - [together] «Do not push and do not merge into main; the coordinator merges it.»
  - [where] «Write your report to `explorations/coordinator/process-engineering/mg-same-host-2026-12-12.md` with Bash, in a heredoc with a quoted delimiter (`cat > FILE <<'EOF'`), not the Write tool.»
  - [where, INDEX] «Start it with an HTML comment whose first sentence says what the note is, for its INDEX line, and add that line to `explorations/coordinator/INDEX.md` in your commit.»
  - [where] «The report holds: what you changed and why, the commands, the trial's numbers per program with the machine, the cost added to the commit stage in seconds, the compiled check's proposal, and the items that `fortress-repo`'s records part asks of every report.»
  - [where] «End with a short version, ten lines at most, in your final message, with the commit hash.»
- Nothing said on: other reports beside it.

#### `coordinator/process-engineering/p190-record-pass-2026-12-13.md`
- added `127e7ecb3c` 12-12 23:43 by this worker; INDEX line in the same commit
- brief: Agent call "Purge named-table designs under P-190" in C at 12-12 23:30:40, worker `a27195dc671d309f4`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-12 12:21; `coordinator` loaded at the boot 12-12 12:21; `references/record.md` read 12-12 12:21.
- worker's skill: `fortress-repo`: SKILL, worktrees, committing, records; `coordinator`: record, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [where] «## Commit and report»
  - [where] «Write your report to `explorations/coordinator/process-engineering/p190-record-pass-2026-12-13.md` with Bash, in a heredoc with a quoted delimiter, not the Write tool.»
  - [where, INDEX] «Start it with an HTML comment whose first sentence says what the note is, and add its INDEX line to `explorations/coordinator/INDEX.md` in your commit.»
  - [where] «End with a final message of at most 12 lines: the commit hash, the count of changes by file, and each proposed change to POSITIONS, the boot note, the held list or a skill in one line.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/model-regression-test/DESIGN.md`
- added `547249b9f4` 12-13 00:01 by this worker; INDEX line in the same commit
- brief: Agent call "Design a Fable regression test" in C at 12-12 23:39:41, worker `aaf3712b3cf1817b3`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-12 12:21; `coordinator` loaded at the boot 12-12 12:21; `references/record.md` read 12-12 12:21.
- worker's skill: `fortress-repo`: SKILL, committing; `claude-api`: SKILL; `coordinator`: delegating → saw F1, C4c.
- the brief's sentences:
  - [where] «## Report»
  - [where] «Write the design to `explorations/coordinator/process-engineering/model-regression-test/DESIGN.md` with Bash, in a heredoc with a quoted delimiter, not the Write tool.»
  - [where, INDEX] «Start it with an HTML comment whose first sentence says what the note is, and add its INDEX line to `explorations/coordinator/INDEX.md`.»
  - [where] «End with a final message of at most 10 lines: the conditions, the samples, the total cost, and the commit hash.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/process-engineering/opus48-review-2026-12-13.md`
- added `6d301a0976` 12-13 03:45 by this worker; INDEX line `02b008d03b` 12-13 20:27 by session ef29e048
- brief: Agent call "Review Opus 4.8 window's writes" in C at 12-13 03:26:34, worker `a8af476ef1e25d154`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-13 03:25; `coordinator` loaded at the boot 12-13 03:25; `references/record.md` read 12-13 03:25.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: record, SKILL → saw F1, F2, C1b, C2.
- the brief's sentences:
  - [where] «## The report»
  - [where] «Write it to `explorations/coordinator/process-engineering/opus48-review-2026-12-13.md`, with Bash in a heredoc with a quoted delimiter (`cat > FILE <<'EOF'`), not with the Write tool.»
  - [where] «Commit only your report file, by named path (`git add -- PATH` then `git commit -- PATH`), with the footer of `fortress-repo`'s `references/committing.md`, and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` as its own Bash call.»
  - [where] «End with a short version of the findings in your final message.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/opus48-chat-review-2026-12-13.md`
- added `492c534266` 12-13 07:33 by this worker; INDEX line `02b008d03b` 12-13 20:27 by session ef29e048
- brief: Agent call "Audit Opus 4.8's chat replies" in C at 12-13 07:16:47, worker `a37bf906027217fcc`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-13 03:25; `coordinator` loaded at the boot 12-13 03:25; `references/record.md` read 12-13 03:25.
- worker's skill: `fortress-repo`: SKILL, committing, records; `coordinator`: record → saw F1, F2, C2.
- the brief's sentences:
  - [where] «A review already checked every record write of that window and its corrections landed: `explorations/coordinator/process-engineering/opus48-review-2026-12-13.md` and commits `4e27ac4bc3`, `5b2cec6a95`, `dcf6a8eb77`.»
  - [where] «Write the report to `explorations/coordinator/process-engineering/opus48-chat-review-2026-12-13.md` with Bash in a heredoc with a quoted delimiter, not the Write tool.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/fortress-widget-handover-2026-12-15.md`
- added `9bb5a020ea` 12-15 06:13 by the coordinator; INDEX line in the same commit
- the curator's own upload (the handover of the widget session), copied in by the coordinator: no brief.

#### `coordinator/process-engineering/record-growth/rungs-classification.md`
- added `81125715fe` 12-15 06:16 by this worker; INDEX line in the same commit
- brief: Agent call "Classify landed rungs by phase" in C at 12-15 06:09:24, worker `ab44af098daeffb2e`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 05:12; `coordinator` loaded at the boot 12-15 05:13; `references/record.md` read 12-15 05:14.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «## Deliverable 1: the CSV»
  - [where] «## Deliverable 2: the report»
  - [where] «Write the report with Bash, in a heredoc with a quoted delimiter (cat > FILE <<'EOF'), not the Write tool.»
  - [where, INDEX] «Add one INDEX line for the report in explorations/coordinator/INDEX.md, in the file's existing form.»
  - [where, INDEX] «Commit the CSV, the report and the INDEX line by named paths only (git add -- PATHS; git commit -- PATHS), message in the committing part's form with its footer.»
  - [INDEX, beside] «Another worker is rewriting PLAN and the revival page in parallel; your paths do not overlap with its work except INDEX.md — if INDEX conflicts on merge, keep both lines.»
  - [where] «End with a short report in your final message: row count, counts per phase, the ambiguous calls, and the commit hash.»
  - [where] (later message 12-15 06:29) «The reasoning, for your report: the plan's phases did not exist when this work landed; the prelude climb was stopped at the pivot to the library route, not absorbed into phase 5; the record's landed lines assign phases only from batch 5 on, so putting pre-plan rungs into phases 1 to 5 inflates counts the record does not recognize; and the widget's handover already counts these 7 landings as "batches_before_plan", so bucket 0 joins cleanly.»
- Nothing said on: bringing them together.

#### `coordinator/process-engineering/boot-gap-2026-12-15.md`
- added `0db8885d9f` 12-15 16:01 by this worker; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: Agent call "Trace yesterday's promises to carriers" in C at 12-15 15:53:47, worker `ab4e7ad651b90ced7`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [where] «Extract every promise the coordinator made to the curator that something would be persisted or put to him later: the timestamp, the coordinator's words (a short quote), and the carrier it named or implied (boot note, held list, PLAN, review queue, a page, a report file).»
  - [where] «REPORT.»
  - [where] «Write your report to `explorations/coordinator/process-engineering/boot-gap-2026-12-15.md` with Bash (heredoc with a quoted delimiter, `cat > file <<'EOF'`), not the Write tool.»
  - [where] «Commit the report with `git commit -- <path>` and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`.»
  - [where] «End with a short version of section 1 and the fix list in your final message.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/pre-launch-inventory-2026-12-15.md`
- added `2719a0c75a` 12-15 16:50 by this worker; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: Agent call "Pre-launch inventory of open asks" in C at 12-15 16:35:58, worker `af73e70a8298d372d`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL, committing, records → saw F1, F2.
- the brief's sentences:
  - [where] «You write a report for the coordinating session; you change no file but your report.»
  - [together] «The coordinator will put the asks to him one at a time in that order.»
  - [together] «Then PROPOSE THE ORDER of asks for the curator: the launch-gating ones first (his principles review; then the decisions that choose rungs for B0/B1), then rides-the-batch notes the planner folds in, then can-wait items offered but deferrable, each with one line of why it sits where it sits.»
  - [where] «REPORT.»
  - [where] «Write it to `explorations/coordinator/process-engineering/pre-launch-inventory-2026-12-15.md` with Bash (heredoc, quoted delimiter), not the Write tool.»
  - [where] «Final message: the ordered ask list in short form, the stale buckets, and anything undelivered.»
- Nothing said on: an INDEX line; other reports beside it.

#### `coordinator/process-engineering/housekeeping-2026-12-15.md`
- added `d7e1e7b050` 12-15 16:58 by this worker; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: Agent call "Batch 41 housekeeping, disk cleanup" in C at 12-15 16:53:05, worker `afae1ab69111739b1`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «REPORT: write `explorations/coordinator/process-engineering/housekeeping-2026-12-15.md` with Bash (heredoc, quoted delimiter): what was deleted with sizes, what was kept and why, disk before and after, and whether `/MethodClosure.java.orig` remains.»
  - [where] «Final message: GB freed, what was kept, anything surprising.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/gate-sum-fix-2026-12-15.md`
- added `62978c980a` 12-15 17:52 by this worker; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: Agent call "Gate compares compiled tracks summed" in C at 12-15 17:51:16, worker `a785aec8109096deb`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «REPORT: a short section appended is not needed — write `explorations/coordinator/process-engineering/gate-sum-fix-2026-12-15.md` with Bash (heredoc), holding the diff's gist and the three verification outputs.»
  - [where] «Commit the tool, the manual line and the report by named paths, message one line ending with:»
  - [where] «Final message: what changed and the three verification verdicts.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/held-list-loop-2026-12-16.md`
- added `bd5be8c97c` 12-16 02:00 by this worker; INDEX line `a38643d35d` 12-16 02:00 by the coordinator
- brief: Agent call "Study: why corrections don't stick" in C at 12-16 01:46:17, worker `a11d195407167e6bf`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-15 23:21; `coordinator` loaded at the boot 12-15 23:21; `references/record.md` read 12-15 23:21.
- worker's skill: `fortress-repo`: SKILL, library; `coordinator`: SKILL, skill-rewrite, record, sources; `cloud-container`: stops → saw F1, C1b, C2.
- the brief's sentences:
  - [beside] «- The night of 2026-12-15/16, the curator's and the coordinator's messages only: `/tmp/claude-0/s/942566632896/scratchpad/test-first-excerpt.md` (00:05 to 00:47 UTC) and `/tmp/claude-0/s/942566632896/scratchpad/cargo-excerpts.md` (every message of his since 12-07 on cargo cults, folklore, ritual or test first, with the coordinator's message before); two Fable readers' answers on them, `/tmp/claude-0/s/942566632896/scratchpad/fable-answer.md` and `fable-answer2.md` in the same folder.»
  - [where] «Write the report with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/held-list-loop-2026-12-16.md`, in plain short sentences, no tables, with a short summary first that the curator can read on a phone.»
  - [where] «End with the summary in your final message.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/process-engineering/script-test-first-2026-12-18.md`
- added `481fe14d7a` 12-18 23:49 by this worker; INDEX line `42734f73fe` 12-19 00:07 by the coordinator
- brief: Agent call "Draft batch script test-first prompt words" in C at 12-18 23:40:48, worker `a980e42251b3b2983`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, tests-writing, committing; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «Write the draft with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/script-test-first-2026-12-18.md`, commit it by path and push (`git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`).»
  - [where] «Final message: the number of passages, and each passage's current and new words, word for word.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/process-engineering/skill-draft-readable-2026-12-19.md`
- added `89f6d43dc5` 12-19 07:34 by this session; INDEX line `0f66acde56` 12-19 07:39 by the coordinator
- brief: the first message of headless session 683e0d77, started 12-19 07:33 from C. Models: coordinator Opus 5.5 → session Opus 5.5.
- coordinator then: compaction 12-19 00:06; `coordinator` loaded at the boot 12-19 00:06; `references/record.md` read 12-19 00:06.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [INDEX] «You are not the coordinating session: do not follow the boot order in `CLAUDE.md`, and do not read `FACTS.md`, `POSITIONS.md` or `INDEX.md` unless a task names an entry.»
  - [where] «Your report»
  - [where, together] «The point, from the curator's words at about 06:2x UTC on 2026-12-19, after the coordinator put an ask on the batch script's test-first wording and linked a draft (`explorations/coordinator/process-engineering/script-test-first-2026-12-18.md`, which lists passage by passage the script's current and new words, with line numbers): "I skimmed the draft and it is not human readable.»
  - [where] «Write the proposed change into `/home/user/fortress/explorations/coordinator/process-engineering/skill-draft-readable-2026-12-19.md`: a short head that says what it changes and why, then the passage's place and its current and new words.»
  - [where] «Commit that one file by its path, and push nothing.»
  - [where] «In your report, give the exact words of the change and where they go.»
- Nothing said on: other reports beside it.

#### `coordinator/process-engineering/test-rules-map-2026-12-19.md`
- added `9ca2a1a53b` 12-19 09:51 by this worker; INDEX line in the same commit
- brief: Agent call "Map the test rules across texts" in C at 12-19 09:35:37, worker `a941be05aa6924e69`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 07:36; `coordinator` loaded at the boot 12-19 07:38; `references/record.md` read 12-19 07:38.
- worker's skill: `fortress-repo`: SKILL, tests-writing, tests-running, gate, records; `coordinator`: SKILL, batch → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] «Live texts: the `fortress-repo` skill (its `SKILL.md` and parts such as `references/tests-writing.md`, `tests-running.md`, `gate.md`), the `coordinator` skill (`SKILL.md`'s three questions before a test, `references/batch.md`), the batch workflow script `explorations/coordinator/climb-batch-workflow.js` and its manual `climb-batch-workflow.md` (each role's prompt: rung worker, skeptic, judge, gather, review, commit stage), the batch record `explorations/coordinator/CLIMB-BATCH-42.md`, the record-landing workflow's briefs under `explorations/coordinator/tools/record-landing/`, and any other brief or tool prompt that a search finds.»
  - [where] «Change no file but your report.»
  - [where, INDEX, beside] «Write the report with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/process-engineering/test-rules-map-2026-12-19.md`, open it with your answer in plain words, add its line to `explorations/coordinator/INDEX.md` beside the other process-engineering lines, and commit both by their paths (`git commit -- <paths>` after `git add -- <new path>`), with a message ending in these two lines:»
  - [where] «Your final message: a short version of the report, the commit, and the file.»
- Nothing said on: bringing them together.

#### `coordinator/process-engineering/skill-draft-go-covers-batch-2026-12-19.md`
- added `7acbaae9e2` 12-19 11:18 by this session; INDEX line `279b55c7a5` 12-19 11:35 by the coordinator
- brief: the first message of headless session c7bbec95, started 12-19 11:16 from C. Models: coordinator Opus 5.5 → session Opus 5.5.
- coordinator then: compaction 12-19 07:36; `coordinator` loaded at the boot 12-19 07:38; `references/record.md` read 12-19 07:38.
- worker's skill: `coordinator`: SKILL, batch, delegating, skill-rewrite, sources → saw C1b, C3, C4c.
- the brief's sentences:
  - [INDEX] «You are not the coordinating session: do not follow the boot order in `CLAUDE.md`, and do not read `FACTS.md`, `POSITIONS.md` or `INDEX.md` unless a task names an entry.»
  - [where] «Your report»
  - [where] «This touches the curator's role, so it waits for his yes: write it as a proposal file, `explorations/coordinator/process-engineering/skill-draft-go-covers-batch-2026-12-19.md`, and do not edit the skill for it.»
  - [INDEX, beside] «Two faults he named, for your judgement only: a scout's brief that left out a report already on record and in INDEX (`reviews/p102-test-first-2026-12-18.md`); a worker sent to settle the cap of two agents at once, which `references/delegating.md` already states.»
  - [where] «In your report, give each change's exact words and place.»
- Nothing said on: bringing them together.

#### `coordinator/process-engineering/parallel-lanes-2026-12-22.md`
- added `70ca26b27f` 12-22 07:06 by this worker; INDEX line in the same commit
- brief: Agent call "Analyze eight lanes against two" in C at 12-22 06:55:52, worker `ae7a614ca973a5064`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 06:22; `coordinator` loaded at the boot 12-22 06:22; `references/record.md` read 12-22 06:22 (last 12-22 06:23).
- worker's skill: `fortress-repo`: SKILL, committing; `coordinator`: analysis; `cloud-container`: machine → saw F1.
- the brief's sentences:
  - [where] «# What the answer needs»
  - [where] «# The report»
  - [where] «Write it to explorations/coordinator/process-engineering/parallel-lanes-2026-12-22.md, with Bash, in a heredoc with a quoted delimiter, its first line a header comment whose first sentence says what it holds.»
  - [where, INDEX] «Add the note's line to explorations/coordinator/INDEX.md if explorations/coordinator/check-index.sh lists it as missing.»
  - [where] «Your final message, at most 30 lines in plain sentences: the number for the skeptics now and for the next run's workers, the three or four measurements that decide it, what eight did to the machine, and what stays uncertain.»
- Nothing said on: other reports beside it; bringing them together.

## 16. family reviews/batch-NN-review (27 files)

**A report that brings them together:** a series, one per batch; no report over them was announced or exists.

#### `reviews/batch-32-review.md`
- added `c0c35b4f9e` 11-16 05:59 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review, climb batch 32" in C at 11-16 05:40:36, worker `a55a02a9aeaa06fb6`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file review-brief.md.
- coordinator then: compaction 11-16 02:20; `coordinator` loaded at the boot 11-16 02:21; `references/record.md` not read since that reset (last read 11-16 01:41).
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, interpreter, committing; `coordinator`: SKILL, analysis, batch → saw F1, F2, C1a, C3.
- the brief's sentences:
  - [where] «Your final message follows the brief's last paragraph.»
  - [where] (brief file) «You write the combined post-batch review of climb batch 32 of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-32-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the seven defaults of point 2 in one line each; the measure (how many of the eight closed, on which paths); the steps due before the next batch; the three spans' tokens written; the share of briefed agents that read their briefing; what changes climb batch 31's plan; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-31-review.md`
- added `44235432c2` 11-17 05:02 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review, batch 31 run 1" in C at 11-17 04:30:15, worker `a93d2c73bf91d2c7c`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file review-run1-brief.md.
- coordinator then: compaction 11-16 22:45; `coordinator` loaded at the boot 11-16 22:47; `references/record.md` read 11-16 22:47 (last 11-16 22:57).
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes, tests-writing, compiler, gate, interpreter; `coordinator`: SKILL, analysis, batch → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] «Your final message is your report, in the form that the brief's last paragraph gives.»
  - [where] (brief file) «You write the post-batch review of climb batch 31, run 1, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [beside] (brief file) «Two judges ran: one on the merged-diff review, one on a red gate.»
  - [where] (brief file) «The two forks of rung O that had no default on record before tonight (O3, `round` of an `RR64`; O4, a `typecase` arm at a removed name; review-queue items 518 and 519) go to the curator before run 2: state each for him in plain words with its options.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-31-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the measure; the steps due before run 2; the three spans' tokens written; the share of briefed agents that read their briefing; what changes run 2's sections; the three events in one line each; the commit.»
- Nothing said on: bringing them together.

#### `reviews/batch-31b-review.md`
- added `257cae9508` 11-17 10:48 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 31b" in C at 11-17 10:20:25, worker `a943c7fafed876fab`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run2-brief.md.
- coordinator then: compaction 11-17 05:59; `coordinator` loaded at the boot 11-17 05:59; `references/record.md` read 11-17 06:00.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, committing, compiler, library; `coordinator`: batch, analysis, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 31, run 2, which the record calls climb batch 31b, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-31b-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the measure; the steps due before the batch after; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-33-review.md`
- added `a6e73b8d6c` 11-17 23:11 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of batch 33 run 1" in C at 11-17 22:40:48, worker `a2b3b54073efbb593`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run1-brief.md.
- coordinator then: compaction 11-17 17:48; `coordinator` loaded at the boot 11-17 17:48; `references/record.md` read 11-17 17:48.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing, compiler, tests-writing, tests-running; `coordinator`: SKILL, batch, analysis → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 33, run 1, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [together] (brief file) «The curator, Pavol, gave the go for the batch at about 17:1x UTC on 2026-11-17 (dictated, cleaned): "Okay, when these probes come back, update the plan so that if possible they can join, and you have a go for the batch." The coordinator read it as a go for both runs of the record, run 2 launching when run 1 lands.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-33-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the measure; the corrections due in run 2's sections; the steps due before run 2; the three spans' tokens written; the share of briefed agents that read their briefing; the two events in one line each; the commit.»
- Nothing said on: other reports beside it.

#### `reviews/batch-33b-review.md`
- added `8c13a52ec6` 11-18 07:12 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 33b" in C at 11-18 06:44:59, worker `a2eb2235a783a643e`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run2-brief.md.
- coordinator then: compaction 11-18 01:57; `coordinator` loaded at the boot 11-18 01:58; `references/record.md` read 11-18 01:58.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, committing, compiler, tests-writing, tests-running; `coordinator`: SKILL, batch, analysis → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 33, run 2, which the record calls climb batch 33b, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [together] (brief file) «The curator, Pavol, gave the go for the batch at about 17:1x UTC on 2026-11-17 (dictated, cleaned): "Okay, when these probes come back, update the plan so that if possible they can join, and you have a go for the batch." The coordinator read it as a go for both runs of the record, run 2 launching when run 1 lands.»
  - [where] (brief file) «Rung N: the compiler prelude's seven number types as value objects whose classes the code generator writes over hand-written payload classes (P-178, way C's form 2 of `explorations/reviews/carriers-ways-2026-11-13.md`); rung W: one class name for each function expression where two share a source span (row 315); rung G: a varargs parameter compiled as one immutable array of the arguments, under the selector (row 624); rung R: a method of an imported api's trait found by its api on the compiled path (rows 942, 940, 1061).»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-33b-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the measure; the steps due before the batch after; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it.

#### `reviews/batch-34-review.md`
- added `2ea1ad1648` 11-20 19:49 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 34 run 1" in C at 11-20 19:16:52, worker `a9f634dbf370348e6`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run1-brief.md.
- coordinator then: compaction 11-20 14:55; `coordinator` loaded at the boot 11-20 14:55; `references/record.md` read 11-20 14:56.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing, tests-writing, tests-running, compiler; `coordinator`: SKILL, batch, analysis → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 34, run 1, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-34-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the two new rules in one line; the measure; the steps due before run 2; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-34b-review.md`
- added `00bde0ee4e` 11-21 01:39 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 34b" in C at 11-21 01:13:58, worker `a5304e0c4b0b74c8d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run2-brief.md.
- coordinator then: compaction 11-20 14:55; `coordinator` loaded at the boot 11-20 14:55; `references/record.md` read 11-20 14:56.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, tests-writing, build-and-caches, tests-running, interpreter, compiler, library; `coordinator`: SKILL, batch, analysis → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 34, run 2, which the record calls climb batch 34b, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-34b-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the rule's new form in one line; the measures; the steps due before the batch after; the three spans' tokens written; the share of briefed agents that read their briefing; the two events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-35-review.md`
- added `efb603dce1` 11-23 15:02 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 35" in C at 11-23 14:34:49, worker `ab67618867fa875c0`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-run1-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing, tests-writing, tests-running, compiler, interpreter; `coordinator`: SKILL, batch, analysis → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 35, run 1, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «The batch's folder is `explorations/compile-ladder/climb-batch-35/` (`RECORD.md`, `gate/`, `JUDGE-review.md`, `REPAIR-review.md`, `JUDGE-gate.md`, `REPAIR-gate.md`); each rung's `REPORT.md` and `SKEPTIC.md` are under its slug's folder in `explorations/compile-ladder/`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-35-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; the red gate in two lines; the expected-failure rule in one line; P-180's balance; the steps due before run 2; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-35b-review.md`
- added `9d5d21bf57` 11-23 21:15 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 35b" in C at 11-23 21:01:10, worker `ad1681b69ee460f3d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, revival-changes, compiler, specification; `coordinator`: batch, analysis, SKILL → saw F1, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 35b, run 2 of climb batch 35, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «The batch's folder is `explorations/compile-ladder/climb-batch-35b/`; each rung's `REPORT.md` and `SKEPTIC.md` are under its slug's folder in `explorations/compile-ladder/`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-35b-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; gather.1 in two lines; the expected-failure rule in one line; P-180's balance; the steps due before the batch after; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-36-review.md`
- added `d649882e0f` 11-24 07:22 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 36" in C at 11-24 06:54:16, worker `a920cfd36073d5a66`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file review-36-brief.md.
- coordinator then: compaction 11-24 00:29; `coordinator` not loaded again since that reset (last load 11-24 00:24); `references/record.md` not read since that reset (last read 11-24 00:24).
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, compiler, interpreter; `coordinator`: batch, analysis → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write the post-batch review of climb batch 36, run 1 of the record `CLIMB-BATCH-36.md`, of the Fortress revival.»
  - [where, INDEX] (brief file) «You write one file, the review, and one line of `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «The batch's folder is `explorations/compile-ladder/climb-batch-36/`; each rung's `REPORT.md` and `SKEPTIC.md` are under its slug's folder in `explorations/compile-ladder/`.»
  - [where, INDEX] (brief file) «- Write `explorations/reviews/batch-36-review.md`, with the header comment that the reviews beside it carry, and add its line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 20 lines: first each finding that would change a decision of the curator's; then the verdict on the decisions of point 2 in one line each; point 3 in three lines; the expected-failure rule in one line; P-180's balance; the steps due before the batch after; the three spans' tokens written; the share of briefed agents that read their briefing; the three events in one line each; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-36b-review.md`
- added `dcd3f310e7` 11-29 22:17 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 36b" in C at 11-29 21:48:03, worker `a30c255c81532f321`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 23:03; `coordinator` loaded at the boot 11-24 23:03; `references/record.md` read 11-24 23:04.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, committing, compiler, library; `coordinator`: batch, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] «You are the post-batch reviewer of step 3 of "The landing": you only read, you run nothing that builds or tests, and you write one review file, which you commit and push.»
  - [where, INDEX] «Write `explorations/reviews/batch-36b-review.md` with its INDEX line, commit and push.»
  - [where] «Your final message: the decisions in one line each, the ones that are consequential, the three spans' totals, and the steps due.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-37-review.md`
- added `f802c76365` 11-30 04:00 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 37" in C at 11-30 03:34:43, worker `afb4a1770e50dd263`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-24 23:03; `coordinator` loaded at the boot 11-24 23:03; `references/record.md` read 11-24 23:04.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, committing, tests-writing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «You are the post-batch reviewer of step 3 of "The landing": you only read, you run nothing that builds or tests, and you write one review file, which you commit and push.»
  - [where, INDEX] «Write `explorations/reviews/batch-37-review.md` with its INDEX line, commit and push.»
  - [where] «Your final message: the rows fixed and left, by rung; the decisions in one line each and the ones that are consequential; the three spans' totals; and the steps due.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-37b-review.md`
- added `4115f66c48` 11-30 08:52 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 37b" in C at 11-30 08:24:45, worker `a4a672cbe7a85a2c1`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- coordinator then: compaction 11-30 05:05; `coordinator` loaded at the boot 11-30 05:05; `references/record.md` read 11-30 05:06.
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes, interpreter, library, specification, tests-writing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «You are the post-batch reviewer of step 3 of "The landing": you only read, you run nothing that builds or tests, and you write one review file, which you commit and push.»
  - [together] «This is new, and it is the first thing the curator will read.»
  - [beside] «In the run's span other agents of the session worked beside the batch (a post-mortem's scouts, auditors and writer, and two reviews): count the batch itself by its own Workflow folder, give the others as one figure apart, and give what the process stop cost (the two killed rungs' tokens up to 05:14 UTC).»
  - [where, INDEX] «Write `explorations/reviews/batch-37b-review.md` with its INDEX line, commit and push.»
  - [where] «Your final message: the rows fixed and left, by rung; the answer to point 2 in full; the decisions in one line each and the ones that are consequential; the three spans' totals; and the steps due.»

#### `reviews/batch-38-review.md`
- added `47f614fe00` 12-07 11:13 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 38" in C at 12-07 10:44:42, worker `a7e7aee6b0e3fad03`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-07 02:13; `coordinator` loaded at the boot 12-07 02:13; `references/record.md` read 12-07 02:14.
- worker's skill: `fortress-repo`: SKILL, revival-changes; `coordinator`: batch, analysis → saw F1, C3.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-38-review.md`, in the form and sections of `explorations/reviews/batch-37b-review.md` (read its two header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before the next run.»
  - [where] «This span also holds the record's consolidation and other work of those days: say what it holds, by the commits and the boot note's history (`git log -p -- explorations/coordinator/BOOT.md` over the span), and do not attribute all of it to the landing;»
  - [INDEX] «The routing check of the manual's "After the landing: the coordinator's routing", step 2: every open row and question that this run raised, filed with a run of this record, a batch, a parked line of PLAN or the review queue, each checked against POSITIONS and INDEX first.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-38b-review.md`
- added `7241b7a7a7` 12-08 03:20 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 38b" in C at 12-08 02:51:55, worker `a6cf1e9aa77b67cc8`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 00:14; `coordinator` loaded at the boot 12-08 00:18; `references/record.md` read 12-08 00:19.
- worker's skill: `fortress-repo`: SKILL, revival-changes, compiler, interpreter, committing; `coordinator`: batch, SKILL, delegating, sources; `cloud-container`: stops → saw F1, C1b, C3.
- the brief's sentences:
  - [where] «You only read the tree; you write and commit one file, your review, `explorations/reviews/batch-38b-review.md`, and push it.»
  - [INDEX] «Add its INDEX line in the same commit, from its header comment's first sentence, beside `batch-38-review.md`'s line.»
  - [where] «- End with a short final message: the title line, the decisions that landed counted by kind, any finding that would change a decision of the curator's, the three spans' totals, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-38c-review.md`
- added `269de2a65d` 12-08 09:56 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 38c" in C at 12-08 09:32:50, worker `a57c66c23f3f40284`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 06:48; `coordinator` loaded at the boot 12-08 06:48; `references/record.md` read 12-08 06:48 (last 12-08 08:05).
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, build-and-caches; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «Rung commits: D `aa0f065bd9`, C `fb99b32ee9`, E `d371fc0b91`, then the gather's `51295ef063`, `b5bd7378cf`, the review's `2af3c723fd` and the commit stage's `7a2a4bde82`.»
  - [where, INDEX] «The form of your review: `explorations/reviews/batch-38b-review.md`, the review of run 2, and `explorations/reviews/batch-38-review.md`; write `explorations/reviews/batch-38c-review.md` in that form, with its header comments, and add its INDEX line.»
  - [INDEX] «Commit your review and its INDEX line by named paths and push `main` as `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge `origin/main` with no edit if refused).»
  - [where] «Your final message: the review's headline, the decisions that landed in one line each, the items that are no real fork, the three spans' costs, and the commit hash.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-39-review.md`
- added `7e6b5c1ac5` 12-09 05:58 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 39" in C at 12-09 05:27:00, worker `a3a881668003e9a7b`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 23:01; `coordinator` loaded at the boot 12-08 23:02; `references/record.md` read 12-08 23:02.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, interpreter, compiler, library; `coordinator`: batch, analysis → saw F1, C3.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-39-review.md`, in the form and sections of `explorations/reviews/batch-38c-review.md` (read its two header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Write the review file with Bash, in a heredoc with a quoted delimiter (`cat > <file> <<'EOF'`), not with the Write tool: Claude Code refuses a subagent's Write of such a file.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before run 2's launch.»
  - [together] «- Workflow run `wf_97c3708e-7ca`, launched at about 23:04:20 UTC on 2026-12-08 (the coordinator read the clock at 23:04:23 right after the Workflow call).»
  - [where] «The gather's commits `412121e44a` (K), `85e55f6722` (P), `87057ad27f` (L), `6798813cd3` (G), the closes `0b248f94dd`, its record `a82c2b0aa6`; the review's corrections `aaa9992e9c`; the commit stage's `ed7fe1a9a3` (2026-12-09 05:24:02 UTC), pushed with no hold.»
  - [where] «Say what it holds, by the commits and `git log -p -- explorations/coordinator/BOOT.md` over the span, and do not attribute all of it to the batch;»
  - [INDEX] «The routing check of the manual's "After the landing: the coordinator's routing", step 2: every open row and question that this run raised, filed with a run of this record, a batch, a parked line of PLAN or the review queue, each checked against POSITIONS and INDEX first.»
  - [beside] «The steps due before run 2's launch: the record's section 6, "Before the launch", for run 2; and, against run 2's rungs (S, N, W, B) and those of runs 3 and 4, two reports filed during this run: probe A, `explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md` (its section 6, two places that rung S's step 2 must also cover; its drafts D1 and D2; its advice that rung G cover narrowing bridges and rung P's R-1278 fix cover a trait's static parameters, now that G and P have landed), and probe B, `explorations/compile-ladder/plan-40/probes/loaders/REPORT.md` (its draft row and its note for R-1173).»

#### `reviews/batch-39b-review.md`
- added `b9bc773766` 12-09 15:34 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 39b" in C at 12-09 15:04:26, worker `adf7f24757469f99a`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 23:01; `coordinator` loaded at the boot 12-08 23:02; `references/record.md` read 12-08 23:02.
- worker's skill: `fortress-repo`: SKILL, gate, library, revival-changes, interpreter → saw F1.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-39b-review.md`, in the form and sections of `explorations/reviews/batch-39-review.md` (run 1's review: read its two header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Write the review file with Bash, in a heredoc with a quoted delimiter (`cat > <file> <<'EOF'`), not with the Write tool: Claude Code refuses a subagent's Write of such a file.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before run 3's launch.»
  - [where] «The rungs' commits `c27be39363` (S), `ea661910b2` (N), `c156002034` (B), `0bd4e6a5ba` (W); the closes `c7ec795d3c`; the gather's record `aa2e278ecd`; the review's corrections `7a13764909`.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-39c-review.md`
- added `e62bfbded2` 12-09 23:46 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 39c" in C at 12-09 23:16:46, worker `a78760deb7ed5a66d`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-09 17:20; `coordinator` loaded at the boot 12-09 17:21; `references/record.md` read 12-09 17:21.
- worker's skill: `fortress-repo`: SKILL, interpreter, compiler; `coordinator`: batch, analysis → saw F1, C3.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-39c-review.md`, in the form and sections of `explorations/reviews/batch-39b-review.md` (run 2's review: read its header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Write the review file with Bash, in a heredoc with a quoted delimiter (`cat > <file> <<'EOF'`), not with the Write tool: Claude Code refuses a subagent's Write of such a file.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before run 4's launch.»
  - [where] «The rungs' commits `1232ddc856` (D), `e3c1f54137` (V), `1821603602` (O), `b8b4a41d3b` (T); the closes `5392ffa5fc`; the gather's record `a47dd4f1b2`; the review's corrections `c0bf6d90ad`.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-39d-review.md`
- added `2e30118bed` 12-10 08:46 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 39d" in C at 12-10 08:20:10, worker `a08e29e02285fa342`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-09 17:20; `coordinator` loaded at the boot 12-09 17:21; `references/record.md` read 12-09 17:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, records, compiler, interpreter; `coordinator`: batch, analysis, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-39d-review.md`, in the form and sections of `explorations/reviews/batch-39c-review.md` (read its header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Write the review file with Bash, in a heredoc with a quoted delimiter (`cat > <file> <<'EOF'`), not with the Write tool.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before climb batch 40's launch.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-40-review.md`
- added `954455b257` 12-10 17:17 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 40" in C at 12-10 16:47:55, worker `a0d2d19bc3d1d474b`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 12:44; `coordinator` loaded at the boot 12-10 12:44; `references/record.md` read 12-10 12:44.
- worker's skill: `fortress-repo`: SKILL, committing, revival-changes, records, compiler, interpreter, gate; `coordinator`: batch, analysis → saw F1, F2, C3.
- the brief's sentences:
  - [where, INDEX] «**Your output:** `explorations/reviews/batch-40-review.md`, in the form and sections of `explorations/reviews/batch-39d-review.md` (read its header comments and its headings, and as much of its body as you need for the form), with its INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where] «Write the review file with Bash, in a heredoc with a quoted delimiter (`cat > <file> <<'EOF'`), not with the Write tool.»
  - [where] «End your final message with a summary of at most 400 words: the headline, each decision that the review finds consequential (one that would change a decision of the curator's), the list of skill sentences made false, and the steps due before run 2's launch.»
  - [where] «The rungs' commits `e0d4ff0e5e` (F), `8b04e74170` (Y), `3a681df653` (R), `d093e0bbef` (M); the closes `f428b23f37`; the gather's record `3457e78d24`; the review's corrections `6c796d830f`; the gate's tables `eaf3b4ebc5` (16:43:13 UTC), the commit stage's last commit, pushed with no hold.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-40b-review.md`
- added `5fe57de181` 12-11 10:29 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 40b" in C at 12-11 10:05:55, worker `a47627912e0d93ecd`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, interpreter, compiler, committing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «You write one file, your review, and commit and push only that.»
  - [where] «## Your output»
  - [where] «- Write `explorations/reviews/batch-40b-review.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where, INDEX] «Give it a header comment whose first sentence suits an INDEX line, and add that line to `explorations/coordinator/INDEX.md`.»
  - [where] «- Your final message, short: the decisions that landed, one line each; the findings that would change a decision of the curator's; the three spans' tokens written; the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-41-review.md`
- added `aab44a09c9` 12-12 11:16 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 41" in C at 12-12 10:50:38, worker `af550bf808597715a`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-12 00:33; `coordinator` loaded at the boot 12-12 00:33; `references/record.md` read 12-12 00:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing, compiler, interpreter; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «You write one file, your review, and commit and push only that.»
  - [where] «Give each program's compiled step time from the commit stage's logs, against the probes' predictions for this tree: the unboxing probes' floor F1 (`explorations/perf-probes/unboxing-slice3/REPORT.md` and `unboxing-sliceH/REPORT.md`) and the Java step (F-355).»
  - [where] «## Your output»
  - [where] «- Write `explorations/reviews/batch-41-review.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [where, INDEX] «Give it a header comment whose first sentence suits an INDEX line, and add that line to `explorations/coordinator/INDEX.md`.»
  - [where] «- Your final message, short:»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-42-review.md`
- added `bde02a523b` 12-19 00:14 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of batch 42 run 1" in C at 12-18 23:40:38, worker `ad649d3c443b493d7`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, records, tests-running, committing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where, INDEX] «Write the review with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/batch-42-review.md`, add its INDEX line, commit by named paths and push (`fortress-repo`'s committing part; `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`).»
  - [where] «Final message: a short version, with the three spans' counts and the list for run 2.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-42b-review.md`
- added `2e2334a29d` 12-19 17:03 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 42b" in C at 12-19 16:39:55, worker `a2e2cbbec730972f2`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, tests-running, compiler, tests-writing, sources, interpreter, gate, revival-changes, committing; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where, INDEX] «Write the review with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/batch-42b-review.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only (never `git add -A`, `git add .` or `git commit -a`), and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`.»
  - [INDEX] «Check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: the commit; each decision that landed, one line each; the section "For the curator" in short; and the list for run 3 in short.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-42c-review.md`
- added `a851c3bfd5` 12-20 16:10 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 42c" in C at 12-20 15:41:56, worker `a2d4579a2ad3c6de0`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, tests-running, interpreter, tests-writing; `coordinator`: batch; `cloud-container`: SKILL, stops → saw F1, C3.
- the brief's sentences:
  - [where, INDEX] «Write the review with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/batch-42c-review.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only (never `git add -A`, `git add .` or `git commit -a`), and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`.»
  - [INDEX] «Check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: the commit; each decision that landed, one line each; the section "For the curator" in short, with rung P's answer whole; and the list for run 4 in short.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/batch-42d-review.md`
- added `52caaaf3c5` 12-22 19:23 by this worker; INDEX line in the same commit
- brief: Agent call "Post-batch review of climb batch 42d" in C at 12-22 19:06:12, worker `a6319fc0d327b5f9a`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 18:06; `coordinator` loaded at the boot 12-22 18:06; `references/record.md` read 12-22 18:06.
- worker's skill: `fortress-repo`: SKILL, records, committing, revival-changes, tests-running, interpreter, compiler, gate, exploring, library, tests-writing; `coordinator`: SKILL → saw F1, F2, F3, C1b.
- the brief's sentences:
  - [where] «You read, and write only the review: run no build, suite, demo or measurement again.»
  - [where] «The batch closes with this run (P-207): what the run and your review find goes to a gap-ledger row, if a run shows a gap in the tree, or to the list for the next planning; it starts no further run.»
  - [where] «Write `explorations/reviews/batch-42d-review.md` with Bash, in a heredoc with a quoted delimiter, not with the Write tool.»
  - [INDEX] «Add its INDEX line.»
  - [where] «In your final message give at most 2,500 characters: the verdict; what landed otherwise than its brief asked; the findings for the curator; the list for the next planning, one line each with its readiness; the three spans' tokens; the commit.»
- Nothing said on: other reports beside it; bringing them together.

## 17. family reviews/export-rule-616* (4 files)

**A report that brings them together:** yes: one evidence file was announced by the coordinator and exists (`export-rule-616-evidence-2026-12-06.md`); two more files came after it, one of which folded corrections back into it.
- «A worker is now putting all the evidence in one file, with four ways stated neutrally:» (coordinator's reply, C 12-06 23:34:46)
- The brief of the probe worker after it: «Fold into the evidence file each correction of the review's section "Corrections to the file", and the facts of its findings 2 to 5 where the file misstates or omits them, after you check each at its source (git, the tree, `explorations/coordinator/tools/facts-extract.sh`).»

#### `reviews/export-rule-616-2026-12-05.md`
- added `6c7e645634` 12-05 20:17 by the coordinator; INDEX line in the same commit. Note: written by the coordinator from the probe worker's final message; that worker's message says the harness refused its write of a report file.
- brief: Agent call "Probe for the export rule ask" in C at 12-05 19:55:02, worker `a25318c31418a187f`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, specification → saw F1, F2.
- the brief's sentences:
  - [where] «Write your report to `/home/user/fortress/tmp/probe-616/REPORT.md` and give its findings in your final message, short, with the numbers.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/export-rule-616-evidence-2026-12-06.md`
- added `c82f96374e` 12-06 23:50 by this worker; INDEX line in the same commit
- brief: first message of worker `a72059bfe98fea5d4` ("Gather item 616's evidence in one file"), 12-06 23:34:41; the launching call is in no transcript that I read. Models: coordinator not recorded → worker Opus 5.5.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, specification → saw F1, F2.
- the brief's sentences:
  - [where] «Read only, except the one file you write.»
  - [where] «The curator asked for all the evidence on review-queue item 616 (`explorations/coordinator/review-queue.md`, item 616; ledger R-1098) in one file, for a Fable review.»
  - [where, INDEX] «Gather it into `explorations/reviews/export-rule-616-evidence-2026-12-06.md`, with a header comment of one sentence and an INDEX line in `explorations/coordinator/INDEX.md`.»
  - [INDEX] «Commit the file and INDEX only (`git add -- <paths>`, `git commit -- <paths>`), push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (fetch and merge `origin/main` with no edit if refused; if the permission check refuses the push, say so).»
  - [where] «Final message: the file's path, its size, and anything you could not verify.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/export-rule-616-probes-2026-12-07.md`
- added `72cec3d0a1` 12-07 00:42 by this worker; INDEX line in the same commit
- brief: Agent call "Item 616: corrections and probes" in C at 12-07 00:11:47, worker `a484028afa0bf18bd`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-06 23:50; `coordinator` not loaded again since that reset (last load 12-06 23:39); `references/record.md` not read since that reset (last read 12-06 23:39).
- worker's skill: `fortress-repo`: SKILL, build-and-caches, session, worktrees, compiler, records, revival-changes, tests-running, committing, library, exploring, tests-writing, interpreter; `cloud-container`: SKILL, machine → saw F1, F2, F3.
- the brief's sentences:
  - [together] «You finish the evidence for review-queue item 616 (gap-ledger row R-1098) of the Fortress revival, in `/home/user/fortress`, before the coordinator puts the question to the curator.»
  - [together] «Fold into the evidence file each correction of the review's section "Corrections to the file", and the facts of its findings 2 to 5 where the file misstates or omits them, after you check each at its source (git, the tree, `explorations/coordinator/tools/facts-extract.sh`).»
  - [where, INDEX] «Write the probes' results to `explorations/reviews/export-rule-616-probes-2026-12-07.md`, with a one-sentence header comment, its INDEX line after the evidence file's line in `explorations/coordinator/INDEX.md`, and a pointer to it from the evidence file.»
  - [where] «Your final message: what each probe measured, in a few lines each; the corrections you made and any you declined, with why; the defects; the commits.»
- Nothing said on: other reports beside it.

#### `reviews/export-rule-616-dispatch-way-2026-12-07.md`
- added `d7cad9892b` 12-07 01:38 by this worker; INDEX line in the same commit
- brief: Agent call "Item 616: the dispatch way" in C at 12-07 01:07:21, worker `a70deb5c82edcd981`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-06 23:50; `coordinator` not loaded again since that reset (last load 12-06 23:39); `references/record.md` not read since that reset (last read 12-06 23:39).
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where, INDEX] «Write your answer to `explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md`, with a one-sentence header comment, its INDEX line after the probes file's line in `explorations/coordinator/INDEX.md`, the evidence cited at file:line or by command and output.»
  - [where] «Your final message: the answer to each item in a few lines, and what stays unmeasured.»
- Nothing said on: other reports beside it; bringing them together.

## 18. family reviews/items-* and harvest-items* (8 files)

**A report that brings them together:** no report file over them was announced or exists; the outcomes went into the review queue and PLAN.
- «The answer will be a section of its report, and it goes through the same Fable read.» (coordinator's reply, C 12-20 10:12:22)
- «The six questions are settled by research, and a Fable read agrees with every recommendation.» (coordinator's reply, C 12-20 11:02:08)

#### `reviews/items-680-699-2026-12-20.md`
- added `2604180302` 12-20 10:21 by this worker; INDEX line in the same commit
- brief: Agent call "Fold Fable readings into link design" in C at 12-18 10:27:24, worker `a6ce9e32041ac50d8`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, records, worktrees, build-and-caches → saw F1, F2.
- the brief's sentences:
  - [where] «Final message: a short version of what changed and what stays open.»
  - [where, INDEX] (later message 12-20 10:08) «Write it with Bash in a heredoc with a quoted delimiter to `explorations/reviews/items-680-699-2026-12-20.md`, add its INDEX line, commit both by named paths only and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, checking that your INDEX diff holds only your line.»
  - [where] (later message 12-20 10:08) «A climb batch is running: before you commit, check that `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_386b48df-2e8/journal.jsonl` holds no line with `"label":"gather"`; if it does, do not commit, and leave the report at `/tmp/claude-0/s/942566632896/scratchpad/research/items-680-699-2026-12-20.md`.»
  - [where] (later message 12-20 10:08) «In your final message: each item's recommendation in a few lines, and where the report is.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/items-21-281-2026-12-20.md`
- added `369be63bc0` 12-20 16:12 by the coordinator; INDEX line in the same commit
- brief: Agent call "Research items 21 and 281" in C at 12-20 10:08:39, worker `aba30036c382dc8b5`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, worktrees, build-and-caches, tests-running, session → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] «Write the report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/items-21-281-2026-12-20.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from the header comment's first sentence), commit both by named paths only, and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; check that your commit's INDEX diff holds only your line.»
  - [where] «A climb batch is running: before you commit, check that `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_386b48df-2e8/journal.jsonl` holds no line with `"label":"gather"`; if it does, do not commit or push, and leave the report at `/tmp/claude-0/s/942566632896/scratchpad/research/items-21-281-2026-12-20.md` instead.»
  - [where] «In your final message: the recommendation in a few lines, the entries it rests on, the probe's results, and where the report is.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/items-707-708-2026-12-20.md`
- added `369be63bc0` 12-20 16:12 by the coordinator; INDEX line in the same commit
- brief: Agent call "Research items 707 and 708" in C at 12-20 10:08:27, worker `a631522e311a3352c`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring, tests-writing; `coordinator`: SKILL → saw F1, F2, F3, C1b.
- the brief's sentences:
  - [where, INDEX] «Write the report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/items-707-708-2026-12-20.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from the header comment's first sentence), commit both by named paths only, and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; check that your commit's INDEX diff holds only your line.»
  - [where] «A climb batch is running: before you commit, check that `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_386b48df-2e8/journal.jsonl` holds no line with `"label":"gather"`; if it does, do not commit or push, and leave the report at `/tmp/claude-0/s/942566632896/scratchpad/research/items-707-708-2026-12-20.md` instead.»
  - [where] «In your final message: each item's recommendation in a few lines, with its strongest source, and where the report is.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/items-research-fable-read-2026-12-20.md`
- added `369be63bc0` 12-20 16:12 by the coordinator; INDEX line in the same commit. Note: the reader wrote it in scratch, the coordinator committed it.
- brief: the first message of headless session b1831172, started 12-20 10:49 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, tests-writing → saw F1, F2.
- the brief's sentences:
  - [where] «Your final message: in short plain sentences, for each item your verdict (concur, or what instead) and its one strongest reason.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/items-685-689-690-2026-12-20.md`
- added `22a27a6ce3` 12-20 19:42 by this worker; INDEX line in the same commit
- brief: Agent call "Research items 685, 689 and 690" in C at 12-20 19:22:16, worker `ae7f6819c3543758f`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-20 19:01; `coordinator` loaded at the boot 12-20 19:01; `references/record.md` read 12-20 19:01.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, committing → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] «Write the report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/items-685-689-690-2026-12-20.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only, and push at once with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: each item's number and recommendation in a few lines, with its strongest source, whether run 4 needs it, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/harvest-items-2026-12-20.md`
- added `f8823eb5f1` 12-20 19:56 by this worker; INDEX line in the same commit
- brief: Agent call "Research the prelude harvest items" in C at 12-20 19:22:05, worker `ac005c703cfbb3f8b`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-20 19:01; `coordinator` loaded at the boot 12-20 19:01; `references/record.md` read 12-20 19:01.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring, library, worktrees, build-and-caches, session → saw F1, F2, F3.
- the brief's sentences:
  - [where, INDEX] «Write the report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/harvest-items-2026-12-20.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only, and push at once with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: each item's number and recommendation in a few lines, with its strongest source, whether run 4 needs it, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/harvest-items-fable-read-2026-12-20.md`
- added `7997b1c98d` 12-20 20:32 by worker a953d801 ("Record the queue items' research outcomes"); INDEX line in the same commit. Note: the reader wrote it in scratch; a record worker committed it beside its report.
- brief: the first message of headless session 74d85318, started 12-20 19:57 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-20 19:01; `coordinator` loaded at the boot 12-20 19:01; `references/record.md` read 12-20 19:01.
- worker's skill: `fortress-repo`: SKILL, revival-changes, compiler, records → saw F1, F2.
- the brief's sentences:
  - [where] «Your final message: in short plain sentences, for each item your verdict and its one strongest reason.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/items-685-689-690-fable-read-2026-12-20.md`
- added `7997b1c98d` 12-20 20:32 by worker a953d801 ("Record the queue items' research outcomes"); INDEX line in the same commit. Note: the reader wrote it in scratch; a record worker committed it beside its report.
- brief: the first message of headless session 7bd4cc3f, started 12-20 19:43 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-20 19:01; `coordinator` loaded at the boot 12-20 19:01; `references/record.md` read 12-20 19:01.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records → saw F1, F2.
- the brief's sentences:
  - [where] «Your final message: in short plain sentences, for each item your verdict and its one strongest reason.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 19. family reviews/run3-questions* (2 files)

**A report that brings them together:** a report and its second read; no third file.

#### `reviews/run3-questions-2026-12-20.md`
- added `3cbafc93d2` 12-20 16:41 by this worker; INDEX line in the same commit
- brief: Agent call "Research run 3's three questions" in C at 12-20 16:12:39, worker `a3094596e5dc47583`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring; `coordinator`: SKILL → saw F1, F2, F3, C1b.
- the brief's sentences:
  - [where, INDEX] «Write the report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/run3-questions-2026-12-20.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only, and push at once with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: each question's item number and recommendation in a few lines, with its strongest source, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/run3-questions-fable-read-2026-12-20.md`
- added `37e07d2bc9` 12-20 16:53 by the coordinator; INDEX line in the same commit. Note: the reader wrote it in scratch, the coordinator committed it.
- brief: the first message of headless session ca42eb6a, started 12-20 16:42 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring; `coordinator`: SKILL → saw F1, F2, F3, C1b.
- the brief's sentences:
  - [where] «Your final message: in short plain sentences, for each question your verdict and its one strongest reason.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 20. family reviews/sized-bounds* (2 files)

**A report that brings them together:** two reads kept apart on purpose; no file joins them.
- «- It gets the bounds probe's measurements, without the report's list of questions and without the report's one sentence about a table in the checker.» (coordinator's reply, C 12-12 23:13:04)

#### `reviews/sized-bounds-review-2026-12-12.md`
- added `83d36923a5` 12-12 13:38 by this session; INDEX line `120ed5794d` 12-12 13:39 by the coordinator
- brief: the first message of headless session dffff82a, started 12-12 13:28 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-12 12:21; `coordinator` loaded at the boot 12-12 12:21; `references/record.md` read 12-12 12:21.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, committing → saw F1, F2.
- the brief's sentences:
  - [beside] «So that your read is your own, do not read `explorations/reviews/array-design-decisions-2026-12-12.md` or `explorations/coordinator/pages/arrays-in-fortress.html`: they hold other workers' options and recommendations on this subject.»
  - [where] «## Report»
  - [where] «Write your review with Bash, in a heredoc with a quoted delimiter (`cat > FILE <<'EOF2'`), to `explorations/reviews/sized-bounds-review-2026-12-12.md`.»
  - [where] «Commit that one file on `main` by its path (`git add -- FILE`, then `git commit -- FILE`), and do not push.»
  - [where] «End with a final message of at most 15 lines: your recommendation, then the findings on the report that matter.»
- Nothing said on: an INDEX line; bringing them together.

#### `reviews/sized-bounds-blind-2026-12-12.md`
- added `4583e6f26b` 12-12 23:22 by the coordinator; INDEX line in the same commit
- brief: the first message of headless session 2bf04f92, started 12-12 23:15 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-12 12:21; `coordinator` loaded at the boot 12-12 12:21; `references/record.md` read 12-12 12:21.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records; `coordinator`: SKILL → saw F1, F2, C1b.
- the brief's sentences:
  - [where] «Do not read other worktrees under /home/user, other branches, or commits after this checkout's HEAD: they hold later work on the same question that would bias your answer.»
  - [where] «## Report»
  - [where] «Write your review with Bash, in a heredoc with a quoted delimiter (`cat > FILE <<'EOF2'`), to `explorations/reviews/sized-bounds-blind-2026-12-12.md` in this checkout.»
  - [where] «End with a final message of at most 15 lines: your recommendation, the ways you would not build, and your questions for the curator.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 21. family reviews/representation-design* (2 files)

**A report that brings them together:** two reviews nine days apart; nothing announced.

#### `reviews/representation-design-review-2026-12-13.md`
- added `7584d88f11` 12-13 23:18 by this worker; INDEX line in the same commit
- brief: Agent call "Consistency review of four docs" in C at 12-13 22:56:20, worker `ab443a846c5dd820c`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing → saw F1.
- the brief's sentences:
  - [where] «**Report:** write `explorations/reviews/representation-design-review-2026-12-13.md` with Bash (heredoc with a quoted delimiter, not the Write tool).»
  - [where] «Sort the findings by what each needs: (a) must go to the curator (changes a decision of his or touches a model line); (b) fix in the documents before the batch plan (with the fix named); (c) sound as written.»
  - [where, INDEX] «Add the report's one INDEX line in `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] «Commit your report and the INDEX line by name, footer per `.claude/skills/fortress-repo/references/committing.md`, push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` (on rejection: `git fetch origin main && git merge --no-edit FETCH_HEAD`, push again).»
  - [where] «Final message: the (a) findings in full, the (b) list in one line each, and the verdict.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/representation-design-types-2026-12-22.md`
- added `3fa93f7391` 12-22 11:23 by this worker; INDEX line in the same commit
- brief: Agent call "Representation design against all types" in C at 12-22 11:04:56, worker `a73475ea1dd977144`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 11:01; `coordinator` loaded at the boot 12-22 11:01; `references/record.md` read 12-22 11:01.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [INDEX] «INDEX finds the rest.»
  - [INDEX] «INDEX's line for the review, and any ledger row or FACTS entry that your work establishes.»
  - [where] «If it prints more, leave the main tree alone, keep the files in that folder with the exact commit steps in a `LAND.md`, and say so in your final message.»
  - [where] «Write report files with Bash heredocs, not the Write tool.»
  - [where] «Your final message is a short version for the coordinator, at most 400 words: what holds, what was wrong and is corrected, what still needs a measurement or a decision, and the commit.»
  - [together] (later message 12-22 11:23) «Change no default: say in the item what the evidence now favours, and that the coordinator will put 675 to the curator next.»
  - [together] (later message 12-22 11:23) «Answer with the commit and the places of item 675's passages that I must read before I put it to the curator, in at most 100 words.»
- Nothing said on: other reports beside it.

## 22. family reviews/array* (5 files)

**A report that brings them together:** nothing announced that joins them; each file has its own brief.

#### `reviews/arrays-primer-2026-11-17.md`
- added `2b9bc1fd4e` 11-17 23:03 by the coordinator; INDEX line in the same commit. Note: the page worker wrote it in scratch (another added the compiled path), the coordinator committed it.
- brief: Agent call "Write the arrays teaching page" in C at 11-17 21:43:04, worker `ab986d78d3a4cc62b`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 11-17 17:48; `coordinator` loaded at the boot 11-17 17:48; `references/record.md` read 11-17 17:48.
- worker's skill: `fortress-repo`: SKILL, revival-changes → saw F1.
- the brief's sentences:
  - [together] «I read the opening part of the specification.»
  - [INDEX] «Search INDEX for more (`'index:array'`).»
  - [together] «Commit nothing; the coordinator commits it and publishes the page.»
  - [where] «Your final message, at most 10 lines: the two files; the page's sections; each example program and its walk verdict; any claim you could not verify; each older report that you found out of date, with what changed.»
- Nothing said on: other reports beside it.

#### `reviews/arrays-timing-2026-12-07.md`
- added `cd8ec00702` 12-07 19:04 by this worker; INDEX line in the same commit
- brief: Agent call "Review for the arrays-timing ask" in C at 12-07 18:50:46, worker `adbff732e7856fb95`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: `/clear` 12-07 17:38; `coordinator` loaded at the boot 12-07 17:38; `references/record.md` read 12-07 17:47 (last 12-07 17:47).
- worker's skill: `fortress-repo`: SKILL, records, committing → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] «Write the review that backs one ask to the curator (Pavol, who decides the project's questions), and commit and push it as `explorations/reviews/arrays-timing-2026-12-07.md`, with its line in `explorations/coordinator/INDEX.md`.»
  - [together] «- PLAN (`explorations/coordinator/PLAN.md`), phase 4, step 2 (climb batch 39: the walls under the one library toward a matrix and the library's `DOT` compiled and timed), and phase 5; consolidated today, its report `explorations/coordinator/process-engineering/plan-consolidation-2026-12-07/REPORT.md`, decision D1.»
  - [where] «## Your final message»
  - [where, INDEX] (later message 12-07 21:28) «Search INDEX for every note on the compiled path's costs before you write: `explorations/coordinator/tools/facts-extract.sh 'index:transaction*'`, `'index:speed*'`, `'index:profile*'`, `'index:boxing'`, and read at least `explorations/perf-probes/transactions/REPORT.md` (a check of `inATransaction()` before every read and write of a mutable variable, outside `atomic` too: 64 % of a loop over an array with mutable locals; R-641), `explorations/reviews/transaction-checks-ways-2026-11-17.md`, `explorations/reviews/parallelism-foundations-2026-11-08.md` (its questions on the store and transactions), `explorations/reviews/speed-roadmap-2026-11-20.md` (its first stage), review-queue items 509, 22 and 205, P-169 (the compiled store's reads and writes tracked by array and index in a transaction), F-351 and F-358.»
  - [where] (later message 12-07 21:28) «Commit only the review, with `git commit --`, and push `main`.»
  - [where] (later message 12-07 21:28) «Your final message: what changed, and whether the recommendation changed.»
- Nothing said on: other reports beside it.

#### `reviews/array-design-decisions-2026-12-12.md`
- added `5c53dfd698` 12-12 06:02 by this worker; INDEX line in the same commit
- brief: Agent call "Write the array-design decision review" in C at 12-12 05:43:52, worker `a6fb5b7cc4c554def`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-12 00:33; `coordinator` loaded at the boot 12-12 00:33; `references/record.md` read 12-12 00:33.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [where] «Climb batch 41, running now, adds the grain knob and a leaf in `mul` (P-186), the per-call-site lookup table and the arm run in place (`explorations/coordinator/CLIMB-BATCH-41.md`); count its effect as the new floor where the probes' F1 approximates it.»
  - [where] «## Your final message»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/array-store-memory-model-2026-12-13.md`
- added `f1269d5e03` 12-13 20:21 by this worker; INDEX line `8672dbb7de` 12-13 20:23 by the coordinator
- brief: Agent call "Check fork 3b against the memory model" in C at 12-13 20:02:00, worker `a0b421fc874009c18`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-13 03:25; `coordinator` loaded at the boot 12-13 03:25; `references/record.md` read 12-13 03:25.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Write the report to `explorations/reviews/array-store-memory-model-2026-12-13.md` with Bash in a heredoc with a quoted delimiter, not the Write tool: the answer first (meets / does not meet / meets with a condition), then the sentences, then the code finding.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/arrays-page-review-2026-12-14.md`
- added `fb83cd6461` 12-14 23:17 by this worker; INDEX line in the same commit
- brief: Agent call "Review Arrays in Fortress page" in C at 12-14 23:05:25, worker `a0755bdf7dac805f2`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: compaction 12-14 21:49; `coordinator` loaded at the boot 12-14 21:49; `references/record.md` read 12-14 21:49.
- worker's skill: `fortress-repo`: SKILL, records → saw F1, F2.
- the brief's sentences:
  - [where] «Write your report with Bash (a heredoc with a quoted delimiter, cat > FILE <<'EOF'), not the Write tool, to /home/user/fortress/explorations/reviews/arrays-page-review-2026-12-14.md.»
  - [where, INDEX] «Add one line for it to explorations/coordinator/INDEX.md in the reviews section (the form of the neighboring lines: the path and the header comment's first sentence).»
  - [where] «Your final message: the counts (self-inconsistencies, stale claims), the three worst of each in one line apiece, your recommendation with its reason, and the commit hash.»
- Nothing said on: other reports beside it; bringing them together.

## 23. family reviews/numeral* (3 files)

**A report that brings them together:** nothing announced.

#### `reviews/numeral-places-637-638-archaeology-2026-12-08.md`
- added `994f8f7713` 12-08 07:00 by this worker; INDEX line in the same commit
- brief: Agent call "Archaeology for items 637 and 638" in C at 12-08 06:51:21, worker `a9f2714df6d697cbd`. Models: coordinator Opus 5.5 → worker Sonnet 5.5.
- coordinator then: compaction 12-08 06:48; `coordinator` loaded at the boot 12-08 06:48; `references/record.md` read 12-08 06:48.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «For the revival's lines, which rung or batch wrote them (the commit message names it; `explorations/compile-ladder/*/REPORT.md` holds its reasons: cite the section).»
  - [where, INDEX] «Write your report to `explorations/reviews/numeral-places-637-638-archaeology-2026-12-08.md` in the worktree, with a header comment whose first sentence says what it holds, and add that INDEX line to `explorations/coordinator/INDEX.md` there.»
  - [where] «End with a short summary: each of the seven points in two or three lines, with the commit hash of your report.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/numeral-places-audit-2026-12-08.md`
- added `20b43383df` 12-08 08:35 by this worker; INDEX line in the same commit
- brief: Agent call "Audit of numerals at every place" in C at 12-08 07:47:26, worker `ab0281cf88c98b672`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-08 06:48; `coordinator` loaded at the boot 12-08 06:48; `references/record.md` read 12-08 06:48 (last 12-08 06:52).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, interpreter, compiler, records, tests-writing, tests-running, committing → saw F1, F2.
- the brief's sentences:
  - [where] «For each departure, name the ledger row that holds it, or write a draft row line in the ledger's template (`facts-extract.sh 'doc:explorations/fortress-gap-ledger.md#The row template'`) for one that no row holds; do not run `ledger.py add`.»
  - [where] «Your report: `explorations/reviews/numeral-places-audit-2026-12-08.md`, with the programs in `explorations/reviews/numeral-places-audit/`, in the worktree `/home/user/fortress-r637` (branch `review-637`).»
  - [where, INDEX] «Give the report a header comment whose first sentence says what it holds, add that INDEX line to `explorations/coordinator/INDEX.md` there, commit by named paths (`git add -- PATHS`, `git commit -- PATHS`), and push with `git push -u origin review-637`.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/numerals-beside-typed-values-2026-12-22.md`
- added `7d770c1743` 12-22 13:53 by this worker; INDEX line in the same commit
- brief: Agent call "How numerals beside typed values went wrong" in C at 12-22 11:55:12, worker `a74be2e53a9fdb528`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 11:01; `coordinator` loaded at the boot 12-22 11:01; `references/record.md` read 12-22 11:01.
- worker's skill: `fortress-repo`: SKILL, build-and-caches, committing; `cloud-container`: container-loss; `coordinator`: record, SKILL → saw F1, C1b, C2.
- the brief's sentences:
  - [where] «**What the curator wrote**, reading the page "What the checker does" (its report: `explorations/reviews/checker-explained-2026-12-22.md`), at 11:5x UTC on 2026-12-22:»
  - [INDEX] «INDEX finds the reviews on numerals.»
  - [INDEX] «The report `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, with a section "In short" of at most 300 words at its head, the programs under `explorations/perf-probes/numeral-pairs/` with one command that runs them, INDEX's lines, and any ledger row or FACTS entry that your work establishes; you may write FACTS.»
  - [where] «Write report files with Bash heredocs, not the Write tool.»
  - [where] «Your final message, at most 350 words in plain sentences: where it went wrong and by whose words, what happens today, the way that you recommend with what it changes, the decisions of the curator's that it touches, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

## 24. family reviews/c4-* (2 files)

**A report that brings them together:** nothing announced.

#### `reviews/c4-fortress-way-2026-11-15.md`
- added `615eac60a9` 11-15 18:03 by this worker; INDEX line in the same commit
- brief: Agent call "Review: C4 against the Fortress way" in C at 11-15 17:44:23, worker `a5568d6fcb8e5e612`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, exploring → saw F1, F3.
- the brief's sentences:
  - [where] «For every limit that the walk-through boxes at a line (its report listed rows 133, 156, 142, 731, 307, 144, 158, 177, 988, 989, 140 and 141; find the boxes in `explorations/microgpt-walk/src/` for the full list), say: what the line would be without the limit, as the specification and the library allow it (cite the specification's sentence; if the specification itself refuses the terse form, say so: that is the language, not a gap); the row's status in the gap ledger today; whether the terse form runs under walk today (try it, on a copy of the program under another component name, in a scratch folder with a private caches folder); and what stands between the tree and the terse form, with your estimate in rungs.»
  - [INDEX] «One line for it in `explorations/coordinator/INDEX.md`, in the same commit.»
  - [where] «Your final message is read by the coordinator: the commit; which limits are the language and which are gaps, with rungs; your verdict on each of his points in one line; the sketches in one line each; the diffs that are right today; the questions for him.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/c4-genesis-2026-12-08.md`
- added `a649fff6d0` 12-08 16:03 by the coordinator; INDEX line in the same commit. Note: the scout wrote it in scratch, the coordinator committed it under a header of its own.
- brief: Agent call "Trace genesis of C4's flat layout" in C at 12-08 15:56:50, worker `aac6ef5865d04a62e`. Models: coordinator Opus 5.5 → worker Sonnet 5.5.
- coordinator then: `/clear` 12-08 14:45; `coordinator` loaded at the boot 12-08 14:47; `references/record.md` read 12-08 14:47.
- worker's skill: loaded no skill and read no skill part.
- the brief's sentences:
  - [INDEX] «It keeps all model weights in one flat parameter vector `p` and takes each weight matrix as `view(p, i)`, whose shape comes from `matShape(i)`, an `if` chain over the index (the source comment calls this "tactic 2/8: one vector, nine views"); it keeps the corpus as one padded integer matrix ("tactic 3/5"); its data layout follows Aaron Hsu's flat style of APL.»
  - [INDEX] «Start from `explorations/run-c4/design.md`, `explorations/run-c4/tour.md`, `explorations/run-c3/survey.md`, `explorations/microgpt-port.md`, and the INDEX lines that `explorations/coordinator/tools/facts-extract.sh 'index:WORDS'` prints for words such as C4, flat, Hsu, microGPT, run-c.»
  - [where] «Write the result to `/tmp/claude-0/s/942566632896/scratchpad/c4-genesis.md`, at most 6,000 characters, in three sections matching the three points, every claim cited.»
  - [where] «Your final message: the path, and a summary of at most 10 lines.»
- Nothing said on: other reports beside it; bringing them together.

## 25. family reviews/small-* (2 files)

**A report that brings them together:** nothing announced.

#### `reviews/small-integer-conversions-2026-12-18.md`
- added `0d21c20048` 12-18 01:44 by the coordinator; INDEX line in the same commit. Note: the coordinator wrote the file from this headless reader's answer and added its own check; the answer and prompt are in the study's `evidence/`.
- brief: the first message of headless session 59d02bab, started 12-18 01:40 from C. Models: coordinator Opus 5.5 → session Fable 5.
- coordinator then: compaction 12-18 01:00; `coordinator` not loaded again since that reset (last load 12-18 00:45); `references/record.md` not read since that reset (last read 12-18 00:45).
- worker's skill: loaded no skill and read no skill part.
- the brief's sentences:
  - [where] «Answer in your final message, under 1,200 words, in plain short sentences:»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/small-types-float-coercions-2026-12-19.md`
- added `fefb2706c6` 12-19 19:14 by this worker; INDEX line in the same commit
- brief: Agent call "Sources check of the small types' coercions" in C at 12-19 18:51:58, worker `aaf56bd193fca4003`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, exploring, build-and-caches, committing → saw F1, F2, F3.
- the brief's sentences:
  - [where, INDEX] «Write your report with Bash in a heredoc with a quoted delimiter to `explorations/reviews/small-types-float-coercions-2026-12-19.md`, add its INDEX line (`explorations/coordinator/INDEX.md`, from its header comment's first sentence), commit both by named paths only, and push with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`.»
  - [INDEX] «Another worker may commit INDEX too: check that your commit's INDEX diff holds only your line.»
  - [where] «In your final message: the answer in a few lines, what is left open for the curator if anything, and the commit.»
- Nothing said on: other reports beside it; bringing them together.

## 26. family reviews/process-* (2 files)

**A report that brings them together:** nothing announced.

#### `reviews/process-dead-ends-2026-11-23.md`
- added `021521d809` 11-23 11:35 by the coordinator; INDEX line in the same commit. Note: the worker wrote it in scratch, the coordinator copied it in.
- brief: Agent call "Fable review of the process's dead ends" in C at 11-23 11:29:06, worker `ab17b1add1f911d63`. Models: coordinator Opus 5.5 → worker Fable 5.2.
- read with it: the brief file fable-process-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, records, exploring, sources; `coordinator`: SKILL, analysis, delegating → saw F1, F2, F3, C1b.
- the brief's sentences:
  - [where] (brief file) «You read; you write one file, your review; you build nothing and run no test.»
  - [where] (brief file) «## Output»
  - [where] (brief file) «Write the review to `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/process-review/process-dead-ends-2026-11-23.md`, with a header comment of one sentence that says what it is.»
  - [together] (brief file) «A batch is running and lands on `main` in the next hours, so commit nothing: the coordinator commits your file.»
  - [where] (brief file) «- Your final message, at most 15 lines: the dead ends in order of cost, each with its fix in one line; the findings that would change a decision of his; the review's path.»
- Nothing said on: an INDEX line; other reports beside it.

#### `reviews/process-map-2026-12-19.md`
- added `f35e5dd74f` 12-19 10:11 by this worker; INDEX line in the same commit
- brief: Agent call "Map the project's processes" in C at 12-19 09:57:38, worker `a5a13c5bd9d058236`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- coordinator then: compaction 12-19 07:36; `coordinator` loaded at the boot 12-19 07:38; `references/record.md` read 12-19 07:38.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL, skill-rewrite, batch, delegating, record, road, analysis → saw F1, F2, C1b, C2, C3, C4c.
- the brief's sentences:
  - [INDEX] «Then the data that would help him decide whether now is the time for this work, gathered where it is cheap: the counts of landed changes that he has not read on the two pages (`explorations/coordinator/pages/skill-drafts.html` and `fortress-repo-changes.html`, which say how far he has read); the skills' size and its growth (git history of `.claude/skills/`); the record's stated intent to shrink the skills back to principles, and where it stands (search the held list `explorations/coordinator/HELD.md`, its lines of 2026-11-02 and 2026-11-17 among them, `explorations/reviews/skills-writing-principles.md`, PLAN, the review queue and INDEX with `explorations/coordinator/tools/facts-extract.sh 'index:WORDS'`); and a few concrete examples, from the current skills, of a rule written as triggers and exemptions next to one written as a principle with its purpose, his distinction in the first held line of 2026-12-19.»
  - [beside] «Two reports of today are inputs, not to be redone: `explorations/reviews/batch-workflow-explained-2026-12-19.md` (the batch workflow, its roles, about 180 role rules beyond the skills) and `explorations/coordinator/process-engineering/test-rules-map-2026-12-19.md` (the test rules across texts, with two questions for him); say where their questions sit on your map.»
  - [where] «Change no file but your report.»
  - [where] «Write the report with Bash, in a heredoc with a quoted delimiter, to `explorations/reviews/process-map-2026-12-19.md`.»
  - [where, INDEX, beside] «Add its INDEX line to `explorations/coordinator/INDEX.md` beside the other reviews lines.»
  - [INDEX, beside] «Other sessions commit INDEX.md too: before you commit, check that your diff of INDEX.md holds only your own line.»
  - [where] «Your final message: a short version of the report, the commit, and the file.»
- Nothing said on: bringing them together.

## 27. family coordinator/CLIMB-BATCH-NN (14 files)

**A report that brings them together:** a series of batch records; nothing that joins them was announced.

#### `coordinator/CLIMB-BATCH-31.md`
- added `98dbf519ed` 11-13 23:25 by this worker; INDEX line in the same commit
- brief: Agent call "Planner: climb batch 31 record" in C at 11-13 22:59:50, worker `a0f7b4446e8a86e41`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` not read since that reset (last read 11-09 17:20).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, records, committing; `coordinator`: batch, SKILL → saw F1, F2, C1a, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-31.md`, and run the probes that it needs.»
  - [beside] (brief file) «A probe of merging the five number traits with their objects in the interpreter's library runs beside you (`explorations/compile-ladder/plan-31/probes/number-object-merge.md`, when it is committed).»
  - [where] (brief file) «Of the ways review's three ways that answer `true` he said: "I think one is fine and I don't think I have categorically excluded it before." Way 1 of that message is the ways review's way B: a numeral goes to the most specific declaration that takes it, by its own conversion if need be, and its default is the last resort.»
  - [where] (brief file) «P-46 and P-49 do not hold this case yet; a record writer adds it before the launch, so cite the review and these words, and plan the rung by them.»
  - [where] (brief file) «If a rung of yours cannot be designed without one of these, say so at the head of your final message.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch, so put each one at the head of your final message, with its options and what each costs.»
  - [beside] (brief file) «Leave `/home/user/fortress-base32` and `/home/user/fortress-probe-y` in place: another probe's worktree was seeded from the first, and the second is kept for the curator's decision.»
  - [beside] (brief file) «A probe that builds and runs suites, and two workers that write pages, run beside you.»
  - [where] (brief file) «- Commit as you go, the record and your probe notes under `explorations/compile-ladder/plan-31/` (its `probes/` folder holds the reports above: add beside them, change nothing of them), on `main`, by named paths only (`git add -- <new files>`, then `git commit -m MSG -- <paths>`), each message ending with exactly these two lines, whatever footer the harness suggests, with no model name:»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measure before, and what the batch should take off it; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/CLIMB-BATCH-32.md`
- added `2545c8e43a` 11-15 18:19 by this worker; INDEX line in the same commit
- brief: Agent call "Planner: climb batch 32, the model's notation" in C at 11-15 18:05:18, worker `abf52bf474c0a9741`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file planner-32-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, records, build-and-caches, library; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-32.md`, and run the probes that it needs.»
  - [where] (brief file) «If you find that one of them is a gap after all, say so at the head of your final message with the specification's sentence.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch: put each one at the head of your final message, with its options and what each costs.»
  - [beside] (brief file) «Four CPUs; two workers that write pages run beside you.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork; then the runs and their rungs, with the line of the model that each frees and its reproducer; what the batch shares with climb batch 31 and whether the order matters; the measure before and after; what is left out; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/CLIMB-BATCH-33.md`
- added `91029fdea7` 11-17 16:18 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 33" in C at 11-17 15:32:20, worker `a7cbdd74bf621a350`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-33-brief.md.
- coordinator then: compaction 11-17 15:26; `coordinator` loaded at the boot 11-17 15:26; `references/record.md` read 11-17 15:27 (last 11-17 15:27).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, tests-running; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-33.md`, and run the probes that it needs.»
  - [where] (brief file) «It reaches the curator only if the probe shows a real fork: then put it at the head of your final message with its options.»
  - [where] (brief file) «Probe it first, in scratch, on both libraries, far enough to size its rungs and to show whether form 2 holds; if the probe shows that it fails, or that another of the review's forms is clearly better, say so at the head of your final message with the evidence.»
  - [where] (brief file) «A consequential fork goes to the curator as an ask before the launch, so put each one at the head of your final message, with its options and what each costs, in the terms of its source (for the carriers, the review's ways and forms).»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measures before, and what the batch should move; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
  - [where] (later message 11-17 17:07) «The record has changed since your commits: the Fable review made 12 corrections (`explorations/coordinator/climb-batch-33-review.md`), and the coordinator took fork N4 the other way, so read it again before you edit.»
  - [where] (later message 11-17 17:07) «Final message at most 10 lines.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/CLIMB-BATCH-34.md`
- added `1e6d3a7d54` 11-18 09:35 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 34 with rehearsal probe" in C at 11-18 08:45:27, worker `abcfa3fd019879d8e`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-34-brief.md.
- coordinator then: compaction 11-18 01:57; `coordinator` loaded at the boot 11-18 01:58; `references/record.md` read 11-18 01:58.
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, session, compiler, tests-writing; `coordinator`: batch, SKILL → saw F1, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-34.md`, and run the probes that it needs.»
  - [where] (brief file) «Commit the probe's report and patch under `explorations/compile-ladder/plan-34/probes/` as you go, so that a stop of the usage limit loses nothing.»
  - [where] (brief file) «Put each consequential fork at the head of your final message, with its options and what each costs.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [beside] (brief file) «A record-landing workflow runs beside you until its end; touch none of its files (FACTS, POSITIONS, PLAN, the review queue, the ledger's rows that it writes).»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md` only after the record-landing has ended (`git log -1 --format=%s` on `main` naming its revival page commit), else name it in your final message.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision left out above; then the probe's walls, in order, each with its row and its rung or its batch; the runs and their rungs, with what each rung builds, its reproducer and its `landsOnlyWith`; the measures before, and what the batch should move; what is left for the batch after; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/CLIMB-BATCH-35.md`
- added `2fcf2a0acb` 11-23 09:36 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 35, housekeeping" in C at 11-23 09:05:59, worker `aa3656c46b59d0ca2`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-35-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, worktrees, session, build-and-caches, tests-running, tests-writing, specification, compiler; `coordinator`: batch, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-35.md`, and run the probes that it needs.»
  - [where] (brief file) «Group the fixes into rungs by the file and the declaration they edit, so that the gather merges the rungs cleanly: several small fixes in one file, such as walk's load check of overloads in `OverloadedFunction.java`, make one rung, with one test each.»
  - [where] (brief file) «Put each consequential fork at the head of your final message.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [beside] (brief file) «A skill writer edits `.claude/skills/fortress-repo/references/revival-changes.md`, `compiler.md` and `tests-running.md` beside you, in the main tree; touch none of the skill's files, and cite the skill by section, not line, in the rungs' sections.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork and anything that needs a decision; then the runs and their rungs, each rung with its rows and what it fixes; the fixes you dropped after checking, and why; the forks of group (b), in order, in one line each; the skill passages that go; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/CLIMB-BATCH-36.md`
- added `fb9cabb6b5` 11-24 01:13 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 36" in C at 11-24 00:21:33, worker `ac60b4333b8bb07fb`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-36-brief.md.
- coordinator then: compaction 11-23 21:30; `coordinator` loaded at the boot 11-23 21:30; `references/record.md` read 11-23 21:31.
- worker's skill: `fortress-repo`: SKILL, revival-changes, records, worktrees, session, build-and-caches, compiler, tests-running; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write its batch record, `explorations/coordinator/CLIMB-BATCH-36.md`, and run the probes that it needs.»
  - [where] (brief file) «Put each such fork at the head of your final message.»
  - [where] (brief file) «If it no longer serves, say why at the head of your final message.»
  - [where, INDEX] (brief file) «Add the record's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each fork whose default would reverse a decision of his, and each consequential fork with its default; then the runs and their rungs, each rung with its rows and what it fixes; the fixes you dropped after checking, and why; the skill passages that go; the disk need; the estimate; the edits that you want in PLAN, the ledger or the review queue; your commits.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/CLIMB-BATCH-37.md`
- added `5c0776421d` 11-29 18:06 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 37: the small defects" in C at 11-29 17:27:57, worker `a1c8bb1ad966d86a7`. Models: coordinator Fable 5.2 → worker Opus 5.5.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 11-24 23:03; `coordinator` loaded at the boot 11-24 23:03; `references/record.md` read 11-24 23:04.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, tests-writing, committing, compiler; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write the batch record and its generator, commit and push them; you make no fix.»
  - [beside] (brief file) «Six workers sorted every open row by the size of its fix: `explorations/compile-ladder/plan-37/triage/slice-1.md` to `slice-6.md`, each with a table and, at its end, the rows classed `small` grouped by the file that the fix edits, the rows found `stale`, and the rows whose text is wrong.»
  - [where] (brief file) «A rung with many rows tells its worker to take them one at a time, each with its own commit, and to report a row that turns out not to be small instead of widening the fix.»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Your final message: the runs and their rungs with the rows of each; the count of rows taken and left out; anything that should stop a launch.»
- Nothing said on: an INDEX line; bringing them together.

#### `coordinator/CLIMB-BATCH-38.md`
- added `13cf5acb8d` 12-05 12:02 by this worker; INDEX line `bdd40c6420` 12-05 12:03 by the coordinator
- brief: Agent call "Plan climb batch 38" in C at 12-05 11:30:30, worker `a51f87327d68598b5`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, tests-writing, committing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «You write the batch record and its generator, commit and push them; you make no fix.»
  - [where] (brief file) «Each landed batch since climb batch 36 left a list for the batch after, on its line in phase 4: climb batch 36's line, which climb batch 36b's adds to, and the lines of climb batch 37 and 37b, with the reviews that they name (`explorations/reviews/batch-36-review.md` to `batch-37b-review.md`).»
  - [where] (brief file) «Add the rows that `explorations/compile-ladder/plan-37/triage/slice-1.md` to `slice-6.md` class `small` and that neither run of climb batch 37 took (`CLIMB-BATCH-37.md` names what each run took).»
  - [where] (brief file) «Add the rows filed since 2026-12-04 whose fix is small: R-1240, R-1247, R-1248, R-1252, R-1254, R-1255, R-1256, and R-700, each with its `XXX` test (`explorations/coordinator/process-engineering/rows-by-reading-run-2026-12-04.md`).»
  - [where] (brief file) «A rung with many rows takes them one at a time, each with its own commit, and reports a row that turns out not to be small.»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Your final message: the runs and their rungs with the rows of each; the forks; the count of rows taken and left out; anything that should stop a launch.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/CLIMB-BATCH-39.md`
- added `e83fd504d8` 12-08 20:12 by this worker; INDEX line in the same commit
- brief: Agent call "Plan climb batch 39" in C at 12-08 19:35:09, worker `a8e35864a59a862cd`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «- Your report goes in your final message.»
  - [where] «The harness can refuse a subagent's Write of a report file; the batch record, PLAN's change, the generator and any probe notes are the work itself, not a report, so write and commit those.»
  - [beside, together] «Another worker writes in `/home/user/fortress-c5` and `explorations/run-c5/`; do not touch either.»
  - [where] (brief file) «You write PLAN's change, the batch record and its generator, and commit and push them.»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Your final message: the runs and their rungs with the rows of each; the forks; the count of rows taken and left out; the probes and what each found; anything that should stop a launch.»
  - [together] (later message 12-08 19:51) «The coordinator reads P-51 as settling it ("the type inference rules unified across contexts"); the curator may still override that.»
  - [where] (later message 12-08 20:43) «Your final message: the runs and their rungs, what you added and from which source, anything left out with its reason, in at most 15 lines.»
- Nothing said on: an INDEX line.

#### `coordinator/CLIMB-BATCH-40.md`
- added `254031338b` 12-10 00:29 by this worker; INDEX line `0a87a54be7` 12-10 02:47 by the coordinator
- brief: Agent call "Plan climb batch 40" in C at 12-09 23:48:23, worker `a2189350a9967ab39`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 12-09 17:20; `coordinator` loaded at the boot 12-09 17:21; `references/record.md` read 12-09 17:21.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] (brief file) «You write the batch record, its generator and a proposed change of PLAN, and commit them on your branch.»
  - [where] (brief file) «Write the change that PLAN needs, line by line with each moved line, in `explorations/compile-ladder/plan-40/plan-change.md`; the coordinator applies it after the landing.»
  - [where] (brief file) «Write each row you need filed, in the row template's form with `?` in its number cell, in `explorations/compile-ladder/plan-40/rows-to-file.md`, each with its reproducer's run.»
  - [where] (brief file) «- The lists for the batch after in the post-batch reviews of runs 1 to 3: `explorations/reviews/batch-39-review.md`, `batch-39b-review.md` and `batch-39c-review.md` (run 3's lists name the rows that go to climb batch 40, not run 4).»
  - [together] (brief file) «The coordinator reads your record again against run 4's landing before the launch.»
  - [where] (brief file) «So for the wall of the model's own types under the checker, list each error site in C4, the APL program and the Fable C5 with its cause; plan the checker's or the library's or the vocabulary's fix for each that one of them can clear; and write each site whose fix needs a model line as a diff in `explorations/compile-ladder/plan-40/model-diff.md`, with its cause and why no other repair clears it.»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Your final message: the runs and their rungs with the rows of each; the forks; the model diff's sites, if any; the count of rows taken and left out; the probes and what each found; anything that should stop a launch.»
- Nothing said on: an INDEX line; other reports beside it.

#### `coordinator/CLIMB-BATCH-41.md`
- added `594b9f38d3` 12-12 00:28 by this worker; INDEX line `9e1a9445b3` 12-12 00:51 by the coordinator
- brief: Agent call "Plan climb batch 41" in C at 12-11 23:36:34, worker `a2238b7d6853f04c1`. Models: coordinator Opus 5.5 → worker Opus 5.5.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 12-10 21:06; `coordinator` loaded at the boot 12-10 21:06; `references/record.md` read 12-10 21:06 (last 12-11 17:20).
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, library, committing, interpreter, tests-writing, build-and-caches, worktrees, session; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «Write your report files with Bash, in heredocs with a quoted delimiter, not with the Write tool.»
  - [where] (brief file) «You write the batch record, its generator and a proposed change of PLAN, and commit them on your branch.»
  - [where] (brief file) «Write the change that PLAN needs, line by line with each moved line, in `explorations/compile-ladder/plan-41/plan-change.md`.»
  - [where] (brief file) «Write each row you need filed, in the row template's form with `?` in its number cell, in `explorations/compile-ladder/plan-41/rows-to-file.md`, each with its reproducer's run.»
  - [where] (brief file) «- **Today's probes,** each with its patch and test beside its report:»
  - [where] (brief file) «Write that step's design, as a change to the gate's scripts and the workflow's manual, in `explorations/compile-ladder/plan-41/gate-step.md`; the coordinator applies it to the workflow.»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Your final message:»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/CLIMB-BATCH-42.md`
- added `6bd65e9026` 12-15 17:49 by this worker; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: Agent call "Plan climb batch 42 (B0 brim)" in C at 12-15 17:16:18, worker `a829b84d331f6a509`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «You plan climb batch 42 and write its batch record, `explorations/coordinator/CLIMB-BATCH-42.md`.»
  - [where] «Commit it with `git commit -- explorations/coordinator/CLIMB-BATCH-42.md`, the message one line ending with:»
  - [where] «Final message: the batch's rungs with one line each, the pieces you rejected with reasons, the estimated cost, and the open questions the record flags for the curator.»
  - [together] (later message 12-15 18:55) «(7) Section 6's base-build step — the base build stands built at /home/user/fortress-base42 at 6bd65e9026 with code identical to main's head; before the launch the coordinator checks it out at the base hash (every later commit touches explorations/ only).»
- Nothing said on: an INDEX line; other reports beside it.

#### `coordinator/CLIMB-BATCH-43.md`, `coordinator/CLIMB-BATCH-44-notes.md`
- `CLIMB-BATCH-43.md`: added `64b86bac61` 12-23 03:07 by this worker; INDEX line `c6a95cf2ea` 12-23 03:20 by the coordinator. Note: the first draft under this name was renamed to `CLIMB-BATCH-44-notes.md` by `a8290bc312` (12-23 03:10); the file as it stands was written again by the same worker and committed as `b81a4e33d7` (03:19).
- `CLIMB-BATCH-44-notes.md`: added `64b86bac61` 12-23 03:07 by this worker; INDEX line `c6a95cf2ea` 12-23 03:20 by the coordinator; born as `coordinator/CLIMB-BATCH-43.md`
- brief: Agent call "Plan climb batch 43, known fixes" in C at 12-23 02:53:07, worker `a1a922aaa333f8942`. Models: coordinator Opus 5.6 → worker Opus 5.6.
- coordinator then: compaction 12-22 19:11; `coordinator` not loaded again since that reset (last load 12-22 18:06); `references/record.md` not read since that reset (last read 12-22 18:06).
- worker's skill: `fortress-repo`: SKILL, worktrees, build-and-caches, compiler, session, committing, tests-running, gate; `coordinator`: batch; `cloud-container`: SKILL → saw F1, C3.
- the brief's sentences:
  - [where] «Plan climb batch 43 of the Fortress revival, in /home/user/fortress: write its batch record, `explorations/coordinator/CLIMB-BATCH-43.md`, and its block in the batch script, checked and committed, so that it can be launched on the curator's go.»
  - [where] «Write its section from the report and leave one marked place for the series' final form, which I give you when the probe ends.»
  - [where] «Final message, at most 3,000 characters: the rungs, one line each with their size and what they touch; the runs and why; what you left out against the list and why; the questions for him, or none; the estimate; the check's result; what I must still give you or do before the launch.»
  - [where] (later message 12-23 03:08) «Write what you had gathered for the other rungs into a file beside it, explorations/coordinator/CLIMB-BATCH-44-notes.md, without polishing it: the next planner starts from it.»
  - [where] (later message 12-23 03:08) «Run the scenario checker, commit, push, and report in at most 1,500 characters: the rungs with their files and sizes, why nothing in them needs his judgement, the estimate in time and tokens, and anything that I must do before the launch.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

## 28. family coordinator/climb-batch-NN-review (16 files)

**A report that brings them together:** a series of checks, one per record; nothing that joins them was announced.

#### `coordinator/climb-batch-31-review.md`
- added `c1bb43519e` 11-13 23:44 by this worker; INDEX line in the same commit
- brief: Agent call "Check of climb batch 31's record" in C at 11-13 23:28:41, worker `ad2c4fb74f76e9f20`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file check-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, revival-changes, gate → saw F1.
- the brief's sentences:
  - [where] (brief file) «Write your findings to `explorations/coordinator/climb-batch-31-review.md`: a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made, a point for the coordinator to decide, a point that would change a decision of the curator's.»
  - [where, INDEX] (brief file) «Add the review's line to `explorations/coordinator/INDEX.md`.»
  - [beside] (brief file) «- Two workers that write pages commit under `docs/` and `explorations/` beside you.»
  - [where] (brief file) «Your final message, at most 15 lines: first, any finding that would change a decision of the curator's or that should hold the launch; then what you corrected; the reproducers' verdicts; the forks that you judge consequential; the merge verdict; the launch's exact arguments and the steps left for the coordinator; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/climb-batch-32-review.md`
- added `8cd248e418` 11-15 18:29 by this worker; INDEX line in the same commit
- brief: Agent call "Check of climb batch 32's record" in C at 11-15 18:21:38, worker `a8371b48c54d216d8`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file check-32-brief.md.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, committing, library; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [beside] (brief file) «Climb batch 31 is planned beside this one (`explorations/coordinator/CLIMB-BATCH-31.md`) and the curator chooses the order: say what the two batches share (the record names `Functionals.scala` with rung N of climb batch 31, and perhaps walk's `OverloadedFunction.java`), and whether either order needs a rung of the second to be planned again.»
  - [where] (brief file) «Write your findings to `explorations/coordinator/climb-batch-32-review.md`: a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made, a point for the coordinator to decide, a point that would change a decision of the curator's.»
  - [where, INDEX] (brief file) «Add the review's line to `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Your final message, at most 15 lines: first, any finding that would change a decision of the curator's or that should hold the launch; then what you corrected; the reproducers' verdicts; whether the team's own text allows each form; the forks that you judge consequential; the merge verdict and what the order of the two batches needs; the launch's exact arguments and the steps left for the coordinator; your commits.»
  - [where] (later message 11-15 18:34) «The coordinator's rulings on your findings, for you to write into `explorations/coordinator/CLIMB-BATCH-32.md` and into the generator's lists, since you hold the record and the lists in context.»
  - [beside] (later message 11-15 18:34) «Then run `lists32.py`, `gen32.py`, `check32.js` and the scenario checker on a spliced scratch copy again, write the block again (still not installed), check every briefing key that you touched with `facts-extract.sh --check`, commit by named paths with the same footer, push if `main` holds no other agent's unpushed commit, and answer in at most eight lines: what changed, the checks' counts, your commits.»
- Nothing said on: bringing them together.

#### `coordinator/climb-batch-33-review.md`
- added `2783d2242f` 11-17 16:31 by this worker; INDEX line in the same commit
- brief: Agent call "Fable review of batch 33" in C at 11-17 16:20:13, worker `a665924e8f60f8ec5`. Models: coordinator Opus 5.5 → worker Fable 5.2.
- read with it: the brief file check-33-brief.md.
- coordinator then: compaction 11-17 15:26; `coordinator` loaded at the boot 11-17 15:26; `references/record.md` read 11-17 15:27 (last 11-17 15:27).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, tests-running, tests-writing; `coordinator`: SKILL, batch → saw F1, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «A consequential fork goes to the curator before the launch: name each at the head of your final message, with its options in the terms of its source.»
  - [where] (brief file) «Write your findings to `explorations/coordinator/climb-batch-33-review.md`: first a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made; a point for the coordinator to decide before the launch; a point that would change a decision of the curator's.»
  - [where, INDEX] (brief file) «Add the review's line to `explorations/coordinator/INDEX.md`, from its header comment's first sentence.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork, or that there is none; then each point for the coordinator to decide before the launch; what you corrected in the record; the reproducers' verdicts, rung by rung; the merge verdict; the estimate; your commits.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-34-review.md`
- added `178fd02f96` 11-20 10:23 by the coordinator; INDEX line in the same commit
- brief: the first message of headless session 3de95bd4, started 11-20 10:09 from C. Models: coordinator Opus 5.5 → session Fable 5.2.
- coordinator then: compaction 11-18 12:35; `coordinator` loaded at the boot 11-18 12:36; `references/record.md` read 11-18 12:36 (last 11-18 12:36).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [where] «The batch script's skeptic checks that line, or the failure that the rung's section names, against the run, and may make a "Skeptic's trim" commit that makes the change smaller in the forms of the code around it, its behaviour unchanged (`explorations/coordinator/climb-batch-workflow.md`, "Skeptic").»
  - [where] «A consequential fork goes to the curator before the launch: name each at the head of your final message, with its options in the terms of its source.»
  - [where] «Write your findings to `explorations/coordinator/climb-batch-34-review.md`: first a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made; a point for the coordinator to decide before the launch; a point that would change a decision of the curator's.»
  - [where, INDEX] «Add the review's line to `explorations/coordinator/INDEX.md`, from its header comment's first sentence.»
  - [where] «Your final message, at most 18 lines: first, each consequential fork, or that there is none; then each point for the coordinator to decide before the launch; what you corrected in the record; the reproducers' verdicts, rung by rung; the merge verdict; the estimate; your commits.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-35-review.md`
- added `5952f89e28` 11-23 09:47 by this worker; INDEX line in the same commit
- brief: Agent call "Fable review of batch 35's record" in C at 11-23 09:38:07, worker `ad5c971f8b9031e1f`. Models: coordinator Opus 5.5 → worker Fable 5.2.
- read with it: the brief file check-35-brief.md.
- coordinator then: compaction 11-21 07:51; `coordinator` loaded at the boot 11-21 07:52; `references/record.md` read 11-21 07:54 (last 11-21 07:54).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, tests-running, session, interpreter, compiler → saw F1.
- the brief's sentences:
  - [together] (brief file) «One thing changed on `main` after the planner read the skill: the skill writer's `f4b33d0fad` and its cold-read fixes edit `fortress-repo`'s `revival-changes.md`, `compiler.md` and `tests-running.md`; the code is unchanged since the base, `295c215c2c`.»
  - [where] (brief file) «A consequential fork goes to the curator before the launch: name each at the head of your final message, with its options in the terms of its source.»
  - [where] (brief file) «Write your findings to `explorations/coordinator/climb-batch-35-review.md`: first a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made; a point for the coordinator to decide before the launch; a point that would change a decision of the curator's.»
  - [where, INDEX] (brief file) «Add the review's line to `explorations/coordinator/INDEX.md`, from its header comment's first sentence.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork, or that there is none; then each point for the coordinator to decide before the launch; what you corrected in the record; the reproducers' verdicts, rung by rung; the merge verdict; the estimate; your commits.»
- Nothing said on: other reports beside it.

#### `coordinator/climb-batch-36-review.md`
- added `9bbd1bab2b` 11-24 01:24 by this worker; INDEX line in the same commit
- brief: Agent call "Fable review of climb batch 36" in C at 11-24 01:15:15, worker `af5052c3f8319b84f`. Models: coordinator Opus 5.5 → worker Fable 5.2.
- read with it: the brief file check-36-brief.md.
- coordinator then: compaction 11-24 00:29; `coordinator` not loaded again since that reset (last load 11-24 00:24); `references/record.md` not read since that reset (last read 11-24 00:24).
- worker's skill: `fortress-repo`: SKILL, revival-changes, worktrees, build-and-caches, tests-running; `coordinator`: SKILL → saw F1, C1b.
- the brief's sentences:
  - [beside] (brief file) «Another worker changes the gate's step 7 to that tonight; it is not yours to review.»
  - [where] (brief file) «A consequential fork goes to the curator before the launch: name each at the head of your final message, with its options in the terms of its source.»
  - [where] (brief file) «Write your findings to `explorations/coordinator/climb-batch-36-review.md`: first a short section for the curator in plain words (what you checked, what you found, what you changed), then each finding with its evidence, sorted by what it needs: a change of the record that you made; a point for the coordinator to decide before the launch; a point that would change a decision of the curator's.»
  - [where, INDEX] (brief file) «Add the review's line to `explorations/coordinator/INDEX.md`, from its header comment's first sentence.»
  - [where] (brief file) «Your final message, at most 18 lines: first, each consequential fork, or that there is none; then each point for the coordinator to decide before the launch; what you corrected in the record; the reproducers' verdicts, rung by rung; the merge verdict; the estimate; your commits.»
- Nothing said on: bringing them together.

#### `coordinator/climb-batch-37-review.md`
- added `08f132b647` 11-29 18:34 by this worker; INDEX line in the same commit
- brief: Agent call "Fable check of climb batch 37's record" in C at 11-29 18:09:30, worker `ac5570c4b0fd61f82`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file planner-brief.md.
- coordinator then: compaction 11-24 23:03; `coordinator` loaded at the boot 11-24 23:03; `references/record.md` read 11-24 23:04.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, tests-writing, committing, compiler, specification; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where, INDEX] «Then write `explorations/coordinator/climb-batch-37-review.md` in the form of the last one (with its INDEX line): what you checked, each change with its reason, and at its end "For the curator": what the batch does in plain short sentences, the rows that you took out and why, and each question, or that there is none.»
  - [where] «Your final message: the changes, the rows taken out, the questions or "no question", and whether anything should stop the launch.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-38-review.md`
- added `52047b29d2` 12-05 12:29 by this session; INDEX line in the same commit
- brief: the first message of headless session d8c720a7, started 12-05 12:04 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-04 21:57; `coordinator` loaded at the boot 12-04 21:57; `references/record.md` read 12-04 21:58.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, tests-writing; `coordinator`: SKILL, batch → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] «The curator gave this review its go in advance (the coordinator skill, `references/batch.md`, "The go": one Fable review reads each coming batch record before the launch).»
  - [where] «Write your review to `explorations/coordinator/climb-batch-38-review.md`, with a header comment of one sentence that says what you checked and found, and a second history comment, as the review of climb batch 37's record has; end it with the questions for the curator, if any, each with its ways and a default, and what, if anything, stops the launch.»
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md` beside climb batch 37's review's line.»
  - [where, INDEX] «Commit only the record, the review and INDEX, with `git add -- <paths>` and `git commit -- <paths>`; do not push.»
  - [where] «Your final message: the corrections, the rows taken out, the questions for the curator, and what stops the launch.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-39-review.md`
- added `db1717be69` 12-08 20:41 by this session; INDEX line in the same commit
- brief: the first message of headless session 034fe6cc, started 12-08 20:14 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- read with it: the brief file fable-review-brief.md.
- coordinator then: compaction 12-08 18:37; `coordinator` loaded at the boot 12-08 18:49; `references/record.md` read 12-08 18:49.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, interpreter, library, committing, build-and-caches, session, tests-writing; `coordinator`: batch, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [where] (brief file) «## Your report»
  - [INDEX] (brief file) «`explorations/coordinator/climb-batch-39-review.md`, with its INDEX line in `explorations/coordinator/INDEX.md`, and your corrections of `CLIMB-BATCH-39.md`, committed by named paths only (`git add -- <new path>`, then `git commit -- <paths>`), and pushed with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` as a Bash call of its own (fetch and merge `origin/main` with no edit if refused).»
  - [where] (brief file) «Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-40-review.md`
- added `bcb829a574` 12-10 01:00 by this session; INDEX line `0a87a54be7` 12-10 02:47 by the coordinator
- brief: the first message of headless session 1da5c1be, started 12-10 00:30 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- read with it: the brief file fable-review-brief.md.
- coordinator then: compaction 12-09 17:20; `coordinator` loaded at the boot 12-09 17:21; `references/record.md` read 12-09 17:21.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, interpreter, library, committing, build-and-caches, session, tests-writing; `coordinator`: batch, SKILL → saw F1, F2, C1b, C3.
- the brief's sentences:
  - [together] (brief file) «The planner reads the loaders `FlatData.fss` and `FlatData2.fss` as the programs' own files, so their `parseRow` lines are in the diff.»
  - [where] (brief file) «## Your report»
  - [INDEX] (brief file) «Add no INDEX line: the coordinator adds it at the merge.»
  - [where] (brief file) «Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines.»
- Nothing said on: other reports beside it.

#### `coordinator/climb-batch-41-review.md`
- added `73427e0f66` 12-12 01:14 by this session; INDEX line `9de45034c5` 12-12 01:17 by the coordinator
- brief: the first message of headless session eb825045, started 12-12 00:51 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- read with it: the brief file fable-review-brief.md.
- coordinator then: compaction 12-12 00:33; `coordinator` loaded at the boot 12-12 00:33; `references/record.md` read 12-12 00:33.
- worker's skill: `fortress-repo`: SKILL, records, revival-changes, compiler, interpreter, library, committing, tests-writing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] (brief file) «The curator's go of 2026-12-12: "go for batch 41 after the Fable review"; the Fable review of each batch record has a go in advance. -->»
  - [where] (brief file) «## Your report»
  - [where] (brief file) «Write the report file with Bash, in a heredoc with a quoted delimiter.»
  - [INDEX] (brief file) «Add no INDEX line: the coordinator adds it at the merge.»
  - [where] (brief file) «Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-42-review.md`
- added `b896948bf0` 12-15 18:55 by the coordinator; INDEX line `009e85367f` 12-15 23:22 by the coordinator
- brief: the first message of headless session e6271c1a, started 12-15 18:39 from C. Models: coordinator Fable 5 → session Fable 5.1.
- coordinator then: `/clear` 12-15 15:31; `coordinator` loaded at the boot 12-15 15:32; `references/record.md` read 12-15 15:33.
- worker's skill: `fortress-repo`: SKILL, compiler, tests-writing; `coordinator`: SKILL, batch → saw F1, C1b, C3.
- the brief's sentences:
  - [where] «Write your review with Bash (cat > file <<'EOF' heredoc) to explorations/coordinator/climb-batch-42-review.md: numbered checks, each with its verdict and evidence; then 'Questions for the curator' only for genuine decisions not taken; then one line, the launch is safe on this record or what must change first.»
  - [where] «Commit it: git commit -- explorations/coordinator/climb-batch-42-review.md, message one line ending with two trailer lines: 'Co-Authored-By: Claude <noreply@anthropic.com>' and 'Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB'.»
  - [where] «Final message: your verdicts in short form.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/climb-batch-42-review-2026-12-18.md`
- added `9991d81aae` 12-18 14:11 by this session; INDEX line in the same commit
- brief: the first message of headless session 70280f77, started 12-18 13:47 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-18 01:00; `coordinator` loaded at the boot 12-18 10:01; `references/record.md` read 12-18 10:02.
- worker's skill: `fortress-repo`: SKILL, revival-changes, build-and-caches, committing, tests-running; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «Write your review with Bash, in a heredoc with a quoted delimiter, to `explorations/coordinator/climb-batch-42-review-2026-12-18.md`, for the curator in place of his reading the record: each check with its verdict and evidence; each change you made, with its reason; your judgement on the run's size and the gather; and, last, anything that should hold the launch, or "nothing holds the launch".»
  - [INDEX] «Add its INDEX line.»
  - [where] «Commit the review and the record by named paths and push: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`.»
  - [where] «Your final message: the verdict, the changes in one line each, and whether anything holds the launch.»
- Nothing said on: other reports beside it; bringing them together.

#### `coordinator/climb-batch-42b-review-2026-12-19.md`
- added `4707abcdd1` 12-19 03:37 by this session; INDEX line in the same commit
- brief: the first message of headless session df90a5de, started 12-19 03:15 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-19 00:06; `coordinator` loaded at the boot 12-19 00:06; `references/record.md` read 12-19 00:06.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, compiler, tests-writing, tests-running, gate; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «Write your review to `explorations/coordinator/climb-batch-42b-review-2026-12-19.md`: what you checked and how, each change you made with its reason, the record's questions (a consequential one at its default, named as such), and a last line that says whether anything holds run 2's launch.»
  - [where] «Write the review with Bash, in a heredoc with a quoted delimiter.»
  - [where] «Commit the record and the review by their paths with the footer that `fortress-repo`'s committing part gives, and push with the one command that it gives.»
  - [where] «Your final message: in short plain sentences, the changes, the questions and the verdict.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/climb-batch-42c-review-2026-12-19.md`
- added `6080a7c1a2` 12-19 20:57 by this session; INDEX line in the same commit
- brief: the first message of headless session 73041e9c, started 12-19 20:37 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-19 11:27; `coordinator` loaded at the boot 12-19 11:33; `references/record.md` read 12-19 11:33.
- worker's skill: `fortress-repo`: SKILL, revival-changes, committing, records, tests-writing; `coordinator`: batch → saw F1, F2, C3.
- the brief's sentences:
  - [where] «Write your review to `explorations/coordinator/climb-batch-42c-review-2026-12-19.md`: what you checked and how, each change you made with its reason, the record's questions (a consequential one at its default, named as such), and a last line that says whether anything holds run 3's launch.»
  - [where] «Write the review with Bash, in a heredoc with a quoted delimiter.»
  - [where] «Commit the record and the review by their paths with the footer that `fortress-repo`'s committing part gives, and push with the one command that it gives.»
  - [where] «Your final message: in short plain sentences, the changes, the questions and the verdict.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/climb-batch-42d-review-2026-12-20.md`
- added `c91b8e6799` 12-20 20:38 by this session; INDEX line `553c51702e` 12-20 21:13 by the coordinator
- brief: the first message of headless session f84552bf, started 12-20 20:18 from C. Models: coordinator Opus 5.5 → session Fable 5.1.
- coordinator then: compaction 12-20 19:01; `coordinator` loaded at the boot 12-20 19:01; `references/record.md` read 12-20 19:01.
- worker's skill: `fortress-repo`: SKILL, revival-changes, tests-running, specification, committing; `coordinator`: batch → saw F1, C3.
- the brief's sentences:
  - [where] «Check too that each section follows the curator's principles P-203 (tests of one kind as a family of cases in one file), P-204 (consolidate before complicating) and P-205 (a complex rung briefed from a concrete design prototyped by probes, never from a vague aim), that no rung builds a pinning program or a timing half (his hold of 09:50 UTC on 2026-12-20, `explorations/coordinator/HELD.md`), and that no section restates what the `fortress-repo` skill holds.»
  - [beside] «A probe of the dispatch suite's C6 still runs beside you and may add an eleventh rung later; leave C6's place as the planner left it.»
  - [where] «Write your review to `explorations/coordinator/climb-batch-42d-review-2026-12-20.md`: what you checked and how, each change you made with its reason, the record's questions (a consequential one at its default, named as such), and a last line that says whether anything holds run 4's launch.»
  - [where] «Write the review with Bash, in a heredoc with a quoted delimiter.»
  - [where, beside] «Other workers may commit to `main`: commit the record and the review by their paths with the footer that `fortress-repo`'s committing part gives, and push with the one command that it gives; if the push is refused, `git fetch origin main && git merge --no-edit FETCH_HEAD` and push again.»
  - [where] «Your final message: in short plain sentences, the changes, the questions and the verdict.»
- Nothing said on: an INDEX line; bringing them together.

## 29. family coordinator/*-docket (2 files)

**A report that brings them together:** two dockets; the later one starts from the earlier.
- The brief of the 11-15 docket: «A review of the plan, `explorations/reviews/plan-review-2026-11-10.md`, sections 6 and 7; a docket of 2026-11-10 sorted the items on the road to the switch-over, `explorations/coordinator/switchover-docket-2026-11-10.md`.»

#### `coordinator/switchover-docket-2026-11-10.md`
- added `c0f43ee67a` 11-13 23:07 by the coordinator; INDEX line in the same commit. Note: the worker wrote it in scratch on 11-10, the coordinator committed it on 11-13.
- brief: Agent call "Sort the switch-over questions" in C at 11-10 13:15:04, worker `af4ecd4e1d7fe8cbe`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- coordinator then: compaction 11-10 12:36; `coordinator` not loaded again since that reset (last load 11-10 12:11); `references/record.md` not read since that reset (last read 11-09 17:20).
- worker's skill: `fortress-repo`: SKILL, records; `coordinator`: SKILL, road → saw F1, F2, C1a.
- the brief's sentences:
  - [where] «- Write one file, your docket, at `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/notes-1110/switchover-docket.md`.»
  - [where] «Your final message, at most 20 lines: the three counts; the first five asks in order, one line each, with what each gates and what is missing before it can be put; anything in the list that surprised you.»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `coordinator/decision-docket-2026-11-15.md`
- added `62372f086b` 11-15 17:57 by this worker; INDEX line in the same commit
- brief: Agent call "Triage the open decisions" in C at 11-15 17:48:22, worker `ac0fed509770d05b0`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- coordinator then: compaction 11-10 19:40; `coordinator` loaded at the boot 11-13 22:22; `references/record.md` read 11-13 23:07.
- worker's skill: `fortress-repo`: SKILL, records, committing; `coordinator`: SKILL → saw F1, F2, C1a.
- the brief's sentences:
  - [where, INDEX] «Add its line to `explorations/coordinator/INDEX.md`.»
  - [where] «Your final message is read by the coordinator: the commit, the counts by bin, the questions of bin 1 in order, one line each, and what you would close.»
- Nothing said on: other reports beside it; bringing them together.

## 30. suffix pair reviews/*-benchmarking-method (2 files)

**A report that brings them together:** nothing announced.

#### `reviews/jvm-benchmarking-method-2026-12-14.md`
- added `998a53fbf1` 12-14 11:29 by this worker; INDEX line in the same commit
- brief: Agent call "JVM benchmarking method research" in C at 12-14 11:02:17, worker `a609bbeac59139a80`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: compaction 12-14 10:33; `coordinator` loaded at the boot 12-14 10:33; `references/record.md` read 12-14 10:33.
- worker's skill: `fortress-repo`: SKILL, records, committing, session, build-and-caches, compiler → saw F1, F2.
- the brief's sentences:
  - [where] «The report (write with Bash heredoc, `cat > explorations/reviews/jvm-benchmarking-method-2026-12-14.md <<'EOF'`, since Write refuses REPORT-like names — this name is fine but use the heredoc anyway):»
  - [where] «Commit the report and push as `references/committing.md` says (the atomic three-ref push).»
  - [where] «Keep the final message short: the verdict in a few lines and the file path.»
  - [where] (later message 12-14 11:06) «So your report must cover, with mechanisms and sources: G1's behaviour under a steadily allocating benchmark (young collections, promotion, heap resizing/ergonomics as a drift candidate); EpsilonGC (JEP 318) as the isolation tool — no collection, so a run with a large enough heap separates GC-caused drift from JIT/container drift, and what heap CC64 would need; -Xlog:gc and JFR allocation events as the cheap per-run instruments that tie each sweep's time to collections (our sweeps are stamped, so GC log timestamps align with sweep timestamps); whether disabling GC for the SUITE's standard runs is sound method or distortion (the suite measures a language whose current compiled path allocates boxes — hiding the collector hides a real cost; say where each choice is right: Epsilon for isolation probes, default G1 for the reported baselines, or otherwise, with the reason).»
- Nothing said on: an INDEX line; other reports beside it; bringing them together.

#### `reviews/swift-benchmarking-method-2026-12-14.md`
- added `6c7b36080f` 12-14 08:24 by this worker; INDEX line in the same commit
- brief: Agent call "Study his Swift benchmarking method" in C at 12-14 08:03:26, worker `a972cb2a3ad67ee00`. Models: coordinator Fable 5 → worker Opus 5.5.
- coordinator then: `/clear` 12-13 20:25; `coordinator` loaded at the boot 12-13 20:25; `references/record.md` read 12-13 20:26.
- worker's skill: `fortress-repo`: SKILL, committing, records; `cloud-container`: SKILL → saw F1, F2.
- the brief's sentences:
  - [where, INDEX] «You change nothing but your report and INDEX.»
  - [where] «**Report:** `explorations/reviews/swift-benchmarking-method-2026-12-14.md` (Bash heredoc), his principles with his quoted words and sources, the mapping, the proposals, and the standing report items of the records part.»
  - [INDEX] «One INDEX line.»
  - [where] «Final message: his principles in one line each, your diagnosis of our ±10 % scatter under his lens, and the three smallest proposals.»
- Nothing said on: other reports beside it; bringing them together.

## 31. suffix pair reviews/*-intent (2 files)

**A report that brings them together:** nothing announced.

#### `reviews/fortresses-intent-2026-11-16.md`
- added `2470c9af17` 11-16 12:43 by this worker; INDEX line in the same commit
- brief: Agent call "Worker: the intent behind fortresses" in C at 11-16 12:35:34, worker `a15d71facab27c07a`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file fortresses-brief.md.
- coordinator then: compaction 11-16 12:29; `coordinator` loaded at the boot 11-16 12:29; `references/record.md` not read since that reset (last read 11-16 07:16).
- worker's skill: `fortress-repo`: SKILL, compiler, build-and-caches → saw F1.
- the brief's sentences:
  - [where] (brief file) «This is exploring: you gather evidence and write one note.»
  - [where, INDEX] (brief file) «Write `explorations/reviews/fortresses-intent-2026-11-16.md`, with a header comment as the notes beside it carry and its line in `explorations/coordinator/INDEX.md`.»
  - [where] (brief file) «Also write a reply for his comment thread as plain text of at most 3,000 characters, with no Markdown, no table and none of the project's shorthand (no fact or row numbers), in `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch32/fortresses-reply.txt`: his four questions answered in his order (the editions; whether the Working Draft put it back; what it corresponds to; what they were going after and what it would give), then one line on what is built today, and the note's name.»
  - [where, INDEX] (brief file) «- Commit the note and its INDEX line on `main` by named paths, the message ending with exactly these two lines, and push at once as the skill gives for work on `main` (the three refs `main`, `claude/worker-brief-fable-vnnuv8` and `blinded-fable` in one atomic command):»
  - [where] (brief file) «Your final message, at most 12 lines: the answer to each of his four questions in one line; what is built today; each claim that you could not confirm at its source; the commit; the reply file's path.»
- Nothing said on: other reports beside it; bringing them together.

#### `reviews/omitted-types-intent-2026-11-16.md`
- added `a55274470c` 11-16 12:23 by this worker; INDEX line in the same commit
- brief: Agent call "Intent behind omitted types in the spec" in C at 11-16 12:06:24, worker `a9254e1205c1a154f`. Models: coordinator Fable 5.2 → worker Fable 5.2.
- read with it: the brief file omitted-types-brief.md.
- coordinator then: compaction 11-16 02:20; `coordinator` loaded at the boot 11-16 02:21; `references/record.md` read 11-16 07:16.
- worker's skill: `fortress-repo`: SKILL → saw F1.
- the brief's sentences:
  - [where] «Your final message follows the brief's last paragraph.»
  - [where] (brief file) «This is exploring: you gather evidence and write one note.»
  - [where, INDEX] (brief file) «Write `explorations/reviews/omitted-types-intent-2026-11-16.md`, with a header comment as the notes beside it carry and its line in `explorations/coordinator/INDEX.md`.»
  - [where, INDEX] (brief file) «- Commit the note and its INDEX line on `main` by named paths, the message ending with exactly these two lines, and push at once as the skill gives for work on `main` (the three refs `main`, `claude/worker-brief-fable-vnnuv8` and `blinded-fable` in one atomic command):»
  - [where] (brief file) «Your final message, at most 12 lines: the answer; the favourable reading; what is built, designed and undescribed; each new defect; the commit; the reply file's path.»
- Nothing said on: other reports beside it; bringing them together.

## What is missing

- The launching call of the worker that gathered item 616's evidence (`a72059bf…`) is in no transcript that I read. Its first message is quoted. The coordinator's reply that announces that worker (C 12-06 23:34:46) ran on Opus 5.5.
- The commit that added the INDEX line of `run-c5/fable/fast-2026-12-08.md` (`9dfd246034`) matches no commit command that I found.
- The sentences are a filtered selection, not a reading of each brief whole.
- Agent-tool workers also carry the harness's own system prompt, which speaks of report files. It is in no brief and is not quoted here; `coordinator/process-engineering/report-file-refusal-2026-12-08.md` holds what is known of it.
