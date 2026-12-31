# What fills the coordinator's context: 2026-10-29

## The days, told before the account was opened

**What brought it up.** The coordinator had been compacted and booted lightly at 06:04 UTC on 10-28, and nobody compacted it for the next 31 hours. On the morning of 10-29 the curator read a page of rewritten POSITIONS entries and left 16 comments on it, from 05:22 to 07:58 (first: 0c85bb2a-47aa). Every comment ran the same way: a notice, the thread read, a reply on the thread, one held-list edit with its own commit and push, and the same words again in chat (work b7a60ae5-d456, 94727ffa-174b). At 08:19 he said that the context stood at 661K (9c107092-285e). At 09:14 he asked for a scout (a58f67bc-60b3): the context had been kept small while the coordinator delegated, and "suddenly" it was full. Were the comment actions so costly, or the many calls in response, or documents read several times? He wanted to stay light, because the next step was an edit of the coordinator skill, and he did not want that done at 688K.

**How it went on.** The coordinator launched a Sonnet scout (a79dbce80d383a7a3) and gave a guess before the numbers: the comment tool's fixed text around each thread, about five calls for each comment, and the workers' hand-backs (2562ad58-35a2). The scout's file, `explorations/coordinator/postmortem-2026-10-28/evidence/context-spend.md` (commit 5d07903a3f), corrected that, and the coordinator said so at 09:33 (b0df4a8c-9732):

- The context grew from 107K to 693K. Of the 586K, 45 percent was the coordinator's own output: 128K of tool inputs (briefs, commit messages, note edits), 86K of thinking, 49K of text. Tool results were 25 percent, hand-backs 13, notices 8. Files read twice hardly counted.
- The stretch of the comments added 160K, but the context already stood at 533K when the first comment came.
- Reading the threads was 6 percent of all growth, 1.7K tokens a read, 70 percent of it fixed text. A whole comment turn cost about four calls and 5K, and there were 25 such turns.
- The coordinator's conclusion: "the lever is on my side: fewer calls per comment, held-list edits batched, and shorter thinking."

One sentence of that answer does not follow from its numbers. It says that the comments "did not change the rate": 40K an hour, "not faster" than the delegating morning's 226K in seven hours. That morning is 32K an hour, with the boot's reading in it. So the curator's impression was partly right.

**What came of it.** At 12:35 the curator said that this should go into the next update of the coordinator skill, as guidance on how to work with comments on pages (3e5dc7a9-38b1). The coordinator put it on the held list for the skill writer: read a thread once, batch the held-list edits and their commit, reply short, think short, bring the points to chat as one list (9305ced4-7ffd; commits 8c23b0c942, 5da547a149). No rule changed on this day. The corrections landed at 13:03, he compacted at 730K, and the light boot that followed stood at about 75K by the coordinator's own word (6f1853fb-7c1a). That evening he asked whether to compact again (3e0f2049-4f8d). The coordinator said yes: all that the night needed was on file, a clean start beats a forced compaction in the middle of a landing, and he was there to say "boot light" (087fd956-d7a7). It put its context at about 170K; the usage numbers say 340K.

**What came later, outside the day.** On 11-01 the curator asked which of the drafted points the coordinator could act on at all (16d901b9-ad41). The check (`explorations/coordinator/process-engineering/skill-rules-regrounded-2026-11-01.md`, rule 4) dropped two. A thread was read again only because he had written on it again, and no rule holds thinking to a size. It found that 55 percent of the comment turns' cost was fixed by the harness. What was the coordinator's choice was writing each point three times and committing each one. On 11-02 he refused a "holding" on every thread, and wanted a comment that needs work now to get it now (4b9fe62e-7631). The rule landed that day (5114bfeceb): "." in chat, the points written to the held list in one edit when the reading is done. Its sense stands in `SKILL.md` today.

**What I would hand on.** The context fills by the length of time without a compaction and by what the coordinator itself writes, more than by what it reads. A long run of small turns, each with its own bookkeeping, adds up. Have it measured before blaming a tool, and before making a rule ask which part is yours to change.

## The account held against the days

My page above stands as I saved it. Where the two differ, I looked at the sources again.

**What the account lacks or has unclear, the weightiest first**

