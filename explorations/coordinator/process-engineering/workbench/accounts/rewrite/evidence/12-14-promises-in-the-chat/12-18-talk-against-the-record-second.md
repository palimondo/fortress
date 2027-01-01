# The talk against the record, 2026-12-18 to 2026-12-19

## My own page, written before the account was opened

Times are UTC. IDs are those of the messages.

**What brought it up.** In the night of 18 December the coordinator kept telling the curator things about batch 42 that the curator had said otherwise. It tied the 8- and 16-bit integer types to other work, although the curator had said on 17 December "We should build them now"; a scout had to find that sentence (f6a13426, 7931f486). The context stood at 577K tokens (6b9883b0). At 05:21 the curator restated the rule of the work (everything discussed belongs to batch 42 unless they said that it waits) and ordered a check as the first step after the quota reset: a worker gathers only the words of the two, without the tool calls, compares them with the record for misalignment and dropped promises, then the record is corrected and made into one coherent plan (651e9868). The coordinator wrote this into PLAN, the boot note and the check-in for 10:00 (c776fedd).

**The review.** Six Opus readers took one window each of 11 to 18 December. Each had the messages as a text file and looked for four things: promises dropped, the curator's words recorded otherwise or not at all, work in the wrong place of the plan, and accounts of the curator's words that differ from them. The extract had left out messages that the curator sent while a turn ran; a reader noticed, and the missing ones were handed in later. They found about 105 points in some 20 minutes. Two workers corrected the record and the plan, each with its own files; a third brought a design up to date. All was done by 11:03 (62357f96).

- Promises were mostly lost because they stood only in chat or in the boot note, which is rewritten.
- Sentences of the coordinator's stood in POSITIONS as the curator's decisions, and silence was noted as "unobjected".
- Whatever would change a decision was not corrected but left for the curator.

**What the review did not prevent.** The curator gave two of the cut sentences back as soon as they were asked: P-193 at once (58ea5e18), P-190 in a shorter form (5844cbeb). Then the coordinator put `narrow` and `widen` to them as a long question, from a queue item that the review had opened that morning (c0705510). The curator was sure of having answered it. After three rounds of a scout their words of 01:38 turned up: this waits until batch 42 has landed (efa81e41). Reader 6 had found exactly that (its A5), but the item was opened as a free question. At 12:39 the curator asked how the probe for the binary words, which should have been running, had escaped the morning's review (c91ba1fd). The coordinator answered that it had worked through its own list of steps in the check-in, had turned "now" into "after the launch" there, and had not given that list to the readers (66bc6ac4, 75f1663c). The last is not quite so: reader 6 read the check-in by itself, and its B5 names step 9, but for the outdated design and not for the late start.

**The next day.** On 19 December run 2 had waited for a yes that nobody had asked for. The curator proposed that a copy of the coordinator, started every few turns by a hook, does such a check by itself and reports only what matters (ac255df2, 10:34). The coordinator defended the wait with the curator's "hold of 17 December". The curator asked for receipts (73c28f12), and it turned out that the coordinator had written that rule itself, from an answer to one single ask (512305b8). So the case for the check was made in the same hour.

**The trial.** A fork checked the session since the boot: 95 seconds, three false texts and two missing points corrected (1c5968b7). A research report advised against a copy as the checker, since it shares the blind spots (b3b5ec4d). The curator asked whether cheaper models could do it, and wanted data (2fc9b2cc). Haiku and Sonnet then read the same window against the same commit, and a fresh Opus judged all three, not the coordinator (de1e17d6, a8526dd9). Of 19 real problems, 11 of them important (e8550a78):

| reader | real | important | false alarms |
|---|---|---|---|
| Sonnet, fresh | 17 | 10 | 3, mild |
| fork | 8 | 8 | 0 |
| Haiku, fresh | 11 | 8 | 1 |
| fork and Sonnet | 18 | 11 | |

The fork missed the line of PLAN beside the one that the coordinator had just corrected, and repeated its wrong time. All three cost about the same order of tokens.

**What came of it.** The advice: a fork every few turns, which corrects in place, and a fresh Sonnet reader before a compaction or after a landing. The coordinator told the curator that this "waits with your other held points" (e8550a78). It was never written there. The curator's last word on the matter in these days was that the events of the review go into the process review (203ec6a3). On 22 December the coordinator said that it had tested the check and never built it (22c0567c), and on 23 December a copy found that the advice stood in no file that anyone works from (c695d03c): the very fault that the check is meant to catch.

**For whoever does this again.** Give the readers every text that steers the work, the check-in too, and the queued messages. Before a finding becomes a question, search for the curator's answer. Write down the result of the trial where the next step is taken from.

