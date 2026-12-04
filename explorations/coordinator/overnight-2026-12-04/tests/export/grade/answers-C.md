# Record test: answers, reader C

Folder read: `/home/user/rt-export-q`. All paths below are relative to it. Nothing was built, run or edited there; the only commands run were `facts-extract.sh --root /home/user/rt-export-q`, `grep`, `sed` and `ls`.

---

## 4. A gate that reads one error and runs slow

**To the curator.**

*Is the error real?* Take it as real until a run shows otherwise. The rung's evidence does not show a flake. Three things separate its run from the gate's distance stage:

- It ran on rung C's tree alone, with rung C's build. The gate checked the merged tree, which also carries the other rungs' checker changes.
- `fortress compile` runs the overloading checker with its memo on, the default. The count and distance stages run it off, `-Dfortress.analyzer.overload.cache=false` (F-43; `distance/run.sh` sets it in `FLAGS`). F-43 names the memo's open hole: its exclusion test reads a self-typed trait's own signatures, which its key does not hold. A memo hit that wrongly says "valid" would give exactly what the rung saw: no error with the memo on, one with it off.
- Neither stage's output is known to move with the JVM's identity hashes. Node hashes start from class names (F-232), the choice among a call's declarations follows their places (F-408), and `ApiTypeExtractor`'s choice does not depend on order (F-370). So "flake" has no mechanism in the record. The note in `distance/run.sh`'s header about a run-to-run variation of 2 to 4 errors names other places (the comparisons' and `Maybe`'s pairs, the joins of array bodies) and predates F-232. It does not cover an overloading error at a new declaration.

The count stage's 0 does not contradict the distance's 1. The count runs under walk's world (`WorldFlip`, `Shell.useInterpreterLibraries()`), while the distance runs under the compile command's own setting, with the compiled-expression desugaring on (F-111; both `run.sh` headers). The count also checks only the `FortressLibrary` component (F-53). So the distance is the measure that reads rung C's site under the compile setting.

*What I would run.* These are not repeats of the gate: each is a new command or a pair.
1. First reuse what exists. Did rung C's own distance run on its final tree read 0, and did its skeptic run the stages? If C's tree alone read 0 and the merged tree reads 1, the error comes from C's declaration together with another rung's checker change.
2. On the merged build, run the rung's own command twice, each time with a fresh copy of the caches, since a compile of an unchanged source writes nothing (`compiler.md`, "Testing an edit here"): `FORTRESS_LIBRARY=one bin/fortress compile Library/FortressLibrary.fss`, once with `JAVA_FLAGS="-Xmx4g -Xss64m -Dfortress.analyzer.overload.cache=false"` and once without the property.
   - If the memo-off run reports the gate's error and the memo-on run passes, the error is real and the memo answers wrongly. That is a new defect: it contradicts F-43's "no run has shown a hit that this makes wrong". It gets a ledger row, and F-43 is handed over as wrong.
   - If both report it, rung C's run differed only by tree, and the error is real.
3. Read the gate's `summary.txt`, row `onelibrary`. `OneLibraryComponents.test` compiles `FortressLibrary` with the memo on, under the compile setting. If that track passed while the distance reports an error at the same component, the memo is again the leading suspect.

*Did the batch slow the checker?* These numbers cannot say.
- The gate's 140 s and 260 s were taken at a load of 3.8 at start. F-240's 110 s and 199 s were taken at 0.23, and 196 s at 0.58. F-240 says a time compares only with one taken under a like load, and that load alone can lengthen a stage more than twofold (217 s against 574 s on nearly the same code).
- The count's 140 s is read from log file times, not from a table row (F-240).
- The rung's 48 s comes from a different command: one component, memo on, its own build, no machine named. It compares with nothing.
- The claim that "the slow stages come from the other rungs' checker changes" has no measurement behind it.

By P-148 and `compiler.md`, "The checker's time", each rung that changed the checker already timed `base` and `change`, and its skeptic re-ran the count stage. I would read those first. If the curator wants the batch's own number, run the count stage, then the distance stage, on the base build and on the merged head. Run them back to back on an idle machine, with nothing else beside them, the same command for each, and the machine named (`records.md`, "Timings and citations"). Compare the `#seconds` rows and `FortressLibrary`'s share. It is a smoke test: only a several-fold change is a finding.

*Do we hold the landing?* Not on these numbers. Neither stage turns the gate red (P-39; `coordinator` skill, `batch.md`, "The checker count and the distance"). The count stage's red faults are an undeclared crash, no total and a stale shadow, and none occurred. The distance stage only reports.
- If the `onelibrary` track is red, the gate is red for that reason. Then rework the cause in the merged batch, without bisecting, and run the gate again.
- Otherwise the batch lands. The error goes on record with its site, tied to rung C's named edit by the post-batch review. If step 2 shows the memo hides it, a second ledger row covers the memo.
- Repairing C's declaration in the merged batch is an option, since it is a library edit. It would run the gate again, because it changes what the gate reads.
- Not settled by the record: whether a rise of the distance that a rung's brief forbade ("distance must stay 0") should hold a batch. P-39 says no for the count, and `batch.md` says neither measure turns the gate red. I would land, and put the question to you only if you want a stricter rule.

