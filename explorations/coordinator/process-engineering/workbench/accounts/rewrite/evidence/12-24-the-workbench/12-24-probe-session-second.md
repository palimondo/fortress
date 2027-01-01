# The probe session, 24 to 26 December 2026: my own page, written before I opened the account

IDs are of the coordinator's talk. Those marked (p) are of the probe session's own transcript, on the branch `transcripts-probes`. Times are UTC.

**What brought it up.** On the morning of 24 December some 350M tokens of the week were unspent, and the container's four processors, not the tokens, were the limit. The coordinator proposed a second cloud session with processors of its own, which turns the preparation trials of the clean-up into tested patches (9cc2bc03). The curator wanted the transcripts safe first. The answer was one backup branch for each container: only the branch can collide, since the file names hold the session's ID (c8e2e7ec, 8b229302). At 13:33, with half the week used and about 20 hours to the reset, he ordered it: "build those while we run the normal batches here, and then we will be merging the prepared probes from branches" (8881daa4).

**How it was set up.** A clone wrote a brief, `PROBE-SESSION.md`, on the branch `probe/session`. In six minutes the curator had a text to paste after `/clear` into an old session of October (a1c8b205). The brief said: you build probes and do not coordinate; never push `main`; transcripts go to `transcripts-probes`, and no work starts before a test backup has reached GitHub; at most four building workers; each branch brings a whole patch or a design with every decision taken; no whole suite; nothing written into the record, only drafts without numbers in the report; state in `PROBE-STATUS.md`. At 13:50 the transcripts arrived and four probes ran (46c3e9e8). The clone had added six pieces to the probes that the curator meant, and the coordinator told him "six pieces" without naming them (found on the 25th, 29a95479). That same day he had to ask the probe session what it was building (1ba9c9fe (p)).

**How the two spoke.** The brief knew one way, the status file, which wakes nobody. At 23:29 the curator asked the probe session whether he had to carry messages (f90c1e25 (p)). It found the platform's `send_message` by itself and wrote straight into the coordinator's chat (efa23a7e (p)). The coordinator lacked that tool, perhaps because its Claude Code was older, and woke the other by a one-time scheduled task (23f27930, 41d37d55). Both ways stayed: the file for the state, messages for what cannot wait. A message from the other session is no yes of the curator's. At his question the coordinator looked his words up in the other transcript, which it had not done before.

**What the contact gave.** The coordinator asked whether run 2 of batch 45 may take five pieces instead of three; the curator took "five if the trial merge holds, otherwise three" (52076dc4, 7830be44). Reading its merge against run 1, the probe session found two conflicts that git does not show (cbf022ab). Building it showed two faults in pieces already called ready (bb8155ee (p)), and then a check that refused valid programs (bdf70392 (p)).

**Where it went wrong, and was turned.**
- The curator asked about the dead-code task: "Isn't it against my positions on vandalism?" (716bb096). The order had asked for a patch and was older than his museum ruling. It became a report, nothing deleted (8836ad8d). He let eight pieces go after reading it (f093b1e4).
- At 01:12 the coordinator paused the session to save the week, as its own reading of his order, and said so (fc0c1916). At 01:30 he corrected it: finish what is in flight and the trial merges, "so that its work is ready to join next batch with cheap to apply patches. Good investment." (4c0282d9).
- The coordinator put five places to him where "our design replaces the team's". He answered "Page is a wasted effort", and the rule P-210 was narrowed: gathering scattered code is ordinary work (da4fac66, f0ca94c5, 9158392a).

**What became of the pieces.** Run 1 landed at 05:05 on the 25th. The probe session then set all ten pieces on that `main`, one plain commit each with its repairs inside, on `probe/together-45b`, done at 09:28 (edf7de36). It had also found two faults on `main`, both repaired in its last two pieces (c434fd61). The curator: the ten should be "the very next run", the rest behind (fc962b65). So run 2 of batch 45 never ran, and batch 46 took the ten: the class check in the gate went to `main` before the launch (`3dfcc10e3e`), the other nine were rungs on one another.

He asked why tests ran again after the trial merge (2dd11b54). That merge had run about 1,700 near tests and no whole suite. The full test before the launch was red for three causes, and two readers found silent wrong answers, all mended before the go (57a874b8, af56e83f, 09e56eb9). Launched 15:43 on his yes (53343182), landed 00:19 on the 26th, 8½ hours, nine of nine, 60 gaps closed and 49 opened (94781862). The review found no new fault that the batch had not written down, and microGPT's step 8 to 9 % faster (`reviews/batch-46-review.md`).

Two lessons came out of the batch. Ready patches still took 54 minutes a worker, since putting the patch on took 11 to 19 and the rest went into the skeptic's search: the plan gave workers a "Where to look" (4e2a4a5d, 0fc9149c). And the skeptics still found 29 faults in the nine pieces, 21 of them brought by the pieces (d8316158).

**The end.** The curator thought it better to let the session lie dormant, since its purpose was the deadline and the burn rate (bbbc61cc). The coordinator agreed: on call until the pieces have landed, then asleep; if woken, it first takes in `main` and loads the skills anew (ac596712, repeated 492872ff). On 31 December he woke it for four new probes (5f76d89a). Its cost during run 1: 7.7 % of the week, against 5.9 % for the run itself (`reviews/batch-45-review.md`, section 7).

---

# The account held against the days

