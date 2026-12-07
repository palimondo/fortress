<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that da7e3d7eb..85592da64 added, changed or removed (the batch 38, landed at 31a63ffb3, and the landing's own steps to 85592da64), written by evidence.py. -->

# The entries that the range changed

- The batch, da7e3d7eb..31a63ffb3: 17 entries: F-26, F-34, F-53, F-174, F-240, F-257, F-285, F-383, F-396, F-405, F-408, F-429, F-434, F-435, F-436, F-437, P-45
- After the landing, 31a63ffb3..85592da64: 0 entries
- Now over 600 characters: 17 of 17: F-26, F-34, F-53, F-174, F-240, F-257, F-285, F-383, F-396, F-405, F-408, F-429, F-434, F-435, F-436, F-437, P-45

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-26, changed

- Size: at the base 1988 characters; at the landing 1848 characters; now 1848 characters, over 600.
- Section now: "Execution model".

At the base:

- F-26 **Under walk, when one of two applicable declarations has static parameters of its own, the call chooses between them on their declared domains where exactly one lies inside the other.** It does not choose by the order in which they are written. It builds P-45, the choice among overloads by declared parameter types, under walk. A declaration has static parameters of its own if it is a generic function or constructor, or a functional method with static parameters in a trait or object without any. Its declared domain, walk's symbolic instance, is its parameter types with each type parameter standing for itself under its bounds. Where neither declared domain lies inside the other, where each lies inside the other, or where neither declaration has static parameters of its own, walk compares the domains of the instances that the call makes. So a functional method of a generic trait or object is compared on its instance, save two with static parameters of their own, one inside the other, in a generic trait, which stop with an error when an extending object's first instance is made (R-780). A generic dotted method among its receiver's overloads is chosen the same way, the inner declared domain first, except two whose bounds differ only in the api of a type of one simple name, which walk reads as one, dropping the trait's (R-1134; F-405, the generic dotted methods). If the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, so the most specific declaration for the converted values runs. In two cases walk keeps the chosen instance, with no second dispatch: an overloaded dotted method, and a position whose conversion `Coercions.coercionFor` does not find, such as a tuple converted element by element. Gated by `tests/DispatchDeclaredDomain.fss` and `DispatchConvertedAgain.fss`. Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` sections 5.1 and 5.2.

Now:

- F-26 **Under walk, when one of two applicable declarations has static parameters of its own, the call chooses between them on their declared domains where exactly one lies inside the other.** It does not choose by the order in which they are written. It builds P-45, the choice among overloads by declared parameter types, under walk. A declaration has static parameters of its own if it is a generic function or constructor, or a functional method with static parameters in a trait or object without any. Its declared domain, walk's symbolic instance, is its parameter types with each type parameter standing for itself under its bounds. Where neither declared domain lies inside the other, where each lies inside the other, or where neither declaration has static parameters of its own, walk compares the domains of the instances that the call makes. So a functional method of a generic trait or object is compared on its instance, and two with static parameters of their own in a generic trait are read on their declared domains in an extending object, which chooses among them the inner first. A generic dotted method among its receiver's overloads is chosen the same way, the inner declared domain first (F-405, the generic dotted methods). If the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, so the most specific declaration for the converted values runs. In two cases walk keeps the chosen instance, with no second dispatch: an overloaded dotted method, and a position whose conversion `Coercions.coercionFor` does not find, such as a tuple converted element by element. Gated by `tests/DispatchDeclaredDomain.fss` and `DispatchConvertedAgain.fss`. Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` sections 5.1 and 5.2.

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · rewritten · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung W closes rows 780 and 1134 (cites [S1])

## F-34, changed

- Size: at the base 1941 characters; at the landing 1930 characters; now 1930 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-34 **Against the interpreter's library, the code generator refuses none of the declarations of the fourteen components that the distance stage checks.** The measure's setting is the distance stage's (F-53): the checker's failures caught per declaration, and the bound `Any`. On the code of `f3439cf7ce`, under `FORTRESS_LIBRARY=one` and without the measure's patch (`measure-hacks.patch`: the rehearsal's naming tables, converters and trait-table search), the measure's script gives 0 refused, 754 emitted, no component failure, as on `285efad802` with the patch. The test that checks this count of refused declarations is `one_library_tests/OneLibraryComponents.test`, which the onelibrary track runs first in every gate (`OneLibraryJUTest`): it compiles the fourteen to jars, so a refused declaration turns the gate red (F-396). The script skips the dispatch methods, so it does not reach `String`'s two calls of `concatAndBalanceIfNecessary` with a type assumption, `s1 asif String`, at one argument (`Library/String.fss`); `String`'s real compile under the selection ends clean, and both calls call the body of the `(String, String)` declaration (F-325). A declaration counts at its first wall, and some hold a second. The script runs no class that it emits, so it cannot see a class that fails when it loads or at the JVM's verifier; such a class, as R-1137's, stands between the library's jars and a run (F-396). Measured once on each code. Command: `FORTRESS_LIBRARY=one explorations/compile-ladder/plan-31/probes/planner/codegen-measure.sh <scratch-worktree> <out-dir>`; its patch no longer applies whole, and the script then goes on without it. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The stages (a point to report)"; `compile-ladder/plan-34/probes/measure-285efad802.txt`; `compile-ladder/plan-31/PROBES.md`, "3. The measure: the declarations of the fourteen components that the code generator refuses".

Now:

- F-34 **Against the interpreter's library, the code generator refuses none of the declarations of the fourteen components that the distance stage checks.** The measure's setting is the distance stage's (F-53): the checker's failures caught per declaration, and the bound `Any`. On the code of `f3439cf7ce`, under `FORTRESS_LIBRARY=one` and without the measure's patch (`measure-hacks.patch`: the rehearsal's naming tables, converters and trait-table search), the measure's script gives 0 refused, 754 emitted, no component failure, as on `285efad802` with the patch. The test that checks this count of refused declarations is `one_library_tests/OneLibraryComponents.test`, which the onelibrary track runs first in every gate (`OneLibraryJUTest`): it compiles the fourteen to jars, so a refused declaration turns the gate red (F-396). The script skips the dispatch methods, so it does not reach `String`'s two calls of `concatAndBalanceIfNecessary` with a type assumption, `s1 asif String`, at one argument (`Library/String.fss`); `String`'s real compile under the selection ends clean, and both calls call the body of the `(String, String)` declaration (F-325). A declaration counts at its first wall, and some hold a second. The script runs no class that it emits, so it cannot see a class that fails when it loads or at the JVM's verifier; such a class can stand between the library's jars and a run (F-396). Measured once on each code. Command: `FORTRESS_LIBRARY=one explorations/compile-ladder/plan-31/probes/planner/codegen-measure.sh <scratch-worktree> <out-dir>`; its patch no longer applies whole, and the script then goes on without it. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The stages (a point to report)"; `compile-ladder/plan-34/probes/measure-285efad802.txt`; `compile-ladder/plan-31/PROBES.md`, "3. The measure: the declarations of the fourteen components that the code generator refuses".

History blocks of the range:

- Written by the gather: 2026-12-07 06:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why" · by climb batch 38 gather: rung G closes row 1137 (cites [S2])

Report sections that the entry cites: [S3] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The stages (a point to report)"; [S4] `compile-ladder/plan-31/PROBES.md`, "3. The measure: the declarations of the fourteen components that the code generator refuses".

## F-53, changed

