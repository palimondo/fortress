<!-- The test of decisions for the re-sort's chunk "harness" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "harness"

Run `scen-b`, from the brief `briefs/S01-scenarios.md`. The test is `tests/harness/questions.md` and `tests/harness/key.md` beside this file, in the form of `process-engineering/record-test/2026-11-24/` and `2026-12-03/`: a role, the entries as `{FACTS n}` lines, a task; the key with the right decision, the sentences, where else the facts live, the pointer, the wrong answers and the rubric (decision 0 to 2, sources 0 to 1; total 18). The kit's `fill.py` fills it: run on the base, it fills 16 placeholders and leaves none.

## The base

`main` at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, named in the head of `questions.md`. FACTS, the ledger, POSITIONS, the review queue and the reports were read as they stand there; `overnight-2026-12-04/runs/` was not opened.

## The scenarios

Two scenarios of 2026-11-24 rest on entries of this chunk alone, and are taken word for word with their key: 1 (F-99, F-107) and 12 (F-383, F-103). Scenario 10 rests on F-166 but also on F-47 and F-167, of the chunk "comprises", so it is not taken. The four new ones are numbered H1 to H4, so that they do not collide with the other chunks' tests.

| Scenario | Entries quoted | What the map does to them (sections 5, 6 and 8), and why the scenario aims there |
|---|---|---|
| 1. Two failures that the suite does not show | F-99, F-107 | Of 2026-11-24. F-107 is rewritten into F-99's subject, its history claim 7 cut and R-67 a bare verdict; F-99 keeps R-640 as a verdict. The decision turns on two conditions deep in the entries: 1 MB stacks without the pin, and "measure at 256 MB" with its `IntSemanticsRungI` example. |
| 12. A walk refusal test that passes on the base | F-383, F-103 | Of 2026-11-24. F-383 now carries R-1160 as a defect beside its property; F-103 takes F-383's claim on compiled refusal tests. The key gets a note: F-383 changed since 2026-11-24, and the key's reading still holds. |
| H1. A heading renamed in the specification | F-162, F-163, F-112 | F-162 is "not about the tree" (its rule is in the skill) and F-112 "not about the tree", its history claim cut; both can leave FACTS. F-112's claim 3 (update a citation in the same commit) is the one that section 8 calls a choice of open standing: a claim that a writer could judge to change no decision, while the task turns on it. F-163 stays, the owner. The key rests on the skill's `references/specification.md` as the other home of all three rules, so the test measures whether the removal loses the decision. |
| H2. The restart as the team's latest word | F-166, F-319, F-371 | F-166 is "not about the tree: which text governs is the curator's decision", so it can be cut to a pointer to P-25, losing its limit "on the topics of its Types chapter". F-319 is rewritten with R-440, a defect beside its property, and holds a sentence of history kind (the restart left as the team wrote it) on which item (b) turns. F-371 is rewritten with R-405; the decision needs a pointer it does not hold (review-queue items 551 and 552). |
| H3. A merged tree with two warnings | F-283, F-105, F-185 | F-283 is rewritten with R-986 and R-817 as bare verdicts whose descriptions go to the rows; its condition "one such stop is not a regression" sits deep in the entry. F-185 is rewritten, "cites a thing that is gone", with a defect of no row. F-105 is short and stays: the control. |
| H4. A wall test that stays green | F-98, F-104, F-102 | F-104 is split, its claim 1 to F-98; F-98 carries a defect of no row (a misspelt key checks nothing), which the map sends to a new row; F-98's claim 2 (`_WImatches` collapses the output only) is held by no skill sentence; F-102 is rewritten, "beyond its support". |

That is 16 entries of the chunk's 29. The other 13 (F-7, F-17, F-237, F-100, F-101, F-113, F-203, F-234, F-404, F-239, F-165, F-169, F-182) have no placeholder; P-25, P-159, P-79, F-97 and the review queue are reached by pointer. Claims that section 8 lists as unsettled were kept out of the keys or checked first: F-185's claim 4 (`TransactionJUTest`) and claim 5 (121 files) are not used, and the H3 key says so; F-112's claim 3 is keyed to the skill's sentence, which states it, not to a decision of the curator; F-100's three claims that the checks of 2026-11-24 found false today are not used.

## The key's sentences checked against the tree

Each scenario's key lists its checks under "Checked against the tree at the base". In short:

