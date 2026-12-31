# The question walkthrough on why FACTS keeps growing, 25 and 26 December 2026

## Part 1. The days, told before the account was opened

Times are UTC. IDs open with `workbench.py ID`.

**What brought it up.** On 25 December at 11:35 the coordinator reported on the cost of the record landing. In passing it wrote that keeping the record small "never worked": FACTS had gone from 277K characters in early November to 955K (`661caa70-2381`). The curator quoted that and asked "is another record consolidation due?!" (`767c4f86-a7a9`). Three answers followed until 13:42, and all of them were proposals: shorten facts, write the workers' chapter anew, make a two-page core. The curator refused the premises (`7e81fced-b705`), called the second try "very weak" (`5fccf9f0-910b`), and then wanted to see the questions and no proposals (`ff82b013-8851`, `c71ce45d-18ca`).

**How the questioning went.** After a `/clear` and the launch of climb batch 46 the talk resumed at 15:46. The coordinator again started from the size. The curator asked "What was my trigger?" (`ddcda620-b3d8`). It was "never worked" and "another": we clean up, and it grows back. From there they went one question at a time. Clones looked things up, so that the coordinator's context stayed free. The coordinator kept slipping. It put its own question in place of the curator's, or took their examples for a checklist (`7f487e70-071a`, `9e07f70b-cf6a`, `807a8c24-3a58`). The curator's central move was: "What would you need to know to be able to judge the answer to this question?" (`1e7cf5ba-faea`). They also said that the purpose of FACTS is a premise which stands in the skills, not a question (`aabaf3c7-a9f1`).

**What the questions found.**
- FACTS grows where facts come in, over 90 % of it before the landing sees them (`f2748de8-a532`). By source: batches 57 %, probes and reviews 35 %, the landing 7 % (`9c6bf1ad-bb50`).
- About a third of a sample of new facts had changed later work (`92d5edd3-6cfa`).
- The openings are for whoever plans. A worker gets the body by number in the briefing (`844a4361-8262`, `579ce972-fb2c`). The redesign of the batch workflow on 8 October had dropped facts from the list of what a briefing holds, and nobody noticed for eleven weeks (`8debdaa8-109a`). The planner never got the openings or the decisions (`16ea08a2-6551`).
- The instruction "the FACTS entry that the change earns" made every rung hand in a fact. It was the coordinator's wording. None of 288 rungs handed in nothing (`97044892-6ca5`).
- A gap has an end, a fact had none (`c60274bf-42c7`).
- The clarity workflow, which cleans facts by number outside a landing, had existed since 22 October. It was forgotten, because the duty, the tool and the moment stood in three places (`90237d07-cdb7`, `340b8265-0550`, `48e6c034-2f21`).

**The turn.** At 22:57 a count said that the missing facts would have prevented one or two of forty faults (`ea2d3357-48f3`). At 23:12 the curator stopped asking: they are steering with "a Fisher-Price steering wheel" (`cabfc859-0949`). At 23:35, exhausted, they ordered the repair overnight: with Fable, from the annotated talk, "so that it is as I wanted it", and a case study of how such losses could be detected (`0da5bc28-1b43`).

**What came of it.**
- 45 of the 46 facts from beside the batches went through the clarity workflow. 35 were left, cleaner and hardly shorter (`1320538f-71e4`).
- The clarity workflow now also takes a batch's own facts, between the push and the record landing (`2c91720c6b`). In its first run 14 of 26 would have misled a reader.
- The planner has a file of its own and reads the record first (`badc47b350`).
- At 21:40 the workers were told to judge which facts are needed (`a5a2c8e23f`). That was against the curator's word of 16:45 that workers should write what comes to them (`a33c4f22-7f5d`), and it was turned back at 23:53: the worker hands in, the record's writer judges (`a74b8bbc1f`).
- A closing gap now prompts the question whether its fact is still needed. Six facts left with batch 46.
- A sharper check for the landing was tried on two old landings, caught nothing, and was left out (`38411436-db6c`).
- The case study: orders get lost mostly on the way into the files that the work runs by. A text has to be held against the curator's orders and not only against its former version (report 22).
- On 26 December: the boot reads in the curator's order (`abc171fa94`), after the coordinator had wrongly confirmed that it did (`53bbd632-3ac8`). There is an inventory of open issues with a hook. The project is stated as fully public. A study found that the ban on pushing was the coordinator's own (`527adb05-e782`); the change of those rules waited for a yes.

