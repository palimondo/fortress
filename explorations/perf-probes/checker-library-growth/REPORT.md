<!-- Why the compiled checker takes so much longer over the one library since ZZ8, ZZ16, NN8 and NN16
came in (e143d45f00), and what stops it growing so. For the rung that builds the
fix. Method: the count stage's checker run over one checker's code (e95e207f4e) with four libraries: without the
four types, with them, with four clones more, and with run 4's rung I2; copies of the checker's sources with
counters in them, ahead of the build on the class path; four patches, counted and audited in the same way.
The patches are in patches/, the tools in tools/; the first section says what has landed. -->

# The checker's growth with the library's number types

## Where it stands, 2026-12-23

- **All four patches are landed**, climb batch 43's rung Q (`b82bca83f0`), with the two tests that section 8 asks for, `TypeSchemaAnalyzerJUTest` (256 comparisons before, 16 after) and `AnswersMemoJUTest`. The answers are the same: the stage's table and whole output are equal.
- **The count stage** took 180 s at the last gate before it and 105 s at climb batch 43's (F-240), where the 82 `=` between number types also left the library.
- Defect 1 of section 9 is R-1673, open; a second one found by the rung is R-1674.
- **What comes after it:** the checker still asks a call's questions again where one expression holds many calls, as `tests/RationalTest.fss` does. That is `../rational-compile/`, planned for climb batch 44.
- The numbers below are those of the code before the landing.

## 1. In short

- **The four types raise the checker's work by 57 %, and three habits of the checker make 86 % of the rise.** Each
  habit answers one small question again and again, and the number types multiply how often. Counted in tree nodes
  walked: 383.0 million without the types, 602.7 million with them.
  1. **55 % of the rise: every use of an overloaded name compares each two of the name's declarations**, to drop
     duplicates from the type of the reference. `=` has 68 declarations in reach without the types and 118 with them, so
     one use of `=` makes 27,612 comparisons, up from 9,112. Half of that work computes a result that nothing uses.
  2. **17 %: the arrows of a type's coercions are built again at each question.** 95,827 questions build 449,613 arrows,
     about 167 different types.
  3. **14 %: the ranking of a call's candidates decides the same pairs again.** 60,390 rankings.
- **Four patches (`patches/`) take the work from 602.7 to 130.4 million nodes, and the rise of the four types from
  219.7 to 9.9 million.** The checker's answers are the same: the table, the whole output, and every type,
  overloading and coercion that the checker writes into the library's tree (section 5).
- **The first patch alone, 24 lines of code, takes away 290 million nodes**, more than the four types added.
- **The next four types would cost more than these did**, 316 million nodes, with the code as it is, and 10 million with
  the patches (section 6).
- One part is new: 9aacbb04ca (2026-12-16) calls the comparison of cause 1 twice for each reference, and the second
  result is not used. The comparison itself is the team's.

The count stage, by the skill's method, one run each, back to back, `time explorations/coordinator/tools/checker-count/run.sh ...`:

| run | code | real | user | load at start |
|---|---|---|---|---|
| base | `/home/user/fortress-base42d`, e95e207f4e | 201.8 s | 292.1 s | 5.26 3.03 2.67 |
| change | this tree, the four patches on e95e207f4e, built with `ant compileAll` | 84.4 s | 153.1 s | 3.65 3.47 2.94 |

Machine: nproc 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-22 06:20:50, JDK 25.0.5.1,
`FORTRESS_THREADS=1`. Another agent's JVMs ran on it.

## 2. The method

One checker, e95e207f4e, over four libraries, so that the library is the only thing that differs:

| library | how it is made | declarations of `=` | coercions |
|---|---|---|---|
| none | e95e207f4e with e143d45f00's edits of the four library files taken back | 55 | 26 |
| four | e95e207f4e | 105 | 53 |
| eight | `tools/clone-types.py`: each block that e143d45f00 added a second time, for ZZ4, ZZ12, NN4 and NN12; a native body raises | 155 | 80 |
| I2 | the tree of run 4's rung I2 at 2e96b6f9b0, read only | 113 | 57 |