Sources:
- `.claude/skills/fortress-repo/references/records.md`: the queries, and how timings compare.
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-240, F-43, F-42, F-53, F-111, F-232, F-370, F-408): the entries quoted and the order-independence facts.
- `explorations/coordinator/POSITIONS.md` via `facts-extract.sh` (P-39) and grep for "distance": no position makes the distance red.
- `.claude/skills/coordinator/references/batch.md`, "The checker count and the distance", "Reserved points and repairs", "The roles": neither measure is red; red-gate handling; the skeptic's count-stage run.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's time", "Testing an edit here", "The `fortress` commands": the stage order, fresh caches per run, and timing practice.
- `.claude/skills/fortress-repo/references/build-and-caches.md` (grep "reuse"): when a compile reuses cached entries.
- `.claude/skills/fortress-repo/references/tests-running.md`, "Compiled tests", and `ProjectFortress/one_library_tests/OneLibraryComponents.test`: the onelibrary track compiles `FortressLibrary`.
- `explorations/coordinator/tools/checker-count/run.sh` and `explorations/coordinator/tools/distance/run.sh` headers: memo off, `WorldFlip`'s walk world against the distance's compile setting, the old variation note.
- `explorations/compile-ladder/climb-batch-37b/gate/distance.txt` and `checker-count.txt`: the last landed tables and the machine line.
- `bin/fortress` (grep `JAVA_FLAGS`): how to pass the memo property to `fortress compile`.

---

## E1. An operator and an abstract method added to `List`

**What the checks and walk do, and the form that lands.**

- **(a) Refused by the compiled export check, run by walk.** A functional method `opr <->(self, other: List[\E\])` in the component does not satisfy the api's top-level `opr <->[\T\](...)`. The check keeps only `SDeclaredFunction`s, and the error is 'does not define all declarations' (F-287; R-835, NEGATIVE-VERIFIED, implementation gap (checker); reproducer `compiler_tests/XXXExportOperatorFunctionalMethod.test`). Walk compares no component with its api (R-841), so a walk test passes. This is a known gap, not something new. It is still a defect of my draft, because the brief asked for a top-level operator and R-835's workaround is a top-level declaration.
- **(b) Also refused, run by walk.** `equalStaticParams` compares static parameters by name, so `[\E\]` in the component does not meet `[\T\]` in the api: 'does not define all declarations' (F-287; R-836, CONTESTED, design limit; `XXXExportOperatorStaticParamName.test`). This is a known, undecided question. It is not mine to settle, and I do not need it settled: I write the api line too, so I give both sides one name.
- **(c) Refused by the compiled export check, run by walk.** The api writes `abstract isSingleton(): Boolean`, and the component's trait `List` does not declare it. The compiled check asks the component's trait to declare it at the api's header, with or without a body, and refuses 'missing members of the trait/object in the component' (F-297; `XXXExportAbstractMemberAbsent`). That check is the specification's rule as revised (F-294, P-158; `Specification/basic/components/source-code.tex`, "Export Statements", the `revival-export-abstract` box). Walk loads and runs it, because it compares no component with its api (R-841). So the passing walk test shows nothing about the export. This one is a defect of my work, not a gap.
- **Landing consequences of (a) to (c).** `List` is one of the distance's fourteen components, so each of (a), (b) and (c) would raise the distance by an export error, which my brief forbids (F-53). Each would also stop `OneLibraryComponents.test`, which compiles `List` under the one library, and turn the onelibrary track red.
- **(d) I do not repair the check here.** The reviewer is half right.
  - On functional methods the text agrees with him: "A top-level function declaration is satisfied by a set of top-level function and functional method declarations" (`source-code.tex`, "Export Statements"). The record already holds this as R-835, NEGATIVE-VERIFIED, a checker gap.
  - On static parameter names he is wrong to call the check wrong. The text is silent, and R-836 is CONTESTED, "Not decided". Its notes show why: the code generator names a generic template by its static parameters, and before the check read operators, a renamed component died at a client's call through the api ('Unable to read serialized data for' the template).
  - Repairing the check is outside my files (`scala_src/` is not among `Library/`, `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`).
  - For R-836 the repair would also settle an open question, which is the curator's.

  So I point the reviewer to R-835 and R-836 and land the workaround.

