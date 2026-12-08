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

Climb batch 38c. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-38c/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-38c/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C148 to C164: skill passages (C148 to C150); C151 the generic cover's reproducer and row; C152 to C158 the review's process findings; C159 the sweep of the other "has not decided" and "curator's to decide" markers; C160 R-1130's close (then C52 goes); C161 the landing's one line; C162 the boot note; C163 `plan-moves.py`, which also misses a line whose own item is not the first it names, or that names a PLAN item "above"; C164 below.
- Skill writer also: `sources.md:724` cites F-253 for a claim now F-447 (check.md, C4); `interpreter.md:40` on R-980.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C148 | home: .claude/skills/fortress-repo/references/compiler.md:59 | kind: made false | weight: high, "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test. A test of it is an `XXX` test that names the row" is false since rung D: such a `println` runs through `println(Any)` (`one_library_tests/OneLibraryRunHalf.test`; F-443, F-444); the paragraph goes, with `references/sources.md:1520` and `:1717` | ground: rows.md, R-1098 closed; the review's Part 3, item 1; RECORD.md, "Left for the coordinator", item 3 | the batch: not done; the batch changed no file under `.claude/skills/` | the curator's word: no, the skill writer's method | writer: none (the skill writer)
- C149 | home: .claude/skills/fortress-repo/references/compiler.md:90 | kind: made false | weight: high, "An abbreviated type is a short form, such as `RR64[3]` for an array type. With one there, the checker refuses the declaration on either library: `object O extends Holder[\RR64[3]\]` gives 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library." is false since rung C: against the one library the short form compiles and runs (`AbbreviatedArrayExtendsOneLibrary`), and under the prelude the checker crashes, 'Not in the trait table: CompilerLibrary.Array1' (R-1087; F-268); the review proposes "Under the compiler's prelude, which declares no array type, an abbreviated array type there crashes the checker (ledger R-1087); against the one library it compiles.", with `references/sources.md:1771` and `:1779` | ground: rows.md, R-1260 closed, R-1087 noted; the review's Part 3, item 2 | the batch: not done | the curator's word: no, the skill writer's method | writer: none (the skill writer)
- C150 | home: .claude/skills/fortress-repo/references/compiler.md:288 | kind: the pass | weight: low, F-235's rule of work, "A new memo of the checker follows the same rule" (a memo's key holds every input that its answer reads), which no skill states: the speed pass's step 5 states only the audit of a reused answer; once the skill states the key rule, F-235's sentence goes (C2) | ground: F-235; record.md, "What an entry is", a rule of work | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C158 | home: the coordinator: traps of the session | kind: a new note | weight: low, process finding 7 and section 7: an edit refused in the same turn as a build leaves the build on old code (rung C lost 22 seconds), and a removal with a variable path is refused by the harness's check; the review sends both to the coordinator, not to the skill | ground: the review's process finding 7, section 7 and Part 3, "New traps" | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/sources.md:724`: "the unification that does not read the bound, F-253 (flags 14 to 17)". That claim is now F-447's; the line owes a repoint from F-253 to F-447.
- `.claude/skills/fortress-repo/references/compiler.md`, its sentence on R-1260: with `RR64[3]` in an `extends` entry "the checker refuses the declaration on either library ... Write the type in full". False under the one library since rung C (R-1260 closed by `fb99b32ee`): F-268. The cold reader found the conflict.

- `.claude/skills/fortress-repo/references/compiler.md:59`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test." False since rung D: F-390, F-443 and P-182.
- `.claude/skills/fortress-repo/references/interpreter.md:40`: "The rules do not say whether it is an error" (R-980). False since the triage of 2026-12-08: F-342 and R-980.
- F-235's "A new memo of the checker follows the same rule." is a rule of work that no skill states. Cut it from F-235 once a skill states it.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C20, P-48, the pass: "the team's later word, from the POPL 2019 paper on multiple dispatch, and the curator trusts the team's later work above his own understanding" becomes "the instance rule of the type group's POPL 2019 paper on multiple dispatch (F-271)"; decision unchanged. Ground: its own case's ground, not P-26 (his page comment of 2026-10-29).
- C24, P-91, made false, cut: "Once the compiled path reads the one library, every object inherits such a member, the `getter toString` of that library's `trait Object`, so every object with no `asString` meets the overflow." goes; R-321 gains "through the prelude's `Object`"; decision unchanged. Ground: `FortressBuiltin.fss:40`, `asString` is `self.ilkName`; R-321; F-123.
- C29, P-166, cut only: "(`Library/FortressLibrary.fss:1170`)" and "(`...:719`)" go, stale (`:1178`, `:721`); decision unchanged.
- C30, P-173, order only: the array-literal sentence after "So `x = 3` is a `ZZ32` ..."; decision unchanged.
- C32, P-182, made false: "dies today (R-1098)" becomes "names the api's wider declaration (F-444)", "The way to repair it" becomes "The way"; decision unchanged. Ground: R-1098 closed, `aa0f065bd`.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-38c/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-38c/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-38c/orientation/sources-mapping.md` gives the provenance of what changed.
