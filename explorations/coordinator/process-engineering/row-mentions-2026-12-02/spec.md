<!-- How the specification came to cite gap-ledger rows in 223 places, from the scout's evidence of 2026-12-02; a draft guard rule, the coordinator's proposal for the curator, on which part of the record and the tree may point to which, with the failure on record behind each forbidden direction; and what the pass that cleans the specification would face, by kind of mention. -->

# The specification's mentions of ledger rows: how they came, a guard rule, and the cleanup

Brief: `explorations/coordinator/overnight-2026-12-02/briefs/08-spec-mentions-analysis.md`. Tree: `main` at `274357bd3`. The scout's files are copied beside this report: `evidence/spec-mentions.tsv` (one line per mention: file, line, the rows it names, its construct, the commit that last wrote the line by `git blame -w -M`, that commit's date and subject, and the batch and reports that the commit names) and `evidence/spec-sources.md` (the first commits that wrote a mention, and every passage of the skills and briefs that asked for, allowed or showed one). I take the scout's facts as found, and I checked at its source each fact that a conclusion below rests on alone; each such check is named where it is used.

The curator's ruling (held list, 2026-12-01, the 05:0x item): the specification must never point to the gap ledger; a ledger row may point to the specification as the ground of its defect, never the other way; "Desinsectization. Like no bug mentions in specs."

## The counts

From `evidence/spec-mentions.tsv`, with the ledger as it stood on 2026-12-02:

- **223 mentions** in 12 files, naming 173 different rows. By construct: 186 in Appendix I entries (`Specification/appendices/changes.tex`), 36 in `\revision` boxes in the chapters, 1 in the plain text of an appendix's proof (`Specification/appendices/overloading-function.tex:31`, R-487).
- **By month of the commit that last wrote the line:** 26 in September, 102 in October, 94 in November. 81 different commits.
- **The rows' status today:** 116 `NEGATIVE-VERIFIED`, 10 `CONTESTED`, 44 `FIXED`, 3 `DUPLICATE`. **62 mentions name a closed row.**
- **The form:** 217 are a parenthesis, "(row~N of the revival's gap ledger)" or "(row~N)". 6 are part of the sentence's grammar and need rewording, not a cut: `changes.tex:296`, `:4221`, `:6734`; `numbers-advanced.tex:30`; `conversions-coercions.tex:736`; `trait-parameters.tex:472`.
- **The reverse pointer already exists.** Every ledger row has a spec cell, which the row template requires (`ledger.py`, header: "spec: the .tex file and the section heading in quotes ... `silent` where the specification does not say"), and `ledger.py find --cites Specification/basic/inference.tex` lists the rows grounded in a file. Of the 39 row-and-file pairs that the 37 chapter-box mentions make, 24 rows cite that chapter in their own line; the other 15 cite another passage, such as the chapter where the construct is defined. An Appendix I mention duplicates the pointer that its row's spec cell holds to the chapter that the entry revises.

## How the practice emerged

### The first commits: rung S's route to a text that stays true (2026-09-26)

The first mention is in `3924e7ec3` (2026-09-26 16:14 UTC), climb batch 5's rung S, "The specification states instantiation exclusion, and its refused examples take the library's shapes". It wrote Appendix I's revival section and its first entries. No earlier commit touches `Specification/` with a mention (the scout, `spec-sources.md` section 1).

Two passages of that commit carry the practice; I read both at `3924e7ec3`:

- The brief, `explorations/coordinator/CLIMB-BATCH-5.md:118`, for the where-clause callout: one sentence on the `covariant` modifier "and a pointer to the decision record and ledger row 404". This is an instruction to put a ledger row into a callout of the specification. It became `trait-parameters.tex:472`, still at HEAD: "the revival's decision record and row~404 of its gap ledger say what is known of it".
- The rung's decision record, `explorations/compile-ladder/rung-spec-route-a/decision-record.md:521`: "The size-exclusion effect stated by the ledger row (row 402) rather than as done or not done, so that the text is true whether or not rung Z lands."

The second line is the reason, and it explains the practice. The rung changed the text while another rung, Z, changed the checker in the same batch. To keep the Effect true whichever landed, the rung wrote the implementation's state as a pointer to the tracker that holds it. The pointer solved a sequencing problem of one batch. It put a changing status into the most lasting text of the project.

