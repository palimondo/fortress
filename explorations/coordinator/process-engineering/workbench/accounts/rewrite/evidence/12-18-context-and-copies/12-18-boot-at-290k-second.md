# The coordinator's context after a boot, and how fast it fills: 18 December 2026

## The days, before the account was opened

All times are UTC.

**What brought it up.** The curator had compacted the coordinator at 23:57 on 17 December, at about 500K tokens, so that it would answer fresh. Forty minutes and eleven messages later the window showed 450K: "When did you get so bloated so quickly after restart?" (2b4dd55e-9fce), and "I just rebooted you because you were at 500K and now you are at 450" (dac31af9-c3a2). At 00:19 the curator had already faulted a brief to a Sonnet scout that told it how to dig in a transcript: "The whole point of delegating here is lost" (84f5fcff-27dd).

**How it went on.**
- The coordinator answered with a guess, "most of it is the boot itself", with file sizes that it took for about 140K tokens, and asked at once for a lighter boot (b4e327de-7b99). The curator: "Don't speculate. Just count your reads from the transcript" (562eaceb-39a0).
- The count, in characters: 840K in all, of which the boot's reads were the largest (facts' openings 179K, decisions 149K, held list 61K). It asked again which form the next boot should have (68e6a11f-b50d). This count did not show the coordinator's own reasoning.
- The curator answered neither question but arranged a measurement: compact now, "and I'll note the size of your context after boot" (9b654d59-a99c). The boot read only what it names, and the curator posted 290.2K (d6cb5e6e-874f).
- The coordinator split the number (decisions 53K, facts 62K, of which 42K are the 63 facts that decisions cite, printed whole; skills 42K, held list 21K, about 105K that no boot read explains) and put four forms of the boot to the curator, recommending the facts as titles only, 250K (80592ffb-5337).
- The curator refused: "No changes to boot. I didn't ask for them. That was your own initiative. You guessed wrong." What they wanted was an explanation: one scout on why the size after a boot had grown from the 250K they remembered, one to compare the last two stretches and to find "where you forgot to delegate and wasted context" (1fdde465-2a87). The coordinator dropped its question (db5e431c-779c).

**What the scouts found** (agents a904a49df274c8505, aff43a28776caf0c7; told in 9e38ff34-5462 and 303c527a-373a).
- *Growth.* From 256K on 6 December to 288K. The boot's reads grew by 48K, and a smaller start and lighter skill reads took back 13K. Facts gave 22K, mostly since 63 facts are cited by decisions instead of 49 and each of these is printed whole, at about 14 times the cost of its title. The held list gave 15K, 19 new decisions 11K.
- *Filling.* The stretch before went from 297K to 503K in 11 hours and 28 messages, the last from 317K to 468K in 47 minutes and 16 messages: 7.4K against 8.9K a message. So the pace of the messages was the difference, not chiefly waste in each, and the room from a boot to 500K holds about 25 messages. The largest share after the boot was the coordinator's hidden reasoning, 42% and 36%, which stays in the context. Briefs took only 2K to 3K.
- *Waste in the last stretch.* Four scans of the transcript by its own hand before it sent a scout (16K); that scout's answer, asked for in full, 15K where 3K to 4K would do; reading ahead for a question not yet asked; Java source (10K); counting old batches' runs (15K); long stretches of the review queue and PLAN for two small edits (22K). The coordinator added that it had just done the first again, for the low-bits question (10K).

**How it ended that night.** At 01:11 the window stood at 352K, and the curator asked whether the coordinator had the ground for its next question or needed a scout, so as not to "repeat the mistakes from the last session" (41aafcd3-4842). The coordinator sent one with a short brief and a cap of 1,000 words (0514d8fc-f241), and later had a scout and Fable hand texts on without reading them itself (5446e023-5810). The context filled all the same: 438K at 01:52, where the curator doubted that it was in its prime (59f599cb-344c), and 577K at 05:14, named as the probable cause of four mistakes: "You piss me off again" (6b9883b0-889f, 3651fbc4-3de3). The curator chose a clear after the running work instead of a compaction, to save quota (651e9868-5226). After the clear the coordinator booted at 10:01 and stood at about 380K at 10:10, with the first wave of workers launched and no message of the curator's yet (state at a1da12bd-11dc), and the day's context ran into an automatic compaction at 784K just before midnight.

**What came of it.** The boot stayed as it was. Two lines went onto the held list, the over-long brief (7674e066f2) and, added by the week's review at 10:43, the speculation and the unasked proposal (37c466b0bf). The same review found that the scouts' answers stood in chat only, and had them saved (now `process-engineering/week-review-2026-12-18/evidence/context-scouts-2026-12-18.md`). No rule on the coordinator's own reading came out of this day. The same question came back on 22 December at 530K, with 125K of reading that should have been delegated (eb24051c-13c5, 663d7271-5f7b), and only then did the skill get one: a worker or a copy of itself reads, at most 20K characters for a message (1ada823110). That day the coordinator left the boot alone, citing 18 December (93f59531-6940).

## The account held against the days

The account is `tmp/rewrite/account/12-18-boot-at-290k.yaml`. I read it after the page above was saved. Its course is the course of that night, and every number that I checked against the scouts' reports, the coordinator's messages and the state of the context is right. It has one statement wrong, and its weightiest gap is what came after.

**What it has wrong**

