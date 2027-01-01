<!-- What reaches a worker of a batch: what the arc (`first/arc.yaml`, its part `known`) says we know, claim by claim, with what each stands on. No control sample was named. Checked at commit 45be307b6d; the talk was searched up to 2026-12-31T16:00 UTC. -->

# What reaches a worker of a batch: what the arc says we know, and what it stands on

The name in code style is the point in the arc. Times are UTC. K is a thousand characters. These short names stand for folders and files:

- `PE/` is `explorations/coordinator/process-engineering/`.
- `EP/` is `PE/workbench/accounts/episodes/`.
- `roles/` is `explorations/coordinator/batch-roles/`.
- The manual is `explorations/coordinator/climb-batch-workflow.md`, and the script is the `.js` beside it.
- `batch.md` and `delegating.md` are parts of the `coordinator` skill. `records.md` is a part of `fortress-repo`.

**What I counted myself,** from the transcripts that are still on the disk, 7 to 31 December:

- the first prompts and calls of 138 launches of rung workers and 129 of skeptics, climb batches 38b to 46;
- the head of each workflow agent's transcript, for a relayed chat message;
- the briefs of 552 single workers, without the copies of the coordinator.

The counts go by word patterns. Everything else I read in the report or the message that is named.

## In short

- Most claims hold. **Five would mislead somebody as they stand:** that the curator wants no hooks (claim 5), that the map is still opened by a third (claim 1), that nobody has tried a terse brief (claim 4), that nothing was done about the shared section (claim 13), and that a finished patch shortens the run (claim 3).
- No climb batch has run since 46. So every text of 25, 28 and 31 December is untested, as the arc says. I found no record of a batch 47 in the tree or on any branch.
- The arc asks what the December agents made of the chat messages in front of their briefs. I looked: nothing that one can see (claim 5).

## The claims on which most would be built

### 1. What a fixed step tells a worker to run or read, it reads

**Point:** `a-step-is-read` ("works").

**Shown for a command that is to be run, and better than the arc says.**

- The reviews of climb batches 42 to 46 each count it, and each finds that every role with a briefing read it in its first launch (`explorations/reviews/batch-42-review.md:189`, `batch-42b-review.md:190`, `batch-42c-review.md:216`, `batch-42d-review.md:98`, `batch-43-review.md:161`, and those of 44b, 45 and 46).
- My count agrees. Of 267 launches, 257 ran every key of the briefing. The other ten were second launches, which took over work that was there.
- All 35 workers and 35 skeptics of climb batches 44 to 46 opened all their role files. All 267 launches loaded the skill and opened `revival-changes.md`, which the skill orders to be read whole.

**Shown for less: a file that a step only mentions is not read.** Step 2 of `roles/rung-new.md` says that two files of the map "name the place". Of the 22 workers who had this text, in climb batches 44b and 45, one opened either file.

**"Fell to a third" is out of date.** That was batch 6, in September. In December 13 of 138 rung workers read a file of the map directly. 43 touched its folder in any command, mostly in a wide search.

**Today:** a step in a text, with a script behind it, `tools/facts-extract.sh`, and the launch script refuses a rung without a briefing. In force. The place in the field `today` is right. I found it passed over only by second launches.

### 2. Whether a detailed brief pushes the skill aside

**Point:** `does-a-detailed-brief-push-the-skill-aside` ("nobody looked").

**Shown for less, and the arc leaves out what separates the two sides.** There are two questions in it.

- **Do workers still read the skill? Yes.** Up to climb batch 43 the prompts named the parts to open. Since 44 they do not, and workers opened as many as before: 9 to 11 by `PE/ledger-origins-2026-12-28/evidence/prompts-over-time.md`, 9.4 to 10.7 on average by my count.
- **Does a sentence of the brief beat a duty of the skill? Yes, in the one case that was followed up.** Of 30 workers of climb batches 42d, 45 and 46, 25 searched the open rows of their files, and "the whole of what is asked" decided what they did with them (`PE/ledger-origins-2026-12-28/evidence/what-a-rung-gets.md`). That this sentence was the cause is an inference of that report. Only in climb batch 46 did the skill have the duty.

**The numbers:** 21 against 30 percent is right, 101 of 467 and 286 of 940 cases. The analysis itself calls it "not a clean test". The 91 percent is the time since 8 November, 137 of 149. Over the whole time it was 62 percent, 529 of 849 (`explorations/coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md`, section 5). The arc gives only the better number.

