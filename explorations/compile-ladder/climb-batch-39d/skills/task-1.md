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

Climb batch 39d. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-39d/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-39d/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C100 to C108, the skill's passages made false: `compiler.md:56`, `:148`, `:149`, `:152`, `:156`, `:185`; `interpreter.md:35`; `revival-changes.md:84`, `:122`.
- C128, boot note: run 4 landed (`f7f7f7edc`); this record-landing on `record/landing-39d`; the ladder after run 4 in `/home/user/fortress-ladder40`; the base build `/home/user/fortress-base40`; the skill update, then climb batch 40 under his standing go; `/home/user/fortress-loaders40` and `/home/user/fortress-rehearsal40` stand. Held list: no change.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C100 | home: `.claude/skills/fortress-repo/references/compiler.md:56` | kind: made false | weight: high | ground: "a built-in number type named as a value, as `x: Object = ZZ32`: 'Can't compile the number type ZZ32 as a value yet' (ledger R-1082)": R-1082 fixed (`4068ffc2a`); the checker refuses it, 'ZZ32 is a type of many values, not a value.', as walk does (`compiler_tests/XXXNumberTypeAsValueCompiled.test`); the bullet leaves the code generator's list (review, Part 3, 1) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C101 | home: `.claude/skills/fortress-repo/references/compiler.md:148` | kind: made false | weight: high | ground: "A `try`'s `finally` clause does not run when one of these leaves the `try` block ... (ledger R-890). So write no compiled program that relies on `finally` ... A `try` whose block can throw, with a `finally` clause and no `catch` or `forbid` clause, fails with a `VerifyError` at class load (ledger R-891)": R-890 and R-891 fixed (`cf04c3bed`; F-468; `FinallyOnEscape`, `TryFinallyNoCatch`); the `forbid` sentence stays (Part 3, 2) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C102 | home: `.claude/skills/fortress-repo/references/compiler.md:149` | kind: made false | weight: high | ground: "A call's arguments and an operator's operands fork ... where two or more of them are calls, written `f(x)`, of functions that the program declares": R-987 fixed (`cf04c3bed`, with the skeptic's `d405ec5394`): they fork where two or more are calls of functions that do work, a `while` or `for` loop, a reduction or a comprehension, or a call of such a function of the component (F-350; `ForkByWorkJUTest`) (Part 3, 9) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C103 | home: `.claude/skills/fortress-repo/references/compiler.md:152` | kind: made false | weight: high | ground: "An `exit` that runs after its `label` block has completed ... ends a compiled program with the Java exception `LabelExit`, which no `catch` clause takes ... The rules do not settle which is right (ledger R-1041)": R-1041 fixed; on both paths it throws the library's `LabelException`, which a `catch` takes and which discards an enclosing `atomic` block's writes (F-373, F-401, F-470; `ExitAfterLabelCompletedCompiled`, `LateExitDiscardsAtomicWalk`); the bullet goes (Part 3, 3) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C104 | home: `.claude/skills/fortress-repo/references/compiler.md:156` | kind: made false | weight: high | ground: "Neither path stops on `(x, y)` or `(x, ZZ32)`, whose names bind over `Any` (ledger R-1064)": R-1064 fixed (`4068ffc2a`); both paths refuse a name that names no type in a tuple arm, 'x is undefined.' (F-382); the checker still accepts such a name beside an element written with an identifier, `(x, k: ZZ32)` (R-1418); R-964's sentence stays (Part 3, 4) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C105 | home: `.claude/skills/fortress-repo/references/compiler.md:185` | kind: made false | weight: high | ground: "The condition holds while the checker checks the `extends` entry itself, an object's value parameters and every member": since rung C (item 177) an object's value parameters are checked with the header, without the condition (F-255; `XXXCondExtendValueParamsCompiled`); the sentence on R-773 stays (Part 3, 5) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C106 | home: `.claude/skills/fortress-repo/references/interpreter.md:35` | kind: made false | weight: high | ground: "Walk takes a `Maybe` as an `if` condition, `Just` as true and `Nothing` as false. The checker takes only a `Boolean` ... (ledger R-746)": R-746 fixed (`7e658f5af`); walk, as the checker, takes only a `Boolean`, 'If clause did not return boolean' (F-239); test a `Maybe` by a binding, `if r <- m`, or by `m.holds` (Part 3, 6) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C107 | home: `.claude/skills/fortress-repo/references/revival-changes.md:84` | kind: made false | weight: high | ground: "In a tuple arm, walk binds an undefined name to any element, with no message, so `(NoSuchType, ZZ32) =>` takes `("s", 3)` (R-1064). Check that each name in a tuple arm names a type.": both paths refuse it, 'NoSuchType is undefined.' (F-382); the two sentences go (Part 3, 7) | the batch: not done | the curator's word: no | writer: none, the skill writer
- C108 | home: `.claude/skills/fortress-repo/references/revival-changes.md:122` | kind: made false | weight: high | ground: "The compiled checker refuses a parameter without a type, "Missing parameter type for", unless the exported api's declaration gives it. Walk runs it, except in a method that implements an abstract one.": the checker also takes a method's left-out parameter type from the one abstract declaration it implements, and walk does so for an object's method; a trait's such method keeps `Any` under walk and an object below it is refused at load (F-469; R-405) (Part 3, 8) | the batch: not done | the curator's word: no | writer: none, the skill writer

