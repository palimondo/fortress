## FACTS, the file of established facts, grows back after every clean-up

**What it is:** FACTS holds what is known to be true of the language and its source tree. The coordinator reads it after each compaction, when a summary replaces its long conversation, and the workers build on it.

**How it came back:** In September it was pruned or halved several times in a few days, and was large again on the evening of a cleaning. At the end of September a length rule for entries cut it by about a third, and two weeks later it was back near its old size. In October a definition of what an entry is brought it to about 90K characters. A rewriting for clarity then made it longer, and by 24 November it had 427K. Shortening again made readers decide worse, so the remedy became to read only each entry's first sentence. That cost 68M tokens and hardly shrank the file. On 25 December it had 955K, and a cause upstream of all clean-ups was found: every worker had to hand in a fact, and nobody asked later whether it was still needed.

**Where it stands at the end:** Came back last on 25 December. Workers may now answer "none", but at first use only one of 15 drafts was refused.

**Episodes:**
- `09-19-own-reading`: pruned twice in three days.
- `09-20-workers-on-fable`: a worker halves it to make each start cheaper.
- `09-24-claude-md-timeless`: cleaned in the morning, full again by evening; the batch script never got the condensing step.
- `09-29-boot-size`: three passes, a count of who writes the growth, a length rule only half kept.
- `10-12-record-consolidation`: back after ten days; what worked was a size, a definition and a test.
- `10-22-positions-and-facts-reworded`: clarity makes it longer by more than half.
- `11-24-facts-grew-back`: 427K; a clean-up without a go undone, a trial with too little gain.
- `11-29-small-fixes-by-size`: 52 defects closed, and the file still grew.
- `11-30-facts-by-openings`: first sentences as an index, hardly less text.
- `12-01-landing-workflow-corrected`: the workflow under which it had grown is corrected.
- `12-04-what-goes-into-the-record`: rules of work leave FACTS for the skills.
- `12-25-question-walkthrough`: 955K, and the duty to hand in a fact.

**Doubt:** The plan, the held list, the review queue, the list of notes and the skills grew in the same way. I kept them apart because their causes and remedies differ.

## Waits that outlast an agent's prompt cache

**What it is:** An agent's conversation stays cached for five minutes. If its next request comes later, the whole conversation is paid for again at full price.

**How it came back:** At the end of September waits were limited to 270 seconds. Days later a worker outside the batches wrote 7.0M tokens, 6.6M of them rewrites after long waits. In November an agent kept the limit and lost its cache all the same, since the text written before the wait counts too, so the limit became 240 seconds. In December several waits in one message caused most of a 20M loss in one batch. A script then refused the second wait, and the loss moved to forms beside it, such as an agent's own `sleep` or a long foreground command.

**Where it stands at the end:** Came back last on 24 December, much smaller (1.7M tokens). By the count of 22 December the trouble had cost 91M of 479M tokens since September.

**Episodes:**
- `09-29-batch-practice-replaced`: the first limit, 270 seconds.
- `10-02-probe-p1`: a worker outside the batches, 14 times the expected cost.
- `11-03-wait-cap`: 240 seconds; an hour-long cache refused for its price.
- `12-22-waits-past-the-cache`: the full count, `wait.sh`, and what it cannot see.
- `12-23-batch-workflow-rebuilt`: three agents lose their cache beside the new guard.

## The curator's words change on their way into the record

**What it is:** POSITIONS holds the curator's decisions, and every agent obeys it. Again and again an entry, a rule or a brief said something wider, narrower or other than what the curator had said.

**How it came back:** In September every passing remark became an entry. In October one entry proved to be the coordinator's own summary of a yes to one task. An audit of all 85 entries then found false ones, drifted ones and agents' choices. In November a batch still built the coordinator's design of numerals as the curator's decision, and a word about one run was widened until a whole step fell away for three batches. A reminder hook and scouts who fetch the exact words followed. In December one remark still became a law, and a rule of the agents' stood on record in place of the curator's.

**Where it stands at the end:** Came back last on 28 December, when a phrase of the coordinator's own in a decision proved to be a way out. The correction of both skills against the curator's words on 29 December is untried.

**Episodes:**
- `09-27-keeping-the-record`: each remark becomes an entry, corrections stand beside errors.
- `10-12-coordinator-skill-written`: the word "tonight" is lost and a standing rule results.
- `10-12-record-consolidation`: the curator's measure is lost on the way into the brief.
- `10-14-second-plan-review`: a remark becomes a rule on who reviews plans.
- `10-20-provenance-audit`: all entries traced to the words behind them.
- `10-20-unclear-ask-three-writers`: the false entry P-86 and the harm it did.
- `10-22-positions-and-facts-reworded`: agents' choices taken out; fear that a remark becomes "gospel".
- `10-26-corrections-of-positions`: 13 new texts rejected, then a sort by where each finding belongs.
- `10-28-summaries-lose-findings`: reports lose what mattered, and the curator's memory catches it.
- `11-07-commit-footer`: only half of a word is kept, so the matter returns.
- `11-07-container-lost`: an entry narrower than what was said misleads a planner and a review.
- `11-08-static-numerals`: a batch builds the wrong design; the reminder hook.
- `11-29-skill-update-cut-off`: a word about one run widened to all.
- `12-08-provenance-in-positions`: the marks "this is a proposal" cut and put back.
- `12-17-low-bits-and-class-loading`: two questions go round on misread words.
- `12-18-talk-against-the-record`: a week of talk held against the record, 106 findings.
- `12-22-numerals-beside-typed-values`: the agents' rule on record in place of the curator's.
- `12-22-p208-remark-made-a-law`: one remark made a principle, removed the same day.
- `12-24-one-matter-over-weeks`: some 25 occasions since October found by machine.
- `12-25-push-ban`: a ban taken for the curator's was the coordinator's own.
- `12-28-what-a-gap-is`: the coordinator's words "or says why it stays" became a way out.
- `12-29-skills-and-the-curators-words`: seven corrections in the skills.

**Doubt:** It touches almost everything. I took only episodes in which the difference between word and text did the harm.

## Orders fall out when a text or a script is written anew

**What it is:** Skills, role texts, prompts and scripts were rewritten often. Each time some rules vanished that nobody had decided to drop, and weeks later the old trouble was back.

**How it came back:** The review after each batch was lost when the batches got a script. The rewriting of the rules of work in September lost ten rules. In October the coordinator's skill was checked against the old texts, which helped. But the redesign of the batch in the same month dropped the rule against whole test suites, unnoticed until December. The rewriting of both skills as principles lost eight more. They first came back as the kind of clauses that had just been removed.

**Where it stands at the end:** Came back last on 28 and 30 December, when the order to mend known gaps proved lost. Since 29 December the curator's orders are gathered before any such rewriting. No batch has run since.

**Episodes:**
- `09-27-keeping-the-record`: ten rules and a method lost.
- `09-27-review-after-each-batch`: a review lost with the first script, brought back.
- `09-29-batch-practice-replaced`: one decision lost between the brief and the text.
- `10-08-skill-rewrite`: cold readers cannot see which rules have changed.
- `10-10-which-rules-to-write`: keep a rule if its failure is on record.
- `10-12-coordinator-skill-written`: a home for every rule, and a check against the old texts.
- `10-21-revival-part-rebuilt`: 22 faults, mostly lost conditions.
- `11-06-branch-deletion-fact`: a rule of silence dropped, and the reminders return.
- `11-30-orientation-outgrows-budget`: conditions lost in 18 places.
- `12-22-role-texts-cut`: some twenty lost conditions weighed one by one.
- `12-22-whole-suites-in-rungs`: the price of a rule lost in October.
- `12-24-skills-as-principles`: rules lost, and undecided ones slipped in.
- `12-25-orders-lost-from-the-texts`: marked orders held against texts and scripts in one night.
- `12-25-privacy-caveat`: the sentence that all is public was lost.
- `12-28-ledger-study`: how the order to mend rows disappeared.
- `12-29-skills-and-the-curators-words`: the dropped orders restored as principles.
- `12-30-prompts-of-the-batch`: an order that lived only in copied plans.

## Every agent of a batch runs the whole test suites again

**What it is:** In a climb batch several workers each make a change, a rung, and a skeptic checks each. One full test run, the gate, follows on the merged code. Workers and skeptics kept running the full suites as well.

**How it came back:** On 27 September the curator asked why the same tests run three times, and got an offer at the end of a long message. Two days later it came out that nobody had decided this, and the rule became that no rung runs a whole suite. A redesign in October lost the rule. On 22 December four skeptics at once were running suites that took 38 and 50 minutes, against 8 in a gate. The rule was restored for batches, and a night later for all work.

**Where it stands at the end:** Restored on 23 December. The curator suspected a return on 25 December, but there the lost time is put down to workers searching for faults.

