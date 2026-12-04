<!-- The orientation workflow's admission, update mode, for climb batch 36b's landing (run 2 of CLIMB-BATCH-36.md, rungs F, Y, B and T, and the record-landing of 1bf647d7e): which of the landing's 21 FACTS entries and 1 POSITIONS entry change the fortress-repo skill's orientation (F-324 grounds the cuts and rewrites at :93, :112 and :116; F-342 is admitted as a numeral receiver taking its default, at :97), where each other entry belongs, and the skill and quiz items outside the orientation that the landing bears on. -->

# Admission: climb batch 36b

**Inputs**

- Tree: the worktree of this replay, at `c09dcf8ad8` (`main` after climb batch 36b's record-landing).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, was read whole (34,503 bytes), with the core, `SKILL.md`.
  - The fortress-repo skill last changed at `1959157fb` (2026-11-24), before the batch's base `557de08c7d`. `git diff --stat 1959157fb HEAD -- .claude/skills/fortress-repo/` prints nothing, so no skill text has been brought in line with this landing yet.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`. What changed in each is a word diff of `FACTS.md` and `POSITIONS.md`, entry by entry, from `08f132b647` (the gather's start) to `HEAD`. The commits:
  - Rung F (`dad1b1c96`): F-324.
  - Rung Y (`4939f0f14`): F-410, new; F-336, F-353, F-396.
  - Rung B (`8b4f8167f`): F-411, new; F-403 (its row 1121 clause cut).
  - Rung T (`95e32419c`): F-401.
  - The gate's tables (`c1e4e3085`): F-53, F-240, figures only.
  - The record-landing (`1bf647d7e`):
    - F-324, F-336, F-396, F-410 and F-411 put in the record's form.
    - F-323, F-311, F-151, F-168, F-109, F-299, F-308, F-310, F-313 and F-345: `asFloat` becomes the getter `asRR64`, or "conversion into `RR64`". F-109 now names step 7's list under the one library and the prelude's `asRR64()` on `ZZ32` and `NN32` only.
    - F-342: a new sentence, "a getter on a numeral or on a folded quotient of numerals is its default type's getter" (C23, by P-173).
    - P-165: its citation `traits.tex:430` corrected to `:431`. The decision is unchanged.
- The landing's documents:
  - `climb-batch-36b/RECORD.md`: "Rows opened", "Rows closed", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer".
  - `reviews/batch-36b-review.md`: Part 3, "For the skill writer", and Part 4, F.worker.3 (`:346`, `:359`).
  - `climb-batch-36b/record-landing/owed.md:87-88`, `plan.md:93`.
  - `explorations/coordinator/CLIMB-BATCH-36.md`, section 6, "For the skill writer", "After run 2".
  - `compile-ladder/rung-as-rr64-getter/REPORT.md`, "Decisions", D3 and D5.
  - Commit `c8752ac1ca`, the skeptic's fix of `AnyNativesIntrinsicWalk.fss:19`.
