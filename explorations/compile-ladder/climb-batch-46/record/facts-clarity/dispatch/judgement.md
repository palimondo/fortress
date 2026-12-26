<!-- The judgement of the clarity workflow's chunk "dispatch" of FACTS (re-sort mode: F-664, F-667, F-668, F-455, F-473, F-377, F-385, F-640, F-669, F-672 and the row R-1472), 2026-12-26, after the second cold read: 7 apply; F-473, F-377 and F-672 (with R-1472) held, each for a sentence that a run refutes; the runs, the trial on a scratch copy, the measures, and what waits on the applier. -->

# Chunk "dispatch": judgement

Base: the ten lines of FACTS and the row R-1472 stand on `main` at `661ef5f6a3` as at `f65be402a1` and as in `plan.md`, and the code is that of `f65be402a1`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`.

**Verdicts: 7 apply, 3 hold.** Applied: F-664, F-667 with F-455 (a claim moves between them), F-668, F-385, F-640, F-669. Held, each alone: F-473, F-377, and F-672 with the row R-1472. `final.apply` is `proposals.apply` without the three held blocks. There is no `final.rewrite`, since its one row goes with F-672. Nothing is merged, split, removed or added.

Each hold has one ground, a sentence that says more than what happens. `queue.md` has the words that mend it, and the runs settle them, so the curator need not be asked. The three held texts are better than the old ones in the rest.

I read each point that `check.md` named as a failure in the final text and at its source, as if its wording had no source yet, and ran small programs against the sentences that speak of every case.

## The held entries

- **F-473: hold,** for "The run dies where the name stands in a tuple" (`check.md`, F-473, 1). It dies where the tuple stands at no tuple type. At `(Any, ZZ32)`, where no arrow type receives the name either, the program runs (run 1). The old text has the same fault. The rest holds: `CodeGen.overloadedValue`, `declarationReceivedAt`, `memberValue`; `OverloadSet.entryAmong`; the three refusals; `idy(s)` runs and `idy(t)` dies, as "can die" says; R-1257, R-1009. The removals of C7 and C13 pass: F-677 says that its rule holds for the function as a value, and the limits are said of names that no arrow type receives.
- **F-377: hold,** for two sentences.
  - "a call of a function on `self` runs without a cast if the variable is a size" (`check.md`, F-377, 1) was seen in one form alone. With a type parameter that the checker infers from `self`, the call dies (run 2). No row holds it. F-456 has the limit "an opened size inside a type argument", and a reader of F-377 does not see that `idy(self)` is that case.
  - "only `self` and a `typecase` clause's name … get the reading": a variable without a type, `v = self`, gets it too (run 2). The old text says the same.
  - The rest holds: `Conversion.holds` sets the self type aside and has no other case for it; R-1689 and R-1071 (run 2). The removals pass. C3's places are F-640's, C9 is F-553's, C10 is false. For C6, such pairs run (run 2, and run 6 of `check.md`), and no live file cites the claim.
- **F-672: hold,** with **R-1472.** "crashes the checker where an arrow type gives it its static argument (R-1829)" is too wide: the crash comes at a call's argument or operand, and a declared variable, a result and a tuple's element take the reference (run 3). The rest holds: `ManglingClassWriter.erases`, and `CodeGenClassWriter.erases` for a template; the name takes the text of each erased type, and `<init>` none (`Naming.mangleMethodSignature`, `visitMethod`); `STypesUtil.resultAsWritten` and `reduced`; `TypeNormalizer` and `TreeCheck`'s `NORMAL`; R-1830 with its condition (runs of `ff = orNone[\String\]`, refused, and `take(orNone[\String\])`, which runs). The choice: the rung's decision 2.
  - The row passes by itself: `Union.RTTIc.factory` takes two, `MethodInstantiater.rttiReference` pushes one for each member, and `RTTI.runtimeSupertypeOf` asks each of `unionMembers`. It takes a half sentence of F-672, so it waits with it.

## The applied entries

- **F-664: apply.** `Functionals.chosenMethod` and `schemaAtBounds` (`FnNameInfo.normalizedSchema` puts the bounds in, the trait's too); `Operators.scala` writes the setter on the `FieldRef` at the left side; `DesugaringVisitor` hands `getOverloading()` on in three places; `CodeGen.forMethodInvocation` reads the type and the schema and no name. The limit on a function's call: `STypesUtil.rewriteApplicand` gives the reference the reachable declarations and `bestArrow`. The test holds method calls, field reads, assignments and subscripts. C4's removal passes: no live file has the two methods' names, and `Method.nameAtCalls` answers for them. The mark: the probe's "8.3 Decisions", 2, "The curator can overturn them".
- **F-667 and F-455: apply,** as one group, since F-455's C12 moves into F-667's limit on dotted calls, with "as its declaration does".
  - **F-667.** `Entry.of` and its callers: the writers, `OverloadSet.entry`, `pushFnRef` with `calledEntry`, `entryAboveCovered`, `forwardToMember`, `traitBody`. `ClassPlan.Member.methodName`, `desc` and `staticDesc` come from `NamingCzar`, an inherited generic method's too, so the cut exception is right. The last branch of `pushFnRef` names the three kinds of value. One place that asks is not in the list, a small point (below, "For the coordinator").
  - **F-455.** The five corrections hold at `ClassPlan.answer` (`below` takes a declaration with as many parameters), `writePlanned`, `dispatched` and `generateTopLevelOverloads`, F-409 and F-378, and R-1264, whose second shape I ran (run 4). The slot: `ClassPlan.Member` and the probe's "Decisions", 1. The order of the arms: `MemberOracle`, its comment, `underItsConditions`, the rung's "7. Decisions", 2. The dispatch that calls itself: `StackOverflowError` in the rung's section 4 and in `REPAIR-review.md`. I read the head of each test beside its claim. The comparison: `differences.py` and `known.tsv` as the entry says; I ran it over the four tests alone, and each gives new differences and the exit code 1 (run 5). That there are no others is the check's run 1, whose 20 are 12, 3, 3 and 2 of these four. The seven tests that leave the list are each one more case of a claim that a named test holds.
- **F-668: apply.** `ClassPlan.interfaceEntries` and `takeUnexported` (an abstract method stays in the trait's own interface), `classEntries` for the trait's class and for an object of the component. R-1264's second shape: run 4. R-1695's `AbstractMethodError`, R-1820 and R-1809 in their text of today. The mark without "the two other ways" is right: the report's other ways are not the two wrong places.
- **F-385: apply.** `MethodInstantiater.visitMethodInsn` and `interfaceByClassFile`, its comment; the superclass and the circular load: `rung-self-arm-closure/REPORT.md`, section 1, 3, and its run on the old code. What `testACallIsVirtualOnAClass` asserts is as the entry says. The mark has the common words, and "a default of a batch's plan" is fork Q2 (`CLIMB-BATCH-33.md`, 13).
- **F-640: apply.** `CodeGen.compile`, `leave`, `ofArm`, `answered`; `Wanted`, `Left`, `Conversion`; `generalizedCastTo`; `emitVarargsArray` and `callAbove` cast as the list says. The limit at a type variable: a tuple of just the instance's type passes, and one of a type below it dies (run 6). The marks: the probe's "3. The decisions", 5 and 6; no text of the batch puts them to the curator. `MethodNeverReturnsCompiled` holds the claim on `Bottom`. The three sentences on a task's class stand word for word as `proposals.md` quotes them.
- **F-669: apply.** `Taken.at`, `Taken.whole`, `takenBy`, `evalVarargs`; the branch of `forMethodInvocation` with static arguments drops the answer (R-1764). C5 changes no decision, and C7 is F-350's, with its test.

**No POSITIONS entry decides any of the nine choices that the ten texts mark** (searched for bridge, slot, opcode, default method, boxed, one plan, overloaded function).

**The second cold read.** It drew the right consequence from each of the seven. What it still raises is terms, all in `concepts.md`, where I added three (`Wanted.ANY` and `NOTHING`, the caller's set, methods that meet), and sentences of the skill that these entries make false, in `concepts.md` too.

## The runs

The build of `main`, the prelude, one thread, a private caches folder, now deleted. `s` and `t` are overloaded: `s(x: ZZ32)` beside `s(x: Any)`; `t(x: ZZ32)` beside `t(x: ZZ32, y: ZZ32)`; `idy[\X\](x: X): X = x`.

1. **F-473.** `y: (Any, ZZ32) = (s, 1)`, and `pass(s, 1)` and `pass((s, 1))` for `pass(p: (Any, ZZ32))`, run. `z = (s, 1)` and `x: Any = (s, 1)` die, 'Unable to read serialized data for Intersection⟦⟧'. `idy(s)` runs, `idy(t)` dies. `g = t`, `g: ZZ32 -> String = t`, a tuple's element, an object's parameter and an `if` run the right declaration. Walk runs each of them that I tried (`z`, `y`, `idy(t)`).
2. **F-377.** In `trait NatParamT comprises { Nt[\n\] } where [\nat n\]`, with `size[\nat n\](x: Nt[\n\])`:
   - run: `size(self)`, `size(if c then self else self end)`, `two(self, 4)`, `size(same(self))`, `x = self; size(x)`; a function over `Any` and one over `NatParamT`; `idy[\Any\](self)`;
   - die, 'ClassCastException: class Nt⟦3⟧ cannot be cast to class Nt⟦n⟧': `idy(self)`, `pr(self, 1)` for `pr[\X\](x: X, n: ZZ32)`, `Bx(self)` for `object Bx[\T\](x: T)`. Walk runs `idy(self)` and `pr(self, 1)`;
   - refused: `szf(self, 1)`, a functional method that `Nt` alone declares; walk answers 4.

   In `trait Q comprises { R }`: `v = self; den(v)` runs, `v: Q = self; den(v)` is refused, `self.mm()` is refused (R-1071), and `szf(self)`, `idy(self)`, `pr(self, 1)` run. At a type variable, `inside(self)` dies (R-1689). A self-typed trait's `(T, T)` of arms that hold `self`, and a function expression that answers `self`, run.
3. **F-672.** `orNone` as in the entry, no static argument written. Run: `f: (String, Boolean) -> String = orNone`, the same at `(ZZ32, Boolean) -> Any`, `h := orNone` for a local variable, `ret(): (String, Boolean) -> String = orNone`, `(a, b): ((String, Boolean) -> String, ZZ32) = (orNone, 1)`. Crash, 'T is not in the kind env': `app(orNone)`, `H(orNone)` for an object's parameter, `O.m(orNone)`, `orNone BOXPLUS 1`. Walk runs `app(orNone)`.
4. **R-1264's second shape**, `perf-probes/class-plan/programs/UnexportedOverride.fss`: `T.m` for the object that lists the trait first, `Base.m` for the other.
5. **F-455.** `class-plan/compare.sh` on the four tests, then `differences.py` on its file: new differences of each of the four, exit code 1.
6. **F-640.** `hold[\T, U extends T\](x: U, y: T): T = x` at `(Any, Any)` twice runs; at `(Any, Any)` and `(ZZ32, ZZ32)` it dies, `ClassCastException`.
7. **F-385's untested limit.** `object Gp[\T\](x: ZZ32) extends Shape[\Gp[\T\]\]`, whose trait's default body calls a method on a value of the self-type parameter, runs.

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: none. A line number, a skill's name: none. Each test that the ten texts name stands in the folder that they give, and each cited section exists; F-672's "4. The mend" is the beginning of a longer title.
- `proposals.apply` and `clean.txt` hold the same ten lines, and `final.apply` seven of them, letter for letter.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply`, seven entries "rewritten", exit 0; `record.py check`, and with `--base HEAD`, "FACTS.md 528 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before. Each of the seven lines stands in FACTS letter for letter.
- Then, on the same copy, the three held texts with the words of `queue.md`, and R-1472: the tools took all four, 0 failures, "1849 rows, 0 fail the template". The copy is deleted, and `md5sum` shows the six files of `main` unchanged.

