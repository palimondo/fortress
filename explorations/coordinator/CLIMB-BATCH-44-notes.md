<!-- Notes for the planning after climb batch 43, 2026-12-23: first, the points that need the curator's judgement, one by one, each with a case; then, for each rung drafted on 2026-12-23 that no run has taken, whether its repair is known by the rows and the code as they stand, and which files meet; last, the draft itself, unpolished. The rungs' one line, points to report and briefing keys are in explorations/compile-ladder/plan-44/manifest/lists44-draft.py. -->

# Notes for the planning after climb batch 43

## 1. Points for the curator, one by one

The first three decide the most. The others are in the order of what waits on them. "Mine" marks the way that I would take. A number in brackets is an item of the review queue, whose text holds the rest.

**1. What comes after the disk caches?**
- *The case.* Three things are ready to be planned. (a) About ten more known repairs, drafted below. (b) The clean-up that the fast numbers stand on: 13 to 18 rungs of `reviews/architecture-debt-2026-12-22/RANKED.md`, where for example the checker writes down which declaration a call runs, in place of a dozen searches for it. (c) The benchmark system, which you said is designed with you before any speed work.
- *What decides it.* Whether the next weeks aim at correct programs or at a fast microGPT. (a) and (b) edit the same files, so they follow each other.
- *Mine.* (a) next, since it is drafted, with (c) talked through while it runs, then (b).
- *What waits.* The next batch.

**2. A program that runs today and that the text calls wrong: is it refused at once?**
- *The case.* `object I extends R end`, where `R` declares `y: ZZ32` and `I` never defines it, compiles today and dies only if something reads `y`. A program that never reads it runs. After the repair it is refused. About ten repairs below are of this kind.
- *What decides it.* Whether you want to see such a refusal before it lands, or only where it stops a program that somebody wrote: the library, a team test, a demo, microGPT.
- *Mine.* It lands without a question where none of those programs is hit, and comes to you with the program where one is.
- *What waits.* The rungs on fields, names, sizes, exports and walk's load check; and R-342, walk's check that a filled cache skips, which refuses programs that load today and needs their count first.

**3. May a program use a name that the library also declares?**
- *The case.* Three kinds, and each new library name can break a program of each kind.
  - A local variable `even`: refused today, 'Variable even is already declared.'
  - Your own function `limit(x)` beside an imported constant `limit`: accepted today, and it dies compiled.
  - Your own `trait Maybe`: refused today, though your own top-level variable of a library name is accepted.
- *What the text says.* Two passages pull apart. "No other shadowing is permitted in a Fortress program" (`declarations.tex:533`) forbids the local variable. But a library name is imported only where the program "does not provide an explicit declaration of" it (`source-code.tex:252-254`), so an own trait is free to take the name; whether a local variable counts as such a declaration is not said. For the function the text is clear: refused, since a constant cannot be overloaded (`:257-259`).
- *What decides it.* Whether the library may grow without breaking programs. If yes, one rule serves all three: a program's own declaration hides a library name that it did not import by name.
- *Mine.* That rule. It goes past the text for the local variable and the function, so it is your word.
- *What waits.* R-1629, R-1659, R-1235, R-92. The team's code and tests are not yet searched for a local that hides a library name; that search comes first.

**4. Does a sum over your own number type need a zero?** (R-436)
- *The case.* `SUM[i <- 0#4] M7(i)` for a program's own type `M7` dies on both paths, though it has four terms: each part of the sum starts from the type's zero, and the library knows the zeros of its own twelve types only.
- *What decides it.* Whether an empty sum of such a type may stop with an error that names the type. If so, a sum with terms could start from its first term, and nothing new is needed in the language. The specification's own way, a type that says it can be made from "the identity of +", needs a kind of clause that neither path has.
- *Mine.* Yes: the first term now, the error for an empty sum, the specification's way with the library's algebra later.
- *What waits.* R-436, and the dot product of vectors of a program's type. A short probe of parallel and nested sums comes first; none has tried the first term.

**5. What does `=` answer where no type takes both sides?** (714)
- *The case.* `n = x` for `n: ZZ64 = 3` and `x: RR64 = 3.0` is `false` with no warning. Since climb batch 43 a compiled `if b = 0` in generic code is `false` for a zero too: a Euclid over `I extends Integral[\I\]` raises `DivisionByZero` at a `ZZ64` and at a `ZZ32`, where walk gives 6.
- *The ways.* Item 714 of the review queue holds them, with an example, what each touches and costs, and how it stands against your decisions: two numbers compare by exact value, `false` as landed, or a refusal.
- *What waits.* No planned work. Until the answer, a program can meet the silent `false`.

**6. `n SEQV 7` for `n: ZZ64 = 7`: `true` or `false`?** (713)
- *The case.* `SEQV` asks whether two values are the very same. `n = 7` is `true`. `n SEQV 7` is `false`, since the 7 there is a `ZZ32`.
- *What decides it.* The second way of the numeral rule that you took says that a value counts only where the declaration takes both at one type. `SEQV` takes both at `Any`, which is one type but tells the number nothing.
- *Mine.* `false`: it follows the way that you chose, and `SEQV` is not the comparison that a program uses.
- *What waits.* Nothing. A patch for `true` exists, made on the way that you chose, and applies on the landed tree: `perf-probes/generic-equals/7-any-is-one-type.patch`, +94 -30. Item 713 holds what it changes and costs.

**7. Is a computed constant a number for your own type too?** (711, its first half)
- *The case.* `x: ZZ128 = 3 + 4` for a program's own `ZZ128` is refused compiled, where the type takes a written 7. And `2^100` cannot reach `ZZ128` at all.
- *What decides it.* By your decision P-174, a sum of numerals is first computed, then becomes a `ZZ32`, `ZZ64` or `ZZ`, and only so reaches a program's type. The other way: 3 + 4 is a 7 as if you had written 7.
- *Mine.* As if written. It changes P-174.
- *What waits.* R-1624's repair, either way, and the first rung of the fast numbers.

**8. May a component serve two interfaces that both declare an `area`?**
- *The case.* `Shapes` declares `area(s: Square)`, `Solids` declares `area(c: Cube)`, and one component exports both with two functions.
- *What the sources say.* The team's note: "A definition in a component must not match more than one declaration in exported APIs" (`components/intro.tex:41`): here each function matches one, so it is fine. A comment in the team's checker says that such interfaces "cannot include declarations with the same name and kind" (`ExportChecker.scala:126-128`), which refuses it. Today nothing refuses it.
- *Mine.* The note's way: only one function that serves both is refused.
- *What waits.* The first step of the rung on exports (R-1605). The repair that its row names would refuse the case above.

**9. `=` on tuples longer than three.** (R-923)
- *The case.* `(s1, 1, 2, 3) = (s2, 1, 2, 3)` is `false` for two equal strings that were built apart; the same with three elements is `true`, since the library declares `=` for two and three elements alone.
- *What decides it.* How far the library goes: up to four, or up to some number, with a longer tuple refused in place of a silent `false`.
- *Mine.* Four now; a longer one stays as it is until something needs it.
- *What waits.* One step of the library's rung.

**10. Is the length of an array part of its class when only the running program knows it?** (RANKED, question 3; P-85)
- *The case.* `array[\RR64\](k)` for a `k` read from a file makes 83 new classes for each new length, kept until the program ends. Climb batch 43 cuts the time, not the number.
- *What decides it.* Whether the types keep promising the length for such arrays, or the array carries it as a value.
- *Mine.* Keep it for now; a probe of the other way before the unboxed arrays.
- *What waits.* The rungs of the unboxed arrays.

**11. May a native operation keep its own form inside the compiler?** (RANKED, question 2; P-58)
- *The case.* `builtinPrimitive("...intLT")` is rewritten by the parser into an import of Java and a call, and later parts take that text apart again. The rung would keep it as it is until just before the type check. The library's text does not change.
- *Mine.* Yes.
- *What waits.* One rung of the clean-up in point 1 (b), and the native template after it.

**12. Two names of the old compiler library: drop them?** (663, 667)
- *The case.* `x << 33`, which shifts a `ZZ32` by 1, as Java does, beside `LSHIFT`, which gives 0 by your rule P-69; and an error, `IntegerDomainError`, that nothing raises.
- *Mine.* Both dropped. The first changes a team test: 16 lines that assert Java's rule go.
- *What waits.* The deletion of the old library at the switch to one library.

**13. Does `AnyIntegral` open to a program's own whole numbers?** (710)
- *The case.* A program's `ZZ128` cannot say that it is an `AnyIntegral`, and `x^k` for a `ZZ128` `k` dies.
- *Mine.* It stays closed (P-44), and the library's lists get a last case for any other whole number, a quarter of a rung (R-1625).
- *What waits.* Only a rung that would open it. The repair of R-1625 does not wait.

**14. A size that cannot be: may a program catch the error?** (701)
- *The case.* A class asked for at a size outside its kind stops the run with a Java error that `catch` does not see. The rung on sizes adds one more case, `2^-1`.
- *Mine.* It stays so.
- *What waits.* Nothing.

**Not points for the curator, though they look like some.** The specification or the team settles each: an object's type parameter cannot be `covariant`; a trait's body reads its field as `self.v`; a getter's type; the result types of two overloads where one takes every argument of the other; `override` at `Any`; a mutable field's setter (R-1638).

## 2. The drafted rungs, each by its repair

By the rows and the code at `99c3ef8502`; line numbers move with climb batch 43. "Known": the cause is shown by a run and the repair is named at its place. "Read": the repair is read in the code and has not been tried.

