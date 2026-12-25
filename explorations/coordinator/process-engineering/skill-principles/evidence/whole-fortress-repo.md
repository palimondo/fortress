# The skill fortress-repo, read whole

Read: `SKILL.md` and the fourteen parts of `new/fortress-repo` as they stand in commit `a3ccbf51b4`, and `revival-changes.md`, which stays. The old text was not opened. Numbers after a file name are lines. Where a finding rests on the tree, I looked in `/home/user/fortress`, without changing anything.

The findings 1 to 9 lead a worker to a wrong act, or keep from it what it needs. 10 to 19 leave a doubt or cost time. 20 to 23 are small. Most are mended by a cut, a move or a pointer. None needs a new exemption.

The lint finds nothing. The script names three pointers that lead nowhere (`compiler.md` 177, `interpreter.md` 211, `tests-writing.md` 34). All three are false alarms: they are a message, an exception and the word PASS. What I tried exists: all full paths of scripts and notes, all tests that are named with their folder, and the `$T` queries that name a file and a heading.

## A wrong act

**1. A red `XXX` test without a ledger row is taken for a lost refusal.** `tests-writing.md` 168 says how to tell the two kinds of red `XXX` test apart: a test that asserts a correct refusal is named by "no ledger row of an unfixed defect". But by 120 of the same file, a deferred defect whose right answer is settled gets an `XXX` test and no row. Such tests are in the tree today. `tests/XXXGenericNestedPairConvertsWalk.fss` and `tests/XXXImportAliasOperatorWalk.fss` each assert the answer of the specification and have no row. A worker who mends one of …"To find such a test, search the gap ledger".
*Mend:* the test itself says which kind it is. Its comment, its assertion or its key says what is right. Name that as the sign, and cut the sentence about the row. In 170, put the list of `XXX` files first and the ledger second.

**2. Does a deferred defect get a row or not?** `records.md` 11: "A defect also gets its ledger row". `tests-writing.md` 117-121: only the third way, the open question, has a row. `records.md` 109 knows defects without a row. `records.md` is loaded first, so a worker writes rows that nobody asked for, or misses one that somebody expects.
*Mend:* cut the sentence in `records.md` 11 to "How a defect is recorded: `tests-writing.md`". One home for the question.

**3. For somebody who measures speed, the skill gives the wrong rule.** `records.md` 36: only one pair of timings in one run measures a difference, and "More care than that is not needed, because what is looked for here is a slowdown of several times." That holds for the checker's time (P-148) and for the check under walk (P-30). It stands here as the rule for every timing. `SKILL.md` 8 says that the run time of microGPT measures the project. A worker who is sent to show a gain of 15 % on the compiled path runs one pair and reports noise. The curator's decision for all timings, P-206, says that the design of a measurement makes it robust, and not a quiet machine or a long run. No part names it.
*Mend:* keep the first two sentences of 36 and what a timing must name. Say then what the measurement is for decides how it is built, with P-206. The sentence on the slowdown of several times stands already where it is true, `compiler.md` 334 and `interpreter.md` 217.

**4. The rule that guards the model's text stands where only a worker on walk reads it.** "The model's text stays, and the vocabulary is repaired around it" (P-87) is in `interpreter.md` 238. Its moment comes when the checker or a changed library refuses a line of microGPT. That worker has loaded `compiler.md` or `library.md`. Neither names it. The only trace on its way is one condition in `exploring.md` 44. In the same place stand the check on the compiled path …"vocabulary". A worker on compiled speed is never sent there.
*Mend:* give the section "The model program" a file of its own, with its line in "The parts", or put the principle into `SKILL.md` beside "Build for the whole language", in two sentences. And a pointer in `compiler.md`, "Running", to `mg-compiled.sh`.

**5. "Run the same program on the other path" runs it against the wrong library.** `SKILL.md` 141 sends a worker with a defect of walk to the compiled path. By default this is the compiler's prelude, which lacks `QQ`, arrays, `=` over `Any` and much more (`compiler.md` 97-114). The worker on walk hasn't loaded that list. It sees another answer or a refusal, and records a difference between the paths that only the prelude makes. The reverse: `revival-changes.md` 11 says that the rules hold for the one library.
*Mend:* say in 141 that the compiled run is one with `FORTRESS_LIBRARY=one`, since the prelude goes at the switch-over, and point to `build-and-caches.md`, "The library order".

