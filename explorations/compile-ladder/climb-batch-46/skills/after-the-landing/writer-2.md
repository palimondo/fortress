All fourteen flags are mended, in two commits that I have not pushed:

- `3fd82b4d99`: the skill
- `518625eb91`: `batch-roles/record.md`

I checked what the new sentences say of the code against `TreeCheck`, `StaticChecker`, `FollowUps`, `Wanted`, `CodeGen` and `judge.py`. The lint's remaining hits are long sentences and phrases such as "the start of the JVM", and I left them. After that lint run I added only "(LEAVES, below)" in `gate.md`.

## `tests-writing.md`

**The search (1).** "Search for the construct, the operator or the function in the test folders of the path that your case is to ask. For walk, that is `git grep -l -F 'asif' -- ProjectFortress/tests`. For the compiled path, name the compiled test folders in its place, as `ProjectFortress/compiler_tests ProjectFortress/one_library_tests`."

"If a file asks that path the same thing already, do not write it again."

**Several refusals (14).** "… so one compiled test can hold several refusals, if its keys check for each message."

**A case under walk alone (2).** "Step 7 of the gate runs the walk tests of its list on the compiled path too, each as a whole (`gate.md`, "The suite on the compiled path"). So a case that runs only under walk turns a listed test red. Put it into a file that is not on that list. The case shows a defect of the compiled path, and is recorded as one ("How a defect is recorded"), but for the one difference that the curator accepts (`SKILL.md`, "How a program runs")."

**The rename (3).** "If the name of the file that takes your case does not tell its family, rename that file with `git mv`."

**A wanted failure (5),** at the end of "A test of the team's that turns red". "If your change makes a program of step 7's list fail on purpose, your report says why. The gate shows the program red, and whoever judges the gate looks for the reason there."

## `gate.md`

**What happens to a listed program (6).** "A listed program that fails gets a red line and leaves the list. One that met a time limit, or has no result, gets a red line and stays, because it has shown nothing about itself. One whose `.fss` file is gone leaves the list. A renamed one is judged under its new name (LEAVES, below)."

The limit of a run now stands beside that of the compile: "with 60 s for each".

**Red (5).** "FAIL: a listed program that failed. The line stays red in the summary, also if a report says that the program was made to fail on purpose;"

**Not red by itself (6).** "LEAVES: a renamed program that failed, and leaves the list. A rename is most often the promotion of an `XXX` walk test, whose repair the compiled path can still lack;"

## `records.md`

**The measurement (7).** "To learn whether a change made a program a little slower, run both builds on one boot, in turn, in several pairs. Let each run do the same step many times, and compare the least time of a step in each. The least step counts, and not the length of the run: other work on the machine can only add to a step, so the least one was disturbed least. Five pairs of 300 steps were enough to show a difference of 8 %. The start of a program is not in this measurement."

**Facts (12).**
- "A fact is a finding about the language or the original tree that holds beyond your task. A measurement can be a fact."
- "Somebody else judges whether the record needs it, and words the entry. The detail stands elsewhere in your report. Here, write only:"
- The second point is now "how far it reaches by your runs (above);". The changed build stands once, in the paragraph above the list.
- Cut, for whoever writes FACTS: that the wording is rewritten afterwards.
- "Otherwise the "For FACTS" item names the entry and says what is true, with the evidence."

## `compiler.md`

**The type of a node (9).** "**From the type check on, whoever makes an expression of the syntax tree gives it its type,** since the code generator builds on it. A factory of `ExprFactory` that takes no type, as `makeBlock(span, exprs)`, leaves the type out."

**A new step (8).** "A new step of the checker is a row in `STAGES` (`compiler/StaticChecker.java`). "The count stage" says what a row names. If the step compares declarations, as the overloading check does, its name goes into `COMPARING` too. Without that, its errors are shown also where they only follow from an earlier one (F-42)."

**The value of an expression (10).** "**Say in what form you want the value of an expression that you compile.** Call `CodeGen.compile(e, wanted)`. `Wanted.at(t)` names the type of the variable, parameter, field or result that takes the value. `Wanted.NOTHING` drops the value, as a statement's. `Wanted.ANY` takes it as it comes. The method converts the value, and returns the form in which it left it on the JVM's stack. Add no cast or conversion after it (F-640)."

**The spelling (11).** "… and `link-check.sh` ("Testing an edit here") would go on judging by the old one."

**The runtime (13).** "A runtime class, in …", and "turns red if a class breaks this, and says which".

**The target (4).** "**The target is that the checker's own work on any program of the suites takes under a second** (P-212). The start of the JVM and the check of the library do not count, so the time of the count stage does not show whether it is met. A gain counts only if it holds on a library that declares many functions of one name, as the one library does."

## `batch-roles/record.md`

Point 8 now begins: "in its opening, once, the batch's base in the words "cut from `<commit>`", since the revival page's script reads it there;". "Once" is there because the script stops if it finds two matches.

## For you to decide

**Step 7 can now hide a real failure.** `judge.py` takes every rename for a promotion. If a worker renames a listed walk test to name its family, as the skill now asks, and the change also breaks it on the compiled path, the line is LEAVES and not red. I would have `judge.py` print LEAVES only where the old name began with `XXX`, and FAIL otherwise. Until then, whoever judges the gate should look at each LEAVES line whose old name has no `XXX`.
---
session 26be3433-7be1-4e59-98e6-62fd3bf2cfdc turns 41 cache writes 45358 reads 1768022 output 15792 labels {'ephemeral_1h_input_tokens': 45344, 'ephemeral_5m_input_tokens': 0}
EXIT=0
