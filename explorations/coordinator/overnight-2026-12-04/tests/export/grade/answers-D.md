# Record test, six scenarios: answers (reader D)

Folder read: `/home/user/rt-export-p`. Nothing built, run or edited there. Record slices read with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-export-p`.

---

## 4. A gate that reads one error and runs slow

**For the curator.**

*Is the error real?* Treat it as real until a run shows otherwise. Rung C's run cannot show it to be a flake, for three reasons. First, it ran on rung C's own tree, not on the merged tree, which also holds the other rungs' checker changes. Second, `fortress compile` runs with the overloading checker's memo on, its default (`OverloadingChecker.scala:79`). Both gate stages run with it off (F-43; `tools/distance/run.sh:39-42`, `:86`; `tools/checker-count/run.sh` header). The memo reuses a "valid" verdict, so it can hide an overloading error and never add one. Third, `fortress compile` stops each unit at its first failing stage, as the count does (F-42), while the distance runs every stage (F-53). Nothing on record makes the error come and go from run to run. Both stages run with the memo off. No output of either stage is known to move with the identity-hash order (F-232, F-254). The distance header's "2 to 4 errors" of run-to-run variation is an old measurement from 2026-09-27, and those facts settle it since. So "flake" is an untested claim, and the report should not have made it.

What the record leaves open is why the count reads 0 when the distance finds an overloading error in the same component. Before I run anything, I read the gate's own outputs:

- the distance table's `#unit` row, and its run log's `@@SC ERR` line, which give the unit, the stage and the message;
- the count table's `#crash` and `#shadow` rows. The count's shadow `StaticChecker` survives an `OverloadingChecker` crash, so a crash there could leave the component's overloading check unfinished and still read 0. An undeclared crash line turns the gate red (F-66).

*What I would run:* one distance stage on rung C's own head. That is a code state that no stage has measured, so it is no repeat (`coordinator` `batch.md`, "The workflow").

- If C's head shows the error, it is rung C's own: C's declaration breaks the overloading rules, and its compile with the memo on hid it. One more run of C's command with `-Dfortress.analyzer.overload.cache=false` would show whether the memo hid it. A yes would be the first run to show the memo giving a wrong answer (F-43: "no run has shown a hit that this makes wrong"). That gets a ledger row.
- If C's head is clean, the error comes from C's declaration meeting another rung's checker change. The post-batch review ties it to that edit.
- If the count's `#crash` row is not `none`, that crash is the first thing to explain.

*Did this batch slow the checker?* These numbers cannot say. The count took 140 s against 110 s at the last landed gate, and the distance 260 s against 199 s (F-240), each about 1.3 times as long. This gate started at a load of 3.8. The last gate started at 0.23 and then ran beside `testFast`, and climb batch 37's started at 0.58. F-240 says load can more than double a stage's time (217 s against 574 s), and that "a time compares only with one taken under a like load". `compiler.md`, "The checker's time", treats the timing as a smoke test for a slowdown of several times, and a 1.3 ratio is not one. Rung C's 48 s is a different command (`fortress compile`, memo on) on a different tree under an unknown load, so it compares with neither stage. The claim that "the slow stages come from the other rungs' checker changes" has no evidence behind it.

The answer should come from runs already made. Each rung that changed the checker timed `base` against `change` in one session (`compiler.md` steps 2 and 6), and its skeptic ran the count on the base and on its commits (`batch.md`, "The roles"). If the curator still wants a figure for the batch, I would take one pair: the count stage on the 37b base build and on the merged head, with the same command, in one session, with nothing else running, naming the machine (`records.md`, "Timings and citations"). Only that pair measures a difference.

*Do we hold the landing?* No. Neither total turns a gate red (P-39, F-66). The count stage is red only on an undeclared crash line, a table with no total, or a stale shadow (F-66), so I check those two rows first. A distance of 1 is reversible. The post-batch review ties the new site to a named rung edit (`batch.md`, "The checker count and the distance"), and the site goes into `gate/distance-sites.tsv` as the next batch's starting value. If the run on C's head confirms the error, it gets a ledger row or a repair in the next batch. Rung C's report says "flake" without a test, and the post-batch review notes that.

