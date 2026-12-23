<!-- How the climb batch workflow came to its shape, 2026-08-21 to 2026-12-23: what the curator asked for, in his words and in order, what the coordinator or a worker chose to build at each turning point, on what ground, whether the problem was solved, and which of his asks were not carried out. Report 01 of the study before the workflow's redesign. -->

# Words and choices: how the climb batch workflow came to its shape

## The answer

From the start, the curator asked for one thing: do the slow work once, do the rest side by side, and repeat nothing that did not change. He said it about the test suites on 21 August, about the climb on 17 September, about the builds on 2 October, and about the end of a batch on 23 December.

**On 17 September he got the first half of it.** Until that day each step of the climb ran alone and ended with all the tests. Eight steps took 8 hours 37 minutes, and nothing ran beside anything. Since then several steps run together, and the tests run once for all of them. The coordinator proposed this. The curator agreed, because it kept his rule that each change brings its test.

**The end of a batch stayed one long line.** The merge, the record, the tests and the landing run one after another. The coordinator wrote that line on 18 and 19 September, and no text says why the whole of it must be a line. For one place in it a reason is on file: two of the test suites empty the same folder, so they must not run at once. Two things were moved out of the line that month: a reviewer reads the merged change while the tests run, and one measurement runs behind the tests.

**The project's own notes named this line in September.** On 19 September the coordinator told him that the time of a batch sits there. It stood in a long message, and he answered that he could not absorb it. On 23 September a note said that the next saving "has to come from the tail". One small change came of it. After that I found no text that asks which parts of the line must wait for each other, until his message of 23 December, 03:21.

**Then the tests at the end grew.** Between 19 September and 14 December six checks were added to them, and one of the six was later struck. Each answered a real gap or measured the way to the switch-over. For some he was told the price, as it was on that day: "about 3 minutes". Nobody asked what a check would cost once its list was longer. To the first set, on 19 September, he said: "I am not reading this, but go."

**The longest check today is the interpreter's tests on the compiled path, called step 7.** On 23 November he said that it is part of the test suite and that it should grow until everything runs there. The step was rebuilt that night while he slept. A worker chose how it runs: one program after another, in each of the two libraries. The ground was the coordinator's brief, which asked for the fewest changes, and an older tool that already worked so. It took 8 minutes that night. The list then grew from 197 programs to 477, and the step to 59 minutes. The reviews after the batches gave the new number almost every time, but did not call it a problem. No message told him that the programs run one at a time until 23 December, 03:26.

**Three times his words were lost on the way into the workflow.**

- The copied caches. He raised it five times between 27 August and 30 September. He was told that it could not work. On 2 October he said how it could work, and it was built that night.
- The skeptic who builds everything again. On 29 September he said that a skeptic can read the worker's transcript instead. The rewrite of the same night told the skeptic to run the test on the old and on the new code. It was put right on 2 October, after he asked again.
- Whole test suites inside a step. The script forbade them from 19 September. The coordinator loosened that on 30 September and dropped it on 8 October. The ban came back on 22 December, when he noticed.

