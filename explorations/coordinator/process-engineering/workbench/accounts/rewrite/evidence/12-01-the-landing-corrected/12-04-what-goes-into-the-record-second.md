# What may go into the record: 4 and 5 December 2026

## The days, before the account was opened

**What brought it up.** In the night to 4 December, FACTS was sorted anew in 18 chunks. The writers had removed F-112 (the tests cite the specification by file and section, never by line) and F-162 (the generated library listings are no standard to cite). A Fable judge held both removals back, because of the curator's word of 24 November: that the skill holds a point is no ground to cut it from a fact. So the night's report left it as a question, and on the evening of 4 December the coordinator went through the open questions with the curator one by one.

**Rules of work leave FACTS.** The coordinator asked "do F-112 and F-162 stay in FACTS?" and recommended that they stay, since text flows from the record into the skill (0b662de9-f501). The curator doubted the kind of the two entries: "are these really facts about a Fortress repo (language spec and implementation), or more like encoding of our way of work? … how did these end up in FACTS? Were they missed during initial skill creation?" (0466d550-9bcc). The coordinator turned round at once (2cd9b7df-480c). Both were mainly rules of work, older than the numbering of 13 October, copied into the skill when it was written and never taken out. The word of 24 November protects facts of the tree only; that is the coordinator's reading, marked so in the held list. The curator said "Yes, go" and asked whether the landing workflow or the skill should hold the decision too (5f804d7d-e039). The coordinator named three places: the skills, the re-sort tool, and the briefs of the landing workflow, whose words change only at the curator's yes (1d399106-b751; "OK, go ahead", f8966276-6d53).

A worker removed the two (4d09ee58b) and cut a rule of work from eight more entries that kept their facts (5c2a79bbc). It kept F-234, since no skill stated its rule (559b0977-e33d). The curator asked for examples and got three (2cb50185-8e49, cf39315a-aa79).

**A row needs a run.** Next question: what status has a new ledger row that is known only from reading the code (63022caa-eeec)? About six rows of the night stood as `NEGATIVE-VERIFIED`, a status that claims a run. The curator took option 2: run a reproducer for each now, and from now on before a row is filed (f2eb1485-bce2). A worker found nine more such rows and ran 15. 12 were confirmed; R-1244 and R-1246 could not be reached by any program and stay contested; R-1237 was partly wrong. Three new defects came out (R-1254 to R-1256), and four sentences of FACTS had to be mended (3b4d8cfef, cc6425f4c; 72615e89-036e).

**Three rows stay whole.** Should a row whose parts all close at the switch-over be split (016f2b7f-c78c)? The coordinator recommended splitting. The curator did not care, and asked what was less work and what the risk was; autocorrect made it unreadable (2cb50185-8e49). The coordinator left R-908, R-442 and R-463 whole, and read the garbled words as "rush". The curator corrected this to "Risk" (4575b42c-7682). Only then did the coordinator look for the risk and find one: about four of R-442's gaps have no test, so they could close unseen (aed04ca5-18f3). R-442 got a note that it closes part by part, each by a passing test (dde6ea931). The curator, falling asleep, had not answered that.

**The words.** The two skills and the re-sort tool took both rules after cold reads (f69dbb49e, a7476a4f9; ae14f8c2-732c). For the landing briefs the coordinator had a draft of 106 lines (31855eb7-8a03). The curator: "verbose as hell. Is that really necessary?" (9b06491f-9859). It was not: the workers there already read the skill part that defines the terms. Three edits of about 70 words were left (88fca0dc-0fa1). One sentence had to change in any case, since "No claim is cut because the skill holds it" would have stopped the cutting of rules of work.

Next morning the curator objected to the short line "a defect known only by reading the code gets no row": "My point is not to prevent a defect detected by reading only from landing in FACTS but to encourage writing a reproducer test case" (a640137c-43c5). The line was reworded: the defect stays in its entry, marked as read in the code, and also goes to the coordinator; a worker writes the test, and the row is filed with it (013412cb-371f). "I guess so. Nothing irks me about them anymore" (8a5a4053-03da). Landed as f178729d7.

**What holds today.** Both rules stand in `coordinator` `references/record.md` and `fortress-repo` `references/records.md`, and the reworded line stands in the landing's `sort.md`. The rest of 5 December (the boot by openings, the changes page, batch 38, the owed skill updates) is other matter.

