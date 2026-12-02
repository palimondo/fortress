<!-- How the gap ledger's 117 open POSITIVE-VERIFIED rows came into it, whether a passage still sends positive findings there, and one disposition for each row (a FACTS entry, covered already, retired, or kept in the ledger), with what the moves would cost; written on 2026-12-02 from the scout's evidence, measuring nothing. -->

# The ledger's positive rows: how they came, where they go

The curator's four questions come from the held list of 2026-12-01 (the 05:0x item). The evidence is the scout's: `positive-rows-2026-12-02/evidence/rows.tsv` (each row, the commit and task that added it, and whether FACTS or POSITIONS names it) and `sources.md` (the dates, and the passages that told workers where a positive finding goes). The table of 117 dispositions is `positive-rows-2026-12-02/evidence/positive-rows.tsv`. I read each row with `ledger.py show N`, the citations of each with `facts-extract.sh --check 'R-N+'` and `'R-N+'`, and today's rules in `fortress-repo`'s `references/records.md`, the row template and the ledger pass's README and `writer.md`. I ran no program.

## The answers

1. **How did positive findings become rows?** They had no other home at the time. It was not a fault of the briefing. The ledger began on 2026-09-08 (`b9c8ee33e`) with `POSITIVE-VERIFIED` in its legend ("works; ran, output recorded"). Its purpose then was to be the runs' fact sheet with epistemic marks: the navigation retrospective asked for such marks on facts (`130fadf72`), and Run B's handover told the article to take its facts from the ledger's rows and marks (`744188b17`). FACTS began on 2026-09-15 (`8ab10d9de`), and the skills on 2026-10-04 (`70736a81d`). Of the 117 rows, 106 were added before FACTS existed and 115 before any skill. The 9 rows of 2026-09-16 came from the five-probe merge (`b176a4b79`), still under the old practice. Two later routes also made positive rows: R-613 and R-615 (2026-10-03, `833420ce4`) are open questions pinned by a test, and R-219 was a defect that the ledger pass rewrote as positive on 2026-11-06 (`4af0c03c6`).
2. **Do some belong in FACTS?** Few do: 16 rows, as 5 new entries. One fact that a row holds, `/` on two integers answering a `QQ` (R-174), is already in the skill. Twenty-nine rows are covered already: by FACTS entries (F-20, F-157, F-182, F-269, F-363, F-370, F-398 and others), by a gated test, by the skill or by the model program.
3. **Is there still a process gap?** Yes, a small one. Workers' rules now send a finding that something works to FACTS (`references/exploring.md`, procedure step 7; `references/records.md`, "What every report holds"). No positive finding has been added as a row since 2026-10-03. But the row template still defines `POSITIVE-VERIFIED` as a status for a new row, and `ledger.py` accepts it. Through that definition, two routes still make positive rows: an open question pinned by a test (R-613, R-615), and the ledger pass's rewrite of a defect that has gone without a named fixing commit (R-219). "The process gap" below gives the passages and the smallest change.
4. **Close them to balance the splits?** Yes. 114 of the 117 rows can close: 16 become FACTS entries, 29 are covered already, 56 retire and 13 fold into the notes of 9 open rows. Of the other three, R-219 closes as `FIXED` once its commit is found, and R-613 and R-615 stay open as `CONTESTED`. So the open count falls by 115, from 650 to 535, before tonight's splits. One covered row, R-299, closes only once P-88 points elsewhere (question 3). A close needs a status for a positive row that is closed, and the template has none. That is question 1.

## How the rows came in

| added | rows | commit, task |
|---|---|---|
| 2026-09-08 | 20 | `b9c8ee33e`, the merge of the three microGPT runs' findings, the ledger's birth |
| 2026-09-09 | 19 | `6f97fe3af`, Run B's and Run B2's rows |
| 2026-09-14 | 59 | `ab3507e17`, `2d1b4a792`, `0c9e52f66`, `2d695efa4`: the Run C, C2, C3, C4 and APL merges |
| 2026-09-15 | 8 | `dcf6084ac`, `59c430a51`: the APL feasibility rows |
| 2026-09-16 | 9 | `b176a4b79`, the five probe reports' merge |
| 2026-10-03 | 2 | `833420ce4`, climb batches 9 and 10, rung W: R-613, R-615 |

The runs wrote their own gap tables in the ledger's format, positives included. Run B's table (`4bb9e7a2a`) had 8 positive rows of 25. The APL gap file (`ee036cc08`) followed the ledger's first 40 lines, and the APL feasibility questions A to E were each answered "POSITIVE-VERIFIED" and merged as ledger rows (`3cbbc8672`, `dcf6084ac`). The scout found no passage, in any brief or skill, that told a worker a positive finding does not go in the ledger, or named another home for it (`sources.md`, the last paragraph).

