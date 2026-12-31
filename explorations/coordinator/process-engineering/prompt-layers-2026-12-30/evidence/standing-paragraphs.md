<!-- Which standing paragraphs of a climb batch's prompts the worker's skill, fortress-repo, covers on 30 December 2026: 70 paragraphs that a rung's worker or its skeptic gets from the role files, each with the fault or reason that brought it in, the place in the skill that holds it, and a verdict. 30 can go, 17 (14 different rules) belong into the skill, 23 stay with the batch. Then what the rewrite of 23 December dropped, where prompt and skill contradict each other, and the brief that would be left for rung V of climb batch 45 beside what it got. By a clone of the coordinator, for the curator's question; nothing is changed yet. -->

# Which standing paragraphs of the batch's prompts does the skill cover?

The curator on 30 December: "Excellent question. Chase it!" The question: which of the standing paragraphs in a worker's prompt does the skill cover today? What it covers can go, what it lacks belongs in the skill, and what is left is the terse brief.

## The answer

A **standing paragraph** is one that each rung gets, whatever it changes. What the planner writes for a batch or a rung is not counted here. I took the five files that a rung's worker and its skeptic read today (`batch-roles/every-role.md`, `rung.md`, `rung-new.md`, `rung-patch.md`, `skeptic.md`, 25.3K characters) and the text of the script before 23 December (`b85d964e26`, 56K for the same roles; climb batch 43 still ran by it). I read the skill's parts themselves for each verdict.

**70 paragraphs:**
- **30 go.** The skill says the same, mostly at more length and with the reason.
- **17 belong into the skill.** They are 14 different rules, since three stand in the worker's file and in the skeptic's. A worker outside a batch needs them as much, and gets them nowhere today.
- **23 stay with the batch,** 10 of them the skeptic's. They say who hands what to whom.

**Three things that I had not expected:**
1. **The skill lacks the curator's three criteria for a change:** right, the smallest change that does the job, no needless slowness (17 December). They stand whole only in the skeptic's file. The worker's file has "as small as its goal needs", and the skill has none of it.
2. **Prompt and skill contradict each other in five places** (below). While the prompt goes first, the prompt wins there unseen.
3. **Hardly anything was lost on 23 December.** The rewrite of that day kept a list of all 790 old sentences (`explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/where-each-went.tsv`). Held against today's skill, three points of the old text are held nowhere. What was lost to the process, the order on the open rows, had never stood in this text at all.

**How sure this is.** "The skill has it" means that I found the passage and read it. It does not show that a worker opens that part in time, or acts by it. The faults behind the paragraphs come from the script's own old text, from `rules-of-the-workflow.md` beside that list, and from the commits. Where I found no fault, it says so. Verdicts marked with a question mark are doubtful, and the last sentence says what would settle them.

## For every role (`every-role.md`, and the head of the message)

1. **What a batch, a rung, a skeptic, a judge and the gate are.** Since the first batch. The skill explains batch, rung and gate, and not the skeptic or the judge. **Stays,** two lines.
2. **"Where they differ from the skill, they hold."** 8 October, with no reason found (`the-two-sentences.md` beside this file). **Goes.** In its place: a brief names each point in which it departs from the skill, and why.
3. **What you may decide: where the sources leave one answer, take it.** From the reviews of climb batches 37 and 38c: five of five items on the curator's list had one answer. The skill has another rule (`exploring.md`, "The choices that are yours"): four conditions, and every conflict goes to him. **Belongs into the skill,** as one rule in place of two (contradiction A).
4. **Two steps that are never yours: what cannot be undone, and what goes against a decision.** 28 September. `exploring.md` has both among its four conditions. **Goes,** once 3 is settled.
5. **A point to report holds nothing.** 27 September, his word: "Don't block start of next batches on these." `records.md`, "At a point to report". **Goes.** Which points a rung has, its brief says.
6. **Fork, ask, settled fix, form: the kinds of an item for the curator.** 8 October; the script sorts by these words. **Stays,** with the form of the result.
7. **Open each part of the skill in a call of its own,** because a call shows only 30,000 characters. Climb batch 26: 17 outputs cut off. The skill says it nowhere. **Belongs into the skill:** `SKILL.md`, "The parts", one sentence.
8. **Run your own programs under `timeout -k 5 120`.** Climb batch 36b: a program that hung cost ten minutes and 144.5K tokens. Nowhere in the skill. **Belongs into the skill:** `session.md`, "The Bash tool and waits".
9. **One JVM of 4 GB at a time.** 22 December: eight builders at once, 18 programs killed. **Stays,** since it follows from the batch's four lanes. The point on exit code 137 is in `session.md`.
10. **Stop only what you started, by its number.** `SKILL.md`, "Touch only what you made"; `session.md`, "Stopping processes". **Goes.**
11. **Nobody builds in the base build; how to run the old code.** 2 October, his word against waste. `worktrees.md` has all of it. **Goes;** the path stands in the brief.
12. **Do not run again what stands.** 2 and 3 October, his word. `SKILL.md`, "Run what your change can have broken". **Goes.**
13. **Scratch goes under your tree's `tmp/`.** Climb batch 24: two skeptics wrote one file. `session.md`. **Goes.**
14. **How to cite; no model's name.** `records.md`, "Timings and citations"; `committing.md`. **Goes.** One clause is missing in `records.md`: a fact names the method and no line number (his word on facts that grow old, 25 December).
15. **Return how many programs the system has killed.** 23 December. The script reads the number. **Stays.**
16. **After an interruption: look first what the cut call did.** Climb batch 23, and 25 (229K tokens of work lost). `session.md`, "After a stop", covers what lies on the disk. It lacks one sentence: a call that was cut may have run in part, so it is not sent again as it was. **Belongs into the skill.** That the role files are read again stays with the batch.
17. **If your context is compacted, your message is the first one of your transcript.** 29 September. No part of the skill helps a worker there. **Belongs into the skill:** `session.md`.
18. **How to wait** (in the message). Climb batches 25 (708K tokens), 26 and 42d (470K at each message). `session.md` has it all, the same script included. **Goes.**
19. **Load the skill first.** `CLAUDE.md` asks for it. **Goes,** or stays as the one line that costs nothing.