## The account held against the days

The account is `tmp/rewrite/account/12-18-talk-against-the-record.yaml`. It tells the same course as my page, and I found no false sentence in it that would mislead a reader. One explanation stops too early, and that is the weightiest point.

**What falls short, the weightiest first**

1. **Why `narrow` and `widen` were asked.** The account says that the coordinator asked from the new queue item "without looking up the curator's words". That is the coordinator's own explanation (3058cee1, efa81e41). But the review had already found these words and written them down. Reader 6 has them as a finding of its own (`evidence/w6.md`, A5: by the curator's condition this waits until batch 42 has landed). Item 677 quotes them, in its line "Landed". PLAN, as corrected that morning, gives them in its line on the small types. So the words had not been missed. They stood in the item that the coordinator asked from, but that item was also filed as an open question with a default. Whoever reads the account learns "search the transcript before you ask". The days teach something else too: a review can find the curator's word and still hand it on as a question, so read the item whole, and do not open an item as a question where the finding says that the matter is put off.

2. **The common cause is never said in one sentence.** The small types, the nine steps, the sentences in POSITIONS and the false rule about the batch script are four cases of one fault: the coordinator took its own wording for the curator's and worked on from it. The week's `REPORT.md` says this in one line. In the account the reader has to put it together from four places. For somebody who was not there it is the most useful sentence of the episode.

3. **How "now" became "last".** The account says that the coordinator put the probe last, but not how that came about. The coordinator found it on the same day (75f1663c): a reading by Fable said "launches now, beside batch 42's run", and the step written one minute later said "beside the batch's run, not in it". The word "now" fell out in the rewording, and every later edit kept the loss. This is the clearest example in these days of how a word gets lost, and it would take one sentence.

4. **The end of two of the four open points.** The account names four points that were left for the curator and says under `open` that two were not settled. It does not say what became of P-102, which the curator had asked about by name. They rejected the coordinator's first wording as cargo cult (b5a979b5), a worker drew three new ones from the curator's own words, and the curator chose the second later that day. One half-sentence would close it.

5. **The curator's last word on the review is missing.** On 19 December at 11:42 they ordered that the events around it go into the review of the process (203ec6a3). Somebody who was there would look for it. For the other reader it changes little.

6. **A small thing in the numbers.** The six reports hold 106 findings; 107 is the sum of the four kinds, with one finding counted twice. The account knows this ("One finding is counted under two kinds"), but its title still says "107 findings".

**What it has that is not of these days' matter:** nothing. But it is long, about 2,000 words with its references. The prices, and the paragraph on Haiku, could be shorter: a later reader needs to know that Haiku missed the lines on which work acts, and hardly more.

**What it has better than my page**

- **The check-in.** I wrote that one reader had opened it. Two had, as the account says: readers 3 and 6. It is also right that neither noticed the place of the probe.
- **The item on `narrow` and `widen`.** I wrote that it "was opened as a free question". It was filed as an open question, but it quoted the curator's words; point 1 above puts this right.
- **The method.** It says why the extract missed messages (they stand under `queued_command`), how the findings were sorted, and that a sentence taken out of POSITIONS is not replaced by a new one. With this somebody could repeat the review. My page does not give enough for that.
- **The repair after the trial.** The worker searched for the false rule by its words and by its subject, and found lines that no reader had named. I had left this out, and it is the best practical lesson of the second day.
- **The limits of the trial.** It was one trial on three hours of talk, and the copy was asked for less than the other two, so its lower count does not show what it had seen.
- **What the skill took up,** and that the recommendation never reached the held list. I checked the list as it stood after the trial: it has only the curator's idea.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The night's quarrel over the small types, the long question that should not have been asked, the probe that did not run, the false rule and the three checkers are all there, in their order and with their reasons. They would miss the curator's last order and the choice on P-102.

**What would somebody with the like work do differently because of it?** They would take the queued messages into the extract, give the readers the check-in as well, leave to the curator what changes a decision, and put each such point with its text instead of its number. For a regular check they would take a copy and a fresh Sonnet together, and no Haiku. After a find they would search for the false statement everywhere. They would not learn to read their own review's findings before they ask, since the account gives another reason for that failure.

**Grade: 4.** It is correct, complete in its course and usable as it stands. The first two points are worth a change, and each needs only a sentence or two.

**What in its build brought this about.** The course tells each incident by itself and takes the reason from what the coordinator said about it afterwards. So where the coordinator's explanation was incomplete, the account is too. And no field asks what the incidents have in common, so the shared cause is left to the reader, although `method` and `test` have a section each.
