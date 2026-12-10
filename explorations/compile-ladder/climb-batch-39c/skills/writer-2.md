I fixed 32 of the cold read's 36 flags and left 4, in one commit: `662546d0a1`, "fortress-repo: the cold read of climb batch 39c's landing". The lint passes on every changed file, including the eight hits that the first task left in the installed orientation. Nothing is pushed.

## What a worker would have done wrong, and what the text says now
- **Tracked variables in an `atomic` block (`SKILL.md`):** a worker would have taken a block-local variable that a task inside the block names as untracked. Now: the compiled code tracks each mutable variable and each object `var` field that the block reads or writes. The one exception is a local declared inside the block that no closure, local function or task names.
- **A numeral coercion at a place of generic type (`compiler.md`, `library.md`):** a worker would have expected its output before the program's first line and its raise before `run()`. The two parts also disagreed on how many times it runs. Now both parts say:
  - Output and raise come before `run()` only for the static initializer.
  - At a place whose type names a type parameter, the coercion runs inside `run()`, the first time that the place is evaluated at each instantiation.
- **The transaction check (`compiler.md`, "The runtime"):** "exception" and "asks" read two ways. Now:
  - The generated code makes no call of `BaseTask.inATransaction()` for a local that nothing captures.
  - Such a local's access inside a block that does not enclose its declaration goes to the transaction. Any other access goes to the cell.
  - The call stays only outside an `atomic` block that names the local.
- **`RR64` conversion before the switch-over (`compiler.md`):** the item sat under a lead-in about numerals and sizes, which promised size departures that no longer exist. It is now an item of the prelude's own list. Its workaround is cut, because that list already gives `asRR64()`.
- **The checker's gaps (`compiler.md`):**
  - "No static argument is `Bottom`" now reads "`Bottom` is never a static argument, so `Box[\Bottom\]` lies in neither domain".
  - "Paths" no longer means both lines of inheritance and the two ways to run a program.
  - The test citations now have their file extensions.
- **Terms a worker could not look up (`interpreter.md`):**
  - `tryatomic` is defined from `Specification/basic/expressions/atomic.tex:45-48`.
  - `abort()` is defined from `interpreter/glue/prim/Thread.java`: it aborts the current transaction.
  - `ilkName` is defined as the name of the value's run-time type. The text now says that walk's `String` and `QQ` are the rule, and that the compiled path's object names are a defect (R-1388).
- **Other fixes in `interpreter.md`:**
  - The coercion tie now says "where the overloads apply only with coercion" and names a declaration, not a domain.
  - The count of `tryatomic` attempts is now an instruction.
  - R-387 and R-1384 are each cited at their own case.
  - R-1385 is now cited at walk's load, not at the exception.
  - The blank line before the next heading is back.
- **`revival-changes.md`:**
  - The eight lint hits are reworded with no change of meaning, as the flags proposed.
  - The second specification citation now starts with `Specification/`.
  - "If neither a rule here nor the record settles a case, explore it."
  - Conditional extension now says that the `where` clause binds no variable, as `compiler.md` and F-255 state. Without that, a worker would count an entry that the checker silently reads as unconditional.
  - The fold's limits are stated again in place of "within size limits", from F-339 and `IntegerLiteralFoldingVisitor.java`. A power folds only where the exponent is at most 4096 and the exponent times the base's bits is at most 65,536. `CHOOSE` folds only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits.

## Flags left
- **R-387 at the size case (`interpreter.md`):** the flag was wrong. Row 962 and R-387's notes put walk's `ZZ64` for a size of 2^31 or more in R-387.
- **"Instance" against "instantiation" in other passages:** the fix would touch sentences that this landing did not make false. One alternative is to make them uniform in a later consolidation. The other is to say once in `SKILL.md` that a generic declaration's "instance" is its instantiation.
- **What to write instead of a refused top-level function (`revival-changes.md` and `interpreter.md`):** the record does not settle a remedy, and the admission left one out. The alternatives are a curator's decision on the form to write, such as a functional method of the subtype, or no remedy.
- **What to do where `Specification/` and a paper still disagree:** the action would be a new sentence in the orientation. It would restate P-26, that the later decision wins, which the admission test is unlikely to admit. Its home is the core or the coordinator's queue.

## For the coordinator
- **Size:** `revival-changes.md` is now 19,350 characters, up from 18,942. The growth comes mostly from the fold's limits and from splitting sentences for the lint. The part is further over its budget.
- **Workarounds left in walk's list:** the list of walk's departures from "Numbers" in `interpreter.md` still teaches workarounds that no flag named. These are "Write the value at the declared type" (R-387), binding the numeral first (R-1016), and declaring the function at the parameter's arrow type (R-1083). Under P-180 they are candidates to cut.
- **R-1388** is the compiled path's `ilkName` defect. It is open, and its fix is due.
---
session 13b2463f-20e3-4fec-b2ed-2746d6f3350a turns 56 cache writes 55492 reads 4934549 output 22387 labels {'ephemeral_1h_input_tokens': 55440, 'ephemeral_5m_input_tokens': 0}
