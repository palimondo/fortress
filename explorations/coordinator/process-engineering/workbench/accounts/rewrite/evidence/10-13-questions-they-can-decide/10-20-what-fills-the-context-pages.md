# What fills the coordinator's context: 20 October 2026

## 1. The days, written before the account was opened

**What brought it up.** At 06:02 the curator sent a usage page (687K of 1M tokens, five hours after the last compaction) and asked whether to compact, whether enough work was delegated, and "How come your context is getting so full so quickly?" (`ee5e71cd`, `21608b78`). The coordinator measured its transcript instead of guessing (`5e9ef4d4`). The heavy work had been delegated. What filled the context was a reminder of the harness that pasted in 217 old to-dos, 22 times since 01:00 (a third of what had entered, by stored size, tokens unknown); the boot's reading, about 100K tokens, INDEX the largest part; and about 100K of its own work. It offered to clear the to-dos, and put again its proposal of 16 October: read only the last 60 lines of INDEX at boot and search the rest (`75038fd4`, `319f6bdf`).

**The task list.** The curator said to clear it (`c2785166`), and the 217 files were moved to a backup. Then he asked where they came from, whether any was still owed, and for the root cause: "I don't like sweeping problems under the carpet" (`08e339b2`). The batch agents of climb batches 14 to 19 had written them, since a session and its agents share one list and nothing empties it. Eight stood "in progress", and all eight were checked as done. The coordinator wanted to forbid the agents the list (`dd68f4ea`). The curator refused: if it is their instinct, let them, and sweep when a batch lands; and is the ban based on evidence that the list does not help them? He asked for a Sonnet archaeology (`979db37f`). It found (`6ce5ba62`; `process-engineering/task-list-archaeology.md`, `247bced1be`):

- No instruction tells the agents to write there. The longer the list that they see at the start, the more of them write.
- No agent ever called the list up. Users and non-users finished all final steps alike. Only successors after a container restart ticked off a predecessor's items, after redoing the steps.
- 97% of the lines shown were other agents' tasks. The reminders' share of the agents' input rose from 1% (batch 14) to 15% (batch 19), about 3.5M tokens written.
- The coordinator had itself cleared 59 to-dos on 13 October, told nobody and fixed no cause, so the list grew again.

So the agents keep the tools, and `tools/sweep-tasks.py` empties the list. The curator thought that no rule was needed, "you clean it" (`4f8c05e6`). The coordinator disagreed: without a line in the landing's steps a compaction makes it forget, as after 13 October (`c2835993`). He answered "Sure. Go ahead." under a quotation of another question, and the coordinator took that as the yes and said so (`205cf687`, `a915ef3c`). The sweep became step 1 of the landing (`222c9d5fe9`). Batch 20 began with an empty list: one of eight agents wrote to it, and the reminders took 1.0% of the input against 14.8% in batch 19 (`2b0509c7`). The step is in the skill to this day.

**INDEX at boot.** At 12:07 the curator said why he never answered: he had no data, and reading INDEX whole is his guard against a write-only repository. If it were not read, would you know that a thing exists? And what would one use prove? (`205cf687`). A second Sonnet archaeology, over 27 boots in 13 days (`c3e34b72`; `process-engineering/index-use-archaeology.md`, `31723d98b3`), found:

- The reading costs 84K tokens a boot, not the 57K that the coordinator had told him, and was close to half of what a boot reads.
- About 10% of the notes used (55 pairs of boot and note, in 19 boots) had come only through it. They fed 21 briefs and 10 answers, and no decision or record edit that was found. Half were at most 5 days old.
- The last 60 lines held half of the 55. With a search by topic, 25 of 31 cases were covered whole, 5 in part, 1 not.
- The coordinator had never used the record tool's INDEX search. Uses that leave no path, such as a line that stops a duplicate worker, could not be counted.

Its recommendation: the last 60 lines at boot, and a search before each brief and each ask. It would put this as an ask once the review list was answered.

**How it ended.** That answer came at 12:58 (`a9e2b8d7`), but the ask did not follow. The talk went over to review item 1, which the coordinator explained badly three times, with the context at 537K to 543K (`85818fdb`, `baaa7d83`). In the evening the curator ordered a single light boot without INDEX, FACTS and POSITIONS (`1920fbf4`), and forbade writing it into the skill (`0dcc195a`). So the day closed with the task list solved and INDEX measured but undecided. The boot went on reading it whole. The coordinator named the question as open on 22 and 23 October (`8b1203e0`, `883c1fc6`), the first time with the finding misquoted ("nearly all" in the last 60 lines, where it was half), and proposed on 2 November to take INDEX out altogether (`9f0266fe`). It was settled on 16 November, when the curator ordered a boot with POSITIONS only, FACTS and INDEX searched, and that became the default (`4398634f`, `8b16560989`).

**For a colleague.** Measure the context before explaining it. Ask whether a habit of the agents helps them before forbidding it. A cleaning that is no step of a procedure is forgotten at the next compaction. When the curator leaves a proposal unanswered, find out what he lacks; here it was data, and it took four days to come out. Once the data is there, put the question at once.

## 2. The accounts held against the days

Two accounts cover the topic: `10-20-task-list.yaml` and `10-20-index-read-whole.yaml`. Both are faithful in nearly every figure that I checked against the two reports and the talk. What follows goes by weight.

