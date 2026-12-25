<!-- Why the record landing (tools/record-landing/) takes two and a half hours and what of it pays for itself: minutes and tokens of each phase side by side, what the clock waits for, what could run side by side, the purpose in the curator's words, what each phase finds and who uses it, and what to change, the largest gain first. Asked by the curator on 2026-12-25; nothing in the workflow was changed. The numbers come from measure.py beside this file. -->

# The record landing: what it costs, and what pays

## In short

- **Is most of it the skill update, or the pages for you?** Neither. More than half is the record itself. A good quarter is one chapter of the worker skill, the one on how revived Fortress differs. The rest of the skill is 6 %, the page of skill changes 9 %, the revival page less than 1 %.
- **What holds it up?** One agent at a time that thinks and writes. For 111 of 146 minutes exactly one agent works. Commands take about 10 minutes in all.
- **Can parts run side by side?** Yes, about an hour of it. But that saves no tokens. Cutting saves both.
- **What is wrong?** The premise, in two points. The landing was to keep the record small, and it never did. And it rewrites the batch's facts because nobody had done so before. Since 24 December the batch does that itself.
- **What still holds:** the next workers act on the facts and the skill. So a sentence that a batch made false has to go. That part pays. It is the smaller part of the work.
- **What I would change first:** no separate run for the one chapter, and no page of skill changes in the landing. Together that is 61 minutes and 36 % of the cost, measured.

## 1. Minutes and tokens, side by side

These are the means of the eleven whole landings from 8 to 24 December (climb batches 38c to 44b). A landing took 146 minutes, from 126 to 179. It wrote 5.9 million tokens. That is 3.8 % of a plain week, or 1.9 % while the limits are doubled.

"Written" is new input and what goes into the cache, as in our other reports. The share also counts cached reads and output, each by what it takes of your week.

| Phase | Minutes on the clock | Tokens written | Share of the cost |
|---|---|---|---|
| **The record** | **71** | **2.9M** | **56 %** |
| sort what the batch changed | 23 | 0.82M | 14 % |
| write, two writers side by side | 15 | 0.73M | 17 % |
| check | 17 | 0.50M | 10 % |
| cold read of the new facts, beside the check | – | 0.17M | 3 % |
| fix | 6 | 0.28M | 6 % |
| judge | 9 | 0.35M | 6 % |
| commit and push | 1 | 0.08M | under 1 % |
| **The chapter `revival-changes.md`** | **48** | **1.7M** | **27 %** |
| choose the facts that belong in it | 13 | 0.35M | 7 % |
| write, and fix | 3 | 0.24M | 2 % |
| quiz, two rounds | 23 | 0.62M | 9 % |
| check for losses, and two cold reads, beside the quiz | – | 0.30M | 5 % |
| judge | 9 | 0.20M | 4 % |
| **The rest of the worker skill** | **12** | **0.4M** | **6 %** |
| **The page of skill changes** | **13** | **0.6M** | **9 %** |
| **The revival page, and the last pushes** | **2** | **0.2M** | **1 %** |

- From 7 to 14 December ten landings took 15 % of all that was spent that week. The batches took 32 %. In the week that ended today, five landings took 7 %.
- The first landing, on 3 November, took 34 minutes and 1.3M tokens. The design had expected 0.9M to 1.7M. The chapter, the skill and the pages joined within days, at your word.
- In ten landings the next batch started within 45 minutes after the end. There the landing held up the work. Since 10 December other things lay between.

`stages.tsv` has every landing, stage by stage.

## 2. What the clock waits for

An agent writes about 7,500 tokens a minute, its thinking included. So the minutes follow what is written.

| Minute | At work |
|---|---|
| 0 to 23 | the sorter, alone |
| 23 to 38 | two writers; the one for the facts takes longer |
| 38 to 56 | the checker; the cold reader beside it ends after 9 minutes |
| 56 to 71 | the writers again, then the judge alone, then the push |
| 71 to 84 | one agent, which reads all changed facts again and chooses some for the chapter |
| 84 to 111 | a short write; then the quiz: author, reader, grader; a fix; reader and grader again |
| 111 to 119 | the chapter's judge, alone |
| 119 to 131 | the skill writer, a cold read, the skill writer again |
| 131 to 146 | the page of skill changes, the pushes, the revival page |

**What really needs the one before:** the writers need the sort, the check needs the text, the fix needs the check, the judge needs the fix, the push needs the judge. These 71 minutes are a true chain.

**What stands in a row only because the script puts it so:**

- The chapter needs the list of changed facts. The sorter hands that over in minute 23, and the chapter starts in minute 71. (Started early, it would rest on a few facts that the judge then holds back.)
- The skill's false sentences are on the sorter's list in minute 23. Their writer starts in minute 119, because it also puts in the finished chapter.
- The quiz's author needs only the chosen facts, not the finished text.
- Nothing waits for the two pages.

With all that side by side, a landing would take about 85 minutes by my reckoning. Up to 20 December only two agents ran at once on this machine. On 22 and 24 December three did.