| rung of the draft | the repair | what to change in the draft |
|---|---|---|
| **A**, the checker's five verdicts | known, all five | read again after climb batch 43, whose N and Q edit three of its files at other places |
| **E**, exports | steps 2 to 4 known | step 1 waits for point 8: as drafted, recording each name refuses two functions of one name |
| **F**, fields | known | point 2 first. Step 3 tried as one deleted line, `extendWithFields(joinFields(params, vars))` of `STraitDecl`: the one library loads and 625 of the 1,121 walk tests ran, none failing; the rest and the compiled tracks not run |
| **M**, own names | R-1495 and R-1592 known | step 4 (R-1629) waits for point 3. R-1495: the table of special types keyed by api and name, an Id with no api read as the component's own, the byte oracle its proof |
| **Z**, sizes | known, all three | point 2 for the two refusals |
| **G**, five programs that die compiled | steps 3, 4 and 5 known; steps 1 and 2 read | step 1 must fall back where no bound has the method; an hour's trial of steps 1 and 2 before the brief |
| **W**, walk's load check and `override` | steps 1 to 4 known; step 5 read | point 2 for steps 2 and 3 |
| **K**, what is left | the first error kept, and the map of exceptions deleted: known. The witness without a length: read | the witness must match one element type only: `() -> ZZ32` also matches `() -> Bottom` |
| **X**, what is left | known | R-1468; R-1668; the work done for nothing. Nothing of the team's is deleted for want of a caller: files, methods, branches and `compiler/environments/` with its phase stay, to be studied first (P-210) |
| **B**, what is left | R-1654 known; `DIVIDES`, `DIVREM` and `DIVMOD` first the ten-minute check | point 9 for the tuples; add R-1625's last case in the library's lists (point 13); the team's `XXXtypeParamShadowing` pinned and renamed |
| **L**, the link check | known, a tool of its own | none; it shares no file, so it can go at any time |
| **Operator parameters under walk**, left out of the draft | R-1520 with R-1644 known, one cause in `opRefHelper`; R-1642 read | no library code uses them; R-342 comes after them |

