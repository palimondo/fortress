<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 11-18-is-it-the-model

## 11-18-fable-and-opus-workers

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/11-18-fable-and-opus-workers.yaml`, and `episode.py` calls it sound. It is 12,210 characters long and not yet cut. Nothing is committed.

**What changed against the old accounts**
- The two files are now one story in order of time. It tells the step that both had left out: the curator's question, how a test can hold cases that pass without the change, turned the matter from the models to the instructions.
- These are new:
  - Why rung K's worker had used the field: to keep clear of lines that other rungs could touch. This had not come up in the talk.
  - The two refusals of the curator's, and the remark that test first is "a pragmatic practice".
  - That the coordinator chose the line in the command, and that the curator had not yet answered on it.
  - The use of the trim in batch 34, and the open question about the batch judge's effort.
- The title now says what was settled, that Opus stayed, and no longer only that the comparison could not settle it.
- The method of the blind judging is a field of its own. Its last step is widened: read the reports of the worker and the skeptic before a fault is laid to the model. That advice is mine, drawn from these days; nobody gave it then.

**What I left out that somebody may look for**
- Judges: the single grades, and that the Opus judge alone also graded Q's tests higher.
- Counts: how the ten rungs that were not compared divide up, and why defects found later could not be compared.
- Not taken up: judges at extra high effort, more pairs, and a grading of all 37 rungs.
- Batch 34: that four skeptics corrected their worker's report.
- The missing test for the `else` branch in rung Q. Neither old account had it. I did not check whether one was written later.

**Later days, for `later.yaml`**
- 2026-11-23: after run 1 of batch 35 the coordinator reported that every worker wrote down its expected failure before the first run, and every run failed that way (`afd850a7-0c9b`). The trim was used once there, on rung O (`reviews/batch-35-review.md`, section 4).
- 2026-12-18: P-102 was reworded as "Test first, a pragmatic practice" (`da4896d1-a8bc`, commit `7c67a775f1`).
- 2026-12-23: the roles' texts of the batch script moved into files and were rewritten by what each role is for (`b85d964e26`, `e26f6a9bd4`). The `Expected failure:` line and the trim are still in `batch-roles/`.
- 2026-12-25: the skill was written anew (`91fccf8516`). The sentence on running a test through the harness first still stands there in other words, now with a clause for walk runs on the old code.

The cut: fits. The talk of 19 November on the page of `fortress-repo` changes (`d7ad9646-a4ff`, `e0f765e4-ebbc`) is a matter of its own, and I found these IDs in none of the old episodes.

**cut.** The account now has 1,078 words, and `episode.py` calls it sound.
Mended after the reader: the lists stood in the rule before the cold read, the sentence "No code had to be written again" is gone, and `open` no longer says the judge's effort is unknown, only that high effort for the second ruling had no answer.
Given up, though I would have kept it: that the run records do show the judge's effort, which the coordinator had denied, and that the count of later defects (1 of 12 against 4 of 15) is weak.
Also given up: why a judge must not hear of the other change, that the review of batch 34 advised keeping the exception for tests the plan names, the one use of the trim, and the question about running a test under walk first.

## 11-30-coordinator-without-skills

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/11-30-coordinator-without-skills.yaml`, and `episode.py` calls it sound. It has some 1,900 words, so the cut is still to come.

**What changed against the old accounts**
- The two accounts are now one, told in the order of the day. The setup of a session without skills and the row of tries each have a field of their own.
- New is why the curator gave up Fable 5.2, with the search for the reasons in P-37 that came just before it.
- New is what the outside design was worth in the end: the question whether the project's own is better, the session's objections, and the answer that the curator need not read on down the list.
- New is the session's own plan, most of which it withdrew once it had read the report. The curator had already decided against parts of it.
- New is how far the decision on the openings of FACTS reached, with the curator's doubt about the entries on which decisions rest.
- It says outright that model and effort changed together, so their shares can't be told apart.

**What I left out that somebody may still look for**
- The exact wording of the seventh verdict, and the tokens of reasoning for each row.
- What the questioned worker set right about the project: knowledge divided by kind, and the state of an item shown by the file it stands in.
- The faults of the comparison's brief, except the missing verdict and the document it did not name.
- From my own reading: the chart of how FACTS grew, where the limit of 600 characters came from, and the check that microGPT is not touched by R-59.

