<!-- The orientation workflow's judgement, update mode, for climb batch 37: the whole text and each of its seven sections judged install (no section held), with the report line behind each verdict, the size before and after (34,481 to 34,232 characters, still about three times the budget), the conditions of the install, and the reports' points on sentences this update did not change, for the next consolidation. -->

# Judgement: climb batch 37's orientation update

**Verdict for the whole text: install.** No section is held. The installed part becomes `orientation.md` of this folder.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md`. The base is `efc201f29`, which is also `HEAD`, and the working tree does not change the part (`git diff --quiet`).
- The new text: `orientation.md` in this folder, as the fix round left it (`writer-2.log`).
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log` and `writer-2.log`.
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text. They differ at `:7`, `:32`, `:41`, `:43` and `:128`, and the new text adds `:137`–`:138`. Nothing else differs.
  - The ledger rows behind the changed sentences, read in `explorations/fortress-gap-ledger.md`: R-436 (`:833`), R-609 (`:857`), R-716 (`:875`), R-999 (`:504`), R-1070 (`:1192`), R-1094 (`:630`) and R-1221 (`:530`).
  - `additiveIdentity` in `Library/FortressLibrary.fss:3660`–`:3674`: its `else => cast[\T\](0)` (`:3674`) casts the numeral at any `T` that is not one of the eight number types.
  - `explorations/coordinator/tools/skills-lint.py` on copies of the old part and the new text. Each copy was placed at `skills/fortress-repo/references/revival-changes.md` in a scratch folder, so that the lint reads it as the skill's part. Neither copy has a hit, and both exits are 0. The writer could not run the lint (`writer-1.log`, `writer-2.log`).
  - The skill's other citations of the changed rows: `library.md:25` cites R-436 (below, "Conditions of the install", item 3). `compiler.md:166` cites R-1094 and points to "Traits and objects", which still states the departure. No other part cites R-609 or R-1070.

## How I read the rule in update mode

I read it as climb batch 36b's judge did (`climb-batch-36b/orientation/judgement.md`, "How I read the rule in update mode"). An update changes only the passages that its admitted entries touch, and the fix round's changes. A section is held when its change fails one of the three conditions:

- a preservation failure is left;
- a quiz case fails because of the text;
- the second cold read finds something in the change that would send a worker wrong.