## The account held against the days

The account is right in every figure, order of events and commit that I checked against the talk, the workers' reports and the commits. What follows is about weight and about whose word a thing is.

**What it lacks, weightiest first.**

1. **What else FACTS may not hold.** The account gives the line between a fact and a rule of work. The skill text of that evening drew a second one: FACTS is about the language and the original tree with its build and test harness, so a *fact* about the cloud platform, or about the revival's own tools, hooks and workflows, belongs in a skill too (a7476a4f9, `coordinator` `references/record.md`). This was the coordinator's ruling on a cold read, not a word of the curator's, which stood in the long draft for the landing and fell out of the three short edits. The topic is what may stand in FACTS, so a reader with a finding about a hook or a workflow gets no answer from the account. It would also explain why F-234 is a doubtful case.
2. **Whose reading limits the rule of 24 November.** The account says in its own voice that this rule "protects a fact, and says nothing for a rule of work". That is the coordinator's reading. The held list marked it as "the coordinator's reading, not his words" (342a9a7e8). The curator said "Yes, go" to a message that contained it, but never said it. Somebody who later meets the two rules in conflict should know which one is the curator's word.
3. **Who decided the note on R-442.** The account says that the row "got a note". The coordinator announced it "unless you say no" (aed04ca5-18f3), the curator fell asleep without a word on it (0f4c0177-d326), and it was added (777b9bdd-7fa6). A reader takes it for agreed.
4. **What the coordinator had recommended for the three rows.** It was to split them, by the rule of one defect to a row (016f2b7f-c78c). The curator's lack of interest turned that round. The account goes straight to the least work, so the reader does not see that the rule was set aside here for rows that one coming step removes, and that no exception was written into the skill (c4f4f397-169d).
5. **The curator's own words.** None is quoted. "How did these end up in FACTS?" and "My point is not to prevent a defect detected by reading only from landing in FACTS but to encourage writing a reproducer test case" are short, and somebody who was there would know the days by them. The second is also the exact statement of what the rule is for.

**What could mislead.** Under "open" it says that the brief of the stage of a climb batch that files most new rows was not changed. That is true, but it sounds like a hole. The workers whose rows that stage files read the worker skill, and since that evening it forbids them to write a row into a report without a run. One clause would say so.

**What is not of these days' matter.** Nothing of weight. It rightly leaves out the boot by openings, the changes page and batch 38, which fill most of 5 December.

**What it has better than my page.**

- The cause of the unrun rows. The brief of the re-sort told its writers to file a row for each defect without one and to "run nothing" (588160287c, `resort.md`). I had only that rows were filed from reading. This is the most useful finding for somebody who writes such a brief.
- The one fact in F-162 went out of FACTS with the rule and now stands only in the worker skill, against the method used for the other eight entries. I checked: FACTS did not hold it elsewhere that evening. I had missed it.
- The three kinds of sentence that look like a rule and are facts, and why R-1247's program is kept outside the suites. Somebody who sorts entries or writes reproducers can use both at once.
- What the two workers cost, against the estimate, and the two rows that were listed and not run.

## The three answers

**Would somebody who was there find the days again?** Yes. The three questions, the turn on F-112 and F-162, the misread "risk", the draft that was far too long and the morning's correction all stand there in their order and with their reasons. The curator's voice is missing.

**What would somebody with the like work do differently?** They would ask first what kind of thing an entry is, before they apply a rule on whether it may be cut. They would keep the fact when they cut the rule. They would run the smallest program before they file a row, and not write a brief that asks for rows and forbids runs. They would ask what could go wrong with the choice that is the least work. They would put a pointer into a brief where its reader already has the definition. They would not learn from it where a fact about the project's own tools belongs.

**Grade: 4.** It is sound and useful, and points 1 and 2 are worth mending; each takes a sentence or two.

**What in its building brought the shortfalls about.** The account follows the three questions as they were put to the curator, so what was decided beside them, in the cold read of the skill text and by the coordinator's own announcement, falls out or loses its author. And since everything is told in the account's own voice, without quotations, a word of the curator's, a reading of the coordinator's and a worker's choice look alike, except where the text says "by the worker's own reading".
