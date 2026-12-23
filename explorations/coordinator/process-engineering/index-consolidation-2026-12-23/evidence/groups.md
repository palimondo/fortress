<!-- Which lines of INDEX.md belong together: the groups of lines that serve one question, the file that answers it today, what each other file is to it, who cites the files that would move, and a proposal for each group, ordered by what a searcher gains; then the single lines whose text misleads a search. Input to the report of the index study of 2026-12-23. Analysis only: nothing was moved. Read on `main` at `83526ca76d`, 928 lines. -->

# Which lines of INDEX belong together

## 1. The head

**The counts.** 928 lines at `83526ca76d`. 542 stand in 17 groups, ten here and seven in section 3. If every proposal below is taken, 304 go and 624 stay, plus one new line. The ten groups worth doing first hold 431 lines; 240 go. Seven of the 304 have gone since: the workflow study's inputs moved at `d10fdc8f8f`, so INDEX has 921 lines now.

**A search shows only the first ten lines, the oldest first. No move cures that.** `facts-extract.sh 'index:WORDS'` prints the first ten matching lines in the file's order (`INDEX_LINES = 10`, `tools/facts-extract.py:57`, `:956`), and new lines stand near the end. So the newest answer is the one that a search hides:

| query | lines that match | the answer today | its place now | after every move below | now, if the newest came first |
|---|---|---|---|---|---|
| `numeral` | 50 | `reviews/numerals-beside-typed-values-2026-12-22.md` | 48th | 33rd | 3rd |
| `switch-over` | 41 | `perf-probes/switchover-inventory/REPORT.md` | 40th | 30th | 2nd |
| `natives` | 30 | `reviews/natives-remainder-2026-11-07.md` | 28th | 25th | 3rd |
| `arrays` | 29 | `representation-design/03-store-and-semantics.md` | 26th | 22nd | 4th |
| `post-mortem` | 26 | the report of 2026-11-24 | 25th | 14th | 2nd |
| `FACTS consolidation` | 18 | `overnight-2026-12-04/REPORT.md` | 17th | 2nd | 2nd |

The change is one line of the tool: print the last ten, newest first. It repays more than any group below, and it breaks nothing. The moves then help in a second way: fewer inputs between the answers.

**Two cheaper ways than a move.**
- 108 lines name files in folders that need no line (`check-index.sh`, "outside the note set"). For an input among them, strike the line and leave the file: no citation breaks. Group 9 is made of these.
- A move must repoint only the texts that describe the present: the record, the skills, the tools, the pages. A past report can keep the old path, since `git log --follow` and a search for the file's name find the file. Counted so, the ten groups need about 40 living files corrected, one of them POSITIONS, by `record.py`. No FACTS entry cites a file that would move.

**The ten groups worth doing first.**

1. **The post-mortems** (78 lines, 65 go). Nine of ten closed post-mortems have one final report that stands alone, and 65 working files beside them still hold lines. A search for "post-mortem" shows a README of September first, and as its third line another README that still says "what is still to come"; no final report is among the ten lines shown.
2. **The record's consolidation** (47, 32 go). FACTS and POSITIONS were cut or rewritten five times since October, and FACTS has doubled again since 4 December, so somebody will look for how it was done. No one file tells it, and the newest report says that round 2 was not run, though it ran that afternoon: write the missing report, then move the inputs.
3. **The numerals** (22, 9 go). Two lines lead a searcher to a design that the curator overturned the next day, and to a review whose verdict he rejected, and neither says so. Mark both, then move the inputs.
4. **The arrays** (34, 5 go, 1 comes). The answer is the page "Arrays in Fortress", version 12, whose source has no line in INDEX. The line that carries that title names the text of 17 November, which the page replaced.
5. **The old lists of what is open** (17, 11 go). Eleven lists of open items, from 19 September to 15 December, compete with the review queue and PLAN, which alone are current. A search for what is open lands on a dead list.
6. **The batch workflow** (63, 18 go, 7 of them gone). The study of today has its report. The eleven files of October's design contest are inputs of `batch-redesign.md`.
7. **The judgements and their lists of ways** (49, 18 go). Each decision has a judgement that weighs the ways, beside a list of ways that recommends nothing. Outside one script of a past batch and one source note, no living text cites the lists.
8. **The colliding JVM names** (11, 9 go). `RANKED.md` holds each finding with its ledger row, and `SETTLED.md` the two that were questions. The plan of the run and six of the eight area reports take seven of the ten lines that the search shows.
9. **Inputs in folders that need no line** (68, 27 go). Strike the lines: size probes of September, planners' probe notes, distances measured before the distance was zero. No file moves.
10. **The reviews of batch records before a launch** (46, all go). Each made its changes in the record that it reviewed, so the record is the answer. It is the largest cut for one rule, and the smallest gain for each line.

