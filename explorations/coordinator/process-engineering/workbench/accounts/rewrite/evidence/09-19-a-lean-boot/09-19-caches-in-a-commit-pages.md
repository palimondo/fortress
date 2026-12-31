# 19 September: a worker's caches in a commit

**A fault in how this page was made.** I opened the account in the same step as the brief, before I had read anything of the day. The brief asks for the opposite order. So the first part below is written from the sources, but it is not an independent look, and where it agrees with the account that agreement proves little. Where the two differ, I name the source.

## The day

**What brought it up.** In the afternoon a measurement had shown that C4, the microGPT program, runs only when Fortress's caches are already filled (5e110840). The coordinator sent a worker, ae128157dd84e195c, to find out why. Its brief told it to write only into a scratch folder outside the repository, and to give every run a private cache at `<out>/caches`, "fresh per experiment". So the caches lay, by the brief, inside the folder that held the evidence. The worker handed back at 16:45:37 (80298a0e): C4's two `MAX` declarations are an illegal overloading, and the cache hides this after the first run. It named an index of its captures, `CAPTURES.md`.

**The commit.** At 16:45:23 the curator had asked "Compact now?" (2798a895). The coordinator wanted to commit first (fcd30d43). It copied the worker's whole folder with `rsync`, without what was named `caches`. `rsync` was not installed. The output of that command also showed folders `caches1` to `caches6`, and 213 MB; the listing was cut at 30 lines and ended before `p2`, `p3` and `p4` (15ea9b8c, f8621beb). The second try used `tar` and left out `caches*` (3ca1dd1b). In `p4` the worker had copied a cache four times, as `cA` to `cD`, to delete a different part of each (46692e56). These came along.

The second try was one command: copy, show the size, edit the records, `git add` of the folder, `git diff --cached --stat | tail -2`, commit, push to `main` and to the container branch. Its output came back whole: "85M", "127 files changed, 206239 insertions", "pushed 85bf27ca7" (38453574). So the numbers were first seen when the push was done.

**Taking it back.** The coordinator saw it at once and found the four folders (cb32e4f8, ab10d11d). It tried to amend the commit and force-push both branches. The permission check refused the whole command as destructive (3de8f219, 3811995c). It then deleted the folders in an ordinary second commit, and told the curator that some 22 MB stayed in the history, that the refusal was correct, and that the choice was the curator's: leave it, or say "rewrite" (4100eff2, 5942b71f).

**The curator's question.** "How did that happen? Weren't caches in the .gitignore?" (83aff0f5). The coordinator answered that `.gitignore` names only the repository's own cache folder. It named two errors of its own: it had copied a folder and not named files, and it had committed although the summary "already said 127 files" (f62a5bb0). It wrote a rule into the protocol: evidence enters by an explicit list of files, and a staged change of more than a few hundred lines is looked at before the commit (2abed7f4, a129250f).

**The rewrite.** "rewrite the two commits if you can force push it out. I don't want that shit in the repo." (c632aafb). By then there were three commits. Another worker had unfinished edits in the same folder, so the coordinator built two new commits with `git commit-tree` from the trees that existed, moved `main` with `git reset --soft`, checked that no large file could be reached and that the other worker's edits still stood, and pushed both branches with `--force-with-lease` naming the old tip (9a284d84, fd1547b8, 5ac2d940, 43852a42). From the order to the finished push it took one minute (2fce1bf3).

**What came of it.** `main` has f4dc020099, 59 files with 679 lines, and 85a1454d29, the rule. The evidence itself was 57 files with 46 KB. The coordinator said that GitHub drops the unreachable files on its own schedule; nobody checked that. The rule was followed twice within the hour: 3cda0c60f1 at 17:12 (0fc13409) and 88cf9833af at 17:35, with 95 probe files (6331f36c, 006b0bd0). The talk of the day then went over to the `MAX` finding.

## The account against the day

Held against the day is the part of `09-19-evidence-into-the-repository.yaml` on the caches. The rest of that file, on the transcript index and on the running batch, belongs to 20 September. I read that morning's talk only in passing and do not judge that part.

