# Cold read 2: r2-tree/clean.txt

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and look-ups in `references/compiler.md`, `records.md`, `tests-running.md`, `library.md`, `interpreter.md`, `tests-writing.md`. Nothing else was read. All seven entries are facts.

---

## F-373 "The compiled path runs `label` and `exit` ..."

**Established:** On the compiled path, `label` blocks and `exit` work. Each time a label block is evaluated, `CodeGen.forLabel` makes a new target for that evaluation. It also sets up a handler that catches the exits naming that target. `exit` is compiled (`CodeGen.forExit`) as a throw of `LabelExit.of(value, target)`. So an exit leaves one dynamic evaluation of its block, not "any block with that label". It works from inside a loop body and from another task. A function expression or task whose body exits captures the target as it captures an immutable variable. When an exit passes a group of forked tasks, the group first waits for every task it forked. At four threads, every forked iteration of a parallel `for` runs to its end or to its own exit. The label's value is then the exit of the first arm in the arms' order. At one thread, the iterations after the exiting one do not run. No `catch` clause catches an exit. An exit out of an `atomic` block commits the transaction (F-401). As a result, the one library's `Indexed.indexOf` compiles in its own form. Its copy, `Holder.indexOf` in the test, shows this.

The two paths answer two cases differently. The specification settles neither, and the curator has not decided either compiled answer:
- A label block evaluated again inside itself (recursion, for example). The compiled exit leaves the evaluation in which the exit's function was made (R-1042).
- An exit that runs after its label block has completed. Compiled, it is an uncaught `LabelExit` that ends the program (R-1041).

Separately, under walk a `catch` of `Exception` takes an exit, and the specification says it should not (R-1040).

**Conditions:** Only the compiled path. The parallel behaviour is stated for four threads and for one thread only. Three known limits remain:
- A `finally` clause on the exit's way out does not run (R-890).
- A label block as a call's argument after the first fails JVM verification (R-322).
- A label block whose value joins a numeral with a number (it ends in a numeral, and an `exit with` gives it a number) stops the code generator (R-340). P-50 says the numeral should instead take the label's expected type.

**Consequence:** A worker can use `label`/`exit` in compiled programs, including exits from loop bodies, closures and forked iterations. A worker must not:
- assume that sibling iterations stop at four threads;
- rely on `finally` running on an exit's way out;
- rely on either undecided answer (re-entered blocks, exits after completion), since neither the specification nor the curator settles them;
- write the R-322 or R-340 shapes.

`catch` cannot intercept an exit on the compiled path. An exit leaving `atomic` commits.

**Evidence:** `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. Detail is in `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

**Could not resolve:**
- "A group of forked arms joins the arms that it forked before the exit passes it": unclear wording. "arms" is not defined in the skill. I read it as "forked tasks" (compiler.md defines "to fork"). "joins" here means fork/join waiting. Later in the same entry, "joins a numeral with a number" means the type join (SKILL.md: "the join, the least common supertype"). Two senses of "join" in one entry.
- "the exit of the first arm in the arms' order": unclear wording. It can be read as the first arm in fork or iteration order that exited, or the first in some other order (completion). I take fork/iteration order, but the entry does not say so.
- "at four threads ... at one thread ...": unclear limit, not a missing concept. The entry does not say what happens at two or three threads, or whether "four" stands for "more than one".
- "So the one library's `Indexed.indexOf` compiles in its own form (the test's `Holder.indexOf`)": readable two ways. (a) The library method itself now compiles on the compiled path. (b) Only a copy of its form, `Holder.indexOf` in the test, was compiled. That would show the form compiles while the library method itself was not compiled. The parenthesis suggests (b).
- "The two paths answer two cases differently": unclear wording. The entry gives only the compiled answer in each case, not walk's. For the first case (R-1042), walk's answer is nowhere in what I may read. For the second, compiler.md says walk's `catch` of `LabelException` takes it, but this entry does not say so.
- "compiled the one in which the exit's function was made": elliptical wording ("the compiled path answers ..."). "the exit's function" presumably means the function expression whose body holds the exit. The entry does not say what happens when the exit is written directly in the block with no function between.
- "Three limits stand, each with its test": the tests are not named, so a worker cannot find them from this entry.

---

## F-374 "A compiled object's `var` field lives in a cell that the object holds."

