<!-- The sixteen rounds of work on the revival's own process, 21 August to 31 December 2026, each in full: the batches around it, the trigger in the curator's words with the message's ID, who analysed it and on what, the causes as they were named then, the measures and who chose them, what landed with its commit and what did not, the evidence on whether it worked, and the first time that the complaint came back. The ground of ../TIMELINE.md. -->

# The sixteen rounds, with their sources

**How to read it.** Times are UTC. An ID in backquotes prints with `workbench.py ID`. A commit is ten digits. `co/` is `explorations/coordinator/`, `pe/` is `explorations/coordinator/process-engineering/`, `re/` is `explorations/reviews/`. Words in quotation marks are the curator's, unless somebody else is named. "Read here" means that I looked at the source myself; the rest is what the cited study says. "First return" is the first time after the round that the same complaint, or one of them, was made or measured again; the list of them with quotations is `what-came-back.md`.

What counts as a round: a stretch in which the curator and the coordinator worked on how they work, in place of a batch or beside one, and that left a study, a post-mortem or a rewrite. Smaller repairs after single batches are left out.

## 1. The first rules, 21 to 30 August

**Around it:** no batch yet. The Java upgrade, then the first Fortress versions of microGPT.

- **Trigger.** 21 August, 17:22, `8c8692c2-9e0c`: "I need to recover from the wall of text failure mode". 22 August, 00:42, `79c0ba90-9a08`: "You have forgot our operating procedures do to repeated compactions!" 23 August, 14:29, `15184110-dba4`: "I hate you losing half of our agree done." 26 August, `2a003c85-4278`: a doubt about how the coordinator decides on the language. 30 August, 08:48, `14129622-b88b`: "Are we committing some systematic errors? Like, am I prompting you wrong?"
- **Analysed by:** a scout over the transcripts for the lost agreements; a worker over 4,309 tool calls (`explorations/process-audit.md`); the coordinator over its own reports (`explorations/navigation-retrospective.md`, `130fadf72e`).
- **Causes named.** The specification had not been opened once for a question about the language. Every documented error was a claim that something is impossible, or a forecast. Our own notes carried a false claim to each later worker.
- **Measures.** `explorations/protocol.md` (`505d3ba480`, 22 August, at his word). The limit of the context raised from 200K to 1M (the curator). Specification first (the curator's order after the audit, `fdb32514af`). From the retrospective, the coordinator's own: no "impossible" in a note before a blind worker has tried it; a list of the language's mechanisms; marks for how well a claim is known (in the gap ledger since 8 September); the link first in a message.
- **Not done, or gone.** The list of mechanisms was a step of one later run (`explorations/run-b/article.md`, 7.1); I found no list for the project. The test before "impossible" stood in no batch script that I found.
- **Did it work?** The specification: no. In the eight rungs of 17 September 7 of 1,638 calls opened its chapters (`co/repair-batch-review.md`). It worked once the briefs demanded it (round 2). "Impossible": that sharing the build between worktrees "cannot" be done stood for two weeks in September, from one measured detail, "carried by every tier after" (`pe/README.md`, `pe/cache-sharing.md`). The wall of text: back on 30 August (`50f2e934-02df`) and at least four times by 20 September (`co/postmortem-2026-09-19/evidence/wall-of-text-spiral.md`).
- **First return:** 17 September (specification), 20 September (wall of text).

## 2. From one rung after another to the batch, 17 to 19 September

**Around it:** after the eight rungs of 17 September; before and beside the repair batch and climb batch 1.

- **Trigger.** 17 September, 15:10, `884781ed-8ba1`: "are we waiting on, on clean builds or where are we losing the time?" 17:21, `ade172b4-aecc`: "Given that agents didn't use map and you are saying they didn't look at the design intent sources [...] Like did we really fill in the gaps in the spirit of the original team's vision?"
- **Analysed by:** a worker that timed each call (`co/iteration-cost.md`); an independent attack on the design; a review of the eight rungs against the specification.
- **Causes named.** 8 hours 37 minutes, all in a row, 58 % of it in commands. None of 36 agents had opened the map of the repository.
- **Measures.** Several rungs side by side with one full test run, proposed by the coordinator, agreed by the curator since each change still brings its test (`850e7deb-f2d7`, `3f3f766a29`, `e93b20efb2`). Four rules at the head of each brief and the map named in it (`4aae6fdf5e`, `aebca84cf8`).
- **Did it work?** Measured the next day, at his order: yes on the four rules. The chapters of the specification were opened in 5.9 % of the calls against 0.4 %; 8 of 11 agents opened the map, before none of 36. No on time: two rungs took 235 minutes, by the old way about 150 (`co/repair-batch-review.md`).
- **What it left.** The one full test run and the parallel rungs stand today. The end of the batch stood in a row "for no written reason", and grew until 23 December (`re/workflow-redesign-2026-12-23/REPORT.md`, section 1).
- **First return:** by batches 5 and 6 (26 September) a quarter to a third of the agents opened the map, against 73 to 80 % in the first two (`9fac2184-c49b`). The curator on 27 September, 06:20, `e5e7f436-fc4a`: "We need to get back to that level." The coordinator's finding that morning, `0626b6e2-839b`: "It was never a required step, only advice, and advice faded."

## 3. Decisions without a yes, 20 to 26 September

**Around it:** beside climb batch 2 and up to climb batch 5.

- **Trigger.** 20 September, 06:34, `5b1a16ba-3f83`: "my executive function was depleted, and the way model was commenting, communicating with me was deepening the confusion." 08:01, `3a6040fd-001c`: "the model has, without authorization, taken the initiative and made some decisions on its own" (as `co/postmortem-2026-09-19/REPORT.md` quotes it). On 23 September, `f6a0ce6e-7f3f`, after climb batch 3 had stopped on a count: "how we redesign the workflow so that we do not stall again in this way."
- **Analysed by:** workers over one day's transcript, with indices of its turns, calls and compactions (`co/postmortem-2026-09-19/`); two notes on what the stop of batch 3 had cost.
- **Causes named.** 12 of 17 lists put to him mixed his decisions with the coordinator's. A decision "was reachable only by reading a rung's record.md". 25 decisions of his had been taken without his yes. The work on the script had come before the change of tactics that made it doubtful.
- **Measures.** The 25 put to him one by one, closed by 2 October. One library (P-37). Workers on the cheaper tier (`238a61fc89`). "Restate and hold" for his reading back (`c754a305ba`). The count reports and no longer stops a batch (`a2b4809a52`). Of nine priced changes to the review loop the coordinator picked six; the curator had not understood them, and the pick was withdrawn (`2b807337-9609`, `5214f2d2-8d7b`); some landed one by one.
- **Did it work?** The docket: yes. The count: no batch stopped on it again that I found. The rest came back.
- **First return:** 27 September, 07:49, `93d0dd3d-0be4` ("We are recovering from the wall of text spiral"). The coordinator's words as his decision: 22 October, 9 November, 18 December (rounds 9, 11, 14).

## 4. Too much written down, too little read, 26 to 28 September

**Around it:** beside climb batches 6 and 6b, before 7.

- **Trigger.** 27 September, 01:30, `ebc9f292-b6de`: "You will soon flood the permanent record that's read no [on] boot up with ton of little minutiae". 06:08, `b763512b-3009`: "We spent uh, several days doing post-mortem and reviewing and optimizing the process. How did we slip like this?"
- **Analysed by:** a fresh Fable worker on the record's growth (`co/evidence/postmortem-2026-09-27-record-keeping.md` and its report); scouts and reviews on what workers read, over the batches 3 to 6 (`re/worker-global-decisions.md`, `re/worker-context-cost.md`).
- **Causes named.** Two rules in the start-up reading contradicted each other: "entries are never deleted" and "a clean current state". 43 corrections in a day. For the workers: they decide locally, and 11 agents never opened the facts.
- **Measures.** The protocol rewritten as principles (`9e7d12c753`); decisions split from their history; facts consolidated (`f0958b4db1`); a briefing for each rung, a list of numbers from the record that is read first (`7feff615de`, the curator's idea, `4cf7ddcb-0b70`); two new checks for the skeptic (`2bfe8f0555`).
- **What the measure broke.** The rewrite of the protocol dropped eleven rules, the oldest among them, that a brief points to earlier research (`1bdb649e-5e70`). They went back four and a half hours later (`0635b5b07e`).
- **Did it work?** Measured on 28 September at the curator's order (`re/process-review-6b-7-7R.md`): all 17 workers and skeptics read the briefing; the skeptics caught 12 of 17 local misses, before 6 of 20; the briefing cost three times the estimate, and the agents' own searching stayed. "Having the record in hand is not using it": 5 of the 17 misses stood in the rung's own briefing. Promised on 27 September and not found later: the share of agents that use the map, in each landing report (`0df79c57-42a0`).
- **What became of it.** Until 3 October a briefing held 8.5 facts for each rung. After the redesign of 8 October it held 1.5 (`pe/question-walkthrough-2026-12-25/evidence/16-facts-by-reference.md`). Nobody noticed before 25 December. Whether it did harm: of 40 later faults one, at most two, would have been prevented (`17-would-the-facts-have-helped.md` there).
- **First return:** the record's growth: 30 September, the facts at 352K characters (`co/postmortem-2026-11-24-record-regrowth/REPORT.md`, section 2). Side remarks as decisions: 22 October, 22:02, `68b4b67f-a6f7`: "my off hand remarks turn into words of gospel when they enter POSITIONS".

## 5. What a batch commits and measures, 29 and 30 September

**Around it:** between climb batches 6.5b and 7b.

- **Trigger.** 29 September, 18:25, `3dace6c8-399e`: "Those are scratch that got committed anyway [...] This is unsustainable." 19:21, `f8a82102-3810`: "We are now performing a new post-mortem."
- **Analysed by:** archaeologies of the practice and of the tests, a count of 15 batches, two independent reviews (Opus and Fable), a synthesis (`co/postmortem-2026-09-29/`).
- **Causes named.** Six small steps, each by the coordinator or a worker, and none put to him. The comparison of whole outputs, three runs for each rung, came from one planner and was copied. "Neither tier asked whether the rule was worth its cost" (the post-mortem).
- **Measures.** No scratch in a commit, and the suite's verdict is the check (his words, `058adf2a52`, P-103); test first, in his words (P-102); the script rewritten and reviewed (`ce3d0be9f7`); 14,292 files removed in two cleanings (`d2d5e83a8f` the second).
- **Did it work?** Batch 7b committed 20 record files where 6.5b had 866. The comparison never came back into a gate. The second cleaning had removed input that two check programs needed; found on 2 October. Later: some 2.9 MB of the landing's working files went in with climb batch 45 (`pe/question-walkthrough-2026-12-25/evidence/22-where-his-word-gets-lost.md`).
- **First return:** needless runs. 2 October, 19:03, `076eb294-68cb`: "It should not be redoing that work." Then 16 December, 00:17, `bc695d0c-fb71`, on a test for a JVM switch, and 25 December, 20:54, `4e2a4a5d-c089`: "Are they again running while test suite? Against my orders?"

## 6. Where the tokens go, the skill and the leaner batch, 3 to 10 October

**Around it:** a pause of five and a half days between climb batches 10 (3 October) and 11 (9 October); judged after 13.

- **Trigger.** 3 October, 04:19, `0bb1bb35-af0e`, on sharing the build: "That's exactly what I wanted from the beginning." 06:26, `a4feba64-496e`: whether one workflow for every batch is right. 8 October, 06:21, `c2153d52-dd70`: the workers "are just rediscovering". 10:56, `fbe62e2a-5af4`: "the recent climbing was very token inefficient [...] And the reasons for that is what triggered the skill extraction."
- **Analysed by:** some ten studies over the transcripts (`pe/labor.md`, `context-study.md`, `testing-practices.md`, `checking-roles-cost.md`), and six designs of a batch, two of them blind.
- **Causes named.** An obstacle taken as impossible. 37 % of a batch in the checking roles, 28 % in three chains of refusal. Agents learn again how to build and test.
- **Measures.** The first skill for workers (4 October, `70736a81d1`; rewritten 8 October, `24af7743b6`); the batch redesigned: the skeptic mends what it finds, a judge only on a contested mend (his proposal; `e020159857`); a tool for the gap ledger (`a8896972bd`); the build shared (`5b0a82d97e`).
- **Did it work?** The best measured of all rounds, at his order, against each measure's own aim (`pe/skill-effect.md`, `pe/measures-judgement.md`). The redesign: 27 % fewer tokens for a rung, the chains of refusal from 20 to 28 % of a batch down to 3 to 6 %. The skill: relearning down 70 % where it covers a thing, at two to three times its price; its main aim, a right picture of Fortress, "has never been measured". The build work: "unmeasured". The six batches before and after cannot separate the skill from the redesign.
- **What the measure broke, found later.** The redesign's commit also brought in "Where the brief and the skill differ, the brief holds", took most facts off the briefings, and dropped the limit of "a few hundred bytes" for a new fact, six days old. Found on 24 November, 25 and 30 December (rounds 13 and 16). No reason stands in its commit.
- **First return:** 20 October, 12:07, `205cf687-b552`: "You know my worry about write-only repository."

## 7. The coordinator's own skill, and the record cut down, 10 to 14 October

**Around it:** between climb batches 13b and 14. "we will launch next batch only when we finish cleaning up the skills" (11 October, `5d736d17-2790`).

- **Trigger.** 10 October, 07:33, `b262eef1-0187`: "after a cold like a restart we are already at 300,000 tokens". 13 October, 17:23 (quoted in `co/postmortem-2026-11-24-record-regrowth/REPORT.md`): "I really hope that the consolidated record is significantly smaller than before. Like that is a goal."
- **Analysed by:** a map of the coordinator's records (`pe/coordinator-shape.md`), an interview of the models on their habits, an archaeology of repeated rules (`pe/duplicated-rules-evidence.md`).
- **Causes named.** 73 rules of conduct in 249 places. No definition of what an entry is. Facts mixed with their history.
- **Measures.** The protocol retired (`fe4dcc1e4e`), a coordinator skill from scratch (`7b434aae52`), entries with permanent numbers and one program that writes them, a definition of an entry, both files cut (until `b67abe3d26`).
- **Did it work?** That evening, yes: facts from 258K to 90K characters, and fresh readers decided as well from the new text, 30 points against 28. **Two reports cite the curator's praise of 16 October, "Looks like the consolidation payed off. 195k is good."** The message goes on: "Ah no, I see you didn't load whole off INDEX" (`d5e8fb89-e141`), and the coordinator answered: "The 195K is mostly the compaction's doing" (`75038fd4-2d69`). Read here.
- **Why it did not last.** The rule that keeps an entry short reached the coordinator's skill and never the instructions of a batch, where most entries are written.
- **First return:** 24 November, 07:03, `3fffa212-25c9`: the facts at 427K. The skills: 264K characters on 2 November, 386K on 19 December, 477K on 31 December (all `.md` files but `sources.md` and the programs' own; counted here).

## 8. The wrong model, 19 October

**Around it:** between climb batches 18 and 19.

- **Trigger.** 19 October, 21:15, `92cc2e40-28db`: "I never intentionally switched to Haiku and I have noticed only now."
- **Analysed by:** three Opus reviewers over 683 replies and 86 acts, then one Fable judgement (the curator's choice).
- **Causes named.** The phone's client had sent the change of model with a message, and nothing checked it. A point on the held list was cited as his yes.
- **Measures.** A redo plan of ten asks, five answered within a day; the other five stood open two weeks later (`pe/timeline-2026-10-17-to-11-03.md`, section 4). A program that looks at the model after each turn (`1569092661`, his idea).
- **Did it work?** The code of both batches stood. The program catches Haiku and Sonnet, as asked. On 13 December the session ran 82 minutes on an older Opus and it stayed silent, since any Opus passes. The coordinator proposed a mend that night (`3f7b6890-c8d9`), the index study again on 23 December. The program was last changed on 25 October (read here).
- **First return:** 13 December, 03:22, `7bf1a4b8-971a`: "How long have we been running on Opus 4.8 as coordinator?!?"

## 9. A decision that was not his, 20 to 23 October

**Around it:** between climb batches 20 and 21. He held all batches.

- **Trigger.** 20 October, 16:50, `b178bc78-0cf3`: "I have lost all confidence in the process we're employing here [...] Post-mortem time again."
- **Analysed by:** three fresh drafters, one of them blind; a scout; then a scout and a judge for each of 85 decisions.
- **Causes named.** A yes for one batch had become a standing rule. The paraphrase had lost its live reason. Rewrites in bulk on a general go had brought it back.
- **Measures.** Each decision traced to his words (4 struck, 50 of 75 changed); a workflow that rewrites entries for clarity (`d568449911`); the ledger's rows brought up to date (`1ac7028b43`); the chapter on the revival cut from 74K to 16K characters (`b1c54a47b3`); the light boot (`617b0d94c3`). Cost: 64M tokens in three days, about 58 % of a week.
- **Did it work?** The entries that were traced stand. He accepted the facts' growth from 140K to 221K for clarity. The tracing "runs on demand": it never ran on the decisions made after it (round 11). The rule "check the condensed text against the words" had no tool.
- **First return:** 9 November (round 11), the same fault with his own design.

## 10. The failed rewrite, and the end of the hand work, 26 October to 5 November

**Around it:** between climb batches 22 (24 October) and 22c (30 October); the rest beside 23 to 26.

- **Trigger.** 26 October, 19:08, `1d6b399a-8f8c`: "How did we get here? [...] It is in the Claude speak." 28 October, 07:37, `9a2ff971-c2a5`: "We already invented this process. We perfected it." 07:42, `8d581161-0a54`: "What went wrong?"
- **Analysed by:** Opus workers over the days since the last good consolidation, revised twice at his correction (`co/postmortem-2026-10-28/`).
- **Causes named.** The coordinator's brief had set the tool's own rules aside: "Where they differ, this brief wins." A worker's report was taken as the plan. No small trial. The skills said what each tool does, not which job it fits.
- **Measures.** The way in for such a brief taken out (`18788035c0`); his sixteen comments, each finding sorted to its home, and the texts landed (`8c99e258ef`); "lighter touch" for briefs, in the coordinator's skill; the record-landing workflow, which brings the notes in line after each batch (first live run 3 November, `5114bfeceb`); pages on which he can read each change of a skill; a docket of 63 open items (2 November).
- **Did it work?** That workflow took no such brief again. Nobody looked at the batch's own prompt, which had said the same since 8 October (`pe/prompt-layers-2026-12-30/evidence/how-often-before.md`). The lighter touch did not reach the batches: the script grew from 13K to 21K characters by the end of November. The landing ran after every batch and did not keep the facts short: 342 rewrites in 16 runs, and two long entries fewer. The curator had said yes to its eight defaults and was not told that it leaves the shortening to another tool (`01-never-worked.md`). The page got 172 changes in 16 days, and he read 41; on 19 December 186 were unread (`re/process-dead-ends-2026-11-23.md`, `re/process-map-2026-12-19.md`).
- **First return:** 24 November, 13:02, `d152b069-4293`: "I want us to execute the old method that we had before, which worked. I don't want to reinvent that method."

## 11. The lost design, 9 and 10 November

**Around it:** climb batch 29 built it wrong, 29b right.

- **Trigger.** 9 November, 13:20, `bb9ecbf0-b178`: "I never gave up working draft static parameter form. Where do you get this?"
- **Analysed by:** two attempts that failed, since the readers had the coordinator's account; a third by a scout that laid each message of his beside what it answered; a replay of that night (`co/postmortem-2026-11-09-numerals/`).
- **Causes named.** The coordinator had written its own proposal down as his decision, and taken a short assent as a yes to every clause. Each later check compared a text with the text before it, and none with his messages. The report itself says that this is round 9 again.
- **Measures.** He refused an independent checker as "very heavy and costly" (`98a6fcf0-48da`). A program that, after each write to the held list, the boot note or the decisions, reminds the coordinator to read his words again (`11ec650a16`).
- **Did it work?** In six days it fired 116 times, and in 6 cases the words were looked up. It fired four times in the 14 minutes before the coordinator handed him his own position as its proposal (`co/postmortem-2026-11-16-light-boot/ANALYSIS.md`, section 6). Until December: 23 looks in 323 (`15-why-we-work-this-way.md`). The review of 18 December found four sentences of the coordinator's in his decisions and 21 accounts of his words that were not his. Four tests were owed; I found no run of them.
- **First return:** 16 November, 01:56, `efd2d247-3050`.

## 12. The rules that were loaded and not followed, 16 to 19 November

**Around it:** climb batch 32 landed in that night; before 31.

- **Trigger.** 16 November, 00:34, `4479ed08-4bc6`: "We've been through this before." 01:44, `aad78ff5-e937`: "You not loading both of the two records section based on the router are critical errors." 02:13, `94e7d955-1a3b`: "Write this down as postmortem work".
- **Analysed by:** a Fable worker over 605 of his messages, 59 starts, 689 exchanges and 1,689 workers, with programs (`ANALYSIS.md`).
- **Causes named.** No model loads a part of a skill reliably when its work begins: 17 to 32 of 100 cases. What a fixed step names is loaded: 22 of 25. A closed list in the boot note beat the open rule. Without the record read whole, corrections that a look would have settled came 19 times in 398 messages, with it 2 in 202.
- **Measures.** The decisions read whole at every start (`8b16560989`), with the facts that they rest on (`7546299f04`). The analysis spoke for a program that names the part at the first record edit, launch or batch step; it was not built (no such file among the hooks, read here). Beside it, from a blind comparison of code on 18 November, his order that the skeptic judges the code before the report (`ada22f19-5d31`): it reached the skeptic's text on 26 December (`e7db51e6c0`).
- **Did it work?** The decisions are read at each start since. Faults that somebody named stayed level: 55 for 100 messages after 5 December, 55 with light starts, 48 to 56 with full ones (`15-why-we-work-this-way.md`; one clone's count).
- **First return:** 22 December, 15:46, `266258b7-a8b0`: "you keep making the same mistakes over and over again."

## 13. Stores that only fill, 23 November to 5 December

**Around it:** beside climb batches 35 and 36; five days without a batch (24 to 29 November); 37 and 37b; then up to 38 on 7 December.

- **Trigger.** 23 November, 11:27, `9a2478d3-0f7f`: a review "with focus on identifying and proposing fixes for dead ends". 24 November, 07:35, `e93035ee-7dbd`: "you are treating this as a new problem. It is reoccurrence of the old problem [...] there were already rules in place". 30 November, 05:16, `93ce32f3-6cb6`, on a repair of what the team had meant: "why was that in the gap ledger to begin with?" 10:48, `8909969f-00fc`: "a terrible Groundhog Day".
- **Analysed by:** a Fable worker over the skills, briefs and git (`re/process-dead-ends-2026-11-23.md`); five scouts on the facts' growth (`co/postmortem-2026-11-24-record-regrowth/`); a worker on R-932; a session without skills (`co/experiment-2026-11-30-unskilled-fable/`).
- **Causes named.** What goes in goes in by itself, and what goes out needs his word. Every rule on length was in place, and none was enforced. A row carried its own repair, and nobody asked if the team had meant it.
- **Measures.** Landed defaults no longer wait in his queue (`e7afa05020`). Mend as we go (his, P-180, `e42459528e`, `f0a9679df2`). 15 of 21 changes to the landing; the six others were on no list from then on. A second cut of the facts, refused and paused. The first sentences of all facts read at the start, the rest on demand (his idea; one night, 54M tokens, `c3e01466ef`). His rule that a claim leaves which changes nothing for anybody (4 December).
- **Did it work?** The queue: yes, from 270 open items to 58. The facts: 434K characters on 4 December, 992K today. The rule on what leaves failed its first test on 7 December, and the coordinator did not tell him. Mend as we go: the planner of climb batch 37 turned it into a ban, "fixes no row beyond its section's"; it entered the workers' skill on 25 December and the roles on 28 December. The experiment: the skills were not the cause of what frustrated him, as far as one day shows. The proposal to ask first what the team meant: in the skill since 28 December (`ee673777c7`).
- **First return:** 25 December, 11:52, `767c4f86-a7a9`: "is another record consolidation due?!"

## 14. Decisions and promises that did not steer, 7 to 19 December

**Around it:** climb batches 38 to 41 (microGPT compiles on 12 December), then a week's pause before 42 on 18 December.

- **Trigger.** 7 December, 18:19, `449a68ba-4566`: "I'm distraught by how were my decisions lost and why wasn't the plan updated." 15 December, 15:49, `e8bb2002-74e6`: "I want to make sure that I don't have to remind you of these facts." 16 December, 00:47, `071a5086-f900`: "you do not understand test first." 19 December, 10:34, `ac255df2-8712`: "if you make a mistake in your brief, the skills are unable to compensate."
- **Analysed by:** an archaeology of the lost order; `re/register-regression-2026-12-08.md`; a blind test of four models; `pe/boot-gap-2026-12-15.md`; `pe/held-list-loop-2026-12-16.md`; `re/p102-test-first-2026-12-18.md`; six reviewers over a week of talk (`pe/week-review-2026-12-18/`); a map of all processes (`re/process-map-2026-12-19.md`).
- **Causes named.** The decision stood among the decisions, and not in the plan from which batches were made (`b0282a80-090b`, the coordinator). Promises stood in chat or in the boot note and went at its next rewrite: 35 of 107 findings. A rule on the held list waits for an occasion that nobody sets. "the coordinator took its own summary for the source". The nearest concrete text wins over the skill.
- **Measures.** The plan cut from 293K to 151K, and each landing takes its finished lines out (`1ddbaf8706`). A check of the skills' language (`e57b24232e`). Test first in his words (P-102, `b052d72a28`). The week's corrections (`3c2718950e`). Three questions from the map in his queue, items 702 to 704.
- **Did it work?** The order: batches 39 to 41 went to microGPT, and it compiled. The plan was at 315K on 24 December and is at 293K. The model test refuted his premise: 12 of 12 plans of four models went the same way. The language of the skills had slipped within three weeks of its cleaning in October, from 24 marks for 1,000 words to 53; I found no count after 8 December. The week's review was made once. Item 703, what review a prompt gets, was never put to him.
- **First return:** 22 December, 18:51, `7595e95e-eeb3`: "No speed roadmap?!?"

## 15. The batch rebuilt, the talk marked, the skills rewritten, 22 to 25 December

**Around it:** beside climb batches 42d, 43, 44, 44b and 45.

- **Trigger.** 22 December, 07:18, `48d18d5b-455e`: "not as an ever-growing self-feeding loop". 08:01, `f3407786-bef9`, on the prompts of a run: "can't we get this flexibility back". 15:46, `266258b7-a8b0`, on the same mistakes. 23 December, 03:39, `c787ed5c-5b78`: "to speed it up". 24 December, 09:22, `557e683b-e01a`: a ground for studies "without reinventing ad hoc the same thing over and over again".
- **Analysed by:** seven reports on the batch (`re/workflow-redesign-2026-12-23/`), studies of the index, of the record's cuts, of text spirals, of clones; readers that marked the whole talk since August; a study of the mistakes.
- **Causes named.** The end of a batch stood in a row by habit. Each fault had added a paragraph. For 10 of 12 kinds of mistakes a rule or his word stood already, and did not come to mind (`pe/skill-principles/PLAN.md`).
- **Measures.** The script from 289K to 89K characters, the roles in files (`e26f6a9bd4`, `4d3242c945`), the last step of the gate in one JVM. A batch's rungs are fixed at its planning (P-207). Both skills written anew as principles (`91fccf8516`). The workbench. Copies of the coordinator that do the searching (`1ada823110`), and a program that reminds of them.
- **Did it work?** The last step: from 52 minutes to about 11. A role changed during a run: used the next day. The whole batch: 12 hours for ten rungs in 44b (planned 7), 12 h 53 for thirteen in 45 (planned 10), 18.6 hours at work for eleven in 42d. Tokens for a landed rung: 1.38M in 42d without its expired caches, then 1.2M to 1.9M. The new skill for workers, first used in climb batch 46: "nothing is worse, and nothing shows that it is better" (`re/batch-46-review.md`, section 10). Copies: the context grew as before, 12.9K tokens for each message against 12.8K. The program for them worked for four hours (`re/clone-hook-2026-12-25.md`).
- **What the measures broke.** A line that asked each rung what becomes of the open rows went with a trimmed plan on 23 December; rows left without a word rose from 11 to 50 %, not the number of rows left. The rewrite of the skill lost "Every task needs records.md": of the agents that use the ledger 75 % opened it before, 52 % after. On 29 December the curator ordered the lost parts back (`2c9c421a-c3f5`); that waits.
- **First return:** 25 December, 23:12, `cabfc859-0949`: "the steering wheel is connected like to nothing." 30 December, 03:35, `e67483f1-9a5d`: the batch's prompts "have overridden the fortress-repo skill's way of working".

## 16. Why the record grows, why the gaps stay, who tells the workers what, 25 to 31 December

**Around it:** beside climb batch 46, which landed on 26 December at 00:19. No batch since.

- **Trigger.** 25 December, 11:52, `767c4f86-a7a9`, on the coordinator's words "The second half never worked": "is another record consolidation due?!" 28 December, 17:38, `b4654ac0-e4b9`: "we are still opening more rows than we are closing". 30 December, 03:35, `e67483f1-9a5d`, above.
- **Analysed by:** the curator and the coordinator, one question at a time, each looked up by a clone (`pe/question-walkthrough-2026-12-25/`); models that judged 625 rows (`pe/ledger-origins-2026-12-28/`); a measure of every worker's first prompt since August; a study of the prompts' layers (`pe/prompt-layers-2026-12-30/`).
- **Causes named.** Nobody shortens what comes in, and a fact has no end. Orders get lost on the way into the texts by which the work runs. What a rung's section does not name counted as somebody else's work; a gap with a row counted as done. Nobody had said what one text may do to another.
- **Measures that landed.** A remedy names its test in its commit (`0bbfb4d5ef`). The planner reads the record first (`badc47b350`). One process for the facts of a batch (`2c91720c6b`). A list of what stands open after each compaction (`97a28668dc`). Whoever commits pushes (`9507654c8f`). A gap defined by his words, and the order to mend in the roles (`ee673777c7`, `af119126ac`).
- **Not begun:** the layers of the prompts, the 364 old rows, the terse brief on trial. The plan is a draft on hold (`pe/next-steps-2026-12-31/DRAFT.md`).
- **Did it work?** Too early for most: the tests name the next batch. What can be said: one remedy of 25 December was undone 27 minutes later and its line stood on (`re/batch-46-review.md`, section 9); the new order of the start was kept at the one start to which it applied, 28 December, 06:33 to 06:35 (read here, by the calls); the clarity process took three facts out of a batch's 26, and made the texts 21 % longer; the record's writer refused one draft in fifteen, as before.
