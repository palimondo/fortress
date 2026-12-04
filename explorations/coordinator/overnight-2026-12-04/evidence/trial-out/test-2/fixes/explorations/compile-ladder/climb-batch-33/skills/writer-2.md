I fixed or settled all 25 flags of the cold read. All the edits are in the `fortress-repo` skill, in the files that my first task changed. The lint gives no hits on any of them. As this replay asks, I left the edits uncommitted in the worktree.

## What changed, and why

- **SKILL.md, "The phases".** A worker could not tell what kind of setting `FORTRESS_LIBRARY` is. The text now calls it an environment variable.
- **build-and-caches.md, "The caches".**
  - "A caches folder holds one library's jars" could be read as "the one library's jars", which is the opposite of what the paragraph means. It now says "the jars of a single library".
  - "The class path scripts" did not say which scripts. The text now names `bin/fortress_classpath` and `bin/run_classpath`.
  - The sentence about the property alone seemed to say that the scripts made the compile write to `caches-one`. It now says the scripts read only the variable. So with the property alone, the compile writes to `caches-one`, and the run looks in `caches` and prints 'Could not load P'.
  - A worker could not tell whether walk also uses `caches-one`, or whether to run the library order with the variable. The text now says walk uses it too. It also says to run the library order without the variable, because its jars belong in `caches`.
- **compiler.md, "The compiler's prelude".** The list of the three prelude files came right after "the one library", so a worker could take them for the one library's files. The files are now listed first. The next sentence says that with the variable, the compiled path reads the one library in their place.
- **compiler.md, "The runtime".** "Owner" is a word from ASM, and "(F-385)" gave only where the fact came from. The text now says the opcode of a template's call comes from the called class's class file. It names the file that holds this code, `MethodInstantiater.java`, which is in the same folder as the class loader.
- **compiler.md, "Traps of the compiled path".**
  - The refusals of an untyped `try` or `case` that ends in numerals gave no message. So a worker could not match an error to this text. Both messages are now quoted. The workaround, "Declare the types", is cut, because the skill does not teach workarounds for defects (rows 1074, 1075).
  - The walk sentence of the untyped tuple binder could be read in two ways. It now says that walk stops too, with 'typecase match failure!', when it evaluates the clause. The workaround "Give each binder a type" is cut (row 964).
  - The trap with "a clause's name" made a worker rebuild the example to know what fails. It now says that the clause types its binder at a trait above the selector's object type, and that a method call on that binder fails. The workaround is cut (row 1067).
  - The trap with "meets" packed the rule and its example into one sentence. It now says that the binder gets the intersection type of `X` and `Marked`, and that the checker refuses a call on it of a method of `X`'s bound. The workaround is cut (row 1072).
  - "Write none in a compiled program" asked for something a worker could not check, and it taught the worker to work around the defect. It is cut. "Whose type" is now "whose result type", which is what the row describes (row 559).
  - New trap, moved here from the orientation: in a trait with a `comprises` clause, a `typecase` with `self` in one arm and a value of a listed type in another fails when its class loads (row 1070). It has no workaround.
- **interpreter.md, "What walk checks".** "By default" suggested that `fortress typecheck` checks walk programs with the variable set, but the text did not say so or give the limits. It now says that `fortress typecheck` checks a walk program against the one library only with `FORTRESS_LIBRARY=one`, and even then after the compiled path's desugarings.
- **library.md, "Designing a change".** "By default" suggested a third way to see the checker's refusals of a library edit, and the record has no run of that way. The clause is cut. The two ways that remain are the brief and the count stage.
- **revival-changes.md, "Traits and objects".**
  - The `typecase` shape of row 1070 was in the paragraph on self-typed traits, but the row holds only at a type that a `comprises` clause lists. Such a trait is not self-typed, so a worker could have applied the fix in the wrong place. The passage and its workaround are cut, and the defect is now a trap in `compiler.md`.
  - "It may fail when the class loads (row 1052)" gave no action, and that row is fixed. The sentence is cut.
  - The list of forms that once failed ("also from an arm of a conditional ...") changed no action. It is cut.