- The rows read: 551, 579, 643, 846, 864, 872, 885, 886, 963, 1000, 1041, 1098, 1118, 1137, 1138, 1140, 1149, 1150, 1151 and 1152.
- The code read:
  - The one library: `Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727` and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131` declare `getter asRR64(): RR64`. No `.fsi` under `Library/` or `ProjectFortress/LibraryBuiltin/` declares `asFloat` (`grep`).
  - The prelude: `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327` declare the method `asRR64(): RR64` on `ZZ32` and `NN32`.
  - The tests: `ProjectFortress/tests/AsRR64GetterWalk.fss`, with each of the eight types; `ProjectFortress/tests/expTest.fss:22-27`, with `(1/256).asRR64` and `xz.asRR64`; `ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:19`.
- The rules for new text:
  - P-180: a passage that teaches a worker to live with a defect goes.
  - `403a0e60cb`: a new trap goes to the coordinator, not into the skill.
  - The brief: a true claim whose home is a row or one area's part goes there, not into the orientation.
- The evidence searched:
  - The regression quiz (`tools/orientation/regression/key.md`, `questions.md`), by `grep` for `asFloat`, `asRR64`, receiver and the cases' subjects. Cases 5, 23, 26 and 32 were read at their trap, expected and skill lines.
  - The pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), section 6, "Numbers" (`:150-170`), and `grep` for `receiver`, `literal`, `numeral`, `asFloat` and comparison across types.
- Probes: none were run. Each behaviour given here comes from the record, the gated tests as read, or the code as read, and each is cited.

**The result.** Two entries change the orientation, through four passages. All four are in "Numbers".

- **F-324** (the one library's eight number types declare the getter `asRR64`, and no type declares `asFloat`) is the ground of three passages:
  - In the rule "`Number` declares nothing (P-165)" (`:112`), two sentences are cut and one name is rewritten.
  - In the rule "`/` on two integers answers a `QQ`" (`:116`), one clause is rewritten.
  - In the rule "A numeral converts where it stands (P-173)" (`:93`), one word is cut.
- **F-342** (a numeral receiver takes its default type, so a getter on it is that type's) is admitted as a correction. It adds "a receiver" and one example at `:97`.

The rest of the landing does one of two things. It makes the compiled run time and walk do what a worker already expects: a raised singleton object is itself, an exception's report is its own `asString`, and an exit or an exception passes out of `tryatomic` as out of `atomic`. Or it adds library declarations and figures. That makes passages false in `compiler.md` and `library.md`, not in the orientation ("Outside the orientation", below). The landing's new walls, rows 1149, 1150 and 1151, go to the coordinator (`403a0e60cb`). No entry of the list is a silent defect that a worker in any area can hit, so no line is owed.

## Every entry

| Entry | Home | Admitted? | Reason |
|---|---|---|---|
| F-53 | The record, and the `coordinator` skill's `references/batch.md`, "The checker count and the distance" | not admitted | The last landed gate's figures, now climb batch 36b's: distance 0, count 0. These are a measure, not a correction of a model's picture. No worker writes Fortress differently for them. |
| F-240 | The `coordinator` skill; `compiler.md`, "The checker's time" | not admitted | Stage times at climb batch 36b's gate: count about 140 s, distance 188 s. `compiler.md:238`'s "about 80 to 180 seconds, more under load" still holds for the count stage. No correction of a model's picture. |
| F-324 | **The orientation**, "Numbers" | **admitted, as the ground of passages rewritten** | The rung built P-165's getter. Each of the eight types declares `getter asRR64(): RR64`, abstract in `QQ`, and no type declares `asFloat` (gated by `tests/AsRR64GetterWalk` and `one_library_tests/OneLibraryAsRR64Getter`). This makes false the departure at `:112`, which the orientation marks as a departure by citing F-324 (`:7`). It makes false the same name at `:112` ("write `asFloat(x) = y`") and `:116`, and the word `asFloat` at `:93`. The rule that `:112` states, `x.asRR64`, is already in the orientation, so the entry adds no rule. Sections changed: "Numbers", `:93`, `:112`, `:116` (passages 1 to 4, below). |
| F-336 | Ledger row 1103, FIXED (`4939f0f14`); `compiler.md`, "Traps of the compiled path" (`:153`) | not admitted | A compiled helper's raise of an exception object without value parameters now gives the object itself, under either library, as walk does. The tree now does what a worker expects of a singleton (`Specification/basic/objects.tex`). `compiler.md:153`'s bullet for row 1103 goes (below, item 4). |
| F-353 | `compiler.md`, "The compiler's prelude, until the switch-over" (the two sets of run-time classes) | not admitted | Only its pointer changed: the second set's `FValue` now types the `asString` bridge (F-410), in place of row 1101. This is the compiled run time's build, which is one area's. |
| F-396 | `compiler.md`, "What the compiled path cannot compile yet" | not admitted | The one library's compiled runs. Rows 1101, 1102 and 1103 are gone from its departures, and rows 1149 and 1151 are added. The list in `compiler.md:49-51` is one area's: its items for rows 1101 and 1102 go (below, item 3). Rows 1149 and 1151 are new walls, which go to the coordinator (`403a0e60cb`). Both are loud: an `AbstractMethodError`, and a static refusal. |
| F-401 | Ledger rows 1110 and 1111, FIXED (`95e32419c`); `interpreter.md`, if anywhere | not admitted | Under walk, a `tryatomic` with no enclosing `atomic` now passes an exit and a Fortress exception out as they are. The worker's default, that `tryatomic` "acts exactly like `atomic`" (`atomic.tex:45-48`), now holds. No passage of the skill names `tryatomic`, rows 1110 or 1111 (`git grep`). Row 1041, which the entry cites, is CONTESTED and compiled-only: `compiler.md:151` holds it, and the review's Part 3 finds that line still true. |
| F-403 | `library.md`, if anywhere | not admitted | Only its clause naming row 1121 (closed) was cut. `:57`'s "declares it and its negation `≢` (`NEQV`) for booleans only, so on other values each is a type error" still holds. Row 1118, which it cites, is loud (an `InterpreterBug`). |
| F-410 | Ledger rows 1101 and 1102, FIXED (`4939f0f14`); `compiler.md`, "What the compiled path cannot compile yet" | not admitted | Against the one library, the compiled run time answers `asString` at the library's `String` and reports an uncaught exception by its own `asString`. That is what a worker expects. The compiled list's two bullets go (below, item 3). |
| F-411 | `library.md`; `compiler.md`, "The compiler's prelude, until the switch-over" (no `majority` in the prelude) | not admitted | The one library declares `OPLUS`, `NAND`, `NOR` and `majority` as top-level declarations. That form is a default that the curator has not decided (`PLAN.md`, B.worker.2). A worker writes `a ⊼ b` or `majority(a, b, c)` as the specification does, and it now runs, so no worker acts differently. Row 1150, a component's own boolean operator at the library's parameter types, is a new wall for the coordinator. It is loud on the compiled path. |
| F-323 | `library.md`; `interpreter.md`, "Natives"; `compiler.md`, "Natives" | not admitted on its own | Its "no row" departure for the getter's name is gone, the same fact as F-324, which carries the change. The rest is the natives at `RR64`. Row 872, which it cites, is silent but narrow, unchanged by this landing, and hit by no worker on record. That row: a `Char` past U+FFFF keeps its low 16 bits. So it gets no line. |
| F-311 | `interpreter.md`, "Natives"; `compiler.md`, "Natives" | not admitted | Only the name changed: the getters `asRR64` name helpers such as `intToDouble`. This is one area's binding detail. |
| F-151 | `library.md` | not admitted | The `Vector` and `Matrix` bound. The norm now converts by each element type's getter. `:99`'s sentence on `array1` and `array2` at the eight number types is unchanged and holds. |
| F-168 | `specification.md` | not admitted | The specification's number chapters now write `x.asRR64`. This is the specification area's. The orientation states the same conversion at `:112`. |
| F-109 | `compiler.md`, "Traps of the compiled path" (`:144`); `gate.md`, step 7 | not admitted | The prelude declares the method `asRR64()` on `ZZ32` and `NN32` only, so `expTest`'s `(1/256).asRR64` is refused against the prelude. Both files are in step 7's list under the one library. This is a limit of the compiler's prelude, the compiled area's. It is the home of the true claim that replaces `:112`'s prelude sentence (passage 2, below). |
| F-299 | `interpreter.md`, "Natives" | not admitted | Only the getters' name in its count of bindings changed. Rows 864, 551 and 846, which it cites, are unchanged. `:30` cites row 551, which is NEGATIVE-VERIFIED and open, so `:30` holds. |
| F-308 | `compiler.md`, "Natives" | not admitted | Only the getter's name changed. Rows 885 and 886, which it cites, are loud static refusals. |
| F-310 | `interpreter.md`, "Natives" | not admitted | Only the getter's name changed. |
| F-313 | `compiler.md`, "Natives" | not admitted | Only the getter's name changed. Row 886 is the same as under F-308. |
| F-345 | `specification.md` (the literals and numbers chapters, Appendix I) | not admitted | "No `asFloat`" became "no conversion into `RR64` on a numeral type", in its account of `numbers.tex:47-71`. This is the specification area's. It corroborates the cut at `:93` (passage 4), whose ground is F-324. |
| F-342 | **The orientation**, "Numbers", "A numeral converts where it stands (P-173)", `:97` | **admitted, as a correction** | See "The admitted correction", below. Its other clauses are unchanged, and the orientation states them at `:93-99`. Row 963, a `typecase` selector that keeps its numeral type on the compiled path, is loud, and `compiler.md:148` holds it. |
| P-165 | The orientation, `:112`, which cites it already | not admitted on its own | Only its citation of the Working Draft moved, `traits.tex:430` to `:431`. The decision, the getter `x.asRR64` on each number type, is the rule that `:112` states, and it is unchanged. The ground of `:112`'s rewrite is F-324, which built it. |

## The admitted correction: F-342

| | |
|---|---|
| The default a worker holds | A numeral has its own literal type and coerces to the context's type (pretraining quiz `:162`, "Integer literals have type `IntLiteral` ... coerce to the context's type"). With no context, as a receiver, the literal keeps that type, which has no methods. The orientation's own `:93`, "a numeral type has no getters", reads the same way, and a worker read it so (evidence, below). |
| The correction | A receiver is a place that fixes no type, so a numeral there takes its default. A getter on it is the default type's getter: `(2.5).asRR64` is `RR64`'s. The same holds for a folded quotient: `(1/256).asRR64` is `QQ`'s. This holds on both paths (P-173: "no declared type take[s] the default"; F-342; review `:359`, F's skeptic's `NumGet`; `tests/expTest.fss:22`, which passes under walk and in step 7 under the one library). `:93` stays true: the numeral type itself has no getters. |
| The mistake it prevents | (a) A worker rewrites valid code around a getter on a numeral. The rewrite can drop what the code was for: a bare numeral folds and is no longer computed at run time.<br>(b) A worker reports the acceptance by walk and the checker as a possible departure, and files it for the curator with no default. |
| Evidence | Rung F, `REPORT.md`, D3: "An `asFloat` of a numeral becomes the numeral where an `RR64` place or parameter takes it, so that no getter is written on a numeral (revival-changes.md, 'Numbers': 'a numeral type has no getters')". D5 is the same at `Random.fss:203`.<br>D3's rewrite of `r: RR64 = asFloat(3)` to `r: RR64 = 3` left `AnyNativesIntrinsicWalk.fss`'s assertion "a computed RR64's ilk" false. The skeptic fixed it (`c8752ac1ca`, now `i.asRR64`).<br>F.worker.3 was filed for the curator with "No default on record" (`record-landing/plan.md:93`). The review settled it by P-173 (`reviews/batch-36b-review.md:359`), and it left `PLAN.md` as answered (C48).<br>Limit: the review judged `:93` true (`:346`). The cost on record is a test that lost its point, caught by the skeptic, and one item on the curator's list. No wrong value landed. |
| Section it changes | "Numbers", "A numeral converts where it stands (P-173)", the paragraph "Elsewhere the numeral takes its default" (`:97`). New words: passage 5, below. |

## Passages to remove or rewrite

Each passage is given by its section and its first words, with the line on `c09dcf8ad8`. No passage of the orientation cites an entry of the list but `:112` (F-324 and P-165, `git grep -w`). It cites none of the rows that the entries cite, nor rows 1101 to 1103, 1110, 1111, 1121 or 1149 to 1152, save row 551 (`:30`), which is open. The search by subject found the passages below. It searched `asFloat`, `asRR64`, getter, `Number`, `QQ`, exception, raise, `asString`, atomic, exit, `EQV`, `NEQV`, Boolean, `Vector`, `Matrix`, unsigned, count and receiver.

**1. "Numbers", the rule "`Number` declares nothing (P-165).", the sentence "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)." (`:112`)**

- Remove it. Ground: F-324. The eight types declare `getter asRR64(): RR64`, and no type declares `asFloat` (`Library/FortressLibrary.fsi:321` ... `:727`; `FortressBuiltin.fsi:65`, `:131`).
- The citation of F-324 marked a departure (`:7`). That departure is gone, and the sentence before it already states the getter. So nothing takes its place.

**2. The same rule, the sentence "Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." (`:112`)**

- Remove it. Ground: F-324.
- By `:7`, a sentence that opens "Until the switch-over" states a limit of the compiler's library that ends when the compiled path moves onto the interpreter's library. The one library declares no `asFloat` either, so no such limit ends, and the sentence is false.
- The true claim in its place has its home in the compiled area, so it goes there, not into the orientation: `compiler.md`, "Traps of the compiled path" (`:144`; below, item 2). The claim: until the switch-over, the prelude declares the method `asRR64()` on `ZZ32` and `NN32` only, so its form is `i.asRR64()`. The getter form is refused there, 'ZZ32 has no getter called asRR64', and a `ZZ64` has none, 'No such method ZZ64.asRR64.' (F-109; `CompilerBuiltin.fsi:268`, `:327`; `CLIMB-BATCH-36.md`, section 6).
- This departs from the review's Part 3, item 2, and `CLIMB-BATCH-36.md`, which put the prelude's form into `:112`. By the brief, a one-area true claim goes to its part.

**3. The same rule, the sentence "To compare values across types at known types, write `asFloat(x) = y` for an `RR64` `y`." (`:112`)**

- Rewrite it. Ground: F-324.
- The false words are `asFloat(x)`. New words: "To compare values across types at known types, write `x.asRR64 = y` for an `RR64` `y`."
- The claim's home is the orientation (home 3). It is the passage's own claim, with the name that P-165 decides ("otherwise the program writes the conversion, `x.asRR64 = y`").
- The default: `1 == 1.0` compares by value in Java, Scala and Julia.
- The correction: two numbers of different types with no coercion between them compare by `SEQV`, which answers `false` without an error. So write the conversion.
- The mistake: a comparison that is silently `false`.
- Evidence: regression case 26's trap. `tests/FlatTowerRungF.fss:75-76`, the team's `testRR32.fss:67-75` and `expTest.fss:22`, `:24` leaned on the old `=` and were respelled. Two library bodies that called `asFloat` on a `Number` were refused by the checker.

The rule after passages 1 to 3: "**`Number` declares nothing (P-165).** Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`. Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare, this conversion among them. ... To compare values across types at known types, write `x.asRR64 = y` for an `RR64` `y`. In generic code over `T extends Number`, declare your function once for each number type instead." The sentences in between are unchanged.

