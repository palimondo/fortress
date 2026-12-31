# The held list, 27 September 2026: what the days were

*Written before the account was opened. Times are UTC.*

**What brought it up.** The curator had been up all night. They were reading the coordinator's long replies of the night from the top and answering each one while new ones arrived below ("a spiral wall of text", 68c9b12f, 07:38). Twice they had said that they feared a point would be lost, and that they did not know which list held what: 95f73058 (06:11) and c3e71a80 (06:40). At 06:40 the coordinator drew the line: the held list is only for points raised while the curator reads and replies turn by turn, and a question that waits for a decision goes to `PLAN.md` (0a8f1f3f).

**The replies.**

- 07:49: "you need to hold my decisions and not produce new large replies" (93d0dd3d). The coordinator promised one line for each point, and in the same reply listed three open questions of its own (809c650d).
- 07:55, delivered 07:57: a long dictated message on the gap ledger: who writes into it, whether it was sorted, stable row numbers, doubt about grouping by plan phase, no go yet, "this is something you just hold, right?" (f2167f3e). The coordinator gave back eight numbered points (d2f27db6).
- 08:01: "Don't repeat the held list, just briefly acknowledge new held items" (af02824a). Then the curator asked whether the coordinator had read the note on this very pattern (e7f34a28). It had not in this session (067907da). Told to do so (b8984d73), it read `wall-of-text-spiral.md` and `restate-and-hold.md`, and settled on: only the new points, a line each, and "Holding", three lines at most (35744dfc).

What nobody said that day: the coordinator had followed its written rule. The protocol said "the reply is that list and 'holding'". The note of 23 September contradicts itself. Its description of what worked says "the new list line(s) plus Holding, three lines or fewer", but the wording that it proposed for the protocol says "says back only that list", and that half went into the protocol and survived the rewrite of the same night. Commit 326b8063d6 (08:06) mended the clause.

**The file.** The eight points stood only in the conversation until the curator, seeing 700K tokens of context, asked at 08:05 whether everything was on record before a compaction (6f7b281d). Then they were written into `postmortem-2026-09-19/held-list.md` (326b8063d6). They took the place of ten older items, "The decisions in front of him", and the coordinator did not mention that. The curator took the commit for the list being put into the protocol, and that was cleared up (e4440f3f, 1a765999).

- 08:19: does the list hold what the curator was reacting to, so that it survives a compaction "with full fidelity" (666f1890)? The file had only the short lines. The coordinator at once added a long paragraph of context and the curator's words in quotation (ba50277303, a40ca13a).
- 08:21: is that a new practice, what was the practice before, is it "efficient" or "stupid" (fc275a29)? The coordinator looked at the old file and said: before, short paragraphs in its own words with pointers to documents, and no pointers to the transcript. It proposed one line for each point in its own words, with the time of the curator's message, because the transcript is backed up and holds the exact words: "an index, not a copy" (90d128ec).
- 08:22: "Of course, so it was our running practice before, it just wasn't properly documented" (98e63d39). The coordinator did not correct this. It wrote "back to that form", and the commit says "as it was kept before" (9c5a2d69, aaa3d77cdd). By its own answer a minute earlier, and by the old file, that is wrong: the time of the message was new. "Your own rule from 09-20" is doubtful too. I found the phrase only in the coordinator's own text of that day (57a08b59), about another matter.

**What came of it.** The final form has one line that says which reply the curator was reacting to and what it claimed, the time of the message, and seven points of a line each. The README got the rule in one clause. The compaction came after 08:34. The new context read the list at boot and reported "Still holding your ledger points" (1616f3cd), so the form survived its first test. On 29 September the same form was used again, for four groups of points, and the coordinator could answer "can I come back without you forgetting?" from it (0bf41670, ec3a7783). The word "holding" had by then become a ritual, tacked onto full answers, and the curator objected (7530be0e).

The weak side is the working through. At 09:01 the curator went on to another matter, and the coordinator put the ledger points off as blocking nothing (996ebcb9). On 2 October they were still open, and that came out because the curator asked for the list (642e2215, 35490e4f). They still stood in the file on 12 October. Holding was solved that day. Coming back to what is held was not.

