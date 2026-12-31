# The first three project skills: what goes into which, and what stays in CLAUDE.md (2026-10-03 to 10-05)

## What the days were (written before the account was opened)

**What brought it up.** On 10-03 the curator was comparing workflow designs for batch 10 and wanted uncapped "ultracode" designs, but worried that a fresh designer would rediscover how to work in this repository (builds, caches, which tests to run, the 13-hour restart). The coordinator answered that this know-how was spread over FACTS, POSITIONS, the workflow manual and the script, that no skill held it, and offered a skill of how-to "with no pipeline shape" (96118fdc). The curator said yes and asked for a lazy-loading skill in parts (3f902948). So the first skill was made for blinded designers, and that is why it names no batch roles.

**How the skills came apart, by the curator's comments on a review page.**
- Source citations left the parts, since a worker pays for them at each load; they went to one `sources.md` that no task loads (086e2cf1, 0f5f5c56).
- 10-04, 00:34: the container becomes its own skill, `remote-container` (e53f7012).
- 00:43: how the coordinator works and how agents' decisions reach the curator becomes a third skill, and the human is named by role, not by name (0d73e574). At 00:54 the curator worried that the skills would depend on each other (5b7f2445). The answer: dependence runs one way, by a contract. `fortress-repo` says what any agent reports; `coordinator` reads the reports and decides what reaches the curator; workers never load it (62bb2367).
- How test-first is checked is the batch skeptic's instruction and left `fortress-repo`; so did the separate test commit, which was the coordinator's ceremony and not the curator's rule (301c2905, 149d4030).

**Commit, then CLAUDE.md.** The coordinator kept the skills uncommitted, awaiting a yes. The curator asked what the downside of committing would be; there was none, since a skill is live once its folder is on disk (9967e253, ce1b1e51; `70736a81d`). The curator then had CLAUDE.md cut (1180e9e9): 101 lines to 50, then under comments to 31 lines and 232 words (`9cd56be21` to `8d446a4f7`). The test applied was whether every worker needs the line at every start. Repository history went to a part of `fortress-repo`. Kept: what the project is, which languages are known and that Fortress is not, the pointers to the skills, the coordinator's boot order (3ed9eb42). The coordinator's reason for a floor: a skill loads only when its description matches, so an agent that loads none still needs these (c54e32d2). The commit line, the never-commit line and a harsh "you were not trained" wording were dropped or softened (53bbe172, e01656ed, 5e64f506).

**Do they hold what the records hold, and do they load?** After a reboot the coordinator compared skills and records and filled the gaps (0c0fa81b, 272a8b34). The rule on which agent decisions are consequential, which it had composed itself, was confirmed (c53dd5f7). A fresh Fable worker reviewed them (29c62134). Trigger testing: the first worker had an invented harder set-up and a made-up spending cap and was stopped; a fresh one ran the skill-creator's procedure (ef54a459, 14bf9eab, 0f4b5630, bdd85a36).

**10-05, clarity, and a fourth skill made and undone.** Many rounds on two opening sentences went badly in a context of about 600K; after compaction the curator set the method: a comment marks a problem area, fix the section, a clean writer as backup, the reader is a novice (6afcef58). A cold read by a worker given only the skill found about 30 passages it could not act on (bf27feb1). The curator remarked that the container skill is irrelevant in a local container (e5a5858a). The coordinator proposed to split by platform, and the curator said do it now (bdd86ae7, 7ab5969a). It made `claude-session` and `cloud-container` (`a78e9ac37`). The curator objected twice: how a session behaves belongs in `fortress-repo` (4724358e, 2d6fa8ca). The worker's half went to `fortress-repo/references/session.md`. For the rest, running agents, the coordinator recommended `fortress-repo`; the curator first thought of a `batch-workflows` section there, then took it back: "it sound like coordinator's job" (8681f979, 11ed6a7b). `claude-session` was deleted (`9ac12b7e7`). The rename to `cloud-container` had not been asked for, but stayed (fea3873a, 79e22f62, c21f7d40).

The curator also stopped batch roles from entering `fortress-repo` through the cold read's fixes: they had been left out on purpose, and the brief says who does what (19b8cd96, dce31247; POSITIONS `480c993ed`). The register went halfway to ASD-STE100, without slogan openings (4724358e, ab800b78).

**What came of it.** Three skills. `fortress-repo`: all that an agent needs to work here, wherever it runs, including long commands and waits, with no roles. `coordinator`: delegating, running agents, the record, talking to the curator. `cloud-container`: this platform only, so that a local set-up can leave it out (fac98a6c). CLAUDE.md at 33 lines points to them. A second description run passed 20 of 20 for each, at about 4.3M tokens (3badb68b). Open at the end: the curator's read of the rewritten `fortress-repo`, the same rewrite for the other two, five decisions from the rewrite, the trap scenarios, and whether the protocol retires (it became a pointer on 10-13, `fe4dcc1e4`).

## The account held against the days

I opened `10-03-three-project-skills.yaml` only after the page above was saved. I checked its claims against the talk, the first worker's brief and report, and the skills as they stood at `07cc1eb425`, the last commit of these days on them.

### What it lacks or has wrong, weightiest first