- **revival-changes.md, "Numbers".**
  - "Still binds ... with no message" clashed with the next sentence, which quotes a message. It now says that an undefined name in a tuple arm binds any element, and no message calls it undefined.
  - A worker could not tell why `x =>` is wrong. The text now says that the team's `x =>` is an arm at a name that names no type, so it gets the same message. The fix is to write `x: Any =>`.
  - "In their place" stood four sentences after the names it refers to. It now comes right after the message.
- **tests-running.md.**
  - A worker who changed the checker ran `ant testQuick` only, and so skipped the onelibrary track. The text now says to run `ant testOneLibrary` after it.
  - A worker could run only the whole track for `one_library_tests/`. The text now gives a command that runs one test or a few, with `FORTRESS_LIBRARY=one` and a private caches folder. It is not `junit.sh`, because that script cleans only `default_repository/caches`. It also says that these tests need no library order.
- **tests-writing.md, "Where a test goes".** "A wall that only the one library shows" did not say which tests go into the folder. It now says that the folder tests the compiled path against the one library, for example with a program that binds a `QQ`, which the prelude does not declare.

## The commit

I made no commit, because the replay asks me not to. This is the message that I would have used:

    fortress-repo: the cold read of climb batch 33's landing, its flags fixed

    The cold read's flags on 77a3dcd55b and 09adb04dfa: the one library's
    selection named an environment variable and bounded; the two class path
    scripts named; the prelude's files listed apart from the one library;
    row 1070 moved from the orientation to compiler.md's traps; the
    workarounds of the flagged traps and row 1052's limit cut; the tuple arm,
    `x =>` and the replacements of "Numbers" made plain; one or a few tests
    of one_library_tests/ run without junit.sh; what that folder holds.

    Co-Authored-By: Claude <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB

The files and their sizes in bytes, before and after:

- `SKILL.md`: 23,328 to 23,353.
- `build-and-caches.md`: 12,826 to 13,044.
- `compiler.md`: 39,646 to 40,062. Most of the growth is the trap moved from the orientation, plus the two quoted messages.
- `interpreter.md`: 25,832 to 25,919.
- `library.md`: 10,027 to 9,955.
- `revival-changes.md`: 33,263 to 32,724.
- `tests-running.md`: 12,130 to 12,504.
- `tests-writing.md`: 13,274 to 13,345.
- `sources.md`: 337,454 to 341,167, with one line for each change, under "The cold read of climb batch 33's skill changes, 2026-11-18".

## Each flag

