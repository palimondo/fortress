# Cold read: fortress-repo, climb batch 41

Skill: `fortress-repo`, read as a worker new to the repository. Base: `de81d6fe6`. Head: `5648723171`.
Parts read: `references/compiler.md`, `references/gate.md`, `references/interpreter.md`, `references/revival-changes.md`, `references/tests-writing.md`. I read `SKILL.md` whole and each part whole, and judged only the changed text.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since de81d6fe6 .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/gate.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/revival-changes.md .claude/skills/fortress-repo/references/tests-writing.md

Output: none. Exit code 0. No lint hits.

## 2. What I would do differently, section by section

- `compiler.md`, "What the two paths share", "Dispatch" (lines 23-26). I would expect a compiled object to run a later supertrait's more specific overload, as walk does. For three kinds of overload, I would expect the less specific body. I could not tell what a "parametric operator" is, or which type "the type's own" static parameters belong to. I would not know what to write in a compiled program to avoid the wrong body.
- `compiler.md`, "Traps of the compiled path", the fork bullet (line 150). I would write a compiled test of parallelism over a range of more than 16 elements, and a longer one on the compiler's prelude. I could not tell whether the prelude needs 17 or 18 elements. I could not tell whether `FORTRESS_LOOP_CHUNK` is an environment variable or a Java property.
- `compiler.md`, "Traps of the compiled path", the last bullet (line 168). I would look at the "Dispatch" bullet. I could not tell from this line whether the compiled path dispatches none of these overloads or only some.
- `compiler.md`, "The checker's gaps", the `where` bullet (line 181). I would not rely on the checker to check a written static argument against a bound that names another static parameter. I could not build an example of the case from the sentence.
- `compiler.md`, "The checker's gaps", "Inference" (line 182). I would expect a DSL grammar that expands to `(fn x => ...)(a)` to compile once, and the next compile to refuse it. I would not know what a "later JVM" is, or what to write instead.
- `gate.md`, "What it writes" (line 7). I would add `# microgpt-compiled` lines to a landed summary only if my brief asks. I would guess the line form and which script's lines go under which prefix.
- `interpreter.md`, "The model program" (lines 179, 187). I would not expect the gate to run microGPT. I would run `mg-compiled.sh` in the background with the walk script's arguments. I would not know whether it overwrites the walk run's files in the same `<work-dir>`, whether it takes `full`, or whether it compiles the one library again after I edit the library. After the insertion, I would read "That last line" (line 189) as a line of the `mg-compiled.sh` paragraph.
- `revival-changes.md`, "Implementation limits" (deletion of the R-609 paragraph). Nothing. The rule for `[:b:c]` is now stated nowhere in the skill.
- `tests-writing.md`, "Names, comments, citations" (line 144). On both paths, I would write a test of parallelism over a range of more than 16 elements. On the compiler's prelude, I would have to open `compiler.md` to learn that this is not enough.

No changed section holds repair history. No changed section holds detail that changes no action.

## 3. The flags

### `references/compiler.md`

**C1. Line 23.** "If a later supertrait brings a more specific overload of an inherited name, the class gets a dispatch method for it."
- Kind: a sentence that reads two ways.
- Problem: "it" can be the name or the overload, so a worker cannot tell whether the class gets one dispatch method for the name or one for each overload.
- Confidence: low.
- Fix: restate: "If a later supertrait brings a more specific overload of an inherited name, the class gets a dispatch method for that name."

**C2. Line 23.** "The dispatch leaves out these overloads, and runs the less specific body (ledger R-1464):"
- Kind: register break (a thing as the subject of a verb of agency); a sentence that reads two ways.
- Problem: a worker cannot tell whether "these overloads" are only those of a later supertrait or any overload of the name, nor where the less specific body runs.
- Confidence: medium.
- Fix: restate: "The code generator leaves these overloads of a later supertrait out of that dispatch method. A call that one of them fits runs the less specific body instead (ledger R-1464):"