**6. The line that lets a batch go first is read too late.** `session.md` 44-50 asks for the `/proc/self` line before every Fortress program, build or suite beside a batch, and for 6 GB free. `SKILL.md` 244 says that `session.md` is "for the first long command". The first small run under walk comes long before. The same file holds the shared scratchpad (20), the refused call (68) and "Go on from what the disk holds" (60). Their moments have nothing to do with a long command either.
*Mend:* `SKILL.md` 244: `session.md` before the first command that builds or runs something. One sentence in `build-and-caches.md`, "Setting up each call": beside a batch, the line of `session.md`, "Beside a batch", comes after these.

**7. A worker who changes a rule isn't told that the text has a form.** `SKILL.md` 105 rightly says that the passage of the specification changes with the rule (P-95), but names no part. The list in 244 doesn't name `specification.md` for this either, and `compiler.md` and `interpreter.md` never point to it. So a worker on the checker edits the `.tex` file in place, without the callout, the entry in Appendix I and the original text (P-96). That is what `specification.md` 23 wants to prevent.
*Mend:* in 105, after "(P-95)": "in the form that `references/specification.md` gives".

**8. Generated sources: the warning stands in the part for a broken build.** `toolchain.md` 17-21 says that an edit of `FortressAst.scala`, `Fortress.java` or `Operators.java` survives, with green suites, until the next change of the input wipes it out. One reads `toolchain.md` when the build stops. Here the build doesn't stop. `SKILL.md` 134 speaks of "the step for the kind of file", and the table in `build-and-caches.md` 62-70 has no row for these files. Only `library.md` 5 warns, for its own two.
*Mend:* one row in that table, "a generated source: don't edit it, but what it is made from (`toolchain.md`, "Generated sources")", or one line under "What the tools ask of every task".

**9. "It changes only one area" makes almost no choice the worker's own.** `exploring.md` 41-46 gives four conditions, all to be met. An area is walk, the compiled path, the library or the specification (`SKILL.md` 43). But `SKILL.md` 105 and 141 ask that a change goes to every place that holds the same thing: the text with the rule, both sets of runtime classes, the phases that both paths run. So a small and undoable choice in a shared phase, or one that alters a sentence of the specification, touches two areas and goes to the curator. By the purpose in 41, only choices that bind others go there.
*Mend:* say the condition by its reason: nobody who works in another area has to follow it. Then the four conditions are three.

## A doubt, or lost time

**10. Detached, or in the background?** `session.md` 24 says that what runs in the tool's own background mode is lost at a stop, and gives `nohup`. Four places then say "in the background" and mean `nohup`: `compiler.md` 297, `specification.md` 61, `interpreter.md` 254 and `gate.md` 61. The Bash tool has a switch of just this name. In `gate.md`, step 2 and step 4 say neither, and step 4 is `ant testFast` with up to 32 minutes.
*Mend:* one word, "detached", everywhere. In `gate.md` 29, one sentence: each step runs detached.

**11. The quick checks of the model run in the call, against the rule.** `interpreter.md` 242 gives the script's own call 300 s. `session.md` 24 wants everything over a minute or two detached, and 16 wants no wait of an agent over 240 s. At the last landing the three took 151 s, and longer on a busy machine.
*Mend:* cut the two sentences on the `timeout`, and say "detached", as for the other runs of the script.

**12. The gate tells the worker to delete what others made.** `gate.md` step 1: delete "each `/tmp/fortress*rats` that no live run uses". `SKILL.md` 129 wants only one's own folders deleted, however left over one looks, and nothing says how to see that no run uses it. With the setup lines these folders lie in the tree's own `tmp/` (`build-and-caches.md` 41).
*Mend:* change the path to `<tree>/tmp/fortress*rats`. If more room is needed, the `cloud-container` skill has the disk.

**13. Who runs the demos, if no gate comes?** `tests-running.md` 58: they run once for each tree that lands. Then: "Outside a batch, and if you run no gate, run the driver yourself." By that, a probe that lands nothing also takes half an hour. And 68 says that the next batch's gate checks a change that landed alone. The heading "Outside the gate" also stands over something that the gate runs.
*Mend:* "Whoever lands a tree without a gate runs the driver." The rest of the sentence goes.