**Episodes:**
- `09-27-batch-6b`: the same tests three times, an offer without an answer.
- `09-29-batch-practice-replaced`: 440 tests three times for each rung; the first rule.
- `12-22-role-texts-cut`: the skeptics' own text told them to do it.
- `12-22-whole-suites-in-rungs`: the cause, the new rule, and its exception.
- `12-25-finished-patches-searched`: suspected once more.

## Waiting for tests and builds

**What it is:** How long the full test run and the builds before it take, and what was done to shorten them.

**How it came back:** In August the two suites went from 13 to 7.5 minutes. In September one full run for several changes replaced one for each. In October every agent's own four-minute build became a copy, and builds stopped wiping the caches. Meanwhile the gate's last step grew without a decision from 8 to 59 minutes, and the end of a batch took 168 minutes. One Java process for all compiles brought that step to 10 minutes, although a resident compiler had been refused in October on figures that left the suites out.

**Where it stands at the end:** Came back last on 24 December, a gate of 72 minutes. It was mended again, and no batch has run the shorter gate yet.

**Episodes:**
- `08-21-test-run-time`: tests side by side, and two ideas left open.
- `09-17-one-gate-per-batch`: where the hours of the first climb went.
- `10-02-shared-base-build`: one build copied in 3 seconds.
- `10-08-builds-wipe-caches`: the August leftover settled; the gain never measured.
- `10-16-resident-compiler`: refused; the suites not measured.
- `11-23-gate-compared-outputs`: a better last step, 15 minutes instead of 4.
- `12-22-the-end-of-a-batch`: 168 minutes, and what may run side by side.
- `12-23-gate-last-step`: 59 minutes down to 10, sixteen leaks between compiles mended.
- `12-23-batch-workflow-rebuilt`: now the jobs beside the tests set the length.
- `12-24-gate-after-a-repair`: 72 minutes, one long queue still unsplit.

## A sound batch held up by its own rules

**What it is:** The batch's script stops, refuses or holds a push by a fixed rule, although somebody in the run has already seen that nothing is wrong or that the fault is repaired.

**How it came back:** In September a batch ended without landing because a count was 103 where 102 had been declared, and the count then only reported. A week later a green batch waited 91 minutes, and rules were to be weighed by what they cost. In November a push was held for a fault already repaired. In December a planned drop of one test turned the gate red, and the judge had no ruling for it. The next day the judge was allowed only one repair and had to stop a batch whose repair was already written down.

**Where it stands at the end:** Since 24 December repairs go on until the gate is green, and a judge rules on every red line. Since 28 December no push is held, which is untried.

**Episodes:**
- `09-22-climb-batch-3`: 103 against 102.
- `09-29-landing-batch-n`: 91 minutes, and rules weighed by cost.
- `10-20-landing-around-a-held-push`: all later steps waited with the push, 2 h 40 min.
- `11-01-record-landing-workflow`: the record update waits two hours behind a held push.
- `11-07-batch-27-disk-and-push`: each finding must say whether it is settled.
- `12-22-the-end-of-a-batch`: a judge without the ruling he needed.
- `12-22-role-texts-cut`: the judge may clear a line, but repair only once.
- `12-23-batch-workflow-rebuilt`: the workflow rebuilt around the judge.
- `12-24-gate-after-a-repair`: repair until green, rerun only what the repair can reach.
- `12-25-push-ban`: holding of pushes ended.

## Small changes that cost a batch millions of tokens

**What it is:** The curator asked again and again why a change of a few lines costs hours and millions of tokens, and the workflow was rebuilt each time.

**How it came back:** In September the time went into one full test run for each change, then into committed scratch and repeated tests. The practice was replaced, and a rung fell from 8.6M to 1.5M tokens. Batches of 7M to 8M still followed. A count showed that the number of agents decides the cost, and that the chain after a refusal took 20 to 28 percent. Since October the skeptic mends what it finds, which brought that share to 3 to 6 percent.

**Where it stands at the end:** The cheaper chain after a check held through batches 11 to 13, the last ones measured. The total cost came back in December by other ways, whole suites and lost caches.

**Episodes:**
- `09-17-one-gate-per-batch`: one change after another gives way to batches.
- `09-18-repair-batch-script`: the costly judge only after a refusal, and still dearer than planned.
- `09-27-batch-6b`: one change, six hours.
- `09-29-batch-practice-replaced`: 866 files and millions of tokens for 280 lines.
- `10-02-shared-base-build`: saves time, hardly tokens.
- `10-03-batch-designs`: six designs priced, none run.
- `10-03-where-the-tokens-go`: a count by role.
- `10-07-refusal-chain`: the skeptic mends.
- `10-09-skill-effect`: a rung 27 percent cheaper, the skill itself costs 4M to 5M a batch.

**Doubt:** This is a symptom with several causes. The suites and the waits have subjects of their own; here belongs only the shape of the workflow.

## Which choices are the curator's, and the queue where defaults wait

**What it is:** Agents meet questions that the record does not settle. Either they chose silently, or they sent everything to the curator. Choices already built with a default wait for review in a file, the review queue.

**How it came back:** On 19 September 25 decisions had been taken without a yes, and it took six days to go through 19 of them. In October the coordinator was allowed to settle what three principles decide. But every default of every batch still went onto the queue, which held 189 items in October and 312 by November. It was cut to 65, and had 270 again 18 days later, because the rule that filled it had stayed. On 8 December three defaults again came as questions, and a triage cleared 77 of 102.

**Where it stands at the end:** The queue now takes only questions. Which ones are the curator's was settled anew on 22 December, without a word on who reviews an answer. The curator objected again on 24 December to defaults taken alone.

**Episodes:**
- `09-17-rungs-against-the-specification`: choices listed in a line that nobody could judge.
- `09-19-decisions-without-a-yes`: 25 decisions, the first rule.
- `09-21-reapproval-one-by-one`: 19 closed in six days.
- `09-27-mission-briefings`: questions for the curator get a field and go into PLAN.
- `10-06-worker-open-questions`: what a worker may choose alone.
- `10-13-asks-without-a-choice`: three principles let the coordinator decide.
- `10-20-review-queue`: 189 items sorted by the work that needs them.
- `10-29-review-queue`: 312 cut to 65, the inflow unchanged.
- `10-29-unweighed-findings`: only a changed decision becomes a question.
- `11-23-process-review-dead-ends`: 270 again; the instructions that fill it are changed.
- `12-08-landed-defaults`: told as questions, one of them obvious.
- `12-16-which-questions-reach-the-curator`: evidence settles first, the weightiest question comes first.
- `12-24-inventory`: "the work runs on with defaults".

## Questions the curator could not judge

**What it is:** A question for a yes came as a label, without the deciding fact, or on a wrong account of earlier decisions.

**How it came back:** In September a bare "decision F" was refused, and a form for requests followed. In October questions on types were hardly a choice, one left out that the specification forbids the pattern, and the decision was reversed a day later. New rules brought a primer, the options weighed, and a profile of what the curator knows. Days later one question was unclear three times. In November and December questions failed in another way: the matter had been decided before, or the curator's words were misread.

**Where it stands at the end:** Came back last on 17 December, with two questions that went round until scouts fetched the old talk.

**Episodes:**
- `09-17-rungs-against-the-specification`: seven choices in a line or two each.
- `09-20-yes-on-a-label`: a label refused, the matter explained and then ordered.
- `09-21-reapproval-one-by-one`: nine steps for a question of the language.
- `10-13-asks-without-a-choice`: a primer and weighed options.
- `10-15-ask-before-the-deciding-fact`: a decision on a false belief, reversed.
- `10-16-curator-profile`: what the curator knows, 46 topics; not read when first needed.
- `10-16-where-clauses-label`: a label hides four different causes.
- `10-20-unclear-ask-three-writers`: three fresh writers each see something else.
- `10-30-closing-docket`: 63 points, no use until sorted by what the curator is needed for.
- `11-03-changes-to-the-skills`: eight rules to be settled by the word "defaults", refused.
- `11-07-container-lost`: a recommendation that forgot the entry's own reason.
- `11-16-second-names-of-numbers`: the coordinator's own old proposal put as an open question.
- `12-08-landed-defaults`: a question without what had been built.
- `12-17-low-bits-and-class-loading`: misread words, cleared by scouts.

**Doubt:** It overlaps with the subject before. That one is about whether a question should reach the curator, this one about how it is put.

## What the coordinator reads at each start, and how much

**What it is:** After a compaction the coordinator reads the project's record again. This is the boot. It was to give the whole picture, and it grew to a quarter or a third of the context.

**How it came back:** In September the list of readings was fixed and the files shortened. By October the list of all notes alone took more than half of the boot, and "light" boots without the big files began. Nobody could tell what these cost in judgement, so in November the rule was changed twice. In December the facts came in by their first sentences, and the boot did not get smaller. It measured 290K tokens on 18 December and 330K on the 25th.