**C3. Line 25.** "a parametric operator;"
- Kind: a term not defined where it is used.
- Problem: a worker who knows Java and Scala cannot tell whether this is an operator with static parameters (which line 24 already covers), an operator whose name is an `opr` static parameter, or an operator of a generic trait.
- Confidence: high.
- Fix: define the term in the bullet. If it means what SKILL.md's `opr` kind suggests: "an operator whose name is an `opr` static parameter, as `opr ODOT` in a trait with `[\opr ODOT\]`;"

**C4. Line 26.** "an overload whose domain names a static parameter other than the type's own."
- Kind: a sentence that reads two ways.
- Problem: "the type" can be the compiled object's type or the later supertrait that declares the overload, so for `object O extends { A, B[\ZZ32\] }` a worker cannot tell whether `B[\T\]`'s `f(self, x: T)` is left out.
- Confidence: medium.
- Fix: restate with the type named, for example: "an overload whose parameter types name a static parameter that the compiled object's own declaration does not declare, as `T` of a later supertrait `B[\T\]`." The writer confirms which type is meant.

**C5. Lines 23-26.** The whole "Dispatch" change.
- Kind: a gotcha that the passage leaves out.
- Problem: a worker whose compiled program has one of the three kinds of overload gets the less specific body with no error, and neither this bullet nor the trap at line 168 says what to write instead.
- Confidence: medium.
- Fix: add the way around to the trap at line 168 (C8), as the other traps give one. For example, if it holds: "In a compiled program, declare such an overload in the object itself."

**C6. Line 150.** "The grain knob, `FORTRESS_LOOP_CHUNK`, is 16 where unset."
- Kind: a term not defined where it is used; register break (a coined phrase and a metaphor).
- Problem: a worker cannot tell what the knob controls, whether `FORTRESS_LOOP_CHUNK` is an environment variable or a Java property, or who sets it.
- Confidence: high.
- Fix: restate: "The environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs its bodies in index order. Where it is not set, the length is 16."

**C7. Line 150.** "A compiled parallel `for` runs its bodies at once only over a range longer than the knob. On the prelude, the range must be one longer."
- Kind: a sentence that reads two ways.
- Problem: "one longer" can mean one longer than the knob (17 elements) or one longer than a range longer than the knob (18 elements), so a worker can write a test over `0#17` that runs in index order on the prelude.
- Confidence: high.
- Fix: restate with numbers: "At the default length of 16, a compiled parallel `for` runs its bodies at once over a range of at least 17 elements, as `0#17`, on the one library, and of at least 18, as `0#18`, on the compiler's prelude." The writer confirms the numbers.

**C8. Line 168.** "The compiled path does not dispatch every overload that comes through a later supertrait ("What the two paths share", "Dispatch")."
- Kind: a sentence that reads two ways.
- Problem: "does not dispatch every" can mean "dispatches none" or "dispatches some but not all", and the first reading is the old rule.
- Confidence: high.
- Fix: restate: "For three kinds of overload that a later supertrait brings, a compiled call runs the less specific body with no error: an overload with static parameters of its own, a parametric operator, and an overload whose domain names another type's static parameter ("What the two paths share", "Dispatch")." Add the way around (C5).

**C9. Line 181.** "at a top-level call, a static argument against a bound that names a static parameter with no argument written (ledger R-1465)."
- Kind: a sentence that reads two ways.
- Problem: a worker cannot tell whether "with no argument written" belongs to the static parameter in the bound or to the call, nor how a call can write some static arguments and not others, so it cannot build the case.
- Confidence: medium.
- Fix: restate with an example, for example: "at a top-level call that writes its static arguments, a static argument whose parameter's bound names a static parameter that the call does not write, as `[\ZZ32\]` in `f[\ZZ32\](x)` for `f[\T extends List[\E\]\](x: T) where [\E\]`." The writer confirms the example.