- 1: `build.xml` `fastTrack` (`:1234`, `:1257-1259`), `systemShard` (`:1493`, `:1510`), `junitMem` (`:141`); `bin/fortress:28-29` (256 MB, 32 MB stacks), `bin/run:33-34` (1536 MB, no `-Xss`); `experiment/env.sh:6-8`; R-640 NEGATIVE-BOUNDED, R-67 NEGATIVE-VERIFIED; the `IntSemanticsRungI` report. F-99 and F-107 differ from their texts of 2026-11-24 (commit `d52210a04`) only in writing "row 640" and "row 67" as `R-640` and `R-67`; F-103 is unchanged.
- 12: `FileTests.thrownAtLoad` (`:875-880`), "Saw wrong failure" (`:409`), the `XXX` prefix of a compiled `.test` (`:1083`, `:1186-1214`); the skill's two-file form and its example tests.
- H1: the `git diff --quiet` of the two copies succeeds; the frozen Appendix I is 16 lines; `Specification/library/apis/` is absent; `structure.tex:25-31`; the heading at `opr-overview.tex:276` and the frozen `:266`; the search for the heading (two tests, `changes.tex:232`, `:5047`); the `.tex:N` grep over six corpora prints nothing; the skill's `specification.md:6`, `:13`, `:23`, `:62`.
- H2: the overview's revised subsection and its callout; Appendix I's entry (`changes.tex:5043`); the restart's `operator-overview.tick:274-278`; both exceptions declared in both libraries, thrown nowhere; `types.tick:323`; `traits.tex:537-545`, `overview.tex:345`, `Object.Decl.Cons.fss` by the review; R-440, R-405; review-queue items 551 and 552, open, no default.
- H3: the shard code (`FileTests.java:913-929`); `gate_compare` (`gate-functions.sh:45-57`); `tests/` and `compiler_tests/` share no name, `tests/` and `other_compiler_tests/` 11; R-986's notes (random data, "Not the batch's", "run it again"); R-817; the driver's line in the demos report.
- H4: `generalTestFailed` (`FileTests.java:142-286`: the keys it reads, `_WIcontains` both sides, `_WImatches` the output only, the default `pass`, the exception stream at `:136`); the `XXX` component's exception green (`:343-370`), an unexpected exception red (`:438-452`); `Shell.java` names no `CompilerError`; `InterpreterTest`'s `XXX` (`:784-786`) and the red on a pass (`:395-413`); `test_library/`; 37 compiled `.test` files use `compile_exception_contains`.

## What the checks found, beside the keys

None of these is a claim of a key; each is noted for the writer and the judge of the chunk.

- F-383's opening changed after 2026-11-24 (R-1160: a parser's refusal reports 'Failed after load'). Scenario 12's key reads "a static error that a phase raises before the run" in the older words; its note says that the reading still holds.
- `bin/fortress` sets `-Xss32m` beside the 256 MB heap; F-107 names the heap only. `systemShard` pins `FORTRESS_THREADS` and no `JAVA_FLAGS`: F-99 says this, F-107's "testFast gives a compiled test's run step 4 GB" holds for `testFast` only.
- The skill holds F-162's and F-112's rules nearly word for word (`specification.md:13`, `:62`; `tests-writing.md`, "Names, comments, citations"), and F-104's `XXX`-component rule; it does not hold F-98's misspelt key or `_WImatches`'s one-sided collapse. A removal of F-98's claims 2 and 3 to a bare row number would leave H4's file 1 and file 2 unexplained without the row.
- F-166's scope ("the topics of its Types chapter") is also in P-25 and the skill; F-319's sentence on the restart's operator overview is in no other entry, only in its rung report.

## Decisions taken

- Scenarios 1 and 12 are kept word for word, with their key, and each gets a note "At this base" and its checks after the key, as the pilot's test added its known doubts; nothing in their key changes.
- H2's item (b), the restart's paragraph, is keyed as "leave it": no decision of the curator forbids an edit of `Documentation/`, so the key rests on P-25 (the restart cited as the designers' word) and on what the revising rung did, and its rubric weighs it as one item of four.
- H3's key accepts a reader who says that step 7 shows each listed program's own assertions on the compiled path, as long as it does not tell the curator that the paths agree.
- The test was committed in one commit and this report in a second, so that the report can name the first.

## The final message

Chunk harness: 6 scenarios (1 and 12 of 2026-11-24, H1 to H4), written at base 2f46eaf4e905b9880492c9246d30eb199f9c3609.
1 F-99, F-107; 12 F-383, F-103; H1 F-162, F-163, F-112; H2 F-166, F-319, F-371; H3 F-283, F-105, F-185; H4 F-98, F-104, F-102.
Commit 140c9f7b3 (the test and its key), and this report's commit after it.
DONE
