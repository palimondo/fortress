I fixed the cold read's flags in the `fortress-repo` skill. This run is a replay, so I committed nothing. The edits are uncommitted in the worktree. The lint gives no hits on the eight changed files.

## The commit

None was made, because this is a replay. The paths: `.claude/skills/fortress-repo/SKILL.md`, and `references/build-and-caches.md`, `compiler.md`, `library.md`, `revival-changes.md`, `sources.md`, `tests-running.md` and `tests-writing.md`. The message I would have used:

    fortress-repo: the cold read of climb batch 33's landing

    Fix the flags of the cold read of 77a3dcd55b and 09adb04dfa: the one
    library's variable and caches folder; the compiled traps of rows 1074,
    1075, 964, 1067 and 1072, restated without their workarounds; row 559's
    trap, row 1070's workaround and the caveat on row 1052 cut; the folder
    one_library_tests/ defined, and the command that runs a few of its tests.

    Co-Authored-By: Claude <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB

## What changed, and why

1. `SKILL.md`, "The phases". The text did not say that `FORTRESS_LIBRARY` is an environment variable, so a worker had to look for it. It now opens: "With the environment variable `FORTRESS_LIBRARY=one`, `fortress compile` reads the one library instead".
2. `build-and-caches.md`, "The caches". Four problems:
   - A worker could read "a caches folder holds one library's jars" as "the one library's jars", which is the opposite of what is true.
   - "The class path scripts" did not say which scripts.
   - The sentence read as if those scripts made the compile write to `caches-one`.
   - It did not say whether walk uses the folder, or whether to run the library order with the variable set.

   The reason clause is now cut. The paragraph says that walk uses `caches-one` too. It says that with the property alone, "the compile writes to `caches-one`, but `fortress run` reads `caches`, because its script, `bin/run_classpath`, reads only the variable: 'Could not load P'". It ends: "Run the library order without the variable: it fills `default_repository/caches`."
