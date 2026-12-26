# Cold read: fortress-repo, 851458d0ff to 67f93112f2

Read as a worker who repairs a defect of the compiled path in a tree of its own, writes its test, and hands over what it found out. Read: `SKILL.md`, and the four parts, whole or in their changed sections and what surrounds them. No code, no record. So where a new sentence below states what the code does, it is my reading of the text: check it.

## Section by section

**tests-writing.md, "Where a test goes, and how it passes".** Moment: my small reproducer has just failed, and I am about to save it as `MyDefect.fss`. Also: a reviewer asks why there are two files on `asif`. I would search first and add my assertion to a file that is there. I would not have done that. I would also rename files, which I would never have done (flag 3). The section is worth its place. Flags 1 to 3 are on it.

**records.md, "What every report holds".** Moment: I write the "For FACTS" item. The new definition ("holds beyond your task") would make me leave out what is true of my patch only. The item itself changes nothing beside "Writing to the record", to which it points.

**records.md, "Timings and citations".** Moment: my repair adds a conversion to a hot path, and I wonder whether the model program got slower. I would run the two builds in turn and compare the least step, and not the mean of one long run. That is new to me and useful. When I owe such a measurement, I cannot tell (flag 7).

**records.md, "Writing to the record".** Moment: a trial build has just answered something, and I am about to rebuild. I would note at once that the build was changed. At the end I would write four short things and not a form, and I would not hold a fact back because I see no use for it. Clear, and a gain.

**gate.md, "The suite on the compiled path".** Moment: I run step 7 alone after a change in `tests/`, or a listed program fails because of my repair. I would no longer name programs that leave, and I would explain a wanted failure in my report. Flags 5 and 6 are on it.

**compiler.md, "Before an edit".** Moment: a desugarer of mine builds a new `Block`, and it compiles. I would look whether the factory took a type. For a new step of the checker I would edit `STAGES` and `COMPARING`. Both are new to me. Flags 8 and 9.

**compiler.md, "What the code generator does".** Moment: I am about to write a `CHECKCAST` after a call of `compile`. I would pass `Wanted.at(t)` instead. For the second bullet: I have changed a mangled name and all is green. I would then edit `LinkCheck.java`, which I would never have found. Flags 10 and 11.

**compiler.md, "The runtime".** Moment: a helper needs a string that `NamingCzar` has, and I am about to import it. I would move the constant to a runtime folder. Good as it stands, but for one word (flag 13).

**compiler.md, "The checker's time".** Moment: I have the profile of my second pass and ask whether to go on. I would like to stop at the target, but I cannot find out whether I am there (flag 4).

## Flags, the weightiest first

1. **tests-writing.md:53 and :56.** "Search the test folders for the construct ..." and "If a file holds the case already, do not write it again."
   The search covers walk's `tests/` and the compiled folders alike. My defect is one of the compiled path. The search finds the family in `tests/`. I add my case there. Then "The order", step 2, sends me through the harness, which runs that file under walk, and it passes. Or the case stands in `tests/` already, I write nothing, and the compiled path has no test of my repair.
   Clearer: "Search the test folders of the path that your case is to ask", and "If a file asks that path the same thing already, do not write it again." If a compiled defect is meant to be tested in `tests/` through step 7, the text has to say that instead, since step 2 of "The order" cannot then show the failure.

2. **tests-writing.md:62.** "Put it into a file that is not on the list, and say in your report that nothing asks the compiled path."
   This pulls against "How a defect is recorded" (:131, :136) and against `one_library_tests/` (:92). Both paths have to give the same answer, so a case that runs only under walk shows a defect of the compiled path. There the text says that such a defect gets an `XXX` test, also one that names a program of `../tests/`. Here a sentence in my report is enough. I would have written the sentence and no test.
   Clearer: "Put it into a file that is not on the list. What the compiled path does wrong there is a defect, and is recorded as one (\"How a defect is recorded\")." Cut "and say in your report that nothing asks the compiled path".
   Also, "the list" has no place here. Its path stands only in `gate.md`.

3. **tests-writing.md:64.** "If a file's name does not tell its family, rename the file with `git mv`."
   It has no limit. The names of the team's `CompiledN` tests tell no family. So I would rename `Compiled10` and its like for one added assertion, with every citation of them in FACTS and the ledger. The sentence also reads as an order for any file that my search shows, not only the one that takes my case. Is that wanted?
   Clearer, if it is the one file: "If the name of the file that takes your case does not tell its family, rename that file".

4. **compiler.md:347.** "The target tells you whether the second pass has done enough, and which program to look at" and "The target asks for no measurement beside those of this section."
   The section measures one thing, the time of the count stage, and the paragraph says that this is not the time meant. So no measurement of the section gives the checker's own work on one program. I would either build a timing of my own over the suites, or write that the target is met without knowing it. The paragraph also gives a second end to the pass: :345 says that I am done if the profile shows nothing to gain.
   Clearer: say which output shows the checker's own time on one program. If none does, cut the last sentence and the claim that the target tells me when I have done enough, and leave: "The curator's target is ... (P-212). It is no check of your change."
   "The second pass" is "that pass" and "one more pass" two paragraphs up. One name is enough.

