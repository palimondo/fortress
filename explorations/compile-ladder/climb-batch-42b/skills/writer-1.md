I brought the `fortress-repo` skill in line with climb batch 42b's landing in one commit. I did not push it. The orientation update had nothing to install, so there is no second commit.

## Commits

- `6d5420b28a` "fortress-repo: climb batch 42b's landing: the parts brought in line". It changes `compiler.md`, `tests-writing.md`, `tests-running.md`, `interpreter.md`, `gate.md` and `sources.md`. The lint passes on all six files.

## Each change and its reason

**`compiler.md`, "The compiler's prelude, until the switch-over"**
- The paragraph said the prelude swaps the spellings of the saturating and wrapping operators, and pointed to the list's last item. The prelude no longer swaps them. I cut those two sentences. The rule of the paragraph stands. Grounds: F-569, and `CompilerBuiltin.fss:586-598` and `:671-683`, which I read.
- The list's last item said the prelude's box operators wrap, its dot operators saturate, and it has no `DOTTIMES`. All three are now false: box saturates, dot wraps, and `BOXTIMES` and `DOTTIMES` exist. I cut the item. Grounds: F-569; ledger row R-348 is closed.

**`compiler.md`, "What the code generator does"**
- The part had no rule for tuple spreading. New bullet: "One run-time function, `runtimeSystem/Flatten`, decides how a tuple is spread into JVM values. Each descriptor call names its position's role, a value of `Flatten.Role`. Give a new position a role, not a flag. Three older kinds of site still test the syntax tree to spread a lone tuple parameter. They are the callee's binding and count, the dispatch method's arm conditions, and a call's tuple-typed argument." Grounds: F-561; `Flatten.java:22`.

**`compiler.md`, "The checker's gaps", "Inference:"**
- The checker's new refusal had no text. Added: "Take an overloaded function value at a parameter type such as `f: T -> U`, which holds a static parameter but is not one. If the value fits at more than one instance, the checker refuses the call. Write the static arguments, as `app2[\String, ZZ32\](hh)`." Grounds: F-562.

**`tests-writing.md`, the glossary entry for an `XXX` test**
- The entry said only that an `XXX` test records a defect. Some `XXX` tests hold a correct refusal. Added: "Some `XXX` tests hold a correct refusal instead, as `compiler_tests/XXXNatRangeChecker` does: they are green while their program is refused, and red if the refusal is lost." Grounds: F-48, F-140, and that test file.

**`tests-writing.md`, the refusal at load**
- The part did not say that step 7 of the gate also compiles such a program. Added: "If step 7 of the gate also compiles the program (`gate.md`), the key must match the checker's message too. Then use `load_exception_matches` with both messages, as `tests/ReturnRuleTupleInstanceRefused.test` does. If the checker's message breaks a line, write `\\s+` between those words." Grounds: that test file, and `judge.py:103-107` of the gate's tool for step 7.

**`tests-writing.md`, the bullet on `one_library_tests/`**
- The bullet did not say what else the folder now holds. Added: "The folder also holds the team's compiled tests moved there, such as `Compiled10`, which run only on the one library. An `XXX` test there can name a program of another folder, as `tests=../tests/X`. It compiles or links that program, but cannot run it." Grounds: F-565 and F-566. I checked `one_library_tests/Compiled10.test` and `XXXOneLibraryEmptyLoop.test`.

**`tests-writing.md`, "Writing an `XXX` test", the example**
- The example named `XXXBoxDotSpellingsRungW`, which is gone: it was promoted to a plain test. New example: `compiler_tests/XXXImportedTupleVariableCompiled.test` and `ImportedTupleVariableCompiledLink.test`. Grounds: ledger row R-1556; I read both files.

**`tests-running.md`, "The two suites"**
- The part said `ant testFast` takes about 11 minutes. Now: "about 13 to 19 minutes".
- The part said the compiler track is the longest. The onelibrary track is now the longest, so I moved "It is the longest track, so it sets the total time." to the onelibrary bullet.
- Grounds: section 6 of `explorations/reviews/batch-42b-review.md`.

