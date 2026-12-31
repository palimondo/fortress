<!-- The assessor's report on the chunk "natives" (F-666, F-298, F-299, F-308, F-322, F-670, F-671, F-674, F-675) of the clarity workflow's re-sort mode: each entry's marks, each fault with its passage and its source, and what the writer can do with each claim. Read against the code of `main` at 3d82b9173c, the rungs' reports and skeptics' reports. Nothing was run. -->

# Assessment of the chunk "natives"

Claims are cited by `plan.md`'s numbers. The nine texts of `plan.md` are the texts of FACTS today, word for word (compared by script). Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`. "Read" means read in the code by me; nothing was run.

## The marks

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-666 | **fail:** C8 holds for walk only at walk's own operations, and the opening says "on both paths" | pass | **fail:** C11's "nothing anywhere else" is contradicted by the code | **fail:** C7 "stay two", C8 "vouches for", C10 "publisher of facts" | pass (it can take the refusals that F-298 and F-299 both hold) | **fail:** C11 against F-519 | reorganize |
| F-298 | **fail:** C8 is true against the prelude alone | pass | **fail:** C8, against the one library a run shows the opposite | **fail:** C3 and C4 ambiguous, C8 "walk's world" | **fail:** C7 is the rule's, said again in F-299 C6 | **fail:** C9 leaves out two commands | reorganize |
| F-299 | pass | pass | pass | **fail:** C4, C7 | **fail:** C6 and C7 doubled, C9 counts, C11 a bare list, C12 a list of 20 tests | **fail:** C6 "at load" against R-864; R-846 is no departure of this loader | reorganize |
| F-308 | **fail:** C7 generalizes over the one transfer that is no identity | pass | **fail:** C7 "The transfers are identities" is false for `Char` | pass | **fail:** C5 is closed rows' property, C1 a count in the opening | **fail:** C7 against F-307 | reword |
| F-322 | **fail:** C1 is wider than the rule | pass | pass | pass | pass | **fail:** C1 against F-666 C8 | reword (light) |
| F-670 | pass | **fail:** C2 and C3 tell the change | **fail:** C3's counts have no commit and no program | **fail:** C2 "both sides", "the springboard" | pass | pass | reword |
| F-671 | **fail:** C3 is wider than the code | pass | **fail:** C3, eleven kinds of class do not come through the function | **fail:** C2 "its questions" | pass | pass (F-18 beside it, see below) | reword |
| F-674 | pass | **fail:** C5 lists what works now | pass (C5's subscript and bound were seen in the rung's programs, not in the tests that C7 names) | pass | pass | pass | reword |
| F-675 | **fail:** C6 names less than what is left | pass | **fail:** C6 | **fail:** C2 "an entry"; C5 reads as if an unboxed `double` were a parameter today | pass | **fail:** C5 against F-667 | reword |

Keep 0, reword 6, reorganize 3, investigate 0. All nine go to rewrite. No entry fails the removal test whole.

## Sentences by which a reader would act or decide wrongly

These come first, since each is a fault of meaning and not of wording.

