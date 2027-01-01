# The gate's last step, 23 and 24 December: my own page, written before I opened the account

**What the step is.** Step 7, the last step of a climb batch's gate, takes the interpreter's test programs that compile (about 500), compiles each one against the library and runs it compiled. It is the only check that the whole suite also holds on the compiled path.

**What brought it up.** In the night of 23 December, at 03:21 UTC, before the launch of climb batch 43, the curator asked whether the tail of a batch could be made faster by running independent parts side by side (8ab0b1c3). The coordinator answered with a worker who was to run step 7 three programs at a time, "20 to 25 minutes" for 59 (277a6b65). The curator was startled that it ran one by one, and asked for archaeology first: their own words, and the coordinator's choices (f1dcfd43), so that nothing is broken out of ignorance (c787ed5c). The coordinator stopped the changes that were under way (03a3d6dd).

**What the archaeology found.** Nobody had decided on one at a time. A worker built the step in the night to 24 November under a brief for "the fewest changes", when it took 8 minutes for 197 programs. It had two lanes, one for each library, 121 programs and 76. On 19 December climb batch 42 moved nearly all programs to the one library, and the split was undone without anybody noticing (92618e77, 092bce6f). The reviews had reported the growing minutes each time, and none called them a problem.

**The morning.** At 08:28 the curator asked why the gate was dragging (89d64c57). The coordinator said that the patch for several at a time was written, and took it back twelve minutes later: there was a design and a stub, and the 20 to 25 minutes were a guess (daedcf57, 53ec0f67). The same gate was red on a count of tests, the repair added one test for walk, and all 500 programs ran again for it, 55 minutes (74138e1e). A program had come near the limit of 120 seconds, `RationalTest` at 108. That led to work of its own on the checker.

**What was measured.**

- Several programs at once, each in a JVM of its own, on 46 programs: 52 minutes with one, 38 with two, 36 with three (0ec2bc7b). One compile already keeps 2.7 of the four processors busy, since Java compiles its own code beside it. With three, slow compiles take up to 1.9 times as long, which blurs the limit of 120 seconds.
- Where the time goes: 39 minutes of compiling, 8 of running. Each program paid for the start of a cold JVM (5fe526e7).
- The curator asked whether one could compile in parallel first and run afterwards (5fec3b43), and then recognised the resident compiler of their Scala days (cd193339). It had been measured and declined in October (P-150, F-234), on the commands that workers type. That count had left out the gate, and the step did not exist yet (f5a746f8).
- One JVM for all compiles, on the whole list of 501: 222 seconds for 2,341, the runs two at a time 469 seconds, the library 207, so about 15 minutes for 52. The verdicts were the same (f1dcef13; `reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/RESULT.md`).

**The decision, 16:40 to 16:57.** The coordinator proposed one JVM whose memory is cleared between programs, with a failed program compiled once more in a fresh JVM (05432759). The curator wanted the speed and refused the safeguards: if separate compiles influence each other, the compiler has a bug, and running again "doesn't sound right to me" (fbee70bd). Both safeguards went. Each leak was to be repaired where it arises, with a test, and a failure counts as a failure (a07ed4a6). The curator also remembered `Twin`, the same fault on disk, which the repair of the caches cures (bf719f42, 9275c04f). The patches were to be finished and rehearsed on one tree before the run (037815e4, de49d567). Later the curator refused to empty the library's folder at each gate, for the same reason: incremental builds must be right by design (6c56cab5, 7f14e1c9).

**What was built.** The worker found twelve kinds of state that one compile left for the next. Five of them change a verdict or a class file, though none had done so in the 501 programs (`BUILT.md`). The proof: 496 programs give the same exit codes, messages and class files in one JVM in both orders and in a JVM of their own. In the rehearsal the whole step took 16 minutes on a busy machine, 496 of 496 (8e463bed). It landed as rung J of climb batch 44's run 1, `29a40812a8`, on main at 03:00 on 24 December. Its skeptic found more: a valid program that compiled in 12 of 40 tries, by the JVM's hashes (9cc2bc03). P-150 got its exception.

**How it ended.** On the 24th at 15:09 the curator asked why the last gate of run 2 still took 72 minutes (e0c763f4), and then which parts of the design had not landed (5603c546). All had: 543 programs compiled in under 3 minutes, the whole step 11 minutes. What decides the gate's length now is the longest group of `testFast` (18 minutes) and the jobs beside the suites, the demos last (8f9fb423). What a repair runs again had been built for changed test files only. The same afternoon it was built properly: the judge names the steps that a repair can reach, and the demos run up to four at a time (`c6e01eada0`, merged as `4f72c3fb33`).

**What I would tell a successor.** Measure before promising minutes. Ask what a step spends its time on before running more of it at once. A safeguard around a leak hides a bug of the compiler. An old refusal (P-150) holds only for what was counted then. And when one step has become short, look at what now decides the length of the whole.

---

# The account held against the days