**Not ready, a probe first:** R-436 (point 4); R-1659 (point 3); R-1669 to R-1672, the four rows of the numeral probe, none traced; R-1665 and R-1666, walk's two of the dispatch probe, the first placed at `Evaluator.getOp`, the second not traced; the facts' second step (class headers, `run`'s refusal).

**Which files meet,** among the rungs of the table, each at declarations of its own unless it says so:

- `CodeGen.java`: G (five places), W (`generateForwardingFor`), M (the callers of the special types), X (dead methods). M's caller of `fortressTypeIsSpecial` stands in `methodCall`, which G's first step reaches: brief them together.
- `Functionals.scala`: A (`tupleJoin`), Z (the reference with written arguments), X (one dead function). `CoercionOracle.scala`: A, X.
- `OverloadingChecker.scala`: F (`checkSetters`' neighbour), W (`checkOverloading`). `ExprDisambiguator.scala`: F, M. `AbstractMethodChecker.scala`: F, X.
- `VarianceChecker.scala`: A alone. `ExportChecker.scala`: E, and X's five debugging lines, which E can take.
- `Naming.java`: Z (`refusedInstance`), X (dead names). `NamingCzar.java`: M, X. `InstantiatingClassloader.java`: K, X.
- `FortressLibrary.fss` and `.fsi`: B, K. `Specification/appendices/changes.tex`: F alone.
- With the disk caches, whose design the curator chooses (climb batch 43's run 2, planned for ours, never ran): X (`repository/`, `PhaseOrder.java`), G and M (`CodeGen.java`, other places).

Where this list or "How the rungs meet", below, gives X dead methods, functions, names or pieces of a file, read only those that the revival wrote: the team's stay (P-210).

A batch from this table once points 1 and 2 are answered: A, F, Z, G, W, L, the rest of K, X and B, R-1495 with R-1592, and E without its first step: eleven rungs, about 10.5 by size.

**Two facts for the coordinator.** The script's head tells every agent "two agents running at a time", which `args.lanes` makes false. And the draft frees every rung but Q of the checker's second pass for speed; P-148 asks one of each rung that changes the checker, so that is to be decided for the next record.

# The draft


## 1. For the curator

**What it is.** One run of fifteen repairs. Each one's cause is shown by a program or a count, and each one's repair is known; six of them stand on a patch or a trial that has already run. Nothing in it makes programs faster as its aim, measures speed or designs something new. The rungs are fixed (P-207).

**What it gives you, rung by rung.**

Wrong answers and wrong acceptances that a program shows:

- **N.** A number written beside a value takes the value's type. For `f: RR32 = 0.1`, `f = 0.1` becomes `true`. The library's 82 comparisons between two number types go, for one general `=`.
- **S.** `fortress run` runs the program that you just compiled. Today, after an edit, a type check and a compile, the old text prints. A changed library no longer leaves old constants in your compiled program.
- **D.** A compiled call finds the most specific version of a function also where another file declares it, as the interpreter does. Today it can run a less specific one, with no error.
- **A.** The type checker stops accepting programs that then die. Today a crate of strings passes for a crate of integers.
- **G.** Five kinds of valid programs that die compiled, and run in the interpreter, run on both. One is `matrix[\RR64,2,2\](1.5)`.
- **F.** An object that never defines a field that it inherits is refused, not dead at run time. Two more mistakes with fields are refused.
- **M.** Your own type may be named `Character` or `FlatString`: today such a program dies compiled. Your own function named as an imported variable is refused, not dead at run time.
- **E.** The check of what a file promises to others notices two mistakes that it misses, and its error lists only what is missing.
- **Z.** Three wrong answers about sizes: one that is no number is refused, as in the interpreter, and a valid program is no longer refused.
- **W.** The interpreter's check at load accepts one valid program that it refuses and refuses two that it accepts. `override` with a parameter of type `Any` works on both paths.

What later work stands on:

- **Q.** The checker asks the same questions again and again. Its work on the library falls to about a fifth, with the same answers.
- **L.** A tool reads the compiled classes and names each call that leads nowhere, in seconds. Its trial found a defect that no test showed.
- **K.** The first array of each new length costs a tenth of a second. Eleven slow lines go.
- **X.** Two small faults with a grammar's parentheses and a folder's name are gone, and the compiler stops doing some work whose result it throws away.

Taken along:

- **B.** Comparing an integer with a fraction works in both orders, and so does `=` on tuples of four. Seventeen test programs run on the compiled path too, so the operations that the last batch added are tested there.

**Questions for you.** None new. Rung N builds on three answers of the queue, items 713, 714 and 715. The probe that finishes its patches settles how the rung reads each, and the coordinator tells you.

**What it costs.** About 24M tokens written, 27M if the gate needs a repair. The ground: run 4 of batch 42 wrote 15.2M for 11 rungs once its expired caches are taken off, 1.38M a rung with its share of the common stages; this batch has the size of 17.5 such rungs. The price of a rung with its reviewer was 1.1M to 1.5M for repairs and 0.6M to 0.9M for clean-ups. A guess in it: rungs N and S, about 2.5M each, since no rung of their size was measured. The landing work after the run, 6M to 8M at the last landings, is not in it.

**How long.** About 14 to 17 hours at four lanes: 10 to 12 for the rungs and their reviewers, 4 to 5 from the merge to the push. The ground: a worker took 76 minutes and a reviewer 40 at two lanes (33 and 24 of them), stretched by a quarter for four lanes.

## 2. How it is run

### One run, and why

One run of fifteen rungs. The merge asks for no second one:

- The four finished patch series, of N, Q, D and S, were applied in each of their six pairs with `git apply --3way` on `75a28c0a3c`: no conflict in any pair.
- Every other pair that shares a file edits declarations of its own ("How the rungs meet").
- No rung needs another's result to be right in its own tree. Where the merged tree changes what a rung's test reads, its section says so.

A second run would cost another base build, gate and landing, about 9M, and give nothing that this one cannot.

### The manifest

`explorations/compile-ladder/plan-43/manifest/`: `lists43.py` holds each rung's one line, points to report and briefing; `gen43.py` writes the block from this record and those lists; `check43.js` checks it in a scratch copy of the script and splices it with `--write`. The minutes only order the start.

| rung | slug | title | size | phase | minutes |
|---|---|---|---|---|---|
| N | `rung-numeral-beside-value-generic-equals` | A numeral beside a value takes the value's type, and one generic = replaces the library's 82 between number types | 2.25 | 4 | 360 |
| Q | `rung-checker-answers-asked-once` | The checker's repeated comparisons, answered once: four patches | 0.75 | 4 | 150 |
| D | `rung-compiled-call-reaches-functional-method` | A compiled call reaches another component's functional method and its generic declaration | 1 | 4 | 200 |
| A | `rung-checker-accepts-what-dies` | Five programs that the checker accepts, or refuses, against the rules | 1.25 | 4 | 180 |
| E | `rung-export-check-two-apis-where` | The export check: two apis satisfied by one function, one api's errors in another's, and where clauses | 0.75 | 4 | 150 |
| F | `rung-fields-inherited-getter-naked` | Fields: an inherited one left undefined, a getter of another type, and a trait's field without self | 1 | 4 | 180 |
| M | `rung-own-names-beside-library` | A program's own names: a type named as a run-time class, a function named as an imported variable, and a size named twice | 1.25 | 4 | 200 |
| Z | `rung-sizes-uncomputed-reference-coercion` | Sizes: an uncomputed size at the class loader, a reference to an overloaded name, and a coercion's object clause | 1 | 4 | 180 |
| G | `rung-compiled-five-dying-programs` | Five valid programs that die compiled | 1.5 | 4 | 240 |
| W | `rung-walk-load-check-override-any` | Walk's load check over expansions, no parameters and varargs, and override at Any on both paths | 1.25 | 4 | 220 |
| S | `rung-cache-records-component-facts` | Each cache entry with a record that one function judges, then the facts that a component publishes | 2.25 | 6 | 330 |
| K | `rung-loader-slow-lines-array-witness` | The class loader's ten slow lines, a failed class's first error, and the array factories' witness without a length | 0.75 | 6 | 150 |
| X | `rung-dead-code-deleted` | A grammar's cached parentheses, a folder's name in a class file, and work done for nothing (its deletions are off, P-210: slug, size and minutes to be set anew) | 1.25 | 6 | 200 |
| B | `rung-library-cmp-divides-compiled-tests` | The library's CMP with a QQ, DIVIDES and its two neighbours, = on tuples of four, and the tests that run 4's operations lack | 1 | 4 | 150 |
| L | `rung-link-check-tool` | A tool that checks that the compiled classes fit together | 1 | 6 | 150 |

Fields common to the rungs: no rung writes state, brings a gate step, lands only with another, declares a checker count or a crash, or has the stage as its test. No program leaves step 7's list.

### How the rungs meet

Each shared file, and who edits what in it. No two rungs edit one declaration.

- `CodeGen.java`: N `forIntLiteral`; D `forComponent`'s tables, `RewrittenSet.sets`, `forwardToMember`; G `forMethodInvocation`'s type-variable receiver, `parameterTypesAtInstance`, the `typecase` clause's name, `forAssignment`, the operator of `forFunctionalRef`; W `generateForwardingFor`; S the jar's opening and the fold's call; M the calls that ask `NamingCzar` for a special type; X only the dead methods that its section lists.
- `Functionals.scala`: N the calls and the meeting; A `tupleJoin`; Z the reference with written static arguments; X `noApplicableFunctions`.
- `CoercionOracle.scala`: N `defaultName`, `numeralOutOfRange`; Q the memos of `moreSpecific`, `coercesTo` and `getCoercionsTo`; A the `try` of `outOfRangeAt`. `mostSpecific`, dead and beside Q's lines, stays.
- `TypeAnalyzer.scala`: Q `answered`, beside `anyExclude`, dead, which stays; A the static parameters of `pSubInner`.
- `STypesUtil.scala`: Q two early answers; D `reachedOverloadings`; X three dead functions. `OverloadingOracle.scala`: Q `subtypeED` and the Return Type Rule; D the first case of `lteq`; X `compare` and its three helpers at the file's end.
- `OverloadingChecker.scala`: F `checkSetters`' neighbour; W `checkOverloading`'s varargs loop. `OverloadedFunction.java`: N the choice at a call; W the load check.
- `ExprDisambiguator.scala`: F the trait's fields in scope and the unreachable refusal; M the reference's last arm and the refusal of two types of one name.
- `NamingCzar.java`: M the table of special types and its readers; X its dead names. `Naming.java`: N `integerDefault`; Z `refusedInstance`; K `mangleIdentifier`; X three dead functions.
- `InstantiatingClassloader.java`: K the load history; X four dead pieces. `NumeralCoercionFold.java`: N two lines; S the reading of facts.
- `AbstractMethodChecker.scala`: F `isAbstractMethod`; X the dead gathering and prints. `VarianceChecker.scala`: A alone. `ExportChecker.scala`: E alone.
- `FortressLibrary.fss` and `.fsi`, `FortressBuiltin`: N the 82 `=`, the general `=` and `=/=`, `assert` and `deny`; B `QQ`'s `CMP`, the integer types' three operators, the tuples' `=`; K `array1` and `array2`.
- `repository/`, `ProjectProperties.java`, the two class path scripts of `bin/`: S alone; `JavaDBRepository.java` and the lines of `presyntax_cache` and `syntax_cache` in `ProjectProperties.java`, which climb batch 43 deleted, are back (`54323c51ee`) and stay (P-210).
- `Specification/appendices/changes.tex`: N and F, each at entries of its own.

The gather applies the rungs in the script's order, expected N, Q, D, A, E, F, M, Z, G, W, S, K, X, B, L.

### What every agent reads first

This run is climb batch 43, the one run of the record CLIMB-BATCH-43.md: fifteen repairs whose cause and form are known. Its rungs:

- N, a numeral beside a value takes the value's type, and one generic = replaces the library's 82 between number types;
- Q, the checker's repeated comparisons answered once, by four audited patches;
- D, a compiled call reaches another component's functional method and its generic declaration, by a prototyped patch;
- A, five programs that the checker accepts, or refuses, against the rules;
- E, the export check: one function for two apis, one api's errors in another's, and where clauses;
- F, fields: an inherited one left undefined, a getter of another type, a trait's field without self;
- M, a program's own names beside the library's and an import's;
- Z, sizes: an uncomputed one at the class loader, a reference to an overloaded name, a coercion's object clause;
- G, five valid programs that die compiled;
- W, walk's load check, and override at Any on both paths;
- S, a record for each cache entry, then the facts that a component publishes;
- K, the class loader's slow lines and the array factories' witness;
- X, two small faults, and work done for nothing;
- B, the library's comparisons and divisions, and the compiled tests that run 4's operations lack;
- L, a tool that checks that the compiled classes fit together.

Build your section as it stands. If its repair turns out not to be the one that the code needs, stop that step, report what you saw and do the next: no rung designs a new way (P-205), and a step that turns out not to be small is reported, not widened. If work of your own role on this rung exists when you start, take it over: read the branch's log and the uncommitted files, and run nothing again whose log is whole. No two rungs edit one declaration; the record's section 2, "How the rungs meet", names the files that two rungs share and who edits what. An open row of a file that you edit, beyond your section's, is yours only if its repair is as known and as small as your section's steps; else say in one line why it stays.

Each step is its own commit, in the section's order. A step's test comes first where a Fortress program can observe the step's goal, its expected failure echoed and seen; a step that changes no behaviour has none, and its section names its proof. Each check that a section asks says which wrong outcome it catches that nothing running already catches; add none beyond what the fortress-repo skill asks. The test files that a section names are the family's homes: a new case goes there. No rung runs a whole suite or the 52 demos.

A rung that changes the compiled checker runs the count stage on the base and on its change, as the skill says, and makes no second pass for speed: Q is this run's pass. Where you edit a file that a stage's tool copies or anchors (compiler/StaticChecker.java, Shell.java, compiler/codegen/CodeGen.java), run the distance stage's shadow step first and refresh the copy or the anchor in a commit of its own, if it is stale. The byte oracle runs only where a section asks it, once, on your final code.

Every wait is under 240 s, and the call that waits is the only call of its message: a longer or a shared wait lets the prompt cache lapse, and the next call writes the whole context again. No more than one 4 GB JVM of yours runs at a time.

For each reserved point of a section, the skeptic runs one program on the base's code and on the rung's. The skeptic looks for a second place that decides what the rung decides, by a search of the tree for the thing decided, and reports it; one that the rung added is a defect of the change.

### Before the launch

The coordinator, in this order:

1. **Rung N's final form,** at the marked place of its section: the series' last state, which count of lines and files it has, and how it reads a power's base, `n SEQV 7` and the ten pairs with no common type. If the final series drops a line that the section or `lists43.py` names, change it there. The questions 713 and 715 told to the curator with the launch.
2. **`asDebugString`'s small change landed,** since rung N and rung B edit `FortressBuiltin.fss` and `FortressLibrary.fss` too, and the numeral probe's folder committed.
3. **This record's read,** and its changes.
4. **The disk.** The script's floor for fifteen rungs is 26.5 GiB available, and `df` showed 26. Remove the worktrees whose results are landed: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`, `fortress-geq` and `fortress-debugform` once their work is in, and `fortress-base42d` once the new base stands.
5. **The base build** at `main`'s head, `/home/user/fortress-base43`, by the manual's "Before the launch", steps 2 and 3.
6. **The generator and its check:** `python3 -B explorations/compile-ladder/plan-43/manifest/lists43.py`, `gen43.py`, `node check43.js`, then `check43.js --write`, then `node explorations/coordinator/tools/workflow-scenarios.js`; the commit; its hash is the base.
7. **Three lanes or four.** `process-engineering/parallel-lanes-2026-12-22.md` asks three for rung workers until the tools let only two 4 GB JVMs run at once. The intro's rule of one such JVM for each agent is the nearest that a brief can do; with four lanes, watch the first two hours for kills.
8. **The check-ins,** 45 minutes apart, and the platform's next stop read in the launch turn.

The launch: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base43', lanes: 4}})`.

### The gate, and what it should show

Its comparands are run 4 of batch 42's (`compile-ladder/climb-batch-42d/gate/`): 4,551 tests, none failing; 72 of 72 atomic runs; the checker count 0 and the distance 0, `#crash none`; step 7's list 477 programs. The new tests raise the counts of `testFast` and `testSystem`; no suite loses one: `ConstraintJUTest`, the team's, stays (P-210).

- The count stage takes less time than run 4's, by Q and N.
- Step 7 gains the five programs of N, the four files of B with run 4's operations, and the walk tests of the other rungs where they pass.
- microGPT's quick checks, 7 of 7 each, under walk and compiled: N's and D's probes ran them so.
- A new row of the count's table is most likely F's, W's or A's refusal at a declaration of the library, and the review ties it to its rung.

### After the landing

- **`rungs.csv`:** the phases of the table above.
- **The link check on the landed tree:** the coordinator runs L's tool once over the jars that the gate kept, and adds it to the gate's steps, report-only, before the next batch.
- **FACTS, POSITIONS, PLAN and the queue** (this planning edits none): PLAN's list for the next planning loses each piece built here; items 713, 714 and 715 as N's final form leaves them; P-165's and P-173's sentences that say what the tree still does; F-69, F-324, F-341, F-342, F-349, F-366, F-571, F-599 and F-622 (N); F-444 and F-603 (D); F-354, F-347, F-537, F-583 and F-588 (S); F-229 (K); F-240's seconds. The report of the probe of the generic `=` gives the texts of N; the reports of the other three probes give theirs.
- **For the skill writer:** the passages that `reviews/disk-caches-2026-12-22/REPORT.md`, section 7, lists for S; the numerals' departure in `revival-changes.md` for N; what each rung's record names.

## 3. The rungs

### N. A numeral beside a value takes the value's type, and one generic = replaces the library's 82 between number types

**Wrong today.** `f = 0.1` is false for `f: RR32 = 0.1`, on both paths; `r = 3000000001` is true for `r: RR64 = 3000000000`; `300 + c` for `c: NN8 = 200` overflows compiled; `i = u` is false for a `ZZ32` 1 and an `NN32` 1, though `i <= u` is true. A numeral at a call takes the narrowest type that some declaration takes, not the type of the value beside it, and the library compares two number types by 82 declarations that leave 15 pairs out.

**Right after.** The curator's rule (P-173): beside a value a numeral takes the value's type, in every call. And his decision on `=` (P-165): one generic `opr =[\T\](a: T, b: T) = a SEQV b` beside each type's own, so that conversion does the rest. The first three programs print as the probe's table gives them (explorations/perf-probes/generic-equals/REPORT.md, section 3), alike on both paths but at a value typed `Any` or `Number`, the exception that he accepted (P-209).

**What you build, in order.** The finished patches of explorations/perf-probes/generic-equals/, one commit each, applied with `git apply`. The probe has run them: `ant testSystem`, `ant testOneLibrary`, the demos and microGPT's quick checks pass on them, and no comparison of two number types falls to the general `=` with no error. Run none of these again.

1. `1-integer-default.patch`: an integer numeral's default type decided by `Naming.integerDefault`, which five places call. It changes no behaviour and has no test; the byte oracle ran on it, no jar differing.
2. `2-numeral-beside-value.patch`: the rule, in the checker (`Functionals.typedApplicationOfChecked`, `besideValues`, `fromWritten`) and in walk (`Numerals.besideValues`, `OverloadedFunction.bestMatchForNumerals`).
3. `3-meeting.patch`: a numeral and a value at one type parameter.
4. `4-generic-equals.patch`: the library. It lands after 3: without 3, a compiled `i = 2.0` for an `i: ZZ32` of 2 turns false.

<!-- MARKED PLACE: the coordinator writes the series' final form here when the probe ends, and takes this comment away: the patches' names and count of lines, how a power's base (item 715), n SEQV 7 (item 713) and the ten pairs with no common type (item 714) are read, which tests changed, and whether Library/Format.fss:95 and :97 keep the team's words. -->

**The final form of the series.** To be written before the launch: this paragraph stands in place of it, and the patches as the report describes them are what is built until then.

5. The specification: the twelve passages of the report's section 8 with its new words, and the three more that PLAN's line names (`appendices/changes.tex:4203-4209`, `:4215-4218`, `:5715-5720`), under two new entries of Appendix I, revival-numeral-beside and revival-generic-equals, with a callout at each passage.

**The test first.** Each patch holds its tests, all seen failing by the probe: `tests/NumeralEqualsNumberWalk.fss` ('FAIL: f = 0.1 for the RR32 nearest 0.1'), `tests/NumeralMostSpecificWalk.fss`, `tests/NumeralMeetingRuleWalk.fss`, `tests/NumberMixedEqualityWalk.fss`, `tests/NumberEqualityOwnTypeWalk.fss`, `tests/SmallIntegerTypes.fss`. Apply a patch's test files first, see them fail as the report's section 4 quotes, then apply its sources. They catch a numeral read at another type than its neighbour's, and a pair of number types that no longer meets; the older tests assert today's answers, and nothing else holds the new ones. Then, once, on your final tree: these files under walk and compiled against the one library, and the prelude's tests that name numerals, coercions, overloading, inference or equality (the report's section 4 gives the two runs).

**For the skeptic.** The two paths' answers at a power's base, at `SEQV` and at each of the ten pairs with no common type, against the final form above. The search for a second place that decides a numeral's type at a call.

**Files.** The 33 of the patches; two thirds of the lines are in `impls/Functionals.scala`, `OverloadedFunction.java` and `Numerals.java`. Specification: the passages of step 5.

**Rows.** The gather closes 1017, 1444, 1566, 1628, 1661 and 506, and rewrites 1277, 1449, 528, 1016, 1307 and 1166 as the report's section 9 says.

**Reserved points.** A program of the library, the suites or microGPT that changes its answer beyond the report's section 3. A line of the team's changed beyond those that the final form names.

### Q. The checker's repeated comparisons, answered once: four patches

**Wrong today.** The checker's work over the library grew by 57 % with the four small integer types, from 383.0 to 602.7 million tree nodes walked, since it asks three questions again at every use: which of a name's declarations are alike, which coercions a type has, and which of a call's candidates is more specific (explorations/perf-probes/checker-library-growth/REPORT.md, section 3).

**Right after.** 130.4 million nodes, with every answer the same, and 10 million for the next four number types in place of 316.

**What you build, in order.** The four patches of explorations/perf-probes/checker-library-growth/patches/, one commit each; they apply in order on the base:

1. `1-type-of-a-reference`: a type compared only with the kept types of its outline, and the second intersection, which nothing uses, not computed;
2. `2-answers-asked-once`: `TypeAnalyzer.answered`, a memo of yes-or-no judgements on two types;
3. `3-coercions-of-a-type`: the coercion arrows of a type without static arguments kept in the trait table;
4. `4-overloading-without-inference`: two domains without static parameters read by plain subtyping.

**The test first.** No Fortress program can see an amount. One unit test of the amount for each kind, as `ReductionMemoJUTest` has the form: `removeDuplicates` over 2n types of n outlines makes at most n comparisons, and a ranking and a type's coercions asked again are not computed again. Each fails on the base. They catch the defect itself, an amount that nobody watched, which no suite shows.

**What shows the answers the same.** The probe's audit compared 2.4 million answers of the count stage and 4.1 million of the distance stage, and no answer differed. Left to you: the byte oracle once on your final code, no class differing but for a name that holds a running number (`E#160`); the 12 tests that pin an ambiguous call or coercion, the 30 of coercions and the 102 of overloading that the report's section 5 names, in one JVM; the count stage on the base and on your change, its table and its output equal.

**Files.** `types/TypeSchemaAnalyzer.scala`, `types/TypeAnalyzer.scala`, `typechecker/CoercionOracle.scala`, `typechecker/TraitTable.scala`, `overloading/OverloadingOracle.scala`, `useful/SExprUtil.scala`, `useful/STypesUtil.scala`; the unit tests.

**Rows.** None: the slowdown has no row.

**Reserved points.** An answer of the checker that changes. None is expected.

### D. A compiled call reaches another component's functional method and its generic declaration

**Wrong today.** With an api's `choose(s: S)` and another api's `trait V extends S` that declares `choose(self)`, the compiled `choose(s)` at a `V` held as an `S` runs `choose(s: S)`; walk runs `V`'s (R-1307). The same with a more specific generic declaration (R-1635). One component's two methods with `self` at different places are not ordered (R-1662), a generic declaration runs where its bound is broken (R-1663), and a forwarder dies (R-1664).

**Right after.** A compiled call runs the most specific declaration that the call's component sees, whichever component declares it and in whichever of these forms, as walk does (P-181).

**What you build.** explorations/perf-probes/dispatch-functional-methods/prototype.patch, which applies on the base, +157 -52 lines; the report's section 1 is its design. `STypesUtil.reachedOverloadings` stays the one place that decides a call's set (P-204). Commit it in the pieces that stand alone: `OverloadingOracle.lteq` with R-1662's test; the bounds of `OverloadSet.atTemplateParams` with R-1663's; `CodeGen.forwardToMember` with R-1664's; then the set and its arms.

**The test first.** Promote `compiler_tests/XXXCrossComponentDispatchMethod`, `XXXOverloadTwoGenericBare` and `XXXOverloadExistentialMeet`; the programs `Dfm*` of the report's section 3 become cases of `tests/CrossComponentDispatchWalk.fss`, the family's home, which step 7 compiles too. Two cannot go there, since walk is wrong at them (R-1665, R-1666): the operator that two imports bring, and `wf`; they, `DfmFwRun` and `DfmTwoOwn` are compiled tests. In `one_library_tests/`, one case: `a = r` and `a =/= r` are never both true for a `ZZ16` 3 and an `RR64` 3.0. Every other case rests on traits of its own, since rung N empties the library's set of `=`. They catch a call that runs a less specific declaration without an error; the three `XXX` tests hold only the first form.

**Checks.** The byte oracle once: the four library jars that differ are those of the report's section 4, 26 classes, no instruction removed. The count stage on the base and on your change: the report's first form took 781 s for `FortressLibrary`, its final form 242 s.

**For the skeptic.** After the merge, a call of `=` at a type parameter chooses N's generic `=`, whose set must hold the declarations below it. `DfmGen` and `DfmGGen` hold the form. Leave for the gather one program, `InGeneric.fss` of explorations/perf-probes/generic-equals/programs/: `Plain`'s own `=` runs in `same[\T\]`, compiled as under walk.

**Files.** `useful/STypesUtil.scala` (`reachedOverloadings`), `overloading/OverloadingOracle.scala`, `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java` (`forComponent`, `RewrittenSet.sets`, `forwardToMember`), `compiler/OverloadRewriteVisitor.java`; the tests.

**Rows.** The gather closes 1307, 1635, 1662, 1663 and 1664, and rewrites 537: its half with a generic principal member is cured, and `XXXGenericBoundsMeet`, a set with no principal member, stays.

**Reserved points.** A call of the library, beyond the 66 calls of `=` and `||` that the report counts, that runs another declaration than before.

### A. Five programs that the checker accepts, or refuses, against the rules

**Wrong today.** Five answers of the checker, each with its program in explorations/reviews/architecture-debt-2026-12-22/programs/ but the last:

1. `takes(FullCrate[\String\]())` for `takes(c: Crate[\ZZ32\])` compiles and runs, where a loaded api declares a type `Crate` without static parameters (R-1604, `CrateOfAnother.fss`).
2. After one component with a variance error, every later component of that JVM is refused with that error (R-1607, `VarianceAfter.test`).
3. For `q = typecase x of String => (1, 2) else => (3, 4) end`, `(c, d) = q` is refused, and the same at a `label` (R-1608, `NumeralTupleTypecase.fss`, `NumeralTupleLabel.fss`).
4. `n: ZZ32 = try 3000000000 finally g() end` compiles, and its class fails verification (R-1609, `OutOfRangeFinally.fss`).
5. `value object Tag[\covariant S\](x: RR64)` compiles, a `Tag[\Dog\]` passes for a `Tag[\Animal\]`, and the program dies at load (R-1620, explorations/perf-probes/variance/CovObject.fss).

**Right after.** 1, 4 and 5 are refused, 2 and 3 accepted.

The sentences that the two refusals of new forms rest on. For 4, `Specification/basic/expressions/literals.tex:230`: "It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there." For 5, `Papers/Variance/lang.tex:113-115`: an object is similar to a trait except that "its type parameters do not have variance annotations because they are always invariant", and `Documentation/Specification/Prose/Language/types.tick:322-323`, which gives the modifier to "A static parameter of a trait declaration". For 1, the call is refused today wherever no second `Crate` is loaded.

**What you build, in order,** one commit each:

1. `TypeAnalyzer.scala`, the case of two instances of one trait: the static parameters come from the index that the case's guard has just found, `typeCons(traitId_1)`, not from `declaredTypeCons` by the bare text. Look for the other callers of `declaredTypeCons` that hold a full name, and mend each alike.
2. `VarianceChecker.scala`: a run's errors in a list of that run, not of the singleton. The field's polarity read from `NodeUtil.declaresGetter` and `declaresSetter`, the predicate that climb batch 42d made (G3's settled fix).
3. `Functionals.tupleJoin`: a case for a `typecase` and one for a `label`, as `resultLeaves` has them.
4. `CoercionOracle.outOfRangeAt`: a `try` with a `finally` read as one without: the clause gives the `try` no value.
5. `VarianceChecker`: `covariant` or `contravariant` on an object's static parameter refused, in the words of its other errors.

**The test first.** Each program above in `compiler_tests/`: 1, 4 and 5 as refusals with their keys, 3 as a run that asserts `c` and `d`, 2 as the pair of `.test` files, which run in one JVM. For 3 and 4 the family is the numeral tests' files where one fits. Each catches its own wrong verdict; no suite has a program that a variance error refuses, nor the other forms. Run 1 with the caches folder empty and with both apis cached, since today's answer varies with that.

**Files.** `types/TypeAnalyzer.scala`, `typechecker/VarianceChecker.scala`, `typechecker/impls/Functionals.scala` (`tupleJoin`), `typechecker/CoercionOracle.scala` (`outOfRangeAt`); the tests.

**Rows.** The gather closes 1604, 1607, 1608, 1609 and 1620.

**Reserved points.** A declaration of either library that step 1 or 5 refuses.

### E. The export check: two apis satisfied by one function, one api's errors in another's, and where clauses

**Wrong today.** A component whose one `twice(x: ZZ32): ZZ32` satisfies the same declaration of two exported apis is accepted, though the same at a trait is refused (R-1605). A component that lacks `firstOnly` for one api and `secondOnly` for another is told that the second api lacks both (R-1606). A method's `where` clause (R-1656) and the `where` clause of an entry of an `extends` clause (R-1657) may be left out by the component, and the export passes.

**Right after.** The first is refused, as at a trait; the second lists `secondOnly` alone; the last two are refused.

The sentences. `Specification/basic/components/intro.tex:41`: "A definition in a component must not match more than one declaration in exported APIs." `Specification/basic/components/source-code.tex:392-398`: a trait or object declaration "is satisfied by a declaration that has the same header", whose footnote lets only the order of the modifiers, of the clauses and of the types in three of the clauses differ; and `:404-405`, for an abstract method, "a method declaration with the same header".

**What you build, in order,** all in `ExportChecker.scala`:

1. `checkExports`: each exported name is recorded when it is first met, for variables, functions, `opr` parameters, dimensions and units, as the block for types does. One function for the six blocks, which differ only in the map and the name (P-204).
2. `missingDecls`, `multipleDecls` and `wrongDecls` begin empty for each exported api.
3. `equalFnHeaders` compares the two where clauses by `equalOptWhereClauses`, which climb batch 42d's rung A3 made; so does `equalTraitTypeWheres` for an entry's clause.
4. The two readings of a field's accessors in this file by `NodeUtil.declaresGetter` and `declaresSetter` (G3's settled fix; no change of behaviour, no test).

**The test first.** In `compiler_tests/`: `TwoExportsOneFunction` and `TwoExportsLacking` of explorations/reviews/architecture-debt-2026-12-22/programs/, the second pinning its message; `ExpMethodWhere` and `ExpExtendsWhere` as the rows give them, in the family of `ExportTraitWhereClause`; a variable and an operator parameter exported twice, beside the first. They catch an export that passes and should not; `XXX1i` holds the trait's form only. An api that contains the other stays accepted: one case.

**Files.** `typechecker/ExportChecker.scala`; the tests.

**Rows.** The gather closes 1605, 1606, 1656 and 1657.

**Reserved points.** A component of either library, or a team test, that step 1 or 3 refuses.

### F. Fields: an inherited one left undefined, a getter of another type, and a trait's field without self

**Wrong today.** `object I extends R end`, with `trait R` declaring `y: ZZ32`, compiles, and a read of `r.y` dies, AbstractMethodError; walk refuses the object (R-1641). `x: ZZ32 = 5` beside `getter x(): String = "a"` is accepted on both paths (R-1639). `g(): ZZ32 = v` in a trait with a field `v` is accepted on both paths and dies where it is read (R-1640).

**Right after.** Each is refused.

The sentences. `Specification/basic/traits.tex:745-746`: "Traits may also include abstract field declarations that are implicit declarations of abstract getter methods." `Specification/basic/declarations.tex:603-604`: "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter." `Specification/basic/traits.tex:433-435`, the team's note of 2008-11-08 on a field read by a naked identifier: such references "within trait declarations are not allowed. We require a dotted field access by a 'self.' prefix."

**What you build, in order,** one commit each:

1. R-1641, `AbstractMethodChecker.isAbstractMethod`: a trait's field without an explicit getter declares an abstract one, whatever its modifiers. A hidden field of the object, which declares no getter, leaves the inherited one undefined.
2. R-1639, in `OverloadingChecker` beside `checkSetters`: each explicit getter compared with the field of its name, by subtyping; the setter with the field too. Walk's half stays in the row: walk compares no static types at load until it runs the checker (P-12).
3. R-1640, `ExprDisambiguator`: a trait's fields leave the scope of its body, as the comment above the line already says ("Do not extend the environment with fields, getters, or setters in a trait. References to all three must have an explicit receiver."). (What a trial of it refused: the head of these notes.)
4. `STypesUtil.ProvidedMember.in`, the revival's own, which nothing reads, deleted (G3's settled fix; no behaviour, no test). The refusal of a varargs object parameter's accessors that the parser never lets through stays with its commented twin: both are the team's (P-210).
5. R-1638, the text alone, in the revision form: an object's field that is `var`, or declared by `:=`, has an implicit setter too, by the team's commits `3a97529083` and `56afbe7a16` of 2008-08-18 (P-26), at `basic/traits.tex:768-783` and `basic/objects.tex:303-306`, with its entry in Appendix I.

**The test first.** The three expected failures that exist, promoted: `compiler_tests/XXXAbstractFieldUndefined`, whose key becomes the refusal; `tests/XXXNakedTraitFieldRefusedWalk`; and R-1639's program as a compiled refusal, its walk test left `XXX`. New cases: the hidden field of step 1, a setter of a type that the field's is no supertype of, and a getter of a strict supertype, accepted. They catch a field that the program cannot read, found only when it runs; nothing else does.

**Files.** `typechecker/AbstractMethodChecker.scala`, `typechecker/OverloadingChecker.scala`, `disambiguator/ExprDisambiguator.scala`, `useful/STypesUtil.scala` (the unread field); the tests; the three texts.

**Rows.** The gather closes 1641, 1640 and 1638, and narrows 1639 to walk.

**Reserved points.** A declaration of either library, or a team test or demo, that a step refuses.

### M. A program's own names: a type named as a run-time class, a function named as an imported variable, and a size named twice

**Wrong today.** Compiled against the one library, a program's own object named `Character`, `JavaString`, `ZZ32Vector`, `StringVector` or `FlatString` is written in the class files as the run-time class of that name, and the run dies, NoSuchMethodError (R-1495; explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgCharacterName.fss). A component's own function named as an imported variable is accepted on both paths, and compiled its call dies (R-1629). A method's size parameter with the name of a size variable of its trait's `where` clause is accepted on both paths (R-1592).

**Right after.** The first runs as under walk: `mine`, `130`. The second and the third are refused.

The sentences. For the second, `Specification/basic/components/source-code.tex:257-259`: the declarations that a component declares or imports, "either explicitly or on demand", must satisfy the overloading rules, "and in particular, any nonfunctional declaration must not be overloaded"; and `:185-190`: "It is a static error if a name specified by an import-unqualified statement is also declared by a top-level or functional method declaration in the importing component or API". An own variable beside an on-demand import is valid and hides the import (`:252-254`, a name is imported on demand only where the component "does not provide an explicit declaration" of it), and stays accepted. For the third, `Specification/basic/declarations.tex:427-431`: it is a static error "for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other".

**What you build, in order,** one commit each:

1. R-1495, `NamingCzar`. The table of special types holds each row under its name with its api only; the second row that `b(api, str, cl)` enters under the bare name goes. A trait type whose Id names no api is of the component being compiled: each reader looks it up with that component's name, the `ifNone` that `jvmTypeDesc` already has, as `payloadObjectRow` checks the api. So `fortressTypeIsSpecial` and `payloadObjectClass` take the component's name too, and `payloadObjectRow`'s case of no api goes. No list of names decides anything. The library's own components find their rows by their own name.
2. The proof that no library type reached the table by its bare name alone: the byte oracle once, no jar differing. If one differs, its Id lost its api where it was made: give it the api there.
3. `CodeGen`'s subscript of a `StringVector` or `ZZ32Vector`, which compares the type's text, asks the same table.
4. R-1629, `ExprDisambiguator`, the arm of a reference that finds a variable and a function (`case _ => return vref`): an own function beside a variable that an on-demand import offers is refused at the function, and so is an own function or variable of a name that the import statement itself names.
5. R-1592, `TypeDisambiguator`: a `where` clause's size variables join the names that `refuseDeclaredInReach` reads, as its type variables do. The refusal of two traits or objects of one name (`ExprDisambiguator.checkForShadowingType`) moves to `TypeDisambiguator.declareTypes`, which decides the others (A3's settled fix, no change of behaviour).

