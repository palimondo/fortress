I brought the `fortress-repo` skill in line with climb batch 41's landing in two commits. I did not push. The lint finds no hit on any changed file.

## What changed, and why

- **`revival-changes.md`, "Implementation limits":** The skill said that walk counts `[:b:c]` from the wrong end and gives `"bd"` for `"abcdef"[:3:2]`. Walk now gives `"ac"`, and the ledger row for this defect is closed. The paragraph is removed. No sentence replaces it, because Python's slices already start at the left end when the stride is positive.
- **`compiler.md`, "What the two paths share", "Dispatch":** The skill said that a compiled class gets a dispatch method only for a name that its own type declares. Now the class also dispatches a more specific overload that a later supertrait brings, as walk does. Only three kinds of overload are still left out, and the text now lists them.
- **`compiler.md`, the "Traps of the compiled path" dispatch bullet:** It said "dispatches no overload". It now says "does not dispatch every overload".
- **`compiler.md`, the "Traps of the compiled path" bullet on forking:** It said that a compiled parallel `for` always runs its bodies at once. Now it does so only over a range longer than a setting, the grain knob, which is 16 where unset. On the compiler's prelude the range must be one element longer.
- **`compiler.md`, "The checker's gaps", the `where` bullet:** It said that the checker does not check a static argument against its bound at a top-level call. The checker now checks it. One gap stays: a bound that names a static parameter that the call writes no argument for.
- **`compiler.md`, "The checker's gaps", "Inference":** It said that the checker refuses the form that a DSL grammar expands to. The checker now accepts it. It still refuses the form when a later JVM reads the grammar's api back from `analyzed_cache/`.
- **`tests-writing.md`, "Names, comments, citations":** It said that only walk runs a range of 16 elements or fewer in order. The grain knob now applies on both paths.
- **`interpreter.md`, "The model program":** It said that microGPT runs only under walk, by hand, and never in the gate. The three quick checks now also compile and run on the one library. The sentence now says that the gate's steps do not run microGPT, and the walk check is named as such. A new paragraph says how to run the compiled check (`mg-compiled.sh`). It runs in the background and may first compile the one library, for up to about 8 minutes.
- **`gate.md`, "What it writes":** A landed summary can now also end with `# microgpt-compiled` lines. The landing's data gave this sentence no owed item, but the orientation judgement asked for it, and the landed `summary.txt` shows the lines.

## Commits

- `0bdc8aaf7d` fortress-repo: climb batch 41's landing, the orientation update installed (`revival-changes.md`, `sources.md`)
- `5648723171` fortress-repo: climb batch 41's landing, the sentences it made false (`compiler.md`, `tests-writing.md`, `interpreter.md`, `gate.md`, `sources.md`)

## Each sentence changed

- **`compiler.md`, "Dispatch".** New text: "If a later supertrait brings a more specific overload of an inherited name, the class gets a dispatch method for it. The method runs the more specific body, as walk does (F-490). The dispatch leaves out these overloads, and runs the less specific body (ledger R-1464):" Then a list of three:
  - an overload with static parameters of its own;
  - a parametric operator;
  - an overload whose domain names a static parameter other than the type's own.

  Ground: F-490. I checked the three cases against `CodeGen.java:1782-1787`.
- **`compiler.md`, the trap bullet on dispatch.** New text: "The compiled path does not dispatch every overload that comes through a later supertrait …". Ground: F-490.
- **`compiler.md`, the trap bullet on forking.** New text: "The grain knob, `FORTRESS_LOOP_CHUNK`, is 16 where unset. A compiled parallel `for` runs its bodies at once only over a range longer than the knob. On the prelude, the range must be one longer. Use such a range in a test of parallelism." Ground: F-506. I checked it against `Library/CompilerLibrary.fss:358-359`.
- **`compiler.md`, the `where` gaps.** New text: "at a top-level call, a static argument against a bound that names a static parameter with no argument written (ledger R-1465)." Ground: F-70.
- **`compiler.md`, "Inference".** New text: "The checker accepts that form also where a DSL grammar expands to it. It refuses it if a later JVM reads the grammar's api back from `analyzed_cache/`: '…' (ledger R-1468)." Ground: F-493.
- **`tests-writing.md`.** New text: "The grain knob, `FORTRESS_LOOP_CHUNK`, is 16 where unset. On both paths, a parallel range no longer than the knob, as `0#16`, runs its bodies in index order. A test of parallelism needs a longer range. For the compiler's prelude, see …". Ground: F-506. I checked it against `RangeInternals.fss:21-23` and `:1389`.
- **`interpreter.md`.** New text: "The gate's steps do not run microGPT. Check the model under walk when your brief asks for it: …". There is also the new paragraph on `mg-compiled.sh`. Ground: F-491, the script's header, and `gate/summary.txt:169-181`.
- **`gate.md`.** New text: "A landed summary can also end with `# microgpt-walk` and `# microgpt-compiled` lines. They are the `VERDICT:` and `rc=` lines of the microGPT checks (…), run on the landed tree. Add them only if your brief asks for those checks on the landed tree."

## Orientation sections

- **Installed:** "Implementation limits", word for word. The other six sections had no change. No section was held.
- **`sources.md`:** The mapping's line is now under "Climb batch 41's update, 2026-12-12".

## Already true or not placed

- None of the five changed decisions (P-84 and P-186 to P-189) had a sentence in the skill that rests on the old words. I changed nothing for them.
- The new traps (R-1464, R-1468 to R-1472, R-1474, R-1475) and the draws have no sentence in the skill. Two of them now appear inside sentences that I had to change: R-1464 in "Dispatch" and R-1468 in "Inference". I added no sentence for the others, as the task says. They are for the coordinator to plan a fix.

## Choices, and decisions not taken

- **R-1468 in "Inference":** I kept it as a narrowed refusal, because that is the fewest-words change that makes the sentence true. The other choice was to cut the sentence's last clause, so that the skill no longer teaches the cache defect.
- **`gate.md`:** I changed it on the judgement's word, although the data gave it no owed item. The other choice was to leave it for the coordinator.
- **The compiled check's procedure in `interpreter.md`:** This adds length. The other choice was the one sentence alone, which names no way to run the compiled check.

## For the coordinator

- The leftover worktrees and `/MethodClosure.java.orig` are boot-note housekeeping, not a skill matter.
- The orientation judgement's points still need a decision. These are:
  - **The two-value `assert`:** one clause in `tests-writing.md` would say which library types compare by their own `=`.
  - **The left-end rule for `[:b:c]`:** it is now in no part of the skill.
  - **The regression key:** `regression/key.md` is still uncommitted. Its case 7 quotes the old `tests-writing.md:144` sentence, so bring that quotation in line with the new bullet.
- No other skill has a sentence that this landing made false.
---
session f365723c-deb8-42a0-bc1a-44242f331fc3 turns 56 cache writes 84235 reads 2970749 output 21032 labels {'ephemeral_1h_input_tokens': 84165, 'ephemeral_5m_input_tokens': 0}
