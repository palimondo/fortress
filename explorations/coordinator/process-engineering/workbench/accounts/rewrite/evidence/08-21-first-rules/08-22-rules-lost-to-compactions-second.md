# Rules lost to compactions, 2026-08-22 to 2026-08-24

## The days, told before the account was opened

**What brought it up.** The context was compacted automatically whenever it reached about 145,000 tokens: 14 times on 21 August, 14 on 22 August, 12 on 23 August, sometimes after six or ten minutes. The collaboration's rules stood only in the talk, so each compaction could drop some. On 22 August at 00:17 the curator, annoyed by a wrong claim about `git log`, added that the coordinator was compacting often, "which seems like a failure to use delegation to workers", and that it should send a scout to recover the protocol from the transcripts if it did not know what was meant (78a34778-6120). The coordinator answered that it knew exactly, "no transcript recovery needed: the collaboration protocol survived compaction" (ed0ffa89-bb6d). It had nothing by which it could have noticed a gap. At 00:42 the curator ordered the scout: "please obey … You have forgot our operating procedures" (79c0ba90-9a08).

**What the scout found.** Four rules were really gone: no question dialog, options go into the chat; teach, don't gloss; no invented standing orders, each cited rule goes back to the curator's words; how a scout is briefed (c5213672-17a7). The coordinator proposed a file that compaction cannot reach. The curator ordered `explorations/protocol.md`, pointed to from `CLAUDE.md` (2df9b708-e5ef). It was written at 01:21 in seven sections, each rule marked (P) for the curator's words or (i) for inferred (7a5cb976-7928, commit 505d3ba480). `CLAUDE.md` said: read it at session start.

**The file did not end the losses.**
- A compaction is not a session start, and the coordinator did not read the file again after one. Over the next 23 compactions it opened the whole file twice: to edit it, and when told to (calls 3880629c, 60b0a0e1).
- 22 August, 07:21: "You are drowning me in wall of text! Recall the protocol!!!!" (566e653f-d217).
- 23 August, 05:00: it had asked twice whether to fast-forward `main`, a settled practice (baabb874-2719, 85e4df58-4218, dad2693a-c428). The rule was in the file, but without a (P) and too narrow. Beside the rule against invented orders, that made it look like something to ask about. It was marked, widened, given its quotation and "do not re-ask" (9e777ac0-27f6, commit 9eafef956b).
- 23 August, 12:04: a proposal was announced as a file path, though the curator reviews on a phone from a rendered page: "compaction wiped this context? You not read the protocol?" (09df7b68-b68c). One `grep` in the file found the rule.
- 23 August, 22:24: the reverse. A page was built in HTML where the Markdown, published as it is, was wanted (ec3174a0-7264).

**State in a file worked better.** On 22 August the curator asked for a rebuild plan that survives compactions (dc616143-075e). It became `explorations/rebuild-plan.md`, with a checklist. On 23 August they agreed how to run it: one worker for each gated commit, serially, and the coordinator only checks, so that its context lasts (77cec7f0-5fc4, 59eae64a-3f27). The curator improved this twice: workers read their section of the plan instead of a copy in the brief, and they commit and tick it themselves (76ddff2e-d9ac). It was written into the plan (commit d9ee1a3ddb), and the curator compacted on purpose before the start (4ca27b95-d8f1). An hour later came another automatic compaction: "Why are you doing so much work yourself" (246daf09-9d3e). The coordinator named the six first commits, which it had done itself with their LaTeX logs, the planning before, and a worker's transcript that it had to read (c8ffc340-64df). It expected no second compaction; eight more came by 14:28. But nothing of the rebuild was lost, since the checklist and the repository gave the state back each time.

**Decisions of a review were the gap.** What was agreed in chat about the commit messages stood in no file yet. On 23 August at 14:29: "I hate you losing half of our agree done", and the curator raised the limit to a million tokens, having kept it at 200,000 to avoid the "dumb zone": "I don't know what's worse. It is your dumb or you are amnesiac" (15184110-dba4). The coordinator read the protocol and wrote the settled points and the two open ones into the proposal (0400fcb7-ac1b, commit 29c8a4d25f).

**The other end.** No automatic compaction followed for 28 hours, and the context grew to 738,000 tokens. On 24 August at 18:22 the curator worried about that in turn: too large, "not at your optimal performance" (54395b4a-1c08). The coordinator distilled a brief, `explorations/microgpt-native-brief.md` (16cf1d54-e1e2, commit 5f1f92ca58). The curator compacted the same session and said: read the brief, execute it (1132651f-7240). It read the brief and the protocol first, and started at once. That evening the curator set the division of work for good: experiments to Opus workers, the coordinator's tokens for judgement and taste (b0e2a239-a6f7.1), and briefs that point to documents instead of restating them (340212ad-6573).