**The test first.** `CgCharacterName` and `CgFlatStringName` as cases of one compiled test in `one_library_tests/`, with one object for each of the other three names, asserting what each prints. `tests/XXXFunctionNamedAsImportedVariableWalk.fss` promoted, its key naming the refusal, with the cases of the explicit import, and an own variable beside an on-demand one, accepted. R-1592's program in `tests/TypeAliasDeclaredTwiceRefused.fss`. They catch a program that dies for a name that no rule reserves, and two refusals that both paths miss; the prelude refuses `Character` as ambiguous, so no older test reaches the first.

**Files.** `compiler/NamingCzar.java`, `compiler/codegen/CodeGen.java` (the callers), `disambiguator/ExprDisambiguator.scala`, `compiler/disambiguator/TypeDisambiguator.java`; the tests.

**Rows.** The gather closes 1495, 1629 and 1592. Row 1659, an own trait beside an on-demand import's, is not yours: it waits for a probe.

**Reserved points.** A program of the suites, the demos or microGPT that step 4 or 5 refuses.

### Z. Sizes: an uncomputed size at the class loader, a reference to an overloaded name, and a coercion's object clause

**Wrong today.** The class loader makes `IBox[\2^e\]` at `e = -1`, a size that is no integer, and the program runs on; walk refuses it (R-1631). `app(k[\0\])`, where the only declaration of `k` that fits the parameter has a size condition that is false at 0, compiles, and the run dies; walk refuses it (R-1632). `coerce(y: Holder[\T\]) = BoxS[\T\](y.v.area())` in `object BoxS[\T extends Object\](a: ZZ32) where { T extends Shape }` is refused, 'Ill-formed type', where walk runs it (R-1633).

