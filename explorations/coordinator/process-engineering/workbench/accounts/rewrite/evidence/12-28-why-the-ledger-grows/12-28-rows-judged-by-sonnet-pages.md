# How the rows of the gap ledger were judged, 28 and 29 December

## What these days were (written before the account was opened)

**What brought it up.** On 28 December at 17:38 the curator asked for a plan of a study: what fraction of the ledger's gaps did the revival cause, and which were in the original tree, since we still open more rows than we close (`b4654ac0`). He also asked that scripts gather the evidence that was already paid for (`04a73e51`). Scripts could do that for three rows of four, but they can't find the faulty place. So agents had to judge each row, and the question put to them became the matter of the next day.

**The question, in four versions.**
1. The coordinator's first plan sorted each row by cause, in letters. After Fable's second reading there were seven letters and a mark "uncovered" (`da765d4a`, `a7d85fe0`, `73fef004`). By these, a hole that we had kept in rewritten code, or a case that our own feature left out, counted as the team's.
2. The curator read the sentence "Old gaps blamed on us" and answered: "We don't play this blame game. We wrote it, it has a bug in it, it's ours." (`d51aa533`) The coordinator made two questions of it: who wrote there last, and did the original tree have the gap already (`67df8c91`).
3. "Theirs is only bug in the original code. All the rest is retarded lawyering." (`75a7fb4d`) The coordinator went to one question, and counted as ours even what nobody has built (`03750e6a`). The curator corrected both ends: a line that stands as the team wrote it is the team's (`6b3814f2`), and "Missing thing needs different classification from a bug" (`3c6b187a`).
4. What was run: a bug, by whose line it is; or a missing thing, nobody's bug; or a wrong test, tool or text (`4b14ed54`). Beside it stands his "special note": which change of ours worked at the place of a known gap and left it, on purpose or by oversight, and whether the worker's briefing had named the row (`6b3814f2`). He chose every open row and a sample of the closed ones, and said what the study is for: to see whether our way of working is too loose, before the consolidation (`50d3a4ba`).

**Sonnet beside Opus.** In the same message as "lawyering" he asked to try Sonnet 5.6 in a small pilot in place of Fable (`75a7fb4d`). Fable was to rule where judges differ and to check the report. It went from both places.
- Until then the bar was that two judges of the same model agree on 32 of 40 rows. Now the coordinator read each row on which the two models differed against the code, and Sonnet was to judge the whole only if it was wrong on at most 4 of 40 (`PLAN.md`, section 5).
- **First round, 10:09 to 10:20:** they agreed on 32 of 40, so the old bar would have let Sonnet through. Of the other 8 Opus was right on 6 (`ff3fa833`). Sonnet's six errors were one: it said "missing" where code is there and passes over a case. Four of the six were bugs of ours. The brief had allowed it, since it called missing what "isn't built yet". Each model had also left out about half of the listed changes beside a gap, because the brief said that some need no word.
- **The mending:** the brief says what the two words are for, each listed change gets an answer (a third word, `elsewhere`), and a script asks again for what is left out. By the new line the coordinator found two more rows on which both models had been wrong together (`94a5acf8`).
- **Second round, 40 new rows:** the same verdict on all 40. The coordinator distrusted that, searched the transcripts for one judge's sentences in the other's, found none, and read the code behind three rows (`d51b7ab3`, `2aea6fd0`). Sonnet stayed weaker at finding changes that the script had not listed.

**What came of it.** Sonnet judged the other 745 rows, 20 to an agent, four agents at a time, from 10:43 to 12:49. The 80 pilot rows counted too, as Opus and the coordinator had them. Opus counted our own faults, wrote the report, and judged 20 rows anew before it opened the answers: one other verdict, again "missing" against "bug", and none on whether a bug is ours. Of the 625 open rows 182 are bugs of ours, 330 the team's, 88 missing, 25 wrong texts or tests (`7e839703`). Three weaknesses came out at the end: of nine rows that judges called gone, one was not; the answers on who worked beside a gap are less sure than the verdicts (the models differed on 25 of the 80 pilot rows); and the script had taken line numbers of the specification for lines of code in 113 of 825 rows, which moved no verdict (`309cd3ec`, `6329943954`). On 30 December the report was written anew, since its one question mixed two periods with different aims. The verdicts were kept and no row was judged again.

**What I would tell a colleague.** Ask the curator's question in his own plain terms before you build categories. Measure a cheaper judge against the code and not by agreement. Look at whether its errors are one error, since then the brief is at fault and can be mended. Try the mended brief on new rows that count for the whole.

The sources: `explorations/coordinator/process-engineering/ledger-origins-2026-12-28/`, there `evidence/pilot-of-the-judges.md`, `tools/origin.md`, `PLAN.md` and `evidence/first-report.md`.

## The account held against the days

The account is `12-28-rows-judged-by-sonnet.yaml`. What it says is almost all true. I checked its counts against the judges' files, the pilot's record, the fresh reader's answers and the run times, and they hold. Its faults are mostly things left out. Other accounts of these days exist beside it. I have not opened them, so where I say that something is missing, one of those may tell it.

