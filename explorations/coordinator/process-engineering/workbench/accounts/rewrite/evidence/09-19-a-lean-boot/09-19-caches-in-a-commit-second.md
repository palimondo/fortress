# The commit of 19 September 2026 with the caches of the C4 investigation

## The days, as I found them (written before I opened the account)

All of this happened between 16:25 and 16:54 UTC on 19 September, most of it in the eight minutes from 16:46.

**What brought it up.** A measurement had shown that C4, the flat microGPT program, fails on its first run from an empty interpreter cache and passes on the second (5e110840-2224). At 16:25 the coordinator sent a worker to find out why (brief of ae128157dd84e195c). The brief told the worker to write only into a scratch folder outside the tree, to use a fresh cache for each experiment, and to give no git command that changes state. So the evidence lay outside the tree, among 213 MB that were mostly caches, and the coordinator had to bring it in. The findings themselves were good: C4's `MAX` is an illegal overloading, and the cache hid that. They became rows 341 and 342 of the gap ledger.

**What went wrong.** At 16:45 the curator asked "Compact now?" (2798a895-d1f3), and the coordinator wanted the rows committed first. It copied the whole scratch folder with `rsync`, excluding `caches*`. `rsync` was not installed, so it did the same with `tar` (0c9dda4f-e353). The worker had named four more caches `p4/cA` to `p4/cD`, and the exclusion did not match them. One single command copied, staged, printed the size, committed and pushed. Its output said 85 MB, 127 files and 206,239 lines, but by then `85bf27ca7` was already on the public `main` and on the container branch (3ca1dd1b-cb0e). The figures that should have stopped it could stop nobody.

**How it was found and repaired.** The coordinator saw the figure at once and looked for the cause. It tried to amend the commit and to force-push (ab10d11d-cd88). The permission check of Claude Code refused that as destructive. So it removed the caches in a second commit, `b012d64c7`, and told the curator that the tree was clean but the blobs, about 22 MB unique, stayed in the history. It gave the choice: leave it, or say "rewrite" (5942b71f-944a).

The curator had meanwhile asked "Rsync and tar? What are you doing?" and "How did that happen? Weren't caches in the .gitignore?" (83aff0f5-401c). The answer (f62a5bb0-2994): `.gitignore` names only the tree's own cache folder, `default_repository/caches/`, so it does not catch a cache anywhere else. The coordinator named two errors of its own: it had copied a folder and not named files, and it had committed against the staging summary. It wrote a rule into the protocol: evidence enters the tree by an explicit list of files, never by the copy of a directory, and a staged change of more than a few hundred lines is looked at before it is committed.

At 16:52 the curator decided: "rewrite the two commits if you can force push it out. I don't want that shit in the repo." (c632aafb-5610). Another worker had uncommitted changes in the same checkout. So the coordinator built the two commits anew with `git commit-tree` from trees that already existed, moved `main` with `git reset --soft`, checked that no large blob could be reached, and pushed both branches with `--force-with-lease` against the known old tip (9a284d84-5aa1). This time the push went through, after the curator's explicit word. `main` ended in `f4dc02009` and `85a1454d2`, and the other worker's changes were untouched (2fce1bf3-f88f). GitHub drops the unreachable blobs at a time of its own.

**What came of it.** The rule was used the same evening for two other workers' evidence (8b04b28c-32cb, 6331f36c-0dc1), and it went into the batch script. Later, outside these days:

- On 20 September the curator wanted another rewrite of `main`, to take out copied transcripts. It was refused, and those blobs stayed.
- On 26 September the coordinator noticed that it had made "workers commit nothing" out of this incident, which the curator had never said (0e2c6f5a-5c82).
- On 27 September an audit found that the check with `--stat` and the note on `.gitignore` had been lost from the protocol in a rewrite, and they were put back (57847b28-ddb9).
- Today `committing.md` of the `fortress-repo` skill tells the incident as that of a worker who copied its own scratch folder. In truth the coordinator copied it.

**What I would tell a colleague.** The exclusion list was a guess at names that somebody else had chosen. A look at the size helps only if it stands in a command before the commit, not in the same one. If it has happened, say so at once, ask before the history is rewritten, and rewrite without touching a checkout in which somebody else works.

## The account held against the days