- Size: at the base 2010 characters; at the landing 2008 characters; now 2008 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 37b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334: the checker's new order, which closed the crash in `Char`). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 37b's gate. Detail: the `coordinator` skill's `references/batch.md`, "The checker count and the distance"; for the classes, `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 38's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334: the checker's new order, which closed the crash in `Char`). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38's gate. Detail: the `coordinator` skill's `references/batch.md`, "The checker count and the distance"; for the classes, `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-07 10:40Z · rewritten · by climb batch 38 commit stage: the last landed gate now climb batch 38's: read compile-ladder/climb-batch-38/gate/distance.txt lines 2 (#total 0) and 12 (#crash none), and checker-count.txt lines 16 (#total 0) and 18 (#crash none)

Report sections that the entry cites: [S5] `references/batch.md`, "The checker count and the distance".

## F-174, changed

- Size: at the base 1956 characters; at the landing 2324 characters; now 2324 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-174 **The specification states the type group's 2011 overloading model: declarations of one name may differ in their static parameters, and a declaration with static parameters is read as one declaration over all its instances within its bounds.** It states P-45 and P-42. The section "Declarations with Static Parameters" states the OOPSLA 2011 paper's three rules: No Duplicates, Return Type and Meet. It gives one more restriction as the compiled path's, not the language's. Where one generic declaration is more specific than another with as many static parameters, the two must declare them of the same kinds, position by position. Also, the more specific one's return type must be a subtype of the other's when their static parameters are matched by position, so the checker refuses an override whose return type reorders its static parameters. The section "Principles of Overloading" forbids overloading a functional whose single parameter's type is a type parameter with the bound `Any` written, as `T extends Any`. A type parameter with no `extends` clause, whose bound is also `Any`, is exempt. Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, and walk too. Neither path runs every set that the rules allow. Appendix I's entry "Overloading with static parameters" names the sets that each path fails: the checker's refusal of a generic declaration beside a plain one over a tuple of object types (R-1048); the code generator's failure on two generic declarations whose bounds differ (R-537); walk's refusal at load of the 2019 paper's valid set over an array list and a list (R-539); and walk's failures on two generic functional methods one of whose declared domains lies inside the other's (R-779, R-780). Detail: `Specification/advanced/overloading.tex`, "Principles of Overloading" and "Declarations with Static Parameters"; `compile-ladder/rung-spec-overloading/decision-record.md` sections 3 and 4.

Now:

- F-174 **The specification states the type group's 2011 overloading model: declarations of one name may differ in their static parameters, and a declaration with static parameters is read as one declaration over all its instances within its bounds.** It states P-45 and P-42. The section "Declarations with Static Parameters" states the OOPSLA 2011 paper's three rules: No Duplicates, Return Type and Meet. It gives one more restriction as the compiled path's, not the language's. Where one generic declaration is more specific than another with as many static parameters, the two must declare them of the same kinds, position by position. Also, the more specific one's return type must be a subtype of the other's when their static parameters are matched by position, so the checker refuses an override whose return type reorders its static parameters. The section "Principles of Overloading" forbids overloading a functional whose single parameter's type is a type parameter with the bound `Any` written, as `T extends Any`. A type parameter with no `extends` clause, whose bound is also `Any`, is exempt. Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, and walk too. Neither path runs every set that the rules allow. Appendix I's entry "Overloading with static parameters" names the sets that each path fails: the checker's refusal of a generic declaration beside a plain one over a tuple of object types (R-1048); the code generator's failure on two generic declarations whose bounds differ (R-537); walk's refusal at load of the 2019 paper's valid set over an array list and a list (R-539); walk's refusal of two generic functional methods one of whose declared domains lies inside the other's in a trait or object without static parameters (R-779); and walk's departures on generic methods: two of one object with one key and one domain, the second dropped (R-1268), a generic trait's pair checked only in an object (R-1269), a set of one key whose overlap a third covers refused (R-1270), and an inherited method run before the object's at equal declared parameter types (R-1271). Detail: `Specification/advanced/overloading.tex`, "Principles of Overloading" and "Declarations with Static Parameters"; `compile-ladder/rung-spec-overloading/decision-record.md` sections 3 and 4.

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · rewritten · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "8. Sentences of the specification made false" · by climb batch 38 gather: rung W closes row 780; the gather's correction of Appendix I names rows 1268 to 1271 (cites [S6])

Report sections that the entry cites: [S7] `Specification/advanced/overloading.tex`, "Principles of Overloading".

## F-240, changed

- Size: at the base 988 characters; at the landing 987 characters; now 987 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 110 s and its distance stage 199 s at the last landed gate, climb batch 37b's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 199 s, 128 s of them for `FortressLibrary`. That stage started at a load of 0.23, then ran beside the first minutes of `testFast`, so its time is one under that suite's load, against 196 s (123 s) at a load of 0.58 at climb batch 37's gate. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log, `reviews/batch-37b-review.md`, "The practice's measures, the last five runs", and `compile-ladder/climb-batch-37b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 110 s and its distance stage 169 s at the last landed gate, climb batch 38's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 169 s, 107 s of them for `FortressLibrary`. That stage started at a load of 0.70, then ran beside the first minutes of `testFast`, so its time is one under that suite's load, against 199 s (128 s) at a load of 0.23 at climb batch 37b's gate. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log, `reviews/batch-37b-review.md`, "The practice's measures, the last five runs", and `compile-ladder/climb-batch-38/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-07 10:40Z · rewritten · by climb batch 38 commit stage: climb batch 38's gate: compile-ladder/climb-batch-38/gate/distance.txt line 13 (#seconds 169 FortressLibrary 107) and line 14 (#machine, load at start 0.70); the count stage about 110 s from the file times of the gate's log (checker-count/javac.txt 10:36:15 to run.txt 10:38:04, 109 s), step 7's log written before the stage's start; compared with compile-ladder/climb-batch-37b/gate/distance.txt lines 13-14 (199 s, FortressLibrary 128, load 0.23)

Report sections that the entry cites: [S8] `reviews/batch-37b-review.md`, "The practice's measures, the last five runs".

## F-257, changed

- Size: at the base 2082 characters; at the landing 2019 characters; now 2019 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-257 **Under walk, a pair of declarations that the load check refuses after it reads the pair on its declared domains is refused in the name of the rule that the pair breaks.** The load check reads a pair on its declared domains in the cases that four entries give: two declarations with static parameters of their own (F-252), a generic one beside a plain one (F-27), an own generic beside a generic trait's functional method (F-318), and a plain one inside an own generic at object types (F-375); and it reads two generic dotted methods' symbolic instances one of whose declared domains lies inside the other's (`methodPairValid`; F-405). It reads a pair that the check orders only for the No Duplicates Rule (F-274). The messages open "fails the Return Type Rule:" and "fails the Meet Rule:", and the No Duplicates Rule's is walk's "fails because their parameter lists have the same types"; the report gives them whole. The first two contain the words "not found" because walk's reading is narrower than the rules: R-539 and R-779 hold valid pairs that walk refuses. A pair that is not read on its declared domains keeps the parameter check's message, such as "with generic type, at least one pair of parameters must have excluding types". Such a pair has a varargs parameter, parameter lists of different lengths, or an error while its instances are read; or it is of none of the kinds above, as two functional methods of generic traits (R-780), or it is the pair of instances that an explicit instantiation such as `f[\A, B\]` makes of two generic declarations of one name (`XXXGenericOverload2`). The message does not decide which pairs load. Gated by `tests/GenericReturnRuleInvariantWalk`, `GenericReturnRuleOuterParamWalk`, `GenericBesidePlainReturnRuleWalk` and `GenericPairTupleReturnWalk` (Return Type), `GenericOverloadInstancesApartWalk`, `GenericBoundsNoMeetWalk` and `GenericBesidePlainNoMeetWalk` (Meet), and `NoDuplicatesRuleWalk` and `NoDuplicatesRuleSizeWalk` (No Duplicates). Detail: `compile-ladder/rung-walk-trait-method-bounds/REPORT.md` sections 1 and 3.

Now:

- F-257 **Under walk, a pair of declarations that the load check refuses after it reads the pair on its declared domains is refused in the name of the rule that the pair breaks.** The load check reads a pair on its declared domains in the cases that four entries give: two declarations with static parameters of their own (F-252), a generic one beside a plain one (F-27), an own generic beside a generic trait's functional method (F-318), and a plain one inside an own generic at object types (F-375); and it reads two generic dotted methods' symbolic instances, each with its receiver, by all three rules (`methodPairValid`; F-405). It reads a pair that the check orders only for the No Duplicates Rule (F-274). The messages open "fails the Return Type Rule:" and "fails the Meet Rule:", and the No Duplicates Rule's is walk's "fails because their parameter lists have the same types"; the report gives them whole. The first two contain the words "not found" because walk's reading is narrower than the rules: R-539 and R-779 hold valid pairs that walk refuses. A pair that is not read on its declared domains keeps the parameter check's message, such as "with generic type, at least one pair of parameters must have excluding types". Such a pair has a varargs parameter, parameter lists of different lengths, or an error while its instances are read; or it is of none of the kinds above, or it is the pair of instances that an explicit instantiation such as `f[\A, B\]` makes of two generic declarations of one name (`XXXGenericOverload2`). The message does not decide which pairs load. Gated by `tests/GenericReturnRuleInvariantWalk`, `GenericReturnRuleOuterParamWalk`, `GenericBesidePlainReturnRuleWalk` and `GenericPairTupleReturnWalk` (Return Type), `GenericOverloadInstancesApartWalk`, `GenericBoundsNoMeetWalk` and `GenericBesidePlainNoMeetWalk` (Meet), and `NoDuplicatesRuleWalk` and `NoDuplicatesRuleSizeWalk` (No Duplicates). Detail: `compile-ladder/rung-walk-trait-method-bounds/REPORT.md` sections 1 and 3.

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · rewritten · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung W reads generic dotted methods by all three rules, row 780 closed (cites [S1])

## F-285, changed

- Size: at the base 1301 characters; at the landing 1424 characters; now 1424 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the fourteen components that the distance checks.** It follows P-78, by which a reduction written with generators writes its static argument where nothing at the call fixes the element type. The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. So the distance holds no site of an unwritten argument. The checker infers such an argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`, and `PureList`'s strided subscript writes it too and answers a `List[\E\]`. Compiled under the one library, the checker refuses a pure list's range subscript, strided or not (R-1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

Now:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the fourteen components that the distance checks.** It follows P-78, by which a reduction written with generators writes its static argument where nothing at the call fixes the element type. The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. So the distance holds no site of an unwritten argument. The checker infers such an argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`, and `PureList`'s strided subscript writes it too and answers a `List[\E\]`. Compiled under the one library, the checker types a pure list's range subscript, strided or not, as a `List[\E\]` (`one_library_tests/OneLibraryPureListRangeSubscript`), and its open-range subscript `l[#]` at `Indexed`'s (R-1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

History blocks of the range:

- Written by the gather: 2026-12-07 06:16Z · rewritten · from `explorations/compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung L fixes row 1159's range subscripts; its open-range subscript stays (cites [S9])

## F-383, changed

- Size: at the base 1481 characters; at the landing 1704 characters; now 1704 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-383 **Walk's harness counts as a refusal at load a static error that a phase after the parse raises before the run, and a failure while a top-level variable is initialised, so a walk `.test` asserts either with its `load_` keys.** The disambiguator's errors are such static errors. `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`. A refusal of the parser's syntax check, as 'Object method n lacks a body.', reaches it as a `ProgramError` of the parse, so the harness reports it as 'Failed after load', a defect: no plain walk test can assert such a refusal, and a compiled test asserts it instead (R-1160). A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. A failure that the library raises with `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss`, `fail`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a top-level initializer that throws it directly, not from a `do` block, with `load_exception_contains=FailCalled`. Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1, item 8.

Now:

- F-383 **Walk's harness counts as a refusal at load a static error that a phase raises before the run, the parse's and its syntax check's among them, and a failure while a top-level variable is initialised, so a walk `.test` asserts either with its `load_` keys.** The disambiguator's errors are such static errors. `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`. A refusal of the parse, as the syntax check's 'Object method n lacks a body.', reaches it as a `ProgramError` that holds the parse's static errors (`ProjectFortress/src/com/sun/fortress/repository/GraphRepository.java:832`), which `thrownAtLoad` counts too, so a walk `.test` asserts it with its `load_` keys (`tests/SyntaxCheckRefusalAtLoad`). A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. A failure that the library raises with `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss`, `fail`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a top-level initializer that throws it directly, not from a `do` block, with `load_exception_contains=FailCalled`. Tests: `tests/TypecaseUndefinedArmWalk.test`, `tests/SyntaxCheckRefusalAtLoad.test`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1, item 8; `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-07 06:16Z · rewritten · from `explorations/compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung L closes row 1160 (cites [S9])

Report sections that the entry cites: [S10] `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; [S9] `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why".

## F-396, changed

- Size: at the base 3334 characters; at the landing 3398 characters; now 3398 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). Against the one library the compiled path still departs from walk, each at a row: `println` of a number or a boolean (R-1098, a gap of the compiled call, whose repair P-182 gives); a reduction over a zip of two lists (R-1137), and `=` of two empty lists, which the rung's skeptic saw die in the same closure (R-1137); a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced, and its `copy` (R-1138); a failing `assert` with a message (R-1140); a string subscripted by a range open at its right end, as `s[2:]` (R-1149); an array literal of radix-point numerals bound at a declared `RR64` array type, which the checker refuses (R-1151). A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995). Before `main` had its selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; the rehearsal's walls: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). Against the one library the compiled path still departs from walk, each at a row: `println` of a number or a boolean (R-1098, a gap of the compiled call, whose repair P-182 gives); a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, whose varargs array holds no `map` at `Generator`'s schema (R-1140); an array literal of radix-point numerals bound at a declared `RR64` array type, which the checker refuses (R-1151). A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995). Before `main` had its selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why", for a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which now run; the rehearsal's walls: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-07 06:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why" · by climb batch 38 gather: rung G closes rows 1137, 1138 and 1149 and traces row 1140 (cites [S2])

Report sections that the entry cites: [S11] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; [S2] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; [S12] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-405, changed

- Size: at the base 2340 characters; at the landing 2729 characters; now 2729 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-405 **Walk runs the generic dotted methods of one name that a trait or an object declares together, each as its instance at symbolic static arguments.** An object takes each generic method of a name, alone or beside others of the name, with one symbolic instantiation for each name and, per static parameter, kind and bounds, with the method's own static parameters in the bounds compared by position, not by name (`interpreter/evaluator/values/Constructor.java`, `genericKey`): so an object's redeclaration of a trait's generic method at the same bounds under other names hides it, and two that differ in their bounds are overloads, except bounds that differ only in the api of a type of one simple name (R-1134). At load walk reads two such instances on their declared domains where one lies inside the other; a set of them whose overlap only a third covers is refused (R-1133), and so is, when an extending object's first instance is made, a nested pair of a generic trait's generic functional methods (R-780). An object that inherits two such methods of one name from two traits, neither more specific, with no declaration at their meet, loads and runs, where the Meet Rule refuses the set (R-1139). A call that writes no static argument infers them and dispatches among the instances, the inner declared domain first; a call that writes static arguments instantiates each generic method whose static parameters, by their number and kinds, take them, and chooses among those instances by the call's arguments, as a call of a top-level generic function does. A call on a receiver assumed at the trait stops (R-1126). Where a plain method shares the name with a generic one, a call that writes static arguments stops (R-744); of two generic functional methods of one name and one number of parameters, the second is never chosen (R-1123). Tests: `tests/GenericMethodOverloadArity.fss`, `GenericMethodOverloadSetWalk.fss`, `GenericOverloadStaticArgKindsWalk.fss`, `GenericMethodBoundsDifferWalk.fss`; `XXXGenericMethodBoundsInheritedNoMeetWalk.fss` asserts the refusal of R-1139's set at load, which walk misses. Detail: `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why" and "Programs run old against new"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why".

Now:

- F-405 **Walk runs the generic dotted methods of one name that a trait or an object declares together, each as its instance at symbolic static arguments.** An object takes each generic method of a name, alone or beside others of the name, with one symbolic instantiation for each name and, per static parameter, kind and bounds, with the method's own static parameters in the bounds compared by position, not by name, and each name written with its api (`interpreter/evaluator/values/Constructor.java`, `genericKey`): so an object's redeclaration of a trait's generic method at the same bounds under other names hides it, and two that differ in their bounds, also bounds that name types of one simple name from two components, are overloads. The symbolic instantiation is made in the object's environment, where a bound that names an api that the object's component does not import is no name (R-1272). At load walk reads two such instances on their declared domains, each with the type that declares it as its receiver, by the three rules (F-435): an object that inherits two such methods of one name from two traits, neither more specific, with no declaration at their meet, is refused at load, 'fails the Meet Rule'; two of one key, the same bounds and the same parameter types share one instance, the second dropped (R-1268); a generic object's set is checked at its first instance, and a generic trait's in no object is not checked (R-1269); two of one key whose overlap a third covers are refused (R-1270). A call that writes no static argument infers them and dispatches among the instances, the inner declared domain first, read without the receiver, so that where the two declared parameter types are equal the inherited one can run before the object's (R-1271); a call that writes static arguments instantiates each generic method whose static parameters, by their number and kinds, take them, and chooses among those instances by the call's arguments, as a call of a top-level generic function does. A call on a receiver assumed at the trait stops (R-1126). Where a plain method shares the name with a generic one, a call that writes static arguments stops (R-744). Tests: `tests/GenericMethodOverloadArity.fss`, `GenericMethodOverloadSetWalk.fss`, `GenericOverloadStaticArgKindsWalk.fss`, `GenericMethodBoundsDifferWalk.fss`, `GenericMethodBoundSameNameWalk.fss`, `GenericFunctionalMethodsExcludingWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why" and "Programs run old against new"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · rewritten · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung W closes rows 1134, 1133, 780, 1139 and 1123; its skeptic's rows 1270, 1271 and 1272 (cites [S1])

Report sections that the entry cites: [S13] `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why"; [S14] `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; [S1] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why".

## F-408, changed

- Size: at the base 1998 characters; at the landing 2318 characters; now 2318 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-408 **The compiled checker chooses among a call's declarations, coerced or not, by their signatures as declared, and takes them in the order of their places.** It builds P-45, the choice by declared parameter types, and P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives. The candidates are in the order of their declarations' places, file then line then column. Where that order decides a call, the tree departs from P-181, which asks a rule of the language or a static error (R-1136, R-1143, R-1145). Of a tie's candidates, a declaration met twice counts once, and the one more specific than every other on its declared arrow decides. P-60's tie is typed by its intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters. Any other tie is 'Ambiguous call ...', save a tie that the overloading check reports instead: among the declarations of the unit, the component being checked, or among duplicates. A tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, is kept by place with no error (R-1136). A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). The code generator casts `self` where the chosen declaration takes a listed type (F-377). So a call's choice and type no longer follow the JVM's identity hashes, and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`; the refused coerced tie, `XXXInferAmbiguousCoercion`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

Now:

- F-408 **The compiled checker chooses among a call's declarations, coerced or not, by their signatures as declared, and takes them in the order of their places.** It builds P-45, the choice by declared parameter types, and P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives. The candidates are in the order of their declarations' places, file then line then column. Where that order decides which body a compiled call runs across components, the tree departs from P-181 (R-1143). Of a tie's candidates, a declaration met twice counts once, and the one more specific than every other on its declared arrow decides. P-60's tie is typed by its intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. Any other tie is 'Ambiguous call ...', among the unit's own declarations as among imported ones, save a tie among duplicates, which the overloading check reports instead, and a tie that an override decides: the declaration that another of the tie overrides gives way. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). The code generator casts `self` where the chosen declaration takes a listed type (F-377). So a call's choice and type no longer follow the JVM's identity hashes, nor does a value's coercion into a type, which the coercions' places and the cover choose, else 'Ambiguous coercion'; and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieNoValueAmbiguous`; the refused coerced tie, `XXXInferAmbiguousCoercion`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; climb batch 38's ties, `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-07 06:09Z · rewritten · from `explorations/compile-ladder/rung-checker-ties-imports/record.md`, "For FACTS" · by climb batch 38 gather: rung K closes rows 1136, 1145 and 1144; its skeptic's fix c397e67ba makes the tie at excluding types an ambiguous call (cites [S15])
- Written by the gather: 2026-12-07 06:29Z · noted · correcting the block of 2026-12-07 06:09Z · from `explorations/compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why" · by climb batch 38 gather: that block names rung K's record.md, which the gather folded and did not land (it stays on wip/rung-checker-ties-imports); the words come from REPORT.md, "What changed and why", and SKEPTIC.md, "The fixes" (cites [S16])

Report sections that the entry cites: [S17] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; [S16] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why".

## F-429, changed

- Size: at the base 1810 characters; at the landing 2391 characters; now 2391 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-429 **An import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's, on both paths.** That one set is the one that P-181 asks: every visible declaration of the name. In the compiled checker, an on-demand import adds an api's declarations once, and leaves out a name that its `except` clause lists. The check still reads an on-demand api's declaration of a name that the unit imports by name from another api (R-813), and an `except` that lists an infix operator leaves it imported on both paths (R-814). Under walk, the overloads of one name that two imported apis declare are checked as one family, and two imported declarations of one signature load, walk running one of the two bodies by no rule (R-1147). An import alias binds nothing on either path (R-1181), so it does not separate two imported families. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. That run was on a filled cache; on an empty one walk refuses the program at load, at AplCore's `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (R-342). No gated program and no line of microGPT imports `AplCore`. The compiled claims are gated by `compiler_tests/OperatorPrefixInfixImport` and `ImportExceptOverload`; the walk claims are observed, with no test. Detail: `compile-ladder/rung-symbolic-check/REPORT.md` sections 1 and 3; `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; `apl/mg/NOTES-swap.md`, "Departures, each with its evidence", item 6.

Now:

- F-429 **An import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's, on both paths.** That one set is the one that P-181 asks: every visible declaration of the name. In the compiled checker, an on-demand import adds an api's declarations once, and leaves out a name that its `except` clause lists. The compiled overloading check judges as one set a name that two or more apis bring on demand alone, so two declarations of one signature are refused as duplicates, as by name, and a set that breaks the Meet Rule is refused; and it judges a unit's own declarations against the implicit library's by the No Duplicates Rule. The check still reads an on-demand api's declaration of a name that the unit imports by name from another api (R-813), and an `except` that lists an infix operator leaves it imported on both paths (R-814). Under walk, the overloads of one name that two imported apis declare are checked as one family, save the Meet Rule across two on-demand imports, which walk misses, running one body (R-1267); two imported declarations of one signature load, walk running one of the two bodies by no rule (R-1147). An import alias binds nothing on either path (R-1181), so it does not separate two imported families. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. That run was on a filled cache; on an empty one walk refuses the program at load, at AplCore's `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (R-342). No gated program and no line of microGPT imports `AplCore`. The compiled claims are gated by `compiler_tests/OperatorPrefixInfixImport`, `ImportExceptOverload`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet` and `XXXOwnOperatorAtLibraryTypes`; the walk claims are observed, with no test. Detail: `compile-ladder/rung-symbolic-check/REPORT.md` sections 1 and 3; `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; `apl/mg/NOTES-swap.md`, "Departures, each with its evidence", item 6; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-07 06:09Z · rewritten · from `explorations/compile-ladder/rung-checker-ties-imports/record.md`, "For FACTS" · by climb batch 38 gather: rung K closes rows 1142 and 1150; its skeptic's test XXXOnDemandImportsMeet and row 1267 (cites [S15])
- Written by the gather: 2026-12-07 06:29Z · noted · correcting the block of 2026-12-07 06:09Z · from `explorations/compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why" · by climb batch 38 gather: that block names rung K's record.md, which the gather folded and did not land (it stays on wip/rung-checker-ties-imports); the words come from REPORT.md, "What changed and why", and SKEPTIC.md, "The fixes" (cites [S16])

Report sections that the entry cites: [S18] `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; [S19] `apl/mg/NOTES-swap.md`, "Departures, each with its evidence"; [S16] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why".

## F-434, added

- Size: at the base none; at the landing 2869 characters; now 2869 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-434 **The compiled checker refuses a call that no rule decides, among a unit's own declarations as through an api, and its overloading check reads a name from on-demand imports alone and from the implicitly imported library.** Of a call's most specific candidates, the one that the declared signatures order above every other decides; else P-60's tie, a tie among duplicates or among arrows without a declaration keeps the first by place; else a tie that an override decides (`override`, from a type below, `self` at one position; read without `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs); else 'Ambiguous call'. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses a set, its refusal is reported in place of the call's error, in either order of the declarations, since `compiler/StaticChecker.java` holds the call's error until the check has run. A tie whose declarations' parameter types exclude each other is no P-60 tie, and is 'Ambiguous call' too. The type that judges an attempt against the call's context is the decided declaration's. Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The overloading check judges as one set, by every rule, a name that two or more apis bring on demand alone, and each of the unit's own declarations against the implicit library's by the No Duplicates Rule only. Limits: the Meet and Return Type Rules against the library (R-918); a numeral at a generic trait's `self` (R-579); the compiled dispatch across components (R-1143); walk loads two on-demand imports that break the Meet Rule (R-1267); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the check would say of its set (R-1286). A component's own `opr`, function or `assert` at a library declaration's exact parameter types no longer compiles: name it otherwise. Tests: `compiler_tests/XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet`, `XXXOwnOperatorAtLibraryTypes`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`. Detail: `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held tie, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-07 06:09Z · added · from `explorations/compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why" · by climb batch 38 gather: rung K, rows 1136, 1145, 1144, 1142 and 1150, with its skeptic's fix c397e67ba (cites [S16])
- Written by climb batch 38 review: 2026-12-07 07:43Z · rewritten · from `explorations/compile-ladder/climb-batch-38/RECORD.md`, "The review's corrections" · by climb batch 38 review: its limits name R-1285, the set refusal that a tied call masks (cites [S20])
- Written by climb batch 38 review repair: 2026-12-07 08:28Z · rewritten · from `explorations/compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why" · by climb batch 38 review repair: the ruling's step 7(b): R-1285's limit dropped, the held tie stated, R-1286 and the two new tests added (cites [S21])

Report sections that the entry cites: [S16] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; [S22] `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes"; [S21] `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why".

## F-435, added

- Size: at the base none; at the landing 2005 characters; now 2005 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-435 **Walk's load check reads two generic dotted methods of an object on their declared domains, each with its receiver, by the No Duplicates, Return Type and Meet Rules.** Walk, `OverloadedFunction.methodPairValid` with `genericMeetCovered` and `methodMeetCovered` (`interpreter/evaluator/values/OverloadedFunction.java`): each symbolic instance is read with the type that declares it as its receiver, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); a pair one inside the other is read by the No Duplicates and Return Type Rules, and a pair neither inside the other is valid where a method whose receiver is below both holds their overlap, else refused, 'fails the Meet Rule'. A generic functional method that an object holds is inferred without `self` (`GenericMethod.getParams`), so a nested pair of a generic trait's generic functional methods is read on its declared domains in an extending object, which dispatches among them. Limits: a plain method, or a generic beside a plain one, is compared without the receiver (R-444); two of one key and one domain share one instance, the second dropped (R-1268); a generic object is checked at its first instance, and a generic trait in no object is not checked (R-1269); two of one key whose overlap a third covers are refused (R-1270); a call does not read the receivers where two declared parameter types are equal (R-1271). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Tests: `tests/GenericMethodBoundsInheritedNoMeetWalk`, `GenericMethodBoundsMeetWalk`, `GenericMethodObjectWiderBoundNoMeetWalk`, `GenericTraitFunctionalMethodsNestedWalk`, `GenericFunctionalMethodsExcludingWalk`, `GenericMethodBoundSameNameWalk`. Detail: `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; R-1270 and R-1271, `compile-ladder/rung-walk-generic-method-load/SKEPTIC.md`, "Defects my programs measured".

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · added · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung W, rows 780, 1139, 1133, 1134 and 1123 (cites [S1])

Report sections that the entry cites: [S1] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; [S23] `compile-ladder/rung-walk-generic-method-load/SKEPTIC.md`, "Defects my programs measured".

## F-436, added

- Size: at the base none; at the landing 1781 characters; now 1781 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-436 **The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows, and a generic method's body holds `self` at its declaring type.** Compiled path, either library (`compiler/codegen/CodeGen.java`: `generateForwardingFor`, `narrowingBridges`, `GenericMethodBodyMakerFnDecl`). Limits: the object pass (`narrowingBridges`) leaves out generic methods, whose finders an inherited schema lacks (R-1170, and R-1140's varargs `map`), functional methods, payload number objects and pairs whose types name a static parameter; the bridge to an override that the object inherits through a supertrait other than its first names the override at the overridden declaration's instance (R-1281). Applying the inherited declaration's instance to the narrowing declaration's types was R-1138's defect, and writing narrowing bridges only beside `toConsider`, which misses a declaration that another covers and one inherited from a supertrait other than the first, R-1149's. Tests: `compiler_tests/NarrowingBridgeTargetParameterName.test`, `OwnDeclarationBridgeParameterName.test`, `NarrowingBridgeInheritedNotFirst.test`, `GenericMethodClosureSelfThroughTrait.test`, `one_library_tests/OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; the override and tuple-joining bridges, `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings", item 1, and "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-07 06:14Z · added · from `explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why" · by climb batch 38 gather: rung G, rows 1138, 1137 and 1149, with its skeptic's fix 9734b39b9 (cites [S2])
- Written by climb batch 38 review: 2026-12-07 07:09Z · rewritten · from `explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Fixes and corrections" · by climb batch 38 review: the missing finder of a generic method is R-1170's, R-1140 a case of it, as the skeptic's 8bc13cb46 put R-1140's line (cites [S24])

Report sections that the entry cites: [S2] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; [S25] `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings".

## F-437, added

- Size: at the base none; at the landing 1622 characters; now 1622 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-437 **The front end that both paths share reads a coercion's modifier `widens` and the `where` constraint `T widens or coerces U`; the compiled checker accepts both, and the code generator refuses the modifier.** The syntax check gives a coercion `Modifiers.Widens` beside the method modifiers (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:301`), and the grammar tries the longer constraint first (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162`). The syntax check refuses the constraint in a coercion without the modifier, 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' (`SyntaxChecker.java:334-339`), as `Specification/basic/conversions-coercions.tex:278-279` asks. Walk runs both programs; it and the checker give the modifier and the constraint no meaning of their own (the checker read in the code: no typechecker file names `WhereCoerces`; no run shows it), and automatic widening is among the features not yet supported (`Specification/fortress/preamble.tex:77`). The code generator's refusal is R-1255, so a widening coercion is no compiled test's case until it is fixed: assert the front end with a `typecheck` test. Tests: `parser_tests/WideningCoercionModifier`, `parser_tests/WhereWidensOrCoerces`, `parser_tests/XXXWhereWidensOrCoercesWithoutWidens`, `compiler_tests/XXXWideningCoercionCompiled`. Detail: `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why"; the refusal without `widens`, `compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-07 06:16Z · added · from `explorations/compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: rung L, rows 1254 and 1255, with its skeptic's fix a6d3751f6 (cites [S9])

Report sections that the entry cites: [S9] `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why"; [S26] `compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

## P-45, changed

- Size: at the base 1953 characters; at the landing 1858 characters; now 1858 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-45 **Overloaded declarations may differ in their static parameters.** The specification drops its sentence that forbids this, and keeps it as superseded text. It states instead the overloading model of the type group's 2011 paper (`Papers/Types/`), which the compiled checker already used. The checker keeps the paper's three rules: No Duplicates, Meet and Return Type. It checks the Return Type Rule over every instance of a generic declaration that the argument types allow, not over one guessed instance. One rule of the old sentence survives: if one generic declaration is more specific than another, their static parameters must line up position by position, as Java's rule for overriding a generic method requires. The compiled checker tests it only where the two declarations have as many static parameters of their own (F-75). Walk chooses among overloads by the parameter types that each declaration declares, not by the order in which they are written. At load, walk judges each pair of two generic declarations by the checker's rules on their declared parameter types. It does not refuse a pair only because none of their parameter types exclude, as when one declaration is more specific than the other. Walk and the checker must accept the same pairs. The library repairs, by declarations of its own, the overload sets that the checker refused, and no line of microGPT's two programs changes. Where walk or the checker still judges a pair against these rules: walk compares two functional methods of a generic trait or object on the instance that a call makes (F-26); both paths refuse the paper's own valid example (R-539); walk refuses two generic functional methods of a trait without static parameters whose declared domains lie one inside the other, and stops at an extending object's first instance on such a pair in a generic trait (R-779 and R-780); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788).

Now:

- P-45 **Overloaded declarations may differ in their static parameters.** The specification drops its sentence that forbids this, and keeps it as superseded text. It states instead the overloading model of the type group's 2011 paper (`Papers/Types/`), which the compiled checker already used. The checker keeps the paper's three rules: No Duplicates, Meet and Return Type. It checks the Return Type Rule over every instance of a generic declaration that the argument types allow, not over one guessed instance. One rule of the old sentence survives: if one generic declaration is more specific than another, their static parameters must line up position by position, as Java's rule for overriding a generic method requires. The compiled checker tests it only where the two declarations have as many static parameters of their own (F-75). Walk chooses among overloads by the parameter types that each declaration declares, not by the order in which they are written. At load, walk judges each pair of two generic declarations by the checker's rules on their declared parameter types. It does not refuse a pair only because none of their parameter types exclude, as when one declaration is more specific than the other. Walk and the checker must accept the same pairs. The library repairs, by declarations of its own, the overload sets that the checker refused, and no line of microGPT's two programs changes. Where walk or the checker still judges a pair against these rules: walk compares two functional methods of a generic trait or object on the instance that a call makes (F-26); both paths refuse the paper's own valid example (R-539); walk refuses two generic functional methods of a trait without static parameters whose declared domains lie one inside the other (R-779); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788).