**The aims are his. Most of the forms are not.** His are: test first, one script that holds every stage, work saved as it goes, copied caches, the skeptic who repairs what it finds, four threads in the suites, one agent for each processor, a separate worker for the record, and step 7 as a growing part of the suite. The coordinator's or a worker's are: one test run for each batch, the order of the stages, the order of the tests, the checks added to the tests, two agents at a time (at first the tool's limit), and step 7 one program at a time.

**Not built, though he asked.** The full list is below. The two largest are a test run chosen by what changed (17 September) and suites that start from a filled cache (8 October). The first was studied and left. The second was measured, would have halved both suites, and was refused for a sound reason that he was not told.

## How to read the rest

**gate**
: Full run of the tests on the merged tree, before it lands.

**rung**
: One step of the climb: one change with its test, made by one worker.

**skeptic**
: Agent that checks a rung after its worker.

**gather**
: Stage that merges the rungs and brings the record up to date.

**step 7**
: Check of the gate that compiles and runs the interpreter's test programs on the compiled path.

Every quotation of the curator stands in `evidence/01/his-words.md` or, for his comments on pages, in `evidence/01/page-comments.md`, under the UTC time given here, with the coordinator's answer. The coordinator's longer passages stand in `evidence/01/coordinator-words.md`. A program copied the passages there out of the transcripts, and `evidence/01/transcript.py show TIME` prints a message whole. Here, a few plain slips of dictation are repaired in square brackets. A choice is cited by its commit. "Not found" means that a search of both sessions' messages, of the script's history and of the notes came up empty. Paths without a folder are under `explorations/coordinator/`.

Reports 02 to 07 hold the gate's own reasons, the other stages, the failures, the minutes, the changes held back, and the builds and caches. The source of each single rule is in `evidence/00-start/rules-of-the-workflow.md` and `evidence/00-start/rules-of-the-gate-and-builds.md`.

## The timeline

### 21 August: the test suites are made faster

- **The problem.** The suites ran for about 13 minutes after every change.
- **His words.** 17:52: "The tests are always running for quite long. Can't we improve the test suite runtime?" 19:27: "do the full optimization, all your suggested parts, not just first one".
- **The choice.** The coordinator split `testFast` into four parts and `testSystem` into four, each part with its own empty folder of caches (`e0f550094e`). The two suites stayed one after the other, because both empty the folder `ProjectFortress/test-caches`.
- **What came of it.** Solved for that day: the gate fell to about 7.5 minutes. `testSystem` itself gained nothing. This is the first place where two parts of the gate stand in a line, and the reason was real.

### 23 to 27 August: one worker after another, and builds repeated

- **His words.** 23 August, 10:30: "I feel like I'm waiting very long between we progress through the ladder." 27 August, 17:52: "Please tell me that all these workers are not rebuilding the Fortress … each time you send them to scribble away in their worktree… Right?"
- **The choice.** The steps ran strictly one after another, since all worked in one tree. The coordinator told him that the full test run after each step was "non-negotiable by design". On the builds it promised that workers would start from a copy.
- **What came of it.** Not solved. The copied build worked. The copied caches did not, because the name of each cache file depends on the folder's path. Nobody had measured the promise (`process-engineering/cache-sharing.md`, section 1).

### 17 September, morning: the climb that ran alone

- **What ran.** From 06:01 to 14:38, 36 agents climbed eight rungs, no two at the same time. The coordinator had written the script in the night (`94cbbb9f33`).
- **His words.** The evening before, 22:43: "we need to tighten the iteration loop". At 15:10: "What worries me is not the token uh, spent, but uh, the [wall] clock time."
- **The answer.** 15:12: "nothing ran in parallel". 15:38: "Our ladder script simply didn't use them ... That was our choice, not a limit of the mechanism." A worker measured it (`iteration-cost.md`): the gate, run again after each rung, was 130 of the 517 minutes. The same note looked at running the two suites at once and refused it: 29 seconds to gain, and folders that both use.

### 17 September, afternoon: the batch is designed

This is the largest turning point.

- **His words.** 15:27: "we have work trees and we have devised a technique for uh, reusing the cached library". 16:00: "can't we just run the tests for things that changed? … We do not need to rerun the whole test suite for stuff that we didn't touch". 16:50, on whether one gate for a batch breaks his rule: "So the reinterpretation as per batch is fully in line with this. I'm stressing the part where we should be writing tests first." 17:06, on searching for the guilty commit when the gate is red: "I think you are over engineering this part."
- **The choice.** The coordinator proposed one gate for several rungs, each rung in its own copy of the tree with its own skeptic (`batched-climb-plan.md`, `3f3f766a2`). An independent worker attacked the plan at his request.
- **What came of it.** The repeated gate was solved. Two of his points were not:
  - Tests chosen by what changed. A survey found that one suite could be left out when only the compiler's own library changed, for 147 seconds (`next-climb/worlds.md`). It recommended to keep both. Nothing of it was built.
  - The cached library. The plan's reviewer wrote that a copied cache is of no use in another folder, and at 16:26 the coordinator told him: "A worktree cannot be given a warm cache — at all." Nobody had tried to translate the names. A worker that he sent at 15:41 to look at the caches died within a minute. He was told that it was fine, then that it was dead, and it was not sent again.
- **A limit found on the way.** The tool that runs the workflow started at most two agents at once on this machine. The plan's reviewer read it in the documentation. So "side by side" meant two at a time from the first batch until 20 December.

### 17 to 19 September: the script holds every stage

- **The problem.** The coordinator had started the first small batch by hand and kept the merge, the review and the gate for itself. Then the container died, and work that stood only on its disk was lost.
- **His words.** 17 September, 19:33: "That was supposed to be step in the script, not a thing the coordinator session does." 18 September, 18:54: "we were doing a lot of sequential work and everything was taking super long". 19:05: "can we improve this design so that the workers are committing as they work". 19:14: "I want the workflow to be persisted in the repository".
- **The choice.** The coordinator put the merge, the review, the gate and the commit into the script, with each worker on its own branch (`aebca84cf8`, 18 September; `cb242a2d8c`, 19 September). It wrote these four stages one after another. It also wrote the order inside the gate: `testFast`, then `testSystem`, "Never both at once". For the rungs it wrote: "Do NOT run ant testFast or ant testSystem. The batch is gated once".
- **What came of it.** Solved. The machine stopped again the same evening, and the branches held the work. The line of stages was made here. A reason for the line as a whole: not found.

### 19 to 23 September: the gate grows, and the line is named

- **His words.** 19 September, 10:14, after the first batch: "are we growing the safety net as we progress through these ladders?" 12:50: "let's add a gate that will guard us. … it's few seconds that buys us security." 14:51: "this is a wall of text that I cannot absorb at this moment." 14:54: "I am not reading this, but go."
- **The choice.** The coordinator proposed and a reviewer amended (`process-decisions-review-1.md`). Built the same day (`a0fcf0a966`): the review runs beside the gate, the suites are pinned to one thread, the tests of `atomic` run at four threads, and the 85 programs that already compiled run again after every batch. That last check is the origin of step 7. He was told "about 3 minutes per batch" for it.
- **What he was told of the line.** 19 September, 13:11: "Of the 111 minutes with one agent running, 71 are the serial tail: gather, review, gate, commit. That is where the time is." The answer to it was the review beside the gate, about 15 minutes.
- **What the note on batch 3 said** (`climb-batch-3-cost.md`, section 6, 23 September): "The one-at-a-time tail is now the critical path", and "the next saving has to come from the tail, not from the queue". It was 105.6 of 398.7 minutes. What came of it: the judge of the review no longer waits for the gate (`9ed2a2109e`, his "Yes to both" of 24 September, 06:19). On 28 September, 09:25, he was told that the end of batch 7 "took two to three hours", as an estimate of the next landing and not as a problem.
- **What came of it.** The safety net was solved: a program that stops compiling now shows. The line lost one stage and kept the rest.

### 20 to 28 September: more checks, and the first quarrel with them

- **His words.** 20 September, 15:15, on counting the checker's errors at every gate: "haven't we done this already? Haven't we quantified this?" 23 September, 05:19, after that count had stopped a batch: "let's re-examine how, how we redesign the workflow so that we do not stall again in this way." 27 September, 07:08: "you can propose … but you cannot decide this on your own."
- **The choices.** The coordinator added the count (`7b93130a97`, 22 September). After his message it only reports (`a2b4809a52`). The measure of the distance to the switch-over came on 27 September (`d97e1f54a6`). It runs in the background behind the other tests, because it has its own folders. On 4 October, 20:27, he chose that the specification's examples join the gate.
- **What came of it.** The stops were solved. The distance measure shows that a check can stand beside the line when it shares no folder with it.

### 28 and 29 September: nothing twice

- **His words.** 28 September, 14:31, on 87 minutes of measures that the last gate had already taken: "Oh, that's no good. … Please, let's do that." 29 September, 08:43: "I don't understand why adding one missing failure test has to result in retesting the full gate." 18:09, on a suite that each rung ran three times: "When you are starting, it is green. Otherwise it would not have been committed. Why the fuck do we need to run it twice at the start?" 20:42: "if the skeptic wants to check whether the worker did follow the test first, They have their transcripts on disk and can check them."
- **The choices.** A rung takes the last gate's tables. A repair of tests or records alone does not run the gate again (`9caac07dac`). A rung no longer runs the interpreter's suite to learn what it prints.
- **What came of it.** Those three were solved. The fourth was turned round: the same night's rewrite (`3a4aabdd3b`) told the skeptic to run the test on the old and the new code, which takes two builds. The coordinator saw it on 2 October, at 19:25.
- **On work beside other work.** 29 September, 11:12: "I don't want to put in a general rule that would slow down progress". Probes may run side by side, he said, if we know what else ran.

### 30 September: whole suites come back into the rungs

- **What he was told.** 11:41: "at most one full run per code state in a rung, and only for rungs that change the checker or walk". He answered at 11:48: "Yes, start the script fixes".
- **The choice.** The coordinator's (`e32af006d7`).
- **What came of it.** Few used it. By the coordinator's count of 22 December, 160 workers and skeptics ran 3 whole suites before 8 October.

### 2 October: the skeptic builds nothing, and the caches are copied

- **His words.** 18:26: "I feel like you have expanded the scope of their responsibilities far beyond what I requested". 19:22: "no clean builds should be done in here". 19:27: "can't we devise some mechanical script that copies the cache and adjusts whatever has the path built in so that we do not have to rebuild it in each work tree … I want to eliminate all waste of this type. Where we are re-executing stuff for no reason."
- **The choice.** The mechanism is his. A worker built it that night: one build for each batch, copied to every rung in 2 to 3 seconds, with nothing built again (`fc81949e8`, `c5d3bd401a`). A skeptic no longer builds in order to check.
- **What came of it.** Solved for the rungs. 245 of 425 builds had been avoidable (`process-engineering/cache-sharing.md`). At 19:41 the coordinator told him why his words were lost: "none of your words ever reached POSITIONS", the list of his decisions. The gate was left out of the copying: it still builds the one library itself.

### 3 to 8 October: the study, and the suites at four threads

- **His words.** 3 October, 04:42: "we are trying to amortize the, the full build, right?" 10:59: "what if I dropped our existing workflow and we just always let either the … coordinator design an ultra code workflow and see where we get." 7 October, 04:18: "Why does fixing one small thing cost as much as the original work". 8 October, 15:53, on suites at one thread: "we basically activated a blind spot, which is super mega stupid."
- **The choices.** A study of tokens and builds (`process-engineering/`). The suites run at four threads (`7a12465684`), which undoes the pin of 19 September. The harness for single tests keeps its cache, 17.6 seconds down to 2.9.
- **What was measured and not built.** On the page about the tests he asked on 8 October, 15:34, whether warm caches can "speed up this thing". Measured the same evening: `testFast` from 8 min 42 s to 4 min 35 s, `testSystem` from 2 min 21 s to 1 min 11 s. The worker refused it, because after an edit of the library a test could run against the old library without a warning (`process-engineering/build-efficiency.md`, section 8.1). The ground is sound. The message of 19:55 told him of five decisions at their defaults and did not say that this was one.
- **What stayed open.** Whether a workflow designed anew for each batch should replace the script. The study's README still lists it as waiting for him.

### 8 October, evening: the redesign after batch 10

- **His words.** 20:51: "You need to optimize the, the batches to be run without excessive waste from the skeptic loop. … I recall just allowing Skeptic to, to fix the things that it discovers and then a judge just rules on on that fix". 21:41, to the offer that a reviewer on the stronger tier reads the design in his place: "2-4 yes."
- **The choice.** As he asked, and one thing more. The briefs no longer forbade a whole suite, and the skeptic could run one after its own fix (`e020159857`, `89b6f73e2f`, 23:38). The design lists this among the choices for the curator or the reviewer (`process-engineering/batch-redesign.md`, section 9, item 3). The reviewer let it stand. The morning's report to him did not name it.
- **What came of it.** The second round was solved: it fell from about a quarter of a batch's tokens to about a twentieth (`process-engineering/README.md`). A new repeat was made. By the coordinator's count, 521 workers and skeptics ran 505 whole suites from then until 22 December.

### 14 to 21 October: the machine is not kept idle

- **His words.** 16 October, 07:39, on a compiler that starts anew for each program: "Everything gets redone over and over and over again". 10:39: "it's a very rare occasion when you need an idle machine". 17 October, 10:28: "You do not need to over-engineer the measurement strictness by locking and excluding other parallel activity on the machine". 20 October, 00:51: "I see no reason it can't run in parallel with b18. Do you?" 21 October, 22:24: "It would be great if you could bump up the parallelism on the workflow to four or more".
- **The answers.** The compiler that stays running was measured and not built (`process-engineering/fresh-jvm-commands.md`). Other work may run beside a batch. On four agents, 22:26: "I can't raise that inside one Workflow". That was the tool's limit then.
- **What came of it.** Partly solved. From 6 November several workflows ran side by side for the work on the ledger. Splitting a batch in the same way, to get past the limit: not found considered.

### 20 October to 4 December: the record after a landing

- **His words.** 20 October, 17:14: the record should be updated "by a separate worker with small fresh context — not the coordinator in the dumb zone!" 3 November, 06:20: "everything should have been automated away." 24 November, 09:20: "And it is long as hell." 1 December, 07:57: "it was disproportionately long."
- **The choices.** A second workflow for the record (`f44cf4ec28`, 2 November), without steps by hand from 3 November (`a1d0d63c69`), cut in two on 29 November, made one again on 4 December (`3c6a58624b`).
- **What came of it.** The automation was solved. The length was not: 108 minutes on 24 November, 133 on average by 1 December. In the cut form the second half never ran.

### 23 and 24 November: step 7 becomes the interpreter's suite

- **The problem.** The check of 19 September compared the printed output of 85 programs with an old run. He had ruled against such comparisons on 29 September.
- **His words.** 23 November, 22:35, on a page: "we are building the test suite, and that is our only gate. There should be no comparison with previous runs." 23:30: "Find out when we introduced these programs … Dig it up." 23:49: "And it should grow. … at the switchover, everything should run on the compiler path as well, right?" 23:51, to the proposed rule: "Fuck yes."
- **What was found.** The coordinator had proposed the check on 19 September: "So the purpose is the coordinator's, not yours". He was told that it takes about 200 seconds in each gate.
- **The choice.** The coordinator wrote the brief in the night: "change the gate's step 7, by the fewest changes to the existing step", and "give the gate's added minutes for your way and for any other way you weighed". The worker built it (`0308671be8`, 24 November, 01:40). It ran the two libraries side by side and, in each, one program after another. That way of running came from a script written on 17 September for a single count of what compiles (`07345e5b62`), which the old check already used. The worker also made the step clean its folder after every program, because one program had passed only thanks to what another had left behind (ledger R-1130).
- **What was weighed.** Five other ways, with their minutes (`evidence/01/step-7-one-program-at-a-time.md`). More than one program at a time in a library is not among them. A text that considers it before 23 December: not found.
- **What he was told of the time.** Nothing that night or the next morning.
- **What came of it.** His rule was carried out, and the list grew, as he asked. The time grew with it.

### 8 to 15 December: checks of the model program, and one check struck

- **His words.** 8 December, 22:41: "They should all run in parallel". 10 December, 15:07: "wouldn't it be faster to run them at normal thread count that takes the full machine and run them in sequence? Like, let that worker figure that out." 11 December, 06:26: "What's taking so long in the workflow's gate and review right now?!?" 14 December, 18:31, on a new check of the library: "You even proposing monitoring this was an error."
- **The choices.** The model program's checks after the gate run one after another at one thread each (`f3d5bfd10f`). A compiled check joined them on 12 December (`7e315dfe7e`). The check that he struck left the script on 15 December (`8bb9839cad`).
- **What came of it.** His question about the gate got no answer: the reply of 06:27 speaks only of a probe. That gate's step 7 had just taken 29 minutes.

### 19 December: step 7 loses its second half

- **The choice.** A rung of climb batch 42b moved 107 of the compiler library's 110 programs to the one library, as the switch-over needs (`ad11144a60`). Step 7 had been two lines of programs side by side, 326 and 110. Since that day it is one line of more than 430 and one of 3.
- **What he was told.** 14 December, 08:54, on the move: "Step 7: 107 of 110." Nothing on time.
- **What came of it.** Step 7 took 29 minutes in the batch before, 36 in this one, then 54, 63 and 59. The batch's review named the growth and proposed only to plan with it (`../reviews/batch-42b-review.md`, process finding 9).

### 19 to 22 December: from two agents to four

- **What happened.** On 20 December the tool began to start eight agents at once. The coordinator set the limit back to two (`4287802c34`) and told him so, but not that it was its own choice.
- **His words.** 21 December, 07:14: "How come this workflow run runs only with 2 parallel threads? Did your modification to the workflow limit it?" 10:27: "make it match the number of cores is my point."
- **The choice.** His: one agent for each processor, four here (`6f3d58c5d9`). A worker measured eight against two afterwards (`process-engineering/parallel-lanes-2026-12-22.md`).
- **What came of it.** His ask of 21 October was solved after two months. It shortens the rungs only. The end of the batch stays a line.

### 22 December: the rungs and the gather

- **His words.** 13:49: "the workers should be running only code that change in them, not the whole suit. That is on the record, right?" 13:50: "the whole purpose of splitting the work into rungs and writing the workflow was so that we do not do work sequentially, but we work in parallel and then amortize the cost". 13:59, on the agents' prompts: "can't we get this flexibility back". 18:51: "Why does the gather take 54 minutes?"
- **The choices.** The ban on whole suites is back in the skill and the script (`0e0d126e3e`). The gather no longer runs the rungs' tests again (`d63af182e9`).
- **What came of it.** Both are built. No batch that ran on them has landed yet.

### 23 December: the end of the batch

- **His words.** 03:21: "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?" 03:23: "Can't [they] run beside each other? The record update part alongside the tests suite?" 03:41: "We are trying to amortize cost of slow serial parts. But not compromise integrity."
- **The answer.** 03:26: the end "should drop from 168 minutes to about 100 for this batch, and to about 80 for the next". He then asked for this study, and the first changes were held back.

## Step 7's growth, in one line

197 programs and 8 minutes on 24 November, 284 programs and 15 minutes later the same morning, 18 to 36 minutes until 19 December, 477 programs and 59 minutes on 22 December (`evidence/02/list-by-library.tsv`, `times.tsv`); before 23 December one message to the curator was found that gives its length, on 12 December at 11:17, half a sentence about the rungs' own runs: "Each run took 37–75 minutes, not the 8 minutes it was priced at."

## What he asked for and did not get

- **17 September, 16:00:** a gate that runs only the tests for what changed. A survey answered it, and nothing was built. For a rung the rule now holds. For the gate it does not.
- **8 October, 15:34:** suites that start from a filled cache. Measured, refused, and the refusal not told to him.
- **11 December, 06:26:** why the gate takes so long. Not answered.
- **19 December, 10:34:** "the workflow prompts should not be restating what is already in the Fortress repo". Begun in the coordinator's rules (`evidence/00-start/rules-of-the-workflow.md`, on `batch.md:57-62`). Whether the prompts still repeat the skill was not checked here.
- **22 December, 13:59:** the agents' prompts in files that can change during a run. Promised for after the landing. Not found built.
- **23 December, 03:23:** the record written beside the tests. Promised for the next batch, now part of this study.

Built, but late: the copied caches (27 August to 2 October), four agents (21 October to 21 December), and a check of the compiled programs by their own asserts (29 September to 24 November).

Not built, and he was told: a compiler that stays running (16 October), and copies of an agent that has already read the common files (17 September, 15:38), which the tool cannot make.

## Where the record and his words differ

- **Whole suites in the rungs.** On 22 December, 13:55, the coordinator told him: "The copy found no word of yours on it, and nobody told you." This was said of 8 October; the same message says that on 30 September he had been told and had agreed. But something of 8 October did reach him. At 20:38 he was told that a page now made a whole suite required "wherever the edit reaches": "That changes the rule's meaning, so it's yours." At 21:30 he wrote "LGTM" on that part of the page. On 6 October, 17:47, he had himself written that a change of the library or the checker has "cascading effects" and that "you need to rerun at that point". What no message told him is that the skeptic could run whole suites too, that the script no longer forbade them, and what it all cost.
- **The redesign's review in his place.** `process-engineering/batch-redesign.md`, section 11, calls the choices about the skeptic a reading of his words. His words are that the skeptic fixes and that the judge rules on the fix. They say nothing of a suite.
- **The check of the 85 programs.** It came to be treated as a rule of his. The search of 23 November found that the coordinator had proposed it. His "let's add a gate that will guard us" of 19 September, 12:50, was his yes to it.
- **The earlier process study.** `process-engineering/README.md` calls the redesign settled and lists what it gained. It does not name the whole suites that came with it. `process-engineering/cache-sharing.md` agrees with what I found in the transcripts. The study counts tokens and builds, and does not look at the line at the end of a batch.

## What I did not settle

- Whether a reason for the whole line of stages was ever thought and not written. The transcripts do not keep an agent's thinking.
- The counts of whole suites before and after 8 October (3 runs by 160 agents, 505 by 521) are the coordinator's. I did not count again.
- Which of the reasons still hold is the matter of reports 02, 03 and 07.
