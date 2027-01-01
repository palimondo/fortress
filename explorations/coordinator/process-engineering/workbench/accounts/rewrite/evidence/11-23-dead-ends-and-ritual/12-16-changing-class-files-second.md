# The changing class files, 2026-12-16 to 2026-12-17: the days, then the account

All times are UTC. "C" is the curator, "K" the coordinator.

## What these days were

**What brought it up.** A probe on 14 December had found by accident that four range classes of the library came out of the compiler in two forms, from one compile to the next (row R-1484). Climb batch 42, still to be launched, was to open with pure clean-ups of the compiler, and its proof that a clean-up changes nothing was that the class files before and after are equal byte for byte. K planned to leave the four classes out of that comparison, and listed this as a decision for C. C read it and asked why they don't just fix it (bdc80a0b).

**The first hour went on how to fix it.** K agreed, and offered a rung in the batch, then a fix before the batch, then a middle way (29118601, c97815a0). C wanted it probed and fixed in place, without ceremony, because both suspected that it was no single case (fca40a21). K kept wrapping it in "test first": a test that compiles twice under two hash settings. It launched a worker with that in the brief instead of answering C's question whether the rule applies here (ab593ba0), and C had it stopped (0e682a4a). A second worker ran with no test, but was told to compile the whole library twice. C: read the code, find it, fix it (3f228d3b). Asked to argue that test first does not apply, K argued it well, then took it back in parts and returned to a doubled compile in every rung (052e3522, ea94ea64, f9f6eeb2). C had a fresh Fable session read only their messages (071a5086). Its answer, which C accepted (194fa059, 300a5912): no program does anything wrong here, so no test of the suite can fail. Equal bytes are a property of the build, and the byte comparison that needs it also guards it. Fix it, show once that two compiles match, and add nothing. C added a skeptic with three criteria: no needless slowdown, the smallest change, correct (909afd88, 3062e30e).

**The cause was worse than the symptom.** Two different declarations of `narrowToRange` have the same JVM signature. The compiler named the dispatch method by that signature, and whichever declaration it met last won; it met them in the order of Java's identity hashes (7a7a6253). Here one list of candidates contained the other, so nothing ran wrongly. C asked which rule of Fortress picks the method, and then whether anybody had searched for this kind of fault everywhere, or only for hash order (5b1652c3, 72034e9a). Nobody had: K's brief had said "the same pattern", so the worker had looked for more of the symptom (8cb7fdf9). C also said that of course the like place in the checker is to be fixed without asking. A Fable review named the fault: a declaration is identified by its erased JVM signature, which many can share (9e5e1037). C proposed an adversarial review of everything similar, ranked, and packed into batch 42 (283efe51).

**The fixes, one after another.** "The build is deterministic" was nearly true several times. The code generator's order landed at 01:56 on the 16th, the checker's at 03:37; there the reviewer's proposed place was wrong, and the skeptic found one more case. On the evening of the 16th C asked for fully deterministic builds (b7b6a100). Then came task classes numbered across the whole JVM (23:52), the desugarer's temporaries numbered the same way, absolute source paths in names and in every class (C: "That seems insane", 73a31282), and last a counter of template expansions that the skeptic found. All landed by 02:04 on the 17th (7a1949bf). Each had its own worker and skeptic and no new test. Two leftovers were named and left. One of them, a tie broken by absolute file names, was repaired on 25 December (bb4897f48e). A further leak, a folder whose name begins with the tree's own, turned up on 23 December.

**The review of the names.** C: "Done? Go iif no" (8bd0ea8c). Four reviewers took one area each, and four verifiers tried to refute them. All was done in about an hour and a half, and gave fourteen findings with runs, eleven of them new rows (a5413235, `explorations/reviews/jvm-name-collisions-2026-12-17/RANKED.md`). Seven give wrong results: among them a lone tuple parameter, a cache of generic instances under a hash that is never checked, and a program's own `main()` run in place of `run()`. K passed two findings on to C as questions. C: are these not answered by the Meet Rule and the papers? (c517d4d0). A worker looked, and the sources and C's own rule settled both as static errors (08af1bd5). Six fixes went into batch 42 at once, and the two static errors followed as rung Q.

**How it ended.** C asked whether there are no tests for such cases, and whether walk and compiled runs are held to the same answer (3d9588e9). Only partly. C wanted a designed set of edge cases, in families, each case once, in existing files where they fit (9dbf4fef, b426c6cb, f5d0006d), reviewed by Fable 5.2 and not by C (12f61977). It came to 100 cases and 18 rows, and batch 42 grew to sixteen pieces, waiting for the weekly reset (1b8b013e). By 23 December ten of the fourteen findings were repaired.

**What I would tell a successor.** When an output varies, ask first what two things were mistaken for one, since the varying order only shows it. Search for that, and not for the symptom. Say "deterministic" only with the list of what was varied: hash setting, neighbours in the JVM, folder. A defect that no program can show needs no suite test, while one that changes what runs does: the varargs crash, fixed the same night, got its tests first. What C asks about a rule is answered to C, and not in a worker's brief.