History blocks of the range:

- Written by the gather: 2026-12-07 06:12Z · rewritten · from `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why" · by climb batch 38 gather: its list of the pairs walk still judges against the rules: row 780 closed by rung W (cites [S1])

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:25-37, 5718 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[
~~~~

## [S2] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:11-20, 5597 bytes, cut at 2500.

~~~~
## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the
~~~~

## [S3] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The stages (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The stages (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:99-108, 2372 bytes.

~~~~
## The stages (a point to report)

Both ran once on f3439cf7ce, after its build; no code changed after.

- The count, `explorations/coordinator/tools/checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`: `diff` against `explorations/compile-ladder/climb-batch-34/gate/checker-count.txt` prints nothing; '#crash none'.
- The distance, `explorations/coordinator/tools/distance/run.sh ...`: `compare.sh` against `explorations/compile-ladder/climb-batch-34/gate/distance.txt` prints 'DISTANCE SAME   0'; the tables differ only in their `#seconds` (206 against 200) and `#machine` lines; `dist-post/errors.tsv` holds no site, as `explorations/compile-ladder/gate/distance-sites.tsv` holds none: no site moved. The stage checks, and the edit's tables enter the compile's descriptors only under the selection, which the stage does not set.

The planner's measure (`plan-25/probes/codegen.sh`, as `plan-31/probes/planner/codegen-measure.sh` runs it) on a scratch worktree seeded at f3439cf7ce and built, with `FORTRESS_LIBRARY=one` exported, since the edit's rows stand only under the selection: without the planner's patch, 'refused declarations 0 | emitted (OK lines) 754 | component failures 0', 'rc=0 seconds=218'. With it: `git apply --check measure-hacks.patch` fails on `NamingCzar.java`, `FortressMethodAdapter.java` and `Naming.java`, whose hunks are this rung's pieces; with its one hunk that applies, the trait table's search (`TraitTable.scala`), the same, 0 refused, 754 emitted, 'rc=0 seconds=217'. The planner's before, with the patch on 285efad802: 0 and 754 (`plan-34/probes/measure-285efad802.txt`).