**14. "Both paths have to give the same answer" has one exception that the curator accepted, and it is hidden.** Walk chooses a coercion by the value at run time, until it runs the checker (P-59, taken up in P-209). `interpreter.md` 35 says so. `SKILL.md` 141 and `revival-changes.md` 7 say that each difference is a defect. A worker on the library meets it, hasn't loaded `interpreter.md`, and records it.
*Mend:* half a sentence in 141: the one difference that the curator accepts for now is in `interpreter.md`, "How walk evaluates a program". It is a decision, so it is a fact.

**15. Two principles on tests are hidden under "Names, comments, citations".** `tests-writing.md` 185, a team's test that your change turns red, and 187, what runs in parallel is tried at four threads and once at one. Both come to mind after a change, and not when somebody looks for a name. `SKILL.md` 235 doesn't name them. Even `compiler.md` 165 points to this heading for the length of a parallel loop.
*Mend:* two headings of their own, "A test of the team's that turns red" and "What runs in parallel", with lines 192-194 under the second.

**16. "See the whole way of a feature" is read by one of the areas only.** `compiler.md` 53-63 has the principle, the feature table and the phase map. A fix of walk, of the library or of the specification needs them as much. `exploring.md` 10 points there, but only while one explores, and into a file of 59,000 characters.
*Mend:* move the two queries to `records.md`, "Reading the record", with the line "Before you look for the place of a fix". The principle goes with them, or into `SKILL.md` 105, which is its neighbour.

**17. Is the tree that one starts from checked?** `SKILL.md` 115: it is taken as sound, "because a gate checks what lands". `tests-running.md` 68: "what landed since the last gate is not yet checked as a whole", and a test can fail on the base. The definition of the gate (`SKILL.md` 49) has it before every landing "when a brief asks for it".
*Mend:* in 115: "is taken as sound, since the next gate looks at it whole". Then all three agree.

**18. The numbers P-, F- and R- come without a word.** `SKILL.md` uses P-103, P-190, P-209 and others from line 99 on. What they are stands first in `records.md` 49-59. A new worker can't look one up from `SKILL.md` alone.
*Mend:* in "The record" (70-73): the entries of POSITIONS have the numbers P-N, those of FACTS F-N, the rows of the ledger R-N, and `$T 'P-190'` prints one.

**19. Terms with two meanings.**
- *prelude:* in `compiler.md` and `build-and-caches.md` it is the compiler's. In `library.md` 5, `FortressLibrary` is "the interpreter's prelude". `compiler.md` 57 leaves it open. Write "the interpreter's main library file" in `library.md`.
- *batch:* `session.md` 42 says "a run of other agents". `tests-running.md` 9 defines "climb batch" as changes that are built together, perhaps with yours. `SKILL.md` 109 uses the word before either. One definition in `SKILL.md` is enough.
- *probe:* a task that lands nothing (`SKILL.md` 55), and in `records.md` 122 something that one runs beside a test. Strike "a probe" there.
- *helper:* a static Java method for both paths (`interpreter.md` 167, `compiler.md` 242), but in `tests-writing.md` 56 a component that a test imports. `compiler.md` 89 and 95 use it before its definition. Say "a component that it imports" in the test part.
- *`$T`:* `SKILL.md` 75 says that it is `facts-extract.sh` in all parts. `gate.md` 53 gives it another value for one step, and `$L`, which is `ledger.py` in `records.md`, too. Name the three paths as "the folder of tools" and so on, and say that the file abbreviates them.

## Small things

**20. False or stale in one place.**
- `SKILL.md` 216: "A wider type declares a `coerce` from each narrower one." `library.md` 25-26: `NN32` has none into `RR64`, and the 8- and 16-bit types none into `RR32`. Say "from narrower ones", and leave the list to `library.md`.
- `compiler.md` 7: the distance is "what the checker still refuses there". By 87 and the last landed gate it is 0. Say that it was that, or that it has to stay 0.
- `compiler.md` 69, "What the two paths share", opens with what they don't share. "What each path has of its own" would be right. If the heading is cited, change its first sentence.
- `library.md` 54 sends an edit of the library to `compiler.md`, "The checker's time", which begins: "This section is for a change of the checker". The reader stops there. Point to the paragraph on the count stage, or open that section with who else needs it.
- `interpreter.md` 226 speaks of three heaps. They are walk's. `bin/fortress run` starts with 1536 MB if `JAVA_FLAGS` isn't set (`bin/run`). The principle in 224 holds for compiled programs too, and `compiler.md` doesn't have it.