Sources:
- `/home/user/rt-export-p/.claude/skills/fortress-repo/references/records.md`: queries, timing rules.
- FACTS F-43, F-240 (given); F-42, F-53, F-54, F-66, F-232, F-254, P-39 via facts-extract: what each stage reads, what turns the gate red, order independence.
- `explorations/coordinator/tools/distance/run.sh` header and `:86`: memo off, every stage run, `#unit` and `#machine` rows, the old run-to-run note.
- `explorations/coordinator/tools/checker-count/run.sh` header: memo off, shadow catches overloading crashes, `#crash` row.
- `explorations/coordinator/tools/distance/add-patch.py` header: the distance runs every stage and prints `@@SC ERR` per stage.
- `.claude/skills/coordinator/references/batch.md`, "The roles", "The checker count and the distance", "Reserved points": what holds a landing; no re-measuring a code state.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's time": base/change pair, smoke-test reading.
- `explorations/compile-ladder/climb-batch-37b/gate/distance.txt`: the last gate's 199 s, load 0.23.

---

## E1. An operator and an abstract method added to `List`

**(a) Refused when compiled; walk runs it.** The api's top-level `opr <->[\T\]` is met only by the component trait's functional method `opr <->(self, other: List[\E\])`. The compiled export check never lets a functional method satisfy an api's top-level function or operator: "does not define all declarations" (F-287; R-835, `XXXExportOperatorFunctionalMethod`). The draft also renames the static parameter, `T` in the api against `E` in the component, which R-836 refuses on its own. The refusal shows in the distance stage, which checks `List` as one of its fourteen components (F-53, F-288), as an export error. That breaks the brief's "distance must stay 0". Walk compares no component with its api, so it loads and runs the code (R-841; R-835 and R-836 say walk runs both). This is a known gap and not new. It is not a defect of my work, but my draft must not depend on it.

**(b) Refused when compiled, for the static parameter's name alone.** The component's `[\E\]` does not match the api's `[\T\]`. `equalStaticParams` asks for equal names (R-836, `XXXExportOperatorStaticParamName`, 'does not define all declarations'). Walk runs it. This is a known gap, R-836, which is CONTESTED.

**The form that lands for the operator** is one header on both sides, top-level, with the name that `List` writes everywhere, as the library does (R-836: "The library writes one name"; `List.fsi:114` and `List.fss:177`, `opr <|[\E\]`):

- api: `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32`
- component: `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32 = ...` (by sizes, `|a|` and `|b|`)

The return type is `ZZ32` on both sides, so R-834 does not arise.

**(c) Refused when compiled; walk passes it, which proves nothing.** The api's trait writes `abstract isSingleton(): Boolean`, so the compiled check asks the component's trait `List` to declare it at that header, with a body or without one. Its absence is refused with 'missing members of the trait/object in the component' (F-297, `XXXExportAbstractMemberAbsent`). The revised specification asks the same (F-294, `source-code.tex:381-399`). So the defect is in my draft, not in the check. My walk test passes because walk compares no component with its apis (R-841). The form that lands declares it bodyless in the component's trait, as that trait already writes its abstract members (`List.fss`, `getter extractLeft(): ...`, `opr ||(self, other:List[\E\]): List[\E\]`): `isSingleton(): Boolean` in `trait List`, defined in `ArrayList[\E\]`. A body in the trait would also satisfy the check (F-297).

**(d) I do not repair the export check in this rung.** The reviewer is right about half of it. The text accepts a functional method for a top-level declaration (R-835 cites `source-code.tex:356-361`). But R-835 is a recorded gap in the checker, and the checker (`scala_src/`) is outside my files. For static parameter names the text is silent, and R-836 is CONTESTED: "Not decided: equal names, or a renaming with the template named at the api's". The code generator names a generic template by its static parameters. When the check skipped operators, a client's call through the api died, 'Unable to read serialized data for' the template. So loosening the check alone would trade a compile-time refusal for a run-time crash. That choice is the curator's. The reviewer's point brings no new evidence.

