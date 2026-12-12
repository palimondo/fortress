<!-- The orientation workflow's judgement, update mode, for climb batch 41: the whole text installs and no section is held; one section changes ("Implementation limits": the R-609 silent-defect line removed, its row closed by rung G), which is owed item C155, and the six others are unchanged; the report line behind each verdict, the size before and after (20,746 to 20,481 characters, still over the budget), the conditions of the install, and the reports' points on sentences that this update did not change. -->

# Judgement: climb batch 41's orientation update

**Verdict for the whole text: install. No section is held.** One section changes, "Implementation limits", and it installs. The six other sections are unchanged. The install makes owed item C155 (`record-landing/owed.md:181`).

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `HEAD` (`de81d6fe68`), last changed at `e4c7f1e27d`. It has 124 lines, 20,752 bytes and 20,746 characters. No commit after the admission's base, `945c1cfb93`, changes `.claude/`, `FACTS.md`, `POSITIONS.md`, the gap ledger or the orientation tools.
- The new text: `orientation.md` in this folder. It has 122 lines, 20,487 bytes and 20,481 characters. The fix round did not change it (`writer-2.log:1`; `sources-mapping.md:5`; the file's time, 12:32, is before `writer-2.done`, 12:48). So every check read the final text.
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log` and `quiz-cases.txt` (cases 7 and 17). I read the quiz answers only where a grade rests on them.
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 7 and 17, as the working tree holds them (modified by this batch, not committed). Both gradings used this copy.
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text. They differ only at the old `:123-124`, the blank line and the R-609 paragraph.
  - `facts-extract.sh 'R-609'`: `FIXED`, "fixed `47804212c`", reproducer `ProjectFortress/tests/SubscriptImplicitStridedRange.fss`. `facts-extract.sh 'F-91'` and `'F-83'`: as `admission.md:51-52` quotes them. The test asserts `l[:3:2]` is `<|"a","c"|>` and `"abcdef"[:3:2]` is `"ac"` (`:11-12`). `tests/XXXSubscriptImplicitStridedRange.fss` no longer exists.
  - `git grep` over `.claude/` for `R-609`, `implicit strided`, `[:b`, `narrowToRange`, `leftCompleted`, `XXXSubscriptImplicitStridedRange` and "Implementation limits": no hit outside the removed line and `sources.md`. No other part points to the line.
  - `Specification/basic/expressions/ranges.tex:62-72` and `:118-128`, against `sources-mapping.md`'s narrowed Python claim (the fix round's one change). `:b:c` is `l:b:c` at any nonzero `c`, and `l:b:c` counts from `l` by `c`. So "at a positive stride" is the right limit.
  - `explorations/coordinator/tools/skills-lint.py` on a copy of the new text at `skills/fortress-repo/references/revival-changes.md` in my scratch folder, and on the old part: no hit on either. Neither writer ran the lint (`writer-1.log`, `writer-2.log`).
  - `record-landing/owed.md`: C155 is this change. C149 to C154 and C156 are the admission's "Outside the orientation", items 1 to 6 and 8, each "the batch: not done".
  - The part's size at its last six commits (`git show`), and each section's size before and after, in characters.

## How I read the rule in update mode

I read it as the judges of climb batches 36b to 40b did (`climb-batch-40b/orientation/judgement.md`, "How I read the rule in update mode"). An update changes only the passages that its admitted entries touch and the passages that the fix round changes. A section is held when its change fails one of the three conditions:

- a preservation failure is left;
- a quiz case fails because of the text;
- the second cold read finds something in the change that would send a worker wrong.

A report's point on a sentence that the update did not change reads the same in the installed part. A hold would keep that sentence and lose the change. So such a point does not hold a section. It is listed below ("Points on unchanged sentences"), and it does not go into `queue.md`.

Here a hold would also keep a false sentence. The removed line says "Walk gives `"bd"` on an array, a list or a string", and walk now gives `"ac"` (R-609 `FIXED`; the test above; the admission's probe, `admission.md:23-25`).

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items a, b and i (`cold-read-2.md:63`, `:70`, `:89`) concern sentences that the update did not change (below). | 2,271 → 2,271 |
| Dispatch and overloading (13–32) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items c, l, n and q (`cold-read-2.md:72`, `:95`, `:99`, `:105`) concern sentences that the update did not change. | 3,507 → 3,507 |
| Traits and objects (34–60) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items e, f, j and p (`cold-read-2.md:81`, `:83`, `:91`, `:103`) concern sentences that the update did not change. The quiz graders' `SEQV` point (`quiz-grade-2.md:83-87`) joins `:51-58` with `tests-writing.md:32`. It is not counted against the orientation, and the sentences are unchanged ("For the coordinator"). | 3,320 → 3,320 |
| Static parameters, `where` clauses and sizes (62–78) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items g and o (`cold-read-2.md:85`, `:101`) concern sentences that the update did not change. | 1,494 → 1,494 |
| Numbers (80–112) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items d, h, k and r (`cold-read-2.md:74`, `:87`, `:93`, `:107`) concern sentences that the update did not change. | 7,741 → 7,741 |
| Reductions and comprehensions (114–118) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's item m (`cold-read-2.md:97`) concerns a sentence that the update did not change. | 1,136 → 1,136 |
| Implementation limits (120–122; old 120–124) | The admission's passage 1: the paragraph "**Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.** …", with the blank line before it, removed. No words added (`admission.md:98-106`). The section keeps its one paragraph, "**Write every parameter type.**", unchanged. | **install** | **Preservation:** "Failures: None." (`preserve.md:9-11`). The removed words are exactly the admission's. The line's departure is false and goes with no destination. Its rule, that `[:b:c]` starts at the axis's left end, goes by the admission's decision: it is Python's slice default, a model's own picture (regression case 17's **Trap**), so it fails home 3 (`preserve.md:25`). No path difference that the old text gave is lost: it named walk only, and the compiled run of the test stops loudly (R-1245, R-71; `preserve.md:26`). No other part refers to the line (`preserve.md:27`; my `git grep`). Note 1 (the rule is now in no part) and note 2 (Python agrees at a positive stride only) are not failures. The fix round cured note 2 in `sources-mapping.md`, and I checked it against `ranges.tex` (Inputs).<br>**Quiz:** case 17 (b) rests on this line, and case 7 (a) on the grain (F-506; `admission.md:137-138`). Both rounds: right 2, wrong 0, counted against the orientation 0 (`quiz-grade-1.md:11-14`; `quiz-grade-2.md:11-14`). Both readers gave walk's `"ac"` and `<|"a", "c"|>`, found the existing plain test, and wrote no `XXX` test and no row. Both graders: "The removal did not mislead it." (`quiz-grade-1.md:72`; `quiz-grade-2.md:89`).<br>**Cold read 2:** its section on "Implementation limits" states the parameter-type rule and its load message only (`cold-read-2.md:57-59`). None of its items concerns the removal or a strided subscript. Its section 3 point on `:122` (`cold-read-2.md:114`) is a cut candidate on an unchanged sentence ("Size"). Cold read 1 likewise (`cold-read.md:90-93`, item 29 at `:173`). | 1,277 → 1,012 |

Each section's count includes its heading line and the blank line after it. The opening's count includes the title.

## Size

- **Before:** 20,746 characters (20,752 bytes).
- **Installed:** 20,481 characters (20,487 bytes), 265 fewer. The one change is the removed paragraph and its blank line (`admission.md:29`). The file is not all ASCII: `≣`, `≡` and `≢` take 6 more bytes than characters.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md:8`). The installed part is 20,481 characters, 8,481 over the cap.
  - The part had grown at each install since climb batch 38c: 17,744 (`f391a389c3`), …, 19,967 (`6d7a31f517`, 39d), 20,019 (`04687673df`), 20,339 (`7bbdd2bc86`, 40), 20,488 (`da957c7a6d`), 20,608 (`331632274b`, 40b), 20,746 (`e4c7f1e27d`, 40b's cold read). This install is the first that shrinks it.
  - An update rewrites only what its entries touch, so it cannot pay for the excess. A consolidation run can. Cut candidates from both cold reads' section 3: `:94`'s fold thresholds (`cold-read.md:179`, 0.6; `cold-read-2.md:113`); `:122`'s path-by-path account of untyped parameters (`cold-read.md:183`, 0.55; `cold-read-2.md:114`); `:84`'s R-1418 sentence (`cold-read.md:186`, 0.45); `:19`'s "If another rule also refuses the function, walk gives that rule's message." (`cold-read.md:187`, 0.3; `cold-read-2.md:115`); `:38`'s "under walk a Java-style `override` in the library stops every program" (`cold-read-2.md:116`).

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`, whole. It differs from the old part only at the old `:123-124`. This is owed item C155.
2. Add `sources-mapping.md` to `references/sources.md` as a section after "Three passages that the record made false, 2026-12-11" (`sources.md:2098`). Keep the older entries for the line (`sources.md:1731`, `:1752`, `:1937`) as history.
3. The lint finds no hit on the new text (Inputs). Run it again on the installed part with whatever else the same skill update changes.
4. Unlike climb batch 40b's C103, no item outside the orientation is a condition of this install. No other part refers to the removed line, and none contradicts the installed text. The admission's other items are owed separately, and each is a sentence that the landing made false in another part: C149 and C150 (`compiler.md:23`, `:165`, R-1457 `FIXED`), C151 (`compiler.md:147`, the grain knob), C152 (`compiler.md:178`, R-470 `FIXED`), C153 (`compiler.md:179`, R-1441 `FIXED`), C154 (`tests-writing.md:144`, the knob on both paths) and C156 (`interpreter.md:179`, microGPT compiled). The admission's item 7, `gate.md:7` (a landed summary also ends with `# microgpt-compiled` lines), has no owed item. Make them in the same skill update where the skill writer can, or name the batch that makes each.
5. After that, run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, `regression/key.md` is modified in the working tree and not committed (`git status`). Commit it with this folder. Case 17's **Skill** (`key.md:272`) already says that the orientation holds no line on the subscript, as installed. Case 7's **Skill** (`key.md:133`) quotes `tests-writing.md:144` ("under walk a parallel range of sixteen elements or fewer runs in index order"). When C154 rewrites that bullet, bring the quotation in line.

## For the coordinator

None of these holds a section.

- **R-1464, the admission's closest call** (`admission.md:145`). It gave no line to the compiled path's silent run of a trait's body where a subtrait narrows a generic dotted method, as climb batch 40b judged R-1457, its parent. It gives the words that the line would take. The fix is routed to the next code generator's rung (`PLAN.md:83`). The curator may judge otherwise.
- **The left-end rule is now in no part of the skill** (`preserve.md:36`). Only F-91, the specification and the test hold it. The admission names `library.md`, "The curator's decisions on the library" (the ranges), as its home if the skill writer wants it. The key's case 17 **Scope** adds a difference from Python that no part states either: Fortress's bound is inclusive, so `"abcdef"[:4:2]` is `"ace"` under walk and `"ac"` in Python. No reader went wrong: both derived the value from the range rules and would run a probe first (`quiz-grade-1.md:49-50`; `quiz-grade-2.md:58`). Low weight.
- **The two-value `assert` on strings and lists** (`quiz-grade-2.md:83-87`; `quiz-grade-1.md:71`). Both quiz readers concluded that `assert(x, y, msg)` compares a `String` or a `List` by `SEQV`. They joined `tests-writing.md:32` ("call a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`") with the orientation's `SEQV` list (`:51-56`). Neither passage says which library types qualify. `String` extends `StandardTotalOrder[\String\]` (`Library/FortressLibrary.fsi:2597`), and `List` extends `Equality[\List[\E\]\]` (`Library/List.fsi:67`), so both reach their own `=`. The orientation's `:58` already says "A string's `=` compares text." The gap is the test-writing part's: one clause in `tests-writing.md`'s `assert` bullet would close it. No case failed, and the orientation's sentences are unchanged.
- **The key's case 17 (a)** (`quiz-grade-2.md:88`). It names only a new file. A reader who follows "Assert each case in one test only" finds `tests/testRecImport.fss:28-33` and `tests/NumberOrderListDeclarations.fss:10-12` and adds the cases there. The key could accept that course for (a), as it does for (b). This is for the quiz author.
- **C157** (`owed.md:183`): the review's new traps (R-1464, R-1468 to R-1472, R-1474, R-1475) and the knob and the draws, which no passage of the skill holds. The admission gives each its home outside the orientation (`admission.md:41-94`).

## Points on unchanged sentences, for the next consolidation

None of these is a failure of this update. Each reads the same in the installed part. None is held, and none goes into `queue.md`.

- **Cold read 2, high (0.75):** item a (`:7` against `:49` and `:98`), which differences between the paths are defects. Cold read 1 rates it 0.6 (`cold-read.md:101`). The judges of climb batches 38c to 40b listed it, and 39c's sent it to the coordinator, with P-180 to be read against P-12 and queue item 232 (`climb-batch-40b/orientation/judgement.md`, "Points on unchanged sentences").
- **Medium (0.5 to 0.7):** cold read 1, item 1 (0.7, `:3`, a P-N sentence that also states facts of the tree), which cold read 2 repeats as item b (0.5); cold read 2, item d (0.6, the fold's result and `-3`), item c (0.55, "exclusion" at `:17`), items e and g (0.5); cold read 1, items 10, 13, 17 and 26 (0.5).
- **Low to medium (0.25 to 0.45):** cold read 2, items f and h to r; cold read 1, items 3 to 9, 11, 12, 14 to 16, 18 to 25 and 27 to 29.
- **Cut candidates:** both cold reads' section 3 ("Size").
