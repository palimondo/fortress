# Step 7 of the gate, and what the gate compares with an earlier run: the days 2026-11-23 to 2026-11-24

## The days, before the account was opened

**What brought it up.** In the evening of 23 November the curator was reading the page of skill drafts. Draft 62 said that the gate's comparisons hide Java line numbers, identity hashes and moved library positions, and that the gather record lists what they hid. They asked what this list is for (3e670e23-5d5a, 22:27). The coordinator explained it as a given. They asked again: "Sounds again as like some testing cargo cult you've invented. What is gate comparing with previous run? Where does this come from?" (1dc043a0-117d). Only now did the coordinator name the thing: step 7, the "ladder regression", compiled and ran 85 test programs and turned red if their printed output differed from a baseline of 19 September. It also said that the hiding rule was its own default, and no rule of the curator's (21657909-84da).

**The rule had been there all the time.** The curator was angry: they had said that the test suite is the only gate, and sent a scout for their own words (d0304429-daec). The scout found five messages of 29 September and 2 October (c50bc687-ebf9). The record held the rule too, as P-103 and in `batch.md:56`. On 13 October one commit (`f6bc1aa753`) had written that rule into `batch.md` and, a few lines below, the bullet on what the comparisons hide, which assumes what the rule forbids. The coordinator had explained the second twice without holding it against the first (835b39b7-f526).

**Too much was nearly thrown out.** The coordinator's correction was to take step 7 out of the gate whole. The curator agreed to the cut, but asked what the tool `count-run` had been for: "let's not throw away the baby with the bathwater" (21ecab36-a46c). It stays, for a one-time count that one of the curator's decisions names (0869e653-8098). A worker then listed every place (`output-comparisons-2026-11-23.md`, `4ae3c24021`): 12 to delete, 42 to reword, 19 to keep. In 51 landed gates the comparison had never found a difference. But 79 of the 85 programs ran compiled in no suite, so step 7 was their only check.

**The wrong proposals.** From this the coordinator made a plan to write a compiled test with an assert for each of the 79 (b69a44a8-e187). The curator refused. They believed that the programs were the team's demos, which were to be kept running, said that their memory was vague, and had it dug up (6aa66f7d-4ba7). The scout found that 82 of them are programs of `ProjectFortress/tests/`, the interpreter's suite, and 3 come from `not_working_library_tests/`. The step was the coordinator's own idea of 19 September ("Protect the ladder"), to which the curator had said "I am not reading this, but go." "Keep them running" was their word on the demos, of 20 October (P-79). The coordinator offered a menu of three ways (6afcfb04-e21e).

**The answer came from a question of the curator's.** "isn't this like a test suite that has asserts in itself?" (7520e699-6372). So step 7 is the interpreter's suite run a second time, compiled, and the programs' own asserts judge it. Only the comparison with the baseline was wrong (93335b6f-27b0). "Exactly. That's the only logical conclusion" (1982b901-86e9). They also wanted it to grow: surely more than 85 run by now, and at the switch-over all should (f85a08aa-5b85). Nobody had measured since 19 September. They struck one sentence from the words for P-103, "No output is compared with an earlier run", since P-103 says it already (0313c745-98f3), and said yes at 23:51 (12a2abc2-f64b; `2ce35f7b4c`).

**The count.** A worker ran all the programs under both libraries. At 00:13 the curator asked for the result, and then why what the last gate had run was run again: no code had changed since (bbca07ae-6cbb). The coordinator admitted that the 85 under the prelude were run for nothing, about 3 minutes; the rest had no result yet (cecac5b6-cfb0).

**What came of it, in the night.**
- The count (`2815f426ec`): 185 programs pass under the compiler's prelude and 76 under the one library. All 85 still passed. It found two new defects, rows 1128 and 1129.
- The new step 7 (`0308671be8`): `tools/suite-compiled/` runs the programs of `compile-ladder/gate/suite-compiled.tsv`, 197 at first, each by its own verdict. A new or changed test that passes joins the list. It takes about 8 minutes, where the old step took 4. A program that failed from clean caches and passed from used ones was found on the way (row 1130).
- The cut in the skill (`53fab60d75`, `b5a758846d`) and in the record (`ef81c4e6cb`).
- Climb batch 36 landed in the morning with the new step: 278 listed, all passed, 6 joined (`61b50cd34a`).

**What stayed open.** The curator had asked twice how many run. I find the number in no message to them on 24 November, nor, by a search for it, up to 10 December. The morning's message put "P-103's change" off to a later one (086c3727-d3c5), and the talk went over to the size of the record. At 09:38 the coordinator named the two explanations of 23 November as the same fault that it had just made again: it defended a rule without checking its ground (bebbe18f-9957).

**What I would tell a successor.** Before you explain or defend a rule, hold it against POSITIONS and the curator's words. Before you offer ways to go, find out what the thing is: a name like "ladder regression" hid that it was the suite. When a check holds a wrong part, separate that part from the sound one. Don't run again what a gate ran on the same code.

## The account held against the days