## Measures

- **Entries:** 10 old, 10 new, of which F-473, F-377 and F-672 stay old.
- **Characters:** 25,450 old, 30,661 new; 30,626 with the three texts of `proposals.apply`, 31,120 with the words of `queue.md`. **Openings:** 1,787 old, 1,454 new; 1,192 once the three land.
- **Claims** (119 in `plan.md`): kept 75, some corrected or shortened; moved 1 (F-455's C12, to F-667); sent to a row 0; kept for a receiver's chunk 1, a part of F-640's C11, counted among the kept; removed 4 (F-664's C4, F-640's C8, F-669's C5 and C7); held 39.
- **Rows:** 0 rewritten, 0 added; 1 held (R-1472).
- **Entries over 600 characters:** 10 old, 10 new.
- **Tokens that the writer stream wrote:** 458,030 (`writer-1.log`) and 230,080 (`writer-2.log`, a fresh session).
- **Each entry's length**, in characters. "Check" is the checker's table, on the text before the fix round; "Bytes" is `wc -c` of the final line with its newline.

| Entry | Old | Check | Final | Bytes | Opening old | Opening final |
|---|---|---|---|---|---|---|
| F-664 | 1,291 | 1,612 | 1,714 | 1,715 | 147 | 113 |
| F-667 | 2,112 | 3,123 | 3,292 | 3,293 | 210 | 118 |
| F-668 | 2,014 | 2,241 | 2,289 | 2,290 | 233 | 161 |
| F-455 | 4,579 | 5,716 | 6,122 | 6,123 | 147 | 160 |
| F-473 | 3,325 | 3,269 | held: 3,325 (the new text 3,413) | | 294 | 294 (123) |
| F-377 | 3,114 | 2,337 | held: 3,114 (2,491) | | 105 | 105 (105) |
| F-385 | 1,625 | 2,353 | 2,459 | 2,468 | 105 | 105 |
| F-640 | 3,154 | 3,765 | 4,080 | 4,081 | 197 | 87 |
| F-669 | 2,169 | 2,092 | 2,199 | 2,200 | 154 | 116 |
| F-672 | 2,067 | 2,301 | held: 2,067 (2,567) | | 195 | 195 (104) |