**Established:** On the compiled path, an object's `var` value parameter or `var` field is a `MutableFValue` cell, held in a `public final` JVM field and made by the constructor. Each read and write calls `BaseTask.inATransaction()`. Inside a transaction the access goes through the transaction; otherwise it goes to the cell. The generated code is the same as for a top-level `var`. A loop body or function expression inside one of the object's methods captures the cell itself. This design is the default the batch planner chose (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"), and the curator has not decided it. Results:
- an `atomic` block tracks `var` fields;
- every access to a `var` field pays the transaction check, outside `atomic` too (R-641);
- a field without `var` holds its value directly, with no check.

**Conditions:** Compiled path only. Only `var` fields and `var` value parameters. The design is provisional, because the curator has not decided choice A1. Also, a `value` object with a `var` field is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112). The specification forbids such an object, but nothing refuses it. R-112 gives the cause and names the library's one such object.

**Consequence:**
- A change to the transaction's handling of variables reaches `var` fields too, with no second edit.
- A worker who adds a new kind of nested context must make it capture a `var` field's cell the same way it captures a top-level `var`'s.
- A worker should not give a value object a `var` field.
- A worker should not rely on `===` for such objects.
- A worker should expect the per-access cost of the transaction check on `var` fields.

**Evidence:** Tests `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. Detail is in `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

**Could not resolve:**
- "the batch planner's default": unclear wording, and the term is not in the skill. I read it as the option the planner of climb batch 31 took when the curator had not chosen. Who or what the batch planner is, I cannot tell. The path `coordinator/CLIMB-BATCH-31.md` is presumably relative to `explorations/`.
- "a new kind of nested context must capture a var field's cell as it does a top-level `var`'s": readable two ways. A top-level (component-level) variable would not normally need capturing by a nested context. So either top-level vars really are captured (as cells passed in), or "top-level" here means a local variable at a function's top level. The skill does not settle which. What counts as a "nested context" is also not defined. I take it to mean anything compiled as a separate method or closure, such as loop bodies, function expressions and tasks.
- "by the code of a top-level `var`": slightly elliptical. I read it as "using the same generated code as for a top-level `var`".
- The `V(1) === V(1)` sentence does not repeat "on the compiled path". The entry's subject implies it, and compiler.md confirms it, but read alone it could seem to hold on both paths.

---

## F-112 "The test corpora cite the specification by file and section, never by line."

**Established:** Test comments cite the specification by `.tex` file and by section heading, not by line number. In the specification's library chapters, a citation also names the trait or method entry. When a rung renames or removes a cited section, it updates the citation in the same commit. No test comment in `ProjectFortress/`'s `tests`, `compiler_tests`, `library_tests`, `other_compiler_tests` or `parser_tests` names a `.tex` file with a line number. One exception remains: a bare `:400-401` after the section that `compiler_tests/IntLiteralWrapRepairR2.fss` cites, left as it was.

**Conditions:** "Never by line" is checked over all five folders by one grep, which matches `.tex:` followed by digits. Two narrower checks:
- "Names the heading" is checked only for the citations of `tests`, `compiler_tests` and `library_tests` that existed at `dc0eee2fe`.
- Tests written since were not checked, and some of them cite a file alone, with no section.

So the "by file and section" half of the title is not true for every test.

**Consequence:** A worker writing a test cites the specification by file and section heading, plus the trait or method entry in library chapters, never by line. A worker who renames or removes a cited section updates the test citations in the same commit. A worker cannot assume every existing test names a section.

**Evidence:** `grep -rnE '\.tex:[0-9]+'` over the five folders prints nothing, as observed. The heading claim was read in the message of `dc0eee2fe`, which gave each line citation of `tests`, `compiler_tests` and `library_tests` its heading. Not checked for later tests.

**Could not resolve:**
- "A rung": the term is not defined in the skill, which uses it without definition. From context (`compile-ladder/rung-...`) I take it to be one unit of work in the compile ladder.
- "A rung that renames or removes a cited section updates the citation in the same commit": readable two ways, as a rule a worker must follow, or as a description of what rungs have done. It sits in FACTS, not POSITIONS, so its force is unclear.
- "One bare `:400-401` stays ..., left as it was": readable two ways. Either it was deliberately kept and a worker must leave it, or it is a known leftover that a worker may remove. "bare" presumably means "with no file name before it", so the grep misses it.

---

## F-162 "Citing `Specification/library/apis/*.tex` as an independent standard is circular."

