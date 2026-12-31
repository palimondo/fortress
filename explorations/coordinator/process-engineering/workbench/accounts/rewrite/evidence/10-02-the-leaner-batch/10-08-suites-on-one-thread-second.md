# The number of threads on which the suites run Fortress programs, 2026-10-08

## The days, told before the account was opened

**What brought it up.** The curator was reading the page on the revival's differences from the team's design. At the point "evaluation is parallel by default" they wrote that pinning the suites to a single thread was wrong. They took it for an impulse to get repeatable output to compare, which they had ruled against, and asked to have the pin argued again (4ff6ad33, 12:03). The coordinator held it, "as a question once you've finished reading" (b2dc35a5). At 15:31 the curator met `FORTRESS_THREADS=1` in the text of `tests-running.md` and complained that the point had not been brought up (91e0d234).

**The question.** The coordinator laid it out at once (5aca676c). The team's build set no count, so a test ran at half the CPUs, 2 here. The revival set 1 in two steps: on 08-21, when `testSystem` was split into four shards, to spare the 4 CPUs; and on 09-19 for `testFast`, so that a run would not depend on the calling shell (`a0fcf0a966`). The record did not show the reason the curator remembered. The only concurrent check left was the gate's few compiled `atomic` programs at four threads. Three options: keep the pin; unpin, with the danger of flaky failures "with nobody able to explain them"; or measure first, after batch 11 launches. It recommended the last.

**The answer.** The curator rejected the reasons and the delay (291b1375, 15:53). Parallelism is native to Fortress, so one thread "activated a blind spot". If parallelism makes a test flaky, the test is written wrong and something needs to be atomic. Sparing a four-core machine is no reason. It was to be tested now, not after batch 11. The coordinator started the run (eb723af2, 6e74a285) and put the position on record (`8c8ace2110`).

**The run.** The first one was lost with the container, partway into `testFast` (810d810e), and was started again at 17:25. Both suites passed at four threads, one run each, 516 and 1,815 tests, the gate's counts class by class (044f0fdb; `suites-at-four-threads.md`, `7a12465684`). The coordinator said what one pass does not prove: a rare race can pass once, and the 112 `XXX` tests of walk count any exception as the expected failure. It first called the new machine the likely reason for the shorter times; asked by the curator, it looked and found the machine slower per core and the gate's more loaded, so the times say nothing about threads (6de2473f, aca638ce). A pair of runs at 1 and 4 threads on one machine was named and never made.

**The decision.** Pin at 4, or remove the pin and get the default of 2 here? The coordinator recommended 4: always parallel, the same on every machine, independent of the shell. The curator checked that the default would be 2 and said "pin it to four" (866be7a7, 18:11; `ea0febd214`).

**What came of it.** The build-efficiency worker set both pins to 4 (`4e0f344216`). Its brief wanted the suites passed once more, and it ran them from a shell that exported nothing. `testFast` failed: `library_tests/TimingRungT`, a recursion 1,000 deep with forked operands, overflowed a pool thread's default 1 MB stack in 8 of 12 runs at four threads, and in none at one thread or with `-Xss64m`. The first run had probably passed only because its shell exported `JAVA_FLAGS`. The worker pinned `JAVA_FLAGS` in `fastTrack` too (`840368f922`) and the defect became ledger row 640. Both suites then passed twice (`build-efficiency.md`, section 6). `harness-one.sh` and `junit.sh` went to four as well, as defaults put before the curator on a page (f7d948c5, 19:55). I found no answer to that page on this day. `env.sh`, the batch script's text and `count-run.sh` still said one thread and were noted as owed (`0c96188d04`). The skill's testing parts were brought in line, and the curator approved `tests-running` at 21:30 (21f1f802).

**What I would hand on.** A setting made for order or for the machine's sake can switch off the very thing that the tests are for. A failure under parallelism is a finding and no argument against parallelism. When a setting of the environment changes, run once from a bare shell: the pass from a prepared shell hid the one real defect.

## The account held against the days