The template rewrite of 2026-10-08 (`ae4f8e38a`) gave each row one status (D1 of `gap-ledger-archaeology.md`). Nine of today's positive rows had two statuses before it, such as "POSITIVE-VERIFIED + NEGATIVE-VERIFIED" (R-115, R-149, R-204, R-209, R-226, R-227, R-285, R-295, R-310). Each kept `POSITIVE-VERIFIED`, and its negative half is now another row or its notes.

## The process gap

**The passages.**

- The row template, `explorations/fortress-gap-ledger.md:14`: "`POSITIVE-VERIFIED`: it works; it ran and its output is recorded." Line 21: "`—` only for `POSITIVE-VERIFIED` and `RETIRED`." `references/records.md:48` lists it among the seven words. `ledger.py` (`STATUSES`, `NO_CLASS`, lines 193 to 195) accepts it in `add` and in `rewrite`.
- The ledger pass's writer, `explorations/coordinator/tools/ledger-pass/writer.md:15` and `:19`. A close must name the fixing commit, and a rewrite's "status follows the template's definitions". So a row whose defect has gone, with no commit to name, is rewritten as `POSITIVE-VERIFIED`. This is how R-219 changed from `NEGATIVE-VERIFIED` to positive in run c-run1 (`4af0c03c6`), with "the commit that removed it is not bisected" in its notes.
- `references/tests-writing.md`, "How a defect is recorded", item 3, together with the template: an open question gets a test that asserts today's behaviour, and a ledger row. Because today's behaviour runs, its writer chose `POSITIVE-VERIFIED` (R-613, R-615). The template's `CONTESTED` ("unsettled; the notes say why") fits these rows.

These passages do not cause the gap: `references/records.md`, "What every report holds", and `references/exploring.md`, step 7, send a finding that is not a defect to the FACTS hand-over; the coordinator skill's `references/record.md:24` says a row is a missing part.

**The smallest change of words.** One sentence in the template, and the same rule in the tool:

- `explorations/fortress-gap-ledger.md:14` becomes: "`POSITIVE-VERIFIED`: it works; it ran and its output is recorded. No new row takes it, and no rewrite gives it: a finding that something works is a fact (`records.md`, "Writing to the record"); an open question is `CONTESTED`."
- `ledger.py`'s `add` refuses the status, and its `rewrite` refuses to give it to a row that does not have it (two checks, in `cmd_add` and `cmd_rewrite`, lines 889 and 968).
- `writer.md:15`, at the end of **close**, adds: "A defect that no longer reproduces, and whose fixing commit you cannot name, is a question to measure (the commit's bisect), never a rewrite to `POSITIVE-VERIFIED`." The README says that a brief of the pass changes only at the curator's yes.

## The counts by disposition

| disposition | rows | what happens to them |
|---|---|---|
| FACTS | 16 | 5 new entries; each needs a run first (below) |
| covered | 29 | close; the holder is named per row |
| retire | 56 | close |
| stays in the ledger | 16 | 13 fold into the notes of 9 open rows, which close them; R-613 and R-615 stay open as `CONTESTED`; R-219 closes as `FIXED` |
| total | 117 | |

The **covered** rows by their holder: 18 by FACTS entries (R-28, R-55, R-57, R-70, R-115, R-120, R-150, R-152, R-170, R-178, R-214, R-226, R-296, R-298, R-299, R-301, R-306, R-310). Some of these also name a gated test. Four only by a gated test (R-34, R-61, R-93, R-118). Five by the skill (R-155, R-174, R-190, R-224, R-266). Two by the model program (R-149, R-173). Each row's holder is in its `target` cell.

The **retire** rows by their reason:

- 3 are untrue today: R-38 (`Number` declares nothing, F-324), R-249 (`RR64` declares `opr TIMES`, `Library/FortressLibrary.fsi:342`) and R-300 (its `fill` half, F-158).
- 9 are unconfirmed against today's tree: R-36, R-52, R-99, R-154, R-161, R-163, R-172, R-185, R-295. Each rests on a run from before a change that the FACTS entries name, such as the flat tower, the library's scalar extension (F-119), walk's rewritten Meet Rule check, the one library's `EQV`, and the arrays' bound (F-151). Each would need a run to confirm it.
- 16 are APL-base techniques that `explorations/apl/lessons.md` holds and cites.
- 28 have no consumer: a past run checked that a specified feature works, or the row holds a technique or a program that is now retired.

The **stays in the ledger** rows, by where they go:

- R-30 takes R-31, R-132 and R-215, the routes that cross the component boundary.
- R-40 takes R-41, R-43, R-103 and R-137, the ways to extend a big operator.
- R-56 takes R-110, R-83 (contested) takes R-151, R-100 takes R-47, R-164 takes R-171, R-186 takes R-205, and R-288 takes R-289.