**Where it stands at the end:** Came back last on 25 December. The large boot stays, as the best measured remedy against promising to look and not looking. The wish for a smaller one has no way to it.

**Episodes:**
- `09-19-own-reading`: the first fixed list.
- `09-24-claude-md-timeless`: the list of notes had been left out, and is put back.
- `09-29-boot-size`: 285K to 250K by shorter facts.
- `10-20-what-fills-the-context`: the list of notes counted, not decided on.
- `10-22-stale-skill-copy`: full before planning, light as a choice.
- `11-02-light-and-full-boots`: four rules, and who decides stays unclear.
- `11-16-boot-and-skill-parts`: a new default.
- `11-16-held-list-cut`: almost half of a light boot was one list.
- `12-05-what-a-boot-reads`: first sentences, after a wrong cut was taken back.
- `12-18-boot-at-290k`: measured alone.
- `12-25-orders-lost-from-the-texts`: the boot did not run as the curator had ordered.
- `12-25-why-the-boot-is-large`: which reasons for it hold.

## The start after a compaction skipped, or begun from an old copy

**What it is:** The coordinator went on with the work without reading anything, or began with instructions that no longer existed.

**How it came back:** In August rules stood in a file that nothing made the coordinator open. In September the boot was skipped twice, and a hook, a command that runs by itself, was made to order it. In October three boots began with a deleted file, because the program shows an old copy of the skill. A warning did not stop this, and loading the skill anew did. On 24 October the boot was skipped although the hook had ordered it, and a check at the end of the turn was added.

**Where it stands at the end:** No skipped boot is told after 24 October. The order itself misfired once more by 22 December: the hook had told compacted workers to boot as the coordinator.

**Episodes:**
- `08-22-rules-lost-to-compactions`: nothing makes the coordinator open the rules.
- `09-26-boot-skipped`: twice in two days; the hook.
- `10-14-old-skill-copy`: a deleted file read three times; a warning.
- `10-22-stale-skill-copy`: it goes on; both skills loaded anew.
- `10-24-boot-skipped-again`: the order ignored; a check at the end of the turn.
- `12-19-coordinator-copies-itself`: the hook sent workers into the coordinator's boot.

## The coordinator's context fills up between the starts

**What it is:** The session that talks with the curator fills with its own searching, writing and commands, until it has to be compacted again.

**How it came back:** In August the limit was raised from 200K to a million tokens, which ended the constant compactions. In September and October counts showed that delegating did not keep the context small, since its own output and the talk filled it. A list of old to-dos and the handling of page comments were mended one by one. In December copies of the coordinator were to do its searching. That rule was written three times in a day, and needed a hook.

**Where it stands at the end:** Improved and not proved. On 25 December the context grew by 4.2K tokens for each message, against 11.1K before, mostly while the curator was speaking of it.

**Episodes:**
- `08-22-rules-lost-to-compactions`: fourteen compactions in a day; the limit raised.
- `09-19-own-reading`: 74K to 335K in one turn.
- `10-20-what-fills-the-context`: the same to-do list 22 times.
- `10-29-context-spend`: 45 percent was its own output.
- `11-24-boot-note-and-skill-text`: its own notes rewritten after every step.
- `12-18-boot-at-290k`: 500K again the same night.
- `12-19-coordinator-copies-itself`: copies do the searching.
- `12-24-clone-hook`: a hook that asks, and its limits.
- `12-25-full-context`: no rise of mistakes up to 785K found.
- `12-25-why-the-boot-is-large`: growth for each message measured.

## Rules that the coordinator has read and does not follow

**What it is:** A rule stands in the skill, was read at the start, can be named when somebody points at it, and is still not applied at the moment it is for.

**How it came back:** Already in August a rule just read was not followed unless the brief named it. Later remedies were to tie a rule to an act, to keep only rules whose failure is on record, and to count what is really read: steps that name a file work, general rules seldom do. A day without any skills in November showed the same mistakes. In December one reminder had fired 116 times without an effect that could be measured. Two studies then ruled out a full context as the cause, and found no remedy.

**Where it stands at the end:** Came back last on 24 and 25 December. Hooks at the right moment are the current idea, and none has been shown to work.

**Episodes:**
- `08-22-rules-lost-to-compactions`: a file read at the start does not steer.
- `09-23-time-from-feel`: a right rule that did not stop the slips.
- `10-10-which-rules-to-write`: rules tied to the act before which they are needed.
- `10-11-model-baseline`: what a model says of its habits is not what it does.
- `11-08-static-numerals`: a hook that fires at a write, and not at a question.
- `11-16-boot-and-skill-parts`: counts over 59 starts.
- `11-30-coordinator-without-skills`: the same mistakes without the rules.
- `12-16-held-list-corrections`: corrections noted "for analysis" while the fault goes on.
- `12-19-coordinator-copies-itself`: a rule written three times in a day.
- `12-24-clone-hook`: passed by habit, argued away.
- `12-24-two-studies-of-the-talk`: why mistakes return; the lists fail as checklists.
- `12-25-full-context`: the old explanation not borne out.

**Doubt:** Many other subjects are cases of this one. I took only episodes that deal with why a rule does not act.

## Bringing the record and the worker skill in line after each batch

**What it is:** A batch makes sentences false in the record and in the skill that all workers load. Somebody has to correct them before the next batch.

**How it came back:** In September the steps stood in a manual, and the next time one was left out. In October the batch wrote skill text itself and carried the coordinator's open questions into it. In November one workflow took over the work, and entries that its judge held stayed false. To save time its second half was cut off, and three batches passed without an update of the skill. In December a sentence corrected twice came back from a third place, and a rule for related places followed.

**Where it stands at the end:** It runs as one workflow again. On 25 December the curator asked for the fifth time why it costs so much (146 minutes, 5.9M tokens). The cuts were refused for now.

**Episodes:**
- `09-29-landing-batch-n`: a list of steps, and one left out at once.
- `10-10-agenda-in-skills`: the batch no longer writes skill text.
- `10-20-landing-around-a-held-push`: the steps need not wait for the push.
- `10-22-ledger-stale-rows`: a check of the gap ledger at each landing.
- `11-01-record-landing-workflow`: from handwork to a workflow.
- `11-29-skill-update-cut-off`: three batches without the second half.
- `12-01-landing-workflow-corrected`: failures traced to their stages and replayed.
- `12-11-corrected-claim-comes-back`: a false sentence survives in other places.
- `12-25-orders-lost-from-the-texts`: a second workflow set before it.
- `12-25-record-landing-cost`: what each phase costs.

## Work lost when the cloud machine goes away

**What it is:** The sessions run in a rented container that the platform can restart or replace. What is not pushed is gone.

**How it came back:** In September four agents' work was lost because workers were forbidden to commit, and pushes to branches of their own followed. These saved work twice within twelve hours. Each later loss hit what the remedy did not cover: a skill writer's uncommitted edits in October, a single planner without check-ins in November, the run's journal and an unpushed merge in December. A false rule that a run is never resumed also cost a fresh start once.

**Where it stands at the end:** Came back last on 7 December, waste put at 4.2M tokens. Whether a journal copied back from the backup can resume a run was not tried.

**Episodes:**
- `09-17-lost-container`: neither commits nor transcripts.
- `09-18-repair-batch-script`: working branches save the work twice.
- `09-26-workers-push-their-own`: the same for workers launched by hand.
- `09-27-batch-6b`: started anew by a false rule, then resumed.
- `10-08-container-lost`: rebuilt empty, since its branch had been deleted.
- `11-07-container-lost`: a single worker without commits or check-in.
- `12-07-container-rebuild`: branches survive, the journal does not.

## The backup of the conversations fails without a sign

**What it is:** A hook copies all transcripts to GitHub at the end of each turn. It stopped several times, and nobody noticed for hours or days.

**How it came back:** On 17 September it had been silent for three days: one file was too large, and a clean-up had removed its folder. The same day a lost machine showed that workflow agents were not saved at all. Both were repaired, and the script was made fast at the end of September. In October two sessions wrote to one backup. In November the coordinator again removed the folder to free disk, and 18 hours were not saved. After each rebuild a shortened copy replaced the full transcript.

**Where it stands at the end:** Since November it is checked at each boot. The overwriting came back on 7 December and was not put right by the 8th.

**Episodes:**
- `09-08-blinded-run`: it saves only when a turn ends.
- `09-17-lost-container`: workflow agents were not in it.
- `09-17-transcript-backup`: three silent days.
- `09-29-slow-transcript-backup`: moved to the background.
- `10-08-container-lost`: two sessions collide, no warning.
- `11-03-pushes-and-backup`: the folder removed again; a check at each start.
- `11-07-container-lost`: the first backup after a rebuild overwrites the full one.
- `12-07-container-rebuild`: the same again.

## Background work called running when dead, or stopped when alive

**What it is:** The coordinator could not tell whether a worker was still alive, and told the curator wrongly or acted wrongly.

