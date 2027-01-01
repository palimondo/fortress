# Step 7 of the gate, and what the gate compares with an earlier run: 2026-11-23 to 2026-11-24

## The days, told before the account was opened

**What brought it up.** In the night of 23 November the curator read a page of drafts for the coordinator skill. Draft 62 said that "the gate's comparisons hide Java line numbers, identity hashes and moved library positions", and that a batch's record lists what was hidden. The curator asked what that list was for (`3e670e23-5d5a`, 22:27). The coordinator explained the rule as if it were sound (`b739ec21-c74e`). The curator asked again what the gate compares with a previous run, and where that comes from: it sounded like "some testing cargo cult you've invented" (`1dc043a0-117d`). The second answer gave the facts (`21657909-84da`). Step 7, "the ladder regression", compiled and ran 85 programs and was red if a program's printed output differed from a baseline of 2026-09-19. The hiding rule was the coordinator's own default, grown out of one "(a), push" of the curator's.

**The curator had already decided this.** They ordered a search for their own words (`d0304429-daec`, 22:35): "we are building the test suite, and that is our only gate. There should be no comparison with previous runs." The scout found them in the talk of 29 September and 2 October (`c50bc687-ebf9`). The record held them too, as P-103, "The suite's verdict is the check". On 13 October the coordinator had written the rule into `batch.md`, and in the same commit, two bullets below, a sentence that assumed the forbidden comparisons (`835b39b7-f526`). So it had defended, twice, a practice that the record ruled out.

**The cut, and the "baby".** The coordinator proposed to cut all comparisons of printed output and to drop step 7 whole. The curator agreed to the cut but asked what the counting tool `count-run` had been for, so as not to "throw away the baby with the bathwater" (`21ecab36-a46c`). It stays, for a one-time count that a decision of theirs names (`0869e653-8098`). An inventory found 73 places, and two things about step 7 (`b69a44a8-e187`; `process-engineering/output-comparisons-2026-11-23.md`). In 51 landed gates it had never reported a difference. But 79 of the 85 programs ran on the compiled path in no other test. The coordinator proposed a compiled test with its own assert for each of the 79.

**What the 85 were.** The curator refused that (`6aa66f7d-4ba7`, 23:30). They vaguely remembered the programs as the team's demos, to be kept running, and asked for their own old intent to be dug up. The scout (`6afcfb04-e21e`): they are no demos, but test programs of the team, 82 from `ProjectFortress/tests/` and 3 from `not_working_library_tests/`, the 85 of 410 that happened to run compiled on 19 September. The step was the coordinator's proposal, and the curator had answered its list with "I am not reading this, but go." The coordinator then offered three options. The curator asked the question that settled it (`7520e699-6372`): isn't this a test suite that has asserts in itself? Yes. Walk, the interpreter, runs it at every gate, and step 7 runs a part of it a second time, compiled, where the programs' own asserts can judge (`93335b6f-27b0`). "Exactly. That's the only logical conclusion" (`1982b901-86e9`).

**The decision.** The curator wanted plainer words, and the list to grow: at the switch-over everything should run on the compiled path as well, and can't more than 85 run already (`f85a08aa-5b85`)? Nobody had measured since September. They also had the sentence "No output is compared with an earlier run" struck, since P-103 says it already (`0313c745-98f3`). With "Fuck yes" (`12a2abc2-f64b`, 23:51) the words went into P-103 (`2ce35f7b4c`): the gate also runs the interpreter's suite on the compiled path, each program that compiles there is judged by its own asserts, the list grows, and at the switch-over every program runs on both paths, except those that need walk's reflection. That exception is the coordinator's addition, shown as such.

**The count.** After midnight the curator asked for the number, and was angry that the worker ran the 85 again although the gate had just run them (`a497e8eb-4dab`, `bbca07ae-6cbb`). The coordinator granted that; the other 325 programs, and all of them against the one library, had no run to reuse (`cecac5b6-cfb0`). The last words on the topic in the talk are the plan for the night (`97ada4d6-0572`, `fc8cbe1b-6116`), with the count promised for the morning.

**What came of it in the night.** Of 888 programs, 185 passed compiled under the compiler's prelude, among them all of the old 85, and 76 under the one library (`2815f426ec`, `compile-ladder/suite-compiled-2026-11-24/REPORT.md`). Step 7 was rewritten (`0308671be8`): 197 programs, each run once, under the one library where it passes there, else under the prelude; a listed program that fails is red; a new or changed test that passes joins. The skill lost its section "Comparing with an earlier run" and the exceptions (`53fab60d75`). The list had 284 programs after the next landing and 589 at the end of December.

**What stayed open.** In the morning the coordinator put off "the overnight reports" (`086c3727-d3c5`), other subjects took over, and I find no message that gave the curator the 185 and 76. The inventory also asked whether the curator's sentence reaches the comparisons of counts, such as each suite's number of tests against the last landed gate. The coordinator said how it read this (`b69a44a8-e187`: they count, and compare no output), and the curator never answered that point. The comparison of counts is still in the gate.

