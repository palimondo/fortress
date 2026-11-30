<!-- Post-mortem, for the curator, of gap-ledger row 932: why the native arrays' unchecked subscript, a design of the team's, was filed, fixed in `b465ba04a` and defended as a defect; written 2026-11-30 from `evidence/`, each cause checked at its source. -->

# Row 932: a design fixed as a defect

Marks: **checked**, I read it at its source; **shown**, a file in `evidence/` shows it; **inference**, my reading. Times are UTC. "Line N" is a line of the coordinator's transcript, which `evidence/view.py` prints.

## 1. The answer in short

- Row 932 was no defect. The team made the native arrays' subscript unchecked, and a raw Java exception is what that design gives (the curator's ruling, 2026-11-30 05:38) (checked).
- The rung that moved the arrays onto a new store filed the row on 2026-11-08. It compared the subscript with a vector's and wrote its own fix into the row (checked).
- Every later stage took that fix as its task. No rule asks whether the team meant a behaviour (checked), and no brief did (shown).
- On 2026-11-23 the review queue's triage settled the row's item with "P-180 answers it: ... the row's own fix" (checked).
- On 2026-11-30 the coordinator held two positions, each twice: replace the fix by a conversion of the JVM's error, at the helper (04:38) or the store (05:19); keep the fix (05:08, 05:16). It never said the raw exception is no defect. It first read the row at 05:16 (checked).
- In the running run 2, row 1006 needs the curator's word: its fix deletes a refusal that a team comment states as a rule (checked).

## 2. What happened, in order

