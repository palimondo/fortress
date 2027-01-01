# FACTS, held against the raw trail (reader 2)

## The trail

Written before the arc or the report was opened. Sizes are characters of `FACTS.md` on main at the end of the day, counted from git. IDs are messages in the workbench.

### The course

**15 September: founded.** `8ab10d9de3` creates the file for "surviving compactions: the summary can lose it, the tree cannot" (f524c9d3-3fce). Its head promises "one line each, with the source". The coordinator sets the way in by itself: a fact enters with the work that establishes it. Nothing says when a fact leaves.

**19 to 24 September: history split off, three times.** The curator asks whether facts that are "no longer relevant" should be pruned (df223602-b4d8). `ea1b769928` and `93eda3889f` move superseded entries word for word to `FACTS-history.md` (86K to 53K). Four days later the file is at 93K, and `2f105225a8` gardens it on his question (1db2b704-4794).

**27 September: the workers.** The coordinator finds that the batch script had never told its agents to look in FACTS or INDEX first; the lessons stood "where only the coordinator reads them" (c11448d5-e9a6, 027c3522-2aea). The curator asks for a script that gives each worker its part (37cf5626-61e6). `125f8ec1d5` and `7feff615de` build it: a list of entries for each rung, printed by `facts-extract`, as the first step of every role. This way of handing over by pointer still stands.

**27 to 30 September: consolidations that add.** "Consolidated" commits before batches fold text in: +24.7K (`7a401f0741`), +28.4K (`d1c53a36dc`). The file goes from 155K (26 September) to 326K (29 September). The coordinator admits that the last one "cut nothing" (552efed8-7925). The curator forbids a target for its own sake, wants "relevancy" (71621760-4ce5), and gives the form that lasts: optimized build and debug build, timeless, no provenance (71e1948e-7063). The rewrite `77f194180b` takes 44K off; `e2f1aa7e8b` puts 54K back 68 minutes later, and the boot shows no gain (e7e9979e-32a3).

**2 October: the one brake at the source.** `d4ddb06c4e` shortens the 65 entries that came from rungs (-92K). `6a9661477e` tells each rung to hand in an entry of "a few hundred bytes".

**8 October: two losses in one commit.** `e020159857` rebuilds the batch workflow. The diff drops "a few hundred bytes", and it drops FACTS from what a rung's briefing gathers. Its message names neither. Nobody noticed the first for seven weeks or the second for eleven.

**13 October: the cut that worked as a cut.** After a slice that hardly shrank, because the measure had been weakened at each retelling (7cdb30de-3b22), entries get permanent numbers and one writer, `record.py`; samples are read by the curator; a test of decisions is run; chunks are cut to about 600 characters an entry. 258K become 90K, the median entry 1,152 become 576. Part of it was moving: `1632b5dfa7` takes 22 entries out to the skills.

**22 October: the cut is partly taken back.** Entries pressed to 600 characters no longer read on their own. The clarity pass adds 80K in one day (`0ae072be72` to `e06bd068e7`; kept entries grew by 67K), and the curator accepts that (0fa0bba0-0701).

**2 November: the standing rule goes.** The record-landing workflow comes in (`f44cf4ec28`). `5114bfeceb` replaces "run a consolidation before each batch" by this workflow. Its own design note says that it does not do a consolidation's job (3f9b2a73-f8b6). From 221K the file reaches 421K on 23 November: 129 new entries bring 183K, kept ones 19K, and one entry leaves.

**24 November: a full boot costs 590K tokens (3fffa212-25c9), and the remedy fails in a morning.** The post-mortem finds the two causes above (20669c34-1651). A pilot is then cut with the question "does the skill say it already?", and four more chunks are applied before the curator has read the first. He stops it: "Facts can never cite skill" (41d5414f-5012); a fact may be longer than 600; what produces an entry such as F-63 (fd6b7035-b12d)? `d52210a046` restores everything. The trace names the rung brief's line "the entry the rung earns" as the source. Nobody changes that line (a84a483b-6e56).

**30 November to 5 December: made findable, not small.** The curator takes up a blind worker's idea of reading openings first (b7a7ea62-2a37). The re-sort of 4 December gives each entry one subject and a searchable opening, chunk by chunk behind a test of decisions. It takes 441K to 432K; 29 entries leave; openings fall from 62K to 45K. On the whole file the new text scored 34 and 34 of 36, the old 35 and 35 (32274a5c-807f). Since 5 December the boot reads openings, and whole only what POSITIONS cites (6418241e-0df6).

