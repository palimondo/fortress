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

Climb batch 41. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-41/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-41/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- C149 to C156: skill lines false since the landing, for the skill writer (`compiler.md:23`, `:147`, `:165`, `:178`, `:179`; `tests-writing.md:144`; `revival-changes.md:124`; `interpreter.md:179`); C157, the new traps.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C149 | home: .claude/skills/fortress-repo/references/compiler.md:23 | kind: made false | weight: high | ground: "But the class gets a dispatch method only for a name that its own type declares. If a later supertrait brings a more specific overload of an inherited name, the compiled path runs the less specific body." is false since K (`c731a53553`; F-490; R-1457 closed); the case that stays is R-1464, a subtrait's narrowed generic dotted method (review, Part 3, item 1) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C150 | home: .claude/skills/fortress-repo/references/compiler.md:165 | kind: made false | weight: high | ground: "The compiled path dispatches no overload that comes through a later supertrait" is false since K but for R-1464's case (F-490; review, Part 3, item 2) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C151 | home: .claude/skills/fortress-repo/references/compiler.md:147 | kind: made false | weight: high | ground: its last sentence, "A compiled parallel `for` runs its bodies at once: use it in a test of parallelism", holds since G only for a range longer than the grain knob, 16 where unset, and on the prelude longer than 17 (F-506; `compiler_tests/RuntimeOwnOperationsCompiled.fss:41` respelled to `0#40`; review, Part 3, item 3) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C152 | home: .claude/skills/fortress-repo/references/compiler.md:178 | kind: made false | weight: high | ground: "a static argument written at a top-level call, against its parameter's bound (ledger R-470)" is false since C (R-470 closed; F-70) but for a bound that names a static parameter that the call does not write (R-1465; review, Part 3, item 4) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C153 | home: .claude/skills/fortress-repo/references/compiler.md:179 | kind: made false | weight: high | ground: "Where a DSL grammar expands to that form, the checker refuses it: 'Could not determine all parameter types of function expression.' (ledger R-1441)" is false since A (R-1441 closed; F-493); whether to teach R-1468, the gap's parentheses lost through the analyzed cache, is the writer's to list (review, Part 3, item 5) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C154 | home: .claude/skills/fortress-repo/references/tests-writing.md:144 | kind: made false | weight: high | ground: "Under walk, a parallel range of sixteen elements or fewer, as `0#16`, runs its bodies in index order ... For the compiled path, see `compiler.md`": now the grain knob on both paths, 16 where unset, up to 17 elements on the prelude (F-506; review, Part 3, item 6) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C155 | home: .claude/skills/fortress-repo/references/revival-changes.md:124 | kind: made false | weight: high | ground: "**Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.**" teaches a defect whose row G closed (`47804212c`; `tests/SubscriptImplicitStridedRange.fss`; review, Part 3, item 7) | the batch: not done; on the record's list | the curator's word: no | writer: none
- C156 | home: .claude/skills/fortress-repo/references/interpreter.md:179 | kind: made false | weight: high | ground: "MicroGPT runs only under walk, by hand, never in the gate." is false since this landing: the three quick checks compile and run on the one library, and the commit stage runs them under walk and then compiled (`tools/mg-run.sh`, `tools/mg-compiled.sh`; `gate/summary.txt:169-181`; F-491; review, Part 1, finding 12, and Part 3, item 8) | the batch: not done; missing from the record's list | the curator's word: no | writer: none
- C157 | home: the skill writer's list of new traps | kind: a new note | weight: low | ground: the review's new traps, which go to the coordinator and not the skill as they stand: R-1464 (a narrowed generic dotted method not dispatched compiled), R-1468 (a gap's parentheses lost through the analyzed cache), R-1469 (walk's and the compiled path's draws differ), R-1470 (a static parameter named `Self` takes no bound), R-1471 (a draw in a retried `atomic` block draws again), R-1472 (`CMP` of a bounded and a left range compiled), R-1474 (a wide strided range's members overflow under walk), R-1475 (a nested later arm's task class per copy); the knob and the draws are new material that no passage holds (review, Part 3) | the batch: not done | the curator's word: no | writer: none
- C175 | home: the boot note, housekeeping | kind: a new note | weight: low | ground: review, Part 4, "Housekeeping": the worktrees of section 9 (the 40b rung's, its demo output removed first; the four probe trees of 11 December; the unboxing slices' four once merged; `fortress-skills-1207`), `/MethodClosure.java.orig`, which a person removes, and the bounds probe's tree once it reports | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/interpreter.md:179`: "MicroGPT runs only under walk, by hand, never in the gate." False by F-491: the gate's compiled check runs the three quick checks compiled. (Also the review's finding 12.)
- `.claude/skills/fortress-repo/references/revival-changes.md:124`: "**Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.** ... Walk gives `"bd"` on an array, a list or a string." False by F-91: `narrowToRange` completes `[:b:c]` as `l:b:c` from the axis's left end.
- `.claude/skills/fortress-repo/references/compiler.md:178`: "a static argument written at a top-level call, against its parameter's bound (ledger R-470)", listed among what the checker does not check. In conflict with F-70: the compiled checker checks it, but for R-1465's case. The cold reader found it.
- `.claude/skills/fortress-repo/references/compiler.md:23`: "But the class gets a dispatch method only for a name that its own type decl[ares] ...", and `:165`: "The compiled path dispatches no overload that comes through a later supertrait". In conflict with F-490 and F-455. The cold reader found it.
- `.claude/skills/fortress-repo/references/compiler.md:179`: "Where a DSL grammar expands to that form, the checker refuses it: 'Could not determine all parameter types of function expression.' (ledger R-1441)." In conflict with F-58 and F-493: the checker accepts the form as the grammar expands it, but for a gap read back from the analyzed cache (R-1468). The cold reader found it.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C41, P-84: "runs as a scratch prototype and is no faster than the `double[]` store chosen in `PrimitiveArray`'s field (F-497)" becomes "is prototyped and measured (F-497)"; decision unchanged. Ground: F-497's one-thread scope.
- C54, P-186, made false: "covers" becomes "covered"; decision unchanged. Ground: G (`47804212ca`; F-506).
- C55, P-187, made false: "has" becomes "had", "(`Library/FortressLibrary.fss:4839`)" cut; decision unchanged. Ground: P (`7bb4fe9fc9`; F-505).
- C56, C42, P-188, made false: "spells" becomes "spelled"; "`CONVERSE` is the team's later word: " cut (P-26); decision unchanged. Ground: P (`7bb4fe9fc9`).
- C43, P-189, cut only: "`SQCAP` is the team's later word: the" becomes "The" (P-26); decision unchanged.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-41/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-41/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-41/orientation/sources-mapping.md` gives the provenance of what changed.
