# What fills the coordinator's context: 2026-10-29

## The days, before the account was opened

**What brought it up.** The coordinator had compacted and booted light on 28 October at 06:04 UTC, and for a day it delegated almost everything. From 05:22 UTC on the 29th the curator read the corrections of POSITIONS on a page and commented there. At 08:19 the curator noted that the context stood at 661K (`9c107092-285e`). At 09:14 the curator asked for a scout (`a58f67bc-60b3`): are the comment actions so costly, or did you make many calls in response, or read documents several times? The curator wanted to stay light, and did not want the coordinator to edit its own skill at 688K.

**The guess and the measurement.** The coordinator launched a Sonnet scout and gave its guess before the numbers: the comment tool is costly by its shape, with fixed boilerplate and whole threads read again (`2562ad58-35a2`). The scout walked the transcript with a script and was back in 18 minutes (`explorations/coordinator/postmortem-2026-10-28/evidence/context-spend.md`, commit `5d07903a3f`; agent `a79dbce80d383a7a3`). The context had grown from 107K to 693K:

- The coordinator's own output made 45 percent: 128K of tool inputs (Bash commands 71K, briefs 32K), 86K of thinking, 49K of text.
- Tool results made 25 percent, the workers' hand-back messages 13, notices 8.
- Reading the comment threads made 6 percent, 70 percent of it the tool's fixed frame. Rereading three threads cost 9K. Hardly any file was read twice.
- The comment window grew by 160K in just under four hours: 25 comment turns of about four calls and 5K each, most with an edit of the held list and a commit of its own.

**What the coordinator said of it** (`b0df4a8c-9732`). The numbers corrected its guess. The cost was its own pattern, so the lever was fewer calls for each comment, held-list edits in batches, and shorter thinking. It also said that the comments "did not change the rate". Its own figures say otherwise by the hour: about 40K against about 32K in the delegating morning. So the curator's impression of a faster growth had something in it. By the call the comment window was cheaper (1.4K against 2.3K), but it had many more calls.

**What came of it.** At 12:35 the curator said that this should go into the next update of the coordinator skill, as guidance on comments in pages (`3e5dc7a9-38b1`). The coordinator put it on the held list (`9305ced4-7ffd`, commit `8c23b0c942`): read a thread once, batch the edits and the commit, reply and think short, bring the points to the chat as one list. The corrections landed at 13:02, and the curator compacted at 730K.

**The rest of the day.** The next context opened light. The coordinator told the curator "about 75K" (`6f1853fb-7c1a`), and the transcript's count was 156K. In the evening it advised a compaction before the night's landing, with good reasons: everything was on file, and the curator was there to say "boot light". It gave the context as "about 170K" (`087fd956-d7a7`), and the count was 340K. Nobody noticed either error. At 22:04 the curator objected to a brief that micromanaged a worker (`fef6b5f2-8f09`), which became a separate matter.

**Afterwards, outside these days.** On 1 November the curator questioned the drafted rule: which of these costs does the coordinator control, and which does the tool dictate (`16d901b9-ad41`)? On 2 November the curator refused the repeated "holding" on each thread, and wanted a comment that needs work now to get it now (`4b9fe62e-7631`). The rule landed in that form with `5114bfeceb`: "." in the chat, the points kept in the context, one edit of the held list at the end.

## The account held against the days

The account is `episodes/10-29-context-spend.yaml`. Its core is right: the question, the scout, the growth from 107K to 693K, and the shares by source all agree with the report. What follows is in order of weight.

**1. Wrong: "How to write shorter briefs and notes ... was not taken up."** For briefs it was taken up on both sides of the measurement.

- On 28 October at 07:37 the curator had already told the coordinator that it was spending its context on micromanaging workers in long briefs (`9a2ff971-c2a5`).
- On the 29th at 22:04 the curator objected again (`fef6b5f2-8f09`). A scout then gathered the curator's words on briefing (`e4ea7bcece`, 22:25).
- The rule on short briefs landed in the skill on 2 November (`41213e2d3e`, `5114bfeceb`), with the reason "Each extra reading costs your context".

