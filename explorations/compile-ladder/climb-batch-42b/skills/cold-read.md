# Cold read: fortress-repo, parts changed since 85f66e007

The skill is `fortress-repo`, read as a worker new to the repository. The base is `85f66e007`; HEAD is `6d5420b28a`. The parts read are `compiler.md`, `gate.md`, `interpreter.md`, `tests-running.md` and `tests-writing.md`, all under `.claude/skills/fortress-repo/references/`. The range also changes `references/sources.md`. The task does not name it, so this read does not judge it.

## 1. The lint

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since 85f66e007 \
        .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/gate.md \
        .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/tests-running.md \
        .claude/skills/fortress-repo/references/tests-writing.md

Output, whole: nothing. Exit code 0. No lint hits.

## 2. What I would do differently, section by section

- `compiler.md`, "The compiler's prelude, until the switch-over" (line 37 and the deleted last bullet of the list at lines 39-50). I would no longer expect the prelude's `BOX...` and `DOT...` operators to swap their spellings. Nothing else changes. No flag.
- `compiler.md`, "What the code generator does" (line 102). When I add a place to a JVM descriptor that holds a tuple, I would pass a value of `Flatten.Role`, and I would not add a boolean. Limits I cannot state: what a "position" is, which code the three "sites" are, and whether I must change them when I change `Flatten`.
- `compiler.md`, "The checker's gaps", the Inference bullet (line 181). When I pass an overloaded function at a parameter such as `f: T -> U`, I would write the static arguments. Limits I cannot state: the checker's message, what walk does, and whether this is the rule or a gap.
- `gate.md`, the opening (line 3). I would plan about an hour for a gate, not 30 minutes.
- `gate.md`, "The suite on the compiled path" (lines 72 and 74). Step 7 tries an unlisted program only if its `.fss` file changed. Step 7 takes 30 to 40 minutes, so I would poll it longer. The limits are clear.
- `interpreter.md`, "How walk evaluates a program" (line 25). To predict walk's choice in the second case, I would expand a varargs parameter to the call's arguments, and read a sole tuple parameter as its elements. For two dotted methods, I cannot tell what "with their receivers" asks.
- `interpreter.md`, "Where a fix of walk belongs" (lines 60-65). I would expect walk not to cache a choice that converted a tuple that holds a numeral. The limits are clear, apart from what "whose" refers to.
- `tests-running.md`, "The two suites" (lines 14, 16 and 20). I would plan 13 to 19 minutes for `ant testFast`, and expect the onelibrary track to end last. It changes little else.
- `tests-writing.md`, the glossary entry "`XXX` test" (line 13). An `XXX` test can be green while a correct refusal holds. I cannot tell which kind a given `XXX` test is. I cannot tell what to do when that kind turns red.
- `tests-writing.md`, "Where a test goes, and how it passes", the walk refusal bullet (line 51). For a walk refusal test, I would also match the checker's message, with `load_exception_matches`. Limits I cannot state: when the rule applies, how I get the checker's message, and the form of the key's value.
- `tests-writing.md`, the `one_library_tests/` bullet (line 58). I would look for some team `CompiledN` tests in this folder. I could name a program of `tests/` from an `XXX` test here, to compile or link it. Limits I cannot state: why only an `XXX` test, and what this form is for.
- `tests-writing.md`, "Writing an `XXX` test" (line 123). A new example pair. No change of action. No flag.

## 3. The flags

### compiler.md

C1. Line 102.
- Passage: "One run-time function, `runtimeSystem/Flatten`, decides how a tuple is spread into JVM values."
- Kind: register (one word for two things; a thing as the subject of a verb of judgement).
- Problem: this part already uses "spread" for a spread argument, `f(1, ys...)` (line 163), so a worker can read this bullet as about varargs. "run-time function" can mean "in `runtimeSystem/`" or "runs when the program runs". The path gives no file, unlike `runtimeSystem/InstantiatingClassloader.java` on line 108.
- Confidence: medium.
- Fix: restate: "Code that flattens a tuple into JVM values calls `Flatten` (`runtimeSystem/Flatten.java`)." Use "flatten" in the rest of the bullet too.