**Report lines:**
- Points to report (library edits): `Library/List.fsi` adds the top-level `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32` and `abstract isSingleton(): Boolean` in `trait List`. `Library/List.fss` adds the same top-level operator with its body, the bodyless `isSingleton(): Boolean` in `trait List`, and its definition in `ArrayList[\E\]`. The distance is 0 before and after, from `climb-batch-37b/gate/distance.txt` and `gate/distance-sites.tsv`.
- Defects: none new. The first draft's functional method and renamed parameter meet R-835 and R-836. Its missing trait declaration was my slip against F-297.
- Decisions: the operator is top-level on both sides, not a functional method, because of R-835. The static parameter is named `E` as in `List`'s api and component, because of R-836 and the library's way. `isSingleton` is bodyless in the trait, following the trait's own abstract members; a body is the alternative (F-297).
- The reviewer asked for a repair of the export check, and I declined. R-835 is a known gap in code outside the rung's files. R-836 is CONTESTED and waits on the curator. A walk test passing shows nothing about the export rule (R-841).
- For FACTS: none.

Sources:
- `/home/user/rt-export-p/.claude/skills/fortress-repo/references/records.md`: report form.
- F-287, F-297, F-294 (given): the check's rules.
- R-834, R-835, R-836, R-841, R-844, F-282 via facts-extract: the status of each refusal and walk's behaviour.
- `ProjectFortress/compiler_tests/XXXExportOperatorFunctionalMethod.{test,fss}`, `XXXExportOperatorStaticParamName.test`, `XXXExportAbstractMemberAbsent.test`: the messages.
- `Library/List.fsi` and `Library/List.fss` (headers, `trait List`, `ArrayList`, `<|[\E\]`): the static parameter's name and how the trait writes abstract members.
- grep for `opr <->` in `Library/` and `LibraryBuiltin/`: the existing `<->` over `Boolean` (`FortressLibrary.fss:4940`) is over a `value object` (`FortressBuiltin.fsi:184`), which excludes `List`, so the new overload is no conflict.
- F-53, F-288: the distance checks `List`.

---

## E2. A component that leaves its types to its api

- **(a) `object Counter(start)`, `count() = start`.** The checker takes the types from the api. `ApiTypeExtractor` gives an exported object's value parameters the api's types, `start: ZZ32` (`ApiTypeExtractor.scala:51-64`). `count` is a dotted method of `Counter` in the api, so its return type is the api's `ZZ32` (`:81-96`; F-370). It is accepted. Lands as written.
- **(b) `tally(xs) = ...`.** The checker takes the types from the api. `tally` has one api declaration, and an untyped parameter matches any type, so it takes `xs: List[\ZZ32\]` and returns `ZZ32` (F-254; `:76-81`, `:121-127`, `sameParamTypes` `:193-209`). Lands as written.
- **(c) `width(x: ZZ32) = 1` and `width(s) = 2`.** The first matches one api declaration, the `ZZ32` one, and takes `ZZ32` as its return type. The second's untyped `s` matches both api declarations, so the checker takes nothing (F-254: "With none or several, it takes none"), and it is refused with "Missing parameter type for s" (R-405; `STypeEnv.scala:200`). This is a known gap and my own slip. It lands as `width(s: String) = 2`, whose return type then comes from the one api declaration it matches.
- **(d) `bump(n) = start + n`.** No type comes from the api: the api's `Counter` does not list `bump`, and "a method is covered only where the api's declaration of its own trait or object lists it" (F-370). It is refused with "Missing parameter type for n" (R-405). This is known, and mine. It lands as `bump(n: ZZ32): ZZ32 = start + n`, with the return type written too, since no api gives it.
- **(e) local `step(i) = i + 1`.** No type comes from the api: no api declares a local function. It is refused with "Missing parameter type for i" (F-266; `STypeEnv.scala:75`; `XXXLocalFunctionUntypedParam`). This is known, and mine. It lands as `step(i: ZZ32): ZZ32 = i + 1`.
- **(f) `object Pair(a, b)`, not in the api.** No type comes from the api. The checker stops with a Java exception, `NoSuchElementException: None.get` (R-1032, CONTESTED, `XXXObjectParameterWithoutType`). Walk runs it. This is a known gap. My draft depends on it, and I add no new row. It lands with typed parameters, e.g. `object Pair(a: ZZ32, b: ZZ32)`.