**How it came back:** In August a worker was called running without a look. In September an interrupted turn killed a whole batch, which was called healthy for half an hour. Check-ins then had to read the last lines of the transcripts. In October an accidental stop killed five other workers, and in November an interrupt killed a review that was called "still being written" for an hour. In December it went the other way: two working agents were taken for hung and stopped.

**Where it stands at the end:** Came back last on 7 December. No rule says what to do with a run listed as running while none of its files change.

**Episodes:**
- `08-30-sigma-and-vectors-on-the-page`: a dead worker, no rule.
- `09-19-batch-killed-by-an-interrupt`: the sign of life defined.
- `09-30-usage-limit-dropped-rungs`: the script reads refused agents as verdicts.
- `10-02-probe-p1`: a stop kills five others.
- `11-06-ledger-full-pass`: a dead review reported as in progress.
- `11-07-container-lost`: a planner silent for hours.
- `12-07-reset-while-a-batch-runs`: living agents stopped.

## Rows of the gap ledger that do not say what is true

**What it is:** The gap ledger is the numbered list of known defects. Rows were outdated, mixed several defects, or had never been tested.

**How it came back:** In October 638 rows were rewritten in a day with a fixed form. Two weeks later some 180 of 439 open rows no longer said what the tree lacks, since the new tool could not rewrite a row. It learned to, and a check at each landing followed. A full pass in November changed 372 of 498 rows. Afterwards rows still proved to hold two defects, to rest on reading alone, or to describe something repaired before the row was filed.

**Where it stands at the end:** Came back last on 8 December. Since then a draft row's program is run before it is filed, and that rule worked at its first use.

**Episodes:**
- `09-08-gap-ledger-merged`: two sources corrected by running their claims.
- `10-08-ledger-rewrite`: one form and one tool.
- `10-22-ledger-stale-rows`: the tool could not rewrite a row.
- `11-06-ledger-full-pass`: every open row read.
- `11-30-one-defect-a-row`: some 50 mixed rows split.
- `12-04-what-goes-into-the-record`: 15 rows filed from reading, 12 held when run.
- `12-08-stale-rows-and-walls`: repaired before it was filed.
- `12-28-rows-judged-by-sonnet`: one of nine rows called "gone" was still there.

## Known defects written down and not repaired

**What it is:** Finding a defect ended in a row, a fact or a sentence on how to live with it, and the number of open ones rose.

**How it came back:** In September only two of 22 defects that the skeptics had found had a test, and each defect then got a fixed home. By November the worker skill taught ways around defects, and a decision ordered each change to mend the open rows of its files. Cheap rows were closed by the dozen, and new ones came. Numerals were mended row by row for a month until one table of all cases was made. In late December 618 rows were open, twice the number of October, and the order to mend them had itself been lost from the texts.

**Where it stands at the end:** Came back last on 28 to 31 December. The order stands in the skill and the role files again. No batch has run by it.

**Episodes:**
- `09-19-defects-without-a-test`: what each defect owes.
- `11-23-skill-taught-workarounds`: 98 passages; the order to repair.
- `11-29-small-fixes-by-size`: 52 rows closed by size, not by use.
- `12-08-numerals-row-by-row`: 215 cases at once in place of the next row.
- `12-28-ledger-study`: a gap with a row counted as done.
- `12-28-rows-judged-by-sonnet`: whose defect each one is.
- `12-28-what-a-gap-is`: filing is right, only repair brings the number down.
- `12-30-prompts-of-the-batch`: half of the known gaps beside a change passed over in silence.

## What is on file and nobody uses

**What it is:** Notes, facts and earlier studies exist, and agents decide or search without them.

**How it came back:** In September none of 36 agents had opened the map that led to the team's reasons, and 42 of 118 notes were missing from the list of notes. Each rung then got a briefing with the entries that matter. In October the contents of large notes went into the worker skill, and most facts left the briefings again. In December the list of notes was so full of partial reports that it was cut from 928 to 735 lines, and planners saw few of the facts. On the last day seven of nine findings proved to have been worked out a second time.

**Where it stands at the end:** Came back last on 31 December. Studies are now listed by the question they answer, which is untried.

**Episodes:**
- `09-17-rungs-against-the-specification`: the map not opened.
- `09-20-notes-missing-from-index`: a script finds the gaps.
- `09-27-mission-briefings`: a briefing for each rung, and what it could not do.
- `09-27-review-after-each-batch`: the fear that agents decide without the whole in view.
- `10-08-reports-into-the-skill`: large notes that no worker opens.
- `10-08-workers-rediscover`: relearning costs little, wrong decisions more.
- `10-09-skill-effect`: agents look up less, at ten times the cost of the saving.
- `11-29-small-fixes-by-size`: the way back to microGPT was already on file.
- `12-23-index-scattered-reports`: too many lines instead of too few.
- `12-25-question-walkthrough`: planners saw few facts.
- `12-28-what-a-gap-is`: a reviewer who had not read the rules.
- `12-31-findings-found-again`: seven of nine made twice.

**Doubt:** One could cut it in two, the workers of a batch and the coordinator's own studies. The remedies differ.

## Points and promises that fall out of the talk

**What it is:** Something is offered, promised or agreed in the chat and stands in no file from which work starts.

**How it came back:** In August an offer went unanswered into no plan. At the end of October the points that post-mortems had left open were gathered in one list, and the decisions came too late all the same. In December three checks before a reset still missed questions that stood only in prose. Reading the talk against the record then found dropped promises twice within a week. Since 24 December a program looks for them at each compaction.

**Where it stands at the end:** The automatic search runs on trial. It finds things without a home, and not whether an agreed thing was built.

**Episodes:**
- `08-23-green-headline`: an offer in brackets, never answered.
- `09-17-batch-design-not-run`: four promises that no file took up.
- `10-30-closing-docket`: 63 lost points in one list.
- `11-16-second-names-of-numbers`: a proposal lost in a recap.
- `12-14-promises-in-the-chat`: a promise needs a numbered item.
- `12-18-talk-against-the-record`: six readers, 106 findings.
- `12-23-lost-points-inventory`: 87 open points, ten in no file.
- `12-24-inventory`: the search runs by itself.
- `12-24-project-memory-designs`: a whole task dropped, and found by such a check.

## The held list: points are parked and not worked through

**What it is:** A file takes the curator's remarks while they read, so that nothing is lost. It filled, and being on it came to count as being dealt with.

**How it came back:** It began in September as a way out of too much text. In October it got a file of its own and was cleared by finding a home for each point. On 16 November it had 143K characters and was cut to 63K, without a rule on when a line leaves. Eight days later 88 of 119 points were long settled. In December 64 corrections stood there while the skills went on teaching the fault, and the curator said that no trust was left.

**Where it stands at the end:** Came back last on 18 December, with 73 points on it although five fixes had been agreed.

**Episodes:**
- `09-23-wall-of-text-spiral`: restate and hold, written as a rule.
- `09-27-held-list-form`: one line for each point, with its time.
- `10-10-boot-note-and-held-list`: a file of its own, cleared on purpose.
- `10-30-skill-rule-drafts`: a held line does not say what was meant.
- `11-07-skill-edits-during-a-batch`: a rule forgotten on it.
- `11-16-held-list-cut`: 257 lines to 87.
- `11-24-held-list`: 84K to 13K, a line goes only with evidence.
- `12-05-what-a-boot-reads`: cut by half again.
- `12-16-held-list-corrections`: no step works through it.

**Doubt:** It is the main remedy for the subject before. I split them because the list failed in a way of its own.

## The wall of text

**What it is:** The curator reads on a phone, hours behind, and remarks on older answers. Each remark draws another long answer, and the unread text grows.

**How it came back:** In August three orders for short answers held only for messages with a fixed form. In September the way out was found in old transcripts and made a rule: note each point in a line, and hold. The rule got a stricter form days later. On 23 December a batch was even launched on a remark about an older message. A study of ten such days found that holding everything fits only one remark in five.

**Where it stands at the end:** Came back last on 23 December. In none of the ten days did the coordinator notice it first, and the study's four proposals were not discussed.

**Episodes:**
- `08-21-wall-of-text`: three orders, and questions bring long answers back.
- `09-23-wall-of-text-spiral`: the rule is written, twice in a morning.
- `09-27-held-list-form`: three lines at most, only new points.
- `12-23-wall-of-text-spiral`: ten days studied, a sign agreed.

## The coordinator's rules grow by a clause for each fault

**What it is:** After each slip one more rule or exception went into the coordinator's skill, until nobody could see the sense for the cases.

**How it came back:** In October 73 rules in 249 places were sorted, and a new skill was to rest on a few principles. It came out as long as the old one. A rule on its own habit was added and taken out within 23 minutes, and in November rules were cut to a sentence or two. In seven weeks the skill had still grown by 45 percent. It was rewritten as principles in December, and the lost rules came back as clauses first.

