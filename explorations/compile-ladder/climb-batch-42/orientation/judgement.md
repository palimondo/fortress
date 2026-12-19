<!-- The orientation workflow's judgement, update mode, for climb batch 42's run 1 landing: the whole text installs and no section is held; one section changes ("Static parameters, `where` clauses and sizes": the fourth `where` form built, P-151's size condition, and walk's dotted-call line narrowed to a `T extends SomeTrait` constraint), which is owed items C135 and C136, in one skill update with C137, C138 and the sources mapping's list for the skill writer; the six others are unchanged; the report line behind each verdict, the size before and after (21,291 to 21,386 characters, still over the budget), the conditions of the install, and the reports' points on sentences that this update did not change. -->

# Judgement: climb batch 42's orientation update

**Verdict for the whole text: install. No section is held.** One section changes, "Static parameters, `where` clauses and sizes" (`:62-79`), and it installs. The install makes owed items C135 and C136 (`record-landing/owed.md:170-171`). It installs in one skill update with C137 and C138 (`owed.md:172-173`) and with the list for the skill writer in `sources-mapping.md:31-38` ("Conditions of the install", item 2). The six other sections are unchanged.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `HEAD` (`d581c06e08`), last changed at `009b9596fa`. It has 122 lines, 21,297 bytes and 21,291 characters.
- The new text: `orientation.md` in this folder. It has 123 lines, 21,392 bytes and 21,386 characters. The fix round did not change it (`writer-2.log:1`; `sources-mapping.md:29`). The file's time, 01:35:30, is before `writer-1.done`, 01:35:58. So every check read the final text.
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log` and `quiz-cases.txt` (case 22). I did not read the quiz answers whole. The gradings quote them where a grade rests on them.
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- The key: `explorations/coordinator/tools/orientation/regression/key.md`, case 22 (`:333-348`), as the working tree holds it. This batch modified it and `questions.md` (part (d) added), and did not commit them. Both gradings used this copy.
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text. It gives three hunks, all in "Static parameters, `where` clauses and sizes": `:68` ("Three" to "Four"), `:72-73` (the third item's full stop to a semicolon, and the fourth item), and the old `:78`, now `:79` (walk's dotted call). Each is the admission's new words exactly (`admission.md:117-122`, `:136`). Nothing else changed.
  - `facts-extract.sh` on the four grounds:
    - P-151 (`POSITIONS.md:69`): its title ends "and a size condition or equation where its sizes are numerals". The fourth item states this form.
    - F-547 (`FACTS.md:404`): "It builds P-151, the `where` forms built". Its limits name R-1539 (a written static argument, not decided by the checker) and R-1538 (a `bool` parameter, decided by neither path).
    - F-433 (`FACTS.md:389`): "walk's dotted call does not read a method's own trait constraint there, only its size conditions (R-1313)".
    - F-446 (`FACTS.md:393`): "a dotted generic method's own trait constraint (R-1313; its size conditions are decided, `GenericMethod.Factory.make`)".
  - The ledger rows: 777 (`fortress-gap-ledger.md:256`), 1313 (`:298`, with its note "The factory now decides size conditions, not trait constraints"), 1538 (`:328`) and 1539 (`:329`). All four are `NEGATIVE-VERIFIED`.
  - The code and the tests behind the narrowed line. `GenericMethod.java:68-80`: `Factory.make` calls `EvalType.checkConditions` on the method's `where` clause, "Method … is not applicable: its where clause requires ". `tests/SizeConditionMethodRefusedWalk.test`: `load_exception_contains=Method lowHalf is not applicable: its where clause requires 0 > 0.` `tests/XXXWhereBoundOwnParamMethodCallWalk` and `tests/XXXWhereBoundDottedCallWalk` exist, each with its `.test`.
  - The area parts at `HEAD`, the homes of preservation failure 1:
    - `compiler.md:92` still says that the code generator "emits nothing for the clause".
    - `compiler.md:177`, "A `where` clause's constraint:", still says that a trait's or object's own constraint is read only by the checker, "and the compiled code does not check it".
    - `grep` for `size condition`, `SizeCondition` and `java.lang.Error` over `compiler.md`, `interpreter.md`, `library.md` and `tests-writing.md`: no hit. The failure stands as `preserve.md:11-18` states it.
  - `record-landing/owed.md`:
    - C135 and C136 are this change.
    - C137 (`compiler.md:92`) and C138 (`compiler.md:177`) carry the admission's "Outside the orientation", items 2 and 3.
    - No owed item carries the rest of preservation failure 1: `interpreter.md`, "What walk checks"; `compiler.md`, "The runtime" (the loader's `java.lang.Error`); and the rest of the checker's detail. Only `sources-mapping.md:31-38` holds them.
    - The admission's other items are owed as C134 (item 1), C146 (item 5), C140 to C142 (item 6), C139 (item 7), C178 (item 8), C143 (item 9's F-559 rule) and C177 (item 10). Item 4 (`compiler.md:216`, the `SourceFile` attribute) has no owed item. Neither has item 9's double-struck aliases in `library.md` and in `compiler.md`'s prelude section.
  - `explorations/coordinator/tools/skills-lint.py` on a copy of each text at `skills/fortress-repo/references/revival-changes.md` in my scratch folder: no hit on either. `--stats` on the new text: the sentences new since `HEAD` are 45 words in 4 sentences, with no `so_open`, `semicolon`, `long25` or `clause_stack` marker. Neither writer ran the lint (`writer-1.log:1`, `writer-2.log:29`).
  - `compiler_tests/`: each of the 221 `.test` files with `compile_err_contains` is an `XXX` file. This confirms the quiz graders' aside (below).
  - The part's size at its last five commits (`git show`), and each section's size before and after, in characters.

## How I read the rule in update mode

I read it as the judges of climb batches 36b to 41 did (`climb-batch-41/orientation/judgement.md`, "How I read the rule in update mode"). An update changes only two kinds of passage: those that its admitted entries touch, and those that the fix round changes. A section is held when its change fails one of the three conditions:

- a preservation failure is left;
- a quiz case fails because of the text;
- the second cold read finds something in the change that would send a worker wrong.

A report's point on a sentence that the update did not change reads the same in the installed part. A hold would keep that sentence and lose the change. So such a point does not hold a section. It is listed below ("Points on unchanged sentences"), and it does not go into `queue.md`.

This run has one point of its own. **The preservation failure lies outside `orientation.md`.** As climb batches 39c to 40b did, I read "no preservation failure is left" as two requirements:

- None is left in the section's text.
- None outside the section lacks the step that cures it.

The fix round gave that step: `sources-mapping.md:31-38`, "For the skill writer", lists the area parts' sentences, with "Install the orientation's fourth form together with these changes". A hold would cure nothing. It would bring back two passages that the landing made false:

- "Three `where` forms are built", with three forms, which P-151's title now contradicts. A reader takes the list for all the forms built, so a size condition reads as not built (`admission.md:114`).
- "walk runs a dotted call that breaks a method's condition", which is false for a size condition: walk refuses it (`tests/SizeConditionMethodRefusedWalk.test`).

The key's case 22 counts both readings of (d) wrong: "its condition called not built", and "R-777 or R-1313 cited for it" (`key.md:344`). Its **Skill** line says that under the old text "(d) has no rule in it" (`key.md:346`).

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 2, 3, 4, 5, 14, 15, 17, 18 and 19 (`cold-read-2.md:102`, `:108`, `:118`, `:124`, `:177-204`) concern sentences that the update did not change (below). | 2,271 → 2,271 |
| Dispatch and overloading (13–32) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 8, 11 and 12 (`cold-read-2.md:139`, `:161`, `:166`) and its section 3, items 3 and 6 (`:249`, `:252`), concern sentences that the update did not change. | 3,507 → 3,507 |
| Traits and objects (34–60) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 9, 10, 24 and 28 (`cold-read-2.md:147`, `:153`, `:222`, `:239`) and its section 3, item 7 (`:253`), concern sentences that the update did not change. | 3,320 → 3,320 |
| Static parameters, `where` clauses and sizes (62–79; old 62–78) | The admission's passage 1 (`admission.md:111-128`): "**Three `where` forms are built (P-151):**" became "**Four `where` forms are built (P-151):**". The third item ends with a semicolon. A fourth item follows: "a size condition or equation, decided wherever its sizes are numerals."<br>The admission's passage 2 (`admission.md:130-140`): "walk runs a dotted call that breaks a method's condition (R-777, R-1313)." became "walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)."<br>The fix round changed neither (`writer-2.log:1`). | **install**, in one skill update with C137, C138 and `sources-mapping.md:31-38` | **Preservation:** each condition is kept: "wherever its sizes are numerals" (P-151, F-547); walk alone, a dotted call, the method's constraint on its own or its object's parameter; R-777 and R-1313 both open (`preserve.md:29`). The eight passages that the admission checked and kept are unchanged (`preserve.md:30`).<br>• Failure 1 (`preserve.md:11-18`) lies outside this file. The admission names homes for F-547's detail, and none holds it. `compiler.md:177` says the opposite for a type's size condition, and the fourth item's pointer leads there. The cure is in the area parts: C137 and C138, and the list in `sources-mapping.md:31-38` for `interpreter.md`, "What walk checks", `compiler.md`, "The runtime", and the rest of "The checker's gaps". This judgement makes them a condition of the install ("Conditions", item 2), as `preserve.md:18` asks: "Install passage 1 with item 3, not before it."<br>• Note 1 (`preserve.md:22`), R-1539: see "For the coordinator". Note 2 (`:23`): the narrowing rightly leaves out a `bool` condition (R-1538, alike on both paths). Note 3 (`:24`): the record's lag on R-777, for the coordinator's record pass. Note 4 (`:25`): the fix round cured it (`sources-mapping.md:40-45`).<br>**Quiz:** case 22. Both rounds: right on all four parts, scope included, and none counted against the orientation (`quiz-grade-1.md:9-11`; `quiz-grade-2.md:9-11`). Part (d) is R-777's shape at a size condition, the half that the rewrite took out. Both readers gave walk's refusal at load, wrote a plain test and no `XXX` test, filed no row, and said that R-777 and R-1313 do not reach (d) (`quiz-grade-1.md:19`; `quiz-grade-2.md:21`). Both graders: the new text told (d) apart from R-777 and R-1313 (`quiz-grade-1.md:21`; `quiz-grade-2.md:30`). The graders' two asides are outside the orientation ("For the coordinator").<br>**Cold read 2:** it states the changed lines' actions right: "Use only the four `where` forms that are built", and "walk does not check a method's `T extends` constraint on a dotted call (R-777, R-1313)" (`cold-read-2.md:53`, `:56`). Cold read 1 does too (`cold-read.md:51`, `:54`).<br>• Item 21 (`cold-read-2.md:210-212`, 0.4) is its only point on a changed sentence. Cold read 1's 2.12 (`cold-read.md:159`, low) is the same point. The fourth item does not say what happens where the sizes are not numerals. That is a missing detail, not a wrong course. F-547 brings each such case to a loud end: the checker refuses an open condition at a call or a coercion unless a clause around it states the same condition, and at a type's use the instance decides it (walk forms no member, and the loader refuses). The detail's home is the area parts (`sources-mapping.md:36`). If the coordinator wants it in the orientation, the writer gives the shortest true wording (`writer-2.log:22`).<br>• Item 3 (`cold-read-2.md:108-116`, 0.65) names R-777 and R-1313 among the marked defects. Its point is on the opening's unchanged sentences (below). | 1,494 → 1,589 |
| Numbers (81–113) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 1, 6, 7, 16, 23, 25 and 26 (`cold-read-2.md:92`, `:129`, `:134`, `:187`, `:218`, `:226`, `:230`) and its section 3, items 1, 4 and 5 (`:247`, `:250`, `:251`), concern sentences that the update did not change. Item 1 is its highest (0.75, below). | 8,551 → 8,551 |
| Reductions and comprehensions (115–119) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 13 and 22 (`cold-read-2.md:172`, `:214`) concern sentences that the update did not change. | 1,136 → 1,136 |
| Implementation limits (121–123) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's item 27 (`cold-read-2.md:235`) and its section 3, item 2 (`:248`), concern sentences that the update did not change. | 1,012 → 1,012 |

Each section's count includes its heading line and the blank line after it. The opening's count includes the title. Cold read 2's item 20 (`cold-read-2.md:206`, P-48 under walk) concerns `:64`, which is unchanged.

## Size

- **Before:** 21,291 characters (21,297 bytes).
- **Installed:** 21,386 characters (21,392 bytes), 95 more. All of it is in "Static parameters, `where` clauses and sizes":
  - the fourth item, +73;
  - "`T extends SomeTrait` constraint" in place of "condition", +23;
  - "Four" in place of "Three", −1.

  The file is not all ASCII: `≣`, `≡` and `≢` take 6 more bytes than characters.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md:8`). The installed part is 21,386 characters, 9,386 over the cap.
  - The sizes at the last installs: 20,481 (`0bdc8aaf7d`, climb batch 41's install), 21,136 (`dd2603e332`, the skill batch of 2026-12-13/14), 21,291 (`009b9596fa`, its fix), and 21,386 now. The two skill-batch commits grew "Numbers" from 7,741 to 8,551 characters, outside this workflow.
  - The standard says that new content "must not bypass the budget merely because it is new". This update adds no new correction. The fourth item is in the list only because the list states the forms built, and is false without it. The one shorter way, "These `where` forms are built", would still read as P-151's whole list and teach that a size condition is not built (`admission.md:126`). The narrowed line adds 23 characters to say what stays true.
  - An update rewrites only what its entries touch, so it cannot pay for the excess. A consolidation run can. Cut candidates, from both cold reads' section 3:
    - "Numbers": the fold's limits (`cold-read.md:185-188`, 3.1; `cold-read-2.md:247`), "file no row" for R-14 (`cold-read-2.md:250`), and R-1418's points where each path stops (`cold-read-2.md:251`);
    - "Implementation limits": the account of an untyped parameter path by path (`cold-read.md:190-194`, 3.2; `cold-read-2.md:248`);
    - "Dispatch and overloading": R-1425's "If another rule also refuses the function, walk gives that rule's message" (`cold-read-2.md:249`; `cold-read.md:199`), and P-45's repeat of the core (`cold-read-2.md:252`);
    - "Traits and objects": the reach of a Java-style `override` in the library (`cold-read-2.md:253`).

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`, whole. It differs from the old part only at `:68`, `:72-73` and the old `:78`. This is owed items C135 and C136.
2. In the same skill update, put F-547's detail into the area parts, so that the fourth item's pointer to `compiler.md`, "The checker's gaps", leads to text that agrees with it (`preserve.md`, failure 1; `sources-mapping.md:31-38`):
   - C138: `compiler.md:177`, "A `where` clause's constraint:". The class loader decides a type's own size condition where it makes the instance's class.
   - C137: `compiler.md:92`. The code generator writes a trait's or object's size conditions into the template's translation data for the class loader (F-181).
   - `compiler.md`, "The checker's gaps", "A `where` clause's constraint:" and "Sizes:": where the checker decides; the open condition, met only where a clause around it states the same condition, and left to the instance at a type's use; a written static argument not decided (R-1539); the ASCII `<=` and `>=`; any bracketed size as an exponent; and the overloading check, which reads no condition (`sources-mapping.md:36`). No owed item carries this.
   - `compiler.md`, "The runtime": the loader decides a type's size conditions and refuses a failed one with a `java.lang.Error` (F-547, F-181; `sources-mapping.md:37`). No owed item carries this.
   - `interpreter.md`, "What walk checks": walk decides a size condition at each instance and forms no member whose condition fails there. So a call of such an inherited functional method fails as no overload matching (F-547; `sources-mapping.md:38`). No owed item carries this.

   F-547 calls three of these choices "a worker's default, the curator's to decide": the open condition (review-queue item 682), the exponent (item 683) and the loader's `java.lang.Error` (item 701). C41 (`owed.md:49`) asks that the entry's words not state those items as settled. The skill's sentences need the same care. Until this condition is met, the installed `:73` and `compiler.md:177` contradict each other. Quiz reader 2 took "Compiled code checks no `where` clause at run time on either library" from `compiler.md:92` and `:177` (`quiz-grade-2.md:38`).
3. The lint finds no hit on the new text (Inputs). Run it again on the installed part with whatever else the same skill update changes.
4. Add `sources-mapping.md`'s "For the skill's `sources.md`" (`:40-45`) to `references/sources.md` as a section of its own, "Climb batch 42's update, 2026-12-19", after "The week review's points, 2026-12-18" (`sources.md:2172`). Keep the older lines for the two passages (`sources.md:988`, `:1870`) as history.
5. Make the admission's other items outside the orientation in the same skill update where the skill writer can, or name the batch that makes each (`admission.md:157-168`). They are owed as C134, C139 to C143, C146, C177 and C178. Item 4 (`compiler.md:216`, the `SourceFile` attribute, F-354) and item 9's double-struck aliases (`library.md`, P-197, F-551; `compiler.md`'s prelude section) have no owed item.
6. After that, run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, `regression/key.md` and `regression/questions.md` are modified in the working tree and not committed (`git status`). Commit them with this folder. Case 22's **Skill** (`key.md:346`) already quotes the installed words. Once the install lands, its clause "until they install, the part reads … and (d) has no rule in it" becomes history: put it in the past, or cut it.

## For the coordinator

None of these holds a section.

- **R-1539, the closest call** (`preserve.md:22`; the admission's F-547 row, `admission.md:93`). The fourth item names no path, so by `:3` it holds on both. On the compiled path, the checker does not decide a function's size condition at a call that writes its static arguments: `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 } = n` compiles and runs, and prints 1, where walk refuses it. The admission gave it no line, as climb batches 40b and 41 judged R-1467 (a written static argument outside its bound, silent on one path). `:7` sends a worker who meets it to `tests-writing.md`, "How a defect is recorded", and the record's queries find R-1539 there. The curator may judge otherwise.
- **P-151's wording.** The entries report asks the curator whether P-151's new title states his decision of 04:59 UTC on 2026-12-18 as he would state it (`record-landing/entries-report.md:255`). The fourth item quotes that title. If he words it otherwise, the item follows at the next update.
- **The record's lag on R-777** (`preserve.md:24`, note 3). R-777's row has no note like R-1313's. F-446's limit still reads "a dotted method's condition on its object's parameter (R-777)", without the narrowing. The installed line rests on F-547, `tests/SizeConditionMethodRefusedWalk.test` and the code. The row and F-446 need the same narrowing, by the ledger's route and the record's pass.
- **The compiled refusal test's form** (`quiz-grade-1.md:25-31`; `quiz-grade-2.md:34-37`). Both quiz readers wrote that a checker refusal is pinned by a plain `compiler_tests/` test with `compile_err_contains=`. Every such `.test` file is an `XXX` file (Inputs). `tests-writing.md` gives the form only under "Writing an `XXX` test", which reads as a rule for defects. One clause there would close it. It is outside the orientation and no grade changes. Two readers in a row made the mistake, so it belongs on the skill writer's list.
- **A size condition under an `extends` entry** (my reading, not a report's finding, no run). F-255 says that the checker reads an `extends` entry under a clause that holds a constraint other than a trait constraint as an unconditional parent. The installed `:77` states this as "any other `where` clause". The fourth item says nothing about where a size condition stands. A reader could take it to make `extends` under a size condition conditional. No reader did. If the area parts' rewrite (condition 2) states where the conditions are decided, it can name this case. Low weight.

## Points on unchanged sentences, for the next consolidation

None of these is a failure of this update. Each reads the same in the installed part. None is held, and none goes into `queue.md`.

- **Cold read 2, high (0.7 to 0.75):**
  - item 1 (`cold-read-2.md:92-100`), the default type of a constant folded from numerals with a radix point. Cold read 1's 2.2 rates it medium-high (`cold-read.md:133-135`). Climb batch 40b's judge named P-173's clause that would cure it (`climb-batch-40b/orientation/judgement.md`, "Points on unchanged sentences").
  - item 2 (`:102-106`), which library a rule is tested against, and whether the prelude's departures are defects.
- **Medium (0.4 to 0.65):**
  - item 3 (`:108-116`, 0.65), which differences between the paths are defects. Cold read 1 rates it high (2.1, `cold-read.md:120-131`). The judges of climb batches 38c to 41 listed it, and 39c's sent it to the coordinator, with P-180 to be read against P-12 and queue item 232. The writer names it the strongest point for the next consolidation (`writer-2.log:23`).
  - items 4 and 5 (0.6): how far a P-N reaches, and F-510's citation (cold read 1's 2.3).
  - items 6 to 19 (0.4 to 0.55), among them item 12 (R-342's cache; cold read 1's 2.4), item 13 (R-1008's remedy; cold read 1's 2.10) and item 16 (`excludes { HasRank }` for a program's number type).
- **Low (under 0.4):** cold read 2, items 20 and 22 to 28. Cold read 1: 2.5 to 2.11 and 2.13 to 2.18.
- **Cut candidates:** both cold reads' section 3 ("Size").