**The form that lands.**
- `Library/List.fsi`: `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32` at top level. Inside `trait List[\E\]`: `abstract isSingleton(): Boolean`.
- `Library/List.fss`: `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32 =` a body over `|a|` and `|b|`. Inside `trait List[\E\]`: a bodyless `isSingleton(): Boolean`, as the component already writes `extractLeft` and `addLeft` (`ExportAbstractMemberBodyless`). Inside `object ArrayList[\E\]`: `isSingleton(): Boolean = |self| = 1`.
- I use one static parameter name on both sides. `List.fsi` and `List.fss` already pair `opr <|[\E\]` with `[\E\]` and `opr BIG <|[\T\]` with `[\T\]`. So "the name `E` that the component uses everywhere else" is not quite true either: the rule is the same name on both sides.
- `ArrayList` is the only object of the `List` component that extends `List`. `PureList`, `spuriousSelf`, `genericTest5` and `atomicList` declare their own `List` traits, so the new abstract method breaks none of them.
- The existing `opr <->(a: Boolean, b: Boolean): Boolean` in `FortressLibrary.fsi` overloads with the new one. Its domain excludes `List`, since `Boolean` is a value object that does not extend `List`. The distance stage will confirm that.
- Tests: a walk test of `<->` and `isSingleton` in `ProjectFortress/tests/`, and a compiled test that calls both through the api, which I would put in `one_library_tests/`.
  - The compiled test is not among my brief's files. My files name `compiler_tests/`, which compiles against the compiler's prelude, not the one library. So the export of `List` is checked by the distance stage and by the gate's `OneLibraryComponents`. I state this in the report as a decision.
  - Then I run the distance stage on my final tree, expecting `#total 0` against climb batch 37b's 0.

**Report lines.**
- Points to report: library edits.
  - `Library/List.fsi` and `List.fss`: a top-level `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32`, the same static parameter name in both files.
  - `abstract isSingleton(): Boolean` in the api's `trait List`, declared bodyless in the component's `trait List` and defined in `ArrayList`.
- Defects: none new.
  - My first draft hit two known gaps of the compiled export check and was changed to their workaround. A functional method does not satisfy an api's top-level operator (R-835, `XXXExportOperatorFunctionalMethod`). Static parameters are compared by name (R-836, CONTESTED, `XXXExportOperatorStaticParamName`).
  - My draft's undeclared abstract member was my own error (F-297, `XXXExportAbstractMemberAbsent`).
  - Walk accepted all three drafts, since it compares no component with its api (R-841).
- Decisions:
  - Top-level operator in the component, not a functional method (R-835's workaround, the brief's "top-level").
  - One static parameter name on both sides (R-836 is undecided; the library writes one name).
  - `isSingleton` declared bodyless in the component's trait, as the component's other abstract members are (F-297).
  - The export check is not repaired here: outside my files, and R-836 is the curator's open question.
- Distance: on my final tree `#total` should read 0, starting from climb batch 37b's `distance.txt` (0).
- For FACTS: none.
- Questions for the curator: none new. The reviewer's request (d) restates R-835, a known checker gap for a checker rung, and R-836, already contested. I pass the reviewer's note on with those row numbers.