The ladder subset: the two files whose baseline first error names what the change touches, the rendering of an uncaught exception by `FException` and `FValue.asString`: `tests/XXXcaseTest.fss` and `tests/XXXtypecaseTest.fss` (`baseline-2026-09-19/ladder.tsv:158`, `:190`), neither in the gate's 85. After the edit, `XXXcaseTest` reaches the run with the baseline's first error, 'FortressException: class fortress.CompilerLibrary$MatchFailure with string Match failure'; `XXXtypecaseTest` stops at the type check, 'The typecase clause, String, is unreachable.', where the baseline ran it; the base's code refuses it alike (`old-fortress.sh ... compile XXXtypecaseTest.fss`), so the move is not this change's (R-1081's refusal, landed before).
~~~~

## [S4] explorations/compile-ladder/plan-31/PROBES.md, "3. The measure: the declarations of the fourteen components that the code generator refuses"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/PROBES.md#3. The measure: the declarations of the fourteen components that the code generator refuses'`

explorations/compile-ladder/plan-31/PROBES.md:38-63, 1942 bytes.

~~~~
## 3. The measure: the declarations of the fourteen components that the code generator refuses

Two runs of F-34's probe, `compile-ladder/plan-25/probes/codegen.sh`, in the planner's worktree.

On the tree unchanged, 133 s:

    refused declarations 11 | emitted (OK lines) 185 | component failures 0     kinds 6
    FortressLibrary, FortressBuiltin and FlatString are refused whole at R-874 and are not in the table

The rehearsal's way, by `probes/planner/codegen-measure.sh`, which applies `measure-hacks.patch` (the rehearsal's naming tables and converters, its trait-table search) and sets `NN32`'s two getters, builds, and runs the same probe, 159 s:

    refused declarations 24 | emitted (OK lines) 745 | component failures 0
      FortressLibrary 12, List 4, String 4, CovariantCollection 1, OneShotFlag 1, FlatString 1, Stream 1
    kinds 8
      7  Can't compile VarArgs yet  [String 3, FortressLibrary 2, List 1, FlatString 1]
      4  Can't compile Label  [FortressLibrary 3, String 1]
      4  <X> is not in the kind env  [List 2, FortressLibrary 1, CovariantCollection 1]
      4  Error trying to close method scope  [FortressLibrary 4]
      2  java.util.zip.ZipException: duplicate entry: <closure class>  [FortressLibrary 1, List 1]
      1  ClassCastException: IntersectionType to NamedType  [FortressLibrary 1]
      1  OptionUnwrapException at edu.rice.cs.plt.tuple.Null.unwrap:58  [Stream 1]
      1  Can't compile AtomicExpr  [OneShotFlag 1]

It is the rehearsal's 24 in 8 kinds. The rehearsal emitted 749: its scratch library held six more declarations, the carrier objects of its hack 4, which this measure does not apply. The script edits and builds the worktree that it is given, so it takes a scratch worktree.

The count sees a declaration at its first wall. It does not see R-990's methods (244 in 27 classes by the rehearsal), R-991's casts or R-992 and R-732: those classes are emitted and fail when they load.
~~~~

## [S5] .claude/skills/coordinator/references/batch.md, "The checker count and the distance"

`facts-extract.sh 'doc:.claude/skills/coordinator/references/batch.md#The checker count and the distance'`

.claude/skills/coordinator/references/batch.md:58-65, 711 bytes.

~~~~
## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither turns the gate red.

- If a rung's test is the checker count or the distance, it takes the last landed gate's tables as its starting values.
- If every file that a rung changes lies outside what the two measures read, the rung runs neither and lists those files (`STAGE_BLIND`). Its skeptic checks the list against the branch's diff.
- The review after the batch ties every new or risen row of the count's table to a named rung edit.
- The post-batch review lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.
~~~~

## [S6] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "8. Sentences of the specification made false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#8. Sentences of the specification made false'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:143-150, 2179 bytes.

~~~~
## 8. Sentences of the specification made false

The grep `grep -rn '~780\|~1139\|~1133\|~1134' Specification --include=*.tex` printed on the base `Specification/appendices/changes.tex:3162`, `:3165`, `:3167` and `:6590`; none for 1139. Edited (1e977f748):

- `changes.tex:3158-3167`, before: "Of two generic functional methods one of whose declared domains lies inside the other's, it refuses at load the pair that a trait or object without static parameters declares, as failing the Meet Rule, where it loads the same two functions (row~779), and it refuses the pair that a trait with static parameters declares when an object that extends the trait is first made, finding no pair of their parameter types that exclude each other (row~780). Of generic dotted methods of one name that differ only in their bounds, it refuses at load a set in which neither of two declared domains lies inside the other's and a third declaration holds their overlap (row~1133), and it reads two whose bounds name a type of the object's component and an api's type of the same simple name as one declaration and its redeclaration (row~1134)." After: "Of two generic functional methods one of whose declared domains lies inside the other's, it refuses at load the pair that a trait or object without static parameters declares, as failing the Meet Rule, where it loads the same two functions (row~779)."
- `changes.tex:6590`, before: "departs on two generic functional methods of one type (rows~779 and~780)." After: "departs on two generic functional methods of one type (row~779)."

