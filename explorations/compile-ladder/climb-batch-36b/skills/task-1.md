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

Climb batch 36b. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- The skill sentences made false (review, Part 3): `revival-changes.md:93`, `:112`, `:116`; `library.md:23`; `compiler.md:144`, `:50`, `:51`, `:153`. R-1149, R-1150, R-1151's traps go to the coordinator, not the skill.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- The skill sentences that the batch made false (review, Part 3, for the skill writer): `references/revival-changes.md:93` ("no `asFloat`" goes), `:112` (the one library's `x.asRR64`; the prelude's `asRR64()` on `ZZ32` and `NN32`; `x.asRR64 = y`), `:116` (`s.asRR64 / n.asRR64`); `references/library.md:23` (by its getter `x.asRR64`); `references/compiler.md:144` (`i.asRR64()` against the prelude; the clause on `asFloat` goes), `:50` and `:51` (R-1101 and R-1102, go), `:153` (R-1103, goes). New traps (R-1149, R-1150, R-1151) go to the coordinator, not the skill.

Where the data may be short: read each report below yourself for passages of the skill.

- `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/record-landing/entries-report.md` has no section "For the skill writer", which its brief asks for: a passage of the skill that it names under another heading is not in this data

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C24, P-165, made false: "`Specification-1.0-frozen/basic/traits.tex:430`" becomes "`Specification-1.0-frozen/basic/traits.tex:431`"; decision unchanged. Ground: `:431` holds "A getter method must not throw any checked exception."; rung F's `SKEPTIC.md:43`; review.2.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-36b/orientation/sources-mapping.md` gives the provenance of what changed.