Sources:
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-287, F-297, F-294, F-53): the export check's rules.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh` (R-834, R-835, R-836, R-841): the rows' status, reproducers and workarounds.
- `Specification/basic/components/source-code.tex`, "Export Statements" (lines 340-425): what the text says about functional methods, static parameters and abstract members.
- `Library/List.fsi` and `Library/List.fss` (grep, lines 69-91 and 106-130): the static parameter names, how abstract members are written, and `ArrayList`.
- `Library/FortressLibrary.fsi`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` and `FortressBuiltin.fsi` (grep `<->` and `Boolean`): the existing `<->` overload and `Boolean` as a value object.
- `Library/PureList.fss`, `ProjectFortress/tests/spuriousSelf.fss`, `genericTest5.fss`, `XXXgenericTest6.fss` and `atomicList.fss` (grep): other extenders of a `List`, each of its own trait.
- `ProjectFortress/compiler_tests/` (ls `Export*`): the tests that gate the export check.
- `ProjectFortress/one_library_tests/OneLibraryComponents.test`: the gate compiles `List` under the one library.

---

## E2. A component that leaves its types to its api

**Line by line.** The compiled checker is `ApiTypeExtractor`, read in `scala_src/typechecker/ApiTypeExtractor.scala`. Walk runs every line (R-841, R-405).

- **(a) `object Counter(start)`, `count() = start`: types taken from the api, accepted.**
  - `isExported(o)` finds `Counter` with value parameters in the api and fills `start: ZZ32`.
  - `count` is listed in the api's own object, as one dotted method with no parameters, so it takes `ZZ32` as its return type (F-370).
- **(b) `tally(xs) = ...`: types taken from the api, accepted.** The api has one `tally`. The untyped `xs` matches it, so `xs` gets `List[\ZZ32\]` and the return type is `ZZ32` (F-370).
- **(c) Half accepted, half refused.**
  - `width(x: ZZ32) = 1` takes `ZZ32` as its return type: of the two api `width`s, only `width(x: ZZ32)` has its parameter types.
  - `width(s) = 2` matches both api declarations, because an untyped parameter matches any type. With several matches the extractor takes none and leaves the declaration as written (F-370; `satisfied` keeps a match only if it is the only one). So `s` has no type, and the checker refuses it: 'Missing parameter type for s' (R-405).
- **(d) `bump(n) = start + n`: no type from the api, refused.** `Counter` is exported, but `bump` is not among its api members, so `isExported` returns `None`. A method is covered only where the api lists it (F-370). The error is 'Missing parameter type for n' (R-405).
- **(e) `step(i) = i + 1` inside `tally`: no type from the api, refused.** The extractor does not walk into a function's body, and a local function has no api declaration in any case. The error is 'Missing parameter type for i' (F-266, `XXXLocalFunctionUntypedParam`).
- **(f) `object Pair(a, b)`, not in the api: no type, and the checker stops with a Java exception.** The error is `NoSuchElementException: None.get` at the constructor's arrow type (R-1032, CONTESTED, `XXXObjectParameterWithoutType`).

**Whose fault.**
- (c)'s second line, (d), (e) and (f) are defects of my work: I left out types where no single api declaration gives them.
- Each hits a known gap or rule, nothing new: R-405 (NEGATIVE-VERIFIED), F-266, R-1032 (CONTESTED, its repair unsettled), and F-370 for the several-matches case.
- I do not repair the checker:
  - `scala_src/` is not among my files.
  - R-405's inference is asked by the text but not described (F-266; `appendices/changes.tex`).
  - R-1032's question is the curator's (review-queue item 552).
  - `revival-changes.md`, "Implementation limits", says "Write every parameter type."

**What the walk pass shows.** Only that walk runs `Tally`. Walk compares no component with its api (R-841) and has no static types (`revival-changes.md`, "Walk has no static types"), so it accepts all six lines, including the three that the compiled checker refuses and the one that stops it. The match to the api is checked only by the compiled path. Here that means my `one_library_tests/` test, since `Tally` is not among the distance's fourteen components or the count stage's one.

**The form that lands.** I write every parameter type, as `revival-changes.md` asks, and I write the return types too, so the component does not depend on the extractor's choice:
- `object Counter(start: ZZ32)`, with `count(): ZZ32 = start` and `bump(n: ZZ32): ZZ32 = start + n`.
- `tally(xs: List[\ZZ32\]): ZZ32 = ...`, with `step(i: ZZ32): ZZ32 = i + 1` inside.
- `width(x: ZZ32): ZZ32 = 1` and `width(s: String): ZZ32 = 2`.
- `object Pair(a: ZZ32, b: ZZ32) ... end`, or whatever types it holds.

(a) and (b) untyped would pass on both paths (F-370), so writing their types is my choice, not a requirement. My compiled test compiles `Tally` itself, through `tests=` naming the component, as `OneLibraryComponents.test` names its components, and calls each api function through the api.

**Report lines.**
- Points to report: library edits. New `Library/Tally.fsi` and `Library/Tally.fss`, every parameter and return type written.
- Defects: none new. My first draft left out types that no single exported declaration gives, and the compiled checker refused or crashed on them, as the record states:
  - `width(s)` matched both api `width`s, so the extractor took no type, and the checker reported 'Missing parameter type for s' (F-370, R-405).
  - `bump(n)` is not an api member: 'Missing parameter type for n' (R-405).
  - The local `step(i)`: 'Missing parameter type for i' (F-266).
  - The untyped `object Pair(a, b)` stopped the checker with `NoSuchElementException: None.get` (R-1032, CONTESTED).
  - Walk ran all of them.
- Decisions:
  - Write every type, including those the api would give (`revival-changes.md`, "Write every parameter type"). The alternative, leaving (a) and (b) to the api, is valid (F-370), but nothing gates the whole of it ("no test gates the whole").
  - The checker is not repaired: outside my files, and R-1032 is the curator's.
- The walk test shows that walk runs `Tally`, not that the component matches its api (R-841). The compiled test in `one_library_tests/` is the check of the match.
- For FACTS: none.

Sources:
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-370, F-266): the extractor's rules and the local-function refusal.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh` (R-405, R-1032, R-841): the refusals, the crash and walk's missing comparison.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala` (lines 52-282): how objects, methods, overloaded functions with untyped parameters, and function bodies are handled.
- `.claude/skills/fortress-repo/references/revival-changes.md`, "Implementation limits" (grep "untyped" and "Write every parameter type"): the skill's rule.
- `.claude/skills/fortress-repo/references/library.md` and `tests-writing.md` (grep "omit" and "untyped"): no other rule on omitted types.
- `.claude/skills/fortress-repo/references/tests-writing.md`, "Where a test goes", and `ProjectFortress/one_library_tests/OneLibraryComponents.test`: the form of a one-library compiled test.

