# 31 December: findings that stood on file already, and the way to them

## The day, told before the account was opened

Times are UTC.

**What brought it up.** After batch 46 the two had spent five days on the question why the gap ledger keeps growing. At 06:30 the coordinator proposed next steps (`1dd3c67f-11e1`). At 07:09 the curator held them back (`27eff5cf-4f2c`): this was not the first round of improving the process, each post-mortem soothed a worry and solved a part, and "I worry that we are now again redoing work we did earlier already without reusing our past learning." They asked how often the coordinator, its clones and its workers had gone back to earlier process documents since the last batch, and whether the annotated conversation had been used enough.

**The count.** A clone counted it in eleven minutes (`2d4fe543-2360`; `kaizen-timeline-2026-12-31/evidence/reuse-in-this-round.md`, `97d913a94e`). Of 55 agents sent for process work, 14 opened an earlier process document, eight of them only on 30 December. One brief of 55 named such a document, and three asked for earlier studies. 39 agents looked into the past talk, in some 280 calls; three asked the annotations, the others searched by words. All nine findings of the round stood in an earlier document: one was known, one in part, seven were found again. The dearest: that the ledger is not planned from, with its remedy, stood in the review of 23 November; that prompts stand above the skill stood in two maps of 19 December, opened only after three clones had been sent to measure 343 prompts. The rule "Look first whether it is known" had stood in the skill all the time. INDEX alone would not have helped: ten of 16 short searches for these findings gave nothing, since a report's line there does not name its findings.

**The same mistake once more, within the hour.** The curator told how the project is meant to work: pay for learning once, and hand it over (`a676d9ad-9fd6`). The coordinator answered with seven questions to their memory (`524d6180-7144`). They replied that their word on these was on file, and that the coordinator should see what the lenses can answer, build what is missing, and come back only with what is not there (`0a925be4-9661`). "Lenses" meant more than the annotations (`9ac55057-f562`).

**What was found and built.** The stock-taking (`bfb85f6b-60a8`) found 2,212 episodes in the annotations that no command had ever shown, and three large studies of the talk, 123 dollars of reading, that lay only in a scratch folder. They were stored as lenses (`way`, `mistakes`, `agreements`), `phases` and `pleased` were added, and `map.py` leads from a phase down to the messages. All seven questions could then be answered in some 25 searches, one of them by words (`5fb96fd3-7963`). Three questions went back to the curator; they said of the first that it too was on record (`03e68d48-e1e4`), and it was (`821d339e-8331`).

**The change to the way of working.** At 08:24 the curator asked that the lenses be documented in the skill, and whether the skill sends one to the workbench at the right moment (`5d99a077-0a69`). It did not: it named the workbench for "a study", and its list of commands began with time and words, so everybody searched by words (the clone `ad994c5bf28784ec3`). Changed in `8c2d90d2da`, `665afb809b`, `93790904f5`, on main at 08:48:
- `SKILL.md`, "Look first whether it is known", now names the past of our own work and when to look: when the curator asks about it, before somebody is sent, before a finding is told as new.
- `analysis.md`, "Finding out what happened": the earlier studies first, then the marks from the large to the small, words last. The brief names the studies that were found by their paths.
- `STUDIES.md` opens with the findings by what one asks. It had been a table of methods that ended on 24 December. Whoever ends a study adds its line there.

**How far it was tested.** A cold reader gave twelve flags, all worked in. Four fresh sessions answered two questions, each with the old and the new text. All four answered well, and the old text also led to `STUDIES.md`, so the trial shows no clear gain: 37 calls against 38 on one question, 64 against 53 on the other. The text as mended afterwards was not tested. The real test is named in the commit: at the next round, count again how many agents open the studies or the marks first (14 and 3 of 55) and how many findings are found twice (7 of 9). Nobody has done it yet.

**Later the same day** it came back in small: the coordinator sent a clone for what a writer already knew (`3fbb04c8-11ee`), and invented a check that the clarity workflow already had (`25aa1032-6ffa`). In the evening the curator had to remind it of the principle of the morning (`190754e5-2006`).

## The account held against the day

**In short:** the account is sound. It tells the day in its order, its numbers are right but for the trial, and it explains more of the cause than my page does. What follows is in order of weight.

**1. The trial of the skill's new text is told wrongly.** I went through the calls of the four sessions. The account says that for one question the old text led to a search for words by the seventh call, and the new one only by the 23rd. The seventh call of that session (`a04ecb359aa2b8ae9`) was `git log --grep='boot'`, a search of commit messages. Its first search for words in the conversation was its 23rd call, just as with the new text (`aabe215486610f43e`). The account also says that for the other question "there was hardly a difference". There the map came with the 12th call under the old text and with the fourth under the new one. And `STUDIES.md` was opened by the fifth call in three sessions; the fourth (`a996d2f30ed71662a`) only searched it for words at its sixth call and read it at its eighth.