**What did not come of it.** FACTS did not shrink. It had 958,702 bytes when the walkthrough was filed and 991,499 after batch 46's record landing. The remedies make facts true, not few. Of fifteen new drafts of batch 46 one was refused, as before (`94781862-6aa5`). Still open at the end: whether facts about the JVM alone belong in the file, the sentence on samples, and whether the way in ever gets narrower. The reports are in `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/`.

## Part 2. The account, held against the days

The account is `tmp/against-their-days/account/12-25-question-walkthrough.yaml`. I checked its numbers and claims against the evidence reports, the review of climb batch 46 and the commits. Its counts held wherever I looked. The faults are mostly in what it leaves out.

### What it lacks, the weightiest first

1. **Why the removal rule of 4 December failed.** The account says that the rule was agreed, that it took out four facts in three weeks, and that nobody was told. It does not say why. Evidence report 01 gives the reason, as an inference: the rule asks each fact by itself whether a later worker would go wrong without it, and the author has already had to write that answer down, so there is always one. The phrase "the choice a later worker would get wrong" stood 72 times in FACTS. This matters because the remedy of 25 December asks the same question again, only of the record writer. The review of batch 46 found it answered with the same formula, and one draft of fifteen refused. The account reports that last result under `outcome`, but never connects the two. A reader who was not there would build the same kind of filter a third time.

2. **Why briefings hold facts, and that the curator had already refused the argument against them.** On 27 September the coordinator argued that a briefing costs more than it saves. The curator refused: the workers "are doing local, myopic decisions. What they are missing is big picture" (`431f5a05`, quoted in `8debdaa8-109a`). The redesign of 8 October brought the same argument back. The account says only that the redesign "was to make briefings leaner". Right after that it tells the reader that the missing facts would have prevented one or two of forty faults. It does add that plans were never measured. But without the refusal and its reason, the next person who wants to save tokens finds here an argument for thinning the briefings again.

3. **The morning of 26 December.** The account is dated to 26 December and names phase 107, but its last message is the coordinator's report of 04:36 (`93341bbe-4f38`). What is missing belongs to the topic:
   - The curator asked whether the start reads the facts under the decisions first. The coordinator said that it "runs exactly as you describe" (`53bbd632-3ac8`). It did not. The curator was angry about this in the morning (`9c46904f-df00`), and the start was mended in `abc171fa94`. The account describes the new reading order for the planner, and does not say that the start itself had been wrong.
   - The curator complained that problems are told to them without a place where they will be taken care of. From this came the inventory of open issues with its hook.

4. **The case study that the curator ordered that night, and its result.** The order of 23:35 asked for the failure modes and for lenses that would catch them (`0da5bc28-1b43`). The result is evidence report 22: orders get lost mostly on the way into the files by which the work runs, all lenses looked only at the talk, and a new one that holds a text against the orders found 5 of 8 known breaks, with about half of its new alarms false. The account mentions neither the study nor the lens. Its `docs` name neither report 22 nor Fable's report 21, though it retells Fable's finding, and its `workers` name neither of the two agents. A reader who has to find out where an order was lost would not learn that a tool for it exists.

5. **The point at which the curator gave up.** The account says that they concluded the process "was not being followed and that it had made no difference, and put no more questions". What they said was that the steering wheel is "connected like to nothing. It's a Fisher-Price steering wheel" (`cabfc859-0949`), and later that they were exhausted and deeply disappointed. The coordinator first answered about the wrong thing, what gets built, and corrected that in the morning. Somebody who was there remembers this as the centre of the day. In the account it is one calm sentence, and a reader who was not there does not see why the whole night's work followed from it.