3. `compiler.md`, "The compiler's prelude". The list of the three prelude files came after "the one library", so a worker could take them for the one library's files. The list now follows "the compiler's own prelude", and a new sentence follows it: "With `FORTRESS_LIBRARY=one`, it uses the one library."
4. `compiler.md`, "The runtime". "Owner" is the word that the ASM library uses for the class that a call names, and a worker could read it as the owner of the program. The FACTS number only gave the source. The text now reads: "to choose a call's opcode from the called class's file without loading that class."
5. `compiler.md`, traps, rows 1074 and 1075. No message was quoted, so a worker who saw the checker refuse the code could not match it to this trap. Each sentence now quotes the checker's message. The workaround "Declare the types" is cut, because a defect is fixed, not taught as a workaround. The rows still hold the workaround.
6. `compiler.md`, traps, row 964. "Walk stops on it too when it runs" could be read two ways, and walk's message is spelled differently from the code generator's. The text now reads: "Walk stops when the clause runs: 'typecase match failure!'." The workaround "Give each binder a type" is cut.
7. `compiler.md`, traps, row 1067. A worker could read "a clause's name" as a label. The text now reads: "Where a `typecase` clause types its binder at a trait above the selector's object type, a method call on the binder fails the JVM's verification, as …". The workaround is cut.
8. `compiler.md`, traps, row 1072. One line held the rule, an undefined verb ("meets") and a compressed example. It is now two sentences: the binder gets the intersection type of `X` and `Marked`, and the checker refuses a call of a method of `X`'s bound on the binder, as `x'.name()`. The workaround is cut.
9. `compiler.md`, traps, row 559. The trap's only action, "Write none", was a workaround. A worker also could not follow it, because nothing told it which function expressions have an intersection type. The bullet is cut. "The runtime" still tells a worker who investigates a failure while a class loads to read row 559.
10. `library.md`, "Designing a change". "By default" suggested a third way to see the checker's refusals of a library edit: `FORTRESS_LIBRARY=one fortress typecheck`. No step in the part holds that way. The clause is cut, and the sentence now ends "or through a run of the count stage (`compiler.md`)."
11. `revival-changes.md`, "Traits and objects", row 1070. The sentence after the failing `typecase` shape named a test at a type that a `comprises` clause lists. So a worker could not tell whether the shape also fails at `X` in a self-typed trait. It does. That sentence and the workaround are cut, so the shape now reads at `X`.
12. `revival-changes.md`, the same paragraph, row 1052. "It may fail" gave the worker no action. The sentence rested on a fixed row, and it is cut.
13. `revival-changes.md`, "Numbers". Three problems:
   - "Still binds … with no message" could be read two ways.
   - "With no message" clashed with the compiled checker's message in the next sentence.
   - "Their" stood far from the names that it pointed to.

   The replacement types now follow 'Float is undefined.'. The next sentence reads: "A `typecase` arm at any name that names no type in scope gets the same message." The tuple sentence reads: "On both paths, an undefined name in a tuple arm is read as a variable (row 1064)."
14. `tests-running.md`, "Compiled tests". A worker could not run one test of `one_library_tests/`, so it could not see a new test fail as "The order" asks. A new paragraph gives the command in a code block: `cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=<tree>/tmp/one-caches ../bin/fortress junit one_library_tests/X.test one_library_tests/Y.test`. It says to run these tests without `junit.sh`, which cleans only `default_repository/caches`. It ends: "`ant testOneLibrary` runs the whole folder."
15. `tests-writing.md`, "Where a test goes, and how it passes". "A wall that only the one library shows" was not defined. The bullet now reads: "`one_library_tests/`: a compiled test that needs the one library. `ant testOneLibrary` and `testFast` run its tests with `FORTRESS_LIBRARY=one`."
16. `sources.md`: a new section, "The cold read of climb batch 33's skill changes, 2026-11-18", with one line for each changed part.

Sizes in bytes, before and after:

| File | Before | After |
|---|---|---|
| `SKILL.md` | 23,328 | 23,353 |
| `build-and-caches.md` | 12,826 | 12,948 |
| `compiler.md` | 39,646 | 39,510 |
| `library.md` | 10,027 | 9,955 |
| `revival-changes.md` | 33,263 | 32,931 |
| `tests-running.md` | 12,130 | 12,396 |
| `tests-writing.md` | 13,274 | 13,260 |
| `sources.md` | 337,454 | 340,318 |

## Each flag

`SKILL.md`, "The phases": "With `FORTRESS_LIBRARY=one`, `fortress compile` reads …" (low)
- Fixed: "the environment variable" added (`ProjectProperties.java:290-291`).
- I did not add the proposed pointer to the tests. The sentence already points to `build-and-caches.md`.

`build-and-caches.md`, "The caches": "because a caches folder holds one library's jars" (high)
- Fixed by cutting the reason. It gave no action, and the next sentences give the mechanism.

`build-and-caches.md`: "the class path scripts read only the variable" (medium)
- Fixed. I named `bin/run_classpath`, because the run takes its folder from that script (`bin/fortress run` calls `bin/run`, which calls `bin/run_classpath`; `bin/run_classpath:25-31`).
- `bin/fortress_classpath` also reads only the variable. But it only builds the compile's class path, and it is not the cause of 'Could not load P'.

`build-and-caches.md`: "Set the variable, not the property `-Dfortress.library=one` alone …" (medium)
- Fixed by restating it. Ground: `ProjectProperties.java:290-302`, and the rung report `compile-ladder/rung-library-selector/REPORT.md`, "Wrong pairings".

`build-and-caches.md`: "a run that names no private caches folder uses `caches-one`" (low)
- Fixed: "also under walk", and "Run the library order without the variable".
- Ground: `ProjectProperties.CACHES` is one value for each JVM, and the rung report says that walk keeps its caches in the selection's folder.

`compiler.md`, "The compiler's prelude": "uses the compiler's own prelude, unless …" (high)
- Fixed as the flag proposed, without "in their place", so that the rewrite is not longer than the old text (`Shell.java:377-388`).

`compiler.md`, "The runtime": "(F-385)" (low)
- Deleted.

`compiler.md`, "The runtime": "from the owner's class file without loading the owner" (low)
- Fixed: "the called class" (F-385; `MethodInstantiater.visitMethodInsn`).

`compiler.md`, traps: "the checker refuses a `try` … a tuple binding …" (low)
- Fixed with the messages, copied from rows 1074 and 1075.
- I also cut "Declare the types". It is a workaround in the flagged trap, and rows 1074 and 1075 keep it.

`compiler.md`, traps: "Walk stops on it too when it runs." (medium)
- Fixed with walk's own message (`interpreter/evaluator/Evaluator.java:1510`; row 964's note).
- I cut "Give each binder a type", the workaround of row 964.
- I did not repeat the trap in a second part. That would carry a defect into a part that walk's workers read, and the defect's home is row 964.

`compiler.md`, traps: "A `typecase` clause's name bound at a trait above …" (medium)
- Fixed as the flag proposed.
- The workaround is cut (row 1067).

`compiler.md`, traps: "The checker refuses a method of a type parameter's bound …" (medium)
- Fixed as the flag proposed, but without its workaround. The old workaround is cut too (row 1072).
- I did not quote the message, so that the rewrite is not longer than the old text.

`compiler.md`, traps: "A function expression whose type is an intersection dies …" (medium)
- The bullet is deleted (row 559).
- An example would need the row's whole program: an overloaded call whose candidates' return types form the intersection. The bullet's only action was a workaround.

`interpreter.md`, "What walk checks": "So by default `fortress typecheck` does not check a walk program" (medium)
- Left. The record does not settle whether `fortress typecheck` with `FORTRESS_LIBRARY=one` is a check of a walk program.
- P-12 and F-9 use the same words, "by default". Each of the two proposed restatements needs the fact that the record does not hold.

`library.md`, "Designing a change": "by default, `fortress typecheck` checks against the compiler's prelude" (medium)
- Fixed by cutting the clause.
- To cut "by default," alone would leave a false sentence when the variable is set. To add a step would need a run that the record does not hold.

`revival-changes.md`, "Traits and objects": "One shape fails … (row 1070). The row's test returns `self` at `R` … `do r: R = self; r end`" (high)
- Fixed by deleting the sentence on the test and the workaround. No sentence is added, and nothing moved to `compiler.md`.
- Ground: F-377 says that a `typecase` gets no cast at either reading of `self`. The orientation's `judgement.md` cites the regression key's case 35 (d), run at the self-type parameter: 'VerifyError: Bad return type'.

`revival-changes.md`: "For a generic object that lists `T` first … it may fail when the class loads (row 1052)" (medium)
- Deleted. Row 1052 is fixed, and F-385 holds the generic object's case only by reading.
- The flag's fix, "write a compiled test before a program relies on one", is a check before relying on a construct. The rule forbids such a passage.
- No open row holds the generic object's case.

`revival-changes.md`: "also from an arm of a conditional or a `case` expression, a function expression or a local function" (low)
- Left, because the flag is wrong. The clause bounds the one failing shape: it tells a worker that an `if` or a `case` arm runs, but a `typecase` arm does not.
- Workers have expected these shapes to fail: climb batch 31's gather.1 run, and the regression key's case 35.

`revival-changes.md`, "Numbers": "An undefined name in a tuple arm still binds …" (medium)
- Fixed (F-382).

`revival-changes.md`: "Write an arm over every value as `x: Any =>`, not as the team's `x =>`." (low)
- Left. The sentence before it says that an arm at any name that names no type gets the 'undefined' message. That is what `x =>` gets (F-382).
- The proposed reason would make a rewrite longer than the old text.

`revival-changes.md`: "In their place, write `ZZ32` for `Int` …" (low)
- Fixed: moved to follow 'Float is undefined.'.
- After the move, "such a name" in the next sentence could point to `ZZ32`. So that sentence now reads "at any name that names no type in scope". The fix would otherwise make it ambiguous.

`tests-running.md`, "Compiled tests": "run them with `ant testOneLibrary`" (medium)
- Fixed with the command that the rung report measured: the run that showed the `XXX` test red, and its "Commands".

`tests-running.md`, "When to run a whole suite": "For the checker, run `ant testQuick`" (low)
- Left: the fix would change what the rule means. See the decisions not taken.

`tests-writing.md`, "Where a test goes": "a wall that only the one library shows" (high)
- Fixed. Ground: the folder's three tests (`OneLibraryHalf.test`, `OneLibraryPrintBig.test` and `XXXOneLibraryRunHalf.test`), `OneLibraryJUTest`, and `build.xml:1146-1156`, `:1207` and `:1223`.

`tests-writing.md`: "Its tests compile with `FORTRESS_LIBRARY=one`, …" (medium; a run test goes red)
- Left. The proposed rule, "only a `compile` or `typecheck` command", would teach a worker to work around row 1062.
- `SKILL.md`, "The phases", and `build-and-caches.md`, "The caches", say that a program compiled so does not run yet. A test of its run is an `XXX` test, as `XXXOneLibraryRunHalf.test` is.

## Decisions not taken

1. The traps that the cold read did not flag keep their workarounds. Row 1071's trap is one of them, and my first task added it. The alternatives:
   - Leave them until a cold read or the coordinator names them. This is what I did.
   - Cut every workaround in "Traps of the compiled path" now.
   - Cut the traps that my first task added, 1071 among them. The current task for a writer adds no sentence for a new trap.
2. The flagged traps of rows 1074, 1075, 964, 1067 and 1072 keep their row and their effect, without the workaround. The alternative is to cut each whole bullet, as I did for row 559.
3. In `revival-changes.md`, the sentence on row 1070's shape stays, without its workaround. The alternatives:
   - Cut it. Then "a compiled body that returns `self` at `X` runs" would claim more than is true.
   - Move it to `compiler.md`, "Traps of the compiled path".
4. Row 1052's caveat is cut. The alternatives:
   - Keep it.
   - Bound the rule to an object without static parameters, which would make a worker avoid an unmeasured case.
5. After an edit of the checker, `tests-running.md` asks for `ant testQuick`, which leaves out the onelibrary track. The alternatives:
   - Keep `ant testQuick` alone, and leave the onelibrary track to the gate. This is the rule as it stands.
   - Add `ant testOneLibrary` to the rule.
   - Add a target that runs all four tracks.
6. The `interpreter.md` sentence keeps P-12's words. The alternatives:
   - Say that with the variable, `fortress typecheck` checks a walk program against the one library, after the compiled path's desugarings.
   - Say that it is no check of a walk program, with or without the variable.

## For the coordinator

- These rows lost their workaround in the skill and are left to a fix batch: 1074, 1075, 964, 1067, 1072, 559 (its route 4, a function expression) and 1070. A program compiled with `FORTRESS_LIBRARY=one` that does not run is row 1062. The skill keeps its effect and no workaround.
- No open row holds a generic object that lists a self-typed trait first. Row 1052 is fixed. Its note and F-385 say only by reading that such an object may still fail. A row or a probe would settle it.
- Nothing on record says whether `FORTRESS_LIBRARY=one fortress typecheck` is a check of a walk program (P-12 and F-9 say "by default"). Nothing says either whether it shows the checker's refusals of a library edit. Two passages depend on the answer: `interpreter.md`, "What walk checks", and `library.md`'s list of steps ("For another component of the one library: no step, until the switch-over").
- `junit.sh` does not follow the selection's caches folder: it cleans `default_repository/caches` by name. So the skill now sends workers to `fortress junit` for `one_library_tests/`. A change to the script would let the skill give one command for every compiled test folder.
- Many other traps in `compiler.md` still teach workarounds for open rows. Examples: 965, 1059, 528, 1054 to 1056, 957, 442, 963, 340, 1043, 573, 1038, 1012, 1009, 1011 and 1071. The cold read did not flag them, so I left them.
- I ended the commit message with my standing brief's two lines. The session's own attribution reminder gives a different first line, with the model's tier.

## What I could not follow

- I made no commit, because this run is a replay. The message is above.
- Several fixes went past the quoted passage. I cut the workaround sentences of the flagged traps of rows 1074, 1075, 964, 1067 and 1072, though the flags quoted only the first sentence of each trap. Each such sentence belongs to the flagged trap, and the task cuts a workaround. I also changed one sentence in "Numbers" that the move of another sentence made ambiguous.
