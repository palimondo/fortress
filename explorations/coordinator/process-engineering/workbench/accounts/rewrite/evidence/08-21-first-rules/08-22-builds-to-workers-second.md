# The second, clean upgrade of the toolchain, 22 and 23 August 2026

## The days, before the account was opened

**What brought it up.** The first upgrade of the 2012 code to modern JDKs was 43 or more commits on top of a stranger's 2018 port, with many commits that repaired earlier ones. On 22 August, after the README was approved, the curator asked for the best order of commits for a clean branch and whether the coordinator still knew its goal (68b78a5a-8f13). The goal was a linear history on the last commit of the team (`a874948ac`), one tested commit for each step.

**The plan.** They settled that the README and the PDFs come first and the upgrade after (d8b1374a-c106), that the work runs in a second worktree, and that the plan stays on the old branch, because the curator did not want it in the new history (33dbcea6-f4dd, 73462146-0299). The curator had to ask where the speedup of the test suite was. The plan had missed it. The curator demanded that the plan survive compactions, and, instead of reading it, had a separate verifier attack it (f2e1e2aa-0f1e). The verifier had the real 2012 tree at hand and found two errors that would have broken the build, and seven smaller ones (581af505-38cc). The draft had described the tree of the port, not the 2012 tree.

**The trial.** The curator then asked to try the riskiest step alone, to see whether it could be simpler than the port's, and to check first that the baseline builds (469d2bbd-c6d0). It paid: the 2012 tree does not build on JDK 8 at all, and five files were enough where the port had edited about twenty (d24d27d5-2b6f). The trial was committed (`73f598202`), so step B3 became a cherry-pick with known test counts.

**Who does what.** The curator proposed workers that execute, verify and commit each step, so that the coordinator's context needs no compaction (77cec7f0-5fc4). The coordinator wanted to quote the plan into the briefs and to keep the commits. The curator corrected both: point to the plan, and let workers tick it and commit (76ddff2e-d9ac). The coordinator kept steps E1 to E6 and a cheap check between workers. This went into the plan (`d9ee1a3dd`), and the curator compacted the session before the start.

**The run, 23 August, 06:23 to 11:38.** One worker at a time did B1 to B8 and R1 to R8: first green suite at B7, a halved testFast at B8 (12m59s to 6m35s), JDK 25 at R8. No step failed its tests. What went wrong lay around the workers:

- The pre-flight `ant clean` in the old checkout deleted tracked generated files. They were restored (7d800bca-c57f).
- A worker that waits for a long suite ends its turn and sends a notice, then wakes again. The coordinator took B4's notice for its end and launched a "finisher". Two workers then worked on one commit and one draft file (80d2e5cb-cdac). At B8 it nearly repeated this (dc782185-07f1). After B4 it mostly learned to let such notices pass.
- The permission classifier refused two launches of the B5 worker, whose brief told it to push to `main`. From then on only the coordinator did that (80d2e5cb-cdac). A force-push that the curator had asked for was refused once too (b181e656-aa62).
- The curator followed on the phone and saw one commit. The coordinator blamed a stale page. The curator answered "Don't gaslight me!". It was the history of one file (4054ddb5-b112, bc74bfd1-4d30, 3601fdfa-76b1).
- The curator saw the coordinator compacted and asked why it did so much itself (246daf09-9d3e). The coordinator blamed LaTeX builds in the steps that it kept, and expected no second compaction (c8ffc340-64df). The record does not bear this out. Those steps took three minutes and about 20K tokens, and the LaTeX builds had run two contexts earlier. The context stood at 91K when the run began, and compaction came at about 145K. Four more came before the ladder ended, at 07:29, 08:43, 09:23 and 10:24. The plan file with its ticked list carried the work across each.
- The briefs did not stay short. B3's names the plan as contract and then repeats most of the step; R2's and R7's stand nearly alone. What worked in them: the expected tip, exact test counts, "stop and report" for anything else, logs never read whole.

**What the curator changed while it ran.** Squash two exhibit commits and drop the example programs (fa11b6f6-3e75, a50117ba-e9b3.1), fold in a repair of `.gitignore` (482ca594-e7a8), and drop the 1,079 generated files that the plan had decided to commit, which the 2012 team had never tracked (b00a80f9-7aec, 964fc95f-ab14, 4884ae44-19d0). Each rewrite waited until no worker ran, had a backup branch, and was proved by a diff; the last also by a full run from scratch (f0f216e3-2d96). The curator also asked for short reports: "I don't need long stories" (726ce13c-1f4d).

**The end.** The coordinator called the ladder complete (e32968a9-c8f6). The curator missed the tags, which had been agreed on 21 August (37219f2b-c3f7). They stood in `readme-plan.md`, never in the plan that was executed. Then came the rewriting of the messages, in three versions, because the first were full of process (6a239e87-2ce2, 992976d5-f400). The approval came at 17:25 (bfdb02f8-b43b), and 21 commits became 14 (`8332bd34f`), with eight `modernization/*` tags (94449d5a-1169). Three of them share a commit, which the curator first disputed and then accepted (8629e1b4-d27a). At 19:13 the curator called it concluded, with the tag push and the renaming of the branch left to do by hand (eae34322-c871).

