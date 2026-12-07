<!-- An audit of the held list, `explorations/coordinator/HELD.md` at `f4120e5d2` (2026-12-06), line by line against the skills, the record and the commits: 37 of its 71 points are addressed with the evidence checked (about 20.8K of its 39.2K characters), 22 are addressed in part and 12 are still open. -->

# The held list, audited on 2026-12-07

Read on `main` at `f4120e5d2`. Nothing in the record or the skills was changed. Each entry gives the held list's section and time, the line's place in `HELD.md` and its first words, the verdict, and the evidence. A bundle's parent line and each of its sub-bullets get an entry of their own.

Paths: `coordinator/`, `fortress-repo/` and `cloud-container/` mean the skills' folders under `.claude/skills/`. Any other path that does not start with `explorations/`, `docs/` or `Specification/`, such as `BOOT.md` or `tools/orientation/admission.md`, is under `explorations/coordinator/`. "The plan" is `record-consolidation-plan.md`. "The map" is `process-engineering/workflow-correction-map-2026-12-02.md`. "QUESTIONS" is `overnight-2026-12-02/QUESTIONS.md`. "The night's report" is `overnight-2026-12-04/REPORT.md`. The 11-24 audit is `postmortem-2026-11-24-held-list/evidence/held-lines-*.md`, the last audit of this list; its verdicts are cited where they still hold.

## Held in chat (2026-12-06)

