<!-- The cold read of the rewritten entries of climb batch 44b's record landing: what each entry says to a reader who has only the worker's skill. -->

# Cold read of `clean.txt` (55 entries)

Read with `CLAUDE.md`, the `fortress-repo` skill's core and its references, without `revival-changes.md` and `sources.md`. Nothing else was read. In "Could not resolve", *concept* means a term that I lack and did not find in the skill; *wording* means that the sentence reads two ways or that I could not parse it.

## F-589

- **Established:** The compiler's disk caches are a store. Each kept result is a file that never changes, and its name carries a hash of everything that it was made from. A compile only asks whether the file of that name exists. Dates count for nothing. The `.fingerprint` file beside the entry lists what was hashed. `bytecode_cache/X.jar` is only a link to the jar that X means now.
- **Conditions:** Walk and the compiler. The compile side is sound, with the listed holes: `fortress run` checks nothing; compiling a program does not look at the library's jars, though `link` does; class headers read for stack-map frames are in no fingerprint; a compiler patched by classes put earlier on the class path, the `fortress.analyzer.*` switches and `fortress.disable.contravariance` do not change the name. Each unit keeps its four newest entries of each kind, and code in use.
- **Consequence:** Do not `touch` a file to force a compile: change its text, or remove `analyzed_cache/X-*`. Give a patched or switched compiler a caches folder of its own. Use `compile -debug repository 1` to see what was in the store. After a library change, `link` and do not only `compile`.
- **Evidence:** `repository/ComponentStoreJUTest`; two `typecheck` runs over one folder for the answers switch; the other limits are read in the code.
- **Could not resolve:**
  - "the library's root apis" (*concept*): not defined; I guess the apis that every component imports without naming them. The root apis also appear twice in the list of the hash's lines, once alone and once under "each source".
  - "unit" (*wording*): a component or an api, I assume; never said.
  - "name" (*wording*): first the entry's file name with its hash, then "the code that the name X means now" and "the code that a name ... uses", where it is the link. The reader has to switch senses.
  - "a compile only looks whether the entry of that name is there" against "A compile makes X's jar again if its content is not the one that its fingerprint ends with" (*wording*): the second is a check of the content, so "only" is too strong.

## F-25

- **Established:** The compiled path's class loader holds one lock, the loader itself, for the whole of each class load. So two threads never build classes at the same time, and a nested load re-enters the lock that its thread holds. Without it, two first loads could race and end in a `NullPointerException`.
- **Conditions:** Holds while no loader of the tree registers as parallel-capable. The failure was shown at four threads.
- **Consequence:** Rely on safe first loads of instantiations from parallel code. Do not remove the lock, register the loader as parallel-capable, or touch `history` outside the lock. A change near it needs the atomic runs.
- **Evidence:** `compiler_tests/FirstLoadThreadsRungG`, 5 failures of 5 without the lock and 5 passes of 5 with it; it is one of the gate's atomic runs.
- **Could not resolve:** nothing.

## F-36

- **Established:** In the code generator, `FnNameInfo.boundsFor` maps a type parameter to its bound and each size, `bool`, `opr`, `dim` or `unit` parameter to itself. So methods with such parameters of their own are checked and compiled. A size stays as a symbol in the template's name, and the class loader replaces it, folds arithmetic on sizes and fetches the descriptor.
- **Conditions:** `dim` and `unit` are known only by reading, and the checker does not infer them. A value whose type has a `bool` argument still stops at run time. An `opr` argument exists only at compile time.
- **Consequence:** A worker may write size, `bool` and `opr` arguments of a method on the compiled path, but should not make values of a type with a `bool` argument there. The mangled name needs no descriptor.
- **Evidence:** `compiler_tests/BoolStaticArgMethodWrittenLink`, `GenericNarrowThroughLaterSupertrait`; code reading.
- **Could not resolve:**
  - "gives a type parameter its bound ... as its static argument" (*wording*): the entry does not say when `boundsFor` is asked, or for what, so the headline says what the function returns but not what it is for.
  - "a method's own size, `bool` or `opr` parameter written at a call" (*wording*): either a call that writes an explicit static argument for the parameter, or a call inside the method that passes the method's own parameter on.

## F-37

- **Established:** Compiled, a `typecase` clause at a type with a size, such as `Vec[\ZZ32,3\]`, is one `INSTANCEOF` against that instantiation's class. It therefore tells size 3 from size 4 without reading the size's descriptor. In a generic function the class loader has already put the size in.
- **Conditions:** Compiled path only; the size may be a numeral or a static parameter of the enclosing function.
- **Consequence:** A worker can branch on a sized type in a `typecase`, and pays one class test.
- **Evidence:** `compiler_tests/NatRtCase`, `one_library_tests/NatRtCaseGen`; the bytecode was read.
- **Could not resolve:** nothing.

## F-71

- **Established:** Of three ways to have a `typecase` give a name the clause's type, only `typecase e of y: T => ...` works at every clause on both paths. `typecase x of T` narrows `x` when compiled only at a clause strictly below its type. `typecase x = e of` is in the language but parses as an equality, so neither path accepts it (a parser defect, R-1209).
- **Conditions:** Compiled, the clause's name has the lower of the clause's and the selector's types, or their intersection where neither is below the other or the selector is a union. The shorthand rebinding covers an immutable variable, not `self`, named without an api, at a guard that is a type. Walk narrows in the shorthand form always.
- **Consequence:** Write the clause-binding form. A clause at a trait that the variable's type does not extend needs the named binder.
- **Evidence:** the listed tests in `compiler_tests/` and `one_library_tests/`; walk's shorthand and the refusal of the binding form by probes only; tuples of variables by reading only.
- **Could not resolve:**
  - "over a pair that holds a conditional of two objects" (*wording*): I take it as a tuple one of whose elements is an `if` expression with an object in each branch, so of a union type. "Conditional" elsewhere in these entries means conditional extension.
  - "So a `typecase` over a variable needs no named binder at a clause below the variable's type" (*wording*): it reads as true of every variable, but the sentences before exclude `self` and mutable variables.

## F-97

- **Established:** The gate's step 7 compiles and runs the interpreter's suite programs that are on a list, each under the library that the list names, and judges each by its own checks. It never compares with an earlier run. Programs of `ProjectFortress/tests/` that the batch added or changed are tried under both libraries.
- **Conditions:** All but two listed programs run under the one library. Those two run under the prelude because of real gaps (R-747, R-1482). One JVM compiles all of a library's programs in turn, 120 s each; then the programs run two at a time. The step took about 11.5 minutes at batch 44b.
- **Consequence:** A listed program that fails is red unless its rung declared it in `expectedMoves`. A tried one that passes joins the list. A program that compiles differently after others than alone shows a compiler defect.
- **Evidence:** read in the tool and the list; the time from the gate's log.
- **Could not resolve:**
  - "R-1482's has a ledger note" (*wording*): against R-747's program, which a test holds as an expected failure, I take it that no test holds this one and only the ledger row says so.
  - "for 562 compiles" is more than the reader can check against the list; whether it counts tried programs under both libraries is not said.

## F-133