- 2026-11-08 07:37, `a6c884cd80`, climb batch 28, rung A: the arrays' elements move into a Java-backed store (the store), in place of walk's glue classes (walk's Java classes for the native objects). Its brief kept the team's subscript lines (`CLIMB-BATCH-28.md:561`) and asked for a test "subscripted out of bounds" (`:570`) (checked).
- The same commit files row 932: an out-of-bounds subscript "ends the run with a raw `java.lang.ArrayIndexOutOfBoundsException`, which no catch sees ..., where a vector's subscript raises `FailCalled`". Its notes call `get` "the api's unchecked indexing", say "At 157323e5 the immutable array's glue checked the index" (the glue sentence), and end "Fix: subscript through `offset(i)`" (checked, ledger line 756 at `a6c884cd80`).
- 08:48: the batch's points reach the coordinator (checked, line 2728); its plan asks only where to repair (checked, `PLAN-history.md:2116`).
- 2026-11-23 08:48: P-180, a defect is fixed as the work goes. 11:50: the queue's triage settles item 417, row 932's, by P-180 (checked, `14fc69873f`, `review-queue.md:890`).
- 2026-11-29 17:11: the curator's go for "low-hanging fruit" (shown). 17:27: the triage classes row 932 `small` (checked, `plan-37/triage/slice-5.md:72`). 18:33: the Fable check, the review of the batch record before launch, finds "No decision" (checked, `climb-batch-37-review.md:28`).
- 2026-11-30 00:30: rung A's worker edits the lines; 02:02: `b465ba04a` lands; 02:10: the row closes (checked). 04:00: the post-batch review calls it "not consequential" (checked, `batch-37-review.md:111`).
- 04:36: the curator asks whether leaving the check out was part of the performance story (checked, line 38601).
- 05:38:52: the ruling: "That was simply not an error. ... this is the underlying performance linchpin. It doesn't need the checks" (checked, line 39163).

## 3. Each stage: what it had, what it was asked, what it did

Three signs of the team's intent were open to every stage (checked):
- The four subscript lines are the team's (`git blame`: `^5a68404fdf`, before `a874948ac`).
- They override the inherited checked subscript, `get(offset(i))`, with an explicit `get`.
- The team's api calls `get` "0-based non-bounds-checked indexing" (`a874948ac:Library/FortressLibrary.fsi:1271`), the line the row cites.

Five agents read the glue sentence before the fix landed (shown, `transcript-index.md`, B). No brief asked whose defect a row was or where its repair belonged (shown). None asked whether the team meant the behaviour (checked in four briefs).

- **The filer.** Its skill says to record each defect it measures (`tests-writing.md:83`) (checked). It measured a difference from a vector and named a fix.
- **Triage worker 5.** `small` is "the row or the code shows what it is; no decision is needed"; "Do not open the specification or the papers to judge a design" (checked, `triage/brief.md:22`, `:32`). The class `decision` covers "two of the designers' sources against each other", as the api's checked `Array1` and the team's lines were; but the row read as a bug with its fix. It wrote "Adds a bounds test to every subscript of these arrays; time the model if the planner cares" (checked).
- **The planner.** "Take the rows classed `small`", with "the fix as the triage gives it" (checked, `planner-brief.md:17`, `:19`). It told the curator "The library's other arrays already test their subscripts so" (checked, `CLIMB-BATCH-37.md:466`).
- **The Fable check.** "is the fix what the row and the triage say" (checked). It took the glue sentence as support: "the row notes that the team's glue checked the index. No decision" (checked).
- **Rung A's worker.** Each fix "with its way in its row and in the triage", building "the api's checked subscript of Array1 for row 932" (checked). It recorded the lines as the team's and built the row's fix, weighing no other (shown).
- **Rung A's skeptic.** It confirmed each line "as the team wrote it" and judged only that the failure became catchable (checked, `SKEPTIC.md:10`, `:16`). The post-batch review judged only the test's form (shown).

Why (inference): each brief asked whether a fix was small and needed no decision. The row's own fix, the settled queue item and P-180 made the record look settled.

## 4. The instructions missing, or pointing the wrong way

- **Missing: a check of the team's intent.** P-7 and P-26 say the revival finishes what the team intended, and when its code counts. Neither skill asks a worker whether a behaviour of the team's code that differs from a sibling's was meant (checked, by grep).
- **Not used: the ledger's own rules.** The template has the kind `deliberate`, and allows `NEGATIVE-VERIFIED` only where "the specification settles it" (checked, `fortress-gap-ledger.md:15`, `:21`). Row 932 was `NEGATIVE-VERIFIED` with the specification `silent`, as 76 open rows are today (checked). As `CONTESTED` the triage would have classed it `decision` (inference).
- **The wrong way: a row that names its fix.** The triage's "the row ... shows what it is", the plan's "the fix as the triage gives it" and rung A's "its way in its row" passed the filer's fix on as the task (checked).
- **The wrong way: P-180 read as choosing the fix.** It says a defect is fixed. The queue's triage used it to say how (checked).
- **Not found:** a rule on a defect that a worker's own change makes, or on editing the team's lines (shown, `chain.md`).

## 5. The coordinator on 2026-11-30

- 04:24:10: it told the curator the fix was a gain, without having read the row (checked, line 38511).
- 04:38:09: its brief for the bounds review (`explorations/reviews/native-array-bounds-check-2026-11-30.md`) said the team "wrote the unchecked subscript explicitly" and asked for its intent. It also asked for "the ways to get the right error", which assumes the raw exception is wrong, and gave no row text (checked, line 38622). The reviewer never read the row's text (shown).
- 04:38:31: it told the curator "The team wrote the native array's subscript without a check, on purpose", before any evidence. In the same message its "way that I expect to be right" was to "keep the team's unchecked subscript, and turn the JVM's own out-of-bounds error into the library's error where the native helper is called", and it promised "one ask: take the fix back, or replace it" (checked, line 38631). The ruling refuses that way too.
- 05:05:31: the compaction. Its summary kept the promise and the "expected right way", the same conversion (checked, line 38755). It lost nothing that the evidence shows; what it kept was wrong by the ruling.
- 05:08:01: after the review's "keep `b465ba04a` as landed" (checked, line 38796), the ask: option 1, "Keep the fix", recommended; option 2, the conversion in the helpers; option 3, the team's lines, which "brings a defect back" (checked, line 38906). It turned from its own way to the review's. A failure to weigh: the review's evidence, a later team commit alike on all three objects and the api's "non-bounds-checked", fits the ruling, and the coordinator took the review's conclusion (inference).
- 05:16:51: to "Is that even a question?": "It was not a question, and the fix stays. The positions settle it", by P-26, the library's way and P-180; taking the fix back "should never have been on the list" (checked, line 38990). A failure to read: 2.4 s later the curator asked "why was that in the gap ledger to begin with?" (checked, line 38993); his question was whether the row was a gap (inference). P-180 assumes a defect and cannot settle that.
- 05:16:58: its first read of row 932 (checked, line 38995). 05:17:24: "half of the defect was made by that same rung"; the glue "raised a Fortress error"; "As a defect, yes" (checked, line 39004). The glue raised walk's internal `InterpreterBug` (checked, `PrimImmutableArray.java:69` at `157323e5`), which walk's `try` does not catch (checked, `Evaluator.java:1323` at `a874948ac`). The glue sentence led it to "the revival broke it".
- 05:17:28: the curator ordered the fix removed. 05:19:06: the coordinator launched an Opus worker to remove it and also repair the store (checked, line 39017), and told him the store "will raise a Fortress error" (checked, line 39025): its 04:38 conversion again, moved to the store. That went beyond the order. At 05:34 it briefed this report in the same frame. After the ruling it stopped the worker (05:39:17) and deleted its tree (05:39:37); nothing of it lands (checked, lines 39167, 39187).
- By cause: not reading the row until asked is a failure to read; taking the review over the curator's question is a failure to weigh. In each position it treated the raw exception as a defect (checked, lines 38631, 38906, 38990, 39025).

## 6. How far the same fault reaches

The audits read git only and reproduced no defect on the team's tree (shown). They asked whose defect each fix repairs, not whether each is a defect by the team's intent.

- Run 1, 27 rows: 20 the team's defect repaired at its cause; 4 the revival's, at its cause; 2 a revival defect covered at a team file (932, 1116); 1 not established (824) (shown, `audit-run1.md`).
- Run 2, 27 planned rows: 23, 3 and 0 of the same; 1 team line edited against a sign of the team's intent (1006) (shown, `audit-run2.md`).
- **Row 1116.** The revival's `OneLibraryJUTest` fails by design without the one library; the fix adds an exclude line to each of the team's two test sweeps (checked, `731c90a2bb`). By row 932's question: those lists hold the team's own excludes in the same form (shown).
- **Row 824.** The fix writes `[\E\]` in the team's comprehension (`Library/PureList.fss:73`) to cover walk's rule for an unwritten static argument, which the revival wrote (shown). By row 932's question: the team wrote the unwritten form here and in `List.fss:150`; what type it meant the result to take is not shown. A walk run of the old `XXXPureListStridedSubscriptObjectsWalk.fss` on a build of `75cca6683` settles whose defect.
- **Row 1006.** The plan deletes walk's refusal of `a^b!`, with the team's comment that calls it "a static error ... For example, a^b!" (checked, `Evaluator.java:966-967`, `:974-977`). The team refuses it again at `:1270-1273`; the specification refuses only "a subcripting or an exponentiation" after a power (checked, `juxtameaning.tex:150-151`). By row 932's question: the team's code says it meant the refusal, and P-26 counts a comment that states a rule (checked).

## 7. The findings, by what each needs

**The curator's decisions.**

1. **Row 1006, before run 2 lands.** Two of the team's sources disagree, and the skill gives each such conflict to the curator (`exploring.md:7`) (checked).
   - (a) Land it as planned: `n^2!` runs; the team's comment and branch go. Cost: none now; a revert if he rules for the team.
   - (b) Hold row 1006's commit out of the landing and keep the row open for his ruling. Cost: one commit dropped; its test stays `XXX`.
2. **The reach of the ruling.** It says the exception "should never occur if all the other checks are correct". For a program's own subscript of an array that `array` makes at a type that is no number type, of `args` or of a varargs list, no check comes first: the factory hands back the native object, in the team's tree as today (checked, `a874948ac:Library/FortressLibrary.fss:2240-2243`; row 939). He was shown `array[\String\](2)[5]` at 04:24 (checked).
   - (a) As given: such a program ends with Java's exception, as in the team's tree. Cost: none.
   - (b) As given, plus a ledger row that these arrays reach programs unchecked. Cost: one row, and a decision later.

**The others.**

- `b465ba04a`'s four lines, its test `NativeArraySubscriptBoundsWalk` and F-415 go; rows 932 and 939 are marked no gap. Needs: a repair.
- Item 417's line in the review queue is now wrong. Needs: a repair.
- The bounds review's "not the team's performance design" contradicts the ruling. Needs: a line at its head pointing here.
- The ruling. Needs: a POSITIONS entry in the curator's words of 05:38:52.
- Row 824. Needs: the walk run of section 6. Row 1116. Needs: nothing.
- No rule asks for the team's intent. Proposal (mine): one line in the triage's and the Fable check's briefs: "Where the behaviour is the team's own code, written on purpose, class the row `decision`."
- A `silent` specification under `NEGATIVE-VERIFIED`. Proposal (mine): `ledger.py` refuses the pair, which would have made row 932 `CONTESTED`.
