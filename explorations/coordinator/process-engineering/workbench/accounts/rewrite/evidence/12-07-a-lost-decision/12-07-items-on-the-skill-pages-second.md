# The two pages of skill changes, and the form of an item on them: 7 and 8 December 2026

## What these days were

The curator reviews changes of the skills on two published pages: the page of skill drafts (the `coordinator` skill) and the page of `fortress-repo` changes, whose full predecessor is called the frozen page. Each change is one item, and a later change to the same passage is folded into the item as long as the curator has not read it. In these days the curator read, and three times could not judge an item because of what stood around the change.

**1. Whole sections in place of the diff.** On 7 December at 22:16 UTC the curator approved the drafts from a comment on draft 133, and complained that the items cite large sections of the skill. They wanted only the diff, as on the first review page, and the source of the fault mended (e807707a-8845). The page was cut to the changed sentences at once. The cause was three passages that asked for the "new text whole": `SKILL.md` "Pages", `skill-rewrite.md`, and the page brief of the record-landing workflow (92470411-a4b5; landed as 3e76915c48). The coordinator had taken the approval for the two older drafts only, and the curator had to say that it was for all seven (72265392-7f9d).

**2. Items that need no review.** At 22:26 the curator met an item that only changed how a ledger row is cited, and wanted such items off the page at once (da1cbe29-ccbe). The rule: a change of citation form alone gets no item (73dcb93092). Changes 96 and 109 went, and 203 and 204 went from the frozen page some hours later (1842a9a2-b8e2).

**3. A pause taken for a reading.** The curator paused "at item 99" (0b61c3ea-2038), with open comments on 97 (did the rewrite shift the meaning? 5329ad9b-670b) and on 98 (too categorical). The comment on 98 was never sent to Claude, so it was found only when a worker read the threads. The page's next version dropped 97 and 98 as read, and the coordinator had them restored (e173eee6-517d; e7a37a9731, 985739c2eb). In between, the container was rebuilt: the unpushed skill commits were redone, and the page's source was recovered from the published page (56e54874-3e74).

**4. Items that grew with each fold.** On 8 December at 16:39 the curator stopped at change 59: too much in a monospaced font, perhaps because of the folds, and yet too little context to see the point (a01c106f-aebd). The coordinator answered three times about the font (603d8a4f-78f5, 1072966e-2a34, 4401af7e-3e92), and the curator said "I'm not sure we are talking about the same issue" (ef694631-67cb). Then the curator told it to read the earliest items of the frozen page and compare the contents (75120dd3-9579). A worker counted section by section. The changed text had not grown. The reasons had, from 5 to 11 sentences to 10 to 17, since each told first wordings, the cold read's story and clock times; and folded items had a frame (title, legend, place) of 640 to 1,200 characters against about 250. The rules on folds and reasons set no limit, and page workers copied the form of the items before. The coordinator proposed a fixed frame, reasons of at most three sentences, an earlier reason cut to one line when a fold replaces its words, and code font for code only, with change 59 rewritten as a sample: 1,250 characters against 4,150 (e397796d-aea2).

**5. The history at the top of the page.** At 17:17 the curator mocked the page's landing history: "Sir, this is Wendy's" (2197c25a-1889). It was cut at once from ten paragraphs to six lines (fe7bc030-3908).

After that the curator read on, and the talk went over to the wording of changes 97 to 103, which is a topic of its own (the register). At 18:12 they paused at change 104 (6411d734-1f64).

**What came of it.** The diff-only form and the citation rule were in the skill by the night of the 7th. The short frame was not: it lay on the thread and in the held list, waiting for a word. The chat mentioned it once (43c9fecb-4445) and again on 11 December (efcd8286-db55). On 13 December the curator answered: "Yes. Please make this page fit for purpose again. It's unbearably wordy" (f8a6a304-511d). Then it became the rule (0fbc0e06f1, 372e0c85bd), and both pages were rewritten: 157K to 103K and 761K to 365K bytes (7e09ebe8-49c8, 5b22bade-9ac6).

**What I would tell a successor.** The curator needs from an item the changed words, enough around them to understand, and a short reason. A form without a limit grows with each fold, because each worker copies the last item. So when an item is hard to read, compare it with the earliest ones before you explain it, and mend the rule and the briefs that made it. A comment that asks for a change keeps its item on the page, whatever the curator says about how far they have read.