## The worker (`rung.md`)

20. **Prove your own change, not the whole system.** `SKILL.md`, "Run what your change can have broken". **Goes.**
21. **"The whole of what is asked."** 2 October, first written to save reading. **Goes.**
22. **How to make your tree; build once if the script warns.** Climb batch 7b: nobody had made the trees. 38b: two skeptics tried the base's build. `worktrees.md`, "Seeding a worktree". **Goes;** the values stay.
23. **Commit and push as you go, never `main`.** 26 September, his word. `SKILL.md`, "What stays only with you is lost"; `committing.md`. **Goes.**
24. **Which commits are an earlier launch's.** `session.md`, "After a stop". **Goes.**
25. **Fortress is in nobody's training; search the record before the tree.** 27 September, his idea. `CLAUDE.md` and `SKILL.md`, "Ask the record before you search the tree". **Goes.** The briefing's command stays with the planner.
26. **What `REPORT.md` holds.** `records.md`, "What every report holds", and `tests-writing.md`. **Goes,** but two points are missing there: the passage of the specification that governs the change, or the search that shows that there is none; and each test taken away, with the place that tests it now.
27. **Where the report goes, and that the script runs you again without it.** 8 December. **Stays,** one line. The way round the Write tool is in `records.md`.
28. **Hand your lines for the record over in `record.md`; do not edit the record.** 19 September: 28 of 28 pairs of rungs collided in FACTS. **Stays.**
29. **New rows are `NEW-<rung>-n`; check each line, add none.** Climb batch 26: six rows refused for their length. **Stays.**
30. **Before you call a row CONTESTED, read the rules that might settle it; before a claim gets wider, look for a row that holds the case.** Climb batch 36b: R-1150, R-1151, R-579. Nowhere in the skill. **Belongs into the skill:** `records.md`, "Writing to the record".
31. **A repaired finding of the class check leaves `known.tsv` in the same commit.** 25 December. The `README.md` of `link-check` says it. **Goes.**
32. **The section "Revival change".** 8 October; the writer after the landing builds on it. **Stays.**
33. **`stopped`, and a short result.** The script's form. **Stays.**
34. **When a judge sends you back.** **Stays.**

## A change that the worker works out (`rung-new.md`)

