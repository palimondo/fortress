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

Climb batch 40b. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-40b/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-40b/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- C100 to C105, for the skill writer: `compiler.md:88` (R-1300), `interpreter.md:45` (R-1384), `:75` (W1's forms), `:90` (R-1385), `revival-changes.md:19` (R-1425 alone), `:122` (R-1428).

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C100 | home: `.claude/skills/fortress-repo/references/compiler.md:88` | kind: made false | weight: high, "Where an object extends a generic trait at a tuple or an arrow type, as `object O extends Holder[\(String, ZZ32)\]`, a call of an overloaded function can die at run time with `IllegalMonitorStateException`. It dies where a generic declaration takes its static argument from that trait, as `probe(O, ("a", 1))` does ... (ledger R-1300)." is false since rung D: such a dispatch runs (F-268; R-1300 fixed, `9c7b8e514`), and an RTTI's first error reaches the program with its own class (F-481); the review's Part 3, item 4, found no such sentence, by a grep that missed this one (C107) | ground: cites.md, "The fortress-repo skill's passages"; rows.md, row 1300; entries.md, F-268 and F-481 | the batch: not done | the curator's word: no | writer: none
- C101 | home: `.claude/skills/fortress-repo/references/interpreter.md:45` | kind: made false | weight: high, "A numeral body converts, except in a function expression: `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (ledger R-1384)." is false since W2 (`6c678da92d`): walk converts a function expression's numeral body at its declared return type (F-341; `tests/NumeralAtFnExprReturnWalk.fss`); the review's Part 3, item 1 | ground: rows.md, row 1384; entries.md, F-341 | the batch: not done | the curator's word: no | writer: none
- C102 | home: `.claude/skills/fortress-repo/references/interpreter.md:75` | kind: made false | weight: high, the pairs that walk keeps on the team's check, "a pair that is neither two generic declarations, nor a generic one beside a plain one, nor a generic function beside a generic trait's or object's functional method that has no static parameters of its own", leave out the two forms that W1 reads on declared domains since `e2a8727730`: two generic traits' functional methods (R-1424 fixed) and a declaration without static parameters beside a generic trait's functional method (the skeptic's `c93ef18fec`) (F-486, moving to F-252 by C47); on no list of the review | ground: rows.md, row 1424; entries.md, F-486; `RECORD.md`, "Revival changes", W1 | the batch: not done | the curator's word: no | writer: none
- C103 | home: `.claude/skills/fortress-repo/references/interpreter.md:90` | kind: made false | weight: high, "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function." is false since W1: walk refuses such a function, plain or generic, within one component at load, and loads it beside a functional method of `FortressLibrary` (R-1425) (F-318, F-486; R-1385 fixed); the review's Part 3, item 2 | ground: rows.md, rows 1385 and 1425; entries.md, F-318 and F-486 | the batch: not done | the curator's word: no | writer: none
- C104 | home: `.claude/skills/fortress-repo/references/revival-changes.md:19` | kind: made false | weight: high, "**Silent defect (R-1385, R-1425):** walk loads such a function, except in the case that `interpreter.md`, "What walk checks", names." is false in part: R-1385 is fixed, and the silent defect is R-1425's alone, beside a functional method of `FortressLibrary`; the review's Part 3, item 3 | ground: rows.md, rows 1385 and 1425 | the batch: not done | the curator's word: no | writer: none
- C105 | home: `.claude/skills/fortress-repo/references/revival-changes.md:122` | kind: made false | weight: low, "Inference of a parameter's type is not built." is narrowed by rung N (R-1428 fixed, `3b3156b104`): a function expression applied where it stands takes its parameters' types from its argument (`compiler_tests/FunctionExpressionAppliedWhereItStands`); the review's Part 3, item 5 | ground: rows.md, row 1428 | the batch: not done | the curator's word: no | writer: none
- C107 | home: the review stage's skill check (the batch's manual) | kind: stale | weight: low, a fault of the review stage: its grep for R-1300 over `.claude/skills` printed only `references/sources.md:1859` (Part 3, item 4), where `references/compiler.md:88` names "ledger R-1300"; the skill check greps by row number with `-w`, or reads the evidence's list of passages that name a changed row | ground: cites.md, "The fortress-repo skill's passages"; the review's Part 3, item 4 | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/interpreter.md:90`: "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function." F-486 says that walk refuses such a function, plain or generic, within one component, whatever the trait's static parameters (R-1385 fixed by climb batch 40b's rung W1). Only beside a library trait's method does it load (R-1425).
- `.claude/skills/fortress-repo/references/interpreter.md` ("What walk checks", the bullet on R-1384): says that `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8. F-341 says it answers the `RR64` 8.0 (`tests/NumeralAtFnExprReturnWalk.fss`).
- `.claude/skills/fortress-repo/references/compiler.md` (its R-1300 passage): says that R-1300's program can die at run time with `IllegalMonitorStateException`. F-481 and F-443 give R-1300 and R-1426 as fixed, the first error passing with its own class and message.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C58, P-17, cut only: ", and in microGPT's compiled step box construction takes 10 to 15 % of the sampled time and the boxes are about half of the bytes allocated" goes; "boxed elements cost 2.6 to 6.5 times `double[]` (F-11 holds the measurements)" stays; decision unchanged. Ground: F-489 holds the step's shares (C1); `18b1306da`.
- C60, P-185, made false, cut only: "The compiled checker refuses the element-type form (R-1410)." goes; decision unchanged. Ground: R-1410 fixed, `3b3156b10`; F-448.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-40b/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-40b/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-40b/orientation/sources-mapping.md` gives the provenance of what changed.