I checked the account's statements on 8 October, and those on September that my own page does not cover, against the messages, commits and reports. All but one hold.

**What it has wrong**

1. *The date of the sentence in FACTS.* `why_it_lasted` ends by saying that "from that day", 27 September, FACTS stated as a plain property of the gate that no test of the suites sees anything run in parallel. FACTS had said so since 16 September (`8765fd78e1`: every `testSystem` shard runs at one thread, "so no gated test sees concurrency"). The commit of 27 September that the account names (`f0958b4db1`) only reworded it and added `testFast`. The true order makes the point stronger: the blindness stood in the record before the talk of 19 September, and before row 417. The sentence should read: FACTS had stated it since 16 September, and on 27 September it was only worded more exactly.

**What it lacks**

2. *Where the matter stands in the record now.* The account says "wrote this into POSITIONS as a standing decision" and gives no number. The decision is P-125, and the two pins with their reason are F-99. A reader months later wants these two first, and `docs` names neither.
3. *What became of the overflow.* The account leaves row 640 as an open defect behind a larger stack. The ledger and F-99 now say that it did not reproduce at `76ef521a45`, 12 of 12 passing. This is later than the day, so half a sentence is enough ("the row says what became of it"). Without it, a reader may take a 1 MB stack for a certain failure.
4. *The curator's second memory.* In the message at noon (4ff6ad33) the curator also recalled a separate section at four threads that was "just an indication and not a gate". That was the coordinator's proposal of 19 September. The reviewer turned it into a gating stage, and this was in the message that the curator did not read. So the curator still held the dropped version three weeks later. It is the best proof of what the account says about that unread message, and whoever was there will look for it. One sentence would do.
5. *The same fear twice.* The account tells in one field that a reviewer refuted the fear of random red gates in September, and in another that the coordinator raised it on 8 October. It does not say that this is the same argument, already answered in the project's own files. The reader has to join the two. This is the lesson for a coordinator: look for the earlier decision before laying out the options.

**What is hard to read**

6. "What comes and goes is only the pass of a broken one" and "after a clean build and again after an edit without one" need a second reading. "The worker's skill" is the `fortress-repo` skill and should be called so.

**What it has better than my page**

- `why_it_lasted` is the most valuable part, and I had none of it. It lies outside the day, but it explains the day: the curator had leaned toward more threads on 19 September, a run of `testFast` at two threads passed that same day, its result went to the history file, and on 8 October the coordinator said that nothing had ever been measured. I found each step in the sources.
- It says as a fact that the shell of the passing run had set the 64 MB stack. I wrote "probably", after the report. The worker's own commands show that the account is right.
- It says that a program which a worker starts directly still runs at one thread, since the usual setup sets 1. A worker needs to know that today.
- `method` gives the steps in an order that can be followed, and says which of them found the fault.

**What I would not add:** the coordinator's first, wrong guess about the faster machine, and the messages around the lost container. The account has as much of both as this topic needs.

## The three answers

**Would somebody who was there find the days again?** Yes. The noon comment, the complaint in the afternoon, the refusal of delay and reasons, the lost run, the choice of 4 and the overflow in the evening are all there, in order and with the right weight. They would miss only their memory of the four-thread section that did not gate.

**What would somebody with the like work do differently because of it?** They would not lower the thread count to quiet a flaky test, and would treat a failure that appears only in parallel as a finding. After changing a setting of the suites they would run once from a bare shell, compare counts class by class, and record a defect even when a setting hides it. They would know that their own direct runs are at one thread. A coordinator would be warned that a measured result can drop out of sight and be declared missing, but would have to draw the rule from it alone.

**Grade: 4.** One wrong date to mend, the entries P-125 and F-99 to name, and a sentence each for points 3 to 5.

**What in its build brought the faults about.** The wrong date comes from taking the commit that last touched a sentence for the commit that brought it in. The missing numbers and the later fate of row 640 come from closing the account at the end of the day, though its reader comes months later. The unjoined argument comes from the split into fields: the fear of October stands in `course` and its answer of September in `why_it_lasted`, and no field has the task of holding the two together.
