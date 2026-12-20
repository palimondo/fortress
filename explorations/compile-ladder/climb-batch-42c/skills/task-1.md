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

Climb batch 42c. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-42c/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-42c/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- `owed.md`'s last section: C144 (Next); C145 to C164 skill passages (C162 `cloud-container`); C165 held list; C166 to C175 batch script, manual, practice; C176 byte oracle; C177 to C180 a test, probe or grep, then a row; C181 boot note; C182 research of items 21, 281, 707, 708 to record.
- Skill writer, cut from F-97: a step-7 program imports nothing outside the fourteen, reads files by `makeJavaBufferedReader` (C164).

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C145 | home: `.claude/skills/fortress-repo/SKILL.md:135` | kind: made false | weight: high | ground: F-131, F-571 | the batch: not done (review Part 3, item 1) | the curator's word: no | writer: none. "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`." omits the four, each coercing exactly into the wider integers, `ZZ` and `QQ`, and into no float.
- C146 | home: `.claude/skills/fortress-repo/references/revival-changes.md:83` | kind: made false | weight: high | ground: F-396, F-571 | the batch: not done (Part 3, item 2) | the curator's word: no | writer: none. "Seven are value objects (P-178): ... No type can extend one of the seven." is eleven, with the four.
- C147 | home: `.claude/skills/fortress-repo/references/revival-changes.md:103` | kind: made false | weight: high | ground: F-331, F-571 | the batch: not done (Part 3, item 3) | the curator's word: no | writer: none. "The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`" lacks `asZZ8`, `asZZ16`, `asNN8` and `asNN16`; no low-bits function is declared on the four (item 677).
- C148 | home: `.claude/skills/fortress-repo/references/interpreter.md:142` | kind: made false | weight: high | ground: F-571; fork X25 | the batch: not done (Part 3, item 4) | the curator's word: no | writer: none. "`ZZ32`, `NN32` and `Char` in `int`" in the list of each declared type's Java type: the four are carried in `int` too.
- C149 | home: `.claude/skills/fortress-repo/references/compiler.md:133` | kind: made false | weight: high | ground: F-308 | the batch: not done (Part 3, item 5) | the curator's word: no | writer: none. "only for six transfer helpers with fixed names (`NamingCzar.java:373-384`, `:494-503`) ... the type `NN32`, `NN64` or `Char`": fourteen helpers and the seven types, the one library's matching at `NamingCzar.java:505-521`.
- C150 | home: `.claude/skills/fortress-repo/references/compiler.md:193` | kind: made false | weight: high | ground: F-547, F-579; R-1539 closed; R-1587, R-1588 | the batch: not done (Part 3, items 6 and 12) | the curator's word: no | writer: none. "checks a size condition or equation in three places" is four (a call that writes its static arguments, a constructor's written call as its type's use); "At a call whose static arguments are written, ... the checker does not check the condition. It accepts the call, and the program runs (ledger R-1539)." teaches a closed row's defect; the compiled dispatch's and walk's own decisions at a written call are R-1587 and R-1588.
- C151 | home: `.claude/skills/fortress-repo/references/interpreter.md:103` | kind: made false | weight: high | ground: F-580; R-1516 | the batch: not done (Part 3, item 7) | the curator's word: no | writer: none. "a type with a functional and a dotted method of one name, declared or inherited" among walk's load-check refusals: name binding on both paths refuses it where no one body declares them all, and a one-body pair loads.
- C152 | home: `.claude/skills/fortress-repo/references/interpreter.md:77` | kind: made false | weight: high | ground: F-576 (to F-435 and F-27 by C56); `REPAIR-gate.md`, "For FACTS" (C83) | the batch: not done (Part 3, item 8) | the curator's word: no | writer: none. "It accepts them if `comprises` clauses cover the overlap" (a generic read by its bounds covers too) and "Walk checks by these rules two dotted methods of one name that an object declares or inherits" (a trait without static parameters too, its own methods typed from the declarations that they implement).
- C153 | home: `.claude/skills/fortress-repo/references/interpreter.md:79` | kind: made false | weight: high | ground: F-576 (`validOnDeclaredDomains`, `acrossLengths`) | the batch: not done (Part 3, item 8) | the curator's word: no | writer: none. "Walk checks no other pair of lists of different lengths but the generic pair above" is false: two top-level functions without static parameters, and a generic object's own dotted methods over every instance.
- C154 | home: `.claude/skills/fortress-repo/references/interpreter.md:88` | kind: made false | weight: high | ground: F-435, F-576 | the batch: not done (Part 3, item 8) | the curator's word: no | writer: none. "Beyond what it checks through the stand-in, it checks a generic type's methods ... only where an object of the type is made": through the stand-in it now reads a generic object's own dotted methods without static parameters over every instance.
- C155 | home: `.claude/skills/fortress-repo/references/library.md:60` | kind: made false | weight: high | ground: F-550; R-1536 closed | the batch: not done (Part 3, item 9) | the curator's word: no | writer: none. "They compare its name, static parameters and expanded type." compares them as written, by their text.
- C156 | home: `.claude/skills/fortress-repo/references/tests-writing.md:124` | kind: made false | weight: low | ground: K2 promoted `compiler_tests/XXXImportedTupleVariableCompiled` (R-1556) | the batch: not done (Part 3, item 10) | the curator's word: no | writer: none. The example names a file that is gone; the pair of that form is `compiler_tests/XXXOverloadedFnValueCaptured.test` and `OverloadedFnValueCapturedLink.test`.
- C157 | home: `.claude/skills/fortress-repo/SKILL.md:132` | kind: stale | weight: low | ground: F-580; R-1516 | the batch: not done (Part 3, item 11) | the curator's word: no | writer: none. "One type must not have a dotted and a functional method of the same name." stays the language's rule; both paths load such a pair declared in one body, the narrower reading that keeps `XXX9c` valid.
- C158 | home: `.claude/skills/fortress-repo/references/compiler.md:169` ("The checker's gaps") | kind: stale | weight: low | ground: F-578 (to F-408 by C58); R-1568 | the batch: not done (Part 3, item 12) | the curator's word: no | writer: none. The section has no passage on the checker's choice at a dotted call (a dotted tie refused unless an `override` decides it) or on the compiled dispatch over an `opr` arm (R-1568).
- C159 | home: `.claude/skills/fortress-repo/references/tests-running.md:14` | kind: stale | weight: low | ground: review section 6: `ant testFast` 31 min 15 s and 28 min 50 s on the 2.10 GHz host | the batch: not done (Part 3) | the curator's word: no | writer: none. "in about 13 to 19 minutes" was false before the run and further from true after it.
- C160 | home: `.claude/skills/fortress-repo/references/gate.md:74` | kind: stale | weight: low | ground: review Part 3: step 7 about 54 and 63 minutes | the batch: not done | the curator's word: no | writer: none. "It takes about 30 to 40 minutes."
- C161 | home: `.claude/skills/fortress-repo/references/compiler.md:259` | kind: stale | weight: low | ground: F-240 (235 s); review Part 3 (188 s and 236 s alone) | the batch: not done | the curator's word: no | writer: none. "about 80 to 180 seconds, more under load."
- C162 | home: `.claude/skills/cloud-container/references/stops.md:59` | kind: made false | weight: high | ground: review section 10 and process finding 1: three stops 5 to 18 minutes after check-in turns ended | the batch: not done | the curator's word: no | writer: none. "Check-ins keep the session busy across a long run." is not what this run showed.
- C163 | home: `.claude/skills/fortress-repo/references/tests-running.md:71` | kind: stale | weight: low | ground: judge-gate.1; process finding 5 | the batch: left for the coordinator | the curator's word: no, a new rule for the coordinator's judgement | writer: none. "For walk, run `ant testSystem`": the proposed rule adds `ant testSpecData` for an edit of walk's load check.
- C164 | home: `.claude/skills/fortress-repo/references/gate.md:68` ("The suite on the compiled path") | kind: stale | weight: low | ground: P's `REPORT.md`, section 11; R-1594; F-581 | the batch: left for the coordinator | the curator's word: no, for the coordinator's judgement | writer: none. A program of `tests/` meant for step 7 imports no library component outside the fourteen of `OneLibraryComponents.test` and reads a file through `makeJavaBufferedReader`, until step 7's driver links such a program (C126).
- C165 | home: the held list and the coordinator skill | kind: a new item for the curator | weight: high | ground: `HELD.md:7`, his rule of 10:0x, "binding now, ... its words wait for his yes" | the batch: not done | the curator's word: yes, for the rule's words in the skill; the rule binds meanwhile | writer: none. The gather's brief (process finding 3) and the routing of C127 to C129 follow the rule now.
- C169 | home: `.claude/skills/fortress-repo/references/gate.md:15` ("When to run it") | kind: stale | weight: low | ground: process finding 4 | the batch: not done | the curator's word: no | writer: none. The passage holds a gate's tables only while nothing under `ProjectFortress/` changes; it names what each step reads, for C168's rule.

