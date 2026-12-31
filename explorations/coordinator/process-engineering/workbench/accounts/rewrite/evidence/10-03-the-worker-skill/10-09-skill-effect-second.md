# What the skill `fortress-repo` changed in the climb batches: 9 and 10 October 2026

## The days, before the account was opened

**What brought it up.** The skill was rewritten on 8 October and landed in the same hour as the redesigned batch workflow, six minutes before climb batch 11. By the evening of 9 October batches 11, 12 and 13 had run on both. At 23:48 the curator asked whether that was enough data to say if the skill had changed the quality of the work and its token efficiency, and whether there was a reusable process for gathering such data. He called it the closure of the process-engineering study (1860a962-f0c5).

**The method.** The coordinator said that totals could not separate the two changes, and that one could only look at the things which the skill was written to fix. The scripts of the earlier studies had lain in a scratchpad and were lost, so it proposed a new tool (eb5cf01a-0acd). The curator refused that: the scripts can be recovered from the transcripts of the workers that wrote them, and he wanted the same methodology (5439f36f-8f39). The coordinator agreed that this was better, and added that the scripts must first reproduce the old figures on batches 8 to 10 (0dd5e0be-a9e4, 02b10bf5-243e). A Sonnet worker did it in an hour (ac15a1a15e91c2944, commit ca14c19526). It recovered 55 scripts. 313 of 353 replayed outputs were equal, and the other 40 were explained. One study's author had left no transcript. A new script, `skill-load.py`, counts what each agent loads of the skill.

**The first answer** (fc794e09-dbaf, 00:55; `process-engineering/skill-effect.md`):

- Calls spent on learning how to run suites and the harness fell from 254 to 60. Two traps that the skill names fell from 28 events to 2. Where the skill has no part, the measuring stages, the fall was only a third. This contrast within the same batches is the nearest thing to an experiment.
- The skill costs 0.47M to 0.65M tokens written a batch, about 10%, against a planned 0.2M.
- Tokens written fell 15% a batch, and refusal cycles from 20-28% to 3-6%. That belongs to the redesign, or cannot be separated from it. Quality was steady or better, also not attributable. Misses of what was on record did not fall.
- The note's first finding never reached the curator in the chat: batches 8 to 10 ran before the skill existed. So the comparison is "no skill, with the procedures in every brief" against the rewritten skill, and not old text against new.

**The judgement made again.** At 05:55 the curator said that he does not trust Sonnet with judgement calls. Sonnet may do the archaeology, but the conclusions need Opus or Fable. He also wanted all the corrective measures evaluated, and reported his own impression that the batch reports had taken on the skill's register and defined their terms (ffaef3fc-8564). The coordinator owned that the note's judgement was Sonnet's; its own brief had asked for it. It proposed an Opus judge, not Fable, since this was process and not soundness (4ab77bce-5082). The curator said yes (d7bd2817-541c). The judge took Sonnet's measurements as evidence, and re-ran only what it needed (ae6a444eb3ba06e2d, commit 66d01a80fc, `measures-judgement.md`).

**The second answer** (918f3931-408f, 06:21):

- The redesign met its aim. The skill met its aims in part: relearning per agent fell 70% where it has a part, and 17% where it has none. It costs about ten times the relearning that it removed (4.0M to 5.4M input-token equivalents a batch against about 0.4M).
- Its main aim, a correct model of Fortress in the agent, was never measured.
- The curator's impression was only weakly supported, and he was told so plainly. Sentences were shorter, but no report defined its terms, and internal codes were as dense as before.
- Next steps, with prices: a short queue for the curator; the skill's standing text served from the prompt cache; workers list the skill sentences that their change makes false; a paragraph on running the stages in the briefs; the Fortress quiz with and without the skill (0.15M) in place of an A/B test of two rungs (1.2M or more), which one pair at one or two quality events a batch could not decide.

**How it ended.** The curator did not answer the judgement itself. At 06:27 he only asked that the re-analysis go into the next update of the page "Fortress Revival So Far", written by Opus (48533437-2f43, 9604ccc1-d14b). At 06:35 he met the sentence "the skill says you haven't answered Q49" and stopped everything (3e3db9cc-6f77). The batches had been copying the coordinator's agenda into the skill, in 19 places. Neither measurement had seen this; they had counted false sentences, not this kind. After it, only the writer writes skill text (530605e7-82b4). The next steps stood in the boot note as an open ask (44b806fa-39d1), and I found no later message that takes them up one by one. What lasted is the tool: the post-batch reviews from batch 14 on report the skill's load by `skill-load.py`, at about 10% of a batch.

**What I would tell a colleague.** Commit a study's scripts with the study. Say first what the "before" really was. Look for a contrast inside the same batches when two changes land together. Let the cheap model count and a higher one conclude, and write the brief so. Hold the cost against the measured gain in one unit, and name the aim that nobody has measured.