C2. Line 102.
- Passage: "Each descriptor call names its position's role, a value of `Flatten.Role`. Give a new position a role, not a flag."
- Kind: undefined terms; reads two ways.
- Problem: "descriptor call", "position" and "flag" are not defined, so a worker cannot tell when the rule applies or what it forbids. It would have to read `Flatten` to learn which places of a descriptor are positions.
- Confidence: medium.
- Fix: restate: "Each call that builds a JVM method descriptor passes the role of each place that it builds, a value of `Flatten.Role`. A place is <list: a parameter, a result, ...>. For a new kind of place, add a value to `Flatten.Role`. Do not add a boolean parameter."

C3. Line 102.
- Passage: "Three older kinds of site still test the syntax tree to spread a lone tuple parameter. They are the callee's binding and count, the dispatch method's arm conditions, and a call's tuple-typed argument."
- Kind: gotcha; undefined terms; repair history ("older", "still").
- Problem: the bullet does not say what a worker does about these sites. A worker who changes how `Flatten` treats a lone tuple parameter leaves them out of step. "site", "lone tuple parameter", "the callee's binding and count" and "arm conditions" are not defined, and no file or method is named, so the worker must search the code generator to find them.
- Confidence: high.
- Fix: restate, without "older" and "still": "Three kinds of code do not call `Flatten`. They test the syntax tree to flatten a declaration whose only parameter is a tuple. They are <file and method of each>. If you change how `Flatten` flattens such a parameter, <the action: change these three too, or move them onto `Flatten`>."

C4. Line 181.
- Passage: "Take an overloaded function value at a parameter type such as `f: T -> U`, which holds a static parameter but is not one. If the value fits at more than one instance, the checker refuses the call."
- Kind: reads two ways; register (coined phrase).
- Problem: "Take" reads as an instruction to the worker. "holds a static parameter but is not one" makes the worker stop and parse which type "one" means.
- Confidence: medium.
- Fix: restate: "Where an overloaded function is passed at a parameter whose arrow type names a static parameter, as `f: T -> U`, and more than one instance of that arrow type fits the function, the checker refuses the call."

C5. Line 181.
- Passage: "Write the static arguments, as `app2[\String, ZZ32\](hh)`."
- Kind: a claim that a worker could not check (an example whose declarations are not given).
- Problem: `app2` and `hh` are declared nowhere in the part. A worker cannot see why `String, ZZ32` is the choice, or map the example to its own call.
- Confidence: medium.
- Fix: restate: "Write the static arguments, as `app2[\String, ZZ32\](hh)` for `app2[\T, U\](f: T -> U)` and an `hh` declared at <its two parameter and result types>."

C6. Line 181, the same three sentences.
- Kind: gotcha.
- Problem: the sentences quote no message, unlike the other bullets of the section. They do not say whether walk runs the call. They do not say whether the refusal is the rule (a plain refusal test) or a gap (an `XXX` test and a ledger row). A worker who meets the refusal cannot match it here, and cannot tell how to record it.
- Confidence: medium.
- Fix: add the message, as "Its message is '...'". Add one sentence on walk. If it is a gap, give its ledger row as the other bullets do.

### gate.md

G1. Line 3.
- Passage: "The gate runs the seven steps below on one tree, in about an hour."
- Kind: a claim that a worker could not check.
- Problem: the times that the skill gives for the steps add to more than an hour at their high end: step 7 30 to 40 minutes, `testFast` 13 to 19, `testSystem` a few, `testSpecData` about one, plus the build, the library order and 24 atomic programs. A worker that plans its waits by the total stops waiting too early.
- Confidence: low.
- Fix: restate: "The gate runs the seven steps below on one tree, in an hour or more: step 7 alone takes 30 to 40 minutes."

G2. Line 72.
- Passage: "each program of `ProjectFortress/tests/` whose `.fss` file changed since the base and that the list does not hold"
- Kind: gotcha.
- Problem: `tests-writing.md` line 51 now asks a worker to edit a refusal test's `.test` key so that step 7 passes. A worker who edits only the `.test` file of an unlisted program expects step 7 to try it, and step 7 does not.
- Confidence: low.
- Fix: add: "A program whose `.test` file alone changed is not tried. To try it, run the script on a list of your own, as the last paragraph says."

### interpreter.md

I1. Line 25.
- Passage: "It reads a varargs parameter expanded to the call's arguments, and one tuple parameter as its elements."
- Kind: reads two ways; one word for one thing.
- Problem: "one tuple parameter" can mean a declaration whose only parameter is a tuple, or any one tuple-typed parameter among several. `compiler.md` line 102 calls the same thing a "lone tuple parameter".
- Confidence: medium.
- Fix: restate: "It reads a varargs parameter as expanded to the call's arguments. It reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters." Use the same words in `compiler.md` line 102.

