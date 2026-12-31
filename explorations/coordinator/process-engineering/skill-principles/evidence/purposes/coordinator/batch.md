# What the coordinator's parts on a batch and on planning the road are for

This is for the writer who writes `references/batch.md` and `references/road.md` anew. It gives the purposes, each with the curator's messages under it. The facts (terms, paths, commands, forms) are in `../coordinator/batch.md`.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers. It is the reader of both parts.

**batch, run, rung**
: A batch is a planned set of changes to the tree. It goes through the batch workflow in one or more runs. One change is a rung, with its own worker.

**skeptic, judge**
: In a run, the skeptic attacks a rung after its worker and mends it. A judge rules where the two disagree, or where the merged code fails.

**gate**
: Stage that runs every test once on the merged code. Its result is green, or it names red lines.

**PLAN, review queue, FACTS, POSITIONS, gap ledger**
: Files of the project's record: the working plan; the questions that wait for him; the facts; his decisions; the known gaps of the tree, one row each.

How to read a purpose:

- **Moment:** when the coordinator should think of it.
- **Protects against:** what happened, or would happen, without it.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "The coordinator's word alone" means that no message of his stands behind it in the sources.
- **Approved words:** he said yes to the exact sentence on his page. The sentence is quoted. If the writer changes it, he has to see that.

The reader has the coordinator skill's `SKILL.md` in its context. That file holds already: what waits for his go; that one go covers every run of a batch; the three ways in which a question reaches him; the order of an ask; what he is told while he is away. Purposes 6, 7, 14, 16, 20, 22 and 24 touch it, and should not say it again.

Who does a step matters here. Most work of a batch is done by the script and the roles' files. What is left to the coordinator: the planning, the go, the launch, the look at the run, the main tree, and the steps after the landing.

---

# Part one: a batch

## Planning it

### 1. A batch goes somewhere: it has one aim, and PLAN sets it

**Moment:** the coordinator briefs the planner of the next batch.

The last review always leaves a list of loose ends. It is long, near and easy to take up. A batch made from it is busy and moves nothing. So the aim comes from PLAN, the brief names it, and the batch's record says how the batch gets nearer to it. The list of the last review is one thing that the planner looks at.

**Protects against:** his decision of 17 November, to take the piece that microGPT needs first, got lost in the work for three weeks. A study of 7 December traced how.

**His words:**
- `72265392-7f9d`, 12-07 22:24: "I have approved ALL drafted changes."

**Rests on:** the coordinator's proposal, which he approved.

**Approved words** (draft 136, unchanged since): "Have the planner plan each batch toward PLAN's next target: the next result that its phases set. Name the target in its brief. Have the batch record say how the batch moves toward it. The post-batch review's list for the batch after is an input to the plan, not its target."

### 2. The code is looked at before more is built on it

**Moment:** before the planner starts.

Each batch adds to the compiler. If a thing is decided in several places, every worker adds its case at each of them, and in the end nobody can change it. So somebody reads the code that the next aim needs changed, and asks two things: what is decided in more than one place, and what has no design yet that a worker could build. The first becomes a rung that brings the places together, before anything rests on them. The second gets a probe before the planning, so that the planner has its result.

**Protects against:** the representation of the built-in types was written in twelve places.

**His words:**
- `23b705a9-8c39`, 12-14 07:56: "the result of the workers doing changes to the compiler is large spaghetti code, where they go in and make if, else, and special cases instead of like writing good architecture into the compiler" and "it will collapse under its own weight if we do not consolidate"
- `48d18d5b-455e`, 12-22 07:18: "what I would rather spend time doing is before batches reviewing thoroughly the code quality for technical depth and having better design for a well-rounded architecture"
- `e16375b5-253d`, 12-20 09:50: "not everything needs a probe, but complex things needs probes"

**Rests on:** him. The two lists that the reviewer is asked for are the coordinator's. The decisions stand as P-204 (consolidate first) and P-205 (a complex rung starts from a design).

### 3. A worker in a batch gets a task whose decisions are taken

**Moment:** something in the plan is still open, and it is tempting to let the rung find out. `road.md` has the same purpose for a design question that a probe can answer.

A worker that has to choose will choose, and everybody sees the choice only when it has landed. So a question that a probe can answer is answered while the batch is planned. If the choice is still his after the probe, its result goes to him as an ask. Work whose decisions are open waits for a later plan. The best case is a patch that a probe finished: then the rung shows the test, applies it, and the skeptic goes at it.

There is a limit. He does not want everything done in probes before a batch. A plain repair goes to a rung as it is.

**His words:**
- `b0eaea4e-aa05`, 09-22 06:16: "we leave a decision to worker and then have to review it after the fact. So if, if there are known decision forks, which we can evaluate using probes, we should be doing these … during this planning phase."
- `e3173ab4-3766`, 12-08 22:32: "probes that do heavy work, like prototyping something that's on the path to GPT, so that we can brief the next batch about how to tear down another wall"
- `037815e4-fb1a`, 12-23 16:54: "so that we in the run just apply the patch and do not let it improvise?"
- `fb5b4c77-42bb`, 12-23 17:20: "I don't want to do everything in probes and everything have reserved, and what's the point of the climb batch?"

**Rests on:** him.