A cold-read point on a sentence that the update did not change reads the same in the installed part. To hold the section would keep that sentence and lose the change. So such a point does not hold the section. It is listed below ("Points on unchanged sentences"), and it does not go into `queue.md`.

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–7) | `:7`: "a ledger row" becomes "a ledger row (R-N)". | **install** | The change answers `cold-read.md:116` (item 1). It adds no claim. Cold read 2's items 4, 5 and 6 and its section 3 point on the F-N sentence concern other sentences of `:5`–`:7`, which the update did not change (`cold-read-2.md:208`, `:218`, `:224`, `:303`). Item 23 (`:290`) asks that pointers change if the file is renamed. An update installs the file at its old name, so the item does not apply. | 1,981 → 1,987 |
| Dispatch and overloading (9–24) | Nothing. | **install** (no change) | Cold read 2's items 8 and 22 (`cold-read-2.md:237`, `:288`) and the round 2 grader's note on the P-160 paragraph (`quiz-grade-2.md:71`) concern sentences that the update did not change. They are listed below. | 4,134 → 4,134 |
| Traits and objects (26–64) | Change A at `:41` and change B at `:43` (`admission.md:79`–`:97`). The fix round restored R-1070's condition at `:41`, added "(defined below)" at `:32`, and wrote "a valid pair of a generic function and a functional method of `T`" at `:43` (`writer-2.log`, changes 1, 5 and 6). | **install** | **Preservation:** `preserve.md:9` found one failure: R-1070's sentence had lost its condition. The fix round restores it in the words that `preserve.md:29` proposes: "One shape of a compiled body that returns `self` at `X` fails ...". "With `self` in one arm" also became "that gives `self` in one arm", which answers `cold-read.md:132` (item 9). R-1070's notes support it: the verifier merges the values of the arms. The preservation check did not run again after the fix round. I checked the restored sentence against `preserve.md`'s fix and against R-1070's row. The check passed the update's other claims (`preserve.md:31`–`:41`). Their places are in the rows' notes, in `compiler.md:166` and in F-394.<br>**Quiz:** cases 21, 35 and 38 are right in both rounds. None is wrong, and none is counted against the orientation (`quiz-grade-1.md:7`–`:10`, `quiz-grade-2.md:7`–`:10`). Round 1 read the text before the fix round. It still kept R-1070 to part (d) of case 35, and R-1094 to the dotted method of case 38 (`quiz-grade-1.md:12`). Round 2 read the final text and did the same (`quiz-grade-2.md:12`). No answer offers a workaround that the update cut.<br>**Cold read 2:** it states the changed rules correctly: R-1070's shape, R-1094 on a dotted method, and walk's two refusals of a valid pair (`cold-read-2.md:84`–`:89`). The new words at `:43` close `cold-read.md:130` (item 8). In its summary at `:84` the reader leaves out "that returns `self` at `X`". That reader would avoid the shape at more types than needed. This costs a way to write the body. It does not lead to a wrong test or a wrong record. The text holds the condition. The cold read's points on this section all concern sentences that the update did not change: items 3, 12, 15, 16, 17 and 19, and section 3's points on `:32`, `:43` and `:64`. Item 12 (`cold-read-2.md:258`, low) asks which rule "which the rule accepts" means at `:43`. That sentence is unchanged, and the cut after it did not change what it refers to. | 9,133 → 8,513 |
| Static parameters, `where` clauses and sizes (66–85) | Nothing. | **install** (no change) | Cold read 2's items 13 and 14 and its section 3 point on `:68` (`cold-read-2.md:260`, `:264`, `:324`) concern sentences that the update did not change. | 3,584 → 3,584 |
| Numbers (87–116) | Nothing. | **install** (no change) | Cold read 2's items 1, 2, 9, 18 and 20 and its section 3 point on `:93` (`cold-read-2.md:188`, `:195`, `:244`, `:278`, `:282`, `:312`) concern sentences that the update did not change. | 12,299 → 12,299 |
| Reductions and comprehensions (118–130) | `:128`: R-436's bullet becomes "at a group that is not a number type, written or declared, an empty or filtered `SUM` ends in `CastError` (R-436)". It replaces "a written static argument that is not a number type ends an empty `SUM` in `CastError`" (`writer-2.log`, change 3). | **install** | **Preservation:** the fix round made this change after the preservation check, so the check did not cover it. I checked it myself. R-436's claim (ledger `:833`) is "an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError`". The new bullet states that claim. The old bullet left out "filtered" and named only a written argument. "Declared" follows from `:122`: walk instantiates a reduction at the declared type of a local variable, or of a top-level or local function's return. It also follows from `additiveIdentity`'s cast at any such `T` (above). This is by reading: no run of the declared form is on record. R-436's runs write the argument (`SUM[\M7\]`).<br>**Quiz:** case 12 is right in both rounds. Round 1 read the old bullet. It avoided the written argument for a reason that the bullet gave, and its decision was still right (`quiz-grade-1.md:14`, `:31`). Round 2 read the new bullet. It wrote the key's form and gave `CastError` for a written or a declared type, and the grader closed round 1's note (`quiz-grade-2.md:12`).<br>**Cold read 2:** it states the new bullet correctly (`cold-read-2.md:169`–`:171`). Its items 4, 10 and 11 (`cold-read-2.md:208`, `:250`, `:253`) concern `:122`–`:130` outside `:128`. Item 4 names R-716 at `:126`, not R-436. | 2,631 → 2,650 |
| Implementation limits (132–138) | Change C, a new paragraph at `:138` on R-609 (`admission.md:99`–`:106`). The fix round wrote "the interpreter's library" for "the library" (`writer-2.log`, change 2). | **install** | **Preservation:** each of the paragraph's claims passed (`preserve.md:42`–`:48`). The fix round's "interpreter's library" agrees with R-609's notes, whose repair is in `Library/RangeInternals.fss`. It answers `cold-read.md:150` (item 18).<br>**Quiz:** case 41 is right in both rounds (`quiz-grade-1.md:65`, `quiz-grade-2.md:60`). Both readers assert the specification's values in an `XXX` walk test. A detail of their programs is wrong: they leave out `import List.{...}`. This is not in the orientation's scope (below).<br>**Cold read 2:** it reads the defect correctly and would not write the form (`cold-read-2.md:182`). From the defect it infers the left end, `l:b:c`, which R-609's notes give. Item 7 (`cold-read-2.md:229`, medium-low) lists `:138` among bold sentences that state a departure where `:5` says that each bold rule states the rule of the tree. The bold sentence says "takes the wrong elements" and cites the row, and `:7` governs a sentence that cites a row. So the sentence cannot be read as the rule. The item's example of a worker misled is `:122`, which this update does not change. Item 7's question about `:5` is listed below. Item 21 and section 3's point on `:134` (`cold-read-2.md:285`, `:309`) concern unchanged sentences. | 719 → 1,065 |

## Size