**Right after.** The first two are refused, the third compiles and runs.

The sentences, `Specification/basic/trait-parameters.tex`. For the first, `:96-104`: these parameters "are instantiated at runtime with numeric values", an `int` parameter usable wherever a `ZZ32` variable is, and `:428-430`, a size condition that is not computed "is an error there as a false one is". For the second, `:417-419`: "A call of a functional or a method is a static error where a size condition of its declaration is false at the call's static arguments"; climb batch 42d decided a reference with written static arguments where it is made (`Functionals.scala`, `unmetAtReference`).

**What you build, in order,** one commit each:

1. R-1631, `Naming.refusedInstance`: a size that is an operation on known sizes which `sizeOp` does not compute is refused by `sizeOutOfKind` with no value, the size shown by the one display; a size that still names something open is passed over, as today. `readPostfix` tells the two apart (`uncomputed`, `open`).
2. R-1632, the reference with written static arguments in `Functionals.scala`: its type and its overloadings leave out each declaration whose condition fails there, not only where all fail.
3. R-1633, `CoercionLifter.makeLiftedCoercion`: the lifted function's `where` clause is the object's clause and the coercion's own, so that the well-formedness check reads both. The body's check reads the object's clause since climb batch 42d (`impls/Decls.scala`): one of the two readings goes, if the lifted clause serves both.