**C10. Line 182.** "The checker accepts that form also where a DSL grammar expands to it. It refuses it if a later JVM reads the grammar's api back from `analyzed_cache/`: 'Could not determine all parameter types of function expression.' (ledger R-1468)."
- Kind: register break (a coined phrase, "a later JVM", and two "it"s); a gotcha that the passage leaves out.
- Problem: a worker cannot tell whether "a later JVM" is a later compile in a new process or a later step of the same compile, and is not told that a compile with an empty cache passes and the next one fails, nor what to write instead.
- Confidence: medium.
- Fix: restate: "The checker accepts that form also where a DSL grammar expands to it, but only in the compile that analyses the grammar's api. A later compile, in a new JVM, that loads that api from `analyzed_cache/` refuses it: 'Could not determine all parameter types of function expression.' (ledger R-1468). So a test of such a grammar passes on an empty cache and fails on the next run." Then add the way around, if there is one.

### `references/gate.md`

**G1. Line 7.** "A landed summary can also end with `# microgpt-walk` and `# microgpt-compiled` lines. They are the `VERDICT:` and `rc=` lines of the microGPT checks (`interpreter.md`, "The model program"), run on the landed tree."
- Kind: a sentence that reads two ways.
- Problem: a worker must guess which script's lines go under which prefix, and the form of a line, where step 7 gives the exact prefix with its space.
- Confidence: low.
- Fix: restate: "A landed summary can also end with the microGPT checks run on the landed tree (`interpreter.md`, "The model program"). Put `# microgpt-walk ` before each `VERDICT:` and `rc=` line that `mg-run.sh` writes, and `# microgpt-compiled ` before each one that `mg-compiled.sh` writes."

### `references/interpreter.md`

**I1. Lines 187 and 189.** The new paragraph "To check the three programs compiled on the one library, run `mg-compiled.sh`, ..." now stands between "its last line starts with `rc=0`" (line 185) and "That last line is the check's time line." (line 189).
- Kind: the change makes unchanged text wrong (a sentence that reads two ways).
- Problem: a worker reads "That last line" as the last line of the `mg-compiled.sh` paragraph, about compiling the one library, and loses the antecedent, the `rc=` line.
- Confidence: high.
- Fix: move the new paragraph to the end of the section, after the bullet "If you change a line of the model". Or restate line 189: "A check's last line, the `rc=` line, is its time line."

**I2. Line 187.** "run `mg-compiled.sh`, beside `mg-run.sh`, with the same arguments. ... It writes the same lines."
- Kind: a sentence that reads two ways; a gotcha that the passage leaves out.
- Problem: a worker cannot tell whether the script writes the same files, `<work-dir>/<name>.txt`, so that a run in the walk run's `<work-dir>` overwrites the walk verdicts, nor whether "the same arguments" includes `full`, nor whether the time-line comparison of line 189 applies to it.
- Confidence: medium.
- Fix: restate: "It takes `<work-dir> <label> [threads]`, and writes the same `VERDICT:` and `rc=` lines to `<work-dir>/<name>.txt`. Give it a `<work-dir>` other than the walk run's." Add whether it takes `full` and whether its time line is compared. The writer confirms each.

**I3. Line 187.** "If `<work-dir>/../onelib-jars` holds no compiled one library, the script first compiles one, for up to about 8 minutes."
- Kind: a gotcha that the passage leaves out.
- Problem: a worker who edits the library or the compiler and runs the script again cannot tell whether the script compiles the jars again, so it can check the old library and report a stale verdict.
- Confidence: medium.
- Fix: add one sentence, for example: "The script does not compile them again after an edit. After an edit of the library or of the compiler, delete `<work-dir>/../onelib-jars` first." The writer confirms the behaviour.

**I4. Line 187.** "To check the three programs compiled on the one library, run `mg-compiled.sh`, ..."
- Kind: a sentence that reads two ways.
- Problem: the walk check at line 179 runs "when your brief asks for it", but this sentence gives no condition, so a worker can read it as a step after every change and spend 8 minutes or more on it.
- Confidence: low.
- Fix: restate: "When your brief asks for the compiled check, run `mg-compiled.sh`, beside `mg-run.sh`, ..."

### `references/revival-changes.md`