**For whoever does this again.** Try the riskiest step before the plan is run. Have the plan checked against the tree, and against every earlier agreement, since both things that it missed had been agreed before. Let the plan's ticked list carry the state, because delegating did not prevent compactions. Know the difference between a worker's pause and its end. Show the curator the shape of the history early: three of the four rewrites undid choices that stood in the approved plan, which the curator had said they would not read.


## The account, held against the days

Read: `tmp/rewrite/account/08-22-builds-to-workers.yaml`. I checked its claims against the talk, the plan as it stood in `d9ee1a3dd` and `d73415020`, six whole briefs, the summaries after two compactions, and the branches.

**What it lacks or has wrong, the weightiest first**

1. **It does not say that the clean series never became `main`.** "Open" says that the curator still had to rename the branch and push the tags, as if this were pending. The branch `clean-ladder` still stands beside `main`, and their common ancestor is the team's last commit (`explorations/coordinator/lineage.md`, and `git merge-base`). The tags were pushed on 2 October (`explorations/coordinator/INDEX.md`, the line on `c2-proposal.md`). The account does say that `main` followed the old branch on the evening of the 23rd, but not that this stayed so. A reader months later can take the tree on `main` for the clean series, and will not see that the chief purpose of the work, a new history for the public, was not reached by it. One sentence in "outcome" mends this, with a pointer to `lineage.md`.

2. **The cause of the missed tags is not told.** The account says that the tags "had been talked of on the 21st and had not come into the plan". They had been decided: "Tags it is, add it to the README plan" (a53411a9-59bf), and they stood under "Settled decisions" in `readme-plan.md` (`afce2c3d1`). The plan that was carried out names that very file, in its list of what is not taken over. The faster test run was missed in the same way: on the 21st the two had agreed to take it early (cb8068b2-af1c), and the curator had to ask for it again. The account tells the two misses in two places and does not connect them. The reviewer was sent to check commits, and nobody was sent to check decisions. This is the most useful lesson of the plan for somebody who writes the next one, and the account does not give it.

3. **The rewriting of the commit messages is half a sentence, without its reason.** The plan ordered messages with "the full reasoning" and the test numbers, and the briefs repeated that. The curator found them "full of irrelevant process notes" while the run was still at step B6 (482ca594-e7a8), and the messages took three versions and most of the afternoon (6a239e87-2ce2, 992976d5-f400). Somebody who plans a series for the public would change the order to the workers because of this. If another account tells it, a pointer is enough.

4. **The reason for the place of the faster tests is given as if it had been the plan's.** The plan said only that the speedup needs a green state to be compared with (73462146-0299, and "Decisions" in the plan). That the first green run should be made with the unchanged tests of 2012 was said when the curator asked (5ac56710-eb79). This is small, but it turns a later justification into a motive.

5. **Two small things that the one who was there would look for are missing.** The curator asked to be told of each large step on the phone, and later cut the long reports down (dd4c7b20-b4bd.2, 726ce13c-1f4d). And the clearing of disk before the start deleted tracked generated files in the old checkout, since `ant clean` removes them (7d800bca-c57f). The second could happen again on `main`, which still tracks these files.

**What is not of these days' matter.** Nothing that disturbs. The account begins on the 21st, a day before the days that I was given. This is right, since the reason for the series and the ten lessons lie there.

**What it has better than my page**

- It explains the false alarms about workers more exactly. I wrote that the coordinator took a notice for an end. The account adds that the summaries after both compactions already held the rule, and that the second even said not to send another worker. I checked this, and it is so. The conclusion, that the rule alone did not help, is worth more than my sentence.
- It names what filled the coordinator's context: mostly its own writing, no output of builds. The counts for each context bear this out for all but the first. It also corrects what the coordinator told the curator about the builds of the specification.
- It found that the trial uncovered a fault in the step to JDK 11 that the review had missed, and that the worker of B3 reported two gaps and mended neither.
- Its "method" can be used as it stands: what a plan, a reviewer's brief and a worker's brief hold, and how to rewrite a series while it grows. My page has only pieces of this.
- The numbers that I checked are right: 21 commits, then 14; 20 workers; 1,377 and 382 tests; 11 to 12 minutes for a full run after the speedup; four more compactions during the run.

**What my page has and the account leaves out without harm:** the two-sided talk about who pushes to `main`, and the exact order of the compactions.

## The three answers

**Would somebody who was there find the days again?** Yes. The order of events, the questions of the curator and the turns that they caused are all there, and nearly all in the right proportion. They would miss the afternoon of the 23rd, which was long and heated and is two sentences here.

**What would somebody with the like work do differently because of it?** They would have the plan reviewed against the real base by somebody who is told that nobody else will read it, and would try the riskiest step first. They would write briefs that name the start commit, the expected numbers and when to stop. They would let a notice that says "waiting" pass, and would not count on workers to keep their own context small. They would not learn to gather the decisions that lie in other files, nor to settle the form of the commit messages before sixteen workers write them. And they could believe that the clean series is what `main` holds.

**Grade: 4.** The points to change are 1 to 3, each a sentence or two. Point 4 is a clause.

**What in its build brought the faults about.** The account stops at the evening of its last day, and "open" is written from that evening. So what came of the work later has no place, although the account is read months later and the repository has the answer in one line. The parts "course", "wrong" and "outcome" also pull one cause apart: the forgotten speedup stands in "course" and the forgotten tags in "outcome", so that their common origin does not show. The messages probably fell out because they belong to the last phase, after the workers, which the title leaves aside.