From `entries-report.md, "For the skill writer"`:

These passages are already in `owed.md` (C145 to C158). The entries that now hold their ground are named, since F-576, F-578, F-579 and F-581 are gone:

- `.claude/skills/fortress-repo/SKILL.md:135`: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`." It omits the four (F-131, F-571).
- `.claude/skills/fortress-repo/references/revival-changes.md:83`: "Seven are value objects (P-178): ... No type can extend one of the seven." It is eleven (F-379, F-388, F-396).
- `.claude/skills/fortress-repo/references/revival-changes.md:103`: "The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`". It lacks the four's getters (F-331, F-571).
- `.claude/skills/fortress-repo/references/interpreter.md:142`: "`ZZ32`, `NN32` and `Char` in `int`". The four are carried in `int` too (F-571).
- `.claude/skills/fortress-repo/references/compiler.md:133`: "six transfer helpers ... `NN32`, `NN64` or `Char`". It is fourteen helpers and seven types (F-308, F-298).
- `.claude/skills/fortress-repo/references/compiler.md:193`: "in three places" is four. The passage teaches R-1539, which is closed (F-547, which now holds F-579's written call).
- `.claude/skills/fortress-repo/references/interpreter.md:103`: the load-check refusal of a functional and a dotted method of one name. It is name binding's now (F-580).
- `.claude/skills/fortress-repo/references/interpreter.md:77`: "It accepts them if `comprises` clauses cover the overlap" (F-27, the generic cover) and "two dotted methods of one name that an object declares or inherits" (F-435, a trait and a generic object's stand-in too).
- `.claude/skills/fortress-repo/references/interpreter.md:79`: "Walk checks no other pair of lists of different lengths but the generic pair above". F-27 (two top-level functions) and F-435 (a generic object's own dotted methods) say otherwise.
- `.claude/skills/fortress-repo/references/interpreter.md:88`: a generic type's methods checked only where an object is made. F-435's stand-in says otherwise.
- `.claude/skills/fortress-repo/references/library.md:60`: "They compare its name, static parameters and expanded type." (F-550).
- `.claude/skills/fortress-repo/references/compiler.md:169`, "The checker's gaps": no passage on the dotted tie (F-408) or on the dispatch over an `opr` arm (F-376, R-1568).
- New for the skill: a rule of work that no skill states, cut from F-97 in the fix round (R-1594 holds it as its workaround): a program of `tests/` meant for step 7 imports no library component outside the fourteen of `OneLibraryComponents.test`, and reads a file through `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does (C164, `.claude/skills/fortress-repo/references/gate.md:68`).
- `.claude/skills/fortress-repo/references/interpreter.md`, the passage on walk's load check refusing "a type with a functional and a dotted method of one name, declared or inherited": the cold reader found it in conflict with F-580 (name binding refuses it; a one-body pair loads). This is C151.
- `.claude/skills/fortress-repo/references/interpreter.md`, "Walk checks no other pair of lists of different lengths but the generic pair above": the cold reader found it in conflict with F-27. This is C153.

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C84, P-44, made false: "the five integer types `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`" becomes "the nine ... `NN64`, `ZZ8`, `ZZ16`, `NN8` and `NN16`"; decision unchanged. Ground: `FortressLibrary.fsi:476`.
- C85, P-47, made false: "the five that `AnyIntegral` lists" becomes "the nine", the four named; decision unchanged. Ground: as C84; the four declare `MIN`, `MAX`, `MINMAX`.
- C86, P-76, made false: "each of the eight number types ... the five integer types" becomes "twelve ... nine"; decision unchanged. Ground: F-131.
- C87, P-173, cut only: "as the eight number types have" becomes "as the number types have"; decision unchanged. Ground: F-131.
- C63, P-202, cut only: "in his words" and the quote marks go; decision unchanged. Ground: the pass.
- C64, C66, P-203, P-205, cut only: the quoted "Why" goes, which restated "What it requires"; decision unchanged. Ground: his rule of 2026-12-03.
- C67, P-206: the quotes go and "his benchmarking" becomes "the curator's benchmarking"; decision unchanged. Ground: the pass.

### The orientation update

Its judge ran: `/home/user/fortress/explorations/compile-ladder/climb-batch-42c/orientation/judgement.md` gives each section's verdict, and `/home/user/fortress/explorations/compile-ladder/climb-batch-42c/orientation/orientation.md` the judged text; `/home/user/fortress/explorations/compile-ladder/climb-batch-42c/orientation/sources-mapping.md` gives the provenance of what changed.
