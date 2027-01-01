# Unboxed arrays and bounds checks, 11 to 13 December 2026

## The days, written before the account was opened

**What brought it up.** A probe had shown that a `double[]` store for `RR64` arrays, alone, makes the compiled microGPT 17 to 21 % slower. The curator did not see why (c4c991e7-30fc). The answer: each read now makes a new box, so the store pays only together with arithmetic that does not box (98a39820-092e, d71d6efc-9bfa). He asked for options with their weights (1c87b065-1088), and chose a measurement before the decision: two probes, one of the code generator unboxing by static type, one of the class loader giving the array a `double[]` field. Fable 5.2 was to plan them and Opus to run them. He also asked whether the team had meant both together (bfc598b7-539f, a7efe30a-9c5d, f09a06a2-5451).

**The probes, in the night to the 12th.** Fable's plan (`0de612b31d`) found that the hot arithmetic is generic code typed `T`, and added a third slice, both together (32b148fa-7e69). The results:
- The store alone gains nothing. Dropping the volatile access and the transaction check takes 11 to 14 % off the step (1c79bb93-7306).
- The code generator alone gains little (62dc9cec-9d10).
- The loader's pass with unboxed indices takes about 30 % off. The matrix product as one Java loop takes 55 to 73 % off (021b99e7-73ab).

The plan had let the scratch builds find library classes by a table of names. It said: "The gain does not depend on where the table comes from."

**The ask.** Seven forks came in one message, with the Java product in the recommendation (5065b9d5-10bb). The curator wanted them explained block by block, on the page "Arrays in Fortress", with more pictures (6612f279-b7e8, 468c0531-cc03).

**His question of 09:41** (3bc079ac-3ae2): can the static sizes prove the accesses safe, so that the bounds checks go? No fork had that, and nothing had measured it (0d182201-066a). Fable 5.2 probed it at once, on the prototypes (eec1ba79-29e6). The result (2aa876af-c704):
- The product does not pass the library's check at all. All those checks come from subscripts in the programs' own vocabularies.
- The sizes prove 55 % of them in C5 and 77 % in C4. Without them C5's step is 19 % shorter, and C4's is not measurably shorter. That holds only with the Java product in place.
- With the sizes stamped in as constants, HotSpot drops the JVM's own check. That is worth little today.

**The decision.** An Opus worker made this fork 8. It recommended 8c, a list in the checker of library functions trusted to call their argument only inside the range, and 8f, a stamped copy of the product's Java loop. The coordinator passed this on as its own recommendation too (54d736e9-0898). The curator said yes (a9474e91-3cb9). Then he asked twice what the list was (110072de-cd7c, 8efdf3e4-6985), and refused it: fast paths in the compiler only for the library functions that are being optimized now (1b71bdad-b719). That became P-190. Its first words covered only the compiler. All options were tested against it again (03db95f9-fa79). The coordinator argued that a Java body for the product breaks the rule's reason though not its words (bf011934-d80f). He answered that the question answers itself from the principles, and that the words had to be mended first (7a355c43-3784). He cut the uses of the rule out of the new text (b6ac31a8-b77b). So the product stays Fortress.

**The cheaper answer.** Fable 5.1, asked for a review, found that nobody had asked why the check is expensive (1db1b5f9-5806). The curator ordered that probe (bea8010f-f4d2). The cost is the form of the check: chained comparisons with boxed Booleans push the code over HotSpot's inlining limits. The three `offset`s written with plain `<` tests gain as much as no check at all, and keep the error (15063f22-b739; now F-513, F-514). So speed does not need the proof.

**Which model was at fault.** He asked whether the table was Fable 5.2's (3a0e9a50-2499, 9f60b1dc-5a0d). It was Fable's as an option, and Opus chose and recommended it (e67cf1b5-2583, 803499d0-64aa).
- The 5.1 review could not serve as a comparison, since its brief told it of P-190 (bb1be8ac-e26b).
- A blind 5.1 offered the table too, as its default (9797eb1b-8a45). But it had read the plan and the reviews with their tables (93b53fb7-10bf).
- A test of 240 runs was designed, and he rejected it: he had wanted one prompt (316f6764-12e4). It became 12 runs, graded blind.
- All four models plan scratch builds keyed to names, and none recommends that as the design. His premise did not hold (7b0e61c5-667e).
- He asked whether he had overreacted (7b28d4a5-a602). The answer: a keyed probe is fine. The fault was that it passed from a measurement to a recommended design, and nobody on the way asked (f5a61a29-a2bd). That question is now in the briefs, in the hand-over and in the pass over the record.

**What came of it.**
- P-190, and P-191: the code generator chooses each value's representation by its type, which finishes the team's direction (a4a80081-095c). P-43 lost a sentence that could be read against P-190 (95e0e925-21c6).
- The forks were put again on the 13th, all in one message, twice. He said that he lacked the picture (1158249e-3889). Then the state was explained in five steps, and he asked whether these were questions for him at all (959b9f80-237e). Most were not. The typed index and the cheap check went into the design documents as implementation (b31b55a6-945a).
- The last one, who chooses the store, he answered with his own complex number type: it must run as fast as `RR64` by the same rule (f89d81ef-3334). That is P-192.
- The cheap bounds check is still planned and not built (PLAN, F8l).

## The account, held against the days