**The test first.** The three programs of the rows, `NegPowNoValue`, `RefOverloaded` and `SkCoerceTypeWhere`: the first in `compiler_tests/`' family of refused instances, asserting that the program does not print REACHED; the second as a refusal beside the family of `k[\nat n\]`; the third as a walk test that step 7 compiles. They catch a class made for a size that does not exist, a reference that no declaration serves, and a valid coercion refused; climb batch 42d's cases hold a computed size, a single declaration and a size condition. The open condition's test that Z4 wrote twice stays in one file (its settled fix).

**Files.** `runtimeSystem/Naming.java` (`refusedInstance`), `typechecker/impls/Functionals.scala` (the reference), `compiler/desugarer/CoercionLifter.scala`, `typechecker/impls/Decls.scala` if a reading goes; the tests.

**Rows.** The gather closes 1631, 1632 and 1633.

**Reserved points.** A size of the library's that the loader now refuses.

### G. Five valid programs that die compiled

**Wrong today.** Walk runs each; compiled, each dies or crashes the code generator:

1. `v.zero` for `v: T`, `T extends { Number, MultiplicativeRing[\T\] }`, at `RR64`: NoSuchMethodError, and so the library's `matrix[\RR64,2,2\](1.5)` (R-1602).
2. `w.atSize[\2\](1)` for `w: Wide = Later`, `object Later extends { Other, Narrow }`: AbstractMethodError (R-1603).
3. `typecase a of x: Shape => x.nm()` for `a: Sq`, `object Sq extends Shape`: the class fails verification (R-1067).
4. `f := fn (x: Any): ZZ32 => 8` for a local `var f: ZZ32 -> ZZ32`, then a read of `f`: ClassCastException (R-1637).
5. `Qux OCIRC 5` for `object Qux extends Baz[\OCIRC\]`, the trait with its `opr` parameter in an imported api: NullPointerException in the code generator (R-1645).

**Right after.** Each prints what walk prints; the fifth, which walk stops at by a defect of its own (R-1519), prints `got 5`, as with the trait in the component.

**What you build, in order,** one commit each, all in `CodeGen.java`:

1. At a dotted call whose receiver is a type variable, the method's owner among the variable's bounds is found by `typeVariableMethodOwner` also where the method has no static arguments, and the receiver is cast to it, as today where it has some. Where no bound that is a trait of the program or the library has the method, as `asString` on a bare parameter, the call stays as it is.
2. `parameterTypesAtInstance` names a static parameter that is a size, a boolean or an operator by its place too, by an argument of its kind, in place of giving up with null, so that `laterSupertraitBridges` reads such a method. If the finder that the bridge calls needs more than the place, stop and report it.
3. The name of a `typecase` clause, alone or in a tuple pattern, is stored at the type that the checker gives it: the selector's type where that lies below the guard, else the guard.
4. `forAssignment` casts the assigned value to the variable's type by `conditionallyCastParameter`, as a declaration's first value is, so that a function of a strict subtype is wrapped once, where it is stored. Then the two casts after a cell's read are one (`VarCodeGen.castCellValue`).
5. `forFunctionalRef` finds the trait of an `opr` argument through the analyzer, which knows imported traits, in place of the component's own `typeConses`.

**The test first.** For 1, `NumberGetterInGenericBody`, `IntegerOneInGenericBody` and `MatrixOfNumber`; for 2, `SizedMethodLaterSupertrait` and `SubarrayThroughReadable`, all of explorations/reviews/architecture-debt-2026-12-22/programs/; for 3, `compiler_tests/XXXTypecaseClauseNameAboveSelector` promoted; for 4, the programs of explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md, section 4; for 5, the row's. Each asserts its value, in the family's file where one is, a walk test that step 7 compiles where walk runs it. Each catches a valid program that dies; no gated test holds any of them but the third.

**Checks.** The runs of the tests that name a cell, a `typecase`, a type variable's method or a later supertrait. No byte oracle: classes change.

**Files.** `compiler/codegen/CodeGen.java`, `compiler/codegen/VarCodeGen.java`; the tests.

**Rows.** The gather closes 1602, 1603, 1067, 1637 and 1645.

**Reserved points.** A line of microGPT whose compiled code now casts or calls otherwise in a loop: name it, measure nothing.

### W. Walk's load check over expansions, no parameters and varargs, and override at Any on both paths