Made false and not edited, outside the section's lines (`:3158-3167` and `:6590`), for the gather: `Specification/appendices/changes.tex:3168-3171` on the base (`:3161-3164` on the branch), "Of two generic functional methods of one name and number of parameters in an object whose parameter types exclude each other at a parameter whose type holds no static parameter, it never chooses the one declared second, so that a call that only that one fits fails, finding no matching overload (row~1123)." R-1123 is fixed (section 6). The entry's effect names no row for R-1268 or R-1269, whose numbers the gather gives.
~~~~

## [S7] Specification/advanced/overloading.tex, "Principles of Overloading"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Principles of Overloading'`

Specification/advanced/overloading.tex:34-180, 7789 bytes, cut at 2500.

~~~~
\section{Principles of Overloading}
\seclabel{principles-overloading}

Fortress allows multiple functional declarations of the same name to
be declared in a single scope.  However, recall from \chapref{names}
the following shadowing rules:
\begin{itemize}
\item
dotted method declarations shadow top-level function declarations with
the same name, and
\item
dotted method declarations provided by a trait or object declaration
or object expression
shadow functional method declarations with the same name that are
provided by a different trait or object declaration
or object expression.
\end{itemize}
Also, note that a trait or object declaration
or object expression must not have a
functional method declaration and a dotted method declaration with the
same name, either directly or by inheritance.
Therefore, top-level functions can overload
with other top-level functions and functional methods, dotted methods with
other dotted methods, and functional methods with other functional methods
and top-level functions.

Overloading functional declarations allows the benefits of polymorphic
declarations.  However, with these benefits comes the potential for
ambiguous calls at run time.  Fortress provides overloading rules for the
\emph{declarations} of functionals to eliminate the \emph{possibility}
of ambiguous calls at run time, whether or not these calls actually
appear in the program.

For each functional application expression, it should be a static error
if there does not exist a statically most applicable declaration for
that expression.
Furthermore, these rules are checked statically.
In fact, the overloading rules
in Fortress allow the compiler to identify the
statically most specific declaration for a particular call.  Therefore
an implementation strategy may be used in which the statically most
specific declaration is identified statically, and the runtime
dispatch mechanism need only consider dispatching among that
declaration plus declarations that are more specific than that
declaration (proof of this is given in \secref{proof-overloading-resolution}).
One case is an exception.
Where the static type of a call's argument stands between a trait with a
\KWD{comprises} clause and its listed types, several declarations applicable to
the static call may each have no other applicable declaration more specific
than them (\secref{more-specific-rule}).
Such a call is not a static error: it dispatches to a declaration no less
specific than each of them, and where they
~~~~

## [S8] explorations/reviews/batch-37b-review.md, "The practice's measures, the last five runs"

`facts-extract.sh 'doc:explorations/reviews/batch-37b-review.md#The practice's measures, the last five runs'`

explorations/reviews/batch-37b-review.md:315-335, 1481 bytes.

~~~~
### The practice's measures, the last five runs

(B35 run 2; B36 run 1; B36 run 2; B37 run 1; B37 run 2.) The figures before B37 run 2 are `reviews/batch-37-review.md`'s, Part 2.
- Written: 3.94M; 5.35M; 2.62M; 3.00M; 3.14M.
- The tier: Opus each.
- Launches lost to restarts or the disk: 0; 0; 0; 0; 2 killed by a process stop, relaunched.
- Per landed rung: 1.31M; 1.34M; 0.66M; 0.75M; 0.79M.
- Rows closed against rows opened: 7 against 10; 14 against 8; 6 against 3; 26 against 6; 26 against 7.
- Written per row closed: 0.56M; 0.38M; 0.44M; 0.12M; 0.12M.
- First calls: 0.63M, 7 cold; 0.87M, 9 cold; 0.68M, 7 cold; 0.72M, 7 cold; 0.85M, 8 cold.
- Cache refills: 1, 398K; 0; 1, 144K; 0; 0.
- Refusal cycles: 0; 0; 0; 0; 1 rung (N), 91K.
- Rulings and repairs on the merged tree: 0; 0.36M, no second gate; 0; 0; 0.
- Skeptic fix commits (defects of the change): 12 (2); 15 (1); 7 (1); 10 (2); 6 (2).
- Distance: 0 each time.
- Count stage at the gate: about 69 s; about 66 s; about 140 s, beside step 7; about 105 s, alone; about 110 s, alone.
- Distance stage at the gate: 130 s; 117 s; 188 s; 196 s; 199 s.
- Skill's load: about 15 %; about 15 %; about 18 %; about 18 %; about 18 % (`skill.py`, about 564K; `revival-changes.md` read by 12 of 16 launches).
- Briefing, estimated: 1.4 %; 2.2 %; 2.1 %; 3.1 %; 4.1 %.
- The statement of the expected failure in the call that first runs a test: 3 of 3; 4 of 4; 4 of 4; 4 of 4; 4 of 4.
- microGPT quick pair: 7 of 7 both, each time.
~~~~

## [S9] explorations/compile-ladder/rung-library-apis-front-end/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-apis-front-end/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-apis-front-end/REPORT.md:21-29, 3470 bytes, cut at 2500.

~~~~
## 1. What changed and why