**4 to 25 December: the steepest growth.** 431K become 970K. 204 new entries bring 417K, kept ones grow by 127K, five leave. Of 249 numbers born from 4 December on, I sort about 93 as coming from probes, reviews and studies beside the batches, which no landing rewrote. The median new entry has over 1,500 characters.

**25 and 26 December: the curator asks his way to the cause.** The instruction was the coordinator's wording throughout, and none of 288 pieces of work had handed in "none" (97044892-6ca5). A closed gap retires to its history; a fact had no such end (c60274bf-42c7). Planners never got the openings, and briefings had held hardly any facts since 8 October (075240c7-4ad9). Mended: `a5a2c8e23f` (only what somebody would do wrong without, "none" allowed), `badc47b350` (the planner loads the record first), `2c91720c6b` (one clarity process for all new facts), `abc171fa94` (order of the boot). First results: six facts left, but 14 of 15 drafts still went in, from workers briefed before the change (94781862-6aa5). The clarity workflow found 14 of batch 46's 26 facts misleading, and made them a fifth longer (93341bbe-4f38). Within hours the worker's part was turned back: workers hand in, the writer judges.

**To 31 December: no batch since, so no test.** The file stands at 992K and 529 entries.

### My sample of briefs

The first rungs of six days, by `--brief`. 26 September: FACTS named 6 to 12 times in each. 8 November: 2 to 8 numbers, but three of them stand in text that every rung gets or in "sentences made false". 20 December: 0 to 2. 25 December: 1 to 9, again mostly as entries to correct. So a number in a brief often means "mend this", not "know this".

### What held, and what came back

- **Held:** the history file; permanent numbers and one writing tool; handing over by pointer and script; the timeless form as a rule; pointers running one way; openings at the boot.
- **Came back after every cut:** size. 53K, 228K, 90K and 432K were each followed by growth at the old pace or faster, since each cut worked on the stock and left the inflow alone.
- **Came back in the text:** line numbers, dates and machine data, since only whole rewrites took them out.

### What one can know from this

1. The inflow decides. Only 2 October and 25 December touched it; the first was lost in six days, and the second has not been tested by a batch.
2. A rule is lost when the text that holds it is rewritten and nobody compares old with new: 8 October (twice), 2 November, and the source line that survived 24 November although it had been named.
3. Length as a target did harm twice (13 October and 24 November). Rewriting for clarity makes entries truer and longer. Only whole entries leaving makes the file smaller.
4. A fact needs an end, and the closing of its gap is the moment to ask.
5. Whether facts in a briefing make work better was never measured.

---

# The two, held against each other and the trail

"Arc" is `tmp/arcs/facts/first/arc.yaml`, "report" is `tmp/arcs/facts/desk-control/report.md`. "RC" is `explorations/coordinator/process-engineering/record-consolidations-2026-12-23/REPORT.md`.

## 1. What the arc lacks and the report has

1. **The refused cut of 24 November.** So it is: five chunks went in between 13:26 and 13:48 UTC without the curator's yes, and came out at 13:54 (`b1149bfbdb` to `8b547a2276`, `d52210a046`). From it come three rules: no fact leaves because a skill says it (41d5414f-5012), no cutting for length, and no whole run before the curator has judged the pilot (40680088-299a). The arc's text has nothing of it. It names 24 November only for the instruction that was left, and says elsewhere that the curator refused hard limits. Whoever writes the instructions anew from the arc alone could order the same cut again.
   *Could the workbench have told it?* Yes, and it was in hand: `arc.py FILE the-great-cut-of-october` prints the episode `11-24-facts-grew-back`, "a consolidation without a go undone", below that step. The loss happened between the episode and the sentence.
2. **Line numbers in entries, a second thing that always comes back.** So it is. By my count of entries that cite code by line: 137 before the cut of 13 October and 8 after it, 126 on 23 November, 2 after the re-sort of 4 December, 108 on 23 December, 54 on 31 December. Whole commits only move such numbers (`6d967049cc`, `e7ff885014`). The batch's record role now asks for the method's name instead (`batch-roles/record.md`, step 7). A writer would do something differently: have `record.py` refuse a line number, as RC proposes.
   *Workbench:* 90237d07-cdb7 tells it in words (123 to 2, then 108 again), and `--grep 'line numbers?'` finds the curator's. It has no command that counts a pattern in a file over time; `--trail` counts characters and entries only.