1. **It hands on "read a thread once" without the fact that spoils it.** The outcome lists the guidance as it went onto the held list. The scout's report has three threads that were read again, at a cost of 9K tokens. Each later read followed a new comment of the curator's on that thread (20 comments, 20 reads up to 09:15), and the tool shows a new comment only by a new read. The account mentions no second reading of threads at all. So a reader who was not there takes over a rule that cannot be followed when the curator writes twice on one thread. "Keep the thinking short" has a like weakness: thinking was 15K of the 160K in that stretch. One sentence in the outcome would do: which of the five points the figures support (one edit and one commit for several comments, no repetition in chat), and which they do not.

2. **It leaves open what was settled three days later, and does not say so.** "Which part of a comment's cost the coordinator can avoid, and which the tool dictates, was not asked" is true of 29 October. The curator asked just that on 1 November (16d901b9-ad41). The answer is in `explorations/coordinator/process-engineering/skill-rules-regrounded-2026-11-01.md`, rule 4, and the rule landed on 2 November (5114bfeceb). "It was not in the skill by the end of the day, nor tried" leaves the same gap. Somebody who reads this months later may do the study again, or propose the first version of the rule, which the curator changed. If accounts are to stay within their days, this is no fault of the writer's, but a pointer to the later episode or file is still needed. For the reader who was not there this matters most in practice, together with point 1.

3. **What the coordinator could have done is nearly absent: compact earlier.** The context stood at 533K when the first comment came, after 23 hours without a compaction, and at 05:23 the first call after the night's pause wrote 488K tokens to the cache anew (the scout's report, section 5). The account gives the 107K, the 693K and the 27 hours, but not the 533K. With it, the curator's "suddenly full" is explained in one line: 426K of the 586K had come before the first comment. Without it, the reader keeps looking at the comments, which is where the account spends most of its words.

**What it has that is not of these days' matter.** Nothing that disturbs. The last paragraph of "open", on the two skills that stood in the context twice, is a small point told at length, but it is of the matter.

**What it has wrong.** I found no wrong figure. I checked the 586K and its parts, the 126K, 61K and 41K of the comment turns, the 18 comments with a held-list commit each, the 106K of the delegating morning, the 18 minutes, the 730K, and the sizes of 156K and 340K. One phrase is too smooth: "its guess had been wrong". The coordinator's guess named the fixed frame of the tool, the calls for each comment and the hand-backs. All three were real, and the account itself goes on to show that the tool "was cleared too fully". The guess was wrong in what weighed most.

**What it has better than my page**

- It saw that the coordinator's own reading of the report cleared the tool too fully: of the 126K in the comment turns, 61K came in with the comments and 41K was the coordinator's output. That is the sharpest insight of the day, and I had it only from the later note.
- It gives the size after the boot as 156K, where the coordinator had said 75K. I had passed on the 75K, with a note that it was the coordinator's word, and did not check it. That the coordinator misjudged its own size by half, twice in a day, is of use to every later coordinator.
- It counts 18 comments up to 07:58. I wrote 16, the coordinator's number, which is wrong.
- Its method part tells how to measure this again, and that the division by stretches helped more than the one over the whole session. My page has nothing on that.
- It draws out that delegating alone does not keep the context small: 226K in seven hours, 106K of it the coordinator's own output.

**The three things at the end**

- **Would somebody who was there find the days again?** Yes. The question, the first guess, the numbers, the wish for guidance and the compaction are there in their order, with the reasons. They would miss that the context was already at 533K when the comments began, and perhaps the curator's own remark that the coordinator had been doing "very well at the beginning".
- **What would somebody with the like work do differently?** They would measure from the transcript, not guess their own size. They would divide by stretches before they acquit or blame a tool. They would gather the bookkeeping of many small turns into one, and expect their own output to be the largest part. They would not learn that the guidance was later tested and changed, and so might write the unsound part of it again.
- **Grade: 4.** It is right, clear and more critical than the talk itself. What keeps it from 5 are points 1 and 2 above, and the missing 533K.

**What in its build brought this about.** The account is closed at the end of the day, and its field "open" speaks as of that evening, with no place for where a thing went afterwards. So an answered question reads as an open one. And the outcome repeats the guidance as it was written down, while the examination of the figures stands in the course. The two are not brought together, so the reader is not told that the figures bear out only a part of the guidance.