35. **The goal, and its test first, with the line `Expected failure:`.** 28 September to 19 December, his words among them, "cargo cult" too. `tests-writing.md`, "The order", has every sentence of it. **Goes.**
36. **Where the change belongs: the maps, the library's own way, the ways not taken.** 19 and 29 September. `records.md`, "The places of a feature"; `library.md`, "Designing a change"; `SKILL.md` on the way not taken. **Goes.** The skill does not say in so many words to look for the same fault elsewhere. The study of the ledger found that this sentence has helped little since September, so I would not add it.
37. **Who else calls what you change: try one program for each kind of caller.** Climb batch 45: a question of the checker was asked at some fifteen places and widened for one, and compiled programs ran the wrong function without a word. The skill speaks of callers only for renaming. **Belongs into the skill:** `tests-writing.md`. It is the seed of the third constraint of the ledger study, the list of all forms.
38. **As small as its goal needs.** Since batch 1, and his criteria of 17 December. The skill says it of the specification's text alone. **Belongs into the skill:** `SKILL.md`, "While you change the tree".
39. **Mend the open rows whose fault lies in your files.** 24 November, his order; here since 28 December. `records.md`, "The gap ledger". **Goes,** once review-queue item 727 is settled, which also decides who hands the rows over.
40. **Your own tests, no whole suite, no demos.** 22 December, his word. `tests-running.md`, "When to run a whole suite". **Goes.**
41. **The checker count and the distance: when, and against which values.** Climb batches 25 and 26; "wasting resources on remeasuring" (28 September). `compiler.md` and `library.md` say when. **Goes,** but `compiler.md` lacks two half-sentences: the values before are the last landed gate's, and which edits move neither number.
42. **A program that passes compiled now joins the list of the gate's step 7.** 24 November, his decision that each program gives its own verdict. The gate tries only programs that changed, so an old one joins only if the rung thinks of it. In the skill nowhere, only in that tool's `README.md`. **Belongs into the skill:** `compiler.md`, "Testing an edit here".
43. **The class check.** 25 December. `compiler.md`, the same section. **Goes.**
44. **Run `fortress typecheck` on a walk test that asserts what the checker also judges.** Climb batch 36: a test called a set of overloads valid that the rules refuse. Nowhere in the skill. **Belongs into the skill:** `tests-writing.md`. The command needs a condition that the role files leave out (contradiction D).
45. **Look for other declarations of a name that you add.** Since batch 1; I found no fault behind it. **Belongs into the skill?** `library.md`, if at all. A search of the skeptics' reports for a find of this kind would settle it. If there is none, it goes.
46. **Each defect that you meet leaves a test.** `tests-writing.md`, "How a defect is recorded". **Goes.**

## A finished patch (`rung-patch.md`)

47. **Do not design it again, do not search it for faults.** 23 December, his word. **Stays.**
48. **The open rows of the patch's files are not yours.** 28 December, our wording. **Goes** as it is worded (contradiction B). It could come back in the full form in which a role may ask for less than the skill: the rule named, the reason given, and a check that the section says what became of each row.
49. **The test's patch first, alone; if other patches lie there already, see it fail on the base build.** Climb batch 44b. **Stays,** one line. The way to do it is in `worktrees.md`.
50. **What to do when a hunk does not fit.** **Stays.**
51. **Search the gated programs that hold the construct.** Climb batch 44b: the gate's two red lines were two of 32 programs that nobody had run, three and a half hours. `tests-running.md` names this search. **Goes.**
52. **Run nothing that the probe ran.** `SKILL.md`: "A result that your brief cites ... holds until the code under it changes." **Goes.**

## The skeptic (`skeptic.md`)

53. **Attack, look twice, mend what you find.** 8 October, his idea; the first look from the code, 26 December. **Stays.** This is the role.
54. **First look whether the two files are there.** The script needs the answer. **Stays.**
55. **What an earlier launch of you found.** Climb batch 38b's count lost two upheld repairs so. **Stays.**
56. **Build once if the tree was copied afresh.** `worktrees.md`. **Goes.**
57. **The briefing's slice, then the diff without the reports.** **Stays.**
58. **Is it the smallest change, and does it slow anything?** The curator's criteria, as 38. **Belongs into the skill.** The skeptic then holds the change against the same text.
59. **Is it right: programs of your own, on both paths, old code beside new, at one thread and at four.** Both paths and the threads are in the skill (`SKILL.md`, P-209; `tests-writing.md`, "What runs in parallel"). One rule is not: after a change of walk, run the `compiler_tests/` programs of its mechanism under walk too. Climb batch 38b: a fix of walk turned a right answer wrong, and walk's own suite has no such test. **Belongs into the skill:** `interpreter.md`. The worker needs it before the skeptic does.
60. **Did the test come first?** `tests-writing.md`. **Goes;** the question itself is a line of the role.
61. **Does each test say what the specification says?** As 44. **Belongs into the skill.**
62. **Is it complete: other places, types, callers?** As 37. **Belongs into the skill.**
63. **Has a loud failure become a quiet value?** Since batch 1. The skill says it nowhere, and it is the sharpest question of the list: at rung V of climb batch 45 it found that a repair had turned a crash into a wrong answer. **Belongs into the skill:** `SKILL.md`, "While you change the tree".
64. **Is the record true?** **Stays.**
65. **The times of the checker stand; measure nothing again.** 25 December. The skill asks the reviewer for the opposite. **Belongs into the skill,** as one rule (contradiction C).
66. **For a patch: nothing in the branch that is unexplained.** **Stays.**
67. **Never read the worker's transcript whole; the tool that lists its steps.** **Stays.**
68. **How a finding is mended, and what a trim is.** 8 October. **Stays.** How a test comes first is the skill's.
69. **Contested, refused, left for the gather.** **Stays:** the script acts on these words.
70. **What `SKEPTIC.md` holds.** **Stays.**

## Where prompt and skill contradict each other