(The last two columns count lines of `Library/FortressLibrary.fsi` and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`.)

- `tools/run-probe.sh` runs the count stage's checker with its flags. `tools/instrument.py` puts the counters into copies of the
  checker's sources.
- **The measure of work is a tree node walked by the generated `Walker`.** Each substitution, normalization and copy of a type goes
  through it, and it holds most of the profile. A node belongs to the innermost cause that is open, so the causes add up
  to the whole, with nothing left out. The machine's load does not change it. The CPU seconds beside it are the checker's
  thread alone, one run each, with the counters in: they show the order of size.
- The line numbers below are e95e207f4e's, under `ProjectFortress/src/com/sun/fortress/scala_src/`.

## 3. The causes

| cause | none | four | rise | share | CPU s, none, four | patched: none, four |
|---|---|---|---|---|---|---|
| 1 the type of a reference | 172.8 | 294.4 | +121.5 | 55.3 % | 29.1, 46.1 | 4.4, 4.5 |
| 2 the coercions of a type | 19.3 | 57.7 | +38.3 | 17.4 % | 3.7, 10.1 | 0.0, 0.0 |
| 3 the ranking of candidates | 14.2 | 44.3 | +30.2 | 13.7 % | 5.9, 15.2 | 0.8, 1.2 |
| 4 duplicates beside the implicit library | 4.0 | 13.2 | +9.2 | 4.2 % | 3.5, 7.9 | 2.0, 5.0 |
| 5 the coercion of an argument | 6.7 | 15.3 | +8.6 | 3.9 % | 3.7, 6.5 | 3.0, 4.0 |
| 6 the return types of a pair | 88.2 | 92.1 | +3.9 | 1.8 % | 38.9, 42.5 | 49.6, 50.7 |
| 7 the duplicates of an overload set | 17.5 | 20.8 | +3.3 | 1.5 % | 10.0, 11.4 | 7.2, 7.8 |
| 8 the overloading rules of a pair | 18.6 | 19.9 | +1.3 | 0.6 % | 8.6, 9.5 | 13.1, 13.8 |
| everything else | 41.6 | 45.0 | +3.4 | 1.6 % | 35.5, 38.7 | 40.4, 43.4 |
| all | 383.0 | 602.7 | +219.7 | | 138.9, 187.9 | 120.5, 130.4 |

(Millions of nodes. `tools/compare-counts.py` prints this table and the events below from the runs' outputs.) By CPU time, causes 1 to 3 are 67 % of
the rise, 4 and 5 another 15 %, and 6 to 8 12 %.

The amounts behind them:

| event | none | four | eight |
|---|---|---|---|
| calls and operators checked in the component | 3,314 | 3,422 | 3,502 |
| their candidate declarations | 27,932 | 39,422 | 52,964 |
| declarations of `=` that a reference in the component reaches | 68 | 118 | 168 |
| pairs of types compared for the references' types | 1,714,516 | 4,662,620 | 9,896,212 |
| rankings of two candidates | 33,703 | 60,390 | 98,925 |
| questions for a type's coercions | 46,048 | 95,827 | 167,879 |
| arrows built to answer them | 132,981 | 449,613 | 1,059,336 |
| different types asked about | 148 | 167 | 189 |
| arguments offered to a coercion | 19,285 | 31,321 | 45,625 |

The number of calls barely moves. Each call costs more, because it meets more declarations and more coercions.

### 3.1 The type of a reference

A reference to a function or an operator gets the intersection of its declarations' types as its own type (`typechecker/impls/Functionals.scala:2519`,
`useful/SExprUtil.scala:124-151`). `TypeSchemaAnalyzer.removeDuplicates` (`types/TypeSchemaAnalyzer.scala:330`) first drops the types that are written alike.
It compares each type with each one before it. Where either has static parameters, a comparison instantiates one of the two, which copies its tree twice
(`:287-323`).

- **It grows with the square of the declarations of a name, at each use of the name.** A set of n has n(n-1)/2 pairs. They are compared for the
  declarations' types and again for their schemas, and all of that twice.
- **`=` is where the number types meet it.** Each number type declares `=` with itself and with each type that converts into it or that it converts
  into. So the declarations of `=` grow with the pairs of related types, and the comparisons with the square of those. `=` makes 81 % of the comparisons with the
  types in, and 91 % of the rise of them: 272 calls of `addOverloadings` with 118 declarations each, against 236 with 68.
- **The second computation is thrown away.** `Functionals.scala:2519` calls `addOverloadings` twice, the second time with `skipOverloads`, for
  which `SExprUtil.scala:136-148` computes both intersections and uses neither.
- Of the comparisons of types with static parameters, those where the second has a parameter of its trait (a lifted one) can only say
  "different": the instance keeps that parameter, and the other side has none (section 9, defect 1). They were most of what was left.

### 3.2 The coercions of a type

`CoercionOracle.getCoercionsTo` (`typechecker/CoercionOracle.scala:108-138`) answers which coercions lead into a type. For each coercion that the type declares, it builds the
arrow from the declaration and instantiates it. Nothing keeps the answer.

- **It grows with the candidates that a call tries times the coercions into each parameter's type.** The types raised both: `ZZ32` declares 5 coercions in place of 1, `ZZ64` 7 in place of
  3, `ZZ` 9 in place of 5.
- Two thirds of the questions come from the ranking (cause 3): `rejects` (`:103`) asks for them.

### 3.3 The ranking of candidates

`Functionals.typedApplicationOfChecked` orders the candidates of a call by `moreSpecific` (`Functionals.scala:1179`, `:1407`, `:1426`). For two that both need a coercion,
`CoercionOracle.moreSpecific` (`:79`) compares their parameter types by subtyping, exclusion and coercion.

- **It grows with the square of the candidates that fit by coercion.** A small number type, or a numeral, converts into most of the number types, so most declarations
  of `=` or `+` fit. By that reading, ZZ8 to NN16 cost more here than another wide type would; I did not measure a wide one.
- With the patch, the component asks 45,128 of these questions and computes 2,281.

### 3.4 The smaller ones

- **Duplicates beside the implicit library** (`typechecker/OverloadingChecker.scala:370-376`): each declaration of a unit against each declaration of that name in each api
  that every unit imports. For `=`, FortressBuiltin's 8 beside FortressLibrary's 51 became 40 beside 69.
- **The coercion of an argument** (`CoercionOracle.scala:334-372`): each candidate tries each coercion into its parameter's type. Four of five arguments offered have none.
- **The pairs of an overload set** (causes 6 to 8, `OverloadingChecker.scala:916`, `:1208`, `:1392`): FortressLibrary's component checks 6,887 pairs of its own declarations, up from
  5,561. A pair of plain number declarations is cheap beside a pair of generic ones, so the types add little. But this work is large at rest: 124 of the 383 million nodes come before
  the first small number type. Section 7 gives what is left of it.

## 4. The checks of each expression

The coordinator asked for this count, for finding 2 of `explorations/reviews/architecture-debt-2026-12-22/evidence/checker.md`: that operands are checked two or three times at each
nesting level. Counted over FortressLibrary's component, an expression being one place in the source with one node class:

| | none | four |
|---|---|---|
| expressions | 14,278 | 14,728 |
| checks | 18,794 | 19,420 |
| checks for each expression | 1.32 | 1.32 |
| checked once | 10,675 | 11,037 |
| checked twice | 3,246 | 3,294 |
| checked three times or more | 357 | 397 |

- **It explains none of the rise.** The checks grew by 3.3 %, as the expressions did, by 3.2 %.
- **It is a constant factor on the causes.** References are checked 1.76 times each, in both libraries, so it multiplied cause 1 by that much.
- **The repeats are real.** In the library the most is 13 checks of one expression, a reference at `Library/FortressLibrary.fss:3553`. `programs/NestedChecks.fss` nests one form in itself. In a loose
  juxtaposition of numbers, `a (a (a a))`, the operand at level k is checked k+1 times: 3, 5 and 7 times at the bottom of 2, 4 and 6 levels. A chain of nine `+` written without parentheses checks its innermost sum 9 times.
  A nested `+` with its parentheses is checked once, and a nested call `g(g(a))` has its function checked twice at any depth.
- **So the claim holds that operands are checked again at each level, but the checks add up and do not multiply**, in the forms that I tried: the work under n levels grows with the square of n. I did not try the tight juxtaposition of
  functions, subscripts, reductions or function expressions.
- In the library, only 584 of the checks are of a node that already holds a type. The rest of the repeats start again from the operands as written, or from a new node around them.

## 5. The patches, and why the answers stay

They apply in order on e95e207f4e with `git apply`. No path names a type or a function of the library (P-190).

| patch | what it does | nodes it takes away, with the four types |
|---|---|---|
| `1-type-of-a-reference` | compares a type only with the kept types of its outline; computes the intersection only where it is used; answers a comparison with a lifted parameter at once | 289.9 |
| `2-answers-asked-once` | a memo of yes-or-no judgements on two types (`TypeAnalyzer.answered`), for the ranking and for "does it coerce" | causes 3 and 5, and most questions of cause 2 |
| `3-coercions-of-a-type` | keeps the coercion arrows of a type without static arguments in the trait table; refuses an argument before it instantiates an arrow with nothing to infer | causes 2 and 5 |
| `4-overloading-without-inference` | reads two domains without static parameters by plain subtyping; asks the Return Type Rule only where one is below the other; `TypeSchemaAnalyzer`'s memos through patch 2's | causes 4, 6, 7, 8 |

**The outline** (patch 1) is a number made from the names of the traits in a type and its shape, with every variable read alike. Types that are written alike up to the names of their static parameters
have one outline, so no duplicate is missed. Types of one outline are compared as before.

**The memo** (patch 2) follows the rule that F-235 set for the checker's memos. Its key is the judgement and the two types. An answer that read the kind environment stays in its analyzer and marks
its reader. One that read none is shared through the trait table. One that opened a size is not kept.

**What was compared**, the patched checker against e95e207f4e's, over the library with the four types:

- The count stage's table and its `run.txt`: equal in the timed pair above: `diff` prints nothing, and `cmp` with each tree's path replaced by `TREE` finds no difference. `#total 0`, `#locations 0`, `#crash none`.
- **The checked trees of the 15 units, whole** (`tools/same-trees.sh`): equal. The component's tree is 43 MB of text and holds each inferred type, static argument, overloading and coercion. This is the strong check, because the
  library has no error to compare. Two things are masked: source places inside types, which type equality does not read either, and the running number in the name of a size opened from a value
  (`n#65`), since fewer questions open fewer sizes.
- **The audit** (`tools/audit.py`): each answer that a patch gives by a shorter way, computed again the old way. Over the count stage's run, 2,364,183 comparisons and no difference. No reused answer had read a
  context that its mark hides.
- **The same audit over the distance stage**, the fourteen components and their bodies: 4,072,524 comparisons and no difference. Its table equals climb batch 42c's landed one (0 errors) but for the seconds and the machine.
- **The compiled tests, for the refusals.** `ant testOnly -DtestPattern=CompilerJUTest` on the patched build: 1,697 tests of the compiler track and 105 of the othercompiler track, one failure,
  `GroupJoinsOnJvmErrorCompiled`, 'at the group's end: started 0, flag 0'. It is my shell's `FORTRESS_THREADS=1`: the test needs a second thread. The base build fails it the same at one thread and passes it at four, and so does
  the patched one. The checker's nine unit classes pass (`TypeSchemaAnalyzerJUTest`, `TypeAnalyzerJUTest`, `ExclusionMemoJUTest`, `ReductionMemoJUTest`, `TraitTableMemoJUTest`, `OverloadingJUTest`, `STypesUtilJUTest`, `FormulaJUTest`,
  `MethodSizeJUTest`). Not run: `ant testOneLibrary`, the library track and the byte oracle. The rung runs them.