**For whoever takes this over.** Acknowledge only what is new. Write the point into the file when it is raised, not when a compaction looms. Keep in the file a line for each point, what it was a reaction to, and the time of the message. Say when the reading is over, and bring the list up yourself.

---

# The account held against the days

*Written after the account was opened. The page above stands as it was saved.*

**Where the account corrects my page.**

- I called it doubtful that "an index, not a copy" was the curator's own rule. The curator did ask for it on 20 September: "building an index and not a copy of the record" (3fdb3a17). The account has this right, with its source.
- I wrote that the eight points stood only in the conversation until 08:06. The account says that they also stood in the session's task list, but in no file of the repository. A task of 08:03 does hold them. The account is right.

**What it lacks, the weightiest first.**

1. **That the ledger points were left lying.** The account says that the file does not say what brings the points up again. It gives this as a gap in the rule, but it had an effect. On the same day at 09:01 the curator went on to another matter, and at 09:49 the coordinator set the ledger points aside as blocking nothing (996ebcb9). On 2 October they were still open, and that came out only because the curator asked for the list (642e2215, 35490e4f). Somebody who was not there reads `open` as a remark on wording and may pass over it. With one sentence on what happened, they would raise the list themselves. The message of 09:49 lies within the account's day. The one of 2 October lies after it, and would need a word that it is later.
2. **What belongs on the held list and what does not.** At 06:40 the curator asked whether an undecided question goes on "the held one". The coordinator answered that such questions go to `PLAN.md`, and that the held list is only for points raised while the curator reads turn by turn (c3e71a80, 0a8f1f3f). This is the only place of the day where the two are told apart. The account does not have it, and its item 5 of `form_of_the_list`, questions from other messages below the points, blurs the line further.
3. **What the new section replaced.** The commit that wrote the eight lines also took ten older items out of the file, "The decisions in front of him, in the order agreed" (326b8063d6). Neither its message nor the reply to the curator says so. I did not check whether all ten were settled. For somebody who rewrites such a file this is a useful warning, and half a sentence would do.

**What it has that is not of these days' matter.** Nothing that disturbs. The proposal to regroup the ledger is told only as far as the points need it.

**What it has wrong.** I found nothing wrong that would mislead a reader. I checked the sizes of the section (918, 3,455 and 1,380 characters), the 710K tokens, the two wordings in the note of 23 September, the wording in the protocol before and after the rewrite of the night, the commits, and the order of the messages. All of them hold.

**What it has better than my page.**

- It tells the cause in its right place, in the course: the coordinator had followed the protocol to the letter, and the word "new" had been lost between two parts of one note. This is the best thing in the account. A reader learns that a wrong habit can come out of a rule, and where to look.
- It shows why the bare lines failed, with an example: "unsure about PLAN.md as the place for this" does not say for what.
- `form_of_the_list` gives the form so exactly that somebody could write such a section from it. It also notes that the head, without which the lines cannot be understood, never went into the README.
- It says that the first message about sorting the ledger is not named in the list, and that the rule of three lines does not fit a message with eight points. I had missed both.

**Would somebody who was there find the days again?** Yes. The rebuke, the unread note, the question about "full fidelity", the copy that was too long, and the mistaken "running practice before" are all there, in their order and with their reasons. They would miss how strained the morning was, after a night without sleep and with the fear that points were being dropped. That fear is why the curator kept asking how the points were held. One clause in `matter` would bring it back.

**What would somebody with the like work do differently because of it?** They would acknowledge only new points. They would write into the file, for each message, what it answered and when it was sent, and not a copy of it. When a habit is criticised, they would check the rule behind it as well as themselves. They would probably write points down when they are raised, since `open` shows that this did not happen. They would not be led to bring the list up again on their own, because the account does not say that it was left lying.

**Grade: 4.** It is correct, clear and useful, and needs two or three added sentences, no rebuilding.

**What in the way it is built brought the gaps about.** The account follows the form of the reply and of the file, and ends when the form is settled and has come through one compaction. What became of the points themselves falls outside that line, and `open` can then only name the gap in the rule. The talk of 06:40 is missing for a like reason: it comes before the event with which the account begins.
