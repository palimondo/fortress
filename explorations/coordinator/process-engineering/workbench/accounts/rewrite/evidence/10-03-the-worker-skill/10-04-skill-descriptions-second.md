# Whether an agent loads the right skill, and how that was tested: 2026-10-04 to 2026-10-05

## What these days were (written before the account was opened)

The three project skills (`fortress-repo`, `remote-container`, `coordinator`) had just been committed and reviewed. An agent sees only a skill's description, the text at the top of its `SKILL.md`, and decides from it whether to load the skill.

**The ask.** On 10-04 at 19:54, about to read the skills, the curator asked for a test by the skill-creator skill's own protocol: does the right resource load from a given use case, with something like a trap (8093f969-2784). The coordinator did not use that protocol. It briefed an Opus worker (acbbd2178d8ae7cbd) to read the skill-creator's scripts but "not run its scripts as they are", and to build a harness of its own: read-only `claude -p` runs in the repository, a second test of which parts an agent opens (routing), a report of proposals only, and a cap of 1.5M tokens that the worker had to project and keep (cfca9f79-7bf4).

**Three corrections in eight minutes.**
- Why outside the repository, why not optimize directly, why the unusual scenario, "would that even work?" (ef54a459-4ae5). The coordinator let the worker edit in place and defended the rest (091bb8dd-9391).
- Where does the cap come from? (96ed53b4-4073). "I made it up" (0bd92622-a758). The curator: the spend is the coordinator's to watch, not the worker's (14bf9eab-64e3). This became a position and a line in the skill (`5cd4bdfe10`).
- Stop the worker and start from scratch with the normal instruction and the skill-creator's script; "Do not make up a harder scenario for it" (0f4b5630-deb9). The new brief is a few lines long (worker a893c8ec990fac35b; 5fe7c038-bd06). The curator accepted a high spend if told of it: "If they don't trigger at the right time, we have a problem" (169fecea-30a4).

**First run** (bdd85a36-51e5, `a9c0573d44`, `explorations/reviews/skills-description-optimization.md`). Each skill had 20 queries, 10 that should load it and 10 near-misses, with 3 runs a query.
- `fortress-repo` loaded wrongly for boot notes, batch reports and the Stop hook. Its description was replaced: 52 of 60 runs right before, 59 after. The other two were kept.
- The script's default of ten parallel workers under-counts, because the runs see each other's temporary copies of the skill: 1 of 9 runs triggered with ten, 9 of 9 with one. Hence `--num-workers 1`.
- The test's folder held neither `CLAUDE.md` nor the sibling skills, so a near-miss had no right skill to go to.
- The optimizer's last sentence sent boot notes to `remote-container`, which is wrong. The worker reworded it and scored it again.
- The new text no longer named the report contract, so every brief was to tell its worker to load `fortress-repo`.
- It cost about 3.3M tokens in about 370 runs. The coordinator's check at 20:33 saw 0.15M, because the test runs stand in no transcript that `spend.py` reads.

**Between the runs.** On 10-05 the curator asked for a fresh reader and for trap scenarios (f9f4e6ef-a180). The coordinator separated three questions: does the skill load, can a reader act on its text (the cold read), does an agent then take the better way (traps) (46924aee-1d2f). The optimization answers only the first. The curator had `remote-container` split by where it applies, and the trigger test repeated after that, since testing traps is pointless if workers don't know when to load the skill (7ab5969a-c5a1). The split made `claude-session` and `cloud-container`. Within the hour the curator found that `claude-session` belonged with the repository skill (4724358e-6e77). The coordinator agreed: every worker has that skill loaded already, so there is no separate skill that can fail to load (428473e8-2898). The agent-running part went to `coordinator` (11ed6a7b-6310). The optimization waited until the three skills stood.

**Second run** (07:43 to 08:10, worker a25249703caaa658d; 3badb68b-5bbc, `18c042aca6`, `07cc1eb425`, `skills-description-optimization-2.md`). The sibling skills were present, and 8 of each 10 near-misses belonged to a sibling.
- `coordinator` went from 1,667 to 897 characters and from 58 to 60 of 60 runs. Its long text had been cut off mid-sentence in the skill list (669e57dd-d8f2), and it missed "I'm going to read your last six turns ... hold".
- `fortress-repo` went from 1,065 to 995 characters, 20 of 20 before and after, so it gained length and no score. `cloud-container` was kept.
- The script returns its starting text on a tie, even when that is over the limit of 1,024 characters. The worker therefore took the shorter candidates by hand.
- It cost 485 runs, about 4.3M by the one measured run, against an estimate of 3M.

