# 16 October: the starts of the JVM, and a compiler that stays running

## What the day was (written before the account was opened)

**What brought it up.** The speed of the checker was the topic of the week, since every rung that changes the checker runs the count stage and the distance stage several times. At 07:30 UTC the curator asked to have the techniques summarized again, and whether the memos build on the caches on disk (3a3494e4-362c, answered in c76a2a72-cd29). From that answer they went on to check their own picture of the test suites (7c773a1b-6527). They supposed that each small test program starts the compiler afresh, warms it up, and throws everything away. They remembered from Scala 2.8 that the compiler could stay running in the background, were unsure of that memory, and asked whether this could speed up the compiling of the test suites.

**The first answer, from the code and an August report (1dd549e0-232e).** "You're partly right." The suites already run in one JVM each, because the harness calls the command line inside its own JVM (`FileTests.java:762`). The library is not rebuilt for each test. One thing does start a JVM for each test: the run step of a compiled test, 223 times in `testFast` at about 0.2 s, at most 45 s in all. It cannot move inside, because the class loader for generic instances allows one copy of itself per JVM. One JVM for all suites had been ruled out in August, because the shell's process-wide flags would leak from suite to suite. The memory was right: Scala 2 had `fsc`. What was left for such a compiler were the single commands that workers type. The coordinator would not make it a rung before measuring their share, which could be read from the workers' transcripts.

**The curator said yes and asked two things back** (5e10a733-6191, 550b1a0c-1839). Is it one compiler instance per shard? One JVM, yes, but each compile builds its own checker state with empty memos (ce3e3c57-72fb). Should the checker's memos be stored on disk as the syntax trees are? Not here: the library is already stored as checked, our slow runs always follow a change that would make the stored answers void, and the keys are not stable between runs. It would pay for a large user program that is edited and rechecked often, after the switch-over. Rung H of batch 16 makes the hashes stable, but it is for repeatable results and stores nothing (197cb5e2-ec31).

**The measurement.** It was set for after the weekly reset at 10:00. The curator had it start at once on Sonnet, while the last of the week's budget was still there (39f4f8f1-8679, db569e83-1ece). Worker a5fd3ee07bd3cf0a3 ran from 08:29 to 08:55 over 267 transcripts of 8 to 16 October. Its report is `explorations/coordinator/process-engineering/fresh-jvm-commands.md` (d3f1ea5b0a):

- The single commands took 7 h 51 min. That is 17.5 % of the workers' time in shell commands and 6.4 % of their whole running time.
- A bare JVM starts in 0.04 s, the Fortress shell in 0.29 s, and a walk run of one line takes 3.0 s.
- Without those starts at most 1.8 % of the running time would be saved, more likely about 1 %.
- Suites, builds and stages took 47.8 % of the command time. The report says that what runs inside them was not examined, and that the bound could change by an unmeasured factor if a resident compiler could serve them.

The coordinator concluded: not worth building, the lever is the checker's own speed, rung S (ac69e567-3b36). It gave the 47.8 %, but not the report's limit.

**The end.** At 09:15 the curator asked whether this was recorded, "so that we do not reattempt it unless something significant changes" (db507a11-0b40). The report and its index line were in. The coordinator now also entered F-234 (the numbers) and P-150 ("No resident compiler is built") in a479a1abec, and said that the wording was its own (85088a07-97b4). It had added a condition of its own: weigh it again if the share grows much, for example once programs are compiled often.

**What came of it after the day.** On 21 October the numbers left P-150, since a measured number is not the curator's position, and the condition became the curator's own words, "unless something significant changes" (d9817389-b01c, 5010d815-519f). On 24 November the gate got a last step that compiles each program of a list in a new JVM. It grew to about 500 programs and 39 minutes of compiling. On 23 December the curator recognized the idea (cd193339-5e07), and the coordinator said what had not been told in October: the count left out what runs inside the suites and the gate (f5a746f8-a822). A trial compiled all 501 programs in one JVM in 222 s (f1dcef13-f479). The curator refused the safeguards of clearing the memory and compiling a failure again in a fresh JVM, since a leftover from one compile to the next is a defect of the compiler (fbee70bd-2f80, a07ed4a6-bab7). Thirteen kinds of leftover state were repaired (29a40812a8), and P-150 took its exception (04d3f8648b).

**What I would tell a successor.** The no of October was right for what was counted: commands typed one by one, over eight days. It says nothing about a step that compiles many programs in a row. Before you rely on it, look at where JVMs are started today. And say the limit of a measurement in the same message as its conclusion.

## The account held against the day

**What it lacks, the weightiest first**

1. **The decision is told as it stood at 09:16 on that day, and it no longer stands so.** The account says that the matter "is weighed again only if the share grows much", and under "open" that P-150 sets no limit for "much". That condition left P-150 on 21 October (b396577987); since then the entry says "unless something significant changes". On 24 December P-150 took an exception (04d3f8648b): the gate's last step keeps one JVM for the compiles of about 500 programs, which took 222 s in the trial where the gate had taken 39 minutes (f1dcef13-f479). A reader who was not there takes from the account that one JVM for many compiles was weighed and refused, and may argue against something that the gate now does. Two sentences at the end of "outcome" would cure it: how P-150 reads now, and that the open question of the account was the one that came back in December (cd193339-5e07, f5a746f8-a822). If another account tells the December days, its name is enough. I did not look for one, since the other accounts were not to be opened.
2. **What the day teaches stands only under "open", as a gap in two entries of the record.** It is the most useful part for the like work: the measurement answered a narrower question than the curator had asked. The curator asked about the suites, the count was of typed commands, and the conclusion was then recorded for resident compilers in general. The account has all the parts of this, but the reader has to put them together.
3. **A smaller gap: one reason against memos on disk is missing.** Their keys used hash numbers that differ from run to run. Rung H of the same batch was about to change that, and the curator asked about this link (550b1a0c-1839, 197cb5e2-ec31). Somebody who takes up incremental compilation would want to know that H removes this obstacle and none of the others.

**What is not of the day's matter.** Nothing. The talk about slides, the disk and the launch of batch 16, which ran between these messages, is rightly left out.

**What it has wrong.** I found no error in what it tells of the day. I checked the numbers against the report, and the quoted words and the order of events against the messages.

**What it has better than my page**

- It gives the method: how the waits for background runs were charged to the run, without which the result would have been half as large, and why the bound is high. Somebody who measures from transcripts again can use this directly.
- It names the 48 long calls that hold more than half of the time, which is the strongest reason why a faster start would not help.
- It gives the two dead ends of August with their reasons.
- It sees that neither P-150 nor F-234 named the limit, and that "only a faster checker helps" was said of 9 h 40 min out of 21 h 32 min.
- Its title already says that suites and builds were not measured.

## The three answers

**Would somebody who was there find the day again?** Yes. The curator's picture of the suites, the memory of Scala, the question about memos on disk, the early start on Sonnet and the wish to have it recorded are all there, in their order and with their reasons.

**What would somebody with the like work do differently?** They would not propose a background server for the workers' single commands, they would look into the suites and builds before they apply the 1.8 percent to them, and they would charge waits to their runs when they measure from transcripts. But they would quote P-150 in a form that has been replaced, and would not know that one JVM for many compiles has since been built for the gate's last step.

**Grade: 4.** It is true to the day, and it needs the addition under point 1.

**What in its build brought the shortfall about.** The account is bound to its one day, yet "outcome" and "open" are written in the present tense, as if they held now. Nothing in its form asks what later became of the decision or of the open question. So an account whose open question was answered two months later still shows it as open.