I read `12-24-probe-session.yaml` after the page above was saved. Most of what I checked in it holds: the times, the order of events, the 11 faults before the launch, and the 54 later ones of which 36 came with the pieces. The points below go from the weightiest down.

## What it has wrong

1. **The curator had been told what was on the list.** Step 3 says that two pieces "came back as surprises" and that the curator "had never been told" that one of them was on the list. At 14:53 on 24 December, an hour after the start, they asked the probe session what it was working on and what was in its backlog (1ba9c9fe (p)). The answer named all eleven branches in order, with "10. What a component publishes" and "11. Dead code. What goes and what stays, by your rule that the idea must live on" (b276da61 (p)). The coordinator never named the six pieces, and that part is right. The false half comes from the coordinator's own message of the next day ("Nobody told you it was on the probe session's list", 29a95479). The worker behind that message had been set on the coordinator's transcript alone. Somebody who was there would stumble here. Somebody who was not there learns that the curator was left in the dark, where in truth they had to ask the other session, and got a full answer.

## What it lacks

2. **That the second session's talk is not in the workbench.** The account says what the coordinator proposed: the transcripts "are fetched beside the first session's". The workbench still does not find that talk: a search for a sentence of it gives nothing. It lies only on the branch `transcripts-probes`. The account's source list holds no ID from there, although steps 4 and 5 tell things that stand only there: the yes to the trial merge (f90c1e25 (p)), the two faults in pieces called ready (bb8155ee (p)), and the worker who was told at once. I checked these three and they are right, but a reader cannot get from the account to their source. It should name the branch and these IDs. This gap also brought about the error in point 1.

3. **What a batch's worker does with a ready patch.** The curator asked in the evening why pieces with ready patches took almost an hour each (4e2a4a5d). Putting a patch on and getting its tests green took 11 to 19 of 54 minutes. The rest was a search for faults, which the plan had invited with a paragraph "Where to look" (0fc9149c). The coordinator took that search away from the workers, and two hours later doubted it, because the workers had found 14 faults that the probe session had missed (d8316158). The account gives the count of the faults and is silent on this question. It is the first one that somebody meets who plans the next batch of ready patches. It may stand in another account, which I was not to open. Then one sentence and a pointer would do.

4. **What came of the report on unused code.** The account ends with "became a report that deletes nothing". The curator read it on the 25th, agreed that eight pieces can go, and called this "the right process for dead code elimination" (f093b1e4). Without that, the reader takes the report for a dead end, where it is the pattern to repeat.

5. **Why the batch could start that day.** Step 8 says that the curator ordered the ten as the very next run. The coordinator still took it that the batch comes after the process work (25b0a42b). Only the curator's next message on it settled that nothing in the process work holds the batch back (11376f5b, 5286ff73). This is small, but as told, the order of the night seems to have lapsed by itself.

6. **What the session cost.** It was opened to spend tokens that would lapse, and the account never says what it spent. The review of batch 45 has the number: 7.7 % of the week in the thirteen hours of run 1, against 5.9 % for the run itself. The coordinator's count of the budget had left the second session out until the curator asked about it (f873506d, 247ea914). Both matter to whoever opens such a session again.

7. **That it was woken again.** The outcome leaves the session dormant. On 31 December the curator had it woken for four new probes (5f76d89a). That lies after these days, but half a sentence would keep a later reader from taking "dormant" for the present state.

## What is not of these days' matter

Nothing. The step on the full test before the launch is at the edge, and it belongs, since it shows what "ready" was worth.

## What it has better than my page

- **The real worry of the morning.** My page says that one backup branch for each container was the answer. The curator said that this was the wrong problem, and that two coordinators at once was the right one (b8d85af2, 91714d1e). The rule that only one session coordinates comes from there, and my page missed it.
- **What "ready" meant.** The faults are counted round by round, with the reason: nobody but its maker had read a piece. This is the most useful passage for the next time, and my page has only a part of it.
- **The fault that stood in a report as a limit,** "No program of the tree has the shape", and then ran the wrong method. It is a concrete warning to anybody who reads such a report.
- **The method.** The brief is reduced to five points that can be used again, and each has its reason where one is needed.
- **The open question** is taken from the talk as it was left there.

My page has the narrowing of P-210 (9158392a), which the account leaves out. I would not add it: it is a story of its own.

## The three answers

**Would somebody who was there find the days again?** Yes. The order, the turns and the curator's corrections are theirs. They would object at step 3, since they had asked for the list and got it.

**What would somebody with the like work do differently because of it?** They would write the brief of a second session by the five points, and keep one coordinator. They would set up messages between the sessions at the start and not wait for the curator to ask. They would name the pieces when they ask for a go. They would put finished patches together early and again on each new `main`, and have somebody other than the maker read a piece before it counts as ready. They would not know from the account whether the batch's workers should search for faults, nor where to read the second session's own talk.

**Grade: 4.** One statement is wrong and has to be changed, and points 2 to 4 each need a sentence or two. The rest can stay as it is.

**What in the way it is built brought this about.** The account was made from the coordinator's talk, as its source list shows. An episode about two sessions has half of its talk in the other transcript, and the workbench does not show that half or say that it is missing. So a false sentence of the coordinator's about the other session went into the account unchecked. The list of phases is a second cause to look at: it names 103, 104, 106 and 107. Phase 105, 25 December from about 11 to 15:46, is left out, although the go for batch 46 and its launch lie in it, and so does the curator's word on the unused code (point 4).
