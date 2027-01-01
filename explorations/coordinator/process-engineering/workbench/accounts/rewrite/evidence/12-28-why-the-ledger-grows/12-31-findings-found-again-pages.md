# Findings found again, 31 December 2026: the days, and the account held against them

## The days, written before the account was opened

Times are UTC.

**What brought it up.** No batch had run since 26 December, and a round of work on our own process was going on (why the gap ledger grows, why prompts stand above the skill). At 06:28 the curator asked what to do next (`944a6784-acad`). The coordinator proposed a plan (`1dd3c67f-11e1`). The curator held it back at 07:09 (`27eff5cf-4f2c`): "This isn't our first process improvement rodeo." They asked how often, since the last batch, the coordinator, its clones and its workers had gone back to earlier process documents, and whether the annotated conversation had been used enough. Their worry was "that we are now again redoing work we did earlier already".

**The count.** A clone counted over the transcripts and answered in eleven minutes (`2d4fe543-2360`; `97d913a94e`, `kaizen-timeline-2026-12-31/evidence/reuse-in-this-round.md`). "Hardly": all nine findings of the round already stood in an earlier document. One was known, one known in part, seven were found again. Of 55 agents sent for process work, 14 opened an earlier process document, and one brief of 55 named one. Three agents put a question to the annotations; nearly all of some 280 looks into the past talk were word searches. Two cases hurt most:
- That the ledger is not planned from stood in the dead ends review of 23 November, with its remedy. The coordinator had put that remedy to the curator on 29 December as new. The clause "or says in its report why a row stays", which it had called its own wording, came from there too.
- That prompts stand above the skill stood in two process maps of 19 December. They were opened only after three clones had been sent to measure 343 prompts.

The rule "look first whether it is known" had stood in the skill all along. INDEX alone would not have helped: ten of sixteen short searches for these findings gave no line, since a report's line seldom names each finding in it.

**The same mistake again, a quarter of an hour later.** The curator told how they see the project: pay for learning once, and hand it on (`a676d9ad-9fd6`). The coordinator then asked seven questions that "the sources can't tell me" (`524d6180-7144`). The curator answered that their word was mostly on file, and ordered it to see what the lenses can answer, build what is missing, answer from that, and come back only with the rest (`0a925be4-9661`; "lenses, not only annotations", `9ac55057-f562`).

**What was found and built.**
- A clone took stock (`bfb85f6b-60a8`). The annotations already held 2,212 episodes, and no command showed them. The finds of three large studies of the talk (the curator's questions, the coordinator's mistakes, the agreements) had never been stored; they lay in a scratch folder. They became the lenses `way`, `mistakes` and `agreements`. New were `phases`, `pleased`, and `map.py`, which leads from a phase to its episodes and on to the messages.
- With what existed before, three of the seven questions could be answered and two by half. With the new lenses all seven were, in about 25 searches, one of them by words (`5fb96fd3-7963`, `next-steps-2026-12-31/seven-questions.md`). Three questions that were then put to the curator as "not in there" were partly on file as well (`03e68d48-e1e4`: "you punted on the first point"; `821d339e-8331`: "it's all on the record").

**The way in, mended.** At 08:24 the curator asked that all this be documented in the skill, "so that next time you know about them", and whether the skill's trigger for the workbench was right (`5d99a077-0a69`). It was not (`6c3ab1aa-e02e`): the skill named the workbench for "a study", and a question is not one; the command list began with word search; the list of studies ended on 24 December. Landed at 08:47 (`b05e0fd6b2`):
- `SKILL.md`: the coordinator looks into the earlier studies before it sends somebody and before it tells a finding as new.
- `references/analysis.md`, "Finding out what happened": begin with `STUDIES.md`, then go down from period to episode to message; word search comes last. The coordinator looks into the studies itself and gives the way down through the talk to somebody else, with the studies' paths in the brief.
- `STUDIES.md` opens with "By what one asks", each question with the finding and its place. A study is finished only when its line stands there and its lens is listed in `references/workbench.md`.

**How far it was tested.** Two questions went to two fresh sessions each, one with the old skill text and one with the new. All four gave an answer (I did not weigh how good each is), and the two with the old text also opened `STUDIES.md` and used `map.py`. So by my reading the test does not show that the new text makes the difference. The text as mended after the cold read was not tested. The real check is a remedy test in the merge commit: count again at the next process round (14 and 3 of 55; 7 of 9).

**Beside it.** Two more ways to find things came that morning: a trace of who first typed a sentence and where it went (`c60d7ad8-11e6`; kept as a search index and not as stored files, after the curator asked to see the format, `638e7d33-7120`, `2ae0c73c-53c0`), and a lens on what each batch changed (`11aa0f46-e400`). The timeline of the process rounds, graded "3 of 5" by the curator (`87435225-5e1d`), led to the accounts, which are a matter of their own.

**What one takes from it.** A rule to look first did not work while the way to look was poor: briefs did not pass it on, INDEX did not name the findings, and finished studies left nothing that could be asked. What was changed is the place where a finding can be met by the question one has.

*A note on my sources: a search of mine ran over `HELD.md`, which the brief told me to leave alone, and printed some of its lines. Nothing above rests on them.*

