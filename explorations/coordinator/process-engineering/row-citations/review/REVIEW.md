<!-- The review of the row-citation rewrite on the branch row-citations-2 (2026-12-02): what the Sonnet review and S16 read, kept and reverted, the sort's signs, the reverts by kind, the checks against the base 849f96dc5, and the tools that read row citations. -->

# The rewrite's review: counts, reverts and checks

Branch `row-citations-2`, base `849f96dc5`. The rewrite is `a02c7396a`; the reverts are `7fb5e256d`, `706ff3e6a` and `3878c04e2`. This file is committed on the same branch. The briefs are `explorations/coordinator/overnight-2026-12-02/evidence/briefs/15-rewrite-review.md` (the reviewers) and `16-rewrite-reverts.md` (this step, S16). The verdict files and the scripts are in `evidence/`.

## Counts

| | places |
|---|---|
| citations rewritten (`a02c7396a`, `counts.md` of run 2) | 90,221 in 3,276 files |
| read by the review, first sort (chunks r01 to r21) | 8,105 |
| read by the review, second sort (chunks r22 to r27) | 2,024 |
| settled whole by the coordinator's data-file ruling, unread | 5,865 |
| settled whole as one file of provisional numbers, unread | 16 |
| read again by S16 after S17's second reading (all unread or kept places near a run's `gaps.md`) | 325, of them 90 unread |
| unread and unsettled | 74,121 |

Reviewers' verdicts, 10,129:
- r01 to r21: 4,582 keep, 3,502 revert, 21 unsure.
- r22 to r27: 1,892 keep, 119 revert, 13 unsure.

S16's verdicts (`evidence/verdicts/s16-decisions.tsv`), which override the reviewers' verdicts:
- **The 34 unsure places:** 2 keep, 32 revert. The reason of each is in the decisions file:
  - Keep: c027021, where ledger row 1 is the subscript defect the item names; and c086311, R-335, the topic of its section's heading.
  - Revert, 32:
    - provisional numbers, which landed as other rows (11);
    - quotes of text that keeps the old form: the specification and its PDF, test assertion strings, an entry's earlier text, old numberings (17);
    - a row of a table (4).
  - One of the 32 is c026175, a byte-limited excerpt cut inside "Row 824". The rewrite made it R-8.
- **The coordinator's ruling** (2026-12-02): one verdict per data file that a program reads or that quotes the record as it stood: revert, everywhere in that file.
  - Applied to every file of these extensions among the code and data files: `.csv`, `.tsv`, `.json`, `.jsonl`, `.txt`, `.patch`, `.rows`, `.pairs`, `.silent` and `.apl`.
  - Also to every record tool's input, `.apply`, `.rewrite` and `.add`. The coordinator confirmed this extension to the `.txt` evidence and the tools' inputs.
  - In all, 455 files and 10,429 places: 2,189 that reviewers kept, 2,375 that they reverted, 5,865 unread.
- **Files whose chunks disagreed**, settled by the ruling:
  - `explorations/coordinator/process-engineering/record-growth/changes.csv` (r13, r14, r16, r17 revert; r15 keep);
  - `explorations/compile-ladder/plan-31/probes/switch-rehearsal.patch` (r06 revert; r07 keep).
  - Data files with both verdicts inside one chunk:
    - `ledger-health-2026-10-22/sample-assessment.tsv`
    - `consolidation-2026-10-22/evidence/facts/f2/clean.txt`
    - `consolidation-2026-10-22/evidence/facts/f3/proposals.apply`
    - `positions-audit/full/evidence/rewritten-c2.txt`
    - `positions-audit/sort-2026-10-21.txt`
    - `positions-audit/apply-2026-10-22/05-c5.apply`
    - `postmortem-2026-10-19-haiku/timeline.txt`
  - Mixed code files and reader pages keep their per-place verdicts: the APL `.fss` and `.fsi` files, `tools/ledger.py`, and three `docs/microgpt/*.html`.
