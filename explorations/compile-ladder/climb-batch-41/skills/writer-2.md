I fixed the cold read's flags in one commit, `b67c6976e1`. I left one flag as it was and added no workaround for any defect. The lint finds no hit, and I did not push.

## What a worker would have done wrong, and what the text says now

- **Compiled dispatch (`compiler.md`, "Dispatch"):** A worker would have read that only the odd overload is left out. The code drops the dispatch for the whole name if even one inherited overload of it is one of three kinds. My first text was wrong on this. The text now says so and defines each of the three kinds:
  - an overload with static parameters of its own;
  - an operator whose name is an `opr` static parameter of its trait or object;
  - an overload whose parameter types name a static parameter that the compiled type does not declare, read after the supertrait's static arguments are put in.

  The trap in "Traps of the compiled path" now points to the three kinds and says that the call gives no error. It no longer reads "does not dispatch every overload", which could be read as "dispatches none".
- **The length of a parallel `for` (`compiler.md` and `tests-writing.md`):** "The grain knob" did not say what the setting is, and "one longer" could be read as 17 or 18 elements. Both parts now say that the environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs in index order, 16 where unset. A test of parallelism needs at least 17 elements on the one library and at least 18 on the compiler's prelude. I checked these numbers in `LoopChunk.java`, `RangeInternals.fss:1389` and `CompilerLibrary.fss:357-366`.
- **The static-argument gap (`compiler.md`, the `where` gaps):** A worker could not build the case from the sentence. It now names a call of a generic functional method and gives the ledger row's example: `pick[\String\](b, "s")`.
- **The grammar refusal (`compiler.md`, "Inference"):** "A later JVM" was unclear. The text now says that a later compile, in a new process, reads the api from `analyzed_cache/` and refuses the form. So the first compile in a caches folder passes, and the next one fails.
- **The compiled microGPT check (`interpreter.md`):** Four problems are fixed:
  - The new paragraph cut "That last line" off from the `rc=` line it means. I moved the paragraph to the end of the section.
  - The paragraph gave no condition. It now runs only when the brief asks for it.
  - In the walk run's folder, it would have overwritten the walk verdicts, which have the same file names. It now says to give the script a folder of its own, and that it takes no `full`.
  - After an edit of the library or the compiler, the script would reuse the old compiled library. It now says to use a new folder whose parent holds no `onelib-jars`.
- **The summary's lines (`gate.md`):** The text now says which prefix goes before which script's lines: `# microgpt-walk ` before the lines of `mg-run.sh`, and `# microgpt-compiled ` before those of `mg-compiled.sh`.

## Each flag

| Flag (part, passage) | Confidence | What I did | Ground |
|---|---|---|---|
| `compiler.md`, "Dispatch", "dispatch method for it" | low | Fixed: "for that name" | `CodeGen.java:1773-1793` |
| `compiler.md`, "Dispatch", "leaves out these overloads" | medium | Fixed | Same code |
| `compiler.md`, "Dispatch", "parametric operator" | high | Fixed: defined in the bullet | `ParametricOperator.java:23` |
| `compiler.md`, "Dispatch", "the type's own" | medium | Fixed | `CodeGen.java:1786-1787` |
| `compiler.md`, "Dispatch" and its trap, what to write instead | medium | Left: it would teach a workaround for ledger row R-1464, for the coordinator | P-180 |
| `compiler.md`, the fork trap, what the setting is | high | Fixed | `LoopChunk.java:7`, `:19` |
| `compiler.md`, the fork trap, "one longer" | high | Fixed: 17 and 18 | The code above |
| `compiler.md`, the dispatch trap, "does not dispatch every" | high | Fixed | F-490 |
| `compiler.md`, the `where` gap | medium | Fixed: the row's example | Ledger R-1465 |
| `compiler.md`, "Inference", "a later JVM" | medium | Fixed | F-493, R-1468 |
| `gate.md`, "What it writes", the prefixes | low | Fixed | Climb batch 41's `summary.txt:169-181` |
| `interpreter.md`, "That last line" | high | Fixed: paragraph moved | — |
| `interpreter.md`, folder, `full` and time line | medium | Fixed | `mg-compiled.sh:27`, `:53-54` |
| `interpreter.md`, the compiled library reused | medium | Fixed | `mg-compiled.sh:108-119` |
| `interpreter.md`, no condition | low | Fixed | — |
| `revival-changes.md`, the deleted `[:b:c]` rule | low | Left, see below | The orientation's admission and judgement |
| `tests-writing.md`, what the setting is | high | Fixed | As in `compiler.md` |
| `tests-writing.md`, "parallel range" | low | Fixed: now a parallel `for` over a range | — |
| `tests-writing.md`, the prelude's number | low | Fixed: 18 stated | As in `compiler.md` |

The deleted `[:b:c]` rule is left out because its defect was walk's, not the team's. The orientation judged the rule to be Python's own default at a positive stride, so a model already expects it. The rule's home, if one is wanted, is `library.md`, "The curator's decisions on the library".

## Decisions not taken

- **The deleted `[:b:c]` rule:** I left it out. The alternatives are to restore the rule alone, without the defect, in `revival-changes.md`, or to add it to `library.md`.
- **What to write instead of the left-out overloads (R-1464) and the grammar refusal (R-1468):** I gave no way around them. The alternative is to state one, which P-180 rules out.

## For the coordinator

- R-1464 (a compiled call runs the less specific body) and R-1468 (the grammar refusal on the next compile) still need fixes in the code.
- The regression key's case 7 quotes the old `tests-writing.md` sentence on the parallel range. Bring that quotation in line with the new bullet.
---
session f365723c-deb8-42a0-bc1a-44242f331fc3 turns 32 cache writes 30976 reads 1850392 output 14215 labels {'ephemeral_1h_input_tokens': 30946, 'ephemeral_5m_input_tokens': 0}