**4a. "Numbers", the rule "`/` on two integers answers a `QQ`.", the sentence "No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`." (`:116`)**

- Rewrite it. Ground: F-324.
- The false words are "`asFloat`, as `asFloat(s) / asFloat(n)`". New words: "No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's getter `asRR64`, as `s.asRR64 / n.asRR64`."
- The claim's home is the orientation (home 3).
- The default: Java's implicit `long` to `double` widening.
- The correction: no coercion carries a `ZZ64` into `RR64`, so write the getter on each operand.
- The mistake: a `ZZ64` divided by a float stops, or two `ZZ64`s give a `QQ` where a float is meant.
- Evidence: regression case 5's trap. The team demos `BiCGSTAB` and `BiCGSTAB2` stop (row 791), and `HeapShakedown` gets a `Ratio` where an `RR64` is declared (row 449).
- "The one library's" stays. The prelude's `ZZ64` has no `asRR64` (F-109), and that is `compiler.md`'s (item 2).

**4b. "Numbers", the rule "A numeral converts where it stands (P-173).", the sentence "No numeral value exists when a program runs, so a numeral type has no getters, no `asFloat`, no `asString` and no `=` with a number type." (`:93`)**

- Cut "no `asFloat`,". Ground: F-324, with F-345, which made the same change in the record's account of the specification.
- The sentence says that the numeral type lacks these because no numeral value exists at run time, unlike the number types. For `asFloat` that reason is now false: no type declares it.
- New words: "... so a numeral type has no getters, no `asString` and no `=` with a number type." Nothing takes the word's place, since "no getters" covers `asRR64`.
- The review's Part 3, item 1, and `CLIMB-BATCH-36.md` ask the same cut.
- P-174 holds the same words (`POSITIONS.md:107`). That is the coordinator's to put to the curator (below). The orientation's sentence does not cite P-174, so the cut does not misstate the decision.
- This is the weakest of the four grounds: the word is false only through the sentence's reason, not on its own.

