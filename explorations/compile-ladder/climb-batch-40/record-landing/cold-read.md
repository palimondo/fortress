# Cold read: climb batch 40's record landing, `clean.txt`

Read with `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, and term look-ups in its `references/` (`compiler.md`, `interpreter.md`, `library.md`, `records.md`, `gate.md`, `tests-running.md`, `build-and-caches.md`); not `revival-changes.md` or `sources.md`. Nothing else read.

23 entries: 20 facts (one with the placeholder id `F-?1`) and 3 positions (P-30, P-88, P-185).

Record words that no entry and no part of the skill defines, met in several entries: "rung", "skeptic", "climb batch", "probe", "compile ladder" (I read them as units and roles of work, which blocks nothing), "decision D" (F-58, F-450: glossed only as "its sized array types") and "P-45's positional rule" (F-119, F-479: never stated).

---

## F-58

**Established:** Under the compiled checker with the one library, C5 shows no error site. C4 (the flat program) and the APL program show few sites of their own: C4 has 2, both in its loaders' `parseRow` (`FlatData`); the APL program has 3, two in `FlatData2`'s `parseRow` and one at `AplMgSyntax.fsi:1:2` (R-1428). Their vocabularies show 0. The model files also show 0 sites, but some of their declarations crash the checker: C4's `rmsn_b`, `step` and `adam`, and the APL program's `rmsn_b` and `sm_b`. Each crash is R-1346's internal error, at a refused `+`, `-` or `×` between arrays without sizes. The vocabularies' own declarations cleared the other sites of the models: the index bound, the ring bound, and `DOT`, `view`, `gather`, number-times-array and `outerLt` at unsized types. No declaration can clear `+`, `-` or `×` between two unsized arrays, because the Meet Rule refuses it (F-478). Some forms check without error: the numeral powers, `1.0 s` (checked at `RR64`'s product), `matShape`'s `if` of pairs, and `matOffset`'s sum.

**Conditions:** Counted once on `2bf480581b` (C5 on `d78f3e4b8f`), with the same counts on `c6e938ed7d`. Every count is a floor. The checker stops reading a declaration at its first refusal, and `sites.py` counts a crash (`DECL-CRASH`) as no site.

**Consequence:** Do not try to clear the remaining stops with vocabulary declarations. The lines `MicroGptFlat.fss:27`, `:52`, `:72` and `MicroGptApl.fss:46`, `:48`, and the `+`, `-` and products behind them in `step` and `adam`, need sized array types. That is a change to model text, which is the curator's to decide (P-87, decision D), so a worker must not make it. Expect more errors behind the crashes. A copy of C4 sized from a generic object's `nat` parameters reaches 0 (F-450).

**Evidence:** One run of `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `plan-39/probes/static-hyperparameters/sites.py`. No test checks it. The detail is in `rung-model-vocabularies-checker/REPORT.md`.

**Could not resolve:**
- "C4, the flat program, and the APL program" (headline): this reads as three programs. The skill says C4 is the flat program, so there are two. Unclear wording.
- The headline's "stop at their models' `+`, `-` and `×`" and the body's "`MicroGptFlat` 0" read as contradictory. The stop is a crash that counts as no site, but I found that only through the later "each count is a floor" sentence. Unclear wording.
- "decision D": a label that the entry glosses only as "its sized array types", and that the skill does not define. Unclear wording.
- "the index bound at each generic declaration over an index" and "the library's ring bound where an element type reaches `Vector` or `Matrix`": the entry does not say which bounds these are (`I extends Index`? `T extends MultiplicativeRing[\T\]`?) or what "reaches" means. Unclear wording.
- "the numeral powers": the entry does not say which expressions. Unclear wording.
- "the grammar's function expressions": the entry does not say which grammar (the APL program's DSL in `AplMgSyntax`?) or what a function expression is there. A language concept I lack.
- "`MicroGptFlatQuick` none" beside the other files' "0": I cannot tell whether "none" means something else (no crash either). Unclear wording.

## F-119

**Established:** The library's scalar extension is 16 generic declarations. They are `+`, `-`, `MIN` and `MAX`, each in both orders, between an `Array[\T,I\]` and a scalar `T` (answering the unsized `Array`) and between a `Matrix[\T,n,m\]` and a `T` (answering the sized `Matrix`). Each has the bounds that the entry lists. Trait `Vector` also declares `+` and `-` with the vector first, as functional methods answering `Vector[\T,n\]` (`FortressLibrary.fsi:1790-1791`). The library does not declare the number-first `+` and `-` at a `Vector`, nor its `MIN` and `MAX`, because every way of writing them is refused:
- as top-level sized declarations, P-45's positional rule refuses them (F-75);
- as functional methods, walk refuses the number-first two beside `AdditiveGroup`'s `+` (R-1424);
- both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342).

**Conditions:** This describes the library's text. At a number type that a program declares, the `Vector` methods and the "four `Matrix` operators" behave as F-264 says. Walk checks a program's overloads against the library's only on a cold cache (F-269).

**Consequence:** A worker can rely on these declarations for arithmetic between an array and a number. Do not try to add the missing `Vector` forms: each known way is refused. A pass of `tests/ArrayOperatorsBesideLibrary.fss` shows that its fixture's overloads coexist with the library only if the run started from an empty cache, so run it cold (`COLD_CACHE=1`).