1. **It leaves the impression that the skills were sound, and does not say that `fortress-repo` was rewritten whole a day later.** Under `worked`, the comparison finds that the skills held "nearly everything", and the Fable worker finds them "correct in substance". Both of these readers had the records in their context. On 10-05 a worker who was given only the skill found about 30 passages that it could not act on and 25 terms that were never defined; five of them would have led to a wrong action (bf27feb1, `explorations/reviews/skills-cold-read-fortress-repo.md`). A writer then rewrote the skill part by part (`075e55d447` to `073d3f6070`). The lesson for somebody who writes a skill is missing: a check against the records shows whether the content is there, and only a reader without the records shows whether it can be used. If another account tells the cold read, this one needs one sentence and a pointer.

2. **It gives as the outcome a text that lasted less than two hours.** It says that "the skill now names the three cases in which caches are deleted". That list came in at 04:12 on 10-05 (`d84de67532`). At 05:47 the curator questioned it, remembering a switch of `compileAll` that keeps the caches (6afcef58). The coordinator agreed that the list said this badly (8e1a8bb2) and removed it at 05:53 (`a6921d8170`, 02572b4f). At the end of the days the skill says the opposite of three cases: "Only `ant compileAll` deletes the caches", with the switch explained beside the build. A reader who trusts the account learns a wrong rule on the caches.

3. **It does not tell that the rule "no batch roles" was nearly lost, and why.** The account gives the rule and its reason well. But on 10-05 the coordinator, after a compaction, had told the writer to mark which passages are for a batch worker, because the cold read had asked who runs the gate. The curator had to say that the roles were left out on purpose (19b8cd96, dce31247). Only then was the reason written into POSITIONS (`480c993eda`). Whoever repairs a skill later will meet the same thing: a deliberate gap looks like a defect to a fresh reader, unless the reason is on record. The answer that was found is missing too: the skill says how each step is done, and the brief says which steps an agent does.

4. **The final boundary between the three skills stands only inside the story of a mistake.** The rule that each agent loads only what applies to it, and that a local set-up leaves out the cloud skill, is the answer to the topic. It appears at the end of `first_try`. `method` describes the state of 10-04, and its sentence that dependence goes one way was loosened on 10-05: `fortress-repo` and `cloud-container` now point to `coordinator` for running agents, which the coordinator reported (669e57dd).

5. **CLAUDE.md is half of the topic and gets four sentences.** They are right, and they give the best reason, that a skill is loaded only if its description fits. Missing are:
   - the curator's test, whether every worker needs the line at every start (8866c98d, 1541bad6);
   - the size that it came to, 31 lines from 101;
   - that the coordinator's pointer to the boot order stayed;
   - that the rules on what is never committed went, although the coordinator had wanted to keep them, because `fortress-repo` is loaded before a commit and the folder of decks is ignored by git (5e64f506, 8f21c047).
   With these, somebody who trims the file again could decide line by line.

6. **It says that a skill loads only if its description fits, but not that this was tested.** Two runs of the skill-creator's procedure tested it, about 7.6M tokens by the coordinator's estimates (bdd85a36, 3badb68b). One result matters for the split: the new description of `fortress-repo` no longer mentions reports, so from then on every brief tells its worker to load the skill. If this is told elsewhere, that one consequence still belongs here.

7. **The wrong split had been proposed to the curator first.** The coordinator had laid out the split "by platform, not by role" (bdd86ae7), and the curator said to do it at once (7ab5969a). The account reads as if the coordinator had acted alone. At the end it also recommended `fortress-repo` for the part on running agents, and the curator chose `coordinator` (22c40980, 11ed6a7b). So the go-ahead had not shown that the two meant the same thing.

### What it has better than my page

- It names what was wrong before: every agent paid for 101 lines, two of which were false. My page only says that the file was cut.
- It tells how the first worker had to deal with sources that disagree, and which four places it found out of date.
- It compares the two checks with what the curator found afterwards, that neither had named a rule that went too far. That is a real lesson, and my page lacks it.
- It says why the talk on `claude-session` took four exchanges: the coordinator asked about a name of its own making.
- Nothing in it is foreign to these days. The numbers that I checked are right: 18 hours uncommitted, eight missing things, three disagreements, twelve corrections, four exchanges.

## Verdict

**Would somebody who was there find the days again?** Yes for 10-03 and 10-04, and for the wrong split of 10-05. The rest of 10-05 is missing: the cold read, the rewrite, and the roles that almost came back. They would object to the three cases on the caches.

**What would somebody with the like work do differently?** They would keep sources out of the parts, split by who loads a text and not by its subject, commit a skill at once, and compare it with the records in both directions. They would not know to give it to a reader without the records, or to write down why something is left out on purpose. Both are what the project learned last and paid most for.

**Grade: 3.** The base is good. One statement is wrong, and three or four sentences are missing.

**What in its build brought this about.** The account tells the making in `method` and the result in `worked`, and both stop at the evening of 10-04. What came on 10-05 had no place except as `first_try`, although it was the last thing to happen and not the first attempt. So the final boundary landed in a story of failure, and the rewrite landed nowhere. The error on the caches has the same cause: it was taken from the message that announced the change (d8fa500c), and nobody looked at how the skill stood when the days ended.
