<!-- Brief E, part 2, round 2's chunk on inference, second worker's share: fifteen entries (F-344, F-364, F-365, F-114, F-137, F-141, F-143, F-144, F-228, F-248, F-367, F-173, F-271, F-273, F-300) reviewed one by one in the page's register, for the page "Pilot entries reviewed". -->

# Part 2, round 2: the chunk on inference (second share)

Fifteen entries: F-344, F-364, F-365, F-114, F-137, F-141, F-143, F-144, F-228, F-248, F-367, F-173, F-271, F-273 and F-300. Each section is one item of the page. It holds the five points of the brief, then its references, which stay outside the item's Select range. The old text is the entry as `FACTS.md` holds it now, which is the text that the pilot's round 2 quotes as "Old". The character counts are of the entry's line without its leading "- ", as in the first share. "The hand rewrite" is the writers' round 2; "the workflow's rewrite" is the clarity workflow's chunk "inference", which rewrote five of these entries and left the other ten as they are.

Reading of the evidence: each claim below was checked in the code, the specification, the skills or the ledger, at `main` on 2026-11-29. The coordinator ran two things on the tree, both under walk, at `2a279e1241`: the five examples of the specification's library folder (F-114), and a probe of dispatch on an open type parameter (F-143). Where a fix "looks small", the coordinator read the ledger row and the code it names, and did not try the fix.

## F-344, string values read as `String` under walk

**1. What it says.** A Fortress string is, at run time, one of four library objects: `FlatString` for a plain string, `CatString` for two strings joined, `EmptyString`, and `SubString` for a slice. All four extend the trait `String`. Walk, the interpreter, has no static types, so it infers a call's static arguments (the types in `[\ \]`) from the run-time types of the arguments. Without a special case, `Cell("s")` would become a `Cell[\FlatString\]`, and a variable declared `Cell[\String\]` would refuse it, since generic types never convert one into the other. Walk therefore reads each of the four objects as `String` when it infers, and prints it as `String`. Only `ilkName`, which gives a value's run-time type name, still says `FlatString`.

```
c: Cell[\String\] = Cell("s")    (* runs: Cell("s") is a Cell[\String\] *)
println("s".ilkName)             (* FlatString *)
```

The entry adds that numbers need no such reading: `Cell(3)` is a `Cell[\ZZ32\]`.

**2. Is it news?** No. The behaviour is the one a programmer expects, and the one the compiled path gives from the static type of a string literal. The entry tells how walk reaches the expected answer. The part on numbers also states an expected answer.

**3. Is it a defect carried as text?** No. No ledger row names it, and the entry names no defect.

**4. What a worker does differently.** Nothing found. A test that prints a type sees `String`, as a reader expects.

**5. Verdict.** Leaves FACTS, because its home holds it: the class comment of walk's `LanguageTypes` says the same in four lines, the rung's report holds the detail, and a gated test guards it. It leaves 0 of the old 848 characters. The hand rewrite kept 760; the workflow left it as it is.