## For the coordinator

- **The three held entries need words, not a decision** (`queue.md`). Their texts are the blocks of `proposals.apply` and the row of `proposals.rewrite`.
- **R-1829's claim is too wide,** "where an arrow type receives a reference". It crashes at an argument or an operand of a call (run 3), as its own cause says, "The call first asks". R-559's third route, "in a tuple that no arrow type receives", is too wide in the same way (run 1).
- **Two defects without a row** (run 2), both in a trait that `comprises` a type at a size, and both run under walk: a call dies whose type parameter is inferred from `self`, `idy(self)`; and the checker refuses a functional method that the listed type alone declares, `szf(self, 1)`. Workaround of the first: write the static argument, `idy[\Any\](self)`.
- **A test for F-385's limit.** The program of run 7 passes. As a test it would close "no test runs a generic object that lists a self-typed trait first".
- **`perf-probes/class-plan/known.tsv`** lacks the lines of the four tests. With them the tool ends with 0, and F-455's text on them goes. That text is a measurement of one commit, and the next edit of the tool makes it old.
- **F-667, one place more that asks `Entry`,** not needed: the class of the template at a call of a generic name that an overload set of the component holds (`CodeGen.genericTemplate`, by `OverloadSet.entry`; F-603 says it). The method's name and signature are the call's own there, so the limit is right.
- The skill's four false sentences and two rules of work: `concepts.md`, "For the skill writer". The facts of `compare.sh` in F-455 belong into the skill's "Testing an edit here", once it has the rule.

## For the chunks that follow

- **Kept in F-640 for F-135,** in whatever chunk takes F-135 (what a compiled task's class is generic over): the three sentences from "The class of a task or of a function expression has to be generic also" to "(`compiler_tests/TaskValueAtTypeVariable`).", as `proposals.md` quotes them, F-640. The test goes with them. No line cites F-640 for the claim.
- **Claims of a giver outside the chunk that now stand here too:** none.
- **Homes that depart from the plan:** none; the plan named none.
- **For the applier, with F-455** (`final-repoint.md`): F-483, "(F-455)" is to be cut.
- F-636 (the form of an argument) and F-669 (the code that makes it) are the behaviour and the mechanism of one thing. Read them together when F-636's chunk is next open.
