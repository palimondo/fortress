# The resident compiler, 16 October 2026

## The days, before the account was opened

All of it happened in under two hours on the morning of 16 October, 07:30 to 09:17 UTC. The week's budget was about 98 % used and reset at 10:00 UTC, and batch 16 was waiting for that reset.

**What brought it up.** The curator had asked for a summary of the work on the speed of the type checker, and which caches were on disk and which in memory (3a3494e4-362c, answer c76a2a72-cd29). Then he checked his picture of the test suites (7c773a1b-6527). He assumed that each test program starts the compiler afresh, in a cold JVM, and throws everything away at the end, "over and over". He remembered that Scala's compiler could stay running in the background, was not sure that he remembered rightly, and asked whether this could speed up the compilation of the test suites.

**The first answer** (1dd549e0-232e) came after 40 seconds of reading the harness and the August note on the suites' speed (`explorations/test-suite-speedup.md`):

- He was partly right. Each suite already runs in one JVM, and the harness calls the Fortress shell inside it for every test (`FileTests.java:762`). The library is not rebuilt for each test.
- One exception: the run step of a compiled test starts a child JVM, 223 times in `testFast`, at about 0.2 s. It cannot move inside, because the class loader refuses a second copy of itself, and about 45 s at most is at stake.
- One JVM for all suites was already a recorded dead end, because flags of the whole process would leak from one suite into the next.
- His memory was right: Scala 2 had `fsc`.
- The long stages (the count of the checker's errors, the distance) are each one long run, so only a faster checker helps there.
- What was left were the commands that workers type one at a time. The coordinator would not plan a server before measuring what share of the time these take, and offered to measure it from the transcripts.

**He said yes, and asked two more things** (5e10a733-6191, 550b1a0c-1839): whether he had understood the suites, and whether the checker's memos should be kept on disk as the syntax trees are, or whether that was incremental compilation. Answers (ce3e3c57-72fb, 197cb5e2-ec31): one JVM per suite or shard, but each test's compile builds its own checker state. Memos on disk would not pay here: the library is already stored as checked, and the slow checks always follow a change that empties the caches. That would be incremental compilation, a later topic; rung H (stable hashes) stores nothing.

**The measurement.** It was set for 10:05, after the reset. At 08:29 the curator pointed out that it runs on Sonnet, which still had budget, so it could run now (39f4f8f1-8679), and it did, 08:29 to 08:55 (worker a5fd3ee07bd3cf0a3). The brief fixed the scope: class (a) is commands that a worker types, and the saving is their number times the cost of a start. The report is `explorations/coordinator/process-engineering/fresh-jvm-commands.md` (d3f1ea5b0a). From 267 transcripts, 123 hours of workers' life, 45 of them in commands:

- 913 calls with one-off Fortress commands: 7 h 51 min, 17.5 % of the command time, 6.4 % of the life.
- A bare JVM starts in 0.04 s, the Fortress shell in 0.29 s, a one-line program under walk takes 3.0 s.
- Removing the starts saves at most 1.8 %, more likely 1 %. If the commands cost nothing at all: 6.4 %.
- Suites, builds and stages: 47.8 % of the command time.

The report ended with two questions left open. One said that what runs inside the suites and stages was not examined, that they start JVMs themselves, and that the bound would change by an unmeasured factor if a resident compiler could serve them; this "needs the curator's word". The other was the start of a compile, which was not measured.

**The conclusion** (ac69e567-3b36): "a resident compiler isn't worth building, and I won't propose it. The lever is the checker's own speed, which is rung S." The message gave the figures, the cap of 6.4 % among them, but neither of the two open questions.

**The record.** At 09:15 he asked whether this was recorded, "so that we do not reattempt it unless something significant changes" (db507a11-0b40). Only the report and its index line were; now F-234 (the fact) and P-150 (the decision) were written (a479a1abec, 85088a07-97b4). The coordinator said that the wording was its own. P-150's condition for weighing it again was its own too: if that share grows much, "for example once programs are compiled often after the switch-over". The session was compacted at 09:19, and the topic did not come back that day.

**What came of it later** (outside the days, but it decides what they are worth):

- 21 October: P-150's "1.8 %" was found misleading, since it is the saving of the start alone, while the cap for a warm process is 6.4 % (2d57393b-eaf6). The numbers left the entry and his own words became its condition (d9817389-b01c, 5010d815-519f).
- 22 October: a sentence that the inside of the suites was never measured was taken out of P-150 again, because he had never been told it and it "could invite the measurement you said not to try again" (1f5a781a-7dc0).
- 24 November: the gate got a last step that compiles about 500 programs, each in a fresh Java. By 23 December its compiles took 39 minutes. The curator recognised the resident compiler in the proposed cure (cd193339-5e07), and the coordinator admitted what he had not been told in October (f5a746f8-a822). One Java for all compiles of that step was accepted (05432759-284c, fbee70bd-2f80), and P-150 got its exception.

**What I would tell a colleague.** The question was about suites, the measurement was about typed commands, and the "no" was then recorded in general words. It was right for the suites of that day, which already shared a JVM. The start of a JVM is not the whole price either: a cold JVM also compiles slowly until HotSpot has done its work. Before a step is added that starts a JVM per program, or before P-150 is quoted against one that shares a JVM, look at what was counted.

## The account against the days

Read: `episodes/10-16-resident-compiler.yaml`. I took no other account into view, so I cannot say whether the return of the topic in December has an account of its own.

### What it has wrong

1. **"Suites, builds and the checker's runs over the library took 47.8 percent of the time in commands, and there only a faster checker helps."** No source says this of all three.
   - The coordinator said it of the two long stages, the count and the distance, because each is one long run in one JVM (1dd549e0-232e). Later it called the checker's speed "the lever" (ac69e567-3b36).
   - The report says of the whole 47.8 % that its inside was not examined, that these things start JVMs themselves, and that the bound would change by an unmeasured factor if a resident compiler could serve them.
   - By the report's table the count and the distance stage hold 9 h 40 min of the 21 h 32 min. Of the rest, at least 2 h 07 min is the build of the compiler itself (`compileAll`, `scalac`), which does not run the Fortress checker.
   - So the account turns the one open question of the study into a closed one. This is the place where the decision later gave way: the gate's last step, added on 24 November, started a fresh Java for each of about 500 programs, and one shared Java was the cure. A reader with such a step before them would be told here that nothing of the kind helps.

2. **"Only the commands that a worker types one by one ... start a fresh JVM each time."** The coordinator named an exception in the same message that the account cites: the run step of a compiled test starts a child JVM, 223 times in `testFast`, and cannot be moved inside, since the class loader refuses a second copy of itself. The sentence is false as it stands, and the reader loses a fact that is useful for any attempt at sharing a JVM.

3. **"which a batch was already working on."** Batch 16 was launched at 10:01, an hour after the conclusion. This is small.

### What it lacks

1. **The limit of the measurement.** The curator asked about the suites. The suites were answered from the harness's code and a note of August, and only the typed commands were measured. The account tells both halves, but never says that the number does not cover suites, builds and stages. It also does not say that the worker's report raised this as a question for the curator, and that the coordinator did not pass it on. That omission is the lesson of the episode: on 23 December the coordinator had to tell him "What you weren't told then" (f5a746f8-a822).

2. **What came of it.** P-150 lost its 1.8 % on 21 October, and since December it has an exception for the gate's last step. The account gives the condition as it stood on 16 October ("the 1.8 percent, grows much"), and a reader would take it for the one in force. The condition of today is his own: "unless something significant changes". One sentence would do, if accounts may look past their days; otherwise a pointer to P-150 as it reads now.

3. **The known obstacles to one shared JVM.** One JVM for all suites was already a recorded dead end, because flags of the whole process leak between suites, and the coordinator said that a server would need care with the same flags. Somebody who builds such a thing needs this more than the percentages.

4. **The second half of his question,** whether the checker's memos should be kept on disk. It was answered with reasons (ce3e3c57-72fb), and somebody who was there would miss it. It may belong to an account of the checker's speed, so it weighs little here.

5. **Whose words the condition was.** He asked only that it be recorded "unless something significant changes". The share that must grow, and the example of the switch-over, were the coordinator's, which said so. The account runs the two together in one paragraph.

### What it has that is not of these days' matter

Nothing. All of it belongs to the topic.

### What it has better than my page

- It explains how the time of background runs was recovered, and that the single commands would have seemed half as costly without it (4 h 06 min against 7 h 51 min). I left this out, and it is what somebody who measures from transcripts again can use.
- It says how the 1.8 % was made: 3.0 s for each of 2,682 starts, with the loops counted out. The reader can see that this is an upper bound.
- It keeps the two bounds apart, the start alone and the whole time of the commands. The decision's own text confused them until 21 October.
- It notes that no limit was set for "much".

Its figures agree with the report.

### The three closing points

**Would somebody who was there find the days again?** Mostly. His wrong picture of the suites, the correction, the measurement and his wish to have it recorded are all there and in order. He would miss his question on the memos and the exception of the run step.

**What would somebody with the like work do differently because of it?** They would measure from the transcripts before building a tool against waste, charge the waits to the runs that they belong to, and set an upper bound first. That is a real gain. But they would also leave alone a suite or a gate step that starts a JVM per program, since the account says that only a faster checker helps there. In this project that was the one case where the idea paid.

**Grade: 3.** The story and the method are good and the figures are right. One sentence closes the question that the study had left open, and it is the sentence on which the next like case turns.

**What in the way it is built brought this about.** The account follows the coordinator's messages. All its IDs are of the talk, and the report stands only under `docs`. The open question is in the report's last section and in no message of that day, so an account built on the messages could not meet it, although its writer did use the report for the method. Also, `worked` asks for a result that holds, and there is no place for what a result does not cover. The days end at 09:17 on the same morning, so nothing in them contradicts the "no".