- **Established:** In the one library, ranges of a single index exist only over `ZZ32`, with or without a stride, and mapping a range gives something indexed by `ZZ32`. Ranges at the ends of `ZZ32` have the right size and elements under walk.
- **Conditions:** Under walk, some operations on a strided range whose span leaves `ZZ32` still raise `IntegerOverflow` (R-1474). Compiled, `seq(a:b:c)` is refused, since `Range[\ZZ32\]` is no generator, and `SUFFIX_SUM` dies. The compiler's own library has no strided range and its range `IN` and `=` always answer `false`.
- **Consequence:** Do not write ranges over other integer types, nor a strided `seq` in code that must compile. Be wary of a parallel loop over a huge strided range: `midAmt` can overflow.
- **Evidence:** the listed `tests/Range*`, `SeqRangeTopRungO`, `StridedSpanWalk`, `RangeDeclarations` and `IntegerOrderNumerals`; the `midAmt` defect by reading only.
- **Could not resolve:**
  - "the full sequential ranges' `map`" (*concept*): "full" as a kind of range is not in the skill; I guess a range with both bounds given.
  - "The one library" and "the interpreter's library" name the same thing in one entry, beside "the compiler library", which I take as the prelude (*wording*).
  - "a range that reaches `ZZ32`'s minimum or maximum ..., strided ones included, where a difference of its bounds leaves `ZZ32`" (*wording*): the last clause could restrict all these ranges or the strided ones alone.
  - `DOTMINUS` (*concept*): I guess the wrapping minus.

## F-147

- **Established:** Under walk, `override` is accepted only if it overrides something, and a declaration overrides an inherited one when each of its parameter types is a supertype of the inherited one's, and at least one is strictly wider. The return type must be a subtype.
- **Conditions:** `self` is not counted. Arguments are compared as one tuple, so `m(x: Any)` overrides `m(a: ZZ32, b: ZZ32)` and `m()`. Exceptions: at an instance of a generic trait that an object without static parameters extends, equal types also count; a setter never overrides a getter; an `override` in a trait with a bounded static parameter of its own overrides nothing though it loads (R-1291). Some generic and `where` cases are not checked (R-693, R-1214).
- **Consequence:** Do not write `override` on a redeclaration at the same parameter types, except in the generic-instance case: walk refuses it. An object below an abstract `override` must give a body.
- **Evidence:** `tests/Override*Walk.fss`, `AbstractOverrideUndefinedWalk` and the other tests named; the specification's "Method Declarations".
- **Could not resolve:**
  - "after the desugarer what they answer tells them apart, a setter `()`, which the desugarer writes where the setter leaves it out, and a getter not" (*wording*): it needed three readings; I take it that the return type `()` marks a setter.
  - "a varargs declaration is read at its expansions" (*concept*): the expansions are not explained; I guess one fixed-length declaration for each number of arguments.
  - That equal parameter types give no override in the ordinary case follows only from "not all are equal"; for a reader from Java or Scala this is the surprise, and no sentence says it plainly.

## F-173

- **Established:** The specification's type-inference chapter says what the compiled checker does: choose the declaration, then infer its static arguments. A type parameter mentioned inside another type is fixed by the argument there. One that is a parameter's whole type takes the narrowest type that all those arguments have or convert into. Without one it takes its bound, narrowed by the expected type. It is never `BottomType`.
- **Conditions:** The compiled path departs where the prelude lacks the `NN32` to `ZZ64` coercion (R-442) and where an overloaded function stands beside a value of its result's type (R-1700). Walk infers from run-time types and departs in five listed cases.
- **Consequence:** Take this as the rule for inferred static arguments. Do not take walk's inference, or the order of declarations in R-1700's case, as the rule.
- **Evidence:** `compiler_tests/InferLone*`, `tests/InferLone*Walk.fss`, `compiler_tests/XXXInferPromoteNN32`; the chapter itself.
- **Could not resolve:**
  - "It states P-46 (...) and P-49 (...), a numeral beside a value of a known type at the value's type (F-599)" (*wording*): the last phrase hangs. I read "with a numeral ... taken at the value's type".
  - "Where there is none, and no numeral settles the tie" (*wording*): how a numeral settles a tie, and what tie there is when no type is narrowest, is not said here.
  - "on a call written as an argument (R-705)": what walk does differently there is not said.
  - Whether the R-1700 case is a defect or an open question: the first half says "departs", the second that the verdict is the curator's.

## F-174

- **Established:** The specification has the overloading rules of the team's OOPSLA 2011 paper: No Duplicates, Return Type and Meet. A declaration with static parameters stands for all its instances. It also states a positional restriction (same kinds of static parameters in the same places, and return types compared by position), and calls it the compiled path's, not the language's.
- **Conditions:** Both paths refuse overloading a function of one parameter whose type is a type parameter written `T extends Any`; with no `extends` written it is allowed. Each path refuses or fails some sets that the rules allow (listed, with rows).
- **Consequence:** Do not write `T extends Any` on a sole parameter of an overloaded name. Before writing an unusual generic overload set, check the listed rows. Do not treat the positional restriction as settled: the text and P-45 disagree, and the curator has to decide.
- **Evidence:** read in the specification; the rows carry the failures.
- **Could not resolve:**
  - "P-45 keeps it as the rule of the old sentence that survives" (*wording*): which old sentence is not said.
  - "The specification so states P-45 and P-42" right after "The section and P-45 conflict" (*wording*): I read "states P-45 apart from the positional restriction".
  - "the type group" (*wording*): I take it as the team's group on types; not in the skill.

## F-229

- **Established:** `array1` and `array2` decide between a vector or matrix and a plain array by a `typecase` on a never-called function of type `T -> T`, which stands for the element type. There are branches for the twelve number types only. An arrow type matches only its own number type, which is why the witness is an arrow with `T` on both sides.
- **Conditions:** Both paths. Any other element type, `Number` and `AnyIntegral` included, gets a plain array; walk refuses the element type `()`. An array of `Number` elements is a vector by the specification, which is contested (R-729).
- **Consequence:** To choose by a type parameter with no value at hand, use this witness. Do not replace it with a plain overload beside the generic factory: walk refuses the pair at load. Do not expect `Vector[\Number,n\]`.
- **Evidence:** `tests/ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber`, `ArrayFactoryOtherTypes`, `ArrayInferredElementVectorWalk`; the plain-factory alternative by one probe.
- **Could not resolve:**
  - "(P-84; P-85, its return after the switch-over)" (*wording*): what returns, the unboxed store or something else, is not clear.

## F-237

- **Established:** When a call's result type breaks a bound because of the call's static argument, the checker reports the error at the call, not at the callee's declaration, once for each such call. A type that is written ill-formed is reported where it is written.
- **Conditions:** Compiled checker; the place affects the message only, since the program is refused anyway. Of two nested calls of one callee with static arguments that print alike, only the inner is reported (R-776). A variable's right-hand side is checked before its uses.
- **Consequence:** Look at the reported call for the bad static argument. In a test that pins such errors, do not count on an error for the outer of two nested expressions.
- **Evidence:** the six `compiler_tests/XXXStaticArgBound*` and `XXXIllFormed*` tests; the code of `TypeWellFormedChecker`.
- **Could not resolve:**
  - "the expressions that a call's value flows to share its type node and add no error" against "Of two nested expressions that share an ill-formed type, whether the outer is reported too depends on which types ... normalised before" (*wording*): the first says that a shared type adds no error, the second that it may. I take the first as one node and the second as equal types in two nodes, but "share" serves both.
  - "keeps the first place of equal types" (*wording*): the place in the source that the type carries, I assume.

## F-240