**5. "Numbers", the rule "A numeral converts where it stands (P-173).", the paragraph that opens "Elsewhere the numeral takes its default" (`:97`). This is the admitted correction (F-342), not a removal.**

- The sentences "Elsewhere includes an untyped binding, `Any`, `Object`, `Number`, `Index` and an unbounded type parameter. So `n = 3000000000` is a `ZZ64`, and `Cell(0.5)` is a `Cell[\RR64\]`." become:
  - "Elsewhere includes an untyped binding, a receiver, `Any`, `Object`, `Number`, `Index` and an unbounded type parameter. So `n = 3000000000` is a `ZZ64`, `Cell(0.5)` is a `Cell[\RR64\]`, and `(2.5).asRR64` is `RR64`'s getter."
- Each claim's home is the orientation (home 3, evidence above): "a receiver" in the list, and the example.
- Cite no F-N in the sentence: by `:7`, a sentence that cites a FACTS entry marks a departure. Its ground goes to `sources-mapping.md`: F-342, P-173, `tests/expTest.fss:22`, and review `:359`.

**Removed for resting on a closed row, or for teaching a worker to live with a defect:** none. The rows that this landing closed are 1101, 1102, 1103, 1110, 1111 and 1121, and the orientation cites none of them. Passage 1's departure cited an entry, not a row, and it is removed above as false.

