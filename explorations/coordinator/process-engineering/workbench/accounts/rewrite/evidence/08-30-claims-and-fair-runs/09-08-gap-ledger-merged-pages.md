# 8 September, evening: what the two blinded runs left behind, and one gap ledger

## The days, before the account was opened

**What brought it up.** Two runs had each written microGPT in Fortress without seeing our work: Astra (a ChatGPT model, run by the curator from the phone in its own container) and a blinded Claude run ("blinded Fable"). Their programs were imported and reviewed. At 18:41 the curator asked for the other half (fc0ac720-7f15): what had the runs learned on the way about the language, interpreter and libraries, is it in the tree, do we need the transcripts for it, and can it go into our ledger? The curator did not know what of Astra's had been committed: that run had been restarted every few hours for lack of credits, its transcripts were never exposed, and its branch had a long `.gitignore`. The curator offered to go into Astra's container and recover what was missing. The curator also asked why the blinded run had used no sub-agents.

**What the coordinator found in 48 seconds** (fed8f302-068a). The blinded run had left notes, a table of 15 gaps, 40 probes with the failed ones, and a command log, so no transcript was needed. It had been allowed to delegate and had chosen not to. Astra's `.gitignore` was a list of early logs that had been moved into a tarball, and that tarball was not on the branch: this was the thing to ask its container for. The coordinator proposed one Opus worker to merge three sources (ours, the blinded run's, Astra's) after the running review, with every reproducer run again before a row enters.

**The go, with a doubt** (19:14, f6a01c8c-e251). Astra had now pushed the archive (171 files). It also corrected itself: no transcripts exist, only logs, command metadata, notes and source snapshots. The curator said to import it and, if it makes sense, to merge. The curator had not understood the sentence about a subscript followed by `^`, and asked whether this was not Fortress's own rule that some operators have no precedence and need parentheses, so that we were expecting another language's behaviour.

**The answer** (f1e538f1-6587). The coordinator read the grammar first: the rule is about infix operators, subscripts are postfix forms, so the interpreter is at fault. It said the same of `x[i][j]`, `x[i]^2` and `f()[i]`. It also said that this was so far only two readings of one text, and had the worker settle it with the productions, the parser file and a probe, and record a design limit if the coordinator was wrong. Astra's tree went in as 81c168779. At 19:17 the curator passed on Astra's instruction about short runs (e10747b2-4411). The coordinator checked that both runs had had the same limit on run time and none on model size, and added that to the comparison (8be87655c).

**What came of it** (19:41, b206501a-5b21; commit b9c8ee33e). After 24 minutes there was `explorations/fortress-gap-ledger.md`: 83 rows, each with status, class, citation, reproducer and finder, a list of nine disagreements resolved, and a worklist ordered by rows closed.
- The curator's doubt was wrong for `x[i][j]` and `x[i]^2`: the evaluator drops the first index. The probe found something worse that no source had: `m[3,7]^2` silently gives `(m[7])^2`.
- It was right in effect for `f()[i]`: the specification itself makes that a static error. So the coordinator's answer of 19:16 was wrong on one of its three forms.
- Our own earlier notes had called chained subscripts a design limit, and the merge overturned that. It also refuted a claim of the blinded run (`do … end` in a comprehension), which the coordinator had passed on at 18:42 as a new fact, and one of ours about `opr +`.
- One claim stayed open (row 83, `nat`-generic functions across an API): the blinded run had saved no reproducer, only a time in a transcript.

The curator did not comment on the result. The next message (20:08, 2c7c0e02-8a2b) is about the goals of the project.

**Afterwards.** That same night Run B looked up its own errors in the ledger (rows 7 and 8: 83ce638f-0617, 63a97ad0-51ab). The next morning 56 rows from Run B and B2 were added under the same rule (6f97fe3af). The ledger is still the project's list of gaps. The subscript defect, called a one-line fix and first in the worklist on this evening, was fixed on 23 November (f8b05668e). Row 83 was retired in the end, since nobody could reproduce it.

## The account held against these days

One account covers this evening: `09-08-gap-ledger-merged.yaml`. Roughly its first half belongs to 8 September. The rest is the second merge of the next morning, which I did not check in detail.

**A correction to my own page first.** I wrote that the merge overturned our old verdict on chained subscripts ("design limit"). The review of Astra's run had already ruled that two hours earlier (17:30, 072f2733-e928; `explorations/reviews/astra-vs-ours.md`, item 3). The merge confirmed it, found the place in the evaluator, and found the silent wrong number. The account does not mention the earlier ruling either: its "wrong" reads as if the sources still simply disagreed.