**What came of it.** All three descriptions passed their queries. The worker had written the queries itself and nobody reviewed them. The routing test was dropped with the first worker and not taken up again in these days; the trap scenarios were still waiting at the end.

## The account held against the days

I checked its figures, times and quotations against the talk, the three briefs, both reports, the skill-creator's scripts and the second worker's commands. Apart from one attribution (point 5), I found nothing wrong. The points are in order of weight.

**What it lacks**

1. **Why the fourth skill was dissolved.** The account says only that it "was dissolved again within some 80 minutes". The reason is the most useful finding of these days for somebody who decides how to cut skills. The curator said that how Claude Code behaves anywhere belongs with the repository skill (4724358e-6e77). The coordinator gave the ground for it: every worker has `fortress-repo` loaded before a long command, "so there's no separate skill for it to fail to load" (428473e8-2898). Without that, a reader learns how to tune a description, and not that the surer way is to put what every worker needs where it is loaded already. Neither 428473e8-2898 nor this reason stands in the account.

2. **That the tested skill itself must not lie in the test folder.** The coordinator's objection to the scripts was that the installed original would compete with the copy. The method never says how this was solved. The solution was a folder of its own that holds the other two skills and not the original of the tested one (the second worker's commands at 07:48 show it). Item 2 says that "the other skills belong into that folder". A reader who runs the scripts in the repository, or copies all three skills over, gets the very fault that the coordinator had feared. One sentence is enough, and it would also show that the reason for the home-made design had a simple answer.

3. **The trap scenarios, as something left open.** The curator asked for traps in the first message and again on 5 October, now as a side project (f9f4e6ef-a180). The coordinator worked out a design: real mistakes of earlier workers, each put to a fresh worker who says what it would do, with a grader (46924aee-1d2f). It was still waiting at the end (9c275254-1bcb). The account mentions "trying out traps on workers" in passing, where a reader who was not there cannot know what is meant, and `open` does not name it. `open` also says that the reading by a fresh worker "was started". In fact it came back the same morning with about 30 passages that a new reader could not act on, and `fortress-repo` was rewritten from it before the second round.

4. **What the limit of 1,024 characters means.** The account says that two overlong descriptions were kept, but not why: Claude Code still listed texts of 1,125 and 1,460 characters whole (bdd85a36-51e5). Only the one of 1,667 was seen cut off. A reader now takes 1,024 for the length at which the list cuts. It is the skill-creator's limit; the cut that was seen lies somewhere between 1,460 and 1,667.

**What it has wrong**

5. "The worker should improve the descriptions directly, since such a change is easily undone" is told as the curator's objection. The curator only asked why the worker did not do so. The reason is the coordinator's, in its answer (091bb8dd-9391). This is small, but somebody who was there would notice.

**What it has that is not of these days' matter:** nothing of weight.

**What it has better than my page**

- It says that the question about the parts "went with the first design, without a word on it". That is so: the coordinator's message on the new worker names two adaptations and not this loss. My page says only that the test was dropped.
- It explains what the old description of `fortress-repo` had said that made it load wrongly, and what the new one does instead. That can be used for any other skill.
- The method is set out as steps with their reasons, and it says how narrow the measurement is: only the first tool call counts.
- It sees that `CLAUDE.md` was missing in both rounds, so loading in the real repository was never measured. My page says it only of the first. The second worker's commands confirm the account.
- It says that the review of the requests by a person is a step of the procedure, and why.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The order of events, the curator's objections, the restart, the two rounds and the unseen spending are all there and in proportion. Such a reader would miss the reason for giving up `claude-session` and the plan for the traps.

**What would somebody with the like work do differently because of it?** They would use the skill-creator's scripts at once instead of a design of their own, run one session at a time, lay the neighbouring skills beside the tested one, read and measure the text that the loop returns, count the spending by sessions, and give the requests to a person to look over. They could still leave the original in the test folder, and they would not learn to ask first whether a separate skill is needed at all.

**Grade: 4.** It is right and useful, and four or five sentences would mend it.

**What in the way it is built brought the gaps about.** The account follows the test. What was decided about the cut of the skills comes in only as a reason for delay, so its own reason fell out. The fault that the coordinator feared stands in `course` and its solution would belong in `method`, and nothing joins the two. `open` was gathered around what the test did not measure, and so it passes over what the two had planned and left waiting.