## The account held against the days

Read: `tmp/rewrite/account/10-09-skill-effect.yaml`. The course, the figures and the outcome are right. I checked the counts against `skill-effect.md`, `measures-judgement.md`, the two workers' reports and the talk, and found no wrong number. What follows is ordered by weight.

**What it lacks or has askew**

1. **Why Sonnet judged at all.** The account says that the coordinator admitted that the judgement in the report was Sonnet's too. It does not say that the coordinator's own brief had ordered it: "Say what can be attributed to the skill and what cannot" (brief of ac15a1a15e91c2944). So the fault reads as the worker's, while the thing to do differently is in the brief: ask the cheap model for the counts and stop there. This is the one lesson of the days that the account nearly gives and does not.
2. **The curator was not told the first finding.** The account rightly puts first that no old skill existed to compare with. But the coordinator's summary of 00:55 (fc794e09-dbaf) and the one of 06:21 (918f3931-408f) both leave it out, and the question had been about the rewrite. Somebody who was there would not remember hearing it. For somebody who reports such a study, it matters that the finding which changes the question was lost between the worker and the curator.
3. **Two reports are run together at the control.** The falls "from 4.0 to 1.2 for each agent" and "from 1.77 to 1.47" stand in the part about the Sonnet worker. They are the Opus judge's figures (`measures-judgement.md`, section 2.2). The Sonnet report gave totals, 254 to 60, and a fall of a third for the stage drivers, 113 to 75. Batches 11 to 13 had 51 agents against 64, so totals overstate both falls, and counting per agent was one of the things that the second look corrected. The account hides that step. It also leaves out the figure 254 to 60, which is the one that the curator was first given.
4. **What became of the way to measure.** "A way to measure again is there" leaves open whether anybody used it. The post-batch reviews from batch 14 on, more than a dozen of them, report the skill's load by `skill-load.py`, and it stayed at about a tenth of a batch (10.3%, 9.8%, 9.6% in batches 14 to 16). That lies after the episode's days, but one sentence would tell a later reader that a series exists and need not be started.
5. **The first of the next steps is missing.** "Four of the steps concern the skill" is honest, but the step that the judge ranked first, one short queue for the curator, is not named. The backlog triage that ran beside the judgement made that queue the same morning (2b9c451657). It is a small loss, since the topic is the skill.
6. **One sentence can be misread.** "The answer was to close the studies of the project's own way of working" sounds like a decision that was taken. The curator meant that the answer would serve as the closure.

**What is not of these days' matter.** Nearly nothing. The step by step replay under `method` is long, but whoever must recover lost scripts will use it. The figures of who read which part, under `why`, belong to the topic and to nobody else's account.

**What it has better than my page**

- It explains why the skill costs so much: the 14 rung workers account for only 0.62M of 1.70M, the rest falls to the other 37 agents, and 105 of the 138 reads of `revival-changes.md` were by the roles that keep that part up. I had only the total.
- It explains why shorter briefs did not pay for the skill: 9% less written, 17% more by price, because the text stays in the context.
- It says which of the three things to be measured was not counted, namely facts worked out again, and that this needs judging by hand.
- It names the unusable row on builds, and the reason.
- It sees that neither report had noticed the coordinator's questions in the skill, although the first had praised that very way into it. I had only the first half of this.
- It defines its terms for a stranger. My page assumes them.

## The three things

**Would somebody who was there find the days again?** Yes. The question, the refusal to write new scripts, the recovery, the doubt about Sonnet, the second judgement, the contradiction of the curator's impression, and the interruption by the leak are all there, in their order. The person would miss only that the comparison with no skill was never reported to the curator, and that the coordinator had itself asked Sonnet to judge.

**What would somebody with the like work do differently because of it?** They would recover the old scripts and prove them on the old batches before using them. They would look for a control inside the same batches when two changes arrive together. They would set cost against gain in one weighted unit. They would not run an A/B test on one pair of rungs. They would ask which aim nobody has measured, and find a priced way to measure it. They would not learn from it to keep the judgement out of the cheap worker's brief, nor that the reviews already hold a series of the skill's load.

**Grade: 4.** It can stand. Points 1 and 3 deserve a repair of a sentence or two each, and points 2 and 4 a sentence each.

**What in its build brought the faults about.** The account is told mainly from the two reports and from the messages. It gives what the Opus worker's brief asked for, but not what the Sonnet worker's brief asked for, and `from` names messages only. So a fault that lay in that brief shows up as the worker's. In the same way the difference between what a worker reported and what the coordinator passed on is not visible. The mixed figures come from telling the result by topic, with the better figure taken from whichever report had it, while the frame around it still says who found it and when. And the bound of the two days cuts off what became of the tool.