6. **The clean-up of the 46 facts was ordered at 17:24 and started at 21:12.** In between the coordinator asked for a go that it already had, under a name that the curator did not know, and then offered a page and a sample that nobody wanted ("If it's the same process, just run it", `bc72b5e7-8232`). The account says that the facts "went through it that evening". Under `open` it lists the question whether an approved process needs a pilot, without the curator's "just run it", which is nearly an answer. A reader who was not there would ask again.

### What it has wrong

- **The headline.** It says that the walkthrough "found that planners had never seen them", where "them" reads as the facts. The account's own text says that the planners saw 3 to 23 of some 500 by searching. What they had never seen was the list of openings. The headline is what a reader sees first, and perhaps alone.
- **"Nobody had the task of asking whether one had done its work"** stands two paragraphs after the statement that the landing had just such a rule since 4 December. Both are nearly true. The rule existed but was asked only of facts that a batch touched, and never at the moment when a repair made a fact needless. As written, the two contradict each other.

### What is not of these days' matter

Almost nothing. The two midday workers and the count of "some nineteen questions" take more room than they earn, but they belong to the story of the questions.

### What it has better than my page

- **How six facts left with batch 46.** Four were merges, and only two left by the new question. My page credits all six to the new question. The review of batch 46 says that the account is right.
- **The failed trial of the landing's checker.** The account says that the readers missed the four known faults and yet reported 48 others, and that 19 entries were corrected because of them. My page says that the check "caught nothing", which is too harsh.
- **The test on forty faults.** It gives the pool, the draw and why the first two plans were dropped. Somebody could repeat it from this text. It also says rightly that in one of the four cases the worker had read the fact itself.
- **The byte limit of 2 October.** It says that this limit worked, what the evidence is worth, and why it was not brought back. My page leaves this out.
- **The `method` part.** The eight steps are true to the curator's moves, and each can be used on another matter. Steps 2, 3 and 7 are the ones that the coordinator got wrong that day.
- **The mechanism of the clarity workflow, the rule by which facts are picked for it, and the reviewer's sharper question** ("a test's message, a comment at the place, or nothing").

## Part 3. The verdict

**Would somebody who was there find the days again?** Yes, the afternoon and evening of 25 December, almost question by question and with the right turning points. They would miss the anger, the exhaustion and the steering wheel, and they would miss the morning of 26 December altogether.

**What would somebody with the like work do differently because of it?** They would look at where facts come in and not at the landing. They would not order another consolidation of the whole file. They would call the clarity workflow by number, and expect truer facts but not a smaller file. They would check whether a planner has read the record. They would ask what they need to know before they ask for a verdict. But they might build one more filter that asks "would a worker go wrong without this?", since the account does not say why that question has failed before. And they might take the forty faults as leave to thin the briefings.

**Grade: 4.** It is accurate, rich and usable. Points 1 and 2 and the headline should be mended, each with a sentence or two. Points 3 to 5 need a short paragraph on the night and the morning after.

**What in its build brought this about.**
- The course is built along the questions, so it is strong while questions are asked and thins out when the curator stops asking at 23:12. The night gets one paragraph and the morning none.
- Facts are gathered by thread, with hardly a time of day. That keeps each thread clear, but it hides delays such as the one from 17:24 to 21:12, and it separates things that explain each other: the failed rule of 4 December stands in `course`, the same failure of its successor in `outcome`.
- The fields ask what was tried, tested, rejected and left. None asks why an earlier remedy failed, or which reason of the curator's a later reader must not lose. Points 1 and 2 fall into that gap.
- The course has about 1,900 words in one unbroken run of paragraphs. A reader with work before them will probably read the headline, `method` and `outcome`, so what those three lack weighs more than what the course holds.
