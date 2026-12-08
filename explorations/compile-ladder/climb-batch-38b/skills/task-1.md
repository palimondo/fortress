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

Climb batch 38b. The landed record-landing run: `/home/user/fortress/explorations/compile-ladder/climb-batch-38b/record-landing/`. The orientation update: `/home/user/fortress/explorations/compile-ladder/climb-batch-38b/orientation/`.

### The skill sentences that the landing made false

From `diff.md, "For the coordinator", its bullets that name the skill`:

- owed.md C68 to C87: skill passages made false (C69 to C71, C75 to C77, C79) or owed (C68, C72 to C74, C78); C80 step 7's list; C81 tools and manual; C82 the one line; C83 run 3's record, R-1302; C84 one ask for 637 and 638, yours; C85 the boot note; C86 below; C87 FACTS's growth.
- For the skill writer: `fortress-repo/references/sources.md:1514`, `:1520` cite F-396 for the walls, now F-443 (check.md, C13); `compiler.md`, "Natives", is less exact than F-106 (entries report). F-441's rule of work stands in R-1299's workaround until C68 lands.

From `owed.md, "For the coordinator", its bullets that name the skill`:

- C68 | home: `.claude/skills/fortress-repo/references/tests-writing.md:87` | kind: a new note | weight: high | owed: the rule of work that F-441 carried (C25), for the skill writer: a compile whose Java import is refused leaves the refusal in its JVM, so no gated compiled test asserts a refused Java import; such a defect is recorded the third way, its row with reproducer `none` (R-1299) | ground: RECORD.md, "Left for the coordinator and the skill writer" ("a gated compiled test may not assert a refused Java import (R-1299)"); rows.md, R-1299 | the batch: the gather listed it | the curator's word: no | writer: none
- C69 | home: `.claude/skills/fortress-repo/references/compiler.md:177` | kind: made false | weight: high | owed: two sentences of the Return Type Rule's bullet are false: "In an object expression, it checks no getter or dotted method against the inherited one, so `fortress typecheck` accepts a pair there that breaks the rule (ledger R-1097). Check such a pair against the rule yourself." and "The checker refuses a narrower return type where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types (ledger R-1094; ...)". The bullet's other sentences hold | ground: R-1097 and R-1094 closed by `500cfd04c`; F-442 and F-394 (C26, C12); the review, Part 3, item 1 | the batch: no stage edits the skill | the curator's word: no | writer: none
- C70 | home: `.claude/skills/fortress-repo/references/compiler.md:90` | kind: made false | weight: high | owed: its last sentence is false: "Where a tuple's element type, or an arrow's parameter or result type, there is itself a tuple or an arrow type, as in `Holder[\((String, ZZ32), ZZ32)\]`, the code generator crashes (ledger R-1158)." Its limit is now a generic dispatch at such a static argument (R-1300; F-268, C9); "It also refuses a function or method with a contract" holds | ground: R-1158 closed by `f887682bd`; the review, Part 3, item 2 | the batch: no stage edits the skill | the curator's word: no | writer: none
- C71 | home: `.claude/skills/fortress-repo/references/compiler.md:135` | kind: made false | weight: low | owed: "If a type has no Fortress counterpart, it fails the whole import" names the wrapper generator alone: a public helper method over another Java package's unmapped type, as `Class<?>`, `java.util.List<?>` or `java.io.File`, is refused by the import first, 'Attempt to import an API not in the repository' (R-368 rewritten; M's report, "For FACTS, commands, rules for the skills") | ground: rows.md, R-368; RECORD.md, "Left for the coordinator and the skill writer" | the batch: the gather listed the rule | the curator's word: no | writer: none
- C72 | home: `.claude/skills/fortress-repo/references/compiler.md:165` | kind: a new note | weight: low | owed: a trap of R-1166 beside R-1080's: a pair-valued call at a parameter of type `Any` passes the pair as two JVM arguments, the callee getting the second element, and in a `try` with a `catch` verification fails; the skill writer adds no sentence for a row's trap and names it for the coordinator (P-180) | ground: rows.md, R-1166 (rewritten); RECORD.md, "Left for the coordinator and the skill writer" | the batch: the gather listed it | the curator's word: no | writer: none
- C73 | home: `.claude/skills/fortress-repo/references/compiler.md:154` | kind: a new note | weight: low | owed: a trap of R-340: a `typecase` clause that ends in a numeral at a declared type meets R-340 at the link (T's REPORT.md, "Rules for the skills"); a row's trap, for the coordinator, as C72 | ground: RECORD.md, "Left for the coordinator and the skill writer" | the batch: the gather listed it | the curator's word: no | writer: none
- C74 | home: `.claude/skills/fortress-repo/references/worktrees.md:49` | kind: a new note | weight: low | owed: a rule for "Running the old code": the old code cannot run a walk test whose apis are new in `test_library/` unless the program and its apis are copied into one folder (V's REPORT.md, sections 13 and 14) | ground: RECORD.md, "Left for the coordinator and the skill writer" | the batch: the gather listed it | the curator's word: no | writer: none
- C75 | home: `.claude/skills/coordinator/references/delegating.md:75` | kind: made false | weight: high | owed: the /clear bullet is false: a /clear leaves a running Workflow run going, its agents' transcripts and journal continuing under the new transcript's `<session>`; it is checked there, by the newest change of any of the run's agent files under either `<session>`, never by `ps`, and it is not stopped. Followed again, the rule stops a live run (0.59M and 13 minutes of two rungs this time). The coordinator's own skill writer, with a cold read, before run 3 | ground: the review, Part 1, finding 1, section 9, and process finding 1 | the batch: not done | the curator's word: no | writer: none
- C76 | home: `.claude/skills/coordinator/references/sources.md:516` | kind: made false | weight: low | owed: the source section "A /clear during a Workflow run, 2026-12-07" records "a /clear hangs a running Workflow run" and "both agents stopped at the /clear" as observed: rewritten with C75 to what section 9 of the review shows | ground: the review, Part 1, finding 1 | the batch: not done | the curator's word: no | writer: none
- C77 | home: `.claude/skills/cloud-container/references/stops.md:55` | kind: made false | weight: high | owed: "A /clear keeps the process and the machine, so a Workflow run that it hung can be resumed" is false: a /clear does not hang a run; it keeps the process and the machine, and the run goes on | ground: the review, Part 1, finding 1 | the batch: not done | the curator's word: no | writer: none
- C78 | home: `.claude/skills/cloud-container/references/machine.md:6` | kind: a new note | weight: low | owed: the rebuilt container's JDK, `openjdk 25.0.5.1`, against 25.0.4.1 before, and its `_JAVA_OPTIONS` (`-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`), so that timings across a rebuild, as F-240's count stage (75 s against run 1's 109 s), are read as such; the platform's fact, not F-240's (C2) | ground: the review, Part 1, finding 6, and process finding 6; `gate/summary.txt` | the batch: not done | the curator's word: no | writer: none
- C79 | home: `.claude/skills/cloud-container/references/sources.md:136` | kind: made false | weight: low | owed: its section "A /clear, 2026-12-07" records "a hung Workflow run can be resumed" as observed: rewritten with C77 | ground: the review, Part 1, finding 1 | the batch: not done | the curator's word: no | writer: none

From `entries-report.md, "For the skill writer"`:

- `.claude/skills/fortress-repo/references/compiler.md:177`: "In an object expression, it checks no getter or dotted method against the inherited one, so `fortress typecheck` accepts a pair there that breaks the rule (ledger R-1097). Check such a pair against the rule yourself." This is false against F-394 and F-442.
- `.claude/skills/fortress-repo/references/compiler.md:177`: "The checker refuses a narrower return type where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types (ledger R-1094; ...)". This is false against F-394 and F-225.
- `.claude/skills/fortress-repo/references/compiler.md:90`: "Where a tuple's element type, or an arrow's parameter or result type, there is itself a tuple or an arrow type, ..., the code generator crashes (ledger R-1158)." This is false against F-268; its limit is now R-1300.
- `.claude/skills/fortress-repo/references/compiler.md:135`: "If a type has no Fortress counterpart, it fails the whole import". This names the generator alone, against F-106 (R-368).
- `.claude/skills/fortress-repo/references/sources.md:1514` ("... and fails at some constructs that walk runs. F-396") and `:1520` ("the list of what fails against the one library, ledger R-1091, ... F-396"): both mean the walls, which moved to F-?1 (F-443 once applied). Repoint them to F-443.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": the generator wraps "every method ... except a method declared `private`". This is less exact than F-106, which also names the skips of constructors, static initializers and methods with a `byte`, `short` or array type. The cold reader found the two out of line.
- The rule of work that F-441 carried: a gated compiled test does not assert a refused Java import, since the refusal stays in its JVM (R-1299). The home is `.claude/skills/fortress-repo/references/tests-writing.md` (owed.md, C68).

### The changed decisions of the curator, from `diff.md`, "POSITIONS"

- C13, P-33, repointed: "those walls stand one behind another (F-396)" becomes "(F-443)"; decision unchanged. Ground: C13's split.

### The orientation update

Its admission admitted no entry, so its judge did not run, and the orientation has nothing to install. `/home/user/fortress/explorations/compile-ladder/climb-batch-38b/orientation/admission.md` names, for each entry not admitted, the part where it belongs.