**What I would tell a colleague.** Before you explain or defend a rule of the process, hold it against POSITIONS. Before you offer options on a step, find out what it runs: its name, "ladder regression", hid that it was the suite. A check has two halves, the verdict and the comparison, and only the second was wrong.

## The account held against the days

The account is right in what it tells. I checked its figures, its dates and the events of the night against the talk, the workers' reports, the commits and the review of climb batch 36, and found no wrong statement about these days. What follows is the weightiest first.

**1. It tells rules of the new step in the present tense that no longer hold.** The part "method" reads like a description of step 7 as it is. Two of its five points were changed in December, and the account gives no sign that it describes the first night only.

- Point 3 says that a failing program is red "unless the batch has declared beforehand that it leaves the list". Since 26 December nothing is declared beforehand (`0bb2a38eca`, `f195625d36`). The line is always red, and the gate's judge clears it from the rung's report.
- Point 5 says that each program is compiled from caches in the same clean state. Today all programs of a library are compiled in one JVM into one folder, and nothing is taken out between them (`tools/suite-compiled/README.md`, "The compiles in one JVM"). A verdict that depends on a neighbour now counts as a defect to be recorded. That is the opposite advice.

The reader who was not there can act on these points and do something wrong. One sentence at the head of "method" would prevent it: this was the step as built that night, and its README tells how it is now. The README is named only in the list of documents at the end. The one who was there is not misled, but gains little from five points of construction that were never discussed with the curator.

**2. An open point has since been closed.** "The tried programs that failed stood in a file that nobody was told to read" was true on 24 November. Since 23 December `batch-roles/landing.md`, point 6, has the landing take each of them and find or file its ledger row (`737254cad0`). A reader of "open" will take it for work still to do. The other two open points are right as they stand. I too found no message of these days that gives the curator the count, and the comparison of the number of tests is still in the gate.

**3. The words by which these days are remembered are missing.** The curator's own sentences carried the episode: "testing cargo cult", "we are building the test suite, and that is our only gate", "let's not throw away the baby with the bathwater", and "isn't this like a test suite that has asserts in itself?". The account paraphrases all of them, correctly but evenly. Somebody who was there looks for "cargo cult" and does not find it. It also does not show that the curator was angry, and why: they had ruled on this in September and again in October, and had to have their own words dug up. For the one who was not there, the sentence on the only gate matters most, since the inventory and the coordinator misread exactly that sentence when they proposed 79 new tests.

**4. The lesson has to be gathered by the reader.** The account holds three things that carry over to other work, each at its place in the story:

- hold a rule against POSITIONS before you explain it;
- look at what a step runs before you offer options on it, since its name can hide it;
- take a check apart into its verdict and its comparison before you cut it.

The third is the most useful, and it stands in the middle of the sixth paragraph of "course". None is drawn out. A reader in a hurry gets from the head of the account only that step 7 was changed.

**5. Smaller points.**

- The last sentence of "outcome" says that the coordinator "defended another habit with a premise that it had not checked". It does not say which habit: rewriting the boot note at every step. Without that, the sentence tells the newcomer nothing. Name the habit, or drop the sentence.
- The account speaks of "the compiler's library" and "the interpreter's library". The record, the skills and the list's own column say "prelude" and "one library" (`FORTRESS_LIBRARY=one`). The plain words are easier to read, but a worker who goes on from here needs the other names once.
- The days began with the list of hidden differences and of rewritten lines of the team's tests. The account does not say what became of it. The hidden differences went. The rewritten test lines stayed, in the review after each batch (`ab7dbb4b-4459`).

**What it has better than my page.**

- It tells how the hiding rule arose: one push allowed on 26 September became the next batch's way of reading its own comparison, and then a rule for all. My page has this in half a sentence.
- It shows that the inventory's worker had seen the right way, the verdict without the comparison, and advised against it because it seemed to stand outside the suites. This explains why the curator's last question settled everything. My page does not have it.
- It gives the reason for the two figures of the count, 188 and 82 against 185 and 76.
- It follows the new step to its first real gate: 278 programs, all passed, 6 more joined, about 15 minutes. It also names the defect that the trial run found (row 1130).

**What is not of these days' matter.** Almost nothing. Only the sentence on the other habit (point 5) belongs to another episode.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The order of events, the two wrong explanations, the search for the old words, the three options and the question that ended them are all there and in the right order. They would miss the tone and their own words.

**What would somebody with the like work do differently because of it?** They would not add a comparison of printed output to the gate. Before cutting a check, they would ask what it alone still catches. They would know that the list is meant to grow, and that the growth comes from the workers on the compiled path. But they could also follow two rules of the step that are out of date, unless they open its README.

**Grade: 4.** The account is true, complete in its course and worth its place. It needs a few sentences changed, and no new telling.

**What in its build brought the faults about.** The part "method" has no room for the question of when it holds, so a design of one night stands there like a standing rule, and "open" has no place for what was closed later. The course is told evenly, step by step and in reported speech, so the turning points and the curator's sentences have the same weight as everything else. And there is no place in which the account says what follows from it for the next work.