### What it lacks, the weightiest first

1. **The question that started the evening is missing.** The curator asked what the two runs had left besides their programs, whether the tree was enough or the transcripts were needed, and whether anything had to be rescued from Astra's container (fc0ac720-7f15). The account begins with the wish to join the knowledge, as if the sources had lain ready. It has one clause on "Astra's article and archive of command logs". It does not say that the archive was missing at 18:42, that the coordinator noticed this because `.gitignore` named a tarball that was not on the branch, that the curator got Astra to push it, or that Astra then had to take back a remark that suggested it held transcripts. Somebody who was there remembers this part first. Somebody who was not there loses a useful step: before merging what a finished run knows, list what it left, compare that with what its own files say exists, and ask for the rest while its container still lives.

2. **The coordinator's wrong answer is smoothed over.** The account says that the coordinator "had an answer from the grammar, but wrote the doubt into the brief as a question". In fact it told the curator that all three forms, `f()[i]` too, were "unambiguous by the spec's own rules" (f1e538f1-6587), and that was wrong for `f()[i]`. It admitted this at 19:41 (b206501a-5b21). The account gives the split verdict but not that it went against the coordinator. That is the reason why the question in the brief was worth its cost: one reading of the grammar had looked complete and was not, because the rule that forbids `f()[i]` stands in another chapter (`juxtameaning.tex:156-162`).

3. **Claims were passed on as facts before they were run.** At 18:42 the coordinator listed the blinded run's gaps to the curator as "new Fortress facts". One of them, that `do … end` cannot be the body of a comprehension, was refuted by the merge one hour later. The account says only that "two claims were retired" and names the origin of the other one. This is the plainest case of the evening for its own rule, "no row enters on hearsay", and it is left out.

4. **How the fault ended.** "Nothing was repaired" is true of these days. The merge had put the subscript fault first in its worklist and called it a one-line fix that removes a silent wrong answer. It was repaired on 23 November (f8b05668e), eleven weeks later. The contested row 83 was retired later, after several more attempts to reproduce it. A reader months later would take both for open.

### What it has wrong

5. **"Ran each claim again before it got a row" is stronger than the log.** The heading of the ledger says the same, and the account took it over. The log of the first merge (`explorations/gap-ledger-probes/transcript.txt` at b9c8ee33e) holds no run of the reproducer that is cited for rows 5, 41, 75 and 78, and for rows 42 and 45 it holds only one of the two cited. No program from `sum-probes/` occurs in it at all. The worker may have run them without logging. Nobody compared the rows with the log, neither then nor in the account. I compared names by a script, and did not run the programs. For the reader with the like work this matters: a worker's sentence "every row was re-run" can be checked against its log in a minute, and should be.

### What is not of this evening

6. The second merge (step 7, the cache that hides an error, the counts over five runs) belongs to 9 September. It is the same work carried on, so it can stay in one account. But it takes about half of "worked", and the evening's own beginning has no room beside it.

### What it has better than my page

- The method, in six steps that can be followed: the order of authority (specification, library, source, with the program showing only what happens), the meaning of each status, the class as the question of whose fault it is, and refuted claims kept as retired rows. My page names the columns and no more. This is the most useful part for somebody who has to do such a merge.
- It explains the silent wrong number so that a reader without the context understands it.
- It says why row 83 stayed open: the run had kept no program. It could draw the lesson: a run should save a small program for each gap at the moment when it meets it.

### The three answers

**Would somebody who was there find the days again?** They would find the merge, and the curator's doubt with its split answer. They would not find the first half of the evening: what the runs had left, Astra's missing archive, the question about transcripts, and why the blinded run had worked alone.

**What would somebody with the like work do differently?** They would give the merging worker the order of authority, the statuses and the rule about retired rows, and would put a doubt into the brief as a question. They would not learn to take stock of what a finished run left and to ask for what is missing, nor to hold the finished rows against the log.

**Grade: 3.** What it says of the merge is good and nearly all right. What it leaves out is the occasion, and the two places where the coordinator had spoken too early.

**What in the way it is built brought that about.** The account is built around the product, the ledger, over two days. So "matter" tells what the ledger was for, not what was asked at 18:41, and whatever did not go into the file fell away: Astra's archive, the transcripts, the question about sub-agents. The fields "method" and "worked" ask for what went well, and there is no natural place for an answer that had to be taken back. "Open" ends with the last day, so it cannot say what became of the open things.
