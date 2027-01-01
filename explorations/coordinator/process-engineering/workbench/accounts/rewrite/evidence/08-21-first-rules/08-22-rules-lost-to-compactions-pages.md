# The compactions of the coordinator's context, 22 to 24 August 2026

## The days, from the sources

**What brought it up.** The coordinator was one long session that compacted itself whenever its context reached about 144K tokens; the curator had set that limit at 200K, to stay out of the range where the model gets worse (15184110-dba4). Each context opened at about 50K, so there was room for some 95K of work. `workbench.py --parts` shows 14 automatic compactions on the 22nd alone. In passing, in a question about the git history, the curator remarked that so many compactions look "like a failure to use delegation to workers", and asked for a scout to recover the collaboration protocol from the transcripts if the coordinator no longer knew it (78a34778-6120, 22 August 00:17).

**The rules are lost, and nobody inside notices.** The coordinator answered that no recovery was needed, "the collaboration protocol survived compaction" (ed0ffa89-bb6d). At 00:42 the curator ordered it again: "please obey and launch scout" (79c0ba90-9a08). The scout found four rules that were gone: options in plain chat and never in the question dialog; teach, do not gloss; do not invent standing orders; how to brief a scout (c5213672-17a7). The coordinator proposed to write the rules down, and on the curator's order (2df9b708-e5ef) `explorations/protocol.md` was committed at 01:21, with a line in CLAUDE.md to read it at session start (505d3ba480). It marks each rule as the curator's words (P) or inferred (i).

**The file alone did not hold.** A compaction is not a session start. The calls show that the file was not opened again until 05:07 on the 23rd, some eleven compactions later. By then the coordinator had asked anew whether to fast-forward `main`, a settled practice (85e4df58-4218, dad2693a-c428). The rule stood in the file, but without the mark (P) and worded narrowly, so it was taken for something to confirm. It was rewritten as a standing order with the curator's words and "do not re-ask" (5e6d9498-1f6f, 9eafef956b). At 12:04 a proposal was announced as a file path instead of a page for the phone, which the protocol's § 3 forbids: "compaction wiped this context? You not read the protocol?" (09df7b68-b68c).

**Workers do the steps.** Before the rebuild of the history (`clean-ladder`) the curator proposed that workers execute, verify and commit each step, so that the coordinator's context needs no compaction (77cec7f0-5fc4, 23 August 05:57). They added that workers should read their section of the plan themselves and do the commits too (76ddff2e-d9ac). This went into `rebuild-plan.md` as "Orchestration" (d9ee1a3ddb): the coordinator never runs a build or reads a log; one worker per gated commit, one after the other; E1 to E6 and C1 stay with the coordinator. The curator then compacted by hand (4ca27b95-d8f1).

**Compacted all the same.** The next automatic compaction came at 07:04, and the curator asked why, since "that wasn't the plan" (246daf09-9d3e, 07:12). The coordinator named three causes: LaTeX builds in E3 and E4, a session already deep, and the transcript of the B4 worker that it had to inspect (c8ffc340-64df). The record does not bear out the first and third. In that context E3 and E4 were cherry-picks; the LaTeX builds ran at 04:51 to 04:57, two contexts earlier. The B4 worker's finisher came only after the compaction. Measured with `--at`: 78K before the first call of the execution, 13K for reading the plan, about 16K for E1 to E6, and about 35K for launching and checking B1 to B4, with every brief, notice and check costing about 3K. So a coordinator that only delegates still fills a window with 95K of room in about an hour. It said "I don't expect a second compaction"; nine more followed that day by 14:28.

**What held.** State in committed files did: the plan with its checklist carried the rebuild through all of them, from B4 to C1, with no step lost or repeated that I found. At 14:29 the curator, tired of losing "half of our agreed things", raised the limit to one million: "I don't know what's worse", dumb or amnesiac (15184110-dba4). The coordinator reread the protocol and wrote the settled decisions of the review, and the two open ones, into `c2-proposal.md` (0400fcb7-ac1b).

**The other end.** The next context ran 28 hours without a compaction, to 738K. On the 24th at 18:22 the curator feared that it was now too large for good work and asked for a summary with references, to start fresh (54395b4a-1c08). The coordinator wrote `explorations/microgpt-native-brief.md` (5f1f92ca58): the assignment, the critique, what was settled and what open, traps, references. The curator compacted and said only "Read … then execute it" (1132651f-7240). The new context read brief and protocol and worked at once. But the brief said nothing of workers, and the coordinator did probes and programs itself for half an hour, although the protocol says "delegate by default", until the curator ordered the experiments to workers on Opus 5 (b0e2a239-a6f7, 20:44) and briefs by pointer, not restatement (340212ad-6573).

**What came of it.** The protocol file, kept until October; the division of work in the plan; the limit of a million; the brief for a fresh context. Open at the end: where between 144K and 740K a context should end, and what makes the coordinator reread its rules after a compaction.

---

# The accounts held against these days

Two accounts tell these days: `08-21-rules-lost-to-compactions.yaml` (here "Protocol") and the part on compactions of `08-22-builds-to-workers.yaml` (here "Delegation"). I took them together. I checked their counts of compactions, the fill of the contexts, the calls and, by a search for words, what the 41 summaries carried. What I checked held, but for the one point under "What is wrong". I did not check the 750K tokens that the workers are said to have saved, the 20 workers, or the review of the plan.

## What they lack, the weightiest first

