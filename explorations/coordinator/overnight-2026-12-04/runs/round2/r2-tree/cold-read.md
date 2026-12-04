# Cold read: round 2, r2-tree

Read: `runs/round2/r2-tree/clean.txt` (7 entries, all facts). Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and look-ups by grep in `references/compiler.md`, `tests-running.md`, `library.md`, `exploring.md`, `records.md` (never `revival-changes.md` or `sources.md`). Nothing else was read: no record entry, ledger row, report or git history. Cited numbers (R-, P-, F-) are judged only by the words the entry gives them.

---

## F-373 "The compiled path runs `label` and `exit` ..."

**Established:** The compiled path can now compile `label` blocks and `exit`. An exit is a Java exception, `LabelExit`, that identifies one particular run (dynamic instance) of its label block. Each time a label block is evaluated, `CodeGen.forLabel` makes a fresh target and installs a handler that takes only the exits naming that target. `CodeGen.forExit` throws `LabelExit.of(value, target)`. An exit reaches its label from inside a loop body and from another task. A function expression or task whose body exits captures the target the way it captures any immutable variable. When an exit leaves a group of forked parallel parts ("arms"), the group first waits for the arms it already forked. At four threads, every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the value of the exit from the first arm in the arms' order. At one thread, the iterations after the exit do not run. No `catch` clause takes an exit. An exit out of an `atomic` block commits the transaction (F-401). As a result, the one library's `Indexed.indexOf` compiles as written, shown by a copy of it in the test (`Holder.indexOf`).

The paths disagree in three places. The specification settles neither of the first two, and the curator has not decided them:
- A label block evaluated again inside itself (recursion): the compiled exit leaves the evaluation in which the exit's function was made (R-1042).
- An exit that runs after its label block has completed: compiled, it is an uncaught `LabelExit` that ends the program (R-1041).
- Walk lets a `catch` of `Exception` take an exit. The specification does not allow that (R-1040), so here walk departs from the specification.

**Conditions:** On the compiled path. The thread-count behaviour differs: at four threads the other forked iterations run on, and at one thread they do not. Three known limits: a `finally` between the exit and its label does not run (R-890); a label block as a call's argument after the first fails JVM verification (R-322); a label block whose value joins a numeral with a value of a number type stops the code generator (R-340). The curator's position is that the numeral should take the label's expected type (P-50).

**Consequence:** A worker can use `label`/`exit` in compiled code, from loops, closures and tasks. Code must not rely on whether iterations after an exit run (it depends on the thread count), and must not rely on `finally` running on an exit. It must not catch an exit, and must not use the two unsettled cases or the three limits. Walk's catch of an exit by `Exception` is a walk defect against the specification.

**Evidence:** The test `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`; `LabelExit.java` named in the runtime. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