I checked its figures and its sequence of events against the raw transcript and the commits. The figures I checked are right: 85 MB, 127 files with 206,239 lines, 59 files with 679 lines, seven files by name, 95 files with 57 KB out of a folder of 540 MB. Four points follow, the weightiest first.

1. **"The coordinator followed it twice within the hour" is only half true of the second time.** The first commit (`3cda0c60f`, call 42452398-678a) was indeed made so: seven files by name, the summary read, and the commit in a later call. For the second (`88cf9833a`) the copy did go by a written list, with its number, size and a search for caches printed first. But the command that committed then staged the new folder `max-shapes` as a whole. It joined `git diff --cached --stat | tail -8`, the commit and both pushes in one chain, which is the form that had failed 48 minutes before. This time the folder was clean because the copy had been checked in an earlier call. The account has the material for its best lesson here and does not draw it: the habit came back within the hour, and the check before the copy was what protected. A reader who was not there takes the second commit as a model of the rule. The section "open" does say that the rule does not demand two commands, but it does not say that the coordinator chained them again. This shows only in the raw call f0ff2fdb-c0f6, three calls after the one that the account cites (801c732c-40af).

2. **What became of the rule is missing, and the account sounds as if it still stood as written.** The account keeps to its one day, so this is a lack only for the reader of months later. On 26 September the coordinator found that it had grown "workers commit nothing" out of this incident, though the curator had never said that (0e2c6f5a-5c82). On 27 September an audit found the look at a large staged change and the note on `.gitignore` lost from the protocol, and restored them (57847b28-ddb9). Today `committing.md` of the `fortress-repo` skill holds the matter under "Look at what you name", and gives a command that stages and shows the summary without committing. So the first point under "open" has in part been answered. One sentence with the place where the rule lives now would do.

3. **The findings of the investigation are not named.** The account says that C4 ran only with filled caches and that two rows were written, but not what they say: C4's `MAX` is an illegal overloading, and the cache hid the check. That is another episode's matter, and it should not be told here. But somebody who was there remembers this hour by `MAX`, and half a sentence would let them find it.

4. **The curator's words are all paraphrased.** "Rsync and tar? What are you doing?" is left out, and "I don't want that shit in the repo" became "the caches were not to stay in the repository". The sense is right. The one who was there would know the hour faster by a few of the words themselves. This is small.

**What it has better than my page.**

- It shows how the caches came among the evidence: the brief itself placed them in the output folder. My page has the scratch folder, but not this cause. The account rightly adds that nobody spoke of it.
- It shows why the exclusion missed `cA` to `cD`: the listing had been cut after 30 lines, before `p4`.
- It has the two tries right. The first left out only what was named exactly `caches`; the pattern `caches*` came with the second. My page says that the first try already used `caches*`, and that is wrong.
- It corrects the coordinator's own explanation. The coordinator said that it had committed although the summary said 127 files; the account says that this summary could first be read after the push. I found the same in the transcript.
- Its method for the rewriting is complete and can be followed. All five steps agree with the commands that were run (9a284d84-5aa1 and the call after it). It would gain from a line that the curator's word comes first, since the push was refused without it. As it is, this stands only in the course.

**Nothing in it is foreign to the matter**, and I found no wrong figure.

One thing for whoever decides, though it is no fault of the account: `committing.md` says that "a worker once copied its scratch folder into the tree". The account is right that the coordinator copied it, and the skill is wrong.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The order, the two tries, the refusal, the question about `.gitignore` and the rewriting are all there and correct. They would miss `MAX` and the curator's own words.

**What would somebody with the like work do differently because of it?** They would copy evidence from a written list and not by exclusion, and look for caches and the size before they stage anything. They would put the commit in a command of its own, after they have read the summary. If it has gone wrong, they could take the files out of a pushed history with the five steps, without harm to another worker's unfinished edits. They would not learn that the chained command came back the same evening, nor where the rule stands today.

**Grade: 4.** It needs one correction, the sentence on the second use of the rule, and would gain from one sentence on what became of the rule.

**What in the way it is built brought this about.** The second use of the rule is told from the call that copied, and the source list ends there or at the coordinator's message. The call that committed was not cited, so the good copy stood for the whole. The later fate of the rule is missing because the account is bound to its one day, and its form has no place for what a later day changed.
