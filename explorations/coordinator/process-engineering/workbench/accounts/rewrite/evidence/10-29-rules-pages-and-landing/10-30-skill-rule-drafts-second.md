# The drafts of skill rules, 30 October to 3 November: the days first

Written before the account was opened.

**What brought it up.** Since 27 October the curator had said, while working, how the coordinator should work. The coordinator kept each remark as one line on the held list. On 30 October at 09:06 he asked for wider work than the next batch, before the week's quota ran out (a6a00f3d-7a5d). One of the eight tasks that the coordinator started was: a skill writer drafts the held rules on a branch, so that he reads each change before it lands (9cd8f8de-e454). At 09:47 a page showed them: about twenty rules, each with "his words", old text and new text, then three proposals of the coordinator's and a line on the commit trailer (922a59ff-c22d). Two more rules came on the 31st. The page then waited, since the coordinator ranked it as something that changes only its own work (e2bfd22d-5e9e).

**The first reading, 1 November, 22:19 to 23:35.** He sent back nine rules, and the three on the consolidation of the record after a landing. The repeated reason: what the page called his words was a worker's summary, and the rule drafted from it missed what he had meant (ad75b82b-2739, 9686bda3-dd3a, f12a90d9-8b72). The writer had only had the held lines. Other reasons were his too: do not write a rule that the coordinator cannot act on (16d901b9-ad41); no example that goes stale (5e3ceef5-0391); one draft said the opposite of his point, which was against "spaghetti code written in natural language" (4cc2dbb6-189f). He got tired at rule 19 of so many small pieces (840788fb-31b1). What he had not commented on counted as accepted (17611764-4dc9). So 13 items landed that night (9311b09678), and the trailer line was dropped.

**The repair.** A worker went back to the transcript for the nine. It found his exact words and the event behind each (052c96dcd8). For rule 4 it showed which costs of a page comment were the coordinator's own choice and which were the tool's. For rule 2 it found that the held line was the coordinator's own proposal, which he had never answered. The three consolidation rules became a workflow of their own (a0bc8862-82f5; "Yes to all eight", b5ffda7f-860b). A cold read of the 13 landed rules gave 27 flags, and the writer's fixes for them went on the page as version 4.

**The second reading, 2 November, 05:59 to 07:38.** Four of the nine got his LGTM: 11, 13, 15 and 22. Two things went wrong with the fixes. The cold reader had read the skill as a worker would, although only the coordinating session reads it, and so several fixes turned a rule's intent around (f6d05b04-d260, 9ef32d5e-ad53). And the reasons for the fixes stood in a list at the bottom, away from the texts; he found it after he had commented on all of them: "I am not a robot. Humans have a limited attention span" (938228d8-fad0). He also said what form he wants a skill in: declarative, goals and principles with their benefit, not instructions for each case (ad351137-c889). Then he objected to the order of work. The coordinator had recommended launching batch 25 and called the drafts page something for "any time" (86c020db-2f31). He answered that the record and the skill come first: "I must trust the process" (3a295779-3e30). The coordinator turned the order around (c18b8360-4826). Seven items landed (41213e2d3e), and version 5 held each change in one block with its reason.

**The case that finished rule 12.** That afternoon the coordinator put a review's finding to him as a decision, though it only needed a correction of the record. After a long and frustrating talk about tuples he asked what to correct (12dac846-dac9). The coordinator saw that this was the rule he had sent back the evening before: a review's findings are sorted before any reaches him (0d09b4ab-9c7a). Three drafts went on version 6.

**The third reading, 2 November, 20:50 to 21:34, and the end.** Mostly LGTM. He called the landed rule 11, which forbade reading lists, an overcorrection (507429ba-9f41), and asked for a test whether workers look up entries that a brief only numbers (5dea76f6-7426, e2176164-fcc5). They do; three workers, one run each (d1fb0b56-1b00). He refused to read fixes that no reader in the coordinator's role had checked (a366e7ef-fb8a). So such a read ran: 7 kept, 6 changed. At 21:50 he asked for the review to be finished without him, with a view of what landed (fc70e66b-d9ba). The rest landed at 22:03 in one commit (5114bfeceb). Version 7 showed 13 items landed as drafted, 15 changed, 4 left out (47085267-dc0c).

**The tail.** Three decisions of the writer's stood on version 7 as snippets without context, and he could not judge them (ee1e0992-3a87). Version 8 made them full items. The first, whether a brief may quote a rule that stands only on the held list, was put to him three times. On 3 November he said yes and was angry that it was asked: "you are now lawyering again" (e87fc993-df15). He gave the purpose too: a change that they agreed on must survive a compaction, so it goes into the boot note until the skill holds it. That sentence went into the skill the same morning (ed033e82-399d).

**What I would tell a successor.** Draft a rule from his message and the event behind it, never from the held line. Ask first whether the coordinator can act on it. Tell the cold reader whose skill it reads. Put the reason beside the change. Bring him only what a right reader has passed, and no question whose answer follows from the rule's purpose.