The account tells the same story as my page, and where I checked its figures against the reports they hold: 222 seconds for 2,341, 52, 38 and 36 minutes, the sixteen leaks (twelve, one, three), 17 of 70 programs, 12 of 40 compiles, 10 minutes 22 seconds, 63 minutes beside 46. What follows is in the order of its weight.

## What it lacks

1. **The end of the matter, in the afternoon of 24 December.** The account stops with climb batch 44's first run in the night, though its title and its `when` take in the 24th. At 15:09 UTC the curator asked why the last gate of the second run had still taken 72 minutes (e0c763f4), and at 15:17 which parts of the design had not landed, "or did they all land, and despite it takes so long?" (5603c546). The answer was that all had landed: 543 programs compiled in under three minutes, the step 11 minutes. The time now went to the longest group of `testFast`, 18 minutes, and to the jobs beside the suites (8f9fb423). For somebody who was there this is the scene in which the work was judged. For somebody who was not, it carries the lesson that a step cut from 52 minutes to 11 did not make the gate short. The account has the cause in `open`, as a figure, but neither the question nor what came of it.
2. **What was done about it on the same day.** `open` leaves the demos and the jobs beside the suites as they were after the first run. At 15:29 a commit let the judge name the gate's steps that a repair can reach, so that only those run again, and the demos run up to four at a time (`c6e01eada0`, merged as `4f72c3fb33` at 15:44). A reader who takes `open` at its word would plan work that is done.
3. **The needless repeat.** On the morning of the 23rd a repair that added one test for walk made all 500 programs run again, 55 minutes (74138e1e; the study's section 10, point 2). Half of what the step cost that day came from this and not from its own slowness. The account does not mention it. It may be told in the account of the workflow's rebuilding. Then one sentence that names it here is enough.
4. **The curator's stop before any change.** In the night the coordinator already had a worker building "three at a time" for the launch. The curator asked for archaeology first (f1dcfd43, c787ed5c), and the coordinator stopped the changes (03a3d6dd). Without that stop, a change that gains a third at most, and that blurs the curator's check on the compiler's speed, would have gone into the gate on a guess. The account gives the findings of the archaeology under `why`, "by the study of the batch workflow", but not that the curator ordered it, or what it prevented.
5. **Two measured limits for whoever wants the step faster still.** A second compiling Java saves 43 seconds and doubles the memory, and three runs at a time are no faster than two (54 seconds against 49 on the 46 programs; `one-jvm/RESULT.md`). `not_taken` has neither, and these are the next two ideas that anybody would have.

## What it has wrong or says so that it misleads

- **`open`, "above all the demos. One after another they needed 63 minutes".** The 63 minutes are of all the jobs beside the suites, which run one after another. The demos among them already ran two at a time. The sentence reads as if the demos ran singly. The coordinator made the same mistake towards the curator at 15:10 and took it back at 15:18 (ee7a19e2, 8f9fb423).
- **`wrong`, the 78 to 108 seconds of `RationalTest`.** They are right for the gates before, but climb batch 43 had brought it to 34 on that same morning. So the fall to 4 seconds in `worked` seems larger than what this work and the checker's did. This is small.

## What it has that helps neither reader much

- **Method, step 5, the counter for generated names.** Six sentences explain how the check inside set back the count of the check outside. No class file or message ever showed it. What a successor needs is one sentence: the rehearsal on one tree found a fault that no piece had by itself. The account says that at the start of the step, and the rest can go.

## What it has better than my page

- **The search for leaks, steps 4 and 6.** It tells how each search was made, and what each could not see: two orders of the list, a list of what stays in memory with the question whether the key says all that the value depends on, a sweep of the static fields, and then each program compiled many times in one Java. Its conclusion, that the equal files "had proved only what the 500 programs reach", is the best sentence of the account. My page has the twelve leaks and the skeptic's one program, and lacks the thirteenth and the last two.
- **The ground of the October decision**, with the 1.8 percent, and that the curator had not been told what the count left out.
- **The unanswered question of 11 December**, which shows that the step had been felt long before.
- **The safeguards refused**, with the reason in the curator's sense.

## The three things

**Would somebody who was there find the days again?** Yes, for the 23rd and the night after it. The guess that was wrong, the resident compiler, the refused safeguards, the rehearsal and the skeptic's find are all there and in their order. They would miss the afternoon of the 24th, when the curator asked whether all of it had landed.

**What would somebody with the like work before them do differently because of it?** They would measure on a sample before they promise minutes, ask where the time goes before they run more at once, and repair a leak where it arises. Above all they would compile the same program many times in one Java, where two equal passes would have contented them. They would not learn from it to look at the whole gate again once the step had become short, and they might build the demos' side by side a second time.

**Grade: 4.** It is right, full and useful, and needs an ending, the corrected sentence on the demos, and a shorter step 5.

**What in its build brought the faults about.** The account is ordered by the landing of the change: `worked` and `open` are filled from the review of the first run, and the talk after that landing has no place to go. `from` shows it, since no message after 06:37 on the 24th is among its sources. And `method`, as a numbered list of steps, invites each step to be told at the same length, whether a successor needs it or not.
