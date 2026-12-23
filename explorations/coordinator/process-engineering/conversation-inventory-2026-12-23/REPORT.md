<!-- The inventory of the conversation between the curator and the coordinator from climb batch 42's run 2 (2026-12-19, 16:37 UTC) to 2026-12-23, 13:37 UTC: what is open and by whom it waits on, what stood in no plan and no list, what a redesign of the batch workflow must meet in the curator's words, and 45 topics in six themes, each with its timeline, decisions, corrections, probes and reports. Each open point was checked against the repository. Written by render.py from the data beside it, but for the section "Since then", which is by hand; inventory.py answers questions from the same data. -->

# What was worked on since batch 42, and what is open

The page for the curator: https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k

Times are UTC. 45 topics, 290 points in time and 87 open ones, joined from the 663 points that nine Sonnet readers took from the chat. `inventory.py` prints one topic, a day, a worker or a search.

## Since then: the state at 19:30 UTC on 2026-12-23

The overview below is the state of 13:37. Of its points, these are closed or have moved. The rest stands as it is written there.

- **The talk on the workflow was held** (16:35 to 18:05), and every point of its list is decided (`../../../reviews/workflow-redesign-2026-12-23/REPORT.md`, section 8). So are the lines "In the study: no" further down that ask something of the workflow: a launch needs a go that names it; the launch message lists what a batch decides and deletes; the team's pieces are kept (P-210). A step-by-step view of a run on the phone is not built, by the curator's word: the widget's file says only that a run is in progress.
- **Climb batch 43 is closed with its run 1.** Run 2 never ran, so its go and its patch that no longer fits are void.
- **Climb batch 44's contents are approved** ("Yes.", 19:05): run 1 with the disk caches, the checker, the gate's last step in one JVM and the tool that checks the class files; run 2 with about ten repairs, the wrongly printed pair first, then the checker that accepts a wrong program and the type named `Character`. The clean-up of the compiler comes after it.
- **The planner's fourteen points** are sorted. Four come to the curator before or beside the batch: items 714, 713 and 711, and the use of a library's name by a program, whose search of the team's code comes first.
- **The caches:** the team's store was finished as far as one probe went, and the comparison of the two designs is being written.
- **RationalTest:** the analysis was read, the optimization is coded and being checked: 26 s in the checker before, 3 to 4 s after, on a busy machine.
- **Filed:** two tasks that write one array element, as item 716; the ground of the closed integers, `../../evidence/anyintegral-closed-context-2026-12-22.md`.
- **The backup's missing month** is back, and the script keeps the old copy when a transcript is cut at its head. **The index:** `check-index.sh` now names scattered studies.
- **The skills** follow the rule on the team's code: `fortress-repo`, "Rules for every task".

## The overview

**Found in no plan and no list**