The next brief repeated it: `CLIMB-BATCH-6.md` (`73f8ccf9b`, 2026-09-26) expected `reductions.tex` and a superseded chapter's callout to carry rows (`spec-sources.md` 2.3). By 2026-09-30, ten commits had written mentions, all under briefs and decision records: the skill `fortress-repo` did not exist yet (`spec-sources.md` section 1).

### The skill took the practice from the specification and made it a rule (2026-10-04 to 2026-10-08)

`70736a81d` (2026-10-04, "The three project skills") wrote the specification part. Its passage on a disagreement between the text and an implementation, which I read at that commit (`area-specification.md:26`): "... a ledger row records the departure, a gated `XXX` test asserts the text's answer on the path that departs (`tests-writing.md`), and the row is named among the departures in the passage's Appendix I entry, so that the text claims no more than holds."

The skill's own source file says where the rule came from: `fortress-repo` `references/sources.md:408`, "The departures named as those that the entry's effect lists, each with its row: `Specification/appendices/changes.tex:1825-1830`, among others." So the skill writer read the practice in the specification's entries and wrote it down as the rule. From then on, every rung that changed the text or met a departure was told to write a mention.

`9a9c30d95` (2026-10-08, "the cold reads' fixes") gave it its present words, still at HEAD in `.claude/skills/fortress-repo/references/specification.md`:

- `:22`: "the affected sections, the change, its rationale and its effect. The effect names each departure: each way in which walk or the compiled path does not do what the new text says, with its ledger row."
- `:58`: "If the passage has an Appendix I entry, name the departure or the conflict in the entry's effect, with its ledger row. Then the text claims no more than holds."

The purpose that the part gives the form, `specification.md:19`: "so that no disagreement between the text and an implementation stays hidden". That purpose is sound. The practice served it from the wrong side: the row's spec cell already pointed from the defect to the passage, and the query that reads that pointer backwards (`ledger.py find --cites`) came later.

### The cost appeared, and the response was another rule, not a stop (2026-10 onward)

Climb batch 9's review found its one blocking finding in an Effect made false. `explorations/reviews/batch-9-review.md:114`: the Effect of "The traits that extend a closed trait" said "The interpreter does not check comprises clauses", and rung K's change to walk made it false; `:115`, "K could not edit the specification, and its report named no sentence it made false." The skill's answer (`sources.md:461`) was a new item in every report, `fortress-repo` `references/records.md:16`, "Sentences of the specification made false. ... Such a sentence says what walk or the compiled path does. It is in the effect of an Appendix I entry ..., or in a `\revision` or `\note{}` box". The rule took the implementation's sentences in the specification as normal, and added a duty to keep them true.

From climb batch 11 to 37, every batch brief carries such items, per rung (`grep -c` of "**Specification.**" or "made false" gives 4 to 21 lines per brief; the items cover FACTS sentences too, so the count is an upper bound). Batch 24's briefs show the load: `CLIMB-BATCH-24.md:163`, `:197`, `:264`, `:298`, each a rung's sentence of an Appendix I Effect that its fix makes false and that the gather rewrites. Later briefs found and edited sentences by their row numbers (`spec-sources.md` 2.6: batches 10, 11, 14, 18, 19, 24): `CLIMB-BATCH-18.md:212`, "the clauses on row 771 ... and on row 753 ... become false as each row is repaired: edit them in the revision form".

### Why no step stopped it

- **No rule said which way a pointer goes.** Appendix I's introduction (`changes.tex:18-63`) says nothing about rows (`spec-sources.md` 2.5). Nothing in the skills forbids a mention (2.7).
- **The record's habit of citing rows reached the specification.** `coordinator` `references/record.md`, "What an entry is", allows "row N" in an entry. The specification was written and maintained by the same workers, under the same skill, as the record, so it was treated as one more part of the record, not as the team's text that the record rests on.
- **The curator's decision on the form handed its content to the skill.** P-96 lists what an Appendix I entry holds (its reason, its original text, the way back to route C, the decision it follows) and nothing about departures or rows. It ends: "The `fortress-repo` skill's `references/specification.md` gives each part in full, including what else an Appendix I entry holds." The effect-with-its-row rule entered through that sentence, so it stood in the skill without ever reaching the curator.
- **The same symptom in the skills.** The skills' mentions (`skills.md`, beside this file, "The answer") are the ledger restated as teaching: 56 passages describe a defect, 51 teach a workaround, and 11 still teach a defect fixed since. The specification's departure sentences are the same restatement in a text read as lasting.

## The draft guard rule (the coordinator's proposal, not the curator's yes)

