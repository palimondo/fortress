# The publishing of `docs/` as a site by GitHub Pages, 2026-11-05 to 2026-11-06

## The days, written before the account was opened

**What brought it up.** On the morning of 11-05 the curator, proud of the rebuilt revival page, had it linked from the README (3b933ef7). The link went to the Markdown. At 11:25 they asked whether readers could also be given the richer HTML version, with the Markdown kept as the base (cc109e01). The coordinator explained that GitHub shows an HTML file as source, and offered GitHub Pages or a publicly shared artifact. It recommended Pages, because the site lives with the repository and needs no step after a landing (8e724fb5).

**The site.** At 11:35 the curator set Pages to "Deploy from a branch", `main`, `/docs` (63b7e0bc). A worker made `update.py` write the copy `docs/revival-story/` at each run (`e7c27de39`), the README got the link (`86818369f`), and the coordinator checked that the page serves (3340dd21).

**The first mail, 11-05 11:37** (0dbe1087). Run 1 had started when Pages was switched on, before `docs/` was on `main`. There was nothing to fix. The coordinator said in passing that every push to `main` now triggers a Pages build, and that this mail was the last "unless something breaks" (de3f5620). Nobody asked what that means in a repository that gets dozens of record pushes a day. Within 30 hours there were 191 runs, and only two commits had touched `docs/`.

**The second mail, 11-06 16:26**: "Please investigate and fix" (69688aae). Run 180's deploy step had polled GitHub for ten minutes and timed out. The coordinator called it a stall at GitHub, noted that no push since the last deploy had touched `docs/`, called the cancelled runs normal, and changed nothing (eb7190ea). Run 182 succeeded (4b8a133a).

**The third complaint, 17:39**: "I'm getting again emails" (cb8fd575). Runs 190 and 191 were refused because a cancelled run's deployment still counted as in progress. Only now did the coordinator name the cause that lay in our own setup: every push deploys a folder that did not change. It proposed a workflow that runs only on `docs/**` (3977d281). The curator said to prepare it (27a94a97).

**What the container may not do.** The push of `.github/workflows/pages.yml` was refused with git and with the API, because the Claude GitHub App has no `workflows` permission. The coordinator gave the file's text in chat (4faed3ba). The curator committed it (28f2eb3c, `b8606fc30`) and had already set the source to "GitHub Actions" (92ecf4b7). Starting the workflow was refused to the coordinator too (94bb26c4).

**The last exchange, 18:09 to 18:11.** The curator's first run by hand failed after three minutes, and they were angry: "the same shit", what was the action supposed to improve, why does copying one folder time out (17a8e530)? The coordinator answered that the job's own part took seconds, that GitHub's service refused, and that the afternoon's burst had used up Pages' limit of about ten builds an hour. The action's gain was fewer deployments, not faster ones. The curator could re-run it after 18:40 or leave it (87465794). They went on to another topic without a word on it.