**What I did not open.** I read all 928 lines. I opened about 140 files, most of them by their header, their headings and their summary; I read whole or nearly whole only `RANKED.md` of the JVM names and the reports of the post-mortems of 2026-11-09 and 2026-09-29. By the lines alone I judged: the reviews of the natives and strings (November), the single probes under `perf-probes/`, all batch reviews but climb batch 37's, all reviews before a launch but 28's and 37's, the ledger group, `process-records/`, `notation-collaboration/`, `map/`, `run-c5/`. "Stands alone" below means: the header and the sections cover the question, not that I checked each claim.

**How the citations were counted.** By script over the 17,824 tracked text files: a path that ends in the file's path, or its bare name where the name is unique. "Living" is FACTS, POSITIONS, PLAN, the review queue, the ledger, the held list, the boot note, the skills, the hooks, the tools, the design documents in use, the pages and the original tree. 120 files that only list paths, such as the landings' check lists, are left out. The skills' `sources.md` files are counted apart: no worker reads them for a task.

## 2. The ten groups

Paths are under `explorations/`. `C/` is `coordinator/`, `PE/` is `coordinator/process-engineering/`, `R/` is `reviews/`.

### 1. The post-mortems

- **The question:** what went wrong then, why, and where does the lesson live now?
- **The answer:** the `REPORT.md` of each: `C/postmortem-2026-09-19`, `-09-29`, `-10-19-haiku`, `-10-20-record`, `-10-28`, `-11-09-numerals`, `-11-24-record-regrowth`, `-11-30-row-932`, and `C/postmortem-2026-09-27-record-keeping-REPORT.md`. Five of them (09-19, 09-27, 09-29, 10-19, 10-28) were written on 2026-10-29 for this purpose: what it found, what was done, where each lesson lives, what is open. `C/postmortem-2026-11-16-light-boot` has no report; its `ANALYSIS.md` answers, and says that it decides nothing.
- **Keep a line of their own:** `-11-09-numerals/design-snapshot.md`, the confirmed source of the numeral design (cited by the specification's Appendix I, the review queue and 11 history blocks); `-11-24-record-regrowth/HIS-WORDS.md`, his rules for the record (cited by the orientation tool); `-09-29/characterization.md`, what each batch cost by stage (`coordinator` skill, `analysis.md:7`).
- **Go into `evidence/`:** the other 19 files of 09-19, 11 of 09-29, 5 of 10-19, 4 of 10-28 (`account`, `brief-additions`, `-2`, `run`), 17 of 11-09 (all of `recovery/`, `probe-brief`, `intent-fidelity-design-fresh`, `earlier-incident-scout`, `intent-replay`, `recovery-attempts`), 7 of 11-24 (`RESTATEMENT`, `LANDING-FIX-BRIEF-DRAFT`, `WORKFLOW-DIFF`, `ADJUSTMENTS`, `pilot/`, `adjustments/`), the README of 11-16, and the page of 09-27. Move a folder whole, with its scripts: `parse.py`, `recovery/tools/`, `adjustments/`.
- **Say in the line of 11-09:** its `evidence/` holds every message of his from 09:39 on 2026-11-08 to 14:20 on 11-09. The newest backup of the transcripts no longer holds them; another copy is only in the backup branch's history (`R/numerals-beside-typed-values-2026-12-22.md`, section 1).
- **Living files to correct:** 11. `HELD.md` (`held-list.md`, `WORKFLOW-DIFF.md`), `PLAN.md` (`archaeology.md`), the review queue (`archaeology-testing.md`), the comment of `.claude/hooks/curator-words-reminder.sh`, comments in the two scripts of `tools/count-run/`, and scripts inside the folders that move. Three `sources.md`.
- **Proposal:** move. **Sure:** yes. This is the skill's own rule (`record.md`, "INDEX and the gap ledger"), with the reports already written.
- **A report that is missing beside them:** which faults of the coordinator came back over the ten, and which guard held. At least six studies took a part of it: `PE/held-list-loop-2026-12-16.md` (the best today: five faults and why corrections stall), the analysis of 11-16, `PE/boot-gap-2026-12-15.md`, `PE/held-audit-2026-12-07.md`, `R/register-regression-2026-12-08.md`, `R/process-dead-ends-2026-11-23.md`. He asks this question again each time, today too, so it would be read. It would hold one table: fault, dates, guard, whether it held. Fairly sure that it repays its cost; the present study can close with it.

### 2. The record's consolidation

- **The question:** how do we cut FACTS and POSITIONS without losing what a decision needs, what was tried, and what failed?
- **Why it will be asked again:** FACTS had 434K characters and 332 entries after 4 December (`d5fba17b2f`). It has 866K and 495 today.
- **The answer today:** none whole. The method is in the skill (`record.md`) and in `C/tools/record-clarity/README.md`, which has no line. The story is in five reports: `PE/facts-consolidation-check.md` (10-13), `C/postmortem-2026-10-20-record/REPORT.md`, `C/postmortem-2026-10-28/REPORT.md` (the rewrite that he refused), `C/postmortem-2026-11-24-record-regrowth/REPORT.md` (why it grew back), `C/overnight-2026-12-04/REPORT.md`. The last is out of date in one point: it says "Round 2 is prepared and not run", and six commits of the same day apply round 2 (`a28d021111` to `d5fba17b2f`).
- **The missing report would bring together:** for each pass, its method, its size before and after, its test's score, its cost, what he refused and why, how fast the text grew back, and what the next pass should do first. The parts exist; it is reading and one table.
- **Inputs that go:** `PE/facts-slice-1` to `-7` (superseded by the check); `PE/record-test/`, a kit of 16 lines whose README answers: move the folder to `C/tools/record-test/`, keep the README's line; `C/overnight-2026-12-02/PLAN` and `QUESTIONS`, `C/overnight-2026-12-04/PLAN`, `PE/resort-pilot-prep-2026-12-03`, `C/resort-rule-test-2026-12-02/REPORT`; of `C/positions-audit/`: the two script reports, the scout's study, the trial and the sort.
- **Stay:** `PE/record-rule-draft.md` (its worked examples are read by the skill, `record.md:67`), `PE/record-store-design.md` and `-review.md`, `C/sorting-map-2026-12-02/MAP.md` and `C/record-consolidation-plan.md` until the report is written, `C/positions-audit/README.md` and `full/RESULTS.md`, `PE/facts-rules-of-work-2026-12-04.md`, `PE/skills-residue-2026-12-06.md`, the two reviews by Astra.
- **Living files to correct:** 5, all tools: `fill.py`, `record-number.py`, `decision-test.js`, `positions-audit/tools/tests.py`, `tools/record-clarity/resort.md`.
- **Proposal:** write the report, then move. The seven slices and the kit can go before it. **Sure:** of the moves, yes; of the report, yes, because of the growth.

### 3. The numerals

- **The question:** what type does a number written in digits take, and how did that come about?
- **The answer:** the decision is P-173 and P-174. For how it came about, `R/numerals-beside-typed-values-2026-12-22.md`: its section 2 gives the steps from the team's Working Draft to climb batch 42, with who proposed each. It stands alone. `design-snapshot.md` (group 1) holds the design in his words.
- **Two lines mislead now:**
  - `R/literal-design-judgement-2026-11-08.md` judges "the Working Draft's numeral types as fields". He overturned the fields the next day; P-174 has the numbers as static parameters. P-173 and nine items of the review queue cite the file, so it stays, and its line must say so.
  - `R/numeral-fidelity-2026-11-09.md` asks whether his decisions were carried faithfully. Its verdict is yes; he rejected it the same day ("I never gave up working draft static parameter form", the post-mortem's report, section 1). No living text cites it. Move it into that post-mortem's `evidence/`.
- **Superseded inputs that go:** `R/literals-one-picture-2026-11-08.md`; `R/numerics-plan-fable.md`, `R/numerics-plan-coordinator.md` with `evidence-A.md` and `measure-C.md`, and two READMEs of probes, all inputs of `R/numerics-plan-synthesis.md` (September). Strike the line of `compile-ladder/plan-29/probes/literal-default.md`; its folder needs none.
- **Answers of their own:** `R/literals-2026-11-08.md` (strings too; P-171 cites it), `R/literal-fork-2026-11-08.md`, `R/numeral-places-audit-2026-12-08.md`, `R/numeral-equality-ways-2026-11-10.md`, `numerics-plan-coordinator/evidence-B.md` and `measure-D.md` (FACTS cites both), `R/numeral-switch-judgement.md`, `plan-30/probes/draft-numerals.md`.
- **Living files to correct:** none; one `sources.md`. **Proposal:** correct the two lines first, then move. **Sure:** yes.

### 4. The arrays

- **The question:** how are arrays built, what is decided, what is open?
- **The answer:** the page `C/pages/arrays-in-fortress.html`, version 12, written again whole on 2026-12-15: what an array is, what runs compiled, what is decided with each decision's number, what comes next, what waits for him. For the design itself, `representation-design/00-rungs.md` and `01` to `05`. The page has no line in INDEX. **Add one.** Its date is a limit: the design documents changed on 2026-12-22.
- **Overtaken:** `R/arrays-primer-2026-11-17.md` (the page's first text; its line gives the page's title and link), `R/arrays-reminder-2026-11-10.md`, `C/array-discussion-2026-12-08.md` (a state note for the session after a clear), `R/arrays-page-review-2026-12-14.md` (its rewrite was done). They go. Strike the line of `perf-probes/array-sites/REPORT.md`: its sites are closed.
- **Leave the rest, though it looks scattered:** `C/array-design.md`, `R/array-design-ways.md`, the fork judgements, `R/array-design-decisions-2026-12-12.md`, the memory-model, bounds, never-written-element and store probes. Each answers one fork, and FACTS, POSITIONS or PLAN cite most of them.
- **Living files to correct:** 2, one row of the ledger (`ledger.py`) and the page. **Sure:** yes of the new line; yes of the four moves.

### 5. The old lists of what is open

- **The question:** what waits for the curator, and what is owed?
- **The answer:** `C/review-queue.md`, `C/PLAN.md`, `C/HELD.md`. Nothing else is current.
- **Snapshots that go:** `C/batch-2-open-decisions` (09-19), `C/open-items-2026-09-26`, `R/open-asks-2026-10-16`, `C/closing-docket-2026-11-03`, `C/switchover-docket-2026-11-10`, `C/decision-docket-2026-11-15`, `PE/queue-triage-2026-11-23`, `PE/held-audit-2026-12-07`, `PE/pre-launch-inventory-2026-12-15`, `PE/plan-map`, `PE/plan-consolidation-2026-12-07/moves`. Nobody would look for these answers again: later sorts of the same queue overtook each of them.
- **Stay:** `R/review-queue-triage-2026-12-08.md` and `R/open-markers-sweep-2026-12-08.md` (rulings that FACTS cites), `C/review-queue-learning-2026-11-05.md` (117 decisions for him to read), `C/coordinator-work-2026-11-05.md`, the inventory of 11-03 (its form is used by `tools/plan-consolidate/`) and the report of 12-07.
- **Where to:** a new `C/evidence/`, for the files that lie directly in `C/`. **Living files to correct:** 8 (PLAN, the queue, two texts of `tools/plan-consolidate/`, the batch manual, three scripts). **Sure:** of the staleness, yes; that it repays eight corrections, fairly. If not taken, put "overtaken by the review queue" into the eleven lines.

### 6. The batch workflow

- **The question:** why does a climb batch run as it does, what holds each part, where do time and tokens go?
- **The answer:** `R/workflow-redesign-2026-12-23/REPORT.md`, of today: the shape, 35 constraints, the time, the earlier tries. Its seven inputs have moved. It does not cover tokens by role; no file does over all batches (`-09-29/characterization.md` to climb batch 7b, `PE/labor.md` and `PE/README.md` to 13, `PE/batch-costs-14-18.md`, then each batch's review).
- **Why it matters:** the coordinator launched today's archaeology without naming the reports of `process-engineering/` in its briefs (`HELD.md`, the entry of 03:4x). INDEX held about twenty.
- **Inputs that go now:** the seven `PE/design-batch10-*`, `PE/design-pricing.md`, the three of `PE/blind-brief/`. The answer beside them is `PE/batch-redesign.md`, whose section 3 says what was taken from the designs; 56 scripts cite it, and it stays.
- **Leave for now:** the measuring notes (`labor`, `checking-roles-cost`, `context-study`, `testing-practices`, `harness-cache-cost`, `cache-sharing`, `build-efficiency`) and September's (`iteration-cost`, `batched-climb-plan`, `-review`, `next-climb` and its three surveys, `REPAIR-BATCH`). Today's report cites several as sources, and tools name others. When the redesign has landed, judge them once more.
- **Living files to correct:** 2, `coordinator` skill `delegating.md:92` and the review queue; three `sources.md`. **Sure:** yes.

### 7. The judgements and their lists of ways

- **The question of each pair:** which way was taken, and why not the others?
- **The answer:** the judgement. It weighs the ways and ends with the section "For Pavol". I opened the headings of nine: five have a section "The ways, weighed", the others take the ways up under each decision.
- **Inputs that go into `evidence/` beside it:** `conversion-overloading-ways`, `before-n-questions` and `option-2-soundness` (of `conversion-overloading-judgement`); `plain-beside-generic-ways`; `comprises-type-level-ways`; `self-typed-bodies-ways`; `tuple-comparisons-ways`; `generator-size-ways`; `decisions-review/evidence`; `type-decisions-review/evidence`; `phase3-exit/decisions-evidence`; `foundations/bound-archaeology`, `tenets-evidence`, `prelude-lens`, `rewrite-results`; `integer-power-negative-exponent` (of `integer-power-fable-judgement`); `integer-conversions-evidence` and `widen-evidence` (of `integer-conversions-2026-11-06`).
- **Pairs to leave:** `spec-refused-examples`, `overload-static-params-ways`, `fill-overloads-ways`, `flattening-questions-ways`, `anyintegral-comprises-ways`, `array-design-ways`: FACTS or the ledger cites them for measurements that the judgement does not repeat.
- **Living files to correct:** 1 script (`plan-7b/manifest/lists7b.py`, a past batch); one `sources.md`. The judgements' own references to their ways need a new path. **Sure:** yes for the first six pairs; fairly for `foundations/`: more than 20 later texts cite its evidence files.

### 8. The colliding JVM names

- **The answer:** `R/jvm-name-collisions-2026-12-17/RANKED.md`, read whole: 14 findings with their rows (R-1490 to R-1500, R-1310, R-1113, R-559), what each program must print, and what was not ranked. `SETTLED.md` answers the two questions that it left (R-1491, R-1113). Both stay.
- **Inputs that go:** the README (the run's plan), and for each of four areas the report and its `-verified` file.
- **Living files to correct:** 1 script of a past batch (`plan-42/manifest/lists42.py`). PLAN cites only `RANKED.md`. **Sure:** yes.

### 9. Inputs in folders that need no line: strike, move nothing

- **Sizes** (`perf-probes/nat/`, 13 lines with their briefs): strike `REPORT`, `followup`, `java`, `runtime`, `zero`, `triage`, `size-probes`, `size-rung-probes`. The design that they led to landed with climb batches 4 and 5. FACTS cites five of the eight by path and the ledger one, which still works. Keep `R/size-runtime-design-brief.md`, `R/nat-checking-plan.md`, `size-cost`, `opr-kind-history`, `R/size-conditions-design-2026-12-18.md`.
- **The exclusion rule** (12): strike `mie-probes/dispatch-and-route-c`, `price-keep-the-rule`, `scope-call-site-dispatch`, `spec-sentences-dated`, `prelude/exclusion-trace`. Keep `R/exclusion-design-brief.md`, whose header names the first four among its sources, with `multiple-instantiation-exclusion`, `literature`, `patents-forest-rule`, `route-c-experiment` (what a return to route C needs, P-95) and `flat-world-for-users`.
- **The distance to the switch-over** (10): strike `switch-over-distance`, `-flat`, `distance-triage`. They measure errors that climb batch 22c brought to zero. The answer today is `perf-probes/switchover-inventory/REPORT.md`.
- **Planners' probe notes** (33 lines of `compile-ladder/`): strike `plan-25/probes/NOTES`, `PROBES` of `plan-29`, `29b`, `30`, `31`, `32`, `33`, `plan-35/probes/fixes-35`, `plan-36/probes/fixes-36`, `climb-batch-3/JUDGE-review` and `REPAIR-review`. The planners after climb batch 36 have no line for such notes. Probes with an answer of their own keep theirs, as `plan-31/probes/switch-rehearsal`.
- **Sure:** yes. It is the only group with no risk.

### 10. The reviews of batch records before a launch

- **The question:** was the record sound before the launch?
- **The answer:** the record, `C/CLIMB-BATCH-N.md`. The review "made in place" put its changes there, and the record's head says so. What the batch did is in `R/batch-N-review.md`. Nobody would look for the review itself, except to check one fork.
- **Go:** all 46 `C/climb-batch-*-review*.md`, to `C/evidence/`.
- **Living files to correct:** 9: POSITIONS (one entry, `climb-batch-41-review`), the review queue (three reviews), `HELD.md` (38), one page, five scripts of past plans. About 126 texts name the path, most of them batch records that link to their own review; one replacement of `coordinator/climb-batch-` before `-review` in all of them is mechanical, and I would do it here, so that the links hold.
- **For later batches:** the coordinator's brief should name `C/evidence/` as the review's place; `batch.md` names no place today.
- **Sure:** that they are inputs, yes. That it comes last of the ten, also yes: it cuts 5 % of the lines and helps few searches.

## 3. The other groups, in short

| group | lines | go | the answer today | note |
|---|---|---|---|---|
| The revival page | 7 | 6 | `PE/revival-story.md`, the page's text | six reviews and proposals, all acted on; no living text cites them. The cheapest move after group 9. Sure |
| The record-landing workflow | 7 | 5 | `C/tools/record-landing/README.md` | `record-landing-workflow` (the design), `workflow-correction-map`, `-drafts`, `landing-skill-update`, `landing-rules-of-work-draft`; two tool readmes to correct. Sure |
| Passes over the gap ledger | 17 | 10 | how: `C/tools/ledger-pass/README.md`; what is left: `PE/ledger-splits-coverage-2026-12-04.md` | `row-mentions` (3), `row-citations/review`, `positive-rows`, `ledger-splits-followup`, `row-splits` `CHECK`, `ledger-pass/follow-ups`, `ledger-pass-design`, `rows-by-reading-run`. Judged by the lines. Fairly sure |
| The coordinator skill's making | 21 | 17 | the skill, with its `sources.md` | `rule-sort`, `-b`, the outline with its review, the rewrite plan, the writer's task, five drafts of rules that landed; the baseline interview is a kit for each new model: move it to `C/tools/`, keep its README. Nobody looks for the drafts. Fairly sure |
| The week's review of 2026-12-18 | 9 | 6 | `CORRECTIONS-record.md`, `CORRECTIONS-plan.md` | the six windows are inputs; PLAN and the queue cite them, about ten places. Little gain: do it only with other edits of PLAN |
| Reviews of the `fortress-repo` skill | 21 | 9 | `R/skills-writing-principles.md`, `R/skills-review-style.md` | four cold reads, a review, the outline and the rewrite's points of October, all acted on; one `sources.md`. Little gain |
| Small ones | 29 | 11 | – | two briefs of `run-c5/`, the brief of the report-file refusal, `interrupt-archaeology/evidence`, two session notes of `notation-collaboration/`; strike `symbolic-operators/REPORT` and `SORT`, which `symbolic-operators-2` replaced; three drafts and a check for Professor Ryu, below |

**Professor Ryu.** Three drafts of letters and a check of their claims, 0.7K to 3K each, and none says what was sent in the end and what came back. The report and its LaTeX sources came (`Papers/Variance/`). One page with the dates, the asks and the answers would serve him when he writes next. It needs his mail, so only he can close it.

## 4. Groups that look scattered and should stay

- **The five reviews of the compiler's debt** (`R/architecture-debt-2026-12-22/`). `RANKED.md` is the entry, but FACTS cites three of the area reviews in five entries, and PLAN cites one, and the coming batches build from their sections. Judge again when those rungs have landed.
- **The six design documents** (`representation-design/`), and the **territory map** (`C/map/`): each part answers its own question and is in use.
- **The natives and strings of November**, about 15 reviews in `R/`: one decision each, and POSITIONS cites seven.
- **The records and the post-batch reviews of the climb batches**, 51 and 58 lines with their kin: each is the only answer for its batch. Their lines need cutting, not their files (section 5).
- **The research and the Fable reads of 2026-12-20**, 10 lines: each read corrects a point of its report that the report still states, so a searcher needs both. Better: put each correction at the head of its report, then move the four reads.
- **Export rule 616**, 6 lines: P-182 holds the answer and cites three of them.
- **The microGPT programs of August and September**, about 45 lines in `explorations/`, `process-records/` and `R/`: history, one record for each run. Nobody has asked for the comparison that `process-records/FORMAT.md` prepared. No cause to spend reading on them; only their lines are bad (below).
- **`notation-collaboration/`**: its README leads to the other files.

## 5. Single lines that a search misses or lands on wrongly

**Lines that send a searcher wrong today.** Each is an edit of INDEX alone.

| line | what it should say |
|---|---|
| `C/overnight-2026-12-04/REPORT.md` | round 2, "not run" in the report, ran the same afternoon |
| `R/literal-design-judgement-2026-11-08.md` | the fields form was overturned on 2026-11-09 (P-174) |
| `R/numeral-fidelity-2026-11-09.md` | its verdict, "faithful", was rejected that day |
| `PE/README.md` | lists as pending the blind rerun and the comparison; the study closed on 2026-10-10 |
| `C/postmortem-2026-09-19/README.md`, `-09-29/README.md` | their reports call both out of date |
| `R/exclusion-design-brief.md` | the decision was taken: route A (P-43) |
| `R/size-runtime-design-brief.md` | "marked as not a decision"; design B was decided on 2026-09-24 and landed with climb batch 5 |
| `C/CLIMB-BATCH-29.md` | it built the field numerals, which climb batch 29b replaced |
| `R/arrays-primer-2026-11-17.md` | the page was written again on 2026-12-15 |

**Lines that do not say what the note found.**
- `C/postmortem-2026-11-30-row-932/REPORT.md`: "Post-mortem of gap-ledger R-932". It found that the row was no defect: the team left the native arrays' subscript unchecked on purpose, and a rung fixed a design.
- `C/CLIMB-BATCH-17.md`: names no rung. `C/climb-batch-40-review.md` and `-41-review.md`: give no result.
- `process-records/02` and `04` to `10`: say how the record was made, not what the run showed.

**42 lines cut off in the middle of a sentence.** The first generation of INDEX, on 2026-09-15, took 220 characters of each file. They hold who produced the note and where its probes lie, and stop before the finding: lines 7 to 44 (31 of them), 75 to 79, 104 to 109. What the ones with a lasting answer say:

| file | what a searcher would look for |
|---|---|
| `aliases-units-report.md` | why type aliases and units do not work in the team's tree: specified, half wired, probed |
| `compiled-path-gaps.md` | what the compiled path could not compile in August, by gap |
| `expressiveness-review.md` | which simplifications of `microgpt_paper.fss` ran under walk in August, and which only the specification allows |
| `libvector-report.md` | the library's own `Vector` and `Matrix` can carry a program's own element type: yes, and how |
| `sum-experiment-report.md` | `SUM` over a program's own type: works, by which routes |
| `gap-cross-run.md` | which ledger row each microGPT port hit |
| `navigation-retrospective.md` | why wrong claims that something is impossible kept recurring, and what changed |
| `process-audit.md` | counted: the specification was never consulted for a design decision before 2026-08-26 |
| `prng-findings.md` | Fortress's `random()` against Python's generator: training looks the same |
| `training-dynamics.md` | why the loss curve is a sawtooth, and where to stop |
| `test-baseline-jdk8.md` | the team's suites on JDK 8: 7 of 382 failed, and why |
| `test-suite-speedup.md` | where the suites' time went in August; four changes, all built |
| `repo-internals.md` | the module map, the phases, how a source is found |
| `backend-options.md`, `performance-roadmap.md` | routes to speed as seen in September: Truffle, LLVM, the bytecode compiler |
| `modernization-plan.md`, `rebuild-plan.md`, `c2-proposal.md` | how the revival's first history was built and rewritten; done |
| `R/fortress-characterized.md` | Fortress for a reader who knows Scala, Swift, Kotlin and Rust, area by area |
| `R/run-c-phase1`, `-c2-phase1`, `R/run-b-vs-run-b2`, `R/run-c2-vs-run-c3`, `R/astra-vs-ours`, `R/blinded-fable-vs-astra` | the verdict of each review; every file has one near its head |

The rest of the 42 are plans and worker reports of August's programs. "Report of the build of `microgpt2.fss`, August 2026" would do for each.

**58 lines of post-batch reviews, 55K characters, repeat one table of contents.** About 50 end with the review's own headings: "the misses, the briefing's use, re-measuring, the cost in three spans, the routing check, the skill sentences made false". So each of them answers every search on those words. Cut to the rungs, the landing commit and what was found, the lines that match fall so: `routing` from 52 to 7, `briefing` 37 to 13, `coordinator skill` 94 to 69, `cost` 111 to 76, `skeptic` 29 to 20. It costs no move and no reading, only the edit, and 29K of the file's 520K characters. The next review's line should follow, so the brief or the landing workflow that writes it must say so. I would do this before groups 7 to 10.