**The curator's last word:** on 19 December they called it "my hypothesis" and did not want to pay for a study (`ac255df2-8712`). On 30 December they called it the root cause that they see (`e67483f1-9a5d`).

**Today:** a sentence in `.claude/skills/fortress-repo/SKILL.md`, "No brief stands above this skill", since `d431442f39`, 31 December. In force, and no batch has met it. The commit names the test: does a role, a section or a brief rank itself above the skill again?

**A remnant still stands.** Every message of the script says of the batch's record: "you have here what you need of it". It came with `e26f6a9bd4` on 23 December, and it is what is left of "so you need not open the record". The arc says that the sentence is gone.

### 3. A finished patch shortens the run

**Point:** `a-finished-patch` ("works").

**Shown for the worker, in one count.** In climb batches 38 to 43 the median was 27 minutes with a patch for the whole change, 12 rungs, and 77 without (`explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`).

**Shown for less since then.** From the first to the last line of each transcript, medians in minutes:

| Climb batch | Kind | Workers | Worker | Skeptic |
|---|---|---|---|---|
| 44 | patch | 3 | 52 | 97 |
| 44b | worked out | 10 | 76 | 63 |
| 45 | worked out, but for one | 13 | 92 | 74 |
| 46 | patch | 9 | 44 | 104 |

So the patches of climb batch 46 saved the worker about half, and their skeptics took longer. Worker and skeptic together took about as long as in 44b. The changes were not alike, so this does not show that patches are slow. It shows that "the run gets shorter" is not shown for large patches. The report says the same of batch 42: "the skeptics took the gain back".

**The example belongs to climb batch 44b,** not 44. And that rung ran as new work with some finished steps, not as a finished patch (`EP/12-23-finished-patches.yaml`).

**The curator's last word** limits it: "I don't want to do everything in probes" (`fb5b4c77-42bb`, 23 December). `batch.md`, "Planning it", has this: what is hard comes as a patch, a plain repair goes to a rung as it is.

**Today:** `roles/rung-patch.md`, in force, and the quoted sentence stands there. The script refuses a patch whose section lacks the patch files, the report or "Checks left". That the worker does not search for faults is new since `4cf165b7bc`, 25 December, and no batch has run by it. The coordinator doubted it the same evening (`d8316158-c962`).

### 4. To give a worker only what the batch alone knows

**Point:** `the-terse-brief` ("nobody has tried").

**Wrong in part.** It was tried without the skill:

- On 17 September the first climb gave each worker one line. Eight rungs left two defects (`PE/prompt-layers-2026-12-30/evidence/standing-paragraphs.md`, at its end, and `prompts-over-time.md`).
- On 24 August one mission was sent again by reference, with 2.4K in place of 5.0K, at the curator's order (`340212ad-6573`).

**With the skill, it is untried.** I searched the talk, `HELD.md`, PLAN and `PE/` for a trial and found only the proposal: two ordinary rungs with a short section beside two with today's form (`PE/prompt-layers-2026-12-30/REPORT.md`, "The way there", step 5). That report also says that four rungs show only a large difference.

**The numbers hold:** 1.6K in place of 31.5K, written for one rung, V of climb batch 45. In that rung the detailed section was right about four causes of five, and its list of files was too short twice.

**What the arc leaves out:** a rung that is complex keeps its worked-out design, by the curator's decision as that report gives it. And "terse" is meant for the method. For knowledge the curator wants more: see "opposite acts", 1.

### 5. The curator's chat message in front of the briefs

**Point:** `a-launch-rule-in-a-passing-note` ("does not work").

**Shown:** the turn of the launch decides, and the rule left the boot note with `92d540309d` on 30 November. The four batches are right: 38b, 39, 42d and 43. The record landing after 36b had one as well, on 5 December, all 20 agents (`workbench.py --origin 'the only user voice in this task' --all`).

**Shown for less: that the written rule kept the runs clean.** Seven runs in a row were clean before it was written (`EP/11-07-chat-message-in-every-brief.yaml`). Climb batches 44, 44b, 45 and 46 were clean after it had gone.

**Out of date: "the curator wanted no new hooks".** They said so on 16 November (`806253a9-ca86`). On 25 December they said: "I believe we reached peak of how skills can steer you. We'll need hook to intervene by creating good context and compensating for your weaknesses" (`4c0282d9-c0be`). In between they had asked for a hook themselves (`776a5446-c482`, 24 December). So a hook at the launch is not refused any more. I found no message since then that proposes one for the launch.

