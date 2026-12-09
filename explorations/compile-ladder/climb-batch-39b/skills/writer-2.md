I fixed 11 of the cold read's 17 flags and left 6. The skills lint is clean, and nothing is pushed. One flag needed a walk run, which the sandbox would not allow without approval, so I left it.

## Commit

- `01910ba149` "fortress-repo: the cold read of climb batch 39b's landing". I amended it once, before any push, to change one word ("runs" became "accepts").

## What changed, and why

- **`compiler.md`, the refused `typecase` clause (R-1081):**
  - **Before:** it stood in the list of numeral and size departures, although it is about neither. It also told the worker to delete the clause, so a worker could not tell what a test should assert.
  - **Now:** it is a trap of its own. It says that walk accepts the clause and that the rules do not settle which path is right. The row is contested and says the same. I cut "Delete such a clause", because it is a workaround.
- **`interpreter.md`, R-705:**
  - **Before:** "by the expected type of a call's argument" left a worker unsure whether a typed binding fixes the static argument.
  - **Now:** "Walk fixes no static argument by the parameter type of an enclosing call". Ground: F-459 and the row.
- **`interpreter.md`, R-1359:**
  - **Before:** a worker could not tell which instance of the generic declaration the defect concerns.
  - **Now:** the sentence says "the call's instance of a generic declaration". To fit the length rule, I wrote "walk stops, 'Ambiguous coercion', where".
- **`records.md`, citing entries in a row:**
  - **Before:** the rule stood only in the steps to add a row. A worker who adds a note or rewrites a row would not see it, and "each decision that it needs" read two ways.
  - **Now:** one rule stands before "To add a row": "In a row, its notes included, cite no FACTS or POSITIONS entry. Where a row rests on a decision of the curator, state the decision in words."
- **`revival-changes.md`, the opening:**
  - **Before:** "not a decision" could attach to the wrong words. "row" was used before its definition. "Write its test" read as an order to test every F-N defect that the worker meets.
  - **Now:** "When you cite it, cite the code or a test that shows it, not a POSITIONS entry." The first use says "ledger row". The test rule reads "When you test such a defect, write the test as for a row".
- **`revival-changes.md`, "Traits and objects":**
  - **Before:** the P-60 heading was a coined phrase, and the P-147 sentence could be parsed two ways.
  - **Now:** "A `comprises` clause lists types that hold every value of the trait (P-60)", and "Bodies define an inherited abstract method where their parameter types lie at or below the method's and together cover them (P-147)". The meaning is the same, and the text is shorter.
- **`revival-changes.md`, "Numbers", `=`:**
  - **Before:** the pairs that compare through a coercion could be read two ways.
  - **Now:** "A `ZZ32` and a `ZZ64` are such a pair, and so are a `ZZ32` and an `RR64`."
- **`revival-changes.md`, R-1008:**
  - **Before:** a worker who copied the example as a top-level function would see no overflow.
  - **Now:** "For an object's method `meth(): RR64 = …`". The row's example is a method.

## Flags left

- **Restoring "write the static argument there" (R-1008), the one high flag.** It is R-1008's workaround, which this landing cut on purpose. The row still records it.
- **"stops the load" (R-1008), with its message.** I tried a walk run to get the message, but the sandbox wanted approval for the command and I could not run it. I did not guess the message. The next round can run a top-level variable `t: RR64 = SUM[j <- 0#4] huge(j)` under walk and put in the message that it prints.
- **The rule for a radix-point numeral that rounds to infinity at an untyped place.** Both paths now refuse it, but saying so in `revival-changes.md` needs evidence that models get it wrong, and the orientation's admission test asks for that evidence. If it is admitted, its place is "Numbers", the paragraph that begins "Elsewhere a numeral takes its default".
- **Why the `o[\T\]` pair is valid (P-152).** The part is already over its size budget. A misreading leads to a refusal with a message, as the orientation's judge also found.
- **The worked example `3.125` for `n`, `m`, `r` and `v`.** It was cut for size, and `library.md` gives the form.
- **Citing a FACTS entry for an untagged sentence.** Allowing it would change what the rule means.

## Decisions not taken

- **Citing an untagged sentence:** either keep "the code or a test", or also allow a FACTS entry, as `SKILL.md`'s "Cite a source" rule does.
- **R-1041:** carried over from the first task. Either keep "the rules do not settle which is right", or adopt F-373's reading that the specification gives `LabelException`.

## For the coordinator

- **Defects that need a fix, not a workaround:** R-1008 and R-1081. R-1081 is contested, so the curator decides whether the checker's refusal is right.
- **The walk run for "stops the load":** the next round needs Bash approval to run walk, so that it can quote the real message.
- **The infinity rule at an untyped place:** take it to the next consolidation of the orientation.
---
session 687d891f-270d-49c6-b1e2-3b9f992222f7 turns 33 cache writes 27694 reads 2373103 output 12562 labels {'ephemeral_1h_input_tokens': 27658, 'ephemeral_5m_input_tokens': 0}