1. **R-1159.** `Library/PureList.fsi:69-70`, trait `List`: `abstract opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]`, the component's headers (`Library/PureList.fss:67-68`); the first is `abstract` because the component gives it no body (the library's api rule; `Library/List.fsi:98`). A pure list's range subscript, strided or not, now checks as a `List[\E\]` under the one library. Its open-range subscript `l[#]` does not (section 7, R-1159's new line).
2. **R-1167.** `Library/FortressLibrary.fsi:1028`, trait `Condition`: `getDefault(e:E): E`, the component's header (`Library/FortressLibrary.fss:1741`), without `abstract`, since the component gives it a body.
3. **R-1168.** `Library/QuickCheck.fsi:112` and `Library/QuickCheck.fss:134`, trait `GenGenerator[\E,T extends Generator[\E\]\]`: `generate(c:TestContext): T`, the type of the inherited `Gen[\T\]`'s `abstract generate(c:TestContext): T` (`QuickCheck.fsi:91`); the body already answers `fromGenerator ...`, a `T`. The five Return Type Rule errors at `QuickCheck.fsi:112` go; a program that imports QuickCheck still stops at Random's api's ten errors, R-1233's.
4. **R-1255.** `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:258`, `:301-303`): `isCoercion` is computed first, and in a trait or object a coercion's modifiers are checked against `Modifiers.MethodMod.combine(Modifiers.Widens)`; every other method's against `MethodMod` as before. The compile then stops at the code generator (section 7, R-1255's new line).
5. **R-1254.** `WhereConstraint` (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162-165`): the alternative `a1:Type w widens w or w coerces w a2:Type` moved before `a1:Type w widens w a2:Type`, and the grammar comment above it (`:140-150`) in the same order. `ant compileAll` remade `parser/Fortress.java` and `parser/templateparser/TemplateParser.java` (93 lines changed each), committed with it. The template parser's `MayNewlineHeader.rats` `modify`s the parser's module, so it holds no copy of the rule.
6. **R-1160.** `FileTests.InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:882-885`): also counts a `FortressException` that holds static errors. The parse throws its errors, the syntax check's among them, as one `ProgramError(result.errors())` (`ProjectFortress/src/com/sun/fortress/repository/GraphRepository.java:832`), the only use of that 
~~~~

## [S10] explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md, "10. Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md#10. Decisions'`

explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md:159-172, 3649 bytes, cut at 2500.

~~~~
## 10. Decisions

1. **The refusal is in `TypeDisambiguator`, which both paths run.** Fork D1's default. Ways not taken: the checker only, which leaves walk's answer wrong (D1's way not taken); walk's `Evaluator.forTypecase`, walk only; the parser, which needs no mark (section 7).
2. **The exemption keeps exactly the names that a binding rewrite takes, the elements of a tuple of names; every other undefined name in an arm's type is refused, in an arrow type or a static argument too.** Ways not taken: refuse only the bare arm and keep the flag for every other name, which leaves `NoSuch -> ZZ32` failing only when run under walk and `Maybe[\NoSuch\]` compiled with no message (section 5); refuse the tuple's elements too, ending the team's binding form, which goes beyond D1's text, which names "a typecase arm whose name binds no type variable" and the bare arm of R-959, while rung C's judge names two binding forms (`rung-checker-overloading/JUDGE.md`, section 2, point 2) and a gated team test uses the tuple form (`AfterTypeChecking.test:16`). Left to the curator.
3. **The set of spared names is kept by identity, from the arm before it is resolved, with nested tuples.** Way not taken: a boolean flag over the tuple arm, which would spare a name inside an element's arrow type that no rewrite takes. `typeToPatternBinding` (`TypeDisambiguator.java:216-238`) recurs on nested tuples and binds only their `VarType` elements, as the set does.
4. **The bare-name binder rewrite is removed.** Way not taken: keep it; after the refusal it is reached only with the error already reported.
5. **The team's `Compiled7.PatternMatching.b` is respelled `x: Any =>`.** Ways not taken: drop it from `AfterTypeChecking.test`, or make it an expected failure, each losing the check that a binder arm typechecks. The respelling is the clause the old rewrite built.
6. **The walk harness counts a static error of the phases as a refusal at load.** Ways not taken: keep the walk test `XXX`-named with no keys, the team's negative-test form (`tests/XXXLabelShadowing.fss`), which checks no message and is not the promotion the brief asks for; leave the plain test red. Evidence: before the change the harness read walk's refusal as ' Failed after load' over '    NoSuchTypeHere is undefined.' (section 1).
7. **The compiled sibling is named `XXXTypecaseUndefinedArmCompiled`, not the brief's `TypecaseUndefinedArmCompiled`.** The harness reds a plain-named compile test whose compile reports errors, whatever 
~~~~

## [S11] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:17-25, 4795 bytes, cut at 2500.

~~~~
## The design as built (a point to report)

- **The second set and how the class path chooses it.** `ProjectFortress/src-one` holds `FBoolean`, `FCharacter`, `FJavaString` (payload classes over `boolean`, `int`, `String`), `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaArrayStore`, `FJavaRR64ArrayStore` (each over the one library's trait, its Java value in a field), `FValue`, `MutableFValue` and `FException` (the first set's, `asString` typed at `FValue`), `LibraryNames`, and `fortress/FortressLibrary.java`, a stub of the four traits that those classes extend. `ant compileAll` compiles it into `ProjectFortress/build-one` after the first set, and whole again when the first set changed (`build.xml:853-872`); the stamp of the implementation and the sources' fingerprint cover both folders (`build.xml:402`, the two macros), and `ant clean` deletes it. `bin/fortress_classpath:27-39` puts `build-one` before `build` where `FORTRESS_LIBRARY=one`, so the compile, the run (`bin/run_classpath` builds on it) and `junit.sh` pick it; the onelibrary track's JVM takes it by `fastTrack`'s new attribute `classesFirst` (`build.xml:1236-1251`, `:1180`, `:1310`). At a run the jars come first (`bin/run_classpath`), so the stub's classes give way to `FortressLibrary`'s.
- **The payload table's rows** (`NamingCzar.java:637-655`): the prelude's seven as before, and `FortressLibrary`'s `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`, `FortressBuiltin`'s `NN32`, `RR32`, `Boolean` (payload `Z`), `Char` (`I`), and `FlatString`'s `FlatString` (`Ljava/lang/String;`). A lookup answers only a row of the library that the compile reads, FlatString counted as one of the one library's apis under the selection (`:661-675`).
- **The carried types' rows** (`NamingCzar.java:612-624`): under the selection only, since each row also enters the bare name: `FortressLibrary`'s five numbers, `JavaBufferedReader`, `JavaBufferedWriter`, `JavaArrayStore`, `JavaRR64ArrayStore`, `FortressBuiltin`'s `Char` and `FlatString`'s `FlatString` (`Boolean`, `NN32`, `RR32` are `fortLib`'s rows there). The run's copy is `runtimeSystem/Naming.java:307-322`, keyed by library. A carried parent of an `extends` clause is named by its interface (`NamingCzar.java:911`), for `FortressBuiltin`'s private objects below `JavaArrayStore` and `JavaBufferedReader`.
- **The names that the second set's LibraryNames gives** (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java`): `fortress.FortressBuiltin$NN32`, `
~~~~

## [S12] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/switch-rehearsal.md#2. The walls, in the order met'`

explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:22-161, 20737 bytes, cut at 2500.

~~~~
## 2. The walls, in the order met

Each wall has: what fails, its kind and count, the ledger row that holds it or "no row", the hack, and what a real repair needs.

### W1. No jar of the library exists (the run)

`fortress run Hello`:

    Exception in thread "main" java.lang.NoClassDefFoundError: fortress/FortressLibrary$String
    Caused by: java.io.IOException: Resource not found : fortress/FortressLibrary$String.class

Nothing compiles the library's components for a program: each must be compiled by name, as the library order does for the prelude today. Not a defect; the switch-over's library order is fourteen compiles (section 4) in place of five. No row; the plan's names line does not state the new library order.

### W2. The wrappers of the helper classes (R-874)

`fortress compile LibraryBuiltin/FortressBuiltin.fss`:

    java.lang.RuntimeException: Can't generate header for method floatToString with jvm desc =Ljava/lang/String; stripped = FortressLibrary$String

R-874 holds it, as PLAN's N5 says. It is not one table but the question of which run-time class carries each of the one library's built-in types on the compiled path. The record does not hold that design; PLAN names only `FlatString`'s carrier as unmeasured. What the hack had to decide (all of it `SWITCH HACK`):

- `NamingCzar`'s table of types that a hand-written class carries, and `Naming`'s copy of it for the run: `FortressLibrary`'s `ZZ32`, `ZZ64`, `RR64`, `NN64`, `ZZ`, `JavaBufferedReader`, `JavaBufferedWriter` to `FZZ32`, `FZZ64`, `FRR64`, `FNN64`, `FZZ`, `FJavaBufferedReader`, `FJavaBufferedWriter`; `FortressBuiltin`'s `Boolean`, `RR32`, `NN32`, `Char` to `FBoolean`, `FRR32`, `FNN32`, `FCharacter`; `FlatString`'s `FlatString` to `FJavaString`.
- The wrapper generator's converters (`FortressMethodAdapter`): a helper's Java `String` is read as the trait `String`, which no class carries (a `CatString` is a `String` too), so the wrapper takes the trait's interface and casts to `FJavaString`; a new converter. A helper's Java `Object` at `Any` had no converter either ('stripped = AnyType$Any', met at `arrayOps.get`); a second new converter.
- The array stores (met as its own failure, 'Can't generate header for method make with jvm desc =Lcom/sun/fortress/compiler/runtimeValues/FortressArrayStore; stripped = FortressLibrary$JavaArrayStore'): `FortressArrayStore` and `FortressRR64ArrayStore` are plain Java classes outside the Fortress hierarchy, so `JavaArrayStore` and `JavaRR64ArrayStore` 
~~~~

## [S13] explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:14-43, 5445 bytes, cut at 2500.

~~~~
## What changed and why

### R-1057: generic dotted methods of one name (fork L1)

The defect is wider than the row's claim. Any two generic dotted methods of one name that one trait or object declares together are lost, of one number of parameters as of two: `tk[\U\](y: U, z: ZZ32)` beside `tk[\U\](y: U, z: String)` in an object stops the same way on the base. The cause: walk binds the two in the declaration's members as one `OverloadedFunction`, which it never finishes, since finishing reads their parameter types without their static parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTraitEnvironment.java:126-151`, the team's comment "This blows up because the type is not instantiated"). An object's `Constructor` read only a finished set (`getOverloads()`, empty here) and only a lone `GenericMethod` as generic, so the name never reached the object's method environment, and every call failed in `DottedMethodApplication.make` (`:106`). A temporary print in `Constructor` (not kept) showed the member env's `tk` as an `OverloadedFunction` whose `getOverloads()` gave no overload.

- `values/Constructor.java`, `accumulateGenericMethods` (`:876-894`): it also takes each `GenericMethod` held in an `OverloadedFunction`, finished or not, and keys each by `genericKey` (`:896-906`), its name and its number of static parameters, so that one symbolic instantiation serves the methods of one key, an object's redeclaration of a trait's method among them.
- `values/Constructor.java`, `accumulateEnvMethods` (`:823-874`): it reads the overloads with those not yet finished (`getOverloadsAndPending`), and takes each `GenericMethod` among them as its instance at the key's symbolic static arguments, as it already did for a lone `GenericMethod`; the lone one now looks up its key the same way. The comment over `genericArgs` (`:203-207`) says so.
- `values/OverloadedFunction.java`, `getOverloadsAndPending` (`:2976-2987`), new, package-private: the overloads with those added and not yet checked.
- `values/DottedMethodApplication.java`, `typeApply` (`:150-171`) and `genericOverloadsAt` (`:173-201`), new: a call that writes static arguments to an `OverloadedMethod` all of whose overloads are a generic method's instance instantiates each generic method whose static parameters take them (`OverloadedFunction.compatible`) and chooses among the instances by the call's arguments, their number among them, through an `OverloadedMethod` of the instances; one instance 
~~~~

## [S14] explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md:12-20, 4367 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-1125 (fork G1).** An object instantiates each generic method of a name at symbolic static arguments, one instantiation per key (`Constructor.java:203-216`). The key held the name and the static parameters' kinds, so `tk[\U extends Number\](y: U)` and `tk[\U extends ZZ32\](y: U)` shared one instantiation, their instances one signature, and `putIfAbsent` kept the first met. `genericKey` (`Constructor.java:906-926`) now writes, for each static parameter, its kind and its bounds: each bound through `BoundWriter` (`:933-962`) as the classes and names of its nodes, nested, with every reference to one of the method's own static parameters written as its position, names without their apis, a bound of `Any` dropped, the bounds sorted. So `Generator`'s `map[\G\]` and `Indexed`'s `map[\R\]` still share a key, and an object's redeclaration at the same bound under another name still hides the trait's; two methods that differ in their bounds get instances of their own.

With two instances, walk's load check met a pair that its parameter-by-parameter check refuses: the first build of the key alone refused the test's `Nested` at load, 'tk[\U extends FortressLibrary.ZZ32\](y:U) ... and tk[\U extends FortressLibrary.Number\](y:U) ... have parameters with generic type, at least one pair of parameters must have excluding types' (section 2, the run after the first build). P-45 has walk judge two generic declarations by the checker's rules on their declared domains. So `validOnDeclaredDomains` (`OverloadedFunction.java:795-801`) reads a pair of two generic dotted methods' symbolic instances through the new `methodPairValid` (`:1126-1149`): the No Duplicates Rule where each declared domain lies inside the other, the Return Type Rule where one does, through `returnRuleAtEveryInstance`; a pair neither of whose domains lies inside the other is not read there and keeps the parameter-by-parameter check, as before. `methodInstanceHolding` (`:1156-1169`) finds the instance of a symbolic instance's generic method that holds a domain as `methodDeclaredBelow` does at a call (`:2864-2890`, the same inference from values that carry only types), and `symbolicStatics` (`:1176-1181`) gives `returnRuleAtEveryInstance` the static arguments of either kind of declaration. A call then chooses as rung L built it (`preferredDeclaration`, F-405): `Nested.tk(n)` for a `ZZ32` answers 3.

**R-1122 (fork G2).** `returnRuleAtEveryInstance` (`OverloadedFunction.java:1364-1378
~~~~

## [S15] explorations/compile-ladder/rung-checker-ties-imports/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 492 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-checker-ties-imports/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-checker-ties-imports/record.md
Not found (1): doc:explorati

## [S16] explorations/compile-ladder/rung-checker-ties-imports/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-ties-imports/REPORT.md:11-25, 4692 bytes, cut at 2500.

~~~~
## What changed and why

**R-1136, a tie among the unit's own declarations.** The head of a call's resolution kept the first candidate by place for a tie whose candidates were all the unit's own (`top.forall(ofThisUnit)`), leaving the tie to the overloading check, which accepts two generic declarations at excluding bounds. The clause and `ofThisUnit` go (f525b98dc); the clauses for P-60's tie (`tieType`), for a candidate without a declaration and for duplicates stay. Such a tie now reaches 'Ambiguous call', as through an api. `GenericTieInUnitFirstByPlace` became the refusal's test: `compiler_tests/GenericTieInUnitAmbiguous.fss` with two of its pairs and their `g`s, driven by `XXXGenericTieInUnitAmbiguous.test` (`compile_err_contains=Ambiguous call to function f1`), renamed with `git mv`.

The branch had also kept a tie that an override decides. ant testQuick on 2036c734d failed one test of 1902, `compiler_tests/XXXOverrideOverStaticParameterCompiled`: `g(B[\ZZ32\], 17)`, where the generic object `B[\T\]` overrides `A[\T\]`'s `g(self, other: T)` with `override g(self, other: Any)`, was refused 'Ambiguous call to function g ... (A[\T\], T)->String; (B[\T\], Any)->String.' instead of reaching its code-generator wall. The object does not inherit the overridden declaration (traits.tex, "Method Declarations"), so a rule decides the call. d8df33331 adds the clause: of a tie that the other clauses leave, a declaration that another of the tie overrides (the modifier `override`, a declaring type below, `self` at the same position, read from the candidate's index entry, or for a call of a functional method from the trait that its arrow's `self` names, by the declaration's span) gives way, and the one left decides (`Functionals.scala:1037-1092`, `:1279` at d8df33331). It applies only after every other clause, so no call that resolved before resolves otherwise.

**R-1145, the error reported.** `callType`, which judges an attempt's type against the call's context, took the first most specific candidate by place. With `f[\T\](x: T): T` written first, the attempt without the context kept `f[\T\]`'s `Box[\ZZ32\]`, the resolution then took the decided `f[\U\]`, and the binding failed, 'Right-hand side has type ZZ32', so the checker never reached the overloading check. `callType` now takes the decided declaration, by the same `decide` that the resolution reads (`Functionals.scala:1017-1034`, `:1094-1103` at d8df33331; 3de78a011): the attempt with the context keeps `f[\T\]`,
~~~~

## [S17] explorations/compile-ladder/rung-checker-most-specific/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-most-specific/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-most-specific/REPORT.md:14-28, 4479 bytes, cut at 2500.

~~~~
## What changed and why

1. **The signature (fork K1).** `FunctionalMethod.parameters()` (`FunctionalMethod.java:153-168`) reads a functional method's `self` parameter at its plain trait type wherever its declared type is a `TraitSelfType` that lists types: a trait whose `comprises` clause lists types, the prelude's `comprises T` spelling, and the self type from the F-bound as before. It copies the parameter list only where it changes a parameter. The bodies keep the meet: they are checked from the declaration's own AST (`ast()`), and the overloading check's exclusion test reads the own parameters through `selfTyped` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:556-577`), which now finds them different from `parameters()` in a `comprises` trait too. So `Ratio`'s `denominator(self)` is strictly more specific than `QQ`'s, and the instance comparison of the partial order decides the self ties with no special case: in the logged census below no self tie reaches the tie at all.
2. **The order (fork K4).** `candidatesOf` (`Functionals.scala:931-946`) takes each attempt's candidates in the order of their declarations' places, file then line then column. A candidate's place is its index entry's span, or, for a function's overloading, which has none, the span of the overloading's unambiguous name, which the declaration's span makes (`NodeFactory.java:468-472`). `PartialOrder` keeps the input order where neither candidate precedes, so the sort's head, the head of P-60's tie and the call the code generator writes from it are the program's in every run.
3. **The tie (forks K2, K3, K5).** In `resolved` (`Functionals.scala:1153-1206`), where `top` holds two or more:
   - one declaration met twice, by its span, counts once (`sameDeclaration`, `distinct`): `Library/List.fss:96-97`, whose candidates are `List.fss:130` or `:131` twice;
   - the one that `moreSpecificDeclared` puts strictly above every other on its declared arrow decides (`above`, `decided`). The declared arrow (`declaredOf`, `:958-976`) is the overloading's schema, with no static argument inferred; for a dotted method, its original method's arrow with the trait's static parameters lifted, since the schema leaves them free and the comparison crashed, 'T is not in the kind env', on `TraitOwnMethodBesideInheritedCompiled` in the first cut; and `self` at its trait wherever a `TraitSelfType` lists types (`atTrait`), as a dotted method's receiver has it in the index. This 
~~~~

## [S18] explorations/compile-ladder/rung-boolean-equivalence/REPORT.md, "R-184's own program, and the other programs"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-boolean-equivalence/REPORT.md#R-184's own program, and the other programs'`

explorations/compile-ladder/rung-boolean-equivalence/REPORT.md:103-130, 2702 bytes, cut at 2500.

~~~~
## R-184's own program, and the other programs

R-184's program, `a ≡ b` for two `Pt(1)` of `object Pt(x: ZZ32)` (the planner's `P35EqvObjectWalk` but its name), on `6ca6cee9f7` (`bin/fortress EqvObjectsRow184.fss`, a private caches folder):

    com.sun.fortress.exceptions.ProgramError: .../EqvObjectsRow184.fss:7:11-15:
    Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt

A dispatch error, walk's form of a type error, in place of the InterpreterBug, as fork E1 says. The compiled path refuses the same program statically, against the one library (`FORTRESS_LIBRARY=one bin/fortress compile EqvObjectsRow184.fss`) and against the prelude alike:

    Could not check call to operator EQV
    - (Boolean, Boolean)->Boolean is not applicable to an argument of type (Pt, Pt).

The program over AplCore, in the worktree's scratch and not kept, with `FORTRESS_SOURCE_PATH` as `explorations/apl/rung-1/Rung1.fss:9-11` gives it, on the final tree: `println(≢ x)`, `println(x ≡ x)`, `println(x ≡ y)` for `x: RR64 = 3.0`, `y: RR64 = 4.0`, then `println(t EQV f)` and `println(t NEQV f)`.

- With an empty private caches folder, walk refuses at load an overload pair that is not mine: `StandardPartialOrder`'s `<` (`Library/FortressLibrary.fss:231`) beside AplCore's `<` over two `Array3` (`explorations/apl/base/AplCore.fss:1404-1405`), 'fails the Meet Rule', from `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` (`-debug stacktrace`). This is walk's cold-cache overload check (R-342), which the APL experiments record for the first component that imports `AplCore` directly (`explorations/apl/gaps.md:158`, their row 82; rows 97 and 98).
- With the same folder filled, the same command prints:

      1.0
      1.0
      0.0
      false
      true

  The first three are the base's, '1.0', '1.0' and '0.0' (the section's run before the launch); `false` is `t EQV f` and `true` is `t NEQV f`. AplCore's seven infix `≡` over `RR64`, `Vector` and `Matrix` (`explorations/apl/base/AplCore.fss:207-224`) and its prefix `≢` (`:226-228`) load beside the library's two: a prefix and an infix declaration differ in their number of parameters, and `Boolean`, a value object, excludes `RR64` and the array traits.

An undeclared chaining operator, on my tree (the edit does not reach it): `println(a APPROX b)` for two `Pt(1)` (`bin/fortress UndeclaredChainOp.fss`), rc 1, '** bug! Expect all oprefs to be top level APPROX'; compiled, against the prelude an
~~~~

## [S19] explorations/apl/mg/NOTES-swap.md, "Departures, each with its evidence"

`facts-extract.sh 'doc:explorations/apl/mg/NOTES-swap.md#Departures, each with its evidence'`

explorations/apl/mg/NOTES-swap.md:120-195, 5471 bytes, cut at 2500.

~~~~
## Departures, each with its evidence

1. **The four constructors stay.**  The review calls `vec`, `zeros`, `keys`,
   `mat` habits, and they are; but `FlatData2` is FlatData with its import
   line changed and nothing else, and its loaders call `zeros`, `keys` and
   `vec`; `AplMg` calls `mat` and `keys`; the model and the check call `zeros`
   and `keys`.  Dropping them means rewriting FlatData's body, which the brief
   excludes.
2. **The matrix `transpose` stays.**  The review calls it a habit because the
   library's `m.t()` spells it.  In this base it is forced: the grammar's `⍉`
   rule writes `transpose((r))` around an arbitrary expression
   (`AplMgSyntax.fsi:253`), and `^T` may not follow a call (R-144, R-158).
   The model's `^T` pair is over it, as C4 has it.
3. **The `Diag` product stays an operator**, per the brief and R-291: the
   `Matrix`-view form costs 13x at n = 16 and 54x at n = 64.
4. **The dyadic row lift takes its rank pair back.**  The sketch merges the two
   ranks into one index-generic declaration with a `typecase`; a shape can only
   be named inside a rank, so stating "the two arrays have one shape" costs the
   merge.  The monadic lift, which has nothing to agree with, keeps the sketch's
   single declaration and its `typecase`.
5. ~~**The elementwise `×` and `/` do NOT state their shape agreement.**~~
   **CLOSED, same day, by Pavol's decision: they do.**  Their two arrays must
   agree, but the sizes are not in the index type, so stating it means
   rank-specialising.  Both routes were probed, cold:
   - the specialised declaration BESIDE the index-generic one, in one component,
     is refused (`elemwise_nat_probe.fss`, `checks/elemwise_nat_probe.out.0`):
     `BY[\T extends FortressLibrary.Number,nat n,nat d\](a:Matrix[\T,n,d\],b:Matrix[\T,n,d\]):Matrix[\T,n,d\] … and BY[\T extends FortressLibrary.Number,I\](a:Array[\T,I\],b:Array[\T,I\]):Array[\T,I\] … have parameters with generic type, at least one pair of parameters must have excluding types`
     (ledger R-159, now with the element-generic bound);
   - the three ranks with shared nats and NO index-generic declaration are
     accepted and all three run (`elemwise_rank_probe.fss`,
     `checks/elemwise_rank_probe.out`: `rank 1 4.0 rank 2 25.0 rank 3 121.0`).

   Pavol's decision: state the agreement, "the way the six product and lift
   declarations already do", even at three declarations per operator instead of
   one index-generic one.  So the index-generic `
~~~~

## [S20] explorations/compile-ladder/climb-batch-38/RECORD.md, "The review's corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-38/RECORD.md#The review's corrections'`

explorations/compile-ladder/climb-batch-38/RECORD.md:295-317, 5839 bytes, cut at 2500.

~~~~
## The review's corrections

Made by the merged-diff review, in its commit "Fold the review's corrections". The tree's lines are the merged tree's, `da2698c58`.

- R-1273 rewritten. Its case, a list's `l[#]` at `tests/ArrayListQuick.fss:90`, is typed at `Indexed`'s because `List` declares no open-range subscript, not because its api leaves out the range subscript, the cause that rung L's run refuted for PureList (R-1159's new line). With the component's `opr [n:Range[\ZZ32\]]: List[\E\]` (`Library/List.fss:146`) added to a copy of `Library/List.fsi`, `FORTRESS_LIBRARY=one fortress typecheck` of a probe still refuses `li[#]`, 'List.List[\ZZ32\]->ZZ32 is not applicable to an argument of type Indexed[\ZZ32,ZZ32\].', and checks `li[1#2]`; against the library's api the same probe is refused at both, the second 'not applicable to an argument of type ZeroIndexed[\ZZ32\]'. The api's omission is the new R-1283 (section 12).
- R-1284 added (section 14): the gate's step 7 compiles each program with `fortress compile`, which builds no component that the program imports, so three candidates of this batch whose helper in `ProjectFortress/test_library/` is a component die at run, 'NoClassDefFoundError'; `fortress link` builds the helper, and the program then runs clean.
- R-1285 added (section 5), this review's blocking finding: a call of the tie that a set the overloading check refuses leaves is now refused 'Ambiguous call' or 'Ambiguous method invocation', and that error stops the checker before the set's own refusal. `fortress compile` of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss` under the prelude gives on the base 'Invalid overloading of tb in object Both' and on `da2698c58` 'Ambiguous method invocation Both.tb'; without the call, 'Invalid overloading of tb in object Both'. Fork K1 (`coordinator/CLIMB-BATCH-38.md:673`) gives 'Ambiguous call' to a tie "that the overloading check accepts", and asks "where the pair breaks a rule, that rule's refusal in both orders". Rung K's decision 2 removed the tied call from three revival tests (its REPORT.md, "Tests that pin an overloading refusal"), so no gated test shows it. Climb batch 38's review repair (`compile-ladder/climb-batch-38/REPAIR-review.md`) restores the three tests' tied calls and holds the call's error until the overloading check has run: its commit repairs R-1285, whose close follows that commit (`ledger.py close` takes a commit in `HEAD`), and lifts the hold of rung K's first point (hold
~~~~

## [S21] explorations/compile-ladder/climb-batch-38/REPAIR-review.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-38/REPAIR-review.md#What changed and why'`

explorations/compile-ladder/climb-batch-38/REPAIR-review.md:7-17, 3233 bytes, cut at 2500.

~~~~
## What changed and why

The ruling's steps 1 to 5, in order:

1. The three revival tests get back the tied call that rung K's decision 2 removed, word for word as at `da7e3d7eb` (`git diff da7e3d7eb -- ProjectFortress/compiler_tests/DottedMethodMeetBothBodies.fss ProjectFortress/compiler_tests/GenericBoundsNoMeet.fss ProjectFortress/compiler_tests/XXXGenericPairFreeArgument.fss` prints nothing): `DottedMethodMeetBothBodies.fss:15` `println(C.m(0))`, `GenericBoundsNoMeet.fss:16` `println(sort(ListI[\C\]))`, `XXXGenericPairFreeArgument.fss:15` `println(o(Mixed, Box[\ZZ32\]))`. Each `.test` keeps its key.
2. `ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiled.fss` is the program of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss:6-21`; `GenericMethodBoundsInheritedNoMeetCompiledB.fss` declares `trait Tb` before `trait Ta` and `object Both extends { Tb, Ta }`. Their `.test` files, `XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and `XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`, key `compile_err_contains=Invalid overloading of tb in object Both`.
3. `ErrorLog` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/ErrorLog.scala:18-45`) gains the list `held` and `hold(error)`, which calls `signal` and marks the error held only where this log stored it (`:38-41`). `TryErrorLog` and `DummyErrorLog` are unchanged: their `signal` throws or stores nothing, so `hold` is their `signal`, and a try checker still fails on the error. `STypeChecker.hold(hasAt, msg)` sits beside the `signal` helpers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:285-286`).
4. In `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, the base's `unitFile` and `ofThisUnit` are back beside `duplicates` (`:1255-1257`). The head's last clause passes `top.forall(ofThisUnit)` to `signalAmbiguity` (`:1291`), whose new parameter `held` signals through `hold` (`:1398-1423`). `return None`, the `quiet` test, the order of the clauses, the coercion tie's clause (`:1270-1277`) and a tie with an imported declaration are as they were. The comment at `:1285-1289` says that such a tie's error waits for the overloading check, whose refusal of the set is reported in its place (fork K1).
5. In `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`: where the type check's errors are all held errors of its log and no stage before found any, they are kept aside in `heldErrors`, before
~~~~

## [S22] explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md:40-78, 5466 bytes, cut at 2500.

~~~~
## The fixes

**Correction fe0654f24: a test of the Meet Rule over two on-demand imports.** The rung's loop judges an on-demand-only set by every rule, but only No Duplicates had a test. `compiler_tests/XXXOnDemandImportsMeet.test`, `compile_err_contains=Invalid overloading of pick`. On the base (`old-fortress.sh ... junit .../XXXOnDemandImportsMeet.test`, 05:05:54 UTC, echoed 'Expected failure: XXXOnDemandImportsMeet red on the base's code, 'Saw wrong failure': the program compiles'):

    . compile .../ProjectFortress/compiler_tests/OnDemandImportsMeet
     Saw failure, but did not satisfy compile_err_contains; expected
    Invalid overloading of pick
    1) .../OnDemandImportsMeet(...)junit.framework.AssertionFailedError: Saw wrong failure. compile

On the worker's head (`junit.sh head ... XXXOnDemandImportsMeet.test`, 05:05:45): 'Invalid overloading of pick in component OnDemandImportsMeet', ' Saw expected failure'.

**Fix c397e67ba: a tie without static parameters at excluding types is an ambiguous call.** The finding: program 2 above. `tieType` read every tie among declarations without static parameters as P-60's, typed by the intersection of the return types, so a tie at a type that holds no value was typed `BottomType` and the code generator stopped, on the base and on the rung. Settled by P-181, "A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value ... The one exception is P-60's tie that a comprises clause covers." (`explorations/coordinator/POSITIONS.md:79`), and fork K1, "A tie among a unit's own declarations that the overloading check accepts is 'Ambiguous call', as through an api" (`explorations/coordinator/CLIMB-BATCH-38.md:673`). The ways: narrow `tieType` to ties whose declarations' parameter types do not exclude, so the head's last clause refuses the rest (taken); a clause before `tieType` in the head, which would leave `callType` typing such a tie by its intersection. The test, `compiler_tests/XXXTieNoValueAmbiguous.test`, `compile_err_contains=Ambiguous call to function f`, on the worker's head before my edit (05:05:45, echoed 'Expected failure: XXXTieNoValueAmbiguous red on the worker's head d8df33331, 'Saw wrong failure': ... 'subtypeCompareTo(...) is not implemented!''):

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXTieNoValueAmbiguous.test XXXOnDemandImportsMeet.test
    . compile ProjectFo
~~~~

## [S23] explorations/compile-ladder/rung-walk-generic-method-load/SKEPTIC.md, "Defects my programs measured"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/SKEPTIC.md#Defects my programs measured'`