**"Nowhere" is nearly right.** No skill, script or manual has the rule. But `explorations/coordinator/HELD.md:70` and `BOOT.md:56` have a wider form of it: an agent of the Agent tool gets the last chat messages too, and a headless session does not. It waits there for the skill writer. So this also concerns single workers, and the arc does not say so.

**What the December agents made of it.** On the disk 62 agents have such a message, in climb batches 39, 42d and 43. None of them quotes it, names it or searches for it in any text or call. In November nine of 29 had searched for the sentence. The thinking of these agents is not stored, so a quiet influence would not show. The messages were a boot sign, a usage page, a remark on stopping skeptics and one on four parallel workers. No harm is known in either month. The danger that a review named stays: a message that says "stop".

### 6. A briefing alone does not keep a worker from mistakes about what stands in it

**Point:** `printed-is-not-heeded` ("does not work").

**Shown, by five counts and not three:** 5 of 17, 3 of 7, 3 of 14, 7 of 22 and 6 of 14 mistakes. That is 24 of 74, and between a fifth and two fifths each time (`explorations/reviews/process-review-6b-7-7R.md`; the reviews of 7C, 6.5, N and 6.5b).

**Shown for less than it says for today.** All five counts are from late September, when a briefing held some 54K to 62K tokens and 52 references. Today it holds about 12. I searched the post-batch reviews from climb batch 11 to 46 for the same count, by words, and found none.

**What it does not mean:** that briefings are useless. Nobody can see what a briefing prevented. The curator gave its purpose on 27 September: the model learns Fortress from it (`431f5a05-a92d`).

**Today:** nothing in the arc's field. The remedy that worked stands in `roles/skeptic.md`, "What to look at".

### 7. Whether the planner's reading makes better plans

**Point:** `facts-for-planner-and-worker` ("nobody looked").

**Holds.** No planner has worked by `roles/planner.md`, which came with `badc47b350`, 25 December, 23:53.

**That fewer faults of workers are not to be expected** rests on one reader: 1 of 40 faults, at most 2, and by the report's own range up to 17 percent. A second look in the same report points the same way: 0.81 faults a rung with a fact in the briefing against 0.94 without, and 1.29 against 1.32 later (`PE/question-walkthrough-2026-12-25/evidence/17-would-the-facts-have-helped.md`). The report says that it does not answer the question about plans.

## The other claims

### 8. A skill on how to build and test spares searching

**Point:** `how-to-work-in-a-skill` ("works").

**Shown once, on climb batches 8 to 13.** The calls fell from 254 to 60, which is 70 percent for each agent, and by 17 percent where the skill is silent (`PE/measures-judgement.md`, 2.2). I found no later count.

**"Ten times" is a price and not a count of tokens:** some 0.4M saved and 4.0M to 5.4M spent a batch, weighed by the price of each kind of token. That a true picture of Fortress prevents mistakes was never measured. The arc says so in its step.

**Today:** in force, and not passed over in December. But the field `today` quotes the wrong rule. "Ask the record before you search the tree" is about the record. What was measured stands in `references/build-and-caches.md` and `tests-running.md`.

**A date in the step is too early.** The skill has ordered the part on revived Fortress to be read whole since 22 October (`b1c54a47b3`). In climb batch 25 only 9 of 20 agents had done so, and the prompt took the order up on 3 November (`888712bb61`).

### 9. A worker fetches an entry by its number

**Point:** `an-entry-by-its-number` ("works").

**Shown.** But the 213 facts do not show it for the place that the arc names. In a batch a command prints the entries, and the worker only runs it. `delegating.md` is about briefs typed by hand. For these there was one small test, three workers on 2 November. My count closes the gap: 270 briefs to single workers named 1,460 entries by number, and 1,343 were looked up, 92 percent. In 13 briefs none was. "Looked up" means that the entry was printed, or that its number stood in a search.

**Today:** a rule in `delegating.md`, in force. The habit beside it came back: of 552 single briefs in December 134 had more than 600 words, the median was 424, and by a rough word search about half still told how to commit.

### 10. What is measured is given as known

**Point:** `what-is-measured-is-cited` ("works").

