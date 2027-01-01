# The boot at 290K tokens: the night to 18 December 2026

## The days, before the account was opened

All times are UTC; the curator's clock is one hour ahead.

**What brought it up.** On 17 December at 23:54 the curator saw the coordinator's context at 500K tokens and suggested a compaction (040e0850-fa1f). It was done at 23:57. Forty minutes later the curator saw 450K: "When did you get so bloated so quickly after restart?" (2b4dd55e-9fce), "I just rebooted you because you were at 500K and now you are at 450" (dac31af9-c3a2).

**A guess, then a count.** The coordinator answered with a "best guess" that most of it was the boot, and in the same message asked whether the next boot should be light, middle or full (b4e327de-7b99). The curator: "Don't speculate. Just count your reads from the transcript" (562eaceb-39a0). The count came within half a minute: about 840K characters since the compaction, of which the facts' openings were 179K, POSITIONS 149K and the held list 61K. The coordinator concluded that the boot was "well over half", and asked about the boot's form again (68e6a11f-b50d).

**The measurement.** The curator chose to compact at once and read the number off the app (9b654d59-a99c). The boot note told the next session to read nothing beyond the boot. The boot ran from 00:45:00 to 00:45:47, and the curator posted 290.2K of 1M (d6cb5e6e-874f). The coordinator broke it down: POSITIONS 53K, facts 62K, skills 42K, held list 21K, PLAN and boot note 5K, and about 105K that is not the boot's reads. It then offered four forms of the boot and recommended printing every fact by its title only, which would save 40K (80592ffb-5337).

**The refusal.** "No changes to boot. I didn't ask for them. That was your own initiative. You guessed wrong." (1fdde465-2a87). The curator wanted an explanation, and ordered two Sonnet scouts: one on how the size after a boot had grown, one comparing the last two stretches from boot to compaction, to show "where you forgot to delegate and wasted context". The coordinator dropped its question (db5e431c-779c).

Nobody said that the recommended form had in its main point been tried before, the cited facts by their openings only. On 5 December the curator had found 285K "shortly after compaction" high (15c192df-793c); that context was in fact eleven hours old, with a few turns of work in it. The coordinator cut the cited facts to their openings (5e335f6f88) and put them back within two hours (fff9c360b8), because the curator had ruled on 17 November that the decisions are read grounded in the facts they cite (2cd376aa-cc0d). The curator confirmed the present form that day (6418241e-0df6).

**What the scouts found.**
- First scout (a904a49df274c8505; relayed in 9e38ff34-5462): boots of 6 to 8 December came to about 235K to 270K, those since 12 December to about 265K to 290K. From 256K on 6 December to 288K, the reads grew by 48K and other parts shrank by 13K. Facts gave 22K, because the cited facts, printed whole, went from 49 to 63, and citing a fact costs about 14 times its title. The held list gave 15K and 19 new decisions 11K. The boot of 23:57 had ended at 317K, so the climb to 450K came after it. The scout's transcript began on 6 December, so it called 290.2K the first size posted after a boot and missed the 285K.
- Second scout (aff43a28776caf0c7; relayed in 303c527a-373a): the earlier stretch went from 297K to 503K over 28 messages in 11 hours, the last from 317K to 468K over 16 messages in 47 minutes. That is 7.4K against 8.9K a message, so the difference was mostly pace. The largest share after a boot was the coordinator's hidden reasoning, 42% and 36%. Briefs cost 2K to 3K. Avoidable: its own searches of the transcript (16K), a scout's answer of 15K where 3K to 4K would do because the brief asked for every message in full, reading ahead for a question not yet asked, checking Java source and counting old batches itself. The coordinator added that it had just done the same again for the low-bits question.

**How it went on that day.** The curator posted 352K at 01:11 and asked for a scout so as not to "repeat the mistakes from the last session" (41aafcd3-4842). From then on the digging went to scouts with short briefs, and material for Fable 5 was passed on unread (5446e023-5810). The context still grew: 438K at 01:52 (59f599cb-344c) and 577.4K at 05:14, with "You piss me off again. Probable cause:" (6b9883b0-889f). The coordinator named the errors it put down to that: it had tied the small integer types to the binary words, missed the curator's word of 17 December, and stamped times an hour late (3651fbc4-3de3). The curator chose not to compact, since that would eat the last of the week's quota, and to clear before the next session (651e9868-5226). After the clear the context stood at 326K at 10:06 and 577K again at 12:28.

**What came of it.**
- The boot stayed as it was.
- The scouts' reports were at first only in chat. The week's review saved them at 10:43 as `explorations/coordinator/process-engineering/week-review-2026-12-18/context-scouts-2026-12-18.md` (37c466b0bf), and the held list got a line "for analysis": asked for a count, the coordinator speculated, and it proposed a change of the boot on its own.
- I found no rule in the skills of that day against the growth itself. The rule that a brief gives no steps already stood in `delegating.md`.
- On 19 December, at 464K, the curator raised the coordinator's own digging again and had a script made that counts what each turn costs, `turn-spend.py` (73c28f12-3678, 9242705872).

## The account, held against the days