3. **The coordinator's start without the record, and its repair.** From 22 October to 16 November it often began without FACTS and POSITIONS and was to search instead. The repair was POSITIONS whole again, and from 17 November a script that prints the facts under the decisions (d6c8d9a7-1b08, `e13e55a7f0`). The arc gives only the count that came of it (19 corrections in 398 messages against 2 in 202), with no step. It matters, since on 29 December the curator again asked for a start by openings alone (a9765526-469f), which only the report mentions.
   *Workbench:* yes. The episodes `11-02-light-and-full-boots` and `11-16-boot-and-skill-parts` tell it, and the arc cites neither. `workbench.py --grep 'light boot|boot up light' --who curator` shows it too.
4. **A fact in hand is not a fact used.** In batches 6b to 7R, 5 of 17 oversights concerned something printed in the worker's own briefing (`explorations/reviews/process-review-6b-7-7R.md`, line 11). In October, 7 of 43 things were worked out again although the entry was in the briefing (`context-study.md`, finding 2). The arc says that a fact in the briefing "reaches the worker" and gives 77 percent named later, which sounds better than it is. An instruction would put the check with the skeptic, who caught four of the five.
   *Workbench:* hardly. `--inside AGENT` shows one worker; that a fact was in hand and ignored takes a reader for each case. These are studies, and the reports hold them.
5. **Facts also reach workers through the skill, and that way has an end.** All 139 warnings whose gap was closed have left, because a written rule ties them to the closing. It is the best example of what the facts file lacked. *Workbench:* yes, e79f2594-ade2.
6. **Questions still open with the curator:** whether facts about the JVM alone belong in FACTS, whether an entry names its tests. Small, but a writer would otherwise settle them unawares. *Workbench:* yes, fabaf233-5d8f and a45d2cae-0ad0 list what was left unanswered.

## 2. What the report lacks and the arc has

1. **Claims made from reading the code are run (4 to 8 December).** Of 15 such claims 12 held; one was partly wrong and two could not be observed. A writer needs it: it is the rule on evidence. A report holds it, and INDEX leads there: line 635, `rows-by-reading-run-2026-12-04.md`. The report's writer did not find it or passed over it.
2. **What the curator corrects is corrected in every live text (11 December).** The report tells the script that pairs facts, but neither that the curator had corrected the claim twice nor the rule for the coordinator (`df2927ec45`). Its source 25 stands close to it; the cause is told in the talk.
3. **A false fact that cost a batch.** An entry said that a stopped run is never resumed, and batch 6b was started anew by it. So a false fact did visible harm at least once. The report's only word on harm is that no worker is known whom the sentences found at batch 46 misled. INDEX has it: line 190, `resume-rule-archaeology.md`.
4. **Why the clarity workflow was forgotten, to the day:** on 5 November the sentence "Run it when entries no longer read on their own" was cut (`f898915bce`, checked). The report says only that name and duty did not point to each other.
5. **That the sharpest exit so far was small:** of the six entries that left at batch 46, four were merged into one and two removed (`eb9b03a34c`, checked). The report does not say that any left.
6. **What each remedy was,** as a kind: a rule in a text, a step that runs by itself, a home of its own. Together with "held" or "came back" it shows at a glance that fixed steps last and rules in texts do not. The report says the same once, in a paragraph, and honestly calls it untested.

## 3. Where they contradict each other, or the trail