## 3. The purpose

**What it was to save,** in your words:

- the coordinator: the work goes to "a separate worker with small fresh context — not the coordinator in the dumb zone!" (`1920fbf4-8b46`);
- the rungs: their record keeping was "kept deliberately minimal to keep worker's focus on coding task" (`c2511074-b44d`);
- the next workers, who "read these and pay the cost" (`c9c874ee-488b`).

And how: it was "to encode the practice that has successfully consolidated the record the first time" (`e93ef5c7-246f`). In October that practice took FACTS from 258K to 90K characters.

**What became of it.** The design of 2 November was for another job, to bring the record in line with a batch. It says that consolidating stays with another tool. The question to which you said "Yes to all eight" (`b5ffda7f-860b`) didn't tell you. The post-mortem of 24 November found this. Since then a landing can merge and split facts, but it still looks only at what the batch touched.

**What you said of its length:** you raised it five times since 9 November (`b03be71d-73f3`, `0fa0bba0-0701`, `9e74d51e-d5a4`, `4ac5c394-55f3`, `52fe9382-be61`). On 24 November: "It is running for a long time, and it still allows the growth to go unchecked." You got numbers twice. No step for the time was ever taken.

**Does the premise still hold?**

| Premise of November | Today |
|---|---|
| The landing keeps the record small | **No, and it never did.** FACTS had 277K characters on 3 November and has 955K today. The landings themselves added 35K. Half of their rewrites touch 29 words or fewer, of an entry with some 240 |
| The batch's facts are raw, and no stage of the batch rewrites them | **No longer, since climb batch 44.** The batch has a record writer of its own. It works beside the gate, asks the same questions, and writes 0.6M to 0.8M tokens. The landing's instructions don't know of it |
| Each session and worker reads FACTS whole and pays for its length | **Hardly.** Since 16 November it is searched: "You'll search facts and index as needed" (`4398634f-0793`). A rung or a skeptic sees 5 facts, by the median. The boot still prints 226K characters |
| The next workers act on it | **Yes.** Since 8 December, 232 of 249 rungs and skeptics fetched facts. Of the facts that a landing rewrote, 62 % were fetched by one of them within a week |

So the record is read, one fact at a time. A fact has to be true, easy to find, and in line with the others. Its polish and its length matter much less than in November.

## 4. What pays

**A false sentence costs, in the record and in the skill.** Two cases:

- F-358 said that what boxing doesn't explain of a loop's slowness "has no measured share". You had given the cause: "Cost is STM, why do I have to remind you of this fact over and over again?" (`f8880921-dc7b`). Four days later the coordinator told you F-358's account again (`c08f99f8-7a48`). The landing of the day before had changed one pointer in F-358 and left the false sentence.
- A sentence of `SKILL.md` on `x = 0.1` was false since climb batch 43's landing. On 24 December two quiz readers believed it. It made 3 of their 10 answers wrong.

| Phase | What it finds, and who uses it | Does it pay? |
|---|---|---|
| Sort: what became false | About 14 sentences a landing that would mislead somebody. By a word search, neither the batch's record nor its review had named about half of them. The review had missed P-47, for example | **Yes** |
| Sort and write: the wording of facts | 874 facts in 16 landings: 53 % needed nothing, 39 % something small, 8 % something that matters | **No longer.** The batch does it now |
| Write: PLAN and the review queue | Finished lines leave PLAN, which the boot and the planners read | **Yes** |
| Check | 5 to 24 failures each time. Of 145 that quote the bad passage, at least 92 stood in text that the same landing had just written | **Yes, but mostly against its own mistakes.** Less rewriting leaves less to check |
| Cold read of the facts | Few are fully clear, though just rewritten: 0 of 23, 1 of 37, 5 of 35, 12 of 42. The reader may look nothing up, and a real worker can | **No** |
| Judge | Holds back 0 to 9 changes. Today it ran a program and showed that a new sentence was false | **Yes**, as a second check of the same text |
| The chapter | 16 landings since 7 December: nothing to change in 5, only old lines set right in 8, a new correction in 3. In 5 of the 8, the sorter's list had the lines already | **Not as a run of its own.** At climb batch 41 it took 40 minutes to remove one line that was on the list |
| The chapter's quiz | In the last four, no wrong answer came from the chapter. The two false sentences that it met stood in other parts, and the sorter's list had both. Before that it found something in 6 of 25 | **Not at each landing.** Its fixes also add text. You wanted the chapter small (`fc3e1b46-38ae`), and it grew from 17.7K to 24.2K characters since 8 December |
| The rest of the skill | About 12 passages a landing | **Yes**, and it is cheap |
| The page of skill changes | You wanted to "review the diff from" it (`a83038d4-aa3c`). You called it "unbearably wordy" on 13 December (`f8a6a304-511d`). Your last comment on it is from 15 December, 00:30 (`3f28d25e-b8b2`). It holds 389 changes, and its agent often reads a million characters to add a few | **No** |
| The revival page | A script, 90 seconds. It stopped in 6 of 15 landings, today too, because the form of a line that it reads had changed | **Yes**, at that price |