- **Established:** At climb batch 44b's gate the count stage took about 502 s and the distance stage 648 s, nearly all of the latter for `FortressLibrary`. Both ran at the lowest priority beside the suites. With little beside them, at batch 43, they took 106 s and 160 s.
- **Conditions:** A 4-CPU 2.10 GHz Xeon under load; load can more than double a time.
- **Consequence:** Do not read a change of these times as a change of the checker unless load and host are alike. For planning a stage away from the suites, expect minutes, not ten.
- **Evidence:** file times of the gate's log for the count stage; the `#seconds` row for the distance stage.
- **Could not resolve:** nothing. ("The last landed gate" goes stale with the next one, but the batch is named.)

## F-255

- **Established:** The checker takes a conditional `extends` entry, `extends P where { T extends C }`, as true exactly where the constraints hold: in subtyping, in finding a type's parents, and in the overloading check of each trait or object. Members are checked with the condition assumed; value parameters, static parameters and the other clauses without it.
- **Conditions:** Only a clause that binds no variable and holds trait constraints alone; any other is read as an unconditional parent. Walk and the compiled run time treat the parent as always there (R-774). A member checked under the condition can be called where it fails (R-773); an implementation of a conditionally inherited abstract method is refused as ambiguous at a dotted call (R-1407); a compiled object can run a replaced method (R-1740).
- **Consequence:** A worker may use such an entry as `List` does, but must not put in a value parameter's type something that needs the condition, and must not count on the run time to respect the condition. Contracts and `throws` clauses of traits and objects are not checked.
- **Evidence:** the long list of `compiler_tests/*CondExtend*` and `*Conditional*` tests, two more tests; three rung reports.
- **Could not resolve:**
  - "each provider's overloading check" (*concept*): "provider" is never defined; I take it as a trait or object that has the declarations of a name, its own or inherited. "Declarer" the same.
  - "in readings, one for each set of the conditional entries' constraints under which the provider reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations" (*wording*): I get the idea, one check for each combination of conditions, but could not restate the skip rule with confidence.
  - "the overloading checker's `above`", "`checkEC`", "the solver", "instantiation exclusion" (*concept*): names inside the checker. I match the last with the skill's rule that no type extends two instances of one trait.
  - "The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended" (*wording*): "as extended" means "as an unconditional parent", I assume.
  - The parenthesis after "a conditional parent's only where its constraints hold" (*wording*): a colon-long sentence with three subjects; I needed to guess that `excludesClause` and `checkEC` split the work.

## F-283

- **Established:** All 52 programs that the team's `DemoTests` lists run to their end under walk, without printing "fail".
- **Conditions:** Run one at a time from `ProjectFortress/demos` on empty input, with special settings for `wordcount2` and `tennisRanking`. `Generator2Demo` takes 5 to over 10 minutes, and can stop with `IntegerOverflow` on random data.
- **Consequence:** A demo that no longer ends is a regression, except one overflow stop of `Generator2Demo`. A batch's gate runs them only when a rung changed what walk runs.
- **Evidence:** climb batch 44b's gate summary, '52 run, 52 reached their end'.
- **Could not resolve:**
  - "Of the 52, the compiled checker refuses `trips.fss`" (*wording*): it does not say under which library, nor whether the other 51 pass the checker, or also run compiled. P-79 says that F-283 "holds how the 52 run on each path", which this one sentence hardly does.

## F-294

- **Established:** By the specification's export rule, a component must declare every field and method of an api's trait or object, and give a body to each method that the api does not mark `abstract`, even in a trait whose `comprises` clause lists only types that define it. An abstract method needs its header only.
- **Conditions:** The compiled check enforces this with two departures: it accepts a value parameter written `var` in the component, and it asks an equal return type where the rule allows a narrower one (R-1348). Walk compares only type aliases (R-841). Whether a method at a wider parameter type satisfies the api's is open for the curator.
- **Consequence:** In a component, repeat each api member with the api's exact header, abstract ones too, and give the concrete ones a body. Passing under walk proves nothing about the export.
- **Evidence:** read in the source and the specification; one probe's run; `compiler_tests/XXXApiFunctionalMethodOfComprisedObject`.
- **Could not resolve:**
  - "It also refuses a component's trait member without a body that the api does not declare ..., as the export section states" (*wording*): it follows "departs from the rule in two ways", so it first reads as a third departure; "as the export section states" says that it is none.
  - "stays" in "`apis.tex` ... asks no body of an abstract member, and stays" (*wording*): the text is unchanged by the revision, I assume.

## F-334

- **Established:** Where the checker has to sort declarations, coercions or ancestors by "more specific", it now uses a sort made for a partial order, and asks about each pair once.
- **Conditions:** Compiled checker. Candidates come in the order of their declarations' places; ties are F-408's subject.
- **Consequence:** A name may have 32 or more candidates at a call. In new checker code that orders by specificity, use `PartialOrder.minimal` and `linear`, not a library sort.
- **Evidence:** `compiler_tests/PartialOrderCandidatesCompiled`, `TieAmongMostSpecificCompiled`, `PartialOrderJUTest`, the distance stage.
- **Could not resolve:**
  - "no call stops it at 32 candidates or more" (*wording*): why 32 is not said. I guess that Java's own sort throws on an inconsistent order from 32 elements up.
  - "the distance stage, which checks `Char` to its end": I guess a component `Char` whose check once stopped there.

## F-345

- **Established:** The specification now describes numerals as values of compile-time types, `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, which each number type converts from by a generic coercion. An expression of numerals alone is folded first. A place that fixes a type converts the numeral to it; elsewhere there is a default. String literals are specified too.
- **Conditions:** It is about the text, not about what either path does. The numeral types may be written only as parameter types. The chapter on binary words keeps declarations that no library has.
- **Consequence:** Cite these chapters for how a numeral or a string literal gets its type. A program's own number type can take a numeral by declaring such a coercion, with a `where` clause to refuse some values.
- **Evidence:** the specification built without undefined references, once, at the rung; no gated test.
- **Could not resolve:**
  - The four numbers `n`, `m`, `r`, `v` (*concept*): what each stands for is not said; I guess digits, radix and value.
  - What the string-literal part says: the entry names P-171 and an appendix entry, and no content.
  - "any other expression of numerals alone, folded first, through its coercion from the folded constant's default type" (*wording*): it is still about a program's own type, but three clauses after the words that say so.

## F-354

- **Established:** The compiler is deterministic. Two compiles of one source from empty caches by one build give class files that are equal byte for byte, whatever else the JVM compiled, wherever the program lies, and under any identity hash. The class loader stamps the same classes in two runs. The entry names each place where a counter or an order was fixed.
- **Conditions:** Compare jar entries, not jar files, since each entry carries the time of writing. Exceptions: a library component compiled from another tree than `FORTRESS_HOME`; caches in different states (R-1610); ties between a program's and the library's declarations, which follow the absolute path (by reading).
- **Consequence:** Any difference between two compiles is a defect. New code must number generated classes for each component and temporaries for each compilation unit, never in a static; must pass a name made from a place through `Naming.withoutFolders`; and must sort any set of `Functional`s or `TypeStructure`s before it writes bytes. A refactoring can be checked by comparing class files.
- **Evidence:** many `*JUTest`s by name; comparisons of jars at several commits, each made once.
- **Could not resolve:**
  - "two runs of one compiled program stamp the same classes" (*wording*): the headline is general, but the evidence is one program, at one thread, at class-file version 50, where the skill gives 69 today. I cannot tell whether it is established now.
  - "wherever the source sits" (*wording*): the headline has no limit, yet the limits name library components and ties by absolute file name.
  - "narrowing bridge", "a generic call's finder", "gives its schema", "forwarder", "closure-table field" (*concept*): parts of the generated code that the skill does not explain.
  - "the types and sizes that it opens from a `comprises` clause, as `E#22`" (*concept*): the skill calls these fresh types; "opens" is the record's word and is not defined in it.
  - "Where two members of an overload set share a JVM signature, the set that a dispatch method is written over is the less specific member's set of members, which holds the other's" (*wording*): not parsed with confidence.
  - "the override a hidden declaration's bridge goes to" (*wording*): not parsed.
  - The entry is so long that its one rule for a worker, "The choices a later worker would get wrong", is hard to find in the middle.