The numbers and quotations that I checked in the account agree with the messages and the two scouts' reports: the sizes of the boot, the shares of its parts, the two stretches, the lengths of the two scouts' answers (about 41,000 and 5,400 characters), and the times. What follows is what would change something for a reader, the weightiest first.

**What it lacks**

1. **The end of the day's topic.** The account stops about an hour after the boot, with the short-brief scout at 01:11. The curator went on posting the size: 352K at 01:11 (41aafcd3-4842), 438K at 01:52 (59f599cb-344c), and 577.4K at 05:14 under the words "You piss me off again. Probable cause:" (6b9883b0-889f). The coordinator answered with four errors of the night that it put down to the full context (3651fbc4-3de3). This is the only place in the day that says what a full context costs: worse work. The account gives no cost at all beyond "to get answers from a fresh coordinator". It also lacks how that context ended: the curator did not compact, because that would have eaten the last of the week's quota, and cleared before the next session (651e9868-5226). Somebody who was there would miss this first. Somebody who was not there doesn't learn that, after the whole investigation, the same context grew larger than the one that had been complained of.

2. **The recommended form had been tried and withdrawn 13 days before.** On 5 December the coordinator cut the cited facts to their openings (5e335f6f88) and reverted it the same morning (fff9c360b8), since the curator had ruled on 17 November that the decisions are read grounded in the facts they cite (2cd376aa-cc0d). "Not taken" gives only the reason of the night, that nobody had asked. A later coordinator who sees the boot too large reads there that titles alone save 40K, and that the objection was one of manners. So it may propose the same a third time. The account should give the standing reason, or name the episode of 5 December, which has its own account (`12-05-what-a-boot-reads`; I know only its name). In the night itself nobody mentioned it, so the account would have to say that this comes from the earlier days.

3. **What followed on 19 December.** "Nothing else was changed" holds for the boot. But the next day, at 464K, the curator raised the coordinator's own digging again and had a script made that counts what each turn costs the context, `turn-spend.py` (73c28f12-3678, 9242705872). That is outside the account's day, so one clause would do. It is the tool that somebody with this question would want.

**What it has wrong, or too strong**

1. **The title's cause is only a part of the growth.** It says that the boot grew "since each new decision brings the facts that it cites into the boot whole". By the first scout, the reads grew by about 48K tokens: 17K from cited facts, 6K from the titles of the other facts, 11K from the decisions themselves and 15K from the held list. Only nine of the 19 new decisions cite the new facts, and part of the 17K is old facts that had been made longer. The section "why" has these parts right. The title is what an index shows, and it hides the held list, which is the second largest cause and the easiest to shorten.

2. **"The curator orders a compaction when the context nears 500K tokens"** is told as a fixed practice. That night it was so, but the same curator let the next context run to 587K and ended it with a clear, and the one after ran into an automatic compaction at 784K. A reader would take 500K for a limit that is kept.

3. **The scouts' report is named only as a document, and its saving is not told.** It reached the curator in chat only, and the week's review saved it ten hours later in the commit that the account names merely for "the line on the held list" (37c466b0bf). This is small, but it is why the numbers still exist. The path that the account gives is the right one today; my page above gives the path at that commit.

**What it has that is not of these days' matter.** Nothing of weight. The sentence on the example out of an old review that the review did not hold belongs to the question of the small integer types. It serves here as proof of what a short brief yields, but without that question it is a riddle to somebody who was not there.

**What it has better than my page**

- It explains how the two scouts measured: the `usage` fields of each answer, and the size of each file from git as it stood at each boot. A later worker can repeat that from the account, and could not from my page.
- It says that the first boot of the night had ended at 317K and not at 290K because of reading beyond what the boot names.
- It sets the long brief against the short one with the length of both answers, which shows the lesson in numbers.
- It explains its terms (POSITIONS, FACTS, held list, compaction) before it uses them.

## The three things at the end

**Would somebody who was there find the days again?** The first hour, yes, in full and in the right order: the complaint, the guess, the count, the measured boot, the refusal, the two scouts. The rest of the night, no. What the curator would remember best of the topic, that the context stood at 577K by five in the morning and the work had gone wrong, is missing. The tone of the exchange is also flattened: that the curator was angry, first at the guess and then at the unasked proposal, does not come through.

**What would somebody with the like work do differently because of it?** They would count from the transcript before they answer a question about size, and not guess. They would measure a boot alone. They would send a scout with a question, the places and a limit of words. They would know that the room between a boot and 500K is about 25 messages. They would not learn that a change of the boot's form to titles alone goes against a ruling of the curator's, nor that the same full context came back within hours although the digging had gone to scouts.

**Grade: 3.** It is exact, and its method and causes are useful, but it stops before the topic's last messages on that day and leaves out the reason that settles the option it prices.

**What in its building brought this about.** All the messages that it stands on, in its list `from`, lie between 00:19 and 01:13. The phase it was made from (95) seems to have been read as the whole episode, so the later postings of the size, which stand in the talk about the integer types and about batch 42, seem not to have been looked for. I did not check which phases hold them. Searching the day for the curator's own posted sizes would have found them. The form of the account adds to it: it has a place for what was not taken, but nothing in it asks whether the same thing had been proposed before, and no place for how the day went on after the method had worked.