**Shown for less.** The arc itself calls its evidence "a sign and no proof", so the state "works" is too strong for it. There is a better ground that it does not name: workers took 121 minutes in climb batch 41, whose briefs ordered the probe's runs again, and 19 in climb batch 42, whose briefs forbade it. The patches differed too (`prebuilt-rungs-2026-12-23/REPORT.md`, section 2).

**Today:** in force in `delegating.md`, in the skill ("Run what your change can have broken") and in `roles/every-role.md`. **Passed over** by the coordinator: a brief of 16 December told a worker to compile the whole library twice (`3f228d3b-6ced`), and two briefs of 22 December ordered whole suites (`EP/12-22-whole-suites-in-rungs.yaml`).

### 11. A mistake in a text can be put right while a batch runs

**Point:** `a-text-read-at-each-start` ("works").

**Shown,** for the skill by the six skeptics of 22 December, and for a role's file by the judge's on 24 December, after which the run went on (`EP/12-22-role-texts-cut.yaml`).

**What the arc leaves out:** an agent at work does not see it. For that there is a way since `a66fc09e30`, 23 December. If `tmp/to-the-agents.txt` lies in the main tree, each wait by `tools/wait.sh` shows its lines. `roles/every-role.md` tells the agents to act on it. No text tells the coordinator that it exists: I found it only in the script's own head and its test. The curator called such a way "worth formalizing" (`HELD.md:175`).

### 12. A rule that stands only in plans is lost

**Point:** `a-rule-that-lives-in-plans` ("does not work").

**Shown,** by git. The order on open gaps stood in the records of climb batches 37 to 42d, half of it still in the first draft of 43 (`64b86bac61`), and not in the landed one (`b81a4e33d7`). The ban went from 37 to the plans after it. Its seed stood in the coordinator's own brief to that planner (`c60d7ad8-11e6`), which the arc does not say.

**`the-order-on-open-gaps` ("nobody looked") holds.** The quoted line stands in `roles/rung-new.md`, step 3, and the order is also in the skill, in `rung-patch.md`, `reviewer.md` and `planner.md`. Two things to know:

- The decision P-180 still speaks of rows that *cite* a file, and the new texts of rows whose *fault lies* in it. The curator was told on 28 December (`1ba746ec-cdde`). I found no answer of theirs to this point.
- The mending had not become worse. Rungs closed 4 percent of such rows in 42 to 42d and 10 percent in 43 to 46 (`PE/ledger-origins-2026-12-28/evidence/after-batch-42.md`).

### 13. Worker and skeptic get the same section

**Point:** `worker-and-skeptic-on-one-text` ("nobody has tried", "nothing was done about it").

**The fact is shown:** the script puts the same `section` into both messages.

**"Nothing was done" is wrong in part:**

- Since `4cf165b7bc`, 25 December, the manual says that where to look for faults in a finished patch is told "to the skeptic alone". **But the script has no field for it.** A planner who obeys has no place to write it. In climb batch 46 such a hint for the skeptic stood in the section that both read (rung F, "Checks left").
- Since `410cf09a01`, 26 December, the skeptic judges the code before it reads the report.
- A remedy is proposed: the section names the rule and where in the language it has to hold, and the skeptic starts from the rule (`PE/ledger-origins-2026-12-28/SUMMARY.md`, "What can be changed", 3). PLAN has it as the coordinator's trial.

**The curator's word:** on 30 December they described it as their own picture that worker, skeptic and judge "share the same brief for the rung, right?" (`8d8d4521-1c49`). So two different sections would depart from it, and a section that names the rule would not.

### 14. Nobody downstream catches a wrong sentence of the record

**Point:** `a-premise-checked-downstream` ("does not work").

**Shown for three cases,** by their episodes, which I did not check further. **Shown for less as a general sentence:** cases in which somebody caught it would not be among these three. A wrong *section* of a plan was caught: two rungs of climb batch 42d departed from theirs because the sources refused it (the manual, "Preparing a batch record"), and rung V of 45 found the real cause.

**Today,** which the arc leaves empty:

- For a design of the team's that is filed as a defect, `records.md:55`, since 28 December.
- For a section that asks for a refusal, the manual has the planner quote the sentence on which it rests, since `6c188d7270`, 22 December.
- For a proposal that is recorded as the curator's decision, I found nothing that a worker or a planner would meet.

### 15. Nobody compares what the workers are told with the batch before

**Point:** `a-comparison-before-the-launch` ("nobody has tried").