**Established:** The specification's library part is "largely automatically generated from the API code" (`structure.tex`). The build renders the API listings (`apis/*.tex`) from the `.fsi` files of `Library/` and `ProjectFortress/LibraryBuiltin/`. The listings are not in the tree. So a listing cannot justify an edit of an `.fsi` file: the edit itself changes the listing in the next built PDF.

**Conditions:** Only the generated API listings. The rest of the library part (the "largely" leaves a part not generated) is not covered. `Specification/library/apis/` is absent from the tree.

**Consequence:** To justify or describe an `.fsi` edit, cite the `.fsi` line, not the rendered listing.

**Evidence:**
- Read in `Specification/library/structure.tex`, "Structure of the Fortress Libraries".
- Read in `Specification/library/default-libraries.tex`, which inputs the listings.
- Read in `Specification/fortress/build.xml`, whose `library.api.home` and `library.builtin.home` name the two folders.
- `Specification/library/apis/` is absent, as observed.

**Could not resolve:**
- Unclear limit: the entry does not say whether a listing in an older built specification, such as the frozen 1.0 PDF or `Specification-1.0-frozen/`, which records.md mentions, is also circular. Such a listing was rendered from the team's `.fsi` files at the time, not from the current ones.
- "largely": unclear limit. Which parts of the library chapters are hand-written, and so can still be cited as a standard, is not said.

Otherwise clear.

---

## F-283 "The 52 programs of the team's `DemoTests` reach their end under walk."

**Established:** Each of the 52 demo programs listed by `DemoTests` reaches its end under walk: it exits 0 and prints no "fail". The conditions of each run:
- run one at a time from `ProjectFortress/demos`;
- a 600 s limit;
- empty standard input;
- `wordcount2` is run from the tree's root;
- `tennisRanking` is given the three files that `FileTests`'s `InterpreterTest` gives it (`tennis050307`, `tennis051707`, `tennisGames`).

No suite runs the demos. P-79 is the position that they keep running. `Generator2Demo` can stop with `IntegerOverflow` on some of its random data. One such stop in a run is not a regression (R-986 gives the cause and a workaround). On the compiled side, the compiled checker refuses `trips.fss` (R-817).

**Conditions:** Walk only. Observed on the code of `4445d848b`, with the demo driver. There is no gated test.

**Consequence:** A worker whose change can affect walk runs the demo driver from `compile-ladder/rung-team-demos/REPORT.md` section 13. The driver must print 'demos: 52 run, 52 reached their end' (P-79). A single `Generator2Demo` `IntegerOverflow` stop is not by itself evidence of a regression.

**Evidence:**
- The driver's output on `4445d848b`: 'demos: 52 run, 52 reached their end'.
- Detail is in the same report, section 3, and in `compile-ladder/climb-batch-27/REPAIR-review.md`, section 2.

**Could not resolve:**
- "one such stop in a run is not a regression": unclear wording. It does not say what to do next: rerun, apply R-986's workaround, or accept 51/52. It also does not say whether two stops, or a stop on rerun, would count as a regression. The required line "52 reached their end" cannot appear when it stops.
- "Of the 52, the compiled checker refuses `trips.fss`": readable two ways. (a) The other 51 pass the compiled checker. (b) Only `trips.fss` is known to be refused, and the others are untested on the compiled path.
- "given the three files": slightly vague (as arguments, presumably). The driver settles it, so this is minor.
- "section 13" here, while tests-running.md names the driver's section "Commands worked out". Presumably the same section. Not a blocker.

---

## F-23 "A comment placed after a declaration that ends in an expression or a type becomes part of that declaration's source span ..."

**Established:** When the parser's `createSpan` computes where a declaration ends, it steps back over space characters only. A comment after a declaration that ends in an expression or a type therefore stays inside that declaration's source span, whether the comment is on the same line or after a blank line. So does the unambiguous name the parser derives from the span. A declaration ending in `end` is not affected. This is a defect (R-359). Its effect is that a library edit touching only comments can change the syntax tree. Only diagnostics and the location-derived names change.

**Conditions:** Declarations ending in an expression or a type, with a trailing comment. Exactly which grammar productions take in the comment was not traced. The parser is shared by walk and the compiled path (SKILL.md), so I take it to hold on both.

**Consequence:** A worker comparing parse trees or diagnostics before and after an edit that changes comments must first map the positions back to the old lines. A worker should not take a changed tree after a comment-only edit as a real change.

