# Whether an agent loads the right project skill, and how that is tested: 4 to 5 October 2026

## The days, before the account was opened

**What brought it up.** Three project skills had been committed on the morning of 4 October: `fortress-repo`, `remote-container` and `coordinator`. `CLAUDE.md` was cut to a few lines the same morning, so an agent now got most of its knowledge only if the right skill loaded. In the evening, before reading the skills on a page, the curator asked for a test, "some kind of adversarial": does each skill trigger in the cases it is for, and is "the correct loading of the resources" triggered (8093f969-2784). The curator believed that the skill-creator skill had a protocol for it.

**The first worker, stopped after seven minutes.** The coordinator did not use that protocol. It wrote a harness of its own into the brief: read-only runs against the real skills in the repository, eight routing scenarios (which parts does an agent open once the skill has loaded), changes only proposed, and a cap of 1.5M tokens that the worker had to measure against (cfca9f79-7bf4). The curator took it apart in four messages. Why does it not optimize directly, and why the unusual scenario (ef54a459-4ae5)? Where does the cap come from (96ed53b4-4073)? "I made it up" (0bd92622-a758). Watching the spend is the coordinator's job and not the worker's (14bf9eab-64e3). Then: stop it, start afresh with the normal instruction and the skill-creator's script, "Do not make up a harder scenario for it" (0f4b5630-deb9). The coordinator had good reasons for its harness, given in 091bb8dd-9391: the script tests a copy of the skill, which would compete with the installed original. It had got as far as one trivial probe run.

**The first optimization (20:03 to 20:38).** A fresh worker with a short brief ran the skill-creator's "Description Optimization": 20 queries a skill, half of them near-misses, three runs each. The curator's aim: "If they don't trigger at the right time, we have a problem"; tell me if the spend goes high (169fecea-30a4). Results (bdd85a36-51e5, `a9c0573d4`, `explorations/reviews/skills-description-optimization.md`):
- `fortress-repo` was replaced: from 52 to 59 of 60 runs right. The old text loaded for the coordinator's boot note, a batch report and the Stop hook. The other two were kept.
- With the script's default of ten runs at once, each run saw the other runs' copies of the skill, and only 1 of 9 counted as triggered. With `--num-workers 1` it was 9 of 9.
- The runs saw neither `CLAUDE.md` nor the two sibling skills.
- The new text no longer named the report contract, so the coordinator made every brief name `fortress-repo`.
- It cost about 3.3M tokens by estimate. The coordinator's check-in at 20:33 saw 0.15M, because the nested runs leave their usage in no transcript that `tools/spend.py` reads. So the curator was not told in time. The coordinator promised to mend the script; the second run was not counted by it either.

**The second optimization (5 October, 07:44 to 08:10).** The curator had `remote-container` split along the line between Claude Code and the cloud platform, and said that the trigger test must then run again, since there is no point in testing traps for workers "if they don't know when to trigger those" (7ab5969a-c5a1). A fourth skill, `claude-session`, existed for about 80 minutes and was folded into the other two at the curator's word (4724358e-6e77, 11ed6a7b-6310). The coordinator waited until the boundaries stood, then launched the test with the first report in the brief. It ordered near-misses drawn from the two sibling skills, and each description under 1,024 characters; `coordinator`'s had grown to 1,667 and was cut off in the skill list (669e57dd-d8f2). This time each test root held the siblings. All three ended at 20 of 20 (3badb68b-5bbc, `18c042aca`, `skills-description-optimization-2.md`): `coordinator` 897 characters, `fortress-repo` 995, `cloud-container` kept at 1,005.
- The script had to be overruled twice. Its `best_description` keeps the first text on an equal test score and never checks the starting text's length, so it returned the over-long old ones.
- For `fortress-repo` the old text also had 60 of 60, so the gain is length, not a measured score.
- `coordinator`'s new text ends in "generic multi-agent or ADR questions", copied from two test queries. It was seen and left.
- It took 485 runs, about 4.3M tokens, against 3M estimated.

**What was left open.** The second half of the first question, whether an agent opens the right parts of a skill, went with the first worker and was not measured in these days. On 5 October the coordinator said so in its way: the optimizer tests only whether a description makes the skill load, not whether its content is understood (46924aee-1d2f). A cold read by a fresh worker was run for that, and trap scenarios were planned. The worker wrote all queries itself, and nobody reviewed them. On 8 October came the first look at real work: all five workers launched that day loaded `fortress-repo` first, four of them without a word of it in their briefs, through `CLAUDE.md`. An agent that only reads and reports remained unmeasured (015d118c-1d7e).

**What I would tell a colleague.** Run the tool's own procedure first, with a short brief. Use one run at a time and put the sibling skills into the test root. Settle the boundaries between the skills before paying for the test. Reckon 60 runs for each scored text, at about 9K tokens written each, and count them yourself, since the spend script does not see them. Read the text that the loop returns before applying it.

## The account held against the days

The account read: `episodes/10-04-skill-descriptions.yaml`. Its numbers agree with the two reports and the talk wherever I checked them. What it says of the abandoned test, of the copies, and of the missed spend is right. The weightiest points come first.

### What it lacks