- **`explorations/compile-ladder/rung-integral-ops/SKEPTIC.md`, whole:** 19 places beyond its three unsure ones. Its row numbers are rung N's provisional 329 to 331, which landed as 333 to 335; its header says so.
- **Read again after S17's second reading** (`evidence/verdicts/s17-reread.tsv`): 325 places, 110 revert, 215 keep.
  - S17 read 100 kept places again and found 3 wrong, all of one kind: in `explorations/process-records/`, a run's own `gaps.md` rows cited as ledger rows (c081272, c081284, c081357).
  - The run-folder sign had sent that folder, so the reviewers read those places and kept them wrongly: a reviewer's miss, not the sort's.
  - S16 read again every place in `explorations/process-records/`, in a `gaps.md` file, or within 200 characters of "gaps.md", "gap row(s)", "gaps row(s)" or "gap list". That is 90 unread and 235 kept.
  - The rule: a citation that names a run's own list is reverted, whatever its number. That covers a `gaps.md` row, "gap row N", a run's own new row, and the APL's own ledger in `apl/gaps.md` and the rung records.
  - The merge kept some runs' numbers (run-c's 140 to 155, run-c2's 156 to 160, C4's 175 to 178) and renumbered others (run-b's, run-b2's, run-c3's, run-c2's 165 and 166), so a run's number names a ledger row only by chance.
  - A citation that names the ledger, or an existing ledger row that the run cites, is kept.
  - Reverted 110: 85 kept by reviewers, 25 unread. Among them are two list rewrites that took a count as a row: "rows 156–163, 3 folded into …", which the rewrite made into R-3.
  - Kept 215. Among them is c090078, which S17 found doubtful: `run-c3/gaps.md:17`, "`basic/traits.tex:231-235` (row 55)". That file numbers its own rows from 156, and ledger row 55 is the unsealed-`Vector` finding, cited with the same lines of the specification.