The page above stands as it was saved before the account was opened. I checked the account's figures and dates against the talk, the commits and the reports. They are right, except where this section says otherwise.

### What it lacks, the weightiest first

1. **How the answer was found.** The account tells the method as if the check stayed because the inventory showed it to be the only one ("So the check stayed, and only the comparison went"). It went otherwise. The coordinator first wanted step 7 out of the gate whole (835b39b7-f526). After the inventory it wanted 79 new tests (b69a44a8-e187), and then it offered three ways, one of them to drop the step (6afcfb04-e21e). The turn was a question of the curator's: "isn't this like a test suite that has asserts in itself?" (7520e699-6372). The account says only "With that said, there was nothing left to choose", and not who saw it. Somebody who was there misses the turn of the evening. Somebody who was not there misses the lesson that carries over to other work: find out what a thing is before you propose to drop it, replace it or choose among ways. The pieces lie in "why", and no sentence draws them together.

2. **What became of the second comparison.** "wrong" tells of a comparison that ran where a task's brief asked for it. Nothing tells its end. Its tool, `count-run`, stays for one use: a one-time count that a decision of the curator names, before a change of meaning lands. One such count was still to come, for P-68 (0869e653-8098). It goes into no other brief. A reader who finds the tool in the tree cannot tell from the account whether it may be used.

3. **What the curator decided.** P-103 got new words that night, with an explicit yes (12a2abc2-f64b). The account names them only in its list of commits. It leaves out the aim: at the switch-over every program of the suite runs on both paths, except those that need walk's reflection. It also leaves out that the growth of the list was the curator's demand (f85a08aa-5b85). "The list grows in two ways" reads as a worker's design. So a reader does not see that a list which stops growing goes against a decision.

4. **The same fault again the next morning.** On 24 November at 09:38 the coordinator said that it had just defended another habit without checking the ground, "the same failure as on 11-23" (bebbe18f-9957). One sentence would show that the fault is a habit of the coordinator's, and not a slip about tests.

5. **The curator's own words.** The account quotes none. "Cargo cult", "let's not throw away the baby with the bathwater", or the sentence "No output is compared with an earlier run", which the curator had struck from P-103 because P-103 says it already, would let somebody who was there know the evening at once.

### What it has wrong, or not quite right

- "The coordinator gave the curator the same three options for the 85 programs twice before it said what they are." The message with the options (6afcfb04-e21e) already said that they are the team's own test programs, 82 of them from `ProjectFortress/tests/`. What it did not say is that this folder is the interpreter's suite, that each program checks itself with asserts, and that the suite already runs them under walk. That was the missing fact, and the sentence should name it.
- "The curator remarked that the gate had just run the 85, so only the rest needed a count." This holds for the compiler's library alone. Under the interpreter's library no gate had run any of them as this step, so all had to run (cecac5b6-cfb0). As it stands, the next worker could leave out runs that are needed.
- "Nobody had looked at what step 7 does" is stronger than its sources. They say that nobody had measured since 19 September how many programs pass, and that the coordinator had not checked what the step's name stood for.

### What it has that is not of these days' matter

Nothing that should go. Steps 5 and 6 of the method repeat in part what the README of `tools/suite-compiled/` and the skill say, and could be shorter to make room for points 1 to 3.

### What it has better than my page

- It gives the step's time rightly. My page says about 8 minutes. That was the trial run with 197 programs. At the first gate, with 278 programs and 14 tried under both libraries, it took about 15 (`reviews/batch-36-review.md`, "Step 7 at its first run").
- It tells that failed tries were listed where nobody read them, and that two unknown faults stood there. My page lacks this. It is the most useful point for somebody who builds such a step.
- It tells where the hiding came from: one permission for one batch, which the next batch's plan made a default, and later a rule. My page only calls it the coordinator's default.
- It tells that one task added 81 programs to the list, and that the comparisons of counts and times stayed on a reading that the curator never confirmed.

## The three things asked

**Would somebody who was there find the days again?** Yes, by the matter: step 7, the 85 programs, P-103, the two explanations, the count that never reached the curator. They would miss how the evening went: the drop of the whole step, the menu, and the question that ended it.

**What would somebody with the like work do differently because of it?** They would ask where a practice comes from before they keep it, and distrust a permission that turned into a rule. They would list who reads each result and what else covers it before they delete a check. They would part a wrong comparison from a sound verdict, and would have somebody read the failed tries. They would not learn from it to find out first what the thing is, nor whether `count-run` may still be used.

**Grade: 4.** The facts are sound and the lessons on origin and method are good. Points 1 to 3 of the lacks, and the sentence on the three options, should be mended. Each takes one to three sentences.

**What in its build brought this about.** The account is sorted into "wrong", "why", "method", "worked" and "open", and not by time. The evening's turn belongs to all of the first three, so it is split among them and told whole in none. The heading "method" also invites an orderly list of steps, and the coordinator's wrong proposals then appear only as asides. No heading asks what was decided, so the decision fell into the list of commits. No heading asks what became of each thing that "wrong" names, so the second comparison has no end.
