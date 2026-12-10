# Cold read: fortress-repo, three changed parts since a56ae8e2f

Skill: `fortress-repo`, read as a worker new to the repository. Base: `a56ae8e2f`. Head: `1a650cbf16`. Parts: `references/interpreter.md`, `references/records.md`, `references/revival-changes.md`. The diff also touches `references/sources.md`, which the task does not name. I did not judge it.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since a56ae8e2f .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/records.md .claude/skills/fortress-repo/references/revival-changes.md

It printed nothing and exited 0. No hits.

To check that it read the new text, I ran it again with `--stats`. Its last line:

    all files, new since a56ae8e2f: 262 words, 15 sentences; 3.8 markers per 1,000 words, 17.5 words per sentence; so_open 0, semicolon 0, long25 0, clause_stack 0, noun_of 0, fragment 0, possessive 1, nominal 0, not_contrast 0, colon 5

## 2. What I would do differently, section by section

**`interpreter.md`, "What walk checks", line 90 (a top-level function more specific than a functional method).** I would expect walk to load such a function beside a functional method of `FortressLibrary`, also where both have static parameters. A call that both fit would run the library's method. I would expect the checker to refuse the function beside the program's own trait, and to accept it beside `FortressLibrary`'s. Limits I cannot state: what holds for a trait of another library component or of another component of the program. The text says "ledger R-1425" twice. The second citation changes no action.

**`interpreter.md`, "Natives", line 154 (`ilkName`).** I would assert walk's names (`String`, `QQ`) in a test of the compiled path with `FORTRESS_LIBRARY=one` too. Limit I cannot state: what the compiled path gives on the compiler's prelude, without the variable. The old text answered this. The new text does not.

**`interpreter.md`, "Running a program", line 172 (two busy cores at `FORTRESS_THREADS` 1).** I would do nothing differently. The sentence states a load. It names no step that depends on it. It matters where three quick checks run at once (`mg-run.sh`, line 179), but it does not say so.

**`records.md`, "Timings and citations", line 33.** I would add the boot time, `cpu family` and `model` to every timing. I would not set a timing beside one from another boot. Limits I cannot state: which command gives `cpu family` and `model`; what "host" is; what a comparison from the same boot may conclude, given that only a pair in one run measures a difference; and what to do with an earlier timing that names no boot time.

**`revival-changes.md`, "Dispatch and overloading", line 19 (top-level function more specific than a functional method).** I would declare the narrower operator as a functional method of the subtype, or rename the function. I would know that the checker accepts such a function beside a method of `FortressLibrary`, and that the paths then run different declarations. Limits I cannot state: when walk refuses (the text says only "can load"); which fix applies when the method's type is the library's, as `Vector`; and what holds for another component.