1. **F-298 C8, "a compile refuses it".** False against the one library. There a string outside the package compiles, and the program stops when it runs. Sources:
   - A run: `explorations/compile-ladder/plan-46/probes/tests-move/evidence/trials.tsv`, the line `NativeHelperOutsidePackageCompiled … link pass, run FAIL`, and that probe's `REPORT.md`, section 1.1: "The one library declares that name, so the program compiles, and its run stops: 'Implementation should not invoke builtinPrimitive …'". It ran at `a67d6e4a2a`, before the node. An older run agrees: `perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv`, "the XXX compile now succeeds: its pinned refusal is gone".
   - Read, today: `PreDisambiguationDesugaringVisitor.withNativeOperation` leaves such a body as it is, and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` declares `builtinPrimitive[\T\]`, whose body is `fail ("Implementation should not invoke builtinPrimitive " javaClass)`. The prelude declares no such name. That alone is why the compile against it stops, 'Variable builtinPrimitive is not defined.' (`compiler_tests/XXXNativeHelperOutsidePackageCompiled.test`).
   - What goes wrong: a worker takes a green `FORTRESS_LIBRARY=one` compile as proof that no glue class is bound. After the switch-over this is the only case.
   - P-58 asks the compiled path to refuse a string that names no helper, so this is a gap, and no row holds it (`ledger-find:should not invoke` gives R-1806 alone, walk's contract; R-849, R-865 and R-884 are closed). A run shows it, so the writer files a new row, and F-298 keeps the verdict with the row's label. Say in the row that the run is from `a67d6e4a2a`.

2. **F-666 C11, "a type that a helper is to take gets a row there, and nothing anywhere else on the compiled path".** False for a type whose values have a payload class of the run time. `JavaArrayStore` stands in `NativeTypes`' rows, in `NamingCzar`'s special types (`bl(oneLib, "JavaArrayStore", "FJavaArrayStore")`), in `runtimeSystem/Naming`'s maps (`bl("FortressLibrary", "$JavaArrayStore", "FJavaArrayStore")`), and has its class `FJavaArrayStore` in `src-one`. `NativeTypes.Row.inWrapper` itself asks `NamingCzar.jvmTypeDesc`. F-519 says the same in its text of today: "No place takes its rows from another … so a change of a type's representation must be made in each of the ten live places that has the type." A row whose type needs transfers also needs its two transfer methods in the helper class (`NativeTypes.transferred`). The sentence comes from `perf-probes/native-node/REPORT.md`, section 8, "gets a row there and nothing anywhere else", which speaks of the crossing alone. The true claim: the row is the one place that says how the type crosses; a type that the compiled path does not represent yet also needs its places of F-519.

3. **F-671 C3, "a pass over the classes of instances goes into `Stamping.stamp`".** It would miss each instance that has no template. `InstantiatingClassloader.loadClass` switches on the kind of the name, and writes arrows (`ARROW`, `ABSTRACT_ARROW`, `WRAPPED_ARROW`), tuples (`TUPLE`, `CONCRETE_TUPLE`, `ANY_TUPLE`, `ANY_CONCRETE_TUPLE`), unions, closures of plain functions, and the descriptors of tuples and arrows by its own methods, `instantiateArrow`, `instantiateConcreteTuple` and the others, each with a writer of its own. `GENERIC_FUNCTION`, `INSTANCE`, `INTERSECTION` and the descriptor classes come through `readAndExpandGenericThing`, which calls `Stamping.stamp`. The class comment says "the class of an instance … from the class of its template". A worker who gives instances an unboxed `double` puts his pass there and leaves every tuple and arrow out. Opening and C3 need "from a template", and the limit names the kinds that the loader writes itself (read).

4. **F-308 C7, "The transfers are identities".** False for the one into `Char`. `nativeHelpers/simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType` raises `IntegerOverflow` for a code point outside 0 to 1114111. F-307 says so. Seen in a run: `perf-probes/native-node/REPORT.md`, section 7, the program `CharOutOfRange`, `intNeg` bound at `Char`, prints `overflow`. The skeptic whom C9 cites, `rung-natives-hard/SKEPTIC.md`, looked at `simpleUnsignedIntArith` alone. The meaning of C7 stands for the other thirteen, and for the argument side of `Char`: the checker takes any helper over an `int`.

5. **F-675 C6, "the dispatch methods of `OverloadSet` still count their locals by hand".** They are not the only ones. In `InstantiatingClassloader` the methods that write arrows, tuples and unions, `instantiateWrappedArrow`, `instantiateAbstractArrow`, `instantiateConcreteTuple` and `instantiateUnion`, load by `mv.visitVarInsn(ALOAD, i + 1)` and the like, each parameter as one reference (read). The probe's list, `perf-probes/place-and-form/REPORT.md`, section 7, names `OverloadSet` as what it left, and does not speak of these. A worker who unboxes a parameter and mends `OverloadSet` alone gets wrong locals in a function value's `apply`.

6. **F-666 C8, "A Java `Object`, or the interface of `Any`, takes an argument of every type".** Under walk only for the helpers that walk answers with its own operations. `StaticNativeApp.choose` gives the rule `carries(r) = own || void || carried(r.java)`, and `carried` holds neither `Object` nor the interface of `Any`. So walk refuses any other helper over `Object`, which compiles. The opening says "on both paths".

## The settlements asked for

- **`remains.md`, F-298 and F-322; the map's section 8.** F-298: `NamingCzarJUTest.testForeignOneLibrary` is gone from the tree and from the entry; nothing to settle. The stale check on R-849's status: the entry names R-849 no more, and the row is closed. F-322, claim 3 without a row: closed by `d51a5be51`; both paths refuse now, and `one_library_tests/XXXNativeHelperStringParameterCompiled` holds it. F-299's count (373 of 401) and F-308's counts are gone from both; F-32 counts.
- **The map gives no fate for these texts.** So no claim differs from it. `plan.md` leaves each fate to the test.
- **Every test that the nine entries name exists**, also those by a pattern (`git ls-files`). Every report section exists. Two headings go on after the quoted words: `perf-probes/runtime-alone/REPORT.md`, "1. What the branch brings, and how a rung takes it".

## Entry by entry

### F-666 (reorganize)

- C1 to C4, C6, C9: right as read in `NativeTypes` and `Natives.scala`. C4's pointer to R-1807 is right.
- C5 lacks its limit: where two overloads fit and neither takes less, both paths refuse, 'has N overloads that fit the declaration's types' (`NativeTypes.choose`). It belongs with the refusals.
- C7, comprehension: "Two Fortress types of one Java type stay two: … and which of the two it computes is the binding's own claim". The point is that the rule does not see whether an `int` helper computes for `ZZ32` or for `NN32`. F-308 C7 holds the consequence, so a pointer with those words does.
- C8, scope: item 6 above. Comprehension: "with the cast that the declaration vouches for". It means that the compiled code casts the result to the declared type and nothing checks the helper against it.
- C10, comprehension: "the publisher of facts" reads as FACTS. It is the class `compiler/FactsPublisher.java`, which writes what a component publishes for others (F-630). `FortressMethodAdapter` and `StaticNativeApp` are the names that a search wants for the other two. By the test C10 stays: who changes the table must know whom it reaches.
- C11: item 2 above. The second half, "walk also needs the Java type in `StaticNativeApp`'s `carried`, `unbox` and `box`", is right (read).
- C12: ten tests. Those that hold the entry's own claims stay. `NativeHelperFlatStringResultCompiled` is F-322's subject.
- **What can come here from the chunk.** The refusals are the rule's, in the same words on both paths, and stand twice, in F-298 C7 and in F-299 C6. A program's own type of a row's name is refused by the match of C9, and stands in F-299 C7, in F-308 C5 and in F-642. Said once here, with the tests, both leave F-298, F-299 and F-308. This opening, "which helper fits a declaration, on both paths", leads a reader to them.

### F-298 (reorganize)

- C1, C2, C5, C6: right.
- C3, comprehension: "a function local to a block, a method or a field's initial value, and a method of an object expression". The reader takes "a method" and "a field's initial value" for two more items of the list. It means a local function, wherever it stands.
- C4, comprehension: "a coercion and a local function have none". None of what: `self`, not arguments. In the code, `method` is set for the members of a type but not for a coercion or a function of a `LetFn`.
- C7: moves to F-666, or stays as "a static error at the body". Only the place is this entry's.
- C8: item 1 above. Comprehension: "in walk's world, as in the count and distance stages" is an old name for the one library. There, the call is an ordinary one of the library's function, which the checker types at the expected type.
- C9, consistency: `fortress disambiguate` and `fortress grammar` pass a misspelt helper too, and `typecheck`, `desugar` and `compile` refuse it: rung P's `REPORT.md`, section 6, "A binding accepted now and refused before". What a worker decides by it is which command tests a binding, so the sentence says which ones run the check.
- C10: both pointers are right. R-375's few words are "no object expression compiles"; R-368's row holds the program.
- C11, C12: fine. `NeighbourCompilesJUTest.testTheParseAfterACompile` goes with C9.

### F-299 (reorganize)

- C1 to C3, C5, C8, C10: right as read in `StaticNativeApp`, `NativeApp.checkAndLoadNative` and `LanguageTypes.component`.
- C4, comprehension: "`self` is a type of the component that declares it". "It" is the type that declares the method.
- C6, consistency: "It refuses at load". A method of a generic trait or object is refused only when an instance's method is made (R-864, `tests/NativeHelperUncarriedSelfGenericObjectWalk`). The limit belongs in this sentence. "a parameter declared `String`" is F-322's.
- C7, comprehension: "So a program's own type of a row's name is none of the library's: `FlatString`, or `ZZ8` in a program that leaves the library's out". A reader cannot tell what walk then does. It refuses the binding. Moves to F-666.
- C9, ownership: "15 names", "eight", "seven" are counts that F-328, F-335 and F-333 own. What this entry needs is where the two routes stand, `OWN_OPERATIONS` and the rule for `arrayOps`, and the pointers.
- C11, ownership: "Departures of the loader: R-864, R-928, R-846, R-1806, R-1807." A bare list of numbers is no pointer. Each in a few words: R-864, above; R-1806, a binding with a contract stops at its first call; R-1807, a declared result wider than the helper's, or none, is refused; R-928, a program's object below the library's reader or writer traits loads, and its inherited native stops at the call. **R-846 is about glue classes,** which `StaticNativeApp` does not load: rung P's `REPORT.md`, end of section 5, "about walk's values and not about which helper fits". F-32 or none takes it; by the test I find no decision that needs it here.
- C12, ownership: 20 names of tests, and "the entries of the other families name their own tests", which says nothing about the tree. Keep one for each claim that stays. The own-type refusals go with C7.

### F-308 (reword)

- C7: item 4 above, with F-307 as the pointer for `Char`'s range.
- C1: "one of fourteen transfer helpers" puts a count into the opening. Two for each of the seven types is the property.
- C5: "An overloaded helper gets them as any other" is the property of the closed R-885. C3 says "where a declaration gives one of the seven types", without an exception, so nobody acts otherwise without it, once the skill's opposite sentence goes (below). The other half, "a program's own type …", is the match of F-666 C9 (closed R-886).
- C2 to C4: the mechanism that whoever adds such a type needs. It stays.
- C6, "Walk needs no transfer": right (`StaticNativeApp.box` reads the declared type's name). By reading, `FChar.make` checks no range, so `intNeg` bound at `Char` gives walk a character outside the range where the compiled path raises. See "For a worker to run".
- C8: the guards for `ZZ8`, `ZZ16`, `NN8` and `NN16` are not named; F-571 has them (`tests/SmallIntegerTypes`, on both paths).

### F-322 (reword, light)

- C1, scope and consistency: "Both paths refuse a helper parameter declared `String`". That holds where the helper takes a Java `String`. At a helper's `Object` a parameter of every type fits (F-666 C8; `NativeTypes.taking`, `r.carriesAny()`).
- `self` is refused in the same way: a method of the library's trait `String` binds no helper over a Java `String` (rung P's `REPORT.md`, section 9). The entry is where a reader looks for it, and the skill says the opposite today, so the sentence changes a decision.
- C2 to C6: right. The library's own pattern for C4 is `match` in `Library/FortressLibrary.fss`, whose overload over `String` takes a `typecase` of `asFlatString`.
- It stays an entry of its own: who binds a string searches for `String` and `FlatString`, which F-666's opening does not name.

### F-670 (reword)

- C1: right. The test reads `build` and `build-one`, and the classes of the default package, as `Union`.
- C2, present meaning: "the writers `ManglingClassWriter` and `ManglingMethodVisitor`, the reader `SignatureParser`, the springboard's name" is the list of what the rung moved. C5 holds the rule. F-521 and F-558 name the places of the writer and of the springboard's name where a reader needs them. Comprehension: "What both sides use" names no sides; they are the compiler and the run time.
- C3, evergreen and evidence: "loads 1,659 classes before its first line where it loaded 2,723, and none of the tree where it loaded 1,024; against the prelude it never loaded one". Counts to the unit, of a program that is not named (`fortress run` of a program that prints one word), at no commit. The one size that carries the reason: about a thousand classes of the syntax tree less at the start of a program on the one library, counted on the probe's branch (`perf-probes/runtime-alone/REPORT.md`, section 2). The rest is the report's.
- C4 and C5: what it means for the work, and right. The planner meets it at P-192's one table. One sentence can hold both.
- C6: the first half is the test's limit and stays. The second, "none of the run time's calls of `Class.forName` and `loadClass` puts a name of the compiler together, by reading", is a finding of that day (rung R's `REPORT.md`, section 7).
- C7: "which refuses a use as 'X uses Y'" is the words of a message that whoever breaks the rule sees.

### F-671 (reword)

- C1 and C3: item 3 above. "it loads no class and needs no class loader" is right, and `StampingJUTest` holds it.
- C2, comprehension: "The loader … answers its questions about other classes' files". Whose questions: the function's, through `Stamping.ClassFiles`. The second half, the loader made when it is first asked for, is the comment of `InstantiatingClassloader.only()`. A worker who calls a static member of the loader from the compiler would act the same without it.
- C4: right (F-521: every class that the loader's writer has begun since the JVM started). What it means: two stampings of one template are the same bytes only in the same order of classes.
- C5, C6: fine.

### F-674 (reword)

- C1 to C4: right as read in `CodeGen.onEmptyStack`, `above`, `handOver` and `CodeGenMethodVisitor.waiting`.
- C5, present meaning: "So the three stand as an argument, an operand, a tuple's element, a receiver, a subscript, a generator's bound, and in the later arm of a parallel group". It is the property of the closed R-322 and R-526, and the opening's "wherever they stand" says it. The task in which a reader meets it is a program with a `try` in such a place, or a new test of one; he acts the same on the opening.
- C6: it stays; it is what the entry is for. The words "The choice that a later worker would get wrong" can go for the fact itself: a value that stays on the stack is seen by such a block only if it is registered.
- A limit that the code shows and the entry lacks: `CodeGen.keep` stores each waiting value by `ASTORE`, as a reference of one word. Whoever lets an unboxed `double` wait has to change it. Read, not in the report; the writer adds it only as read.

### F-675 (reword)

- C1: right. "a `long` and a `double` in two" is a second claim in the opening.
- C2, comprehension: "or from an entry, `Entry.slots()`". An entry is a method's `Entry` (F-667), and the pointer is missing.
- C3, C4: right. C3's list of users is found by a search for `Slots.`; what stays is that both the code generator and the class loader ask it.
- C5, consistency: "once an unboxed `double` stands before it". No parameter is unboxed today (F-667, "one boxed reference everywhere today"). A `long` is one already: a generic method's finder is `(JLjava/lang/String;)Ljava/lang/Object;` (`Entry.FINDER_SIGNATURE`).
- C6: item 5 above. The limit needs its consequence: these places are right only while each of their parameters is one reference.

## Outside the chunk, for `proposals.md`

- **F-18** says that every generic class and every generic function's closure "is expanded from its template in one method, `readAndExpandGenericThing`". That method calls `Stamping.stamp` now. The two entries do not conflict, but F-18 sends a worker to the loader for a change that F-671 places in `Stamping`. Leave F-18, and name it there.
- **F-642** repeats F-666's match by the api ("A native binding's type is read with its api too"), with a pointer. It can stay.

## Rows

- **R-846, a false sentence in its notes:** "A helper bound in a method of the trait `String` would get the same text through `getString()` (`StaticNativeApp.java:294`)." Such a binding is refused at load since the row of `String` holds at a result alone (`NativeTypes`, `Use.NO_PARAMETER`; `StaticNativeApp.choose`, `takes`). F-299 names the row, so the writer can correct it in the same run.
- **A new row** for item 1.
- R-864, R-928, R-1806, R-1807, R-375, R-368, R-845: they agree with the entries.

## For the skill writer

The skill `fortress-repo` still describes the rewrite at the parse. Rung P's `REPORT.md`, section 9, lists it. The sentences that an entry of this chunk makes false:

- `references/compiler.md`, "Natives": the rewrite as a generated `import java` and `compiler/BuiltinPrimitiveRewriter.java`; the cases of a varargs parameter and of a local function; the message for a string outside the package, which holds against the prelude alone; "`compile`, `disambiguate`, `grammar`, `desugar` and `typecheck` rewrite the body"; the two bullets on the stages, a varargs parameter and a component with a grammar; "The transfer helpers return their argument unchanged"; "If the class has more than one method of the helper's name and number of parameters, the rewrite adds no transfer helper"; the wrapper generator that skips each array type; `F-321`, which is gone.
- `references/interpreter.md`, "Natives": the rows of `JavaString`, and of `String` as `self`; the paragraph on a program's own `FlatString` or `JavaString`; the messages 'not found' and 'names no static method of'; in "The trap of `String`", the helper bound as `self`.
- `references/compiler.md`: an `atomic`, a `try` or a `label` that can fail with a `VerifyError` (F-674).

## For a worker to run

1. On `main`, `FORTRESS_LIBRARY=one bin/fortress compile` and `run` of `compiler_tests/XXXNativeHelperOutsidePackageCompiled.fss`: does it still compile, and stop with 'Implementation should not invoke builtinPrimitive java.lang.Math.abs'? The run that shows it is from before the node. By reading, nothing changed.
2. `perf-probes/native-node/programs/CharOutOfRange.fss` under walk: does `intNeg` bound at `Char` give a character outside the range, with no error, where the compiled path raises `IntegerOverflow`? By reading, `FChar.make` checks nothing. No row holds it.
