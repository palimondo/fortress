# The rows of the gap ledger that tell of several things, and the form in which rows are cited (2026-11-30 to 2026-12-04)

## My page, written before the account was opened

**What brought it up.** On the evening of 30 November the curator had row 1173 checked (`f4eff432-73b7`). It came from an experiment and looked like a double of row 307. A worker ran both programs. They are two defects, and row 307 itself held two, one of them the same as 1173 (`e74982ef-36c6`). The coordinator asked whether that one should get a row of its own. The curator said yes and made it general: each bug has its own row, and to repoint every reference is part of the fix. The curator also asked how common mixed rows are, and whether that is one more consolidation (`c3372759-b594`). Row 307 was split by hand within minutes, with rows 25 and 867 and four FACTS entries repointed (`d267c22f-e5ca`, commit `b4ebc0adf`).

**The count and the order.** A worker read 50 of the 650 open rows: 7 held several defects, so about 90 in all, and length does not predict which (`f968c3f5-4976`). The coordinator advised against a pass now: build the tools, and split a row when work meets it. The curator saw the same fault in FACTS entries that hold several subjects, and wanted the writers' rules changed (`bea83b07-20f1`). The next morning the curator overruled the advice: a fact that points to a row with two defects does not say which one it means, so first the ledger is split, then the facts, then their openings are written (`db1993b9-c261`). The coordinator agreed that its order had been wrong (`da2fc9f3-6b51`). The same message asked why 117 rows hold positive findings, and forbade ledger citations in the specification. Those became matters of their own.

**The form.** On 1 December the curator asked whether a query "who cites this" did not exist already (`09bd3b9f-c331`). It did for F-87, which is a unique string. It did not for rows, which were cited as "row 307", "rows 306 and 307", "rows 523 to 525" (`b72b21e6-3dde`). The curator proposed a unique number such as R-307, matched only as a whole, with the same `+` query and the same tool as for facts (`cfcaecfd-7cb2`), and a rewrite of all old citations that reads lists too (`74b51057-6045`). A short form for ranges was considered and dropped, since a search for R-524 would miss R-523-525 (`7a1c0ccb-2516`, `24c747d8-2962`). The curator wants the record to stay plain files with little ceremony, no database (`40375420-9778`).

**The night to 2 December.** The coordinator wanted to hold the rewrite and most splits back for a review. The curator asked what there was that it could not check itself (`bbb92ba4-1a72`), and it had no reason: "I was being cautious out of habit" (`6b263263-e459`). The curator also set the method: a script writes a git diff, and the diff is reviewed (`e021c160-280f`), by Sonnet (`a88920a5-b652`). In the morning (`b8f191d0-d3f4`):
- About 78,000 citations stood as R-N. About 12,000 were put back, since "row" there meant a table, a run's own list, a quotation or a data file. The specification was left alone.
- `ledger.py split` and `record.py split` exist. They write nothing until each citation of the old row has been judged.
- All 650 open rows were searched. 179 were candidates, 51 were split, 128 rejected. An Opus check of the first seven found one false split: a note that the row itself called "a reading, not a row" had become a defect. The brief was amended, and a recheck then threw out 20 of the other 67 written splits.
- Both skills got the rule. The cold read changed "one defect" to "one gap", and a worker splits only a row that its brief gives it.
- It cost 14.5M tokens for the whole night, against the 6M that were announced.

**4 December.** The curator feared that the splits had been forgotten (`8598b5aa-7e02`). They had not (`1b43fb27-0490`), but about 2% of the open rows still held several defects, and that night's re-sort of FACTS had just made a new one, since its brief lacked the rule. Four rows were split, and the rule went into the re-sort's writer and checker (`ab4a8238-fffd`). Two questions went to the curator:
- Rows filed from reading the code alone, with a status that claims a run: run a reproducer first (`63022caa-eeec`, `f2eb1485-bce2`). 15 rows were run: 12 held, 2 could not be observed, 1 was partly wrong, and 3 new defects came up (`72615e89-036e`).
- Three rows whose parts all vanish at the switch-over (R-908, R-442, R-463). The coordinator recommended a split without exception. The curator did not care, and asked what is less work and what the risk is (`2cb50185-8e49`; autocorrect had made "rush" of "risk", `4575b42c-7682`). They stay whole. The risk, found only when the question was understood, is R-442: about four of its eight gaps have no test, so one that survives the switch-over would be closed unseen. A note now says that the row closes part by part, each with a passing test (`aed04ca5-18f3`, commit `dde6ea931c`).

**What came of it.** One gap to a row, cited R-307, lists written out, `R-307+` for who cites it, and `split` with a judged list of citations. Left open in these days: whether one behaviour that fails on both paths is one row or two, and whether neighbouring defects should be grouped for fix batches, which the curator had asked on 1 December.

**What I would tell a successor.** The reason for one gap to a row is the pointer: a citation of a mixed row is ambiguous, and a half-fixed row can neither close nor warn. The test is whether each part can be fixed, tested and closed apart. A rule in the skill does not reach a workflow that has its own brief. A script that rewrites a common word needs a reader for the cases where the word means something else.

## The account held against the days