- Before: 34,481 characters (34,489 bytes). After: 34,232 characters (34,240 bytes): 249 fewer. The file is not all ASCII: `≣`, `≡` and `≢` in "Traits and objects" take 8 more bytes than characters. The writer's logs give bytes.
- By section: Opening +6, Traits and objects −620, Reductions and comprehensions +19, Implementation limits +346. The other three sections are unchanged.
- **Size exception, remaining.** The budget is 8K to 12K characters (`tools/orientation/README.md`). Before this update the part was about 2.9 times the budget's top, and after it the part is still about 2.85 times. An update rewrites only the passages that its entries touch, so it cannot reach the budget. This update makes the part shorter: its cuts at `:41` and `:43` are larger than the new R-609 paragraph. The budget needs a consolidation run. The candidates for cuts are in `cold-read.md`, section 3, and `cold-read-2.md`, section 3.

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`. Four sections differ from the installed part: Opening, Traits and objects, Reductions and comprehensions, and Implementation limits.
2. Add `sources-mapping.md` to `references/sources.md`, and mark the lines that it supersedes:
   - `:1356`;
   - `:1422`, every clause but the `typecase` shape, which stays live (as `preserve.md`'s minor point asked);
   - `:1448`;
   - `:1494`.

   For R-436's bullet, the mapping names no line (`writer-2.log`, change 3). The bullet's sources are `sources.md:728` and `:797`: the mapping should name them.
3. In the same skill update:
   - Make `library.md:25` match the new bullet at `:128`. It still reads "With a static argument written that is not a number type, such as a user group, an empty or filtered `SUM` ends in `CastError` (ledger R-436)". That sentence now gives a narrower scope than the orientation does. Round 1's reader chose its form partly for this reason (`quiz-grade-1.md:14`).
   - Make the admission's items outside the orientation (`admission.md:185`–`:199`). These are `compiler.md:78`, `:123`, `:139`, `:144` and `:161`; `library.md:45`–`:46`; `tests-writing.md:45`; and R-932's ruling in `library.md`. Each was made false by the landing, or rests on a row that the landing closed.
   - Add to `tests-writing.md`, "A test program", that under walk a list literal needs `import List.{...}`. Both quiz rounds left it out of case 41, and no part says it (`quiz-grade-2.md:72`).
4. After that, run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, `regression/key.md` and `regression/questions.md` are modified in the working tree and not committed (`git status`). Their diff adds cases 40 and 41 and rewrites cases 35 and 38. The graders used them. The graders' notes on the key are for the quiz author (`quiz-grade-1.md:74`–`:77`):
- case 12's **Expected** could also list the declared-type form;
- cases 35 and 41 ask a test to name its row, which `tests-writing.md`, "Names, comments, citations", does not allow.

## Decisions not taken, for the coordinator

These are from `writer-2.log`, "Decisions not taken". They concern sentences that the update did not change.

- `Index` at `:48`: no single text compiles on both paths today (`cold-read.md:122`, item 4; `cold-read-2.md:201`, item 3). The fix that the writer offers would add a new rule.
- P-51 at `:74`, and its workaround for R-705 (`cold-read.md:118`, item 2). The admission lists this workaround with P-180's other remaining workarounds, at `:74`, `:103` and `:124` (`admission.md:201`–`:209`).

## Points on unchanged sentences, for the next consolidation

None of these is a failure of this update. Each reads the same in the installed part. None is held, and none goes into `queue.md`. The coordinator routes them.

- Cold read 2, medium. Where cold read 1 makes the same point, its item is given:
  - Item 1 (`:116` against `:101`): the cause that the text gives for the static error of a compiled `7 / 2`. Cold read 1's item 17 is near it (`cold-read.md:148`). Climb batch 36b's judgement already lists it, and it needs a probe.
  - Item 2 (`:101`): the default of a folded constant whose operands have a radix point. Climb batch 36b's round 2 grader noted the same.
  - Item 3 (`:48`, `Index`): above.
  - Item 4 (`:7`): several sentences that cite a row do not say what the rules decide, so the choice between an `XXX` test and a plain test is open (`cold-read.md:120`, item 3).
  - Item 6 (`:5`–`:7`): what to cite for a rule with no tag.
  - Item 10 (`:130`): what an empty `BIG MAX` gives.
- Cold read 2, medium-low:
  - Item 5 (`:7` against `:64`, `:110` and `:114`): a sentence that both cites a row and opens "Until the switch-over" (`cold-read.md:140`, item 13).
  - Item 7 (`:5`): "Each bold rule states the rule of this tree", beside bold sentences that state a departure. The list is `:15`, `:17`, `:122`, `:134` and now `:138`. Only `:122` is shown to mislead (`cold-read.md:118`, item 2).
  - Item 9 (`:116`): which coercions into `RR64` exist (`cold-read.md:146`, item 16).
- The round 2 grader's note on `:24`, the P-160 paragraph (`quiz-grade-2.md:71`). The paragraph gives the clash to any trait's own functional `+`. For a directly self-typed trait, P-157 places the clash on the program's own generic `+`. The reader's decision was right, and the shape is not measured.
- My own reading, low: the bullets at `:126` and `:128` each depend on a declared type: "with no declared type" for R-716, and "declared" for R-436. In both, the declared type is one that `:122` says directs walk. At a method's return type walk reads no declared type, so an empty sum there gives R-716's 0, not R-436's `CastError`. Four words, "a declared type that directs walk", would say this. No reader erred on it.
- The other items of both cold reads' sections 2 and 3 have low or low-medium confidence. `writer-2.log`, "Not placed", lists them.