- The record does not know batch 43 yet, and its update hangs on run 2 (waits for the coordinator) → [Batch 43, run 1](#batch-43-run-1)
- One patch of run 2 no longer fits (waits for the coordinator) → [The disk caches, and batch 43's run 2](#run-2-caches)
- The analysis of RationalTest's compile has not reached the plan (waits for the coordinator) → [The checker in under a second](#checker-second)
- The history behind the closed integers lies only in the scratchpad (waits for the coordinator) → [The same means for a program's own types](#own-types)
- Does the coordinator repeat mistakes because of the skills or its training? (waits for the talk on the process) → [Rules in the skill that the coordinator did not follow](#own-rules)
- A small change of a hook waits for the curator's yes (waits for the curator) → [The week's quota, the reset and the compactions](#quota)
- The index: the change that would help most is not built (waits for the coordinator) → [The index and the scattered reports](#index)
- The index clean-up: do the scripts that moved still run? (waits for the coordinator) → [The index and the scattered reports](#index)
- The next pass over the facts (waits for the curator) → [The record grows back](#record-size)
- Why did the backup of the talks drop a month? (waits for the coordinator) → [A month missing from the backup of the talks](#backup)

**The curator has not heard it, or heard something else**

- The new cache code beside the team's: which is better? → [The team's deleted files](#team-files)
- Four of the 19 files hold an idea that the tree lacks → [The team's deleted files](#team-files)
- The planner's fourteen points → [What comes after batch 43](#next-batch)
- Read why RationalTest compiles slowly, then the optimization starts → [The checker in under a second](#checker-second)
- Is n SEQV 7 true or false for a ZZ64 of 7? → [A number written beside a value](#numeral)
- What does the equals sign answer where no type takes both sides? → [One equals sign for all numbers](#equals)
- Who caused the scattered reports, the workers or the coordinator? → [The index and the scattered reports](#index)

**What waits for the curator**

- The go for run 2 → [The disk caches, and batch 43's run 2](#run-2-caches)
- Design the benchmark suite together → [The benchmark suite and the road to speed](#benchmarks)
- What does reading a never-written array element give? → [Reading an array element that was never written](#never-written)
- Is 3 + 4 a 7 for a program's own type too? → [The same means for a program's own types](#own-types)
- Old work folders of four probes may go → [Batch 42, run 4](#batch-42-run-4)
- Finish the checker page → [Why the checker was slow](#checker-repeats)
- One second for the checker, as a decision of the curator's? → [The checker in under a second](#checker-second)
- When does the clean-up of the compiler come? → [The compiler's technical debt](#debt)
- What does fast mean? → [The benchmark suite and the road to speed](#benchmarks)
- Is an array's length part of its class when only the running program knows it? → [Numbers without boxes](#unboxed)
- Does the flat program keep one parameter vector or take nine matrices? → [Numbers without boxes](#unboxed)
- Do the library's integers open to a program's own? → [The same means for a program's own types](#own-types)
- Do narrow and widen exist at every width or at none? → [Binary words and the JVM](#binary-words)
- May a program use a name that the library also has? → [Names that the library takes](#own-names)
- Is the algebra of the library designed now, with Ring and Field, or does it wait? → [Questions that research settled](#settled)
- Drop Java's two shift signs and an error that nothing raises → [Questions that research settled](#settled)
- Is the wording of the rule on the old library's useful parts right? → [Questions that research settled](#settled)
- Must walk draw the same random numbers as the compiled path? → [Tests that hold a result fast](#pinning)
- The skill's words for the wall of text → [Reading back, and the wall of text](#reading-back)
- Five drafts for the coordinator's skill → [A partner in design, not an echo](#partner)
- Read the pages when there is time → [The skills and the pages](#skill-pages)

**For the talk on the workflow**

- The talk itself, how and why → [The redesign of the batch workflow](#workflow-talk)
- Write the record beside the gate → [The redesign of the batch workflow](#workflow-talk)
- Is the coordinator's reading of the two libraries right? → [The redesign of the batch workflow](#workflow-talk)
- A redesign can drop a rule of the curator's unseen → [The redesign of the batch workflow](#workflow-talk)
- What goes on beside a run → [The redesign of the batch workflow](#workflow-talk)
- What a batch may decide or delete without the curator → [The redesign of the batch workflow](#workflow-talk)
- What the curator can see of a run on the phone → [The redesign of the batch workflow](#workflow-talk)
- A mistake in an instruction beats the skill → [The redesign of the batch workflow](#workflow-talk)
- A review of the code before a batch is planned → [The redesign of the batch workflow](#workflow-talk)
- How the last step gets shorter → [The long last step of the gate](#gate-last-step)
- A repair repeats only what it can change → [What the gate repeats, and where it can be wrong](#gate-holes)
- The count of tests takes no planned loss → [What the gate repeats, and where it can be wrong](#gate-holes)
- The holes toward a false green are open in the tools → [What the gate repeats, and where it can be wrong](#gate-holes)
- Compile the library once or twice in a gate → [What the gate repeats, and where it can be wrong](#gate-holes)
- The waiting tool refuses a second wait, in every run → [Waits that outlast the five-minute cache](#waits)
- Who waits matters more than how often → [Waits that outlast the five-minute cache](#waits)
- The number of agents must leave the instructions → [How many agents work at once](#lanes)
- A run records its own load, memory and killed programs → [How many agents work at once](#lanes)
- Only two large programs at a time → [How many agents work at once](#lanes)
- One file for each role → [Instructions that can be corrected during a run](#role-files)
- Who starts, holds and stops a run → [Who starts a run and who stops it](#go-and-stop)
- How long the gather takes now → [Why the gather took 54 minutes](#gather)

**For the talks on the tools and on the process**

- Correcting an agent at work → [Instructions that can be corrected during a run](#role-files)
- The script that warns at too much own reading → [Sending a copy of the coordinator](#copies)
- The process review from the collected cases → [Rules in the skill that the coordinator did not follow](#own-rules)
- Four decisions on how the coordinator answers while the curator reads back → [Reading back, and the wall of text](#reading-back)
- Whether the hook is built → [A program that finds the curator's quotes](#quotes)
- Make the check for promises a habit → [Promises that stand in no file](#promises)
- The size of the repository → [The record grows back](#record-size)

**At work now**

- Many programs compiled in one Java, measured on this step → [The long last step of the gate](#gate-last-step)
- The rest of the report on the team's store of components → [The team's deleted files](#team-files)
- The skills follow the curator's rule on the team's code → [The team's deleted files](#team-files)

**What waits for the coordinator**

- Pairs print wrong → [Batch 43, run 1](#batch-43-run-1)
- A test is owed for a search in a list under walk → [Batch 43, run 1](#batch-43-run-1)
- The checker page needs its new version → [Why the checker was slow](#checker-repeats)
- The checker accepts a wrong program → [The compiler's technical debt](#debt)
- Two design probes before their rungs → [The compiler's technical debt](#debt)
- The question on two tasks that write one array element was never filed → [Numbers without boxes](#unboxed)
- Search the team's code for locals that hide a library name → [Names that the library takes](#own-names)
- A program's own type named Character crashes → [Names that the library takes](#own-names)
- Strings by whole characters → [Questions that research settled](#settled)
- A size condition is ignored at some calls → [Questions that research settled](#settled)
- How the library's map orders its keys → [Questions that research settled](#settled)
- Bring the questions of the queue, one at a time → [What comes to the curator, and when](#asking)
- The Arrays page needs a new version → [The skills and the pages](#skill-pages)

**What waits for an event**

- Three failing tests fill the log → [The long last step of the gate](#gate-last-step)
- Finish the renamer and the store of components → [The team's deleted files](#team-files)
- A stress suite for the compiler's speed → [The checker in under a second](#checker-second)
- Numbers in a variable of type Any still differ between the two paths → [One equals sign for all numbers](#equals)

## What a new batch workflow must meet, in the curator's words

The study: https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md. What it lacks comes first.

- **A launch needs a go that names it.** "How can it be misconstrued as that?!" (12-23 05:02). In the study: no.
- **Nobody stops a run on a guess.** "Why did you stop the workflow?!?" (12-21 00:55). In the study: no.
- **A batch can pause between its runs for the curator's answer.** "If they are load bearing for the next run, then we will pause between runs until I answer them." (12-20 09:50). In the study: no.
- **The next batch is planned while one runs, and work beside a run does not slow it.** "I just wanted to continue probing and planning with you and not be waiting half day" (12-23 03:15). In the study: hardly: section 9 names the planning time as not studied.
- **A plan shows the curator its decisions before the launch.** "so that they do not land on defaults without my attention when the work deserves it" (12-22 11:11). In the study: no.
- **No idea of the team's is lost with a deleted piece.** "They hurt nothing. They show the original team's way." (12-23 13:18). In the study: no.
- **A run shows its step and what each agent has written.** "I want to see some measure of work in progress." (12-22 12:33). In the study: no.
- **A review of the code comes before a batch is planned.** "what I would rather spend time doing is before batches reviewing thoroughly the code quality" (12-22 07:18). In the study: no.
- **One full gate at the end of a batch, with every test in it.** "One full gate at the tail is OK!" (12-23 04:23). In the study: yes: the opening of its section 2.
- **Do slow work once and share it, but never hide a difference.** "We are trying to amortize cost of slow serial parts. But not compromise integrity." (12-23 03:41). In the study: yes: section 2.
- **The record is written while the gate runs.** "Can't [they] run beside each other? The record update part alongside the tests suite?" (12-23 03:23). In the study: yes: sections 3 and 8.2.
- **Whoever writes the record touches no code.** "This should never happen?!?" (12-23 03:28). In the study: yes: section 2.
- **Four agents at once, for workers too.** "Now we'll run at four parallel workers ... Parallel work speeds things up" (12-23 04:51). In the study: yes: section 8.9.
- **Whole suites run once, in the gate.** "the workers should be running only code that change[s] in them, not the whole [suite]" (12-22 13:49). In the study: yes: section 6, among what was kept.
- **An agent never waits longer than its cache lives.** "Aspect of this job is also token economy" (12-23 04:59). In the study: yes: constraint 47 and section 10, points 1 and 5.
- **One file for each role. No agent reports its version.** "can't we get this flexibility back to alter the prompts used for workers while the longer run is in progress" (12-22 13:59). In the study: yes: section 8.10.
- **The limit of 120 seconds keeps its meaning. A program near it is told to the curator.** "You know we have the 120s gate to catch regressions in the compiler speed." (12-23 09:04). In the study: yes: section 8.3.
- **No run adds rungs to a batch.** "that number of rungs is fixed and not self-extending" (12-22 07:19). In the study: yes: section 2, in one sentence.
- **Work goes to a pushed branch as it is made.** "we might lose the uncommitted work or the work trees on disk" (12-21 01:16). In the study: yes: constraint 31.

## The topics

### How the batches run

<a id="workflow-talk"></a>

#### The redesign of the batch workflow

The curator wants it improved before the next launch. The study is done. The talk on how and why has not taken place.

- **Open, waits for the talk on the workflow: The talk itself, how and why** The curator said it twice: at 03:30 the talk, at 13:15 the improvement before the launch. The study's part for the decisions is empty but for three points that the curator settled in passing. Where: [Boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md); [held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md); [the study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 8.
- **Open, waits for the talk on the workflow: Write the record beside the gate** One agent merges and starts the gate. Another writes the record and touches no code. About 20 to 25 minutes, an estimate. Its risk: a restarted agent takes every unfinished change in the main copy for its own. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), sections 3, 6 and 8.2.
- **Open, waits for the talk on the workflow: Is the coordinator's reading of the two libraries right?** It said: until the switch-over the old and the new library both exist, so one shared library can hide a difference between the code before and after. It asked the curator to correct it if that is wrong. No answer. Best taken in the talk. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), constraints 15 to 18.
- **Open, waits for the talk on the workflow: A redesign can drop a rule of the curator's unseen** On 8 October a redesign dropped the ban on whole suites, and nobody told the curator. The study's evidence tells the story. Its list of decisions asks for no check of the new design against the curator's rules. Where: Not in the study's decisions.
- **Open, waits for the talk on the workflow: What goes on beside a run** The curator does not want to wait half a day for the next batch. The study knows that work beside a run slows it: once the last step took 125 minutes in place of 29. It does not say what may run beside it, nor how the next batch is planned meanwhile. Where: Only touched in [the study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), sections 2 and 9.
- **Open, waits for the talk on the workflow: What a batch may decide or delete without the curator** The curator wants to see a decision that matters before its default lands. Batch 43 deleted 19 files of the team's as an obvious fix. The study has no place where a plan shows the curator its decisions and its deletions before the launch. Where: Not in the study.
- **Open, waits for the talk on the workflow: What the curator can see of a run on the phone** A short name, the step it is in, and what each agent has written. The app shows only the word Running. A small file of what runs now was proposed for the widget and not built. Where: Not in the study; review queue, item [674](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L531-L536).
- **Open, waits for the talk on the workflow: A mistake in an instruction beats the skill** The index study found it by counting: where a brief stood against the skill, every worker followed the brief. A redesign with role files changes who writes what. Where: Not in the study; it stands in the index study.
- **Open, waits for the talk on the workflow: A review of the code before a batch is planned** The curator would rather review the code's quality and design before batches. The skill has the rule since 22 December. The study begins at the launch. Where: Not in the study; [coordinator skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/coordinator/SKILL.md).

- 12-23 03:21 The curator asked: Can the end of a batch go faster if its independent parts run beside each other? "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?"
- 12-23 03:23 The curator's idea: Write the record beside the test suites, since the gather repeated tests that the gate runs. The repeated tests were already gone since 22 December. The record beside the gate was measured as 20 to 25 minutes, an estimate. "The record update part alongside the tests suite?"
- 12-23 03:26 The coordinator put to the curator: The coordinator offered five speed-ups before the launch. One of them landed on main and was taken back within a quarter of an hour, when the curator stopped the changes.
- 12-23 03:28 The curator corrected: The coordinator had passed on a worker's imagined case, that writing the record could turn up a code fix. In four runs it never had. The design got simpler: whoever writes the record touches no code. "This should never happen?!? You doubting that makes [me] question your judgement"
- 12-23 03:30 The curator ordered: Dig out how the workflow was designed and how it changed, with the curator's own words since the start. Then the talk. "Then we'll discuss how and why"
- 12-23 03:39 The curator ordered: Research before any redesign, so that nothing breaks out of ignorance. The five speed-ups were stopped and kept as patches. "If [I] worry you'll accidentally break a wiring system out of ignorance"
- 12-23 03:40 The coordinator promised: No speed-up goes into the workflow before the research and the talk. Then one map of the constraints, then a design. Kept so far.
- 12-23 03:41 The curator decided: The rule for the redesign: do the slow serial work once and share it, and never let a shared result hide a real difference. "We are trying to amortize cost of slow serial parts. But not compromise integrity."
- 12-23 03:44 The curator ordered: Put the inputs into evidence folders and end with one report, so that nobody digs again. Done at 04:42. "so that we don't have to go archeology next time"
- 12-23 03:50 The curator ordered: Find the existing documents first, by the skills' source lists. Three catalogues came back. They found rules that no source explains, such as the time limits and the single queue of the last step. "so that you're not in a wild goose chase!"
- 12-23 04:16 Found: Since September the curator asked for the same thing: the slow work once, the rest side by side, nothing repeated that did not change. The curator got the first half on 17 September. The search found no reason why the end of a batch is one line.
- 12-23 04:23 The curator corrected: The coordinator had handed on a list of old wishes as if they were still open. One full gate at the end stays, with every test in it. "You seem to be over correcting ... One full gate at the tail is OK!"
- 12-23 04:28 Found: Of the last batch's end, about 100 minutes were lost only to the order of the steps, by the worker's estimate. The gate can fall from 105 minutes to 50 or 60 on this machine with every test still in it.
- 12-23 04:43 Found: The study was finished and lies in one report. Only one agent may write in the main copy. The tests must run on the code that lands. All programs share about 13 GB of memory. Each long step must survive a stop.
- 12-23 04:43 The coordinator put to the curator: The coordinator asked the curator to read part 1 of the report and then to talk. No talk followed.
- 12-23 09:16 Found: Points from the day were gathered for the talk. They stand in section 10 of the report.
- 12-23 13:15 The curator ordered: Improve how the workflow runs before the next launch. "Before I give you the go for launch, I want the process for running the workflows to be improved."

Reports: [The study, one report](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md); [The curator's words and the choices since September](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/01-words-and-choices.md); [The gate, step by step](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/02-the-gate.md); [The stages around the gate](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/03-around-the-gate.md); [What went wrong in past runs](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/04-what-went-wrong.md); [Where the time went](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/05-where-the-time-went.md); [The first five changes, held](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/06-first-changes-held.md); [Builds and caches](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/07-builds-and-caches.md); [Which rule comes from where](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/rules-of-the-workflow.md).

Workers: What of the batch's tail can run in parallel (`a12f09b3f7`, 12-23 03:22); Shorten the batch gate's tail (`a2832d286f`, 12-23 03:25, [2268fffcaa](https://github.com/palimondo/fortress/commit/2268fffcaa), [35b394cd33](https://github.com/palimondo/fortress/commit/35b394cd33)); Archaeology of the batch workflow's design (`a44386bfc8`, 12-23 03:32, [cfe804c2cf](https://github.com/palimondo/fortress/commit/cfe804c2cf)); Why the gate is built as it is (`a3c7168ff7`, 12-23 03:39, [1c5d581f90](https://github.com/palimondo/fortress/commit/1c5d581f90)); Why the stages around the gate are so (`a6f8aca5b9`, 12-23 03:40, [44edb103e0](https://github.com/palimondo/fortress/commit/44edb103e0)); What went wrong in the workflow's runs (`a21d9a11d6`, 12-23 03:40, [55c3e899d1](https://github.com/palimondo/fortress/commit/55c3e899d1)); Each stage's time in every batch (`a85510088f`, 12-23 03:40, [3122fb694f](https://github.com/palimondo/fortress/commit/3122fb694f), [f80464c1db](https://github.com/palimondo/fortress/commit/f80464c1db)); Builds and caches across the workflow (`a9b714a342`, 12-23 03:41, [2575c16bec](https://github.com/palimondo/fortress/commit/2575c16bec)); Sources of the workflow's rules (`a0dfcbb8a0`, 12-23 03:50, [651f53166d](https://github.com/palimondo/fortress/commit/651f53166d), [b8138d31f4](https://github.com/palimondo/fortress/commit/b8138d31f4)); Sources of the gate's and builds' rules (`aa0cfcc436`, 12-23 03:50, [16334e5e94](https://github.com/palimondo/fortress/commit/16334e5e94), [b07863cce3](https://github.com/palimondo/fortress/commit/b07863cce3)); Catalogue of documents on the workflow (`a6cb545daf`, 12-23 03:50, [467953b2a4](https://github.com/palimondo/fortress/commit/467953b2a4)); One report from the workflow study (`afcc55de46`, 12-23 04:28, [2ba739112a](https://github.com/palimondo/fortress/commit/2ba739112a)).

<a id="gate-last-step"></a>

#### The long last step of the gate

It runs 495 programs one after another. Two queues save a quarter of its time, three hardly more. Compiling many programs in one Java is being measured.

- **Open, waits for a worker at work: Many programs compiled in one Java, measured on this step** The same 46 programs, compiled together and then run. It also checks that the class files and the results stay the same. Where: A worker since 13:35.
- **Open, waits for the talk on the workflow: How the last step gets shorter** Two queues, a saved Java start-up, or many programs in one Java process. The 120 seconds must keep their meaning in each. The last two are not measured yet. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 7.
- **Open, waits for an event: Three failing tests fill the log** They overflow the stack on purpose. One goes away when the old compiler library is deleted. No harm to git. Where: [Ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md); no list needs it.

- 12-23 04:09 Found: The step was built in November with two queues. On 19 December almost all its programs moved into one of them, and nobody noticed that the split was gone.
- 12-23 08:28 The curator asked: Why do the review and the gate still drag? This step had been running for 50 of the gate's 85 minutes. "Review and gate stages are dragging still now. WTH?"
- 12-23 08:31 The curator asked: Are the big log files in git, and were they always so long? They are not in git. The team's build was already wordy. A large part of the largest file comes from three of the revival's own failing tests. "I hope we're not bloating out git with these"
- 12-23 08:40 The curator asked: Was running the programs side by side not looked into before? Two older studies exist. Neither covered this step. "Didn't we investigate running these in parallel at the count of threads equal cores?"
- 12-23 08:40 The coordinator took back: The coordinator took back that the patch for several queues was written. Only a design and a stub existed.
- 12-23 08:43 The coordinator took back: It took back that most processors stood idle. Then it promised a measurement.
- 12-23 09:04 The curator decided: The limit of 120 seconds for one compile stays. It is the curator's check that the compiler does not get slower. The design for several queues had raised it to 600. "You know we have the 120s gate to catch regressions in the compiler speed."
- 12-23 11:01 Found: Measured on 46 programs: the whole step takes 52 minutes with one queue, 38 with two, 36 with three. One program alone keeps 2.7 of the four processors busy. So the 20 to 25 minutes that the coordinator had named were wrong.
- 12-23 11:01 Found: Three queues also stretch slow compiles to nearly twice their time, so the 120 seconds would measure the neighbours too. The better lead is the start of Java, paid 500 times: a saved start-up cache, or many programs in one Java process.
- 12-23 13:35 The curator's idea: Compile the programs side by side, or many in one, and then run them in a row. Of this morning's step, 39 minutes were compiling and 8 running. The library is compiled once, at the start. Java warms up anew for each program, and that keeps the processors busy. "we cannot compile in parallel in Ant and then run in sequence"
- 12-23 13:37 The curator asked: Is this the resident compiler, as Scala has one, that the curator spoke of in August? The coordinator looks for those words. A decision of 16 October set a compiler that stays running aside, for the workers' time. The study says that nobody looked at the test suites then. "We've been saying that would be useful and we would bring it up if necessary."

Reports: [The measurement with one, two and three queues](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/RESULT.md); [The decision of October on a resident compiler, P-150](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md); [Two older studies on tests side by side](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/tests-at-once.md); [The study, section 10](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md).

Workers: Scout: test programs in parallel per core (`a01c5ce845`, 12-23 08:40); Measure the gate's last step in queues (`a68fc94d21`, 12-23 10:36).

<a id="gate-holes"></a>

#### What the gate repeats, and where it can be wrong

A small repair ran almost the whole gate again. Two ways to a false green are known. Both wait for the redesign.

- **Open, waits for the talk on the workflow: A repair repeats only what it can change** The second gate of batch 43 cost 65 minutes for one new test. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 2.
- **Open, waits for the talk on the workflow: The count of tests takes no planned loss** Two ways are on file: the comparison accepts a loss that the plan declares, or the plan names a test that keeps the count. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 3.
- **Open, waits for the talk on the workflow: The holes toward a false green are open in the tools** A sentence guards the first. Nothing guards the second but a count by hand. The study lists seventeen defects of the workflow. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 4.
- **Open, waits for the talk on the workflow: Compile the library once or twice in a gate** Once saves about eight minutes. Twice gives a second chance to see a rare fault. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), constraint 38 and section 8.4.

- 12-23 03:34 The curator asked: Does something really run three times? No test does. But the library was checked four times and compiled twice in one gate. "Did I read you right that something runs three times???"
- 12-23 03:36 The curator decided: Find out why 16 of 69 files differ between the two compiled copies of the library. They differ only in dates and line notes. "Yes, find out why those 16 files differ"
- 12-23 04:09 The coordinator took back: The coordinator had been too quick to share one copy. The second build is also a second chance to see a rare fault. It caught one in batch 39.
- 12-23 04:09 Found: If the gate fails and the code is repaired, the second gate can test against the library from before the repair and pass wrongly.
- 12-23 04:43 The coordinator promised: Two holes could touch batch 43. For the first the agents got a written instruction. The second is a last step that stops among the new programs and still shows green. The coordinator promised to compare the count by hand. The gate reported 495 of 495.
- 12-23 08:39 Found: The gate of batch 43 was red on one line: one test fewer, as the plan itself had foreseen. The comparison cannot take a planned loss. A worker added a test to make up the number.
- 12-23 08:52 Found: That one small test made the gate run a second time, with all 500 programs, for 55 minutes. A repair should repeat only what it can change.

Reports: [The defects, one by one](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md); [The judge's ruling on the red line](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/climb-batch-43/JUDGE-gate.md); [What run 1 left for the coordinator](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/climb-batch-43/RECORD.md).

<a id="waits"></a>

#### Waits that outlast the five-minute cache

An agent that waits longer than five minutes loses its cache and pays for its whole context again. In all batches that was a fifth of what they wrote. A refusal in the waiting tool held. A sentence did not.

- **Open, waits for the talk on the workflow: The waiting tool refuses a second wait, in every run** It worked on one agent. It must go into the script's own text. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 5; [held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).
- **Open, waits for the talk on the workflow: Who waits matters more than how often** A reviewer with a large context waits up to 86 minutes for the last step. A design should let agents with small contexts wait. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 1.

- 12-22 13:45 Found: Five skeptics of batch 42 had written 14M tokens. About 11.5M were waste: several waits in one message outlast the cache of five minutes. The rule on waits was corrected the same hour.
- 12-22 13:50 The curator's worry: High spending on waits with a cold cache. "Like those turns were supposed to end within 5 minutes."
- 12-23 04:59 The curator ordered: Count what expired caches cost in every batch run, and add it to the evidence. The curator asked to have the task reflected back first. The yes came at 07:30. "Investigate that statistics for all batch runs and add it to evidence."
- 12-23 07:30 The curator decided: Go for the token count and for all preparing work from the held tasks. "You run all preparatory work from held task as you see fit. Go."
- 12-23 07:43 The curator ordered: Gather everything on this subject in one place. It lies in the workflow study now. "It's worth consolidating it in one place."
- 12-23 07:47 Happened: The coordinator changed the waiting tool of a running reviewer, so that a second wait in one message is refused. It worked at once.
- 12-23 08:05 Found: All 75 batch runs wrote 478M tokens. 91M of them were paid only because a wait outlived the cache. Most of it was in September, and 20M in the last run of batch 42.
- 12-23 08:05 The coordinator took back: The coordinator had said that the fix could not reach the running skeptics. In truth the rule stood in their instructions, and three of five ignored it.
- 12-23 08:15 The curator asked: Why does Opus 5.6 send its waits in bundles? 45 % of its command messages hold two commands or more, against 3 % for Opus 5.5. The model is the likely cause. "Expand"
- 12-23 09:16 The coordinator put to the curator: Does run 2 get this refusal before the talk on the workflow? The coordinator asked it again at 10:01. The talk comes first now.

Reports: [Tokens and waits, all 75 batch runs](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/08-tokens-and-waits.md); [What the record already held on it](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/08/existing-evidence.md).

Workers: The review of batch 43's run 1, corrected at work (`a0aa75019e`, ); Fix the wait rule in fortress-repo now (`ae579c2fbc`, 12-22 13:45, [e126371c8c](https://github.com/palimondo/fortress/commit/e126371c8c), [5e19d96f08](https://github.com/palimondo/fortress/commit/5e19d96f08)); Tokens lost to waits, in every batch (`a094bc9bf5`, 12-23 07:31); Scout: everything on record about the prompt cache (`a0372efb5c`, 12-23 07:43).

<a id="lanes"></a>

#### How many agents work at once

Four, by the curator's word, for every run. It held in batch 43: memory peaked at 12.2 of 13.4 GB and nothing was killed.

- **Open, waits for the talk on the workflow: The number of agents must leave the instructions** Until then a restarted run must keep its number. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 9.
- **Open, waits for the talk on the workflow: A run records its own load, memory and killed programs** In batch 43 a script of the coordinator's did it from outside. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 10, point 4.
- **Open, waits for the talk on the workflow: Only two large programs at a time** It would make four agents safe for good. It was drawn twice and never built. The study names it in its history, not among the decisions. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 6.

- 12-21 01:42 The curator corrected: The curator doubted that run 4 had started eight agents on a machine with four processors. It had. The tool no longer held a run to two. "That seems highly irregular. Are you sure you're reading it right?!"
- 12-21 07:14 The curator asked: Why only two after the restart? The coordinator had set two itself and had not said so. "Did your modification to the workflow limit it?"
- 12-21 10:27 The curator decided: As many agents as processors, so four, and correct the places that explain the old two. The script changed at once, the skill on 22 December. "make it match the number of cores is my point"
- 12-22 06:55 The curator ordered: Find out what eight agents did to the machine. At least 18 programs were killed for memory. The curator settled on four. "OK, so 4 it is"
- 12-23 03:19 The curator's worry: Hope that four agents end a batch sooner. They shorten only the first half. "Hope is that [climb] batch with 4 threads will finish sooner in [wall] time."
- 12-23 03:56 The curator's worry: A small task had taken 25 minutes. The machine was overloaded: about 30 programs on four processors, one of them a whole test suite that nobody needed. "What's going on here?!?"
- 12-23 04:51 The curator corrected: The coordinator still wrote of two or three places. Four is what matters now. "Now we'll run at four parallel workers ... Parallel work speeds things up, which is our goal here and now"
- 12-23 04:54 Found: The skill still said three for runs with workers. It says four since that morning, after the run had held.
- 12-23 05:06 The curator corrected: The coordinator had paused another worker's programs for the batch without a sign of harm. The pause was lifted. "You are overcorrecting again."
- 12-23 05:06 The curator asked: Is the watch on memory a tool or handwork? A ten-line script, read by hand every 45 minutes. "You wrote some instrumentation/monitoring tools for a run? Or doing things manually?"
- 12-23 05:12 The curator asked: Can the number of agents change on a restart? Yes. The coordinator's earlier no was too strict. "I was told otherwise previously"
- 12-23 07:44 The curator asked: What does the odd line in a worker's instructions do? It gives the program the lowest share of the processors, so that the batch goes first. The old order to use nice did nothing. The skill is corrected. "What does it do?"
- 12-23 10:13 Found: The false sentence on two agents is gone from the script. But its repair wrote the number of agents into every instruction. So a restart with another number would run finished agents again.

Reports: [Eight against two agents](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/parallel-lanes-2026-12-22.md); [Why nice does nothing between agents](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/nice-between-commands.md); [The rule in the skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/coordinator/references/delegating.md).

Workers: Analyze eight lanes against two (`ae7a614ca9`, 12-22 06:55, [70ca26b27f](https://github.com/palimondo/fortress/commit/70ca26b27f)).

<a id="whole-suites"></a>

#### Whole test suites in workers and probes

The curator's rule is back and holds everywhere: the whole suites run once, in the gate.


- 12-22 13:43 The curator asked: Why do the skeptics of run 4 not end? They waited for whole suites, four at once on four processors. "I don't understand what holds them."
- 12-22 13:49 The curator corrected: A worker tests only what it changed. The whole suite belongs to the gate. "That is on the record, right?"
- 12-22 13:55 Found: The curator's rule was the first one, of 19 September. A redesign of 8 October dropped it, and nobody told the curator. After that 521 agents ran 505 whole suites. Before it, 160 agents ran three.
- 12-22 13:59 Happened: The rule went back into the skill. None of the next six skeptics ran a suite.
- 12-22 16:22 The curator corrected: The coordinator wanted to stop workers from running the 52 demo programs only after the landing. It was prepared at once instead, and landed on 22 December at 19:13. "Why [not] fix it now?"
- 12-23 04:01 The curator corrected: A small probe had run a whole suite for 45 minutes. "Probes aren't supposed to run whole suites!?!"
- 12-23 04:04 The curator corrected: The coordinator wrote those instructions, and the coordinator is Opus 5.6. "A regression in model behavior nonetheless ... Yours as coordinator."
- 12-23 04:25 Found: Of batch 42's 24 probes, nine ran whole suites, five of them by the coordinator's first instructions. The counts by model are small and show no change with Opus 5.6.
- 12-23 04:36 Happened: The rule now also covers probes and work outside a batch. The leftover example in the coordinator skill was replaced on 23 December.

Reports: [The rule in the skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/fortress-repo/references/tests-running.md); [Which probes ran whole suites, by model](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/whole-suites-by-probes.md).

Workers: Find what holds the three skeptics (`a582862a2b`, 12-22 13:43); Are the skeptics allowed to run suites? (`a43ae500af`, 12-22 13:49); Restore the rule on whole suites now (`a3fbaa020e`, 12-22 13:54, [281a4e34d1](https://github.com/palimondo/fortress/commit/281a4e34d1), [0f07fb142c](https://github.com/palimondo/fortress/commit/0f07fb142c)); Prepare the demos and suites correction (`afdf2a37a3`, 12-22 16:22, [386ad87512](https://github.com/palimondo/fortress/commit/386ad87512)); Which suites batch 42's probes ran (`a16a61ec51`, 12-23 04:02); Skill: no whole suites outside a batch (`aa5939a742`, 12-23 04:25, [3457f10689](https://github.com/palimondo/fortress/commit/3457f10689), [db3c83326f](https://github.com/palimondo/fortress/commit/db3c83326f)).

<a id="role-files"></a>

#### Instructions that can be corrected during a run

Agreed. Each role gets a file of its own that an agent reads at its start. It is not built.

- **Open, waits for the talk on the workflow: One file for each role** The conditions are written down: only a finished correction may be read, and none while the gather works in the main copy. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), "Work that can start now"; [the study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 8.10.
- **Open, waits for the talk on the tools: Correcting an agent at work** A role file reaches only agents that start later. This reaches one at work. Hold until the talk, by the curator's word. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December.

- 12-22 13:59 The curator asked: Must the agents' instructions sit inside the script? They need not. The coordinator promised files that can be corrected during a run. "can't we get this flexibility back"
- 12-23 04:25 The curator ordered: Do it with the rewrite of the workflow. "rewrite of the workflow now is the opportunity to do it"
- 12-23 04:46 The curator decided: No agent reports which version it read. "In extremely rare event that it would matter, git holds the answer."
- 12-23 07:50 The curator's idea: A running agent can be corrected through a file that it runs at each call. The curator would like that as a technique, with tooling, after a talk. "This seems like a technique worth formalizing in skill"

Reports: [The design's conditions](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md); [The study, section 8.10](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md).

<a id="go-and-stop"></a>

#### Who starts a run and who stops it

A launch needs the curator's go that names it. A stop during a run is the curator's call too, but for a serious fault.

- **Open, waits for the talk on the workflow: Who starts, holds and stops a run** The rules stand in the coordinator's skill and on the held list. The study of the workflow holds nothing on the go, on a pause between runs, or on a stop. A redesign that starts steps on its own must meet them. Where: Not in the study.

- 12-20 09:50 The curator decided: A question that the next run rests on stops the batch between its runs. A question with a safe default lands, and the curator can take it back. "If they are load bearing for the next run, then we will pause between runs until I answer them."
- 12-21 00:55 The curator corrected: The coordinator had read a remark on the week's quota as leave to stop run 4. "Why did you stop the workflow?!?"
- 12-23 03:21 The curator ordered: Wait with batch 43. "W8"
- 12-23 04:37 The coordinator put to the curator: Launch with three agents? The question was put again and again within seventeen minutes.
- 12-23 04:54 Happened: The coordinator launched batch 43. It had taken the curator's remark on four agents for the go.
- 12-23 05:02 The curator corrected: No go had been given. Since then a go must name the launch. "How can it be misconstrued as that?!"
- 12-23 05:02 The curator ordered: Do not stop the running batch, and say what had changed in its script. Six changes were listed. None was a speed-up. "Don't stop it now."

Reports: [The rule in the skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/coordinator/SKILL.md); [The held list, 23 December](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).

<a id="run-names"></a>

#### Names of the runs on the phone

Settled. A run has a short stable name and a one-line description.


- 12-20 17:58 The curator ordered: The list of background tasks showed whole paragraphs in place of names. Fix it before the next launch. "don't have a good simple readable title"
- 12-20 18:04 The curator corrected: The batch's name belongs in it. Look at the practice of the thirties, not of the first script. "look up what you were doing around 30s"
- 12-21 00:50 The curator corrected: The name was still not as the curator remembered it. The coordinator proposed a copy of the script for each run. "It should be like climb-batch 42d"
- 12-21 01:01 The curator decided: No copies. One stable name is enough. "Stable name for workflow [is] good."

Workers: Find past practice on workflow titles (`aa63c68723`, 12-20 18:06).

<a id="gather"></a>

#### Why the gather took 54 minutes

Three repairs landed on 22 December. Batch 43 ran with them.

- **Open, waits for the talk on the workflow: How long the gather takes now** Nobody has read it from batch 43 yet. It needs no extra run, only the times of its commits. Where: [The study](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/REPORT.md), section 7.

- 12-22 18:51 The curator asked: Why does the gather, the merge of the rungs, take 54 minutes? The merges took seconds. The rest went to the record, to the 52 demo programs one at a time, to repeated tests, and to a gather agent that the harness sent through the coordinator's start after a compaction. "Like, what on merge of 7 or how many ranks did we have now takes 54 minutes?"
- 12-22 18:56 The coordinator promised: Two demos at a time, no repeated tests, and the start-up message leaves workers alone. All three landed at 19:13.

Reports: [The timing of the last batch's end](https://github.com/palimondo/fortress/blob/main/explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/tail-of-climb-batch-42d.md).

Workers: Time the gather's 54 minutes (`a4a92e2b7b`, 12-22 18:53).

### The batches and what they landed

<a id="batch-42-early"></a>

#### Batch 42, runs 2 and 3

Both landed. Nothing of them waits for the curator.


- 12-19 18:50 Happened: Run 2 had landed at 16:37: nine rungs, 4,488 tests, none failing. Among its decisions, calls that fit two generic functions equally are refused, and 198 tests moved to the one library.
- 12-19 18:50 The coordinator promised: A rule for clean-ups: show that the compiled classes stay the same. It is in the skill, and the tool behind it covers more programs since 20 December.
- 12-19 21:26 Happened: Run 3 started, eleven rungs, after two checks of its open points.
- 12-20 09:50 The curator asked: What is in run 3, and why type aliases again? Run 1 had built them. Run 3 finished two leftovers. The coordinator's wording was wrong. "I'm surprised by you mentioning type aliases"
- 12-20 19:04 Happened: Run 3 had landed at 15:38: eleven rungs, 4,513 tests, 25 known gaps closed and 31 new ones written down. The small integer types ZZ8 to NN16 exist on both paths.
- 12-20 16:11 Found: The review found that the platform had stopped run 3 three times, not twice. Six agents were cut off, and no work was lost. The coordinator did not tell the curator.

Reports: [Review of run 2](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-42b-review.md); [Review of run 3](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-42c-review.md); [Run 3's landing](https://github.com/palimondo/fortress/commit/8d7128af67); [Which dotted calls change](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md); [The research on run 3's three questions](https://github.com/palimondo/fortress/blob/main/explorations/reviews/run3-questions-2026-12-20.md).

Workers: Post-batch review of climb batch 42b (`a2e2cbbec7`, 12-19 16:39, [2e2334a29d](https://github.com/palimondo/fortress/commit/2e2334a29d)); Record landing of batch 42, run 2 (`wf_9c62124`, 12-19 17:04); Update and republish the revival page (`a229bf39ea`, 12-19 18:49, [2b08904b76](https://github.com/palimondo/fortress/commit/2b08904b76), [48fe22bd58](https://github.com/palimondo/fortress/commit/48fe22bd58)); Audit of dotted calls for R-1535 (`a1d326e374`, 12-19 18:52, [219dbe5b9b](https://github.com/palimondo/fortress/commit/219dbe5b9b)); Amend batch 42's record for run 3 (`a5ce0bbfc7`, 12-19 20:02, [50beca0c73](https://github.com/palimondo/fortress/commit/50beca0c73), [e99b780b0e](https://github.com/palimondo/fortress/commit/e99b780b0e)); Cold read of the byte oracle rule (`af21f0b537`, 12-19 21:02); Run 3's queue and step 7 steps (`a53037422d`, 12-19 21:02, [a29504d0d0](https://github.com/palimondo/fortress/commit/a29504d0d0), [87bf8e8f6b](https://github.com/palimondo/fortress/commit/87bf8e8f6b)); Cold read of the step 7 sentence (`affc2ab805`, 12-19 21:18, [a02d0985ee](https://github.com/palimondo/fortress/commit/a02d0985ee)); Batch 42, run 3 (`wf_386b48d`, 12-19 21:25); Post-batch review of climb batch 42c (`a2d4579a2a`, 12-20 15:41, [a851c3bfd5](https://github.com/palimondo/fortress/commit/a851c3bfd5)); Record landing of batch 42, run 3 (`wf_23fc7d8`, 12-20 16:12); Research run 3's three questions (`a3094596e5`, 12-20 16:12, [3cbafc93d2](https://github.com/palimondo/fortress/commit/3cbafc93d2)); Extend the byte oracle and step 7 driver (`ad154cfe02`, 12-20 21:13, [7f6aaa544c](https://github.com/palimondo/fortress/commit/7f6aaa544c), [502dde27fd](https://github.com/palimondo/fortress/commit/502dde27fd)); Cold read of the oracle passage (`a2b1e2a8a3`, 12-20 22:28, [5bc1ee18c1](https://github.com/palimondo/fortress/commit/5bc1ee18c1)); Bring F-570 in line with the oracle (`add3c71086`, 12-20 22:30, [3b09f1be64](https://github.com/palimondo/fortress/commit/3b09f1be64), [334df3dbad](https://github.com/palimondo/fortress/commit/334df3dbad)); Cold read of the compile sentence (`a338fd57f9`, 12-20 22:46, [fa56d29aee](https://github.com/palimondo/fortress/commit/fa56d29aee)).

<a id="batch-42-run-4"></a>

#### Batch 42, run 4

It was stopped, resumed twice and landed on 22 December. The batch is closed.

- **Open, waits for the curator: Old work folders of four probes may go** They hold disk space. The coordinator deletes nothing of that kind without the curator's word. Where: [Boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).

- 12-20 22:35 Happened: Run 4 started under the curator's go for the whole batch, with eleven rungs.
- 12-21 01:16 The curator's worry: All rungs ran first and the skeptics later. And the work might be lost if it lies on the disk until Friday. Each rung had a pushed branch. "It looks like we invested a lot and it would be a shame to lose out."
- 12-21 01:32 The curator decided: Resume now, and hold the skeptics until the week's reset. No commit is needed first. A changed script does not spoil a restart, the coordinator explained. "I'm leaning 3."
- 12-21 01:54 The curator ordered: Change the script so that the run can stop before the skeptics, and resume it. "Is the goal and motivations clear?"
- 12-21 07:10 The curator decided: Do not stop it to save quota. All eleven rungs were done at 10:11. "No. Let it run its course."
- 12-22 06:41 The curator's worry: The coordinator had cleared disk space without asking while the run was open. Nothing of the run was touched. "I hope you didn't compromise rungs workspaces."
- 12-22 07:18 The curator decided: First probes until the quota ends, then the curator's reset, then run 4.
- 12-22 11:02 The curator decided: The reset was done, and the run went on with four skeptics. "Reset done."
- 12-22 11:41 The curator asked: Had a tap on the phone stopped the run? Only the coordinator's reply. "Have I now accidentally fat-fingered and stopped the run?"
- 12-22 12:34 The coordinator took back: The estimate for the rest had been too low.
- 12-22 19:07 Happened: Landed: eleven rungs. Small integers convert into RR64, shifts and averages exist for all integer types, and compiled calls reach further. The review says that some rungs landed otherwise than asked.

Reports: [Review of run 4](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-42d-review.md); [Run 4's landing](https://github.com/palimondo/fortress/commit/386ad87512); [The run's own record](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/climb-batch-42d/RECORD.md).

Workers: Amend batch 42's record for run 4 (`a8b96d999c`, 12-20 19:22, [4eae73bea5](https://github.com/palimondo/fortress/commit/4eae73bea5), [cd62019889](https://github.com/palimondo/fortress/commit/cd62019889)); Batch 42, run 4, resumed after the reset (`wf_89ba823`, 12-22 11:03); Post-batch review of climb batch 42d (`a6319fc0d3`, 12-22 19:06, [52caaaf3c5](https://github.com/palimondo/fortress/commit/52caaaf3c5)); Pick the landed decisions worth the curator's line (`a88c7e24f7`, 12-22 19:06); Record landing of batch 42, run 4 (`wf_a9b425c`, 12-22 19:24); Read what the landing leaves for me (`a0007c98e1`, 12-22 21:31).

<a id="fixed-batch"></a>

#### A batch has a fixed end

Decided. A batch's rungs are fixed at its planning.


- 12-22 07:06 The curator's worry: Batch 42 had been two runs with 19 rungs and was now at run 4. The coordinator had read a word of the curator's as the whole backlog, and put each new defect into the next run. "it is turning into some kind of open-ended ever-growing batch"
- 12-22 07:18 The curator decided: Close it after run 4, then choose what comes first. "An endless run is a bad idea."
- 12-22 07:18 The curator asked: Do the known gaps shrink toward none? No: 899 opened and 630 closed since 13 October. Many are small corner cases. "had this even tendency to converge down to 0?"
- 12-22 07:19 The curator decided: Many rungs, but a fixed number. "whatever is the count of rungs, that is the contents of the batch"

Reports: [The decision in the record, P-207](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md).

Workers: Record: batch 42 closes at run 4 (`ab46e68737`, 12-22 07:20, [0598a03e6a](https://github.com/palimondo/fortress/commit/0598a03e6a), [d958a0cf52](https://github.com/palimondo/fortress/commit/d958a0cf52)).

<a id="batch-43-run-1"></a>

#### Batch 43, run 1

Landed on 23 December at 09:46. All six rungs are sound. Two answers got worse, and both repairs are known.

- **Open, waits for the coordinator: The record does not know batch 43 yet, and its update hangs on run 2** The plan was one update of the record for both runs. Run 2 now waits for the new workflow. Nobody has asked whether the update should go first. Until it does, the facts and the workers' skill describe parts of the tree as it was. Where: The [boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md) gives the old order.
- **Open, waits for the coordinator: Pairs print wrong** A small known repair. It comes first on the next list. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), the list for the next planning.
- **Open, waits for the coordinator: A test is owed for a search in a list under walk** The interpreter refuses to look for a ZZ32 in a list of ZZ64. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md); the gap [ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md).

- 12-23 02:52 The curator asked: Is there enough planned work for a batch over night? Sixteen repairs were ready. "Do [we] have enough planned work to create another climb batch?"
- 12-23 03:08 The curator ordered: Make it smaller: plain repairs that need no judgement of the curator's. "rungs of obvious fixes with known solutions"
- 12-23 03:10 The curator corrected: The numeral rule, the one equals sign and the disk caches were well defined and belong in. The caches became run 2. "Are these not well defined already from our discussions?"
- 12-23 03:19 Happened: Six rungs were ready. The last checks took longer, since the machine restarted at 03:30.
- 12-23 09:51 Happened: Landed. The checker answers its repeated questions once. A compiled call finds the right function in any component. A numeral takes the type of the value beside it. One equals sign replaced 82.
- 12-23 10:12 Found: The review: every rung is sound and nothing must be taken back. The run took under five hours, 65 minutes of them for the second gate.
- 12-23 10:12 Found: One answer got worse. Compiled, printing the first of a list of pairs prints 4 in place of (3,4), without an error.

Reports: [Review of run 1](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-43-review.md); [Run 1's landing](https://github.com/palimondo/fortress/commit/c6a052e766); [The run's own record](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/climb-batch-43/RECORD.md); [The plan](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-43.md); [Calls to other components, the probe](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/dispatch-functional-methods/REPORT.md).

Workers: Propose the next batch's fixed list (`ab1a8a8aa4`, 12-22 19:24); Probe compiled dispatch to other components' methods (`a7ed8d7e59`, 12-22 19:26, [66cf6eb45c](https://github.com/palimondo/fortress/commit/66cf6eb45c)); Plan climb batch 43, known fixes (`a1a922aaa3`, 12-23 02:53); Batch 43, run 1 (`wf_e7c5453`, 12-23 04:52); Review of climb batch 43's run 1 (`a927924671`, 12-23 09:50, [85bb8bd0c6](https://github.com/palimondo/fortress/commit/85bb8bd0c6)); Record: what the batch 43 review left (`ae1721840a`, 12-23 10:12, [d45047655a](https://github.com/palimondo/fortress/commit/d45047655a)).

<a id="run-2-caches"></a>

#### The disk caches, and batch 43's run 2

Prepared. It waits for the better workflow, and for the curator's look at the new cache code beside the team's.

- **Open, waits for the curator: The go for run 2** One rung, about four and a half hours and 2M to 3M tokens. It closes nine known defects of the caches. It comes after the talk on the workflow and after the comparison with the team's cache code. The go must name the launch. Where: [Boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).
- **Open, waits for the coordinator: One patch of run 2 no longer fits** A file that it edits came back with the 19. The worker who restored them said so in its report. The plan of run 2 and the boot note do not say it yet. Where: Only in the worker's report.

- 12-22 08:44 The curator ordered: Review the purpose and the design of the whole disk cache. "Can a probe review the whole Fortress disk cache purpose and architecture?"
- 12-22 09:29 Found: The idea is sound, the execution is not. An old or a foreign program can run while every command reports success. A stopped run leaves half an entry that blocks later runs. The code is the team's but for one file.
- 12-22 09:29 The coordinator put to the curator: Two repairs were proposed: each entry says what it was made from, and each component publishes its facts. Ten gaps went into the ledger.
- 12-22 19:07 Happened: A probe worked out the second repair.
- 12-23 03:12 The coordinator promised: The caches go as run 2 of batch 43, under the same go. That go no longer counts.
- 12-23 07:26 Found: The first repair was built and tried on run 1's tree. Three silent faults were found on the way and mended.
- 12-23 10:01 The coordinator put to the curator: The coordinator asked for the go. At 13:15 the curator put the workflow first.

Reports: [The review of the disk caches](https://github.com/palimondo/fortress/blob/main/explorations/reviews/disk-caches-2026-12-22/REPORT.md); [The first repair, tried](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/disk-cache-record/REPORT.md); [The second repair's design](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/component-summary/REPORT.md); [The plan of both runs](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-43.md).

Workers: Review the disk caches' architecture (`a27f182cf4`, 12-22 08:44, [0ffbf5da2e](https://github.com/palimondo/fortress/commit/0ffbf5da2e), [258eb5b575](https://github.com/palimondo/fortress/commit/258eb5b575)); Probe the component summary's design (`a68eac1c69`, 12-22 19:07, [c0ff4f3ef3](https://github.com/palimondo/fortress/commit/c0ff4f3ef3)); Build the disk cache's first repair (`aacc0ab66a`, 12-23 03:15, [084ebfb544](https://github.com/palimondo/fortress/commit/084ebfb544), [d76927cb03](https://github.com/palimondo/fortress/commit/d76927cb03)).

<a id="team-files"></a>

#### The team's deleted files

All 19 are back. The rule is a decision now: an idea of the team's is not lost with its piece. What the pieces were is written down, for the curator's judgement.

- **Open, waits for the curator: The new cache code beside the team's: which is better?** The team decides by dates whether a stored result still counts. The new code keeps a record of what each result was made from. That is the team's own second idea of 2009, used everywhere. Run 2 waits for the curator's judgement. Where: The report on the team's repository, part 1.
- **Open, waits for the curator: Four of the 19 files hold an idea that the tree lacks** First among them is what is left of a converter for objects written inside a function. The compiled path cannot compile such objects today. Where: The report on the seventeen files.
- **Open, waits for a worker at work: The rest of the report on the team's store of components** What the team wanted, who built what, and what finishing it would take. Where: A worker since 13:25.
- **Open, waits for a worker at work: The skills follow the curator's rule on the team's code** The workers' skill is corrected. The coordinator's skill still calls unused code a leftover to remove. Where: A worker since 13:31.
- **Open, waits for an event: Finish the renamer and the store of components** Open again, for no fixed time. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), off the path.

- 12-23 10:59 The curator asked: What were they, and is there something in their place? Most had been replaced by the team itself. Two were starts on things that the specification describes: joining components into one, and a store of components in a database. "Were they conceptual placeholders for something we would have to recreate and hook up?"
- 12-23 10:59 Found: The batch had checked that nothing calls them. It had not asked why they were made, which was the curator's rule of the day before.
- 12-23 13:18 The curator ordered: Bring them back. "They hurt nothing. They show the original team's way. ... We lost their legacy."
- 12-23 13:25 The curator decided: The revival is the custodian of the team's work. Its cache code is treated as the old library is: the best ideas are carried over, and the curator judges what replaces them. "You do not go to a museum with a broom and [sweep] the pieces of a vase into [the] garbage."
- 12-23 13:29 The curator decided: A draft may go if the author's own later code took its place. The store in a database need not be built now, and it holds up nothing. "That is not vandalism."
- 12-23 13:29 Happened: All 19 files are back, each byte for byte. The plan dropped its other deletions of that kind. The specification's store of components is open again, with no date.
- 12-23 13:38 Found: The seventeen small files were read with their history. The transactions work the way that Christine Flood made them. The two early classes are the sketch of that work, so they may go by the curator's rule. Four of the others hold an idea that the tree lacks today.

Reports: [The rule, P-210](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md); [The commit that brought them back](https://github.com/palimondo/fortress/commit/54323c51ee); [What the seventeen small files were](https://github.com/palimondo/fortress/blob/main/explorations/reviews/unused-files-harvest-2026-12-23.md); [The team's disk caches beside the new ones](https://github.com/palimondo/fortress/blob/main/explorations/reviews/repository-harvest-2026-12-23/REPORT.md); [The report of the rung that deleted them](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/rung-dead-files-deleted/REPORT.md).

Workers: Bring the 19 files of the team back (`ab3a8141a3`, 12-23 13:19, [90fbf80631](https://github.com/palimondo/fortress/commit/90fbf80631)); Harvest: the caches, the database, the linker (`afab2c5097`, 12-23 13:25); Harvest: transactions and the other small files (`ab2eebe8b7`, 12-23 13:25); Skill change: the custodian's rule (`ab2c62f973`, 12-23 13:31).

<a id="next-batch"></a>

#### What comes after batch 43

Not decided. Fourteen points are prepared for the curator, the weightiest first.

- **Open, waits for the curator: The planner's fourteen points** The first three decide the most: what comes after the disk caches, whether a program that the text calls wrong may be refused at once, and whether a program may use a name that the library also has. Where: [Notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), section 1; [boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).

- 12-22 07:18 The curator's idea: Perhaps one more batch for cleaning up, but with a fixed end. "maybe we will squeeze one more climb batch organized around cleanup"
- 12-22 08:20 The coordinator put to the curator: The coordinator proposed the checker's repair first. It landed with batch 43.
- 12-22 16:33 The curator decided: No road to speed yet, since the benchmark suite is not designed. Known repairs first. "We need to put in known fixes like the checker"
- 12-23 03:15 The curator's worry: The curator wants to go on probing and planning, not wait for a batch. "I just wanted to continue probing and planning with you and not be waiting half day"
- 12-23 03:17 The curator ordered: Use up the week's quota by Friday on good work. "We are balancing the time remaining with spend on good work."
- 12-23 03:23 Found: The planner wrote down fourteen points that need the curator, each with a case and what waits for it. The coordinator said at 07:31 that they are sorted. The curator has not seen them.

Reports: [The fourteen points and the drafted rungs](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md); [The ranked list of technical debt](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/RANKED.md); [The list for the next planning](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).

### The compiler's speed and its design

<a id="checker-repeats"></a>

#### Why the checker was slow

Found and repaired in batch 43. The page that explains the checker is out of date on that point.

- **Open, waits for the curator: Finish the checker page** The curator said that they want to finish it, to judge the answer above. Where: [The page;](https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm) [boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).
- **Open, waits for the coordinator: The checker page needs its new version** It still says that the repair is not in the tree, and its example of a 7 is from before the new numeral rule. Where: [Boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md); [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md) names the example.

- 12-22 06:34 The curator asked: Four new number types had made the checker 41 to 63 % slower. What does common sense say? That it is a real slowdown and should not have been waved through. "What is your common sense answer to these numbers? Without lawyering around"
- 12-22 06:40 The curator ordered: Probe it in detail. "We must be doing something very suboptimal somewhere"
- 12-22 08:20 Found: The checker does the same work again and again. Four small patches cut it from 603M to 130M steps with the same answers.
- 12-22 11:11 The curator ordered: A report and a page that explain what the checker does. "I don't understand why the checker is recomputing so many positions."
- 12-22 11:14 Found: The equals sign had 118 declarations. At each use the checker compared them all in pairs, about 27,600 times. Then it forgot the answers. The page was ready at 11:42.
- 12-23 09:43 The curator asked: Why is a type check not one look into a table, in constant time? The cost was not exponential. It grew with the square of the declarations, and answers were kept only in part. The coordinator named sections 4, 6 and 9 of the page. "why a type check isn't a path dependent hash with constant time complexity"
- 12-23 09:45 The curator's idea: Keeping answers is the key to speed. The next probe proved it for the compile of RationalTest. "Memoization and [hashmaps] are key to performance, right? ;-)"
- 12-23 09:51 Happened: The repair landed. Checking the library took 152 seconds in place of 450, one run each.

Reports: [The page, How the checker works](https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm); [The probe of its growth](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/checker-library-growth/REPORT.md); [The report behind the page](https://github.com/palimondo/fortress/blob/main/explorations/reviews/checker-explained-2026-12-22.md).

Workers: Probe the checker's slowdown (`a8f0e20a05`, 12-22 06:41); Explainer on what the checker does (`a7721c3f59`, 12-22 11:12, [7dbcc3d76a](https://github.com/palimondo/fortress/commit/7dbcc3d76a)).

<a id="checker-second"></a>

#### The checker in under a second

The analysis is ready for the curator. The optimization starts after the curator has read it.

- **Open, waits for the curator: Read why RationalTest compiles slowly, then the optimization starts** The proposal: build the small change, and design and try the large one. Probably two rungs. Where: The coordinator's message of 10:36.
- **Open, waits for the coordinator: The analysis of RationalTest's compile has not reached the plan** The plan still says that the probe will run, and the boot note that it is at work. The report lies on the probe's own branch, not on main, and the index has no line for it. A planner would not find the result. Where: Only in chat and on the branch.
- **Open, waits for the curator: One second for the checker, as a decision of the curator's?** The candidate: the checker's own work on any program of the suites takes under a second. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), [principle](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md) candidates.
- **Open, waits for an event: A stress suite for the compiler's speed** Nobody designs it before the curator asks. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), parked.

- 12-23 08:49 The curator asked: What is the program that took 108 of its 120 seconds? RationalTest, by Guy Steele, July 2008, unchanged. Only the compile is slow. "Is it team's or revival's?"
- 12-23 09:04 The curator ordered: A probe in two steps: the analysis with a report, then the optimization. "I'm curious and think it should drive a [rung]"
- 12-23 09:04 The curator corrected: Nobody had told the curator that a program stood so near the limit. Such a program now comes to the curator as a point of its own. "Such extreme case sitting outside and nobody tells me about that?!?"
- 12-23 09:08 The curator asked: Do the 82 equals signs cause it, or the numerals' conversions? The numerals. The 82 have no part in it. "Trace its runtime before and after"
- 12-23 09:20 The curator decided: The target: under a second. The degenerate case, the library with the 82, must confirm the gain once. "Checker should be able to handle this in under a second!"
- 12-23 09:20 The curator's idea: Some day a separate stress suite for the compiler, in place of the 120 seconds. "Otherwise we might end up with Swift compiler's slow reputation"
- 12-23 10:36 Found: The compile now takes 34 seconds, 26 of them the checker. It asks 3,030 questions, and only 71 differ. One small change takes up to 20 % off. Keeping each answer takes up to 80 %. Under a second needs several changes.

Reports: [The analysis, its first half page is for the curator](https://github.com/palimondo/fortress/blob/probe/rational-compile/explorations/perf-probes/rational-compile/REPORT.md); [The target in the plan](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).

Workers: Probe: why RationalTest compiles so slowly (`a2b7e3d7a2`, 12-23 09:05, [5d0a593bc3](https://github.com/palimondo/fortress/commit/5d0a593bc3)).

<a id="debt"></a>

#### The compiler's technical debt

Four reviews and one ranked list are on file. Nothing is planned from them yet.

- **Open, waits for the curator: When does the clean-up of the compiler come?** It is part of the first of the planner's fourteen points. Where: [Notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 1; [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).
- **Open, waits for the coordinator: The checker accepts a wrong program** A small repair is on the list, with seven other gaps that have no test in the gate yet. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), the technical debt.
- **Open, waits for the coordinator: Two design probes before their rungs** One on what an expression leaves on the stack, one on the short names of generated classes. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), the technical debt.

- 12-22 07:18 The curator ordered: Before batches, review the code's quality and design, and bring what is spread over many places to one. "so that we have a lever where we will apply the optimization work"
- 12-22 07:33 Found: Three reviews found one pattern. A phase works something out, does not write it down, and a later phase has to find it again. The code generator searches in a dozen places for the declaration that the checker had chosen.
- 12-22 07:40 Found: The first array of each new length makes 83 classes and takes over a tenth of a second. Batch 43 has since halved the time.
- 12-22 07:54 The coordinator put to the curator: One ranked list of 22 items. It proposes a fixed batch of 18 rungs, or a core of 13.
- 12-22 08:09 Found: Eight new gaps went into the ledger. The worst: the compiled checker can accept a wrong program, since it looks a type up by its bare name.
- 12-22 15:24 The coordinator promised: Design probes for three rungs of the list. One ran, for the caches. Two wait for their batch.

Reports: [The ranked list](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/RANKED.md); [The checker](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/checker.md); [The code generator](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/codegen.md); [The run time and the class loader](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/runtime.md); [The phases](https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/phases.md).

Workers: Technical debt: the checker (`a020db550f`, 12-22 07:19, [2764d14097](https://github.com/palimondo/fortress/commit/2764d14097), [1651b7e4e1](https://github.com/palimondo/fortress/commit/1651b7e4e1)); Technical debt: code generator (`a4fc41bc9d`, 12-22 07:19, [493d964302](https://github.com/palimondo/fortress/commit/493d964302)); Technical debt: run time and loader (`afe35e2ec6`, 12-22 07:19, [cd7ab29a49](https://github.com/palimondo/fortress/commit/cd7ab29a49)); Technical debt: phases and driver (`abd28149d2`, 12-22 07:19, [ffe5c91757](https://github.com/palimondo/fortress/commit/ffe5c91757)); Merge the four debt reviews (`a847a145d0`, 12-22 07:40, [2362245a6e](https://github.com/palimondo/fortress/commit/2362245a6e)); Record the reviews' defects and corrections (`a4d32f7c75`, 12-22 07:40, [c662d11521](https://github.com/palimondo/fortress/commit/c662d11521)).

<a id="benchmarks"></a>

#### The benchmark suite and the road to speed

The curator designs it with the coordinator, between batches. It is due, and not begun.

- **Open, waits for the curator: Design the benchmark suite together** The road to speed waits for it, and three principle candidates with it. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md); [held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).
- **Open, waits for the curator: What does fast mean?** Which Java program is the yardstick: the careful plain one, as today, or the fastest that keeps the checks. Where: Review queue, item [524](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L449-L454).

- 12-20 09:50 The curator decided: The two candidates on micro-benchmarks and on a designed suite are right, but wait for the design. "Between the batches we will design it"
- 12-22 07:06 The curator decided: Workers do not let it grow by themselves. "I am not letting it grow in an ad hoc fashion by workers"
- 12-22 18:51 The curator asked: Why no road to speed in the proposal for the next batch? It comes after the suite, by the curator's word of 16:33. "No speed roadmap?!?"

Reports: [The method study it starts from](https://github.com/palimondo/fortress/blob/main/explorations/reviews/jvm-benchmarking-method-2026-12-14.md); [Where it is parked](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).

<a id="unboxed"></a>

#### Numbers without boxes

The design is done and fits every number type of the specification. Two questions should be settled before its rungs.

- **Open, waits for the coordinator: The question on two tasks that write one array element was never filed** The plan itself says that this question has no item in the review queue. The worker's text for it is ready and lies only in the scratchpad. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md) names the gap; the text is in the scratchpad, repr-types/A4-item-draft.md.
- **Open, waits for the curator: Is an array's length part of its class when only the running program knows it?** Hard to undo later. The coordinator would keep it for now and probe the other way first. Where: [Notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 10.
- **Open, waits for the curator: Does the flat program keep one parameter vector or take nine matrices?** No default is on record. Where: Review queue, item [626](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L348-L350).

- 12-22 07:06 The curator asked: Was that design not done already? It was, from 12 to 14 December. Only a comparison with all number types was left. "Wasn't it already done?"
- 12-22 11:27 Found: The design holds against all types. Nine faults in its documents were corrected, among them an unsigned byte of 200 that would have read as minus 56.
- 12-22 11:42 Found: It also holds for covariant types. Today a list of dogs passed as a list of animals dies when it is called, or takes the wrong branch in silence.
- 12-22 11:25 Found: The worker wrote a question for the curator that no list holds: what a program sees when two tasks write one large array element at once.

Reports: [The order of the rungs](https://github.com/palimondo/fortress/blob/main/explorations/representation-design/00-rungs.md); [Checked against every number type](https://github.com/palimondo/fortress/blob/main/explorations/reviews/representation-design-types-2026-12-22.md); [What covariant types need](https://github.com/palimondo/fortress/blob/main/explorations/representation-design/05-variance.md).

Workers: Representation design against all types (`a73475ea1d`, 12-22 11:04, [87eb9ce3fe](https://github.com/palimondo/fortress/commit/87eb9ce3fe)); Design note on covariant static parameters (`ab4135608c`, 12-22 11:05, [a3d479c0db](https://github.com/palimondo/fortress/commit/a3d479c0db)).

<a id="never-written"></a>

#### Reading an array element that was never written

Open since 15 December. All array storage will rest on the answer.

- **Open, waits for the curator: What does reading a never-written array element give?** The coordinator would bring it in full when the curator says next. The curator never did, since other things came first. Where: Review queue, item [675](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L352-L363).

- 12-22 11:14 The coordinator put to the curator: The coordinator put it first of seven questions. Its default: zero where the type has a zero, else an error. The curator had objected to the error.
- 12-22 11:27 Found: New evidence: as worded, whole numbers of any size and fractions would raise the error only because of how they are stored.

Workers: Rank the consequential open questions (`ac536d37d9`, 12-22 11:12).

### The language

<a id="numeral"></a>

#### A number written beside a value

Decided and built: it takes the value's type. One small case is open, and there the curator was told the opposite of what landed.

- **Open, waits for the curator: Is n SEQV 7 true or false for a ZZ64 of 7?** SEQV asks whether two values are the very same. Landed: false, because the 7 stands alone as a ZZ32. The curator was told true. A tested patch for true exists. It also changes what a program's own function over two values of any type receives. Where: Review queue, item [713](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L263-L269); not that the curator was told otherwise.

- 12-22 11:54 The curator corrected: In n = 7 for a ZZ64 n, the 7 must be a ZZ64. The default type is only for a declaration without a type. Find out how this went wrong. "they must always take the left side's type to avoid unnecessary work"
- 12-22 12:02 The curator corrected: There is no tie to break. The coordinator had defended what workers landed. "coercion comes into play only if there is a need for it"
- 12-22 13:59 Found: The curator's rule of 10 November was confirmed. Agents had worded it otherwise. Wrong answers existed: f = 0.1 was false for an RR32 of 0.1.
- 12-22 14:11 The coordinator put to the curator: The coordinator asked the curator to approve the rule, first in a long text, then in a short one.
- 12-22 18:51 The curator asked: Did the curator's decisions cause this, or did workers depart from them? The rule was right each time. A record writer had put a review's rule into three decisions. The coordinator had asked for something given three times. "Did my positions cause this, or did the workers deviate?"
- 12-22 19:28 The curator ordered: Show the new wording and what follows from it before any sign-off. "I cannot sign off unless I understand we are aligned."
- 12-22 20:05 The curator decided: The wording and its three readings are right. "I fully embrace this."
- 12-23 02:50 The curator decided: In a power, the exponent keeps its own type: 10^n stays as it was. Only a value that the function takes as the same type counts as a partner. "2 sounds better."
- 12-23 02:51 Found: The curator asked to close two leftovers in the same probe. For the first, n SEQV 7, the coordinator told the curator that the new rule makes it true. Batch 43 landed it as false, and the review queue's default was turned to false on 23 December. The curator was not told.
- 12-23 09:51 Happened: The rule landed with batch 43. It also says which value counts when there are several: the one on the left.

Reports: [The rule, P-173](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md); [How it went wrong](https://github.com/palimondo/fortress/blob/main/explorations/reviews/numerals-beside-typed-values-2026-12-22.md); [The probe that built it](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/generic-equals/REPORT.md); [The open case](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L263-L269).

Workers: How numerals beside typed values went wrong (`a74be2e53a`, 12-22 11:55, [909b881f22](https://github.com/palimondo/fortress/commit/909b881f22)); Check why `n = 7` picks the mixed one (`ab58b0e234`, 12-22 12:02); Draft the ask for item 712 (`a024d68c21`, 12-22 14:05); Draft the shorter numeral question (`a662d08328`, 12-22 18:07); Trace how the numeral rule went wrong (`af333956bb`, 12-22 18:52); Correct the numeral positions to the curator's rule (`abc678989e`, 12-22 19:06, [ebbbac5b2f](https://github.com/palimondo/fortress/commit/ebbbac5b2f), [93323e73e0](https://github.com/palimondo/fortress/commit/93323e73e0)); Probe the numeral rule and the generic equals (`ae0c47e367`, 12-22 20:58, [b32d07d27a](https://github.com/palimondo/fortress/commit/b32d07d27a)); Record the curator's decisions and the probes' debts (`abde42040f`, 12-22 21:31, [a4f76e4627](https://github.com/palimondo/fortress/commit/a4f76e4627), [58b58927ca](https://github.com/palimondo/fortress/commit/58b58927ca)); Work out the power's numeral question (`a915ccb426`, 12-23 02:03); Record what the numeral probe found (`a4db95d519`, 12-23 02:03, [75a28c0a3c](https://github.com/palimondo/fortress/commit/75a28c0a3c)).

<a id="equals"></a>

#### One equals sign for all numbers

Decided and built. One question is left, and it now has a wrong answer behind it.

- **Open, waits for the curator: What does the equals sign answer where no type takes both sides?** Two cases, one answer: a ZZ64 3 beside an RR64 3.0, and the zero in generic code. Compare by value, answer false as today, or refuse. By value repairs both and changes the words of the curator's decision. A patch of 51 lines exists. Where: Review queue, item [714](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L271-L315).
- **Open, waits for an event: Numbers in a variable of type Any still differ between the two paths** It ends when walk runs the checker, after the move to one library. The curator accepted it. Where: The decision [P-209](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md).

- 12-22 20:05 The curator asked: Why would the numeral rule remove the 82 equals signs between two number types? It does not. The coordinator had tied two separate things together. "why would that imply that the 82 equals need to leave library?"
- 12-22 20:22 The curator decided: One general equals sign, and the 82 go. It then works like plus: each type's own, and a conversion. "Option 1 is correct."
- 12-22 20:22 The curator asked: Does a coercion turn the smaller type into the larger by the coerce method, and what does the specification say? Yes. The wider type declares it, and it is chosen before the program runs. "how does [the] specification ... define coercion?"
- 12-22 20:22 The curator decided: Both ways to run a program must give the same answer. One exception is left until walk runs the checker. "compile library and interpreter must give the same answer"
- 12-22 20:46 The curator ordered: Before the probe, find out why a worker had added the 82. "We need to understand it."
- 12-22 20:58 Found: A planner had added them in November, after a change had made mixed comparisons false in silence. The curator was told only half of it then.
- 12-23 02:05 Found: The November trouble does not come back, and both paths agree.
- 12-23 09:51 Found: It landed, and one thing got worse. Compiled, b = 0 can be false for a zero inside generic code. A program for the greatest common divisor then stops with a division by zero, while walk gives 6. No program of the tree is hit.

Reports: [The probe](https://github.com/palimondo/fortress/blob/main/explorations/perf-probes/generic-equals/REPORT.md); [The review of the wrong answer, section 2](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-43-review.md); [The question](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L271-L315).

Workers: Check why the 82 mixed equals exist (`a197a39cdb`, 12-22 20:05); Ground the coercion explanation in its sources (`aba0c068ca`, 12-22 20:23); Dig why the mixed equals were added (`afd1b48e54`, 12-22 20:46).

<a id="small-ints"></a>

#### Small integers and RR64

Settled by research. One decision of the curator's was withdrawn, and the curator saw the words.


- 12-19 19:14 Found: The team's texts leave open whether 8- and 16-bit integers turn into floating point.
- 12-20 09:50 The curator corrected: The coordinator had named other question numbers than before. "you are confusing me there"
- 12-20 10:07 The curator ordered: This is a chain of conversions that the curator's decisions already settle. Research it, have it reviewed, and let the default stand. "investigate that thoroughly with a worker"
- 12-20 11:02 Found: The small types turn into RR64 only. An NN32 does so only when the program writes it. That withdrew an older decision, and the curator saw the old and the new words at 19:23. It landed with run 4.

Reports: [The research](https://github.com/palimondo/fortress/blob/main/explorations/reviews/items-21-281-2026-12-20.md); [The first check of the sources](https://github.com/palimondo/fortress/blob/main/explorations/reviews/small-types-float-coercions-2026-12-19.md).

Workers: Sources check of the small types' coercions (`aaf56bd193`, 12-19 18:51, [fefb2706c6](https://github.com/palimondo/fortress/commit/fefb2706c6)); Research items 21 and 281 (`aba30036c3`, 12-20 10:08, [3f9126492d](https://github.com/palimondo/fortress/commit/3f9126492d), [e143d45f00](https://github.com/palimondo/fortress/commit/e143d45f00)); Record the research decisions (`ad82f8195b`, 12-20 19:00, [83de0a73fd](https://github.com/palimondo/fortress/commit/83de0a73fd), [4a266079c3](https://github.com/palimondo/fortress/commit/4a266079c3)).

<a id="own-types"></a>

#### The same means for a program's own types

A rule was written, reworded twice and taken out again. Two questions are left in the review queue.

- **Open, waits for the curator: Is 3 + 4 a 7 for a program's own type too?** Default: yes, as if written so. That changes a decision of the curator's. The repair of the false answer waits for it, and the first rung of the unboxed numbers. Where: Review queue, item [711](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L254-L261); [notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 7.
- **Open, waits for the curator: Do the library's integers open to a program's own?** Default: no, they stay closed. The library's lists get a last case for any other integer. Where: Review queue, item [710](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L247-L252); [notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 13.
- **Open, waits for the coordinator: The history behind the closed integers lies only in the scratchpad** One report explains why the integers were closed and when. The other holds the curator's words on it. The decisions name neither. Where: Scratchpad: p208-context.md, p208-words.md.

- 12-22 12:04 The curator ordered: How many special cases favour the library's own types? Whatever the library can do, a program's types must be able to do. "That is the whole premise of a small language."
- 12-22 12:14 The curator corrected: The coordinator sounded dogmatic. It softened the rule. "You start to sound dogmatic where I meant to be pragmatic."
- 12-22 12:23 The curator corrected: That was not the meaning either. A copy reworded it as a hard rule. "P208 isn't what I meant."
- 12-22 12:51 Found: 47 places name a library type. 20 are necessary, 15 are special cases, 12 are leftovers. A program's own ZZ128 fails in sums and as an exponent. Compiled, 3 + 4 compared with it is false in silence.
- 12-22 15:38 The curator corrected: The curator does not sign the rule. The coordinator had reasoned from part of the history. Workers must recover the rest. "I'm not sure like we even need this written down as a position."
- 12-22 15:49 Found: The history showed why the integers are closed to nine types: the operators between an array and a number. Nobody needs them opened.
- 12-22 15:55 The curator decided: The rule goes. One real fault stays, the false 3 + 4. "I think we should be more pragmatic?"

Reports: [The 47 places that name a library type](https://github.com/palimondo/fortress/blob/main/explorations/reviews/library-special-cases-2026-12-22.md); [A program's own ZZ128, tried](https://github.com/palimondo/fortress/tree/main/explorations/perf-probes/user-zz128); [The first question](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L247-L252); [The second question](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L254-L261).

Workers: Special cases for library types in the compiler (`a17503bcce`, 12-22 12:05, [5ddb6faf80](https://github.com/palimondo/fortress/commit/5ddb6faf80)); Reason out what the curator meant by P-208 (`afd1bbcb10`, 12-22 12:23); Fetch the curator's words behind P-208 (`a40188ff77`, 12-22 15:38); Recover the design context behind P-208 (`abd5750ce1`, 12-22 15:38); Take P-208 out, correct items 710 and 711 (`aeee622c72`, 12-22 15:56, [57b52af253](https://github.com/palimondo/fortress/commit/57b52af253)).

<a id="binary-words"></a>

#### Binary words and the JVM

The design stands and nothing is impossible on the JVM. Its rung waits for a batch.

- **Open, waits for the curator: Do narrow and widen exist at every width or at none?** The default, none, would undo two of the curator's decisions. Where: Review queue, item [677](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L212-L217).

- 12-20 10:12 The curator asked: Does the specification promise things there that the JVM cannot do? "is it possible that the [Fortress] specification in the binary section is making promises that are impossible to fulfill"
- 12-20 11:02 Found: Up to 64 bits every operation has a safe form in Java. Wider words and flat arrays of small values are the limits, and the design meets both.

Reports: [The research](https://github.com/palimondo/fortress/blob/main/explorations/reviews/items-680-699-2026-12-20.md).

Workers: Research items 680 and 699, and the JVM question (`a6ce9e3204`, ).

<a id="own-names"></a>

#### Names that the library takes

A new library name can break a program. The rule for it needs the curator's word. The search of the team's code comes first.

- **Open, waits for the curator: May a program use a name that the library also has?** The coordinator would let the program's own name win. That goes past the specification for two of three cases. Where: [Notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 3; [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).
- **Open, waits for the coordinator: Search the team's code for locals that hide a library name** It must come before the question above. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md); [notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), point 3.
- **Open, waits for the coordinator: A program's own type named Character crashes** Its repair is known and drafted. Where: [Notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md), the drafted rung M.

- 12-22 22:39 The curator asked: What do two lines of the landing message mean? They were too short to understand. "???"
- 12-22 22:43 Found: Only local variables and parameters clash, and most of the names are the team's. Older short names such as even and shift block a local variable too.
- 12-23 02:50 The curator ordered: Take the article out of the debug text and make the code simpler. Someone of the team had written it in 2008. Done at 03:44. "Strike it and simplify the code instead."
- 12-23 02:55 Found: The curator asked for the curator's own earlier words on blocked names. None were found by a search for words. But a program's own type named Character still crashes when compiled, because the compiler knows five types by their bare names.

Reports: [The planner's text, point 3](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md).

Workers: Ground the reserved names and the article (`a6edaf37b9`, 12-22 22:39); Find the curator's words on names and types (`a08fbdeec2`, 12-23 02:50); Strike the article from the debug form (`ab845e1da9`, 12-23 02:51).

<a id="settled"></a>

#### Questions that research settled

They stand unless the curator stops them. Four small ones need the curator's word.

- **Open, waits for the curator: Is the algebra of the library designed now, with Ring and Field, or does it wait?** Default: the design is written, its time chosen at the next planning. Where: Review queue, item [690](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L417-L422).
- **Open, waits for the curator: Drop Java's two shift signs and an error that nothing raises** Both belong to the old library and are needed only before it is deleted. Where: Review queue, items [663](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L198-L203) and [667](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L205-L210).
- **Open, waits for the curator: Is the wording of the rule on the old library's useful parts right?** The coordinator wrote it in December without the curator's yes. Where: Review queue, item [692](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L545-L550).
- **Open, waits for the coordinator: Strings by whole characters** A design and a probe come first. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).
- **Open, waits for the coordinator: A size condition is ignored at some calls** A plain defect. Since batch 43 it also happens between components. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md); the gap [ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md).
- **Open, waits for the coordinator: How the library's map orders its keys** Short research. No compiled program can use the map until then. Where: [PLAN](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md).

- 12-20 10:07 The curator ordered: Two questions on the type system must be answered from the team's papers, not by the curator. "you need to dig its history, context, what the team papers, type papers say about it"
- 12-20 11:02 Found: An object's own method may stand beside an inherited getter of the same name. One test was respelled in run 4.
- 12-20 22:35 Found: A string counts whole characters, not halves. The larger steps of size conditions stay parked.
- 12-20 22:35 Found: The useful parts of the old compiler library moved into the one library with run 4. Two of its parts should be dropped, and that needs the curator's word.
- 12-22 06:24 The coordinator promised: Designs for strings, covariant types and the algebra were to go beside run 4. The one on covariant types was written. The other two wait on the plan.
- 12-22 19:23 Found: A question on how the library's map orders its keys was marked for the curator. The team answered it in 2012, so it became research.

Reports: [Getters and methods of one name](https://github.com/palimondo/fortress/blob/main/explorations/reviews/items-707-708-2026-12-20.md); [Strings, size conditions, algebra](https://github.com/palimondo/fortress/blob/main/explorations/reviews/items-685-689-690-2026-12-20.md); [What the old compiler library still had](https://github.com/palimondo/fortress/blob/main/explorations/reviews/harvest-items-2026-12-20.md); [The algebra question](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L417-L422).

Workers: Research items 707 and 708 (`a631522e31`, 12-20 10:08); Research the prelude harvest items (`ac005c703c`, 12-20 19:22, [22a27a6ce3](https://github.com/palimondo/fortress/commit/22a27a6ce3), [f8823eb5f1](https://github.com/palimondo/fortress/commit/f8823eb5f1)); Research items 685, 689 and 690 (`ae7f6819c3`, 12-20 19:22, [22a27a6ce3](https://github.com/palimondo/fortress/commit/22a27a6ce3)); Probe the dispatch suite's C6 (`a089c5f37b`, 12-20 19:22, [6e4badb803](https://github.com/palimondo/fortress/commit/6e4badb803)); Record the queue items' research outcomes (`a953d8011e`, 12-20 20:27, [c91b8e6799](https://github.com/palimondo/fortress/commit/c91b8e6799), [a97d4e7e49](https://github.com/palimondo/fortress/commit/a97d4e7e49)).

<a id="pinning"></a>

#### Tests that hold a result fast

Settled from the curator's words of 14 December. Two tests stayed, one was trimmed, one went.

- **Open, waits for the curator: Must walk draw the same random numbers as the compiled path?** The test that compares them fails as expected. The default came from a worker, not from the curator. To the curator it smelled. Where: Review queue, item [660](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L442-L447).

- 12-20 09:50 The curator corrected: The candidate on benchmark programs with fixed values is refused as worded. Is run 3 doing the same? "This is the cargo cult practice that you have for pinning benchmarks."
- 12-20 19:04 Found: Run 3 had added four such tests, planned before the curator's no. Two held values that the code itself had once printed.
- 12-21 08:33 The curator corrected: The curator had never refused the comparison that they had designed with the coordinator. The no was to the coordinator's wording. "Of course I wanted this when we designed it together."
- 12-22 11:12 The curator ordered: The coordinator can settle this from the curator's words. It did, and closed the question. "Can you try?"

Reports: [What is left of it](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L442-L447).

Workers: Fetch curator's words on pinning (`a39a5fb873`, 12-21 08:34).

### How the coordinator works

<a id="copies"></a>

#### Sending a copy of the coordinator

The rule stands in the skill, in the wording that the curator approved. The curator judges it by conduct.

- **Open, waits for the talk on the tools: The script that warns at too much own reading** An offer without an answer. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December, the entry of 09:14.

- 12-22 06:40 The curator corrected: The coordinator had looked for itself and took over five minutes to answer. "You were supposed to delegate the work, as coordinator"
- 12-22 07:38 The curator asked: Where did the tokens go? About 125K of the coordinator's own reading belonged to workers. "Like, we need to curb this."
- 12-22 07:49 The curator decided: One rule in place of several, straight into the skill. "LGTM. Straight to skill, skip ceremony."
- 12-22 07:51 The curator corrected: A copy goes out before the coordinator researches something longer, and only the answer comes back. "I meant the fork as something you'd do before you go [and] research something longer yourself"
- 12-22 07:50 The coordinator put to the curator: The coordinator offered a script that warns at too much reading of its own, or calls for a check by a copy every ten messages. The curator did not answer.
- 12-22 10:38 The curator asked: Did it send a copy? No.
- 12-22 11:14 The curator asked: And for the last answer? One copy, for half of the work. "I think this would be a good example when you should have"
- 12-22 11:20 The curator ordered: Account for the context spent since the start. "you're papering over the source of waste"
- 12-22 11:34 The curator corrected: The coordinator had asked its copy what was avoidable, and counted the record itself as waste. What a copy saves is what stays behind in it. "what was the final answer from the worker versus how much tokens did that worker spend? That is the whole point."
- 12-22 12:17 The curator ordered: Show the rule before the compaction. The curator approved it on the page, and it landed word for word.
- 12-22 15:27 The curator corrected: No copy again, for a check that nobody needed. "See how much that habit cost you?"
- 12-22 16:28 The curator ordered: The start-up message tells the coordinator to use copies. It landed that evening. "so that I don't have to remind you"
- 12-23 03:00 The curator asked: Has it used copies? Eleven, beside thirteen workers.

Reports: [The rule in the skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/coordinator/SKILL.md); [The study of copies, 19 December](https://github.com/palimondo/fortress/blob/main/explorations/reviews/coordinator-fork-join-2026-12-19.md).

Workers: Account for the context spent since the boot (`ab070465c9`, 12-22 11:21); Fetch the curator's words on copies of the coordinator (`a8f199f535`, 12-22 11:35); Put the copy rule on the page of drafts (`a555228fac`, 12-22 12:18, [1341b7dac2](https://github.com/palimondo/fortress/commit/1341b7dac2)).

<a id="own-rules"></a>

#### Rules in the skill that the coordinator did not follow

The cases are collected for the process review. The question whether the skill or the model is at fault stands in no file.

- **Open, waits for the talk on the process: Does the coordinator repeat mistakes because of the skills or its training?** The question, and why its test was dropped, stand only in the chat. The held list has the cases, and the review queue asks when the skills get lighter. Where: Only in chat.
- **Open, waits for the talk on the process: The process review from the collected cases** The curator said on 22 December that these faults come up again there. Its start is a question in the review queue. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md); review queue, items [702](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L566-L571) and [704](https://github.com/palimondo/fortress/blob/56c220e51f/explorations/coordinator/review-queue.md?plain=1#L573-L578).

- 12-22 06:24 The coordinator promised: Make the coordinator's skill lighter for the new model, after run 4. It waits as a question in the review queue.
- 12-22 10:41 The curator corrected: The coordinator had filed the workers' results itself. "Were **you** doing this and not delegating it to them?!?"
- 12-22 10:45 The curator corrected: It twice said that the skills lack a rule that they hold. "I bet you a dollar this is already in skills."
- 12-22 10:49 The curator ordered: Write the case down for a later investigation, with what the coordinator had in its context. Eight cases are listed. "So these are failures of instruction following."
- 12-22 10:56 The curator's idea: Could hooks step in? The curator found the five ideas weak and left them to the process review. "I think these were weak suggestions."
- 12-22 15:40 The curator corrected: No page of text that says the coordinator did as told. "I now had to read a page of your text that told me that you did what I asked for."
- 12-22 15:43 The curator corrected: Look into the index before a worker is sent. "Did you fail to check the index before I pointed it out to you?"
- 12-22 15:46 The curator asked: Does the coordinator repeat its mistakes because of the skills or because of its training? The curator asked for a parallel job to find out. The coordinator could not say. "Is this instruction following caused by my skills prompts, or is this how you were reinforcement learning trained?"
- 12-22 15:50 The curator's worry: Too many tests for a limited budget. The planned replay of eight mistakes was dropped. "I'm not on unlimited Anthropic budget."
- 12-22 16:04 The curator corrected: The curator was not convinced by the hook either, and the size of the skill is not the point. "I'm not sold on that hook design either."
- 12-23 03:45 The curator asked: Are all needed parts of the skill loaded? One was missing. "You have all the necessary skill parts loaded already, right???"
- 12-23 03:53 The curator corrected: A new rule is not needed where the old one was not followed. "This is just your lack of attention"

Reports: [The held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).

Workers: Define the study of the repeated faults (`a4c0d17dc0`, 12-22 15:46); Smallest hook against the repeated faults (`aae8d574c6`, 12-22 15:51).

<a id="asking"></a>

#### What comes to the curator, and when

Research settles what evidence can settle. What matters comes to the curator before its default lands. Both stand in the skill.

- **Open, waits for the coordinator: Bring the questions of the queue, one at a time** The curator asked for it on 22 December. The seven of that day stand under the topics here: array elements, the next batch, array length, narrow and widen, what fast means, the flat program, the algebra. Where: Review queue; [notes for batch 44](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-44-notes.md).

- 12-20 10:07 The curator corrected: The coordinator had again turned research into questions that the curator lacks the context for. "it should land on defaults unless I intervene in time to stop it because I see some red flag"
- 12-22 11:11 The curator ordered: There are more important questions in the queue than the one that the coordinator had brought. "You should do those as well."
- 12-22 11:11 The curator corrected: A default is no excuse. Push for the curator's attention where a decision matters, without blocking the work. "It is called common sense and judgment, which you usually lack."
- 12-22 11:14 The coordinator put to the curator: Seven questions were listed by weight. Since then the curator answered two others, on numerals and on powers. None of the seven was put in full.
- 12-22 11:27 The coordinator put to the curator: Drafts for the skill came as many small rules. The curator found them too much on the page, and they were cut down to two.
- 12-22 13:43 The curator decided: The curator approved both. "You have my yes for the two wordings of 201 and 202."
- 12-22 16:33 The curator ordered: Ask the questions of the review queue. "you need to ask me those review queue questions"

Reports: [The rule in the skill](https://github.com/palimondo/fortress/blob/main/.claude/skills/coordinator/SKILL.md); [The page of skill drafts](https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr).

Workers: Prune the proposals on the drafts page (`a5d8a8e0c1`, 12-22 12:31, [3396b59a59](https://github.com/palimondo/fortress/commit/3396b59a59)); Cold-read and land drafts 201 and 202 (`a0e6d728be`, 12-22 13:43, [bb72a64a18](https://github.com/palimondo/fortress/commit/bb72a64a18), [1751e0d378](https://github.com/palimondo/fortress/commit/1751e0d378)).

<a id="reading-back"></a>

#### Reading back, and the wall of text

The study is done. Its four decisions wait for a talk. The curator's sign counts already.

- **Open, waits for the talk on the tools: Four decisions on how the coordinator answers while the curator reads back** How each kind of point is answered, whether a small program marks the quotes, what follows when an explanation fails twice, and what may start meanwhile. Where: The study, first page; [held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).
- **Open, waits for the curator: The skill's words for the wall of text** The name, the sign and what the rule lacks. The exact words come after the talk. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December.

- 12-23 07:28 The curator corrected: The coordinator had not seen that the curator was reading back and quoting older passages. It had answered each quote with a page. "don't recognize the pattern of my work here"
- 12-23 08:10 The curator's idea: Three signs could switch a mode on, and how far back a quote lies could show it. The coordinator reads the signs as: hold until the curator says that the curator is done. "wall text spiral 🧱📚🌀"
- 12-23 08:22 The curator ordered: Find what was said about it since August. The name had been cut from the skill in October. "It's one of the earliest *failure mode* of mine we tried to encode into coordinator skill"
- 12-23 08:46 The curator corrected: How it starts: one long answer, read part by part, and each part draws another page. "which multiplies and spirals out of control"
- 12-23 08:46 The curator's idea: A study of the worst sessions, to find more than one remedy. "one size countermeasure does not fit all cases"
- 12-23 08:59 The curator decided: Yes, with samples from October and December.
- 12-23 09:34 Found: There are two spirals: reading back, and going round one thing that the curator cannot follow. Silence on every point fits one point in five. The rule by distance would be wrong for 73 of 83 messages.

Reports: [The study](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/text-spirals-2026-12-23/REPORT.md).

Workers: Scout: the curator's wall of text spiral (`aac10f24f6`, 12-23 08:22); Study: how the text spirals arise and end (`a83c8a9012`, 12-23 09:00).

<a id="quotes"></a>

#### A program that finds the curator's quotes

Tried, not installed. The curator wants to talk about the tools first.

- **Open, waits for the talk on the tools: Whether the hook is built** One thing must be tried first: whether it runs for a message that the curator sends while the coordinator works. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December.

- 12-23 07:56 The curator's idea: A hook finds a quote in the transcript and adds what stood around it. The trial found 17 of 18 quotes. "saving on agentic turns and reasoning tokens"
- 12-23 08:15 The curator ordered: It stays silent at a close quote. "No need to bloat the [transcript] with needless metadata."
- 12-23 08:56 The curator ordered: It should run on Linux, the Mac and Windows, and cope with inexact dictated quotes. Python alone is enough. "I don't want to wall them off"
- 12-23 09:23 The curator asked: The test had made words wrong at random. But autocorrect and dictation give correct words that change the meaning. The coordinator's first rate was too rosy. "produce grammatically correct words, but silently [corrupts] intended meaning"
- 12-23 09:27 The curator corrected: A list of misheard word pairs is naive and wastes tokens. Three pairs come back often, the rest at most once. "Measure and cut the waste if data supports my suspicion"
- 12-23 09:30 The curator decided: Keep the three, and add none without a count. "discourage extending the list without strong data evidence"

Reports: [The study, section 4](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/text-spirals-2026-12-23/REPORT.md).

Workers: Check the hook for user messages (`aa3675fec3`, 12-23 07:58).

<a id="partner"></a>

#### A partner in design, not an echo

Said on 22 December. The rule for it waits for the curator's yes on the page.

- **Open, waits for the curator: Five drafts for the coordinator's skill** An answer no longer than the message asks for. A partner in design. A yes to a decision rests on its meaning in plain words. The curator's words in a history count over the entry's text. Only what is the curator's to decide reaches the curator. Where: The [page of skill drafts](https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr), changes 210 to 214.

- 12-22 15:38 The curator ordered: Argue from the full context, and do not just take everything back. "I need you to be a partner in the design discussion."
- 12-22 16:27 The curator's worry: The session felt aimless: four questions in two hours, and none led to a next step. "This feels aimless."

Reports: [The page of skill drafts](https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr).

<a id="promises"></a>

#### Promises that stand in no file

A copy found nine on 23 December. They were written down. This inventory is the larger check.

- **Open, waits for the talk on the tools: Make the check for promises a habit** The study's advice: a copy every few turns, and a fresh Sonnet reader before a compaction or after a landing. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December.

- 12-23 09:14 The curator ordered: A copy goes through the conversation for promises that came to nothing. It found nine. "anything you promised and did not yet record"
- 12-23 09:14 The curator asked: Did the comparison of 19 December, a copy against Sonnet and Haiku, reach a skill? It never did, though the coordinator had said that it waits on a list. "not sure whether that landed in skill already"
- 12-23 13:15 The curator ordered: An inventory of the topics since batch 42's run 2, with what is open, decided and corrected, tied to the probes and their reports. "I need to be sure things didn't get lost along the way."

Reports: [The comparison of a copy, Sonnet and Haiku](https://github.com/palimondo/fortress/blob/main/explorations/reviews/self-check-readers-2026-12-19.md); [The held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md).

Workers: Copy: promises not yet recorded (`a989975d5a`, 12-23 09:14); Copy: bring the held notes into the repository (`a5dc13291b`, 12-23 09:50); Chat inventory, slice 1 (12-19 to 12-20) (`a4d8b20419`, 12-23 13:16); Chat inventory, slice 2 (12-21) (`ac288d0adc`, 12-23 13:16); Chat inventory, slice 3 (12-22 morning) (`a6387123e0`, 12-23 13:16); Chat inventory, slice 4 (12-22 midday) (`a2899a042a`, 12-23 13:16); Chat inventory, slice 5 (12-22 afternoon) (`a048864a47`, 12-23 13:16); Chat inventory, slice 6 (12-22 evening) (`a467dc4db6`, 12-23 13:16); Chat inventory, slice 7 (12-23 03 to 04) (`a85ffd0d87`, 12-23 13:16); Chat inventory, slice 8 (12-23 04 to 07) (`a8f8533588`, 12-23 13:16); Chat inventory, slice 9 (12-23 07 to 13) (`a6f0c9a670`, 12-23 13:16).

<a id="principles"></a>

#### Principles for the workers

Six were accepted and stand in the decisions. One new candidate waits.


- 12-19 21:26 The coordinator put to the curator: Nine candidates came with the launch of run 3.
- 12-20 09:50 The curator decided: Six yes, one of them as a goal and one only for complex work. One no, and two on hold with the benchmark suite. "not everything needs a probe, but complex things needs probes"

Reports: [The decisions P-201 to P-206](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md).

Workers: Record the curator's principle decisions (`a31e77b476`, 12-20 09:51, [29b0caac07](https://github.com/palimondo/fortress/commit/29b0caac07), [4de1ba95bb](https://github.com/palimondo/fortress/commit/4de1ba95bb)).

<a id="quota"></a>

#### The week's quota, the reset and the compactions

Settled. The curator wants the quota used on good work until Friday.

- **Open, waits for the curator: A small change of a hook waits for the curator's yes** A worker session that is compacted can still be sent through the coordinator's start by the check at a turn's end. The change was left out on 22 December because it touches the check that watches the model. The boot note names it in five words, and no list explains it. Where: The [boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md)'s five words.

- 12-21 00:54 The curator asked: What made the usage jump? Nothing. It was two batch runs at the usual rate.
- 12-22 06:22 Found: A free weekly reset would expire on Friday.
- 12-22 06:34 The curator ordered: Use the tokens up with a good plan. "I want to make the best use of the free tokens to progress our project forward"
- 12-22 07:09 The curator corrected: The coordinator had advised to use the reset just before the normal one. "This idea does not portray you in the best light"
- 12-22 07:55 The curator ordered: Update the records. The curator wanted a clear start and then chose a compaction, because only this session can resume a run. "We close the batch run in this session."
- 12-22 13:43 The curator ordered: More compactions followed, each with a start-up check.
- 12-22 19:13 The coordinator put to the curator: One change of a hook was left out, since it touches the check that watches the model. The curator did not answer.
- 12-22 15:23 The curator corrected: A pasted usage screen is a note and asks for nothing. "it is my standard practice to note the spend in the transcript"

Workers: Rewrite the boot note before the compaction (`a5a2d7b8f8`, 12-22 12:18); Bring the boot note current for the compaction (`a664420b04`, 12-22 13:54); Write the next boot note in the scratchpad (`a8c1359245`, 12-22 16:27).

### The record, the app and the backup

<a id="index"></a>

#### The index and the scattered reports

Moved and reworded. The answer to the curator's question of the cause has not been told to the curator.

- **Open, waits for the curator: Who caused the scattered reports, the workers or the coordinator?** It was the coordinator's instructions, as the curator suspected. On 23 December at 07:31 the coordinator said only that the report answers the question. Where: The report's first page. No list says that the curator is owed it.
- **Open, waits for the coordinator: The index: the change that would help most is not built** The check at the coordinator's start should name studies with several new lines and ask for one. Today it asks for a line for each. The four smaller changes landed in the skills. Where: Only in the report, section 4.
- **Open, waits for the coordinator: The index clean-up: do the scripts that moved still run?** About 190 files moved. The worker did not check the scripts among them. An earlier move broke two. Where: Only in the report, section 5.

- 12-23 04:18 The curator corrected: Each probe had given the index a line. They should gather evidence for one report with one line. "this exploration has single index entry in the end"
- 12-23 04:18 The curator ordered: Search the index for more such groups. First the analysis, then the coordinator judges. "Do you understand the goal? Reflect back, wait for ack"
- 12-23 04:33 The curator ordered: And find out how the reports came to lie scattered: the workers, or the coordinator's instructions? "It's important side quest. A neglected part of record consolidation."
- 12-23 04:39 The curator ordered: Show its growth over time, and trace each jump to its cause. "it needs to be traced and attributed to root cause"
- 12-23 04:56 Found: The search in the index had shown the ten oldest matches, so new answers stayed hidden. It shows the newest first now.
- 12-23 05:29 Found: The index fell from 928 lines to 735. There was no lasting jump, only single studies with several workers.
- 12-23 07:02 Found: The cause, by count: of 242 lines for reports that only feed another, 226 go back to the coordinator. The workers did what they were told. The coordinator had read the rule before 59 of its last 63 breaches.

Reports: [Why the reports lay scattered](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/index-consolidation-2026-12-23/REPORT.md).

Workers: Which index lines belong together (`a781a13100`, 12-23 04:34, [d10fdc8f8f](https://github.com/palimondo/fortress/commit/d10fdc8f8f), [a9be245516](https://github.com/palimondo/fortress/commit/a9be245516)); Scout: briefs behind scattered reports, autumn (`a011bccead`, 12-23 04:34, [8325b03c80](https://github.com/palimondo/fortress/commit/8325b03c80), [120660db5e](https://github.com/palimondo/fortress/commit/120660db5e)); Scout: briefs behind scattered reports, winter (`a0612527be`, 12-23 04:34, [06cebbd7fb](https://github.com/palimondo/fortress/commit/06cebbd7fb), [2caffea9e6](https://github.com/palimondo/fortress/commit/2caffea9e6)); The index's growth over time and its spikes (`ac5bea9515`, 12-23 04:39, [e309db3452](https://github.com/palimondo/fortress/commit/e309db3452)); Consolidate the approved index groups (`a76558c014`, 12-23 04:54, [b941e4aae5](https://github.com/palimondo/fortress/commit/b941e4aae5), [d022f51df4](https://github.com/palimondo/fortress/commit/d022f51df4)); Closing report of the index study (`a3fa9a0629`, 12-23 06:28).

<a id="record-size"></a>

#### The record grows back

Five passes since October, and none kept it small. The proposal for the next pass has not reached the curator.

- **Open, waits for the curator: The next pass over the facts** Not the whole file. First the 64 facts that the decisions cite, then 45 from probes, then 55 that nobody cites. And a fact must be short when it is written. No plan and no list names the proposal. Where: Only in the report.
- **Open, waits for the talk on the process: The size of the repository** A point for the talk on the process. Where: [Held list](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/HELD.md), 23 December.

- 12-23 05:29 Found: The file of facts doubled in 19 days, from 433K to 865K characters. Two thirds of it are new entries, long from the start.
- 12-23 08:32 Found: The history of the main branch is 616 MB, the team's part 92 of it. Most of the rest are the record's history files and the specification's PDF.

Reports: [How the facts and decisions were consolidated](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/record-consolidations-2026-12-23/REPORT.md).

Workers: Report: how the record was consolidated (`a41bef52a4`, 12-23 04:55, [c64200977a](https://github.com/palimondo/fortress/commit/c64200977a), [e02a5ec911](https://github.com/palimondo/fortress/commit/e02a5ec911)).

<a id="backup"></a>

#### A month missing from the backup of the talks

The text was found. The cause was never looked for, and the promise to look fell out of the boot note.

- **Open, waits for the coordinator: Why did the backup of the talks drop a month?** Until this is known, it can happen again. The boot note carried the question until 22 December, 12:19. A rewrite lost it. Where: Nowhere since then.

- 12-20 18:10 Found: The coordinator's words from 7 November to 6 December were in neither the live file nor the backup. It would have the backup checked.
- 12-21 01:45 The curator corrected: The coordinator said that older runs are not on the disk, without a look into the backup, which holds them. "Gaslighting me?!"
- 12-21 08:14 The curator asked: Was it found? Only now the coordinator looked. It is in the backup's git history. Why the backup had dropped it was to be examined after the reset. "Did you find it?"

Reports: [Rules for a lost container](https://github.com/palimondo/fortress/blob/main/.claude/skills/cloud-container/references/container-loss.md).

<a id="skill-pages"></a>

#### The skills and the pages

The owed rules landed. Many items on the two pages are unread.

- **Open, waits for the coordinator: The Arrays page needs a new version** Some of its links point to files that have moved. Where: [Boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).
- **Open, waits for the curator: Read the pages when there is time** On the page of drafts 84 landed changes are marked as unread. On the workers' page the last five are new. None holds up work. Where: The [two pages](https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr); [boot note](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/BOOT.md).

- 12-22 11:11 The curator asked: Did the coordinator know that changes to its skill go on a page for the curator? It had read the method, and its message had not named the page. "I need you to answer honestly."
- 12-22 11:22 Happened: Rules of the last days landed after cold reads, and the pages were updated.
- 12-22 21:32 Happened: The workers' skill got five new rules from run 4.
- 12-23 10:13 Happened: Eleven points of 23 December landed. Seven more wait for the curator's yes or for the talks.

Reports: [The page of skill drafts](https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr); [The page of changes to the workers' skill](https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P).

Workers: Update the fortress-repo changes page (`a80ddaa1d9`, 12-19 21:18, [7eedfa977d](https://github.com/palimondo/fortress/commit/7eedfa977d), [47ec9dd496](https://github.com/palimondo/fortress/commit/47ec9dd496)); Update the fortress-repo changes page (`aa96b32a97`, 12-20 22:30, [1e472ef991](https://github.com/palimondo/fortress/commit/1e472ef991), [3b09f1be64](https://github.com/palimondo/fortress/commit/3b09f1be64)); Update the fortress-repo page again (`a3ffb7ee67`, 12-20 22:49, [23e5932c0f](https://github.com/palimondo/fortress/commit/23e5932c0f), [ed630e6a91](https://github.com/palimondo/fortress/commit/ed630e6a91)); Cold read of coordinator skill changes (`a917dabc60`, 12-22 11:10); Cold read of fortress-repo changes (`af497aee3b`, 12-22 11:10); Cold read of the coordinator drafts (`a57b0cbdf8`, 12-22 11:16); Update the fortress-repo changes page (`a84933abce`, 12-22 11:16, [70dee1efdb](https://github.com/palimondo/fortress/commit/70dee1efdb)); Update the page of skill drafts (`a9d20af932`, 12-22 11:20, [8ca3511c67](https://github.com/palimondo/fortress/commit/8ca3511c67)); Update the page of fortress-repo changes (`a63f2fa705`, 12-22 19:12, [8cf7ce85d9](https://github.com/palimondo/fortress/commit/8cf7ce85d9)); Take the owed rules into the coordinator skill (`aa707d18e4`, 12-22 21:32, [698723963d](https://github.com/palimondo/fortress/commit/698723963d), [9bd7122833](https://github.com/palimondo/fortress/commit/9bd7122833)); Skill changes of 12-23, part A (`a8bf234e4e`, 12-23 09:56, [2449f33b68](https://github.com/palimondo/fortress/commit/2449f33b68), [2449545076](https://github.com/palimondo/fortress/commit/2449545076)).

<a id="phone"></a>

#### What the chat shows: the app, the voice, the dots

Faults of the app. Nothing of the project is lost by them.


- 12-22 11:41 The curator corrected: The stop button is easily hit. On 22 December it stopped a reply, and a copy at 20:23. "Because of your stupid Claude iOS UI?"
- 12-22 12:09 The curator asked: Can the coordinator see the talk with the voice? It can. That voice is a separate assistant, so orders should be typed or dictated in the chat. "Can you see the previous exchange with the voice mode?"
- 12-22 12:15 The curator asked: An answer had vanished from the screen. It was still on record. "Did I somehow accidentally erase it from the transcript"
- 12-22 12:33 The curator ordered: The new view shows only the word Running. The curator wants to see the tokens of each worker. The coordinator listed them. "I want to see some measure of work in progress."
- 12-23 08:34 The curator asked: Do the short labels on the tool calls come from a small model? The coordinator writes them itself. "Are these useful human readable labels/annotations for the tool calls part of the transcript"
- 12-22 11:54 The curator asked: What are the dots in the chat? Answers to a worker's report or to a check at a set time. No files are left lying. "do you have some garbage that you should take care of?"
- 12-23 07:53 The curator corrected: The coordinator had said one thing twice. "Echo? Echo!"

## How it was made

- Nine Sonnet readers each took one part of the visible chat. One Opus worker joined their points, read every message of the curator's itself, and checked each open point against git, PLAN, the review queue, the held list, the boot note, the decisions, the facts, the ledger, the skills and the reports.
- The script that prepared the chat marked 86 of the coordinator's messages as folded, that is, out of the curator's sight. For 42 of them that is wrong: they were the last text of their turn. Only status lines were folded. The readers' remarks on it are taken out of the data.
- "Found in no plan and no list" means that a search of those files by the subject's words found nothing. A line in other words can have been missed.
- What the curator read cannot be seen in the transcript. "Not heard" means that no message told it, or that the message came after 09:45 UTC on 2026-12-23, when the curator was soon away.
