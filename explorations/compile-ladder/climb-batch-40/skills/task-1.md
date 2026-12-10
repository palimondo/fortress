<!-- The record-landing workflow's task for the skill writer after a landing: install the sections of the revival part that the orientation judge accepts, and bring the rest of the fortress-repo skill in line with the landing, from the landing's own list of the skill sentences that it made false; skills.sh appends the landing's data. -->

# The skill writer's task after a landing

A climb batch has landed on `main`. The record-landing workflow brought the record in line with it, landed the record's commits, and ran the orientation update. The landing made some sentences of the `fortress-repo` skill false. The data at the end of this task lists them, from the landed files, and says what the orientation update judged. Bring the skill in line with the landing.

No coordinator reads this task before you, and none rules between your steps. The data is copied from the landed files. A cold read of your commits follows, and you fix its flags in a second task.

## What to do

1. **Install the orientation's sections.** If the data says that the orientation's judge ran, read its `judgement.md`. Copy each section that it judges "install" from its `orientation.md` into `references/revival-changes.md`, word for word, in place of the section that it rewrites. A section that it holds keeps its old text. Add the lines of its `sources-mapping.md` for the installed sections to the skill's `references/sources.md`. Change nothing else in `revival-changes.md`.
2. **Bring each false sentence in line.** For each sentence that the data names, by its part and line or by its section:
   - Read the entry or the row that grounds the new truth before you touch the sentence: `explorations/coordinator/tools/facts-extract.sh 'F-312'` prints one entry; `git grep -n '^| 890 ' -- explorations/fortress-gap-ledger.md` finds a row.
   - Find the sentence by its words. A line number in the data can be off by a few lines.
   - Change it by the fewest words that make it true, as the entry or the row states it. Check a claim about the code against the code before you write it. In `references/revival-changes.md`, the new words bring in no claim that the orientation's admission test would not admit (`explorations/coordinator/tools/orientation/admission.md`, its three homes): cut the false words there. A true claim whose home is one area's part goes into that part, at the section that the admission names, unless the part states it already; one whose home is a row goes into no part, as the next point says.
   - If the data names a trap or a wall of a row that the part has no sentence for, add no sentence: name the row in your report, for the coordinator, who plans its fix (P-180: a defect is fixed, not taught as a workaround).
   - If a line names a term that the skill does not define, define it where the skill first uses it, in a few words, only if a worker needs it to act. If the skill does not use the term, change nothing.
   - If the sentence is already true, change nothing, and say so in your report.
3. **The changed decisions.** For each change of the curator's decisions in the data, search the skill for a sentence that rests on the old words (`git grep`). If one does, bring it in line by the fewest words. If none does, change nothing.
4. **The scope.** Edit only the `fortress-repo` skill. Change a rule's meaning only where the landing changed the tree. Add no rule that the data does not ground. A sentence of another skill that the landing made false, or that your change makes disagree, goes into your report, for the coordinator. So does a point of the data that is about how agents work rather than about the tree, such as a wait or a reading rule.

## Committing

Run `python3 explorations/coordinator/tools/skills-lint.py` on the files you changed before each commit. Commit by named paths, as your standing brief says: one commit for `revival-changes.md` and its lines of `sources.md`, if you installed a section, and one for the other parts and their lines of `sources.md`. Open each subject with "fortress-repo:" and name the batch's landing. Do not push: the workflow pushes.

## Your report

A page worker shows each of your changes to the curator, with its reason, from your report. So give each change's reason in plain words: what the text said that was wrong, and what it now says. Name no task item, flag or ruling by its number. Then, in your standing brief's order:

- the commits, with their hashes;
- each sentence changed: its file and section, its new text, and the entry or row that grounds it;
- each section installed from the orientation, and each held one left as it was;
- each line of the data where the sentence was already true, and each that you could not place;
- each point where the record left you a choice, and each decision not taken, with its alternatives;
- each point for the coordinator: another skill's sentence, a point about how agents work, a fault of the data.

## This landing's data