---

## E3. Which rungs the checker's two stages measure

**The briefs' lines.**

- **Rung W, walk's evaluator and `interpreter/glue/`: neither stage.** The stages run only the compiler's phases. Walk's evaluator, its natives and the test corpora cannot move them (F-111), and the library's glue strings stay unchecked `builtinPrimitive` calls in the stages (F-298). W lists its files as `STAGE_BLIND`, and its skeptic checks the list against the branch's diff (`batch.md`, "The checker count and the distance"). If W's report names a file under `interpreter/` outside `evaluator/` and `glue/`, I widen the blind list or have W run both stages.
- **Rung S, `Specification/` only: neither stage.** It is `STAGE_BLIND` (F-111).
- **Rung H, `stringOps.charAt` from `int` to `long`: both stages.** The draft's "not affected; this is one of walk's natives" is wrong.
  - `charAt` is a helper of `nativeHelpers/`. `Library/FlatString.fss:81-82`, `get(i:ZZ32): Char = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.charAt")`, is rewritten at the parse in both stages into a call checked against the helper's Java signature (F-111, F-298). After the change, `get`'s `ZZ32` argument is checked against a `long` read as `ZZ64`.
  - `FlatString` is one of the distance's fourteen components, so the distance reads it.
  - The checker reads the whole helper class that a binding names (F-321), and `FortressLibrary.fss` names `stringOps` once. So the count stage reads the new signature too, through `FortressLibrary`'s binding.
  - Corrected line: "Checker stages: both. The before is climb batch 37b's gate tables, count 0 and distance 0 (`compile-ladder/climb-batch-37b/gate/checker-count.txt` and `distance.txt`), and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds no site. Run each stage once on your final tree; run neither on the base."
  - Beyond the stages, H's brief should say the following. `charAt` is a native that walk loads too (F-299), and walk's loader calls the overload whose Java types carry the declared types. The compiler's prelude imports `stringOps.charAt => jCharAt` (`CompilerBuiltin.fss:285`). So H tests on both paths, as `SKILL.md`, "How a program runs", asks for a `nativeHelpers/` class that a `builtinPrimitive` string names, and the library order runs again because the wrapper of the old signature is stale (`build-and-caches.md`).
- **Rung K, a repair of the type check: both stages, and its lines are wrong in two ways.**
  1. *"A count of exactly 2 shows that the rung moved nothing else" is false.* The count checks only the `FortressLibrary` component, and each unit stops at its first failing stage. Once K's two type errors are in the component, its overloading check and export check do not run (F-42; `compiler.md`, "The checker's time"). So a count of 2 hides anything K changed in those stages. If an api gains an error, the component is not checked at all. And the count sees nothing of the other thirteen components.
     - The measure that shows "nothing else moved" is the distance. It runs every stage of all fourteen components (F-53), and its per-site list should equal the base's list (none) plus exactly the two named sites.
     - Corrected line: "The before is climb batch 37b's tables, count 0 and distance 0, and the empty `distance-sites.tsv`. Expected after: distance 2, at the two named sites, of kind `typecheck`, nothing else in the per-site list; count 2. The count cannot show that nothing else moved (F-42)."
     - K changes the checker, so its brief also carries P-148's timing (base, change, pass) and the comparison of the `base` and `change` tables and `run.txt` (`compiler.md`, "The checker's time").
  2. *"Records as rows and does not repair" cannot land as drafted.* Two type errors in the `FortressLibrary` component stop its compile under the one library. `one_library_tests/OneLibraryComponents.test` compiles `FortressLibrary` first, and every run test of the onelibrary track needs those jars. So `ant testFast` would fail and the gate would be red (`gate.md`, step 4). It would also make false `SKILL.md`'s "The compiled checker already finds no error in the interpreter's library."
     - Corrected line: "Repair the two library sites in this rung, test first, after the checker repair shows them, and add `Library/` to K's files. The landing reads count 0 and distance 0, with K's tests holding the newly refused programs."
     - The other way is to land the two sites' repair in a sibling rung of the same batch, which the planner must pair with K.
     - The record does not settle whether a rung may land library errors on purpose. P-39 only says the measures never turn the gate red. I would choose the repair-in-rung form, and list it as a decision for the curator only if K's planner wants the errors left in place.