**Wrong today.** Walk refuses the valid set `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, whose third declares the meet of the other two (R-1514). It accepts `f(x: Any): String` beside `f(): ZZ32` (R-1648). Both paths accept `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` in an object (R-1651). `override m(x: Any)` over an inherited `m(a: ZZ32, b: ZZ32)` works on neither path: walk refuses it at load (R-1650), and the code generator dies (R-1652).

**Right after.** The first set loads and runs the third at two integers; the two pairs are refused; the override runs on both paths.

The sentences. `Specification/advanced/overloading.tex:200-201`, the Subtype Rule: where the parameter type of one lies strictly below the other's, the two "are a valid overloading" if its return type lies below the other's too; and `:193-194`, "The Subtype Rule also requires a relationship between the return types of the two declarations." The call's argument `()` and the pair `(ZZ32, ZZ32)` lie below `Any`. For the varargs forms, the chapter's "Principles of Overloading" judges them on their expansions. For the override, `Specification/basic/traits.tex:673-677`: a declaration with the modifier overrides any inherited one of its name "whose parameter type, not counting the type of the self parameter, is a strict subtype of the overriding declaration's parameter type".

**What you build, in order,** one commit each:

1. R-1514, `OverloadedFunction`'s Meet Rule at load: a varargs declaration is offered as the third at its expansion to the pair's number of parameters, as the checker's `declarationsAt` does, also at the meet of two lengths (climb batch 42d's rung W4).
2. R-1648, `acrossLengths`: a top-level function of no parameters is read beside one of one parameter, its domain `()`. Two dotted methods stay unread at that length: a field's getter and setter cannot be told from two methods there (R-1647).
3. R-1651 on both paths: a varargs declaration beside one of one parameter is read at the smallest number of arguments that it takes and that the lone parameter takes as a tuple. Walk: `acrossLengths`. The checker: `OverloadingChecker.checkOverloading`'s loop, which reads the pair at the plain one's own number alone.
4. R-1650, `Constructor.overriddenBy`: an override of one parameter overrides an inherited method of several where the tuple of its parameter types lies below the override's, read as a call reads it (`OverloadedFunction.atCall`).
5. R-1652, `CodeGen.generateForwardingFor`: the inherited method's several parameters are handed to the override's one as the tuple that they make, by the code with which a call builds a tuple argument.

**The test first.** For 1, `g` of `compiler_tests/VarargsExpansionMeetThird` as calls in `tests/VarargsExpansionDispatch.fss` that assert which declaration runs, with W4's case of two lengths. For the others, the four expected failures that exist, promoted: `tests/XXXReturnRuleAnyBesideNullaryRefusedWalk`, `tests/XXXReturnRuleDottedAnyBesideVarargsRefused`, `tests/XXXOverrideAnyBesideTwoParamsWalk` and `compiler_tests/XXXOverrideAnyBesideTwoParamsCompiled`. They catch a valid program refused, a pair whose call can answer two types, and an override that does not run; nothing else holds these.

**Checks.** The walk programs that name overloading, varargs or `override`, through the harness, since the load check reads every program: about 200. `ant testSpecData` is the gate's.

**Files.** `interpreter/evaluator/values/OverloadedFunction.java` (the load check), `interpreter/evaluator/values/Constructor.java`, `typechecker/OverloadingChecker.scala` (`checkOverloading`), `compiler/codegen/CodeGen.java` (`generateForwardingFor`); the tests.

**Rows.** The gather closes 1514, 1648, 1650, 1651 and 1652.

**Reserved points.** A declaration of the library, or a team test or demo, that walk now refuses.

### S. Each cache entry with a record that one function judges, then the facts that a component publishes

**Open again.** Climb batch 43b, which had taken it, never ran and is dropped. The curator chooses between two designs, ours and the team's store, from `reviews/cache-designs-compared-2026-12-23/`, and the rung is written for the one chosen. Our design's section, from the finished patches, is in `CLIMB-BATCH-43.md`; what follows is its older draft.

**Wrong today.** `fortress compile` judges an entry by file dates and never looks at the jar. Edit, `typecheck`, `compile`, `run`: the old text prints (R-757). Two programs of one name: the other one runs (R-1612). A source replaced by an older file: the replaced program runs (R-1613). An entry of an earlier phase is taken as finished (R-1614). A root api of the library never goes stale (R-1615). A half-written entry stops every later run (R-1616). A helper's method renamed is not seen (R-1617). Java and two scripts work the folder out apart (R-1618). One folder for two libraries keeps the wrong jar (R-1619). And the code generator takes facts out of other components' entries and tells nobody: a program keeps the constant that a changed coercion gave it (R-1611), and one source gives two sets of class files (R-1576).

**Right after.** Deleting an entry may cost time and never changes a result; an entry counts only if a new compile would make the same one now; only the repository reads the folder; what was read is recorded, by content (explorations/reviews/disk-caches-2026-12-22/REPORT.md, section 4.1).

**What you build, in order.** Two parts. The second builds on the first; if the first turns out larger than its steps, land it alone and say that the second waits.

*Part one, the record* (the report's way B, section 4.2):

1. Each entry has a record beside it, `X-<hash>.rec`, one text file written last, by a rename; the entry and the jar are written to a temporary file and renamed too. It holds: the form's version; the compiler's stamp; the library; the phase reached and the settings that change the tree; the hash of the source; each thing that was read, the apis at any depth, the root apis and the Java classes, with its hash; and, for a component that was compiled, the hash of its jar.
2. One function of the repository answers whether an entry counts, from its record; the eight places that ask today (section 2.3) call it. A date and size that have not changed stand in for a hash that would be computed again. No record, one that cannot be read, or an entry that cannot: the entry is missing, and is made again.
3. A jar belongs to one record: `compile` writes it again where the record of the source at hand does not name the jar that is there.
4. The root apis get their edges (`GraphRepository.addApiGraph`, the line commented out since 2009). `ForeignJava.subsetHash` takes the methods' names.
5. The caches folder is worked out by one rule: the two scripts ask what `ProjectProperties.CACHES` answers for the property, the variable and the configuration files.
6. The entry for the Java helpers goes, which is written and never read, if the curator judges it so. The private methods of `GraphRepository` that only comments call stay, the team's (P-210), and so do the four folders that serve nothing: `presyntax_cache` and `syntax_cache`, which climb batch 43's rung X deleted, are back (`54323c51ee`), and `environment_cache` and `optimizedbytecode_cache` stay with the code that names them.

*Part two, the facts* (explorations/perf-probes/component-summary/REPORT.md, step 1 of its section 7): the two patches there, `0001-a-component-publishes-its-facts` and `0002-opened-sizes-numbered-in-a-component`, in order, with the questions and their digests written in part one's record in place of the `.reads` file, and the patch's `apis` line and its test by dates gone. The checked tree is kept, its record saying "checked, no code yet", so that the library's own compile checks each component once.

**The test first.** For part one, the scripts of the disk caches' review, e1, e5, e7, e8 and e11, show each fault on the base; each becomes a case of one JUnit class of `testFast`'s misc track that works in a private caches folder: the new program runs, or an error names the file. For part two, the patch's `ComponentFactsJUTest`, red on the base as the report quotes. They catch an old program that runs with no word, and a constant that outlives its source; every suite starts from an empty folder and sees none of it.

**What shows the class files right.** The byte oracle after part one: no class differs. After part two: only the numerals of `FortressBuiltin` that are constants now, 90 of them in 64 classes, and the numbers in `List`'s two opened names. `tools/states.sh` of the probe: no jar of the 405 differs whether the library's trees are in the folder or not.

**Traps that the probe met.** The report's section 7 lists four; the first is that a check on demand must set the type checker on, or every numeral loses its constant with no error. `compiler/StaticChecker.java` gains a line in the second patch, so the count stage's copy of it is refreshed.

**Files.** `repository/` (all but `JavaDBRepository.java`, which stays as it is, P-210), `nodes_util/ASTIO.java`, `compiler/phases/`, `compiler/FactsPublisher.java` (new), `compiler/codegen/NumeralCoercionFold.java`, `CodeGen.java` (the jar's opening, the fold's call), `Shell.java`, `compiler/StaticChecker.java`, `typechecker/Formula.scala`, `bin/fortress_classpath`, `bin/run_classpath`, `build.xml` where it names a deleted folder; the tests; the tools that name an entry's file (`seed-worktree.sh`, `harness-one.sh`, `suite-compiled/run.sh`), which copy, rename or prune the record with its entry.

**Rows.** The gather closes 757 and 1612 to 1619 for part one, 1576, 1611 and 1667 for part two.

**Reserved points.** A command that now compiles again where it did not, in a use that a script or a test of ours relies on. The refusal of `run` at mismatched jars and the class headers in the facts are not in this rung.

### K. The class loader's ten slow lines, a failed class's first error, and the array factories' witness without a length

**Wrong today.** The first array of each new length costs 112 ms and 83 classes. `Naming.mangleIdentifier` spells a name by nine calls of `String.replaceAll`, each of which compiles a regular expression, for every name in every instruction, 51 % of the time; the loader searches the names that it has loaded in a `Vector` from the start at each load, 18 % (explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, T1). A class that failed to load is remembered as loaded, so its second request answers null, another error than the first (T9). `FException` keeps every raised exception for ever in a map that nothing reads.

**Right after.** 48 ms, measured on a scratch copy with the ten lines changed; about half the classes for a new length; the first error at each request.

**What you build, in order,** one commit each:

1. The nine `replaceAll` of `Naming.mangleIdentifier` as `replace` of plain text, and the history as a set. The byte oracle once, no class differing: no name changes.
2. A name enters the history after its class is defined; the first error of a name that failed is kept and thrown again. The message that advises deleting the cache names the class and its cause in its place.
3. The map of `FException`, in both sets of the run time's classes, deleted.
4. `array1` and `array2` test a witness that holds no length. Today each of twelve clauses tests `() -> Array1[\ZZ32,0,s0\]`, and each clause tried makes six classes. The new witness must match its own element type only, as `Array1`, which is invariant, does: `() -> ZZ32` would also match an array of `Bottom`, which walk can ask for, so the witness is a function from `T` to `T`. If a clause then matches at another type than today, on either path, stop this step.

**The test first.** For 2, a unit test of the loader, or a compiled program that asks twice for a class that cannot be made and catches both errors: the same message. For 1 and 3, no program can see them. For 4, no new test: `ArrayFactoryNumberTypes`, `ArrayInferredElementVectorWalk` and the tests that name `array1`, `array2`, a vector or a matrix, on both paths, catch a factory that gives another kind of array; add one case, an empty array whose element type walk leaves at `Bottom`, if none holds it.

**No timing** beyond one run of the program of runtime.md's appendix on the base and on your tree, which shows that the lines were the cause. It counts classes too.

**Files.** `runtimeSystem/Naming.java` (`mangleIdentifier`), `runtimeSystem/InstantiatingClassloader.java`, `compiler/runtimeValues/FException.java` and its copy in `src-one`, `Library/FortressLibrary.fss` (`array1`, `array2`).

**Rows.** None closes. A note on 417 if step 2 changes what it says.

**Reserved points.** An array that is a vector or a matrix where it was not, or the other way.

### X. A grammar's cached parentheses, a folder's name in a class file, and work done for nothing

**The deletions are off.** This rung was drafted to delete about 3,600 lines without a caller. By P-210 an unfinished or unused piece of the team's code is studied first, what idea it carries and what it was a part of, and is deleted only where its idea lives on, improved, in what replaced it. The lists of the four reviews show that nothing calls a piece, not where its idea lives. So each piece stays until a study says so, and a rung that deletes one names that place.

**Wrong today.** Two small faults: a grammar's api read back from the cache loses the parentheses that its template wrote, so a second program that uses it is refused (R-1468); and a program compiled from a folder whose path begins with the tree's own path text gets a part of the folder's name in its class file (R-1668).

**Right after.** The second program compiles. The class file names no folder.

**What you build, in order,** one commit each:

1. No whole file. Those that explorations/reviews/architecture-debt-2026-12-22/evidence/phases.md, section 4, checker.md, section 3, codegen.md, section 5, and runtime.md, section 5, name are the team's, and stay until they are studied (P-210), `ConstraintJUTest` with them.
2. Of the dead methods, fields and branches of the same four lists, only those that the revival wrote: `git show a874948ac:FILE` does not hold them. Search each name again before you delete it, over the Java, the Scala, the grammars, `build.xml`, `bin/`, both library folders and every test folder: the reviews read `e95e207f4e`.
3. The work done for nothing: the text of the Java call stack that the code generator builds for each instruction and throws away (`CodeGenMethodVisitor.java`), the check repeated at each error for a debugger (`STypeChecker.scala`), the five more covers in the comment on Eclipse (leave that one if rung E's lines touch it), the prints before a refused object's error, and the empty `TypeError.b0` to `b5`.
4. R-1668, `NodeFactory.terseSpan`: the tree's path is cut only where a separator follows it.
5. R-1468, `NodeReflection.getPrintableFields`: a template gap's info is among its printed fields. `RoundTrip.java` of explorations/reviews/disk-caches-2026-12-22/scripts/ becomes a unit test over one api of the library and one grammar: written, read back, equal.

**What stays,** though the lists name it: each piece of the team's (P-210), among them `compiler/optimization/Unbox.java`; the bytecode optimizer and its scripts; the helpers that only the prelude binds; `linker/`; `compiler/environments/` with `EnvGenerationPhase` and `ENVGEN`; `CoercionOracle.mostSpecific` and `TypeAnalyzer.anyExclude`, beside rung Q's lines; everything under `repository/`; the 150 lines that the checker seems never to reach; commented-out code inside a method that another rung edits.

**The test first.** For 1 to 3 none: a deletion shows itself by the build, by the byte oracle once, no class differing, and by the count stage's table, equal. For 4, `tools/sibling-folder.sh` of explorations/perf-probes/component-summary/ on the base and after; it needs a folder beside the tree, so no gated test. For 5, the unit test, red on the base at the grammar, where one JVM compiles both programs and so no compiled test shows it.

**Files.** Those of the four lists, less what stays; `nodes_util/NodeFactory.java`, `nodes_util/NodeReflection.java`. Report the lines deleted, by file.

**Rows.** The gather closes 1468 and 1668.

**Reserved points.** A command, a script of `bin/` or a tool of ours that worked and no longer does. The command `typecheck-old`, which only prints that it is gone, is the team's and stays (P-210).

### B. The library's CMP with a QQ, DIVIDES and its two neighbours, = on tuples of four, and the tests that run 4's operations lack

**Wrong today.** `z CMP q` for a `ZZ32` and a `QQ` is refused, though `q CMP z` and `z < q` answer (R-1654). `DIVIDES`, `DIVREM` and `DIVMOD` are declared once, in `Integral`, by a body whose `self` is the trait, into which no integer converts: by reading, `z DIVREM w` for a `ZZ32` and a `ZZ64` is refused, as `floorAverage(z, w)` was in that form; no run shows it. `(s1, 1, 2, 3) = (s2, 1, 2, 3)` is false for two equal strings built apart, where a pair and a triple compare their elements (R-923). And no gated compiled test holds the operations that climb batch 42d carried, since older lines keep their four files out of the compiled runs (R-1293, R-1653).

**Right after.** Each comparison answers by value in both orders, and step 7 runs the four files.

**What you build, in order,** one commit each:

1. **First a check, ten minutes:** a program of your own with `z DIVREM w`, `z DIVMOD w`, `z DIVIDES w` and `2 DIVIDES w` for `z: ZZ32` and `w: ZZ64`, in both orders, under walk and compiled against the one library. Where a call is refused or wrong, write its row (`NEW-B-1`) and take step 2; where all answer, step 2 falls away.
2. The three operators declared on each of the nine integer types beside `Integral`'s bodies, as climb batch 42d declared `floorAverage` and `ceilingAverage`. The way is the judge's of that rung, on P-47 and P-74: "a tree that refuses floorAverage(z, w) for a ZZ32 and a ZZ64" was the other form's fault.
3. R-1654: `QQ` declares its own `opr CMP(self, other: QQ): Comparison`, with the trait's body, as the specification's `QQ` does (`Specification/basic-lib/numbers.tex:417`).
4. R-923: `opr =[\A,B,C,D\]` on tuples of four, in the form of the triple's (`Library/FortressLibrary.fss:5338`). Longer tuples keep today's answer, and the row says so.
5. The tests. R-1293: the seventeen programs' `else => v.asString` becomes `else => "" || v`. R-1653: `tests/ArrayFactoryNumberTypes.fss:40` takes `v DOT v` in a `typecase` arm `v: Vector[\ZZ32,2\] =>`. The lines of `tests/NativeHelperShiftPowerWalk.fss` at R-1277 stay: rung N's rule cures a numeral beside a value there, so the file compiles on the merged tree. Compile the four files, `NativeHelperShiftPowerWalk`, `IntegerMaxNumMinNum`, `IntegerConversionsWalk` and `ArrayFactoryNumberTypes`, against the one library, and name each line that still stops one.
6. The team's `tests/XXXtypeParamShadowing.fss`, whose defect climb batch 42d repaired and which is green: renamed without the `XXX`, its refusal pinned by a `.test`.

**The test first.** `tests/XXXRationalCmpIntegerFirst.fss` promoted; `tests/StrictEquivalenceRuleWalk.fss`, whose 4-tuple case asserts `false` today, turned to `true`; step 1's program in the family of `floorAverage`. Each catches a comparison or a division that the order of its operands decides. Step 5 is a change of tests alone, and what it catches is an operation of climb batch 42d that breaks compiled.

**Files.** `Library/FortressLibrary.fss` and `.fsi`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` and `.fsi`; the tests.