**Evidence:**
- The spans observed by the rung's probe.
- `createSpan` read in the code.
- Not traced: which productions take in the comment.
- Detail is in `compile-ladder/rung-library-comments/REPORT.md` section 6, D1.

**Could not resolve:**
- "the unambiguous name that the parser derives from it": a concept I lack in depth. library.md repeats the phrase without defining it. I take it to be a generated name, built from the source location, that tells declarations apart (such as overloads).
- "steps back over the space character only": readable two ways, as the space character alone (so not tabs or newlines) or as whitespace in general. The "after a blank line" case suggests newlines are not stepped over either, but the entry does not say so.
- "though only diagnostics and the names derived from a location change": unclear limit. The claim that nothing else changes sits beside "which productions take in the comment was not traced". How firmly it holds is not said.

---

## F-235 "The compiled checker memoizes formula reduction, exclusion questions, type lookup by name and the normalization of arrow types."

**Established:** The compiled static type checker has four memos (caches):

1. **Formula reduction** is memoized on the analyzer (`cacheReduce`).
2. **Exclusion questions** asked from an empty cycle history are memoized, with inference variables renamed apart (`cacheExclusions`). Where an answer read no context, it is shared through the trait table (`sharedExclusions`).
3. **Type lookup by name** is done once per trait table (`cacheTypeCons`).
4. **Normalized arrow types** are memoized (`normalizeArrowTypeMemo` in `TypeAnalyzer.scala`). This memo is the team's own. Its key includes the arrow type's static parameters, so a generic function's type is not confused with an instance written the same way.

The first three memos' keys hold every input their answers read. "These two memos" mark answers that read the context, and keep no answer that opened a size. The arrow memo also marks answers that read the context, but it keeps every answer, opened size or not.

Each memo has a switch, on by default: `fortress.analyzer.reduce.cache`, `fortress.analyzer.exclusion.cache`, `fortress.analyzer.typecons.cache`, `fortress.analyzer.normalize.arrow.cache`. With the first three on, the count stage went from 437 s to 97 s in one session, with equal tables and outputs. Audits that recomputed every reused answer found 0 differences.

**Conditions:** The first three memos are a worker's choice that the curator has not decided (`rung-solver-speed/REPORT.md` section 13). This entry does not cover:
- the trait table's other memos (F-65);
- the overloading checker's memo (F-43);
- the analyzer's subtype and excludes memos (`fortress.analyzer.subtype.cache`, `fortress.analyzer.excludes.cache`);
- the analyzer's other normalize memos.

The 437 s / 97 s timing is from one session. The entry does not name the machine.

**Consequence:**
- A worker who changes what one of these answers reads must keep the memo's key complete, or switch the memo off with its property.
- The memos can be switched off to check whether a result depends on them.
- The first three may change if the curator decides otherwise.
- Their gating tests must stay green.

**Evidence:**
- Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`. The arrow memo's key is gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`.
- The timing and the audit are as stated above.
- `walkArrowType` was read.
- That the arrow memo is the team's was read in the history.
- Detail is in `compile-ladder/rung-solver-speed/REPORT.md` sections 1, 4, 6, 7, and in `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`.

**Could not resolve:**
- "These two memos mark an answer that read the context, and keep none that opened a size": readable two ways. "These two" could be `cacheExclusions` and `sharedExclusions` (the two just named), or the reduction and exclusion memos. Under the first reading, what the reduction memo does with context and opened sizes is not stated.
- "opened a size": a language/checker concept I lack. It is not in the skill. Sizes are static parameters of kind nat/int, but what "opening" one means (instantiating it with a fresh variable?) I cannot tell. The concept matters because it is the difference between the arrow memo and the others.
- "read the context" / "the context": a concept I lack. I take it to be the typing environment, such as the bounds of type variables in scope. What "marks" means (a flag on the cached answer?) and what the mark is used for are not said.
- "cycle history": a concept I lack. It is presumably the stack of exclusion questions in progress, used to stop cycles.
- "formula reduction": a concept I lack. I take it to be the simplification of the inference solver's constraint formulas.
- The arrow memo's key: the entry says the first three memos' keys hold every input. It does not say whether the arrow memo's key does too, though that memo keeps answers that read the context or opened a size. I cannot tell whether that is a known soundness gap or fine.
- "exclusion questions" (`fortress.analyzer.exclusion.cache`, covered here) and "the analyzer's ... excludes memos" (`fortress.analyzer.excludes.cache`, not covered): two memos with near-identical names. How they differ is not said, so a worker can confuse them.