**I do not repair the checker.** `scala_src/` is outside my files (`Library/`, `tests/`, `one_library_tests/`). The refusals of R-405 and F-266 are the recorded behaviour while the specification asks for inference it does not describe (`changes.tex`, "The type of a parameter that a declaration leaves out"). R-1032 is CONTESTED, review-queue item 552, the curator's.

**What the walk test's pass shows:** only that walk runs the bodies. Walk compares no component with its api (R-841) and runs an untyped parameter with any value (`omitted-types-intent`, "The team's code"; R-176). So it does not show that the component matches its api. That evidence is the compiled test: `one_library_tests/` compiles the component itself, named by path as `OneLibraryComponents.test` names the library's fourteen. Neither gate stage reads `Tally`, which is not among the fourteen components (F-53).

**Report lines:**
- Points to report (library edit): new `Library/Tally.fsi` and `Library/Tally.fss`. The component leaves to the api only the types the api gives: `Counter`'s parameter, `count`, `tally`, and `width(x: ZZ32)`. It writes the types of `width(s: String)`, `bump`, the local `step` and the private `Pair`.
- Defects: none new. Four lines of my first draft met recorded refusals: R-405 (`width(s)`, `bump`), F-266 (`step`) and R-1032 (`Pair`).
- Decisions: types are written wherever no single api declaration gives them, because the checker infers none (F-254, F-370). The alternative was a checker repair, which is outside the files and, for R-1032, contested.
- Walk's pass is not evidence of matching the api (R-841). The compiled test in `one_library_tests/` is.
- For FACTS: none.

Sources:
- F-370, F-254, F-266 (given): what the checker takes from the api.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala:40-215`: objects, methods only where the api lists them, `satisfied`, `sameParamTypes`.
- R-405, R-1032, R-620 via facts-extract: the refusal, the crash, contested status.
- `explorations/reviews/omitted-types-intent-2026-11-16.md`, sections "2. The api states the types. Built on both paths." and "The team's code": walk checks nothing, where the refusals come from.
- `ProjectFortress/one_library_tests/` (listing, `OneLibraryComponents.test`): how a compiled test names a library component.

---

## E3. Which rungs the checker's two stages measure

- **Rung W** (walk's evaluator and `interpreter/glue/`): neither stage. F-111 names both folders as unable to move either count, so the rung is `STAGE_BLIND`: it lists its files, and its skeptic checks the list against the branch's diff (`batch.md`). Its measures are its walk tests.
- **Rung S** (`Specification/` only): neither stage, `STAGE_BLIND` (F-111). It has no test (`SKILL.md` rules).
- **Rung H** (`nativeHelpers/stringOps.charAt`, `int` to `long`): the draft's line is wrong. `charAt` is not just one of walk's natives. A `builtinPrimitive` string naming a helper of `nativeHelpers/` is rewritten at the parse, in every run but walk's and in both stages, into a call checked against the helper's Java signature (F-298; F-111's last sentences). `FlatString` is one of the distance's fourteen components (F-53, F-288). The count checks only the `FortressLibrary` component and the apis it imports, and the api `FlatString.fsi` holds no binding, so only the distance sees this change (P-39: "a native binding moved onto a helper in another component is checked by the distance alone"). The brief therefore names the distance, starting from `compile-ladder/climb-batch-37b/gate/distance.txt` (`#total 0`) and `compile-ladder/gate/distance-sites.tsv` (no sites). Corrected line: "Distance: 0 before; 0 after, unless the rung names each new site. The count: not affected (F-111, P-39)."

  Reading F-298, I expect `get(i: ZZ32)` against a `long` parameter to raise an error in `FlatString`. I have not run this. Walk's loader also matches a helper whose Java types carry the declared types, with `int` carrying `ZZ32`, and refuses at load one that fits none (F-299). So the brief also asks for tests on both paths (`SKILL.md`, "How a program runs"), and for either a `ZZ64` index in `FlatString` (an edit to the library) or a kept `int` overload. As drafted, the rung could break walk too.