## F-366

- **Established:** When a call has a numeral and no value beside it that gives a type, the numeral may pull the call to a more specific declaration through its own coercion, but only to one whose parameter types are strict subtypes of those of the declaration that takes the numeral at its default type. So `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, but `f(1.5)` runs `f(x: RR64)` beside `f(x: RR32)`.
- **Conditions:** Both paths. A value's coercion never does this. Departures: a numeral beside a value typed `Any` under walk (R-1016); a numeral at an `AnyIntegral` parameter compiled (R-1277); two numerals against a pair parameter on both paths (R-1558, R-1705). On the prelude, `=/=` and `=` with a numeral fail at `RR32` (R-1059, R-528).
- **Consequence:** A program may write `u = 0`, `h = 0.5` and `1.0 s` without converting the numeral. Do not rely on two numerals reaching a declaration at narrower types beside one at `Any`.
- **Evidence:** the seven `Numeral*` tests and `tests/NotEqualNumeral`; walk's cache key test.
- **Could not resolve:**
  - "one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping" (*wording*): below what is not said at that place; I take it as below those of "the declaration that fits it at its default".
  - "as one of as many parameters" (*wording*): I read "as it reaches a declaration of that many separate parameters".
  - "the report says which choices walk keeps" (*wording*): which report, so late in the entry, only becomes clear from the Detail.
  - "`u = 0` ... are `true`" on both paths, "but on the compiler's prelude ... `u = 0` at `RR32` overflows the stack": the first sentence is thus true of the compiled path under one library only at `RR32`.

## F-443

- **Established:** A program that walk runs can still fail when compiled against the one library, in three ways: the run dies, the run gives another value with no error, or the checker refuses it. The entry lists the known cases with their rows.
- **Conditions:** The compiled path under the one library, but R-1464 and R-1688 were seen on the prelude. The wrong values come from calls that run a less specific or a replaced declaration.
- **Consequence:** Do not take a compiled value as right because no error came: compare with walk in the cases listed (generic dotted methods redeclared in a subtrait, two varargs functions, an `override` at `Any`, conditional parents, `where`-variable `comprises`). When a fix of the switched tree shows a new failure, expect that the fix has uncovered it.
- **Evidence:** runs of each row's program; R-1283 has none, and R-995 has no program that shows it.
- **Could not resolve:**
  - "A numerals' array literal" is clear, but "a built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time" (*wording*): what follows for a program is not said.
  - "The walls that only a tree switched onto the one library shows stand one behind another" (*wording*): "wall" is in the skill only for the code generator's refusals; here it seems to mean any obstacle.
  - "for the lists and the vectors" in the Detail: the entry has no case about vectors.

## F-449

- **Established:** `fortress compile P.fss` compiles only P. If a component that P imports was never compiled, the run dies at that component's first generic member, 'Unable to read serialized data for ...'. `fortress link P.fss` compiles every needed component first, the library too, then P.
- **Conditions:** The same message can come from a defect of some pairs of generic declarations (R-537).
- **Consequence:** Use `link` for a program with imports, with empty caches, or after an edit of an import: `compile` leaves the old import in use without a word. Before you record a gap from this message, link the program and run it again.
- **Evidence:** runs at three commits, no test; 581 class files equal to those of the library order.
- **Could not resolve:**
  - "Limits: that `compile` alone leaves the import uncompiled was run on one program, against the prelude. Observed in runs at `690f0eaa69`, against the prelude and the one library, with no test: ...; the import that `compile` leaves uncompiled, at `8d7128af67`, on `...C6Ctx.fss`" (*wording*): I cannot tell which program is the "one", since three programs are named, nor which claims were seen against the one library.

## F-522

- **Established:** On one measurement, of the 2,463 compiled JUnit tests written for the prelude, 1,485 pass under the one library as run. Of the 978 failures, 740 come from one failed link that spoils every later link in its JVM; without them, 2,225 pass. The remaining 238 failures are sorted into classes, most of them names or values that only the prelude has, and four programs are real gaps.
- **Conditions:** Commit `b8fccfd90d`, one run at four threads. The `XXX` tests whose failure is gone were not run as positive tests.
- **Consequence:** At the switch-over, most compiled tests move without change. A mass of 'StringVector is undefined' failures is one cause, not many.
- **Evidence:** the full run of three tracks and of step 7's list on one worktree and machine.
- **Could not resolve:**
  - "440 of the 552 affected programs pass, and the 112 that fail again are among the 238 failures left" (*wording*): 978 less 740 is 238 already, so I expect the 112 to be part of the 740. How they are in both, or whether 740 leaves them out, is not said; programs and tests are mixed in the count.
  - "F-496's 38 of 40, each run alone, agrees with the 90.3 %" (*wording*): 38 of 40 of what is not said, and 95 % is not plainly 90.3 %.
  - "the class 26/53 without it" is readable only after working out that the pairs are programs/tests.

## F-562

- **Established:** When an overloaded function is passed to a generic function whose parameter is an arrow type such as `f: T -> U`, the checker works out the static arguments for each of its declarations. If more than one distinct answer fits, it refuses the call and asks for written static arguments.
- **Conditions:** Compiled path, both libraries; also where one declaration's domain lies inside another's, and where only coercion finds the second answer. Not at a parameter that is wholly `x: T`. Not checked for a generic coercion from an arrow type, nor in full past 64 choices. One defect: `give(hh, true)` depends on the order of `hh`'s declarations (R-1700).
- **Consequence:** Write `app2[\String, ZZ32\](hh)` or give an expected type. In the checker, put such a refusal into both inference paths.
- **Evidence:** `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, `OverloadedFnValueBesideResult.test` and its `XXX` pair.
- **Could not resolve:**
  - "A defect: ..., and which verdict is right is the curator's to decide" (*wording*): I take the defect to be the dependence on order, and the open question which of the two answers it should always give.
  - "the attempt with coercion solves the constraint by the same first branch of an `Or`" (*concept*): the constraint solver's form is not in the skill.

## F-630

- **Established:** When the code generator needs something from inside another component, for now only a numeral coercion's body for folding, it gets it as a small published text, not by opening that component's tree or jar. Each answer that it used goes into the hash of the jar that it made. So a changed body gives a new jar, and an edit that touches no used fact leaves the jar as it is.
- **Conditions:** Only bodies made of constants, parameters and calls are published. A component that fails its check publishes nothing, and the reader then calls the coercion at run time. Class headers for stack-map frames are read outside this road.
- **Consequence:** Use `FortressRepository.facts` for any new question about another component. Do not look for a small program's compile time in the reading of the library's trees: it does not read them.
- **Evidence:** `ComponentFactsJUTest`, `NumeralCoercionFoldJUTest`; one logged compile.
- **Could not resolve:**
  - "each answer is in the name of the code that asked" (*wording*): "the name of the code" is the jar's file name with its hash, which only the later sentence on the fingerprint makes clear.
  - "the declarations of its functions and methods of each name of which one body lies in a small language" (*wording*): I read "for each name with at least one such body, all its declarations".