**Evidence:** The bounds were read in `Library/FortressLibrary.fsi`. Five tests gate it. The detail is in `reviews/library-scalar-extension-review.md` and `rung-library-scalar-float/REPORT.md`.

**Could not resolve:**
- "The number-first `+` and `-` and `MIN` and `MAX` at a `Vector` are not declared" reads two ways: all four number-first, or the number-first `+` and `-` plus `MIN` and `MAX` in both orders. The next clause suggests the second, but the entry does not say so. Unclear wording.
- "P-45's positional rule": the entry does not state it and the skill does not define it. A record concept I lack.
- "under a method condition on the trait's parameter": I do not know what form this takes (a `where` clause on the method?). A language concept I lack.
- "the four `Matrix` operators": the entry lists eight `Matrix` declarations, so these could be four operators in both orders or four of the eight. Unclear wording.
- "behave as F-264 says": the entry does not give the behaviour, so on this point it does not stand alone.
- "`MINMAX`": an operator name that nothing else in the entry mentions (the library's `MIN_MAX`? a slip for `MIN` and `MAX`?). Unclear wording.

## F-143

**Established:** Under walk, a call can leave unfixed a type parameter whose bound names itself, as `mk()` for `mk[\T extends Cmp[\T\]\]()`. Walk then leaves the parameter open and prints it `OPEN`. The open type lies below every type, and every value matches it. A reduction or comprehension gets the open type only where neither its declared type nor its elements' join fixes it. When overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). In a probe, a method over an open `T` was the most specific and was chosen for every argument; no gated test holds this. A list comprehension at an open parameter returns its elements, and so does `List`'s range subscript with a stride other than 1 (F-476). The compiled checker refuses such a call. Which reading holds is the curator's to decide (R-1432).

**Conditions:** Walk only, at a self-bounded parameter that no argument fixes.

**Consequence:** The two paths diverge here, and the curator has not chosen. Do not build on either reading, and do not rely on the ungated "chosen for every argument" effect.

**Evidence:** The tests `InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`, and a probe recorded in a `SKEPTIC.md`.

**Could not resolve:**
- "R-663, contested": the entry does not say who contests it, or whether the behaviour is the rule or a defect. Unclear wording.
- "admits no more than it would at `BottomType`": I read this as being about specificity when overloads are ranked. It could also be about the values that a declaration accepts at run time. Unclear wording.
- "the rung's skeptic": neither "rung" nor "skeptic" is defined. I read them as a unit of work and its reviewer. A record term I lack.
- "answer their elements": I inferred "return the expected elements". The entry does not say what went wrong before. Unclear wording.

## F-290

**Established:** On climb batch 22's code, the distance stage's driver was run over the library components outside the distance, leaving out the compiler's three prelude files and `GeneratorLibrary`. It found 624 component errors in 30 of the 40 other components, at least 92 api errors in 10 apis, and 25 crashes. `Avl.fss` stops at name binding on both paths (R-830) and is not among the 40. Checked alone on that code, microGPT's imports gave `System` 2 errors and `FortressAst` 1. Later `System` reads 0 on `832f7d0d91` (F-321), and `File` and `FileSupport` read 0 (F-475). None of the three is among the distance's fourteen components. `CovariantCollection` and `OneShotFlag` joined the fourteen at batch 22c, and read 0 there.

**Conditions:** Measured once, at batch 22, except the later reads of `System`, `File` and `FileSupport`. An api is counted only up to its first failing stage, so the api count is a floor.

**Consequence:** A distance of 0 does not mean that the whole library checks. A component outside the fourteen can still hold errors, and a program that imports one can be refused. Except for the later reads, the numbers are as old as batch 22.

**Evidence:** One measurement and no test. The detail is in `plan-31/probes/model-closure-check.md`, `reviews/phase3-exit/zero-audit.md`, `rung-system-natives/REPORT.md` and `reviews/batch-28-review.md`.

**Could not resolve:**
- "outside the twelve" against "the distance's fourteen": I reconstruct that the distance had twelve components at batch 22 and fourteen from 22c, with the two named components added. The entry does not say so. Unclear wording.
- "40 other components": two of these 40 are now among the fourteen, so I cannot tell whether 38 remain outside today. Unclear wording.
- `FortressAst`'s 1 error: the entry does not say whether it still stands on current code, though microGPT imports `FortressAst`. The limit is unstated.

## F-344

**Established:** Under walk, wherever walk infers a static argument, a value of `FlatString`, `CatString`, `EmptyString` or `SubString` is read at trait `String`, and a `Ratio` at `QQ`. This holds inside tuple types too, so `Cell("s")` is a `Cell[\String\]` and `Cell(q)` is a `Cell[\QQ\]`. Walk's type text and its `ilkName` also give the trait: `"Hello".ilkName` is `String`. Walk recognizes these five types by the component that declares them (`LanguageTypes.java`). `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names and need no such reading (F-379). The entry says that the compiled path names the five the same way (F-123).

**Conditions:** Walk's inference of static arguments, its type text and its ilk.

**Consequence:** To tell the four string objects apart, use a `typecase`, not `ilkName`. Expect `Cell[\String\]`, not `Cell[\FlatString\]`.

**Evidence:** The tests `StringIlkWalk`, `RatioReadAtQQWalk` and `LanguageTypeInstancesWalk`, and the code that the entry names.

**Could not resolve:**
- "the compiled path names them so too (F-123, …)": this conflicts with the skill. `references/interpreter.md` says that "The compiled path under the one library still gives the object's name (ledger R-1388)." The entry does not say which holds, or whether F-123 covers only the prelude. Conflict with the skill.
- "Walk's type text": I cannot tell which text this is (the printed type in messages? `typeOf`?). Unclear wording.
- "tells the pieces of a string apart": I take "pieces" to mean the four string objects, but it could also mean substrings. Unclear wording.
- "`EvaluatorBase`'s three reads": the entry does not say which reads. Unclear wording.
- The five numbers listed leave out `NN32` and `RR32`. The entry does not say whether they need the reading. The limit is unstated.

## F-354

**Established:** Comparing jars cannot show that a change of the compiler left the compiled code unchanged. Two compiles of one source by different builds can give different bytes, because the order in which some classes' bridge methods and a generic function class's locals are written follows the JVM's identity hashes (R-996). A dispatch method's tests, a trait's forwarders and a component class's closure-table fields now take a fixed order: by name, then line and column. A tie in that order could come only from an orphaned functional method; this was read in the code, and no run shows it. The measurements:

| Code | Compiles compared | Result |
|---|---|---|
| `832f7d0d91` | two cold compiles by one build | equal classes |
| `832f7d0d91` with probe Y's patch | two compiles of `CompilerBuiltin` by one build | 16 of 312 classes differ |
| `85e5eb1568` (before the closure-table order) | two cold compiles by one build, one under `-XX:hashCode=0` | 3 of 241 classes differ in `CompilerBuiltin`; 37 of 2,189 across the fourteen components |

Read in the code, the orders that still follow the hashes change the bytes but not which method runs. Dispatch arms of which neither is more specific are ordered by `ARM_ORDER`, so a pair that the checker wrongly accepts (R-918) runs the same method in every build.

**Conditions:** The claim that no running method changes rests on reading the code. The measurements are on the commits named.

**Consequence:** Show that the prelude is undisturbed by tests, not by comparing bytes. A result that depends on the order can come and go between builds.

**Evidence:** `rung-compiled-exits-tasks/REPORT.md` and `probes/probe-y.md` for the measurements, `reviews/batch-39c-review.md` for the reading, and `rung-compiled-generic-functional/SKEPTIC.md` for the tie.

**Could not resolve:**
- One build's cold compiles are said to agree "since the default identity hash is the same sequence in each run", yet with probe Y's patch "two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes". The entry does not say whether those compiles were cold, or whether the patch itself added the variation. A missing condition.
- "the method that a pair the checker accepts against the rules of overloading runs, as R-918's": hard to parse. "Accepts against the rules" can mean "in breach of" or "as judged by". I took "in breach of". Unclear wording.
- "a result that depends on the order can come and go between builds": the earlier sentences say that the remaining hash orders change no running method and that dispatch order is fixed. I cannot tell which order such a result depends on. Unclear wording.
- "probe Y" is not defined. "An orphaned functional method, cloned from another file's trait for an `opr` parameter" is a compiler concept I lack.

## F-368

**Established:** Under walk, an array literal becomes a library array at the element type that its place declares. These places declare it: a typed binding, a top-level variable, a field, a parameter, an assignment, a declared return type, and a tuple element whose tuple type names an array type. Without a declared type, the literal is built at the narrowest type that holds its elements, and else at their join.

As a call's argument, the literal is built at the parameter's type when that type converts it, so `sumA([1 2 3])` builds at `RR64`. An overloaded call builds it at its elements' default before it chooses a declaration.

A `var` bound to a literal in a block is mutable. A top-level literal is built in its variable's cell when the cell is first forced, so a reader above the declaration and an importer both see the array. The declared size is checked at the top level and in a block, with one message. Such lines do not compile, because the code generator has no case for an array literal (R-1245).

Static arguments: a literal's one written static argument is its element type, as in `[[\RR64\] 1 2 3]`. Walk refuses any other static arguments, although P-185 also accepts the array type's whole list.

Rank 3: a row's elements lie on index 1 and the planes on index 2, which builds P-184.

Walk departs from the specification in three ways: a typed value beside a numeral that does not convert to its type (R-1413), the join where no type is narrowest (R-1414), and an untyped literal of arrays (R-1412).

**Conditions:** Walk only.

**Consequence:** Under walk, a model table can be a typed top-level literal, but such a line does not compile. Under walk, write only the element type as a literal's static argument. An untyped literal whose elements are arrays stops.

**Evidence:** Nine tests, and the code named: `Coercions.coerce`, `coerceTuple`, `Numerals.pasteDefault`, `LHSEvaluator.topLevelArray` and others.

**Could not resolve:**
- "Inside a tuple bound at a tuple type, also over an `if`": I cannot tell what "over an `if`" means (the tuple as the value of an `if`'s branches?). Unclear wording.
- "where P-185 … also accepts the array type's whole list": I read "where" as "whereas", so walk departs from P-185 here. The entry cites no ledger row or test for this departure. A missing limit.
- "a row's elements on index 1 and its planes on index 2": I infer that index 0 runs over the rows, but the entry does not say so. Minor.
- "which the text pastes": I read "pastes" as the specification's joining of array elements. A language term I lack.

## F-448

**Established:** Against the one library, the compiled checker types an array literal of numerals, also one with typed elements, at its expected array type's element type when one exists. Otherwise its elements meet by the join rule (F-380). So `[k 2 3]` for `k: ZZ32` is a `ZZ32` literal, and `g: RR64[3] = [0 1 3]`, `q: QQ[2] = [0.5 1.5]` and `t: (RR64[2], ZZ32) = ([1 2], 3)` are accepted. A negated numeral, as in `[-1 2 3]`, passes both `compile`'s checker and `typecheck`'s. Two forms are refused:
- a literal passed at a parameter of a wider element type, as `sumA([1 2 3])` (R-1378);
- the element type written alone, as `[[\RR64\] 1 2 3]`, which P-185 accepts (R-1410).

None of this is compiled to code, because the code generator has no case for an array literal (R-1245).

**Conditions:** The one library, and the checker only.

**Consequence:** On the compiled path, array literals can be checked but not run. Avoid the element-type-alone form and a literal passed at a wider element type. Both are known gaps.

**Evidence:** Checker-only tests, among them the expected failure `XXXArrayLiteralElementTypeArgChecker`, the numerals audit's runs, and the code named in `Misc.scala` and `Functionals.scala`.

**Could not resolve:**
- "where one reaches it": I read this as "where the context supplies an expected type". Minor.
- Nothing else blocked.

## F-443

**Established:** Against the one library, some programs that walk runs fail on the compiled path in one of three ways.

They die at run time:
- reading a `String` through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357);
- `StrictEquivalenceRuleWalk.fss`, at `=` on a pair of numerals (R-1380);
- `AnyList`'s `||` of two lists of different element types (R-1430).

They give another value: `tupS((z, w))` with a `ZZ32` and a `ZZ64` element leaves the `ZZ32` unconverted (R-1379).

The checker refuses them:
- `l[#]` on a `List` or `PureList` (R-1273, R-1159) and `l[1#2]` on a `List` (R-1283);
- a program that imports `QuickCheck` (R-1233);
- a numeral at a parameter whose trait type the numeral's default extends, beside a declaration that a coercion reaches (R-1277);
- `truncate(-2.5)` (R-1396);
- a literal passed at a parameter of a wider element type (R-1378);
- a call that leaves a self-bounded parameter unfixed (R-1432);
- under both libraries, the order on pairs whose elements at one position are numerals of two defaults (R-1380).

A built-in type carried by a hand-written Java class has two names at run time; no program shows it (R-995). A rehearsal of the switch-over met its walls one behind another.

**Conditions:** The compiled path with the one library, except the rows marked "both libraries".

**Consequence:** Expect these failures before relying on a compiled run of these constructs. A fix of one wall can expose another behind it.

**Evidence:** Each row's reproducer where it has one. R-1378 to R-1380 at step 7 of batch 39b's gate, R-1396 at batch 39c's, R-1430 and R-1432 at batch 40's. R-1283 has no reproducer, and no program shows R-995. The rehearsal was observed in a scratch tree.

**Could not resolve:**
- "where walk answers a list of the three elements": the entry does not give the example, so I cannot tell which three elements. Unclear wording.
- "typed at `Indexed`'s": I cannot tell whether this means typed at `Indexed`'s subscript declaration. Unclear wording.
- "A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time": the entry does not say what the two names are or where the difference matters. A compiler concept I lack.
- R-1380 is cited both for a run-time death and for a refusal under both libraries. I cannot tell whether it is one defect or two. Minor.

## F-444

**Established:** On the compiled path, a call's overload set can hold declarations of more than one owner, the calling component and one or more apis. Then the checker also hands the code generator every visible declaration of the name below the chosen one. The caller's overload method dispatches over that set, and an imported arm names the exporting component's dispatch method (`OverloadSet.AmongApis`). A set of one owner keeps the direct call.

An api declaration can be dropped by the component's wider cover (F-282, P-182). A call or an arm that names such a declaration names the wider declaration above it instead, and casts the result back. A generic declaration at the cover is instantiated at the dropped declaration's parameter types.

Some cases are not handled:
- a call of a functional or dotted method;
- a generic declaration whose static parameters the call does not fix;
- a varargs or tuple-parameter declaration at the cover;
- dispatch arms and forwarders at a generic declaration at the cover (read in the code only);
- a call that writes static arguments (R-1257).

In some cases the checker's set of applicable candidates is kept as it is: a call whose chosen declaration takes static arguments, a call at which a varargs declaration is applicable, and a call with a type assumption. There, another component's more specific declarations are not reached (R-1306, R-1307, R-1308, R-1310).

**Conditions:** The compiled path, as the entry describes.

**Consequence:** A compiled call can run another component's declaration. An api's covered declaration has no method of its own to call.

**Evidence:** 11 `compiler_tests` and 3 `one_library_tests`. The detail is in the `rung-compiled-dispatch-components` `REPORT.md` and `SKEPTIC.md`, and in `plan-39/probes/owed-rows`.

**Could not resolve:**
- "names an api's uncovered declaration in place of one that the api's cover drops" and "the cover's uncovered declaration above it": calling the declaration that does the covering "uncovered" reads backwards. I took it as the wider declaration that the cover keeps. Unclear wording.
- "for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`)": I cannot parse which method is generated, or when. Unclear wording.
- "a call that writes static arguments, which runs the plain declaration (R-1257)": I cannot tell which plain declaration this is, the api's dropped one or a non-generic one. Unclear wording.
- "type assumption": I take it to mean `asif`, from `compiler.md`'s "a call at an assumption". Minor.

## F-450

**Established:** A probe made a copy of C4 in `plan-39/probes/static-hyperparameters/c4s/`, with every array sized from the `nat` parameters of `object Gpt[\nEmbd, blockSize, nHead, headDim, vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`. The step and Adam are the object's methods. Sizes come from the object's parameters, arithmetic on them, a method's own size inferred from an argument, or witnesses such as `N[\nb nHead\]`. Under walk, the copy's loss, gradient and Adam state equal C4's to a difference of 0.0, in two variants: `MicroGptStatic`, where each call writes the view's shape, and `MicroGptViews`, with nine named, typed views. The compiled checker, with the one library, finds no error site in the copy, and finds errors planted at the end of `step`, `adam` and the training loop, so it read each body to its end. The model's own files are unchanged. The copy's model edits go to the curator as diffs (`c4s/*.diff`, P-87).

**Conditions:** Measured on code equal to `690f0eaa69`. The limits:
- the vocabulary is decision D's sized one;
- four more edits of the vocabulary and loaders, not about sizes, were needed;
- walk stops a generic method whose declared type does arithmetic on its own size (R-1337), so the corpus keys take their size at the call;
- relations between sizes are checked only at run time (R-767);
- a view's shape is written at its call.

On the compiled path, the vocabulary, the model and the loaders' import of `File` compile. A copy that reads no file reached the mask; whether a run passes the mask is not measured.

**Consequence:** Sized types clear the checker's sites, but a worker must not apply them to the model. The diffs wait for the curator (P-87, decision D). No full compiled run of the sized model has been shown.

**Evidence:** `c4s/walk.sh` passed 17 of 17 checks for each variant. F-58's count was run with this folder's `sites.py`. No test. The detail is in the probe's `REPORT.md`, sections 3 and 4.

**Could not resolve:**
- "decision D": a label defined in neither the entry nor the skill (as in F-58). Unclear wording.
- "four more edits of the copy's vocabulary and loaders, not about sizes": the entry does not say which edits, or whether any of them is also a model line under P-87. Unclear wording.
- "the corpus keys take their size as a static argument at the call": I do not know what the corpus keys are. Unclear wording.
- "what stops a run before the step is not measured": this reads two ways. Either a run is known to stop and its cause is not measured, or whether a run stops at all is not measured. Unclear wording.
- "a witness made at those sizes": I took a witness to be a `NatParam`-like value that carries a size (`compiler.md`'s `N[\n\]`). Minor.

## F-456

**Established:** On the compiled path, with both libraries, the checker can open a value to its size at a call: the value's trait has a `comprises` clause that lists a type at a `where`-clause size (F-270). At such a call, the code generator instantiates the callee at run time. It loads the callee's template through `RTHelpers.loadClosureClass`, with the opened size's descriptor read off the argument and the other static arguments' descriptors pushed. A static parameter of the enclosing generic is pushed through `CONST.RTTI`. No class name holds the opened size: a type that names it is written at its nearest supertype that names none. So these run: `array[\E\](n)` at a size computed at run time, a growing list, the ten ladder programs that stopped at load (`V01Vec`, `V20Heads`), and `array[\(ZZ32,String)\](m)`.

**Conditions:** These limits were shown by runs:
- a value returned at a type that names the opened size dies at a later dotted or functional call (R-1369);
- the checker refuses such a call as a juxtaposition operand (R-1370).

These limits were read in the code:
- an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter, dies at load;
- no table caches the instance between calls, and the cost is not measured.

**Consequence:** A static argument of the enclosing generic has no RTTI class of its own name: `E$RTTIc` does not exist. Push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites.

**Evidence:** The tests `NatOpenRun`, `OneLibraryRunArrayRunTimeSize` and `OneLibraryRunListGrow`. The ten ladder programs were observed once at `ac5c0f3140`. The detail is in `rung-compiled-pair-read-run-size/REPORT.md`.

**Could not resolve:**
- "or a size expression": I take it to mean a static argument written as arithmetic, as in `nb nHead`. Minor.
- "the compile ladder": a record term that is not defined. Not blocking.
- Otherwise clear.

## F-473

**Established:** On the compiled path, with both libraries, an overloaded function can be passed as a value to a call's parameter of arrow type. The reference then runs the most specific declaration without static parameters whose domain holds the parameter's domain, named by that member's class and plain method. The plain method is the member itself, or the dispatch among it and the declarations below it. So a value received at `Any -> ZZ32` runs `hh(x: ZZ32)` on a `ZZ32`. An api member that the cover drops is named by the declaration above it and cast. A forked argument works too.

Where no call's parameter receives the reference (`f = hh`, `g: ZZ32 -> ZZ32 = hh`, a parameter of type `Any`), the value is the whole overloaded function at its one arity. A variable's declared type is not read. The limits:
- declarations of several arities, a generic one or a varargs one are refused (R-1420);
- held in a top-level variable or a captured local, it dies at run time (R-1421);
- returned at an arrow type, it dies where its result is called (R-1422);
- a generic member is never taken, and the checker refuses the reference unless a plain declaration fits (R-1009).

**Conditions:** The compiled path, and a reference received by a call's parameter of arrow type.

**Consequence:** Pass an overloaded function directly as an argument. Do not store it in a top-level variable or a captured local, or return it.

**Evidence:** The tests `OverloadedFnValue`, `OneLibraryRunOverloadedFunctionArgument` and `OneLibraryRunLibraryFunctionValue`. The detail is in `rung-compiled-generic-functional/REPORT.md` and its `SKEPTIC.md`.

**Could not resolve:**
- "cast at a call through a local variable that holds it and where it is bound or passed at an arrow type": this reads two ways. The value is cast either in two places (at a call through a local, and where it is bound or passed), or only where both hold. Unclear wording.
- "declarations of several numbers … are refused (R-1420)": the entry does not say whether the checker or the code generator refuses them. I read "several numbers" as several arities. Unclear wording.

## F-475

**Established:** Under the one library, a program that imports `File` compiles, links and runs. `File` and `FileSupport` pass every stage of the compiled checker. `FileReadStream` reads a file by `readLine`, by `lines()` and by `characters()`. The api declares `characters()` at `Generator[\Char\]`, and `FileReadStream` as `extends { ReadStream, FileStream }` with no members restated. `FileSupport.fss` reads `eof` and `ready` as getters.

**Conditions:** The parallel generator `lines()` under a `SUM` was run compiled only once (25 lines counted), with no test. `File` and `FileSupport` stay outside the distance's fourteen.

**Consequence:** The model's loaders can import `File` on the compiled path. A regression in these two components shows only at "the link of every gate", not in the distance.

**Evidence:** The test `OneLibraryFileRead`. The detail is in `rung-library-loaders-comprehension/REPORT.md`, section 2.

**Could not resolve:**
- "checked by the link of every gate": I cannot tell which step of the gate "the link" is. Unclear wording.

## F-476

**Established:** In a comprehension, `covariantCompr[\T,R\]` makes each element's singleton at its own `T`: `fn (a: T) => Singleton[\T\](a)`. The plain `CVSingleton(a: Any)` stays for other callers. So, compiled under the one library, a list comprehension returns its elements. Under walk, the covariant collection joins values of two instantiations of one generic object: a comprehension of matrices of two sizes holds both. A list comprehension at an open parameter returns its elements (F-143). A comprehension of two objects with no narrowest common supertype gives a list at `Any`.

**Conditions:** Both paths, as each claim states.

**Consequence:** Comprehensions are usable on the compiled path under the one library. Their mixed element types join as stated.

**Evidence:** The tests `OneLibraryListComprehension`, `CovariantCollectionArmsWalk.fss` and `OpenParameterListComprehensionWalk.fss`.

**Could not resolve:**
- "at its own static argument `T`": "its own" could mean each element's run-time type. The quoted code shows that it is `covariantCompr`'s `T`. Minor.

## F-477

**Established:** On the compiled path, with both libraries, the run time forms a static argument from a run-time descriptor and names it as the code generator names the type: `Tuple⟦…⟧` for a tuple, and `Arrow⟦D,R⟧` for an arrow. An arrow's domain is one type, the snowman for none, and a tuple for several. A payload object's RTTI is named by its payload class. `RTHelpers` reads `className()` and nothing else. `ConcreteTuple` and `AbstractArrow` stay the stems of the value classes. So these run: `|ms|` and `seq(ms)` over varargs arrays of matrices or functions, `|_|` of a list of pairs, and `array[\(ZZ32,String)\](m)`.

**Conditions:** A dispatch that reads an RTTI at a tuple or arrow static argument dies (R-1300). An exception in an RTTI's initialisation reaches the program as another exception (R-1426).

**Consequence:** `className()` gives a static argument's name, not a class's stem. A new kind of descriptor must write the code generator's name for its type there.

**Evidence:** The tests `OneLibraryRunTupleIndexedArrays`, `OneLibraryRunArrowIndexedArrays` and `OneLibraryRunOpenedSizeTupleElement`.

**Could not resolve:**
- "the snowman for none": I read it as the `☃` character, which names an empty domain. A compiler term the skill lacks. Minor.
- Otherwise clear.

## F-478

**Established:** `+` and `-` between two arrays whose types carry no size break the Meet Rule beside `AdditiveGroup[\X\]`'s functional operator of the same name. `×` and juxtaposition break it beside `MultiplicativeRing[\X\]`'s. This holds at `Array[\E,I\]` for any element type and index, because an unsized array type excludes neither trait, so a type could extend both and no declaration covers the meet.

It does not hold:
- between an array and a number, because the number pins the trait's parameter (P-157);
- at `Vector`, `Matrix` and `Array3`, which exclude `AnyMultiplicativeRing`;
- for `Vector`'s and `Matrix`'s own `+`.

Against the library, neither path refuses such a pair. The checker applies only the No Duplicates Rule there (R-918), and walk does not check a single program declaration of a library operator name (F-269, R-1427). So a vocabulary that declares such an operator passes both paths on an invalid overloading. C4's own `×` over unsized arrays (`FlatArrays.fss:25`) is such a pair.

**Conditions:** Inside one component, both paths refuse the shape. Across the library, both accept it. Measured on `2bf480581b`.

**Consequence:** Do not clear the checker's sites by declaring such operators. The models' arrays need sizes in their types instead (decision D, P-87).

**Evidence:** The probes in `rung-model-vocabularies-checker/probes/meet/` ('Invalid overloading of OTIMES'; walk with empty caches, 'fails the Meet Rule'), and the test `XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`.

**Could not resolve:**
- C4's `×` at `FlatArrays.fss:25` is called an invalid overloading. The entry does not say whether a worker should remove or change it, or leave it until decision D. The open work is unstated.
- Otherwise clear.

## F-479

**Established:** A vocabulary's `DOT`, number-by-vector or number-by-matrix declaration at unsized arrays is valid beside the library's sized generic ones only when it is generic in the element type, with the library's bound. At `RR64` alone, it overlaps the library's `DOT[\T, nat n\]` at `RR64` with nothing at the meet, which the Meet Rule refuses. Both paths refuse that inside one component, and both accept it against the library (R-918, R-1429). Generic in `T`, it contains the library's sized declarations, and the pair is valid. The number-by-array products need one declaration per rank (F-75). C4's and the APL program's vocabularies declare them this way. Their `DOT` between arrays of different run-time sizes gives the dot of the longer array's prefix, or dies with `ArrayIndexOutOfBoundsException` in the other order.

**Conditions:** Walk was run with empty caches. The checker was run as `FORTRESS_LIBRARY=one bin/fortress typecheck`.

**Consequence:** Declare such vocabulary operators generic in the element type, and one per rank for the products. The vocabularies' `DOT` does not check sizes.

**Evidence:** In `probes/meet/`, `SkDotCopy.fss` and `SkJuxCopy.fss` are refused and `SkDotCopyGen.fss` and `SkJuxCopyGen2.fss` accepted. The size runs are in `probes/skeptic/SkDotMismatch*.fss`. The detail is in the rung's `REPORT.md`, `SKEPTIC.md` and `JUDGE.md`.

**Could not resolve:**
- "both paths refuse it in one component, though both accept it against the library (R-918; R-1429, walk's number-by-array case)": the evidence says that walk loads `SkJuxCopy`, so R-1429 is an exception to the in-one-component refusal. But the parenthesis sits after the clause about the library. Unclear wording.
- "F-75, the checker's positional rule": the rule is not stated (as in F-119). A record concept I lack.
- "answers the dot of the longer one's prefix, or dies … in the other order": the entry does not say which argument order gives which result. Unclear wording.

## F-429

**Established:** On both paths, an import adds an api's declarations of a name to the importing unit's overload set, beside the unit's own and the library's. This is the set that P-181 asks for.

On the compiled checker:
- an on-demand import adds an api's declarations once, and leaves out names that its `except` clause lists;
- a name that two or more apis bring only by on-demand imports is judged as one set, so duplicates and Meet Rule breaks are refused;
- a unit's own declarations are judged against the implicit library's by the No Duplicates Rule only (R-918). So a component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused, 'There are multiple declarations of'.

Under walk:
- a unit's library operator name is checked only when the unit declares two or more of it, and only on a cold cache (F-269, R-1425, R-1427);
- an api's single declaration of a name is not compared with any other (`BuildTopLevelEnvironments.java:179`). So two imports of one signature load (R-1147), and two on-demand imports with nothing at their meet load (R-1267). Checking it would refuse `QuickCheck.fss` and two team tests (R-1287, R-1288);
- where the unit never refers to the name, its own set is checked alone (R-1146).

On both paths: an import alias binds nothing (R-1181); an on-demand api's declaration of a name that the unit imports by name from another api is still read (R-813); and an `except` that lists an infix operator leaves it imported (R-814).

`AplCore`'s `≡` and `≢` join the library's under walk. Booleans give `false` and `true`. On an empty cache, walk refuses `AplCore` at its `<` (R-342). Nothing gated imports `AplCore`.

**Conditions:** As each clause states. The `AplCore` run was on a filled cache.

**Consequence:** Do not declare a component's own operator or function at a library declaration's exact parameter types: name it otherwise. Walk's acceptance of duplicate or meetless imports is a defect, not a rule. Do not import `AplCore` in a program that must pass on a cold cache.

**Evidence:** The `compiler_tests` and walk tests named, five of them expected failures. The `AplCore` run was observed, with no test.

**Could not resolve:**
- "compares the declarations of an imported overloaded name": I cannot tell whether they are compared with each other or with the unit's own. Unclear wording.
- "the walk cover by `tests/ImportedCoverMeetRuleWalk.fss`": I take "the walk cover" to mean the claim that walk uses imported declarations as covers. Minor.
- "a component's own `opr`, function or `assert`": I do not know what makes `assert` a separate kind of declaration here. Minor.

## P-30

**Decided:** After a batch, microGPT's check under walk, the three quick programs, must take less than two minutes. Each program's time is also compared with its own time at the last landing, to spot a major performance regression.

**Applies:** At the commit stage of each batch, run as `explorations/coordinator/tools/mg-run.sh`, outside the gate. It covers the quick programs only: about two forward-and-backward passes each, checked against reference values.

**Requires:** Run `mg-run.sh` at the commit stage. Check that the three finish within two minutes. Check that each program runs about as fast as at the last landing.

**Unfinished:** Nothing stated.

**Could not resolve:**
- "the run of all three quick programs": the entry does not say whether the two minutes is the wall time of the three run at once. The skill (`interpreter.md`) says that `mg-run.sh` runs them in parallel, so I take wall time. Unclear wording, which the skill resolves.
- "about as fast": no tolerance is given. The entry does not say what counts as a major regression, or what the worker must do when the limit or the comparison fails (stop the landing? report?). Unclear wording.
- The thread count is not stated. The skill gives a default of 1, and the `F-?1` entry shows that the count changes the times. A missing condition.
- "against its own last run" and "as it ran at the last landing": I take these to be the same run. Minor.

## P-88

**Decided:** The model's vocabulary does not declare `+`, `-` or `MAX` between an array and a scalar, in either order (six operators). The library serves them, through its scalar-extension block in `Library/FortressLibrary.fss` and `Vector`'s own `+` and `-` with a number. The vocabulary's diagonal matrix, `Diag`, extends `Matrix` and overrides `mul`, so `diag(v) m` scales the rows of `m` without forming the matrix. The general product costs 13 to 54 times as much (R-299).

**Applies:** To "the model's vocabulary".

**Requires:** Do not declare those six operators in the vocabulary. Keep `Diag`'s own `mul`. Do not define a read-only matrix trait in the vocabulary: it belongs in the library.

**Unfinished:** A read-only matrix trait in the library, `ReadableArray2`, for `Array2` to extend as `Array1` extends `ReadableArray1` (R-798).

**Could not resolve:**
- "The model's vocabulary": the entry does not say which of the three programs' vocabularies this is (C4's `FlatArrays`, C5's `lib/`, the APL program's `FlatArrays2`), or which of them holds `Diag`. Unclear wording.
- `MIN`: the library's block also declares `MIN` (F-119), but the position does not name it. I cannot tell whether a vocabulary may declare `MIN`. The limit is unstated.

## P-185

**Decided:** An array literal's written static arguments may be either the element type alone, as in `[[\RR64\] 1 2 3]`, or the array type's whole list, as in `[[\RR64, 0, 3\] 1 2 3]`. A whole list is accepted only if its lower bounds (0) and sizes match the literal's own. So `[[\RR64, 0, 4\] 1 2 3]` is refused, and so is a lower bound of 1. At rank 2, the whole list has five arguments. Walk and the compiled checker must accept the same forms. The reason: the specification gives the form but not its meaning, and the team wrote both readings, in a 2008 walk test and a 2009 checker case.

**Applies:** To any array literal with written static arguments, on both paths.

**Requires:** Both paths accept both forms, and refuse a whole list that does not match the literal.

**Unfinished:** The compiled checker refuses the element-type-alone form (R-1410).

**Could not resolve:**
- The entry names only the checker's gap. F-368 says that walk refuses every written static argument other than the element type, which is the whole-list form. The position does not mention this, so read alone it suggests that walk complies. A missing limit.
- Otherwise clear.

## F-?1

**Established:** Under walk, at `FORTRESS_THREADS=1`, one quick microGPT program keeps about two cores busy (1.93 to 2.07). The CPU time divides as follows:

| Threads | CPU time |
|---|---|
| walk's main thread and its one pool worker | 22 to 30 s |
| the JVM's compiler threads | 20 to 31 s |
| the garbage collector | 2 to 4 s |

So the three quick programs, run at once, ask for about six of the machine's four cores, and each one's time depends on the other two. At `FORTRESS_THREADS=4`, each program took about twice as long as at one thread:

| Program | 4 threads | 1 thread |
|---|---|---|
| APL | 63 s | 32 s |
| C4 | 56 s | 25 s |
| C5 | 32 s | 23 s |

The pool of four ran 11 to 13 threads with CPU, and used 57 to 84 s of system CPU. The cause is not known.

**Conditions:** Observed on `f7f7f7edc4`, on a 2.30 GHz host, under loads of 2 to 8: once at one thread and twice at four.

**Consequence:** A higher thread count does not speed the walk check, so run it at one thread. When comparing times under P-30, expect the three programs, and any other load, to interfere.

**Evidence:** Observed runs, with no test. The detail is in `perf-probes/walk-check-time/REPORT.md`, section 5.

**Could not resolve:**
- "F-?1": a placeholder id. The entry has no number yet.
- "about twice its time": C5's 32 s against 23 s is about 1.4 times. Unclear wording.
- "each program alone" against "under loads of 2 to 8": I cannot tell whether "alone" means without the other two quick programs, with other load present. Unclear wording.
- "Its two timed steps took no longer": the entry does not say which steps these are (the two forward-and-backward passes?). Unclear wording.