# The account against these days

The account is accurate in nearly all that I could check, and it is richer than my page. I checked the counts of the comparison, the sizes of draft 133 (20,941 characters before, 1,684 after), the cold read of the citation rule, and the text of change 59 on the older versions of the page. All of them hold.

## What to change, the weightiest first

1. **The end of the matter is missing, and "open" now misleads.** The account ends with the short form unanswered, the items unchanged and no limit in the skill. That was so on 8 December. But the curator answered on the same thread on 13 December, 01:44 UTC: "Yes. Please make this page fit for purpose again. It's unbearably wordy" (f8a6a304-511d). The form became the rule the same night (0fbc0e06f1, with the cold read's fixes in 372e0c85bd), and both pages were rewritten in it: the source of the page of skill drafts went from 157K to 103K bytes, that of the page of `fortress-repo` changes from 761K to 365K (7e09ebe8-49c8, 5b22bade-9ac6). A reader who was not there would take the form for a mere proposal, and might put it to the curator again or go on writing long reasons. One sentence with the date and the commit is enough. It can also say that the proposal lay unanswered for five days, and that the coordinator reminded the curator of it once in between, on 11 December (efcd8286-db55).

2. **The removal of items 97 and 98 is laid on the wrong one.** The account says that a page worker took the pause at item 99 as word that all before it was read. The coordinator's own brief said so: "Read that as his word that he read the page up to item 99: remove every item older than 99" (brief of ac192465f18ddf3fa). The same brief asked the worker only to quote the comments. Some hours earlier, before a compaction, the coordinator had promised the opposite: "Item 97 stays on the page until its fix lands" (3ad0bd59-9040). So somebody with the like work would look for the fault in the worker, when the lesson is for the one who writes the brief: name the items with an open comment as items that stay. The account should also say that the comment on 98 had not been sent to Claude (e173eee6-517d; held list, 34e28a33ca). It was found only because the worker read all threads.

3. **The sources of the two best sections point to the wrong message.** "what_had_grown" and "proposed_form" cite the short chat message 43c9fecb-4445. The whole answer, with each part measured, the three points of the form and the sample, is the comment e397796d-aea2 in the thread on change 59. It is cited nowhere. Somebody who wants to check the account does not find its ground.

4. **What the course teaches is not said.** The course shows it well: three answers went to the code font, and the curator had to say what to compare. But no sentence draws it together. A reader with the like work would be helped by one: if the curator finds an item hard to read, compare it first with the earliest items and look for the rule or the habit that made it grow, before you explain or mend one part of it. The account holds the facts for this, so the sentence would add no new claim.

## What the account has better than my page

- The cold read's finding on the citation rule: its reason reached further than the rule, and would have made a worker drop many items. That is a real lesson on how to write a rule, and my page lacks it.
- That most of the frame came from no rule, but from the page workers' own habit when the second page was made. My page only says that workers copied the items before.
- That the sample in the thread left out the fourth point of the form, and began again with "there" and no sentence before it, so that the curator's remark on the missing context went unanswered. The worker's own version had that sentence. I had overlooked this.
- What an item looks like, told so that somebody who never saw the pages can follow the rest.
- The warning that the curator's silence on the form does not show that the items were short enough.

My page has beside this only the rebuild of the container, which delayed the landing of both rules. It changes nothing for either reader, and the account does well to leave it out. Nothing in the account is foreign to its matter.

## Verdict

**Would somebody who was there find the days again?** Yes. The order of the comments, the misunderstanding on the code font and the turn to the earliest items are all there, and are told as they happened. Only the removal of 97 and 98 would strike them as wrongly told.

**What would somebody with the like work do differently?** They would keep an item to the changed words, the sentence needed to understand them, and a short reason. They would look at what each fold adds, and would not give a rule a reason that reaches further than the rule. But they would think that the limit of three sentences was never agreed, and they would not learn that the brief caused the loss of the two items.

**Grade: 4.** It needs the end of the matter, the right cause for items 97 and 98, and the missing source. Nothing has to be built anew.

**What in its build brought the faults about.** The account closes with the last of its days, and its part "open" is written as of that evening, without a look at whether the matter was settled later. The cause of the lost items was told from the coordinator's message in the talk, which speaks only of the page worker "restoring" the items; the brief that ordered their removal was not held against it.