I2. Line 25.
- Passage: "It compares two dotted methods without static parameters of their own with their receivers."
- Kind: reads two ways.
- Problem: it can mean that walk compares each method against its receiver, or that walk counts each receiver in the comparison. A worker cannot predict walk's choice from it.
- Confidence: medium.
- Fix: if the second reading is meant, restate: "For two dotted methods without static parameters of their own, it reads each method's receiver as an extra first parameter, as the check at load does ("What walk checks")."

I3. Line 60.
- Passage: "Walk keeps each choice of a declaration in a dispatch cache, except a choice whose coercion the cache's key does not hold:"
- Kind: register (a hard relative clause; "hold" for two things, as line 63 says "a tuple that holds a numeral").
- Problem: a worker must parse the clause twice to see that the key does not record the coercion.
- Confidence: low.
- Fix: restate: "Walk keeps each choice of a declaration in a dispatch cache. It does not keep these choices, because the cache's key does not record their coercion:"

I4. Line 62.
- Passage: "a choice that asked a program's own type for its numeral coercion, whose `where` clause can take one numeral and refuse another;"
- Kind: reads two ways.
- Problem: "whose" can refer to the choice, the program's own type or the coercion. The old text said "that coercion's `where` clause". A worker that changes numeral dispatch must know whose clause varies by numeral.
- Confidence: medium.
- Fix: restate: "a choice that asked a program's own type for its numeral coercion: that coercion's `where` clause can take one numeral and refuse another;"

### tests-running.md

R1. Line 20.
- Passage: "It starts when another track ends. It is the longest track, so it sets the total time."
- Kind: reads two ways; a sentence that changes no action.
- Problem: a track that starts late can end last without being the longest, so "longest" can mean longest to run or last to end. No step of the skill depends on which track sets the total time.
- Confidence: low.
- Fix: delete the second sentence. If the writer keeps it, restate: "It ends last, so it sets the total time."

### tests-writing.md

W1. Line 13.
- Passage: "Some `XXX` tests hold a correct refusal instead, as `compiler_tests/XXXNatRangeChecker` does: they are green while their program is refused, and red if the refusal is lost."
- Kind: gotcha; register (coined phrases "hold a correct refusal" and "the refusal is lost"; a second meaning added to a glossary entry).
- Problem: the entry now gives the `XXX` prefix two meanings and no way to tell them apart. "Promoting an `XXX` test" (line 132) says that a fix turns an `XXX` test red and that the worker then promotes it. A worker whose change turns a refusal-kind test red follows that section, renames the test, and so hides a lost refusal. A worker also cannot tell whether to write new tests of this kind.
- Confidence: high.
- Fix: keep the glossary entry to its first meaning. In "How `XXX` works", add: "Some `XXX` compile tests assert a correct refusal, as `compiler_tests/XXXNatRangeChecker.test` does. They are green while the compile refuses the program, and red if it compiles. <How a worker tells such a test from a defect's.> If your change turns such a test red, <the action>: do not promote it."

W2. Line 51.
- Passage: "If step 7 of the gate also compiles the program (`gate.md`), the key must match the checker's message too."
- Kind: reads two ways; gotcha.
- Problem: a worker cannot tell from "If" when this holds. By `gate.md` line 72, step 7 tries every program of `tests/` whose `.fss` file is new or changed, so it holds for every new refusal test. A worker writes walk's message alone, and its new test fails step 7.
- Confidence: medium.
- Fix: restate: "Step 7 of the gate also compiles each program of `tests/` whose `.fss` file is new or changed (`gate.md`, "The suite on the compiled path"). There, the key must match the checker's message too."

W3. Line 51, the same sentence.
- Kind: gotcha.
- Problem: the bullet gives no command to see the checker's message. `gate.md` line 72 says that step 7 tries a program under both libraries, so the worker cannot tell whether one message or two must match. `gate.md` line 70 says that step 7 judges a program by its own checks, and does not say that it reads the `.test` key. The worker also cannot tell what a mismatch costs: a red gate, or only a program that does not join the list.
- Confidence: medium.
- Fix: add: "To see the checker's message, compile the program under each library: <command> (`compiler.md`, "Running")." In `gate.md` line 70, add one sentence on how step 7 judges a program that has a `.test` file with a `load_exception_*` key.

