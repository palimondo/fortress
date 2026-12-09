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

Climb batch 39b. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-39b/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-39b/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C124 to C155: skill passages made false (C124 to C134, the skill writer's); C135, this update's list; C136, BOOT.md's "once the order is deterministic", false; C137 to C140, CLIMB-BATCH-39.md; C141, the ladder; C142, the `idg` run, then the row (draft: entries-report.md, "C60"); C143 to C146, probes; C147 to C155, process findings.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C124 | home: `.claude/skills/fortress-repo/references/compiler.md:191` | kind: made false | weight: high | ground: "Where the variable is a size, a compiled call that passes a value of such a trait where a listed type is expected fails the JVM's verification (ledger R-1173).": R-1173 closed by `c27be3936`; the call instantiates the callee when it runs (F-456; `compiler_tests/NatOpenRun`); a later call on its value dies (R-1369), and so does an array of a tuple type at such a size (R-1371) (the review, Part 3, item 1) | the batch: not done, the batch edits no file under `.claude/` | the curator's word: no | writer: none, the skill writer's
- C125 | home: `.claude/skills/fortress-repo/references/compiler.md:153` | kind: made false | weight: high | ground: "gives `Infinity`, as under walk (ledger R-980)": refused on both paths since rungs N and W (`compiler_tests/RadixNumeralInfinityRefused`, `tests/RadixNumeralInfinityRefusedWalk.fss`; rows.md row 980); R-1376 holds the folded constant's case under walk (the review, Part 3, item 2) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C126 | home: `.claude/skills/fortress-repo/references/compiler.md:155` | kind: made false | weight: high | ground: "As a `typecase`'s selector, a numeral keeps its own type ... (ledger R-963). Bind the selector to a variable first": the selector takes its default since rung N (`compiler_tests/NumeralTypecaseSelector`; rows.md row 963); the R-1081 half of the bullet stays (the review, Part 3, item 3) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C127 | home: `.claude/skills/fortress-repo/references/compiler.md:156` | kind: made false | weight: high | ground: "A `label` block that ends in a numeral, where an `exit ... with` gives the block a `ZZ32` value, stops the code generator ... (ledger R-340)": compiles and runs since rung N (`compiler_tests/LabelNumeralValueCompiled`); R-340 now holds a tuple clause spread into a call (`XXXTupleClauseSpreadRungG`) (the review, Part 3, item 4) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C128 | home: `.claude/skills/fortress-repo/references/interpreter.md:14` | kind: made false | weight: high | ground: "Walk fixes no static argument by an expected type, so `takesBox64(mk())` fails": since rung W a typed binding's, a field's, an assignment's or a declared return's type fixes a static argument that the return type mentions (F-459; rows.md row 510); at a call's argument it does not (R-705) (the review, Part 3, item 5) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C129 | home: `.claude/skills/fortress-repo/references/interpreter.md:43` | kind: made false | weight: high | ground: R-980's numeral "gives `Infinity`, with no error, on both paths": refused on both (rows.md row 980) (the review, Part 3, item 6) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C130 | home: `.claude/skills/fortress-repo/references/interpreter.md:45` | kind: made false | weight: high | ground: "Walk does not promote the elements of a tuple or varargs: it takes their join (ledger R-395, R-511, R-1211, R-1249).": the four rows closed by `0bd4e6a5b`; walk keeps the join only where no type is narrowest (F-459; the review, Part 3, item 7) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C131 | home: `.claude/skills/fortress-repo/references/interpreter.md:49` | kind: made false | weight: high | ground: "an array literal assigned to a variable of an array type ... is not built into an array (ledger R-1025)": built since rung W (`tests/ArrayLiteralAssigned.fss`; rows.md row 1025) (the review, Part 3, item 8) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C132 | home: `.claude/skills/fortress-repo/references/library.md:29` | kind: made false | weight: high | ground: "and it refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (ledger R-1211)": `true` under walk since rung W (`tests/TupleOrderMixedWalk.fss`; rows.md row 1211); the compiled checker refuses it (R-1380); R-774's half stays (the review, Part 3, item 9) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C133 | home: `.claude/skills/fortress-repo/references/interpreter.md:47` | kind: stale | weight: low | ground: walk's 'Ambiguous coercion' among declarations that apply only with coercion names no row; R-1359 holds it (the review, Part 3, "Not made false by the landing, but owed"; its steps due, item 7) | the batch: not done | the curator's word: no | writer: none, the skill writer's
- C134 | home: `.claude/skills/fortress-repo/references/records.md:105` | kind: a new note | weight: low | ground: a rule of work that the worker skill lacks: a row never cites a FACTS or POSITIONS entry and states each decision that it needs in words (record.md, "What an entry is"); the batch's rungs, skeptics and review filed nine rows that cite entries (C51 to C59), and ten rows of the ledger cite P-173 alone (`ledger-find:P-173`) | the batch: not done | the curator's word: no | writer: none, the skill writer's

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/interpreter.md:14`: "Walk fixes no static argument by an expected type, so `takesBox64(mk())` fails" is now true only at a call's argument. F-137, R-705.
- `.claude/skills/fortress-repo/references/interpreter.md:43`: "gives `Infinity`, with no error, on both paths (ledger R-980)": both paths refuse it now. F-341, F-342.
- `.claude/skills/fortress-repo/references/interpreter.md:45`: "Walk does not promote the elements of a tuple or varargs: it takes their join (ledger R-395, R-511, R-1211, R-1249)": walk promotes them, and keeps the join only where no type is narrowest. F-137, F-128.
- `.claude/skills/fortress-repo/references/interpreter.md:49`: "an array literal assigned to a variable of an array type ... is not built into an array (ledger R-1025)": it is built. F-368.
- `.claude/skills/fortress-repo/references/compiler.md:153`: "gives `Infinity`, as under walk (ledger R-980)": refused on both paths. F-342.
- `.claude/skills/fortress-repo/references/compiler.md:155`: "As a `typecase`'s selector, a numeral keeps its own type ... (ledger R-963)": it takes its default. F-342, F-380.
- `.claude/skills/fortress-repo/references/compiler.md:156`: "A `label` block that ends in a numeral ... stops the code generator (ledger R-340)": it compiles and runs. F-373, F-380.
- `.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path", the late exit: "the rules do not settle which is right (ledger R-1041)". F-373 says that the specification's reading of an exit settles it, and the cold reader found the two in conflict. F-373's sentence is older than this landing; the skill writer judges which holds.
- `.claude/skills/fortress-repo/references/library.md:29`: "it refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (ledger R-1211)": walk gives `true`; the compiled checker refuses it. F-92, R-1380.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C32, P-30, cut only: "A batch is a set of tasks, each called a rung, that agents build at once and land together." and ", raised from one minute when the Fable form of C5 joined C4 and the APL program" go; decision unchanged. Ground: a term the coordinator skill defines; history.
- C33, P-87, cut only: "still open and" goes; decision unchanged. Ground: no status in an entry.
- C39, P-173, made false, cut only: " (the checker refuses both, R-1151)" goes; decision unchanged. Ground: R-1151 closed by `ea661910b`.
- C40, P-151, made false: "(R-799)" now "(F-251 holds them there)"; decision unchanged. Ground: R-799 closed by `c15600203`.
- C41, P-10, made false: "(P-30: the check's limit of one minute; what the check runs: the `fortress-repo` skill, `references/interpreter.md`, "The model program")" now "(P-30: the check's limit of two minutes)"; decision unchanged. Ground: P-30, his word of 2026-12-09 15:07:33 UTC; an entry names no skill.
- C42 to C44, P-45, P-27, P-170, made false: "two programs" now "three programs"; "both microGPT programs" now "the microGPT programs"; decisions unchanged. Ground: his word of 2026-12-08 22:18 UTC, "like all the same things should apply".

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-39b/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-39b/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-39b/orientation/sources-mapping.md` gives the provenance of what changed.