**Could not resolve:**
- "arms", "a group of forked arms": a term the entry does not define and the skill does not use (the skill says "fork" only). I read it as the parts of a parallel construct that run as tasks (iterations, tuple elements, arguments). Unclear wording.
- "every forked iteration ... runs to its end": two readings. (a) At four threads every iteration of the loop runs. (b) Only the iterations already forked when the exit is thrown run, and later ones may not. "joins the arms that it forked" points to (b), but the sentence can be read as (a). Unclear wording.
- "the first arm in the arms' order": first in the iteration (index) order, or first to exit in time? "the arms' order" suggests index order, but the entry does not say what the order of a parallel `for`'s arms is. Unclear wording.
- "The two paths answer two cases differently": the entry gives only the compiled answer for each case, not walk's. A worker cannot tell what walk does without the rows. (The skill's `compiler.md` says walk lets a `catch` of `LabelException` take a late exit, which covers R-1041; nothing covers R-1042.) Missing content, not a language concept.
- "what an exit is after its label block has completed": odd wording for "what happens to an exit". Readable, but unclear wording.
- "the exit's function": the function expression that contains the exit, I take it. Readable.
- "compiles in its own form (the test's `Holder.indexOf`)": does the library's own `Indexed.indexOf` compile (under `FORTRESS_LIBRARY=one`), or only a copy of its form in the test? Unclear wording.
- "the curator has not decided the compiled answers": the entry does not say whether a test may assert them. (The skill's pattern elsewhere is "Assert neither path's answer in a test"; I assume that holds here but the entry does not say so.)
- "Three limits stand, each with its test": the tests are not named, only the rows.
- R-322's limit: the skill adds "unless the arguments fork"; the entry omits that. A minor gap.

---

## F-374 "A compiled object's `var` field lives in a cell that the object holds."

**Established:** On the compiled path, an object's `var` field or `var` value parameter is stored in a `MutableFValue` cell. The cell sits in a `public final` JVM field, and the constructor makes it. Each read and write asks `BaseTask.inATransaction()`. Inside a transaction it goes through the transaction, and otherwise to the cell, with the same code as a top-level `var`. A loop body or function expression inside the object's method captures the cell itself, not a copy of the value. A field without `var` holds its value directly and has no check. Using a cell is the default of the batch planner (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"). The curator has not decided it.

**Conditions:** Compiled path only. The design is provisional: the curator has not decided it. Every access of a `var` field pays the transaction check, outside `atomic` too (R-641, a cost). A `value` object with a `var` field (the specification forbids it, but nothing refuses it) is not strictly equivalent to another one built alike: `V(1) === V(1)` is `false` (R-112, which holds the cause and the one library object of that kind).

**Consequence:** An `atomic` block tracks `var` fields. A change to how the transaction handles variables reaches fields too, with no second edit. A new kind of nested context in the code generator must capture a `var` field's cell, as it does for a top-level `var`. Do not give a `value` object a `var` field.

**Evidence:** Tests `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

**Could not resolve:**
- "the batch planner": not defined in the skill. A person, an agent role or a tool? I infer it is whoever planned a "climb batch" of work, but cannot tell. Unclear wording, or a project term not in the skill.
- "Forks the batch takes": here "fork" means a choice between designs, but the skill uses "fork" for running as parallel tasks, and this entry is about tasks and transactions. The section name reads two ways. Unclear wording.
- "which the curator has not decided": the entry does not say what that means for a worker. Is the cell design settled enough to build on, or may it change? Who may change it?
- "by the code of a top-level `var`": I read it as "using the same generated code as a top-level `var`". Slightly odd wording, readable.
- "the transaction's variable code": I read it as the code that reads and writes a variable through the transaction. Readable.
- "a new kind of nested context": I read it as a construct that the code generator compiles to its own method or closure (like a loop body or function expression). Readable.
- `coordinator/CLIMB-BATCH-31.md`: relative path, I assume under `explorations/`. Minor.

---

## F-112 "The test corpora cite the specification by file and section, never by line."

**Established:** Test comments cite the specification by `.tex` file and section heading, never by line number. In the library chapters a citation names the trait or method entry too. No test has `.tex:<number>`: the grep `\.tex:[0-9]+` over `ProjectFortress/tests`, `compiler_tests`, `library_tests`, `other_compiler_tests` and `parser_tests` prints nothing. One exception: `compiler_tests/IntLiteralWrapRepairR2.fss` has a bare `:400-401` after the section it cites (bare, so the grep misses it), left as it was.

**Conditions:** The five test folders named. Other test folders (for example `one_library_tests/`, which the skill names) are not covered.

**Consequence:** Cite the specification in a test by file and heading (and the trait or method entry in the library chapters), never by line. A rung that renames or removes a cited section updates the citation in the same commit.

**Evidence:** The grep, observed. That tests name the heading is read in the message of commit `dc0eee2fe`, which replaced each line number with its heading. That half is taken from a commit message, not checked on the tests.

**Could not resolve:**
- "rung": not defined in the skill. From folder names (`compile-ladder/rung-*`) I infer it is one unit of work on the compile ladder. A project term not in the skill.
- "A rung that renames or removes a cited section updates the citation in the same commit": is it a rule a worker must follow, or a description of what rungs did? I read it as a rule, but it sits in a fact. Unclear wording.
- "left as it was": was it kept on purpose, or simply not fixed? May a worker fix it? Unclear wording.
- The four folders other than `ProjectFortress/tests` are given without a prefix. I assume `ProjectFortress/`. Minor.

---

## F-162 "Citing `Specification/library/apis/*.tex` as an independent standard is circular."

**Established:** The specification's library API listings are not an authority separate from the code. The team wrote that the library part is "largely automatically generated from the API code". The build renders these listings from the `.fsi` files of `Library/` and `ProjectFortress/LibraryBuiltin/`, and the listings are not in the tree.

**Conditions:** The generated API listings of the library part. Other parts of the specification are not affected.

**Consequence:** A listing cannot justify an edit of an `.fsi` file, because that edit changes the listing in the next built PDF. Cite the `.fsi` line instead.

**Evidence:** Read in `Specification/library/structure.tex` ("Structure of the Fortress Libraries"), in `Specification/library/default-libraries.tex`, which inputs the listings, and in `Specification/fortress/build.xml`, whose `library.api.home` and `library.builtin.home` name the two folders.

**Could not resolve:**
- "the listings are not in the tree": the title names `Specification/library/apis/*.tex` as if they are files someone could cite. I read it as "generated at build time, not committed", so the files exist only after a specification build (the skill's `ant genSource`). Readable, but a short "generated by the build" would remove the doubt.
- "Cite the `.fsi` line": by line number, unlike F-112's rule for the specification. No conflict, since F-112 is about the `.tex` files, but a reader may stop on it.
- Clear otherwise.

---

## F-283 "The 52 programs of the team's `DemoTests` reach their end under walk."

**Established:** Each of the 52 demo programs that `DemoTests` lists, run under walk one at a time from `ProjectFortress/demos`, exits 0 and prints no "fail" within 600 s, with empty input. Two exceptions to the setup: `wordcount2` runs from the tree's root, and `tennisRanking` gets the three files that `FileTests`'s `InterpreterTest` passes it (`tennis050307`, `tennis051707`, `tennisGames`). On the code of commit `4445d848b` the driver printed 'demos: 52 run, 52 reached their end'.

**Conditions:** Walk only. `Generator2Demo` can stop with `IntegerOverflow` on some of its random data, and one such stop in a run is not a regression (R-986, its cause). The compiled checker refuses `trips.fss` (R-817). No suite runs the demos, and no gated test covers this.

**Consequence:** P-79 (the curator's position) requires the demos to keep running. A worker checks them with the driver in `compile-ladder/rung-team-demos/REPORT.md` section 13. A single `Generator2Demo` `IntegerOverflow` is not counted as a regression.

**Evidence:** The driver's output on `4445d848b`. Detail: the same report, section 3; `compile-ladder/climb-batch-27/REPAIR-review.md`, section 2.

**Could not resolve:**
- "one such stop in a run is not a regression": the skill (`tests-running.md`) says the driver's last line must read '52 run, 52 reached their end'. With a `Generator2Demo` stop it reads 51. Does the worker accept 51 when the one failure is `Generator2Demo`'s `IntegerOverflow`, or rerun that demo until it passes? Unclear wording.
- "The compiled checker refuses `trips.fss` (R-817)": why is this here? Is `trips.fss` one of the 52, and does it mean that only walk runs the demos (a limit), or is it an aside? Unclear wording.
- `FileTests`, `InterpreterTest`: Java test classes not in the skill. Readable as the team's JUnit runner that passes the demos their arguments.

---

## F-23 "A comment placed after a declaration that ends in an expression or a type becomes part of that declaration's source span ..."

**Established:** If a declaration ends in an expression or a type (not in `end`), a comment written after it is taken into the declaration's source span, and so into the unambiguous name that the parser makes from the span. The cause given: the parser's `createSpan` steps back over spaces only, not over comments. A declaration that ends in `end` is unaffected (R-359 holds the defect and its example).

**Conditions:** Declarations that end in an expression or a type. Which grammar productions take in the comment was not traced.

**Consequence:** An edit of the library that only changes comments can change the syntax tree. Before comparing parse trees or diagnostics across such an edit, map the positions back to the lines before the edit.

**Evidence:** Observed by the rung's probe. Detail: `compile-ladder/rung-library-comments/REPORT.md` section 6, D1.

**Could not resolve:**
- "unambiguous name": the skill's `library.md` repeats the phrase but does not define it. I infer it is the internal name the compiler gives a declaration (for overloads), built from its source position. A compiler concept I lack, not found in the skill.
- "steps back over spaces only": spaces in the narrow sense, or all whitespace including newlines? It decides whether a comment on the next line is taken in too. Unclear wording.
- "placed after": directly after on the same line, or anywhere before the next token? Follows from the previous point. Unclear wording.
- The evidence is an observation, yet the entry gives a cause in code (`createSpan`). Was the cause read in the code, or inferred? "which productions take in the comment was not traced" suggests that part was not read. Unclear wording.
- "the rung's probe": "rung" is not in the skill (see F-112), and which rung is named only by the Detail path.
- Does the changed span or name change behaviour (dispatch, error text), or only the tree's text? Not said.

---

## F-235 "The compiled checker memoizes formula reduction, exclusion questions, type lookup by name and the normalization of arrow types."

**Established:** The compiled checker has four memos:
1. Formula reduction, memoized on the analyzer (`cacheReduce`).
2. Exclusion questions (do two types exclude each other), memoized with their inference variables renamed apart, starting from an empty cycle history (`cacheExclusions`). Answers that read no context are shared through the trait table (`sharedExclusions`).
3. Type lookup by name, once per trait table (`cacheTypeCons`).
4. Normalized arrow types (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`). The key includes the arrow type's static parameters, so a generic function's type and an instance written the same way are not confused.

The keys of the first three hold every input that their answers read. Memos 1 and 2 mark answers that read the context and keep none that "opened a size". Memo 4 marks answers that read the context, but keeps every answer, whether it opened a size or not. Each memo has a system property switch, on by default: `fortress.analyzer.reduce.cache`, `fortress.analyzer.exclusion.cache`, `fortress.analyzer.typecons.cache`, `fortress.analyzer.normalize.arrow.cache`. With the first three on, the count stage went from 437 s to 97 s in one session, with equal tables and whole outputs. Audits that computed every reused answer again found 0 differences.

**Conditions:** The first three memos are a worker's choice that the curator has not decided. The entry covers only these four memos. The trait table's other memos are in F-65, the overloading checker's memo in F-43. The analyzer's memos of subtype and exclusion answers and of other normalizations are not described here.

**Consequence:** A worker can switch each memo off with its property, for example to check a result without it. A change of the checker that makes a memoized answer read a new input must add that input to the key (implied by "keys hold every input"). Not said outright.

**Evidence:** Timing and audits in one session. Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`, and the arrow memo's key by `compiler_tests/GenericFunctionAsValueSameNameCompiled`. Detail: `compile-ladder/rung-solver-speed/REPORT.md` sections 1, 4, 6 and 7; for the arrow memo, `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo.

**Could not resolve:**
- "formula reduction": a concept of the checker that the skill does not explain (I guess it means simplifying the inference's constraint formulas). A concept I lack.
- "opened a size", "opened size": not defined anywhere I may read. Perhaps an answer that introduced a fresh size variable (`compiler.md` mentions the checker giving a variable "a fresh size or type"), but I cannot confirm it. A concept I lack. This blocks the key contrast in the entry: why memos 1 and 2 drop such answers, and whether memo 4 keeping them is safe or a known risk.
- "from an empty cycle history": two readings. (a) The memo is used only when the cycle history is empty. (b) The stored answer is computed afresh from an empty history, whatever the caller's history. Unclear wording, and a concept (the exclusion check's cycle history) the skill does not explain.
- "read the context", "mark an answer": what is "the context" (the bounds of type variables in scope? assumptions?), and what does the mark do (stop sharing? stop reuse?). Unclear wording.
- "the analyzer's memos of ... exclusion answers ... are not stated here": the entry has just described an exclusion memo (`cacheExclusions`). Either `cacheExclusions` is not the analyzer's, or there is a second exclusion memo. Read two ways. Unclear wording.
- The curator's status of memo 4 is not given: only "the first three" are called undecided. Is memo 4 decided, or simply not mentioned?
- Key completeness of memo 4 is not stated ("The first three memos' keys hold every input"). Does memo 4's key miss inputs? Unclear.
- "inference variables renamed apart", "trait table", "analyzer": general type-checker terms. I read them as alpha-renaming of inference variables, the checker's table of type declarations, and `TypeAnalyzer`. Readable.
