# How the rows of the gap ledger were judged, 28 to 29 December 2026

## The days, before the account was opened

**What brought it up.** On 28 December the curator asked for a plan of a study: which share of the ledger's gaps did the revival cause, which were in the original tree, and why are more rows opened than closed (`b4654ac0-e4b9`). He also asked whether a script could collect what earlier work on each row had already paid for (`04a73e51-c3c2`). It could, for three rows of four. But it could not say whose fault a gap is, so somebody had to read each row (`a6a20ecb-c187`, `da765d4a-a357`). That made two things matter: the question that the judges get, and which model judges.

**The question went through four forms in one day.**
1. On the 28th each row got one cause, written as one of seven letters. A hole in the team's design that we had kept, or a case that our own build left out, counted as the team's (`73fef004-c7f9`).
2. The curator: "We don't play this blame game. We wrote it, it has a bug in it, it's ours." (`d51aa533-a6d7`). The coordinator found that three kinds of our own bugs would have counted as the team's (`6f1fe72f-f940`). The next form asked who wrote last at the place, with "nobody yet" as a third answer, and beside it whether the original tree had the gap already (`67df8c91-7d48`).
3. The curator: "Theirs is only bug in the original code. All the rest is retarded lawyering." (`75a7fb4d-55bf`). The second question went. But the coordinator now counted what nobody has built as ours (`03750e6a-c182`).
4. The curator corrected that as well: a line that stands as the team wrote it is the team's, and a missing thing is classed apart from a bug (`6b3814f2-8a2c`, `3c6b187a-5d32`). He added a special note: did we work beside a known gap and leave it, on purpose or by oversight? The judges got this form (`4b14ed54-fb5b`; `tools/origin.md` at `b3a3355c1e`).

Each time the coordinator had added cases and a second question, and the curator took them out. The study's purpose came last, on the 29th: is our process too loose, and where must he constrain it (`50d3a4ba-215b`).

**The trial of Sonnet.** Fable was to settle the rows on which two Opus judges differed. The curator wanted a small pilot with Sonnet 5.6 in its place (`75a7fb4d-55bf`). So Sonnet and Opus judged the same 40 rows, neither seeing the other, and the coordinator read the code where they differed. That shows who is right, and not only whether two agree. The limit was fixed before: Sonnet judges the whole if at most 4 of 40 are wrong.

- **First round** (`ff3fa833-4cb3`): the same verdict on 32 of 40. Of the other 8, Opus was right on 6 and Sonnet on 2. Sonnet's six were one error: it said "missing" where code is there and passes over a case. Four of the six were bugs of ours, so the whole run would have counted many of our bugs as nobody's. The brief had allowed that reading, since it called missing what "isn't built yet".
- **Two rows on which both agreed were wrong too** (R-1303, R-1220; `94a5acf8-8e38`). The clone that mended the brief noticed them. With these, Sonnet was wrong on 8 and Opus on 4.
- **Commits beside a gap:** the packets listed 35. Sonnet answered for 15, Opus for 19. The brief let a judge skip a commit without a word, so a slip looked like a decision.
- **What was mended** (`6e642f3734`): the brief now says what the two words are for. Missing waits for somebody to begin it, and code that is there and passes over a case has a bug. Each listed commit gets an answer, with `elsewhere` as the third word, and a script asks again for what is left out. Sonnet was not replaced.
- **Second round,** 40 new rows, which counted toward the whole run: 40 of 40 the same. The coordinator found that suspicious (`d51b7ab3-63de`), searched the transcripts for one judge's words in the other's, found none, and read the code of three agreed rows. On the work beside gaps the two still differed: the same answer on 21 rows of 40, and Sonnet found fewer of the commits that no list named (`2aea6fd0-6e3e`).