| audited | comparisons | different |
|---|---|---|
| lists of types without duplicates | 74,026 | 0 |
| a comparison with a lifted parameter | 332,156 | 0 |
| `moreSpecific` | 42,847 | 0 |
| `coercesTo` | 27,628 | 0 |
| subtyping of domains and arrows, emptiness, the Return Type Rule, from the memo | 132,872 | 0 |
| coercions of a type | 98,404 | 0 |
| an argument refused with nothing to infer | 358,478 | 0 |
| domains without static parameters | 139,106 | 0 |
| the Return Type Rule of plain declarations | 30,722 | 0 |
| no static parameters to insert | 1,127,944 | 0 |

**What could go wrong with the answers, and what would show it:**

| patch | the risk | what shows it |
|---|---|---|
| 1 | an outline that reads something which `syntacticEq` does not compare: a duplicate then stays in a reference's type, which names a reference with written static arguments in the generated code | no test calls `removeDuplicates`: the rung writes one. The byte oracle, and the one-library track |
| 2 | an answer shared that depends on the declaration around it. The new mark in `CoercionOracle.whereHolds` covers the one read of the environment outside `TypeAnalyzer` that an answer rests on. One read goes past the key: `TypeAnalyzer.carriesOwnStaticParams` (`types/TypeAnalyzer.scala:1104`) compares source places of static parameters, which type equality ignores. The subtype memo `pSubMemo` has had that limit before | `ExclusionMemoJUTest` and `ReductionMemoJUTest` give the form of the rung's own test. The 12 `.test` files that pin an ambiguous call or coercion, `XXXCoercionTieAmbiguous` and `XXXInferAmbiguousCoercion` among them |
| 3 | a coercion's arrow that changes after it is kept. Its return type is its trait, fixed when its index is made (`compiler/index/Coercion.java`) | `compiler_tests/`' coercion tests, 30 `.test` files |
| 4 | a pair of plain domains that `subtypeED` read otherwise than subtyping does, so a refusal lost | `TypeSchemaAnalyzerJUTest`, `OverloadingJUTest`; the 59 `.test` files that pin 'Invalid overloading', the 27 with 'multiple declarations' and the 16 with 'the return type of' |