- `SKILL.md`, "The phases", the variable not named as one (low). Fixed: "the environment variable". I did not add the proposed pointer to `one_library_tests/`, because `tests-writing.md` defines that folder.
- `build-and-caches.md`, "The caches", "one library's jars" (high). Fixed as proposed.
- Same paragraph, "the class path scripts" (medium). Fixed: both scripts are named (`bin/fortress_classpath:25-31`, `bin/run_classpath:25-31`).
- Same paragraph, the property-alone sentence (medium). Fixed, from the rung's report, "Wrong pairings, and the run under the selection".
- Same paragraph, walk and the library order under the variable (low). Fixed: "walk's too", from `ProjectProperties.CACHES` (one value for the JVM, `:299-302`), and the library order run without the variable.
- `compiler.md`, "The compiler's prelude", the list after "the one library" (high). Fixed as proposed, with "reads the one library in their place".
- `compiler.md`, "The runtime", "(F-385)" (low), and "owner" (low). Both fixed in one rewrite, with the file named (`MethodInstantiater.java:268-317`).
- `compiler.md`, traps, rows 1074 and 1075 with no message (low). Fixed: both messages quoted from the rows. "Declare the types" deleted as a workaround.
- `compiler.md`, traps, "Walk stops on it too when it runs" (medium). The wording is fixed, with walk's message from the row's note. I did not take the proposal to state "the rule" where walk workers read it, because that rule is row 964's workaround. "Give each binder a type" is deleted.
- `compiler.md`, traps, "a clause's name" (medium). Fixed as proposed. "Call the method on the selector" deleted.
- `compiler.md`, traps, the row-1072 sentence (medium). Fixed as proposed, but without its last sentence, which was a workaround. The old workaround is deleted.
- `compiler.md`, traps, row 559's function expression (medium). "Write none in a compiled program" deleted, and "result type" made exact. I added no example. Once the instruction is gone, the worker only needs to match the quoted message. An example would also need to explain why the call's type is an intersection.
- `interpreter.md`, "What walk checks", "by default" (medium). Fixed with the fact (F-9; row 69's note; `Shell.java:377-398`).
- `library.md`, "Designing a change", "by default" (medium). Fixed by cutting the clause. Neither branch that the flag proposes is on record.
- `revival-changes.md`, "Traits and objects", row 1070's shape (high). The row holds at a listed type, not at `X`. So I took the flag's second branch: the passage is cut from the orientation and moved to `compiler.md`'s traps, beside row 1071. Its sentence that named a test as the source is gone, and its workaround is cut. I added no sentence to the orientation.
- Same paragraph, row 1052's "may fail" (medium). Deleted. The proposed fix, writing a test before relying on the body, is a check before relying on a construct that a defect can break. Also, the row is fixed.
- Same paragraph, "also from an arm ..." (low). Deleted as proposed.
- `revival-changes.md`, "Numbers", the tuple arm "still binds ... with no message" (medium). Fixed.
- Same section, the reason for `x =>` (low). Fixed. A tuple arm still binds, so the text states only what the bare `x =>` does.
- Same section, "In their place" (low). Fixed by moving it. "At such a name" became "at any name that names no type in scope", because the move left "such a name" pointing at the replacements.
- `tests-running.md`, "Compiled tests", no way to run one test of `one_library_tests/` (medium). Fixed with the command from the rung's report, "Commands worked out".
- `tests-running.md`, "When to run a whole suite", `ant testQuick` for the checker (low). Fixed: "then `ant testOneLibrary`".
- `tests-writing.md`, "Where a test goes", "a wall that only the one library shows" (high). Fixed, from the folder's own tests and F-381.
- Same bullet, the `link` and `run` pair (medium). Left. The proposed sentence ("give such a test only a `compile` or `typecheck` command") teaches a way to live with row 1062. `SKILL.md`, "The phases", already says that a program compiled so does not run yet, and `build-and-caches.md`, "The caches", gives the failure.

## Decisions not taken

- **The rest of the traps.** I removed workarounds only from the flagged traps. Most other bullets of `compiler.md`, "Traps of the compiled path", still teach a workaround, including my first task's row-1071 bullet. The alternatives:
  - cut them all in one later pass;
  - keep the section as a list of known defects with their messages, and no fixes.
- **`fortress typecheck` for a library edit.** The alternatives:
  - add `FORTRESS_LIBRARY=one fortress typecheck <component>` as a step in `library.md`'s list. This needs a measured run on a library component first, and row 1063 shows a crash of the checker under the selection on a grammar api;
  - keep the cut (taken).
- **Row 1070's home.** The alternatives:
  - leave only the ledger row, with no sentence in any part;
  - the trap in `compiler.md` with no workaround (taken).
- **Row 964 for walk workers.** One alternative is a walk trap in `interpreter.md` that states the defect without the workaround. I did not add it, because the flag asked for the rule, which is the workaround.

## For the coordinator

- Defects whose taught workarounds I cut: rows 1074, 1075, 964, 1067, 1072, 1070 and 559 (its function-expression route). Row 1062 is the defect behind the flag that I left in `tests-writing.md`.
- F-385 says, from reading the code only, that a generic object that lists a self-typed trait first may still fail as row 1052 did. No ledger row and no test holds this. I cut its sentence from the orientation.
- Row 1070 is recorded only at a type that a `comprises` clause lists. Whether a `typecase` with `self` at a self-type parameter `X` also fails is not on record.
- The orientation now lacks the row-1070 and row-1052 passages, which the judge installed. `climb-batch-33/orientation/orientation.md` still holds them. The next orientation update should start from the skill's file, so that it does not install them again.
- `junit.sh` cleans only `default_repository/caches`, so it does not serve `one_library_tests/`. One alternative is a script change that follows the variable.