1. **The loop can return a description that is too long, and did so twice in the second round.** The account never names the limit of 1,024 characters. It also does not say that the script keeps the first text on an equal test score and does not check the length of the text it started from. So the script's answer for `coordinator` was the old text of 1,667 characters, and for `fortress-repo` the old one of 1,065. The worker overruled it both times (second report, decisions 2 and 4, and its defects). The account says only that the loop "picks the text that does best on the other eight". Somebody who runs the loop again on the strength of that would keep the over-long text and believe that the test had chosen it. The account does say that the returned text "still needs a reader", but its example is a wrong sentence, not this.
2. **`fortress-repo` got a new description in the second round too, and the account does not say so.** It says that the skill passed every request with its old description, so that the test could not tell old from new. A reader concludes that the old text stayed. In fact it was replaced by one of 995 characters, for the length and for the new boundaries (`18c042aca6`). Only the container's skill kept its text.
3. **Why there was a second round.** The account says "after the skills had been cut anew" and no more. The curator had `remote-container` split and asked for the test again, because there is no point in testing traps for workers "if they don't know when to trigger those" (7ab5969a-c5a1). The coordinator then waited until the last fold had landed before it paid for the test. Somebody who was there misses this turn. Somebody who was not misses the rule in it: a change of the boundaries between skills calls for a new test, and the test comes after the boundaries are settled.
4. **The first round's runs did not see `CLAUDE.md`.** The account says only that each skill stood alone. The first report and the coordinator (bdd85a36-51e5) name both. `CLAUDE.md` is what tells every agent of this project to load `fortress-repo` before it works, so the scores speak of the description alone and not of what happens in the repository. The second report does not say whether its test folders held `CLAUDE.md`. A line on the first look at real work would complete this: on 8 October all five workers of the day had loaded the skill first, four of them without a word of it in their briefs (015d118c-1d7e). That lies after the days, but it answers the question in `matter` better than the test does.
5. **The worker wrote the requests itself, and nobody reviewed them.** Both reports say so; the procedure has a step in which a person reviews them, and it was skipped. One effect was seen: `coordinator`'s new text ends with "generic multi-agent or ADR questions", taken from two of the test's own requests (3badb68b-5bbc). The reader should know that 20 of 20 is a score on requests of the worker's own making.
6. **The curator had asked to be told if the spend went high (169fecea-30a4), and was told only afterwards.** The account tells of the coordinator's wrong reading but not of this request, which is why it mattered. It also does not say that the script was to be mended (bdd85a36-51e5) and that the second round was again invisible to it. Its history shows no change until 30 November, and that one is about something else. The practical advice, to count the runs and multiply, has to be guessed.

### What it has wrong or askew

1. **The title judges the second round unfairly.** "A second cost 4.3M tokens and gained a single one" says that the round was a waste. Its purpose was to check three skills with new boundaries, against each other, and to bring two descriptions under the limit. It did both. This is the line that is read first, and perhaps alone, and it advises against repeating a test that the curator had asked for on good grounds.
2. **The reason given in `open` is not quite the one of the day.** The account says that a worker that only reads might not load `fortress-repo` "since the new description speaks of touching the code". The coordinator's reason was that the new text no longer mentions what a report must hold (bdd85a36-51e5). "Touch the code" is the wording of the second round, a day later.
3. **The cause in `wrong` is a reading, told as a fact.** That the old description "had listed too much" is likely, since it names the coordinator's records and the launch of agents. But neither report says it. This is a small matter.

### What is not of these days' matter

Nothing. The account keeps to its topic, and leaves out the split and the rewriting of the skills, apart from the reason named above.

### What it has better than my page

- It explains how the script counts, step by step, so that one understands why ten runs at once gave one right in nine. My page only states the numbers.
- It says that the figures for tokens leave out what was read from the cache, and gives the size of that.
- It tells of the wrong last sentence in the returned text for `fortress-repo`, and that the final text was tested again. My page leaves this out.
- It says when a request counts as passed (two of three runs).
- Its `open` states plainly that the opening of the right parts was never tested. In the days themselves this loss was never said aloud; the account noticed it.

### The three questions

**Would somebody who was there find the days again?** The first evening, yes, and well: the test that was stopped, the invented limit, the plain procedure, the missed spend. The second morning only in part. Its trigger, the wait for the boundaries, and what was done to `fortress-repo` are missing.

**What would somebody with the like work do differently because of it?** They would use the skill-creator's scripts instead of a design of their own, run one at a time, put the neighbouring skills into the test, read the returned text, and not trust the spend script. That is most of what the days taught. They would still walk into the length limit and the tie that keeps the old text, take the scores for the behaviour in the repository, and perhaps skip a needed second round because of the title.

**Grade: 3.** It is passable, and near to a 4. Correct the title, add the limit and the tie, say that `fortress-repo` was replaced in the second round, and give the reason for that round. It would then be a 4 or a 5.

**What in the way it is built brought this about.** The fields sort by kind and not by time. `method` tells both rounds at once, and `worked` then has a short paragraph for each, which holds only scores. So the second round has no place where its own trigger and its own difficulties could stand; `wrong` and `first_try` belong to the first round alone. And where a result is told as requests passed, a change made for another reason, such as the length, looks like no gain and drops out.
