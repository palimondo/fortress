<!-- The orientation workflow's sources mapping, update mode, for climb batch 39b's landing: the one change made to the orientation, with its ground. -->

# Sources mapping: climb batch 39b

The orientation is `.claude/skills/fortress-repo/references/revival-changes.md` at `657ea59a34`. This landing changes one line. No heading changes, and no section is added.

## "Reductions and comprehensions": the R-1008 line

- **Change.** The last sentence is cut: "In a program for both paths, write the static argument there."
- **Why.** The sentence is the workaround of R-1008, an open silent defect. P-180 keeps a silent defect's line in the orientation with its row and its effect, but without a workaround. The workaround stays in R-1008's notes ("Workaround: `SUM[\RR64\]`").
- **Ground.** F-228 cites R-1008, so this landing reaches the line. R-1008 is open (`NEGATIVE-VERIFIED`). Rung W kept its walk half: `compile-ladder/rung-walk-numeral-places/REPORT.md`, section 9, decision 2.
- **The sentences kept.** The line's other four sentences stay unchanged. Each was checked against F-228 as it stands after this landing: walk takes the declared type of a local variable or of a top-level or local function's return, and a method's return type, a top-level variable, a field and an assignment do not direct it.
- **Unchanged neighbours.** `library.md`, "In the library, write it, as its own sites do", is the library's own rule (P-78), not a workaround.
- **Earlier provenance of the cut sentence.** `references/sources.md`, the entries on "R-1008's remedy (R14)".
- **Admission.** `climb-batch-39b/orientation/admission.md`, "Passages to remove or rewrite", passage 1.

## The fix round: changes from `cold-read.md` and `preserve.md`

`preserve.md` found no failure. `quiz-grade-1.md` graded case 8 right, and asked for no change to the orientation. Each line below gives the change, the cold read's item, and its source.

- Preamble, untagged sentences: "cite the code or a test that shows it". Item 1. Source: the core's rule on citations.
- Preamble, exploring: "If no rule here decides the case and no row holds it". Item 5. Source: the definition of a row in the next paragraph.
- Preamble, walk's refusals: "If walk refuses a program, find the case … before you change the program or walk." Item 4. Wording only.
- Preamble, an F-N in place of a row: "write its test as for a row". Item 6. Source: `tests-writing.md`, "How a defect is recorded".
- Preamble, "Silent defect": "and that any worker can meet" cut. Cold read, part 3. It is a reason for the mark, not a part of its meaning.
- "Dispatch and overloading", P-152: the example of two `o` declarations added. Item 7. Source: `interpreter.md`, "What walk checks", the P-152 paragraph.
- "Dispatch and overloading", the Meet Rule: "nor nest" became "nor lie one inside the other". Item 20.
- "Traits and objects", P-60 and P-147: each rule stated in one sentence. Items 8 and 9. Source: `interpreter.md`, "What walk checks", the P-60 and P-147 passages.
- "Traits and objects", `Index`: "Walk checks no static types, so". Item 2. Source: `interpreter.md`, "What walk checks", first paragraph.
- "Static parameters", P-48 and P-51: walk fails `takesBox64(mk())` (R-705). Item 10. Source: R-705's row.
- "Static parameters", conditional extension: "trait constraints" became "constraints `T extends SomeTrait`". Item 20. Source: `compiler.md`, "The checker's gaps", "Conditional extension".
- "Numbers", the seven value objects: "No type can extend one of the seven". Item 14.
- "Numbers", numeral types: the `3.125` example cut, and the meanings of `n`, `m`, `r` and `v` shortened. Cold read, part 3. `library.md`, the numeral coercion bullet, gives the form.
- "Numbers", the fold: `||` named as string concatenation. Item 20. Source: `opr ||` on `String` in `Library/FortressLibrary.fsi` and `Library/FlatString.fsi`.
- "Numbers", `=` between number types: "or an `RR64`" added. Item 13. Source: `library.md`, "`ZZ32` and numerals convert into `RR64` implicitly".
- "Numbers", `/`: "on both paths" cut. Cold read, part 3. The preamble says that a rule holds on both paths.
- "Reductions and comprehensions", R-1008: the elements (`ZZ32`, 2^30) and the checker's `RR64` sum added; "a top-level variable stops the load" replaces "differ in the same way" for that place. Item 17 and `preserve.md`, "Notes, not failures". Source: R-1008's row and notes.
- "Reductions and comprehensions", the reduction without an identity: the heading now states the rule, and the `Maybe` lifting is the library's inside the reduction. Item 18 and part 3.
- "Implementation limits", R-609: `b` and `c` named. Item 19.