**Checked, and still true:**

- `:57`: `EQV` and `NEQV` for booleans only (F-403, F-411).
- `:89`: seven value objects, and `QQ` a trait with `Ratio` (F-396).
- `:93`, "a numeral type has no getters": the numeral type itself has none, and a receiver takes its default (passage 5).
- `:99`: `array1` and `array2` at the eight number types (F-151).
- `:110`: the integer getters.
- `:112`'s other sentences: `=` across types only through a coercion, `SEQV` otherwise, and `u = 0` on both paths.
- `:114`: the integer powers.
- `:116`'s other sentences.
- `:30`: row 551, NEGATIVE-VERIFIED.

**Not a silent defect's line:**

- Row 1152 bears on the getter that `:112` now teaches: `QQ`'s `asRR64` gives `NaN` when its numerator and denominator both pass 2^1024. It is CONTESTED, unreproduced, and narrow, and no entry of the list cites it. So it gets no line. Its home is the row.
- Row 872 (F-323): see that entry's row, above.

### Points for the writer

- **Size.** Passages 1 to 4 shrink the orientation by about 190 characters, and passage 5 adds about 50. The orientation is 34,503 bytes, against the budget of 8K to 12K (`tools/orientation/README.md`).
- **No departure left at `:112`.** With F-324's citation gone, the rule cites P-165 and P-46 only. Do not cite F-324 for the getter: by `:7`, that would mark it a departure again.
- **Do not copy rung F's revival change sentence** "A numeral has no getter of its own: write the numeral where an `RR64` place takes it (`y: RR64 = 2.5`), or bind it first" (`RECORD.md`, "Revival changes", rung F). P-173 and F-342 settle that a numeral receiver takes its default. The sentence's advice is the workaround that passage 5 makes needless.
- **`sources-mapping.md`.**
  - Passages 1 to 3: F-324; `Library/FortressLibrary.fsi:321` to `:727`; `FortressBuiltin.fsi:65`, `:131`; `tests/AsRR64GetterWalk.fss`; P-165; regression case 26. These supersede `references/sources.md:1090`, `:1570` and `:1592`.
  - Passage 4a: F-324 and case 5. This supersedes `:844`'s and `:1558`'s "`asFloat` for a `ZZ64`" and `:866`'s flag 8.
  - Passage 4b: F-324, F-345, and the review's Part 3, item 1. This supersedes `:1234`'s "no `asFloat`".
  - Passage 5: F-342, P-173, `tests/expTest.fss:22`, and review `:346`, `:359`.