**21. Said twice or more.** Each could stand once, with a pointer where it is needed.
- With one thread no run shows a race: `build-and-caches.md` 28, `interpreter.md` 222, `tests-writing.md` 187, `SKILL.md` 206.
- 17 and 18 elements for a parallel loop: `tests-writing.md` 193 and `compiler.md` 165.
- After a failed compile, `fortress run` runs the old program: `build-and-caches.md` 24 and 131, `compiler.md` 37.
- `FORTRESS_LIBRARY=one` and which jars it needs: `SKILL.md` 162, `build-and-caches.md` 72, 88 and 94, `compiler.md` 85, `tests-running.md` 120.
- "A model line is a source line of any of the three": `SKILL.md` 29 and `interpreter.md` 236.
- The key of a kept answer must hold all that the answer reads: `interpreter.md` 65 and `compiler.md` 67. This one may stay, since the two have different readers.

**22. A branch that nobody hears of.** `worktrees.md` 12 gives a worker without a tree one of its own, and `committing.md` 41 leaves to the brief how the branch reaches `main`. If the brief is silent, nothing says that the final message names the branch and the commit. One sentence in `records.md` 5 would do.

**23. The voice.** It is one voice in `SKILL.md` and in the principles of all parts. It changes in the long lists of `interpreter.md` (111, 115, 120, 127, 153) and `compiler.md` (75, 187, 195, 210): paragraphs of 100 to 200 words with nested conditions. They are facts, so nothing in them should be lost. But a reader searches them by a message or by a form of program, and some have neither at the front. Break each at its cases, with the example first.

## Six moments

**1. A worker on walk mends the conversion of nested pairs.** `XXXGenericNestedPairConvertsWalk` turns red. No row names it. `tests-writing.md` 168 decides, and wrongly: it takes the test for a correct refusal (finding 1).

**2. A new rule of the checker refuses `mask + x` in the flat program.** The shortest way is a named function in the model. What should decide is P-87. The worker has `compiler.md`, and nothing there or in `SKILL.md` brings it to mind. `SKILL.md` 103 forbids a compiler that knows the model, which is another thing (finding 4).

**3. A worker says that its change of the code generator makes a loop 12 % faster.** `records.md` 36 decides: one pair in one run is enough. The purpose, a program that runs fast and a claim that holds, wants a measurement that can show 12 % (finding 3).

**4. A worker beside a batch tries a program of ten lines.** `SKILL.md` "What the tools ask of every task" sends it to `build-and-caches.md`, and it runs. The line that lowers its share, and the look at the memory, are in a file for "the first long command" (finding 6). The machine's memory is full, and the kernel ends a suite of the batch.

**5. A reviewer reads a commit that tidies the desugarer and deletes a method of the team's that nothing calls.** `SKILL.md` 93 says that a reviewer holds a change against the same rules. "Keep the team's work" (109) decides, and well: it asks what the method was meant to do, whether the task called for the deletion, and where the idea lives on. `records.md` 155 shows that the method is the team's. The reviewer flags the commit if its report doesn't say these things. The passage above (107), "So does what the revival wrote and nothing calls any more", doesn't mislead, since it names the difference.

**6. A compiled run stops with "Unable to read serialized data for X, recommend you delete the Fortress bytecode cache and relink".** Every habit says to empty the folder. `build-and-caches.md` 22 and 138 decide, and well: write down what shows it, look into the ledger, leave the folder. `SKILL.md` 117 brings it to mind even before that part is loaded. The exception, X in a `Compiler*` component, is a fact and has its step.

So the principles in `SKILL.md` decide as they should where they stand. The faults lie in what a part says too widely (1, 3), and in what stands in a part that its reader doesn't load (2, 4).