**Rows.** The gather closes 1654, 1293, 1653 and step 1's, and narrows 923 to tuples of five or more.

**Reserved points.** A line of the team's tests whose asserted value changes: only `StrictEquivalenceRuleWalk`'s, which is the revival's, is expected.

### L. A tool that checks that the compiled classes fit together

**Wrong today.** A call to a method that does not exist is found only when a program runs into it. 59 rows of the code generator's 230 are such mistakes, 30 of them open. The one check that exists is off, only prints, and looks at one class at a time (explorations/reviews/architecture-debt-2026-12-22/RANKED.md, item 1).

**Right after.** One command reads the jars that a suite or a run left, with the classes that the loader stamped, and lists each call or field that resolves nowhere, each class that can be made and lacks a body for a method of its interfaces, and each method that fails the JVM's verifier. It takes seconds and loads no class.

**What you build.** `explorations/coordinator/tools/link-check/`: `LinkCheck.java`, `run.sh` and `README.md`. Start from the program of the appendix of explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, 60 lines, which read 3,424 stamped classes and checked 39,801 calls in 1.6 s.

1. The input: jars or folders to check, then `--`, then what they may call. An owner that names an instance which the run did not stamp is counted apart, not reported.
2. The three checks above. The verifier: ASM's analyzer with the class hierarchy read from the input.
3. The findings grouped by shape, with one rule for each shape that is right as it is: the trial's first, abstract methods with the mark that keeps a declaration's own method apart from its dispatch method. Each rule stands in the README with its reason.
4. How the stamped classes are written out for it: the loader's log or dump that the trial used. If there is no way without an edit of the loader, take only what a run can save today and say so.
5. A run over the one library's fourteen jars, the prelude's five, and what microGPT's quick checks stamp. Each shape that is left is a known row, a new row with a program that dies, or a rule. The trial's own finding, R-1603, must be among them, and `FlatArrays$Matrix$RTTIi` is looked at.

It reports only and exits 0; the coordinator adds it to the gate after the landing.

**The test first.** No Fortress program sees a tool. `test_run.py` beside it, as the count stage has one: a class made by hand that calls a method that is not there is reported, and the same class with the method is not. It catches a tool that says nothing because it reads nothing.

**Files.** `explorations/coordinator/tools/link-check/` alone, and new rows. No file of the original tree.

**Rows.** None closes; 1603 is rung G's.

**Reserved points.** None.

## 4. What the batch leaves out, and why

Against the list that it was planned from:

- **Operator parameters under walk** (R-1520, R-1642 to R-1644, and the checker's reading of the index's class beside them): out by the brief; no library code uses them.
- **`SUM` and `PROD` over a program's own number type** (R-436): the repair is not known. The one that its row names, the specification's `HasIdentity`, needs a fourth kind of `where` clause that the checker parses and ignores (`perf-probes/where-clauses/REPORT.md`, B.4). A smaller one may serve every sum that has a term: a range's sequential leaf that starts from its first term, not from the identity. A probe is to settle whether the reduction protocol of `RangeInternals` and `Generator2` lets a leaf do that, for parallel and nested generators, and what an empty sum then says. Then one rung.
- **The second step of the facts** (the class headers for the frames, R-1610, and `run`'s refusal of mismatched jars): designed, not built by the probe; the work on value layouts needs it, and nothing here does.
- **Walk's half of R-1639:** walk compares no static types at load until it runs the checker (P-12).
- **R-1659,** a program's own trait beside a library's of its name, such as `trait Maybe`: its repair, that name binding counts on-demand names apart, changes which type every unqualified name finds. It needs a probe of how many programs and library files rest on today's reading, after rung A's R-1604. Rung M does not wait for it.
- **The other 12 pieces that the review of climb batch 42d sorts under "a probe first"** stay there, but R-1307, R-1635 and review-routed.1, which rung D builds.
- **Nothing for the speed of programs,** and no benchmark, by the brief. K's lines are here since every test and gate pays for them.

Two pieces of the list changed on the way:

- The four lines of `NativeHelperShiftPowerWalk` at R-1277 need no program of their own: rung N cures them on the merged tree.
- The four dead folders of the caches are off the list: they are the team's and stay, with the code that names them, `compiler/environments/` with its phase and the bytecode optimizer (P-210).
