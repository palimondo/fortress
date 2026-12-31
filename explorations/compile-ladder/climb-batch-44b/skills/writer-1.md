# Report: the `fortress-repo` skill after climb batch 44b's landing

The skill is in line with the landing, in two commits that are not pushed. I ran no Fortress program. I checked each change against its entry or row, and some of them against the code or a gated test.

## The commits

- `a5a83f424c`: the orientation's text in `revival-changes.md`, with its lines of `sources.md`.
- `335b4c98f1`: the other parts, with their lines of `sources.md`.

The orientation's judge asked for the correction of `SKILL.md` in the same commit as the orientation. Your task asks for two commits, so it is in the second. Push both together.

## The sentences changed

**`SKILL.md`, "Fortress as a language"**
- The text said that both paths answer `false` for `x = 0.1` at an `RR32`. They answer `true`. New: "For example, `x = 0.1` is `true` for `x: RR32 = 0.1`." (F-599)

**`compiler.md`**
- "What the two paths share": the text did not say which declarations a compiled call chooses among. New: "It chooses among the declarations that the calling component declares or imports: functions and functional methods, generic ones too (F-444)."
- "What the compiled path cannot compile yet": the list of refused type assumptions lacked one form. New end of its third bullet: "or the bound of `r`'s type variable does". (R-818)
- "The runtime": the class loader refuses an instance at such a size whether or not its code uses the size. New: "It also refuses an instance at a size that cannot be computed, such as a power at a negative exponent." (F-140)
- "Running", a new bullet: "To step with a debugger into the check that refuses an expression, use `-debug checker` in the same way. The checker then checks each such expression twice more. Nested refusals multiply the compile's time." (`STypeChecker.scala:572`)
- "Traps of the compiled path": the text said that the checker refuses `c = 0` at an `RR32`. New: "For `RR32` values `c` and `d`, `c = 0` and `c = d` compile, and overflow the stack when they run (ledger R-528)." The workaround stays.
- The same section: two bullets are cut, because both programs now run.
  - One was on a `typecase` name above the selector's type. (F-639)
  - The other was on a tuple passed at `Any`. (F-636)
- "The checker's gaps", "Inference": three sentences are cut. They said that a later compile over a DSL grammar fails, which is repaired. (R-1468)
- "The checker's time": the time was far too low for a run beside the suites. New: "about 80 to 240 seconds, and 500 to 760 beside the gate's suites". (F-240, and the review of climb batch 44)

**`interpreter.md`**
- "How walk evaluates a program": the text called `a = 0` wrong for a zero `NN32` held at `Any`. Its answer, `true`, is right. New: "For `a: Any` that holds a zero `NN32`, `a SEQV 0` is `true`, where the rules' answer is `false` (ledger R-1016). `=` compares two of the library's numbers by value. It departs only where the numeral rounds, as `a = 0.1` for the `RR32` nearest 0.1, or at a program's own number type. To call as the rules do, give each operand its number type."
- "What walk checks", functions of different lengths: the check also reaches a function with no parameters. New: "one with one parameter and one with none or more", and "The tuple of no parameters is `()`." (F-27)
- The same section, varargs methods. New: "It loads that method also beside an inherited `m(x: Any)` and `m(a: ZZ32, b: ZZ32)` together, whose overlap the method covers." (`DottedVarargsMethodChoiceWalk.fss`)
- The same section, pairs with a varargs parameter: two bullets are now one. The text said that walk does not order these pairs. It now says that walk reads a varargs declaration at its expansions, with an example that loads and one that is refused. (F-641)
- The same section, `override`. New: "Walk also refuses an `override` whose return type is no subtype of that of a declaration that it overrides, where both write one." The list of library edits that stop every program names this case too. (F-147)
- "The model program": the text asked for a new folder after each change of the library or the compiler. The answer is right without one. New: "After you change the library or the compiler, the `link` of each check makes again the library components that changed. The answer is right, but the check takes longer. For a time to compare, give the script a new `<work-dir>` whose parent holds no `onelib-jars`." (F-589, F-449)

**`library.md`, "Designing a change"**
- The text said that a `where` clause does not count in the export check. New: "Its `where` clause counts too." and "Give a trait or object the component's `where` clauses too, its own and those of its `extends` entries (F-612)."
- A new bullet, which the orientation's admission sends here: "If a two-argument operation has its only body in a trait, its first argument is never converted. The trait is not the type to convert to. If the first argument must convert, declare the operation in each type, as each integer type declares its own `DIVREM` (F-421)."

