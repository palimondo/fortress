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

Climb batch 38. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-38/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-38/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C75 to C105: the skill passages made false (C75 `interpreter.md:82`, C76 `tests-writing.md:45`, C77 `compiler.md:246`) or stale (C78 to C80); rules of work for the skill (C81 from F-437; C82 from F-429, not F-434); C83 finding 1's `XXX` test and row; C84 step 9's comparand and C94 R-1284 before run 2; C85 to C93 and C95, C96 the tools and briefs; C97 to C101 run 2's record; C102 the landing's one line; C103 the boot note; C104 nothing held; C105's F-?1 is F-438.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C75 | home: `.claude/skills/fortress-repo/references/interpreter.md:82` | kind: made false | weight: high, the false words: "At load, it does not check two functional methods of a generic trait or object on their declared domains. It compares them at each call, on the instance that the call makes. So where the two declared domains lie one inside the other, a valid pair stops the run when the program first makes the extending object ... (ledger R-780)". R-780 is closed (`b4361557d`), and F-435 and F-405 read the pair on its declared domains where the object is made. Rewrite to the departure that stays: a generic object's pair is checked at its first instance and a generic trait's only where an object of it is made, never where none is (R-1269); with F-435's limits R-1268, R-1270 and R-1271 if the list names them | ground: review Part 3, item 1; RECORD.md, "Left for the coordinator"; rows.md, R-780 | the batch: on the record's list (`CLIMB-BATCH-38.md:1191`); not done | the curator's word: no, the skill writer's method | writer: none
- C76 | home: `.claude/skills/fortress-repo/references/tests-writing.md:45` | kind: made false | weight: high, the false words: "or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal". Since R-1160's fix (`c199610c6`) the parse's refusal, its syntax check's among it, counts too (F-383): "or a static error of the parse or of a later phase before the run" | ground: review Part 3, item 2; rows.md, R-1160; F-383 | the batch: on the record's list; not done | the curator's word: no, the skill writer's method | writer: none
- C77 | home: `.claude/skills/fortress-repo/references/compiler.md:246` | kind: made false | weight: high, the false words: "In each api or component, it stops at the first of its stages that finds errors", with the stages' order after it. Since the review's repair (`1a997bf88`), where every error of the type check is a held tie among the unit's own declarations and no stage before it found one, the overloading check runs, and its refusal is reported in their place (`StaticChecker.java:253-261`, `:282-298`; F-434, F-408 after C13; F-42 after C18) | ground: the code at `85592da64`; entries.md, F-434 | the batch: not done; the review's Part 3 does not name it | the curator's word: no, the skill writer's method | writer: none
- C78 | home: `.claude/skills/fortress-repo/references/worktrees.md:66` | kind: stale | weight: low, "To run interpreter tests on the old code, run the base build's `harness-one.sh` with `FORTRESS_HOME` set to the base build" (`:66-68`) is against the batch's brief ("Nobody builds, compiles or runs anything else in it") and the automatic permission check refused it: the old code's tests run through `old-fortress.sh`. No FACTS change makes it false, so it is the coordinator's skill writer's | ground: review Part 3, item 3; W.worker.4 (`rung-walk-generic-method-load/REPORT.md`, section 13) | the batch: listed for his review; not done | the curator's word: no for the passage; an allow rule only if he wants one (C54) | writer: none
- C79 | home: `.claude/skills/fortress-repo/references/sources.md:1660` | kind: stale | weight: low, "R-1136 a tie kept by place, for which the skill gives no rule" describes a row closed by climb batch 38 (`9dac09d54`); a dated provenance line, the writer's upkeep only | ground: review Part 3, item 4; rows.md, R-1136 | the batch: not done | the curator's word: no | writer: none
- C80 | home: `.claude/skills/fortress-repo/references/sources.md:1670` | kind: stale | weight: low, "the checker keeps the first by place, not by the JVM's history (ledger R-1136)" describes a closed row; the writer's upkeep only | ground: review Part 3, item 4; rows.md, R-1136 | the batch: not done | the curator's word: no | writer: none
- C81 | home: `.claude/skills/fortress-repo/references/compiler.md:52` | kind: the pass | weight: low, F-437's rule of work, which no skill states: the code generator refuses a widening coercion, 'Don't know how to compile this kind of FnDecl.' (R-1255), a wall that this list of constructs lacks, so a widening coercion's front end is asserted by a `typecheck` test (`parser_tests/WideningCoercionModifier`), not a compile | ground: entries.md, F-437; rows.md, R-1255; review Part 3, "New traps and rules" | the batch: not done | the curator's word: no, the skill writer's method | writer: none
- C82 | home: `.claude/skills/fortress-repo/references/compiler.md:186` | kind: the pass | weight: low, F-434's rule of work, which no skill states: a component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused, 'There are multiple declarations of', so name it otherwise; and two on-demand imports of one signature are refused as duplicates (F-429), as rung K's REPORT.md proposes for this "Imports" bullet | ground: entries.md, F-434, F-429; review Part 3, "New traps and rules" | the batch: not done | the curator's word: no, the skill writer's method | writer: none
- C85 | home: `explorations/coordinator/climb-batch-workflow.js:1651` (the commit stage's step 1) | kind: stale | weight: low, the step asks F-240 for "the figures F-240 gave of the gate before, as the figures it now compares them against" and keeps every other word of F-53, its skill pointer among them, so the stage writes again at each gate what C3 and C5 cut; drop the earlier gate's figures and the pointer from its form | ground: C3, C5; entries.md, F-53 and F-240 | the batch: the commit stage did as its step says | the curator's word: no | writer: none
- C90 | home: the gather's brief, its items for the curator | kind: stale | weight: low, process finding 6: an item that a decision or the coordinator's own skill settles is not filed under "listed for his review"; its line names what settles it (judge-gate.1 to 3, L.skeptic.4 and W.worker.4's default this time, the seventh batch running) | ground: review Part 2, process finding 6 | the batch: not done | the curator's word: no | writer: none
- C95 | home: `checker_compare` in `gate-functions.sh`, or the gate's instructions citing the workflow | kind: stale | weight: low, the function lives only in the gate's prompt | ground: `compile-ladder/climb-batch-38/REPAIR-gate.md`, "Rules for the skills"; review "The steps due", 4 | the batch: not done | the curator's word: no | writer: none
- C96 | home: `explorations/coordinator/climb-batch-workflow.md:323` | kind: stale | weight: low, "whether a killed gather resumes on its dirty tree ... or on the tree the coordinator cleaned by a stash first ... waits for the curator" is settled since `5114bfece`: `delegating.md`, "Interrupts and process stops", resumes it on the tree as it left it (C39) | ground: `.claude/skills/coordinator/references/delegating.md`; `5114bfece` | the batch: not touched | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/compiler.md:246`: "In each api or component, it stops at the first of its stages that finds errors". F-42 (C18) and F-408 (C13) give the exception of the held tie.
- `.claude/skills/fortress-repo/references/interpreter.md:82`: "At load, it does not check two functional methods of a generic trait or object on their declared domains. It compares them at each call ... (ledger R-780)". F-26 (C1), F-405 (C10) and F-435 read the pair on its declared domains in an extending object.
- `.claude/skills/fortress-repo/references/tests-writing.md:45`: "or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal". F-383 counts the parse's refusal too.
- `.claude/skills/fortress-repo/references/compiler.md:52`: the list of constructs lacks the code generator's refusal of a widening coercion. F-437 states the rule of work (assert the front end with a `typecheck` test).
- `.claude/skills/fortress-repo/references/compiler.md:186`: the "Imports" bullet lacks the refusal of a component's own declaration at a library declaration's exact parameter types. F-429 states it, with its rule of work.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C17, P-45, made false: "walk compares two functional methods of a generic trait or object on the instance that a call makes (F-26)" becomes "... makes, save a generic trait's two generic functional methods (F-26)"; after "(R-779);" is added "walk loads two generic dotted methods of one object with one name, the same bounds and the same parameter types, the second dropped (R-1268), checks a generic trait's pair only where an object of the trait is made (R-1269), and refuses three of one name and the same bounds where the third covers the overlap of the other two (R-1270);". The landing's gather had cut "and stops at an extending object's first instance on such a pair in a generic trait (R-779 and R-780)" to "(R-779)". Decision unchanged. Ground: rung W (`b4361557d`), F-26, F-435; rows.md, R-780 closed, R-1268 to R-1270.

### The orientation update

Its admission admitted no entry, so its judge did not run, and the orientation has nothing to install. `/home/user/fortress/explorations/compile-ladder/climb-batch-38/orientation/admission.md` names, for each entry not admitted, the part where it belongs.
