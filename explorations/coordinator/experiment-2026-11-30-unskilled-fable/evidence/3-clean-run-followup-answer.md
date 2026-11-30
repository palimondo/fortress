## Inside each file

**Project map** (10,000 tokens; every agent at start, the human weekly)
- **Organized as:**
  - the goal (150 words);
  - the path to microGPT, one line of 30 words per missing piece: what, state, area;
  - twelve area paragraphs (120 words each);
  - decisions in force, one line of 25 words plus the record's file name;
  - problems that span areas, one line of 25 words;
  - a table from directory to area.
- **Answers:** "What is this for, and how far along is it?" "Which sheet covers the directory I am about to touch?" "Has what I am about to do been ruled out?"
- **Belongs:** only what is true across areas or points elsewhere. Reasons, history, instructions and anything one area owns do not.

**Area sheet** (8,000 tokens; an agent working in that area, at start and when stuck)
- **Organized as:**
  - purpose and boundary (150 words);
  - key files (20 lines);
  - commands to build and test this area alone (15 lines);
  - what must stay true (40 words each);
  - traps, written as "looks right, is not, because" (60 words each);
  - open problems (60 words each);
  - measurements, each a number, a date and the script that produces it.
- **Answers:** "Where is the code that does this?" "How do I test only this?" "What breaks if I change that?" "Is this odd symptom known?"
- **Belongs:** facts about several files of one area that no single place in the code states, each citing a file or test. Single-file facts, individual failing tests and reasons for decisions do not.

**Decision record** (300 words; an agent about to contradict a map line, the human reconsidering)
- **Organized as:** a title that states the decision as a sentence; status and date; the decision (50 words); the reason (100 words); rejected alternatives, one line each; the observable evidence that would reverse it; what it replaces.
- **Answers:** "Why is it done this way?" "May I do it the other way?" "What would reopen this?"
- **Belongs:** choices among alternatives that bind later work. Facts, measurements and choices an agent makes inside one task do not.

**Known-failures file** (no cap; any agent seeing a test fail, and the test runner)
- **Organized as:** one line per failing test, sorted by path, with six fields: test path, stage of failure, cause in 20 words, a shared cause phrase, date, commit last verified. The stages are parse, type check, code generation, run, wrong output and timeout.
- **Answers:** "Is this failure expected, and why?" "Did my change fix or break anything?" "Which failures share a cause?"
- **Belongs:** tests that exist and fail today. A failure without a test gets a test first, and a fixed test loses its line.

**Fortress card** (6,000 tokens; any agent before writing Fortress and at its first type error)
- **Organized as:**
  - how to look things up (10 lines);
  - about 50 mistakes, each "wrong form, right form, test file" in 80 words;
  - library habits, meaning which type or function to reach for (40 words each);
  - a table for typing mathematical operators in plain characters.
- **Answers:** "How would the original team write this?" "Why does this plausible code not type check?"
- **Belongs:** what is true of the language as specified and that the model gets wrong. Bugs in this compiler and tutorial material do not.

**Exemplar index** (400 lines; an agent before writing a construct, and the idiom reviewer)
- **Organized as:** one line per construct and file, sorted by construct: construct, path, line range, 15 words on what it shows.
- **Answers:** "Where did the original team use this?" "What does a good whole program look like?"
- **Belongs:** pointers to original-team code that passes today's type checker. Agent-written code does not.

**Task brief** (500 words; the agent at start, the human when judging the result)
- **Organized as:** the goal in one sentence; the test or measurement that shows it done; sheets to load; what is out of scope; up to five starting pointers; when to stop and report.
- **Answers:** "What am I to change, and how will anyone know I am done?" "What must I not touch?" "When do I give up?"
- **Belongs:** this task only, with no project background.

**Session report** (300 words, in the landing request and not in the tree; the human at landing, the next agent at handover)
- **Organized as:** the outcome in one line; commits; a table of tests that changed state; knowledge edits made and proposed, by destination; what is not done and why; at most two questions for the human.
- **Answers:** "Did it work?" "What must I decide?" "What is left?"
- **Belongs:** the outcome. Findings go to their destinations, and the report only lists where; the story of the investigation is left out.

## The rule for placing one finding

First write the finding as one sentence that could be shown false, naming the files or tests it concerns. Search `knowledge/` and the failures file for those names. If the same thing is already written, write nothing. Then ask, in order:

