I fixed the cold read's flags in one commit and did not push it. The lint is clean on all six files.

## What changed for a worker, and why

**`compiler.md`, the bullet on how a tuple becomes JVM values.**
- **What was wrong:** a worker could read "spread" as varargs, and could not tell what a "descriptor call", a "position" or a "flag" was.
- **What it says now:** code that flattens a tuple into JVM values calls `Flatten` (`runtimeSystem/Flatten.java`). A declaration whose only parameter is a tuple takes the tuple's elements as its JVM parameters. Every other place holds the tuple as one boxed object. Each call that builds a JVM descriptor passes the role of that place, such as `PARAMETERS`, `RESULT` or `FIELD`. For a new kind of place, pass a role, not a boolean parameter.
- **What I cut:** the sentence on the three kinds of older code that still decide without `Flatten`. It gave no action, and a rule to keep them in step would teach workers to live with an unfinished consolidation.

**`compiler.md`, the checker's refusal of an overloaded function passed as a value.**
- **What was wrong:** the example's `app2` and `hh` were not declared anywhere in the part. "Take" read as an instruction. No message was quoted, and the text did not say whether the refusal is a rule or a gap.
- **What it says now:** it gives `app2[\T, U\](f: T -> U)` and the two `hh` declarations. It says the refusal is the rule (P-181), quotes the start of the checker's message, and says walk does not check it. The fix is to write the static arguments, or to give the call an expected type that fixes them.
- **Checked in:** F-562, `ApplicationError.scala` and the test program.

**`gate.md`.**
- **Total time:** "about an hour" is now "an hour or more". The times of the steps add up to more than an hour.
- **New sentence:** step 7 passes a program whose `.test` file has `load_` keys if the compile refuses it and the compile's output meets every key. Checked in `judge.py:103-107`.

**`interpreter.md`, how walk chooses among overloads.**
- **What was wrong:** "one tuple parameter" read two ways, and "with their receivers" was unclear.
- **What it says now:**
  - Walk reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters.
  - For two dotted methods without static parameters of their own, it compares pairs: each method's receiver type, then its parameter types as one tuple. Checked in `atCall`.

**`interpreter.md`, the dispatch cache.**
- **What was wrong:** the opening clause was hard to parse, and "whose" could point to three things.
- **What it says now:** walk does not keep these choices, because the cache's key does not record their coercion. The first item says "that coercion's `where` clause" again, as the old text did.

**`tests-running.md`.**
- "The longest track" is now "It ends last". The onelibrary track starts late, so the two are not the same.

**`tests-writing.md`, the `XXX` test that asserts a correct refusal.**
- **What was wrong:** the glossary gave `XXX` a second meaning. A worker whose change turned such a test red would have promoted it and hidden a lost refusal.
- **What it says now:** the glossary has its first meaning only. A new item under "How `XXX` works" says:
  - Some `XXX` compile tests assert a correct refusal, as `XXXNatRangeChecker.test` does.
  - No ledger row of an unfixed defect names such a test.
  - If your change turns one red, your change lost the refusal: fix your change, and do not promote the test.

**`tests-writing.md`, the key of a refusal at load that step 7 also judges.**
- **What was wrong:** "If step 7 compiles the program" hid when the rule applies. `load_exception_matches` and its form were not explained, and the text gave no way to see the checker's message.
- **What it says now:**
  - Step 7 judges the key against the compile's output.
  - If the checker also refuses the program, write one regular expression that matches either message: `load_exception_matches=(?s).*(<walk's words>|<the checker's words>).*`.
  - Where the checker's message holds a line break, write `\\s+` in its place.
  - To see the checker's message, compile the program (`compiler.md`, "Running").

**`tests-writing.md`, the folders.**
- `compiler_tests/` now holds "most of" the team's `CompiledN` tests.
- Some of them, such as `Compiled10`, are in `one_library_tests/` and compile only against the one library.
- Any test file there, plain or `XXX`, can compile or link a program of another folder, but cannot run it. An `XXX` test of this form records a gap that the one library shows in that program.

**`sources.md`.** I updated its lines to match. One line records that the three kinds of older code were cut.

## The commit

- `f02f13489b` "fortress-repo: the cold read of climb batch 42b's landing".

## Each flag

- **`compiler.md`, the `Flatten` bullet (three flags):** fixed by the restatement above. I deleted the older-code sentence as a limit taught to workers. No ledger row holds that limit.
- **`compiler.md`, the inference bullet (three flags):** fixed, with the example's declarations, the message, the rule's status and walk. The second remedy, an expected type, comes from the test's `fixedByExpected`.
- **`gate.md`, total time:** fixed.
- **`gate.md`, a program whose `.test` file alone changed:** left. The sentence already says that only a change to the `.fss` file counts. The proposed way to try such a program anyway would be a workaround.
- **`interpreter.md`, all four flags:** fixed.
- **`tests-running.md`, the longest track:** fixed with "ends last". I kept the sentence because it explains the suite's total time.
- **`tests-writing.md`, the refusal-kind `XXX` test:** fixed by the move and the action above.
- **`tests-writing.md`, the step 7 key (four flags):** fixed. To answer "under both libraries", I added how step 7 judges the key to `gate.md`, and the step-7 sentence in `tests-writing.md` now points there. A program joins the list under whichever library it passes, so one key that matches either message is enough.
- **`tests-writing.md`, the `CompiledN` tests:** fixed. The same fix also changes the `compiler_tests/` bullet, which the new text would otherwise contradict.
- **`tests-writing.md`, a test that names a program of another folder:** fixed. The record (F-566) says any test file there can do this, not only an `XXX` test.

## Decisions not taken

- **The refusal-kind `XXX` tests.** I taught the worker how to tell them apart and what to do. The other choice is to rename them, for example by dropping the `XXX` prefix from tests that assert a correct refusal. That changes the tree, so it is the coordinator's call.

## Points for the coordinator

- **The three kinds of code that do not call `Flatten`:**
  - the callee's binding (`CodeGen.addParams`) and its count of parameters (`generateFunctionalBody`);
  - the dispatch method's arm conditions (`OverloadSet.java:1557`, `:1569`);
  - a call's tuple-typed argument (`evalArg`).

  No ledger row holds them. They need a row, or a step that moves them onto `Flatten`.
- **Step 7 and the `.test` file.** Step 7 does not try a program whose `.test` file alone changed (`run.sh:48-54`). This is probably a defect of the tool, and no row holds it.
- **The refusal-kind `XXX` tests**, as under "Decisions not taken".
- **The checker's message.** It ends "and the call writes them" (`ApplicationError.scala:206`). This reads as the opposite of what it means, so it may need its own row.
---
session 0b37e419-b226-4134-8b98-f5c52afb81c7 turns 29 cache writes 38956 reads 2421452 output 16234 labels {'ephemeral_1h_input_tokens': 38924, 'ephemeral_5m_input_tokens': 0}