**`tests-writing.md`, "A test program"**
- The text said that `assert` compares by `SEQV` where a type gives no `=`. New: "Otherwise they compare two of the library's numbers by their exact values, and any other two values by `SEQV`". (F-622, F-280)

**`tests-running.md`**
- The list of what no suite checks now excepts "the apis that `TreeReadBackJUTest` reads back". (F-590)
- The script's removal of cache entries is no longer given as the reason that a link test and its run test pass in one call. (F-589)

**`sources.md`**
- Three lines name F-589 in place of F-17, which was merged into it.
- The two lines on R-1468 are cut or shortened.
- The older lines on R-1070 stay as history. A new line supersedes them.

| File | Bytes before | Bytes after |
|---|---|---|
| `SKILL.md` | 28,271 | 28,239 |
| `compiler.md` | 57,524 | 57,063 |
| `interpreter.md` | 36,438 | 37,625 |
| `library.md` | 14,663 | 15,053 |
| `revival-changes.md` | 23,318 | 23,965 |
| `tests-writing.md` | 17,204 | 17,281 |
| `tests-running.md` | 13,320 | 13,372 |

## The orientation's sections

- **Installed word for word:** the opening, "Dispatch and overloading", "Traits and objects", "Numbers" and "Reductions and comprehensions". They correct all the false sentences that the data names in `revival-changes.md`.
- **Unchanged by the update:** "Static parameters, `where` clauses and sizes" and "Implementation limits".
- **Held:** none.
- **Lint:** three hits stay in this file, at lines 24, 93 and 129. Two are long sentences, and one opens with "So". I kept them because the task asks for the text word for word. The lint finds nothing in the other changed files.

## Lines of the data that changed nothing

- `revival-changes.md`, "A value typed `Any` or `Number` has no known type": the sentence is true. It leaves out a type parameter.
- `compiler.md`, on a function's own `where` variable: the sentence is true. The data's additions are walls of rows, listed below.
- The new note on a field's four rules: the orientation's admission declined it.
- The curator's changed decisions: the sentence in `SKILL.md` was the only one outside `revival-changes.md` that rested on the old words.

I found a place for every line of the data.

## Decisions not taken

- **The three lint hits.** The judge offers new wordings for them. The alternative is to install those words, which no check has read.
- **A type parameter as "no known type".** The judge gives the words. The alternative is to add them now.
- **An accessor's type must fit its field's.** The admission calls this a matter of one area, but names no section for it. The alternative is a bullet in `compiler.md`, "The checker's gaps". (F-606)
- **An argument of a varargs parameter takes its default.** The admission sends this to `library.md`, but the orientation now states it. The alternative is one sentence in `library.md` for `format`.

## For the coordinator

- **Rows without a sentence in the skill, for a planned fix:**
  - R-1725, R-1742, R-1743 and R-1212.
  - Of the rows of wrong compiled answers in F-443: R-1726, R-1729, R-1740 and R-1741.
- **A workaround is back.** The installed text tells the worker to write the static argument for R-1008. An earlier change cut that advice under P-180. Decide whether it stays.
- **A fault of the data.** It says that a compiled call chooses among every component that the program links. F-444 says those that the calling component imports, and I wrote that.
- **The quiz.** The judge asks for cases 4 and 14 once more with a fresh reader. The changed `key.md` and `questions.md` are not committed.
- **Points about how agents work**, which I left:
  - closing a row whose test is a unit-test class;
  - the switch for the checker's kept answers;
  - the log of what a command reads;
  - `-Dfortress.autohome`;
  - `ComponentStoreJUTest` writing into the tree's caches;
  - the class check in `gate.md`;
  - citing a line at a branch's own commit;
  - what to run after a mend on the merged tree.
- **Another skill's sentences.** I searched the other skills only for the count stage's time and for F-17, and found nothing false.
---
session 0f462e41-6e63-432b-a60f-0568a490cd23 turns 123 cache writes 258812 reads 4095436 output 38209 labels {'ephemeral_1h_input_tokens': 258772, 'ephemeral_5m_input_tokens': 0}