**`interpreter.md`, how walk chooses among overloads**
- The part did not say how walk reads varargs, tuple and dotted-method declarations at a call. Added to the second way: "It reads a varargs parameter expanded to the call's arguments, and one tuple parameter as its elements. It compares two dotted methods without static parameters of their own with their receivers." Grounds: F-564; `OverloadedFunction.java:3517-3566`.

**`interpreter.md`, the dispatch cache**
- The part named one kind of choice that walk does not keep in its cache. There are two. It is now a list of the two choices whose coercion the cache's key does not hold:
  - a choice that asked a program's own type for its numeral coercion;
  - a choice that converted a tuple that holds a numeral.
- Grounds: `OverloadedFunction.java:3038` and `:3105`.

**`gate.md`**
- The opening said the gate takes about 30 minutes. Now: "about an hour". Grounds: this gate took 67.6 minutes, and run 1's took 55.
- The part said step 7 tries each program that changed since the base. The tool tries a program only where its source file changed. Now: "each program of `ProjectFortress/tests/` whose `.fss` file changed since the base". Grounds: `run.sh:48-54`.
- The part said step 7 takes about 8 minutes. Now: "about 30 to 40 minutes". Grounds: 36 minutes at this gate, and 29 at run 1.

**`sources.md`**
- Line 1422 named `SelfTypeFromClosureRun` under `compiler_tests/`. It now names `one_library_tests/SelfTypeFromClosureRun`. Grounds: F-565.
- I added a dated section with one source line for each change above.

## The orientation's sections

- The admission admitted no entry, so its judge did not run. No section was installed, and none was held.

## Sentences that were already true

- **The array literal in `compiler.md`'s list of constructs that the code generator cannot compile.** It is true. F-448 says the code generator has no case for an array literal, so these literals are only type-checked. `CodeGen` has no `forArrayElements`. F-380 is about the checker only, so the two do not conflict.
- **The changed decisions of the curator (P-188, P-189, P-73, P-38, P-197, P-163, P-184).** No sentence of the skill rests on their old words, so I changed nothing.
- **`sources.md:168`.** This is a dated record of 2026-10-08, and it stays.

## Choices and decisions not taken

- **The prelude's operators.** I cut the example sentences rather than rewriting them in the past tense. The other choice was a past-tense sentence such as "The saturating operators were such a piece." I cut them because a historical example tells a worker nothing to do.
- **The times.** I gave ranges from this gate and run 1, such as "13 to 19 minutes". The other choice was one figure from this gate alone, such as "about 18 minutes".
- **The `XXX` test that holds a correct refusal.** I stated it as a fact in the glossary, so that a worker does not "promote" such a test when it turns red. The other choice was to rename those tests, which is work on the tree. The coordinator may prefer that rename, by P-180, and then this sentence should go.

## Points for the coordinator

- **Bare test names in the record (`records.md`).** The record has a rule: a bare test name reads in the folder of the last path before it. No passage of the skill states this rule. It is a reading rule for the record, so I added nothing.
- **The byte oracle's rule (F-570 and F-354).** This is a rule of work with no passage in any skill, and the review left it to the coordinator.
- **Process findings 2 and 3.** These are about the planner's practice in the `coordinator` skill. One is about a section that gives no default for a refused declaration. The other is about a "Not" list that excludes `nativeHelpers/`.
- **Work owed outside the skill.**
  - `suite-compiled.tsv` still owes `tests/ReturnRuleTupleInstanceRefused.fss` under the one library.
  - `ledger.py` owes its `xxx-gone` check.
  - Reproducers are owed for F-561 and F-562.
- **A finding of my own.** The `.fss`-only rule of step 7 leaves a program out when only its `.test` file changed. That may be a defect of the tool rather than a rule to teach.
---
session 0b37e419-b226-4134-8b98-f5c52afb81c7 turns 59 cache writes 110155 reads 3705458 output 21713 labels {'ephemeral_1h_input_tokens': 110081, 'ephemeral_5m_input_tokens': 0}
