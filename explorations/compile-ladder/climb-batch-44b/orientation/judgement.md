<!-- The orientation workflow's judgement, update mode, for the landings of climb batches 43, 44 and 44b (run 1): the whole text installs and no section is held; five sections change (the opening, "Dispatch and overloading", "Traits and objects", "Numbers", "Reductions and comprehensions") and two do not; the report line behind each verdict; the judge's own check of the fix round's changes, which no preservation check read, with a probe of 20 lines that gave the same on both paths; the size before and after (23,312 to 23,959 characters, 11,959 over the cap); the conditions of the install (the core's false sentence on `x = 0.1`, which failed three quiz answers, and `interpreter.md:44` go in the same commit; the lint's three hits; the key's **Skill** lines); and the points for the coordinator and for the next consolidation. -->

# Judgement: the orientation update for climb batches 43, 44 and 44b

**Verdict for the whole text: install. No section is held.** Five sections change and install: the opening, "Dispatch and overloading", "Traits and objects", "Numbers" and "Reductions and comprehensions". Two are unchanged.

**One condition binds the install: `SKILL.md:137` is corrected in the same commit.** That sentence of the core is false, and it made three of the ten quiz answers wrong ("Conditions of the install", item 1).

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` on `main` at `486af1b525`, last changed at `3b073a3455`. It has 141 lines, 23,318 bytes and 23,312 characters.
- The new text: `orientation.md` in this folder, last written by the fix round (17:52:43). It has 143 lines, 23,965 bytes and 23,959 characters.
- The reports, read whole: `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log`, `quiz-cases.txt` (cases 4, 5, 13, 14 and 18). Of `admission.md`, everything but some cells of its long table. I searched the two files of quiz answers for R-1628 only.
- **Which text each check read.** The fix round changed the text after the first checks:
  - `preserve.md` (17:37), `cold-read.md` (17:37) and quiz round 1 (answers 17:49) read the first text, 23,100 bytes.
  - `cold-read-2.md` (17:56) and quiz round 2 (answers 17:56) read the final text.

  So no preservation check read the fix round's changes: `:9`, `:24`, `:26`, `:51`, `:58`, `:89` to `:105`, `:129` and `:137`.
- What I checked myself:
  - `diff` of the old part and the new text. Every line outside those places is identical.
  - Each of the fix round's changes against its source: P-149, P-165, P-173, F-269, F-599, F-622, the rows R-14, R-342, R-923, R-1008 and R-1016, `DeclarationChoice.scala` (`atOneType`, `besideValues`), `Library/FortressLibrary.fss` (`equalNumbers`), and the gated tests `NumeralMostSpecificWalk`, `NumeralEqualsNumberWalk`, `NumberMixedEqualityWalk` and `SmallIntegerTypes`.
  - Two probes and the lint, below.

### The probes

Both ran in my scratch folder, on `main` at `486af1b525`, at one thread, over private copies of the caches.

**The numbers and reductions.** One program, under walk and compiled with `FORTRESS_LIBRARY=one`. The two paths gave the same answer at each of its 20 lines, and each answer is the one that the new text gives:

| Expression | Answer |
|---|---|
| the 7 of `p(n, 7)`, for `p(xs: Any...)`, `n: ZZ64` | a `ZZ32` |
| the 7 of `only(n, 7)`, for `only(a: Any, b: Any)` alone | a `ZZ64` |
| `h(n, 5)`, `h(a: ZZ64, b: ZZ32)` beside `h(a: Any, b: Any)` | the first |
| `three(n, z, 7)`, `z: ZZ32`, third parameter `ZZ64` or `ZZ32` | `ZZ32`: the nearest on the left |
| `mid(n, 7, z)`, second parameter `ZZ64` or `ZZ32` | `ZZ64`: the left before the right |
| `sleft("s", 5, n)`, second parameter `ZZ64` or `ZZ32` | `ZZ64`: the string does not count, and `n` decides |
| `x = 0.1`, `x: RR32 = 0.1`; `n SEQV 7`, `n: ZZ64 = 7` | `true`; `true` |
| `10^n` for `n: ZZ64` at 9 and at 10; `ten^n` at 10, `ten: ZZ64 = 10` | 1000000000; `IntegerOverflow`; 10000000000 |
| `a = 7`, `a: Any` holding the `ZZ64` 7 | `true` |
| `n = r` and `n.asRR64 = r`, `n: ZZ64` 2^53 + 1, `r: RR64` 2^53 | `false`; `true` |
| `SUM[\RR64\][j <- 0#4] huge(j)` in a method's return, a field, an assignment and a top-level variable | 4.294967296E9 at all four |
| `(s, 1, 2, 3) = (t, 1, 2, 3)`, equal strings built apart; the same nested as `(s, (1, 2, 3))` | `false`; `true` |

**The Meet Rule's refusal** (`:26`). `explorations/reviews/disk-caches-2026-12-22/programs/walk/Coins.fss`, a trait with its own `+`, under walk. Over an empty caches folder, the first run is refused at load, and the second prints 3. Over a filled folder, it prints 3. This is what `:26` says.

## How I read the rule in update mode

I read it as the judges of climb batches 36b to 42d did (`climb-batch-42d/orientation/judgement.md`). An update changes only the passages that its admitted entries and its fix round touch. A report's point on a sentence that did not change reads the same in the installed part, so it holds nothing. Those points are listed at the end.

## The verdict for each section

Each size includes the section's heading line. The opening's includes the title.

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | The fix round: `:9`, a row can also hold "a limit of the design" (`cold-read.md`, part 2, point 5). | **install** | **Preservation:** checked by me. R-14 and R-923 have the class "design limit" in the ledger.<br>**Quiz:** no case failed on it. In case 13, reader 1 took R-923 for a silent defect and proposed an `XXX` test. Reader 2, with the new words, did not (`quiz-grade-2.md`, "Case 13").<br>**Cold read 2:** points 5, 11, 18 and 21 concern sentences that did not change. | 2,325 → 2,348 |
| Dispatch and overloading (13–32) | The fix round: `:24`, what a sibling trait is; `:26`, when walk refuses a break of the Meet Rule (`cold-read.md`, part 2, points 2 and 3). | **install** | **Preservation:** checked by me. `:24` is P-149's "a sibling trait". `:26` is F-269 and R-342, and my probe shows it. The three ways to declare the trait are kept.<br>**Quiz:** no case of this run tests it.<br>**Cold read 2:** it states the action right, "not trust a clean load as proof" (`cold-read-2.md:17`). Point 10 (`:65`, medium) asks how to see the refusal. `interpreter.md:123`, to which `:32` points, says it: an empty cache, `COLD_CACHE=1`. A missing detail, not a wrong course. Point 8 (`:61`) asks about dotted methods, as before. | 3,745 → 3,861 |
| Traits and objects (34–60) | The fix round: `:51`, `=` on two of the library's numbers is an exception to `SEQV`; `:58`, R-923 is a limit of the design, with its workaround (`preserve.md`, failure 3; `quiz-grade-1.md`, "Case 13"). | **install** | **Preservation:** checked by me. `:51` is P-165 and F-622. `:58` is R-923 with the row's own workaround, and `StrictEquivalenceRuleWalk.fss` asserts the `false`. The probe shows both.<br>**Quiz:** case 13 is right in both rounds.<br>**Cold read 2:** "not compare tuples of four or more elements with `=`" (`:25`), right. No point on a changed sentence. | 3,328 → 3,490 |
| Static parameters, `where` clauses and sizes (62–79) | Nothing. | **install** (unchanged) | Cold read 2's points 12 and 13 read the same in the old part. | 1,887 → 1,887 |
| Numbers (81–133) | The admission's four passages: the example of rule 1, its exceptions, a numeral with no value beside it, and `=` between two number types. The lines of R-1628, R-1017 and R-1661 go: the three rows are `FIXED` at `82a6177fb`.<br>The fix round: which value decides, the varargs parameter, the overflow of `10^n`, and `=` on a number held in a variable typed `Any`. | **install** | **Preservation:** four of the five failures of `preserve.md` were in this text, and all four are cured (below). The fifth is in the core.<br>**Quiz:** no case fails because of the text (below).<br>**Cold read 2:** it states the rules right (`:31`, `:35`). Two of its points on changed sentences are high, and neither sends a worker wrong because of this text (below). | 9,879 → 10,148 |
| Reductions and comprehensions (135–139) | The fix round: the end of `:137`, the static argument to write for R-1008 (`cold-read.md`, part 2, point 10). | **install** | **Preservation:** checked by me. It is the row's workaround, and the probe ran it at the four places on both paths.<br>**Quiz:** no case of this run tests it.<br>**Cold read 2:** it states the action right (`:39`). | 1,136 → 1,213 |
| Implementation limits (141–143) | Nothing. | **install** (unchanged) | Cold read 2's point 20 and its proposed cut read the same in the old part. | 1,012 → 1,012 |

### "Numbers": the failures of `preserve.md`

1. **A value that does not count:** cured. `:97` says that "the next one decides", and only "if none is left" does the call run as with no value. `NumeralMostSpecificWalk.fss:142` and `:144` assert it, and `sleft` of the probe shows it for a string.
2. **The varargs parameter:** cured. `:103` says that such an argument "stands by itself". The test's `:148-149` assert it. The text states a fact of the tree, without a P-N, as `:3` asks. F-599 calls it a worker's choice that the curator has not decided.
3. **`=` on a number whose static type hides it:** cured. `:129` names a variable typed `Any`, `Number` or by a type parameter, and `:51` names the exception to `SEQV`. The note on `n.asRR64 = x` is cured too: the types stand before it.
4. **The lost blank line:** cured, `:106`.
5. **The core's `x = 0.1`:** not in this text. `:93` now gives the right answer. The core's sentence is condition 1.

### "Numbers": the quiz

| Case | Reader 1 (first text) | Reader 2 (final text) |
|---|---|---|
| 4 | right | wrong, by R-1628 cited as open |
| 5 | right | right |
| 13 | right | right |
| 14 | wrong, `weight = 0.1` | wrong, `weight = 0.1` |
| 18 | right | right |

Both graders put the three failures on `SKILL.md:137` and none on the orientation. I agree:
- Each reader cites that sentence, and derived the right answer from rule 1 before overruling it by the core.
- The final text says at `:93` that `x = 0.1` is `true`. Reader 2 still followed the core. So no wording of the orientation cures this.
- To hold "Numbers" would bring back the same false claim, with R-1628's line.

### "Numbers": the second cold read's points on changed sentences

- **Point 1 (`:47`, high), `:93` against the core.** The new text is right: `NumeralEqualsNumberWalk.fss:21` and the probe. Condition 1 cures it.
- **Point 3 (`:51`, high), `:100` against `:103`.** The reader needed three readings to separate "only one over a supertype" from "the only one". It then had the right sense, and both quiz readers gave the right answers for `h(m, 7)` and `m SEQV 7`. It is hard to read, and it sends nobody wrong. Condition 3 has a clearer wording.
- **Point 4 (`:53`), a value typed by a type parameter.** `:95` names only `Any` and `Number`, as before. An omission. Condition 3 has the words.
- **Point 22 (`:89`, low), the nearest on the right comes first.** The code does so (`besideValues`). An omission.

## Size

- **Before:** 23,312 characters. **After:** 23,959, which is 647 more. The admission's four passages alone made the part about 220 characters shorter. The fix round added 865.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md`). The part is 11,959 over the cap, against 11,312 before.
  - The growth has a ground. Without it, failures 1 to 3 of `preserve.md` come back, or a passage loses its remedy.
  - An update cannot pay for the excess. A consolidation can. The candidates, from both cold reads' section 3:
    - "Implementation limits": all between the rule and its row, R-405 (high).
    - `:115`: the fold's limits on powers and `CHOOSE`.
    - `:131`: `^` in a program's own number type, to `library.md`.
    - `:19`: "If another rule also refuses the function, walk gives that rule's message."
    - `:85`: the last two sentences, R-1418.
    - `:133`: `nanoTime()`, to `library.md`.
    - `:113`: the default of a numeral type's static argument.

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. **`SKILL.md:137`, in the same commit (owed item C266).** "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)." is false since `82a6177fb`. The admission's words: "So `x = 0.1` is `true` for `x: RR32 = 0.1`." Afterwards, run cases 4 and 14 once more with a fresh reader: it is the only proof that the cause was the core.
2. **`interpreter.md:44`, in the same commit (owed item C277).** It says that the rules answer `false` to `a = 0` for an `a: Any` that holds a zero `NN32`. `:129` now says `true`, and both paths answer so. Its workaround and its call for an `XXX` test fall for this case. What stays of R-1016:
   - `a SEQV 0`, and the choice among a program's own overloads;
   - a numeral that rounds, as `b = 0.1` for the `RR32` nearest 0.1 held in a variable typed `Any`: `true` under walk, `false` compiled. It is the one case where walk departs from `:129`, with no error;
   - a program's own number type.
3. **Three hits of `skills-lint.py`,** all on changed lines. The old part has none. The writer could not run it, and I ran it on copies. Reword each, or pass it by the lint's ALLOW list:
   - `:24`, long25 (29 words). For example, end the item's first sentence without the parenthesis, and add "Neither trait extends the other."
   - `:93`, so_open.
   - `:129`, long25 (27 words), "It does so too where …".

   Two wordings can go in with them. Neither is needed for the install:
   - `:95`: "A value typed `Any`, `Number` or by a type parameter has no known type" (F-599, R-1016; owed item C286).
   - `:100`: "No declaration takes the numeral at the value's type. One over a supertype, such as `Any`, yields to one that takes the numeral at another type: `h(n, 5)` runs …" (after `cold-read-2.md:51`). The first sentence must stay: it is the condition of P-173.

   No check of this run has read any of these words. The install's cold read must.
4. **`tests-writing.md:32` (C292)** in the same skill update. Case 18's key names it as misleading beside the new `:51` and `:129`.
5. **`references/sources.md`:** add `sources-mapping.md` as a section of its own. The fix round's section replaces the first round's words. For `:26`, add F-269 and this judgement's probe. For `:103` and `:137`, add the probe.
6. **The regression key.** Commit the modified `regression/key.md` and `regression/questions.md` with this folder. These **Skill** lines quote the text as it was before the fix round:
   - Case 4: `n SEQV 7` as a bullet, now the paragraph at `:103`; and "But in a call with no value beside it", now "In a call with no value beside it".
   - Case 13: the line "Silent defect (R-923)", now a limit of the design with its workaround.
   - Case 14: the rule on `SEQV` "does not speak of two numbers". It does now, at `:51`.
   - Case 18: the "bullet on `n SEQV 7`".
   - Cases 4, 14 and 18: their notes that the core is out of date go with condition 1.
7. Then the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

## For the coordinator

None of these holds a section.

1. **The owed items on this part** (`record-landing/owed.md`, C284 to C291). The install makes C284, C285, C287, C288, C289 and C290. C286 is made only if condition 3's words for `:95` go in. The admission declined C291, rung F's four rules, with its reasons (`admission.md`, "Rung F's rules"). Close it as declined, or it stays open.
2. **`library.md` and the varargs parameter.** The admission sends F-599's exception there ("Outside the orientation", item 5). The orientation now holds it, at `:103`. `library.md` needs it only for `format`.
3. **The key, case 5.** Its **Scope** says that `10.0^(-k)` compiles against the prelude, and then that (d) does not hold against it. The first is right (`quiz-grade-1.md`, "Case 5"). Climb batch 42d's judgement reported the same slip.
4. **R-1212 and `:15`.** The orientation's first example, two generic `ident`s whose static parameter is `T` in both, stops the code generator with 'duplicate entry' (`admission.md`, "Outside the orientation", item 3). No part of the skill names the row. A worker who compiles the example meets it. It is loud, and older than this update.

## Points on unchanged sentences, for the next consolidation

None is a failure of this update. Each reads the same in the installed part, and none goes into `queue.md`. The numbers are those of `cold-read-2.md`, part 2.

- **Medium to high:** 2 (`:127`, "once for each number type", where a self-typed algebraic bound may serve); 5 (`:7`, whether walk's missing static checks are defects, which `cold-read.md` put first too); 6 (`:119`, a path difference without a mark, which the judges of climb batches 42c and 42d listed too).
- **Medium:** 7 (`:15`, "at every instantiation"), 8 and 9 (`:24` and `:40`, inherited bodies), 10 (`:32`, two operators or two functions), 11 (`:3`, how far a P-N reaches), 12 (`:64` and `:66`, which path), 13 (`:73`, a size condition elsewhere), 14 (`:115`, a folded constant beside a value), 15 (`:26`, `String` as a trait), 19 (`:85`, `typecase` arms under "Numbers").
- **Low:** 16 to 18, 20 to 22, and the points of `cold-read.md`, part 2, that the fix round left (`writer-2.log`, "What I could not place").