**R1. After line 122 (old lines 123-124, deleted).** "**Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.** `[:b:c]`, ... counts from the left end of the axis, so `"abcdef"[:3:2]` is `"ac"`. Walk gives `"bd"` ..."
- Kind: a gotcha that the passage leaves out.
- Problem: the deletion drops the rule with its defect, so a worker who meets a team test or an old note that expects `"bd"` finds no rule in the skill.
- Confidence: low.
- Fix: if the team's code or tests gave `"bd"`, keep the rule alone, without the defect: "**An implicit strided subscript counts from the left end.** `[:b:c]`, with the upper bound `b` and the stride `c`, counts from the left end of the axis, so `"abcdef"[:3:2]` is `"ac"`." Otherwise no change.

### `references/tests-writing.md`

**T1. Line 144.** "The grain knob, `FORTRESS_LOOP_CHUNK`, is 16 where unset."
- Kind: a term not defined where it is used; register break (a coined phrase and a metaphor).
- Problem: as C6, a worker cannot tell what the knob controls, or whether it is an environment variable or a Java property.
- Confidence: high.
- Fix: restate as in C6: "The environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs its bodies in index order. Where it is not set, the length is 16."

**T2. Line 144.** "On both paths, a parallel range no longer than the knob, as `0#16`, runs its bodies in index order."
- Kind: register break (a coined phrase, "parallel range"); a sentence that reads two ways.
- Problem: a worker cannot tell whether the rule covers a reduction or a comprehension over a range, or only a `for` loop, which is what `compiler.md` line 150 names.
- Confidence: low.
- Fix: restate: "On both paths, a parallel `for` over a range no longer than that length, as `0#16`, runs its bodies in index order." Add reductions and comprehensions if the rule covers them.

**T3. Line 144.** "A test of parallelism needs a longer range. For the compiler's prelude, see `compiler.md`, "Traps of the compiled path"."
- Kind: a gotcha that the passage leaves out.
- Problem: a worker who writes a compiled test over `0#17` for the compiler's prelude sees its bodies run in index order, because the number for the prelude is only in `compiler.md`.
- Confidence: low.
- Fix: restate: "A test of parallelism needs a range of at least 17 elements, and of at least 18 on the compiler's prelude (`compiler.md`, "Traps of the compiled path")." The writer confirms the numbers, as in C7.

## 4. The undefined terms

- "parametric operator": `compiler.md`, line 25.
- "grain knob": `compiler.md`, line 150 (also `tests-writing.md`, line 144).
- "a later JVM": `compiler.md`, line 182.
- "parallel range": `tests-writing.md`, line 144.

## 5. The gotchas

- A compiled program with one of the three left-out overloads of a later supertrait runs the less specific body with no error, and no part says what to write instead: `compiler.md`, lines 23-26 and 168.
- A compiled test of parallelism over `0#17` on the compiler's prelude runs its bodies in index order, because "one longer" reads two ways: `compiler.md`, line 150; `tests-writing.md`, line 144.
- A DSL grammar that expands to `(fn x => ...)(a)` compiles on an empty cache and is refused on the next run, and the worker takes it for a defect of its own change or a flaky test: `compiler.md`, line 182.
- `mg-compiled.sh` run in the walk run's `<work-dir>` can overwrite the walk verdicts: `interpreter.md`, line 187.
- `mg-compiled.sh` run again after an edit of the library or of the compiler can check the old jars in `<work-dir>/../onelib-jars`: `interpreter.md`, line 187.
- "That last line" now follows the `mg-compiled.sh` paragraph, so a worker loses which line is the time line: `interpreter.md`, line 189.
- A worker who meets a team test that expects `"bd"` from `"abcdef"[:3:2]` finds no rule now: `revival-changes.md`, after line 122.

## 6. The count

- Flags: 19. High: 6 (C3, C6, C7, C8, I1, T1). Medium: 7 (C2, C4, C5, C9, C10, I2, I3). Low: 6 (C1, G1, I4, R1, T2, T3).
- Lint hits: 0.
