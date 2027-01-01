# The check of the talk for what stands in no file, 24 to 28 December 2026

## What these days were (written before the account was opened)

**What brought it up.** On 24 December at 10:53, just after a compaction, the curator asked: "Run the Sonnet inventory check from the last session, pre-compaction. Do you know what I'm talking about?" (`d5620140-8073`). The coordinator did. A fresh Sonnet reads the talk before the cut, lists each promise of the coordinator's and each point of the curator's, and looks in the files for where each one stands. The coordinator named a check of 19 December as the model, in which Sonnet had found 17 of 19 real gaps (`c1e889af-c7ef`). Until then it was run only when the curator asked; by the later README they had asked seven times that month.

**The first check by hand, 24 December, 10:53 to 11:02.** Sonnet at medium effort read the morning from 06:36 to 10:44 (worker `a693f43686e95eca0`). Its brief named the record, the scratch notes and the branches that waited to land, and told it to search by subject before it says "no home". It counted 81 points, 59 in order, 22 without a home (`b2ada917-9212`). Among the 22:

- The map of outstanding work and the one-page memory. The curator had called this the main job while the batch ran, and it had dropped off the list.
- A batch would inherit medium effort if the session ran at medium. The curator had not been told.
- The attack on the three designs, which the coordinator had promised to keep, lay only in a scratch folder.
- "I must grab hold of this project's reins" was noted, but no skill held a rule.

A clone gave all 22 a place within three minutes (`f9683570-78c3`, worker `a1c2b08eccf038283`): the next boot note, the list for after the landing, a branch. Of the three rules drafted from it, two stand in the coordinator skill by 26 December: one subject in a message, and never say that nothing waits. The cost before a launch went in with another sentence, by the skill's source list.

**The second check, 24 December, 13:28 to 13:33.** The coordinator was asking for a yes to the pilots on the new workbench. The curator answered that they can go "when we are sure we've built the substrate correctly", and asked for Sonnet to "inventory those things, like where all promises kept and done" (`16aa0675-1f08`). This check had another question: is each wish of the curator's in the requirements, in the design, told to the builder, and built (worker `a3f139f56562e2460`)? Of 42 points, 35 of 38 had been passed to the builder, 32 of 37 were built, and 17 of 40 stood in the requirements (`bfae5a55-601a`). It found that nobody was assigned to switch on the hook, that texts said the pilots need not wait, and that the coordinator had started the builder without the yes it had said it would wait for. The list went to the builder, and at 13:48 the points were reported done, apart from those not yet due (`d5a43e8d-03af`).

**The thought of 14:26.** The curator said that the result of such a check should be a set of open questions that can be connected to their later handling (`9eaafb46-816c`). The coordinator agreed: both checks had come as text and were carried on by hand, so the next one has to find everything again. Each open point should be a line with an ID, and a second line closes it by pointing to a commit or to the curator's words (`27a99000-8b1e`). This went into the annotations of the talk, where `marks.py --owed` asks it. It did not go into the inventory itself, which carries forward only what it found without a home.

**25 December.** A worker who designed hooks wrote `cut_check.py` (`c1256f2acf`, branch `wip/hook-design`), which takes such a check at each cut of the context. Replayed over December, it named about half of some 24 things that the checks by hand had found, and as many again that they had missed. Of 59 things named, 9 were held or done already. Sonnet named mostly the same as Opus at half the price. Nothing was registered.

**26 December, 08:29 to 08:50.** The night's summary had told the curator that one rare case "got worse: it now gives a wrong answer without an error", and did not say where that was kept. They were angry: "raising a point in this manner, without insurance that it is captured in a reliable system that ensures it will get taken care of soon, shifts the burden of maintaining the correct process to me." In the same message they ordered a Sonnet over the night's talk, a name, the practice in the coordinator skill, and a hook "after compaction or a long break" (`9c46904f-df00`). The case did have its row, R-1831, and the coordinator should have said so (`8ebca51b-09a6`).

- The run by hand found 46 items, 12 without a place (`75fbecb2-65c7`, worker `ae35b724439887e36`). Three of the 12 came from the very message that had started it. One real find was a broken promise: the night's late changes had gone in without Fable's check. Fable then checked them, and one fault was mended (`d9547b25-2349`).
- The coordinator saw that the boot note is no safe place, since it is written anew at each compaction. What stood only there moved to the held list (`203fe8a939`).
- A clone built the hook from `cut_check.py` in under twenty minutes (worker `a1d5f99e985868c46`; `97a28668dc` to `87a104ee54`). It runs at a compaction, at a `/clear`, and at the curator's first message after three hours. Sonnet reads without tools, and a script checks that each home it names exists. What has no home comes back in the next list. On the same night it gave 25 things, 20 without a home, in 45 seconds for about 25 cents, and the rest of these went onto the held list (`1dd207ea8a`).
- The skill's paragraph "A promise has a place" became "What stands open has a home before you tell the curator of it", with questions, orders and troubles beside promises, and the boot got a step for the list (`1704ef805f`, `9706d1ac42`).
- Sentences about naming a trouble's home to the curator were put on the held list for a yes (`cda09c0483`). No answer came in these days.

**28 December, the first real use.** The curator compacted only then. At 06:32 the hook gave 25 things, 10 without a home. The coordinator indexed one, corrected a false statement to the curator (the "eight choices made without you" were eight places where the compiler decides one thing twice), and put eight on the held list (`6835ff80-a2aa`, `688d00f327`). One of the eight was its own question whether the push rules may be changed. Having been found open, it was asked again, and the curator answered: "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" (`ea18ec58-cb7c`). So the inventory brought back the question, but not that it should never have been one.

