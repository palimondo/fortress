<!-- Post-mortem of gap-ledger row 932, for the curator, written 2026-11-30. -->

# Row 932: a design fixed as a defect

I checked every statement at its source, unless its sentence says that it is my reading. The sources are listed at the end of each section.

The coordinator's note, added after the report was written: a scout then dated the sources for row 1006. The specification's sentence (2009), the compiled checker's check (2011) and the 2012 restart give the narrow rule, all later than walk's refusal of 2008. So the first decision of section 7 is settled by the team's later word, and the fix landed as planned with climb batch 37b.

A native array is one of the three low-level library arrays under vectors, lists and program arguments.

## 1. The answer in short

- Row 932 was not a defect. The team left the native arrays' subscript without a bounds check on purpose, and a raw Java exception is what that design gives. The curator ruled so on 2026-11-30.
- The rung that moved the arrays onto a new store filed the row on 2026-11-08. It compared the subscript with a vector's, and wrote its own fix into the row.
- Every later stage took that fix as its task. No rule and no brief asked whether the team meant it.
- On 2026-11-23 the review queue's clean-up settled the row with its own fix.
- On 2026-11-30 the coordinator held two positions, each twice. One replaced the fix with a conversion of the Java error. The other kept the fix. It never said that the raw exception is no defect.
- In the running run 2, the fix for row 1006 needs the curator's word. It deletes a refusal that a team comment states as a rule.

### Sources

1. Each point's sources are listed under the section that tells it.

## 2. What happened, in order

- On 2026-11-08, rung A of climb batch 28 moved the arrays' elements into a Java-backed store, which I call the store. It replaced walk's glue classes, its Java classes for the native objects.
- The same commit filed row 932. It says that an out-of-bounds subscript ends the run with a raw Java exception, which no catch sees, unlike a vector's.
- The row's notes say that the immutable array's old glue checked the index, which I call the glue sentence. They end with the fix, a subscript through the library's checked offset method.
- On 2026-11-23 the curator ruled that a defect is fixed as the work goes, which is P-180. The same day, the review queue's clean-up settled the row's item by P-180, with the row's own fix.
- On 2026-11-29 the curator gave the go for a batch of "low-hanging fruit". The triage, six workers sorting rows by fix size, classed row 932 as small. The Fable check, a Fable model's review before the launch, found no decision in it.
- On 2026-11-30, rung A of climb batch 37 landed the fix, commit b465ba04a. It made the three native subscripts check their bounds, and the row closed.
- At 05:38 UTC the curator ruled. He said: "That was simply not an error." He also said: "this is the underlying performance linchpin. It doesn't need the checks."

### Sources

1. The store: commit a6c884cd80, at 07:37 on 2026-11-08.
2. The row as filed: explorations/fortress-gap-ledger.md line 756 at a6c884cd80.
3. P-180 and its date: explorations/coordinator/POSITIONS-history.md, section P-180, 08:48 on 2026-11-23.
4. The queue's settlement: commit 14fc69873f at 11:50 on 2026-11-23, and explorations/coordinator/review-queue.md line 890.
5. The go: the coordinator's transcript, line 37553, at 17:11 on 2026-11-29.
6. The triage's class: explorations/compile-ladder/plan-37/triage/slice-5.md line 72.
7. The Fable check: explorations/coordinator/climb-batch-37-review.md line 28.
8. The fix and the close: b465ba04a at 02:02 and ee5ef67b05 at 02:10, on 2026-11-30.
9. The ruling: the coordinator's transcript, line 39163, at 05:38:52.

## 3. Each stage: what it had, what it was asked, what it did

Three signs of the team's intent were open to every stage.

- The four subscript lines are the team's own.
- They replace the inherited checked subscript with an explicit call of the unchecked method.
- The team's api calls that method "0-based non-bounds-checked indexing", and the row cites that line.

Five agents read the glue sentence before the fix landed. None of the six briefs asked whose defect a row was, where its repair belonged, or whether the team meant the behaviour.

- The filer. Its brief asked for an out-of-bounds test, and its skill says to record each defect that it measures. It measured a difference from a vector, and named a fix.
- Triage worker 5. Its brief called a row small when "the row or the code shows what it is", and said not to open the specification to judge a design. Its class for two designers' sources that disagree fit the api and the team's lines, but the row read as a bug with its fix named.
- The planner. Its brief said to take the small rows, with the fix as the triage gives it.
- The Fable check. Its brief asked whether each fix is what the row and the triage say. It read the glue sentence as support, and wrote "No decision".
- Rung A's worker. Its brief gave each fix "its way in its row and in the triage". It recorded the lines as the team's, built the row's fix, and weighed no other way.
- Rung A's skeptic, which checks a rung's change, confirmed the lines as the team's. It judged only that the failure became catchable.
- The post-batch review wrote only about the form of the row's test, and called its closing not consequential.

This is my inference about why. Each brief asked whether a fix was small and needed no decision. The row's own fix, the settled queue item and P-180 made the record look settled.

### Sources