### 4. A batch is full when it starts, and closed

**Moment:** the plan is made. Again when a run finds something, and again when a rung falls out of a run.

Full: a run costs hours of gate and review, whether it holds three changes or fifteen. So everything goes in whose decisions are taken, which helps the project and which can be merged. An empty place on the machine is waste as well. If a rung drops out before its run starts, one from a later run of the same batch moves up, if it stands on nothing that has not landed and shares no file with the others. If none fits, the run starts without it.

Closed: what a run finds adds nothing to the batch. A gap in the tree becomes a row of the gap ledger. Other work goes on PLAN's list for the next planning, where it is weighed against everything else. What the batch's own rungs broke is not such a find: it is repaired now (purpose 13).

The number of rungs is fixed by the launch, not before. The reviews of the plan may still change it.

**Protects against:** climb batch 42 grew from run to run, each fed by the finds of the one before. A run on 23 December had three rungs on four places, though the next run held two that would have fitted.

**His words:**
- `b922d577-e452`, 11-07 05:29: "if they were well defined and not in conflict, why not include all work that moves us forward in a batch? But if there would be a risk to merge, I'd delay it to deconflict a batch landing."
- `48d18d5b-455e`, 12-22 07:18: "An endless run is a bad idea." and "not as an ever-growing self-feeding loop"
- `00f6703c-f518`, 12-22 07:19: "We design run packed with many rungs, but that number of rungs is fixed and not self-extending into next run"
- `c007e1be-01d0`, 12-23 22:43: "So we didn't take advantage of 4way parallelism? Why? Didn't you have any filler rungs?"

**Rests on:** him (P-207). The coordinator's: where a find goes; that a rung may move up, and on which terms; that the launch and not the end of the planning fixes the list.

### 5. Changes that meet are brought together before the run, not by the merge

**Moment:** two rungs of a plan touch the same thing.

Every rung starts from the same commit and sees nothing of the others. The merge is late and dear, and the agent there may not guess. So whoever plans asks of each pair: do their edits collide, does one need the other, do they pull the same behaviour in two directions? Edits that collide don't go into one run. A rung that builds on another's code goes into a later run. A rung that would be wrong on `main` without the other says so in its entry, and then it lands with it or not at all.

Two finished patches that may touch each other are tried on one tree first, by one worker.

**His words:**
- `c4ecef4d-68a6`, 12-18 04:59: "split the climb batch 42 into several runs with dependent steps separated, the dependent rungs separated in different runs, we'll shove it in"
- `de49d567-948d`, 12-23 16:56: "yes, do the rehearsal before the launch"
- `fb5b4c77-42bb`, 12-23 17:20: "You keep telling me that each of them is changing different files, and I keep believing you up to the point that I still don't understand why, so I ordered a rehearsal."

**Rests on:** him for the split and the trial on one tree. The coordinator's: what counts as a collision, and the field that ties two rungs. **Take care:** see "What contradicts", point 3, on what that field can do.

### 6. He says go, and he knows what lands with it

**Moment:** the plan is ready and the coordinator wants to launch.

A batch changes the tree that he answers for. So it starts on his plain word about this batch, and an answer about something else is no such word. He can only answer for what he has seen. So the message that asks names the choices that were made in his place, and what of the team's own code will go. Before the launch he also looks through the principles that the coordinator drew from the talk (`core-3.md`, 5), so that the batch's workers find in POSITIONS those that he takes.

**Protects against:** climb batch 43 was launched on his answer to another question. The same batch deleted 19 files of the team's. He learned of it afterwards and had them brought back.

