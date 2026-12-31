<!-- The check of the chunk "dispatch" (F-664, F-667, F-668, F-455, F-473, F-377, F-385, F-640, F-669, F-672, and the row R-1472): each rewritten line against the old one, the code, the reports, the rows and the cold reader's answers, with the failures by class, their wording, what each text adds, and what small runs settled. Read on `main` at `f65be402a1`. -->

# The check of the chunk "dispatch"

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`. "C5" is the claim's number in `plan.md`. Each proposed wording says what its source says; the source stands beside it.

| Entry | Fidelity | Comprehension | Coverage | Rule |
|---|---|---|---|---|
| F-664 | pass | wording, 3 places; one term | pass | pass |
| F-667 | two: an exception that does not exist, and a list given as whole | pass | pass; one small word lost | pass |
| F-668 | one: "all such methods" | wording, 2 places | pass | the mark points to ways that it misnames |
| F-455 | one: "no difference" and "three tests alone", settled by a run | wording, 3 places | pass | pass |
| F-473 | one: a name at a type parameter dies too, settled by a run | wording, 4 places | pass | pass |
| F-377 | pass | wording, 1 place, settled by a run; one limit | pass, C6 settled by a run | pass |
| F-385 | pass; the kind of one piece of evidence | wording, 1 place | pass | the mark has other words than the other nine |
| F-640 | one: "that cast dies", settled by a run | wording, 4 places | one test lost | the defect stands out of order |
| F-669 | pass | wording, 3 places | see F-640 | pass |
| F-672 | one: a condition of R-1830, settled by a run | wording, 4 places | pass | pass |
| R-1472 | pass | - | pass | pass |

**The mechanical checks** print nothing: no opening holds a number, and the row names no entry and no decision. The ten lines of `proposals.apply` are those of `clean.txt`, word for word. `ledger.py check --rows` finds no fault in the row: 1,181 bytes, its notes 698. No new line holds a line number, a state word, a skill's name or a bare list of numbers. Every test that the entries name has its `.test` file or its class, and every cited section exists under the cited title.

## What small runs settled

Compiled path, the prelude, the tree's own build at `f65be402a1`, `FORTRESS_THREADS=1`, in a copy of the caches folder in my scratchpad. Nothing in the repository was written but this file.

1. **F-455, the comparison of the classes with their plans.** `perf-probes/class-plan/compare.sh WORK libraries` on `main`:

       types 395, slots 22583, of them answered by the class of the first supertrait 10762
       R-1264: 85
           HIDDEN CB.Boolean trait asExprString()LCB.String;
           ...
       NEW: 0

   So the tool finds 85 differences over the libraries. Each stands under R-1264, whose pattern `known.tsv` has. Then `suites`, on the same tree:

       programs 1651, not compiled 748
       programs 450, not compiled 38
       types 2869, slots 29785, of them answered by the class of the first supertrait 21574
       R-1264: 5
       R-1389: 1
       NEW: 20
       EXIT=1

   The 20 are 12 of `UnionTypeValue`, 3 of `GenericMethodBoundsBesideInherited`, 2 of `XXXVoidVarFieldCompiled`, and 3 of `XXXGenericMethodBoundedByItsTraitParameter`, a **fourth test**, which came with the skeptic of the rung after the run at `8f49b59287`. It is the expected failure of R-1824, whose compile stops in the class that the tool compares. So the first item of "For a worker to run" is settled.
2. **F-473, an overloaded name that no arrow type receives,** `h(x: ZZ32): ZZ32` beside `h(x: Any): Any`. `f = h` and `x: Any = h` run. `x: Any = (h, 1)` dies. So does `k = idy(h)` for `idy[\X\](x: X): X = x`, with the same message, 'Unable to read serialized data for Intersection'. With `String` as the result of each declaration, one arrow type lies below the others: then `idy(h)` runs, and the tuple still dies.
3. **F-640, the cast to a type variable.** `hold[\T, U extends T\](x: U, y: T): T = first[\T\](x, y)`, the program of R-1827's test, at `hold[\ZZ32 -> ZZ32, ZZ32 -> ZZ32\](f, g)(2)`: runs, prints 3. It dies only where `U` and `T` get two arrow types.
4. **F-672, a name without a type at a reference,** `orNone` as in the entry. `f = orNone[\ZZ32\]` runs. `f = orNone[\String\]` is refused, 'LValue holds a type that is not in normal form'.
5. **F-377, `self` at an opened size.** `mine(): ZZ32 = size(self)` in `trait NatParamT comprises { Nt[\n\] } where [\nat n\]`, for `size[\nat n\](x: Nt[\n\]): ZZ32 = n`: runs, prints 3.
6. **F-377, C6: a default body that answers a pair that holds `self`,** the shape of `MINMAX`. A conditional and a `typecase` with such arms, the pair bound and taken apart inside the trait, in a self-typed trait and in one with a `comprises` clause: all run on the landed code, with the right values. So the second item of "For a worker to run" is settled. The program:

       trait Tord[\T extends Tord[\T\]\]
         lt(self, other: T): Boolean
         mm(self, other: T): (T, T) = if lt(other, self) then (other, self) else (self, other) end
         tc(self, x: Any, other: T): (T, T) = typecase x of
             s: String => (other, self)
             else => (self, other)
           end
         loc(self, other: T): T = do
             p: (T, T) = if lt(other, self) then (other, self) else (self, other) end
             (a, b) = p
             b
           end
       end
       object Num(v: ZZ32) extends Tord[\Num\]
         lt(self, other: Num): Boolean = v < other.v
       end
       trait Q comprises { R }
         pr(c: Boolean, other: R): (R, R) = if c then (other, self) else (self, other) end
       end
       object R(d: ZZ32) extends Q end

---

## F-664

**Fidelity:** pass. The new limit holds: `STypesUtil.rewriteApplicand` gives the reference the declarations that the call can reach and, as its type, `bestArrow`, and drops the winner's name. `CodeGen.forMethodInvocation` reads `getType` and `getSchema` of the `Overloading` and not its name.

**Comprehension, wording:**

1. "for a method its schema at the bounds of its static parameters". The reader saw two readings. `Functionals.schemaAtBounds`: "The schema of a method with each static parameter, its trait's and its own, at its bound". Proposed: "and for a method its generic arrow type, each static parameter, its trait's too, replaced by its bound".
2. "`MethodInvocation` and `FieldRef` have an `Overloading` for it". The reader could not tell what holds an assignment's setter. `Operators.scala` puts it on the `FieldRef` at the left side. Proposed: "`MethodInvocation` and `FieldRef`, of an assignment the one at its left side, have an `Overloading` for it".
3. "Evidence: `compiler/ChosenDeclarationJUTest` for the dotted calls". The reader asks whether it covers fields. It does, a field's read and assignment, and subscripts. Proposed: "for method calls, field reads and assignments".

**Concept:** "schema" (also F-669), a declaration's arrow type with its static parameters still in it. It is not in `concepts.md`; it belongs into `compiler.md`. With wording 1 and F-669's, neither entry needs it.

**Coverage:** pass. C4's removal holds: no skill, plan or entry names the two methods, and F-553 cites the entry for C1 and C5.

## F-667

**Fidelity:**

1. "the plan of a trait's or an object's class, for its slots, **but for an inherited generic method** (`ClassPlan.Member`; …)". There is no such exception. The plan names each slot by `Member.methodName` and `desc`, an inherited generic method's too, both from `NamingCzar`. `OverloadSet.ForTraitOrObject.slot` even takes that name in place of the entry's: `inherited == null ? entry(f.tagF, Entry.Place.METHOD).name : inherited.methodName()`. What asks `Entry.of` for an inherited generic method is an arm of a dispatch method, through `Member.entry`, and the arms stand among those who ask. `perf-probes/class-plan/REPORT.md`, "Where the plan asks `probe/entry`": "The arms of a dispatch ask it for an inherited generic method", and `methodName`, `desc`, `codeClass` and `staticDesc` "still compute their names from `NamingCzar`". The cold reader took the exception over, and a worker who gives the slots a second form would leave these out. Proposed: "the plan of a trait's or an object's class, for its slots (`ClassPlan.Member`; F-455, the plan)".
2. "**Three kinds of code ask it**: …". Two more do: a call that goes to a covering function (`CodeGen.entryAboveCovered`), and a call under a type assumption that runs the body of an assumed trait (`CodeGen.traitBody`). So the number says that a change of the entry reaches less than it does. Proposed: "The code that asks it: the writers of a declaration's own code, the arms of the dispatch methods, the value of a function that has a declaration, a call that goes to a covering function (F-677), and a call of the body that an assumed trait gives (`CodeGen.traitBody`)."

The two corrections of the writer hold: `writePlanned` writes bridges, forwarders and abstract methods at the plan's own names, and `openedSizeCall` takes an `FnRef` alone.

**Coverage:** F-455 C12 came in with its method, and lost its words "as the declaration does". They tell the reader of a wrong finder that the call's own schema is no source for the name. Proposed: "a dotted call (`forMethodInvocation`), which names a generic method's finder as its declaration does (`genericMethodFinderName`)".

**Comprehension:** the reader's answers are right but for the exception of 1. "finder" and "slot" are in `concepts.md`.

## F-668

**Fidelity:**

1. "One interface, `T$UnexportedMethods`, holds **all such methods** of a trait `T`". It holds those with code. `ClassPlan.takeUnexported` leaves an abstract one in the trait's own interface (`e.kind != Kind.ABSTRACT`). The old line did not say "all". Proposed: "One interface, `T$UnexportedMethods`, holds those of a trait `T` that have code (…); an abstract one stands in the trait's own."

**Rule and comprehension:**

2. "is a worker's choice, … (`perf-probes/class-plan/REPORT.md`, "Decisions", 8, **with the two other ways**)". The entry has just named two other places as wrong, and the reader took the "two other ways" for these. The report's alternatives are others: the run-time type in a class of its own, or default methods that the class loader adds. A mark has no reasoning. Proposed: cut "with the two other ways".

**Comprehension, wording:**

3. "one beside an exported method of its name gets no default method (R-1695)". The other three defects say what a program sees, and this one does not. The row: `AbstractMethodError`. Proposed: "one beside an exported method of its name gets no default method, and a call of it can die (R-1695)".

"trait's class" is in `concepts.md`. The new defect (R-1264, second shape) holds at its row, and the two reasons for the wrong places are the old ones.

## F-455

**Fidelity:**

1. "At `8f49b59287` it found **no difference** over both libraries, and over the compiled suites **differences of three tests alone**". The report of that run has `NEW: 0`, which counts only what `known.tsv` does not explain. On `main` the tool finds 85 over the libraries, all of R-1264, and over the suites six known ones and the new ones of four tests, not three (run 1 above). As it stands, a worker who sees the 85 lines, or the fourth test, looks for a fault of his own, which is what the sentence is there to prevent. The run at `8f49b59287` is not the state of `main`, and `main` has one now. Proposed, in place of the three sentences from "At `8f49b59287`" on: "It lists a difference that a line of its `known.tsv` explains under that line's row, and each other one as new, and with a new one it ends with the exit code 1. At `f65be402a1` it finds none that is new over both libraries, and over the compiled suites those of four tests, which are known although `known.tsv` lacks them: `XXXVoidVarFieldCompiled` (R-1762), `XXXGenericMethodBoundedByItsTraitParameter` (R-1824), `UnionTypeValue` and `GenericMethodBoundsBesideInherited` (`compile-ladder/plan-46/before-the-launch.md`, "The stack as it was launched", gives the reason of the last two)."

The five corrections of the writer hold: `ClassPlan.answer` takes a more specific declaration only at as many parameters; `generateTopLevelOverloads` writes the dispatch methods; F-409 and F-378 say what the class loader does; R-1264's second shape; R-1212 is a clash of functions. The case that `proposals.md` leaves out (`ClassPlan.Entry.apart`) changes no decision, and the class comment has the same short form.

**Comprehension, wording:**

2. "a name and a JVM descriptor at the type's instance". Two readings. `ClassPlan.Member`: "at the instance at which the type has it"; the report, "Decisions", 1: "the descriptor is that of the declaration at the type's instance of its trait". Proposed: "a slot: a name and a JVM descriptor, those of the declaration at the static arguments at which the type extends the declaring type".
3. "and that one analyzer holds all conditions for the order of the arms". "Analyzer" is a word of the code, and the reader could not find the choice. Proposed: "and that the arms are ordered with the conditions of all supertypes taken as holding at once (`ClassPlan.underItsConditions`)". Source: the rung's "7. Decisions", 2, and the comment at the method.
4. "in the team's dispatch paper". Proposed: "in the team's paper `Papers/Dispatch/`".

Also: "Evidence: the tests named; the rest is read in the code." The dispatch that calls itself was seen in runs (`StackOverflowError`, both reports that the entry cites). Proposed: "… and what a plain oracle does was seen in runs; the rest is read in the code."

**For the judge, no failure:** the reader read the entry three times to find its limits, and names three subjects: the plan, the order of the arms, the tool. No other entry owns the order of the arms, and the tool compares classes with this plan. So I propose no split.

The skill's two lines that the reader found against the entry (R-1106, R-1464) are closed rows; `concepts.md` has both.

**Coverage:** pass. The seven tests that left C17 hold cases of claims that a named test holds. `OperatorParameterMethods` alone holds a case of its own, a method that an operator parameter names, and the ledger has it.

## F-473

**Fidelity:**

1. "In a tuple, such a name dies at the run (R-559)." This is given as the one way in which such a value dies at the run. A name passed to a bare type parameter dies too (run 2 above; R-559's note, route 3: "an overloaded name passed to `idy[\X\]`, or in a tuple that no arrow type receives"). A reader who has "Where none receives it (`f = hh`, a parameter of type `Any`)" concludes that `idy(hh)` runs. The old line had the same gap. Proposed: "The run dies where the name stands in a tuple, and can die where it is passed to a parameter whose type is a type parameter (R-559)." This also settles the reader's question what "such a name" is.

**Comprehension, wording:**

2. "the value is the dispatch below the most specific declaration …". Proposed: "the value dispatches among the most specific declaration without static parameters whose domain holds the receiving domain and the declarations more specific than it", and so for written static arguments.
3. "the declarations are those whose arrow types the reference has". Proposed: "the declarations are those whose arrow types the checker gave the reference, as an intersection" (`CodeGen.arrowsOf`).
4. "That one object joins the closures, in place of a class that has every method itself, is a worker's choice". It reads first as "that one object". Proposed: "The joining object, and no class that has every method itself, is a worker's choice, …".

**Coverage:** pass. F-677 holds C7 and points here for the value. C13 follows from the limits' head, and `OverloadedFnValueArities` has the case.

## F-377

**Fidelity:** pass. C10 was false and is gone, and "Point 2" would have been the right section. The new sentence on the code generator holds: `Conversion.holds` sets the self type aside at both ends and has no other case for it.

**Comprehension, wording:**

1. "`self` gets no cast if the variable is a size." The reader cannot tell whether the program runs. It does (run 5 above), since the call reads the size off the value (F-456). Proposed: "Where the trait lists a type at a `where`-clause variable, a call of a function on `self` runs without a cast if the variable is a size (F-456, the size read off the value)."
2. A limit that the reader asks for. "The checker reads `self` as a listed type" lets one expect `self.d` for a field `d` of the listed type, and the checker refuses it, a method of that type too (R-1071). F-553 and `compiler.md` say so, and this entry's list of what gets the reading does not. Who writes a default body decides by it. Proposed, at the end of the limits: "A getter or a method of the listed type alone, called on `self`, is refused (R-1071)."

**Coverage:** pass. C3's places are F-640's, C9 is F-553's, and C6 changes nothing: run 6 shows that such a body runs, so nobody needs a warning. F-225, F-408, F-553 and F-639 cite the entry for claims that stay.

## F-385

**Fidelity:** pass, the reason added is that of the rung's report, item 3, and of the comment at `interfaceByClassFile`. One small thing: "the rest is read in the code" covers the `ClassCircularityError`, which was seen in a run of the old code (`rung-self-arm-closure/REPORT.md`, section 2). Proposed: "that a load dies was seen in a run of the old code; the rest is read in the code".

**Rule:** "The curator has not decided this way of choosing the opcode; it landed at a default of a batch's plan". `record.md` gives one form of the mark so that a search finds each. The reader also did not know "landed at a default". Proposed: "That the opcode comes from the class file is a choice of a batch's plan, which the curator has not decided (…)."

**Comprehension, wording:** "has that trait's default methods at the object as its JVM superclass". Methods are no superclass. Proposed: "has as its JVM superclass the class of that trait's default methods, instantiated at the object".

**Coverage:** pass. `PLAN.md` cites the entry for the read without a cache, and it is there.

## F-640

**Fidelity:**

1. "Defect: at a type variable whose instance is an arrow or a tuple type, **that cast dies** (R-1827)." Too wide. The class loader makes a `CHECKCAST` of the instance's interface, which a value of that same type passes (run 3 above). It dies where the value has another type, as where it is of a second type variable below the first. R-1827: "a value of one type parameter that stands where another, its bound, is wanted dies when both are instantiated at arrow or tuple types". A worker who believes the entry works around casts that hold. Proposed: "at a type variable whose instance is an arrow or a tuple type, the cast passes only a value of just that type, and one of a type below it dies (R-1827)".

**Rule:** the same sentence stands between two claims, as "Defect:", before the limits. The body's order puts defects after them, and here it limits the sentence before it. Proposed: begin the limits with it, "Limits: at a type variable …; and casts that no expression's value needs …".

**Comprehension, wording:**

2. "converts a value". The skill says "convert" of the language's coercions, and the reader could not exclude them. Proposed, after `Conversion.convert`'s first sentence: "It writes a cast of the JVM, at an arrow or a tuple type the wrapping one (`InstantiatingClassloader.generalizedCastTo`), and no coercion of the language." Source: `Conversion.convert`; the report, section 4, the table.
3. "or for the whole's own type where any is wanted". Proposed: "or, where `ANY` is wanted of the whole, for the whole's own type" (`CodeGen.ofArm`).
4. "or a value held at a type, null where nothing is known of it". Proposed: "or a value held at a type; the type is null where nothing is known of the value" (`Left.type`).
5. "a call whose range is the empty type". The reader hesitated between `()` and `Bottom`. Proposed: "a call whose range is `Bottom`, the type of no value".

Also "casts … stay at their places: in the bridges …, and at the result of a call that goes to a covering function". The list reads as whole. The code has more of the kind: the closure that a dotted call of a generic method finds (`emitFindGenericMethodClosure`), the one that a call at an opened size loads (`openedSizeCall`), the thrown value that a `forbid` clause wraps. Proposed: "stay at their places, among them …".

**Coverage:** `compiler_tests/MethodNeverReturnsCompiled` left F-669 as "F-640's subject", and F-640 does not take it. It holds F-640's claim on a call that never returns, for a method and a function, beside `ClosureNeverReturnsCompiled`. No entry names it now. Proposed: add it to F-640's tests.

**Kept for a receiver:** the three sentences on the class of a task are in the line word for word, so the applier can cut them. F-135 says "the enclosing declaration's static parameters that the task uses", without the type wanted, so it is the right home.

## F-669

**Fidelity:** pass. The new limit holds: in `forMethodInvocation`, the branch with static arguments drops what `evalArguments` answers. `takenBy` is as the entry says.

**Comprehension, wording:**

1. "`Taken.at(domain)` follows the form that a parameter's type gives its argument (F-636)." It says nothing without F-636. Proposed: "`Taken.at(domain)` takes a tuple type apart into its elements, as a parameter of that type asks (F-636, the form of an argument)."
2. "`Taken` is made from the call's domain, of an operator with static arguments with a look at its schema (`takenBy`)". Proposed: "`Taken` is made from the call's domain, and for an operator with static arguments also from its declaration's generic type (`takenBy`)".
3. "a dotted method … does not read the evaluator's answer, so its call with a varargs parameter dies". Proposed: "the call of a dotted method with static parameters of its own does not read the evaluator's answer, so it dies where the method has a varargs parameter (R-1764)".

**Coverage:** C7 stands in F-350 with its test, and F-19 has the order. C5 changes no decision. The skill's line on R-1056, which the reader found against the entry, is false now, and `concepts.md` has it.

## F-672

**Fidelity:**

1. "a reference to such a function as a value … is refused where a name without a type takes it (R-1830)". A condition is gone: only where the static argument makes the union smaller. `f = orNone[\ZZ32\]` runs (run 4 above). "Such a function" has lost what it points to, since the paragraph on the wrong choice stands between. Proposed: "a reference, as a value, to a generic function whose result is such a union crashes the checker where an arrow type gives it its static argument (R-1829), and is refused where a name without a type takes it and the static argument makes the union smaller (R-1830)".

**Comprehension, wording:**

2. "to reduce the type of the chosen declaration, as in `STypesUtil.inferStaticParamsHelper`". The reader could not tell whether that method reduces today. It did, and now keeps the result (`resultAsWritten`). Proposed: "to reduce the type of the chosen declaration where the checker makes it, in `STypesUtil.inferStaticParamsHelper`, which now keeps the result as it is (`resultAsWritten`): the call then finds no method". Without "now" if the line is to be evergreen.
3. "The type's text ends the method's name". Whether a parameter's counts was open. It does: `Naming.mangleMethodSignature` collects each erased type of the signature, a parameter's before an arrow and the result's after it. Proposed: "The text of each such type, a parameter's or the result's, ends the method's name, but for a constructor's."
4. "an intersection as a static argument, an element of a tuple or an arrow's range has no run-time descriptor". Proposed: "an intersection has no run-time descriptor where it stands as a static argument, as an element of a tuple or as an arrow's range (R-559)".
5. "keeps its result as it is declared". The example declares none. Proposed: "keeps its result as the declaration has it, written or inferred".

**Concept:** "stamp". The skill has the word for the build's hash (`implementation.stamp`), so the definition in `compiler.md` has to tell the two apart. `concepts.md` has the term, without this.

**Coverage:** pass. The half sentence on a union of three is in R-1472's row.

## R-1472

Pass. The claim, the status and the other cells are the row's own, byte for byte; only the notes changed. Each sentence holds: `LeftScalarRange.FORWARD_CMP` has the binding and four comparison objects among its answers (`Library/RangeInternals.fss`); `rttiReference` pushes one descriptor for each member and `Union.RTTIc.factory` takes two; `RTTI.runtimeSupertypeOf` asks each of `unionMembers`, so a member that is left out makes a type pass as one above the union. One defect, nothing lost but the two names that the claim holds. It names no entry and no decision, and no entry contradicts it.

## `repoint.md` and `concepts.md`

The line on F-483 holds: neither the old F-455 nor the new one speaks of an order of places. The citations of F-377 and F-385 in `sources.md`, and F-385's in `PLAN.md`, mean claims that stay. The four sentences of `compiler.md` that `concepts.md` calls false are false: R-1106, R-1464 and R-1056 are closed, and R-1228 is a refusal with a message.

## What the new texts add

Lengths are of the whole line, old and new. Each added sentence was tested by "What stays, and what is removed", and checked at its source.

| Entry | Old | New | What it adds | Judged |
|---|---|---|---|---|
| F-664 | 1,291 | 1,612 | the limit on a call of a function or an operator; the mark; the kinds of evidence; the pointer to how a function call would hold its declaration | each passes |
| F-667 | 2,112 | 3,123 | who asks; where `BODY` stands; the plan, the two forwarders and three kinds of value among the limits; the wrong choice turned round; the finder's name from F-455; the mark | "but for an inherited generic method" and "Three kinds" say more than the code; the others pass |
| F-668 | 2,014 | 2,241 | that only the trait's component knows the method; "all such methods"; R-1264; the mark | "all such methods" says more than the code; "with the two other ways" fails the test; the others pass |
| F-455 | 4,579 | 5,716 | the class loader's part at an instance; who writes what; R-1264; the two sections of the specification; the two marks; what the comparison gave | the comparison says more than its source; the others pass |
| F-473 | 3,325 | 3,269 | "There are two cases."; the mark; the kind of the evidence | each passes |
| F-377 | 3,114 | 2,337 | that the code generator has no rule for `self`; "with no workaround"; the kind of the evidence | each passes |
| F-385 | 1,625 | 2,353 | what the owner is; why it must not be loaded; the wrong choice and its message; the mark | each passes |
| F-640 | 3,154 | 3,765 | "also where the value's type is a subtype"; R-1827; two places of a cast; the task's class in three sentences; the mark | "that cast dies" says more than its row; the others pass |
| F-669 | 2,169 | 2,092 | the limit R-1764; the kind of the evidence | both pass |
| F-672 | 2,067 | 2,301 | the method where the wrong choice is made; the symptoms of R-1829 and R-1830; the mark; the kind of the evidence | R-1830 lacks its condition; the others pass |
| All | 25,450 | 28,809 | | |

## For the coordinator

- `proposals.md`, "For a worker to run": both items are settled above, by runs 1 and 6. Nothing is left for a worker there.
- **`explorations/perf-probes/class-plan/known.tsv`** lacks the 20 differences of run 1. With a line for each of the four tests (R-1762 and R-1824 for two, a word for the other two), the tool ends with 0 on `main`, F-455's text on them goes, and the entry holds nothing that a later landing makes old. That is an edit of a tool's file, outside this chunk.
- The runs were made in my scratchpad, in a copy of both caches folders, which is deleted.
