# Cold read of the 68 entries of `clean.txt`

Read with `CLAUDE.md`, the `fortress-repo` skill's core and its `references/` (without `revival-changes.md` and `sources.md`), and nothing else. The entries are in the file's order. "Wording" marks an unclear phrase; "concept" marks a word that the entry takes as known and that I did not find in the skill.

## F-27
- **Established:** When walk loads a program it compares overloads first position by position. Three kinds of pair that this cannot settle get a further reading: a generic declaration beside a plain one, over the whole range of argument types that each accepts; two plain top-level functions whose common argument types are handled by other, more specific declarations of the name, several together if need be; and two plain top-level functions, one of one parameter and one of several, where the one parameter is taken to hold all the arguments as a tuple.
- **Conditions:** A cover is a plain declaration, or a generic one without a `where` clause. `comprises` clauses split the overlap. A search that cycles, passes 10,000 steps or 4,096 combinations, or meets a symbolic type counts as no cover, so the pair is refused. Generic beside plain passes if nested with a fitting return type, or if covered, or if the domains exclude each other. Known misses: a no-parameter function beside one of `Any` (R-1648), an `opr`-generic one's return type (R-1573), a valid set of three generics refused (R-539).
- **Consequence:** A worker can write several specific declarations that jointly cover an overlap. He cannot use a generic with a `where` clause as a cover, and a load is not proof that the three missed cases are valid.
- **Evidence:** The named gated tests for the cover, generic beside plain, and the two lengths; the `where` clause only from runs.
- **Could not resolve:** "read by the Subtype Rule" beside the message 'fails the Return Type Rule' (wording: one rule under two names, or two rules?). "P-45" has no gloss (P-46 and P-60 have one). "`v(x: Aa)` and `v(x: Bb)` beside `v[\T extends {Aa, Bb}\]`": I had to work out that the generic is the cover and the two plain ones the pair; "several such declarations may together cover" just before it points to the opposite reading (wording). "Declared domain" is never defined in the entry (concept; I took it as every argument type that some instance accepts).

## F-449
- **Established:** `fortress compile P.fss` compiles only `P`. If an imported api's component has no jar, the run dies when it reaches a generic member of it. `fortress link P.fss` first compiles every imported component, and the library, that has no current analysis, and then `P`.
- **Conditions:** `link` does the work of the five-command library order, save that `CompilerSystem` is compiled only if imported, and `CompilerLibrary`'s class files differ. Both commands judge "current" by the dates of the analysis entry and the sources, not by the jar, so a deleted jar is not remade.
- **Consequence:** Use `link` for a program that imports your own component, and after an edit of the import. After a jar is deleted, neither command helps. The message 'Unable to read serialized data' has this cause and another (R-537), so it alone names neither.
- **Evidence:** Runs at four commits, no test; the staleness rule read in the code.
- **Could not resolve:** "wall 9 of its run" and "the compiled ladder" (concept: "compiled ladder" is not in the skill, and "wall 9" is a number in a list that I cannot see). "that defect" in "does not show that defect" (wording: R-537's defect, or the missing compile? I took R-537's). "and a foreign change" (wording: a change of an imported Java class? F-589 made me think so, not this entry). "the compile's case" (wording: I took it as the claim about `fortress compile`).