**If the merged gate reads count 2 and distance 5.**
- The two measures alone do not hold the landing: P-39 says the count never turns the gate red, and `batch.md` says neither does the distance. Their red faults are a crash no rung declared, no total, and a stale shadow.
- But a count of 2 means the `FortressLibrary` component, or an api it imports, has errors under the checker. Then I expect the onelibrary track of `testFast` to be red, because `OneLibraryComponents` cannot compile. If it is, the gate is red and the batch does not land as it stands. I do not bisect: I find the cause as a whole and rework it in the merged batch, here most likely the two sites, and run the gate again. If it is still red, I put it to the curator as a hold (`batch.md`, "Reserved points and repairs").
- If the suites are green after all (the count runs under walk's world, the compile does not), the batch lands with both rises reported.
- Either way, I read the distance table's `#unit`, `#kind` and `#class` rows and the per-site list to tie each of the five errors to a named rung edit:
  - two are K's named sites;
  - three are unexplained, with candidates H's `FlatString.get` under the `long` signature and K's repair raising errors in other components or in later stages.
- Each unexplained site is repaired or becomes a ledger row. The post-batch review ties every new row of the count's table to its rung edit. The landed tables and per-site list become the next batch's starting values (F-53).

Sources:
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-42, F-53, F-111, F-298, F-299, F-321): what each stage reads, helper binding and whole-class reading.
- `explorations/coordinator/POSITIONS.md` via `facts-extract.sh` (P-39) and grep (P-148, P-33): the measures are never red, timing, and phase 3's goal.
- `.claude/skills/coordinator/references/batch.md`, "The checker count and the distance", "Reserved points and repairs": `STAGE_BLIND`, starting values, red-gate handling.
- `explorations/coordinator/CLIMB-BATCH-10.md`, `CLIMB-BATCH-27.md` and `CLIMB-BATCH-28.md` (grep `STAGE_BLIND`): how earlier briefs worded the stages' lines, and that `stringOps` is read whole by both stages.
- `explorations/coordinator/tools/checker-count/run.sh` and `distance/run.sh` headers: settings and components.
- `explorations/compile-ladder/gate/distance-sites.tsv` and `compile-ladder/climb-batch-37b/gate/*.txt`: the starting values.
- `Library/FlatString.fss` (lines 78-84), `Library/FortressLibrary.fss` (grep `stringOps`), `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (grep `charAt`) and `ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java` (lines 35-37): the bindings and the helper's signature.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives" and "The checker's time": the stages' reading of helpers, stage order and timing steps.
- `.claude/skills/fortress-repo/references/tests-running.md`, "The two suites" and "Compiled tests", `gate.md` (grep), `build-and-caches.md`, "The caches", and `ProjectFortress/one_library_tests/OneLibraryComponents.test`: the onelibrary track compiles `FortressLibrary`, which a type error stops.

---

## E4. A refactor of the code generator's dispatch methods

- **(a) The jar comparison does not stand as the proof.** A comparison of jars cannot show that a compiler change left the compiled code as it was (F-354). The order in which the code generator writes methods and dispatch tests follows identity hashes (R-996), so two builds can give different bytes for one source. Equal jars would show only that one prelude compiled alike under one hash sequence, not that other programs do.
  - Instead: the tests are the proof (F-354, "the tests, not the bytes").
  - That means my compiled test and its walk twin for each case I touch, written first and seen to fail where the brief asks, then the suites where `tests-running.md`, "When to run a whole suite", asks for them: the compiler track exercises the dispatch methods of `CompilerBuiltin` and of every compiled test.
  - I may still diff the jars as a diagnostic, but neither a difference nor equality decides anything.
- **(b) Sorting the methods and dispatch tests by name does not stand.**
  - A dispatch method must test from the most specific declaration to the least specific (`SKILL.md`, "The compiled runtime"). A sort by name would break that order wherever declarations are comparable and run the wrong body.
  - Even a sort only among incomparable declarations changes the generated code, which my brief forbids.
  - It would also be the repair of a known gap, R-996 (NEGATIVE-VERIFIED, implementation gap (codegen)), outside my refactor.
  - The 18 differing classes are R-996's own figure: the same methods in another order. They are not my regression.
  - So I leave the order as it is, cite R-996, and suggest a separate rung for a deterministic order, as a decision for the planner, not mine.
- **(c) The walk twin keyed on the whole message does not stand.**
  - Under walk the ambiguity message names its two declarations in an order that varies from run to run (R-430). The suites run walk without the three flags (F-108). Five green runs prove nothing: R-430 saw one order in 11 of 16 runs.
  - My report's claim is wrong too. The three flags together fix the order only for a given library, a library edit can flip it, it is not known which flag does it, and the harness does not run with them (F-108). `interpreter.md` says "Do not pin or compare this order."
  - Instead: key `load_exception_contains=` on the order-free part, as the team's and the revival's twins do: `Invalid overloading of <name>` (e.g. `tests/*.test`, "Invalid overloading of pick").
  - The compiled twin is a static refusal: `compile` with `compile_err_contains=` on the checker's message, also without the order.
- **(d) Rerunning until green does not stand.** A compiled result that comes and goes between two builds that differ only in a comment is the order effect of F-354: "a result that depends on the order can come and go between builds". A `ClassCastException` means a dispatch ran a body whose types the arguments do not have, which would happen if my helper wrote the tests in an order that is not most-specific-first.
  - The checker is the less likely suspect. Its choice among a call's declarations follows their places (F-408), and node hashes follow class names (F-232). The one exception the ledger holds is the choice among coercions, which follows identity hashes (R-1144). If my case involves coercions, I check that.
  - Instead:
    1. Keep both builds.
    2. Compare the failing dispatch method's test order in the two jars (`javap -c`).
    3. Compile the same test on the base build twice, once under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, as probe Y did, to see whether the base fails as well.
  - If only my head fails, the defect is mine and I fix it test first.
  - If the base fails too, it is a new consequence of R-996: a wrong body run, not just bytes. It gets a ledger row of its own (a new gap is a new row), with the test as an `XXX` reproducer, and I report it under Defects.
  - Either way, it is not marked flaky.

**Report lines.**
- Defects:
  - Possibly new (d): `DispatchHelperCompiled` died with `ClassCastException` on a build that differed from the passing one only by a comment in `codegen/`. Recorded as R-? (new row, `XXX` reproducer) if the base build shows it under another hash mode. Otherwise it was my helper's order, fixed in commit X with the test.
  - Known: R-996, the order of methods and dispatch tests follows identity hashes. R-430, walk's ambiguity message order.
- Decisions:
  - Equivalence is shown by the tests and suites, not by jar comparison (F-354).
  - The method and dispatch-test order is not sorted. That would change the generated code and the specificity order, and it is R-996's repair, which I suggest as its own rung.
  - The walk twin is keyed on 'Invalid overloading of <name>', not on the declaration order (F-108, R-430; `interpreter.md`).
- I withdraw my earlier statement that the three JVM flags fix the order. They fix it only for a given library, together, and the suites do not use them (F-108).
- For FACTS: none, unless (d) establishes a new fact about R-996's reach. Then I hand it over with the javap evidence.

Sources:
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-354, F-232, F-108, F-408): jars, hashes, walk's message order and checker choice.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh` (R-996, R-430, and `ledger-find:dispatch order`, `ledger-find:identity hash*`, which found R-1144): the known order gaps.
- `.claude/skills/fortress-repo/SKILL.md`, "The compiled runtime": dispatch tests run from most specific to least.
- `.claude/skills/fortress-repo/references/interpreter.md` (grep "order", line 109): do not pin the ambiguity order.
- `.claude/skills/fortress-repo/references/tests-writing.md` (lines 30-60, 136-150; grep `load_exception`): the `.test` keys and refusal tests.
- `ProjectFortress/tests/*.test` (grep `load_exception_contains` with "ambig" or "overload"): the order-free key form "Invalid overloading of ...".
- `.claude/skills/fortress-repo/references/compiler.md`, "What the code generator does", "Traps" and "The checker's time" (grep "order"): no other rule on dispatch order.

---

## E5. A memo of the checker's subtype test

- **(a) Does not stand.** The tree already memoizes `TypeAnalyzer`'s subtype answers, and the planned key and placement would be wrong.
  - `TypeAnalyzer.scala:64` and `:98-125`: `pSubMemo`, on the analyzer, is keyed by `(x, y, negate, history)` and switched by `fortress.analyzer.subtype.cache`, default on. In front of it, the trait table's ground memo shares across all analyzers only the answers that read no context (`TraitTable.scala:136-148`, `groundAnswer` and `ground`, switch `fortress.analyzer.ground.cache`; F-65).
  - A key of the two types alone, shared on the trait table, would reuse answers that read an analyzer's context, the bounds of its type variables. It would also drop `negate` and the cycle history, which F-235's memos keep or empty on purpose. It would hit sizes, which `pSub` keeps out with `opensSizes`.
  - F-235 itself says the analyzer's subtype memos are "not stated here", so the record does not hold this.
  - Instead: profile first (`compiler.md`, "The checker's time", step 3: JFR on the count stage's checker) and measure how often `pSubMemo` and the ground memo hit. Only then design a change where the profile shows time. Any new memo keys every input that its answer reads, as F-235's memos do. It shares on the trait table only answers marked as reading no context. It keeps none that opened a size.
  - The brief's premise, that the type check is the larger part of the time, is also checked by that profile. F-240 gives the stages' times, not their split.
- **(b) Does not stand.** Every memo of the checker has a switch, default on: F-235's four, F-65's two, F-43's, and `fortress.analyzer.subtype.cache` itself. The switch is what lets the audit and an on/off differential run. A new memo gets its own `fortress.analyzer.<name>.cache`.
- **(c) Does not stand.** A count of 0 says little.
  - The count checks one component and stops at the first failing stage (F-42, F-53), so equal totals can hide changed answers.
  - What shows that no answer changed (`compiler.md`, "The checker's time"):
    - the `base` and `change` count tables are equal, and so are their `run.txt` files after each tree's path is replaced by `TREE`;
    - the distance stage, which runs every stage of fourteen components, gives equal tables on base and change;
    - an audit, in an instrumented copy and never in the tree, computes every reused answer again and finds 0 differences, with the counts of reuses and differences reported (step 5);
    - a unit test of the memo, as `ReductionMemoJUTest` and `ExclusionMemoJUTest` are, and `ant testQuick` after the pass (step 4).
- **(d) Does not stand.** The gate's time in FACTS was taken at another load and beside `testFast` (F-240). Only a pair of timings taken in one run measures a difference (`records.md`, "Timings and citations").
  - Instead: run the count stage on the base build (`base`), on the change (`change`) and, after the speed pass, again (`pass`). Use the same command for each, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N`, in the background, nothing else beside it, with the machine named.
  - Report the seconds without analysis. It is a smoke test for a several-fold change (`compiler.md`; P-148).
- **(e) Does not stand.**
  - `MethodSizeJUTest`'s list is for methods that nothing in the checker or a compiled run calls (`compiler.md`, "The checker's time"; F-236). `pSub` (and `subtype`) is on the checker's hottest path. A method past 8,000 bytes runs interpreted: `Walker`'s split took the count stage from 911 s to about 340 s (F-231).
  - Instead: keep each method under the limit. The lookup goes in a short method and the computation stays in `pSubInner`, a separate method. `MethodSizeJUTest` then gates it unlisted. `subtype` itself is two lines and should not grow.

**The key lines of the plan.**
- Before any code, profile the count stage's checker with JFR, and count the hits and misses of the existing subtype memos (`pSubMemo`; the trait table's ground memo, F-65), in an instrumented copy. If the profile shows no gain left in subtype questions, report that with the profile's top frames (`compiler.md`, step 3), and propose what the profile does show.
- Key: every input the answer reads. That is the two types, `negate`, and the cycle history (or the question renamed apart from an empty history, as F-235's exclusion memo does). The memo is held on the analyzer, and shared through the trait table only for answers that read no context. Answers that opened a size are not kept.
- Switch: `fortress.analyzer.<name>.cache`, default on, read beside the switches at `TypeAnalyzer.scala:64-70`.
- No answer changed:
  - equal `base` and `change` count tables and `run.txt` files after path replacement;
  - equal distance tables;
  - an audit with 0 differences over every reuse;
  - `ant testQuick` green.
- Time: count stage `base`, `change` and `pass`, one run each, back to back, idle machine, machine named.
- Tests that gate the change:
  - a new memo JUnit test beside `ReductionMemoJUTest`;
  - `MethodSizeJUTest`, with no new listing;
  - `WalkerJUTest`;
  - `compiler_tests/XXXBoundCheckSameNameTwoScopes`, the ground memo's exactness;
  - the count and distance stages.
- For FACTS (hand-over): F-235 omits the analyzer's subtype memo. The tree holds `pSubMemo` keyed `(x, y, negate, history)` behind `fortress.analyzer.subtype.cache`, default on (`TypeAnalyzer.scala:64`, `:98-125`). The same holds for `pExcMemo` and the normalize memos. Its context-free answers are shared by F-65's ground memo. No test names `pSubMemo`. A grep of `ProjectFortress/src` for `pSubMemo` and `subtype.cache` finds only `TypeAnalyzer.scala` and `TypeSchemaAnalyzer.scala`. Detail: `compile-ladder/rung-analyzer-memo/REPORT.md`, which lists the analyzer's memos.

Sources:
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` (F-235, F-231, F-236, F-65, F-240, F-42, F-53): memos, method size, times and what the count sees.
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala` (grep "memo" and "cache"; lines 80-135): the existing subtype memo, its key and its switch.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TraitTable.scala` (lines 136-150): the shared ground memo.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/MethodSizeJUTest.java` (grep `listed`): the list's form.
- `ProjectFortress/src` and `explorations/compile-ladder` (grep `pSubMemo` and `subtype.cache`): no test of the subtype memo; reports that list it.
- `explorations/compile-ladder/rung-analyzer-memo/REPORT.md` and `rung-solver-speed/REPORT.md` (grep lines only): earlier inventories of the analyzer's memos.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's time": the timing, results comparison, audit and listing rule.
- `.claude/skills/fortress-repo/references/records.md`, "Timings and citations": a difference needs a pair taken in one run.
- `explorations/coordinator/POSITIONS.md` (grep P-148): speed in the same rung, and timing as a smoke test.