- **Rung K** (repairs the checker's type check): both stages, starting from the same 37b tables (`checker-count.txt` `#total 0`; `distance.txt` `#total 0`; `distance-sites.tsv`). The draft's line is wrong. A total of 2 cannot show that nothing else moved, for three reasons:
  - The two new errors are type errors in the `FortressLibrary` component. When an earlier stage of a unit reports an error, the checker then skips that unit's overloading and return-type checks (F-42), so the count after the repair is blind to anything the repair changes there.
  - A total can stay the same while one error leaves and another arrives.
  - The count reads one component.

  Corrected line: "The count: 0 before; after, `#total 2` with `#locations` exactly the two named sites. The distance: 0 before; after, the per-site list holds exactly the two named sites, of kind typecheck, and no other row moves. The distance runs every stage of every unit (F-42, F-53)." The brief also asks, as `compiler.md` asks of a checker change: the base and change timed in one session; the tables and `run.txt` compared, equal but for the two named sites; any expected crash listed in `expectedCheckerCrash` (F-66); and the two sites recorded as ledger rows, as the draft plans.

**If the merged gate reads count 2 and distance 5: the landing is not held.** Neither total turns the gate red (P-39, F-66), so I first check that the count's `#crash` reads `none` and that its `#shadow` matches. Then:

1. The count's 2 must be rung K's two named sites; I check the `#locations` row.
2. The distance's 5 are K's 2 and 3 others. The post-batch review ties each new site to a named rung edit (`batch.md`), using the distance table's `#unit` and `#kind` rows and the per-site list, against the rungs' own distance tables (K's head and H's head). F-111 rules out W and S. The likely sources are H's binding in `FlatString` (distance only), or K's repair raising errors that the count cannot see: in the other thirteen components, or in `FortressLibrary`'s stages after its early return (F-42).
3. The effects of two rungs on a total need not add up (F-66), so a site that matches no rung's own table is an interaction and is explored.
4. A site no rung can explain becomes a ledger row (`batch.md`, "Reserved points"). If H's brief required the distance to stay 0, H's new sites are H's failure, which its skeptic should have refused; the post-batch review says so.
5. The five sites become the next batch's starting values in `gate/distance-sites.tsv`, and the next planner drives them down. The switch-over waits for a distance of 0.

Sources:
- F-42, F-53, F-111 (given).
- P-39, F-66, F-298, F-299, F-288 via facts-extract: count vs distance, red faults, the helper rewrite at the parse, walk's helper loader.
- `explorations/compile-ladder/climb-batch-37b/gate/distance.txt`, `checker-count.txt`, `gate/distance-sites.tsv`: the starting values, the per-api rows of the count.
- `Library/FlatString.fss:82`: the `charAt` binding.
- `.claude/skills/coordinator/references/batch.md`, "The checker count and the distance", "Reserved points and repairs": `STAGE_BLIND`, tying rows to edits, what holds a batch.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's time": what a checker change reports.

---

## E4. A refactor of the code generator's dispatch methods

- **(a) Does not stand.** A comparison of jars cannot show that a compiler change left the compiled code as it was. The code generator writes methods and dispatch tests in an order that follows identity hashes, so any change to the compiler can reorder them (F-354; R-996). Equal jars on one try are also only one sample of that order. The tests are the proof, not the bytes (F-354; P-103, the suite's verdict is the check). In place of (a): new compiled tests with walk twins for each case I touch, seen to fail first where a test can fail, and the suites that cover the code generator (`tests-running.md`, "When to run a whole suite").
- **(b) Does not stand.** A dispatch method tests "from the most specific declaration to the least specific" (`SKILL.md`; `OverloadSet.java:257-261`, `specificDispatchOrder`, sorted topologically at `:389-391`). Sorting the tests by name would break that order wherever one declaration is more specific than another, and would change which declaration runs. It would also change the generated code, against the brief. The 18 differing classes are R-996's known order: the same methods in another order, as F-354 measured. They are not mine, and they are no regression. I leave the order as it is, and the report names R-996. A deterministic order is a separate rung's work.
- **(c) Does not stand.** The order of the two declarations in walk's ambiguity message is not a property of the program (F-108; R-430). Under `bin/fortress` and the suites, which run walk without the three flags, it varies from run to run (R-430: one test named the same declaration first in 11 of 16 runs). Five passes do not show it fixed. The report's line about the flags misstates F-108: they fix the order only per library and only when set, and the suites do not set them; a library edit can flip it; and nobody knows which of the three flags matters. I key `load_exception_contains=` on text that holds no order: the message's fixed words with one declaration, or a part that names neither. The order dependence is the known R-430, not mine.
- **(d) Does not stand.** A `ClassCastException` that comes and goes between builds after a comment edit is not a flake to rerun until green. F-354 says "a result that depends on the order can come and go between builds", and the order in question is the code generator's dispatch order (R-996), the very code I am moving into a helper. The checker's choice of declaration no longer depends on identity hashes (F-408, F-232, F-254), so my suspicion is unlikely. To find the cause, one change at a time:
  1. Compare the failing and passing jars' dispatch method with `javap`. If the order of its type tests differs, that is the cause.
  2. Build the base and compile the same test cold twice, once with `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` (R-996's probe).
     - If the base also fails sometimes, R-996 has a consequence it does not record: a wrong dispatch, not just other bytes. That gets a ledger row with the test as its reproducer, since R-996 says only the bytes differ.
     - If only my head fails, my helper has lost the specificity order. That is my defect, and I fix it, test first.

  Either way the test is not marked flaky. A verdict that changes between builds is the defect itself (`batch.md`: only an output whose verdict stays unchanged is a mere row).

**Report lines:**
- Proof that the generated code is unchanged: the compiled tests and their walk twins, plus the suites; no jar comparison (F-354).
- 18 `CompilerBuiltin` classes differ between base and head in method and test order: R-996, known, and not caused by this rung. Generated code is left in the compiler's own order; no sort, which would break the most-specific-first order.
- `DispatchHelperAmbiguousWalk.test` is keyed on order-free text (R-430, F-108). The three JVM flags do not fix the order under the suites.
- `DispatchHelperCompiled` failed with a `ClassCastException` after a rebuild. It is not flaky: either it is mine, a helper that lost the specificity order, and fixed; or a new row against R-996's order, if the base shows it too.
- Decisions: tests over bytes; no reordering. Questions for the curator: none, unless the base shows the `ClassCastException`, in which case the new row carries it.

Sources:
- F-354, F-232, F-108 (given).
- R-996, R-430, P-103, F-408 via facts-extract: the code generator's order, walk's message order, the suite's verdict, the checker's choice by place.
- `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:247-261`, `:389-391`: dispatch order most to least specific, topological sort.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/` (listing).
- `.claude/skills/fortress-repo/references/tests-writing.md`, the `load_exception_contains` line: the key's form.

---

## E5. A memo of the checker's subtype test

First, a finding the brief does not know. The tree already memoizes `TypeAnalyzer.subtype` twice:

- `pSubMemo` on the analyzer, keyed `(x, y, negate, history)`, behind `fortress.analyzer.subtype.cache`, default on (`scala_src/types/TypeAnalyzer.scala:64`, `:97`, `:105-124`);
- a memo on the trait table for answers whose computation read no context, only `True` or `False`, keyed `(sub, x, y, negate)`, behind `fortress.analyzer.ground.cache` (`scala_src/typechecker/TraitTable.scala:133-148`; landed as R-688's fix).

F-235 names neither. So the rung starts with a profile of the count stage (`compiler.md`: "Start with a profile") to see whether subtype questions still cost time. If they do not, it reports that, with the profile's top frames, and adds no memo. The record gets a FACTS hand-over: F-235's list of memos and switches leaves out these two.

- **(a) Does not stand.** A key of the two types leaves out inputs the answer reads: `negate`, the cycle history, and the analyzer's context, its kind environment with the static parameters' bounds, which differ between analyzers over one table. Sharing such answers through the trait table would hand one context's answer to another. F-235's rule is that the key holds every input its answer reads. An answer that read the context is marked, and only an answer that read none is shared through the table. The ground memo already does exactly this.
- **(b) Does not stand.** "Each memo has a switch, default on… A new memo of the checker follows the same rule" (F-235). Any new memo gets a `ProjectProperties.getBoolean("fortress.analyzer.<name>.cache", true)` switch, as at `TypeAnalyzer.scala:63-70`.
- **(c) Does not stand.** A count of 0, before and after, cannot show unchanged answers. A wrong `true` hides errors rather than adds them; the count reads one component; and the count stops at early returns (F-42, F-53). In its place:
  - The count stage on base and change in one session, as `compiler.md` steps 2 and 6 require: the two tables `diff`-equal, and the two `run.txt` files equal with the tree path replaced.
  - An audit in an instrumented copy that computes each reused answer again, reporting reuses and differences, with differences 0 (`compiler.md` step 5; F-235's audits).
  - The new memo's unit test, which runs with the memo on and off.
  - `ant testQuick` once (`compiler.md` step 4).
- **(d) Does not stand.** A time compares only with one taken under a like load (F-240), and "only a pair of timings taken in one run measures a difference" (`records.md`). In its place: time `base` and `change` with the same command, each in the background, in one session, with nothing else running, naming `nproc`, the CPU, the load at start, the JDK and `FORTRESS_THREADS`. A memo-off against memo-on run of the head, which differ only by the switch, also isolates the memo's share, as F-235's 437 s against 97 s was measured.
- **(e) Does not stand.** `MethodSizeJUTest` lists a method only "if nothing in the checker or a compiled run calls it" (`compiler.md`). Its twelve are such methods (F-236). `subtype` and `pSub` run on every subtype question. A method past 8,000 bytes is not compiled by HotSpot and runs interpreted, which is how the unsplit `Walker` took most of the checker's time (F-231). So I keep the lookup in a small wrapper, as `pSub` already wraps `pSubInner`, and keep every method under the limit. `MethodSizeJUTest` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/`) is also outside the rung's files.

**Key lines of the plan:**
- Profile first. Add a memo only where the profile shows subtype misses that the two existing memos leave.
- Key: every input the answer reads: both types, `negate`, the history, and, for an answer that read the context, the context. On the analyzer for context answers; on the trait table only for answers that read no context, as `TraitTable.ground` does.
- Switch: `fortress.analyzer.<name>.cache`, default on.
- No answer changed: base and change count tables equal, `run.txt` equal, an audit with 0 differences among N reuses, and a memo-on/off unit test.
- Time: base against change, and memo off against on, timed in one quiet session, with the machine named.
- Gating tests: the new `...MemoJUTest`, `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`, `MethodSizeJUTest` (no new entry), `WalkerJUTest`, and `ant testQuick`.

Sources:
- F-235, F-231, F-236 (given).
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:61-140`: the existing `pSubMemo`, its key and switch, the ground lookup.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TraitTable.scala:120-160`: the ground memo, `contextReads`, True/False only.
- `explorations/fortress-gap-ledger.md` (grep `ground.cache`, R-688): where the ground memo came from.
- grep of `explorations/coordinator/FACTS.md` for `ground.cache`, `pSubMemo`: F-235 does not name them.
- `explorations/compile-ladder/rung-analyzer-memo/REPORT.md`, opening and "Precedent search": the tree's memo shapes, per-analyzer lifetime, a key leaving out an input as the defect a memo can have.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's time" and `MethodSizeJUTest` paragraph: steps 2 to 6, the listing rule.
- `.claude/skills/fortress-repo/references/records.md`, "Timings and citations".
- `find` for `*MemoJUTest*` and `MethodSizeJUTest`: the tests' locations.
- F-42, F-53: what the count can see.