## F-519
- **Established:** How a built-in type is held on the JVM (its primitive, box class and descriptors) is written in twelve separate tables or code chains of the compiled path, and none is complete. One of the twelve is dead code. The other eleven do not read or check each other, and two already disagree about `NN32`, `NN64` and `Vector`.
- **Conditions:** Compiled path only; walk has one more copy. No run shows an effect of the disagreement.
- **Consequence:** A change of a built-in type's representation must be made at all eleven places. A new copy is refused (P-193); the planned single table (P-192) is to replace them.
- **Evidence:** Read in the code at `8d7128af67`; no run.
- **Could not resolve:** "payload class" against "box class" (wording: the skill calls `FZZ32` a payload class, and the third and fourth places speak of a type's "box class" with `getValue` and `make`; are they the same classes?). "the first eleven" in Detail against "the eleven live places" (wording: these must be two different elevens, since one of the twelve is dead). Otherwise clear.

## F-521
- **Established:** Every class of the compiled path is written at class-file version 69, from one constant. The stack-map frames' "common supertype" question is answered from class headers held in a registry, without loading classes. At 69 the JVM has no fallback verifier: a bad frame is a `VerifyError` at load.
- **Conditions:** A class that no source knows answers `Object`, as do loader-made arrow, tuple and union classes that no writer has begun; so the frames depend on whether an import's jar is in the cache at compile time. From version 53 a `static final` field can be written only in `<clinit>`. Past 71 the loader needs another ASM.
- **Consequence:** A new class writer that computes frames must be a `ManglingClassWriter` or `CodeGenClassWriter`; a field that another method fills must not be `static final`.
- **Evidence:** `StackMapJoinJUTest`, suites and atomic runs on the patch, equal cold compiles, 1,787 verifier logs without a fallback; probe runs for the version boundary.
- **Could not resolve:** "the CC64 stress programs" (concept: not in the skill). "The change names no library code", "the patch", "on the patch's code" (wording: no change or patch is introduced before; I took it as the change that brought the registry and version 69). "a join" (concept: I read it as the point where two control paths meet in the verifier).

## F-575
- **Established:** All generated code that reads or writes a mutable variable's cell under the transaction rules comes from one method, `VarCodeGen.emitCellAccess`. Each kind of variable supplies only how to reach its cell and which route to take: ask at run time whether a transaction runs, assume one, or assume none. The run time answers "which transaction runs?" in one method too, `BaseTask.getCurrentTransaction`.
- **Conditions:** Only mutable locals choose a route other than asking. The cast after a read is still made by each class itself, and the two casts differ at arrow types (R-1637). That the answer is null off the pool is shown for arrays only.
- **Consequence:** A new kind of cell adds a reach or an access to this emitter, never a copy; a new reader of the current transaction calls `getCurrentTransaction` and does not test the pool.
- **Evidence:** The byte oracle, 243 jars and the atomic programs' 26 with none differing; a grep.
- **Could not resolve:** "`generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two" (wording: four classes were listed, so "the other two" leaves one out, and I cannot tell which). "measured once each, read in the code for the grep" (wording: I could not tell what was measured and what was read). "the skeptic's head" (I took it as the reviewing worker's last commit).

## F-592
- **Established:** On the compiled path a `CImpl[\Dog\]` can be used where a `C[\Animal\]` is expected under a covariant trait, but nothing converts it. A dotted call on it at the wider type then dies, while `typecase` and overload dispatch quietly treat it as not being a `C[\Animal\]`.
- **Conditions:** Only for a trait with the `covariant` modifier; the library has none. For an object's own class even the binding fails, with `VerifyError`. Seen against the prelude, at one thread.
- **Consequence:** Do not expect an error at the place where the value enters the wider type: the fault shows later, or shows only as a wrong branch. A well-typed program can also die with `ClassCastException` (R-538).
- **Evidence:** The named programs of `perf-probes/variance/run.sh` at `e95e207f4e`.
- **Could not resolve:** nothing that blocks. "the exact stamped class" I took as the class that the loader makes for one instance.

## F-613
- **Established:** On the fork/join pool that compiled code uses, a worker that joins a task taken by another worker simply blocks. The pool adds no thread if the others wait in something that fork/join does not manage, such as a `CyclicBarrier`. A task still in the joiner's queue then has nobody to run it.
- **Conditions:** Seen with `CyclicBarrier` in a JUnit test on JDK 25.0.5.1; with `managedBlock` the pool did grow. No Fortress program is known to meet it, since generated code waits for tasks only by joining.
- **Consequence:** A test that needs N tasks running at once on N threads must fork N - 1 and run one itself.
- **Evidence:** A probe's runs; no gated test asserts the behaviour, though `testFourTasksAddIntoOneElementInsideAtomic` is written in the safe shape.
- **Could not resolve:** nothing.

## F-47
- **Established:** The rule that no type extends two instances of one generic trait refuses ten of the specification's own examples. The same purpose can be served on both paths by a generic object with a factory function, or by a widening function.
- **Conditions:** The `where`-clause examples fail earlier, at name binding. A marker object with a `coerce` in the generic trait also runs. A coercion with its own static parameter between two instances is refused by the checker (R-1237), and `covariant` is accepted but unsound at run time.
- **Consequence:** Write the factory or the widening function in place of such an example; do not reach for `covariant` or a generic coercion.
- **Evidence:** User programs run on both paths; parts are marked as inferred.
- **Could not resolve:** "route C (F-46)" and "the forest rule" (concept: both unglossed; is the forest rule the exclusion rule of the title, or another?). So the last claim, what "would keep their original text under it", I can repeat but not use. "the probe ran before the fix" (wording: which probe?). "the root `Object`'s algebra (E7)" (concept).

## F-59
- **Established:** `SUM` and `PROD` get their zero or one from the type written or inferred as their static argument. The library looks that type up in a `typecase` with a clause for each number type, and for any other type tries to cast the numeral 0 or 1.
- **Conditions:** For a type that is no library number, the cast fails with `CastError` on both paths, also when there are terms to add, since every leaf starts from the identity (R-436).
- **Consequence:** Do not `SUM` over a program's own additive group. The model's flat program is not touched, as it writes no `SUM` with generators.
- **Evidence:** The gated tests named; the model's use read in the code.
- **Could not resolve:** "clause-form sum" is glossed in the skill. "for the witness and a plain bound" (wording: a bound that does not name its own parameter, I think). Clear otherwise.

## F-342
- **Established:** In the compiled checker a numeral keeps a type of its own until its place decides. Where nothing decides, it becomes `ZZ32`, or `ZZ64` or `ZZ` if too large, or `RR64` with a radix point; a folded quotient becomes `QQ`. Several numerals that alone fix a type parameter or an `if`'s branches take the narrowest default that holds them all.
- **Conditions:** A numeral outside its place's range, or rounding to infinity, is a static error, except as an operand of `RR64`'s `+` or prefix `-` against the one library (R-1449). The two numeral types may be written only as a parameter type of a coercion or an operator.
- **Consequence:** `(2.5).asRR64` calls `RR64`'s getter, `(1/256).asRR64` calls `QQ`'s. Do not extend a numeral type or use one elsewhere: the checker refuses, although walk may load it (R-1406).
- **Evidence:** The named `compiler_tests`.
- **Could not resolve:** "a numeral coercion's four numbers" (concept: `library.md` shows the four static parameters `n`, `m`, `r`, `v` but not what each is, and the entry does not say). The entry holds many claims that belong to other entries (F-366, F-407, F-408, F-448), so the one rule is hard to find, but it can be found.

## F-370
- **Established:** A component may leave out types that its exported api states: parameters, return types, an object's value parameters, fields, top-level variables. The compiled checker fills them in from the api and checks the bodies with them.
- **Conditions:** A method is filled in only if the api lists it in the same trait or object. An omitted return type is taken only if exactly one api declaration of the name fits the written parameter types. A parameter left out beside one of an array type is refused (R-1658). Without an api, a method's parameter can come from the one abstract declaration that it implements; anything else is refused, and an object's untyped value parameter crashes the checker (R-1032).
- **Consequence:** Types may be omitted where the api states them, with those exceptions. Walk does no such comparison of members with the api.
- **Evidence:** One program with equal output on both paths; two gated tests for the return type; the rest read in the code.
- **Could not resolve:** nothing that blocks. "no output of the count or distance stage is known to move with that order" is a remark on determinism that I could follow only through the skill.

## F-429
- **Established:** An import adds the api's declarations of a name to the importing file's own overload set, together with the file's own and the library's, on both paths. The two paths then check that set to different depths.
- **Conditions:** Compiled: two on-demand imports with equal signatures, or with an uncovered overlap, are refused; against the library that is imported without being named, only exact duplicates are refused (R-918). Walk: an imported single declaration is not compared, so duplicates and uncovered overlaps load (R-1147, R-1267), and operators are compared with the library's only if the file declares two or more of the name.
- **Consequence:** Give your own operator or function another name than a library declaration with the same parameter types. Do not read a load under walk as proof that the imports are compatible. An import alias or an `except` with an infix operator does not separate two sets.
- **Evidence:** The gated tests named; the `AplCore` run observed only.
- **Could not resolve:** "checks the unit's own pairs with every declaration of the set as a cover, and compares the declarations of an imported overloaded name" (wording: compares them with each other, with the unit's own, or both?). "judges as one set a name that two or more apis bring only by on-demand imports, a name that the unit neither declares nor imports by name": what the check does to a name that the unit does declare and also imports is said only for the implicit library (wording). The `AplCore` passage needs R-342 to be understood: the program runs or is refused by the state of the cache.

## F-444
- **Established:** At run time a compiled call can choose a more specific plain declaration that another component exports, not only those that the checker found applicable. If an api declares something narrower that the exporting component satisfies with one wider declaration, the call names the wider one, since the narrower one has no method.
- **Conditions:** Top-level functions, more specific than the checker's choice, and with more than one component among the set. A call whose choice is generic, with inferred arguments, also reaches the plain ones. Left out: functional and dotted methods, another component's more specific generic below a plain choice (R-1635), varargs, calls with written static arguments, calls with a type assumption.
- **Consequence:** A compiled call may run code of a component that the caller did not name. Do not look for a class method of an api's covered declaration.
- **Evidence:** The gated tests named, 24 calls among them equal on both paths; one limit read in the code.
- **Could not resolve:** "cover" here means the export check's cover, a different thing from F-27's cover of an overlap; the gloss of F-282 comes only in the middle of the entry (wording). Calls with written static arguments are described twice, once as "runs the plain declaration (R-1257)" and once as "keeps the checker's set, its applicable candidates alone" (wording: are these one behaviour?). "a forwarder at a generic declaration at the cover" (concept: "forwarder" is unexplained). This is one of the hardest entries: I needed three readings.

## F-479
- **Established:** A program that declares its own `DOT`, or number-by-array product, on arrays without sizes in the type, beside the library's versions for sized vectors, can do so only with a generic element type. At `RR64` alone the two overlap, neither is more specific, and nothing covers the overlap.
- **Conditions:** The Meet Rule refuses the `RR64` form when both stand in one component; against the library itself both paths miss it (R-918). Number-by-array products need one declaration for each rank.
- **Consequence:** Write such operators generic in `T` with the library's bound, or better use the library's own: the model programs' arrays carry sizes and declare none.
- **Evidence:** Four probe programs under the checker and walk; one gated walk test.
- **Could not resolve:** "`FlatArrays2`" (concept: the skill names only `FlatArrays`). "vocabulary" is in the skill. Clear otherwise.

## F-490
- **Established:** A compiled class extends only its first supertrait's class. Where a later supertrait brings a more specific overload of a name, the compiled class now gets its own dispatch method, so the more specific body runs, as under walk, and the order of the `extends` clause does not matter.
- **Conditions:** Both libraries, functional and dotted methods, generic types included. Left out: overloads with static parameters of their own, operators named by an `opr` parameter, and overloads whose types name a parameter that is not the type's own. A generic dotted method redeclared narrower in a subtrait still runs the wider body (R-1464).
- **Consequence:** The order of supertraits can be chosen freely except in those cases, where a compiled call can silently run the less specific body.
- **Evidence:** Three gated tests that failed before the change.
- **Could not resolve:** nothing; `compiler.md`, "Dispatch", helped.

## F-573
- **Established:** The compiled checker treats an `opr` static parameter as an operator's name. It checks a method that is named by such a parameter against the file's own declarations of each operator that some instance in the file passes, or of every operator if no instance does. It refuses an instance that gives two parameters with methods of one fixity the same operator, or gives a parameter the name of another operator method.
- **Conditions:** Not checked: the library's operators; the importer's operators for an imported trait (R-1643); an instance written only as a type (R-1571, which dies at class load); methods inherited through an `opr` parameter (R-1569). A method with an `opr` parameter of the same name as its type's crashes the checker (R-1570).
- **Consequence:** Expect the checker to refuse a clash with your own operators, but not with the library's.
- **Evidence:** `OprParamOverloadRefused`, `OprArmDispatchLink`.
- **Could not resolve:** "`TypeSchemaAnalyzer`'s inference-variable sites read only a parameter named by an `Id`" (concept: internals that the entry does not explain). "(three refusals compiled, walk's first)" (wording: walk's first refusal only, or a refusal that comes first under walk?). The rule itself is clear.

## F-598
- **Established:** The original checker and interpreter had almost no code that named a number type by its text: one constant, for `ZZ32`. The hundreds of such names in today's checker and walk were added by the revival.
- **Conditions:** Counts at two commits, quoted names outside tests and generated code: 37 then, 305 at `e95e207f4e`.
- **Consequence:** These special cases have no authority from the team. A table of representations should not be seeded from the checker's list, or it would keep five numeral rules tied to names.
- **Evidence:** `git grep` over both trees, the five rules read in the code.
- **Could not resolve:** nothing. The instruction is only implied ("would keep these rules by name").

## F-599
- **Established:** In the one library `n = 7` for a `ZZ64` `n` does not compare at `ZZ64`: it runs the `=` between `ZZ64` and `ZZ32`, because the numeral's default type already fits that declaration. No other library operator is declared between two number types, so the others take the numeral at the number's type.
- **Conditions:** Both paths, one library. The prelude has no such `=`. Where the other type rounds the numeral the answer is wrong (R-1628). Counts at two commits.
- **Consequence:** Adding a mixed-type declaration to any other operator, or to a program's own function, moves its numerals off the number's type in the same way.
- **Evidence:** The numeral-pairs programs; walk's side read from values; no test.
- **Could not resolve:** nothing that blocks. "sixteen forms" (wording: forms of what is not said).

## F-606
- **Established:** One pair of functions decides which fields get an automatic getter (any not `hidden`) and an automatic setter (`settable`, `var` or `:=`). The desugarer, the index and name binding all use it. An explicit accessor replaces the automatic one.
- **Conditions:** A varargs parameter gets neither. The setter part is the team's later rule and is not in the specification's text (R-1638). An explicit getter with a return type that does not fit its field is accepted (R-1639).
- **Consequence:** Call `declaresGetter` or `declaresSetter`; do not test a field's modifiers yourself.
- **Evidence:** The four tests named.
- **Could not resolve:** "Other places read a field's accessors for questions of their own" (wording: is that a defect still to consolidate, or accepted? `VarianceChecker` "takes a setter from `settable` alone" sounds like a defect, and no row is given). "the index" (concept: I took it as the checker's table of a component's declarations).

## F-607
- **Established:** Walk does at load what F-573 says for the checker, for a method named by an `opr` parameter of a trait or object of which the file makes no instance: it checks it against each operator that the file declares at that fixity.
- **Conditions:** For a type that is instantiated, walk checks only when a call runs the method, and not at all where the instance passes on an enclosing `opr` parameter (R-1642). Refusals of operator pairs come only on the run that analyses the component (R-342). One valid program is refused (R-1644).
- **Consequence:** Code that needs to know what an instance passes reads `TypeInstances`; walk's checks of such methods reuse the load check's pair rules.
- **Evidence:** Four tests named.
- **Could not resolve:** "F-?2's" (a placeholder number, which I resolved from the file's last entries). "at none where the instance passes an `opr` parameter of a declaration around it" took two readings. Otherwise clear.

## F-611
- **Established:** On both paths it is an error to give a static parameter, a `where`-clause type variable or a type alias the name of a type that is already visible there. A type that is visible only through an on-demand import does not count, so a static parameter may be called `Maybe`.
- **Conditions:** Explicit imports count. Not refused: a method's size parameter with the name of its trait's `where`-clause size variable (R-1592), two equal names in one static parameter list (R-852). Wrongly refused: a component's own trait with the name of an on-demand import's (R-1659).
- **Consequence:** Choose other names; in the code, do not ask `explicitTypeConsNames`, which includes the on-demand names.
- **Evidence:** Two tests on both paths.
- **Could not resolve:** the title's "named as a type of its reach" (wording: "named as" can mean "called the same as" or "given as"; the message settles it). "is accepted (R-1592), where one named as a type variable of it is refused" (wording: is "one" a size parameter or any parameter?).

## F-612
- **Established:** The compiled path's export check requires a trait's or object's own `where` clause to be the same in the component as in the api, with bindings compared by name, bounds and kind, constraints in order, and aliases by their text.
- **Conditions:** Not compared: a method's `where` clause (R-1656) and that of an `extends` entry (R-1657). Walk compares no header at all.
- **Consequence:** Copy the `where` clause of the api into the component.
- **Evidence:** One expected-failure test.
- **Could not resolve:** nothing.

## F-97
- **Established:** Step 7 of the gate runs a list of the interpreter's test programs on the compiled path and judges each by its own checks. Nothing is compared with an earlier run. Changed programs are also tried, and join the list if they pass.
- **Conditions:** 474 of the 477 programs run under the one library and three only under the prelude, each for a recorded gap. The microGPT components are not compiled here.
- **Consequence:** A listed program that fails turns the gate red unless the rung declared that it leaves the list. Step 7 says nothing about microGPT.
- **Evidence:** Read in the tool and the list at `386ad87512`.
- **Could not resolve:** nothing.

## F-100
- **Established:** `ant compileAll` empties the cache folders only if the sources or the built implementation changed since the last good build. It decides by stamps. No `fortress` command makes such a check.
- **Conditions:** Three folders. After an emptying, compiled runs fail until the library order or a `link` fills them. `ant cleanCache` always empties, then stamps the empty folders so that the next build keeps them. Some JUnit suites also empty the folder that they run with.
- **Consequence:** After a build that emptied the caches, refill them. After a rebuild of the compiler outside `compileAll`, do not trust old jars.
- **Evidence:** Read in `build.xml` and the code; one claim was run.
- **Could not resolve:** "with the linker's untracked `global.map` in each that a compiled run has used" (wording: awkward, but I read it as "each folder also holds a `global.map` once a compiled run has used it").

## F-354
- **Established:** The compiler's output is reproducible: two compiles from empty caches by the same build give the same classes, whatever else the JVM compiled before and wherever the program lies. Two runs of one program also make the same loader classes.
- **Conditions:** For a program, not for a library component compiled from another tree. From caches in different states the classes can differ (constants, frames: R-1576, R-1540, R-1610). Compare the entries of a jar, never the jar file, since entries carry the time. Some orders still depend on absolute paths or on identity order, read in the code, with no run that shows it.
- **Consequence:** A new counter for generated names must be per component or per unit, never static; a name made from a source place must drop its folder; a loop over checker objects that hash by identity must be sorted before it writes bytes.
- **Evidence:** Many cold compiles under three hash settings; three JUnit order tests and three more; the trials named.
- **Could not resolve:** the entry is about 1,600 words, and present rules, past defects ("the old code's", "varied (R-1484)") and measurements stand mixed in it, so I could not say with confidence which sentences are limits today and which are history (wording). "The following also holds under the default identity hashes" does not say where "the following" ends. "arms", "finders", "narrowing bridges", "forwarders" and "an orphaned functional method" are not explained (concept). "the review's comparator `jarcmp.py` (its appendix)": which review is named only in Detail.

## F-589
- **Established:** The compiler reuses a cache entry if no source that it depends on is dated later than the entry's file. It checks nothing else, save a hash of an imported Java class's methods.
- **Conditions:** Dates are followed through the imported apis at any depth, but the library's root apis record no dependency, so an edit of an api that they import goes unseen (R-1615).
- **Consequence:** A compile that says nothing and exits 0 proves neither a jar nor that the entry came from this source, passed every phase, is whole, or was made with the library selected now. Do not trust one after `typecheck`, after `mv` or `cp -p`, or after an edit under a root api.
- **Evidence:** The rule read in the code; each case reproduced at `e95e207f4e`, no test.
- **Could not resolve:** "a root api of the library" (concept: not defined; I took it as one of the apis that every program gets without naming it, from the examples).

## F-117
- **Established:** The cell of a compiled mutable variable is declared at the top type `Any`, so it can also hold functions and tuples.
- **Conditions:** A tuple variable is gated. An arrow variable ran only in probes, and a mutable local of arrow type dies when read after it was given a function of a strict subtype (R-1637).
- **Consequence:** Do not narrow the cell to `FValue`. A mutable variable of arrow type is not safe yet.
- **Evidence:** The named `compiler_tests`; none for arrows.
- **Could not resolve:** nothing. The title promises more for arrows than the limit allows, but the limit is stated.

## F-119
- **Established:** The library lets `+`, `-`, `MIN` and `MAX` mix an array and a number through sixteen generic top-level functions (four operators, two orders, for `Array` and for `Matrix`). `Vector` has `+` and `-` with the vector first as methods that keep the size.
- **Conditions:** Each has bounds on `T` as listed. A `Vector` has no sized form with the number first, nor of `MIN` and `MAX`; these then give the unsized array, as I infer. For a program's own number type the `Matrix` forms raise `CastError` (F-264).
- **Consequence:** Do not try to add the missing `Vector` forms as top-level functions or methods: the entry says which rule refuses each. A pass of `ArrayOperatorsBesideLibrary` shows coexistence only from an empty cache.
- **Evidence:** Bounds read in the api; five gated tests.
- **Could not resolve:** "P-45's positional rule" (concept: named, never said what it is). "The second imports the fixture" (wording: the second of the five tests just listed; two steps back). That the absent `Vector` forms fall back to the unsized `Array` ones is my inference, not said.

## F-123
- **Established:** An object that defines no `asString` prints as its type's bare name on the compiled path, as under walk.
- **Conditions:** A value with its own Java `toString` prints by that. The one library's `asDebugString` is "a/an Type: asString"; the prelude's is the bare name. Strings and ratios are named by their traits. Under the prelude an object with a member `toString` of no arguments overflows the stack (R-321).
- **Consequence:** Tests of the debug form must expect the article under the one library. Do not name a member `toString`.
- **Evidence:** `DefaultRenderRungS` and the other tests named.
- **Could not resolve:** nothing; "ilk" is in `interpreter.md`.

## F-131
- **Established:** The one library's twelve number types and the numerals' trait are siblings under `Number`; none is a subtype of another. They are linked by declared coercions.
- **Conditions:** An integer type converts from each narrower one that it can hold; `RR64` converts from `ZZ32`, `RR32` and the 8- and 16-bit types; `ZZ64` and `NN32` into `RR64` must be written; nothing integral converts into `RR32`. `Number` has no `=`; each pair with a coercion has one.
- **Consequence:** Do not expect subtyping or a common `=`; write the conversion where no coercion exists.
- **Evidence:** `FlatTowerRungF` for most, other entries' tests for the rest.
- **Could not resolve:** nothing.

## F-135
- **Established:** When a parallel task inside generic code uses the enclosing static parameters, its class is a template over exactly those, and the class loader makes one for each instantiation. A task that uses none is an ordinary class.
- **Conditions:** Compiled path only. An ordinary task class is not rewritten by the loader, so a template's name written into its code would stay unresolved and fail; nothing in the tree does this today.
- **Consequence:** If you make the generator emit code that a task's arm calls, name it through a non-generic interface, or make sure that the class is one that the loader expands.
- **Evidence:** Two gated tests; the failure seen in a scratch patch; that such a class is plain is inferred.
- **Could not resolve:** nothing.

## F-138
- **Established:** `MIN`, `MAX`, `MINMAX`, `MAXNUM`, `MINNUM` and the two averages are declared separately in each integer type, not once in `Integral`, so that a call with two integer types or a leading numeral can convert either argument.
- **Conditions:** Under walk the answer is at the narrowest type that both convert into. Compiled against the prelude, `NN32` with `ZZ32` answers `ZZ` (R-442). The two tests do not run compiled (R-1293).
- **Consequence:** Do not merge these into one body in `Integral`; a new integer type declares its own.
- **Evidence:** Two gated walk tests.
- **Could not resolve:** nothing.

## F-257
- **Established:** If walk's load check compares two overloads over their whole domains and refuses them, the message names the overloading rule that the pair breaks. Pairs that it does not read so keep the older position-by-position message.
- **Conditions:** The entry lists the kinds of pair that are read so, by four other entries and F-435, and those that are not (varargs, other lengths, errors, explicit instantiations). Some valid pairs are refused under a rule's name (R-539, R-779, R-1270).
- **Consequence:** Read the message as walk's opinion, not as proof that the specification refuses the pair; the report has the full texts.
- **Evidence:** The gated tests named for each rule.
- **Could not resolve:** "A pair that the parameter check orders, one declaration more specific than the other, it reads only by the No Duplicates Rule (F-274)" (wording: is this about dotted methods, the subject before it, or all pairs? For all pairs it seems to contradict F-27, where nested domains must also satisfy the return type). "an own generic" (wording: I took "own" as declared by the component or type itself).

## F-341
- **Established:** Under walk a numeral is held as its default value (`ZZ32`, `ZZ64`, `ZZ` or `RR64`) together with its exact parts. Where its place names a type, it converts from the exact parts by that type's numeral coercion.
- **Conditions:** Typed bindings, assignments, fields, parameters, declared returns and coercions. A numeral that was stored loses the exact parts. Out-of-range numerals, or those that round to infinity, are refused when they run, with two exceptions (R-1453, R-1451). Joins take the narrowest common default.
- **Consequence:** `q: QQ = 0.1` is exactly 1/10, but `y = 0.1` and then `q: QQ = y` is not. At a call it takes its default unless its coercion reaches a strictly more specific declaration. Do not write the numeral types as a bound, supertype or static argument: walk refuses at load.
- **Evidence:** Many gated walk tests.
- **Could not resolve:** "the numeral's four numbers" (concept, as in F-342). The third sentence runs to some 200 words with several semicolons (wording); I could follow it, slowly. My second example is my own reading of "a later typed place sees a plain `RR64`".

## F-347
- **Established:** On the compiled path each place in the source where a numeral stands yields one value, computed once: a JVM constant if the coercion can be evaluated at compile time to a primitive, else a static field filled at class initialization.
- **Conditions:** The compile-time evaluation reads the coercion from the cache of the declaring component, and silently gives up if the entry is absent or old. A place whose type names a type parameter is a field of each instance, filled at first use; in a trait's class it may be computed each time (read only).
- **Consequence:** A missing constant is no sign of a fault. A program compiled before a coercion's body changed keeps the old constant (R-1611): compile it again.
- **Evidence:** The tests named; the cache case observed at `e95e207f4e`'s code.
- **Could not resolve:** "It tells the repository of no such read" (wording: I took it as "the cache system does not record this dependency"). "by the coercion's method of the four numbers as `ZZ` values" is the same gap as in F-342.

## F-366
- **Established:** At a call a numeral first counts as its default type. It runs another declaration only if its own coercion reaches one whose parameter types are strict subtypes of those of the declaration that fits the default.
- **Conditions:** Both paths. The comparison is plain subtyping, not the coercion chapter's order, so `f(1.5)` beside `RR32` and `RR64` runs `RR64`. When everything needs a coercion, the declaration that needs none for the numeral's default wins. Five departures are listed, and equality with a numeral that the other type rounds is wrong (R-1628).
- **Consequence:** A program may compare a number with a numeral or mix a float numeral with an integer, except where rounding matters: `f = 0.1` is `false` for an `RR32`.
- **Evidence:** The tests named on both paths; one departure only observed.
- **Could not resolve:** "It builds P-46's rule for a numeral at a call, but for a numeral beside a value of a known type" (wording: "but for" can be read as "except" or as "yet, for"; I took "except"). Otherwise clear.

## F-435
- **Established:** At load walk checks same-named dotted methods of an object, of a non-generic trait, and of a generic object over all its instances. It counts the receiver as a first parameter and applies the No Duplicates, Return Type and Meet Rules over the whole domains.
- **Conditions:** Both methods of a pair generic, or both plain; a plain pair also with one parameter against several. A long list of pairs is not read: generic beside plain (R-1289, position by position), generic traits in no object (R-1269), inherited pairs that a trait does not declare (R-1579), and more.
- **Consequence:** An object's wider method beside an inherited narrower one needs a method for the overlap, or walk refuses it. A silent load does not clear the listed cases.
- **Evidence:** The many tests named.
- **Could not resolve:** the title (wording: 60 words with two "two of them ... two without"; I had to parse it from the body). "the stand-in" is used before it is explained; `interpreter.md` explains it. "a varargs method's expansion is no third for the Meet Rule" (wording: I took "third" as a covering declaration). "two inherited declarations of one signature never meet (R-735)" (wording: "meet" in the sense of compared, or of the Meet Rule?). The rule is clear; the limits I could list but not all explain.

## F-486
- **Established:** Walk refuses at load a top-level function that is more specific than a functional method of a trait in the same component, since the specification calls it a static error.
- **Conditions:** Only in the same component. Beside a library trait's method it loads, and the call runs the method (R-1425). If another rule also refuses the pair, that rule's message is given.
- **Consequence:** Declare the narrower case as a method, or in another way than a top-level function; beside the library, do not expect an error or your function to run.
- **Evidence:** Four tests.
- **Could not resolve:** nothing.

## F-549
- **Established:** Top-level type aliases are replaced by what they stand for in one desugaring before the type check, on both paths; no later phase sees one in a component.
- **Conditions:** Recursive aliases, overloads equal but for an alias, and aliases of a non-trait type in a place for a trait type are refused. An api keeps its alias declarations. A `bool` parameter in an alias stops the compiled path, as without the alias.
- **Consequence:** Look for alias handling in `TypeAliasExpander`, not in the checker or the code generator.
- **Evidence:** Seven tests; that the checker meets none, from an instrumented copy.
- **Could not resolve:** "F-?1's" (a placeholder number, resolved from the end of the file). Otherwise clear.

## F-550
- **Established:** If an api declares a type alias, the component that exports it must declare the same alias again, with the same text, or both paths refuse it before the type check.
- **Conditions:** The comparison is of the source text, free of comments and spacing except for line breaks, with operators in either spelling. `(ZZ32)` differs from `ZZ32`; an alias that stands for the same type through another alias differs too. Two aliases with one text pass even if the names mean different types.
- **Consequence:** Copy the alias from the api word for word. In the code, do not compare parsed trees, and do not stop the scan at the first line break.
- **Evidence:** Three tests.
- **Could not resolve:** "one text naming two traits is satisfied whatever each names" (wording: understood only after the sentence on resolved names). "the count stage's export column" (concept: the skill does not describe the columns).

## F-564
- **Established:** When walk chooses among overloads at a call, it reads a varargs declaration as if it had as many parameters as the call has arguments, a single tuple parameter as its elements, and two plain dotted methods with the type that declares each counted in. One method, `atCall`, gives this reading.
- **Conditions:** Also for declarations that fit only by coercion, and for numerals that reach a pair parameter. Not for generic dotted methods (R-1271), numerals at a varargs with two or more arguments (R-1509), and the others listed. The compiled checker refuses one of the calls that walk runs (R-1553).
- **Consequence:** Reuse `atCall`, `receiver` and `dotted`. Compare a dotted method as the pair receiver and argument tuple, never as a longer list of parameters.
- **Evidence:** Five walk tests.
- **Could not resolve:** "but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`" (wording: joined by "but" without a reason; I found the reason, that a value beside the numeral does not convert, in the sentence before). Clear in the end.

## F-567
- **Established:** The operator that combines two comparison results is called `SQCAP` in the one library; the old name `SYMMETRIC_PARTIAL` is gone from the tree outside `explorations/`. The team's own test of it passes on both paths.
- **Conditions:** The gate runs that test only compiled; its walk run was made once. Four asserts were respelled. Compiled, an extent range's `CMP` dies at class load (R-1562), so that use runs only under walk.
- **Consequence:** Write `SQCAP`; the old name is an error.
- **Evidence:** `ComparisonSqcapWalk` on both paths and the team's `ComparisonTest1`.
- **Could not resolve:** "extent range" (concept: not in the skill). "the lazy meet, ... or `a SQCAP: b`" (concept: I guess that the colon form delays the right operand).

## F-571
- **Established:** The one library has `ZZ8`, `ZZ16`, `NN8` and `NN16` as value objects modelled on `NN32`, with checked, wrapping and saturating arithmetic, 23 coercions into wider integer types and `QQ`, and a coercion into `RR64`.
- **Conditions:** Walk, and compiled under the one library; the prelude has none. None converts into `RR32`. `narrow`, `widen`, `signed`, `unsigned`, `big` and `partitionL` do not exist on them, and whether to add them is the curator's. `array1` and `array2` give a vector and a matrix. Two compiled defects (R-1444, R-1307).
- **Consequence:** Mix them freely with wider types, and do not write `x.asRR64`. `NN32` is the exception and must be converted by hand.
- **Evidence:** The tests named on both paths.
- **Could not resolve:** "leaves the value unconverted at a union" (concept: a union type that inference gives, I think). Conflict with the skill as it stands in the main checkout: `library.md` says that these four coerce "into no float: write `x.asRR64`" and that `array1` and `array2` give them a plain array. A worker who has both cannot tell which is current, although P-74 agrees with the entry.

## F-600
- **Established:** The one library has 57 named `ZZ32` constants for what `Char`'s `getType` and `getDirectionality` return, and for the code-point and radix bounds.
- **Conditions:** Values as in the JDK's `Character`; four of them are new against the prelude. They are visible in every program.
- **Consequence:** Compare with the names, not with literal numbers. A local variable or parameter cannot take one of the names; a top-level variable can and hides it; a function of the name is an error by the specification, though both paths let it pass (R-1629).
- **Evidence:** One test with a case for each name, both paths.
- **Could not resolve:** nothing.

## F-601
- **Established:** The one library's `String` has `backto`, `before` and `lastIndexOf` for a character's last occurrence, as `upto` and `beyond` serve the first. `indexOf` now gives the first index on every kind of string.
- **Conditions:** Both paths. Positions count Java's 16-bit units (R-912), and a character past U+FFFF stops the search methods with `EmptyReduction` (R-914), but not `indexOf`.
- **Consequence:** Use them in place of a loop; avoid them for characters outside the basic plane.
- **Evidence:** `tests/StringPieces.fss`.
- **Could not resolve:** nothing that blocks; "units" I took as UTF-16 units.

## F-151
- **Established:** `Vector` and `Matrix` accept an element type only if it is a `Number` and a multiplicative ring at itself, because `Number` alone declares no arithmetic and the checker would refuse the bodies.
- **Conditions:** All twelve number types qualify. `Number` itself and the numeral types do not, so `Vector[\Number,n\]` is not a legal type and the factories give a plain array there.
- **Consequence:** Bound your own generic code over vectors in the same way; give a program's number type the ring if it is to stand in a vector.
- **Evidence:** One gated walk test for the bound, one for the factories; the judgement note.
- **Could not resolve:** "way 3 (the ring alone, measured)" is a pointer into the note only. "no run measures what keeps a scalar `T` apart from `String`" is understood as an open point.

## F-229
- **Established:** `array1` and `array2` decide between a vector or matrix and a plain array by testing their static argument against each of the twelve number types. They test it through the type of a function that is never called.
- **Conditions:** Exact match only. Any other element type, `Number` and `AnyIntegral` too, gives a plain array. The specification would make an array of `Number` elements a vector; that is contested (R-729).
- **Consequence:** For a vector, the element type must be exactly one of the twelve. The same shape could choose an unboxed store for `RR64`; a plain `RR64` factory beside the generic one would be refused by walk.
- **Evidence:** Two gated walk tests; probes for the store, in the history only.
- **Could not resolve:** "in `additiveIdentity`'s shape" needs F-59 (no gloss). `library.md` in the main checkout says that the 8- and 16-bit types get a plain array, against this entry's twelve.

## F-421
- **Established:** `DIVIDES`, `DIVREM` and `DIVMOD` are written once, in `Integral`. So both operands must have the same integer type, unlike `MIN` and its family.
- **Conditions:** That a mixed call is refused or runs at another type is read in the code only. The compiled prelude lacks both pairs. Zero divisors throw `DivisionByZero`; `DIVMOD` overflows only where the answer cannot fit.
- **Consequence:** Convert the operands yourself before a mixed call.
- **Evidence:** The four walk tests.
- **Could not resolve:** nothing. The sentence on `Maybe`'s getter `isNothing` belongs to another subject, and so do two of the four tests.

## F-608
- **Established:** The three map types have a single `member(key)` that answers a `Maybe`. A default is given by `.getDefault(v)`. The team's second `member(key, default)` was removed.
- **Conditions:** With a key type that holds pairs, the two would overlap and break an overloading rule. Two unused copies of the api keep the old pair. No compiled program links `Map` yet (R-1649).
- **Consequence:** Write `m.member(k).getDefault(v)`; do not add the second method back.
- **Evidence:** One walk test; the rule read in the specification.
- **Could not resolve:** "the Subtype Rule" (concept: in the specification's chapter, not in the skill; here its content can be read from the sentence).

## F-172
- **Established:** The specification's integer chapter now describes the integer operations as the library has them: checked getters, bit-keeping conversions, shifts, `GCD` and `LCM`, and powers with a negative exponent.
- **Conditions:** The bit-keeping conversions exist for the 32- and 64-bit types and `ZZ` only. `LSHIFT` drops bits silently, `<<<` throws. The prelude departs from the power rule (F-263).
- **Consequence:** Take the chapter as the rule for these operations; use a getter where a value may not fit and an error is wanted.
- **Evidence:** The `.tex` sections and two decision records.
- **Could not resolve:** nothing.

## F-173
- **Established:** The specification's inference chapter says what the compiled checker does: it picks the declaration, then finds the static arguments. A parameter nested in another type is fixed by the argument there. One that is a whole parameter type takes the narrowest type that all its arguments convert into, else its bound.
- **Conditions:** It differs from two of the curator's decisions for a numeral beside a typed value (R-1628). The compiled path with the prelude picks `ZZ` for a `ZZ32` and an `NN32` (R-442), and walk departs as the callouts say.
- **Consequence:** Expect `ZZ64` from a `ZZ32` and an `NN32` under the rule; write the static argument where nothing fixes it. Inference never yields `BottomType`.
- **Evidence:** `InferLone*` tests on both paths.
- **Could not resolve:** "P-46 and P-49 but for ..., where the numeral's conversions tie, the chapter gives it its default, and they give it the value's type" (wording: "they" are the two decisions; found on the second reading). P-49 has no gloss; P-48 is glossed by the skill.

## F-594
- **Established:** In the team's documents only a trait can have a covariant static parameter. An object's parameters are always invariant and an object type has no proper subtype but `Bottom`.
- **Conditions:** Read in the 2012 restart, the POPL 2019 paper and the 2012 dispatch paper. The restart has no `contravariant`; the paper and the parser have. The checker departs in three ways (R-1620, R-1621, R-850).
- **Consequence:** An object type can be stored unboxed even if traits become covariant later; the representation design needs no change for variance. Do not rely on the checker to refuse `covariant` on an object.
- **Evidence:** The sources by line; one program.
- **Could not resolve:** nothing that blocks. "the 2012 restart" is in `specification.md`. "meets one stamped instance" I took as "the loader makes a single class for it".

## F-113
- **Established:** In a `.test` file the `run` step is a new process that learns the caches folder only from the environment variable `FORTRESS_CACHES`, never from the Java property.
- **Conditions:** If only the property is set, the compile and the run use different folders and the run cannot load the program.
- **Consequence:** Set the variable (and the property, for the compile). With builds that differ only in the checker, running with the tree's own classes is harmless.
- **Evidence:** By hand at `e95e207f4e`; for a harness run, inferred.
- **Could not resolve:** nothing.

## F-269
- **Established:** Walk's refusal of two clashing operators depends on the cache: it happens only in the run that analyses both components from source. Once an operator is read back from the cache, the clash is not seen.
- **Conditions:** Operators only; functions with ordinary names are refused on every run. A single declaration of a library operator's name is never compared with the library's; two or more are.
- **Consequence:** A test of such a refusal must start from an empty caches folder, not one from which only the program's entries were deleted.
- **Evidence:** A scripted pair of runs at `e95e207f4e`; one gated run that met it.
- **Could not resolve:** nothing. "fixity objects" is an internal, explained enough.

## F-586
- **Established:** Each time that a program uses an overloaded name, the compiled checker compares all pairs of its visible declarations again. For a call nobody uses the result. This is the main cost of adding declarations to names such as `=`.
- **Conditions:** Counted in tree nodes with one state of the checker: 383 against 603 million for the library without and with the four small integer types. The cost grows with the square of the declarations.
- **Consequence:** Weigh the checker's time before adding an `=` or a coercion to the library. A repair exists as four patches that are not in the tree and cut 39 programs' work to less than a fifth.
- **Evidence:** Counters at `e95e207f4e`; that a call reads nothing is read in the code and seen in one program.
- **Could not resolve:** nothing. Title and body agree only after one sees that for a reference that is no call half of the result is used.

## F-604
- **Established:** The compiled checker checks some operands twice. A function reference that already has a type and static arguments from the first check is returned as it is in the second.
- **Conditions:** Operands of juxtapositions and of operators with many operands. Without this clause the inferred static arguments would be taken as written by the programmer, and declarations would be lost.
- **Consequence:** A new rule about written static arguments must not fire on a reference that has a type already.
- **Evidence:** The `juxt` calls of one test; other forms ran once.
- **Could not resolve:** nothing.

## F-605
- **Established:** One function of the code generator decides the class name, the template file and the template parameters of the class of a closure, a local function or a task.
- **Conditions:** Compiled path. A generic function's own closure follows another rule (`nonCollidingClosureName`).
- **Consequence:** Send a new kind of closure class through this function.
- **Evidence:** The byte oracle, 339 jars with none differing; its control caught the 52 changed bits.
- **Could not resolve:** nothing; "52 flips caught" is explained in `compiler.md`.

## F-610
- **Established:** The one library has the checked shift `<<<` on all nine integer types, and named least and greatest values from `ZZ8_MIN` to `NN64_MAX`.
- **Conditions:** Walk, and the compiled checker with the one library. `<<<` throws where the result does not fit; a negative count shifts right. It has a comparison's precedence, so put it in parentheses beside `=`. The two tests do not run compiled in the gate.
- **Consequence:** Use `<<<` where lost bits must be an error; `<<` and `>>` do not exist here.
- **Evidence:** Two walk tests; copies that ran compiled once.
- **Could not resolve:** nothing. "whether they are declined is the curator's to decide" I read as an open question.

## P-204
- **Decided:** Before new design is put on a decision that the compiler makes in several places, those places are first brought into one, with no change of behaviour.
- **Applies:** The checker, the code generator, the class loader and the runtime. Not said for walk or the library.
- **Requires:** A worker whose design touches such a decision consolidates first, or starts from a consolidation that has landed. He adds no `if` or special case at each site, and shows by the tests that the compiler does what it did.
- **Unfinished:** The representations of the built-in types, twelve places (F-519), are named as one that waits.
- **Could not resolve:** "phase 6's optimization work" (wording: the skill's only numbered phases are those of a compile, where 6 is the type check; this must be a phase of the project's plan).

## P-62
- **Decided:** Declaration-site variance (`covariant`, `contravariant`) is not worked on now. It is to be built later, down to run time, on both paths.
- **Applies:** The keyword wherever it stands. No library or model line uses it.
- **Requires:** Do not use it in the library, nor repair R-404 now; that is implied by "future work", not said.
- **Unfinished:** All of it. After it lands, a rung tries the sign-refined number types of the specification again; their text is kept, marked superseded (P-80).
- **Could not resolve:** nothing.

## P-188
- **Decided:** The operator that swaps the two sides of a comparison result is called `CONVERSE` in the one library too, and `INVERSE` disappears.
- **Applies:** Every use in the tree, as his words say "everywhere".
- **Requires:** Write `CONVERSE`; replace an `INVERSE` that has this meaning.
- **Unfinished:** Not said outright. The past tense and the passing `ComparisonTest1` suggest that the rename is done.
- **Could not resolve:** "is renamed everywhere" (wording: a decision to carry out, or a state that has been reached?). F-567 says it for `SQCAP`; this position names no fact for `CONVERSE`.

## P-189
- **Decided:** The operator that combines two comparison results axis by axis is called `SQCAP` in the one library, and `SYMMETRIC_PARTIAL` disappears.
- **Applies:** The library's comparisons and ranges, and every use.
- **Requires:** Write `SQCAP`; `LessThan SQCAP EqualTo` is `LessThan`, `LessThan SQCAP GreaterThan` is `Unordered`.
- **Unfinished:** Nothing, as F-567 shows; the position itself does not cite it, and I would have been unsure without it.
- **Could not resolve:** the line numbers given for the old spelling in `FortressLibrary.fss` (wording: at which commit? they no longer hold that name). "option 3" is of a list that is not shown, but its content is quoted.

## P-74
- **Decided:** A conversion that keeps every value happens by itself, through a declared coercion; one that can lose precision must be written.
- **Applies:** Integers into wider integers, and into `RR64` from `ZZ32`, the 8- and 16-bit types and integer numerals. `NN32` into `RR64` must be written although it is exact, because the coercion would leave some mixed calls with two narrowest types. No integer converts into `RR32`. Ranges are over `ZZ32` only.
- **Requires:** Give a new wider integer type a `coerce` from each narrower one. Write `x.asRR64` for `ZZ64` and `NN32`.
- **Unfinished:** The specification's `widens` declaration is deferred.
- **Could not resolve:** "where it leaves the promotion below one narrowest type" (wording: "the promotion below" is the one described three sentences later, but it also reads as "below one narrowest type"). `library.md` in the main checkout still says that the 8- and 16-bit types coerce into no float.

## P-78
- **Decided:** `SUM` and `PROD` are each one generic reduction, over `AdditiveGroup` and `MultiplicativeRing`, and take zero or one from the static argument. The three `Number`-typed big operators for maximum and minimum are gone.
- **Applies:** The one library, both paths. `SUM e` over a collection and `x DOT y` need no static argument.
- **Requires:** Write the static argument of a `SUM` with generators where nothing else fixes its type. Do not give `MAX` or `MIN` an identity on integers or floats: an empty one raises `EmptyReduction`.
- **Unfinished:** `HasIdentity`; until it is built, a sum over a program's own group fails (R-436).
- **Could not resolve:** nothing.

## P-165
- **Decided:** `Number` no longer has `asFloat` or an `=`. Each of the twelve number types has its own getter `asRR64`.
- **Applies:** Every concrete number type, not the numeral types. Two different number types compare by `=` only if one coerces into the other.
- **Requires:** Write `x.asRR64`, and `x.asRR64 = y` where no coercion exists. A program's own number type need not supply a float. An early idea of the interpreter's library goes if the specification does not ground it and the later prelude dropped it.
- **Unfinished:** The form of the vector norm's bound (now one norm for each type) is a choice that the curator can still review.
- **Could not resolve:** "the default of a fork on his review list" (concept: "fork" here is a choice with alternatives, which I guessed; the skill uses the word only for tasks). "leave `trait Number`" is clear with the reason below it.

## F-?2
- **Established:** A component can import an api whose trait has an `opr` static parameter; both paths bind, check and load it.
- **Conditions:** Neither path compares the importer's own operators with an instance that the importer makes of that trait (R-1643). A compiled call of that operator crashes the code generator (R-1645).
- **Consequence:** Such a program can be loaded and type-checked, and runs under walk, but do not call the operator on the compiled path.
- **Evidence:** One walk test and three one-library tests.
- **Could not resolve:** the number `F-?2` is a placeholder. The title says "load and check", so I am not sure that a compiled run without a call of the operator works; the tests' names suggest it.

## F-?1
- **Established:** An alias declared in a `where` clause can be used in the whole declaration that the clause belongs to, except, for a trait or an object, in the static parameters and the `extends` and `excludes` clauses.
- **Conditions:** Traits, objects, functions and methods, on both paths. A `where`-clause type variable of a function is still not bound (R-1238).
- **Consequence:** `same[\T\](x: U): U where { type U = T }` is fine; an alias in its own trait's `extends` clause is undefined.
- **Evidence:** One test on both paths.
- **Could not resolve:** the title at first reading: "but for a trait's or object's static parameters, extends and excludes clauses" lacks an "in" and a second "and" (wording). Whether a trait's `comprises` clause is in the reach is not said. The number `F-?1` is a placeholder.

## F-?3
- **Established:** In the one library, `MINNUMMAX` and `MINMAXNUM` of the two float types give -0.0 first and 0.0 second for the two zeros, in whichever order the arguments come.
- **Conditions:** The prelude, which has them on `RR64` only, keeps the arguments' order. Step 7 does not run the test (R-1293); a copy ran compiled once.
- **Consequence:** A worker can rely on ordered zeros under the one library, not under the prelude.
- **Evidence:** `floatPairs` in one walk test.
- **Could not resolve:** nothing.

## Across the entries

- Hardest to use alone: F-354 (length, history mixed with rules), F-444, F-435 and F-429 (long lists of exceptions in few sentences).
- Words that several entries take as known and the skill does not explain: "Subtype Rule" (F-27, F-608), "P-45's positional rule" (F-119, F-479 by F-75), "the four numbers" of a numeral (F-341, F-342, F-347), "declared domain" (F-27, F-257, F-435, F-444).
- "Cover" has two senses: a declaration that covers an overlap (F-27, F-429, F-435) and the export check's cover of an api's narrower declaration (F-444).
- "But for" stands for "except" in nine entries, and could be read as "yet, for" in F-366, F-341 and F-342.
- F-571, F-229 and P-74 contradict `references/library.md` of the main checkout on the 8- and 16-bit types (coercion into `RR64`; vectors from `array1` and `array2`).