**What came of it.** `protocol.md`, which lived until October; plans with a checklist as the place of state; briefs by reference; a handover written before a chosen compaction. What to take over: a summary does not show what it dropped, so "I still know it" is no evidence. A rules file helps only if something makes you open it after each compaction. A decision goes into its file when it is made. And neither a small nor a huge context was good: the best start was a distilled file and a compaction at a moment that was chosen.

## The account held against the days

I checked most of its facts in the talk, the calls and the commits. Three I did not: what the single summaries contained or lacked, the token sums under `cause`, and the details of the scout's brief under `method` (the query tool found no transcript under the ID given).

**What it has wrong, the weightiest first**

1. "In the file most rules are marked as the curator's word or as inferred." In the first version (505d3ba480) 19 of 37 rules were marked, without the watch-list. All 16 under roles, tone and presentation were, but only 3 of 12 on commits and pushes, and none on delegation or method. The coordinator had told the curator that every rule was marked (7a5cb976-7928), and that was not so. This matters, because the order on `main` was one of the unmarked, and the coordinator later gave that as its reason for asking. The account tells of the one unmarked rule and, further down, of a file that is mostly marked, so its reader misses the lesson: mark every rule when you write it down, or the unmarked ones are read as doubtful.
2. "Both worked on the same step to its end." The second worker on step B4 was only waiting and checking, and the coordinator stopped it when the first one reported (80d2e5cb-cdac.5). The misjudgement is real, the double work is overstated. This is small.

**What it lacks**

1. Two complaints that name the protocol. On 22 August at 07:21, six hours after the file was made: "You are drowning me in wall of text! Recall the protocol!!!!" (566e653f-d217). On 23 August at 22:24: "Re-read protocol!", because a page was built in HTML where the plain Markdown was wanted (ec3174a0-7264). The second came eight hours after the coordinator had read the whole file, in the same context. It is the best support for the account's own conclusion that a rule is not followed merely because it was read, and it shows that the higher limit did not cure this. Without it, that conclusion rests on the one case of 24 August.
2. The curator's voice. "I don't know what's worse. It is your dumb or you are amnesiac" has become "not knowing which was worse, a dull coordinator or one that forgets". "Why are you doing so much work yourself", "compaction wiped this context?" and "You have forgot our operating procedures" are paraphrased too. Somebody who was there knows these days by such sentences, and a search for them finds nothing here. How angry the curator was is lost as well, and so is part of the reason for raising the limit.
3. What became of `protocol.md`. It is listed under `docs` as if it could be read for these rules, but since 13 October (fe4dcc1e4e) it is only a pointer. One half-sentence would save the later reader a wrong turn.
4. The good example is told too briefly. The curator had asked for a plan that survives compactions, and it held through more than ten of them because each step ended with a tick, a commit and a push. The course never describes the checklist or the ticks as the means. It appears only in `outcome`.

**What is not of these days' matter.** Nothing that has to go. The sentence about the generated files at 14:11 is at the edge: the coordinator had looked into the wrong checkout, which is a different fault from a lost decision. The account says so itself.

**What it has better than my page**

- The reason why delegation did not stop the compactions: a new context opened at about 75K tokens of some 145K, and the coordinator's own writing filled more of the rest than the results of its tools. I had nothing of this, and it is the most useful finding for anybody who plans such work.
- It checks the coordinator's explanation of 07:13 against its calls. The LaTeX builds came before the curator's compaction, and the transcript was read after the new one. I had repeated the explanation as it was given. The six commits did cost about 16K (91K to 107K, measured).
- The two workers taken for dead just after a compaction, and the forgotten tags. I missed both.
- The fresh context of 24 August that read the protocol with its "Delegate by default" and then did 39 minutes of trials itself. I wrote only that it started at once.
- How the scout was told to search a transcript, and what a handover brief contains. Both can be reused as they stand.
- Two numbers of mine are wrong and the account's are right: the coordinator asked three times about `main`, not twice (also db323bc8-df86, 04:46), and nine compactions followed the one of 07:06, not eight.

**The three things**

*Would somebody who was there find the days again?* Yes. The order of events, the turns and the causes are right. They would miss their own sentences and the two outbursts about the protocol.

*What would somebody with the like work do differently?* They would put a decision into the document that the next step has to open, and not trust a file that is "read at session start". They would name delegation in a handover brief. They would check after a compaction whether a silent worker is really dead. They would not expect delegation alone to keep a context small. They would know how to recover lost rules from a transcript. They would not learn that each rule needs its mark.

*Grade: 4.* It needs the correction about the marks, the two missing complaints, two or three quotations and the half-sentence on `protocol.md`.

*What in its build brought the faults about.* The facts about the protocol are divided between `course` and `method`, so the unmarked rule and the "mostly marked" file never met in one place. The even, reporting tone turns every quotation into a paraphrase. And the course follows the compactions, so the two breaches that did not come right after a compaction fell out, though they belong to the topic.