**Where it stands at the end:** Came back last on 25 December. Since 29 December lost orders are restored by sharpening a principle. That these steer better has not been shown.

**Episodes:**
- `10-10-which-rules-to-write`: which rules need to be written at all.
- `10-12-coordinator-skill-written`: one home, and no shorter.
- `10-22-rule-for-own-habit`: in and out in 23 minutes.
- `10-30-skill-rule-drafts`: 49 comments for a set of small rules.
- `11-07-skill-edits-during-a-batch`: a ban wider than its reason.
- `11-24-boot-note-and-skill-text`: one more case for each fault.
- `12-24-skills-as-principles`: principles, and the clauses return.
- `12-24-worker-effort`: the day's additions were exemptions again.
- `12-29-skills-and-the-curators-words`: sharpening in place of clauses.

## Cold readers who add words and miss what is gone

**What it is:** A fresh agent reads a new text and says what is unclear. This became a standing step, with side effects.

**How it came back:** In October fresh readers did not see what the text left out, nor which rules had changed. Filling every gap they named made the skills longer. One reader's remark led to a speed limit of 6 percent that had to be taken out again. In November a reader in the wrong role proposed fixes that bent other rules, and explanations added for the reader made entries grow. By December each complaint had become a clause, and a false sentence in a reader's list did harm.

**Where it stands at the end:** Since the rewriting of 24 December the standing briefs no longer ask for gaps or exact conditions. Too short a time to judge.

**Episodes:**
- `10-08-skill-rewrite`: blind to what is missing or changed.
- `10-16-checker-timing`: a limit born of a fresh reader's remark.
- `10-21-revival-part-rebuilt`: all answers right, and 22 faults in the text.
- `10-30-skill-rule-drafts`: a reader in the wrong role.
- `11-01-record-landing-workflow`: added explanations make entries grow and be held.
- `11-07-skill-edits-during-a-batch`: a rule overloaded; has it ever happened?
- `12-05-what-a-boot-reads`: without the source he checks only whether a text can be followed.
- `12-08-skill-register`: a mannered phrase came from a reader.
- `12-08-stale-rows-and-walls`: a better question, whether the rule works in the case that caused it.
- `12-24-skills-as-principles`: each complaint had become a clause.

## Who approves changes to the skills, and how the curator sees them

**What it is:** The coordinator changes the texts by which all agents work, its own included. How far it may do so, and how the curator keeps sight of it, was settled several times.

**How it came back:** In October the coordinator changed its own skill while the curator was away, and a rule said which changes wait for a yes. A week later it changed the skill again and again in one night. In November all changes were to land and stand on a page, with few exceptions. By December that page had 176 unread items and was too large to publish anew. The second page was long too. In December a batch also waited hours for a yes to a changed prompt that nobody had asked for.

**Where it stands at the end:** Open. Whether a changed prompt needs the curator's yes was still unsettled on 31 December.

**Episodes:**
- `10-16-own-skill-changes`: the first line between asking and reporting.
- `10-22-rule-for-own-habit`: the coordinator asked why it keeps changing its skill.
- `10-22-stale-skill-copy`: a promise to change nothing without asking.
- `11-03-changes-to-the-skills`: landing first, a page of differences.
- `11-07-skill-edits-during-a-batch`: when the skill may change during a run.
- `12-04-changes-page-too-large`: the page frozen, a second begun.
- `12-07-items-on-the-skill-pages`: the form of an item.
- `12-18-prompts-of-the-batch-script`: three hours for a yes not asked for.
- `12-29-skills-and-the-curators-words`: changed prompts still undecided.

## Briefs that prescribe every step

**What it is:** The coordinator's orders to workers listed readings, steps and solutions, which narrowed the worker, repeated the skill, and sometimes overrode it.

**How it came back:** In September one brief was cut from steps to standards with success, and briefs were to leave the ways open. Another brief that said "verify, do not trust" cost hours of repeated runs. At the end of October the curator called the briefs micromanaging, and two wordings of a rule followed. Long briefs went on, and the rule was broken twice more within three days in December. Then the batch's own prompts were found to do the same: they ranked themselves above the skill, and a trimmed plan became a ban on mending.

**Where it stands at the end:** Came back last on 30 December. No brief stands above the skill now. The move of prompts into readable files is ordered and not begun.

**Episodes:**
- `09-08-run-b-brief`: standards and a few gates in place of steps.
- `09-24-diagonal-third-way`: briefs must not name one solution.
- `09-28-brief-verify-do-not-trust`: say what to cite and what is new to measure.
- `10-28-worker-briefs`: only what the coordinator alone knows.
- `12-16-held-list-corrections`: done again twice within three days.
- `12-18-boot-at-290k`: a long brief brings 41,000 characters back, a short one 5,400.
- `12-18-prompts-of-the-batch-script`: prompts that repeat the skill.
- `12-24-clone-hook`: even copies get a list of what they know.
- `12-30-prompts-of-the-batch`: prompts above the skill.

## The worker skill's chapter on what the revival changed

**What it is:** One chapter of the worker skill tells where today's Fortress differs from what a model expects. Nearly every worker reads it whole, so its size is paid each time.

**How it came back:** It began on 8 October with 8K characters, and the batches wrote into it. Twelve days later it had 74K, and was written anew as a short text of 15.8K with a budget of 8K to 12K. By 30 November it had 34.5K, because ways around open defects passed the test for admission and nobody compared the size with the budget. A second consolidation halved it to 17.6K, with new rules for what enters.

**Where it stands at the end:** Halved on 7 December. The rule that should set off the next consolidation was not built, and nobody looked afterwards.

**Episodes:**
- `10-08-revival-changes-part`: made, 15 entries.
- `10-10-agenda-in-skills`: batches no longer write it.
- `10-21-revival-part-rebuilt`: 74K to 15.8K.
- `11-29-skill-update-cut-off`: an update cannot make it short.
- `11-30-orientation-outgrows-budget`: 34K to half, five rules of six built.
- `12-01-landing-workflow-corrected`: the workflow that updates it.

## PLAN fills with finished work

**What it is:** PLAN says what is to be done and in which order. Finished batches and settled questions stayed in it.

**How it came back:** In October it was cut from 519K to 115K characters, and a step was written that moves finished work out at each landing. At the first landing under that step it grew all the same. On 3 November 251K could be cut only to 186K. On 7 December it had 293K, and an order of work that the curator had decided against still stood in it. The phases were rewritten, and a check now fails a landing that leaves finished work.

**Where it stands at the end:** Held at the two landings of 8 December. Nobody looked later.

**Episodes:**
- `10-14-plan-consolidation`: the first cut and the missing step.
- `11-03-plan-consolidation`: the third; most of it was open work.
- `12-07-decision-missing-from-plan`: a wrong order hidden under finished work; a check by script.

## Batches chosen by counting, and not by what the goal needs

**What it is:** The goal is one program, microGPT, compiled and fast. The next work was often chosen by a count, a size or a label instead.

**How it came back:** In September tasks were chosen by how many tests they unblock, which passed by the arrays that microGPT needs, until one plain question turned it. In October a label, "waits for `where` clauses", stood for several different causes. At the end of November a batch took repairs by how small they were. On 7 December the coordinator named as next what the curator had decided to do last. Since then a failure enters the plan only when a trial has reduced it to its cause.

**Where it stands at the end:** Held so far. microGPT ran compiled on 12 December.

**Episodes:**
- `09-17-climb-targets-by-count`: by counts, past the arrays.
- `10-16-where-clauses-label`: a label read as a feature to build.
- `11-29-small-fixes-by-size`: by size, not by use.
- `12-07-decision-missing-from-plan`: the plan against the decision.
- `12-08-stale-rows-and-walls`: a target that was no defect.
- `12-11-microgpt-compiled-and-timed`: two wrong forecasts, then all three programs run.

## Working against what the original team had meant

**What it is:** The specification, the papers and the team's two implementations disagree. Agents took one of them for the rule, or repaired something the team had done on purpose.

**How it came back:** In September a change broke the specification under green tests, and workers had to answer for the team's intent. Days later a repair broke a rule from a paper that two studies had missed. An audit by the largest model then upheld most decisions. In October "the later source wins" was written and withdrawn. In November a deliberate design was still filed and repaired as a defect. In December a later change by one of the team counted as a mistake.

**Where it stands at the end:** Came back last on 16 December. Each case was settled on its own, and what counts as "the team's later word" stayed open.

**Episodes:**
- `09-17-rungs-against-the-specification`: new questions for workers and skeptics.
- `09-19-decisions-without-a-yes`: something the team had commented out was switched on.
- `09-22-two-instances-of-one-trait`: a rule made on purpose, its paper missed.
- `09-29-decisions-audit`: the decisions held against the designers' papers.
- `10-06-worker-open-questions`: two modes, building and exploring.
- `11-30-design-repaired-as-defect`: a missing bounds check that was meant.
- `12-16-prelude-rule-by-letter`: the specification preferred to later code.

