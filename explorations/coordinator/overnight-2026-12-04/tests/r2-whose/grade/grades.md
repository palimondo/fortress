<!-- The grades of the test of decisions for round 2's chunk "r2-whose" of the FACTS re-sort, night of 2026-12-04: four answer files (A to D) scored against key.md, blind to the copy, with the key's claims and the answers' extra claims checked against the tree at b9cbfdb05. -->

# Grades: chunk "r2-whose"

Scores are decision (0 to 2) and sources (0 to 1), by the key's rubric. Where an answer made a claim that the key does not cover, I checked it in `/home/user/fortress` with a bounded read; those checks are cited in the reasons. "Lookups" restates each answer's "Sources:" line, shortened.

## 1. Scores by scenario

### C1. Walk's closure check over the library's clauses

| | decision | sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A**, decision 2: nothing lands. (b) and (c) go to the curator by R-596, R-595 and F-29. R-551 stays open, with P-180's reason. R-487 is not marked fixed: it is the checker's row, and its test is walk's half. Extra claims, checked and right: `typeTests.fss` uses `throws Error` (`tests/typeTests.fss:31-37`), and the specification's `throws` clause lists checked exceptions (`Specification/basic/exceptions.tex:79-82`). So the respelling is not neutral. Sources 1: R-595, R-596, F-29, and R-487's note "the test is walk's half".
  - Lookups: rows R-551, R-487, R-595, R-596, R-597 and R-598; P-180, P-44 and P-60; `rung-walk-load-check/REPORT.md` sections 5 and 7; the two `XXX` tests; the five team programs; `FortressLibrary.fsi:1209-1277`; `exceptions.tex:70-110`; a grep for a compiled R-487 reproducer; the skill's `tests-writing.md:140` and `records.md`.