1. The lines are the team's: git blame of ProjectFortress/LibraryBuiltin/NativeArray.fss before the fix, lines 17, 19, 29 and 39.
2. The api's words: Library/FortressLibrary.fsi line 1271 at the team's last commit, a874948ac.
3. The five reads: the transcripts of triage worker 5, the planner, the Fable check, rung A's worker and its skeptic.
4. The six briefs: plan-37/triage/brief.md, plan-37/planner-brief.md, and the first messages of the Fable check, rung A's worker, its skeptic and the post-batch review.
5. The filer's brief and skill: CLIMB-BATCH-28.md lines 561 and 570, and the fortress-repo skill, references/tests-writing.md line 83.
6. The triage brief: brief.md lines 22, 25 and 32.
7. The planner's brief: planner-brief.md lines 17 and 19.
8. The Fable check: climb-batch-37-review.md line 28.
9. Rung A's worker: its brief, and rung-library-arrays-strings/REPORT.md lines 90 and 142.
10. The skeptic: rung-library-arrays-strings/SKEPTIC.md lines 10 and 16.
11. The post-batch review: explorations/reviews/batch-37-review.md, its lines on row 932, among them line 111.

## 4. The instructions missing, or pointing the wrong way

- Missing, a check of the team's intent. P-7 and P-26 say that the revival finishes what the team intended, and when its code counts. Neither skill asks a worker whether a behaviour of the team's code was meant.
- Not used, the ledger's own rules. Its template has a kind for deliberate behaviour. It allows the status "negative, verified", for a confirmed defect, only where the specification settles the question. Row 932 had that status with a silent specification, as 76 open rows have today.
- This is my inference: as a contested row, an open question, the triage would have held it for a decision.
- The wrong way, a row that names its own fix. The triage, the plan and rung A's brief each passed the filer's fix on as the task.
- The wrong way, P-180 read as choosing the fix. P-180 says that a defect is fixed. The queue's clean-up used it to say how.
- Not found, a rule on a defect that a worker's own change makes, or on editing the team's lines. A scout's search found neither.

### Sources

1. P-7 and P-26: explorations/coordinator/POSITIONS.md.
2. The missing check: a search of both skills and of POSITIONS for "on purpose", "intent", "deliberate" and "by design".
3. The template: explorations/fortress-gap-ledger.md lines 15 and 21. The 76 rows: a grep for that status beside a silent specification.
4. The class for contested rows: plan-37/triage/brief.md line 25.
5. The fix passed on: triage brief.md line 22, planner-brief.md line 19, and rung A's brief.
6. P-180 used for the fix: review-queue.md line 890.
7. The rules not found: evidence/chain.md, its section "Not found".

## 5. The coordinator on 2026-11-30

At 04:36 UTC the curator asked whether leaving the check out had been part of the performance story. The coordinator then launched a reviewer, whose report I call the bounds review. The brief asked for the team's intent, but also for "the ways to get the right error", which assumes that the raw exception is wrong. It gave no text of the row, which the reviewer never saw.

Then, before any evidence, the coordinator told the curator that the team wrote the subscript unchecked on purpose. Yet the way it expected to be right kept the team's lines and turned the Java error into the library's error at the native helper. I call this the conversion. It was its first position, which the ruling refuses too. It promised an ask, to take the fix back or replace it.

A compaction then replaced the conversation with a summary. It kept the promise and the conversion, so it lost nothing that the evidence shows, but what it kept was wrong by the ruling.

At 05:08 UTC the coordinator put the ask, and recommended keeping the fix, as the bounds review did. Its other options were the conversion, and the team's lines, which it said "brings a defect back". This was its second position. I read the review's own evidence as fitting the ruling, since the team made all three native objects unchecked in a later commit.

To the curator's "Is that even a question?", the coordinator answered: "It was not a question, and the fix stays." It cited P-26, the library's way and P-180, and said that taking the fix back "should never have been on the list". It held its second position again. Two seconds later the curator asked: "why was that in the gap ledger to begin with?" As I read it, he asked whether the row was a gap at all, which P-180 cannot settle.

Only then did it read the row. It told the curator that "half of the defect was made by that same rung", and that the old glue "raised a Fortress error". In fact the glue raised walk's internal error, which walk's catch does not catch. The glue sentence led it to think that the revival broke the arrays.

When the curator ordered the fix removed, the coordinator launched an Opus worker that would also repair the store. It told the curator that the store "will raise a Fortress error". That was its first position again, the conversion moved to the store, and it went beyond the order. It briefed this report in the same frame. After the ruling it stopped the worker, and nothing of that work lands.

This is my reading of the causes. Reading the row only when asked, and misreading the curator's question, were failures to read. Taking the review's answer was a failure to weigh. In all four answers it treated the raw exception as a defect.

### Sources