## 6. What the next number types cost

Millions of nodes, the whole run:

| library | as it is | patched |
|---|---|---|
| none of the four | 383.0 | 120.5 |
| the four | 602.7 (+219.7) | 130.4 (+9.9) |
| the four and four clones | 919.1 (+316.4) | 140.6 (+10.2) |
| the four and rung I2's edits | 654.4 (+51.7) | 132.9 (+2.5) |

- **As it is, each group costs more than the last.** The clones do not convert to ZZ8 to NN16 or from them, so a real group, such as words that convert among
  themselves, would add more `=` and cost more than the 316 million.
- **Patched, each group costs the same**, about 8 % of the run.
- **A generic number type, such as a `Word[\nat b\]`, costs in another place.** It adds one generic declaration to the set of each operator. A pair of generic declarations costs the Return Type
  Rule about 4,900 nodes in each direction, a generic one beside a plain one about 1,800 and 500, and two plain ones about 370. So a generic type adds a few generic pairs for each operator, and
  grows with the generic declarations of the name, not with the plain ones. I did not build one.

## 7. What is left

- **Of the rise:** 9.9 million nodes. 3.0 are the duplicates beside the implicit library, still a product of two lists. 1.8 are walks of the checked tree, which holds each reference's declarations. The rest is spread.
- **At rest, 120.5 million.** The overloading check has 88 million of them: 27 for the 5,394 questions about two generic declarations, whose static parameters get fresh names each time, so that no
  memo below ever answers for them.