5. **gate.md:68.** "Whoever judges the gate reads it there, and may clear the line".
   `gate.md:5` says "A red line stays red", with the reason on a `#` line below. "Clear the line" reads as delete it, or as call it green. As the one who runs step 7, I would not know which I may do.
   Clearer: "If a change made it fail on purpose, the report of that change says why. The line stays red, and whoever decides on the landing reads the reason there."
   The duty in this bullet is the change's maker's, who is not reading a list of red lines of the gate. The maker's moment is in `tests-writing.md`, at :62 or "A test of the team's that turns red".

6. **gate.md:59.** "A listed program leaves the list if its `.fss` file is gone, or if it fails. But one that met a time limit, or has no result, has shown nothing about itself. It stays on the list, and its line is red all the same."
   "All the same" suggests that a program that fails and leaves is not red. :68 says that it is. Then the renamed one fails, leaves, and is not red. I had to read it three times, and I might report a real failure as harmless because I had renamed the file, which `tests-writing.md` tells me to do. LEAVES stands in neither of the two lists below.
   Clearer: "A listed program that fails gets a red FAIL line and leaves the list. One that met a time limit or has no result gets a red line and stays, because it has shown nothing." Then move LEAVES to the list "not red by themselves", with its reason. The two limits stand again at :61 (120 s): one place is enough.

7. **records.md:38.** The paragraph on the design.
   - It does not say when I need it. A repair that touches the code generator could cost me five pairs of 300 steps for nothing. Begin with the case: "To learn whether a change made a program a little slower, run both builds ...".
   - "Let each run do the same step many times" follows directly on "A quiet machine or a long run does not do that". Say that the least step is what counts, and not the length.
   - "so the least time holds the least of it": of what? Clearer: "so the least time is the one that other work disturbed least."
   - "The machine was busy, and single times had said the reverse" and the 8 to 9 % are the story of one measurement, with no source named. Keep "five pairs of 300 steps were enough to show 8 %", with its source, or cut.
   - "The benchmark suite has no design yet: that one is to be made with the curator." No text that I read says what the benchmark suite is, and I would do nothing because of it. Cut.

8. **compiler.md:65.** "If it compares declarations ..., its name goes into `COMPARING` too. Otherwise its errors are shown also where they only follow from an earlier one".
   "Otherwise" reads two ways: if the step does not compare declarations, or if I leave its name out. Clearer: "Without that, its errors are shown also where ...".
   "With the earlier steps that it needs" is one list here. "The count stage" (:329) has two: those that must have ended, and those that must have found no error. I would fill in one. Clearer: "`STAGES` ... ; \"The count stage\" says what a row names."
   "The compiled check" is a new name for the checker.

9. **compiler.md:63.** "A phase that makes a node of the syntax tree gives it its type".
   Several phases that make nodes run before the type check, the parser and two desugarings among them, and have no type to give. As written, I would try to give one there. If the later phases are meant: "A phase after the type check that makes a node ...".
   "Leaves it out": say "leaves the type out".

10. **compiler.md:245.** "or `Wanted.ANY`" has no meaning beside it, while the other two have one. I would take it whenever I am unsure, and then add the cast that the bullet forbids. "Answers what it left" is not clear: it returns what, left where? And "Whoever has an expression compiled says ..." is hard to parse.
    Clearer: "**Say in what form you want the value of an expression that you compile.** ... `Wanted.ANY` if you take the value as it comes. The method converts the value, and returns the form that it left on the JVM's stack. Add no cast or conversion after it (F-640)."

11. **compiler.md:246.** "The gate's class check". `gate.md` names no such check. What it has is the comparison of both libraries "class file by class file", and I took that for it. The tool is called `link-check.sh` at :321. Clearer: "or `link-check.sh` goes on judging by the old spelling."

12. **records.md:121 to :129.**
    - "What stands in your report or in the code, they find there. So write what nobody can find afterwards": this item is itself in my report, and the list then asks for the section of the report. Clearer: "Your detail stands elsewhere in the report. Here, write only:".
    - :129, "Otherwise your report names the entry": under which item? If I established no new fact, I would write "none" there, and the wrong entry would stand somewhere in the text. Clearer: "Otherwise the \"For FACTS\" item names the entry".
    - That the wording is rewritten afterwards stands three times (:116, :120, :121). Cut it at :120. The changed build stands twice (:116, :123). Cut it in one of the two.
    - :11, "a measurement of them included": "them" stands far from its nouns. Clearer: "A measurement can be a fact."

13. **compiler.md:253.** "A class of the run time" under the heading "The runtime". Everywhere else "the runtime" is the code and "at run time" is the moment. Write "A runtime class". "If a class names one" follows "one of these folders": write "if a class breaks this".

14. **tests-writing.md:60.** "if its key names each". A key such as `compile_err_contains` holds one text, so I would search for how one key names several refusals. Clearer: "if its keys check for each message".

## The lint

12 hits, all of register, none of an error.

- `so_open`: tests-writing.md:51, :60, :62, :211; records.md:121; compiler.md:245.
- `long25`: tests-writing.md:64 (29 words), records.md:128 (30), compiler.md:63 (28), compiler.md:253 (28).
- `noun_of`: records.md:11, compiler.md:347.