1. **23:2x, HELD.md:7, "His leaning on item 616 (R-1098), not yet a decision".** Partly.
   - Done: the archaeology (`30dd12420`, `explorations/reviews/print-overloads-archaeology-2026-12-06.md`) and the evidence in one file (`c82f96374`, `explorations/reviews/export-rule-616-evidence-2026-12-06.md`).
   - Open: the Fable 5.1 review of that file runs (`BOOT.md:12`), and item 616 has no answer (`review-queue.md:16`, `:746`).
   - Stays: his leaning (option 1, no forwarder, the api's `print`, `println` and `errorPrintln` at `Number` and `Boolean` struck) and the Fable review, until he decides.

## Held in chat (2026-12-03)

2. **23:2x, HELD.md:11, "His rule for the consolidation: remove a claim or a whole entry".** Addressed.
   - The target passage holds it: `coordinator/references/record.md:40-47`, the questions on each sentence, with question 6 at `:47`: "Does no question above keep it? Remove it. This holds for a whole entry too." Question 2 (`:43`) is his test, whether a worker or the coordinator would act otherwise. Landed `e60844e39`; its source line is `coordinator/references/sources.md`, "The form of an entry from the re-sort's pilot, 2026-12-04", third bullet. It holds the meaning.
3. **23:2x, HELD.md:12, "His go for the night of 2026-12-04".** Addressed.
   - A one-time go, used: the night ran and reported (`overnight-2026-12-04/PLAN.md`, `REPORT.md`; the re-sort's chunks from `a751ff4ed` to `9d1a7992c`, round 2 to `7dad93906`). `coordinator/SKILL.md:122`: "Write a one-time go nowhere: the launch or the commit is its trace." Fable 5.1: `coordinator/references/delegating.md:21-22`.

## Held in chat (2026-12-01)

4. **23:4x, HELD.md:16, "His point on the overnight work: the coordinator delegates planning".** Addressed.
   - Both target passages hold it, with its meaning. `coordinator/SKILL.md:81`: "Give workers the planning, the reviews of plans, the implementation and the verification". `coordinator/references/delegating.md:24`: "Run on Sonnet each small judgement on a small context, such as whether one hunk of a diff is right, or what one reference or one ledger row means." Landed `2a46ab298`.
   - The rewrite and the splits ran without his review: the Sonnet review of the rewrite's diff (`process-engineering/row-citations/review/REVIEW.md`), landed `b084c04db`; the splits' Opus check (`row-splits-2026-12-02/CHECK.md`).
5. **07:4x to 09:2x, HELD.md:18, "The skills' source map, `sources.md`, for the review of the landing" (the bundle).** Partly: sub-bullets 7, 8 and 14 stay, with 6 as their context.
6. **HELD.md:19, "Its purpose, as its header states it".** Open, as context only.
   - It holds no task or question of its own. It is the premise of the open question of entry 7 (provenance as the file's reason to exist), so it stays with it and can shrink to a clause of it.
7. **HELD.md:20, "His questions: does any step of the landing read it".** Partly.
   - Answered: no landing step read it from a change (the map, `:38`). Since `58d774c1e` the sort's evidence reads it: `tools/record-landing/sort.md:45` checks "each passage whose line in the skill's `references/sources.md` names one". His recollection is checked against the brief: the file is a change log, "one line per change" (`skill-writer-brief.md:59`), which "matches his memory" (the map, `:38`).
   - Stays: "is its form fit for that work; does it need rewriting into a useful form, perhaps keyed". No report or decision answers it; `fortress-repo/references/sources.md` is still a change log of 397K characters.
8. **HELD.md:21, "His rule: keep what works and apply it alike to every kept text and its provenance".** Partly.
   - Done for entries and rows: one citation form and one query tool (`fortress-repo/references/records.md:51`, `:74`, `:78`), a split tool for each (`:117-121`; `coordinator/references/record.md:34`).
   - Stays: the rule itself. No passage of `coordinator/` or `fortress-repo/` states it, and the skills' provenance (`sources.md`) is not brought to the histories' pattern.
9. **HELD.md:22, "His point against a script (07:4x)".** Addressed.
   - The landing's agents now use the source map with the landing's input: the landing's `prepare.sh` writes the evidence file `cites.md` with each `fortress-repo` passage and each `sources.md` line that names a changed entry or row, and the sort checks each (`tools/record-landing/sort.md:19`, `:45`; `58d774c1e`). The three replay tests passed 3 of 3 (the night's report, section 4).
10. **HELD.md:23, "Found by a quick search (08:0x), not yet the review".** Addressed.
    - A finding, overtaken by the full answer (the map, `:38`) and by the change of entry 9.
11. **HELD.md:24, "His question on duplication (08:1x)".** Addressed.
    - Answered in chat, as the line records. The normalized form is the skill's rule: `coordinator/SKILL.md:229`, "Keep one home for each thing, and point to it from elsewhere"; `coordinator/references/record.md:42`, question 1. The answer's exception, a copy with its ground in a text that every worker reads, is the coordinator's and is in no skill; it was not his ask.
12. **HELD.md:25, "His clarification (08:2x): a pointer keeps the few words".** Addressed.
    - `coordinator/references/record.md:9` (the glossary's "pointer", "with the few words") and `:29`; `fortress-repo/references/records.md:41`. They hold the meaning.
13. **HELD.md:26, "His point on the tools (09:2x)".** Addressed.
    - The form `R-307`, whole-number matching and back-references for rows: `fortress-repo/references/records.md:51`, `:74`, `:78`; `coordinator/SKILL.md:227`. No ranges: `records.md:51`, "never as a range". The rewrite of every citation: `a02c7396a`, landed (`b084c04db`), and the sweep `ac4e608ff`. His frame (a file-only memory with an index): the boot reads every FACTS opening (`coordinator/SKILL.md:239`; `c3e01466e`).
14. **HELD.md:27, "His point on the tier (08:3x)".** Partly.
    - Answered: no Sonnet stage of the three workflows reads content; the nearest owner is the sorter, on Opus (the map, `:39`). The check now exists, in the Opus sort (`tools/record-landing/sort.md:45`). The tier rule is in `coordinator/references/delegating.md:24`.
    - Stays: whether that check runs on Sonnet, as he put it. QUESTIONS ("The coordinator's to decide", 9) recommends Sonnet with the Opus sorter checking its marks; `tools/record-landing/record-landing.js` has no such stage.
15. **23:1x, HELD.md:29, "His question whether the orientation's regression quiz drives the landing's time".** Partly.
    - Corrected: the quiz runs five Opus agents in an update, not six, and only the cases that the admitted findings touch (the map, `:40`).
    - Stays: the quiz's share of the update's time is not measured. The map, `:40`: "Its share of time is not measured."
16. **07:5x, HELD.md:31, "His ask for a hard look at the landing workflow's time and its agents".** Partly.
    - Done: the count of agents per stage that the line asked for (the map, `:41`: a whole landing, 30 agents, 20 of them Opus; the orientation update's mean of 46.0 minutes).
    - Stays: the hard look itself, what makes a landing long and what to cut. The corrected workflow that landed at his "OK" of 2026-12-04 (`8bcf477ce`) took no step for its time.
17. **07:5x, HELD.md:33, "His objection to the cost of the coordinator's evidence test".** Addressed.
    - The design was withdrawn (the line; the plan, `:81`). The skill holds the reading: `coordinator/references/analysis.md:12`, "Keep a test of a process change small, and run it on the records at hand. Design no elaborate evaluation."; `coordinator/SKILL.md:85` (improve the tools that exist); `:165` (each option's cost in an ask).
18. **07:4x, HELD.md:35, "His point on a closed ledger row".** Addressed.
    - A closed row reaches the landing: the sort's evidence file `rows.md` lists each row that the range closed (`tools/record-landing/sort.md:19`), and the sort marks as false a passage that "teaches a defect whose row the range closed" (`:45`); the orientation's admission removes a passage that rests on a closed row (`tools/orientation/admission.md:13`). The R-1052 case is one of the three replay tests, passed 3 of 3 (the night's report, section 4). After the late landings, the skill cites one closed row, R-417, as history (`BOOT.md:17`).
19. **07:3x, HELD.md:37, "His word on the conversation: stop asking for a go".** Addressed.
    - `coordinator/SKILL.md:112` (only a batch, a Fable worker without a go in advance and a new deliverable wait for a go), `:82`, `:147` ("Keep replies brief"), `:161` (one ask in a message), `:186-190` (hold the points). The clean session: `74a8d3b7d`, "Boot note and plan before the clear", 2026-12-01 23:30 UTC.
20. **07:2x, HELD.md:38, "His correction: the two skipped landings of 29 November".** Addressed.
    - The plan holds the corrected account, `:83`: "The orientation grew while its update ran as designed (15.8K to 34.5K, 98 % before 2026-11-23); the skipped second runs ... explain four of its five false passages, not the growth."
21. **07:2x, HELD.md:40, "His rule on redesigning the record's process".** Addressed.
    - Both target passages hold it, with its sequence. `coordinator/SKILL.md:85`: "Improve a tool or a workflow that exists. Never design a new one in its place. Before you propose a change to one, have a worker read what it does, the reports of its trial and its post-mortems". `coordinator/references/record.md:109-114`: the four steps, a worker's analysis of why the tool fails, a pilot, the whole record, every later landing. Landed `2a46ab298`, cold-read fix of 2026-12-02.
22. **05:1x, HELD.md:42, "His points on the ledger count and the pointers into the ledger" (the bundle).** Partly: sub-bullets 23, 25, 27, 29 and 31 stay.
23. **HELD.md:43, "The 117 positive findings".** Partly.
    - Answered: `process-engineering/positive-rows-2026-12-02.md`, "The answers": no home at the time, not a briefing fault; few belong in FACTS; a small process gap; 114 can close.
    - Stays: the closing. `ledger.py count` shows 130 `POSITIVE-VERIFIED` rows open today. The status that closes one is not chosen (QUESTIONS, "The coordinator's to decide", 4), and the sentence that stops new ones waits for his yes (`BOOT.md:34`).
24. **HELD.md:44, "His idea, unsure: where defects sit in the same code, near each other, group them".** Addressed.
    - The planners group a batch's rows into rungs by the files that their fixes edit: `explorations/compile-ladder/plan-38/planner-brief.md:15`, as `explorations/compile-ladder/plan-37/planner-brief.md:18` did; climb batch 38 has "each rung one area of the tree" (`CLIMB-BATCH-38.md:1`).
25. **HELD.md:45, "Asks whether the low-hanging fruit is exhausted after climb batch 37".** Partly.
    - Answered in part: climb batch 38 holds 59 rows of small defects left (`BOOT.md:18`).
    - Stays: "or whether splitting rows will show a new batch of easy fixes". No report measures it; the plan, `:91`, lists it as open question 5.
26. **HELD.md:46, "The split command of `ledger.py` should itself rewrite the references".** Addressed.
    - `fortress-repo/references/records.md:117-121`: `split --dry-run` writes the repoint file, and `split ... --repoint FILE` rewrites every judged citation. `process-engineering/row-citations/REPORT.md`, "Commands".
27. **HELD.md:47, "The skills' 657 mentions of ledger rows".** Partly.
    - Answered: `process-engineering/row-mentions-2026-12-02/skills.md` (`a6189bd16`), "The answer": yes, the same symptom; of 126 worker passages, 51 teach a workaround, 56 describe the defect and 3 send to the row. Dispositions settled by the coordinator: QUESTIONS, "Settled", 8 to 10.
    - Stays: the cleanup. The parts that workers read still name rows 166 times, 11 of them `records.md`'s examples of the citation form: `compiler.md` 69, `revival-changes.md` 47, `interpreter.md` 34. The orientation's consolidation now running touches only `revival-changes.md`.
28. **HELD.md:48, "Rows cited in tests are probably fine".** Addressed.
    - `process-engineering/row-mentions-2026-12-02/tests.md`, "The answer": every mention is in a test that the gate's suites run, four in five label a regression test with its fixed row.
29. **HELD.md:49, "The specification's 223 mentions of ledger rows".** Partly.
    - Done: the analysis of how the practice emerged, and a draft guard rule, the coordinator's proposal (`process-engineering/row-mentions-2026-12-02/spec.md`, its sections "How the practice emerged" and "The draft guard rule").
    - Stays: the guard rule, which needs his yes to its words, and the pass. His answer on its scope is the open ask (QUESTIONS, "For him", 1; `BOOT.md:26`); it is in no review-queue item. `Specification/` still has 210 lines that name a row as `row~N`.
30. **HELD.md:50, "Accepts that the ledger pass's landing commits only the ledger".** Addressed.
    - His acceptance, recorded in the plan, `:19`. Nothing is owed.
31. **HELD.md:51, "Yes to building the split tool".** Partly.
    - Done: the tool (`ledger.py split`, `record.py split`); splitting as part of the work (`fortress-repo/references/records.md:49`, "If a row that your brief gives you holds more than one gap, split it"); his order, ledger first (the splits of 2026-12-02 over all 650 open rows, `process-engineering/ledger-splits-coverage-2026-12-04.md`, "In short"), then the FACTS re-sort with the openings in its pass (the night's report).
    - Stays: "a split step in the ledger pass". The ledger pass's writer gives no split disposition (`tools/ledger-pass/writer.md:12-16`), and its briefs change only at his yes.
32. **HELD.md:52, "we need a fresh session to recap the plan".** Addressed.
    - The recap answered the plan's questions 1 to 3 (the plan, `:69-81`), and the clean session came at 2026-12-01 23:30 UTC (`74a8d3b7d`).

## Held in chat (2026-11-30)

33. **21:0x, HELD.md:56, "His reading of the coordinator's record-consolidation plan" (the bundle).** Partly: sub-bullet 34 stays.
34. **HELD.md:57, "All the quality problems must be addressed".** Partly.
    - Done: the rules that stop a writer from combining subjects, for workers (`fortress-repo/references/records.md:41`, `:49`), for the pass (`coordinator/references/record.md:34`) and for the landing (`tools/record-landing/sort.md`, its rule on "F-N split"); one pass over both, the ledger's splits of 2026-12-02 and the FACTS re-sort's two rounds of 2026-12-04 (the night's report; `7dad93906`).
    - Stays: the FACTS items that both rounds held, owed as clarity chunks (`BOOT.md:30`), and the rows with two defects that the coverage check found (`process-engineering/ledger-splits-coverage-2026-12-04.md`, "In short").
35. **HELD.md:58, "Asks whether the experiment's 8 entries with four or more claims match".** Addressed.
    - The plan, `:41`; the refreshed map settles the seven contested entries (QUESTIONS, "Settled", 1; `sorting-map-2026-12-02/MAP.md`).
36. **HELD.md:59, "Facts that repeat open ledger rows must leave FACTS".** Addressed.
    - The rule: `coordinator/references/record.md:28` ("The row's message, cause and workaround stay in the row") and `:42`. The measure, re-taken: the plan, `:42` (13.4 %, 59K characters). The re-sort applied it. The phrase "cost upkeep, not load" comes from `experiment-2026-11-30-unskilled-fable/evidence/5a-comparison-rows-questioned.md:137`; the rule overtook its "leave them for now".
37. **HELD.md:60, "Asks what the 36-scenario test of decisions is".** Addressed.
    - The plan, `:45` (twelve scenarios, 36 points) and `:51` (the "Held in" pointer lines, dropped).
38. **HELD.md:61, "Agrees: the rewritten texts and the cut to 600 are dropped".** Addressed.
    - `coordinator/references/record.md:37`, "An entry is as long as its claims need. No size is a target."; `:74`, the list over 600 "is a measure, and asks for no action".
39. **HELD.md:62, "On the opening's rules".** Addressed.
    - A worker tested the rules on 41 real entries (`resort-rule-test-2026-12-02/REPORT.md`), the pilot ran, and the rule that it proved is `coordinator/references/record.md:20` (`e60844e39`).
40. **HELD.md:63, "Yes to the memory-docs scout".** Addressed.
    - The scout's fetch: the plan, `:9`. The openings script: `facts-extract.sh 'titles:'` (`001b9f187`), and `positions-facts.sh --boot` (`c3e01466e`).
41. **HELD.md:64, "No separate 'openings mode'".** Addressed.
    - The plan, `:69`: answered, one pass per chunk; `coordinator/references/record.md:20`.
42. **HELD.md:65, "Yes to a pilot of one chunk of about 25 entries on a page".** Addressed.
    - The map of 2026-11-24 refreshed, not reinvented (`sorting-map-2026-12-02/MAP.md`); the pilot chunk "inference" (`process-engineering/resort-pilot-prep-2026-12-03.md`); his go of 2026-12-03 (entry 3) put a Fable judgement of the pilot in place of the page.
43. **HELD.md:66, "The FACTS consolidation probably runs apart from the skill update".** Addressed.
    - The three catch-ups ran on 2026-12-05, after the consolidation (`895766882` to `396c85467`; `67c779b2c`).
44. **HELD.md:67, "Split and merge by subject in this pass".** Addressed.
    - The night's report, "In short" and section 1: 348 entries to 331.
45. **21:3x, HELD.md:68, "His answers to the orientation review's three questions".** Addressed.
    - (1) R-405: review-queue items 551 and 552 (`review-queue.md:108-109`, `:165`, `:172`); the rule stays in `fortress-repo/references/revival-changes.md:136`. (2) `coordinator/SKILL.md:114`: search the record first, an entry's history with his words included, and act on what settles a question; QUESTIONS searched his words so. (3) `tools/orientation/admission.md:14`: "A one-area passage that is already in the orientation keeps its place: the curator decides each such move after he has seen it." His waiver for the consolidation now running is in `BOOT.md:11`.
46. **20:3x, HELD.md:69, "His rule on the gap ledger: one row per defect".** Addressed.
    - The target passage holds it: `fortress-repo/references/records.md:49` ("A row holds one gap ... split it with `split`") and `:117-121` (the split repoints every citation); landed `9b01c52ca`. The catch-up: `revival-changes.md:85` and `compiler.md:174` cite R-1173; `fortress-repo/references/sources.md:989` and `:996` keep R-307 as history ("R-307 before its split"). The measurement and the pass over the whole ledger: `process-engineering/ledger-splits-coverage-2026-12-04.md`, "In short".
47. **20:1x, HELD.md:70, "His rule on model names in scripts".** Addressed.
    - Both target passages hold it: `fortress-repo/references/committing.md:17` ("except in a script that your brief says must run one version of a model. There, select the version by its identifier, and name it in full in a comment"; `9b01c52ca`), and `coordinator/references/delegating.md:21-22` (`2a46ab298`).
48. **20:0x, HELD.md:71, "His decision on the revival part".** Partly.
    - Done: the admission test is in the writer's instructions (`tools/orientation/admission.md:5-11`, the curator's test, by home), the part is read whole (`tools/orientation/README.md:5`; `fortress-repo/SKILL.md:204`), and the budget guards growth (`README.md:8`; `coordinator/references/record.md:124`, consolidate mode when an update cannot keep it within the budget).
    - Stays: "The part is 34.5K characters against the tool's budget of 8K to 12K." Today 34,192 characters; its consolidation runs (`BOOT.md:11`).
49. **19:4x, HELD.md:72, "His rule on Fable: every Fable worker runs on Fable 5.1".** Addressed.
    - `coordinator/references/delegating.md:21-22`, with the lapse when a newer Fable comes and the way a script selects 5.1 (`2a46ab298`; `coordinator/references/sources.md`, "The curator's held rules, 2026-12-02", first bullet). It holds the meaning.
50. **09:17, HELD.md:73, "The landing workflow's skill update was switched off by the coordinator's drift".** Addressed.
    - Its open part is done. The workflow is one run again: `3c6a58624`, landed at his "OK" of 2026-12-04 11:3x UTC (`8bcf477ce`); `coordinator/references/batch.md:103` agrees. The second runs of climb batches 36b, 37 and 37b ran on 2026-12-05 (`895766882` to `396c85467`; `67c779b2c`, "the three late landings done").
51. **04:2x to 05:0x, HELD.md:74, "The refused pushes of workers".** Addressed.
    - Found which (`process-engineering/push-refusals-2026-11-30.md`); the allow rule `c455506e4`. No line for the skill writer is owed until he says.

## Held in chat (2026-11-24)

52. **15:2x, HELD.md:78, "For the skill writer, `references/delegating.md`, 'What a brief holds'".** Addressed.
    - `coordinator/references/delegating.md:51`: "No order to commit nothing. The worker commits and pushes its own report and work" (`2a46ab298`). It holds the meaning.
53. **09:4x, HELD.md:79, "For analysis, the coordinator's own entry".** Open.
    - No analysis covers it. `git grep` finds the case only in this list and in the 11-24 audit (`postmortem-2026-11-24-held-list/evidence/held-lines-001-074.md:76-80`, "Owed: the analysis ... in a post-mortem").

## Held in chat (2026-11-23)

54. **12:5x to 13:2x, HELD.md:83, "For analysis, at his words 'You're gaslighting me'".** Open.
    - No analysis beside dead end 3 (`explorations/reviews/process-dead-ends-2026-11-23.md`) covers this case (11-24 audit, `postmortem-2026-11-24-held-list/evidence/held-lines-001-074.md:82-86`). The check that the audit named is also open: `coordinator/SKILL.md:158` ("take neither side") has no guard against its use in defence of the record's words.

## Held from his page comments on the page of `fortress-repo` changes, version 32

55. **06:19 on 11-22, HELD.md:89, "change 39 ... Mostly LGTM".** Partly.
    - The question's home: review-queue item 401, settled, "R-923 holds the repair" (`review-queue.md:880`).
    - Stays: the repair, his "signal where we should focus impl. energy". R-923 is `NEGATIVE-VERIFIED` and is not among climb batch 38's 59 rows (`CLIMB-BATCH-38.md:1`); the 11-24 audit owed "a rung that repairs R-923, put in a planned batch".

## Held in chat (2026-11-19)

56. **06:2x, HELD.md:93, "His objection to the lists in the expected-failure step".** Addressed.
    - `coordinator/references/skill-rewrite.md:3` (a rule states a principle, not a program of cases) and `:15` ("If a flag's fix would be a list of cases, decline the flag, or meet it with a principle that covers the cases"; `2a46ab298`). It holds the meaning.

## Held from his page comments on the page of skill drafts, version 27

57. **06:23, HELD.md:99, "On draft 39 (the default of an ask)".** Open.
    - The review of the skills' evolution, the distribution of instructions between the router, `SKILL.md` and the parts, has not run. No report or PLAN line holds it (`git grep` for "imbalance", "skill evolution", "router" finds none).

## Held from his page comments on the answers page

58. **12:28, HELD.md:105, "On dispatch on every argument".** Partly.
    - Answered on the page's thread, as the line says.
    - Stays: "no note in the tree". The answer is nowhere in the repository: `git grep` for "dispatch efficiently" finds only `HELD.md`, the 11-24 audit and `tools/spec-html/notes-export-2026-11-15.txt`, which holds his question. The 11-24 audit owed the note, or the promise dropped.

## Held in chat (2026-11-17)

59. **06:4x, HELD.md:109, "His go for run 2 of climb batch 31".** Addressed.
    - The rule: `coordinator/SKILL.md:104-108` (asked before the work, landed then asked, a hold only for what cannot be undone or acts against his word) and `coordinator/references/batch.md:39` ("take its recommended default, and launch"), edited at his order of 2026-11-24 (`bf8e946da`). The forks: O3 is item 518, settled by P-68 (`review-queue.md:941`); O4 is item 519, moot since R-959 closed (`:1448`).

## Held in chat (2026-11-15)

60. **23:1x, HELD.md:116, "His word on the blackboard letters".** Open.
    - The line owes a parked line in PLAN beside R-18, marked as his lean. None exists: `PLAN.md`, `review-queue.md` and `POSITIONS.md` hold no "ℤ32", "blackboard" or "typealias". R-18 is open.

## Held in chat (2026-11-10)

61. **16:4x, HELD.md:120, "His idea for the published specification, as a museum exhibit".** Partly.
    - Done: the editions are published with pointers both ways (`3fc1ac6e7`; `docs/specification/editions.html`).
    - Stays: "maybe have some notes on the evolution between those revisions, what was added". The editions page says that the team's appendix of the changes since 1.0 "is a stub" (`docs/specification/editions.html:29`), and no PLAN line holds the notes.

## Held in chat (2026-11-09)

62. **09:3x, HELD.md:124, "His word on the landing".** Open.
    - P-165's history still gives the boot note's paraphrase "P-165 included" as his word (`POSITIONS-history.md:3832`), and no block quotes "Let it land as the batch wrote it".

## Held in chat (2026-11-06)

63. **09:5x, HELD.md:128, "His word on the check-ins: start the check-in right at the weekly reset".** Open.
    - No skill holds it. `cloud-container/references/stops.md:41-43` says only that a launch that succeeds is the sign that the limit lifted. On 2026-12-04 the runs resumed at 10:18 UTC, after a reset at 10:00 (the night's report, "In short").

## Held in chat (2026-11-03)

64. **18:3x, HELD.md:132, "The review queue, about 100K characters and 312 open items, scared him most".** Partly.
    - Done: the queue holds only questions (`coordinator/SKILL.md:29`), by the triage of 2026-11-23 (`process-engineering/queue-triage-2026-11-23.md`); the held list is down from 84K characters on 2026-11-24 to 39K.
    - Stays: the consolidation of the queue, the held list and PLAN. The queue is 385K characters: 98 open items in part (b), 176K, and a part (a) of settled items that reads as history again. PLAN is 287K.

## Held in chat (2026-11-02)

65. **07:4x, HELD.md:136, "The order of the work: correcting the record after a post-mortem".** Open.
    - No passage of `coordinator/` holds either part: that the record's corrections land before the next batch, or that the coordinator weighs its context and proposes when to compact (`grep` for "compact" and "540" finds only the boot and the boot note's rewrite at a compaction ask, `SKILL.md:236`, `:260`). The 11-24 audit owed the same (`postmortem-2026-11-24-held-list/evidence/held-lines-151-241.md:45-48`).
66. **06:51, HELD.md:137, "The skills are large (several hundred kilobytes)".** Partly.
    - Done: the principle, `coordinator/references/skill-rewrite.md:3` ("A skill is a minimal set").
    - Stays: the pass itself. No PLAN line schedules a minimal pass over the skills; only the orientation's consolidation runs now (`BOOT.md:11`).

## Held in chat (2026-10-28)

67. **10:39, HELD.md:141, "Three asks, delegated".** Partly.
    - Done: ask 1 (`postmortem-2026-10-28/evidence/haiku-and-row-816.md`, which he accepted); ask 2 (`41c3b3491`); the delegation rule, `coordinator/SKILL.md:81` (its source line names 2026-10-28, 10:39 UTC).
    - Stays: ask 3, "whether the coordinator's delegation has declined since the early Fable sessions". Not measured (`postmortem-2026-10-28/REPORT.md`; 11-24 audit, `postmortem-2026-11-24-held-list/evidence/held-lines-151-241.md:56-60`).

## Held while he reads (2026-09-27)

68. **HELD.md:149, "He wants to understand the tests added, e.g. why `PowChooseLcmRungE` has 50 checks".** Open.
    - No answer on file: `git grep` for the test's name under `explorations/` finds only landing and gate files, none of them an answer.

## Smaller items he still owns

69. **HELD.md:153, "2026-09-21: the two noise commits on `main`".** Open.
    - Both commits are on `main` (`git merge-base --is-ancestor 8fcca6703 HEAD`). The cleaner pass that would drop them is parked (`PLAN.md:257`, "commits that cancel each other are dropped together").
70. **HELD.md:154, "The history rewrite that drops the four verbatim transcript files".** Open.
    - Not run. `PLAN.md:257`'s cleaner pass, the process record on a branch of its own, would cover it.
71. **HELD.md:155, "Ledger R-321 (`asString` rendering), the gate's thread count, R-348 from batch 2".** Open.
    - R-321, R-348 and R-320 are `NEGATIVE-VERIFIED`. Each has a home besides this line: R-321 `PLAN.md:85`; the gate's thread count `PLAN.md:230`; R-348 `PLAN.md:254`; R-320 `review-queue.md:440` (item 36) and `PLAN.md:90`. The 11-24 audit judged that the line could leave the list for that reason (`postmortem-2026-11-24-held-list/evidence/held-lines-151-241.md:80-84`).

## Totals

- Addressed: 37. HELD.md:11, 12, 16, 22 to 26, 33, 35, 37, 38, 40, 44, 46, 48, 50, 52, 58 to 70, 72 to 74, 78, 93, 109.
- Partly: 22. HELD.md:7, 18, 20, 21, 27, 29, 31, 42, 43, 45, 47, 49, 51, 56, 57, 71, 89, 105, 120, 132, 137, 141. Three of them (18, 42, 56) are bundle headers that stay with their open sub-bullets.
- Open: 12. HELD.md:19, 79, 83, 99, 116, 124, 128, 136, 149, 153, 154, 155.
- The addressed lines hold 20,806 characters, newlines included, of the list's 39,200: 53 %. The parts of the partly addressed lines that could go are not counted.