explorations/compile-ladder/rung-walk-generic-method-load/SKEPTIC.md:43-70, 4031 bytes, cut at 2500.

~~~~
## Defects my programs measured

Each is alike on da7e3d7eb, so none is the change's; each has home 2, an expected failure that asserts the specification's answer, and its row in record.md. `FORTRESS_LIBRARY=one bin/fortress typecheck` with the rung's build finds no error in any of the three programs (rc=0), and the compiled runs answer as the specification does.

- **R-1270**, `tests/XXXGenericMethodSharedKeyMeetWalk.fss`: three generic dotted methods of one key, `m[\T extends Number\](x: T, y: ZZ32)`, `(x: ZZ32, y: T)` and `(x: ZZ32, y: ZZ32)`, are refused at load, though the third covers the overlap. They share one symbolic instantiation, and `genericMeetCovered` reads no two symbolic instances that share a static argument (`OverloadedFunction.java:1485`), where `Apart.of` makes fresh ones for functions only (`:1707`). The section's R-1133 asked for "a third declaration that holds the overlap makes the pair valid, as for the same three top-level functions"; its row's claim is of declarations that differ only in their bounds, which the rung fixed, so I recorded this case and did not widen R-1133's fix (fork X3).
- **R-1271**, `tests/XXXGenericMethodReceiverEqualDomainWalk.fss`: a call on `Om` runs `Tm`'s `m[\T extends Number\](x: T)` before `Om`'s `m[\T extends Number\](x: Number)`, though `Om`'s is the more specific by its receiver. `methodDeclaredBelow` reads no receiver (`OverloadedFunction.java:2922`); each declared domain lies inside the other, so the instances decide (`moreSpecificDeclaration`), and `Tm`'s, at `ZZ32`, wins whatever the order.
- **R-1272**, `tests/XXXGenericMethodBoundUnimportedApiWalk.fss` with `test_library/BoundUnimportedApiInner` and `BoundUnimportedApiOuter`: an object whose component imports `BoundUnimportedApiOuter.{Wx, callM}` stops where it is made, 'Missing api name' at `BoundUnimportedApiInner.fss:7:18-19`, the bound `Goo` of the inherited `m`. The key's symbolic instantiation evaluates the bound in the object's environment (`Constructor.java:216`). This is the step of the section's R-1134 that decision D4 did not take ("make each key's symbolic instantiation read the bound in the environment that declares it"; `explorations/coordinator/CLIMB-BATCH-38.md:731`, and fork W1, `:674`); the worker's reason, that R-1134's own test passes without it, holds, and this program shows a case that the step would reach.