## Outside the orientation, for the skill writer, the coordinator and the quiz author

None of these is this workflow's to change.

**The skill, false.** Each item was read at `c09dcf8ad8`. The review's Part 3 and `CLIMB-BATCH-36.md`, section 6, list the same items.

1. `references/library.md:23`, "The curator's decisions on the library": "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." This is false (F-324). Rewrite it: "by its getter, `x.asRR64`".
2. `references/compiler.md:144`, "Traps of the compiled path", the numerals bullet: "Write `i.asRR64` for a `ZZ32` value `i`. The prelude has no `asFloat`, and no `isInfinite`."
   - Against the prelude the getter form is refused. The prelude's form is the method `i.asRR64()`, on `ZZ32` and `NN32` only, and a `ZZ64` has none (F-109; `CompilerBuiltin.fsi:268`, `:327`).
   - The clause on `asFloat` goes, since no library declares it.
   - This is the home of the true claim that replaces passage 2.
3. `references/compiler.md:50` and `:51`, "What the compiled path cannot compile yet": the bullets for rows 1101 and 1102 go (F-410, F-396). The list's lead-in stays for row 1098 (`:49`). Rows 1149 and 1151 are new walls, so add no bullet (`403a0e60cb`).
4. `references/compiler.md:153`, "Traps of the compiled path": the bullet for row 1103 goes (F-336). The fix is in the shared `Utility`, so it holds under either library.