## F-586

- **Established:** The checker keeps the answer to a yes-or-no question on two types and does not work it out again. It also compares two declarations' types only when a cheap number computed from their trait names and shape, the outline, is the same.
- **Conditions:** An answer that depended on the context of static parameters is kept only in that context; one that opened a size is not kept. The switch `fortress.analyzer.answers.cache` turns it off, but not the kept coercion arrows. Pairs of generic declarations are still compared each time. The numbers come from a probe tree, not the landed one.
- **Consequence:** Send a new judgement on two types through `TypeAnalyzer.answered`; do not give it a map of its own.
- **Evidence:** `TypeSchemaAnalyzerJUTest`, `AnswersMemoJUTest`, `compiler_tests/XXXSizeConditionCoercionTwoScopes`; node counts of the probe.
- **Could not resolve:**
  - "kind environment" (*concept*): not in the skill; I take it as the static parameters in scope with their kinds and bounds.
  - "stays in its analyzer and marks its reader" (*wording*): what the mark does is not said; I guess that an answer built on it is then kept no wider.
  - "a type of a reference" (*wording*): a reference to an overloaded name, I assume, which has several arrow types.
  - "Two written types with a type parameter are never found alike, the same text twice included (R-1673)" (*wording*): whether this is a cost, or can give a wrong answer, is not said.
  - `subtypeUA`, `subtypeED`, `meetEmptyWithBounds` (*concept*): names of judgements, not explained.

## F-596

- **Established:** The checker's memory of type questions lasts for the check of one file. What lasts between runs is only the checked tree on disk. So any edit of a file checks that whole file again.
- **Conditions:** Measured once at `e95e207f4e` beside a running batch, so the shares are rough. `fortress run` and walk run no checker.
- **Consequence:** A change of the checker's speed shows in the count stage (96 % checker) far more than in a small program's compile (13 to 17 %). Expect the first compile in an empty caches folder to cost about twenty times the program's own check.
- **Evidence:** the measurements of one review; no test.
- **Could not resolve:**
  - "a compile checks its own file and, at most, the components whose facts it needs" against "from an empty caches folder walks 53.0 million nodes for the one library's interfaces" (*wording*): the apis are checked too when the folder is empty, so "at most" is not right as it stands. "Interfaces" are the apis, I assume.
  - "a gate checks the one library's `FortressLibrary` four times" is explained well further down.

## F-597

- **Established:** A program can declare its own integer type as a value object that extends `Integral` of itself. Operators, order, coercions and numerals then work on both paths. It misses what the library picks by a list of its own number types, such as `SUM`, `PROD`, vector arithmetic, a count or an exponent.
- **Conditions:** Shown for one type, `ZZ128`, with 45 of 76 features on both paths; one commit, no gated test.
- **Consequence:** Give such a type its own `=`. When writing library code, do not write a `typecase` over the integer types without an `else`: it fails at a user's type only at run time.
- **Evidence:** the probe folder `perf-probes/user-zz128/` with its `run.sh`.
- **Could not resolve:**
  - "With eleven lines of the library opened" (*wording*): I take "opened" as changed to accept other types than the listed ones.
  - "the checker refuses seven of them" (*wording*): seven of the eleven lines, or seven of the failing uses.
  - "a constant such as `3 + 4`, refused at a place and unequal to its own value when compiled" (*wording*): I read "refused where the type is declared, and `x = 3 + 4` is false for a 7".

## F-606

- **Established:** One pair of functions, `NodeUtil.declaresGetter` and `declaresSetter`, says whether a field has an implicit getter or setter. A field has a getter unless `hidden`, and a setter if `settable`, `var` or declared with `:=`. A written getter or setter of the same name takes the implicit one's place, and the compiled checker checks that its type fits the field's.
- **Conditions:** Two places still read the modifiers on their own: the export check (R-1702) and the variance check. Walk does not compare a written accessor's type with the field's (R-1639).
- **Consequence:** Call the predicate, never test a field's modifiers in new code. In a component, write `settable x` where the api does, not `var x`.
- **Evidence:** the seven tests named; the variance case by reading only.
- **Could not resolve:** nothing.

## F-623

- **Established:** After a Java or Scala source is deleted, `ant compileAll` leaves its class files in place. So a build can pass while code still uses the class, and a test that reads the built classes can fail because of a class that is gone from the source.
- **Conditions:** Sources under `ProjectFortress/src`. That a use of a deleted class still compiles is read in `build.xml`, not seen.
- **Consequence:** After deleting a source, run `ant clean` and then the build before believing a green or a red. Do not blame the change for a red `MethodSizeJUTest` before that.
- **Evidence:** one run on `68de004c44` with 19 deleted files.
- **Could not resolve:**
  - `HygienicRenamer` is the class that stayed, so I conclude that this change deleted `HygienicRenamer.scala`; but P-210, below, names that file as a piece still to be studied before any deletion. The two entries together leave me unsure whether the file is in the tree.

## F-624

- **Established:** On the compiled path a length is part of an array's class name, so the first array of each new length makes about 39 classes and costs about 40 ms. The second time costs nothing to speak of.
- **Conditions:** Counted and timed for `RR64` arrays of one dimension, under load, on one machine.
- **Consequence:** A slow start of a program with many different lengths is class loading, not slow array code. Warm up, or time the second pass, before judging array code.
- **Evidence:** a class-load log, and three timed runs over 200 lengths.
- **Could not resolve:** nothing.

## F-625

- **Established:** Walk rewrites each object expression into a named top-level object. The compiled path has no such pass: the checker checks the expression, and the code generator stops at it.
- **Conditions:** Current tree; the team once had a converter for this path, which is in git (R-375 says where).
- **Consequence:** Do not write an object expression in a program that must compile. Do not search for the pass behind `Shell.getObjExprDesugaring()`: nothing reads that switch.
- **Evidence:** read in the code and the history.
- **Could not resolve:** nothing.

## F-633

- **Established:** `DeclarationChoice` decides which declaration a call runs, as a function from a question to an answer with no side effects. The checker keeps the answer and gives it to a later call that asks the same question. Two calls ask the same if everything recorded in `QuestionShape` is equal.
- **Conditions:** An answer that depended on the scope is kept only there; all end with the component's check. Listed kinds of call are never kept, among them one with an unchecked function expression, a tuple, an `if` or an array literal, and any answer with an ill-formed type.
- **Consequence:** If the choice is changed to read something new of a call, add it to `QuestionShape`. Tests may not show the omission: compare a run with `-Dfortress.analyzer.answers.cache=false`, each in its own caches folder.
- **Evidence:** `KeptChoiceJUTest`, `DeclarationChoiceJUTest`, and the five tests named.
- **Could not resolve:**
  - "a choice that came to an argument to check again" (*wording*): I read "a choice that had to check an argument a second time against the chosen declaration".
  - "signals nothing" (*wording*): I take it as "reports no error itself".

## F-634