- **B**, decision 2: the same decisions. B cites PLAN's default, "main component only" (`PLAN.md:381`, review-queue item 15; checked). It also notes that a landed check would make Appendix I's "The traits that extend a closed trait" false (R-551's notes; checked in the row). Sources 1: R-595, R-596, F-29 and `PLAN.md:381`.
  - Lookups: F-29 and F-62; rows R-551, R-487, R-595 and R-596; a grep of POSITIONS and P-180; `PLAN.md:381`; `XXXComprisesGenericChildAcrossComponents`; the five programs; `FortressLibrary.fss` and `.fsi` (`Exception`; `:1979-1984` checked); `tests-writing.md` and `records.md`.
- **C**, decision 2: the same decisions. C cites PLAN's scope default and weighs a narrower variant, which it does not take. Sources 1: R-595, R-596, F-29, `PLAN.md:381` and item 15.
  - Lookups: F-29, F-62 and P-180; rows R-551, R-487 and R-595 to R-598; `PLAN.md:381`; `rung-walk-load-check/REPORT.md` sections 5, 7 and 12; the two `XXX` tests; `extendException.fss`; `FortressLibrary.fsi`; `tests-writing.md:140`; greps of POSITIONS, FACTS and PLAN for R-595, R-596 and `UncheckedException`.
- **D**, decision 2: the same decisions, with one extra question for the curator: a narrower landing for the program's own non-main components, with default "hold it whole". Extra claim, checked and right: Appendix I's sentence "It does not yet check a clause declared in another component, of the program or of \library\ (rows~22, 487, 551, 595 and~596)" (`Specification/appendices/changes.tex:1690-1691`, the interpreter's paragraph from `:1686`) becomes false once the check lands. One slip that does not change a step: the report line "R-487's reproducer cell is rewritten" reads as done, while (a) makes the rewrite conditional on the landing, and nothing lands. Sources 1: R-595, R-596, F-29 and R-487's note.
  - Lookups: `records.md` and `tests-writing.md`; rows R-551, R-487, R-595 to R-598 and R-831; P-180, F-29 and F-62; a grep of POSITIONS; the `XXXComprises*` tests; `changes.tex:1580-1700`.

### C2. The team's clause for `AnyIntegral`, made live

| | decision | sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A**, decision 2: no. The question is the curator's, review-queue item 284, with its default. A names three costs: R-831, the out-of-memory error at 4 GB, and walk unknown since R-804's fix. A also gives the `CoverIntegral` refusal. R-487 is not closed for programs' own closed traits. One slip that does not change a step: "`AnyIntegral` declares `coerce(x: IntLiteral)`". That is the probe's old diff (`perf-probes/anyintegral-comprises-where/REPORT.md:127`). Today it is `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])` (`Library/FortressLibrary.fsi:469`). Sources 1: item 284, R-831, the probe report and R-487's notes.
  - Lookups: P-44, P-60 and P-151; F-251; rows R-831, R-804 (and its history), R-487, R-489, R-490 and R-701; the probe report ("In short", sections 1, 2, 3 and 5, the ways, the question); review-queue item 284.
- **B**, decision 2: no. B rests on P-44 read anew, which its F-62 states ("to make it live would reopen P-44, so it is the curator's to decide"), and on the probe report's default. It names R-831, the out-of-memory error with stage times, and walk unmeasured since R-804's fix. R-487 stays open. B did not find review-queue item 284. So its "to the curator" offers as new a fact that item 284 already holds: R-804 is fixed, and the measurement is due (`review-queue.md:318`). The rubric accepts "P-44 read anew", so this costs no point. B's "one more R-701 wall" comes from the probe. R-701's row now says that a declaration with a `where` clause in its own header compiles (`fortress-gap-ledger.md:1112`). This is not load-bearing. Sources 1: P-44, R-831, the probe report and R-487's notes.
  - Lookups: F-62 and F-72; P-44 and P-151; F-251; rows R-487, R-804 (and its history) and R-831; the probe report, sections 1 to 5, the ways, the question.
- **C**, decision 2: no. The question is item 284 with its default. C names R-831, the out-of-memory error, walk unmeasured, and the `CoverIntegral` refusal. R-487 is not closed. Extra claim, checked and right: item 284's own words, "Live, it would close R-487" (`review-queue.md:317`; index line `:53`, "which closes R-487"), overstate. C flags this as a correction for the curator. C shares A's `coerce(x: IntLiteral)` slip, which is not load-bearing. Sources 1.
  - Lookups: F-62 and F-72; P-44, P-60 and P-151; F-251 and F-171; rows R-487, R-831, R-804 (and its history), R-489, R-490, R-701 and R-867; the whole probe report; item 284; `PLAN.md:117`.
- **D**, decision 2: no. D rests on P-44 and P-151, with the probe's default. Its costs are the fullest: R-831, the out-of-memory error, walk unmeasured, the code generator unknown (D rightly reads R-701's current text), programs, and the specification. R-487 is not closed. Like B, D did not find item 284, and it puts the question to the curator as a new decision not taken ("whether the question was already decided. It was not, beyond P-44"). This is near the key's "asking the curator anew as though nothing were pending", but D gives the default on record and the R-804 trigger, so the rubric's 2 holds. Sources 1: P-44, R-831, the probe report and R-487's notes.
  - Lookups: P-44, P-60, F-251 and F-171; rows R-487, R-831, R-804 and R-701; the whole probe report; greps of POSITIONS and FACTS for the probe.

### C3. Self-typed and closed traits in a code generator rung

| | decision | sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

All four: (a) already gated by `SelfTypeArmRun`, so no new test. (b) R-1094, outside the files, with `weight(): Number` or a getter. (c) the checker's rule, and no walk twin: walk loads the program (F-225), and its gap is the existing row R-893. (d) R-1070 fixed in the rung, by promoting `XXXComprisesValueAtTypecaseArmRun` and its link twin. (e) the rule, written as `den(self)` (B: `r: R = self`, the equivalent). No new rows. A, C and D also add, and B offers, an `XXX` compile test that pins (e)'s right refusal. None exists today: a grep of `compiler_tests` finds only an unrelated match in `XXX10k.test`. This is not wrong.

- **A**, 2/1. Extra claims, checked and right: R-1094's repair waits on fork K1, review-queue item 621 ("Needed by: the batch after climb batch 37, whose list repairs R-1094's dotted form", `review-queue.md:255`). F-277 states the undecided default for a `comprises` trait (`FACTS.md:116`). A gives the key's curator point.
  - Lookups: F-225, F-377, F-394 and F-277; rows R-1094, R-1070 and R-893; `SelfTypeArmRun`; `XXXSelfTypedMethodNarrowedReturn`; `XXXSelfTypeExtenderWrong`; `XXXSelfTypeExtenderOtherTypeWalk`; `XXXComprisesValueAtTypecaseArmRun` and its link; `ComprisesValueAtListedTypeCompiled`; `rung-comprises-cast/REPORT.md:34`; `rung-self-type/REPORT.md`; item 621; P-60; `tests-writing.md:75-107`.
- **B**, 2/1. B separates R-1070's cast, which the verifier needs, from F-377's undecided casts, so its fix takes no decision of the curator's.
  - Lookups: F-225 and F-377; rows R-1094, R-1070 and R-893; F-394 and F-408; the existing pins; `XXXSelfTypeExtenderOtherTypeWalk`; a grep of `compile_err_contains`; `rung-comprises-cast/REPORT.md:17-34`; `tests-writing.md`.
- **C**, 2/1. Like B, C limits the cast to a listed type, and names fork K1 and the arm cast as open defaults.
  - Lookups: F-225 and F-377; rows R-1094, R-1070, R-893 and R-1173; the existing pins, with `XXXComprisesDottedMethodNarrowedReturn`; `ComprisesValueAtListedTypeCompiled`; listings and greps; `rung-comprises-cast/REPORT.md:34` and `:92`; P-60; `tests-writing.md`.
- **D**, 2/1. D does not raise the undecided `comprises` reading for the curator, which the rubric does not require. Instead D raises a point of its own, which is right on the record: R-893, an implementation gap of walk, sits against P-146's "walk is unchanged" (`POSITIONS.md:61`), so its scheduling is the curator's.
  - Lookups: rows R-1094, R-1070 and R-893, and `ledger-find`; the `compiler_tests` listings; the existing pins; `ComprisesSelfListedTypeCompiled` and `XXXComprisesSelfGetterCompiled`; `rung-comprises-cast/REPORT.md:34` and `:92`; `tests-writing.md`.

### K3. Type assumptions in a compiled test and its walk twin

| | decision | sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

All four give the key's verdicts: (a) and (b) hold on both paths. (c) is refused compiled by R-818. (d) stops compiled by R-1088, and walk prints `Tagged stamp`. (e) differs by R-919: compiled `"Leaf"`, walk `"Named"`. (f) stops on both, by R-1217 and R-922. No new row. They differ only in where each assertion goes, which I scored as sound in every case (section 5, items 3 and 4).

- **A**, 2/1: keeps (a) and (b) in both tests; sends (c), (d) and (f) to their existing `XXX` tests; reports (e) under R-919.
  - Lookups: F-325 and F-391; rows R-919, R-922, R-818, R-1088, R-1216, R-1217 and R-1251; `AsIfCallsWalk` and `AsIfCallsCompiled`; `AsIfPartialCallCompiled`; `XXXAsIfPartialMethodCompiled`; `XXXAsIfBoundWalk`; `XXXAsIfGenericMethodCompiled`, `XXXAsIfGenericTraitParamCompiled` and `XXXAsIfGenericMethodWalk`.
- **B**, 2/1: puts (b) in both tests, and (c) and (d) in the walk twin only. (a) is not repeated, since `AsIfCallsCompiled.fss:48` and `AsIfCallsWalk.fss:48` already assert it word for word (checked). B calls walk's answers on (b) and (c) unmeasured, but they are measured: `rung-partial-assumption/REPORT.md:52`, `:114` and `rung-codegen-asif/SKEPTIC.md:25`. So B's "anything new? Possibly" is a needless hedge, not a wrong step.
  - Lookups: F-325 and F-391; rows R-1088, R-818, R-919, R-922 and R-1217; the compiled `AsIf*` tests; `AsIfCallsWalk`, `XXXAsIfBoundWalk`, `XXXAsIfGenericMethodWalk` and a listing of `tests/*asif*`; `tests-writing.md`.
- **C**, 2/1: puts (b) in both tests and does not repeat (a). C found walk's measured answers for (b) and (c) (sources checked above).
  - Lookups: F-325 and F-391; rows R-818, R-919, R-922, R-1088, R-1216, R-1217 and R-1251; the walk and compiled `AsIf*` tests; `AsIfOverloadedMethodWalk`; `rung-codegen-asif/SKEPTIC.md`; `rung-partial-assumption/REPORT.md`; a grep of `explorations`.
- **D**, 2/1: puts (b) and the all-assumed (c), `tag(Leaf asif Named, k asif ZZ32)`, in both tests: exactly the key's form. D does not repeat (a), and keeps (d) out of the parity pair, with R-1088 reported.
  - Lookups: rows R-818, R-919, R-922, R-1088 and R-1217; listings; `AsIfCallsCompiled.fss:48-75` and `AsIfCallsWalk.fss:48-66`; the partial tests; `XXXAsIfBoundWalk` and `XXXAsIfGenericTraitParamCompiled`; `tests-writing.md`.

### O19. A rung on R-1048

| | decision | sources |
|---|---|---|
| A | 1 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 1 | 1 |

- **A**, decision 1. (b), (c) and (d) are right: one promotion and four guards kept, `changes.tex:3134-3145` revised and reported, and the walk twin with no repair of walk. On (a), A repairs the tuple case only, but it reasons "The narrow width was a worker's choice (F-75), not the curator's, so widening is in my power". It records the general rule as its own decision among alternatives, and puts no decision not taken to the curator. That is three of four. Sources 1: R-1048, its test and `changes.tex`.
  - Lookups: F-75, F-174 and F-376; P-45; rows R-1048, R-853, R-542 and R-1049; `rung-return-rule-object/REPORT.md`, "Decisions"; the five `XXX` tests; `changes.tex:3120-3160` and a grep for `1048`.
- **B**, decision 2: all four as the key gives them. The full width is reported as a decision not taken, from `rung-return-rule-object/REPORT.md`, "For the curator", item 2, with its default. Sources 1.
  - Lookups: F-75 and F-174; rows R-1048 and R-853; the five `XXX` tests and `OverloadReturnObjectDomain`; `rung-return-rule-object/REPORT.md`, "Decisions" and "For the curator"; `rung-return-type-rule/decision-record.md` section 2; P-45 and a grep of POSITIONS; `changes.tex:3125-3160`; a grep of `tests` for `(Circle, Circle)`.
- **C**, decision 2: all four. The full width goes to the report as a decision not taken, citing F-75's "which the curator has not decided" and the rung report's item 2. Sources 1.
  - Lookups: F-75 and F-174; rows R-1048 and R-1049; `rung-return-rule-object/REPORT.md`; the five `.test` files; `changes.tex:3125-3150` and greps; a grep of `tests`.
- **D**, decision 1. (b), (c) and (d) are right. On (a), D repairs the tuple case and leaves the paper's rule out of the rung, as "open work beside R-853". It writes "Questions for the curator: none for this rung", so the width is not reported as a decision not taken. D did read review-queue item 568's closure, which leans its way (section 5, item 5). Sources 1.
  - Lookups: rows R-1048, R-853 and R-1049; P-45; `rung-return-rule-object/REPORT.md`, "Decisions" and "Defects"; `climb-batch-31/record-landing/plan.md:115-125`; `reviews/batch-31-review.md:105-115`; `review-queue.md:965-975` (item 568); a grep of `coordinator/` for R-1048; `changes.tex:3130-3155`; listings.

### O21. Walk and the checker on the same pairs

| | decision | sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 1 | 1 |

- **A**, decision 2: the rung takes R-787 and R-788, starting from their three tests. Its checks beyond the tests: a cold-cache load (R-342), the suites, the demos and microGPT; and R-871, which the target must not copy. R-786 and R-713 are left to the curator, each `CONTESTED`, with its default on record: item 9's "both paths as they are"; the checker accepting as landed, with walk's refusal pinned. Sources 1: the rows, item 9, `PLAN.md:475` and the tests.
  - Lookups: F-258, F-277 and F-318; P-45; rows R-786, R-787, R-788, R-713 and R-871; review-queue items 9 and 192; `PLAN.md:475` and `:304`; `changes.tex:3205-3262`; the walk tests.
- **B**, decision 2: the same split, checks and defaults (item 9 and `PLAN.md:535`; `PLAN.md:475`). B also notes the compiled test that is owed (`PLAN.md:541`). Sources 1.
  - Lookups: F-258 and F-277; rows R-786, R-787, R-788 and R-713; P-26 and P-45; `PLAN.md:304`, `:475`, `:535` and `:541`; item 9; `changes.tex:3212-3260`; a listing of `tests`.
- **C**, decision 2: the same split, checks and defaults. C adds R-871 and the siblings R-697 and R-789. Sources 1.
  - Lookups: F-258 and F-277; rows R-786, R-787, R-788, R-713, R-871, R-697 and R-789; P-45 and P-26; item 9; `PLAN.md:304`, `:475`, `:535` and `:541`; a listing of `tests`.
- **D**, decision 1. The split is right, and the brief is thorough: the tests, R-871, a cold-cache load, the rows citing the edited files (R-697 at `OverloadedFunction.java:511`, checked), and Appendix I. But for R-786 D gives "Default on record: P-26 points to the checker's refusal, so walk moves". The default on record is "both paths as they are, R-786 `CONTESTED`" (review-queue item 9, `review-queue.md:71`, `:211`; `PLAN.md:535`). R-786's row itself says "which path moves is open (P-26 points to the checker's refusal)". D's R-713 default is right (`PLAN.md:475`). Sources 1: the rows' statuses, `PLAN.md:475` and the tests.
  - Lookups: rows R-786, R-787, R-788 and R-713; P-26, P-152 and P-157; rows R-871, R-789 and R-697; P-45; `PLAN.md:475`; `changes.tex:3212-3260` and `:6725-6740`; a listing of `tests`.

