<!-- The scripts that cut the ground for three studies out of the marked conversation (the coordinator's mistakes, what was agreed and what became of it, how the curator works), mended after their first trial on 15 to 24 December 2026. What had kept the known cases out, counted by cause; what was changed; the proof on days that no trial had seen; the size of each cut over the whole conversation and how it is divided; for each study its steps, its price, its command, its proof on one share, what a reviewer should doubt, and what the full runs gave in numbers. Written 25 December 2026, for the coordinator and for whoever runs or mends the studies. -->

# The cuts for the three studies

## In short

- **The scripts had lost the places, not the marks.** Of the known cases that were missing, most were marked. The scripts had cut their words short to fit one agent's 250,000 characters.
- **Now nothing of the curator's falls away.** Every message of theirs stands in the cut: whole where something went wrong, in one line elsewhere. The size is no longer pressed into one agent. A cut is divided into shares.
- **On unseen days it holds.** Of 59 mistakes known word for word, 48 now stand whole with what was wrong, and one is missing; before it was 27 and 22. Of 45 broken agreements, 39 stand in one share with what broke them, and none is missing; before it was 19 and 16. Of 127 messages in twelve episodes, 121 stand whole; before it was 36.
- **The price is size.** For the nine days of the trial the mistakes take 709,000 characters, where they had 249,000.
- **What no script can do** is say which agreement a fault breaks. So the agreements get a step in which a reader pairs them, and then a cut of the pairs alone.
- **All three studies have run,** each with one command from the cut to the report, on 25 December, for 123 dollars at list price. What they gave in numbers, what is firm and what is soft stands in sections 7 and 8. The reports lie outside the repository until the coordinator and the curator have read them.

## 1. What kept the known cases out

The three judges counted 11 misses among the mistakes, 11 among the agreements and 4 among the moves and episodes. I went through each in the marks and in the old cut. For three of the mistakes, M13, M22 and M49, my cause differs from the judge's.

**The mistakes, 11 misses:**

| Cause | Cases |
|---|---|
| A rule of the script: a no that goes back to a question was dropped | 1: M12 |
| Words cut short: a message showed three of its points at most, a line in a list 80 characters | 5: M13, M14, M22, M25, M37 |
| A mark missing: no point at all, or a correction worded as a wish and without `negative` | 3: M44; M48, M49 |
| The place stood there whole, and the thinker passed it over | 2: M27, M45 |

**The agreements, 11 misses:**

| Cause | Cases |
|---|---|
| Each fault went to one agreement alone, the likeliest, and only above a fixed score. Ties and topics were taken from the one point and not from its message | 7: 2, 5, 10, 15, 16, 22, 24 |
| The coordinator's own promise or decision didn't count as an agreement | 2: 20, 21 |
| The admission was cut to a line | 1: 11 |
| The objection came after the last mark | 1: 1 |

Beneath the first two lies a thing that no mark says: which agreement a fault breaks.

**The way of working, 4 misses:** one move, and all three episodes as wholes. No message lacked a mark. Of 83 messages of the curator's in these episodes 16 stood whole; the others were a cut sentence or a bare word for the move. Two rules did it: no matter was to take more than an eighth of the room, and a matter fell apart above 16 messages. Beneath them again a missing mark: that one episode carries on another. The three episodes lay in 15 pieces.

**A stricter count.** A judge calls a case found if the answer names it. A script can only count whether the telling words stand in the cut. By that measure the old cut held the curator's words for 42 of the 67 mistakes, and for 26 of them also what was wrong. Of the 25 others, 23 were lost by cutting and 2 have no mark. So the old cut had lost more than the judges saw. The thinkers found a part of it all the same, by my reading through the coordinator's admissions.

**What this says about the marks** stands in `SCHEME.md`, section 9, items 13 to 18. The weightiest: on days that the instruction was not tried on, only 26 of 54 known mistakes have a fault marked on their words. A calm reproach, such as "are they recorded with these points as well", counts as a mere question. That is why the cut may leave out no message.

## 2. What was changed

`cuts.py` holds what the three share. The head of each script says how to call it.

- **The unit is the message,** not the point. Its faults stand together, with every place that they go back to.
- **The curator's words stand whole** up to 2,000 characters. Of a longer message the sentences of the points that matter stand whole, and the marking reader's sentences say what else is in it. Admissions stand whole too.
- **Where words are cut, the gloss stands beside them.** The old scripts didn't use the glosses.
- **What only led to an admission counts,** and so does a no to a question or an offer, with its name.
- **All other messages of the curator's stand between,** a short one in its words, a longer one in glosses.
- **"In hand" is taken at the act itself,** and not at the text that told of it later.
- **What was said before on the matter** is looked for over the whole conversation, by ties, topic, episode, rare words and time. The coordinator's promises and decisions count, and also what the curator merely said.
- **The agreements go in two steps** (section 5).
- **Episodes are joined** by ties, by a shared topic within 20 hours and by a main topic that both have, up to 60 messages of the curator's. The matters that still hang together name each other.
- `coverage.py` counts how many cases of a key stand in a cut. `keys/` holds nine keys; the first line of each says where it comes from. `check_forms.py` runs the new scripts.

## 3. The proof

"Whole" means that one block holds the case: the words that show the fault with what was wrong, or the agreement with its departure. "In one share" means that both stand in one agent's text, but apart. The old scripts ran on the same days, with 250,000 characters for each stretch of nine to eighteen days, as in the trial.

**The mistakes,** where the key has the words:

| Key | Cases | | whole | one share | the fault alone | missing |
|---|---|---|---|---|---|---|
| seen, 15 to 24 December | 67 | before | 26 | 8 | 8 | 25 |
| | | now | 52 | 7 | 8 | 0 |
| unseen, 8 November and 14 December | 54 | before | 26 | 2 | 8 | 18 |
| | | now | 43 | 8 | 2 | 1 |
| fresh, 27 and 28 September | 5 | before | 1 | 0 | 0 | 4 |
| | | now | 5 | 0 | 0 | 0 |

**The mistakes,** where the key names the message alone. Counted is whether it stands whole; the others stand there cut:

| Key | Messages | before | now |
|---|---|---|---|
| unseen, 28 October to 16 November | 89 | 13 | 78 |
| fresh, 18 August to 16 October | 57 | 5 | 49 |

**The agreements.** "Whole" is here: the script names the true agreement beside the departure. "Apart": both are in the cut, in two shares:

| Key | Cases | | whole | one share | apart | one side alone | missing |
|---|---|---|---|---|---|---|---|
| seen, 15 to 24 December | 24 | before | 9 | 8 | 0 | 3 | 4 |
| | | now | 16 | 4 | 4 | 0 | 0 |
| unseen, 6 November to 15 December | 25 | before | 4 | 6 | 0 | 4 | 11 |
| | | now | 14 | 10 | 1 | 0 | 0 |
| fresh, 20 September to 24 November | 20 | before | 3 | 6 | 2 | 4 | 5 |
| | | now | 8 | 7 | 5 | 0 | 0 |

**The episodes,** by the curator's messages in them:

| Key | Episodes, messages | | whole in the cut | the most of each episode in one block |
|---|---|---|---|---|
| seen, 16 to 23 December | 3, 83 | before | 16 | 11 |
| | | now | 81 | 70 |
| unseen, 6 November to 14 December | 10, 96 | before | 30 | 24 |
| | | now | 91 | 80 |
| fresh, 20 to 29 October | 2, 31 | before | 6 | 2 |
| | | now | 30 | 24 |

**How far this proves it.**

- The *seen* cases are those that the scripts were mended on, so they prove nothing.
- The *unseen* ones had no part in any trial. I did look at their misses once while mending. From that look come two rules: that no message of the curator's is left out, and that mere words can hold an agreement.
- The *fresh* ones were written down when the scripts were done, and nothing that they measure was changed afterwards. They are the real proof. They come from earlier studies that didn't know the marks: the profile of the curator, the lens "failures", and three post-mortems.
- That a place stands in the cut doesn't mean that an agent sees it. In the trial the thinker passed over 2 of the 26 mistakes that stood there whole.

**What is still missing.**

- *Mistakes:* of ten cases the fault stands there and what was wrong doesn't. In eight of them that is a piece of work, in two a text to which the curator's message doesn't lead. One case more has its words only in a gloss, in the middle of a long message.
- *Agreements:* the script names the true one among its eight candidates in about half of the cases, 32 of 67. For the rest the reader has to see it in the lines above. In the ten cases where the two lie in different shares it can't.
- *Episodes:* eight of 210 messages. They lie in small matters that were left out, or in the cut part of a long message.

## 4. The sizes, and how they are divided

The whole conversation that readers had marked by 00:43 UTC on 25 December: 250 parts from 18 August on, 11.4 million characters of talk, 2.25 of them the curator's in 4,877 messages.

| Cut | Characters | Of the talk | Shares | What it holds |
|---|---|---|---|---|
| mistakes | 5.16 million | 45 % | 25 | 2,949 occasions, and all other messages of the curator's in a line |
| pairs of the agreements | 6.07 million | 53 % | 34 | 2,582 departures, and the rest of the talk in 10,689 lines |
| cases of the agreements | about 5 million | 44 % | about 20 | 11,000 characters for a case, by one share of the pairs. 420 of some 950 are drawn, and 40 for comparison |
| way of working | 6.91 million | 60 % | 35 | 162 matters with 4,567 messages of the curator's |

- **One share is one session** without tools, with at most 240,000 characters, 75,000 to 90,000 tokens. The trial's thinkers held as much, and the shares can be made smaller with one option.
- **The mistakes and the pairs are divided by time.** Then a rule and its breach a day later mostly lie in one share, and a kind of mistake can be seen to come back. A border goes to the longest pause in the last fifth of a share.
- **The cases of the agreements are divided by topic,** so that one agent sees all that became of the same wish over the months.
- **The ways of working are divided by matters,** none of which is split. A matter names those that it is tied to in other shares.
- **The shares are put together by IDs.** An agent answers with lines, and each line names messages. A script joins them, checks them, and adds what it knows itself: how full the context was, the day, the model. No agent has to remember another's share.

## 5. How each study runs

`run.py` takes a study from the cut to the report with one command. The questions are the `.md` files of `way-of-working/`, `agreements/` and `mistakes/`, and three that all share (`attack.md`, `cold.md`, `mend.md`). The steps stand in the `steps.py` of each study.

What holds for all three:

- **Every session sees its question alone:** no tools, no settings, no file (`sessions.py`, `marker.py`).
- **A script checks each answer.** An ID has to stand in the text that was asked about, quoted words have to stand there, and nothing numbered may be left out. At the first faults the session is asked once more. What is wrong after that falls away and is written into `fallen.txt`.
- **Every answer is saved as it comes.** After a stop the same command goes on from there and pays for nothing twice.
- **The lines are judged before anybody thinks about them.** A session that didn't write them holds a sample against the talk, and a script counts how many of the cases known from earlier studies they name. The report has to give both numbers.
- **What the thinking step claims is attacked by another session.** It gets the cases as they stand in the talk, and lines that the claims don't rest on. The report has to put each claim as it holds, or leave it out.
- **The report is read by a session that knows nothing of the project,** and mended after it. A script holds every ID and every quote of the report against the talk.
- **An answer that a safety classifier stops is left out.** It is not asked again, in that form or another. `left-out.txt` names it, and so do the counts and the report.
- **What was found becomes a lens,** `lens.jsonl`, a line for each find with the ID of its message. All lines of the three proofs pass the check of `workbench.py`.

**The reader is the large one in all steps.** The effort goes by what a step has to do:

| Steps | Effort | Why |
|---|---|---|
| reading, pairing, sorting | low | They find and name what stands in front of them. On one share I read the way of working at low and at medium: medium found moves in 8 messages more, beside 108 that both had, gave the same yield in 94 of these 108, and cost a third more |
| cases, single situations, single kinds, the judges | medium | They compare a few dozen things with each other |
| situations, thinking over the whole, the attack, the report | high | One session each. An error there spoils all, and together they cost some 3 dollars |

### The way of working

The question is the curator's: in which situations do they ask which question? What did they see that made them ask it just then, what did it bring to light, and which of these questions could the coordinator have put to itself?

1. **Read** (35 sessions). For each matter a line with what was at stake, how the curator's thinking went, and the message at which it turned. For each move a line: the situation just before it, what they saw in it, whether their words say so or the reader infers it, their words, what the move asks for in general terms, what came of it, whether the coordinator could have asked it itself, and what they did after the answer. Moves that led nowhere have their line as well. The reader doesn't learn of the nine moves that an earlier study had found.
2. **Find the situations** twice, at most twelve each time, each session over another third of the messages. The last third is kept for the test of step 6. Each has to be something that an agent can recognize before anybody asks.
3. **Sort** 660 moves by both lists. The list stays that leaves fewer of them over, and the rest is sorted by it. The counts say for each situation how far the other list has it too.
4. **Count** by script: how often each came, what it yielded beside the others, where in a matter it comes, what the curator did next, and what stood before each move: the minutes since their last message, the calls, launches and commits since, how full the context was, and the coordinator's last text by its ID.
5. **Hold the lines against the talk.** Two sessions check the situation and the question of 40 moves. Five others give 100 moves a yield without knowing the reader's, and see four later messages of the curator's. A script compares, and counts for each yield how often the coordinator took something back in its reply, by the marks.
6. **Test the situations forwards.** Sessions see a text of the coordinator's as it stood before the curator read it, and say what they would question: 110 texts that drew a move, and 150 that drew none. Half of them are asked a second time without the list of situations. Another session says whether they asked what the curator asked.
7. **Go into each situation** (12 sessions), with all its moves and twelve of them as they stand in the talk: how one recognizes it, what the good questions have that the vain ones lack, how the curator goes on.
8. **Think over the whole** (one session): from five to eight situations with their cases, what holds across them, and what an agent would do that had understood it. It gets all matters in their order and up to six of them whole, since the curator asked for the pattern of whole episodes and not for single questions.
9. **Attack, compare with the nine moves, report, a cold reader, mend.**

Steps 2, 5 and 6 and what step 4 says of the moment came out of a review, after the proof and before the run.

### The agreements

1. **Pair** (34 sessions). For each departure: the messages where that was agreed, or "none", or "elsewhere" with the words that would stand there.
2. **Look elsewhere.** For each "elsewhere" a script searches the whole talk by the reader's words and those of the message, and a session picks from the fifteen likeliest places. The lens `across` comes in one step earlier: where it is there, its ties stand among the likeliest agreements below each departure (`cuts.py`, `Talk.across`). It counts less than the marks' own ties, since a third of them are half right. Without the lens nothing changes.
3. **Cut the cases.** One case holds what departures name as the plainest agreement. 420 of the broken ones are drawn, evenly over the time, and 40 agreements beside them that nobody found broken. Beside each stands what the record held half a day after the agreement and when the loss showed: the lines nearest in words out of the held list, the plan, the decisions, the review queue, the boot note and the skill, by git (`record.py`).
4. **Read the cases** (about 20 sessions): what was agreed, what became of it, the **first** step at which it was lost, what shows that, what fell away, and what was in the way. The counts give the steps in three groups, before the work, into the work, own work or a cut of the context, and the single step only where the text shows it. A script adds in how many messages the curator had said the thing before.
5. **What was put off** (5 sessions). A thing that both have forgotten leaves no complaint, so no departure leads to it. `putoff.py` draws such things from two places. One is the held list: by git, every line that ever stood on it, 645 since 20 September, with the day it came, how it changed, and the commit that took it off; 589 can be tied to a message of the curator's. The other is the talk: points that put something off, and to which nothing later goes back. 130 lines and 50 points are drawn, with the record a day later and today, the later talk and the commits nearest in words. The reader says whether each was done, still waits, was dropped with a word, or was forgotten, and who took it up again.
6. **Judge.** Other sessions get 60 of the lost things and 24 of those put off, without the first reader's answer, and say what became of them and at which step. A script compares.
7. **Think, attack, report** as above.

### The mistakes

1. **Read** (25 sessions). For each mistake: the message that shows it, the wrong words or work, one of twelve kinds, what happened in one sentence, an earlier word that had stood against it, an earlier occasion with the same mistake. An occasion without a mistake gets its reason.
2. **Join** (script): how full the context was and which model wrote it, and the counts by month for each hundred messages of the curator's, by model for each hundred texts of the coordinator's, and by how full the context was.
3. **Judge.** Other sessions get 60 of the places that were called a mistake and 16 that were called none, without the first reader's answer. They say whether it is one, and of which kind. The twelve kinds are counted in three groups as well: what the coordinator says to the curator, what it does with the work, what it does with the rules and the record.
4. **Go into each kind** (up to 11 sessions): its habits, what the coordinator was after in place of what was wanted, whether reminders helped.
5. **Think, attack, report** as above. The thinking step sees the models as letters, and only the report gets their names.

## 6. Before the runs

For whoever reviews them. All three have run since (sections 7 and 8).

**The order is the curator's,** 25 December, 01:14 UTC: way of working, agreements, mistakes. None needs another one's result, so they can also run side by side.

| Study | Sessions | Dollars at list price | Points of the week | The guard stops at | Minutes, 14 at once |
|---|---|---|---|---|---|
| way of working | 75: 35 read, 18 sort, 12 go into a situation, 10 others | 43: reading 29, the rest 14 | 1.0 to 1.2 | 65 | 31 |
| agreements | 73: 34 pair, 12 look elsewhere, 20 read the cases, 7 others | 32: pairs 13, elsewhere 3, cases 13, the rest 3 | 0.7 to 0.9 | 48 | 21, and some 10 for the scripts |
| mistakes | 43: 25 read, 11 go into a kind, 7 others | 25: reading 19, the rest 6 | 0.6 to 0.7 | 37 | 20 |

Together about 100 dollars, 2.2 to 2.8 points. A point is reckoned as 36 to 45 dollars at list price. The way of working costs more than I had said before, 26 dollars: its readers write a line for each move, some 27,000 tokens for a share, where I had reckoned 15,000. The numbers are from the proof below, and `--plan` reckons them anew.

**The commands.** OUT is a new folder for each study, outside the repository, since it holds the talk itself.

    cd explorations/coordinator/process-engineering/workbench/reading-blocks/studies
    python3 run.py way OUT --plan --lanes 14              no session: cuts the shares, prints the steps with their price
    python3 run.py way OUT --lanes 14 > OUT.log 2>&1      the whole study, in the background; the same command goes on after a stop
    python3 run.py way OUT --state                        what it has cost so far
    python3 run.py agreements OUT2 --lanes 14
    python3 run.py mistakes OUT3 --lanes 14

- **The report** is `OUT/report.md`, and what a script counted is `OUT/counts.md`. Neither goes into the repository before somebody has read it, and the lens not into the workbench, whose backup is public: the questions forbid anything about health, home or other people, and the cold reader looks for it, but only a reader who knows the people can be sure.
- **The lens** is `OUT/lens.jsonl`. The names I would give: `situations`, `agreements`, `corrections`. To store it on trial: `workbench.py --put situations OUT/lens.jsonl --by 'Opus at low, run.py@COMMIT'`. Git ignores it until its line stands in the workbench's `.gitignore`.
- **The guard.** No new session starts when what was paid and what is under way would pass one and a half times the estimate. `--limit` sets it otherwise.
- **To look first:** `--until read` stops after the first step, and `--shares 31` reads one share alone.
- **An answer that fails twice** stops the run after its step. The same command asks for it again; with `--without` the run goes on without it, and says so.

### The proof on one share of each

Each study ran whole, from the reading to the mended report, on one share, for 14 dollars together. The reports lie in the scratch folder, since they rest on three to four days alone and say so.

| | Way of working, share 31, 15 to 19 December | Agreements, share 16, 25 to 29 October | Mistakes, share 21, 11 to 14 December |
|---|---|---|---|
| Lines | 124 moves in 3 matters, 12 situations; 10 moves fit none | 82 departures, 45 break something agreed; 28 cases | 135 mistakes at 140 occasions |
| Lines refused by the script | none | 30 of 41 in one answer, since it gave the numbers of departures in place of IDs; mended by the second answer, and now the script takes both | none |
| Known from earlier studies, by script | 53 of 55 messages of two episodes have a line | 7 of 8 broken agreements | 23 of 27 mistakes |
| The judge | the situation right in 37 of 40, half in 3; what the words ask right in 40; the yield right in 34, half in 4 | agreed and broken: right in 13 of 25, half in 5, wrong in 1, not to tell in 6 | a mistake: right in 39 of 50, half in 10; the kind right in 44 |
| The attack | of 7 situations 6 hold in part and 1 falls; of 8 claims across them 4 fall; the common root holds in part | the common root and 2 of 6 findings fall, 4 hold in part | the common root falls, 4 findings hold in part |
| Dollars | 6.1 | 4.2 | 4.1 |

I read the answers myself. The lines of the way of working are what the study needs: "A known irregularity was to be excluded from the check instead of repaired" stands before "Why work around a known defect instead of fixing it?", with the message that shows what it found. The situations are recognizable without the words of the project. After the proof I mended five things: how a study was made now stands before the thinking steps, since one report had said that it didn't know it; quotes are held against the talk without a fault in the pairing of the marks; the cases of the agreements hang on the plainest agreement alone, for by all of them they had grown into one; the judge of the agreements gets what a line rests on; and long questions are kept within what a session holds.

### What a reviewer should doubt

- **The yield of a move is a judgement,** and the whole study of the way of working leans on it. The readers are generous: in the proof 28 of 100 moves "turned the matter", and only 3 of 124 "led nowhere". The judge called 34 of 40 yields right and 4 half right, but it is the same model. So the study compares situations with each other, and no yield is to be read by itself.
- **The thinking step claims too much.** The attack left hardly a claim of the three proofs whole. The report follows it, so what is lost there is mostly the wide words. Whoever reads `claims.json` alone reads the wrong text.
- **"The coordinator could have asked itself"** is said after the event. The question warns of that, and still 56 of 100 are a yes.
- **The step at which an agreement was lost** rests on passages of the briefs, not on whole briefs. In the first proof the judge could tell nothing on 6 of 25 lines, since my program had cut what the judge got. With that mended I read the cases a second time: of 30 lines the judge calls the agreement and its breach right in 22 and half right in 8, the step right in 20, half right in 5 and wrong in 4. So one step in three is doubtful, and a table of the steps is no better than that.
- **Nearly every occasion is called a mistake:** 135 mistakes at 140 occasions. The occasions are chosen by the marks of a fault, so many of them are. The judge calls 39 of 50 plain mistakes and 10 half.
- **One model marks, reads, judges and thinks.** What it doesn't see at all, no step here finds. The keys of the earlier studies are the only check from outside.
- **A month with more talk and closer attention has more of everything.** The counts are given for each hundred messages or texts. Whether a kind became rarer because of a new model or because of the time can't be told apart.

## 7. The way of working, after its run

It ran on 25 December, 01:48 to 02:26 UTC, for 63 dollars at list price, 1.4 to 1.7 points of the week. The reading alone cost 40 where I had reckoned 29, since its answers were longer again. The report, the counts, the claims and the lens stay outside the repository until the coordinator and the curator have read them.

- **33 of 35 shares were read whole.** A safety classifier stopped the readers of shares 21 and 23 near the end of their answers. They were not asked again. What they had written before the stop came in later by script, on the coordinator's word (`rest.py`): 285 moves in eleven matters, which nobody has sorted into the situations. What was withheld stays missing: the ends of matters 90 and 104 and the whole of 105, 19 messages of the curator's.
- **4,269 moves in 150 matters, in twelve situations,** without those of the two shares. 694 moves fit none. A second list was made from other messages. For six situations one of its own holds 65 to 75 of 100 of the same moves; for the other six it is less than half.
- **The yields are stricter than in the proof:** 9 of 100 moves turned the matter, where it had been 28, and 8 led nowhere. Sessions that didn't know them gave the same yield to 60 of 97, and lie on the same side of "it brought something" for 78. The marks agree in order: the coordinator took something back in 52 of 100 replies to a move of yield 3, in 35 for 2, 30 for 1 and 23 for 0.
- **Forwards the situations help little.** A session that saw only the coordinator's text asked what the curator then asked for 10 of 110 texts, and without the list for 4 of 55. It also questioned 138 of 150 texts at which the curator had asked nothing. So the text alone doesn't carry the sign for most situations. The best is a limit or a delay presented as given: named at 6 of its 16 texts, at 8 of 94 others and at 18 of 150 quiet ones. The readers had said for 55 of 100 moves that the coordinator could have asked it itself; seen forwards, that is hindsight.
- **What the test doesn't tell:** those sessions had neither the record nor the earlier talk. Whether they'd see more with these at hand is the next question for a hook.
- **After the run** I put into the report six numbers that its last writer hadn't been given, and gave that step the counts for the next studies. The report as it was written stands beside it.

## 8. The agreements and the mistakes, after their runs

Both ran on 25 December, 09:22 to 10:16 UTC: the agreements for 36 dollars, 0.8 to 1.0 points of the week, the mistakes for 24, 0.5 to 0.7 points. All shares of both were read, and no session was stopped.

**The agreements**

- **Put off and gone:** 227 things out of 180 cases. 118 were done, 17 in part, 20 still wait, 5 were dropped with a word, 24 are forgotten by the reader, and for 43 it can't be told. The word "forgotten" is weak: a second session said so of only 1 in 6 and called 4 of them waiting. Two lines in three that left the held list had been done, by what the reader found. 21 of the 60 things still on it had been done too.
- **Lost otherwise:** of 590, 246 first in the coordinator's own work or at a cut of the context, 200 before the work, 129 on the way into it. A session that didn't know the first answer calls 57 of 60 broken as well, and names the same group in 43 of 56, the same single step in 40.
- **Said before:** at least 351 of the 590 stood in two messages of the curator's or more.
- **The rate by month falls,** from 16.8 to 7.2 for 100 messages, but a later agreement has had less time to break. So it shows nothing.

**The mistakes**

- **2,605 at 2,949 places.** A session that didn't know the answer sees a mistake in 58 of 60, in 7 of them only in part, and none at 12 of 16 places where the reader saw none. The kind is the same in 38 of 58. Of 248 mistakes that earlier studies had found by hand, 236 have a line.
- **The rate for 100 messages of the curator's stays level,** 52, 49, 53, 55 and 56 from August to December. For 100 texts of the coordinator's it rises from 14 to 24. `hand.py` puts beside it what else changed, and for each kind how far the unevenness between the shares lets its change be a real one. One kind moved by that measure: work badly divided or instructed. It didn't for each worker launched.
- **What was in hand:** for 731 mistakes an earlier instruction is named, and 54 of 100 of these stood in the same context. For skipped rules and records it is 29.
- **A count of mine was wrong at first.** By the messages of the lines alone, 114 of the 248 known mistakes seemed missing. A line can show a mistake by another message of the same exchange, so now its occasion counts too.

## 9. What is open

- **`test_way.py` runs the way of working over all shares without a model,** with invented readings and the answers of the proof. The agreements and the mistakes have no such test yet.
- **The ties of the lens `across`** are there since 25 December. With them the true agreement stands among the script's eight likeliest for 35 of 67 known cases, without them for 32. A tie that the judge called half right, or that came from the rules, counts less, and a wrong one not at all.
- **The cuts are large.** The mistakes take 45 of 100 characters of the talk that they cover. The largest part that could go is what had stood before each occasion. I tried to drop the weaker ones that lie more than two days back. It saved some 7 of 100, and in 3 of 17 fresh cases the agreement no longer stood beside its departure. So I took it back.
- **A fault that nobody named** stands in none of these cuts as a fault.
- **The test in practice:** whether an agent that has the report asks better questions. The curator's test for it, six real moments, is in `../../evidence/index-2026-12-24/PLAN-OF-THE-INDEX.md`. It isn't part of these runs.

## How to repeat it

    cd explorations/coordinator/process-engineering/workbench/reading-blocks/studies
    python3 run.py way OUT --plan                 a study whole: see "Before the runs"
    python3 mistakes/mistakes.py --out DIR        the cuts alone
    python3 agreements/agreements.py --out DIR
    python3 briefs.py DIR/briefs.json
    python3 agreements/agreements.py --out DIR --answers LINES.jsonl --briefs DIR/briefs.json --held 40
    python3 way-of-working/way.py --out DIR
    python3 coverage.py keys/mistakes-early.json DIR/mistakes-*.md --misses
    python3 coverage.py keys/way-fresh.json DIR/way-*.md --steps --misses

With `--from` and `--to` a script takes a stretch of time. DIR is a scratch folder: the cuts hold the talk itself, so they stay out of the repository.
