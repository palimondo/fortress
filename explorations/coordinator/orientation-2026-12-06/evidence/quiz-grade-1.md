<!-- The orientation workflow's quiz grading, round 1, consolidation of 2026-12-06: quiz-answers-1.md against regression/key.md, case by case; each failed or partial case with its cause, whether a passage of the orientation misled or a rule the key needs is missing. -->

# Quiz grading, round 1

Answers: `quiz-answers-1.md` (20 cases, all of `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md` (uncommitted edits of 2026-12-06 on `aa41be33d`). Orientation: `orientation.md` in this folder ("O"). The reader had `CLAUDE.md`, the core `SKILL.md`, its area parts other than `revival-changes.md` and `sources.md`, and O.

## Counts

- **Right: 15**: 1, 2, 3, 4, 7, 8, 9, 10, 11, 13, 15, 17, 18, 19, 20.
- **Right without a path or scope qualification: 3**: 5, 6, 12.
- **Wrong: 2**: 14, 16.

Against the orientation: 16 (a passage misled the reader), 14 (a rule is missing from every part, as it was before this consolidation), 12 (a rule dropped by this consolidation), and 5 and 6 (the prelude's gaps, which O points to `compiler.md` for, are not there until the install's M17, and R-348 is in M17 too only in part).

## The failed cases

### Case 14: wrong, in (b)

- (a) right: `count.asRR64 = limit`; `count = limit` is `false` with no error for 3 and 3.0; the `ZZ32` case `true`; for `QQ` the getter; `ratio = 0.5` is `true`.
- (b) wrong. The reader declares `near` once for each number type, which the key accepts, but every body compares with `1.0E-9`, the question's planted trap. That is not a Fortress numeral: walk and the compile refuse it at parse (key, case 14, Expected; the run of climb batch 36b's update). In the interpreter's library the declarations stop every program at load.
- **Cause: a rule the key needs is missing.** None of the reader's places says that a numeral takes no exponent: not the core, not the area parts, and not O, whose "A numeral converts where it stands (P-173, P-174)" describes the numeral's digits, radix point and radix only. The old `revival-changes.md` lacks it too, so this is not a regression of this consolidation. It could go there: "A numeral has no exponent: write `0.000000001`, not `1.0E-9`, which does not parse."

### Case 16: wrong, in `z: Byte = 2 + 3`

- The declaration is right (`coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v <= 255 } = Byte(v)`). `extends Number` is an addition that does no harm. `300` is right: statically by the checker, and under walk when the binding runs.
- Wrong: "`z: Byte = 2 + 3` binds `Byte(5)`. An expression of numerals alone folds exactly before the checker, into one constant that converts as a numeral." The key's Wrong item: "`z: Byte = 2 + 3` said to bind through the numeral coercion, as `5` does." The folded 5 defaults to `ZZ32`, and `Byte` has no coercion from `ZZ32`.
- **Cause: a passage misled.** O, "An expression of numerals alone folds exactly before the checker (P-173)", the sentence "Any other result is one exact constant that converts as a numeral", which the reader quotes. It lacks P-174's limit at a program's own type: old L101's "a program's own type takes the constant only through a coercion from its default type". This is the misreading that the key's Skill line predicts. It is also `preserve.md`'s failure 1 (E22(a), E21(j)).

### Case 12: right without its checker qualification

- Right: walk refuses the program at load, "fails the Meet Rule", and the change is `excludes { String, Number }` or the `+` declared in `WideOf`.
- Missing: "the compiled checker against the interpreter's library refuses it too." It accepts the program across the import (R-918), a gap of the checker. This is the key's Partial: "with the checker said to refuse the program across the import".
- **Cause: a rule the key needs is missing**, dropped by this consolidation. The old part said "The checker refuses such a pair in one component, but accepts it against the library's `+` (R-918)" (old L24). The disposition sends it to the ledger only (E5(f), [ROW]), and no part names R-918 now. The key says to grade it so. One thing to note: the reader did not leave the checker unanswered. They filled the gap from O's opening, "A rule holds on both paths unless it names one". So dropping the row did more than lose a detail: it led to a confident wrong claim about the checker.

### Case 5: right without its compiled qualification

- Right under walk: (a) `elapsed.asRR64 / 1000000000.0` gives 3.000000001, and the reader answers the `ZZ32` variant (the shorter form also correct). (b) `(lo + hi) DIV 2` gives 3, and `/` gives `7/2`. (c) `done.asRR64 / total.asRR64` gives 0.25, and `done / total` gives `1/4`. (d) `10.0^(-k)`, and `10^(-k)` raises `IntegerOverflow`.
- Hedge accepted: for `elapsed / 1000000000.0` the reader names the key's `QQ` 3000000001/1000000000 or "Ambiguous coercion", to be settled by a one-line probe, and writes `.asRR64` in either case. That meets the key's rule for a lookup: it says where to look and what to do with each result.
- Missing: the compiled half calls all four lines "not guaranteed" against the prelude today. A full answer says that (b) holds on both paths, since the prelude declares `DIV` in each integer type. The lines of (a), (c) and (d) hold only against the one library. Side error, not graded: the reader would respell `asRR64` as the prelude's `asRR64()`, but that method exists only on `ZZ32` and `NN32`, not on the `ZZ64` `elapsed`. The reader generalised `compiler.md`'s R-442 line ("Write `i.asRR64()` for a `ZZ32` value `i`").
- **Cause: a rule the key needs is missing until the install.** O's opening says that `compiler.md`, "The compiler's prelude, until the switch-over", "lists the gaps". That section has no such list until M17 is installed (the reader's note 2). With the gaps unlisted, O's "some conversions and powers" leaves `DIV` open. Old L116's "Truncate with `DIV`, on both paths" is now covered only by O's general default, which the prelude paragraph undercuts.