Three more runs came that day, at 09:51, 17:38 and 20:59, each at the first message after a break. They gave 2, 1 and 3 things without a home, and most were the message just sent, or had a home already: the coordinator answered two with "both already have a home" (`a2a4c60f-db87`). One short run was still of use: the order for the ledger study got its held line while a clone worked on it (`1e0a3691-42aa`).

**What came of it.** A check that the curator had to remember became one that runs by itself, and a rule about what the coordinator may tell them without a home. Open at the end: an inventory shows that a thing stands nowhere, and does not judge whether it is worth keeping or is the curator's to decide. Its "none" needs a search first, since the reader sees only what changed in the files. And putting eight things on the held list is not yet doing them.

## The account held against the days

The account is `12-24-inventory.yaml`. Its figures agree with the sources wherever I checked them, apart from the points below. The weightiest come first.

**What it lacks**

1. **The rule for the coordinator, which was the answer to the curator's complaint.** The complaint was not that a list was missing. It was that a trouble was told to them without its place. The answer on that same morning was a rule in the coordinator skill: "What stands open has a home before you tell the curator of it" (`1704ef805f`). The coordinator had named it in the talk: "when I tell you about a problem, it already has its place in the gap ledger, PLAN, the queue or the held list, and I say which one" (`75fbecb2-65c7`). The account tells the complaint in `wrong` and then only the hook in `method`. The skill appears as one word in the list of commits, and in `open` as two sentences that wait for a yes. A reader who was not there will think that the hook was the whole remedy, and that nothing yet binds the coordinator. But the hook only catches afterwards what the rule is to prevent.
2. **How the question on pushing ended.** `worked` closes with the coordinator putting its two-day-old question to the curator again, as if that were a success. The curator's answer came three hours later: "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" (`ea18ec58-cb7c`), and the coordinator said that it had needed none (`211302d8-fcef`). This is the best lesson of the first real use: the list shows that something is open, and not whose it is to settle. A coordinator who works through such a list can hand the curator its own duties as questions. The account gives the opposite impression.
3. **The other three runs of 28 December.** The log of the inventories has runs at 09:51, 17:38 and 20:59, with 2, 1 and 3 things without a home. All six were the message that had just started the run, or had a home already (`a2a4c60f-db87`; the faulty test of the last list had its row). So after a short break, with little talk, the list is mostly empty alarm. The next one to tune the hook would begin with this. One of them still led to a line on the held list for an order in work (`1e0a3691-42aa`).
4. **Why the reader is a fresh Sonnet.** The comparison of 19 December had Sonnet at 17 of 19 real gaps, the coordinator's own copy at 8 and Haiku at 11 (`c695d03c-93d6`). In the replay, Opus named mostly the same as Sonnet at twice the price. The account says "fresh Sonnet reader" without a reason, so somebody who builds the like would try the copy or Opus again.
5. **The curator's thought of 24 December, 14:26:** the result should be a set of open points that can be tied to their later handling (`9eaafb46-816c`). The account cites this message only as a source for its `matter`. That `marks.py --owed` took this up over the marked talk of all months, and that the coordinator skill tells to use both before saying that nothing is owed, is not told. My page has the thought, and not the second half clearly enough.

**What it has wrong**

1. `open` says that the coordinator's writing down of what the list names "had been seen once, and whether it goes on was not known". By the end of these days there had been four lists, and the talk shows an answer to at least three. The sentence comes from the time just after the first run.
2. `worked` sets 20 things without a home by the program beside 12 by hand, as if the program looked better. They did not read the same thing. The worker had only the talk, and the program had the workers' reports as well: 15 of its 20 are taken from reports. The worker also counted the boot note as a place, and the program does not. What the comparison really teaches is that most of what gets lost lies in reports, and the account leaves that to be guessed.

**What is not of this matter**

`not_taken` is the longest field after `method`, and tells of four other hooks that the same study tried: briefs, evidence, clarity, and the curator's last words. They belong to an account of the hook study. Somebody who was there would not look for them under the inventory. For the reader with the like work they are of use, but one sentence and the place of the study would do. What was really weighed for the inventory is missing there: the copy or Opus as reader, and a look every few turns.

**What it has better than my page**

- The advice of 19 December, to do this before a compaction, had itself been lost and was found again on 23 December. That is the most telling fact of the whole story, and I had missed it.
- Why this remedy was given a good chance: the moment is one that a program sees, and the hook brings a finding, not a question. The figure of 323 and 23 makes the point. This is what a builder of another hook should take away, and my page lacks it.
- What counts as a home, and why a report or a commit message does not.
- The replay with "came back later" as its measure, which is the evidence that the lost things mattered.

## The three things at the end

**Would somebody who was there find the days again?** In the main, yes: the two checks of 24 December, the complaint of the 26th, the program, and the first run on the 28th. They would miss the rule that answered the complaint, and the sharp reply on the question about pushing. They would also wonder at the paragraph on the other hooks. What the first check found is passed over: the curator's main job for the morning had dropped off the list, and the account names only "two promises".

**What would somebody with the like work do differently because of it?** They would tie a check to a moment that a program sees, let it bring findings, and replay it over old talk before they build it. They would accept only places from which somebody works. That is much. They would not learn that an item on the list can be the coordinator's own to do and not the curator's to answer, that lists after short breaks are nearly empty, or that the workers' reports are where most is lost.

**Grade: 3.** The design and its evidence are told well and correctly. What is missing is the half that concerns conduct, and the end of the story is told too kindly.

**How its build brought this about.** The account is built round the program: `method`, `test` and `not_taken` follow the report of the hook study, which weighed five checks, so the other four came along. A rule in a skill has no field of its own, and so it sank into the list of commits. And `worked` and `open` stop at 06:37 on 28 December, though the account gives 28 December as its end. The reply at 09:51 opens on another subject, pushing, and a cut by topic leaves it to another account.