1. **How the fresh context of the 24th went.** Delegation ends with the brief being written, as an open question. But the sequel is in the record, on the same evening. The curator compacted and sent one line, "Read … then execute it" (1132651f-7240). The coordinator read the brief and the whole protocol in its first call (e73f2ac0-5f33), and then wrote and ran probes and programs itself for over half an hour. The protocol says "Delegate by default". The brief, 216 lines, does not mention workers, and neither did the summary. At 20:44 the curator had to order it: experiments to workers on Opus 5, the tokens of Fable for decisions and taste (b0e2a239-a6f7); and at 20:54: brief by pointers to documents, do not restate (340212ad-6573). Neither account has any of this. It matters to both readers, because it limits what Protocol teaches. Protocol says that the rules dropped out since nothing made the coordinator open the file. Here it had just read the file, and the rule still did not act. What acts is what stands in the document of the work at hand, and this brief had left it out.

2. **What made the brief usable.** Delegation calls it "a brief with references" and no more. Somebody who has to end a full context needs its parts: the assignment with the curator's critique, what exists with its numbers, what is decided and what is open, the questions to probe first, the traps already paid for, and an index of references. It is the one worked example in these days of leaving a context on purpose, and the new context started from it without a question.

3. **The curator's own voice at the two turning points.** At 07:12 the curator did not only see a compaction. They asked "Why are you doing so much work yourself", because the plan had been agreed for exactly this an hour before. At 14:29 it was "I hate you losing half of our agreed things", after a day of repeating themselves. The accounts give the facts and leave out that this was a promise broken in the curator's eyes. Somebody who was there would know the days by these two messages first.

4. **The coordinator's assurance after 07:12.** Delegation says that it expected no further compaction, and that nine came. It does not say that the assurance was given without measuring the context, though this is the lesson of the passage.

## What stood between the two and is told in neither as one thing

The talk is one chain: too many compactions, so delegate; the rules are lost, so write them down; delegation is carried out and the compactions go on; so the limit is raised; the context grows to 740K and is feared too large; so a brief for a fresh one. Protocol holds the second link and the raised limit, Delegation the others. Each points to the limit at 14:29, neither names the other account. Who reads only Protocol learns that the limit was raised, and not that this ended the compactions, nor that the fear of a full context came back a day later. Who reads only Delegation does not learn that each compaction also cost rules and decisions, which is why the curator minded them.

## What is not of these days' matter

Protocol opens with the invented standing order of 21 August. It belongs to that account, whose days begin on the 21st, but not to this topic's days. In Delegation, the review of the plan, the library BCEL, the trial of the newer Scala, the two refused launches and the page on GitHub are about running a long plan. They are useful there, but they stand between the reader and the finding on the context, which comes only after some two thirds of the text.

## What is wrong

Only one thing that matters, and it is small. Delegation says that the record bears out none of the coordinator's three reasons. For the first (builds) and the third (the worker's transcript) this is right. The second was that the context had been deep from the start. Its stated ground, that the session had written the plan, is wrong, since the curator had just compacted it. But the next paragraph of the account itself finds that half of the room was gone at the start. So the coordinator was right that it started deep and wrong about why. A reader could take away that the start did not matter, when it was the largest single cause.

Protocol's last remark, that nothing shows that the curator read the file, is fair but idle: on the 23rd the curator held the coordinator to it twice, by name (09df7b68-b68c, 15184110-dba4).

## What they have better than my page

- **The size of a fresh context.** I wrote that a context opened at about 50K and had 95K of room. That is wrong: 50K is only what came from the cache. The first answer stands at 73K to 78K in every context that I then measured, so the account's 75K and 69K are right.
- **The cause of the compactions.** Delegation compares the ten contexts of the day: the coordinator's own writing was the largest part in eight of them. I had measured one hour and named the briefs and notices.
- **How a rule goes.** Protocol laid the summaries side by side and shows that a rule nobody touches gets shorter and then disappears, and gives the hour for three rules. My search for words agrees for the rule on options and the rule to delegate. I had only the coordinator's list.
- **What the plan did not save.** I wrote that no step was lost or repeated. The accounts know better: the tags were forgotten (37219f2b-c3f7), the decision on the generated files was contradicted six compactions later, and twice a worker was taken for dead right after a compaction, once with a second worker sent to do the same step.
- The method of the recovery by a worker, in enough detail to be done again.

## The three answers

**Would somebody who was there find the days again?** Yes for the 22nd and for the 23rd until 14:29, in the order and with the right causes, though calmer than they were. Not for the 24th: of the handing over to a fresh context there are two sentences, and the evening is missing.

**What would somebody with the like work do differently?** They would put rules and decisions into the document that the next step has to open, and not trust a file that is to be read "at session start"; they would mark whose word a rule is, and write "do not re-ask"; after a compaction they would check whether a silent worker is alive before sending another; and they would not expect delegation alone to stop compactions, but look at how full a context is when it opens and how much the coordinator writes. They would not learn to write the sharing of work into a brief for a fresh context, nor what such a brief contains.

**Grade: 4.** The facts are sound and the two findings are worth their place. To reach 5: add the evening of the 24th to Delegation with the parts of the brief, correct the judgement on the second reason, and let each account name the other.

**What in the way they are built brought this about.** The talk was cut by lesson (rules lost; builds to workers) and not by what the curator and the coordinator were after, which was a coordinator that keeps the thread. So the last link, the fresh context, had no home and became an entry under "open", where a thing that is not resolved is named and not followed up, though its sequel lay two hours later. The form with its fixed fields does the rest: "wrong", "why" and "worked" each start the time over, so that the order of 07:12, 14:29 and the next evening has to be put together by the reader from two files.