# The account held against the days

The page above was saved before I opened the account. I have left it as it was. One time in it is wrong: the review of the names took about one hour, from 23:29 to 00:32, and not an hour and a half.

I checked the account against the messages, the workers' briefs and reports, `RANKED.md`, the design of the dispatch tests and the commits. Its numbers hold: fourteen faults, seven and seven; nine in the batch and five left; 100 cases, 58 covered, 40 run, 25 wrong, 13 new. The sentence that it quotes from the reviewers' brief is genuine.

## What it lacks or has wrong, the weightiest first

1. **The dispute over the test is missing, and one sentence covers it wrongly.** From 00:17 to 00:59 on the 16th nearly every message of the curator was about this: why "test first" does not apply to a fault that no program can show, and what guards the property then. The account has one line, "No test was written, since no program behaves differently", and goes on: "In its place the curator had a skeptic". That is not what happened. In the place of a test stood the proof that two compiles now match, shown once, and the byte comparison of each later clean-up as the guard (194fa059, agreed in 300a5912). The skeptic was asked for five minutes later, as a review of the patch (909afd88).
   - Somebody who was there misses the loudest hour of the two days: the worker that was stopped (0e682a4a), the doubled compile that came back after it had been withdrawn, and the Fable session that read the exchange.
   - Somebody who was not there gets a rule with half its reason. They don't learn what would notice the fault if it came back, and that is the first thing a reviewer will ask.
   - The account can leave the quarrel to another account, if one tells it. I did not look. Then it needs a pointer there, and still two sentences with the reason and the guard.

2. **The first sentence of `course` makes one worker out of two.** The first worker was stopped after four minutes, because its brief prescribed a suite test under two hash settings in place of an answer to the curator's question. The second had no test in its brief, and its two compiles of the whole library were what the curator had dropped (3f228d3b). The account tells only the second, as "the first orders".

3. **`open` ends on the night of 17 December, and nothing tells the reader that it has moved on.** The account is read months later.
   - The tie broken by the whole path of a file was repaired on 25 December (bb4897f48e).
   - By 23 December ten of the fourteen faults were repaired, as the head of `RANKED.md` says, and not the nine that the account expects.
   - On 23 December one more source came to light, a folder whose name begins with the tree's own.
   - Since 24 December JUnit tests do hold parts of the property (`SiblingFolderJUTest`, `NeighbourCompilesJUTest`). A reader who takes from the account that equal class files are not tested would be wrong today.
   - One sentence would do: the present state is in F-354 and at the head of `RANKED.md`. The account names F-354 only beside a commit.

4. **Why Fable was asked is left out.** The curator said "I trust no one at this point" (72034e9a). The same words carried the question that turned the work. Without them the review by Fable reads as routine. This matters little to a later worker, and more to somebody who was there.

Nothing in the account is foreign to the matter. It rightly leaves out the saturating operators, the held list and the model picker, which fill much of the same nights.

## What it has better than my page

- **`causes`** sorts the sources into three kinds and gives for each the comparison that shows it. It warns that an ordinary second compile often draws the same order and so proves little. This is what a later worker can use at once. My page only says that one should list what was varied.
- **`method`** describes the review so that it can be run again: the brief that names the kind of fault, one area for each reviewer, a second worker who tries to refute, and a control program with one detail changed. I had only its size and its result.
- It says that nearly all fourteen faults go wrong in the same way at each compile, so that no comparison of bytes would have found them. That is the real reason why the wider search was worth it.
- It tells how Fable's proposal for the checker, made from reading, failed when it was built, and how an instrument showed why. I had one clause on it.
- It gives the numbers on what the tests held then: 423 of about 1,050 programs also run compiled, and none compared on both paths.

## The three things

**Would somebody who was there find the days again?** Yes for the work: the exclusion, the question whether the search covered the fault or only the hash order, the exceptions that kept turning up, the review, the edge cases. Not for the first hour, which they would remember best, and which the account passes over.

**What would somebody with the like work do differently?** They would look for the two things that share one name before they fix an order. They would write the kind of fault into a brief, and not "the same pattern". They would vary the hash setting, the neighbours in the JVM and the folder, each by itself, before they call a build deterministic. They would have a second worker try to refute each finding. They would not learn from it when such a repair needs no test, and they might take the list of open faults for today's.

**Grade: 4.** It is sound, well sourced and useful. It needs two repairs: the reason and the guard in place of "In its place the curator had a skeptic", with the two workers told apart, and one sentence on where the present state stands.

**What in its build brought the faults about.** `course` follows the technical thread from cause to cause, and a dispute about how to work has no place in that thread, so it shrank to a clause that joins two events which did not belong together. The `from` lines show it: for the first hour `course` cites only 3f228d3b, 34d15666 and 300a5912, and none of the messages in which the test was argued. `open` is written from the last messages of the days, and the form has no place that says where the matter stands now.