**For the coordinator:**

- P-174's sentence "a numeral type has no getters, no `asFloat`, no `asString` ..." (`POSITIONS.md:107`) names a method that no type declares now (F-324). Passage 4b cuts the word from the orientation. Whether P-174's text follows is the curator's.
- Rows 1149, 1150 and 1151 are walls, not skill sentences (`403a0e60cb`). `PLAN.md:61` already lists them.
- Row 1152 (CONTESTED) stays with its row.

**The regression quiz:**

- **Cases 5, 23 and 26** are made wrong by the landing. Their expected lines write `asFloat`. Case 5's line and case 26's (a) call it today's form, and say that the getter `x.asRR64` waits for its rung, since "no type ... declares `asRR64`". Case 23 gives `asFloat(done) / total` and `asFloat(done / total)` as right. Since rung F, `x.asRR64` runs on each of the eight types, and no type declares `asFloat` (F-324).
  - The quiz author rewrites the expected lines to the getter: `elapsed.asRR64 / 1.0E9`, `count.asRR64 = limit`, and `done.asRR64 / total`.
  - The author grades `asFloat(x)` wrong as a call that names nothing.
  - "Since earlier keys" gains the change.
  - Case 26's "Wrong" (b) stays wrong: a call on a `T extends Number` is refused, since `Number` declares nothing.
- **Case 32** holds. Its `asFloat(x)` in "Wrong" is still wrong, and its "no `asFloat`" quotes P-174.
- **Cases 17 and 31** name `asFloat` only in their evidence lines, which record earlier probes.
- **No case asks about a getter on a numeral receiver.** Passage 5's evidence is the rung's record, not the quiz. The quiz author may add a case: `(2.5).asRR64` and `(1/256).asRR64` against the pretraining default, `:162`.