**What they lack**

1. **The INDEX account stops at an open proposal and does not say that the question is long settled.** Its title ends with "the coordinator wanted only the last 60 lines", and `open` says that the ask was not reached that day. A reader months later takes from this that the 60 lines are still the thing to propose. In fact the boot went on reading INDEX whole for four weeks, the coordinator itself dropped the 60 lines on 2 November for a search alone (`9f0266fe`), and on 16 November the curator ordered a boot without INDEX, which became the default (`4398634f`, `a48daa38`, `8b16560989`). The skill today says "`INDEX.md` is searched and not read". One sentence with that outcome is the most useful addition to either account. It lies outside the day, so it should be marked as later.
2. **Neither account tells the whole answer to the question that began the day.** The curator asked why the context fills so fast. The answer had three parts: the reminders, the boot's reading, and about 100K tokens of the coordinator's own work (command outputs, scripts and briefs, one 51K-character note read whole), with the offer to give the plan's updates after a landing to a worker (`5e9ef4d4`). The split into two files gave each account one part, and the third is told in none. So is the reply on delegation: ten workers had done the heavy work, and the context was full all the same. The task-list account raises that question in `matter` and never answers it. This is what stood between the two accounts.
3. **The task-list account leaves out the curator's demand for the root cause.** After the 217 to-dos were moved away, he asked what they were, whether anything in them was still owed, and said that he does not like "sweeping problems under the carpet" (`08e339b2`). Only then did the coordinator check the eight open items and find the earlier clearing of 59. In the account the ban appears as the coordinator's own next thought. Somebody who was there misses the turn of the morning, and somebody who was not does not learn that the first repair, clearing the list, was about to be the only one for the second time.
4. **The INDEX account does not say why the ask was lost.** It "did not come to it on that day". The curator had answered the review-list question at 12:58 (`a9e2b8d7`), so the condition was met within half an hour of the data. The review items then took over the talk. That is the lesson for the coordinator: an ask that is promised for later needs a place in the queue. This matters less than the first three.

**What they have wrong**

1. **The task-list account misleads on the size of the reminders in the coordinator's context.** It says first that the coordinator "took them for a third of all that had entered", then that they "were a third as large as it had thought". Put together, a reader gets about a ninth. The study says only that the stored form is three times as long as the text that the model sees; the other things in the context have a stored form too. By the study's 5.5K to 7.5K tokens for each reminder, 22 of them are 120K to 165K tokens. The context tool gives 665K spent between the compaction and the reply (`--at 5e9ef4d4`), so the share was about a fifth to a quarter. That estimate is mine. The coordinator had also said that it could not see the tokens, which the account omits.
2. **The INDEX account says that the coordinator had not used the search "once".** That follows the coordinator's message (`c3e34b72`). The study is narrower: none of 31 calls of the record tool used its `index:` form, but two searches by topic were run over INDEX with other means. "Hardly ever" would be right. The conclusion stands.
3. **The task-list account says that Claude Code shows the list to "all agents of its batches", which is right, but it does not say that the workers launched singly are not touched.** The study found no reminder and no list tool in 217 of them. A reader who plans a single worker would worry for nothing. This is small.

**What they have that is not of these days' matter.** Nothing of weight. The passage on the ambiguous "Sure. Go ahead." takes six lines for a point that changes nothing about the task list. It is true, and it is of use to somebody who studies what a yes covers, but one sentence would do.

**What they have better than my page**

- The task-list account gives the uptake as numbers (2 of 6 agents with an empty list, 24 of 25 with more than 120 entries) and adds that the study did not take this as proof, since the long lists were also the late ones. My page states the link too firmly.
- The INDEX account tells how the count was made: for each note used, what had shown its path first since the boot. Somebody who has to judge whether another file is worth its reading can repeat that. My page gives only the results.
- It also has the cost that is carried along, 13.5% of all that the coordinator's calls read in 13 days, and the curator's question about retiring old notes with its answer. I left out both.
- Both explain their terms (the shared list, INDEX, the boot) for a reader who does not know them.

## 3. The three questions

**Would somebody who was there find the days again?** Mostly. The two studies, the refused ban, the line in the landing's steps and the curator's worry about a write-only repository are all there and recognisable. They would miss the opening as one question with three answers, the demand for the root cause, and the way in which the INDEX ask was lost in the quarrel over review item 1.

**What would somebody with the like work do differently?** From the task-list account: sweep at each landing and know why, ask for evidence before forbidding agents a habit, and put a cleaning into a procedure and not into memory. That is real use. From the INDEX account: measure what a boot file gives before cutting it, with a method that can be copied, and tie a search to the brief and the ask. But they could also bring the 60 lines to the curator again, a proposal that the coordinator itself gave up and that the curator's order has overtaken.

**Grade.** Task list: 4. It needs the sentence on the reminders' size corrected and the demand for the root cause added. INDEX: 3. Its study is told well, but its ending leaves the reader with a wrong state of things. Together: 3.

**What in the way they are built brought this about.** The talk was cut by subject, one file for each study, so what belonged to both, the question of 06:02 and its full answer, fell between them. Each account follows its study's report, and the turns of the talk that led to the study or away from it are thin. The fields add to this: `open` is filled as things stood at the end of the day, and no field asks what became of it. The title of the INDEX account then carries the unsettled proposal to everybody who reads only titles.