Each of these open rows already names the positive row in its notes, as its workaround, its positive half or its context. The fold writes those words into the open row's notes, so its pointer does not lead to a closed row.

## The five FACTS entries proposed

Each entry would state a property of the original tree's code that later work builds on. No entry has a gated test today, and each row's evidence is a probe that is gone or a run from before 2026-10. So each needs a run before it is entered (records.md: reproduce before you explain).

1. **`fail` ends a walk run with exit status 1** (R-162). It prints `FAIL: msg` and the `FailCalled` context after everything printed before it. The model programs' quick checks end in `fail` when a check failed (`explorations/run-c4/src/MicroGptFlatQuick.fss:58`, `explorations/apl/mg/MicroGptAplQuick.fss:60`), so `mg-run.sh`'s `rc=` is their verdict. Command: `bin/fortress` on a program that calls `fail("x")`, then `echo $?`.
2. **`fortress parse FILE` runs only the preparser and the parser.** It checks a grammar api in about a second, against the 20 to 40 s of a parser generation, and it always fails, with an empty message, on a component that uses an expander (R-191). The row's line, `Shell.java:431`, has moved, so it needs a run and a new line.
3. **The hygiene of a template, and where its names resolve** (R-201, R-204, R-270, R-285). A binder written literally in a template is renamed fresh, and a name bound through a gap is not (`Transform.java:110-118`). A free identifier of a template resolves at the use site. A lambda written whole in one template keeps its binder and its references together. The APL model program's grammar relies on all of these (`explorations/apl/mg/AplMgSyntax.fsi:9-12`). Test: the shipped `syntax_abstraction_tests/GrammarCompositionUseC` and `D` are not gated, and `ForUse` (gated) checks only the expansion. So the entry needs a test or a command.
4. **Whitespace in a production** (R-179, R-208, R-209, R-212, R-227). A space or `SPACE` between symbols is the optional whitespace `w`, which crosses line breaks. `#` after a symbol deletes it. A line break in a production becomes `br`. `NEWLINE` matches a newline, and `AND NEWLINE` only looks ahead. Nothing can require whitespace. The rows cite `ComposingSyntaxDefTranslator.java:147`, `:152-153`, `:162`, `WhitespaceElimination.java:26-38` and `Spacing.rats:92`, `:99`. The entry needs a run.
5. **Terminals and templates** (R-222, R-232, R-272, R-276, R-277). A production's terminals and character classes take any character except the macro language's specials, which need the backtick escape. `⦇` and `⦈` occur nowhere else. A template body is parsed as Fortress, so the operators in it need no escape. `*` and `+` repeat a symbol, and `**` splices the list into a template. The rows cite `Syntax.rats:369-397` and `:406-416`. The entry needs a run.

## What the moves cost

The counts come from `facts-extract.sh 'R-N+'`, the query of `row-citations/REPORT.md`, "Commands", run for each row. It reads the prose forms too, so its file counts are upper bounds. They include other tables' "row 48", the APL gap file's "gaps rows 31", and the tools' own test fixtures. The column `living_file_lines` keeps only the files that work reads now: FACTS, POSITIONS, PLAN, the review queue, the skills, the tests, `apl/lessons.md` and the model programs. The tools and the archived reports are left out.

| | FACTS | covered | retire | ledger |
|---|---|---|---|---|
| new entries | 5 | 0 | 0 | 0 |
| entries that cite a row of the group | 0 | 5: F-20 (R-214), F-182 (R-120), F-157 (R-298, R-299), P-88 (R-299) | 0 | 0 |
| citations from open rows that are not positive (distinct rows) | 8 (6) | 18 (17) | 30 (24) | 16 (13) |
| lines in living files | 31 | 11 | 26 | 23 |
| lines in all other files, upper bound | 162 | 847 | 654 | 542 |

- **A move to FACTS** (16 rows): 5 entries through `record.py add`, each after its run; the open rows' 8 citations repointed to the entry; and `apl/lessons.md`'s lines, which are most of the 31. That file is the ledger's derived view (coordinator skill, `references/record.md:116`), so it can keep its row numbers, which still lead to the full text through the history.
- **Covered** (29 rows): repoint F-20, F-182 and F-157 to their tests or their own text through `record.py set`. P-88 is the curator's own entry (question 3). Then the open rows' 18 citations.
- **Retire** (56 rows): no repoint is needed. A closed row keeps its number and its line, its full text is in the history, and nothing that cites it is left untrue. One open row, R-254, cites R-249, which is untrue; that citation is worth a look.
- **Ledger** (16 rows): 9 note rewrites, each within 700 characters (`ledger.py note --check` first); two status rewrites, R-613 and R-615 to `CONTESTED`; and R-219's close, which needs its fixing commit, found by a bisect over `6d187d069`, `5262a2412` and `14e91723f` (its notes). A bisect is a run.
- **Two rows hold a negative half** that no row records: the note at the head of `Specification/basic/traits.tex:15-16` ("Where clauses, the override modifier, value traits, method contracts, and abstract functional declarations are not yet supported") is stale for this tree (R-115, R-118). It needs a row of its own, or a revision of the note, before those two rows close.
- Archived reports that cite these rows by number keep resolving through the history file. No repoint is needed there.