- **Established:** Checking the 703-assertion program `tests/RationalTest` against the one library takes about 0.9 s of CPU in a warm JVM and 3 to 4 s in a new one, where most of the time is the JVM's warm-up.
- **Conditions:** One run each on a shared host, on a probe tree with seven patches, before the repairs with which they landed.
- **Consequence:** Take it as the order of size, not as today's number. A long check of this program in a new JVM is mostly warm-up.
- **Evidence:** the probe; no test checks a time.
- **Could not resolve:**
  - "three quarters of these the 222 questions of a call that differ" (*wording*): I read "three quarters of the 0.7 s go to the 222 distinct questions about a call".

## F-644

- **Established:** In both of the team's libraries, `=` between numbers meant "are they the same number". The interpreter's compared integers and rationals exactly, and a pair with a float by floats. The compiler's allowed `=` only within one type, and its refusal of mixed pairs came from an unfinished conversion table, not from a rule.
- **Conditions:** History of 2008 to 2012, not today's behaviour.
- **Consequence:** Do not cite the team's float comparison as the only meaning that they gave `=`, nor the compiler library's refusal of mixed pairs as a rule against them.
- **Evidence:** four commits, read.
- **Could not resolve:**
  - "taking the comparison of floats, `asFloat` later, for the tower's only one" (*wording*): I read "the comparison by floats, which later went through `asFloat`". "Tower" here is the old one with `QQ` as the integers' parent; the skill uses the word for today's sibling types.
  - The headline says that `=` asks whether two numbers "are one number", but the second sentence has it compare by floats, which can call two different numbers equal. The entry does not join the two.

## F-131

- **Established:** In the one library the twelve number types and the numerals' trait `Numeral` are siblings under `Number`; none is a subtype of another. They are linked by coercions: an integer type takes each narrower integer type whose every value it holds, `QQ` takes all nine integer types, `RR64` takes `RR32`, `ZZ32` and the 8- and 16-bit types.
- **Conditions:** `ZZ64` and `NN32` go into `RR64` only when written; no integer type goes into `RR32`. `Number` itself has no `=`.
- **Consequence:** Do not write a `typecase` or an overload that expects `ZZ32` below `ZZ64`. Write `x.asRR64` where there is no coercion. Mixed `=` works, by the common type or by exact value.
- **Evidence:** `tests/FlatTowerRungF.fss` for the seven number types that are left when `RR32` and the 8- and 16-bit types go out; the rest by the tests of F-139, F-571 and F-79.
- **Could not resolve:** nothing. (The list of types that convert into `RR64` has to be put together from two sentences.)

## F-390

- **Established:** Under the one library, the code generator passes the arguments of a varargs parameter as one immutable array, made at the call. The prelude has no such type, so there a varargs declaration is refused.
- **Conditions:** Gaps under the one library: between two varargs functions the less specific can run, with no error (R-1726); an object's own `m(x: ZZ32)` beside an inherited varargs `m` fails verification (R-1724); a varargs method, or a generic varargs function, beside another declaration with as many parameters stops the code generator (R-1086, R-1228); a spread argument is dropped without a message on both paths (R-1085).
- **Consequence:** Give a varargs declaration a name of its own, never write `f(1, ys...)`, and do not use varargs in a prelude test.
- **Evidence:** `one_library_tests/OneLibraryVarargs*.test`, `OneLibraryRunVarargs.test`; two `XXX` tests for the prelude.
- **Could not resolve:**
  - "So under the selection the library's varargs declarations that a program reaches ... compile" (*wording*): "So" follows a list of failures, and does not follow from them.
  - "There the index of each element, made by `FZZ32.make`, agrees with the array's `init`, since the one library's `ZZ32` is `FZZ32` in every descriptor" (*wording*): I take it that the index object has the JVM type that `init` expects.
  - "runs, each class holding a method once (F-409), and prints a number by `println`, which names the api's `println(Any)`" (*wording*): three separate facts in one clause; I could not tell which of them the test shows.

## F-602

- **Established:** The least and greatest value of each of the nine integer types stand in one table, `Naming.INTEGER_RANGES`. Walk, the checker and the desugarer all read it to decide whether a numeral fits. `Naming.integerDefault` beside it decides a numeral's default type.
- **Conditions:** Four places still have bounds of their own (the native helpers' `MIN` and `MAX`, four run-time range tests, walk's reading of a `nat` as a value, and one message).
- **Consequence:** Add or change a range only as a row of this table, and ask `integerRange` or `integerDefault` in new code.
- **Evidence:** six range tests hold most rows; no test covers a numeral one beyond `ZZ64`'s bounds, checked once by hand.
- **Could not resolve:**
  - "or a representation's" (*wording*): the range of a new machine representation of an integer, I assume.

## F-610

- **Established:** The one library has the shift `<<<` at all nine integer types: `x <<< k` is `x` times 2 to the `k`, rounded down, at the type of `x`, and raises `IntegerOverflow` if it does not fit.
- **Conditions:** Both paths. The count may be of any integer type, and a negative count shifts right. `<<` and `>>` do not exist in the one library, and whether they are to be left out is open.
- **Consequence:** Put parentheses around `<<<` beside `=`. Do not add or use `<<` or `>>`.
- **Evidence:** `tests/NativeHelperShiftPowerWalk.fss` under walk, and compiled at step 7.
- **Could not resolve:** nothing.

## F-129

- **Established:** In compiled code a size is an object, one for each value, got from `RTTIsize.of`. Two sizes match in a run-time type test only if equal. Used as a value, a size is a `ZZ32`, which overflows with an error past its range. Sizes made at run time through `reflect` also work.
- **Conditions:** Open: a `ZZ32Vector` passed to a generic constructor (R-408); an object that extends two instances of one trait (R-414); overloads on two sizes, which walk refuses (R-416).
- **Consequence:** A worker may write programs with sizes for the compiled path. Do not expect a size to make a loop faster: no optimization uses it.
- **Evidence:** `compiler_tests/NatRt*`, `tests/NatReflectTest.fss`, `SizeAsValueOverflowCompiled`; one timing of 0.9 ns for a lookup.
- **Could not resolve:**
  - "Its dispatcher's lookup of a literal size's descriptor" (*wording*): "Its" has no near noun; I take it as this design's.
  - "On the size probes' two designs that were not built, ..., a loop bounded by a size was not measurably faster" (*wording*): the sentence says nothing of the design that was built, and "the design's loop costs are not [measured]" above says that it was not measured. A worker needs both to see that the question is open.
  - "the checker's opening of `NatParam`", "the compiled call at an opened size" (*concept*): "opening" is not the skill's word; I match it with the "fresh size" of `compiler.md`.

## F-181

- **Established:** The code generator compiles a declaration with a `where` clause of its own. It writes nothing for the clause except a trait's or object's conditions on sizes, which the class loader checks. The other constraints are only the checker's business.
- **Conditions:** A clause that introduces a variable is the weak spot: on a function or method it compiles but the call dies (R-867); on a trait or object, two kinds of call in the body fail (R-1743, R-1742). A function or method with a contract is always refused (R-701).
- **Consequence:** Use `where` with constraints on existing static parameters freely in compiled code. Do not introduce a `where` variable there, except in a `comprises` clause at a size, which works.
- **Evidence:** the listed `WhereBound*` and `ComprisesWhere*` tests, the `NatOpenRun` pair, the `XXXWhereVariableCallCompiled` pair.
- **Could not resolve:**
  - "Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384)" (*concept* and *wording*): I read "when the type listed in `comprises` implements a method of the trait". What the kind environment does here I cannot say.
  - "a generic method that only a trait at that variable declares" (*wording*): a trait instantiated at the variable, I assume.
  - The `NatOpenRun` pair is named without its folder.

## F-280