What the calls do show, first use by number of the call:

| | map | marks | words in the talk |
|---|---|---|---|
| boot, old text | 13 | never | 23 |
| boot, new text | 8 | 8 | 23 |
| lost orders, old text | 12 | 5 | 19 |
| lost orders, new text | 4 | 10 | 22 |

So in both questions the new text led to the map sooner, and hardly changed when somebody searched for words. The sentence "It showed little" can stand, with four sessions. Somebody who was not there, and who wants to change this text again, would take a false detail for a measured effect.

**2. It doesn't say what the clause was that the coordinator called its own.** The account has "It had also called a clause its own that came from that review", and no more. The clause is "or says in its report why a row stays" (`2d4fe543-2360`; `reuse-in-this-round.md`, finding 1). It was the way out by which open rows stayed open, so the old review held the finding, the remedy and the hole in the remedy. Somebody who was there finds the moment by these words. Somebody who was not learns nothing from the sentence as it stands.

**3. It leaves out that the complaint was old.** The report of the count, which the account cites, quotes the curator on 20 September (`867914f5-fb2a`: "I don't know whose fault is it that we do not know what we already know") and on 19 December (`f51cddc5-5969`: "Are we redoing the same report over and over and not checking the index?"). It also says that two earlier documents had already described this very failure, and that nobody opened them either. The account reads as if the trouble had first been seen on 31 December. For a reader with the like work this matters: a rule in the skill had been tried against it and had not helped, so another sentence in the skill is a weak remedy.

**4. It leaves out what the same day showed after the mending.** The account says that no new round had begun, so that nothing was seen. That is right for the count, but there were two small signs. At 13:02, four hours after the text was changed, the coordinator sent a clone to find out what the writer of an account already knew, and the curator had to ask (`3fbb04c8-11ee`); the coordinator answered that the skill says to look there first (`29f4ed50-3fd4`). At 14:29 the curator saw that it was inventing a check which the clarity workflow already had (`25aa1032-6ffa`). Both concern a neighbouring rule, who has the answer or the tool already, and not the earlier studies. They may be told in the accounts on the episodes, which I did not open. One sentence under `open` would be enough.

**5. It doesn't mention the timeline.** In the same message the curator ordered a timeline of all rounds of process work (`27eff5cf-4f2c.10`). It was made by one worker, and the curator graded it 3 of 5 (`87435225-5e1d`), because a fixed form had been filled in. `STUDIES.md` sends its reader to it. A half sentence would do: that it exists, that it is a rough draft, and that the told episodes were begun because of it.

**6. One paragraph is partly another matter.** The paragraph on the trace and on `batches` belongs here as far as it says that these two ways exist and what one asks them. The story of the 21 megabytes is about storage and would be missed by nobody here. `batches` answers what changed in Fortress, which is not a question on the way of working.

**What it has better than my page:**
- It says that `STUDIES.md` had existed since 24 December, ordered by study, and that nobody had opened it. So a list alone was not enough, and the order by question is the point of the change.
- It names the limit of the trial that counts most: the sessions were told to answer "from what is on file", so nobody knows whether the skill turns somebody to the studies who does not think of them. I had only said that the trial shows no clear gain.
- It says which lenses carried the seven questions, and that what the curator says in passing lies in no phase. That helps whoever chooses where to ask.
- It tells how the count was made, step by step, so that it can be repeated as the commit demands.
- It says what is still not mended: INDEX does not name a report's findings, and most lenses of readers do not grow with the talk.

## The three answers

**Would somebody who was there find the day again?** Yes. The curator's objection, the count, the seven questions that should not have been asked, the episodes that nobody could see, and the question about the trigger in the skill are all there, in their order and with their reasons.

**What would somebody with the like work do differently because of it?** They would open `STUDIES.md` before a study or a launch, and put the reports that they find into the brief by path. They would file a study's findings under the question that it answers, since a line in INDEX does not lead there. They would not ask the curator what is on file in the curator's own words. And after the next round they would know what to count, and how. They would not learn that the same complaint had been met with a rule before.

**Grade: 4.** The trial has to be put right, the clause named, and a sentence added on the earlier complaints. The rest can stay.

**What in the way it is built brought the faults about:**
- The trial seems to have been counted from the sessions' calls by a pattern such as `--grep`, without looking at what was searched. A number that the writer counted itself has no message behind it, and the field `from` gives no source for `trial`, so a checker had nothing to hold it against.
- An account ends with its days and tells only them. So what the day's own report says about September was left out, though it belongs to what was known on that day.
- With some 1,700 words, of which some 140 are IDs, commits and paths, the account is full, and the clause was probably shortened until its meaning was gone. The space is there if the 21 megabytes go.