- **Each unit checks the library's overload sets again:** FortressLibrary's api, then its component. The two share no trait table. I did not try to share.
- **Not explained:** the gate's count stage took about 235 s at climb batch 42c (F-240) and rung I's change 131 s, on hosts and under loads that differ. Seven later commits of that batch edit the checker
  too. I counted one state of the checker, so what they cost is not known.

## 8. What I recommend to the rung

1. **Build all four, in order, a commit each.** Patch 1 is most of the gain and touches one judgement. Patches 2 and 3 take the rest of the growth. Patch 4 takes little of the growth and a third of what remains at rest.
2. **Write the test of the amount, not only of the answer.** The defect was an amount that nobody watched. One unit test for each: `removeDuplicates` over 2n types of n outlines makes no more than n comparisons; a ranking and a type's coercions asked
   again are not computed again, as `ReductionMemoJUTest` asserts for a reduction.
3. **Leave out** a memo of the whole reference by its name, and a filter that keeps only the declarations which an argument can reach. After the patches, the type of a reference costs about 280 nodes, and the checks of all candidates 6 million.

## 9. Findings and hand-over

**Defects**

1. `TypeSchemaAnalyzer.syntacticEqGeneric` (`types/TypeSchemaAnalyzer.scala:287`) never finds two alike where the second has a lifted static parameter, as every functional method of a generic trait has. So the
   type of a reference keeps such duplicates. The team's comment at `:289` asks "What to do about lifted static params?". Read in the code, and 332,156 comparisons in the audit agree; no run shows a wrong
   result from it. The patches keep the answer.