### Its principle

A pointer goes from a text to the ground of its claim, or to the one home of a thing that it names. The ground lasts longer than the text that rests on it. A text that readers take as lasting (the specification, POSITIONS, FACTS, a skill's rule, a test) never points to an item whose state changes, and never restates one: a ledger row closes, an `XXX` test loses its prefix, a PLAN item moves to `PLAN-history.md`, a review-queue item is answered, a cleaning removes a probe's output. When the item changes, the lasting text says what is no longer true, and no step tells its writer.

### The words, and where they would go

**1. `coordinator` `SKILL.md`, "The record: what goes where", a new bullet after "Keep one home for each thing, and point to it from elsewhere":**

> - Point only in the allowed directions (`references/record.md`, "Which part may point to which"). A pointer goes from a text to the ground of its claim, or to the one home of a thing that it names. The specification, POSITIONS, FACTS, a skill's rule and a test never point to an item whose state changes, and never restate one: a ledger row, an `XXX` test, an item of PLAN, the review queue or the held list, a probe's output. The specification names no ledger row and no behaviour of walk or the compiled path. A ledger row points to the specification as the ground of its defect.

**2. `coordinator` `references/record.md`, a new section "Which part may point to which", after "What an entry is":**

> ## Which part may point to which
>
> A pointer carries a few words on what it names, such as a row's subject. It never restates the item: not a row's defect, cause or workaround, and not an entry's claim. A part points only as this table allows.
>
> | From | May point to | Never points to |
> |---|---|---|
> | The specification (`Specification/`) | Its own sections, with `\secref`. The team's other texts: `Specification-1.0-frozen/`, `Documentation/`, `Papers/`. In an Appendix I entry: the curator's decision that the change follows, by its date, and the document that holds the change's full reasoning (P-96). | A ledger row. A test. A FACTS or POSITIONS entry by number. PLAN, the review queue, the held list, the boot note. A skill. A probe, its output, or any file that a cleaning can remove. It also states no behaviour of walk or the compiled path: a departure is a ledger row. |
> | A ledger row | In its spec cell, the passage that grounds its defect, or `silent`. Its reproducer test. The code, at a commit. The commits that found and fixed it. Its sibling rows. The FACTS entry or the POSITIONS entry that bears on it. The review-queue item that holds its open question. | A skill. PLAN. The held list. The boot note. |
> | A FACTS entry | Its test. The report section that holds its detail. The decision that it builds, by number. A ledger row, by number with a few words. Other FACTS entries. | A skill. PLAN, a review-queue item, the held list, the boot note. |
> | A POSITIONS entry | The FACTS entries that it rests on. Its ground in the specification, the team's texts, the library or a ledger row. A test that pins it. | A skill, for any part of the decision. PLAN, the review queue, the held list, the boot note. |
> | A skill's rule (`SKILL.md` and its parts, except `references/sources.md`) | POSITIONS and FACTS entries by number. The specification, the code and the tests. The files of the record by name, as places to work. A ledger row, by number with a few words, to send the worker to it (P-180: not its workaround). | An item of PLAN, the review queue or the held list. |
> | A skill's `references/sources.md` | Any part, as the ground of a passage. | |
> | A test | The specification, by file and section (`fortress-repo` `references/tests-writing.md`). The ledger row that it reproduces or guards. The POSITIONS entry whose accepted limit it pins. | A FACTS entry. PLAN, the review queue, the held list. A skill. A report. |
> | A report, note, decision record or brief under `explorations/` | Any part, as it stood at the report's commit. | |
> | PLAN, the review queue, the held list, the boot note | Entries, rows, reports, and each other. | |
> | INDEX | The notes under `explorations/`, one line each. | Anything else. |
>
> If you find a pointer against the table, move what it says to its home, and leave a pointer in an allowed direction, or none. `ledger.py landing-check` finds the forbidden pointers that a landing adds (`fortress-repo` `references/records.md`).

**3. `fortress-repo`, for the workers:**

- `references/specification.md:22`, replaced: "the affected sections, the change, its rationale and its effect. The effect says what the change means for programs: which programs change meaning, become valid, or stop being valid. It names no ledger row, no test, and no behaviour of walk or the compiled path."
- `references/specification.md:58`, replaced: "The text never names a departure. Record it as a ledger row whose spec cell cites the passage. `ledger.py find --cites Specification/FILE` lists the rows that a passage grounds."
- `references/specification.md`, step 2, after the `\revision` form: "The callout says what changed in the language, never what an implementation does."
- `references/records.md:16`, "Sentences of the specification made false": kept until the cleanup pass lands, since the old departure sentences still go false; then removed.
- `references/records.md`, "Writing to the record", one paragraph: "Point only as `coordinator`'s table allows. In short: the specification names no ledger row, no test and no behaviour of an implementation; a row points to the specification. A FACTS entry never cites a skill. Nothing in FACTS, POSITIONS, a skill's rule or a test names an item of PLAN, the review queue or the held list."

**4. The check, in `ledger.py landing-check BASE`**, the nearest step to this rule (`workflow-correction-map-2026-12-02.md`, "The points of 2026-12-01 that no adjustment covers"). Over the lines that `BASE..HEAD` adds, it reports a problem and exits 1:

- under `Specification/`: `rows?~?\s*[0-9]`, `\bR-[0-9]+`, `gap ledger`, `XXX[A-Za-z0-9_]+\.(fss|test)`, `explorations/[^}]*/probes/`, `tmp/`;
- in `FACTS.md` or `POSITIONS.md`: `.claude/skills`, "`fortress-repo` skill", "`coordinator` skill";
- in the ledger: `PLAN`, `HELD.md`, "held list", "boot note";
- in a test under `ProjectFortress/` (`*.fss`, `*.test`): `explorations/coordinator/(PLAN|HELD|FACTS|POSITIONS)`, `.claude/skills`.

It reads the added lines, not the whole tree, until the cleanup pass lands, so that the 223 old mentions do not turn every landing red; after the pass, it reads the whole tree. A grep cannot find a departure written without a row; the batch's review and the cold read of each specification change read for that. The tools worker is changing `ledger.py` tonight, so this is a proposal for its next writer, not a change made here.

### The failure on record behind each forbidden direction

| Direction forbidden | The failure on record |
|---|---|
| Specification to the ledger | The 223 mentions; 62 name a closed row. A fix makes the sentence false: climb batch 9's one blocking finding (`explorations/reviews/batch-9-review.md:114-115`), and per-rung "made false" items in every brief from climb batch 11 to 37 (`CLIMB-BATCH-24.md:163`, `:197`, `:264`, `:298`). `conversions-coercions.tex:734-736` and `changes.tex:3503-3505` name R-19, `FIXED`, for a failure that is P-59's accepted limit of walk (`tests.md`, beside this file, finding 1). The curator's ruling. |
| Specification to an implementation's behaviour | The same: each departure sentence goes false when its row is fixed, as in batch 9. |
| Specification to a test | The same two passages name `XXXCoercionStaticRungC.fss` and `XXXCoercionStaticNarrowRungC.fss` as the gate of R-19; `tests.md` finding 1 shows that the label is stale. An `XXX` name leaves when its defect closes. |
| Specification to a probe or other removable file | `changes.tex:1315` names `explorations/compile-ladder/rung-spec-numbers/probes/skeptic/SkSumClauseTyped.t1.txt`, removed by `ab067d9b6` ("Cleaning by kind: explorations/compile-ladder"). The pointer is dangling. |
| FACTS to a skill | The consolidation pilot of 2026-11-24 cut entries because the skill held their rule; the curator: "Facts can never cite skill ... It can never be a ground for reducing what's written in the fact" (`postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` 5.3; `ADJUSTMENTS.md`, 9). FACTS still has 24 lines that name a skill, among them F-11 and F-17 (a `grep`, not read one by one). |
| POSITIONS to a skill | P-96 hands "what else an Appendix I entry holds" to `specification.md`. The effect-with-its-row rule entered there, without the curator's word: the route of this practice. P-19 also names the skill (no failure found for it). |
| A ledger row to PLAN | R-424's notes cite "PLAN, 'Decision D2 of climb batch 9's rung W'". PLAN no longer holds that heading; only `PLAN-history.md` does. 9 rows name PLAN or the held list (a `grep`). |
| A test to PLAN | `ProjectFortress/compiler_tests/MutableTopLevelVar.fss:1`, "Rung 3 of explorations/coordinator/PLAN.md": PLAN has no rung 3 today (`grep -c` gives 0). |
| A skill's rule restating a row | `skills.md`, beside this file: 11 worker passages teach a defect fixed since. P-180. |
| FACTS or POSITIONS to PLAN, the review queue, the held list | The rule exists (`coordinator` `references/record.md`, "What an entry is": "no PLAN phase or item, no review-queue item"). No failure found in this work. |
| A ledger row to a skill or the held list | No failure on record. One row names a skill part (`gate.md`). |
| A skill's rule to PLAN, the queue or the held list | No failure on record. |
| A test to FACTS, a skill or a report | No failure on record: no test names an F- or P- entry today. |
| INDEX to anything but a note | No failure on record. |

## What the cleanup pass would face

Not run tonight. The pass faces these kinds. The construct counts, the closed rows and the grammatical forms are exact. The kinds by content come from a keyword reading of each mention's sentence (whether it names an implementation, a date, a test, a record document), so they are approximate and overlap.

| Kind | About | Example | What the pass does |
|---|---|---|---|
| A present departure of walk or the compiled path, with its row | 165 | `parallelism.tex:20`, "On the compiled path a spawned thread has no methods (row~82 ...)" | By Q1, way (b): cut the sentence. First check that the row's spec cell cites the passage; if not, rewrite the row's cell (the allowed direction). By way (a): cut the parenthesis only. |
| A dated history of a repair | 36 | `changes.tex:2693`, "Until 9~October 2026 it gave none there (row~644)." | Cut the sentence: git and the ledger's history hold it. |
| A sentence of the language whose ground was a defect | some of the 27 sentences that name no implementation | `advanced/overloading.tex:337` (R-492, `FIXED`), `:651` (R-398, `FIXED`) | Keep the sentence, cut the pointer. The reasoning is in the decision record. |
| A row paired with a test, or "gated as an expected failure" | 16 | `conversions-coercions.tex:734-736` | Cut with the departure; 10 `XXX` names in 2 files go with it. |
| A row paired with the decision record or the worklist | 5 | `trait-parameters.tex:472`, `numbers-advanced.tex:30`, `changes.tex:296`, `:1095` (R-404, worklist item 12) | Keep the decision record by Q2; cut the row and the worklist item. |
| An open question deferred to a row | 2 or 3 | `changes.tex:4221` (R-330), `:4870` (R-834) | If the sentence is about the language, keep "the text does not settle ..." without the row; the question's home is its row or queue item. If it is about a checker, cut it. |
| The row inside a proof's assumption | 2 | `overloading-function.tex:31` and `advanced/overloading.tex:733` (R-487) | Cut the clause on the implementation; keep the proof and its stated assumption. |

What the pass also meets:

- **6 grammatical mentions** need the sentence rewritten (listed under "The counts").
- **62 mentions of closed rows**: 35 in dated sentences, 27 in present ones. A present sentence on a `FIXED` row may still be true (`changes.tex:100-102`, R-402, states what the checker now refuses) or false; each is read against the code.
- **Effects left with nothing.** 55 entries of Appendix I have an Effect. An Effect made only of departures becomes "None on the language", or states what programs gain or lose. Not counted.
- **Departures without a row.** By way (b), the pass reads every implementation sentence, not only those with a row: `changes.tex` has 391 lines that name the interpreter, walk, the checker, the code generator or the compiled path, and the chapters have 83 such lines that the revival added since `a874948ac` (crude `grep` counts of lines, not sentences).
- **Pointers into `explorations/`**: 70 in `changes.tex` (22 decision records, 24 reports, 18 reviews, 6 others, including the dangling probe output and `tools/spec-html/answers-2026-11-15.md`), by Q2.
- **The curator's decisions named by date**: 2 (`changes.tex:6016`, `:6566`). P-96 asks for them; they stay.
- **Rows split tonight.** A spec mention of a row that the night splits points to the wrong half until the pass. The pass removes it anyway, so it need not wait for the split.
- **The coupled edits**: `fortress-repo` `specification.md:22`, `:58` and `records.md:16` in the same landing, or the next rung writes new mentions by the old rule. Then the specification build and its checks (`specification.md`, "Building it").
- **The tooling**: tonight's `R-N` rewrite does not touch `Specification/` (`briefs/16-rewrite-reverts.md`, check g), so the pass finds the "row~N" form only.

## Decisions

- **The draft takes "no bug mentions" as the sentence, not only the pointer.** The curator's words name both: "never point to the gap ledger" and "no bug mentions in specs". So the draft forbids an implementation's departure in the specification, with or without its row. The alternative, cutting the pointers alone, keeps the text that goes false. The scope of the pass is his choice (Q1).
- **The specification may still point to a change's reasoning document and to the curator's decision by date.** P-96 asks for both: "the decision that it follows" and "a document in the repository holds the full reasoning". Probes and their outputs are forbidden, from the dangling pointer at `changes.tex:1315`. Which documents count is Q2.
- **Tests point to rows, and rows to tests.** The curator called the tests' mentions "probably fine, as reproducers", and `tests.md` found every one in a suite. The draft allows both ways, since the row's reproducer cell and the test's label are one link, which `landing-check` already guards for an `XXX` test.
- **Skills keep their row pointers, without restating.** The draft gives P-180's words only. Which passages go is the question of `skills.md` (its Q1 to Q3), not repeated here.
- **The rule's place: the record section of `coordinator`, with a table in `references/record.md`, and a short version in `fortress-repo`.** It is not in "The curator's role and decisions". It names what may point to the held list and the review queue, and that skill says: "A change that touches ... the held list, the review queue ... waits for the curator's yes to its exact words ... If you are unsure whether a change touches these, it waits." So the draft waits for his yes to its exact words.
- **The check reads added lines until the pass lands.** The alternative, the whole tree now, makes every landing fail on the 223 old mentions.
- **POSITIONS never points to a skill.** I extended his 2026-11-24 rule on FACTS to POSITIONS, because P-96's hand-off is the route of this practice. That extension is Q3.
- **The kinds by content are counted by a keyword reading, not by reading each sentence.** Their numbers are marked "about". Exact counts are given where a script can count exactly.

## Questions for the curator

1. **What does the cleanup remove: the row pointers only, or every sentence of the specification that states a departure of walk or the compiled path?**
   - Sources: his ruling of 2026-12-01 (05:0x), "never point to the gap ledger" and "no bug mentions in specs"; `fortress-repo` `specification.md:22` and `:58` (2026-10-08, `9a9c30d95`), which ask for each departure with its row; P-96 (2026-09-26 and 2026-09-29), whose list of an entry's parts names no departure; `batch-9-review.md:114` (a departure sentence made false by a fix).
   - Way (a): cut the 223 pointers, rewording 6 sentences. The departure sentences stay and still go false as rows close; `records.md:16` stays.
   - Way (b): cut each departure sentence (about 196 with a row, more without), keep only what a change means for programs, and keep the departures in the rows, found by `ledger.py find --cites`. The skill's three passages change with it.
   - Way (c): way (b), and generate a list of departures per section from the rows' spec cells, as a page outside the specification.
   - Way (a) keeps today's text nearest.
2. **Which documents under `explorations/` may Appendix I name?**
   - Sources: P-96, "a document in the repository holds the full reasoning"; Appendix I's introduction (`changes.tex:42-45`) names decision records; 70 such pointers, one dangling since `ab067d9b6`.
   - Way (a): all, as now.
   - Way (b): only the document that holds a change's full reasoning (its decision record, review or report), each committed; no probe, output or tool file.
   - Way (c): none; the decision record is found from the entry's label through the record.
   - Way (a) keeps today's text.
3. **Does his rule "Facts can never cite skill" hold for POSITIONS too?**
   - Sources: his words of 2026-11-24 13:41 (`HIS-WORDS.md` 5.3); P-96's last sentence, which handed an Appendix I entry's contents to the skill; P-19, which also names the skill.
   - Way (a): yes; P-96 states its parts itself and names the skill for nothing; P-19 loses its pointer.
   - Way (b): no; a position may name the skill part that carries it out, but never hands it a part of the decision.
   - Way (b) keeps P-96 and P-19 as they are.

## Other points to report

- **Defects.** None in the code. Pointers found broken: `changes.tex:1315` (a removed probe output), R-424's notes (a PLAN heading now only in `PLAN-history.md`), `ProjectFortress/compiler_tests/MutableTopLevelVar.fss:1` ("Rung 3" of PLAN), and the R-19 labels in the specification (`tests.md` finding 1).
- **Sentences of the specification made false.** None: this work changes no text.
- **For FACTS.** None. The counts are this report's measurement of 2026-12-02, for the cleanup pass.
- **Commands.** `python3 explorations/coordinator/tools/ledger.py find --cites Specification/FILE` lists the rows that cite a specification file (it needs no words). `grep -ohE "nolinkurl\{explorations[^}]*\}" -r Specification --include=*.tex` lists the pointers into `explorations/`. The closed rows among the mentions: each number of the third column of `evidence/spec-mentions.tsv` against `ledger.py show N --short`.