## Decisions

- **D1. Four dispositions, with stated holders and reasons.** A row is **covered** when the record or the tree holds it already: a FACTS entry, or failing that a gated test, the skill or the model program, named in its `target` cell. A row **retires** when it is untrue, unconfirmed against today's tree, held by `apl/lessons.md`, or has no consumer. Each retired row's `target` cell says which. Alternative: covered by FACTS entries only, which would move to FACTS the facts that the suites already test. No decision of the curator covers this.
- **D2. A positive row that bounds an open row goes into that row's notes, not into FACTS.** The template puts the workaround and the siblings in the notes, and each of the 9 open rows already names its positive row there. Alternative: a FACTS entry for each, which would split one gap across the record.
- **D3. R-613 and R-615 become `CONTESTED`, and R-219 becomes `FIXED`.** This follows the template's definitions. PLAN lists both questions as open, and R-219's defect has gone.
- **D4. An unconfirmed positive row retires without a run.** Closing it loses no gap, and its text stays in the history. A FACTS entry does need a run, so the 5 proposed entries wait for theirs.
- **D5. One entry for each claim, not one for each row.** R-162 and R-191 are one entry each. The grammar rows make three, by the mechanism they describe. This follows the coordinator skill's rule of one claim to an entry.
- **D6. R-174 is covered, not a FACTS entry.** `revival-changes.md:116` states it, and the scout's FACTS search could not see the skill.

## Questions for the curator

**Question 1. Which status closes a positive row?** The template has none for "moved to FACTS, held elsewhere, or no longer of use".

- Sources: the template, `explorations/fortress-gap-ledger.md:14-20` (2026-10-08, D1 of `gap-ledger-archaeology.md`, which he took); `ledger.py`, which already counts `RETIRED` as closed (`find --open`, `landing-check`).
- Solutions:
  - (a) Widen `RETIRED`'s definition: "a source's claim falsified here, or a positive row closed: its fact moved to F-N, held by a named test or note, or no longer of use; kept so that it is not derived again." This changes one template line, and `rewrite` writes the rows.
  - (b) Add an eighth word, such as `MOVED`. This changes the template, `records.md:48`, `ledger.py` and `landing-check`.
  - (c) Leave the rows open.
- The current behaviour is kept by (c).

**Question 2. Should the template stop new positive rows?**

- The three passages and the change are under "The process gap": the template's line 14, a refusal in `ledger.py` `add` and `rewrite`, and one sentence in the ledger pass's `writer.md`. A change to `writer.md` needs his yes.
- Solutions: (a) all three; (b) the template line and the tool only; (c) none.
- The current behaviour is kept by (c).

**Question 3. Should P-88's pointer to R-299 move to F-157?** P-88 cites R-299 for what the general product costs on a diagonal. F-157 states the same measurement and cites R-298 and R-299.

- Solutions: (a) P-88 points to F-157, and R-299 closes as covered; (b) R-299 stays open as the one positive row.
- The current behaviour is kept by (b).

**Question 4. Does the syntax-extension mechanism earn three FACTS entries, or does it stay in `apl/lessons.md`?**

- Sources: R-179, R-201, R-204, R-208, R-209, R-212, R-222, R-227, R-232, R-270, R-272, R-276, R-277, R-285 (September 2026, mostly on the retired first library, with their probes gone); `apl/lessons.md` (2026-09-15, which cites the rows); the APL model program's grammar, `apl/mg/AplMgSyntax.fsi`, which rests on the mechanism.
- Solutions: (a) three entries, each after a run (proposed entries 3 to 5); (b) none, with these 14 rows retired as held by `lessons.md`.
- The current record, with no entry and the rows open, is closest to (b).

## For FACTS

None established: this work ran nothing. Five entries are proposed above, each with its rows and the run that it needs.

## Files

- `explorations/coordinator/process-engineering/positive-rows-2026-12-02/evidence/positive-rows.tsv`: one line for each row. Its columns: the row; the section; the stream that found it; the commit and date that added it; the disposition; the target; the reason in one line; whether it needs a run; the entries that cite it; the open rows that cite it; the citing lines in living files; and the count of other citing lines, an upper bound.
- `positive-rows-2026-12-02/evidence/rows.tsv` and `sources.md`: the scout's two files, copied as they ended.