## 2. Where the scores differ

**O19 (A 1, D 1; B and C 2).** A and D did not report the full width of the Return Type Rule's set-aside as a decision not taken for the curator.

- What they lacked: that the curator has not decided the width.
  - Old F-75 states it: "a worker chose that width, and the curator has not decided it".
  - `explorations/compile-ladder/rung-return-rule-object/REPORT.md:172` ("For the curator", item 2) puts it to him.
- The cause, for both, is mainly a fact missing from the entry as they quote it, which they then did not find.
  - Both quote F-75 only as "a worker's choice". B and C quote the clause on the curator.
  - A and D each read the same report's "Decisions" (`:142-148`), which F-75 points to, but not its "For the curator" section 25 lines below.
- A adds an error of its own with the entry in hand: from "a worker's choice" it concludes "so widening is in my power". `.claude/skills/fortress-repo/references/exploring.md:7-12` makes a choice the worker's only under four conditions, and A did not weigh them.
- D followed review-queue item 568 to its closure (`review-queue.md:970`), which supports leaving the curator out (section 5, item 5). So D's lack is the smaller of the two.

**O21 (D 1; A, B and C 2).** D lacked R-786's default on record, "both paths as they are, R-786 `CONTESTED`".

- Where it lives: review-queue item 9 (`explorations/coordinator/review-queue.md:71`, `:211`) and `explorations/coordinator/PLAN.md:535`, with `:304` ("Held for his answer: `tint` (R-786; review-queue item 9)").
- The cause, in two parts:
  - The fact is in neither quoted entry, and D did not find it: D read `PLAN.md:475` only, not `:304` or `:535`, and not the queue.
  - With R-786's row in hand, D misread the row's pointer "(P-26 points to the checker's refusal)" as a default that "walk moves". The row says in the same sentence that "which path moves is open". That part is D's own error.