**What came of it.** The next change to `docs/`, on 11-07 at 16:51, was published by the new workflow in 17 seconds, and so were the following ones (GitHub's run list, which I read today: 76 runs to 12-29, 69 successful, 7 failed). The talk never says that the fix worked. The boot note of 11-09 still said that the next change "tests it".

**The explanation by the limit does not hold, as far as I can see.** GitHub's page on Pages limits says that the ten builds an hour do not apply to a site published by a custom workflow, and it was such a run that failed at 18:05. The branch runs do not fit either: on 11-06 between 10:54 and 11:53, 20 runs started, 13 succeeded, 7 were cancelled and none failed, while run 190, the first to be refused in the evening, was only the eighth in its hour. What the logs do show is a deployment stuck at GitHub after a cancelled run (job log of run 191), and then "queued" until GitHub gave up. The coordinator gave the limit as the cause without having looked it up, and the boot note kept it as a fact.

**What I would hand on.** A Pages site that deploys from a branch deploys at every push, whatever the push touched; where agents push all day, take a workflow with a `paths` filter from the start. A repeated failure mail is a question about our setup, even when each single failure is GitHub's. From this container, files under `.github/workflows/` and the start of a workflow are the curator's to do. And look at the next run, then say that it worked.

## The account against the days

The facts that I checked in the account hold: the times, the counts of runs, the refusals, the commits, what the script writes. In three places it is better than my page, named below. What it lacks lies mostly after its last day.

**What it lacks, the weightiest first**

1. **That the workflow works.** The account ends with "No run of the new workflow had succeeded yet". This was true on the evening of 11-06, but the first change to `docs/` after it, on 11-07 at 16:51 UTC (`2c3c669f8b`), was published by run 2 in 17 seconds, and so were the changes after it. GitHub's run list shows it; the talk never says it. Somebody who reads the account months later must take the site's publishing for unproven, and may test or rebuild what has run for weeks. One sentence under `outcome` settles it, with the run list named as its source, and `open` then keeps only the unexplained refusal.
2. **That the limit is refuted, and not only unproven.** Step 7 rightly calls the limit of ten builds an hour the coordinator's reading. Two facts go further. GitHub's page "GitHub Pages limits" says that this limit does not apply to a site published by a custom workflow, and the refused run was one. And on 11-06 between 10:54 and 11:53 UTC, 20 branch runs started and none failed (13 succeeded, 7 were cancelled). This matters because the boot note carried the limit on as a fact, at least to 11-09, so a reader can meet it there without the doubt.
3. **That the site was there for readers to be proud of, in the curator's own words.** The account's `matter` says what the page is for, but not that the curator called it a document they are proud of and wanted "above the fold" (3b933ef7). The one who was there would know the day by this. It is a small loss.
4. **How the end sounded.** The curator wrote "I think it's the same shit. It is taking ages and it doesn't work" (17a8e530). The account keeps only the question what the workflow was supposed to improve. That the promise "the emails stop" was followed within minutes by another failure mail is there, but one has to put it together from step 6. A few of the curator's words would show what the missing warning cost.

**What it has that is not of these days' matter.** Nothing that would have to go. The wrapping of the HTML, `.nojekyll` and the forwarding `docs/index.html` in step 1 stand in the script's README as well, which the account names, so they could be shortened. They do no harm.

**What it has wrong.** I found no wrong statement. One wording can mislead: `outcome` says "The next push, which left `docs/` alone, started no deployment", which is right (`7785a331b`, 18:07), but beside the failed run it can be read as if nothing was ever deployed again. Point 1 would cure this too.

**What it has better than my page**

- Step 2 shows the moment at which the mails could have been prevented: the coordinator wrote both halves of the cause in one answer, and did not put them together. This is the most useful sentence for a reader with the like work.
- Step 4 counts the runs correctly, seven in eight minutes, where the coordinator had said twelve in half an hour, and it explains how the cancelled run blocked the next ones. The part `workflow` then ties this to `cancel-in-progress: false`. I had missed that this line answers the evening's failure.
- `outcome` lists the three steps that only the curator can take. Somebody who has to change a workflow from the container finds at once what to ask for.

## The three answers

**Would somebody who was there find the days again?** Yes. The order of the mails, the answer "nothing to fix" given twice, the refused push, the curator's own commit and the failed first run are all there and in their places. Only the curator's tone at both ends, pride and anger, is missing.

**What would somebody with the like work do differently because of it?** They would not let a site deploy from a branch into which agents push all day, but filter by path from the start. They would ask at the first failure mail what starts the runs, and not only why one failed. They would hand the curator the workflow file, the setting and the first start in one message, and say beforehand that the first run may fail. They would not repeat the limit as a fact. But they would believe that the workflow has never yet succeeded, which is wrong.

**Grade: 4.** The account is right, in order and useful; two sentences on what is known today would make it a 5.

**What in its build brought the shortfall about.** The account closes on the last message of its last day, and its sources are the messages of the talk. So `open` states what was open that evening as if it were open now, and nothing in the form asks whether the matter was settled later. Here the answer lay outside the talk, in GitHub's run list and in `git log -- docs`. A question asked of every `open`, "is this still so today, and how do we know?", would have found it.