**`revival-changes.md`, "Dispatch and overloading", line 32 (silent defects of the Meet Rule against the library's operators).** I would expect walk to load my program with warm caches even where its trait overlaps the library's array operators. Limits I cannot state: which pairs the cache defect covers (against the library only, or in one component too), and how to run with an empty cache. The paragraph gives no pointer to `interpreter.md`, line 116, which says it.

No changed section holds repair history.

## 3. The flags

### `references/interpreter.md`

**F1. Line 90.** "Where both the function and a trait of the program that declares the method have static parameters, it refuses the function."
- Kind: a sentence that reads two ways; a coined phrase.
- Problem: "that declares the method" can attach to "the program" or to "a trait", and "a trait of the program" stands for the part's own term, "a program's own type" (lines 68, 138). A worker cannot tell whether the trait or the method must have static parameters.
- Confidence: medium.
- Fix, restate: "Where the function has static parameters, and the program's own trait that declares the method has static parameters too, walk refuses the function."

**F2. Line 90.** "Beside a method of `FortressLibrary`, it loads also a generic function, and a call runs the method (ledger R-1425)."
- Kind: register (word order "loads also"; "a method" for "a functional method", two words for one thing); a sentence that reads two ways.
- Problem: a worker cannot tell whether "a call runs the method" holds only for the generic function or for every such function beside a library method. `revival-changes.md`, line 19, says it holds for every one.
- Confidence: medium.
- Fix, restate: "Beside a functional method of `FortressLibrary`, walk loads the function also where both have static parameters. A call that both fit runs the method (ledger R-1425)."

**F3. Line 90.** "It accepts one beside a method of `FortressLibrary` (ledger R-1425)."
- Kind: a sentence that reads two ways; detail that changes no action (the second citation of R-1425 in one item).
- Problem: in this list every "It" is walk. Here "It" is the checker, so a worker can read that walk accepts the function, which the item already says.
- Confidence: medium.
- Fix, restate: "The checker accepts one beside a functional method of `FortressLibrary`."

**F4. Line 90.** "a trait of the program" ... "a method of `FortressLibrary`"
- Kind: a gotcha left out.
- Problem: the item names two homes of the method, the program's own trait and `FortressLibrary`. It says nothing of a trait of another library component, or of another component that the program imports. A worker whose trait is in such a component cannot tell which behaviour to expect or assert.
- Confidence: medium.
- Fix, restate: add one sentence that gives the limit, as "For a trait of any other component, the behaviour is not tested." if that is so, or name the case that holds.

**F5. Line 154.** "The compiled path under the one library gives the same names (`one_library_tests/ObjectIlkAtTraitOneLibrary.fss`)."
- Kind: a gotcha left out.
- Problem: the old text said what the compiled path gives. The new text covers only the one library. A worker who writes a compiled test in `compiler_tests/`, on the compiler's prelude, cannot tell whether to assert `String` or `FlatString`.
- Confidence: medium.
- Fix, restate: add "On the compiler's prelude, without `FORTRESS_LIBRARY=one`, it gives <the names>." or "On the compiler's prelude, no test covers it."

**F6. Line 172.** "a quick microGPT program"
- Kind: a term not defined where it is used (one word for one thing).
- Problem: `SKILL.md` names these programs "the quick checks". A worker must guess that "a quick microGPT program" means one of them.
- Confidence: low.
- Fix, restate: "a quick check of the model program".

**F7. Line 172.** "At 1, a quick microGPT program still keeps about two cores busy: one for walk, one for the JVM's compiler threads (F-480)."
- Kind: detail that changes no action.
- Problem: the sentence names no step that depends on it. The case where it matters is `mg-run.sh`, which runs three quick checks at once (line 179), and `records.md`, line 32, "run nothing else beside" a timing. The part does not join them, so a worker learns a number and does nothing with it.
- Confidence: medium.
- Fix: delete, or move it to "The model program" with the step it changes, as "Each quick check keeps about two cores busy at `FORTRESS_THREADS` 1, so `mg-run.sh` keeps about six busy. Take no timing while it runs."

**F8. Line 172.** "(F-480)"
- Kind: a record file named as the source of a rule.
- Problem: a worker cannot check the claim through the citation without a query of the record. `revival-changes.md`, line 9, says that an F-N cited in place of a row names a known defect, so a worker who read that part can take F-480 as a defect.
- Confidence: low.
- Fix: delete "(F-480)". If a source is wanted, give the command that shows the load, as `top` during a run.

### `references/records.md`

**F9. Line 33.** "For the CPU, give its model name, `cpu family`, `model` and MHz."
- Kind: a claim that a worker could not check (the source of the fields is not named).
- Problem: the sentence before gives `uptime -s` for the boot time, but this one names no command. A worker must search for where `cpu family` and `model` are printed.
- Confidence: medium.
- Fix, restate: "For the CPU, give the `cpu family`, `model`, `model name` and `cpu MHz` lines of `/proc/cpuinfo`: `grep -m4 -E '^(cpu family|model|model name|cpu MHz)[[:space:]]*:' /proc/cpuinfo`." (I ran this command. It prints the four lines of the first core.)

**F10. Line 33.** "Compare a timing only with one from the same host and boot time"
- Kind: a term not defined where it is used (one word for one thing).
- Problem: the bullet says "the machine" and then "host". The fields that it lists name no host, so a worker cannot tell from two reports whether they come from the same host.
- Confidence: high.
- Fix, restate: "Compare a timing only with one that names the same CPU lines and the same boot time."

**F11. Line 33.** "Compare a timing only with one from the same host and boot time: ... Only a pair of timings taken in one run measures a difference."
- Kind: a sentence that reads two ways.
- Problem: if only a pair in one run measures a difference, a worker cannot tell what a comparison with an earlier timing of the same boot may conclude. It can read the new sentence as leave to report a speed-up across runs on one boot.
- Confidence: medium.
- Fix, restate: "Set a timing beside an earlier one only where both name the same CPU lines and boot time. Even then, report no difference: only a pair of timings taken in one run measures a difference." (If a comparison across runs of one boot may show something, the writer should name it.)

**F12. Line 33.** "two hosts with one model name can differ by 45%"
- Kind: a claim that a worker could not check.
- Problem: the number has no source that a worker can run, and the rule stands without it.
- Confidence: low.
- Fix, restate: "two machines with one CPU model name can differ much in speed."

**F13. Line 33.** "Compare a timing only with one from the same host and boot time"
- Kind: a gotcha left out.
- Problem: timings written before this rule name no boot time and no `cpu family` or `model`. A worker who meets one can compare on the model name alone, the case that the rule forbids.
- Confidence: low.
- Fix, restate: add "A timing that names no boot time is comparable with none."

### `references/revival-changes.md`

**F14. Line 19.** "Declare the narrower case as a functional method of the subtype, or give the function its own name."
- Kind: a coined phrase; a gotcha left out.
- Problem: "the narrower case" stands for "the more specific declaration". The same paragraph then names the case of a library type, as `Vector`. A program cannot add a method to the library's type, so there the first fix does not apply, and the sentence does not say so.
- Confidence: low.
- Fix, restate: "Declare the more specific operator as a functional method of `V`, or give the function another name. Where the method's trait is the library's, as `Vector`, give the function another name."

**F15. Line 19.** "**Silent defect (R-1385, R-1425):** walk can load such a function."
- Kind: a sentence that reads two ways.
- Problem: "can" reads as "sometimes" or as "is able to". The old text gave the condition. The new text gives none and no pointer, so a worker who meets a refusal from walk must search for the case.
- Confidence: medium.
- Fix, restate: "walk loads such a function, except in the case that `interpreter.md`, "What walk checks", names."

**F16. Line 19.** "Beside a method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too."
- Kind: a gotcha left out; a term used two ways ("a method" in a paragraph about functional methods).
- Problem: the sentence says nothing of a functional method of another library component, or of another component that the program imports. A worker cannot tell which case its program meets. This is the limit of F4.
- Confidence: medium.
- Fix, restate: "Beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too." Add the limit for other components, as in F4.

**F17. Line 32.** "walk refuses such a pair only with an empty cache, and loads it with a filled one (R-342)."
- Kind: a sentence that reads two ways; a gotcha left out.
- Problem: the next sentence uses "such a pair" for a pair in one component, so a worker can take the cache defect to cover that pair too. The sentence does not say how to empty the cache. A worker who writes a test that walk refuses the program, as the paragraph's "or walk refuses the program at load" leads it to, runs `harness-one.sh` with warm caches and sees the program load.
- Confidence: medium.
- Fix, restate: "Walk refuses a program's operator that overlaps the library's only when it analyses the library, and loads it when the library's entries come from the cache (R-342). To see the refusal, run with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh` (`interpreter.md`, "What walk checks")."

**F18. Line 32.** "but accepts it against an operator of `FortressLibrary` (R-918)."
- Kind: a term used two ways.
- Problem: the paragraph says "the library's operators" and "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number". The defect now says `FortressLibrary`. A worker cannot tell whether the array operators are in `FortressLibrary`, and so whether R-918 covers them.
- Confidence: low.
- Fix, restate: use one name in the paragraph. If the array operators are in `FortressLibrary`, say so once: "`FortressLibrary` declares `+`, `-`, `MIN` and `MAX` between an array and a number."

## 4. The undefined terms

- "host": `records.md`, line 33.
- "a trait of the program" (for "a program's own trait"): `interpreter.md`, line 90.
- "a quick microGPT program" (for "a quick check"): `interpreter.md`, line 172.
- `cpu family`, `model` (fields with no named source): `records.md`, line 33.
- "an empty cache", "a filled one" (which caches folder, and how to empty it): `revival-changes.md`, line 32.
- "the narrower case": `revival-changes.md`, line 19.

## 5. The gotchas

- A worker tests the Meet Rule refusal against the library's array operators with warm caches, and walk loads the program: `revival-changes.md`, line 32.
- A worker whose trait is in another library component, or in a component that the program imports, cannot tell whether walk refuses, loads, or runs the method: `interpreter.md`, line 90; `revival-changes.md`, line 19.
- A worker meets the case of `Vector`'s `+` and tries to add the operator to the library's type: `revival-changes.md`, line 19.
- A worker writes a compiled `ilkName` test on the compiler's prelude and asserts walk's names without knowing what the prelude gives: `interpreter.md`, line 154.
- A worker compares a timing with an earlier one that names no boot time, on the model name alone: `records.md`, line 33.
- A worker reports a speed-up between two runs of one boot, read from "Compare a timing only with one from the same host and boot time": `records.md`, line 33.
- A worker takes a timing while `mg-run.sh` keeps about six cores busy, because line 172 gives the load but not the step: `interpreter.md`, line 172.

## 6. The count

18 flags: high 1, medium 11, low 6. Lint hits: 0.