- **A. Who decides (3).** The role: where the sources leave one answer, take it. The skill: the curator settles every conflict. A worker outside a batch asks what one inside it may settle. Which one is his can be read from his messages of 26 September to 20 December.
- **B. Open rows of a patch's files (48).** The role: not yours. The skill, by his order: whoever edits the file mends them or says why not. All nine rungs of climb batch 46 were patches. A role may ask for less, if it names the rule and the reason and says who does the work instead (`../REPORT.md`, "The layers"). This one says only the last, "your section says what became of them", and nothing checks that the section does. So as it stands it takes the duty away, and nobody has it.
- **C. The checker's time (65).** The skill: a reviewer runs the count again on both trees, since "the curator wants its numbers seen by somebody other than its author". The role: do not. His word behind the skill's sentence is of 14 October; the role's sentence is ours, of 25 December.
- **D. `fortress typecheck` on a walk test (44).** The role gives the command as it is. By `interpreter.md` it then checks against the compiler's old library, which says nothing about a walk program. It needs `FORTRESS_LIBRARY=one`.
- **E. Facts (28).** The skill has a finding handed over under "For FACTS" in the report, the role in a file `record.md`. The content is the same. The role should say only the place.

## What the rewrite of 23 December dropped, and nothing holds now

Of the old text for the worker and the skeptic, this is left after the comparison:
- **"The decision's rule stated neither narrower nor broader than the decision states it."** The skeptic's check of the diff against each decision. I would bring it back, in the skill: the study of 25 December found that his word gets lost on the way into the texts by which the work runs.
- **"A silent specification is a reason to think harder, not to stop."** `exploring.md` says what to do then, and not that one goes on.
- **"Count the other sites in its file and give the number."** The question is still there, the number is not. By 36, it had helped little.

Two more went on purpose. The search of the specification for the numbers of closed rows is without object since 24 December, when these numbers left the text. The five lines on origins at the head of a report became an ordinary paragraph.

## What would be left: rung V of climb batch 45

**What it got:** a message of 18.5K characters, of it 10.6K on the batch and its 13 rungs and 3.8K on its own section; the three role files, 13K then; and 51K printed by its briefing. Its section named the cause and the repair of each of five faults, "read and not tried", the four methods to change, the two files, and the test cases.

**How that turned out** (`explorations/compile-ladder/rung-void-and-lone-pair-parameters/`):
- Four of the five causes were right. The fifth was wrong, in the ledger row too. The worker found the real one, in a file that the section did not name, and said so.
- The skeptic had to go beyond the named files as well, for the wrong answer of paragraph 63.
- Two more faults lay in the same methods and were mended, though no section asked for it.

So the detail saved some search in four cases and pointed to the wrong place in one, and the list of files was too short twice. This is one rung, and shows no more than that.

**The brief, by this list** (1.6K characters):

> **Rung V: a parameter of type `()`, or one that is a single pair.**
>
> *Goal.* Compiled, a program gives the answer that walk gives, or both refuse it. Today valid programs die where a parameter's type is `()`, where an object or a method holds one pair, where a tuple holds a `throw`, and where a closure captures an array with its size. The rows: R-1706, R-1709, R-1055, R-1710, R-1707, R-1720. Each has its expected failure in the suite.
>
> *Why now.* Batch 45 cleans up the compiled path before numbers are stored unboxed. That work has to start from right answers.
>
> *What is decided.* A declaration's one parameter of a tuple type is passed as its elements, and `()` as nothing (F-378). No new structure in this batch (P-205): if a repair needs one, leave it and say so.
>
> *Beside you.* Another session is changing how arguments are evaluated, `NamingCzar`'s signatures, and the getters and setters in `DesugaringVisitor`. If your repair can only be made there, leave that row and say so. Rung U changes what an `if` of two pairs returns. Tell the gather what to try where the two of you meet.
>
> *Open rows in the methods that you will change:* the list that the script made.
>
> *Report to him:* a class file of the one library that changes, and why.
>
> *Hand over:* `REPORT.md` and `record.md` in `explorations/compile-ladder/$SLUG/`, new rows as `NEW-V-1`. Your skeptic reads them there. You edit none of the record's own files, since thirteen rungs would collide there.
>
> *Values:* `BASE`, `BASE_BUILD`, `WORKTREE`, `BRANCH`, `SLUG`.

The way, the methods, the tests, and the look beyond the named rows are then the worker's, with the skill and the record. The planner's guesses at causes are worth keeping, but not here: in the ledger rows, marked as guesses, where the next one also finds them.

**What this example does not show:** whether a worker does as well with it. The first workflow of 17 September had a brief of one line, no skill and no named decisions, and left two defects in eight rungs. The skill holds since then what those paragraphs were written for. A trial would show it: two ordinary rungs of the next batch with this brief, two with today's prompt, and the skeptic's finds counted for each.