**His words:**
- `15735804-0b65`, 12-23 05:02, on "I took your answer about four as the go": "How can it be misconstrued as that?!"
- `ee96fb5e-f278`, 12-23 03:08: "I would like to go for launch climb batch 43. But I worry there are landmines, that do need my judgment."
- `e7440cba-d036`, 12-23 13:18: "I'm disappointed in the deletion of those 19 unused source files. … They show the original team's way. … That was misguided policy. Decision by you."
- `1bb85f68-c80b`, 12-23 13:25: "We are the custodians of their legacy." (now P-210: the team's work is studied before it is removed)
- `68bdedcf-9fee`, 12-24 15:22, a go in advance, for the batch at hand: "Yes, you have a standing go for the batch run after proper planning."

**Rests on:** him.

**Approved words** (24 November and draft 234): "Launch the batches in PLAN's order, each on the curator's go, once the batch before it has landed and its own batch record has no open question, apart from one taken at its default (below). In the message that asks for the go, list each default that the batch lands and each piece of the team's code that it deletes." One word, "overnight", was struck after his approval, at his order (`a0d0cb5b-ec88`, 11-24 15:40).

### 7. A question of his doesn't hold up a launch, unless it is one that can't be taken back

**Moment:** the batch's record holds a question that is his, and he has not answered.

His reading time is the scarcest thing. A choice that can be undone lands as the planner recommends, and he turns it round afterwards if he wants. Its question stays in the review queue until he answers. This gives no licence to be silent: a question that is known early is put to him early, while other work runs, and the message that asks for the go names what stands open.

What does hold: a choice that goes against his word, one that can't be undone, and one on which the next run rests while nobody can answer it with confidence.

**Protects against:** launches that waited for answers. On the other side: choices of weight that he never saw.

**His words:**
- `8411c847-40a8`, 11-17 06:39: "You had defaults from the planning phase. And when they land, I'll review them … Don't delay the launch of batch. Start it with the original planner defaults."
- `b450b753-dfd8`, 11-24 00:20: "approved for the next batch with planner's defaults after Fable review."
- `a0d0cb5b-ec88`, 11-24 15:40: "You will correct or strike the batch parts, put it to the curator first."
- `e16375b5-253d`, 12-20 09:50: "If they are load bearing for the next run, then we will pause between runs until I answer them. If they can be confidently answered, that the defaults work well on Fable's recommendation, the practice of default goes in and I can revert it post landing"

**Rests on:** him. How the pieces fit is the coordinator's reading, told in review-queue item 630. The old rule sends another batch in place of one that is held. That batch landed long ago: "What contradicts", point 1.

### 8. Somebody strong who didn't make the plan reads it before it runs

**Moment:** the batch's record is written.

He doesn't read the record himself. A review by Fable is written for him in its place. What it asks counts as a question of the batch. The reviewer may mend the record while it reads. It needs no go of its own. The first question is whether this is the right job; `delegating.md` says that for all large runs.

**His words:**
- `4c939dca-c60d`, 09-26 00:44: "Also let Fable review coordinator/CLIMB-BATCH-4.md before we launch it."
- `830987d4-c486`, 10-14 00:19: "No. Let Fable review the batches."
- `23161b8d-b0ab`, 10-27 07:47: "It is okay when Fable modifies the badge brief."
- `125b7eef-5e28`, 12-24 16:30: "Make sure you are doing the right job first. Have it also be reviewed by Fable. That's a standing order for large, expensive runs."

**Rests on:** him. Where the review's file lies is the coordinator's.

### 9. He sees on his phone which batch is running

**Moment:** each launch, also the second run of a batch.

In his app every run of the batch carries the name of the script file. One line in the script is the only place that says which batch and which run it is, and what it changes. It has to be new for each run, in words that he can read.

**Protects against:** climb batch 43 ran under the line of climb batch 42d. Both runs of climb batch 44 had one fixed sentence.

**His words:**
- `73e95c93-7b13`, 12-20 17:58: "don't have a good simple readable title … Can you get a grip on that before next launch?"
- `66fa2837-af34`, 12-21 01:01: "No need to copy the script to name it in chat."
- `8155a505-3bfb`, 12-24 06:34: "practice for naming or giving a description to the climb batch has slipped again. … And then write it into the coordinator skill so that it doesn't slip again."

**Rests on:** him. The scenarios script now refuses a launch whose line is missing or another run's, so the tool guards most of it.

## The workflow itself

### 10. A lesson goes into the script or a role's file, and only what belongs to the batch stands there

**Moment:** a batch went wrong somewhere, or a role's file is about to grow.

A fault that is told to nobody but the coordinator comes back in the next batch. So it is mended in the script, the manual or the role's file, between two batches, since an open run must find its messages as they were.

A role's file says what this role is for, what it gets and gives back, and who builds, checks, commits and pushes. How a worker works stands in `fortress-repo`, which every role loads. If it stood in both, the two would drift apart, and a worker with a detailed file stops looking at the skill. Before a rule is taken out of a role's file, somebody makes sure that the skill has it.

**His words:**
- `ac255df2-8712`, 12-19 10:34: "the workflow prompts should not be restating what is already in the Fortress repo still"

**Rests on:** him for the double text. The line between the two kinds, and the look before a cut, are the coordinator's.

### 11. Nothing is built or run twice on the same code

**Moment:** a stage is added or changed, or a batch is prepared.

He was angry about hours of machine time that gave a result which was there already. So one build of the starting commit serves all rungs, and each stage uses what another one has made. For that build to be worth anything, nobody works in it. Each step has as few workers as it needs. A stage that does measure again has a reason of its own, such as a skeptic who doubts the number.

**Protects against:** four rungs measured again what the gate had measured, 87 minutes, with the same result. In climb batch 42d four of eight workers compiled the whole library on code that nobody had changed.

**His words:**
- `de918828-5c79`, 09-28 07:11: "It is a failure because you are wasting resources on remeasuring."
- `fbc4de1e-9197`, 10-02 19:27: "We just mechanically take the latest … build and share it between each rung … from the same baseline. Like I want to eliminate all waste of this type."
- `0e7a05a9-48b6`, 10-02 19:50: "We don't want to re be rebuilding stuff that doesn't need to be rebuilt."

**Rests on:** him.

### 12. The rungs learn Fortress from what the planner gives them, so somebody checks that they read it

**Moment:** the planner writes the manifest. Again after the landing.

No agent was trained on Fortress, and its habits from Java and Scala mislead it. The planner knows the whole field, so it gathers for each rung what this rung has to know. It is a help, not a test: he did not want the worker to prove that it had read. It is written in plain neutral words, without his name in it.

A briefing that nobody opens helps nobody. So the review after the batch says how many of the agents that had one opened it. The aim is all.

**His words:**
- `e5e7f436-fc4a`, 09-27 06:20: "80% of workers using the map. We need to get back to that level."
- `30fba54f-bead`, 09-27 09:07: "I disagree with the procedural enforcement here … it's giving the agent … side quests that it's graded on"
- `e915d598-06d5`, 09-27 09:10: "we are working in a foreign language that the agents are unfamiliar with and they must learn in context"
- `b5b1a42e-c92b`, 09-27 09:12: "I am … trying to stay humble and I don't want to see my name in there multiple times. Like, make this neutral."

**Rests on:** him. That the aim is all, and how it is counted, is the coordinator's. In the last two reviews that count it, every agent had opened it, so this could be a line in what the reviewer is asked.

## What a batch does with a fault

### 13. What is broken gets repaired, and the batch goes on until it is

**Moment:** a judge has ruled, or a run came back without landing.

A batch is one large ship. It isn't taken apart to find the green pieces, and it isn't given up at the first failure. The cause is found for the whole, mended on the merged code, and tested again, as often as it takes. It ends without landing only when the question is truly his, when a rung's approach is wrong, or when the repairs go round in circles.

The coordinator's part is what comes after: such an end goes to him at once. If only the script or a role's file stood in the way, the coordinator mends that and the run goes on from there. That is no question for him.

A red line is a sign, not a verdict. The judge asks if something is wrong with the code. If it can show that nothing is, the line is cleared, and nothing runs again for it.

**Protects against:** climb batch 44b ended at its second gate, on a line that the first had shown. A judge stopped a run because the number of tests had fallen, though the reason was known.

**His words:**
- `c61064a7-8e2a`, 09-17 17:06: "we should identify the source of the conflict holistically and rework that part in the merged … batch. Not that we are doing bisection of commits."
- `fa9a99ed-f776`, 12-23 17:00: "I do not understand how the judge could be so stupid and myopic, stopping the whole run because the count of tests decreased. There is a reason for it."
- `ab69670a-8ff0`, 12-24 13:20: "allow more than one repair? Everything broken needs to be repaired."
- `5603c546-d1d8`, 12-24 15:17: "make the judge use common sense and run only what changed after such repair in a gate"

**Rests on:** him. The limit of eight rounds is the coordinator's. The stages, the judge's choices and what runs again are in the script, the manual and `judge-tree.md`. The coordinator needs from it only what it does itself.

### 14. A small thing doesn't stop a large landing

**Moment:** a review found something, or a rung reached a kind of change that he wanted to look at.

What can be undone lands, and he looks at it later. A change that he wants to see is told, not asked. A thing that needs no decision, such as an output that nobody can explain, becomes a row of the gap ledger. A fault that the review of the merged code found and the repair left does not hold a batch whose tests are green: it goes to the review after the batch, which hands it to the next planner. That review of the merged code happens once in each run (the coordinator's word).

A repair that the specification, the library or a decision settles is work and not a question, also if it reaches into a file that the rung was not given. He is told of the file, no more.

**His words:**
- `148c2212-db8b`, 09-27 05:47: "They are reversible things I can review later. Don't block start of next batches on these."
- `5b86db56-5aab`, 09-29 08:40: "we are stopping the highway traffic because of a car's missing blinker" and "small failure in, in a rule should not be blocking … Landing large ships like this."
- `e6fdf2cf-c15f`, 11-07 14:05: "it doesn't stop on such a stupid reason. When it was fixed, then it should land."

**Rests on:** him.

### 15. The strongest judge comes when a judge is asked a second time

**Moment:** none for the coordinator. The script chooses.

The maker and its critic can't settle their own quarrel, so a third one rules. The first ruling is Opus's. If the same rung or the same merged code comes back, Fable rules.

**His words:** `4c939dca-c60d`, 09-26 00:44: "Second ruling is for Fable."

**Rests on:** him. It is built into the script (`judgeTier`), and `delegating.md` lists it among the uses of Fable that need no go. A fact in half a sentence is enough. The same holds for what the skeptic does: `skeptic.md` says it.

## While it runs

### 16. While the batch works in the main tree, nobody else does

**Moment:** the coordinator is about to commit, push, or write the boot note while a run is on.

The rungs have trees of their own, so for the first hours the main tree is free, and work goes on there as always. Then the merge begins. From then on the gate tests exactly what lies in that tree, and any other commit is untested code or a push that fails. That lasts until the batch has pushed. The boot note is no exception, nor is the review queue or the record. What comes up meanwhile, such as a decision of his or a promised question, waits in the coordinator's context and is written in the first turn after the push. So a compaction has to wait for the push as well, or it would take these with it.

He wants no more rule than this. A finer one, with windows and lists of who may write when, he threw out.

**Protects against:** on 20 October the commit "Boot note: the next check-in" took a rung's change with it and pushed it before the gate.

**His words:**
- `3a5a0b18-c2a2`, 11-07 07:17: "Only gather phase of the landing is sensitive to main tree changes, AFAIK."
- `95ee1f72-2805`, 11-07 10:36: "You are thinking about theoretical issues where none exists and getting tangled in complicated rules. … Simplify the thing as it was before."

**Rests on:** him for the first half and for its simplicity. The freeze from the merge on is the coordinator's rule of 20 October.

### 17. A run can be found and continued by somebody who remembers nothing

**Moment:** just before and just after the launch. Again at a boot, after a stop of the process, and at the weekly limit.

A compaction takes the run's ID out of the coordinator's head. A file holds it, with the IDs of the reminders, and the boot note says where the file is. The note has to say so before the launch, because it can't be written later (purpose 16). What the agents did is on their branches, so a stop costs little and a run goes on where it stood. No rung is given up because the week's tokens ran out.

For how far a run is, there is a script. Nobody opens transcripts for that. At a boot, the part of the batch's record that is written for him brings the coordinator back into the matter.

**His words:**
- `4d3a8f04-7d2c`, 09-27 20:28: "If it stalls for a bit, I hope we'll recover without interruption. No need to complicate our runs with synchronization."
- `df0ea447-86ad`, 09-29 20:42, on the branches: "the commit discipline in a branch should not be different from what you will be committing to the main"

**Rests on:** him for the recovery and the branches. The file and its place are the coordinator's. `delegating.md` and the manual, "A resume", hold how to resume.

## After it has landed

### 18. A push that waits holds up only itself

**Moment:** the batch's result says that the push is held.

The push is held when somebody has to look first. Meanwhile everything goes on that needs no push: the clean-up, the lines for him, the review. Only what needs the pushed commits waits, among it the workflow that brings the record in line, since it pushes `main` itself.

The review after the batch then says whether any landed change must stay off `main`. If it finds nothing, and the reason for the hold can be undone and doesn't go against his word, the coordinator pushes without asking. In every other case he decides.

**Protects against:** after climb batch 20 a review and a writer waited 2 hours 40 minutes for answers that had nothing to do with them.

**His words:**
- `2e0114a5-1536`, 11-07 13:56: "What was holding the push? You have a go."
- `fe9b7824-ac1c`, 11-07 14:14, his choice, in the coordinator's words that he quoted: "Lift it once the review finds nothing against the push. I push without asking you again. If the review finds something, I bring it to you first."

**Rests on:** him for the push without a second question. That only the push waits is the coordinator's.

**Approved words** (draft 33, `761870a5-4a17`, 11-07 23:24, "Read all. LGTM"; these two are unchanged): "If the batch's push is held, have the reviewer end its review with one line. The line names each landed change that must not reach `main`, or says that there is none." The sentences around them were rewritten on 23 December without him. **Take care:** see "What contradicts", point 2. As the script stands now, the case in which the coordinator may push by itself hardly comes up.

### 19. The two counts of the compiled checker are told and explained, not feared

**Moment:** the results of the gate come in, and the review is briefed.

They show how far the compiled path is from reading the interpreter's library, and that is a stage of the road, not a test. So a rise fails no batch. But a rise that nobody can explain hides a mistake. So the review names, for each row that is new or higher, the change of a rung that caused it.

The same holds for a line of the team's tests that a rung rewrote so that the test still checks what it did. It may hide that the language now behaves otherwise. So each one is shown, before and after.

**Rests on:** P-39 for the rise. The review's two lists were approved on his page on 24 November (`904d9699-f69a`), and reworded since. Both counts stand at 0 since climb batch 44b (F-53), so this purpose is now small. It ends with the switch-over. What it asks belongs with the brief of the reviewer (purpose 20). **Take care:** the stage of the first count can turn the gate red after all, "What contradicts", point 5.

### 20. After every batch, one reader who made nothing of it looks at what landed

**Moment:** the batch has landed.

The rungs were judged one by one, by agents in a hurry to land. One fresh Opus reader looks at all of it together: does it agree with the decisions, is it done in the library's own way, what did the agents miss and why, what did they do twice, and did every open thing find its place? It changes nothing. Its list is what the next planner starts from. One review, not two, because he found the price of one worth it.

It also names each new place in which the compiler decides something that it already decides elsewhere, as work for the next batch (purpose 2). Without that look, the scattered places grow again unseen.

**His words:**
- `cd24532d-1ede`, 09-28 14:31: "Yes, run the conformance review after every batch."
- `1ae52c73-b21e`, 09-28 14:32: "If … these two review passes can be combined into a single one, well, the amortized cost here is well worth the benefit."
- `23b705a9-8c39`, 12-14 07:56, on spaghetti code: see purpose 2.

**Rests on:** him. What the reviewer lists is the coordinator's.

### 21. He knows what a batch cost, with what came before and after it

**Moment:** the review after the batch is briefed.

The run is only one part of the price. Preparing a batch and bringing the record in line afterwards cost too, and nobody sees them. So the review counts three stretches of time apart. The numbers for each role explain the run. They are no substitute for the three sums.

**His words:** `6f4f21e8-8f34`, 10-14 09:21: "did we, how much preparatory work are we doing? And are we costing these?" and "I do not want to change these, just to understand this better."

**Rests on:** him for the wish. The three spans and the way to count are the coordinator's, approved with the whole page (`8d131a68-8f0a`, 11-05 11:13).

### 22. The record comes in line by itself, and the coordinator judges the result

**Moment:** the review after the batch is committed.

One workflow does all that follows: the facts, the decisions, the plan, the queue, the chapter on how the revived language differs, the worker's skill, his pages. It commits and pushes on its own. The coordinator does not hold its work back, pick from it or do it beside it. It reads what was committed and asks one thing: would I have done it otherwise? When that has gone well for some time, the wide reading stops. What changed in FACTS and POSITIONS it still reads, because it decides by them.

What stays with the coordinator is judgement. A new rule for the skill that a writer proposes is weighed: what it guards, what it costs, whether the skill has it. Then it is taken or dropped. A text that the workflow held back is decided like any other thing. If the run stopped, its README says what to do.

**Protects against:** a coordinator that spends its head on the filing. Rules that got into the skill because a writer listed them.

**His words:**
- `daa588c7-4cd3`, 11-03 06:20: "You should not hold the workers' work and then cherry picking the result." and "Would you have done something else differently than the workflow? That's your task." and "if everything is fine, we stop the review practice because we rely on the behavior encoded in the workflow itself"
- `c04797b8-38a5`, 11-06 09:52: "Let coordinator be the judge. Do not blindly follow writer's recommendations."
- `b843890c-ec32`, 11-06 09:55: "let the landing batch change the skill MD router when needed"
- `e87fc993-df15`, 11-03 06:10: "on landing, you just need to read what changed"

**Rests on:** him. That the reading of FACTS and POSITIONS goes on is the coordinator's.

**Approved words** (draft 14, `6330babe-a3a9`, 11-06 10:42, "LGTM", unchanged since): "The writer also brings in line the sentences of `fortress-repo`'s `SKILL.md` and other parts that the landing's changes to FACTS and POSITIONS made false, and no others. A new rule, or a change of a rule's meaning, is not made in the workflow: the writer lists it for you in its reports, `writer-1.md` and `writer-2.md` …"The method"). Name the rules that you dropped, with their reasons, in one line of the message that sends the curator the one line for the page of `fortress-repo` changes (below)." And from draft 214, 12-24: "Decide each held section of the orientation update, in its `queue.md`, as any decision: only one that is the curator's goes in the review queue."

Most of the old step describes what the workflow does, stage after stage. Its README says all of that. The coordinator needs the call, when to make it, what not to do beside it, and its own four acts afterwards.

### 23. He hears each decision that landed, in one line

**Moment:** the batch has landed.

He answers for what is in the tree. One line is enough for him to stop a choice that he doesn't want. More would not be read. What changed for a program stands in the review, in the section written for him.

**His words:**
- `c95d99f3-2ca1`, 09-22 05:21: "I need to know what you did. And I need to be aware of, of those choices and decisions because I am the one carrying the responsibility for the consequences"
- `f4a21c99-393e`, 10-31 08:19: "It is nice to be aware of what changed, but these do not require my approval."
- `ee93986a-7e0e`, 11-23 23:02, on a report that was proposed in place of the line: "you are introducing new complication into the process"

**Rests on:** him. `SKILL.md` has the rule. Here it is only the place in the order.

**Approved words** (24 November): "Name each decision that landed in one line."

### 24. Two small chores that only the coordinator can do

**Moment:** first and last after a landing.

- **The agents' to-dos.** The agents write to-dos into one list that every agent of the session is shown. Over some batches the heap took up to 15 % of what the agents read. He did not want them forbidden, but swept. `979db37f-b282`, 10-20 06:58: "If the natural instincts of the workers is to use it, we should not forbid the task list. Let them work on it. But when the batch lands, I don't know which phase of the workflow should just like sweep the done tasks away from that list." He agreed to the one line in the steps, since a compaction had made the coordinator forget it (`205cf687-b552`, 10-20 12:07: "Sure. Go ahead."; it answers a neighbouring question, and `sources.md` takes it as the yes to this one).
- **Which rung served which phase.** His widget on the phone shows how the phases overlap, and reads one row for each landed rung. The planner names each rung's phase, since it knows best what the rung is for. `e554e485-87db`, 12-15 06:03: "when we are planning the next batch workflow, we'll going forward, we'll classify each rank as belonging to phases 4, 5, and 6". After climb batches 42c to 44b the rows came in with the record landing or the routing, so the coordinator only looks if they are there.

**Rests on:** him. Both could move into a workflow. That is a change of a tool, not of the text.

---

# Part two: planning the road

### 25. What is open stands in a file, and he gets it when the work needs it

**Moment:** a question comes up that nobody can answer now. Again when the coordinator picks the next one for him.

What only the coordinator knows is gone at the next compaction. Then he is asked twice, or never. So each open question has one place, the review queue, and beside it the work that waits for it. That second part gives the order: he is asked first what the most later work rests on, and a parked thing is not brought up before the work gets there. Before anything goes to him, the coordinator looks whether the team's later word, the library or the other languages settle it already.

**His words:**
- `82f83110-ef58`, 11-24 10:02: "we are specifying the review queue to be used as a single place to store open questions. It gains identifier that can be used as a reference from other places. … Otherwise, approved as drafted."
- `08e339b2-bde5`, 10-20 06:34: "I don't want just have things parked in a list that we never look at. What and when will we deal with those?"

**Rests on:** him.

**Approved words:** "`explorations/coordinator/PLAN.md` holds the phases and the parked items. Keep every open question in the review queue, with the work that needs its answer, and none only in your context." and "Ask for the curator's answers in the order that `SKILL.md`, "The curator's role and decisions", gives, after you check each question against the three principles." And of 24 November, 00:10: "When the work reaches one, it gets a review-queue item."

### 26. A design question is answered from the evidence, and the team speaks first

**Moment:** there is more than one way forward in the language or the library.

The revival finishes somebody else's design. So the answer is looked for in what there is: the mathematics, what the two paths do today, the specification, the library, where the team left Java behind, other languages, the history. Then comes what follows from his principles, and only then somebody decides. The nine steps are a list against forgetting one of these. They are no ranking: `SKILL.md` says what weighs more.

What is wanted is one rule that covers the language, found in type theory, and not a special case on top of the last one. He says of himself that he can't be the source of such a rule.

**Protects against:** a hodgepodge of small rules that break something elsewhere. Questions put to him that the library had answered.

**His words:** `f9784ac0-3126`, 09-28 13:51: "we probably need to reach more into the type theory and what other implementation … languages are doing in their implementations, because I, I cannot be trusted to derive a rule that wouldn't break the whole system and be a hodgepodge of edge cases."

**Rests on:** him for the one rule and its source. The nine steps are the coordinator's list from the early protocol. He knows them by that name.

### 27. An obstacle goes into the plan by its cause, not by its message

**Moment:** a run failed, and the failure is about to become a wall in PLAN or the aim of a batch.

Two failures with the same message can have two causes, and one of them can be a mistake of the script that ran the program. A batch that is aimed at a wrong wall is lost. So a probe first makes the program small, until the cause shows. Then it is a row of the gap ledger, new or known, or it is no wall.

**Protects against:** a script had not compiled one component. Its message looked like a known gap. The wall stood in PLAN for eight days, and a batch was about to be built on it.

**His words:** `fd681e6e-d667`, 12-08 16:46: "There is some process gap here, or something. Was the boot node misleading, or fact, or other parts of the record, or why are you checking something and then discovering that it is already done?"

**Rests on:** the coordinator, in answer to his question. This is one case of a wider purpose: a claim enters the record when its cause has been seen.

### 28. Decisions of the early weeks go past him again, so that they are his

**Moment:** the work reaches something that was decided before he could follow it.

In the first weeks workers decided things that he only learned of later. He wants to go through each, to know what is in the tree that he answers for. How many he turns round is not what counts. He needs time and ground for each: a refresher of the matter, what makes sense in a fast language, the row itself in detail. So one theme comes at a time.

**His words:**
- `c95d99f3-2ca1`, 09-22 05:21: "I need to maintain some ownership of this work, even if we are doing agentic coding. So the purpose of this review is to close the gap on cognitive … depth."
- `b0eaea4e-aa05`, 09-22 06:16: "we need to go row by row in much more detail … I need refreshers on, on how this stuff works. … what do other languages do and what makes sense in a high-performance language?"

**Rests on:** him. Few rows are left, all parked in PLAN, and none has priority. The form is that of any ask in `SKILL.md`, so little of its own is needed.

### 29. The workers wait for the checker, so the checker is what gets faster

**Moment:** somebody proposes to speed up the commands that workers type.

A Java machine that waits in the background and compiles on request looks like the easy gain. It was measured: starting Java anew is a small part of the workers' time. The time goes into the type checker. So the effort goes there, and no such server is built.

**His words:** `cd193339-5e07`, 12-23 13:37, on another thing: "this sounds like the resident compiler from Scala. … We've been saying that would be useful and we would bring it up if necessary."

**Rests on:** P-150 and P-148, with F-234 for the measure. They hold it whole, so a pointer is enough. The last step of the gate does compile many programs in one Java machine, and P-150 allows that.

### 30. An idle hour goes to what is parked, and a new thing is talked over first

**Moment:** nothing runs and nothing waits.

He wants the machine and the week's tokens used. The parked research in PLAN is there for that and needs no word of his. A new thing that somebody would have to read or look after is another matter: it is discussed before it is made.

**His words:**
- `0475e4a2-ab26`, 08-21 17:54: "My reading list is still very long and there's no need for you to idle with empty hands, right?"
- `765582c2-6b0a`, 12-24 18:57: "Our goal is to spend it all on valuable work."
- `85ef4e17-5e70`, 12-24 14:11: "you took too much initiative here"

**Rests on:** him. `SKILL.md` already says what needs a go.

### 31. What only his own computer can show waits for him

**Moment:** a step needs his Mac.

A stand-in in the cloud would give a result about the stand-in.

**Rests on:** the coordinator's early protocol alone. No message of his was found in what the sources name.

---

# Which rules a strong model needs least

It would do these without being told, or it sees them at once in the tool:

- Run the probe before the planner starts, and give the planner its result (2).
- A finding that was not repaired is written down somewhere (4). It needs only to know where.
- Mend the script when a batch showed a fault in it (10).
- As few workers as a step needs (11).
- Read the status script's lines. The tool says what each line means.
- Commit and push a file by its path (24).
- Not to simulate a machine that isn't there (31).

It does not do these by itself, and the study of his complaints shows it: hear a "yes" to something else as no go (6); name what lands in his place (6, 23); leave the main tree alone (16); not hold the workflow's work back to check it first (22); not run again what stands (11); bring the aim from PLAN and not from the last review (1).

# Rules that only name one case of a purpose

- A move of a rung into an empty place, with its conditions: a case of "full" (4).
- A resume after a stop is no further run: a case of "closed" (4). Nobody would think otherwise.
- The rung that brings a decision into one place comes before the one that builds on it: 2 and 5.
- The boot note and the compaction in the frozen main tree: 16.
- The repair that reaches a file which the rung was not given: 14.
- An output that already varies from run to run: 14.
- The limit drops no rung: 17.
- The line of the skill's page when no writer started; the page that an agent could not publish: 22, and in the README.
- "Not every rung in the manifest lands": 24.

# What belongs elsewhere

| In the old text | Its home |
|---|---|
| What each stage of a run does, what the judge may rule, eight rounds, what a repair makes run again | the batch manual, and `batch-roles/` |
| What the skeptic does with a fault | `batch-roles/skeptic.md` |
| How to build the base, prove it, launch, resume | the manual, "Before the launch", "A resume" |
| The stages of the record landing, what its result holds, what to do when it stopped | `tools/record-landing/README.md` |
| How a count of tokens is made, what `batch-measures.py` prints | the header of each tool |
| What each review after a batch is asked: the three spans, the places that decide one thing, the rewritten test lines, the briefing's share, the rise of a count | a brief for the reviewer, as a file. There is none among the roles' files, so the coordinator writes it anew each time. Until there is one, the points have to stay in this part. |
| Where a landed rung's row takes its values | `record-growth/rungs-classification.md` |

# What contradicts, or is out of date

1. **The batch that takes the place of a held one is gone.** The old text launches "the repair batch" of `REPAIR-BATCH.md` when a batch is held. That file is of 17 September. PLAN has this batch as built and landed on 28 and 29 September. There is nothing to launch. What was meant: if one batch is held, other work goes on.
2. **The push without a second question has hardly a case left.** The old text lets the coordinator push by itself when the reason for the hold can be undone and doesn't go against his word. Since 23 December the script holds a push only for a step that can't be undone, one that acts against a decision, a red line on which the judge said nothing, or code that no run tested. A mere point to report no longer holds anything (`every-role.md`; the script, `holdState`). So by the old text each hold goes to him. His choice of 7 November was wider: the review clears it, unless it finds something. Which holds is not the writer's to settle.
3. **The field that ties two rungs does less than the old text says.** It says that a rung which needs another's result may share a batch by the field `landsOnlyWith`. By the manual only the landing is tied: "its worker builds on the base, without the other's change." PLAN says that a rung can't build on another rung of its own batch, but can stand in a later run. So the field serves two rungs that are each right alone in their tree and wrong on `main` without the other.
4. **A question that is his: ask first, or land the default?** `SKILL.md` says to bring it to him before the default lands, where that is possible. The old text says only to take the default and launch. On 24 November he had "put it to the curator first" struck. On 20 December he wrote that a question on which the next run rests makes the run wait. Purpose 7 gives the reading that fits all of them.
5. **"Neither number turns the gate red" is not the whole truth.** The numbers don't. The stage of the checker count does in three cases: a crash that no rung had announced, a table without a sum, and an instrumented copy of the checker that is out of step with the source (P-39, F-53, `gate.md`).
6. **The checker count is described too widely.** It checks only the component `FortressLibrary` with the apis that it imports, and stops in each unit at the first stage that fails (F-53). The distance runs over fourteen components.
7. **"By the brief's order, none reads it in its first turn" has lost its ground.** The brief of October set that order. The present `rung.md` says to read the briefing first, after the tree is made. The last reviews count agents that opened it at all: 12 of 12 and 20 of 20.
8. **"From the territory map" is half true.** The planner's briefing now holds keys of the record, sections of the specification and code of the library (the manual, "Preparing a batch record"). `rung-new.md` sends the worker to two files of the map.
9. **The manual's section on the coordinator's steps after a landing is older than the workflow.** It still has the coordinator do the routing, the consolidation of FACTS and the skill's update by hand, and start the review last. The old text sends the reviewer to this section for "the routing check". The writer should name what the reviewer checks, not only the section: that every open row, question and step of the batch has a home.
10. **The rows for the phases** came in with the commits of the record landing or the routing after climb batches 42c to 44b, so the coordinator found nothing to add.
11. **The line in the script's `meta`** is now also checked by `workflow-scenarios.js`, and the manual tells how it is spliced in. The old text has the coordinator replace it by hand.

# Where his words pull apart

- **How much is prepared before a batch.** 12-23 16:54: apply a finished patch, "do not let it improvise". 12-23 17:20: "I don't want to do everything in probes". Both hold: the hard and the entangled are prepared, the rest is a rung's work.
- **How full.** 11-07: everything that is well defined. 12-23 03:08: "Can you trim it down to smaller batch … Overnight run that's done by 9am?" The second was for one night. When he sets a time or a kind of work, that decides the size.
- **A repair in the gate.** 12-23 17:00: repair what broke, no whole suite. 12-24 15:17: "run only what changed". Before that a red gate had one repair. All of it is in the script now.
- **The go.** 09-27: carry on with the sequence of batches. That go ended with phase 3. Since November each batch has its own. On 12-24 he gave one in advance for a batch and its runs.