- **Established:** The library's general `=/=` and two-value `assert` call `=` as the library sees it. So they reach a program type's own `=` only if that type extends a library trait that declares `=`, in practice `Equality[\T\]`. Otherwise they compare by identity, or by value for two of the library's numbers.
- **Conditions:** Under walk, and compiled against the one library.
- **Consequence:** Give a type with its own `=` the parent `Equality[\T\]`, or write `assert(x = y, msg)`. Lists compare element by element at every element type.
- **Evidence:** `XXXNotEqualOwnEquality`, `ListEqualityElementwise`; compiled, only `=/=` was run, once.
- **Could not resolve:** nothing. (The two tests are named without their folder.)

## F-339

- **Established:** On both paths an expression made of numerals alone is computed exactly before the checker, and becomes a numeral, a quotient `n / d`, `p.0 / d` or a boolean. A folded quotient is then converted to the declared type with one rounding.
- **Conditions:** Not folded: wrapping, saturating and bitwise operators, shifts, a division by zero, a possible `-0.0`, very large powers and `CHOOSE`, an integer base at a negative exponent. Gaps against the one library: among several overloads and at a type parameter a quotient counts as a `QQ` (R-1452); `14/2` at an integer type is refused (R-1737); a denominator beyond `ZZ32` (R-1456); a quotient with a radix point at a `QQ`, on both paths (R-1699).
- **Consequence:** A test of fixed-width arithmetic or overflow must use typed operands, not numerals. Do not write `n: ZZ64 = 14/2`, or `q: QQ = 1.0/3.0`.
- **Evidence:** `tests/NumeralFoldWalk.fss`, `compiler_tests/LiteralFoldCompiled.test`, `NumeralFoldJUTest` and the tests named beside each case.
- **Could not resolve:**
  - "a folded quotient at a parameter is placed at its type as at a typed binding" against "at a call among two or more declarations ... the checker types a folded quotient as a `QQ` value" (*wording*): I take the first as the rule for a call with one declaration, but the example `ovq(7/2)` has two.
  - "`p.0 / d`" (*wording*): the notation is not explained; I take it as a quotient whose numerator is written with `.0`, so that it is an `RR64`.
  - "placed" (*wording*): used as a term for converting a numeral or quotient at the type of the place where it stands; not defined.

## F-473

- **Established:** When the name of an overloaded function is passed to a parameter of arrow type, the compiled code passes the most specific plain declaration that accepts everything that the parameter's arrow type may be given. A call through it still picks the more specific ones below it at run time.
- **Conditions:** Only where a call's parameter receives the name. Bound to a variable or passed at `Any`, it works only if all declarations take one number of arguments and none is generic or varargs (R-1420). In a top-level variable, in a local captured by a function expression, or returned, it dies at run time (R-1421, R-1422). Written static arguments on a name of several generic functions also die (R-1717).
- **Consequence:** Pass an overloaded function directly as an argument. Do not store it, capture it or return it; wrap it in a function expression, if one is needed there.
- **Evidence:** `compiler_tests/OverloadedFnValue`, `one_library_tests/OneLibraryRunOverloadedFunctionArgument`, `OneLibraryRunLibraryFunctionValue`.
- **Could not resolve:**
  - "an api member that the api's cover drops is named by the cover's declaration above it" (*concept*): "the api's cover" is not in the skill; I guess the set of declarations that an api keeps when one makes another superfluous.
  - "a variable's declared type is not read" (*wording*): in the parenthesis on `g: ZZ32 -> ZZ32 = hh`; I take it that the declared arrow type does not choose the declaration.
  - "The reference's one name is the set's (`println{FortressLibrary...}`), and its `getNewOverloadings()` was empty" (*wording*): code detail whose use to a worker I could not find.
  - The wrapping advice above is mine: the entry gives no workaround.

## F-151

- **Established:** The interpreter's library bounds the element type of `Vector` and `Matrix` by both `Number` and `MultiplicativeRing` of itself. The ring gives the arithmetic in the bodies; `Number` alone declares none. All twelve number types meet the bound; `Number` itself and the numeral types do not.
- **Conditions:** The library that walk uses today, also compiled against the one library.
- **Consequence:** `Vector[\Number,n\]` is not a type. Generic code over a vector must repeat the whole bound on its own parameter. At `Number`, the factories give a plain array.
- **Evidence:** `tests/ArrayElementAlgebra.fss` on both paths; `tests/ArrayFactoryNumberTypes`.
- **Could not resolve:**
  - "`Number` stays in the bound, though it has no `comprises` clause (F-324)" (*wording*): why the lack of a `comprises` clause would be a reason to drop it is not said. The Detail then points to "what `Number`'s `comprises` clause gives", so it seems to have had one before.
  - "The scalar extension" (*concept*): not explained; I guess arithmetic between an array and a number.

## F-158

- **Established:** `fill` takes a value and `tabulate` takes a function. Both are defined in the traits `StandardMutableArrayType` and `ImmutableArray1`, where the two lines of the array traits come together, and `Vector` and `Matrix` declare them again at their own type.
- **Conditions:** Compiled against the one library, `fill` on an immutable array of a static size dies (R-1720).
- **Consequence:** Write `tabulate`, not `fill`, with a function. A new array method that both lines have must be declared at the meeting trait, not only in the leaves, or the checker refuses the meet.
- **Evidence:** `tests/TabulateRungA.fss`.
- **Could not resolve:**
  - "the array diamond" and "both sides of the diamond" (*concept*): not in the skill, and the entry names only the lower traits, not the two sides.
  - "Its factories are `tabulatedArray1` to `tabulatedArray3`" (*wording*): "Its" is `tabulate`'s, I assume; the sentence before is about `copy`.
  - "the meet" is used for the traits and, in "Meet Rule", for the overloading rule (*wording*).

## P-39

- **Decided:** Every batch's gate counts the compiled checker's errors on the interpreter's library, and a higher total is reported, not a failure.
- **Applies:** To the gate of a climb batch. The distance to the switch-over, a fuller count over all apis and components, is measured too until the switch-over lands, and only reports. The stage can still turn the gate red for a fault, such as a checker crash that no rung announced.
- **Requires:** Report a rise of the count. Announce an expected checker crash in the manifest's `expectedCheckerCrash`. For a binding in another component than `FortressLibrary`, look at the distance, since the count does not see it.
- **Unfinished:** The distance ends with the switch-over.
- **Could not resolve:**
  - "a gate outside a batch has no such step" (*wording*): the skill's `gate.md`, step 3, starts the count and the distance stage in every gate, and says nothing of batches. One of the two is wrong, or I misread "gate".
  - "the faults that F-53 names. One is a checker crash" (*wording*): the others are not said here.

## P-79

- **Decided:** All the team's demo programs must keep running while the tree changes.
- **Applies:** To the programs in `ProjectFortress/demos/`; the gate runs the 52 that `DemoTests` lists when a rung changed something that walk runs.
- **Requires:** A batch whose change breaks a demo rewrites the demo in the same batch, where the repair is known. A demo that lacks a feature waits, and is made to run once the feature is there.
- **Unfinished:** nothing named; F-283 says that all 52 reach their end.
- **Could not resolve:**
  - "So a demo that is known to fail is respelled where the way is known" (*wording*): "So" does not follow from the sentence before it, on missing features; I read it as the repeat of the rule on rewriting.
  - "F-283 holds how the 52 run on each path": F-283 gives walk, and one sentence on the compiled checker.

## P-165