**For `later.yaml`**
- 2026-12-05: the coordinator cut the boot to the openings of the FACTS entries that decisions cite, and took it back when the curator doubted it. The same day the curator ruled that the boot reads those entries whole and all others by their openings. IDs 15c192df-793c, af85e8c2-94c8, 2cd376aa-cc0d, 6418241e-0df6, cd3e4161-dd19; commits 5e335f6f88, fff9c360b8, 3c8b240c83, c3e01466ef. This belongs under `11-30-facts-by-openings`.
- 2026-12-22: the hook at a session's start also fires after a `/clear`. It does not order the boot, but it tells the session to work by clones, so a repeated experiment would start less clean. Commit ebbbac5b2f.
- 2026-12-24: the curator's objection of 30 November, that the writer should be asked and not the coordinator, became a test case for the coordinator's skill, `ask-without-the-argument`. Commit 064ca9b510 probably added it; I saw only its title.

The cut: fits. The openings of FACTS are told in `11-30-facts-by-openings`, and this account keeps only the decision and where it came from.

**cut.** The account is cut from 2,040 words to 1,123 and sound by `episode.py`; that is a little over the 1,000, because the ground of the FACTS decision, which the reader missed, went in.
I would have liked to keep the four false statements by name, each trial with its numbers, and that one search for a sentence too obvious to write down was what turned the curator against Fable 5.2.
Also gone are the session's reasons for and details of its own plan, the two tools mended for a `/clear`, the cost of a neutral reader against waking an old worker, and R-1173 and R-1174.
From the reader's report I left out how long FACTS entries arrive and the 25K tokens of the openings; `11-30-facts-by-openings` tells the openings further.

## 12-11-unboxed-arrays-and-bounds-checks

**anew.** The new account is written and `episode.py` finds it sound: `/home/user/fortress/tmp/rewrite/episodes/12-11-unboxed-arrays-and-bounds-checks.yaml`. Its text runs to about 2,800 words, still uncut. Nothing is committed.

**What changed against the old accounts**
- It is now one chain. It runs from the question why the store of bare doubles was slower to the reviewed design late on 13 December. The refused fast path and the model test are steps in it.
- New:
  - the results of the unboxing probes;
  - the answer on the bounds checks (55 and 77 percent proved, 19 percent off C5);
  - the decision against a Java matrix product, and what it gave up;
  - P-191.
- Also new is the evening of 13 December, which neither old account told:
  - the forks (the open design questions) withdrawn, and the explanation from the ground up;
  - most of the forks settled from the record;
  - the curator's CC64 test, which reversed the coordinator's recommendation (P-192);
  - the four design documents.
- It says that the refuted guess about the cheap check was put to the curator again, because the review had not been corrected.
- It says that the model test's own task named the array class as an example.

**Left out, though somebody may look for it**
- The coordinator's brief for the plan had itself named Java bodies as one of the ways.
- How the pass over the texts searched. The report is under `docs`.
- The `git diff` detail of the blind run, and the split of the graders' labels (nine unanimous, three split).
- Fable 5.1's other advice, and the Opus review's typed index.
- The gain from two shared Boolean objects (F-515).
- The restored sentence in P-43.

**For `later.yaml`**
- 2026-12-14: after a comparison with other languages, the coordinator changed its recommendation on never-written elements. It now proposed zero where the type has one, and a catchable error elsewhere (1df983bd-7029, 31939398-ff52).
- 2026-12-15, 16:54: the curator objected to the error half and leaned towards relaxing the specification (7d44b512-740d). On 18 December the rung table still marked this as unanswered (`0b8ac2c5c9`).
- 2026-12-14: the curator wanted the tenets of the design kept as positions (f6476fbb-dc87, d7016cd6-3ebc; P-193), and the compiler consolidated before it is extended (23b705a9-8c39, 988656be-e771).
- 2026-12-18: the reason in P-190 was replaced by a pointer to P-198 (3def736b-1af4, e1296dcc-8fca, `cb69d4a3d8`).
- 2026-12-18: the rung for the cheap bounds check was restated from F-513 and F-514 (`0b8ac2c5c9`). In the tree of 1 January the library still has the old form of the check.

The cut: the two files were rightly put together, but they held only the middle of the episode. The evening of 13 December (phase 87) belongs to it and stood in neither; the scatter of the CC64 timings rightly has its own file, `12-13-jvm-benchmark-scatter`.

**cut.** The account now has 1,168 words, down from 2,761, and `episode.py` finds it sound; nothing is committed.
I corrected the base of the bounds-check figures, the third option with the same fault, and the order (the cheap check pays only after unboxing), and added the typed index.
I gave up, with regret: the team's three traces of unboxing, the gain from shared Boolean objects, the views (fork 7), and the curator's question whether the refusal had been an overreaction.
I also cut the substrate argument about the array store, the four conditions for plain access, and the review of the design documents.
The evening of 13 December stays in short form, since it settled the forks.