References:
1. `explorations/coordinator/FACTS.md:170`, F-344.
2. `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java:13-19`: "Walk reads a value's type through traitOf where it infers a static argument, and prints each of the four by its trait."
3. `ProjectFortress/tests/LanguageTypeInstancesWalk`; `explorations/compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why".
4. `evidence/pilot-2/round-2.md:279-294`; `evidence/pilot-workflow/chunks/inference/final.apply` has no F-344 line.

## F-364, the compiled checker fills in a reduction's static argument

**1. What it says.** A reduction is a big operator over clauses, such as `SUM[j <- 0#4] f(j)`. It may write its static argument, as `SUM[\RR64\][j <- 0#4] f(j)`, or leave it out. When it is left out, the compiled checker first tries the call as written. If that fails, it tries the expected type, the type that the context asks for, such as a variable's declared type. Then it tries the type of the body, `f(j)`. It keeps the first that type-checks. Walk reads a declared type in fewer places, so the two paths can give different answers.

```
huge(j: ZZ32): ZZ32 = 1073741824
meth(): RR64 = SUM[j <- 0#4] huge(j)
```

Compiled, the checker sums in `RR64`, and the answer is `4.294967296E9`. Under walk, a method's return type does not direct the sum, so walk sums in `ZZ32` and raises `IntegerOverflow`. The entry ends with three defects, each a ledger row, and one measurement on copies of the library and the model without their written arguments.

**2. Is it news?** Partly. The order of the attempts is a choice that the revival made: the specification types a reduction by the static type of its expression, and the checker builds that, the expected type first. The difference between the paths at a method's return type is a measured departure. The rest restates the entry's ledger rows.

**3. Is it a defect carried as text?** Yes, three. The row on walk's sum at a method's return type, a field, a top-level variable and an assignment (row 1008) is not small: walk has no static types. By inference, it closes when walk runs the checker after the switch-over, as the curator decided. The row on a big operator with two static parameters, such as `BIG MIN_MAX` (row 1007): the checker's code fills in one static parameter only; a medium change. The row on a type error in the body, reported as the big operator's refusal (row 1015): the checker reads the body in a trial checker that drops its errors. It is a fix of a message, and looks small by the row's text.

**4. What a worker does differently.** A program for both paths writes the static argument on a reduction at a method's return type, a field, a top-level variable or an assignment. This is the workaround of the row on walk's sum at a method's return type. By the curator's rule that a defect is fixed as the work goes, it lasts until that row is fixed.

**5. Verdict.** Shrinks to two sentences:

> The compiled checker gives a reduction that writes no static argument the instance of its expected type, else of its body's type, where the call as written fails, so `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker. Walk reads a declared type in fewer places, so a program for both paths writes the argument at a method's return type, a field, a top-level variable and an assignment.

With its pointers, its test and its report, it keeps 603 of the old 2,100 characters. The second sentence leaves once the row on walk's sum at a method's return type is fixed. The hand rewrite kept 1,638 and the workflow's 1,516.

References:
1. `FACTS.md`, F-364; `evidence/pilot-2/round-2.md:296-314`; `final.apply`, F-364.
2. Ledger rows 1008 (`explorations/fortress-gap-ledger.md:822`), 1007 (`:254`), 1015 (`:257`), printed with `facts-extract.sh 'ledger:N'`. Row 1007: "The checker writes a reduction's static argument only for a big operator with one static parameter" (`Functionals.scala:656-666`). Row 1015: "The body is read in a try checker, which drops its errors" (`Functionals.scala:700`).
3. POSITIONS P-12 (walk runs the checker after the switch-over), P-180 (a defect is fixed as the work goes).
4. The proposed line, with `Gated by compiler_tests/InferBigOperatorSelfBound` and its report pointer: 603 characters.

## F-365, the compiled checker and a generic function passed as a value

**1. What it says.** A generic function has static parameters, as `count[\F\](b: Box[\F\]): ZZ32`. A program can pass it as a value without writing `[\ \]`. The compiled checker then takes its static arguments from the arrow type, the function type, that receives the value. Where that arrow type does not fix a static parameter, the checker refuses the reference.

```
count[\F extends Object\](b: Box[\F\]): ZZ32 = 1
useOne(g: Box[\ZZ32\] -> ZZ32): ZZ32 = 0
useOne(count)       (* compiles: F = ZZ32 *)
g = count           (* no arrow type: refused where g is applied *)
```

The rest lists the checker's departures, each a ledger row, and says that no test compiles the model's form `rows(rmsn, x)`.

**2. Is it news?** Mostly no. The specification's paragraph "A reference to a generic function" states the same rule, the refusals included. The entry adds the departures, which the ledger holds. The claim on the model concerns a form that no model program has: neither microGPT program declares a generic `rmsn`, and the APL program applies a plain `rmsn` to each row with its own operator.

**3. Is it a defect carried as text?** Yes, four. The row on a name with a generic and a plain declaration (row 1009): a reference holds one list of static arguments for all its declarations, and the code generator has no case behind it; not small. The row on an untyped binding never applied (row 1010), which stops the checker: the row names the place of the fix, a refusal at the binding; small by the row's text. The row on a reference at a parameter of type `Any` (row 1012), which compiles and then dies with `NoClassDefFoundError`: the specification makes it a static error, so the fix is one more refusal; small by the row's text. The row on a generic trait's functional method passed as a value (row 1013), which dies with `NoSuchMethodError`: a gap of the code generator, size not judged.

**4. What a worker does differently.** Nothing found beyond the rows' workarounds: declare the variable's arrow type, or write the static argument. By the curator's rule, the rows on the untyped binding and on the reference at `Any` are fixes for the next batch that edits the checker's code for functions.

**5. Verdict.** Leaves FACTS, because its home holds it: the specification's paragraph holds the rule, the four rows hold the departures, and the test pattern guards it. It leaves 0 of the old 2,421 characters. The hand rewrite kept 2,197 and the workflow's 1,694.

References:
1. `FACTS.md`, F-365; `evidence/pilot-2/round-2.md:316-332`; `final.apply`, F-365.
2. `Specification/basic/inference.tex:227-250`, "A reference to a generic function": "A static parameter that the domain of the expected arrow type does not fix so is a static error, as is a reference whose expected type is not an arrow type or that has none".
3. Ledger rows 1009 (`fortress-gap-ledger.md:576`), 1010 (`:255`, "The refusal belongs at the binding, in `impls/Decls.scala`"), 1012 (`:256`), 1013 (`:1099`).
4. `grep -rln 'rmsn\[\\' explorations --include=*.fss` prints nothing. `explorations/apl/mg/MicroGptApl.fss:41` declares `rmsn(x: Array[\RR64,ZZ32\])`; `:84` writes `rmsn⍤1⊢X`. The test of the form is `ProjectFortress/tests/GenericFunctionRowLiftWalk.fss:24`, `rows(half, m)`.
5. `ProjectFortress/compiler_tests/*GenericFunctionAsValue*Compiled`.

## F-114, the specification's examples in the gate

**1. What it says.** The gate, the full check before a tree lands, has a step `ant testSpecData`. It runs under walk the examples extracted from the specification's text. It runs the 130 examples of three folders, and all of them pass. The entry also says that five of them pass only because walk leaves a type parameter open.

**2. Is it news?** It is a count of the gate, and the 130 holds: 71, 43 and 16 examples in the three folders. One number of the old text is wrong: the fourth folder, of the library's examples, holds five, not three, so the total is 135, not 133. The hand rewrite found this. The coordinator ran the five under walk on this tree. One runs. Two are refused for ambiguous type names, because they declare `Exception` and `CheckedException` beside the library's. Two are refused because their file names carry a second suffix, `.shadow` and `.compile`, which the component's name does not. The claim on the five examples that need an open parameter is unsettled; the hand round marked it so.

**3. Is it a defect carried as text?** No ledger row names it. The library's five never run. To add their folder to the runner is one line, but four of the five fail, two of them by how their files are named. It is not a one-line fix. The curator's rule that every example of the gate passes covers the three folders that run.

**4. What a worker does differently.** Nothing found. The skill's part on running tests already says what the step runs.

**5. Verdict.** Leaves FACTS, because its home holds it: the `fortress-repo` skill's part on running tests says the same in one sentence, the 130 examples of the three folders under walk, and its gate part names the step. It leaves 0 of the old 533 characters. The hand rewrite kept 349; the workflow left it as it is.

References:
1. `FACTS.md`, F-114; `evidence/pilot-2/round-2.md:334-348`.
2. `find SpecData/examples/<folder> -name '*.fss' | wc -l`: `advanced` 16, `basic` 71, `library` 5, `preliminaries` 43. `ProjectFortress/src/com/sun/fortress/tests/unit_tests/SpecDataJUTest.java:30-32` names the three folders.
3. `bin/fortress walk SpecData/examples/library/X.fss`, with the skill's setup lines, at `2a279e1241`: `ConditionalOps` exits 0; `ExceptionLibrary` and `Exceptions`, "Type name may refer to: CheckedException, FortressLibrary.CheckedException" (and `Exception`); `HelloWorld.shadow` and `Zeepf.compile`, "Component/API names must match their enclosing file names.", exit 1.
4. `.claude/skills/fortress-repo/references/tests-running.md:24`; `gate.md:40`; POSITIONS P-124.

## F-137, walk infers static arguments with coercion

**1. What it says.** A coercion is a declared conversion, such as `ZZ32` into `ZZ64`. Walk infers a generic call's static arguments with coercion. For `pick[\T\](x: T, y: T)`, a `ZZ32` and a `ZZ64` give `T = ZZ64`, and walk converts the `ZZ32`. A `ZZ64` and an `RR64` give the declared bound, since a `ZZ64` goes into `RR64` only when written out. Walk reads the run-time types of the arguments, because it has no static types. Where a variable's static type is wider than its value, the two paths pick different instances.

```
pick[\T extends Number\](x: T, y: T): T = x
pick(z, w)       (* z: ZZ32, w: ZZ64: T = ZZ64 *)
n: Number = z
m: Number = w
pick(n, m)       (* the compiled path starts from Number; walk from ZZ32 and ZZ64 *)
```

The entry then names two open defects and one case that nobody measured.

**2. Is it news?** Partly. The rule is the walk half of the curator's decision on mixed widths: a generic call with arguments of mixed widths infers, on both paths, the narrowest type into which its arguments convert. The tree does what the decision says. The news is the departure where a static type is wider than its value (row 509): under walk the answer depends on the values, not on the declared types. The curator's decision to let walk choose coercions from the run-time value until the switch-over makes it deliberate. The other claims restate two ledger rows, and one claim is an inference that nobody ran.

**3. Is it a defect carried as text?** The row on wider static types (row 509) is deliberate. It ends when walk runs the checker after the switch-over. The row on a typed binding that does not fix a static argument that only the result mentions (row 510), as `a: BoxK[\ZZ64\] = wrapK(3)` refused: the row names the repair, which passes the declared type into the call's inference, and leaves its timing to the curator. The row on varargs and tuple parameters over mixed widths (row 511): the row names the lines; the coordinator did not judge the size.

**4. What a worker does differently.** A program for both paths keeps its static types concrete, as microGPT does; then the paths agree.

**5. Verdict.** Shrinks to two sentences:

> Under walk, a generic call infers its static arguments with coercion from the arguments' run-time types: a `ZZ32` and a `ZZ64` give `ZZ64`. Where a static type is wider than its value, as a `Number` variable that holds a `ZZ32`, the two paths run different instances; with concrete static types, as microGPT's, they agree.

With its pointers, its test and its report, it keeps 473 of the old 1,447 characters. The hand rewrite kept 1,355 and dropped the plainest example, a `ZZ32` with a `ZZ64`. The workflow left it as it is.

References:
1. `FACTS.md`, F-137; `evidence/pilot-2/round-2.md:350-367`.
2. Ledger rows 509 (`fortress-gap-ledger.md:167`, "deliberate (walk)"; "With concrete static types, as microGPT's, the paths agree"), 510 (`:168`), 511 (`:169`).
3. POSITIONS P-74 ("A call of a generic function with arguments of mixed widths infers, on both paths, the narrowest type into which its arguments coerce"), P-59 (named by row 509), P-12.
4. `ProjectFortress/tests/InferCoercionRungK.fss`; `explorations/compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9. The proposed line: 473 characters.

## F-141, walk: a type parameter that nothing fixes

**1. What it says.** A type parameter that no argument fixes, as `T` in `mk[\T extends Shape\](): Box[\T\]` called `mk()`, takes its bound under walk, here `Shape`. This is the curator's rule for both paths. The entry then gives walk's sub-rules. A parameter that only the domains of function arguments mention takes the meet, the narrowest common subtype, of its bounds. A lone parameter, one that is the whole declared type of its arguments, as `T` in `x: T`, takes its bound when it has no narrowest candidate. Two more rules are a worker's defaults, which the curator has not decided; the rung's decision record calls them D3 and D5. Five defects follow, one ledger row each.

```
ap[\T, A extends T\](a: A): BoxU[\T\]
ap(Apple)       (* walk: BoxU[\Apple\], by D3; compiled: BoxU[\Any\], by the curator's rule *)
```

**2. Is it news?** The main rule is not: the curator decided it, and the skill's part on revived Fortress states it, with walk's three cases of `Bottom`, the empty type. The news is the two defaults. D3 departs from the curator's rule on purpose: the library's `APPCOV` builds its result at `T`, and two tests fail without D3. D5 is a choice that the rule does not make. Both are choices for the curator, and their place is the review queue, not a sentence of FACTS in passing.

**3. Is it a defect carried as text?** Yes, five, all gaps of walk's inference. The rows on two bounds that walk cannot meet (rows 591 and 616): walk has no intersection type; not small. The row on a bound from above that names another static parameter, which keeps `Bottom` (row 612): the row points to one loop that does not apply the bound; it looks small. The row on a function expression without a return type, whose result is `Bottom` (row 587): it needs the inference of a return type that is left out, which the specification does not describe; not small. The row on a generic passed over at dispatch when the arguments have two minimal common supertypes (row 589): its fix changes which declaration runs, and the record leaves that to the curator.

**4. What a worker does differently.** Nothing found beyond the skill, which says to write the static argument where walk gives `Bottom`. D3 and D5 change no worker's decision; they wait on the curator's.

**5. Verdict.** Shrinks to two sentences, the second in two halves:

> Under walk, a type parameter that nothing at a call fixes takes its bound, as the curator decided, except by two rules that a worker chose and the curator has not decided. A parameter that only another fixed parameter's bound mentions takes that parameter's instance: `ap[\T, A extends T\](a: A)` gives `T` the type of `a`; and a parameter that is the whole type of its arguments, and whose bound mentions another static parameter, takes the arguments' narrowest common supertype, never its bound.

With its pointers, its test and its report, it keeps 652 of the old 2,280 characters. The hand rewrite took in F-143, "walk: an F-bounded parameter left open", and grew to 3,699. The workflow's rewrite kept 1,696.

References:
1. `FACTS.md`, F-141; `evidence/pilot-2/round-2.md:373-395`; `final.apply`, F-141.
2. POSITIONS P-48, which names rows 538, 587, 591 and 612; `.claude/skills/fortress-repo/references/revival-changes.md:68-72`.
3. Ledger rows 592 ("A deliberate departure from P-48 (F-141): `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`, at `Any`, and the tests `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail"), 591, 616, 612 (`EvaluatorBase.java:375`, `:397-399`), 587, 589.
4. `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2, D3 and D5. The proposed line, with `Gated by tests/Infer*Walk.fss` and its reports: 652 characters.

## F-143, walk: an F-bounded parameter left open

**1. What it says.** An F-bound is a bound that names the parameter itself, as `T extends StandardTotalOrder[\T\]`. `SUM` is declared so. When nothing fixes such a `T`, walk leaves it open: it gives `T` a special type, printed `OPEN`, which lies below every type and which every value matches. The entry lists where the open type shows. An empty `SUM` with no declared type takes `ZZ32`'s zero. Two cases, one of overload choice and one of a list comprehension, are contested ledger rows. In one probe, a method declared over the open `T` was chosen for every argument. The coordinator ran that case again on today's tree:

```
object Holder[\T extends StandardTotalOrder[\T\]\]()
    take(x: T): String = "T"
    take(x: ZZ32): String = "ZZ32"
end
h = Holder()
h.take(3)       (* walk: "T", not "ZZ32" *)
h.take("s")     (* walk: "T" *)
```

**2. Is it news?** The open type is a device of the revival. The specification's revision box on inference and the skill both describe it. The skill also says what an open `T` does where overloads over tuples are compared. The one piece that no other text holds is the probe's: a method over the open `T` wins over `take(x: ZZ32)` even for `3`. A programmer expects `"ZZ32"`. The compiled checker refuses a call that leaves `T` open, so the paths differ.

**3. Is it a defect carried as text?** The row on an empty `SUM` (row 716), where `SUM[j <- 0#0] (j / 2.0)` is `0`, not `0.0`: walk has no static type to direct it, and by inference the row closes when walk runs the checker. The rows on tuples over the open type (row 663) and on a list comprehension at it (row 825) are contested: their status waits on a reading of the specification's box, which says nothing of a type that holds the open type. The `take` case has no ledger row and no test. The rung's checker, the agent that reviews a rung's work, called it a point to report, not a defect, because it follows from the open type's design.

**4. What a worker does differently.** Write the static argument, or the value's declared type, where an F-bounded generic is called with nothing to fix it. The skill already says this.

**5. Verdict.** Shrinks to one sentence, which stays until the `take` case has a ledger row beside the two contested rows on the open type:

> Under walk, in a generic object whose F-bounded `T` stayed open, a method declared over `T` is the most specific one for every argument: `take(x: T)` runs for `3` beside `take(x: ZZ32)`, and for `"s"`; no test gates it.

With its pointer, it keeps 308 of the old 1,849 characters. The hand rewrite merged it into F-141, "walk: a type parameter that nothing fixes"; the workflow left it as it is.

References:
1. `FACTS.md`, F-143; `evidence/pilot-2/round-2.md:397-410`.
2. The probe, a component `OpenTakeDispatch` holding the object and calls above, run with `bin/fortress walk` at `2a279e1241`: "h.take(3) = T", "h.take("s") = T".
3. `explorations/compile-ladder/rung-walk-open-param/SKEPTIC.md:61`, finding 3: "a point to report, not a defect".
4. Ledger rows 716, 663 (CONTESTED), 825 (CONTESTED); `facts-extract.sh 'ledger-find:open most specific'` and `'ledger-find:OPEN chosen'` print row 663 only. `revival-changes.md:68`.

## F-144, reductions without an identity under walk

**1. What it says.** Some reductions have no identity element: `BIG MIN` over no elements has no answer. In the library, such a reduction extends `AssociativeReduction[\R\]`. It lifts each element into `Maybe[\R\]`, a value that is either `Just x` or `Nothing`, and its `simpleJoin(a: R, b: R): R` combines two elements. The entry says three things. Walk refuses at load an object that declares `simpleJoin` at `Any` instead, because the abstract `simpleJoin` at `R` then has no body; a generic object escapes that check. `BIG MINMAX`, its four tuple forms and `List`'s `BIG CONCAT` run under walk with no static argument written. `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured.

**2. Is it news?** Mostly no. The typing at `R` is the library's own declaration. The refusal at load is the specification's rule that an object implements every abstract method that it inherits. The operators that run follow from F-228, "walk: how an unwritten reduction is instantiated". The list of operators not measured is a gap in the tests, not a fact.

**3. Is it a defect carried as text?** One. The row on walk's load check (row 665), which skips generic objects: the check runs only for objects that are not instances of a generic. A check of each instance would need the coverage check; not small.

**4. What a worker does differently.** Nothing found. A worker who needs `PrefixSet`'s `BIG UNION` without a static argument under walk writes a test for it.

**5. Verdict.** Leaves FACTS, because its homes hold it: the ledger row holds the gap, the library's declaration holds the typing, the tests guard the operators that run, and the reports hold the rest. The two operators not measured are a test to write, not text. It leaves 0 of the old 1,410 characters. The hand rewrite kept 1,163; the workflow left it as it is.

References:
1. `FACTS.md`, F-144; `evidence/pilot-2/round-2.md:432-449`.
2. `Library/FortressLibrary.fss:3557`, `simpleJoin(a:R, b:R): R`.
3. Ledger row 665 (`Constructor.java:263`, `declared = !(selfType instanceof GenericTypeInstance)`; "A check of each instance would ask for coverage (P-147)").
4. `ProjectFortress/tests/Unwritten*Walk`, `ReductionSimpleJoinAtAnyWalk`; `explorations/compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8; `rung-walk-elements/REPORT.md` section 7.

## F-228, walk: how an unwritten reduction is instantiated

**1. What it says.** When a reduction such as `SUM[j <- 0#4] f(j)` writes no static argument, walk needs a type for it. It takes the value's declared type, but only from a local variable, or from a top-level or local function's declared return type. Otherwise walk runs the clauses once into a library collector, `__elemsOf`. The collector keeps the elements in order and computes their join, the narrowest common supertype of their run-time types. Walk instantiates the big operator at that join, then runs the reduction over the collected elements. Where neither fits the operator's bound, it takes the bound, or leaves an F-bounded parameter open. The coordinator chose this rule among ways that a probe measured. Defects follow.

```
s: RR64 = SUM[j <- 0#4] f(j)          (* a local's type directs it *)
total(): RR64 = SUM[j <- 0#4] f(j)    (* a function's return type directs it *)
xs = <| 2 k | k <- 0#3 |>             (* no declared type: collected first, join ZZ32 *)
```

A method's return type, a field, a top-level variable, an assignment, a branch, a call's argument and the body of another clause form do not direct it.

**2. Is it news?** Yes. It is a choice among ways, made by the coordinator, not by the curator. It departs from the specification wherever no declared type reaches, because the specification types the reduction by the static type of its expression. It also has a cost: without a declared type, walk first collects every element into a list. microGPT's flat program has one such sum, in a function declared to return `ZZ32`; the declared type directs it, and the clauses run as written. The skill's main file states the rule's first half, the declared type, else the join. Only this entry holds the collector and its cost, the places that do not direct the reduction, and that the choice is the coordinator's.

**3. Is it a defect carried as text?** Yes. The row on walk's sum at a method's return type, a field, a top-level variable and an assignment (row 1008), the row on a call's argument (row 705), the row on a comprehension inside another clause form (row 717) and the row on an empty reduction (row 716) all come from walk's lack of static types. By inference they close when walk runs the checker after the switch-over. The hand rewrite adds the row on `PureList`'s subscript with a stride (row 824): the subscript writes no static argument and answers a list of its elements' run-time types. Its fix is one line of the library: write `[\E\]`, as `List`'s subscript does. By the curator's rule it is a fix, not text.

**4. What a worker does differently.** Write the static argument, or declare the value's type at a local or a function, where a reduction's type matters or where the reduction runs often.

**5. Verdict.** Shrinks to two sentences:

> Under walk, a reduction or a comprehension that writes no static argument, and whose value has no declared type of a local variable or of a top-level or local function's return, runs its clauses once into the library's collector `__elemsOf`, and its big operator is instantiated at the join of the elements' run-time types, else at its bound. The coordinator chose this rule among the ways that a probe measured.

With a pointer to the three rows that hold the places no declared type reaches, its test and its reports, it keeps 649 of the old 2,328 characters. The hand rewrite kept 2,185; the workflow left it as it is.

References:
1. `FACTS.md`, F-228; `evidence/pilot-2/round-2.md:412-430`.
2. `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:786-797`, the comment of `bigOperatorByElements`: "Otherwise the clauses run once, collecting their elements in order with the join of their run-time types (__elemsOf), the big operator is instantiated at that join".
3. `.claude/skills/fortress-repo/SKILL.md`, "Fortress as a language", the bullet on static parameters.
4. `explorations/run-c4/src/MicroGptFlat.fss:38`, `matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)`.
5. Ledger rows 1008, 705, 717, 716, 824 (`Library/PureList.fss:73`, `<| self[i] | i <- r |>`; `Library/List.fss:151` writes `[\E\]`); `explorations/perf-probes/walk-plain-bound/REPORT.md` section 3.

## F-248, the library's generic `distribute` and fused reductions

**1. What it says.** Fusion is how the library computes the `MAX` of `SUM`s, the `MIN` of `SUM`s, or the `SUM` of `PROD`s in one pass, through a method `distribute` of the reduction objects. The library replaced a method `distribute(r: Any)` by a generic `distribute[\K\]`. The entry says that under walk every fused answer stays the same after that change. A `SUM` of `SUM`s over a generator of generators runs, now that walk infers a generic method's static arguments. The team's call that writes the static argument, `r.distribute[\L1\](q)`, stops walk.

**2. Is it news?** No longer. It is a probe's result on a library change that landed. The tests that it names guard it, and the inference that it waited on is a closed ledger row. The call that stops walk is only in the team's commented-out code: the team met the same error in 2009 and wrote the call without the static argument.

**3. Is it a defect carried as text?** One. The row on a dotted call that writes static arguments to a name that its receiver overloads by a plain and a generic method (row 744), which stops walk with "Don't actually resolve overloading of generic methods yet.": a gap in walk's overload resolution of generic methods; not small. No live code reaches it.

**4. What a worker does differently.** Nothing found.

**5. Verdict.** Leaves FACTS, because its homes hold it: F-242, "`SUM`'s fusion pairs", owns the subject; the probe's report holds the result; the tests guard it; the ledger row holds the gap. It leaves 0 of the old 743 characters. The hand rewrite merged it into F-242; the workflow's rewrite kept 680.

References:
1. `FACTS.md`, F-248; `evidence/pilot-2/round-2.md:245-255`; `final.apply`, F-248.
2. F-242's text; ledger rows 21 (FIXED, `743eb5286`; "the nested reductions of `Generator2.fss:73` run (`NestedReductionFusion`)") and 744.
3. `Library/Generator2.fss:73` (the live call, `r.distribute(q).holds`) and `:74-76` (the call with `[\L1\]`, inside a comment, "this got an error ..."); `Library/FortressLibrary.fss:3519`, `distribute[\K\](r: ActualReduction[\R,K\])`.
4. `explorations/perf-probes/generic-distribute/REPORT.md` section 5.

## F-367, walk: a generic function as a value

**1. What it says.** Under walk, a generic function passed or bound at an arrow type runs at the instance that the arrow type gives. The specification says the same.

```
half[\nat n\](x: Vector[\RR64,n\]): Vector[\RR64,n\]
g: Vector[\RR64,3\] -> Vector[\RR64,3\] = half    (* a local: g is half at n = 3 *)
rows(half, m)          (* the callee's other argument fixes the sizes first *)
```

Where nothing fixes the static parameters, at `Any`, at an untyped variable, at a type parameter, or at an arrow type that leaves one open, the value stays generic, and each application infers again. The specification makes that a static error. An overloaded name passed as a value keeps all its declarations. Three defects follow.

**2. Is it news?** Mostly no. The rule is the specification's paragraph on a reference to a generic function, built in walk. The departure is the row on open references (row 1021), a design limit: walk has no static types to refuse with. The old text holds one wrong claim. It says that the compiled checker refuses all the open forms, but at `Any` the checker accepts the reference and the run dies (the row on a reference at `Any`, row 1012, on the subject of F-365). The workflow found and fixed this; the hand rewrite kept the claim. One claim has no other home: `pick(twice)`, for an overloaded `twice`, runs the `pick` declared over an arrow type, and no test pins it. The claim on the model's row lift concerns a form that no model program has now.

**3. Is it a defect carried as text?** Yes. The row on open references (row 1021) is a design limit, and ends when walk runs the checker. The row on an immutable top-level variable, which keeps the generic value (row 1019): the row names the repair, one call of `Fcn.received` where the variable's value is checked; small by the row's text. The row on a generic function passed at the callee's own type parameter (row 1018), as `appT(half, v)`: walk fixes `T` from the vector's run-time type; not small. The row on a generic function declared in a block (row 1020), which stops walk with "Missing type T": the coordinator did not judge the size.

**4. What a worker does differently.** Nothing found. Neither model program passes a generic function, and the rows hold the workarounds.

**5. Verdict.** Leaves FACTS, because its homes hold it: the specification's paragraph, the four rows, the rung's report and the test pattern. If the `pick(twice)` choice matters, it is a test to write. It leaves 0 of the old 1,955 characters. The hand rewrite kept 1,645 and the workflow's 1,802.

References:
1. `FACTS.md`, F-367; `evidence/pilot-2/round-2.md:451-467`; `final.apply`, F-367, whose note reads "corrected from the ledger: the checker refuses the open arrow type and the untyped place ... but accepts a reference at Any (row 1012, F-365)".
2. `Specification/basic/inference.tex:227-250`.
3. Ledger rows 1021 ("design limit (walk)"; "It ends when walk runs the checker"), 1019 ("Repair: `Fcn.received` where that cell's value is checked"), 1018, 1020, 1012.
4. `ProjectFortress/tests/GenericFunction*Walk.fss`; `explorations/compile-ladder/rung-generic-function-value/REPORT.md`.

## F-173, the specification's chapter on inference

**1. What it says.** The specification's chapter on type inference gives the rule that the compiled checker builds. A call first picks its declaration, then infers that declaration's static arguments. A parameter written inside another type, as `T` in `List[\T\]`, is fixed by the argument at that place. A parameter that is a parameter's whole type, as `T` in `x: T`, takes the narrowest type that all its arguments have or convert into, else its bound. Two departures follow. The compiler's prelude, its own small library, lacks the conversion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` give `ZZ` instead of `ZZ64`. Walk's departures are in the chapter's revision boxes.

**2. Is it news?** No. It says that the specification says what the curator's decisions on inference say, and that the checker follows it. The one departure that a programmer meets is the prelude's, and the ledger holds it whole.

**3. Is it a defect carried as text?** The row on the prelude's missing conversions (row 442) closes at the switch-over, when the compiled path moves onto the interpreter's library and the prelude is deleted. The row on walk's `Bottom` for a function expression without a return type (row 587) is discussed under F-141, "walk: a type parameter that nothing fixes".

**4. What a worker does differently.** Nothing found.

**5. Verdict.** Leaves FACTS, because its homes hold it: the chapter with its revision boxes, the curator's decisions on inference, and the two ledger rows. It leaves 0 of the old 1,716 characters. The hand rewrite grew it to 1,758, taking in a claim from another entry; the workflow left it as it is.

References:
1. `FACTS.md`, F-173; `evidence/pilot-2/round-2.md:469-486`.
2. `Specification/basic/inference.tex:45-125`, and its callouts at `:285-347` and `:448-512`.
3. POSITIONS P-46, P-48, P-49; ledger rows 442 ("Closes at the switch-over"), 587.

## F-271, the 2019 paper and the library's F-bounded functions

**1. What it says.** The type group's 2019 paper on multiple dispatch with variance gives the rule that the curator adopted for a type parameter that nothing fixes: it takes the intersection of its upper bounds. The paper's proof does not cover a method's type parameter that occurs in its own bound. It therefore does not cover the library's F-bounded big operators, such as `SUM` and `BIG MAX`. It also leaves out top-level functions and functional methods.

**2. Is it news?** Yes, but for the curator, not for a worker. The reason given for the curator's rule rests on the paper, and the paper's proof does not reach the library's most used case. It is a reading of a paper, not a property of the tree.

**3. Is it a defect carried as text?** No.

**4. What a worker does differently.** Nothing found. No worker decides by it.

**5. Verdict.** Leaves FACTS, because its homes hold it: the paper's extract, in its sections on what the paper proves and leaves open and on its bearing on the decisions, and the recheck of the decisions against the paper. It leaves 0 of the old 732 characters. Both rewrites kept it as it is.

References:
1. `FACTS.md`, F-271; `evidence/pilot-2/round-2.md:488-494`.
2. `research/extracts/ParkPOPL2019-extract.md` section 6 ("Method type parameters may not appear in upper bounds, so F-bounded method parameters are outside the calculus (p. 11:11)"; "Functional methods and top-level functions ...") and section 8; `explorations/reviews/decisions-review/popl-recheck.md`.
3. POSITIONS P-48, its "Why".

## F-273, the instance at which a dispatched generic declaration runs

**1. What it says.** Dispatch at run time can reach a generic declaration that the static call did not select. The specification says at which instance it runs. Where the argument's value fixes the parameter, as a value of `Tag[\X\]` fixes `X`, the value gives it. Where the parameter is a parameter's whole type, it takes its bound, narrowed by the call's static return type. Both paths take the argument's run-time type instead: walk because it has no static types, the compiled path because its dispatcher does not get the call's static type. The compiled path also fails the specification's second example.

```
wrap[\T extends Number\](x: T, k: Key): Box[\T\]
wrap(x: Any, k: Any): Any
wrap(z, k)      (* z: ZZ32, k: Any holding a Key *)
                (* specification: Box[\Number\]; compiled: Box[\ZZ32\], and the run dies *)
```

**2. Is it news?** It states departures, but each is written where a reader finds it. The specification's revision box under the dispatch paragraph says exactly this, both ledger rows included. The curator's rule for an unfixed parameter says that walk's dispatch takes the value's type.

**3. Is it a defect carried as text?** The row on the compiled dispatcher's instance (row 538) and the row on a generic declaration beside a plain one, reached through `Any` (row 496), are gaps of the code generator's dispatcher. The plan's phase for the dispatcher holds them. Not small.

**4. What a worker does differently.** Nothing found.

**5. Verdict.** Leaves FACTS, because its homes hold it: the specification's revision box, the curator's rule, and the two ledger rows. It leaves 0 of the old 1,322 characters. The hand rewrite kept 1,219; the workflow left it as it is.

References:
1. `FACTS.md`, F-273; `evidence/pilot-2/round-2.md:496-512`.
2. `Specification/basic/overloading.tex:312-349`; the box `revival-dispatch` at `:333-349`: "Both implementations of the revival take the dynamic type of the argument where the value does not fix the type parameter ... (row~538 ...), and the compiled path does not yet run the second example below (row~496)."
3. POSITIONS P-48: "Under walk, which has no static types, dispatch takes the value's type. Row 538: ..."; ledger rows 538, 496.

## F-300, where the 2019 paper is

**1. What it says.** The 2019 paper, its technical report and the report's LaTeX sources are in the repository's papers folder. The entry gives the paper's licence and the permission under which the report is included.

**2. Is it news?** No. It is a file location and a licence, not a property of the language or of the tree's code.

**3. Is it a defect carried as text?** No.

**4. What a worker does differently.** Nothing found. The folder's README says it, and the repository's instructions point to the papers folder.

**5. Verdict.** Leaves FACTS, because its home holds it: the folder's README, in its part on permission and licence. It leaves 0 of the old 863 characters. The hand rewrite kept 384; the workflow left it as it is.

References:
1. `FACTS.md`, F-300; `evidence/pilot-2/round-2.md:514-529`.
2. `Papers/Variance/README.md`, "The files" and "Permission and licence"; `CLAUDE.md` names `Papers/`.

## The verdicts of this share, by count

- Stays as a fact: none.
- Shrinks to one or two sentences: five, 2,685 of their 10,004 characters kept. F-364, the checker fills in a reduction's static argument, keeps 603 of 2,100. F-137, walk infers with coercion, keeps 473 of 1,447. F-141, walk: a type parameter that nothing fixes, keeps 652 of 2,280. F-143, walk: an F-bounded parameter left open, keeps 308 of 1,849. F-228, walk: how an unwritten reduction is instantiated, keeps 649 of 2,328.
- Leaves FACTS because its home holds it: ten, 12,543 characters: F-344, F-365, F-114, F-144, F-248, F-367, F-173, F-271, F-273 and F-300.
- Leaves once the defect is fixed: none as a verdict. The second sentence of F-364 leaves once the row on walk's sum at a method's return type is fixed, and the sentence of F-143 once its case has a ledger row.

What remains: 2,685 of 22,547 characters, 12%. The entries that leave share one trait: each restates a source that the tree already has. The specification's text and its revision boxes hold the rules and the departures of F-173, F-273, F-365 and F-367. The ledger rows hold every defect. The skill holds the gate's count of F-114. A README and a paper's extract hold F-300 and F-271. Of the open defects that these entries name, three look small by their rows' own text and are fixes under the curator's rule: the untyped binding that stops the checker (row 1010), the reference at `Any` that compiles and dies (row 1012), and the immutable top-level variable that keeps a generic function (row 1019). A fourth, `PureList`'s subscript with a stride (row 824), is one line of the library. What stays is choices: the coordinator's rule for walk's unwritten reductions, a worker's two defaults for walk's inference, and the measured departures of the two paths.