**Holds.** It was tried on 58 past runs and never before a launch. The script is `PE/prompt-layers-2026-12-30/evidence/told-diff.py`. With general words it found one of four, and that was the lost order on gaps. PLAN has the comparison on its way to the next batch.

## What is in force and does not stand in the arc

- **Each rung's reading list is not in the batch's record since climb batch 43.** It stands in `explorations/compile-ladder/plan-N/manifest/listsN.py`. The planner took it out on 23 December, and nobody told the curator until 30 December (`3a9e178d-94d4`). PLAN wants it back. The manual does not say where it has to stand.
- **The briefs to the planner, to the plan's reviewer and to the post-batch reviewer stand in no file** (`batch.md`, "What the post-batch review is asked", says so of one). Nobody but the worker sees them.
- **Somebody reads the code before the planner starts** and brings two lists, and `batches.py` shows what came back before (`batch.md`, "Planning it", 31 December). It has a reason, P-213, and no result.
- **Every agent of a run gets a line on every rung and the batch's introduction.** In climb batch 42d that was 7K and 9K of a prompt of 54K (`what-a-rung-gets.md`). I found no reason on record for giving all rungs to each worker.
- **The line `Expected failure:`** before the first run of a test (`roles/rung-new.md`, `rung-patch.md`). Its reason is the curator's rule on stating the failure, and the skeptic reads it. It is kept: seven of seven rungs in climb batch 42, "the eighteenth batch of the rule" (`explorations/reviews/batch-42-review.md`, section 8). I found no count of what it caught.
- **The manual still carries some ten rules made from single batches,** such as the length of a ledger note or the price of a rung. Each names its case. None says whether it was needed again.

## Where two points would lead to opposite acts

1. **A terse brief, or a fuller briefing.** `the-terse-brief` would have somebody cut, and `leaner-briefings` tells what such a cut lost. Both are right about different things. The curator wants the *method* left to the worker (`9686bda3-dd3a`) and the *knowledge* handed over, by number (`566e1f6e-2cfd`, `f927f320-f96b`). So cut steps, line numbers and what the skill says. Do not cut decisions, facts, rows and passages of the specification.
2. **A step is read, or printed is not heeded.** From the first somebody would put every rule into a step. From the second they would stop giving briefings. The first is right about reading and the second about acting. A step gets a text before the eyes. What guards the result is a second agent who looks for the fault.
3. **No brief above the skill, or "run nothing that the probe ran".** `rung-patch.md` asks for less than the skill. That is allowed, since the skill lets a brief ask for less if it names the rule, the reason and who does the work. The role does so for the open rows and for the search. It is no contradiction to be mended.
4. **No hook, or a hook at the launch.** By the arc somebody would write the launch rule into a skill and leave it there. The curator's later word allows the hook. And by the arc's own first claim a rule in a text is the weaker form.
5. **Everything in a patch, or the worker finds the way.** `a-finished-patch` would move more work into probes. The curator refused that for plain repairs. `batch.md` has the border right.

## What I would hand to somebody who writes the instructions anew

1. Give what a worker must read as a command in its first step, because that is run practically always, while a file that a step only mentions is hardly opened. **Sure.**
2. Shorten the method and not the knowledge: name decisions, facts, rows and passages by their numbers, and leave out what the skill says. **Sure that this is what the curator wants and that numbers are looked up; not known whether the work gets better.**
3. Put a duty that holds for every batch into the skill or a role's file and never only into a plan, and compare before each launch what workers are told with the last time. **Sure of the first half; the second has never been done before a launch.**
4. Keep the skeptic in every rung, also behind a finished patch, and give the script a place for what only the skeptic is to know, because today the manual asks for that and the script cannot do it. **Sure.**
5. Guard the launch against a relayed chat message by a hook or a step of the launch and not by a note, and ask the curator first, since their "no hooks" of 16 November is older than their wish for hooks of 25 December. **Sure of the dates and of the cause; that it has done no harm so far is likely.**

## What I did not check

- The counts of the reports that I name, unless I say that I counted: the 91 changes, the 40 faults, the 343 prompts, the calls of October.
- The transcripts before 7 December. They lie on the branch of the backups, and I did not go through them.
- Whether an agent acted on what it read. My counts show what was opened.
- My times run from the first to the last line of a transcript. They hold waits and stops of the machine, so they are longer than the times of work in some reports.