I checked its numbers against the reports of the workers (the sample, the tools, the first search's adjudication, the review of the rewrite, the check of the first seven, the coverage report). They are right: 25 and then 178 rows marked, 179 candidates, 51 split, 128 left whole, 50 standing, 325 places read again and 110 put back. All nine documents and all eleven commits that it names exist and are what it says.

**What it lacks, weightiest first**

1. **Splitting made rows that no run had shown.** The writers of the split lines worked from texts, and nothing in the method had them run each part. On 4 December the coordinator put this to the curator as ask 6 (`63022caa-eeec`): about six new rows claimed a run by their status and were known only by reading, and it names R-1252, which came from that day's split. The curator chose that a reproducer is run before a row is filed (`f2eb1485-bce2`). Fifteen rows were run: 12 held, two could not be observed, one was partly wrong (`72615e89-036e`). The account names none of this. Its "method" therefore reads as a complete recipe and lacks a step that these very days added. This is the one gap that would make a reader do the work worse. On 30 December the worker skill got the rule for each part of a divided row (`eedd705b97`), so the matter came back. If the reproducer rule has an account of its own, one sentence here and a pointer would do.

2. **What a rejection left behind.** While they judged candidates, workers found sentences in R-495, R-496 and R-300 that were no longer true. A rejected split writes no file, so the sentences stayed in the ledger for two days, and the reasons for all 128 rejections lay only in scratch until 4 December (coverage report, section 1; `ab4a8238-fffd`). Somebody who runs such a pass again would want to know that the "no" needs a place too. One sentence is enough.

3. **The limit on who splits.** The skill's rule of that night has a second half: a worker splits a row only if the brief gives it, and reports any other mixed row (`1344d9042a`). The account's "outcome" gives only the first half. It also says "one defect", where the skill says "one gap", by the cold read, after the ledger's own word. A reader who searches the skill for the account's words does not find the sentence.

4. **Why the specification was left out of the rewrite.** The account says that it was, and gives no reason. The curator had ruled the day before that the specification must not cite the ledger at all, and a cleanup was to remove the 223 places (`db1993b9-c261`, `6b263263-e459`). Without that half-sentence the omission looks like a gap in the script, and somebody could "finish" it.

**What it has wrong or bent**

- The curator's reason for the order. The account says that an entry which points to a row with two defects "can't be summed up in one sentence". The curator's words are that such a pointer leaves unclear "which one you mean" (`db1993b9-c261`). The sentence about the opening is the coordinator's rendering (`da2fc9f3-6b51`). The account has the true reason under "matter", so the harm is small, but the place where the curator overrules the coordinator is where it should stand.
- "The harm was real." What follows is a harm that could have come: "had one half been repaired". No entry had gone false in this way. "The danger was real" would be true.
- "Over the plan for the search, the curator asked whether it did not exist already" is hard to follow. "It" is the query for everything that cites a number.
- Under "open", the 117 rows that tell of something that works "stayed". That is true of these days. They were closed on 28 December at the curator's order (`34dca5443f`). A reader some months on would take them for work still to do.

**What it has of another matter.** Only the paragraph on the 117 positive rows, and it is short and belongs near: the curator raised it in the same message. I would keep it.

**What it has better than my page**

- The first search and why it failed: the brief's definition let several cases of one cause count as one defect, and the new question mended it. I had only the result. For somebody who sends many cheap workers to judge rows, this is the best part of the account.
- The choice to accept too many marks, with its reason: a wrong mark costs a look, and a missed row stays mixed.
- That of the sample's own seven rows only three stayed split, and why an estimate made by reading overshoots.
- The review of the rewrite step by step, with the lists that single runs had kept, and the warning that a second run of the script would undo the review. That is still true, and nobody would guess it.
- That the brief of the search gave both answers to the question of the two paths.

**What it leaves out rightly.** That autocorrect turned "risk" into "rush", and that the coordinator first answered the wrong question. The account gives the risk and the note on R-442, which is what lasts.

## The three things

**Would somebody who was there find the days again?** Yes. The start from row 1173, the count, the turned order, the question whether the search did not exist already, the refused short form for ranges, the evening on which the curator asked why a review was needed, and the worry of 4 December are all there, in their order and with who said what. They would miss the ask on rows known only by reading, which came minutes before the ask on R-908, R-442 and R-463 and was answered with a plain "2".

**What would somebody with the like work do differently because of it?** They would define the unit by whether one part can be repaired and tested while the other still fails; try the definition on a sample that is already judged; let cheap workers mark too much and a stronger one reject; take a few cases through every step first; change only the texts that describe the present; put the rule into the brief of every workflow that writes rows, and not only into the skill; and not run the rewriting script again. They would not learn from it to run each new row before they file it, and they should.

**Grade: 4.** It is right, whole in its line, and useful to both readers. It needs a few sentences and no rebuilding.

**What in its build brought the gaps about.** The account follows the pass, from its search to its check, and the parts "citations" and "method" are told from the reports of that night. What the pass did not do has no place in that line: no run of the new rows, no home for the rejections. The first of these was a separate ask on 4 December, and was probably taken for another topic. "Open" is written as of the last day, with no sign for what was settled later.