**A trial that nobody planned.** Climb batches 43, 44 and 44b had one landing together. It cost about as much as one for a single batch. Climb batches 44 and 44b ran on the old record meanwhile. I found no agent there that was misled. But I searched by words only, and the false sentence of `SKILL.md` stood there all that time.

## 5. What makes the later phases long

- **The sorter lists more than is owed.** It wrote 70 lines at the first landing, 327 and 243 at the last two. Every later agent works through them. Today 107 of the 243 were facts with nothing to change.
- **It starts too early.** The span begins at the batch's base, not at the last landing. So 46 of today's 243 lines were facts that yesterday's landing had written and checked.
- **The same texts are read again and again.** At climb batch 42c five agents read the sorter's list, five the review, ten the chapter.
- **The files have grown.** The sorter's evidence went from 0.1 to 1.4 million characters. The quiz's key has 163K, the page of skill changes 695K.
- **The writers' second round starts from nothing,** since 22 December. A writer's session is resumed only below 400K tokens, and they pass that now.
- **Ten small agents only start a script and wait.** Together they write 0.7M tokens, though that is just 3 % of the cost.
- **A check stops the landing for a fault that isn't its own.** Today's first run landed nothing, because another worker's note had no line in INDEX. That is why it ran in two halves, 64 and 27 minutes.

## 6. What I would change, the largest gain first

The gains of 1 and 2 are measured. Those of 3 to 5 are my estimates.

1. **No separate run for the chapter.** Its false lines go to the skill writer with all the others. A new correction still has to pass the same test: has somebody really made this mistake? The quiz runs when the chapter is consolidated.
   *Gain:* 48 minutes, 1.7M tokens, 27 %. *Given up:* two cold reads, a judge and the quiz, on a chapter that every rung reads. The cold read of the skill stays.
2. **No page of skill changes in the landing.** It is made when you ask, for all changes since you last read.
   *Gain:* 13 minutes, 0.6M, 9 %. *Given up:* it isn't there at once when you want it.
3. **No second pass over the facts.** The landing touches a fact only if it is false, repeats another, or contradicts one. The cold read of the facts goes too.
   *Gain:* about 25 minutes and a fifth of the cost. *Given up:* a clumsy new fact stays clumsy.
4. **One landing for two or three batches in a row.** What became false is still corrected after each batch, and the rest waits.
   *Gain:* up to two thirds for each batch. *Given up:* PLAN and the queue lag behind for a day.
5. **Small repairs.** Start the span at the last landing. Let the index check look only at the landing's own files. Let one script start the next.
   *Gain:* a few minutes, and no stop like today's.

Running things side by side comes after this. With 1 and 2 done, only the skill's 12 minutes are left to put beside something.

**The growth is a job of its own.** No landing will stop it: FACTS grows by some 20K to 60K characters a batch. October's way worked: whole sections by subject, tested by what workers decide. You named it again last night: "we really need to find a way to consolidate the record further" (`dde175db-f87b`).

## 7. The smallest landing that still serves the purpose

1. **A script** gathers what the batch's record and its review call false, and each place that names a closed row: in FACTS, POSITIONS, PLAN, the queue and the skill.
2. **One writer** with a fresh context goes through that list and searches for other facts that the new ones contradict. It changes the false sentences by the fewest words, in the record and in the skill. It moves finished lines out of PLAN and files the questions for you.
3. **One fresh reader** checks each changed sentence against its ground, and each decision against your words. The writer mends.
4. **A script** runs the checks, commits, pushes, and updates the revival page.

That is two agents in place of 26. My estimate: 35 to 45 minutes, about 1.5M tokens, about a quarter of today's cost.

It should be tried before it is believed. The workflow can replay an old landing. I would replay climb batch 45, and 42d, from before the batch had its own record writer. The question: which false sentence did the long landing find that the short one misses?

## 8. What I am least sure of

- **Whether the polish of the facts helps anybody.** I found no case for it and none against it, and nobody has measured it. The batch's own record writer has run only three times.
- **How many false sentences only the sorter finds.** "About half" is a word search in its lists. At today's landing it was 1 of 11, because the review had named the others.
- **That the page of skill changes goes unread.** I see only comments.
- **The estimate for the small landing.** It rests on the speed and the cost of today's agents, not on a run.
- **The share of your week.** It comes from a fit to your usage pages. The shares between the phases are firmer than the total.

## How it was measured

`measure.py` prints the table of section 1, and `measure.py --rows` the text of `stages.tsv`, both from the workbench. The purpose comes from `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` and from the workbench. What the phases found comes from the landings' own folders under `compile-ladder/climb-batch-N/`: `record-landing/`, `orientation/` and `skills/`. Who fetched which fact comes from the transcripts of all agents since 8 December. An entry's line in a tool's output counts as fetched. Agents that printed more than 60 entries are left out.