## The account held against the days

The account is `12-31-findings-found-again.yaml`, some 1,150 words. I opened no other account, so where I say that something is missing, a neighbouring account may tell it.

**In short:** the account is sound. Its numbers on the count, the seven questions, the 2,212 chains and the change of the skill agree with the sources. One passage is wrong in a way that matters, and one turn of the day is missing.

### What it has wrong

1. **The trial of the new skill text (`worked`) looks more in favour of the new text than it was.** The account says that the sessions with the new text went to the list of studies, the map and the marks first, and that the one old-text session that was compared found the list and the map "too, but later". I looked at the order of the calls in the four transcripts. A script found the first call that names each thing; a word search made without `--grep` would escape it:

   | Session | `STUDIES.md` | map | marks | first `--grep` |
   |---|---|---|---|---|
   | question 1, old text (`a04ecb359aa2b8ae9`) | call 5 | call 13 | not found | call 7 |
   | question 1, new text (`aabe215486610f43e`) | call 5 | call 8 | call 8 | call 23 |
   | question 2, old text (`a996d2f30ed71662a`) | call 6 | call 5 | call 5 | call 19 |
   | question 2, new text (`a73f4f08572a9a75b`) | call 4 | call 4 | call 10 | call 22 |

   - The list of studies was opened equally early under both texts. Only the map came later, and only for question 1.
   - The session that was "still at work" ended at 08:43:25, half a minute after the comparison began. It had gone to the map, the marks and the list by its sixth call. The account was written that evening and could have looked.
   - So the trial shows a clear difference in one of two questions, and hardly any in the other. Somebody who wants to know whether a changed sentence in a skill steers a session would take the wrong answer from this passage. The same goes for whoever makes the recount that `open` asks for.
   - The account does not say that the text was changed again after the cold read, and that this last form was never tried (report of `ad994c5bf28784ec3`).

### What it lacks

2. **The coordinator made the same mistake again within a quarter of an hour of reporting the count.** At 07:35 it put seven questions to the curator as "things that the sources can't tell me" (`524d6180-7144`). The curator had to say that their word was on file, and the coordinator then named it itself: "That's the same mistake as with the earlier studies: I didn't look first at what we already have" (`3404425b-3064`). Of the three questions that were left after the search, the curator again said of the first that it was on the record (`03e68d48-e1e4`), and it was (`821d339e-8331`).
   - The account has the seven questions, but only under `worked`, as a proof that the map is good. Nobody can see there that they were the fault happening again.
   - For a later coordinator this is the most useful part of the day: knowing the count did not help, and a question to the curator is also a moment to look first. The list of moments in the account (when the curator asks, before somebody is sent, before a finding is told as new) lacks it. The skill does have it, in the opening words of the same paragraph: "What you are about to state, measure, build or ask often stands on record". So that sentence too had been there and was not followed.

3. **It does not say who set the mending off.** `done` begins with "got a new first part that day". In the days it was the curator who asked at 08:24 that the new lenses be documented "so that next time you know about them", and whether the skill's trigger for the workbench was right (`5d99a077-0a69`). The account has the message among its sources and not in its text. Somebody who was there would look for this question.

4. **The three stored studies have no names.** They are the lenses `way` (what makes the curator question or object), `mistakes` and `agreements`, and `map.py --moves` and `map.py ID` ask them. With the names, a reader could use them at once.

5. **A wording was credited to the wrong author.** The clause "or says in its report why a row stays" had been told to the curator as the coordinator's own. It came from the unopened review of November (`2d4fe543-2360`). One sentence would do. It shows a second price of not looking: the curator is told wrongly where a proposal comes from.

### What it has better than my page

- **`why`** is the best part. It explains why a rule that stood in the skill did not work: the skill did not say that our own work had been studied, INDEX gives a report's subject and not its findings, and a message has only the words of its minute.
- **`method`** tells how the count was made, in steps that somebody can repeat. The recount needs exactly this.
- **`open`** gives the commits and the numbers to compare with, and says that INDEX still does not name findings.

### What is not of these days' matter

Nothing of weight. The sentences on where the folders lie are needed by somebody who has never used the tools.

## The three things

**Would somebody who was there find the days again?** Yes. The held plan, the question and the nine findings are recognizable. The curator's own sentence, "This isn't our first process improvement rodeo", would make it quicker. They would miss their question on the skill's trigger, and that they had to send the coordinator back to the record twice more that morning.

**What would somebody with the like work do differently because of it?** They would open `STUDIES.md` before sending anybody, write a finished study's findings into it under a question, and know how to repeat the count. They would also believe that the new skill text had been shown to work better, which it was not. And they would not learn that a question to the curator needs the same look first.

**Grade: 4.** It needs the passage on the trial put right, and one or two sentences on the seven questions as the fault coming back. The rest can stand.

**What in its build brought this about.** The fields sort the day by kind and not by time: what was wrong, then what was done, then what worked. An event that belongs to two of them is told in one. The seven questions were a relapse and also the first use of the map, and they went to `worked`, where the relapse is lost. In the same way the curator's 08:24 question falls between `matter` and `done`. The passage on the trial seems to rest on what the coordinator's copy saw while one session was still running, and not on the finished transcripts.