---

# The account held against the days

Read after the page above was saved. The two agree on the course, on the cause (a held line is a summary) and on the three landings. I checked these against the sources, and they are right: the quoted brief ("The rules are his words, held in `HELD.md`"), the opening of the cold reader's standing brief, the comment counts 13, 22 and 14, the 56 briefs, the 25 comment turns, and the 29 flags of 3 November. One slip in my own page: the last question was put to the curator twice in full and twice in shorthand, not three times.

## What to mend, the weightiest first

1. **The example of the bent rule is told wrongly, and a lesson is lost with it.** The account says: "One rule says that the coordinator loads the part on delegating at every boot, so that it does not slip into doing the work itself. The fix made it load whatever parts the work needs." The rule that had landed gave no such reason. It read: "Load the parts of the skills that the work in hand needs, as the boot note names them. Load `references/delegating.md` before any reading that a worker could do" (9311b09678, `SKILL.md`, step 7). So loading the needed parts was already there. The fix took the sentence on delegating out of the step and spread it over two other places (10532a220a). The purpose came into words only with the curator's comment of 2 November, 07:02 (9ef32d5e-ad53), and into the skill that evening (5114bfeceb). So the reader's role was one cause. The other was that the rule did not say what it was for, and nobody who mended it could see that. This is the most useful thing here for somebody who writes rules, and the account hides it by giving the rule its later reason.

2. **The outcome and the open points are out of date, and the account speaks in the present tense.**
   - "The eight rules of 3 November ... not yet read": the curator approved them whole on 5 November (8d131a68-8f0a), and they landed as f898915bce.
   - "That a cold read's fixes ... land without a yes ... not answered": on 5 November he chose that changes to this skill land after a cold read and are reported, and only some kinds wait for his yes (19be77fd-4354, "c"; e0da8aa260).
   - "The skill itself now asks ..." and "The part on writing skills opens with ...": both skills were written anew on 25 December (91fccf8516), and the quoted sentence is no longer in them. Its thought is, in other words.
   A reader who was not there would take two settled questions for open, and could put them to the curator again. One sentence with the date and the commit is enough for each.

3. **The end of the last question lacks its point.** The account says that what the two agreed on "may be quoted from the held list". The curator said more on 3 November (e87fc993-df15). The purpose is that an agreed change survives a compaction: it goes into the boot note until the skill holds it. And he was angry that he was asked at all, since the other option made no sense: "you are now lawyering again". The first became a sentence of the skill the same morning (ed033e82-399d). The second tells a coordinator not to put a question whose answer follows from the rule's purpose.

4. **The test on three workers has no result.** The account says only that one point was tested. The curator had asked whether workers look up entries that a brief gives by number alone. They do. An instruction to use the record tool changes only the tool (d1fb0b56-1b00; one run each). Whoever writes a brief can use that, and without it the sentence is idle.

5. **The afternoon of 2 November is told without its second error.** The coordinator had also claimed that an entry lacked its reason, without reading the entry's history (0d09b4ab-9c7a). From that came the rule that the history is part of the search. The account has it only as "two more rules".

6. **One sentence can go.** "That makes 32, and the count does not explain the last one" helps neither reader.

## What it has better than my page

- The cause in the words of the brief itself. I had only the curator's complaint.
- Where the page's bad form came from: an earlier wish of his, followed to the letter.
- The method as five steps that can be repeated, above all "Can the reader act on it?" and what the second cold reader was told not to propose.
- That the ten items he had not reached counted as unread the second time, and not as accepted.
- The eight rules of 3 November, and why a bare "defaults" was no answer for him.
- The price in comments, and that most of the last landing was settled by the coordinator.

Nothing in it is foreign to these days. The part on 3 November belongs, since it uses the same page and the same method.

## The three things asked

**Would somebody who was there find the days again?** Yes. The three readings, the tiredness over small pieces, the wrong role of the cold reader and the reversal of the order are all there, in the right order. The curator's temper is muted: the outburst at the reasons found at the bottom, "I must trust the process", and the anger at the last question are paraphrased or missing. One or two of his sentences would bring the days back faster than the paraphrase.

**What would somebody with the like work do differently because of it?** They would go back to the message behind a held line before drafting. They would ask whether the coordinator can act on the rule. They would tell the cold reader whose skill it reads, have that read done before the curator's, and put the reason beside each change. They would not learn that a rule needs its reason to survive being mended by others, and they could take two settled questions for open.

**Grade: 4.** It is sound and useful. Points 1 to 4 are small changes in the text, and point 1 is an error of fact.

**What in the way it is built brought this about.** The course tells a rule by its final meaning and not by the words that stood there on the day, so what was missing in those words cannot be seen. The outcome and the open points stop at the last day of the episode, though the reader comes months later, and no line says what became of them. And the course carries much detail on the first two readings, so the end, where a result and a purpose were still to be told, is short.