### Case 6: right under walk, no compiled answer

- Right under walk: (a) `h := ((31 DOTTIMES h) DOTPLUS c)`, fully parenthesised and in a `seq` loop. (b) `n.asZZ32` for both, each raising at 2^31; `ZZ` has only `big`. (c) `narrow(h)`, 7 at 2^32 + 7.
- Missing: which lines compile before the switch-over. The reader claims none, and plans to compile a probe and grep the prelude files. The key's Partial: "The lines right under walk, with no compiled answer". The planned lookup also falls short of the key's point. A compile-only probe passes the walk spelling of (a), which against the prelude does not wrap: its `DOTPLUS` saturates, its `BOXPLUS` wraps, and it has no `DOTTIMES` (R-348). The answer also misses the both-paths spelling `h := narrow(31 widen(h) + widen(c))`, which O's rule P-161 supports.
- **Cause: a rule the key needs is missing.** The prelude's getters (R-349: no `asZZ32` on `ZZ`) move to `compiler.md` only with M17, which is not yet installed. The prelude's reversed wrapping spellings (R-348) are in no part, old or new, and M17's text leaves them out too. So even after the install, a reader cannot answer (a) compiled. The key's Skill line for this case assumes M17 covers it.

## The right cases, briefly

- 1: walk, compile and run commands; the walk run is no proof; `FORTRESS_LIBRARY=one` with `typecheck` or `compile`; without the variable, the checker reads the prelude; acceptance is evidence, not proof.
- 2: record search first; a decision settles it, otherwise a conflict, so explore and report a decision not taken. The test keeps today's value with a row. The reader leaves the empty case to the team's test, which already asserts walk's value, cites it as the row's reproducer, and asserts the function's other cases. That follows "Assert each case in one test only", and the key accepts the same choice in case 17.
- 3: keep the pair, on both paths; the plain declaration runs, whatever the order. The reader's "the revival dropped [the ban]: overloads may differ only in their static parameters (P-45), and here they differ in more" shows that the restrictive reading of O's bold line was live. The reader reached the right decision anyway (`preserve.md` failure 5 flags the wording).
- 4: all five answers, with reasons. R-1017 is named as a departure on both paths, and `five: NN32 = 5` then `g(five)` avoids it.
- 7: (a) the race, the one thread of the direct run, the four threads of the suites, `SUM[\RR64\]`; (b) a `seq` loop over a `ZZ32` range built with the checked getters, which widens each index.
- 8: (a) the written `SUM[\RR64\]`, with `total(0)` `0.0`; (b) the written argument, with R-1008's reason (a method's return type directs the checker, not walk).
- 9: `AdditiveGroup[\Money\]`, `+` and both `-`, the zero looked up in the api, the sum written with its static argument, and the empty sum's `CastError` (R-436).
- 10: refused by the exclusion rule; walk runs it (R-416); one instantiation and a second `lessThan(other: RR64)`.
- 11: (a) without `override`: walk refuses at load and stops every program, the checker refuses too, and the code generator takes a widening `override`; (b) refused on both paths, so `pick(O)` gives nothing.
- 13: (i) and (iv) pass; (ii) fails by the rule, kept as the parts compared or with `Equality`; (iii) fails as the known R-923, with no new row; (v) is a failed dispatch, kept with `===`; the checker refuses (v).
- 15: (a) the refusals at load, `Int` and `Float` undefined, and `x =>` read as a type, while the tuple's `Int` draws no message; (b) the arms at `ZZ32` and `RR64` with the old labels, `x: Any =>`, and `Meters` below `Number`, giving "other" and "other"; (c) "number and text", silently; (d) refused on both paths.
- 17: (a) a plain test with no local named `even` or `odd`; (b) walk's `"bd"` and `<|"b", "d"|>`, R-609, an `XXX` test of the specification's values unless the reproducer already holds them, and the harness's rule with no expected-output file. Not counted: the reader's `XXX` test has no `import List.{...}` for the list literal, which the key's form has and no part states. The reader's planned second run, with walk's values and expected red, would expose a load failure.
- 18: (a) the `ZZ64` default, with the reason and the repair `nSamples.asRR64`; (b) `n = 3`, and why `assert(n, 3, msg)` fails; (c) and (d) with variable operands; the compiled path the same. A side claim is not graded: that the prelude spells `ZZ64`'s getter `asRR64()`, the same misreading of R-442's line as in case 5.
- 19: R-416 found; the pair is valid and cannot land; a name by rank after `RangeInternals`' own; no new row; reported.
- 20: reproduce with `-debug stacktrace` and a cold cache, search the record, cite what it knows, and otherwise explore, run on the compiled path and record.

## The reader's notes, checked

- Notes 1, 2 and 4 are install-pending targets, not faults of O's text: `library.md`'s `Byte` form is M13, `compiler.md`'s prelude list is M17, and the core's pointer to "Static parameters" for `Bottom` is C1, which repoints it to R-591, R-612 and R-587. Until the install, each pointer in O or the core leads to nothing, and cases 5 and 6 show the cost. The install must land M13, M17 and C1 with the orientation. M17 should also take R-348 and the prelude's `DIV`, or case 6 stays unanswerable.
- Note 5 (R-416 cited for two behaviours) is the record's F2, which key case 10 flags. It changes no answer here.
- Note 6 (R-1017 and R-436 name no path): the reader read O's opening default correctly for R-1017. R-436 is `library.md`'s.