1. The curator's question: the coordinator's transcript, line 38601, at 04:36.
2. The bounds review's brief: line 38622, at 04:38. The review: explorations/reviews/native-array-bounds-check-2026-11-30.md.
3. The reviewer never saw the row: a search of its transcript for the glue sentence and for the commits a6c884cd80 and 157323e5.
4. The first position and the promise: line 38631, at 04:38.
5. The summary: line 38755, at 05:05.
6. The review's recommendation: line 38796.
7. The ask: line 38906, at 05:08.
8. "The fix stays": line 38990, at 05:16:51.
9. The curator's question on the ledger: line 38993, at 05:16:54.
10. The first read of the row: line 38995, at 05:16:58. "Half of the defect": line 39004.
11. What the glue raised: PrimImmutableArray.java line 69 at 157323e5. What walk's catch catches: Evaluator.java line 1323 at a874948ac.
12. The repair worker: line 39017, at 05:19, and the reply, line 39025.
13. This report's brief: line 39151, at 05:34.
14. The stop and the deletion: lines 39167 and 39187, at 05:39.

## 6. How far the same fault reaches

Two auditors read the history of every fix in both runs, reproducing no defect on the team's tree. They asked whose defect each fix repairs, not whether each is a defect by the team's intent.

- Run 1 has 27 fixes. 20 repair the team's defect where it is caused, 4 the revival's, and 2 cover a revival defect at a team file, rows 932 and 1116. One, row 824, is not established.
- Run 2 plans 27 fixes. 23 repair the team's defect, 3 the revival's, and none covers a revival defect. One, for row 1006, edits a team line against a sign of the team's intent.

Row 1116. The revival's test class for the one library fails on purpose when that library is not selected. The fix adds an exclude line to each of the team's two test sweeps, whose lists hold the team's own excludes in the same form. I read this as overruling no team intent.

Row 824. The fix writes an explicit static argument into a team comprehension of the pure list library. The audit found that it covers a walk rule that the revival wrote. Neither whose defect it is nor what type the team meant is established. A walk run of the row's old test on the sealed tree, the team's code with only the build changed, would settle whose defect it is.

Row 1006. The plan deletes walk's refusal of a postfix operator after a power, as in a to the power b, factorial, and the team's comment that calls it "a static error". The team refuses the same form again elsewhere in walk. The specification refuses only a subscript or a power after a power. So the team's code says that it meant the refusal, and P-26 counts such a comment as a decision.

### Sources

1. The audits: evidence/audit-run1.md and evidence/audit-run2.md, their headers and their counts.
2. Row 1116: commit 731c90a2bb. OneLibraryJUTest.java lines 23 to 28 before it. build.xml lines 1340 and 1341 before it.
3. Row 824: the audit of run 1. Library/PureList.fss line 72 at a874948ac. The old test XXXPureListStridedSubscriptObjectsWalk.fss. The sealed tree, 75cca6683.
4. Row 1006: interpreter/evaluator/Evaluator.java lines 966 to 967, 974 to 977 and 1270 to 1273. Specification/basic/operators/juxtameaning.tex lines 150 and 151. CLIMB-BATCH-37.md line 641.

## 7. The findings, by what each needs

Two findings need the curator's decision.

1. Row 1006, before run 2 lands. The team's code and the specification disagree, and the skill gives each such conflict to the curator.
   - Option a. Land it as planned. A factorial after a power then runs, and the team's comment and refusal go. It costs nothing now, and a revert if he rules for the team.
   - Option b. Hold its commit out of the landing, and keep the row open for his ruling. It costs one commit, and its test stays an expected failure.
2. The reach of the ruling. It says that the exception "should never occur if all the other checks are correct". But in three cases the library hands a program the native object itself, in the team's tree and today, so no check comes before the program's own subscript.
   - An array that the library makes for a type that is no number type.
   - The program's arguments.
   - A varargs list.

   The curator was shown an example of the first case.
   - Option a. The ruling stands as given, and such a program ends with Java's exception. It costs nothing.
   - Option b. The ruling stands, and a ledger row records that these arrays reach programs unchecked. It costs one row, and a decision later.

The other findings, each with what it needs:

- The fix's four lines, its test and the FACTS entry F-415, which says that the subscript checks, go. Rows 932 and 939, its duplicate, become no gap. This needs a repair.
- The review queue's item 417 now gives a wrong reason. This needs a repair.
- The bounds review's claim that the unchecked subscript is not the team's performance design needs a line at its head that points here.
- The ruling needs a POSITIONS entry, in the curator's words.
- Row 824 needs the walk run of section 6. Row 1116 needs nothing.
- No rule asks for the team's intent. My proposal is one line in the triage's and the Fable check's briefs: "Where the behaviour is the team's own code, written on purpose, class the row decision."
- Many rows pair the status "negative, verified" with a silent specification. My proposal is that the ledger tool refuse that pair, which would have made row 932 contested.

### Sources

1. The conflict rule: the fortress-repo skill, references/exploring.md line 7.
2. The factory: Library/FortressLibrary.fss lines 2240 to 2243 at a874948ac, and lines 2845 to 2856 today. The program's arguments: ledger row 939.
3. The example shown: the coordinator's transcript, line 38511.
4. Item 417: review-queue.md line 890.
5. The bounds review's sentence: its section 6, "For FACTS".