1. Under `open` it says: "Whether the coordinator needs all that it reads there was not asked in these days." The coordinator did ask it, in the message with the four forms (80592ffb-5337). It said what each read is for, and that the facts printed whole at the boot are printed again before each use. The curator refused a change of the boot, so the question was raised and turned down, not overlooked. A reader who takes the sentence as it stands would put the same question again as a new one, which is the very thing that the curator rejected.

**What it lacks**

2. *The sequel.* The account ends on the morning of 18 December with "No rule came out of it". That is true of the day, but the matter went straight on.
   - On 19 December, at 464K, the curator again faulted the coordinator's own digging. They asked for a script that counts what each turn costs, and proposed that the coordinator send a copy of itself for longer research (73c28f12-3678). The counting tool was built that morning and gave the totals by source (637e0c10-6d34).
   - On 22 December, at 530K, about 125K of reading was again found that a worker should have done (663d7271-5f7b). Then the rule came: a worker or a copy of the coordinator does the reading, and at most 20K characters come back for one message of the curator's (1ada823110).

   Somebody with the like work learns from this account that the existing rule was not followed, and not that a sharper one has replaced it. One sentence under `outcome` or `open`, with the commit, would do. If another account tells of those days, its name would do.
3. *The reasons for and against each form of the boot.* The account gives the four forms with their sizes, but not how they were weighed. Without the facts' titles the coordinator would have to guess the search words for a fact that it does not know exists. Without the decisions it would meet one only when it thought to search for it. This is the part that a worker on the boot's size needs most, and it stands nowhere else in the account.
4. *How the present form came about on 5 December.* The account tells that the lighter reading was tried and taken back. It leaves out that two hours after that the curator settled the form of today in plain words: the facts under the decisions whole, all others by their openings, since the openings had been rewritten for just this purpose (6418241e-0df6). So that form is the curator's own decision, and this explains the sharp "No changes to boot" better than the try alone.
5. *The coordinator's own reasoning as a place to save.* The account names it as the largest part after the boot. It leaves out that the second scout held about 15K of it in the last stretch to be avoidable: long reasoning before small calls, told to the curator in 303c527a-373a. The list of waste therefore reads as if only reading and briefs could be cut.
6. *The curator's words.* There is no quotation in the whole account. "When did you get so bloated so quickly after restart?", "Don't speculate. Just count your reads from the transcript" and "That was your own initiative. You guessed wrong" are short, and they carry what the paraphrases lose: that the guess angered the curator more than the size did, and that the curator was angry again at 05:14.

**What is unclear in it**

7. The facts are read "by their opening sentences", and the recommended form gives "every fact by its title alone". Both are the same line of an entry. A reader who was not there takes them for two things, and then cannot see what the recommended form would have changed: only the 63 cited facts, which would no longer be printed whole.
8. "Its next question" and "the judge of that question" never say what the question was. It was how a program takes the low bits of a wider integer into an 8- or 16-bit type. Somebody who was there would know the night by it at once.
9. "Reading during the boot for a question that nobody had asked yet [...] This is why that boot ended at 317K." The cause is the account's own inference from the scout's remark that 20K could have been saved. The coordinator also corrected the scout here: part of what it counted as extra, the part on running workers and the curator's profile, is named by the boot. This is a small thing.

**What it has better than my page**

- The try of 5 December and its withdrawal within two hours, and that neither of the two mentioned it that night. I had missed this, and the sources bear it out (5e335f6f88, fff9c360b8, 2cd376aa-cc0d). It is the most useful find in the account.
- The comparison of the two scouts' briefs by what came back, 41,000 characters against 5,400. Both figures are right, and they show what a short brief with a limit is worth.
- That the growth from the boot to 05:14 was about 8K a message, no less than in the stretches before, although from 01:11 on most of the searching went to scouts. I had only the sizes. This says honestly that delegating the searches did not slow the filling.
- How the scouts measured, which lets somebody repeat the count.
- The growth from 326K to 487K on the morning of the 18th without a message from the curator.
- That nobody tested whether the full context caused the night's mistakes.

Nothing in it is foreign to the topic.

## The three things asked for

**Would somebody who was there find the days again?** Yes. The guess, the count, the measured boot, the refusal, the two scouts and the 577K at the end stand in their order and with their right weight. They would miss the curator's voice and the name of the question that was waiting.

**What would somebody with the like work do differently because of it?** They would count from the transcript before they name a cause, and measure a boot alone. They would not propose a lighter boot without being asked. They would brief a scout with the question, the place and a limit, and would know that citing a fact in a decision makes each boot heavier. They would not learn that the coordinator's own reading has had a limit since 22 December, or why each lighter form of the boot was thought worse. By the sentence under `open`, they might raise again a question that the curator had turned down.

**Grade: 4.** It is accurate, in order and useful. Before it stands for these days, it needs the sentence under `open` corrected, a pointer to what followed on 19 and 22 December, and the reasons for and against the forms of the boot.

**What in the way it is built brought the faults about.** The account is cut at the end of its one phase of the talk, so the next morning and the rule of 22 December lay outside of what its writer had to tell. The field `open` asks for a statement about what was left, and the writer filled it with a sentence about the whole of the days without holding it against the message that the account itself cites for the four forms. The course is told as a chain of events and figures. So the options came in with their sizes, and their reasons, which are neither, fell out. The same holds for the curator's words, which were turned into reported speech throughout.
