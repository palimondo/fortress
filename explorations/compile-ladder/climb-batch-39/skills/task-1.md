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

Climb batch 39. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-39/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-39/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C79 to C100: skill passages `compiler.md:144-145` and `interpreter.md:22` (C79 to C81); the rows and notes before run 2, then their numbers into F-349, P-45, F-376 and the new PLAN lines (C82); `namesStaticParameter`'s reproducer and row (C83); F-282's cover probe (C84); process findings 1 to 7 (C85 to C91); the walk check's time (C92); P-114 in the commit stage's brief (C93); the suite driver (C94); two session traps (C95); later runs' citations (C96); rung S's amendment and runs 3 and 4 (C97); the landing's one line (C98); the boot note (C99); C100, the facts below.
- Entries report, for the skill writer: `tint` and R-713 in `compiler.md` and `interpreter.md` against F-277; walk's choice by declared domains against F-26. Cold read, not changed: P-45 keeps the positional rule where F-75 and item 60 call its scope his to decide.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C79 | home: .claude/skills/fortress-repo/references/compiler.md:145 | kind: made false | weight: high, "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;" is false since rung P (`85e55f6722`): the dispatch method's arm tests the pair and passes its elements, and the library's matrices and rank-3 arrays load with the verifier on (F-453; `compiler_tests/OverloadedMethodTupleParameterCompiled.test`); the bullet goes; its source line is `references/sources.md:1403` | ground: rows.md, R-1054 closed; the review's Part 3, item 1; RECORD.md, "Left for the coordinator" (P.skeptic.5) | the batch: not done; the batch changed no file under `.claude/skills/` | the curator's word: no | writer: none (the skill writer)
- C80 | home: .claude/skills/fortress-repo/references/compiler.md:144 | kind: made false | weight: low, "These three tuple forms fail:" counts R-1054's form, closed: two remain, R-1055 and R-1056 | ground: the review's Part 3, item 1; rows.md, R-1054 closed | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C81 | home: .claude/skills/fortress-repo/references/interpreter.md:22 | kind: made false | weight: high, "To choose among overloads, walk compares their declared domains where one lies strictly inside the other. Otherwise it compares the instances that the call makes." teaches a defect as walk's rule: on the coercion path walk compares instances only, so a generic declaration ties with a narrower one that its instance matches (C21); the passage names the C5 probe's row once filed (C36), as the skill names a defect; false before the landing, found by the C5 probe | ground: the review's Part 3 ("Not made false by the landing, but false before it"); the C5 probe, sections 3 and 14; F-349 as C21 rewrites it | the batch: not done | the curator's word: no | writer: none (the skill writer)
- C82 | home: the coordinator: the rows owed before run 2's launch | kind: stale | weight: high, file C36 to C40 and the notes C41 to C44, each after its run on the landed build (`/home/user/fortress-base39b`, the rule of `a0cfc66722`), while no gather runs; then put each new row's number where this sort's lines name its probe: F-349 and P-45 (C21, C22), F-376 for wall 5 (C10), F-443 for D2 and wall 5 where they die compiled (C13), PLAN.md:48, :93, :95 and :97 (C51, C53, C55, C56), and the skill's `interpreter.md:22` (C81) | ground: the review's "The steps due before run 2's launch", step 2, and Part 4 | the batch: not done | the curator's word: no | writer: none
- C95 | home: the coordinator: traps of the session | kind: a new note | weight: low, the auto-mode classifier refused a rung's `ledger.py note` on another rung's row as destructive (rung P, 02:19:24), and a `sleep 45` in a Bash call is blocked (rung G's second launch, 01:00:56); the review sends both to the coordinator, not to the skill | ground: the review's Part 3, "New traps" | the batch: not done | the curator's word: no | writer: none
- C99 | home: the coordinator: the boot note | kind: stale | weight: low, its "Running" item ends with this workflow; the steps due before run 2 (the rows of C82, the ladder run again on the landed build with its count and walls reported to him, C97, the skill update of C79 to C81, the generator for `--run 2` after C92, 10 GiB free and check-ins to about 12 hours) are its next items; its held ask on P-30's minute, which names P-30 and P-29 for "two programs", names P-87 too (C32); the held list is otherwise unchanged | ground: the review's "The steps due before run 2's launch"; `coordinator/BOOT.md:38` | the batch: not done | the curator's word: no for the steps; his answer on P-30's minute decides C32 | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/interpreter.md:22`: "To choose among overloads, walk compares their declared domains where one lies strictly inside the other. Otherwise it compares the instances that the call makes." On walk's coercion path it compares instances only, and a generic declaration ties with a narrower one: F-349.
- `.claude/skills/fortress-repo/references/compiler.md:145`: "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;" Such a method loads with the verifier on, and the workaround is not needed: F-453.
- `.claude/skills/fortress-repo/references/compiler.md:144`: "These three tuple forms fail:" Two remain (R-1055, R-1056): F-378 and F-453.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's gaps", on `tint` (R-786), and `.claude/skills/fortress-repo/references/interpreter.md`, on R-713's pair: "No decision says which is right. Assert neither path's answer in a test." The cold reader found this in conflict with F-277, which says the `tint` pair is valid and walk's refusal of R-713's pair is a defect (P-45; P-48). F-277's text there is older than this landing and unchanged.
- The skill's passages on walk's choice by declared domains: F-26 now limits that choice to declarations that apply without coercion (with `interpreter.md:22`, above).

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C22, P-45, made false: in its list of walk's departures, after "(R-1270);", new: "among declarations that apply only with coercion, walk compares their instances at the call, not their declared parameter types (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects");" (old: no such item); decision unchanged. Ground: the C5 probe, section 3; F-349.

### The orientation update

Its admission admitted no entry, so its judge did not run, and the orientation has nothing to install. `/home/user/fortress/explorations/compile-ladder/climb-batch-39/orientation/admission.md` names, for each entry not admitted, the part where it belongs.
