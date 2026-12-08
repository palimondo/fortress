<!-- The orientation workflow's judgement, update mode, for climb batch 38c: the whole text and each of its seven sections judged install (no section held), with the report line behind each verdict, the size before and after (17,620 to 17,744 characters, still over the budget), the conditions of the install, and the reports' points on sentences this update did not change, for the next consolidation. -->

# Judgement: climb batch 38c's orientation update

**Verdict for the whole text: install.** No section is held. The installed part becomes `orientation.md` of this folder.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `65b0cace4e`, which is also `HEAD`. The working tree does not change the part (`git diff --quiet HEAD`).
- The new text: `orientation.md` in this folder, as the fix round left it (`writer-2.log`).
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log` and `quiz-cases.txt` (cases 21 and 22).
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance". The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 3, 21 and 22.
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text. They differ at `:9`, `:15`, `:62`, `:76` and `:88`, and nowhere else.
  - P-45, P-48, P-51 and P-173 with `facts-extract.sh`; the status of R-705, R-777, R-1313 (`NEGATIVE-VERIFIED`) and R-1064 (`CONTESTED`) in the gap ledger.
  - `compiler_tests/InferCallArgumentContext.fss` and its `.test`: `takesBox64(mk())` and `takesBox64(wrapT(3))` each give `BoxT[ZZ64]` compiled. This is the example at `:62`.
  - `compiler.md:189`, the "Inference:" bullet, against the new `:62`.
  - `explorations/coordinator/tools/skills-lint.py` on copies of the old part and the new text, each placed at `skills/fortress-repo/references/revival-changes.md` in a scratch folder. Neither copy has a hit; both exits are 0. The writer could not run the lint (`writer-1.log`, `writer-2.log:1`).
  - `FileTests.java:490-500` and `tests/XXXWhereBoundDottedCallWalk.fss`, for the round 1 grader's question on that test (below, "For the coordinator").

## How I read the rule in update mode

As climb batch 37's judge did (`climb-batch-37/orientation/judgement.md`, "How I read the rule in update mode"), after climb batch 36b's. An update changes only the passages that its admitted entries touch, and the fix round's changes. A section is held when its change fails one of the three conditions:

- a preservation failure is left;
- a quiz case fails because of the text;
- the second cold read finds something in the change that would send a worker wrong.

A cold-read point on a sentence that the update did not change reads the same in the installed part. Holding the section would keep that sentence and lose the change, so such a point does not hold the section. It is listed below ("Points on unchanged sentences") and does not go into `queue.md`.

The preservation check read the writer's first text (`preserve.md:5`, 17,417 bytes). It did not run again after the fix round. I checked the fix round's four changes against their sources myself (in the table).

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | `:9`, the fix round: "A line that opens "Silent defect" names a defect that gives no error and that any worker can meet" becomes "A passage marked "Silent defect" names a defect that gives no error on at least one path, and that any worker can meet" (`writer-2.log:19`). | **install** | **Preservation:** not in `preserve.md`'s scope. I checked the new definition against every marked passage: R-918 (`:30`; walk refuses, the checker accepts against the library's operator), R-416, R-893, R-923, F-255, R-774, R-777 with R-1313, R-1017, R-1008 (`:114`; walk raises `IntegerOverflow`, the compiled sum gives no error) and R-609. Each fits it. The old words fit neither R-918 nor R-1008, and "a line that opens" missed the markers inside a paragraph (`:45`, `:56`, `:98`) and the list at `:72`. That is `cold-read.md:115-119` (item 2.5), whose fix this is.<br>**Quiz:** no case tests the definition. Round 2's case 22 reader found R-1313 through the marked line (`quiz-grade-2.md:50`).<br>**Cold read 2:** item 7 (`cold-read-2.md:97`, 0.55) reads the new test, "no error on one path", against three passages that carry no mark: `:47` (`Index`), `:82` (R-1064) and `:120` (an untyped parameter). The definition says what a marked passage names. It does not say that every such defect is marked. Each of the three passages states each path's behaviour in its own words, and a worker reads the part whole. R-1064 is `CONTESTED` (review-queue item 592; key, case 15, **Open**), and `:120`'s departure is the checker's loud refusal of a parameter whose inference is not built (R-405), not a silent run. So the item names no action that the change makes wrong. The cold read's other points on this section concern sentences that the update did not change: items 1–5 and 25 (`cold-read-2.md:84-88`, `:119`). | 2,060 → 2,081 |
| Dispatch and overloading (13–30) | `:15`, the fix round: ", which the Working Draft refuses" is cut from P-45's example (`writer-2.log:18`; `cold-read.md:204`, item 3.5). | **install** | **Preservation:** not in `preserve.md`'s scope. I checked it. The cut removes a contrast, not a rule, condition or path difference: the bold rule and its P-N, the declared domain, the Return Type Rule at every instance and the order sentence are unchanged. `:5` still ranks the papers above the Working Draft (P-26). P-45 (`POSITIONS.md:44`) records that the specification keeps the old sentence as superseded text.<br>**Quiz:** case 3 tests this trap, the Working Draft's ban, and was not in this run (`quiz-cases.txt`). By reading, the cut does not reach it: its **Expected** rests on P-45 being a curator's decision, which `:3` and the bold rule's P-N give, and its **Skill** names the bold rule, not the cut words (`key.md:72-77`).<br>**Cold read 2:** it states the rule correctly (`cold-read-2.md:20`). No item concerns `:15`. Items 8, 9 and 12 (`cold-read-2.md:98`, `:99`, `:102`) concern `:5`, `:17`, `:24` and `:34`, which the update did not change. | 2,157 → 2,124 |
| Traits and objects (32–58) | Nothing. | **install** (no change) | Cold read 2's items 8, 10, 11, 17, 18 and 20, and its section 3 points on `:38`, `:54` and `:58` (`cold-read-2.md:98-114`, `:128-136`), concern sentences that the update did not change. | 3,148 → 3,148 |
| Static parameters, `where` clauses and sizes (60–76) | The admitted changes (`admission.md:33-36`): `:62`'s R-705 sentences cut by P-180, and R-1313 added at `:76` (F-446). The fix round restored P-48's narrowing and P-51's retry at `:62`, with the example `takesBox64(mk())` (`writer-2.log:13-16`). | **install** | **Preservation:** `preserve.md` found one failure in the orientation: `:62` had lost P-48's narrowing and P-51 with the workaround (`preserve.md:9-47`). The fix round wrote the repair that `preserve.md:45` proposes, with no workaround. I checked the new words against P-48 ("narrowed by what the call's expected type … requires"), P-51 (the retry, once for each declaration of the enclosing function) and `compiler_tests/InferCallArgumentContext`'s `.test`: they agree. Walk's departure falls under `:7` as a defect, and its row is R-705. The minor failure 2, in the provenance (`preserve.md:49-55`), is fixed: `sources-mapping.md`, item 1, now gives R-705's silent variant and why it gets no line. `:76` passed (`preserve.md:59-66`).<br>**Quiz:** case 22 is right in round 2 (`quiz-grade-2.md:41-61`). Case 21 is right without its scope in both rounds (`quiz-grade-1.md:21`, `quiz-grade-2.md:25-27`). Round 2 got (a) from the restored `:62` and `:88` (`quiz-grade-2.md:15-16`). Round 1, on the text before the fix, got it only from `compiler.md` (`quiz-grade-1.md:32`). Both misses are the same scope point: that walk's inference defects end when walk gains the checker's static types (P-12). Round 2 counts it against the orientation as a rule missing from every source, but names its home as the core's "The phases", step 5, and finds no passage that misled (`quiz-grade-2.md:31-39`). The old part lacks that rule too, so holding the change would not supply it. The miss is not caused by this text. Its repair is a core edit (below, "Conditions of the install", item 3).<br>**Cold read 2:** it states both changed rules correctly (`cold-read-2.md:44`, `:48`). Item 13 (`cold-read-2.md:103`, 0.55) asks which call "fails as written" at `:62`, and whether walk carries out P-48 and P-51. "Its argument" ties the failing call to the enclosing one, and the example has one reading. On walk, `:3` and `:7` make the rule hold on both paths and walk's departure a defect. P-180 bars the workaround. R-705's case stops with a message, 'got arg BoxT[\Any\]' (`admission.md:100`). Both quiz readers called walk's failure a defect, not the rule (`quiz-grade-1.md:18`, `quiz-grade-2.md:22`). Item 6 (`cold-read-2.md:91`) reads the pointer to "The checker's gaps" as making P-48 and P-51 checker-only. The same readers did not read it so. Neither item names a wrong action. Items 14, 15 and 19 (`cold-read-2.md:104`, `:105`, `:113`) concern `:64`, `:66-68` and `:75`, which the update did not change. | 1,208 → 1,320 |
| Numbers (78–110) | `:88`, the fix round: the narrowest default gains P-173's condition, "with no expected type" (`writer-2.log:17`). | **install** | **Preservation:** not in `preserve.md`'s scope. I checked it against P-173: "where no other argument and no expected type fixes it". "Numerals alone fix" covers the first condition, and "with no expected type" the second.<br>**Quiz:** round 1 found the condition missing (`quiz-grade-1.md:32`). Round 2's reader used it for `wrapT(3)` and gave the key's reasoning (`quiz-grade-2.md:16`).<br>**Cold read 2:** no item concerns the changed sentence. Items 2, 16 and 21, and the section 3 points on `:80`, `:84` and `:92` (`cold-read-2.md:85`, `:106-110`, `:115`, `:125-135`), concern sentences that the update did not change. | 7,318 → 7,342 |
| Reductions and comprehensions (112–116) | Nothing. | **install** (no change) | Cold read 2's items 22 and 23, and its section 3 point on `:116` (`cold-read-2.md:116-117`, `:127`), concern sentences that the update did not change. | 1,064 → 1,064 |
| Implementation limits (118–122) | Nothing. | **install** (no change) | Cold read 2's item 24 (`cold-read-2.md:118`) concerns `:122`, which the update did not change. | 659 → 659 |

The section counts include each heading line. The six newlines between sections make up the rest of the total.

## Size

- Before: 17,620 characters (17,626 bytes). After: 17,744 characters (17,750 bytes): 124 more. The file is not all ASCII: `≣`, `≡` and `≢` take 6 more bytes than characters. The writer's logs give bytes.
- By section: Opening +21, Dispatch and overloading −33, Static parameters +112, Numbers +24. The other three sections are unchanged.
- Most of the growth is at `:62`. P-48's narrowing and P-51's retry replace the two cut sentences at about their length. The example, `takesBox64(mk())` at `ZZ64` (about 75 characters), is new to the part, and `compiler.md:189` gives the same example. If a consolidation must trim, it can go there.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md`; the standard, "Consolidation procedure", step 2). The consolidation of 2026-12-06 installed 16,386 characters with a size exception (`orientation-2026-12-06/judgement.md:112`). The install's cold-read fixes took the part to 17,620 (`c1b5926e02`). After this update it is 17,744 characters, 5,744 over the cap. An update rewrites only the passages that its entries touch, so it cannot reach the budget. A consolidation run can. Candidates for cuts are listed in `cold-read.md`, section 3, and `cold-read-2.md`, section 3.

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`. Four sections differ from the installed part: Opening, Dispatch and overloading, Static parameters, and Numbers.
2. Add `sources-mapping.md` to `references/sources.md` as a section after "Climb batch 38b's landing" (`:1846`).
   - Leave `sources.md:638` live. The admission names it as the provenance of the cut sentences (`admission.md:153`). The fix round restored P-51's sentence, and `:638` is its source (P-51, `inference.tex`, `Functionals.scala`).
   - At `:1808`, only "with R-705" is superseded. "P-48 and P-51" is again a one-line rule with its pointer.
   - The mapping's section 3 names no old line for the three fix-round sentences. The marker sentence and P-45's example came in with the consolidation (`42a8627827`; `sources.md:1782`). The narrowest default came in with climb batch 29's update (`523a69054b`; `sources.md:1187-1230`).
3. In the same skill update:
   - **The core, "The phases", step 5 (`SKILL.md:72`).** Add that after the switch-over walk runs the checker and so gains its programs' static types (P-12). Both quiz rounds missed case 21's scope without this (`quiz-grade-1.md:31`, `quiz-grade-2.md:32-39`). Use P-12's own words, which give no date beyond "after the switch-over". `PLAN.md:225` closes R-705 "by the switch-over". `PLAN.md:77` puts the step that gives walk the static types in Q-walk, after the switch-over. The key's case 21 **Scope**, "Until the switch-over", follows the first. Do not let the core edit set a date that the plan does not.
   - Make the admission's items outside the orientation (`admission.md:145-163`). Items 1 to 6 were made false by the landing, rest on rows that it closed, or are missing from every area part: `compiler.md:59` (R-1098), `compiler.md:90` (R-1260), `interpreter.md:40` and `compiler.md:156` (R-980), `sources.md:724`, and `interpreter.md`, "What walk checks" (F-446, R-1313, R-1314). Item 7 places new entries in area parts. Items 8 (`SKILL.md`, value objects) and 9 (`compiler.md:249`, the count stage's time) are optional.
4. After that, run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, `regression/key.md` and `regression/questions.md` are modified in the working tree and not committed (`git status`). Their diff adds cases 21 and 22, which both graders used. Before they are committed, case 21's **Skill** (`key.md:322`) needs two changes:
- It quotes `:62`'s old bold words. The bold now reads "… takes its bound, narrowed by the call's expected type (P-48)".
- Its last sentence, "Since climb batch 38c's update, the orientation's P-48 sentence, like the core's, names no expected type, and no passage of the orientation names P-51", describes the writer's first text. After the fix round it is false: `:62` names both.

## For the coordinator

These concern sentences that the update did not change, or matters outside the orientation. None holds a section.

- **The fix round's decisions not taken** (`writer-2.log:23-27`):
  - cold read 1's item 2.1, `:3` against `:7` (how a difference only in when an error appears is classed);
  - R-1064's mark, which waits for review-queue item 592 and an admission;
  - `:47`'s `Index` reason, which needs a row or a ruling. Cold read 2 raises it again (`cold-read-2.md:90`, `:97`, `:114`).
- **The admission's points** (`admission.md:165-178`):
  - R-1296, again the nearest candidate for a silent-defect line;
  - `:114`'s workaround for R-1008, which P-180 bars and which is still in the part. Cold read 2's reader takes it as a rule to follow (`cold-read-2.md:72`). Round 2's case 21 reader invented R-705's matching workaround with no source (`quiz-grade-2.md:29`);
  - the two defects read in the code with no row;
  - R-1309, R-1311 and R-1315, not judged.
- **Round 1's question on `tests/XXXWhereBoundDottedCallWalk.fss`** (`quiz-grade-1.md:61-63`; `writer-2.log:31`) is settled by round 2's grader (`quiz-grade-2.md:63-72`). I confirmed it in the code. `FileTests.java:496` passes an `XXX` test with `load_` keys only when the program runs clean, so a fix of R-777 that raises inside `run()` turns the test red. The call's place matters at promotion: a plain test with `load_` keys passes only on a refusal that `thrownAtLoad` counts. That is a note for the batch that fixes R-777. It does not concern the orientation.

## Points on unchanged sentences, for the next consolidation

None of these is a failure of this update. Each reads the same in the installed part. None is held, and none goes into `queue.md`. Where cold read 1 makes the same point, its item is given.

- Cold read 2, 0.6 or more:
  - Item 1 (`:7`): "If no rule here decides the case, explore it" is narrower than the core's trigger, which is that the record does not settle the case (0.7).
  - Item 9 (`:17`, P-152): it cannot be acted on, and its pointer reads walk-only (0.8; cold read 1, 2.6 and 3.2).
  - Item 10 (`:38`, P-60): it gives no rule (0.75; cold read 1, 3.3).
  - Item 2 (`:3`): whether a P-N covers its sentence or its paragraph (0.6; cold read 1, 2.2).
  - Item 6 (`:47`, `:82`, `:96`, `:120`): path differences stated with no row (0.6; cold read 1, 2.1). This is the fix round's first decision not taken.
  - Item 16 (`:92`): the default of a folded constant with a radix-point operand or a whole result (0.6; cold read 1, 2.7). Climb batch 37's judgement lists it too.
- Cold read 2, 0.45 to 0.55:
  - items 4 (`:5`, the papers against `Specification/`; cold read 1, 2.4), 5 (`:9`, "test it as one with a row"; cold read 1, 2.19), 15 (`:66`, "built" beside R-774), 12 (`:24`, walk's answer for the `h` pair), 25 (`:11`, which library a worker's compile reads), 3 (`:3`, "fact of the tree"; cold read 1, 2.3), 8 (two senses of "exclusion"), 11 (P-147 beside P-149) and 22 (`:114`, the syntax of a reduction's static argument).
  - Item 7's unmarked passages (above, in the Opening's row): `:47` and `:82` wait on the decisions above. By my reading, `:120` is not a silent defect.
- My own reading, low: at `:62`, "If a call fails as written" could take `compiler.md:189`'s words, "If the enclosing call fails as written". That would close cold read 2's item 13 at no cost in length. No reader erred on it.
- The other items of both cold reads' sections 2 and 3 have confidence of 0.4 or less. `writer-2.log:27` lists cold read 1's.