I checked the account's claims where it differs from my page, and where a later reader would build on a figure. Most of it holds. The weightiest points come first.

**What it has wrong**

1. **The base of the bounds-check figures.** The part `measured` opens with "Against a step of 13 to 14 ms", and all its bullets stand under that. The bounds-check figures have other bases.
   - The 1.1 ms or 19 % of C5 is of a step of about 5.8 ms, with the matrix product as a Java loop (2aa876af-c704, F-516).
   - The plain `<` tests took 16 % off on that build, and 20 % off on a build whose Fortress product the class loader had unboxed (F-514, `perf-probes/offset-cost/REPORT.md`).
   - With the product still boxed, as on `main` in those days, removing the check showed no gain at one thread (F-513).
   - The bullet on the plain tests names no condition at all. So a worker could build the cheap check first, expect 16 to 20 %, and see nothing. The design puts it after the unboxing rules for that reason (`representation-design/00-rungs.md`, F8l needs L2a). The account says nothing of this order.
2. **"The same fault in two more options".** The coordinator named three more places: 8a, 8f and 2b (da023e06-bb4b). The one that the account leaves out of sight is 8a, the proof for a plain `for` loop over the array's range, since the checker would have to know the range's `loop` by name. Somebody who takes up the proof again would try just that first.

**What it lacks**

3. **The answer to the curator's own question.** The curator asked whether the sizes can prove the accesses safe. The account tells of the refused table and then says "So speed needs no proof". It never says that a general form of the proof was found and kept: a typed index, a library type for "an index inside `0#n`", with the unchecked subscript chosen by ordinary overloading (da023e06-bb4b, 03db95f9-fa79). Opus recommended it and Fable 5.1 advised against it. It stands in the design as two rungs, F8i-a and F8i-b. From the account, a reader must think that the idea ended with the refusal.
4. **The second cheap gain of the same probe.** Two shared `Boolean` objects in the run time, a rule for every program, took 0.7 to 1.2 ms off C5's step (15063f22-b739, F-515). It is still planned (PLAN). The account does not name it.
5. **Fork 7.** "For six of the eight the answer followed", and one was left. That makes seven. The missing one is fork 7, how the product reads the programs' own views. The coordinator's message left it out too (b31b55a6-945a), and the design later took option 7a as the coordinator's determination. About a third of the product's reads depend on it, and the account never mentions the views.
6. **The team's traces.** The account says that the team left no plan but one notion. It leaves out what there is to look at: the table `Unbox.java`, the comment in the code generator, and Flood's bytecode optimizer, which a probe tried and could not use (F-502). P-191 rests on them. The loss is small, since F-502 has it.
7. **The curator's question whether the refusal had been an overreaction** (7b28d4a5-a602). The answer draws the line that the whole episode is about: a keyed build is fine as a measurement and wrong as a design. The account has the line, but not that the curator asked for it. Somebody who was there would look for this moment.

**What is not of these days' matter**

8. The topic ends with the comparison of the models in the night to the 13th. The account goes on to the evening of the 13th, with the explanation in five steps, CC64, the four documents and the question of the unwritten element. This is about a third of the course, and most of `open`. The outcome of the forks belongs here, in a few sentences. The documents, their review and the cost of a test at each read are the start of the next piece of work. I did not look whether another account tells of them.

**What it has better than my page**

9. It shows how a measuring device became a design. The plan did say that a real build must hold no table of library names, and each later text kept less of that reservation. I had only the sentence that did the harm. This is the most useful passage for a later reader.
10. It explains the tabulator, so one understands why the sizes alone do not suffice. My page leaves that out.
11. It saw that the coordinator, on the 13th, twice repeated a guess that the probe had refuted the day before, and that the promised correction of the review was never made. The sources bear this out: the review was last changed on the 12th at 13:53, before that probe ended.
12. It judges the test of the models with more care: the task itself asked for probes and named the library's array class, so twelve of twelve says little about a leaning to hacks. It also notes that the brief for planners got no rule, although the shape had come from a plan. Both hold.
13. It tells why P-190 had two versions, and what its reason is, clearly enough to apply the rule to a new case.

## The three closing points

**Would somebody who was there find the days again?** Yes. The order, the turns and the reasons are right: the yes that was taken back, the rule whose words were too narrow, the test that was first built too large, the forks that could not be answered. The refusal is told more mildly than it was. The words "reward hacking" are missing, though the curator used them and the later test was about them.

**What would somebody with the like work do differently because of it?** They would mark a build keyed to names as a measurement, and name its general form. They would hold a recommendation against the rules on record before passing it on. They would test a rule's words against its reason. They would ask why a check is expensive before removing it. They would put one question at a time, with its ground. But on the bounds checks themselves they could go wrong: they would expect the gain of the cheap check too early, and would not know of the typed index.

**Grade: 4.** It needs the base of the bounds figures set right, the typed index and the order of the cheap check added, and "two more options" corrected. The last third could be shorter.

**What in its build brought this about.** The figures stand in a part of their own, under one opening line that gives a base for all. The bounds probes came later, on other builds, and were added under the same line. The course is told as a story of a fault and its repair, so what the fault touched is told well, and what remained of the technical question, the typed index, the views and the order of the rungs, fell between the story and the list of outcomes. And the account follows the array design to its next station in place of stopping where its topic stops, which takes the room that these points needed.