The runs, on the head through the harness, each call echoing its `Expected failure:` line first:

    $ explorations
~~~~

## [S24] explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md, "Fixes and corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md#Fixes and corrections'`

explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md:52-72, 3447 bytes, cut at 2500.

~~~~
## Fixes and corrections

- **9734b39b9, Skeptic's fix** (finding 1): `CodeGen.java:1557` and `:1722` pass `null` for the target's instance, as `:1756` does. Test `compiler_tests/OwnDeclarationBridgeParameterName.test`, both cases in one program.
  - Red on the worker's head: `echo "Expected failure: on the worker's head (804c9f73c, code of 3df9704c1), OwnDeclarationBridgeParameterName links and its run dies after REACHED with NoSuchMethodError on Vc's tab(Number) at Vc⟦Ar⟦ZZ32⟧⟧, red; ..."`; `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk-head ProjectFortress/compiler_tests OwnDeclarationBridgeParameterName.test OverrideBridgeInheritedTargetLink.test XXXOverrideBridgeInheritedTarget.test` (2026-12-07T04:38:16Z):

        . run ProjectFortress/compiler_tests/OwnDeclarationBridgeParameterName (951ms) REACHED
        Caused by: java.lang.NoSuchMethodError: 'OwnDeclarationBridgeParameterName$\=Vc?OwnDeclarationBridgeParameterName\%Ar?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?? ...
        Tests run: 4,  Failures: 1,  Errors: 0

    The same on the base's code, `old-fortress.sh ... junit` (ended 04:38:58Z): 'NoSuchMethodError', "Tests run: 4,  Failures: 1".
  - Green after the build (`ant compileAll`, "BUILD SUCCESSFUL", the library order, then `junit.sh sk-fix` over the fix's test, the XXX pair, the rung's compiler tests, R-643's pair and every compiled test of the override and tuple bridges: `OverrideBridgesCompiled`, `OverrideModifierCodeGeneration`, `OverrideAbstractMethodWiden`, `OverrideFunctionalMethodWiden`, `NatOverrideChecker`, `OverloadGenericAgreeByPosition`, `TupleIndexMethodCompiled`, `GenericMethodTupleParameterCompiled`, `PostfixOperatorTupleOperandCompiled`, `TupleVarFieldCompiled`; 2026-12-07T04:41:18Z):

        . run ProjectFortress/compiler_tests/OwnDeclarationBridgeParameterName (981ms) REACHED
        PASS
        OK (37 tests)

    and `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh sk-fix-one` over `OneLibraryComponents.test` and the rung's one-library tests (04:41:45Z): "OK (20 tests)". Settled by `CLIMB-BATCH-38.md:760` and `:675` (finding 1).
- **8bc13cb46, corrections** (findings 2 to 5): `compiler_tests/XXXOverrideBridgeInheritedTarget.fss` with `XXXOverrideBridgeInheritedTarget.test` and `OverrideBridgeInheritedTargetLink.test`: 'Saw expected failure' on the base's code (ended 04:38:58Z), at 804c9f73c (04:38:16Z) and at 9734b39b9 (04:41:18Z); red on a deliberate change that drops the failin
~~~~

## [S25] explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md, "Findings"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md#Findings'`

explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md:43-50, 2612 bytes, cut at 2500.

~~~~
## Findings

1. **R-1138's repair stopped short of two bridges with the same defect (a defect of the change; fixed).** The override bridge (`CodeGen.java:1557`) and the tuple-joining shadowed bridge (`:1722`) forward, with `narrowing` true, to a declaration in `funcs`, the type's own, and read its types through `super_inst`, the parent's instance, exactly as the narrowing bridge did before 4bf04e027. SkOverrideBridgeName and SkShadowTupleName die on the base and at the worker's head where walk prints PASS; renaming the trait's parameter (SkOverrideBridgeNameU) makes it run. The section's own sentence, "generateForwardingFor ..., with narrowing true, computes the target's descriptor where a parent's binding of a static parameter of the same name replaces the trait's own ...; substitute the trait's own static parameters" (`explorations/coordinator/CLIMB-BATCH-38.md:760`), and fork G1, "a narrowing bridge's target descriptor reads the trait's own static parameters" (`:675`), cover every such call; P-180, "The work cleans up defects as it goes", asks the difference between the paths fixed.
2. **An override inherited through a supertrait other than the first is bridged at the overridden declaration's instance (R-1281; recorded, not fixed).** `overrideBridges` (`CodeGen.java:1243-1258`) passes `t._2()`, the overridden declaration's instance, for the override's types as well, so its return type's own parameter stays unbound, 'W⟦U⟧', with or without a shared name. Its target needs the override's own instance in the object, which `STypesUtil.overriddenNotProvided`'s tuples do not carry: not this rung's repair. Home 2: the XXX pair below, and R-1281 in record.md.
3. **R-1140's new line took a cause that R-1170 holds (correction).** Above, item 8.
4. **A citation of "Function Expressions" for `self` (correction).** Above, item 9.
5. **record.md and REPORT.md said "no run shows" the defect of finding 1 (correction).** record.md's finding 1, its FACTS hand-over, its handover and REPORT.md's "Defects and their homes" now say what 9734b39b9 changed, and record.md has finding 8 and the row R-1281. The worker's own account of its decisions is unchanged: its "Ways not taken ... the same change at the override and shadowed bridges (no test shows a defect there; fork X3)" is where I differ, since a test now shows it.
6. **No gated test of `narrowingBridges` without the one library (correction).** The rung's test of R-1149 reaches the pass only through `RangeInternals`' sh
~~~~

## [S26] explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md, "5. Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md#5. Findings and fixes'`

explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md:61-95, 6217 bytes, cut at 2500.

~~~~
## 5. Findings and fixes

1. **Defect of the change: the constraint `T widens or coerces U` became valid in a coercion without `widens`.** `0ab3e17da` made the alternative reachable, and on its head both paths accepted `SkWhereNoWidens` (table above), where the specification says "The third may be used only in a coercion with the 'widens' reserved word" (`Specification/basic/conversions-coercions.tex:278-279`). Before the rung both refused it, for the wrong reason. The team's front end refuses the constraint outside a coercion (`NodeUtil.checkWhereClauses`, `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1604-1617`) and has no check for a coercion without `widens`. Fix `a6d3751f6`: `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:334-339`), beside its other coercion check, logs 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' Ways: there (taken; the rung's file and function, where the team checks a coercion's body); the grammar's `Coercion` action with `NodeUtil.checkCoercionClauses` (`Method.rats:103`), the team's other place, a file no rung of the batch names and a regenerated parser. Settled by that sentence of the specification. Test `parser_tests/XXXWhereWidensOrCoercesWithoutWidens` (a refusal, so `XXX`-named, as `parser_tests/XXXMultipleModifiers.fss`):

       Expected failure: junit.sh reports FAILURES!!! for XXXWhereWidensOrCoercesWithoutWidens: its compile succeeds, so the syntax check's refusal 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' is missing
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skwcbase ProjectFortress/parser_tests XXXWhereWidensOrCoercesWithoutWidens.test     # on d30f71b9e, 05:41:31
        Saw failure, but did not satisfy compile_err_contains; expected
       1) ...XXXWhereWidensOrCoercesWithoutWidens(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       FAILURES!!!
       ... junit.sh skwcfix ... XXXWhereWidensOrCoercesWithoutWidens.test WhereWidensOrCoerces.test WideningCoercionModifier.test     # after the build, 05:42:58
       ProjectFortress/parser_tests/XXXWhereWidensOrCoercesWithoutWidens.fss:6:27-49:
           This where clause constraint is allowed only for a coercion declaration with the reserved word widens.
        Saw expected failure
       OK (3 tests)

   Walk r
~~~~