**1. Wrong: how the size was missed.** The account says that the summary of the staged change "had shown the size before the commit, and it had gone on". The command shows otherwise (3ca1dd1b, result 38453574). Copy, size, summary, commit and push were one chain, and all numbers came back together with "pushed". Nothing in the chain stopped on them, and nobody could read them in time. The account took over the coordinator's own words of 16:49 (f62a5bb0), which are inexact in the same way. This weighs most, because it changes the lesson. A reader of the account learns to pay more attention. The case teaches to end the command after the summary, and to commit in a second one. The account's rule, to read the summary before the commit, is right, but a chain with the summary in it looks as if it kept the rule.

**2. Lacking: why the caches lay in the evidence at all.** The coordinator's own brief put the private caches inside the output folder (`<out>/caches`) and asked for a fresh one per experiment. The worker had to invent further names. The account says only that the worker "had made four caches for its experiments and named them `cA` to `cD`", which reads as the worker's whim. Whoever writes the next brief could put the caches beside the evidence folder and not in it, and does not learn this here. That this is a cause is my reading; nobody said it on the day.

**3. Lacking: the signs on the way.** The first, failed try had already shown that the exclusion by name did not fit: the folders were called `caches1` to `caches6`. The coordinator widened the pattern by one star and went on. The listing that it looked at was cut at 30 lines, before the folder with the four caches. And the worker had written an index of its captures, `CAPTURES.md`, from which a list of files could have been made. An exclusion by name fails without a sound, and the account does not say this as a general point.

**4. Lacking: the occasion.** The commit was made while the curator waited to compact the session (2798a895, fcd30d43). Somebody who was there would look for this first. Nobody named haste as a cause, so an account should give the occasion and leave the cause open.

**5. Out of date, without a sign of it: the rule.** Under `done` the account gives the rule of that day as the one that holds: evidence enters by a list of names. On 30 September a cleaning took the captures and logs out of `run-c4/` (11bf69c39b), and of the folder's evidence of 19 September only `CAPTURES.md` and `ROWS.md` are still on `main`. Today's `fortress-repo` skill, `references/committing.md`, says that captured output does not go into `main` at all, and that the report carries the lines that count. A reader who follows the account would carefully name 57 files that today should stay out. This lies after the day, but it decides what the account does to its second reader.

**6. Lacking: how much was worth keeping.** The commit without the caches had 59 files and 679 lines, against 127 files and 206,239 lines. The comparison shows at a glance what a look at the summary would have told.

**7. Imprecise: two points on the rewriting.** "Nothing of them can be reached from main" is right, and no branch in this clone has a commit that touches `p4/cA`, the one of the four folders that I looked for. But the pushed files stay on GitHub until it drops them. The coordinator said so (2fce1bf3), nobody checked it, and the account leaves it out. The account also does not say that the container branch had the same commits and had to be pushed too.

**Not of this day's matter.** The file tells three stories in one: the caches, the transcript index, and two things held back for a batch. Each of its sections goes through all three. To follow the caches one has to pick a paragraph out of `wrong`, `why`, `done` and `worked`. What the first two share, that something large went in unlooked at, is said nowhere.

**What the account has better than my page.** It says in one sentence why `.gitignore` did not help. It tells the rewriting in a form that one can repeat: the trees reused, `git reset --soft`, no file on disk touched, the lease with the old tip. It has the order of the refusal and the curator's word right. I checked its numbers and its two commits for this day, and they hold.

## The three answers

**Would somebody who was there find the day again?** Mostly. The copied folder, the 85 MB, the refusal, the curator's order and the rewriting are there. The wait for the compaction, the curator's anger and the question about `.gitignore` are missing, and the moment in which it went wrong is told wrongly.

**What would somebody with the like work do differently because of it?** They would name files and not a folder, would leave a refused force-push to the curator, and would know how to rewrite pushed commits beside another worker's edits. They would not learn to separate the summary from the commit, nor to keep caches out of the evidence folder, and they could commit captures that today's rule keeps out.

**Grade: 3.** It is right in outline and useful for the rewriting. Its main cause is wrong, and its rule is no longer the whole rule.

**What in the way it is built brought this about.** The `why` rests on what the coordinator said about itself, and the sources in `from` are nearly all messages; the commands and their results, where the cause can be seen, are not among them. The brief of the worker is not among them either. Sections by kind (`wrong`, `why`, `done`, `worked`), filled from three stories at once, break each story apart and leave little room for its course. And `done` has no place that says what became of a rule later.