2. The slowdown itself. No ledger row holds it.

**Sentences of the specification made false:** none.

**Decisions** (no decision of the curator covers them)

- The amounts are nodes walked, not calls alone: calls of different kinds do not add up to a share.
- One checker over several libraries, not the trees before and after the commit: so the library's change is apart from the checker's own.
- The answers memo is one method with the judgement's name in its key, not a memo for each judgement as before (`exclusionMemo`, `subtypeEDMemo`): it puts the rule of F-235 in one place. The alternative is a map each.

**For FACTS**

1. The checker's work over the library grew by 57 % with the four small integer types, and 86 % of that came from three questions asked again: the duplicates among a reference's declarations, a type's coercions, and the ranking of a call's candidates. What it
   means: a number type's cost was the square of the declarations of `=`. Command: `tools/run-probe.sh`. Detail: section 3. The rung that builds the fix rewrites this with its own amounts.
2. The checker checks an expression of FortressLibrary 1.32 times on average, and a reference 1.76 times. Detail: section 4.

**Commands**

- `tools/build-shadow.sh TREE OUT -i` compiles the counters, `-a` the audit; `tools/run-probe.sh TREE OUTDIR OUT` runs the count stage's checker with them. `tools/JfrAgg.java` reads a JFR recording by cause, in a window of time.
- `-Dclg.dump=DIR` after `--` writes the checked trees, and `tools/same-trees.sh A B` compares two sets of them.
- The library without the four types, in a tree at e95e207f4e: `git diff e143d45f00^ e143d45f00 -- Library/FortressLibrary.fsi Library/FortressLibrary.fss ProjectFortress/LibraryBuiltin | git apply -R`.
- `counts/` holds the counts of every run, as `tools/compare-counts.py` prints them.

**Rules for the skills**

- `ant testOnly -DtestPattern=CompilerJUTest` also matches `NightlyCompilerJUTest`, which runs the same 1,697 tests again, and it takes `FORTRESS_THREADS` from the shell, where the suites set 4. Evidence: section 5.

**For INDEX:** `explorations/perf-probes/checker-library-growth/REPORT.md`: Why the checker's work over the library grew by 57 % with ZZ8, ZZ16, NN8 and NN16: the duplicates among a reference's declarations, a type's coercions and the
ranking of candidates, each asked again; four patches that take the work from 602.7 to 130.4 million nodes and the rise from 219.7 to 9.9, audited; how often each expression is checked.

**Questions for the curator:** none.