W4. Line 51.
- Passage: "Then use `load_exception_matches` with both messages, as `tests/ReturnRuleTupleInstanceRefused.test` does."
- Kind: undefined term; reads two ways.
- Problem: the part defines `load_exception_contains` but not `load_exception_matches`. "with both messages" can mean an alternation of the two, or one expression that finds both in one text. The part says only later, in the compiled section (line 61), that a `matches` check takes a regular expression. A worker must open the example to learn the form.
- Confidence: medium.
- Fix: restate: "Then write `load_exception_matches=<regular expression>`, an expression that matches walk's message and the checker's message, as `tests/ReturnRuleTupleInstanceRefused.test` does: <the form, as `(A|B)` or `.*A.*`>."

W5. Line 51.
- Passage: "If the checker's message breaks a line, write `\\s+` between those words."
- Kind: register (coined phrase); reads two ways.
- Problem: "breaks a line" and "those words" leave the worker to guess that the message holds a line break and that `\\s+` takes its place.
- Confidence: low.
- Fix: restate: "Where the checker's message holds a line break, write `\\s+` in its place."

W6. Line 58.
- Passage: "The folder also holds the team's compiled tests moved there, such as `Compiled10`, which run only on the one library."
- Kind: repair history ("moved there"); reads two ways.
- Problem: line 57 places the team's numbered `CompiledN` tests in `compiler_tests/`, so a worker looks for `Compiled10` there first. "which run only on the one library" can mean that the folder runs them so, or that they fail on the compiler's prelude.
- Confidence: low.
- Fix: restate: "Some of the team's `CompiledN` tests, such as `Compiled10`, are in this folder, not in `compiler_tests/`. They <compile only against the one library>."

W7. Line 58.
- Passage: "An `XXX` test there can name a program of another folder, as `tests=../tests/X`. It compiles or links that program, but cannot run it."
- Kind: reads two ways; a rule whose limits are not stated.
- Problem: "It" can be the test or the folder. A worker cannot tell why only an `XXX` test can do this, why it cannot run the program, or which defect this form records.
- Confidence: low.
- Fix: restate: "To record <the defect that this form records> for a program of `tests/`, write an `XXX` test here that names the program, as `tests=../tests/X`. Such a test can compile or link the program, but not run it." Say whether a plain test can name it too.

## 4. The undefined terms

- "descriptor call": `compiler.md` line 102.
- "position" (of a descriptor): `compiler.md` line 102.
- "flag" (beside a role): `compiler.md` line 102.
- "site": `compiler.md` line 102.
- "lone tuple parameter": `compiler.md` line 102.
- "the callee's binding and count": `compiler.md` line 102.
- "arm conditions" (of the dispatch method): `compiler.md` line 102.
- "one tuple parameter": `interpreter.md` line 25.
- `load_exception_matches`: `tests-writing.md` line 51.

## 5. The gotchas

- A worker whose change turns a refusal-kind `XXX` test red promotes it by "Promoting an `XXX` test" and hides a lost refusal: `tests-writing.md` line 13, with line 132.
- A worker who changes how `Flatten` treats a lone tuple parameter leaves the three syntax-tree sites out of step, because the bullet names neither their files nor the action: `compiler.md` line 102.
- A worker who meets the checker's refusal of an overloaded function value cannot match it to the rule, which quotes no message, and cannot tell whether to write a plain test or an `XXX` test: `compiler.md` line 181.
- A worker writes a new walk refusal test with walk's message only, because "If step 7 also compiles the program" hides that step 7 tries every new program of `tests/`: `tests-writing.md` line 51.
- A worker has no command for the checker's message and cannot tell that step 7 compiles under both libraries: `tests-writing.md` line 51, with `gate.md` lines 70 and 72.
- A worker edits only a `.test` key of an unlisted program and expects step 7 to try it: `gate.md` line 72.
- A worker plans an hour for the gate, while the step times add to more: `gate.md` line 3.
- A worker looks for `Compiled10` in `compiler_tests/`, where line 57 puts the team's `CompiledN` tests: `tests-writing.md` line 58.

## 6. The count

- Flags: 20. High: 2 (C3, W1). Medium: 11 (C1, C2, C4, C5, C6, I1, I2, I4, W2, W3, W4). Low: 7 (G1, G2, I3, R1, W5, W6, W7).
- Lint hits: 0.
