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

Climb batch 42. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-42/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-42/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- For the skill writer: `compiler.md:92`, `:102`, `:177` and "Running"'s `SourceFile` path; `revival-changes.md:68`, `:78`; `build-and-caches.md:133`; `interpreter.md:72`, `:74`, `:75`, `:97`, `:108`, `:118`; `tests-writing.md:51`; `SKILL.md:64`; `library.md:48`; `tests-running.md:70` (C134 to C146, C156, C177, C178).

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C134 | home: `.claude/skills/fortress-repo/references/compiler.md:102` | kind: made false | weight: high | ground: "Every class file is version 50 (`JVM_BYTECODE_VERSION` ...)", "Seven of the one library's number classes have wrong frames (F-521, ledger R-1477). They load only through the verifier fall-back.", "The JVM falls back only at version 50 ...", "Raise the version only in the change that fixes those frames, and then to 69 ...": false since rung F (F-521, F-554; R-1477 closed); rung F's record gives the true words (RECORD, "The skill's sentences ...", rung F; the review, Part 3, item 1) | the batch: not done, the batch writes no skill text | the curator's word: no | writer: none
- C135 | home: `.claude/skills/fortress-repo/references/revival-changes.md:68` | kind: made false | weight: high | ground: "Three `where` forms are built (P-151):" with its list (`:68-72`): a fourth is built, a size condition or equation over `nat` and `int` parameters, computed exactly wherever its sizes are numerals (F-547; RECORD, rung Z; the review, Part 3, item 2) | the batch: not done | the curator's word: no | writer: none
- C136 | home: `.claude/skills/fortress-repo/references/revival-changes.md:78` | kind: made false | weight: low | ground: "walk runs a dotted call that breaks a method's condition (R-777, R-1313)": a trait constraint, since walk decides a method's size conditions (R-1313's note; F-446; RECORD, rung Z; the review, Part 3, item 2) | the batch: not done | the curator's word: no | writer: none
- C137 | home: `.claude/skills/fortress-repo/references/compiler.md:92` | kind: made false | weight: low | ground: "It compiles a declaration whose own header or `extends` entry has a `where` clause, and emits nothing for the clause.": it writes a trait's or object's size conditions for the class loader (F-181; the review, Part 3, item 3) | the batch: not done | the curator's word: no | writer: none
- C138 | home: `.claude/skills/fortress-repo/references/compiler.md:177` | kind: made false | weight: low | ground: "only the checker reads it, and the compiled code does not check it": the class loader decides a type's own size condition where it makes the instance's class (F-547; the review, Part 3, item 3) | the batch: not done | the curator's word: no | writer: none
- C139 | home: `.claude/skills/fortress-repo/references/build-and-caches.md:133` | kind: made false | weight: low | ground: the example `coerce_ZZ32`: no jar holds a member of that name since rung L (`coerce✎ZZ32`, `coerce✎ZZ32№natural`; F-556; RECORD, rung L; the review, Part 3, item 4) | the batch: not done | the curator's word: no | writer: none
- C140 | home: `.claude/skills/fortress-repo/references/interpreter.md:72` | kind: made false | weight: low | ground: the team's messages for a pair with a varargs parameter lack 'fails because of ambiguity in overlapping rest (...) parameters' (U.worker.2, U.skeptic.2; RECORD, rung U, "the skill's text"; the review, Part 3, item 8) | the batch: not done | the curator's word: no | writer: none
- C141 | home: `.claude/skills/fortress-repo/references/interpreter.md:74` | kind: made false | weight: high | ground: "a pair whose parameter lists differ in length, only where one of them has a varargs parameter. Walk checks no other pair of lists of different lengths;": since rung W1 walk reads an own generic of one parameter at its tuple instance beside a declaration of two or more, and two varargs declarations at their expansions (F-435, F-257 via C59; RECORD, rung W1, item 1; the review, Part 3, item 5) | the batch: not done | the curator's word: no | writer: none
- C142 | home: `.claude/skills/fortress-repo/references/interpreter.md:75` | kind: made false | weight: high | ground: "a pair that is neither two generic declarations nor a generic one beside a declaration without static parameters;": false for an object's dotted methods, compared with their receivers since rung W1 (F-435; RECORD, rung W1, item 2) | the batch: not done | the curator's word: no | writer: none
- C143 | home: `.claude/skills/fortress-repo/references/tests-writing.md:51` | kind: stale | weight: low | ground: two rules of work with no passage yet, from rung U's runs: a regular expression's backslash is written twice in a `.test` file, read as `java.util.Properties` (`tests/NoDuplicatesShapesRefused.test:2`), and a refusal family's pairs take names of their own where walk's key must hold a chosen pair (F-559, which keeps its rule until this passage states it); RECORD, rung U; the review, Part 3, item 8 | the batch: not done | the curator's word: no | writer: none
- C144 | home: `.claude/skills/fortress-repo/references/interpreter.md:97` | kind: made false | weight: low | ground: the list of what walk refuses lacks a trait or object with a functional method and a dotted method of one name, declared or inherited, 'must not have a functional method and a dotted method with the same name' (R-1517 closed by W1; RECORD, rung W1, item 3) | the batch: not done | the curator's word: no | writer: none
- C145 | home: `.claude/skills/fortress-repo/references/interpreter.md:108` | kind: made false | weight: low | ground: "So a library edit can stop every program at load, if it does one of these:" (`:108-114`) lacks an object's own dotted method wider than an inherited one without `override` or a declaration at their meet, which W1.reserved.1 met in `PureList`'s `D1` (RECORD, rung W1, item 4) | the batch: not done | the curator's word: no | writer: none
- C146 | home: `.claude/skills/fortress-repo/references/interpreter.md:118` | kind: made false | weight: low | ground: "Walk compares no component with the apis that it exports.": both paths compare an exported api's type aliases before the checker (F-550; RECORD, rung A; the review, Part 3, item 6); R-841 narrows (C63) | the batch: not done | the curator's word: no | writer: none
- C156 | home: `.claude/skills/fortress-repo/references/tests-running.md:70` | kind: stale | weight: high | ground: "For the checker, run `ant testQuick`" leaves out the onelibrary track, whose 250 programs also compile through the checker under `FORTRESS_LIBRARY=one`; rung D's refusal made `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait` invalid and only the gate found it, 447K and 14 minutes (judge-gate.1; the review, process finding 1 and Part 3, item 9: a new rule, for the coordinator's judgement) | the batch: found by the gate's judge | the curator's word: no, the coordinator's judgement of a new rule | writer: none
- C180 | home: none (run 2's checker rungs) | kind: stale | weight: high | ground: until the skill states C156's rule, the record asks each checker rung of run 2 to run `ant testOneLibrary` beside `ant testQuick` (the review, process finding 1; the list for run 2, item 5) | the batch: found by the gate's judge | the curator's word: no | writer: none
- C158 | home: none (the coordinator's practice) | kind: stale | weight: low | ground: the review, process finding 3: P-102's restatement reached 28 of 32 launches through the main tree's skill while the script's prompts kept the old rule; proposed: a skill commit that changes what a running batch's agents do waits for the batch's push, and the check-in file names its time | the batch: found by the review | the curator's word: no | writer: none
- C164 | home: none (the batch script) | kind: stale | weight: low | ground: the review, process finding 9: `climb-batch-workflow.js:1505`, `:1892` and `:2341` cite P-114, removed on 2026-10-13; proposed: repoint to `coordinator/references/batch.md`, "Reserved points and repairs", and `fortress-repo`'s `gate.md`, "When to run it" | the batch: found by the review | the curator's word: no | writer: none
- C177 | home: `.claude/skills/fortress-repo/SKILL.md:64` | kind: made false | weight: low | ground: "The phases" (`:64-74`) names no expansion of type aliases, which runs for every component in the pre-type-checking desugaring before the checker (F-549; RECORD, rung A; the review, Part 3, item 6) | the batch: not done | the curator's word: no | writer: none
- C178 | home: `.claude/skills/fortress-repo/references/library.md:48` | kind: made false | weight: low | ground: the export check's list (`:48-52`) names fields, value parameters, getters and abstract members, not a type alias, compared after expansion on both paths before the checker (F-550; RECORD, rung A; the review, Part 3, item 6) | the batch: not done | the curator's word: no | writer: none
- C179 | home: `.claude/skills/fortress-repo/references/compiler.md:158` | kind: made false | weight: none | ground: R-1071's trap stays true; the review's Part 3, item 7, offers an addition (a method of the listed type on `self` refused alike, 'No such method (Q & {R}).mm.'), which R-1071's notes hold; a passage that stays true gets no change | the batch: not applicable | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/compiler.md:102`: "Every class file is version 50 (`JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java`)" is false against F-521 (version 69, frames from a registry that loads no class).
- `.claude/skills/fortress-repo/references/revival-changes.md:68`: "**Three `where` forms are built (P-151):**" leaves out the size conditions, against P-151's new title and F-547.
- `.claude/skills/fortress-repo/references/compiler.md`, "Running": "Each class's `SourceFile` attribute holds the absolute path of its source file" is false against F-354 (the source's base name, no folder); the cold reader found the conflict.
- `.claude/skills/fortress-repo/references/tests-writing.md`: states no rule that a refusal family's pairs take names of their own; F-559 keeps the rule until a skill states it.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C54, P-102, cut only: "The `fortress-repo` skill's `references/tests-writing.md` says how to write the test." goes; decision unchanged. Ground: an entry names no skill.
- C56, C33, P-199, made false: "Today the code generator and the class loader write" becomes "The code generator and the class loader wrote"; "load", "removes", "gets today" become "loaded", "removed", "got"; "(F-521, R-1477)" becomes "(F-536, R-1477)"; decision unchanged. Ground: F (`ac1974640d`; F-521).
- C57, P-200, made false: "Today the class writer answers ... keeps ... loads ... asks ... reads ... falls back" becomes "The class writer answered ... kept ... loaded ... asked ... read ... fell back"; decision unchanged. Ground: F (F-521).
- C58, P-151, made false: "..., a function's or a method's condition, and `AnyList`'s `comprises` clause." becomes "..., a function's or a method's condition, `AnyList`'s `comprises` clause, and a size condition or equation where its sizes are numerals."; decision unchanged: the team's forms, the size condition built at his word of 04:59 UTC on 2026-12-18. Ground: Z (`5ef54866ad`; F-547).

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-42/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-42/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-42/orientation/sources-mapping.md` gives the provenance of what changed.