Somebody who was there would object to this sentence. Somebody who was not would take a settled matter for an open one. For the notes and commit messages the sentence may hold. The Bash inputs were 71K, more than twice the 32K of the briefs, and I found nothing on them in these days.

**2. Misleading: the comments are cleared too fully.** The title says that the growth was "not the comments on a page that were blamed", and `worked` says "What cost was the pattern". This repeats the coordinator's message. The report's own table for the 25 comment turns, 126K in all, says something else:

- What the page's comments brought in was about 61K, nearly half: the thread reads 35K, the notification results 19K, the cues 4K, the reply results 2K.
- The coordinator's own output in those turns was 41K, a third.

The 6 percent is the share of the thread reads in the whole 27 hours. In the comment window they were 22 percent, and the account does not say so. It also leaves out the notifications, about 3,000 characters for each comment, most of it a fixed preamble, though the coordinator named them to the curator. A reader learns to batch commits and doesn't learn that each separate wake-up has a price. My own page above missed this too.

**3. Softened: the rate.** The coordinator said that the comment window grew no faster than the delegating morning. That is wrong by its own figures: about 40K an hour against 32K. The account writes "no faster than some hours of the day before". That is true, but it hides that the coordinator's comparison failed and that the curator's impression had a ground.

**4. Lacking: why the curator asked, and that the curator's second guess was right.** The curator asked whether the tool was costly, or whether the coordinator made many calls in response (`a58f67bc-60b3`). The account gives only the impression that the context filled at once. The curator also said what the answer was for: to stay light while the corrections were finished, and not to have the coordinator edit its own skill with 688K in its context. This is the practical decision of that morning, and the account has only "before the session was compacted".

**5. Lacking: what became of the guidance.** The account stops at the held list. On 1 November the curator asked which of these costs the coordinator controls at all (`16d901b9-ad41`), and on 2 November corrected the draft (`4b9fe62e-7631`). The rule that landed (`5114bfeceb`) differs from the one in the account: "." in the chat, an answer on the thread only when a comment opens a discussion, and work that is needed now done now. This lies after the account's day. But a reader who follows `done` as it stands follows a version that the curator changed.

**6. Smaller errors.**

- "Had left all reading to workers": it had left most of it. The coordinator read files with Bash for 36K tokens.
- "An edit of the held list and a commit each time" is said of the 25 turns. The log has 18 such commits, one for each comment or revision.
- The coordinator's first guess is given as the tool and the workers' messages. It also named about five calls for each comment, with the held-list edit and its commit, so it was partly right.
- "No way to switch the copies off was known" has no source in the messages that the account cites. The coordinator only called the copies a harness cost.

**7. Not told, and perhaps worth a line.** Twice on the same day the coordinator told the curator a context size of about half the real one: "about 75K" at 156K (`6f1853fb-7c1a`), and "about 170K" at 340K (`087fd956-d7a7`), the second as a reason in its advice to compact. The lesson next to this measurement is to read the size from the transcript and not to estimate it. The account's `kind` even names "claim without a look".

**What the account has better than my page.** It explains how the figures were made: the growth is exact, its division is an estimate by characters, with the two weights. It says that the script was not kept. It explains the double skill copies. Somebody who wants to measure again is helped by all three.

## The three answers

**Would somebody who was there find the days again?** Mostly. The question, the scout and the surprise in the numbers are there. They would miss their own reason for asking, and they would object to the sentence on briefs.

**What would somebody with the like work do differently?** They would measure from the transcript before they blame a tool, know how to divide the growth, look first at their own output, and collect edits and commits while the curator comments. They would not learn to save the wake-ups themselves, and they would think that nobody had worked on shorter briefs.

**Grade: 3.** The measurement is well told and the main lesson is right. One sentence is false, and the finding on the comments is one-sided.

**What in its build brought this about.** Its `from` list names four messages, all between 09:14 and 12:37, and the numbers follow the coordinator's summary (`b0df4a8c-9732`) even where the report's tables say more or say otherwise. The report is named under `docs`, but its table of the comment turns was not used against the summary. The field `open` was filled from the same few messages, without a search for whether the matter was taken up that evening or had been raised the day before.
