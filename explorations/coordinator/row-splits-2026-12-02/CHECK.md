<!-- The Opus check, once, of the first seven gap-ledger row splits of 2026-12-02 (R-30, R-343, R-675, R-854, R-1036, R-202, R-529): per row, whether the split or its rejection holds, the live citations of the four applied rows, the repairs made on main, the find's result on the sample, and the changes proposed to the split and repoint briefs. -->

# The first seven splits, checked once

Base of the check: `main` at `e2feea586` (S19's head; before the splits, `d62c4a360`). The applier's list is `evidence/applied-first7.md` beside this file. Brief: `overnight-2026-12-02/evidence/briefs/20-split-check-first7.md`.

**Verdict: HOLD 6 of 7.** R-30's split fails and is repaired. The other three splits and the three rejections hold. The repoint reader followed the coordinator's rulings, but the whole-row ruling left three live lines without the number of a part that moved. Those lines are repaired, and decision 1 below says why they do not count as failed splits.

## Per row

### R-30: fails, repaired

- The old line (history, "### Row 30", the line written by `rewrite-row-citations.py`) holds one defect: a top-level `opr` is component-scoped, so the library's `SUM` cannot see it. Its second sentence, "Walk also runs `SumReduction` at `W`, outside its bound `AdditiveGroup[\W\]`: a reading, not a row", was the ledger pass's deliberate choice. Its queue entry in `explorations/coordinator/ledger-pass/evidence/c-run3/c-run3-probe/queue.md` (the item "R-30, a lead, not measured") gives the default as "that sentence, no row", and says the other way is to probe first.
- The writer made the sentence a new `CONTESTED` row, R-1175. That adds a claim that the ledger pass had declined to make. The claim is also false either way:
  - `W extends Number`, and `Number` extends only `AnyAdditiveGroup` and `AnyMultiplicativeRing` (`Library/FortressLibrary.fsi:291`). So `W` is outside `SUM`'s F-bound `T extends AdditiveGroup[\T\]` (`:2138`).
  - By F-228 and F-143, walk then runs the reduction with its parameter open, not at `W`. Every value passes the open parameter. That is P-48's instance as built, not a missing check.
- The find did not mark R-30 (the find's sample line, below). The 00:4x adjudicator judged it one defect.
- The kept line of R-30 is correct: it holds the defect, and it lost only the moved sentence, which the history keeps.
- Live citations: all 9 are correct as `keep 30`. They are `BOOT.md:9`, three test strings in `explorations/coordinator/tools/test_ledger.py:607-611` (not citations of the row), and five ledger rows, R-132, R-31, R-32, R-215 and R-270, each about the component-scoped `opr` or the whole row.
- **Repair.** `ledger.py rewrite 1175`: R-1175 is now `RETIRED`, class `—`. Its claim is quoted as a source's claim, and its notes give the evidence above. The number is kept, since a number is never reused. R-30 is unchanged.
- **Fault:** the split writer's brief (`14-split-texts.md`). Change 1 below.

### R-343: rejection holds

- The row's subject at its opening was "343, the unreported name collision" (`explorations/compile-ladder/rung-export-var/record.md:17-22`; `SKEPTIC.md:342`).
- The specification makes two declarations of one name with overlapping reaches a static error (`Specification-1.0-frozen/basic/declarations.tex:426-431`). So walk's `undefined variable [shared]` is how walk meets an ill-formed program.
- The adjudicator's second defect would be a repair of `BuildApiEnvironment.forVarDecl` that binds the name. That repair would make walk run a program that the specification refuses, so it is not a fix that can be closed on its own.
- The compiled prelude has no `shared` today, so only walk shows the program. The fix is the missing static error: one behaviour, as the writer's brief defines one defect.

### R-675: rejection holds

The writer and the adjudicator agree: one missing kind check of a computed size in the class loader (`Naming.foldSize`). The `2^k` case at k = 5000 is a size beyond every kind, which that one check refuses as walk does (`interpreter/evaluator/EvalType.java:252-260`).

### R-854: rejection holds

- The row's source is one finding: `explorations/reviews/popl2019-rules-map.md` item 5 of its findings, around `:410`, with §4 at `:105`.
- Restriction (1) of [Binding-Step] is not checked by the checker. The code generator's orientation is context for "No consequence is established".
- The code: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1544-1575` reads `Y extends X`, with `X` earlier, as `Y` giving a lower bound on `X`. That is a consistent reading of `Y <: X`. The paper solves in the opposite direction, but no consequence is shown, and no test could fail on it.
- Which direction the dispatcher takes is a design choice. The finding gives it to phase 5's dispatcher design (R-538), not to a repair that can be tested and closed apart. So the adjudicator's second defect is not a defect yet, and the row stays one `CONTESTED` finding.

### R-1036: split holds; two live lines repaired

- The two binding sites, the declared return type and an object's field, are separate repairs: each is one more call site of `Fcn.received`. The adjudicator agrees.
- The number stays with the reproducer's form, the return form (`XXXGenericFunctionArrowReturnWalk.fss`). R-1176 takes the field form with its probe `explorations/compile-ladder/plan-31/probes/planner/PArrowField.fss`, which is present.
- Nothing is lost or doubled. R-387 stays with the return form, and the compiled refusal `PArrowRetC.fss` stays with R-1036.
- Live citations, 3:
  - `.claude/skills/fortress-repo/references/interpreter.md:18` names the field form explicitly beside R-1019 and R-1036. It now reads "(ledger R-1019, R-1176, R-1036)".
  - `.claude/skills/fortress-repo/references/sources.md:1367` does the same and now reads "(R-1176, R-1036)".
  - `review-queue.md:968` ("R-1036 is repaired as the work goes, and holds it") cites the whole row as a subject. It stays as it is under the ruling.

### R-202: split holds

- The adjudicator found three defects; the writer found two. The writer is right:
  - As the whole template and parenthesised, the gap is the first token of an expression. There the template parser's `AssignLeft` reads the gap's null text. q03's header says so (`explorations/apl/v1-probes/q03_g.fsi`, in the parent of 1ee3b0bc5), and `explorations/apl/gaps.md:51` and `:62` say that the parenthesised `MacroError` wraps that `AssignLeft` failure. R-182, the parenthesised case and R-202's duplicate, records both messages as one row.
  - Juxtaposed, the gap is not the first token, so it parses and fails in `Transform.forVarRef` (`gaps.md:62`, "a third distinct failure"). That is R-1177.
- The number stays with the claim's first case. The probes and messages are divided without loss, and the Fig. 5 sentence goes to both rows.
- Live citations, 2: R-182's duplicate pointer (the parenthesised case, kept) and the APL ledger row's "R-202's closed name set" (a consequence of both rows, cited as the whole row). Both are correct as `keep`.

### R-529: split holds; one live line repaired

- The three prelude omissions are separate declarations: arithmetic and order at `RR32`, `MINMAX` at the float types, and prefix `-` on `FloatLiteral`. The adjudicator agrees.
- The evidence the writer added is in the tree. R-1178's quote is from `explorations/compile-ladder/rung-rr32-sibling/probes/skeptic/SkMinMaxC.comp.txt` (in the parent of `ab067d9b6`). R-1179's message and source are from `explorations/compile-ladder/rung-natives-asfloat/REPORT.md`, decision 4, at `:121` and `:128`, which belongs to climb batch 25 (`climb-batch-25/RECORD.md`). `MINMAX` appears nowhere under `Specification/`.
- Live citations, 7. FACTS `:237` (the kept part), `PLAN.md:326` and `:749` (narrative), `review-queue.md:391` (a list of homes), `tools/plan-consolidate/brief-A.md:28` (a past brief) and R-528's siblings are correct as `keep`.
- `PLAN.md:93`, phase 4's list of "the compiler prelude's own defects [that] retire with it, each gated (P-38)", had to list every such defect, and lost two. It now reads "its `RR32`, R-528, R-529, R-1178 and R-1179".

## Checks run after the repairs

```
$ python3 explorations/coordinator/tools/ledger.py check
ledger.py check: fortress-gap-ledger.md, 1178 rows, 0 fail the template
$ python3 explorations/coordinator/tools/record.py check
record.py check: FACTS.md 348 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2
$ python3 explorations/coordinator/tools/ledger.py landing-check d62c4a360
ledger.py landing-check: d62c4a360..HEAD: no finding
```

A search of the live texts for the four numbers in other forms ("row N", "rows N", ranges) found none that the split command's list lacked.

## The find on the sample

```
$ python3 explorations/coordinator/overnight-2026-12-02/evidence/make-args.py find
find: 26 files, 0 unfinished, 650 rows judged: one 472, several 157, unsure 21
sample: 6 of the 7 marked several (343 675 854 1036 202 529), 0 unsure (); of the other 43, 6 marked several (510 252 1059 729 71 285), 0 unsure ()
```

- The find left R-30 whole, which this check confirms.
- It marked R-343, R-675 and R-854, which the writers rejected correctly. So the writer's own judgement in step 2 is the filter that the high recall needs.

## Decisions

1. **Whole-row `keep` lines count as following the ruling, not as failed splits.**
   - The repoint reader judged each of the three repaired lines "every half" (its output for `r-first7`). The coordinator's ruling in `briefs/18-repoint.md` maps that to `keep N`, and the command takes one target per line. So the reader did what its brief and ruling said, and the split texts hold.
   - I counted R-1036 and R-529 as holding, and repaired the lines.
   - The other reading: count a split as failed whenever a live line lacks a new number. That gives HOLD 4 of 7, and the rest would wait for the curator.
   - I took the first reading because the cause is one rule. Change 2 closes it, and the line-by-line judgements (0 of the 19 live lines meant only a moved part) were right.
2. **R-1175 retired, not deleted or made a duplicate.** The number cannot be reused. `DUPLICATE` would point to R-30 for a subject that is not R-30's defect. `RETIRED` is the template's status for a claim that was falsified and is kept so that it is not derived again.
3. **The disagreements with the 00:4x adjudicator** are decided on the rows' sources and the code, as given above:
   - R-30: one defect, with the adjudicator.
   - R-343 and R-854: one each, against the adjudicator.
   - R-202: two, against the adjudicator's three.

## Proposed changes to the briefs

1. **`briefs/14-split-texts.md`, step 2.** Answers R-30, where a recorded reading became a new row. Append to the step: "A reading, lead or question that the row's notes keep as no row of its own (as 'a reading, not a row', or 'by reading, not run' beside a measured defect) is not a second defect: it stays in the notes of the part that it serves. Before you make a part of a behaviour, search FACTS for it: a behaviour that FACTS states as built is no defect."
2. **`briefs/18-repoint.md`, "The coordinator's rulings", the third ruling.** Answers the R-1036 and R-529 lines that named a moved part, or listed every open defect of a kind, and kept only N. Replace it with: "**A citation of the whole row**, where it names the row's whole subject and not one half, is `keep N`; the split's history names the new rows. But where a live text's sentence names a moved part's own case beside the kept one, or is a list that must name every open defect of its kind (a phase's list in PLAN, a list of rows to close or gate), write `keep N` and list the line in your final message as `add NEW<k>: FILE:LINE`; the applier adds the new number beside R-N on that line after the split."
   - Its companion, for the applier's brief (`briefs/19-split-apply.md`) or the coordinator: after `split-row.py run`, add each `add` line's new number beside R-N, and commit those lines as one commit per row.