**What came of it.** Sonnet judged the other 745 rows. Three Opus agents counted our own faults, and others of Opus wrote and checked the report. A fresh Opus then judged 20 rows before it opened the answers. It differed on one verdict (R-254, again "missing" against a bug of the team's), and never on whether a bug is ours. But it differed on 4 of 6 answers to "which check would have shown it", so that table was not used. Of the nine rows that judges called gone, one was not. The script that listed the commits had taken line numbers of the specification for code in 113 of the 825 rows (`309cd3ec-5eb6`).

On the 29th at 13:35 the curator got the result (`7e839703-7c95`): of 625 open rows 182 are bugs of ours, 330 of the team's, 88 missing, 25 wrong tests, tools or texts. On the 30th he had the report made anew, because it did not ask why. The judges' counts stood, and no row was judged again.

**What I would tell a colleague.** Say in the brief what a distinction is for, and not only its two names. Try the brief on a few rows with two models, and read the code where they differ and also some rows where they agree. A cheap model's errors can come from the brief, so look for the one error behind them before you change the model. A second look at a sample shows which of the questions can be used at all: the verdict could, the "which check" could not.

## The account held against the days

I checked the account's numbers, commits, workers and quoted words against the talk, the plan, the judges' brief in its forms, the judges' files and the reports of the clones. Nearly all of it holds, and its course is the course that I found. What follows would change something for one of the two readers, the weightiest first.

**What it lacks**

1. **The price of the trial.** The account gives the estimate for the whole run (3 percent of a week with Sonnet, 5 with Opus), but not what the trial cost. The first round wrote 1.09 million tokens, 0.46 million of them Sonnet's, and took ten minutes. The second was estimated at 1.3 million and took sixteen minutes. Whoever plans such a trial has to name its price to the curator, and would look for it here.
2. **How near the limit Opus came.** The account says that Sonnet was wrong on 6 rows and Opus on 2, and later that both were wrong on two more. It does not add them up: by the clearer line Sonnet was wrong on 8 of 40 and Opus on 4, which is the limit itself. So the first brief misled both models, and Opus less. That is the strongest ground for mending the brief before changing the model, and the reader has to work it out.
3. **Why the curator thought of Sonnet.** The curator gave a reason: Sonnet is said to be very good at such a task by its system card, and it had done well in the project's own inventory trials (`75a7fb4d-55bf`). Without it the wish looks like a matter of price alone. Somebody who was there would miss it.
4. **What became of the verdicts afterwards.** On 30 December the report was made anew, because it had not asked why the gaps stayed. The verdicts were kept and no row was judged again. The account stops at "The report of the study was built on them", and lists only the first report among its documents. A reader who finds the present `SUMMARY.md` cannot tell from the account that its counts are these same verdicts.

**What it has wrong or loose**

1. **"On the changes beside a gap the two models differed on 25 of the 80 rows."** The study's own table (`tools/rounds.py`) gives 27: 8 in the first round and 19 in the second. I get 25 only if I compare which commits were named and not what was said of them. The point stands either way. But the account hides that the differences grew from 8 to 19 rows after the brief was mended, since it now invited the judges to add commits of their own. So the repair cured the verdict and the listed commits, and not this question as a whole.
2. **"The counts were corrected by a few rows."** This is true of the report. The script's own numbers, which the curator had been told that morning, moved more: 209 open rows became 195, and 433 changes became 387. It matters little, since the account does not quote these numbers.

**What is not of these days' matter:** nothing that disturbs. The account leaves out Fable's two readings, the origins of the ledger, the closing of the 127 rows and the three constraints. They belong to other topics of the same days. I did not look whether another account tells them.

**What it has better than my page**

- It shows that by the old measure, agreement on 32 of 40 rows, the first round would have passed, and the whole run would have started with the fault in it. This is the best argument for reading the code where two judges differ, and I had not seen it.
- It sees where the fault came in. The curator had asked for a class of missing things, and how to tell them from bugs was left to one sentence in the brief that nobody discussed.
- Its `method` tells how a judge takes a row, in steps that can be followed, and names the brief and the scripts.
- Its `outcome` and `open` keep apart which answers of the judges carried and which did not, and say how few of the agreed rows were ever read in the code.

## The three things at the end

**Would somebody who was there find the days again in it?** Yes. The three corrections of the question, the two rounds, the suspicion at 40 of 40 and the fresh reader are all there, in their order and with the right causes. What is missed is the tone of the curator's corrections, which the account gives only as "refused", and the reason for trying Sonnet.

**What would somebody with the like work before them do differently because of it?** They would try the brief on a few dozen rows with two models, and read the code where the two differ, and not only count how often they agree. They would look for one error behind many before they change the model. They would say in the brief what a distinction is for, and ask for an answer to every item of a list, so that a slip can be seen. They would also read some rows on which both agree, and let a fresh reader judge a sample at the end. They could take over `tools/origin.md` and `packet.py`. They would not know what the trial costs.

**Grade: 4.** It is right in what matters and useful as it stands. Four short additions and one corrected number would bring it to 5.

**What in the way it is built brought the shortfalls about.** The course tells each round in its own paragraph, with the errors of the first round in two places, so the sum for each model is never made. The lessons are spread over the course, the outcome and the open points, and each has to be drawn by the reader. The account ends with the days of its title, so the fate of the verdicts one day later falls outside it.