1. **"Eleven had never opened the facts" (report, 27 September) is false.** The coordinator took it back 48 seconds after the curator's question: 14 of 18 agents had used FACTS, 4 never, and INDEX was the real gap (c11448d5-e9a6). The report has it from `kaizen-timeline-2026-12-31/evidence/phases.md`, line 50, which carries the withdrawn figure on. The arc avoids it. From the report one would learn that workers ignore facts, when what they lacked was a fixed step.
2. **The order on 24 November is turned round (report).** It puts the trial with "10 to 27 percent shorter" first, then "five further groups", then the refusal. In the trail the chunks and the refusal came first, in the early afternoon; the trial was written that night (5534a9f8-e178, c7c23cf1-e3b6, 6f98953b-8257). What the curator refused was far harsher: the pilot chunk went from 20.0K to 5.8K, one entry from 4.3K to 0.77K (`b1149bfbdb`, 2eb68b05-8293). RC says "beside it", which misled. The difference matters: he did not refuse a mild trim. And of the "about three of 36 points" that the trial lost, a worker traced each, and none came from a sentence that was cut (6f98953b-8257), with one reader for each text. The report leaves that out.
3. **What the clarity workflow costs for a fact.** The arc says about 300K tokens, the report about 200K. Both are true of one run: 300K for the 16 central entries, 203K for a batch's own (`evidence/18`, line 131; `evidence/19`, line 67). Earlier runs took 107K and 130K (`side-loaded-facts-2026-12-25/README.md`, line 15). Neither gives the range, and each makes a rule of its one figure.
4. **The cut of 13 October.** Arc: 302K to 90K. Report: 258K to 90K. Git has both: the arc includes the first night, which brought 44K. The arc says itself that this night "hardly" shrank the file, so the report's figure is the fairer measure of the method.
5. **The test of 4 December.** Arc: 35 against 34, old text better. Report: 419 against 418, new text better. Both stand in RC, line 87: the one is the whole file, the other the sum of twelve groups. Each tells half. The right reading is "no difference shown".
6. **"Asking the author whether the fact is needed" (report, under what does not work).** On 26 December that form was withdrawn as against the curator's word: workers hand in, the writer judges (93341bbe-4f38, `3d82b9173c`). The arc has the final state right. Neither tells that it was turned round within a night.

## 4. What both lack

1. **The standing rule that was deleted.** Since 27 September FACTS was to be consolidated before every batch, by the curator's word (c9c874ee-488b). On 2 November `5114bfeceb` put the record landing in its place. Both tell that the landing was not built to consolidate; neither says that an order of the curator's went out with it. Then came the growth from 221K to 421K. The post-mortem of 24 November has it in its section 2 (line 29), and the report cites that file. `git log -S` on the skill shows it; `workbench.py --origin` with the sentence is the workbench's way.
2. **Part of October's gain was moving, not cutting.** `1632b5dfa7` and `9dd34a1f22` took 25 entries out to the skills, about 27K. Those were rules of work, and that was right. On 24 November the same move was applied to facts about the tree, and was wrong. Without this, the difference between the two cuts stays unexplained.
3. **Growth has two parts that need two remedies.** From 4 to 25 December new entries brought 417K, and kept ones grew by 127K. The new question at the entrance touches only the first.
4. **Many numbers in a brief mean "this becomes false", not "read this"** (my sample above). So a count of fact numbers in briefs, on which both rest the story of 8 October, needs the list apart from the prose. The story itself is right: the diff of `e020159857` shows it.

## 5. How the two ways compare

**The arc sees the person and the moment.** It knows what was said before a decision, what the curator was not told, which remedy was proposed and by whom, and where the coordinator had the answer and did not use it. So it is right where a figure was taken back in the next message, and right on the final state of 26 December. Reports are written once and do not hear of their correction; the false "eleven" went from the talk into a study and from there into this report.

**The report sees what somebody has counted.** Oversights in the worker's own list, line numbers after each pass, warnings that left the skill, the share of growth by entrance: these come from studies, and the talk at best repeats them in a sentence. It also names the limits of its evidence better ("one reader", "no fair sample", "untested inference"), and every claim has a path that one can open.

**What each hides.** The arc's weak place is the last step, from episodes to sentences: the refused cut, and the boots, lay in its own sources. Its text gives no sign of the gap. The report's weak place is its chain: it takes over what a later summary says, with order and errors, and it cannot know that it does. It also lives off other people's work: more than half of its 44 sources are studies written on 25 December or later, so for a subject that nobody has studied this way yields far less. The arc's way needs only the talk, though here it too gained from that day's questions.

**Where they complete each other.** The arc for why a remedy came, why it was lost and what the curator wants of it. The report for how well something works, how often, and what is untested.

**Where one could stand in for the other.** For the outline, either: both have the entrance of 17 September, the limit of 2 October, the two losses of 8 October, the great cut, the landing that does not consolidate, and the open test of 25 December, and they agree on them. For "may we do this again?" neither may stand alone: the arc lacks the refusal, and the report tells it in the wrong order. For figures the report, with a look at its source. For the curator's orders the arc, with a look at the message.