Climb batch 40. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-40/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-40/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- C80 to C84, for the skill writer: `interpreter.md:154`, false since R-1388's fix; `interpreter.md:172`, `records.md:33` and `cloud-container`'s `machine.md`, from the walk-check-time probe; the review's new traps.
- C103, boot note: this record-landing done; the skill update and run 2's amendment due; item 634 with item 103 for him. Held list: the routing writer did not read it.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C80 | home: `.claude/skills/fortress-repo/references/interpreter.md:154` | kind: made false | weight: high | ground: "The compiled path under the one library still gives the object's name (ledger R-1388).": R-1388 closed as FIXED (`3a681df65`): compiled, a string's ilk is `String` and a `QQ` value's `QQ`, as walk's (`one_library_tests/ObjectIlkAtTraitOneLibrary`; F-123); the review, Part 3, 1 | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C81 | home: `.claude/skills/fortress-repo/references/records.md:33` | kind: a new note | weight: low | ground: a rule of work from the walk-check-time probe (`perf-probes/walk-check-time/REPORT.md`, section 7, "Rules for the skills", first, from "For FACTS", item 3): name with a timing the boot time (`uptime -s`) and the CPU's `cpu family` and `model` beside its model name and MHz, and compare a timing only with one from the same placement | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C82 | home: `.claude/skills/fortress-repo/references/interpreter.md:172` | kind: a new note | weight: low | ground: a rule of work from the same probe (section 7, "Rules for the skills", second): "If it is unset, the pool has half the CPUs" leaves a reader to take one busy core at `FORTRESS_THREADS=1`, where each quick program keeps about two busy, the JIT the second (C32) | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C83 | home: `.claude/skills/cloud-container/references/machine.md`, its part on timings across sessions | kind: a new note | weight: low | ground: the probe's "For FACTS", item 3: two VM placements that report one model name ran the count stage in 90.2 s and 131 s, the 2.30 GHz host in 70.6 to 72.0 s; a fact of the platform, which "What an entry is" puts in the `cloud-container` skill | the batch: not done | the curator's word: no | writer: none
- C84 | home: the skill writer's task, no passage | kind: a new note | weight: low | ground: the review, Part 3, "New traps, which go to the coordinator, not the skill": R-1427 and R-1429 (walk loads pairs that the Meet Rule refuses across the library, and their reach into C4's `×`), R-1428 (an applied function expression's untyped parameter), R-1426 (the `lazyInit` handler hiding the first error), F-479's two sizes; the coordinator decides whether any reaches a skill | the batch: not done | the curator's word: no | writer: none
- C85 | home: `explorations/coordinator/tools/mg-run.sh` | kind: stale | weight: high | ground: queue item 649 answered (P-30): each program timed against its own last run, owed before run 2's commit stage (the review, "The steps due", 7; the probe's section 6, the three one after another at one thread, each line with the host and the last landing's line); the review's process finding 3 (the summary lines name neither the program nor the host) goes with it; the review's Part 3 names the skill's two sentences that this change makes false then, for the skill writer at that change | the batch: not done | the curator's word: no, answered; the form is the worker's to recommend (P-30's history, 15:07Z) | writer: none
- C103 | home: `explorations/coordinator/BOOT.md` | kind: stale | weight: high | ground: the boot note of `444a184c68` says run 1's review running and run 2's base building; after this landing it names the record-landing done, the skill update and run 2's amendment due, and item 634 with item 103 for him | the batch: not done | the curator's word: no | writer: none
- C104 | home: a standing point on F-53's account of the count stage's red faults, for a consolidation | kind: a new note | weight: low | ground: F-53 "The count stage turns the gate red on three faults: ... a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records ..." describes a tool under `explorations/coordinator/tools/checker-count/`, which "What an entry is" homes in a skill; the brief limits the pass on F-53 to a skill pointer or an earlier gate's account (C1), so the coordinator decides whether a consolidation moves it | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/interpreter.md:172`: "If it is unset, the pool has half the CPUs" leaves a reader to take one busy core at `FORTRESS_THREADS=1`; F-?1 (C32) gives about two, the JIT's the second (C82).
- `.claude/skills/fortress-repo/references/interpreter.md:154`: "The compiled path under the one library still gives the object's name (ledger R-1388)." is false; F-344 now points to F-123 for the compiled path's names (C80).

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C25, P-30, cut only: ", raised from one minute when the Fable form of C5 joined C4 and the APL program" goes; decision unchanged. Ground: its history, the block of 2026-12-10 14:31Z, holds his words.
- C28, P-185, made false: "Walk and the compiled checker accept the same forms." becomes "Walk and the compiled checker are to accept the same forms."; decision unchanged. Ground: F-368 (walk refuses a matching whole list), R-1410 (the checker refuses the element type alone); his word of 2026-12-10T15:54:23Z.
- C31, P-88, made false: title "to the library's scalar-extension block" becomes "to the library"; body "the library's scalar-extension block, in `Library/FortressLibrary.fss`, serves them" becomes "the library serves them: its scalar-extension block, in `Library/FortressLibrary.fss`, and trait `Vector`'s own `+` and `-` with a number on its right"; decision unchanged. Ground: rung Y's `670f24f305`, `Library/FortressLibrary.fsi:1790-1791` (F-119).

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-40/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-40/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-40/orientation/sources-mapping.md` gives the provenance of what changed.