The rest, the coordinator's:
- C121 | home: none, the review's new traps | kind: stale | weight: low | ground: the review, Part 3, "New traps, which go to the coordinator, not the skill": R-1407's ambiguous dotted call under a conditional extension; R-941's refusal and R-1411's compiled body at an assumed receiver (`compiler.md:66` stays true); the auto-mode classifier refusing a `ledger.py note` (section 7); for the coordinator's judgement whether a skill takes them | the batch: not done | the curator's word: no | writer: none
- C128 | home: none, the boot note | kind: stale | weight: low | ground: after the landing: run 4 landed (`f7f7f7edc`) with its review; this record-landing in flight on `record/landing-39d`; the ladder after run 4 running in `/home/user/fortress-ladder40`; the base build `/home/user/fortress-base40` at `f7f7f7edc`; the skill update, then climb batch 40's launch under his standing go (review, "The steps due", 1, 2, 10, 12); the probes' worktrees `/home/user/fortress-loaders40` and `/home/user/fortress-rehearsal40` still stand. No change to the held list is found owed | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

Each passage the cold reader found in conflict with an entry; each is already owed.md's (C100 to C108):

- `.claude/skills/fortress-repo/references/interpreter.md:35`: "Walk takes a `Maybe` as an `if` condition, `Just` as true and `Nothing` as false" against F-239 (C106).
- `.claude/skills/fortress-repo/references/compiler.md:56`: "Can't compile the number type ZZ32 as a value yet" (R-1082) against F-?1 (C100).
- `.claude/skills/fortress-repo/references/compiler.md:148`: "A `try`'s `finally` clause does not run when one of these leaves the `try` block" (R-890) and the `VerifyError` (R-891) against F-315, F-373, F-468 (C101).
- `.claude/skills/fortress-repo/references/compiler.md:149`: "calls, written `f(x)`, of functions that the program declares" against F-350 (C102).
- `.claude/skills/fortress-repo/references/compiler.md:152`: the late `exit` "ends a compiled program with the Java exception `LabelExit`" (R-1041) against F-373 (C103).
- `.claude/skills/fortress-repo/references/compiler.md:156`: "Neither path stops on `(x, y)` or `(x, ZZ32)`" (R-1064) against F-382, F-417 (C104).
- `.claude/skills/fortress-repo/references/compiler.md:185`: "an object's value parameters" checked under the condition against F-255 (C105).

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- None changed.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-39d/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-39d/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-39d/orientation/sources-mapping.md` gives the provenance of what changed.