**What it lacks, the weightiest first**

1. **The same trial would have passed by the measure that stood before.** Until the morning of 29 December the whole run was to start if two judges put at least 32 of 40 rows on the same side (`28f97b2f`, `67df8c91`). In the first round Sonnet and Opus gave the same verdict on exactly 32. So the old bar would have let Sonnet judge the whole with the faulty brief, and bugs of ours would have been counted as missing. What prevented it was the new measure: the coordinator reads the differing rows against the code and counts who was wrong. The account tells the new limit as if there had never been another. For a reader who plans the next trial of a cheaper model this is the most useful lesson of the days.
2. **Both models were wrong together, and this was seen.** After the first round the coordinator found two rows, R-1303 and R-1220, that Sonnet and Opus had both called missing and that are bugs of the team's (`94a5acf8`, `judged/settled.jsonl`). The account says under "open" only that two judges "can be wrong together", and that "only the 20 rows of the fresh reader test that". The case had happened, and it was found by reading rows on which they agreed. A reader should learn to read some of those too.
3. **How the category "missing" came about.** After "Theirs is only bug in the original code" the coordinator overshot and wanted to count as ours even what nobody has built (`03750e6a`). The curator corrected that: "Missing thing needs different classification from a bug" (`3c6b187a`). The account puts "missing" into the one question as part of "the curator's rule" and tells neither the overshoot nor the correction. Yet all of Sonnet's errors lay on this line, one that had been drawn only minutes before the run. The finer line, by which a passed-over case is a bug, is the coordinator's own. The one who was there misses a turn here, and the other one can't see why the brief was unclear at just this place.
4. **What the study was for, and what the judging gave.** The account says "for a study of why it grows". On 29 December the curator said what he wanted to know: whether our way of working is too loose, and where he has to constrain it (`50d3a4ba`). The question on changes beside a gap is his "special note" (`6b3814f2`), and it comes from that purpose. The account gives it no author and no reason. It also never gives the result: of 625 open rows 182 are bugs of ours, 330 the team's, 88 missing, 25 wrong tests, tools or texts. One sentence would do, even if another account tells the study.
5. **Two more measures of how far the verdicts carry.** Of nine rows that the judges called gone on `main`, one was not. On changes beside a gap the two models differed on 25 of the 80 pilot rows (`evidence/first-report.md`, "The limits"). The account says only that Sonnet found fewer. And the one verdict on which the fresh reader differed, R-254, was again "missing" against "bug". So the mended line is better, and still the weak place.

**What it has wrong, or says so that it misleads**

- **"More than 800 rows, too many for the coordinator, and the plan had Opus as the judge and Fable ... to rule."** These belong to two different plans. The plan with Opus and Fable had some 300 rows drawn by lot and the 57 that pass on the team's code. The more than 800 came on 29 December, when the curator chose every open row (`50d3a4ba`), after Fable was out. I found no source for "too many for the coordinator".
- **"The curator called that lawyering"** is right, but nothing says what he put in its place. "Theirs is only bug in the original code" is the sentence on which the final measure stands, and it is not in the account.
- **"By its estimate Sonnet took some 3 percent."** "Its" means the coordinator, which a reader has to guess. And the figure is an estimate from before the run (`0d5d0ad4`), not what Sonnet took.

**What is not of these days' matter:** nothing that would disturb a reader.

**What it has better than my page**

- It gives the exact number of changes left unanswered, 20 of 35 by Sonnet and 16 by Opus, and the reason in one clear sentence: a forgotten one looked like one left out on purpose.
- It names `packet.py` and its folder, so that somebody can use the evidence again.
- It lists the three kinds of our own bugs that the letters would have given to the team.
- It says honestly that the two rounds had different rows, so that the mended brief is the likely cause and not a proven one.
- It tells that the side question on the missing check brought nothing, with the count. My page lacks that, and it would spare somebody the question.

## The three things

**Would somebody who was there find the days again?** Mostly. They would know the trial, the single error, the suspicion at 40 of 40 and the word on lawyering. They would miss the curator's correction on missing things, his special note as his, and what he wanted the study for. The curator seems here to state one rule, where he corrected the coordinator in four messages within twelve minutes (09:48 to 10:00 on 29 December).

**What would somebody with the like work do differently because of it?** They would gather the evidence by script first, try the cheaper model beside the dearer one on rows that count, look whether its errors are one error, mend the brief by its purpose, try again on new rows, and check a result that is too good. That is a real gain. They would not learn that agreement alone is the wrong measure, nor that rows on which both agree have to be read too.

**Grade: 4.** The account is sound, its steps can be followed, and it needs additions and three small corrections, not a new build.

**What in its build brought the faults about.** The fields "wrong", "why" and "method" each tell a finished state, so a turn that was made and corrected within minutes has no place: the overshoot on missing things and the change of the bar both fell between them. "Method" gives the final measure as step 2 of a plan, though it was the outcome of a dispute. And the matter was cut off from the study that it served, so its purpose and its result belong to nobody in this file.