1. Did your own change make it untrue, as with a bug you fixed? If yes, write nothing; the commit message carries it. If no, go on.
2. Is it a choice among alternatives that binds later work, or evidence against a decision in force? If yes, write a new decision record with status open, naming any record it would replace. If no, go on.
3. Would it be true of any correct implementation of Fortress? If yes, a pointer to original-team code goes in the exemplar index, and anything else goes on the Fortress card with a test as its example. If no, go on.
4. Can a program in the tree pass or fail on it today? If yes, write that test. A failing test gets one line in the failures file; a passing test is the record. If no, go on.
5. Does it concern exactly one source file? If yes, write a comment at that place. If no, go on.
6. Do all the files it concerns fall in one area by the map's table? If yes, it goes in that sheet, in the section its form dictates. If no, it becomes a one-line proposal for the map's cross-area list, in the report.

**When the destination is full:** delete entries whose cited file is gone or whose cited test now passes, then merge entries that cite the same file or test. If it still does not fit, the agent deletes nothing true and lists the finding in the report as unplaced. Two unplaced findings for one file in a week trigger a task to prune or split it.

**When the finding corrects something written:** place the new finding by the rule and delete the wrong entry in the same commit, leaving no trail of the old belief. If the wrong entry is a map line or a decision record, the agent proposes the change in the report instead.

## Six findings walked through

The content of every example below is invented; I have not seen the project.

1. **Compiled code calls the wrong overload when an argument's type is a union.** Questions 1 to 3 are no, since the interpreter gets it right. Question 4 is yes, and the test fails, so it gets a line in the failures file:
   `tests/compiler/OverloadUnion.fss | wrong output | most specific overload not chosen for union-typed argument | overload-specificity | 2026-12-02 | 3f9c2ab`

2. **The model sums a matrix row with a loop and a mutable total.** Question 3 is yes and it is not a pointer, so it goes on the Fortress card:
   "Summing. Wrong: `for j <- 0#n do s += a[i,j] end`; the loop is parallel and the updates race. Right: `SUM[j <- 0#n] a[i,j]`. Test: `tests/card/SumGenerator.fss`."

3. **A dead end: caching subtype answers between library files gives wrong answers.** Question 4 is no, because no program in the tree can fail on a change that was not made. Question 5 is no and question 6 is yes, so it is a trap in the type checker sheet. The sheet was full, and one trap cited a test that now passes, so that trap was deleted. The entry:
   "Looks right, is not: caching subtype answers between library files. A later file can declare a trait that excludes an earlier one, which changes earlier answers. Fourteen files then check wrongly. Evidence: branch `archive/subtype-cache`."

4. **Building the type checker during a full test run exhausts memory, and the container kills one of them silently.** Questions 1 to 5 are no. Question 6 is no, since it spans the build and the test suite, so it is a map proposal:
   "Type checker build plus full test run exceed memory together; one is killed without a message. Run them one at a time."

5. **Of 212 library declarations the port reaches, 31 need a code generator feature nothing else in the port uses.** Question 2 is yes, so it becomes a decision record:
   - **Title:** "Port only the declarations microGPT reaches."
   - **Status:** open, 2026-12-02; would replace the full-library record.
   - **Reason:** 31 declarations block the whole library but not the port.
   - **Would reverse it:** the 31 compile within two weeks.
   
   The count itself is a second finding and goes by question 6 to the port sheet's measurements, with its script.

6. **The run time deadlocked when a parallel loop ran inside an object initializer, and this task fixed it.** Question 1 is yes, so nothing is written. The search had found an open-problem line in the run time sheet and three failures-file lines. All four are deleted in the same commit, and the regression test stays.

## Where I expect the rule to fail

- **Question 3 asks the model to separate the language from this compiler's behaviour, which is exactly the knowledge it lacks.** Compiler bugs will land on the card as language rules. I would watch how many card entries the weekly recheck deletes.
- **Question 4 will be answered "no" too readily, because prose is cheaper than a test.** I would watch the weekly ratio of new sheet entries to new tests.
- **Question 1 discards the pattern behind a fixed bug, and the pattern may recur.** I would watch for failures whose cause phrase matches one deleted earlier.
- **The one-sentence form loses procedures, such as how to diagnose a bytecode verification error.** These will be forced into the sheets' command sections, which will swell. I would watch that section's size.
- **Full sheets invite merging entries into vague ones.** I would watch average words per entry creeping toward the limit.
- **Map proposals and unplaced findings both queue on the human.** I would watch the length of that queue; if it grows for two weeks, the caps or the areas are wrong.