- **Decided:** `trait Number` declares neither a conversion to a float nor `=`. Each of the twelve number types declares its own `=` for two values of itself, and a getter `asRR64`. No `=` exists between two different types. The library's one general `=` compares two of its numbers by exact value and other values by `SEQV`.
- **Applies:** To the one library's number types; the numeral types have no `asRR64`. Two numbers of different types meet at the narrowest type that both convert into, and otherwise compare by exact value. A number in a variable typed `Any` or `Number` is not converted by the static rule; walk converts it by its run-time type until it runs the checker.
- **Requires:** Write `x.asRR64` for a lossy conversion. Do not add an `=` between two number types, nor `asFloat` or `=` to `Number`. A program's own number type needs only its own `=`.
- **Unfinished:** Walk's treatment of numbers held in `Any` or `Number`, until walk runs the checker.
- **Could not resolve:**
  - "The vector norm takes a bound that promises a float; its form is a worker's choice: the norm at each of the twelve number types" (*wording*): the first half speaks of one bound, the second of twelve declarations; I take it that the second replaced the first.
  - "fork N7", "P-160", "the later word" (*wording*): readable only with the record.
  - On `=` for a number held in `Any`: here walk's conversion is "an exception ... to the rule that both paths give the same answer (P-209)", while P-209 says that `=` between two library numbers "is no part of" that exception. I cannot tell whether the two paths may differ on such an `=`.

## P-209

- **Decided:** The compiled path and walk must give the same answer for every program that both run.
- **Applies:** To changes of the library and of either path. The one accepted exception: walk converts a number held in a variable typed `Any` or `Number` by its run-time type, the compiled path does not, and there the compiled answer is right. `=` between two library numbers is outside the exception.
- **Requires:** Run a change on both paths and compare. Repair a difference, or record it as a defect; only the curator can accept one.
- **Unfinished:** The exception ends when walk runs the checker.
- **Could not resolve:**
  - The quoted words, "compile library and interpreter must give the same answer" (*wording*): "compile library" I read as "compiled path"; the sentence before gives the meaning.
  - See P-165 on `=`.

## P-210

- **Decided:** No piece of the original team's code is deleted because it is unfinished or has no caller. It is studied first; its idea is finished, or carried into the new code, or the piece stays.
- **Applies:** To the team's code, not the revival's own, and not to what the curator ordered deleted by name. A piece may go where its idea lives on, improved, in what replaced it, as `TransactionRecord.java` and `FValueHandle.java` may.
- **Requires:** For each unused piece of the team's in a list or a consolidation, say what its idea is and where it lives on; leave it if it lives nowhere else. Replace a team solution only after the curator has compared both.
- **Unfinished:** The study of the code of the caches, `HygienicRenamer.scala` and `JavaDBRepository.java`.
- **Could not resolve:**
  - "the code of the caches, `HygienicRenamer.scala` and `JavaDBRepository.java`" (*wording*): three pieces, or the code of the caches made up of these two files. The first name does not sound like a cache.
  - Whether `HygienicRenamer.scala` is still in the tree (see F-623).

## P-211

- **Decided:** An incremental build must be right by itself, and nobody, the revival or a user, may have to build from nothing to get a right result.
- **Applies:** To the compiler's caches, the build file and the gate. The revival's own builds run incrementally, so that a fault shows.
- **Requires:** Repair a wrong kept result in the caches or the compiler. Never work around it by emptying a folder, clearing memory between compiles, or compiling again from nothing.
- **Unfinished:** The steps that still empty or rebuild are to go; the build's own deletion of folders goes once `fortress run` checks what it runs.
- **Could not resolve:**
  - "the steps that still do so ... go now that the caches can, and the build's own once `fortress run` checks what it runs" (*wording*): "the build's own" is short for "the build's own such steps".
  - F-623 says that after a deleted source only `ant clean` and a build prove anything, and the skill allows that step. The decision covers "the build file" and names no exception, so a worker who reads both does not know whether the `ant clean` is allowed for now or a defect to repair.

## P-46

- **Decided:** A conversion of an argument may make a call possible, but may not change which declaration runs when one already fits. A numeral's own conversion is the one exception.
- **Applies:** To every call on both paths. A generic declaration fits if some type within its bounds takes the arguments. After the choice, its type parameter becomes the narrowest type into which the arguments coerce, so `op(zz32, zz64)` runs the generic one at `ZZ64`.
- **Requires:** Choose first on declared types, then instantiate, then convert. Do not let a value's coercion pull a call to a more specific declaration. Give a numeral the type of the value beside it.
- **Unfinished:** nothing named.
- **Could not resolve:** nothing.

## P-49

- **Decided:** The checker first tries a call with the arguments as they are, ignoring the expected type. Only if that fails, or its result cannot be converted to the expected type, does it try to coerce the arguments, now with the expected type.
- **Applies:** To the compiled checker. A numeral beside a typed value already has that value's type in the first attempt. A numeral alone may still move the call to a more specific declaration.
- **Requires:** Keep this order in the checker. Do not prefer a declaration that needs coercion over one that fits.
- **Unfinished:** nothing named.
- **Could not resolve:** nothing.

## P-173

- **Decided:** A numeral takes its type from where it stands: first the type of a value beside it in the call, the left one if there are two; else the declared type of the place; else a default, `ZZ32` for a whole number (`ZZ64` or `ZZ` if it is too big) and `RR64` with a radix point. With no value beside it, a numeral in a call picks the most specific declaration that can take it.
- **Applies:** To every call, for operators and functions alike, wherever the declaration takes the numeral and the value at one type. Not to an exponent. `Any`, `Object`, `Number` and an unbounded type parameter count as no declared type. If the value's type cannot hold the numeral, the numeral keeps its default (`x + 0.5` for a `ZZ32`). Expressions of numerals alone are folded first.
- **Requires:** Convert at compile time from the exact value, once rounded. Refuse a numeral outside a declared type's range. `u = 0` for a `NN32` zero and `f = 0.1` for `f: RR32 = 0.1` must be `true`; a solution that answers `false` is not accepted. Do not ask the programmer to retype a numeral.
- **Unfinished:** The entry names walk's departure beside a value typed `Any` (R-1016) and nothing else.
- **Could not resolve:**
  - "`f = 0.1` is `true` for `f: RR32 = 0.1`" (*wording*): it is in the present tense as if built, but the skill's core says that both paths still answer `false` (R-1628). The decision should say that this part is not yet built.
  - "whose definition of a pair and order of the declarations are the review's, not the curator's" (*wording*): it stands at the very end, and does not say which sentences above are thus the curator's rule and which only a review's.
  - "at one type", "at one such type", "a varargs parameter of such a type" (*wording*): "such" reaches back to "a wider type such as `Any`"; it took two readings.
  - "The default applies ... never to an expression of a numeral type" (*wording*): what such an expression is, when no numeral value exists at run time, is not said; I guess the parameter of a numeral coercion.
  - "It bends P-26 in two places": what P-26 decides is not said.

# Across the entries

- "It builds P-77", "builds P-89", "the rule that the compiled checker builds": the entries use "build" for "implement". It is clear after the second one, but a reader meets it first in a sentence about compiling.
- "opened size", "opens" (F-129, F-181, F-354, F-443, F-586, F-633) is the record's word for what the skill's `compiler.md` calls a fresh size or type. Neither names the other's word.
- "kind environment" (F-181, F-255 by its idea, F-586) and "provider" (F-255) are not in the skill.