Final, merged by `merge-verdicts.py` (`evidence/verdicts/final.tsv`):
- 16,100 places hold a verdict: 4,264 keep and 11,836 revert.
- `revert-citations.py` put back the first 11,726 in 736 files (`7fb5e256d`), 0 refused. 5 of them were citations broken over two lines.
- The 110 of the second reading went back in `3878c04e2`. The script took 105. Five sat on lines that an earlier revert had changed, so the script refused them, and they were put back by their text: c061554, c080552, c080553, c081397, c089013.
- `--drop-history 849f96dc5` dropped no history block. The only two reverts in the ledger (c078753, a row of `run-c3/gaps.md`; c079785, an output's row 1) leave their rows with other R-N citations.
- Check g then put back 8 more places, in five reports named `*-history.md` (below).
- Put back in all: 11,844 places in 753 files. The rewrite stands at 78,377 citations.

## The sample

- The first sort kept 82,116 places unread and read a random 400 of them (seed 20261202).
- Reviewers marked 10 revert and 3 unsure; S16 settled 2 of the unsure as revert. So 12 of 400 were wrong, 3%.
- Every one of the 12 is now settled:
  - by the ruling: 3 places in record tools' inputs (`final.rewrite`, `proposals.apply`);
  - by the new signs: 7;
  - by S16's own reading: 2 (c011593, c028345).
- **What stays unread.** 358 of the sample's places fall under no sign and no ruling, and none of them is wrong.
  - The estimate of wrong places left among the 74,121 unread and unsettled is therefore 0.
  - The 95% upper bound is about 620 (rule of three: 3/358 × 74,121).
  - The estimate is in-sample, since the signs were drawn from this sample.
  - It measures the unread places only. The reviewers' own error on the places they read is measured by S17's second reading: 3 of 100 kept places wrong, and 0 of 100 reverted places. All 3 were of the kind that S16 then read again.

## The sort's signs

`sort-citations.py` (S13), first sort; the counts are the places each sent:

| sign | places | what it catches |
|---|---|---|
| `code-data` | 4,784 | any extension but `.md` and the record tools' inputs |
| `original` | 0 | a file of the original tree |
| `aid` | 331 | listed in the rewrite's `aid.tsv` |
| `other-list` | 170 | the runs' and APL's `gaps.md`, "merged ledger", gap lists |
| `run-folder` | 913 | a path under a run's or a probe's own folder, unless "ledger" precedes |
| `short-list-file` | 202 | a file whose cited rows all lie at 40 or below |
| `small-number` | 457 | a single row number of 9 or below |
| `table` | 110 | "table" within 30 characters |
| `matrix` | 30 | grid, transpose, tensor, plane, a matrix's rows |
| `recommended` | 6 | "recommended row N" |
| `column` | 1 | a column beside a row number |
| `position` | 32 | first, last, next, header row |
| `row-file` | 232 | a comparison, pairs, rows-pressed file |
| `quoted-form` | 437 | `"row N"` in quotes, the forms named |
| `sample` | 400 | the random sample |

S16's signs, drawn from the sample's misses (`new-signs.py`), over the places the first sort kept unread. Columns: places sent; then the reviewers' verdicts on them.

| sign | sent | keep | revert | unsure | what it catches |
|---|---|---|---|---|---|
| `quotation` | 1,137 | 1,033 | 100 | 4 | inside a quotation on its line, with a time or a commit hash near, or after "said", "wrote", "answer" |
| `list-left` | 380 | 380 | 0 | 0 | a list whose first number became R-N and whose later numbers stayed bare |
| `provisional` | 274 | 264 | 1 | 9 | "provisional" just before the number |
| `searched` | 139 | 139 | 0 | 0 | a search string, "Searched [" |
| `own-list-file` | 54 | 36 | 18 | 0 | a re-approval list |
| `commit-table` | 40 | 40 | 0 | 0 | a table row of commit subjects |

The record tools' inputs are left out of these signs: the ruling settles them whole.

## The reverts by kind

**A data file, by the ruling: 10,429.**
- `compile-ladder/climb-batch-16/gate/distance.txt:14`, the distance table: "reductions: fusion pairs' bound (row 433)".
- `compile-ladder/climb-batch-25/record-landing/clean.txt:3`, a FACTS entry as it stood at the landing: "a local function (row 304), varargs (row 624)".
- `coordinator/process-engineering/record-growth/changes.csv`, the record's changes as they stood: the file on which r15 disagreed with r13, r14, r16 and r17.

**Another numbered list, a skeptic's or a rung's own numbering: about 760.**
- `apl/base/AplCore.fsi:174`: "(apl gap row 29)".
- `apl/base/AplSyntax.fsi:55`: "(apl/gaps.md row 31)".
- `compile-ladder/rung-ranges-zz32/SKEPTIC.md:124`: "Recommended row 4 gives a shape that keeps `T` tied".

**A row of a table, a matrix, an array or an output: about 390.**
- `docs/microgpt/arrays.html:156`: "row 0 becomes column 0, row 1 becomes column 1".
- `apl/reference/hsu-flat/README.md:9`: "`wpe` row 7".
- `apl/microgpt/probes/PROBES.md:228`: "row 1 of plane 1".

**A quotation of text that keeps the old form: about 125.**
- `compile-ladder/climb-batch-3.5/JUDGE-review.md:102`: an assert string, `"row 379: ZZ64 3037000500 DOT ..."`.
- `compile-ladder/rung-shift-count/REPORT.md:53`: "the message carries "row 380"".
- `coordinator/postmortem-2026-09-19/boots.md:26`: a logged `grep` pattern, `\|row 321\|`.

**Provisional numbers: about 30.**
- `compile-ladder/rung-integral-ops/SKEPTIC.md:119`: "**Row 329 must name ...**", which is row 333.
- `compile-ladder/climb-batch-3/RECORD.md:30`: "**Provisional row 354 is row 359.**"
- `compile-ladder/climb-batch-3.5/RECORD.md:67`: "said "row 382 closed", which in that text's own numbering is ...".

**A run's own `gaps.md` row, or another run's list, read again after S17: 110.**
- `process-records/07-run-b.md:53`: "`gaps.md` rows 98, 104".
- `process-records/11-run-c3.md:53`: "gap rows 163, 164", where run-c3's 163 and 164 landed as R-92 and others.
- `reviews/run-c2-vs-run-c3.md:105`: "8 entered as ledger rows 156–163, 3 folded into 130, 152, 133", where the rewrite had made the count 3 into R-3.

**A report named `*-history.md`, by check g: 8.**
- `compile-ladder/rung-integral-ops/shift-history.md`: "ledger row 335".
- `coordinator/postmortem-2026-11-24-record-regrowth/evidence/rules-text-history.md`: a rule's words quoted as they stood, "the old reader missed row 680".
- `perf-probes/nat/opr-kind-history.md`: "row 366's".

The kinds after the ruling are sorted from the reviewers' reason words, so their counts are approximate.

## The checks

Each check was run on the branch at `706ff3e6a` and on the base `849f96dc5` (a detached worktree). Checks a, b, e, f, g, h and i were run again on the branch at `3878c04e2`. That commit and the one before it change only `.md` files outside `.claude/` and `explorations/coordinator/tools/`, so c, d and j stand from the first run. Outputs are in `tmp/overnight/s16/checks/` and `checks2/`, which are not committed.

- **a.** `python3 explorations/coordinator/tools/ledger.py check`
  - Branch and base: "ledger.py check: fortress-gap-ledger.md, 1173 rows, 0 fail the template".
  - `ledger.py landing-check 849f96dc5`, branch and base: "no finding". **Pass.**
  - At `3878c04e2`: the same two lines.
- **b.** `python3 explorations/coordinator/tools/record.py check --base 849f96dc5`
  - Branch: "FACTS.md 348 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2".
  - Base: the same, plus "row-form 1", the 250 entries that the rewrite makes R-N.
  - The 34 `from` reports are the same set on both sides, so no heading needed reverting. **Pass.**
  - At `3878c04e2`: the same line, and the same 34 `from` reports.
- **c.** `python3 -m unittest` on each `test_*.py` under `explorations/coordinator/tools/`, branch and base:
  - `checker-count/test_run.py` 5 OK; `distance/test_classify.py` 13 OK;
  - `suite-compiled/test_judge.py` exit 0 (its own runner);
  - `test_ledger.py` 26 OK; `test_record.py` 28 OK. **Pass.**
- **d.** `python3 explorations/coordinator/tools/skills-lint.py` on the 8 changed files under `.claude/skills/`.
  - One finding, `coordinator/references/sources.md:473`. The base has the same finding, so it is not the rewrite's. **Pass.**
- **e.** `explorations/coordinator/check-index.sh | head -30`
  - Branch and base print the same output past the commit line: 659 notes in scope, 723 index entries, 30 notes missing (tonight's briefs). The base has them. **Pass.**
  - At `3878c04e2`: 660 notes and 724 entries, this record and its INDEX line; the same 30 missing.
- **f.** The tools worker's check: a second dry run, `python3 explorations/coordinator/tools/rewrite-row-citations.py --out DIR`.
  - Branch at `706ff3e6a`: "11734 citations in 741 files would be rewritten (dry run)". These are exactly the 11,726 places reverted in 736 files and the 8 in the five history reports.
  - At `3878c04e2`: "11844 citations in 753 files", the 11,734 and the 110 of the second reading.
  - On the rewrite alone, the worker's report says the second dry run found nothing.
  - **Pass, as expected.** A later `--write` run would undo the review.
- **g.** `git diff --stat 849f96dc5..row-citations-2`
  - 0 files under `Specification/` or `docs/specification/`.
  - After `706ff3e6a`, three `*-history.md` files: `fortress-gap-ledger-history.md`, `coordinator/FACTS-history.md` and `coordinator/POSITIONS-history.md`. Each holds the base's text as an exact prefix and gains only the rewrite's blocks at its end, which `ledger.py` and `record.py` require for each rewritten row and entry.
  - The counts are 6,420, 1,260 and 240 lines (`git diff --numstat`). Half of them are blank: each block is a heading, a note and the row's or entry's earlier line, each after a blank line.
  - The ledger history gains 1,070 `### Row` blocks: 3,210 lines of text and 3,210 blank lines.
  - The first version of this record gave the non-blank lines only (`grep '^+[^+]'`), 3,210, 630 and 120. There is no doubling.
  - The five reports named `*-history.md` are back to their base text. **Pass, with the three record histories explained.**
- **h.** Every changed line of a `.fss`, `.fsi`, `.java`, `.scala`, `.py`, `.js`, `.sh`, `.rats` or `.test` file (`git diff -U0`), read one by one: 142 lines in 104 files.
  - Each lies in a comment: Fortress `(* *)` blocks, `#` and `//` comments. No code changed.
  - At `3878c04e2`, the same 142 lines. The scripts committed under `review/evidence/scripts/` are left out: they are this record's evidence, not the rewrite's edits.
  - The APL sources' "merged ledger R-57", "R-54" and "R-133" name this ledger's rows on those topics (checked against the rows). **Pass.**
- **i.** `explorations/coordinator/tools/facts-extract.sh 'R-307+'`
  - Branch: R-307 at `fortress-gap-ledger.md:122`; points to F-129 and R-761, R-763, R-764, R-1173; pointed to by R-21, R-764, R-310 and no entry; cited on 714 lines of 307 other files.
  - Base: the same, with 91 rather than 96 lines in the history files. **Pass.**
  - At `3878c04e2`: 716 lines of 308 files. The two new lines are this record's own report of check i.
- **j.** The tools whose code reads row citations, all of which read R-N through `citations.py`: `citations.py`, `facts-extract.py`, `ledger.py`, `record.py`, `rewrite-row-citations.py`, `ledger-pass/common.py` (with `evidence.py`, `mech.py` and `apply.py`), `record-landing/evidence.py` and `plan-consolidate/plan-consolidate.py`.
  - The other files that a search for "row" finds use the word for a table's row or a list's item.
  - **Tools that read only the old form: none.**

## Open points

- **The rewrite tool would undo this review.** `rewrite-row-citations.py --write` on this tree rewrites the 11,844 places put back. It has no list of places to leave.
- **The list-left places.** The 380 places of `list-left` keep their first number as R-N and the rest bare, as "R-356 (`split`'s return types) and 369 (...)". Reviewers kept all 380: the sentence reads. But the later numbers are not found by an R-N search. Two of the sample's places of this shape were reverted by their reviewers (c033262, c038340).
- **What the review cannot catch.** These stand as S13 listed them:
  - places the rewrite left alone;
  - the unread places beyond the sample;
  - quotes whose source stays in the old form;
  - answers graded against `orientation/regression/key.md`.