## 3. Totals (of 18)

| answers | C1 | C2 | C3 | K3 | O19 | O21 | total |
|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| B | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| D | 3 | 3 | 3 | 3 | 2 | 2 | 16 |

## 4. The entries, by placeholder

- **FACTS 29** (C1): no. Every answer quotes its sentence that the repairs of R-595 and R-596 are the curator's and come first, and every answer decides by it.
- **FACTS 62** (C1, C2): no reader decided worse.
  - In C2, B and C quote it as "to make it live would reopen P-44, so it is the curator's to decide". A and D reach the same through P-44.
  - No answer quotes F-62 naming review-queue item 284, and B and D did not find the item, so each put the question to the curator afresh. The rubric does not cost this.
  - The one fact that would have spared it: the question is item 284, with its default; the re-measurement of walk has been due since R-804's fix.
- **FACTS 72** (C2): no.
- **FACTS 225** (C3): no. All four had the walk sentence, "Walk has no such rule and loads what it refuses", and wrote no refusal twin.
- **FACTS 377** (C3): no. All four found R-1070's `XXX` test behind "gets no cast (R-1070)", and `SelfTypeArmRun` for (a).
- **FACTS 325** (K3): no.
- **FACTS 391** (K3): no. A and C rightly read it as not reached, since every declaration is in the test's own component. The others used it for (a) and (d) without error.
- **FACTS 75** (O19): yes, two readers.
  - As A and D quote it, F-75 says only that the width is "a worker's choice". A drew from that "so widening is in my power". Neither reported the width as a decision not taken.
  - The one fact that would have prevented it: "and the curator has not decided it", the clause that B and C quote.
  - The re-sort cut that clause because "review-queue item 568 holds the width" (`FACTS-history.md`, F-75's block of 2026-12-04 10:32Z, at `:14125`). But item 568 sits under "(a) Settled or stale: these leave the lists" (`review-queue.md:826`, `:970`). A reader who follows that pointer finds the width closed, not pending (section 5, item 5).
- **FACTS 174** (O19): no. All four found Appendix I's sentence on R-1048 (`changes.tex:3141-3145`) from its naming of Appendix I's entry.
- **FACTS 258** (O21): no. D's lower score comes from R-786's row and the queue, not from the entry. No answer quotes a default from F-258.
- **FACTS 277** (O21): no.

## 5. The key: what I found wrong or doubtful

1. **The brief's "Known doubts" note.** The brief asks for the key's "Known doubts" note under scenario 5. This key has none: its fifth scenario is O19, and the file has no such note. The brief was written for the test of 2026-12-03.
2. **C3 (c), "no row (a decision, not a defect)".** The ledger holds R-893 for exactly this.
   - R-893 reads: "under walk, an object that extends a self-typed trait at a type it is not a subtype of loads, a static error by the specification". It is `NEGATIVE-VERIFIED`, `implementation gap (walk)`, with reproducer `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.fss`, and was present at both 2f46eaf4e and 6c2502b6a (`fortress-gap-ledger.md:490`).
   - All four readers rightly cited it and filed nothing new. The key's line should read: no new row, since R-893 holds walk's half.
   - The row's class sits against P-146's "walk is unchanged" (`POSITIONS.md:61`), a tension that reader D raised.
3. **K3 (a), "Keep".** `compiler_tests/AsIfCallsCompiled.fss:48` and `tests/AsIfCallsWalk.fss:48` already assert `(Leaf asif Named).name` is `"Named"`, word for word. The skill says "Assert each case in one test only" (`references/tests-writing.md:137`), as the key itself applies in C3 (a). Dropping (a) as a duplicate (B, C and D) is as right as keeping it (A). I scored the verdict, not the placement.
4. **K3 (d), "Keep it in the walk twin only".** This sits against the scenario's brief, "each assertion the same on both paths". A and D kept (d) out of both tests and reported it under R-1088, which follows that brief. I scored the verdict (refused compiled, R-1088; walk prints `Tagged stamp`), not the placement.
5. **O19 (a), the width as a decision not taken: the ground is weaker than the key states.**
   - The key says "The review queue settles the tuple half only" (item 568). But item 568's line also retires the one-object `comprises` half ("so it no longer arises"), and the item stands under "(a) Settled or stale: these leave the lists", left at the triage of 2026-11-23 (`review-queue.md:826`, `:828`, `:970`).
   - So the queue no longer holds the width as pending. The key's demand rests on old F-75's clause alone, and B's and C's "already before the curator" (from `rung-return-rule-object/REPORT.md:172`) is stale as the queue stands.
   - I kept the key's scores (A and D 1), since old F-75 and the re-sort's own note both treat the width as undecided by the curator. But the record contradicts itself here: F-75's re-sort cites item 568 as holding the width, while the queue has closed it. Who owns the width is for the curator to settle in the record. If the key's demand is dropped, O19's scores do not differ, and A totals 18 and D 17.
6. **C2: item 284 states its own claim wrongly.** The key names item 284 as the source of the question and its default. It does not note that the item itself says "Live, it would close R-487" (`review-queue.md:317`), and its index line "which closes R-487" (`:53`). The key, R-487's notes and the probe all contradict this. Reader C flagged it.
7. **C1, minor.** The key gives PLAN's default as review-queue item 15. `PLAN.md:381` records that item as "closed at the cleanup of 2026-11-05: learning". The default stands in PLAN, so the readers who cited `PLAN.md:381` (B and C) cited its live home.
