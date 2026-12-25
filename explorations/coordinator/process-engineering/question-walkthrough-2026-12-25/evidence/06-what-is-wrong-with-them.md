<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: What is wrong with the facts that came in beside the landing, and would running them through the process shrink the file? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

## The report

Task: say what is wrong with the facts that came in beside the landing, and whether running them through the process would be the consolidation and would shrink the file. Read-only, no commits.

I read all 46 that no landing ever rewrote. The verdicts on content are mine alone. The counts come from a script.

**His questions, one by one**
- **Too many?** No. They are 46 of 533 facts and 70K of 953K characters, so 7 %. Another 33 also came in from outside, but a landing did rewrite those. They hold 89K, and 12 of them are read whole at my start.
- **Duplicates?** I found no fact that stands there twice.
- **Merging?** Yes, this is the main fault. Several facts often answer one question:
  - five on what the bounds check costs (10K)
  - five on the noise of one benchmark (12K)
  - four on how the JDK reaches array elements
  - three on how the coming JVM lays out value classes
- **Splitting?** About five hold several subjects. The worst is F-511, with 5K characters.
- **Bodies too long?** Not against the others. The median is 1.3K characters, against 2.0K for the batch facts that did pass a landing. Many are too long for what they say.
- **Bold sentences too long?** No, 169 characters against 166. But 46 % carry a measured number, against 9 %.
- **Form?** Mostly there, because record workers wrote many of them. Nearly all name their evidence and their report. The part that sends dates and measuring details elsewhere is missing:
  - 13 of 46 name the processor, the boot time or the load, against 4 of the 454 facts that didn't come from outside.
  - 32 of 46 carry a date, against 3 of the 79 batch facts that passed.
- **Overtaken?** Three. F-509 and F-518 describe one day in December, and F-535 argues about a class-file version that we've since raised.

**Would running them through the process shrink the file? No, not as the process is.**
- It would refuse them first, since its list takes only what a batch changed.
- Where it did run, facts got longer: +5.2K on the 33 outside facts, +2.8K on the 79 batch facts.

**What a real clean-up of these 46 would bring (my estimate, nothing rewritten)**
- Merge the families, leave the measuring details to the reports, and take out the three overtaken ones. Then 46 facts become about 31, and 70K becomes about 25K.
- That is 5 % of the file. My start gets only about 1K tokens lighter, since just one of the 46 is read whole there.
- So it is worth doing for order, but it isn't the consolidation. 58 % of the file is facts from before 4 December.

**One open question of his in there:** 11 of the 46 are about the JVM or the JDK, not about Fortress. The study of 23 December asked whether such facts belong in the file at all, and he hasn't been asked.


## Working notes

Asked: too many, duplicates, merge or split, bodies too long, openings too long, form, and would running them through the landing's process shrink FACTS. `form.py` counts; `un.txt` is the text of the 46, read whole by a clone.
- Sets (533 facts, 953K): outside and never by a landing 46, 70K (7 %); outside and rewritten by a landing 33, 89K (12 of them read whole at the start, 34K with F-622); batches 109, 214K; landing-born 16, 26K; older than 12-04 329, 553K (58 %).
- Medians, never passed / batch facts that passed: whole fact 1.3K / 2.0K; opening 169 / 166 characters. Detail line 96 / 99 %, evidence 100 / 100 %, row or entry number in the opening 1 / 0 facts.
- Where the form is missing: machine, boot time or load named in 13 of 46, in 4 of the 454 others, 4 of the 33; a date in 32 of 46 / 3 of 79; a measured value in the opening 46 / 9 %; a commit hash 52 / 18 %.
- By subject: microGPT's step 11 facts, 19K; the CC64 benchmark and the JIT 6, 14K; the JVM or JDK itself 11, 13K; the compiler 16, 21K; the specification 2, 3K; with F-588.. all in `form.py`'s list. No fact twice. Families that answer one question: bounds check F-512 to F-516, 9.7K; benchmark noise F-511, F-526 to F-529, 12.4K; Valhalla layouts F-530, F-545, F-546, 3.9K; element access in the JDK F-541 to F-544, 3.1K.
- Several subjects in one: F-511 (5.0K), F-513, F-517, F-534, F-596. Overtaken: F-509, F-518 (one day in December), F-535 (P-199 raised the version since).
- The landing's effect where it ran: the 33 outside facts +5.2K (13 shorter, 20 longer); the 79 batch facts +2.8K (40 shorter, 39 longer). So the process as it is would not shrink the 46.
- My estimate by reading, nothing rewritten: with the families merged, machine data and side results left to the reports, and the three overtaken ones out, 46 facts become about 31 and 70K about 25K. That is 45K, 5 % of FACTS, and about 1K tokens at the start, since only F-622 of them is read whole.
- Earlier: `process-engineering/record-consolidations-2026-12-23/REPORT.md`, section 4, item 2, named the same set (45 then) and an open question for him: does a fact of the JVM belong in FACTS?

**The 46 facts that no landing has rewritten:** F-495, F-499, F-508, F-509, F-511, F-512, F-513, F-514, F-515, F-516, F-517, F-518, F-520, F-523, F-524, F-526, F-527, F-528, F-529, F-530, F-531, F-533, F-534, F-535, F-541, F-542, F-543, F-544, F-545, F-546, F-584, F-585, F-587, F-588, F-590, F-591, F-593, F-596, F-597, F-619, F-621, F-622, F-625, F-626, F-627, F-628.