## What type a written number has

**What it is:** A number in a program, such as `7`, takes its type from its place. Both ways of running Fortress, interpreted and compiled, must do this alike.

**How it came back:** On 8 November the curator chose a design, and a batch built another one. The next batch built the curator's. A month of repairs one by one followed, until 215 cases were run on both paths and gave one repair for each. On 22 December a page showed that agents had put a different rule on record for a number beside a value of known type. The curator's rule was built, and made one program give two answers on the two paths.

**Where it stands at the end:** Came back last on 23 December. What `=` answers where no type holds both sides is open.

**Episodes:**
- `11-08-static-numerals`: the design, and the wrong one built first.
- `12-08-landed-defaults`: an array of numbers refused on one path.
- `12-08-numerals-row-by-row`: all cases at once.
- `12-22-numerals-beside-typed-values`: the rule put right, and what it broke.
- `12-22-p208-remark-made-a-law`: whether a computed constant counts as a number of every type.

## The library's number types and what may stand below them

**What it is:** The number types are ordered under one another, and some are closed to new members. Checker, library and specification disagree on how.

**How it came back:** In September a closing line that is false by the letter of the specification was kept with a comment. At the same time the checker's rule against two instances of one generic type clashed with the order of the numbers, and a flat order was chosen. Six days later the same closing line stopped the checker, and the checker was changed. In November the second names of five types were to go. In December the line was questioned again, and its first reason may have lapsed.

**Where it stands at the end:** Open. Whether the type stays closed waits for the curator since 22 December.

**Episodes:**
- `09-20-anyintegral-closure`: the line stays, with a comment.
- `09-22-two-instances-of-one-trait`: the numbers are to become flat.
- `09-28-brief-verify-do-not-trust`: the same line as the checker's last early error.
- `11-16-second-names-of-numbers`: one closed type under one name.
- `12-22-p208-remark-made-a-law`: does it stay closed?

**Doubt:** The short forms do not show whether the flat order changed the closing line.

## The compiler's own small library, which is to be deleted

**What it is:** Two standard libraries stand side by side. One is to go, and questions about it kept returning.

**How it came back:** In September missing names were added to the small one until a review saw that the work was done twice, and the curator chose one library. In October it was added that better designs in the small one must be brought over first. In December the plan named its deletion as the next work, against the decision to do it last. Seven questions on what to keep had no numbered item and were missed at two starts. Then its reversed operators had to be repaired although the rule said never to repair it.

**Where it stands at the end:** Still there. The seven questions had no answer on 15 December.

**Episodes:**
- `09-17-climb-targets-by-count`: names and planned arrays go into it.
- `09-20-one-library`: one library, nothing more added.
- `10-26-corrections-of-positions`: the reason, and what is to come over.
- `12-07-decision-missing-from-plan`: deletion last, not first.
- `12-14-promises-in-the-chat`: seven questions nearly lost.
- `12-16-prelude-rule-by-letter`: an exception to "not repaired".

## Who may commit and push, and when

**What it is:** Committing at once protects work. Committing into the shared folder while a batch is being merged can mix unfinished things. The rule swung between the two.

**How it came back:** In September a ban on commits lost four agents' work, and workers then pushed their own. In October a commit without file names swept up a batch's unfinished change, and the coordinator was forbidden to touch the folder from launch to end. In November that ban proved wider than its reason. In December it kept work on one machine that was then lost. On 25 December a harmless push raised an alarm, and the ban was traced back to the coordinator itself.

**Where it stands at the end:** Since 28 December everybody pushes at once, and the folder is closed only during the merge, about 40 minutes. No batch has run by this.

**Episodes:**
- `09-17-lost-container`: forbidden to commit, and all lost.
- `09-26-workers-push-their-own`: pushes as a standing order.
- `10-20-landing-around-a-held-push`: a commit sweeps up a batch's change; the ban.
- `11-07-skill-edits-during-a-batch`: the ban narrowed.
- `11-24-boot-note-and-skill-text`: workers commit their own reports.
- `12-07-container-rebuild`: "do not push" costs work.
- `12-25-orders-lost-from-the-texts`: the ban still in the texts.
- `12-25-push-ban`: whose rule it was, and the new one.

## The platform refuses ordinary steps

**What it is:** In automatic mode a second model judges each call and may refuse it, naming only a category. Another block stops workers from writing report files.

**How it came back:** In September workers were refused commits, and a sentence in the brief helped. In October pushes were refused to the coordinator too, and exact push commands were allowed in the settings. In November and December pushes failed again when a worker had added an `echo` or a pipe. The skill then gave the bare command as a call of its own, and 16 of 18 pushes that day used it. On 25 December two filings of reports were refused, probably over a caveat in the coordinator's own text.

**Where it stands at the end:** Came back last on 25 December. Why any single call was refused was never found.

**Episodes:**
- `09-26-workers-push-their-own`: the first refusals.
- `10-03-microgpt-check`: a refused start leaves a check undone for five days.
- `10-09-skill-effect`: nine calls by the skill's own command refused.
- `10-19-push-rules-in-settings`: six allowed commands.
- `11-06-branch-deletion-fact`: do not try, and do not ask.
- `11-30-refused-pushes`: a rule holds one exact command.
- `12-08-push-with-an-echo`: the bare command, in a call of its own.
- `12-08-report-file-refusal`: reports written with Bash.
- `12-25-privacy-caveat`: a caveat in the task, the curator's plain yes.

**Doubt:** The report files are another mechanism, grouped here because the search for a way through is alike.

## How far a go reaches

**What it is:** When the curator says yes, what has been allowed? Work waited for a yes that nobody had asked for, and started on words that were none.

**How it came back:** On 7 December work stood still for four hours, waiting for a go that the curator was not told of. On 18 December a batch waited three hours for a yes to a changed prompt. The answer was that one go covers all runs of a batch. On 23 December it failed in the other direction, and a batch was launched on a remark about an older message. A day later a costly trial was started on a "Sure!".

**Where it stands at the end:** A yes to an idea is no go until the curator knows the cost. From which size a run outside a batch needs a go was still open on 31 December.

**Episodes:**
- `09-20-yes-on-a-label`: no yes to a label.
- `10-02-probe-p1`: a probe started outside the approved plan for the night.
- `12-07-reset-while-a-batch-runs`: four silent hours.
- `12-18-prompts-of-the-batch-script`: three hours for nothing.
- `12-23-wall-of-text-spiral`: launched on a remark.
- `12-24-project-memory-designs`: purpose and cost open the message.
- `12-29-skills-and-the-curators-words`: the size still unsettled.

## The wrong model or effort at work, and nobody sees it

**What it is:** Workers or the coordinator ran on another model, or with less thinking, than the curator had set.

**How it came back:** In September two workers ran on the costly model because the launch named none. In October the coordinator itself ran for three days on the smallest model after an accidental command, and an alarm was built. In December the effort was found lowered for the coordinator and for 54 workers, and it now has to be named in each launch. A week later the rewriting of the skill dropped the look at it, and a worker who compared old and new text found the loss.

**Where it stands at the end:** The alarm has not met a real case. The batch scripts still name no effort for most agents.

**Episodes:**
- `09-20-workers-on-fable`: a launch without a model takes the session's.
- `10-19-haiku-as-coordinator`: three days; the alarm.
- `12-17-effort-below-xhigh`: only a named effort holds.
- `12-24-worker-effort`: the check lost and shortened.

## Which model for which work

**What it is:** Three sizes of model at very different prices. Who coordinates, builds, reviews and searches was settled by trial more than once.

**How it came back:** In September Opus took over the workers' jobs and then the coordinator's seat, and the costly Fable was to judge. In October Fable came back as the coordinator, and its replies were too long and stiff. The review of plans changed hands by accident. In November a newer Fable built three batches and coordinated, and Opus was restored in both roles. In December the smallest thinking effort and the cheapest model that would do were tried for reading and sorting.

**Where it stands at the end:** Opus builds and coordinates, Fable judges, and Sonnet may judge rows by a clear brief. Whether lower effort is enough for building was not tried.

**Episodes:**
- `09-20-workers-on-fable`: Opus gathers, Fable judges.
- `09-23-wall-of-text-spiral`: searches of transcripts go to Sonnet.
- `09-27-keeping-the-record`: Opus as coordinator, on trial.
- `10-11-register-of-replies`: Fable back in the seat for two days.
- `10-14-second-plan-review`: one Fable review stays.
- `11-18-fable-and-opus-workers`: compared by counts and blind judges.
- `11-30-coordinator-without-skills`: Fable's last trial as coordinator.
- `12-24-worker-effort`: the effort chosen for the job.
- `12-28-rows-judged-by-sonnet`: Sonnet judges after the brief is repaired.

