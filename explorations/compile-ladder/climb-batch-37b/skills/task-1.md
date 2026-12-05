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

Climb batch 37b. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-37b/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-37b/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- From `owed.md`: the skill's sentences that the batch made false (`interpreter.md` on a block `var` bound to an array literal, an immutable top-level variable of arrow type, a numeral type as a bound or a `typecase` arm's type; `revival-changes.md`'s row 1006 entry, to name the team's 2008 rule and P-26), and the skill's update for the two landings before this batch, not yet run; `compoundArray` (review finding 4): the team's four products of 2007, `72ae6881b1`, before `687db24e1e`; the review's process findings 1 to 6 and finding 7; the next base build waits for the removal of `/home/user/fortress-base37b`.
- From the entries report: `references/compiler.md:156` (R-964, a tuple pattern with an untyped binder stops the code generator) may be out of date beside F-417 and F-384, for the skill writer; the cold read's points on P-174 (three numbers against four, the `NN32` bound, which calls a coercion's body may make) touch his decision and stay for a question to him.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- The skill's sentences that the batch made false (the review's Part 3, three passages, with climb batch 36b's and 37's lists, for the record-landing's skill writer when his word allows): `interpreter.md`'s block `var` bound to an array literal being immutable (W); its immutable top-level variable of arrow type keeping the generic value, and its numeral type loading as a bound or a `typecase` arm's type (L); `revival-changes.md`'s entry for R-1006, to name the team's 2008 rule (`db28b3291e`, `d115a03b46`) and P-26 with the dates that overrule it, not a misreading (review finding 1). The skill's update for the two landings before this batch has not run either: its `asFloat` passages, and F-282, F-380 and F-414 to F-416, of which F-415 is now removed.

From `entries-report.md, "For the skill writer"`:

- Nothing new. The postfix rule (`n^2!` runs, `a[1]^2!` refused until R-1163's fix) belongs in the skill's walk notes if the skill lists walk's postfix forms; I did not check whether it does.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C44, P-174, made false, cut only: "R-1135 holds where the tree departs: walk loading a numeral type written as a static parameter's bound or a `typecase` arm's type." goes, and "The tree departs too on the compiled path" becomes "The tree departs on the compiled path"; decision unchanged (its reach and requirement too). Ground: rung L's fix `7ae58b5ef` closed R-1135; walk refuses both at load (`interpreter/evaluator/BuildEnvironments.java:1229-1239`, read; `tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`); R-1132 and R-1131 stay. Under his rule of 2026-10-31.

### The orientation update

Its admission admitted no entry, so its judge did not run, and the orientation has nothing to install. `/home/user/fortress/explorations/compile-ladder/climb-batch-37b/orientation/admission.md` names, for each entry not admitted, the part where it belongs.