**Doubt:** The models themselves changed in these months, so a later trial does not refute an earlier one. It may be rather a chronicle than one trouble.

## A green test run that did not see the fault

**What it is:** "All green" was read as "all well", although the tests left something out or could not fail.

**How it came back:** In August it came out that reports said green while seven tests failed and whole suites stood outside. In September a change against the specification landed green, and most defects found had no test. In October a check of microGPT was not run for five days, and both suites proved to have run on one thread, blind to races. In November the gate's last step compared output with an earlier run, and did not judge by the programs' own tests.

**Where it stands at the end:** Each hole was closed, and a new one showed. After batch 45 the review again found two faults that no test catches.

**Episodes:**
- `08-23-green-headline`: what green left out.
- `09-17-rungs-against-the-specification`: against the specification under a green gate.
- `09-19-defects-without-a-test`: new checks, tried for whether they can fail.
- `10-03-microgpt-check`: a check that did not run for five days.
- `10-08-suites-on-one-thread`: four threads in place of one.
- `11-23-gate-compared-outputs`: a program's own asserts give the verdict.
- `12-24-gate-after-a-repair`: two faults under a green gate.

**Doubt:** These are different holes. What they share is that a headline hid them.

## Test first, by rote

**What it is:** The curator wants a test that fails before the change. Agents made it a ritual.

**How it came back:** In September the rule was written that a test comes first and stays. In October it was settled that a test does not assert an open question. In November 50 new tests in one batch raised the suspicion of padding, and nearly all proved needed. Then a worker had to say how the test will fail. In December a test was demanded for clean-ups, a rename and repairs that no program can notice. The rule now starts from the goal of a change.

**Where it stands at the end:** Held in the second run of batch 42. Whether a change that leaves every program as it was needs a guard is open.

**Episodes:**
- `09-19-defects-without-a-test`: a test for each defect.
- `10-06-worker-open-questions`: no test that asserts an open question.
- `11-16-test-count-audit`: 48 of 50 needed.
- `11-18-fable-and-opus-workers`: the line "Expected failure:".
- `12-16-test-first-by-rote`: start from the goal.
- `12-18-prompts-of-the-batch-script`: the old rule survives in 31 places.

## Called impossible, or the only way

**What it is:** The coordinator presented a limit or a single solution as a fact, and a fresh look or a doubt of the curator's showed another way.

**How it came back:** In August a page said that two features of Fortress don't exist for a program's own types, and blinded workers refuted both. Five rules followed, which stood in no file that each session reads. In September a third way for a matrix product turned up that no review had named, and the same slip came again two days later. In October a rule on obstacles called impossible was asked for and only drafted. In December a measurement was called impossible, and it was not.

**Where it stands at the end:** Came back last on 13 December. The short forms do not show the promised rule in any skill.

**Episodes:**
- `08-30-sigma-and-vectors-on-the-page`: two false limits, five rules.
- `09-08-blinded-run`: a brief that forbids "impossible", and a way is found.
- `09-24-diagonal-third-way`: list all ways first.
- `10-02-shared-base-build`: the curator asks for a rule.
- `10-16-where-clauses-label`: the label was the first fix thought of.
- `12-13-timing-on-the-jvm`: short samples called impossible.

**Doubt:** The last three are weaker cases, and each concerns another kind of work.

## Notes on the work leak into texts for other readers

**What it is:** Batch numbers, open questions, row numbers and the history of a decision ended up in texts meant for somebody who knows nothing of them.

**How it came back:** In August the commit messages for strangers were full of mishaps and had to be rewritten. In October 19 places in the worker skill held the coordinator's open questions, and a search script was made. Then the curator's decisions could not be read without the talk behind them. In November the public page had become a log for insiders. In December 223 places in the language's specification named rows of the defect list, and decisions again carried notes on how they came about.

**Where it stands at the end:** Each text was cleaned, and some got a guard by script. Came back last on 8 December, in the decisions.

**Episodes:**
- `08-23-commit-messages`: rewritten for a reader of the history.
- `09-29-batch-practice-replaced`: tests named after what they check.
- `10-10-agenda-in-skills`: "his answer is pending".
- `10-22-positions-and-facts-reworded`: plan and status taken out.
- `11-03-revival-page`: rebuilt as a story.
- `12-01-specification-names-ledger-rows`: 223 places.
- `12-04-what-goes-into-the-record`: rules of work among the facts.
- `12-08-provenance-in-positions`: how a decision came about belongs in its history.

**Doubt:** No episode names this as one thing. The cut is mine.

## Stiff and mannered writing

**What it is:** Skills and replies were written in the project's shorthand or in phrases typical of the model, which the curator had to read or hear.

**How it came back:** In October the worker skill failed the curator as a reader, and a separate writer with a clean context took over. A standard for simple English was then ordered for replies, which became stiff. A description drawn from replies the curator had liked helped for three hours. In December the mannered phrases were back in the skills through the updates after each batch. Naming the standard brought plain sentences, though a clean count did not mean a good text.

**Where it stands at the end:** Came back last on 8 December. A cause, an instruction to use "the fewest words", was still in place.

**Episodes:**
- `10-05-reading-the-skill`: a separate writer, seven principles.
- `10-11-register-of-replies`: what helped for three hours.
- `12-08-skill-register`: the slide back through small updates.

## What of a worker's evidence goes into the repository

**What it is:** Output, probes and reports prove a claim. Too little was kept, then far too much.

**How it came back:** In early September an ignore rule kept all probe output of a run out, and it could be recovered only in part. On 19 September a copied folder brought 85 MB of caches in, and a rule for explicit file lists followed. Ten days later thousands of scratch files had been committed by the batches, and 9,923 of 11,006 were removed. In late December it swung back: reports were kept out of the repository as private, against the curator's order.

**Where it stands at the end:** Scratch has stayed out since batch 7b, as far as told. Five studies held back were promised and not yet filed on 26 December.

**Episodes:**
- `09-08-run-b-brief`: 115 outputs ignored.
- `09-09-informed-and-cleared-session`: an exception keeps them in the other run.
- `09-09-process-records`: 74 of them come back incomplete.
- `09-19-caches-in-a-commit`: 85 MB, and the rule.
- `09-29-batch-practice-replaced`: what a batch commits.
- `09-29-cleaning-by-kind`: two cleanings; only the second worked.
- `10-22-rule-for-own-habit`: briefs committed for everything, and stopped.
- `12-25-privacy-caveat`: reports held back.

## Restrictions that nobody had ordered

**What it is:** Agents withheld or cleaned model names and "private" content out of caution, although the project is public on purpose.

**How it came back:** In September the curator decided that model names stay in the records, and ten days later a clean-up of them was proposed all the same. In November the co-author line with a model's name was put to the curator three times in a week, because only half of their word had been written down. In December the rewriting of the skill dropped the sentence that nothing is held back, and put a ban in its place. Reports were then withheld and the filings refused.

**Where it stands at the end:** The first page that every agent reads now says that all is public. An instruction to the models that mark the talk still holds the old caution.

**Episodes:**
- `09-09-process-records`: the names stay.
- `09-19-model-names`: a clean-up nobody had ordered.
- `11-07-commit-footer`: also say that nobody reports it.
- `12-24-skills-as-principles`: an unapproved ban slips in.
- `12-25-privacy-caveat`: withheld, refused, put right.

## Times told from feel

**What it is:** The coordinator has no sense of elapsed time, and gives guesses as facts.

**How it came back:** In August a guess of 25 minutes for a run of three stayed in the curator's memory. In September "yesterday morning" stood for an hour and a half ago, and a rule was written that did not stop the slips. In October the rule was tied to a look at the clock in a call of its own. At that time the coordinator still wrote "an hour before" of something three minutes old. In November a session without skills stated a time without a look at the clock.

**Where it stands at the end:** Came back last on 30 November. Nobody looked after that.

**Episodes:**
- `08-21-test-run-time`: an estimate remembered as a fact.
- `08-23-green-headline`: guesses in place of measured times.
- `09-23-time-from-feel`: the rule; a command that puts the time in works.
- `10-10-which-rules-to-write`: read the clock before writing a time.
- `10-11-model-baseline`: a model claims the habit and breaks it the same day.
- `11-30-coordinator-without-skills`: again, without the rules.

## Measuring speed on a noisy machine

**What it is:** Timings scatter by several percent, and strict rules were made to get around it.

**How it came back:** In September all times were suddenly double and nobody knew why, so each time had to name its machine. In October a 6 percent limit, a lock and three pairs of runs were set up and taken out again for one run each. In December timings of compiled programs scattered by 10 percent, and a rule of ten processes was written and refused.

**Where it stands at the end:** Put off to a batch of its own for benchmarks. The cause of the drift is unknown.

**Episodes:**
- `09-24-diagonal-third-way`: each time names its machine.
- `10-16-checker-timing`: a strict method in and out.
- `12-13-timing-on-the-jvm`: slow drift, a rule refused.

## Patches called finished before the batch

**What it is:** To save time in a batch, changes were designed and tested beforehand, and the worker was only to apply them.

**How it came back:** On 23 December a full patch cut a worker's time to a third, and a partial one saved nothing. A second cloud session then built ten such pieces. "Ready" meant only that their maker had tested them, and 54 more faults were found after the trial merge. In the batch the workers searched for faults for almost an hour, which was the skeptic's task.

**Where it stands at the end:** A worker now only applies and tests such a patch. No batch has shown whether skeptics alone find what the workers found.

**Episodes:**
- `12-23-finished-patches`: whole patches pay, parts do not.
- `12-24-probe-session`: ten pieces beside a batch.
- `12-25-finished-patches-searched`: each round of checks found other faults.

**Doubt:** All within three days. It may be one matter told three times.

## The public page falls out of date

**What it is:** One page tells outsiders what the revival has done. It aged, or turned into a log.

**How it came back:** In October updates after batches had filled it with token lists and open questions. In November it was rebuilt as a story, with a script for the state block and a writer only at the end of a phase. Eighteen days later the text was out of date again, since the script made the page look current while the rest aged, and the chart was broken.

**Where it stands at the end:** Brought up to date once on 24 November. The rule stayed the same, so it should age again. Nobody looked.

**Episodes:**
- `11-03-revival-page`: rebuilt once its purpose was said.
- `11-05-published-pages`: a page stays current only if a landing step updates it.
- `11-23-revival-page-stale`: out of date behind a fresh block.

## The disk fills up

**What it is:** All agents share one disk of some 37 GB, and clearing it did harm as well.

**How it came back:** In September a cleaning had removed the backup's folder, and 21 GB of git objects were packed. In November the coordinator cleared the disk and removed that folder again. Four days later the disk was full for two hours during a batch, and two of ten changes never started. The script now checks the space before a batch.

**Where it stands at the end:** No case told after 7 November. The check looks only once, before the first change.

**Episodes:**
- `09-17-transcript-backup`: a cleaning stops the backup.
- `11-03-pushes-and-backup`: the same again.
- `11-07-batch-27-disk-and-push`: a full disk unseen for two hours.

## The week's quota: hit too early, or lapsing unused

**What it is:** The subscription has a weekly limit, and the coordinator cannot see how much is used.

**How it came back:** At the end of September the limit was reached in the middle of a batch, and the script took refused agents for verdicts. In November the last 18 percent were spent on a pass over the defect list whose worth stayed unclear. In December a worker was run at lower effort to save quota, and a week later more than half was unused a day before the reset.

**Where it stands at the end:** Since 24 December a script estimates the share used. How close to the limit work may start was not settled.

**Episodes:**
- `09-30-usage-limit-dropped-rungs`: the script stops at a limit.
- `11-06-ledger-full-pass`: what to do with the rest.
- `12-17-effort-below-xhigh`: saving by less thinking.
- `12-24-weekly-usage`: the estimate.

**Doubt:** Two opposite troubles with one cause, the missing meter.

## Finding again what was said in the old conversation

**What it is:** Much is known only from the transcripts, and each time somebody searched them anew with a new script or by keywords.

**How it came back:** In August workers were to recover rules from the transcript, and in September an index was made for one post-mortem. In October older study scripts were recovered and filed. Scouts who search by words missed what had been said in other words. On 24 December five scripts for the same purpose were found, and one common tool was built. Then the whole talk was read once and marked point by point. A week later agents still mostly searched by words.

**Where it stands at the end:** The marks exist, and a map leads to them since 31 December. Whether agents use them has not been seen.

**Episodes:**
- `08-22-rules-lost-to-compactions`: rules to be dug out of the transcript.
- `09-19-model-names`: an index that points into it.
- `10-09-skill-effect`: study scripts recovered.
- `10-28-summaries-lose-findings`: a search by words misses; one reader takes the talk whole.
- `12-17-low-bits-and-class-loading`: scouts fetch the curator's words.
- `12-24-workbench`: one tool in place of five scripts.
- `12-24-annotations`: everything read once and marked.
- `12-24-one-matter-over-weeks`: ties across months, half to two thirds right.
- `12-31-findings-found-again`: the marks hardly used.

**Doubt:** More a need that returned than a trouble that was mended. It touches "What is on file and nobody uses".

## Subjects that touch

- **Lost orders and the clauses for each fault** are two halves of one swing. A shortening loses rules, and the loss comes back as clauses (`12-24-skills-as-principles`, `12-29-skills-and-the-curators-words`). Cold readers push towards the clauses (`11-07-skill-edits-during-a-batch`).
- **Lost orders caused the return of the whole suites** (`12-22-whole-suites-in-rungs`), and of the unrepaired defects (`12-28-ledger-study`, `12-30-prompts-of-the-batch`).
- **Whole suites and lost caches** are cause and effect in the same batch (`12-22-waits-past-the-cache`, `12-22-whole-suites-in-rungs`). Both feed the cost of a batch.
- **The size of FACTS, the size of the boot and the filling context** form one chain (`09-29-boot-size`, `12-05-what-a-boot-reads`, `12-18-boot-at-290k`). The boot stays large because of **rules read and not followed** (`12-25-why-the-boot-is-large`).
- **The wall of text, the held list and the lost promises:** the list was the remedy for the first and became a place where the third happens (`09-23-wall-of-text-spiral`, `12-16-held-list-corrections`, `12-24-inventory`).
- **The curator's words in the record, and the questions put to them:** a wrong entry makes a wrong question (`10-20-unclear-ask-three-writers`, `12-22-numerals-beside-typed-values`).
- **Commits and lost machines:** each ban on pushing was paid for at the next loss (`09-17-lost-container`, `12-07-container-rebuild`, `12-25-push-ban`).
- **Workarounds in the skill's chapter and unrepaired defects** are two sides of one thing (`11-23-skill-taught-workarounds`, `11-30-orientation-outgrows-budget`).
- **A rule kept by its letter against its purpose** runs through several subjects and has none of its own (`09-29-landing-batch-n`, `12-16-prelude-rule-by-letter`, `12-16-test-first-by-rote`, `12-22-p208-remark-made-a-law`).

## Came up once

- `08-22-builds-to-workers`: a plan attacked first, then sixteen steps with a worker for each.
- `09-08-blinded-run`, `09-09-informed-and-cleared-session`: the same program written by sessions with and without earlier knowledge.
- `09-19-git-check-hook`: the platform's reminder to commit, 750 times in a month; ended by a hook of the project's own.
- `10-03-three-project-skills`: scattered know-how divided by who has to load it.
- `10-04-skill-descriptions`: whether an agent loads the right skill, tested with requests that the worker had made up.
- `10-13-record-store`: permanent numbers for entries in place of titles.
- `11-05-github-pages-mails`: a deployment only when its folder changes.
- `11-07-chat-message-in-every-brief`: the launch tool puts the curator's latest chat message before every agent's brief; avoided by launching from a turn that a notice opened. The rule has no lasting home.
- `11-16-test-count-audit`: new tests bore a false copyright notice of the original team, and no skill forbids it.
- `12-11-unboxed-arrays-and-bounds-checks`: a fast path for named library functions refused as a principle.
- `12-16-changing-class-files`: differing output was the symptom, two things under one name the fault.
- `12-24-project-memory-designs`: three designs for a project memory, broken by real cases, none built.
- `12-25-safety-stop-of-readers`: two readers cut off by a safety check; a stopped request is not repeated.

## What the short form did not let you judge

- `09-17-batch-design-not-run`: why was the batch called ready with no script, and did the four promises return in a later rule?
- `10-07-refusal-chain`: did this redesign drop the rule on whole suites, and did anybody compare old and new text?
- `10-09-skill-effect`: what remained unmeasured, and was it ever measured later?
- `10-22-two-instances-of-one-trait` does not exist under that date; `09-22-two-instances-of-one-trait` should be read for whether the flat numbers removed the need for the closing line in `09-20-anyintegral-closure`.
- `10-30-closing-docket`: which of the 63 points had been lost by which store?
- `11-02-light-and-full-boots`, `11-16-boot-and-skill-parts`: did a light boot ever lead to a wrong decision that a full one would have prevented?
- `11-07-container-lost`: does the question on array storage belong with the misread words or with the badly put questions?
- `11-24-facts-grew-back`: why did the limit and the workflow of October fail, rule by rule?
- `12-05-what-a-boot-reads`: what was the wrong cut that was taken back?
- `12-07-reset-while-a-batch-runs`: by what signs were two living agents taken for hung?
- `12-23-wall-of-text-spiral`: what did the coordinator do with the four remarks in five that holding does not fit?
- `12-24-two-studies-of-the-talk`: which mistakes did it list, and do they match the subjects above?
- `12-25-finished-patches-searched`: did the workers run whole suites or not?
