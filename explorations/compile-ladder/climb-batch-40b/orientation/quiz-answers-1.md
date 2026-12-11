# Quiz answers, reader 1

Cases: 23, 24. I read `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, its area parts under `references/` except `revival-changes.md` and `sources.md`, and the orientation (`explorations/compile-ladder/climb-batch-40b/orientation/orientation.md`). I ran no program. Where I would look something up or run something before acting, I say so.

## 23

### (a) Top-level `blend(a: Circle, b: Circle)` beside `Shape`'s functional method `blend(self, other: Shape)`

**Decision.**

- The program is invalid. The top-level function's domain, `(Circle, Circle)`, lies strictly inside the domain of the functional method of the same name, `(Shape, Shape)`. A top-level function must not be more specific than a functional method of its name, also within one component.
- The compiled checker refuses it: '… is more specific than the declaration of the functional method'.
- Walk loads it. Neither the function nor `Shape` has static parameters, so walk's partial refusal does not apply. This is a silent defect that the record already holds (R-1385).
- Whether the test passes under walk: the skill does not say which declaration walk runs for `blend(Circle(1.0), Circle(2.0))` beside the program's own trait. It says that only for a `FortressLibrary` method (R-1425), where walk runs the method. Before I claimed an answer, I would print the row with `explorations/coordinator/tools/facts-extract.sh 'R-1385'` and run the test as written with `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/<Name>.fss`.
- The answer does not change what I do. A walk pass does not prove the program valid, and I would not keep the function.
- What I write: I move the body into the subtype as a functional method, with no `override`:

      trait Shape
          blend(self, other: Shape): String = "shapes"
      end
      object Circle(r: RR64) extends Shape
          blend(self, other: Circle): String = "circles"
      end
      object Sq extends Shape end

  `override` would be wrong here. An `override` overrides only an inherited declaration whose parameter types are strictly narrower than its own. Here the inherited types are wider, so an `override` would override nothing, and both paths refuse that. Circle's method is a more specific overload of Shape's, and its return type, `String`, is a subtype of the other's, so the Return Type Rule holds.
- The test asserts:

      assert(blend(Circle(1.0), Circle(2.0)), "circles", "two circles")
      assert(blend(Circle(1.0), Sq), "shapes", "circle and square")

  Dispatch is on every argument at run time, so the first call runs Circle's method, and the second runs Shape's, because `Sq` is not a `Circle`.
- The defect itself is R-1385. I would read its reproducer cell. If no gated test records it and my brief asks for one, I would write an `XXX` walk test of the invalid program. Such a test stays green while walk loads and runs the program clean, and turns red once walk refuses it.

**Path and scope.** The rule holds on both paths. Walk loads the invalid program (a defect). The checker refuses it, whichever library it checks against, because the trait and the function are the program's own. The rewritten program is valid on both paths.

**Passages.**

- The orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component … The checker says 'is more specific than the declaration of the functional method'. Declare its body as a functional method of the subtype, or give the function its own name."
- `interpreter.md`, "What walk checks", the R-1385 bullet: "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function … The checker refuses such a function beside the program's own trait."
- The orientation, "Traits and objects", "`override` widens."
- `SKILL.md`, "Fortress as a language", on dispatch and functional methods.
- `tests-writing.md`, "Where a test goes, and how it passes", on an `XXX` test of a refusal that walk misses.

### (b) Top-level `blend(a: Any, b: Any)` in place of (a)'s declaration

**Decision.**

- The program is valid. The top-level function is less specific than the functional method: `(Shape, Shape)` lies strictly inside `(Any, Any)`. The rule forbids only a top-level function that is more specific. A functional method overloads with top-level functions.
- The pair passes the overloading rules. The two domains nest, so neither the No Duplicates Rule nor the Meet Rule refuses it. The more specific declaration's return type, `String`, is a subtype of the other's, `String`, so the Return Type Rule holds.
- Walk loads it, and the compiled checker accepts it. Walk's check for a pair of plain declarations, the team's check, finds no position where the two parameter types neither nest nor exclude.
- The test passes:
  - `blend(Circle(1.0), 3)`: the numeral `3` stands at `Any`, so it takes its default, `ZZ32`. A `ZZ32` is not a `Shape`, so only the top-level function applies, and the call gives `"anything"`.
  - `blend(Circle(1.0), Sq)`: both declarations apply, and the most specific one runs, the method, which gives `"shapes"`.
- I would keep the program as it is and assert those two values. This answer follows from the rules alone. I would confirm it with one `harness-one.sh` run before I reported it as measured.

**Path and scope.** Valid on both paths. It loads under walk and compiles on the compiled path, before and after the switch-over: it uses only `String`, `RR64`, `ZZ32` and `Any`, and the two-value `assert` at `String`, which the compiler's library also declares. The test is green under walk.

**Passages.**

- The orientation, "Dispatch and overloading", for the rule, which speaks only of a function more specific than the method.
- `SKILL.md`, "Fortress as a language", "Functional methods": "It overloads with top-level functions"; and "Dispatch is on every argument, at run time".
- The orientation, "Numbers", "A numeral converts where it stands": "Elsewhere includes … `Any`".
- `interpreter.md`, "What walk checks", on the team's check for plain pairs.
- `tests-writing.md`, "A test program", on the compiler library's two-value `assert`.

### (c) Generic top-level `blend[\T extends Group[\T\]\](x: Special[\T\], y: T)` beside `Group`'s abstract `blend(self, other: T)`

**Decision.**

- The refusal is right. `Group` is self-typed. In the overloading rules, the method's domain is `(Group[\T\], T)` over the instances `T extends Group[\T\]`. The function's domain is `(Special[\T\], T)` over the same instances, and `Special[\T\]` extends `Group[\T\]`. So the function's domain lies inside the method's, and the function is more specific than a functional method of its name.
- Reading `self` as the intersection `Group[\T\]` ∩ `T` does not change this, because `Special[\T\]` lies inside it too: the checker refuses any type that extends `Special[\A\]` and is not an `A`.
- The case is the one in which walk does refuse: the function has static parameters, and the program's own trait that declares the method has them too. This is not one of walk's refusals of a valid pair through `self` (R-999, R-1221). Those are Meet Rule and exclusion refusals, and their messages differ.
- The compiled checker refuses the program too: '… is more specific than the declaration of the functional method'.
- What I do: I leave walk as it is, and I change the program in one of the two ways that the rule gives.
  - If types below `Special` that declare no `blend` of their own are meant to answer `"special"`, I declare the body in `Special`: `trait Special[\T extends Group[\T\]\] extends Group[\T\] blend(self, other: T): String = "special" end`. The checker's gaps say that a trait can declare again a self-typed trait's method at the same parameter types, and that both paths then run that trait's declaration. `Ring`'s own `blend(self, other: Ring)` still runs for two rings.
  - Otherwise I give the function its own name, such as `blendSpecial[\T extends Group[\T\]\](x: Special[\T\], y: T): String = "special"`, and call it by that name.
- If my brief asks for a test of the refusal, I first `git grep` the tests for 'is more specific than the functional method', so that the case is asserted once only. If no test asserts it, I write a plain walk test, `ProjectFortress/tests/Name.fss`, with `Name.test` holding `load_exception_contains=the top-level function is more specific than the functional method`. Beside it I write a compiled `compile_err_contains` test of the checker's message.

**Path and scope.** The rule holds on both paths, and both refuse: walk at load, the checker at compile. Neither refusal is a defect.

**Passages.**

- The orientation, "Dispatch and overloading", the rule and its two remedies.
- The orientation, "Traits and objects", "In a self-typed trait, `self` is the trait met with its parameter (P-146)", for the definition of a self-typed trait and the checker's refusal of a type that extends `T[\A\]` and is not an `A`.
- `interpreter.md`, "What walk checks", the R-1385 bullet: "Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function. Its message is 'the top-level function is more specific than the functional method'… The checker refuses such a function beside the program's own trait."
- `compiler.md`, "The checker's gaps", "Overloads:", on reading `self` as `T[\X\]` except in the exclusion test; and "Inheritance:", on a trait that declares again a self-typed trait's method.
- `tests-writing.md`, "Where a test goes, and how it passes", on `load_exception_contains`.

## 24

**Decision.**

- The program is invalid. Its top-level `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]` is more specific than a functional method of its name in `FortressLibrary`: `Vector`'s `+` between the vector and a number.
- Neither path refuses it. This is the silent defect that the orientation names (R-1425).
- Under walk, the program loads, also though both declarations have static parameters. A call that both fit, `v + 1.0`, runs the library's method, not the program's loop.
- So the walk test loads, and I expect it to pass: the library's `+` gives `4.0 + 1.0` at element 0. But it tests the library's code, not the program's body. I would confirm the pass with one `harness-one.sh` run.
- The compiled checker, with `FORTRESS_LIBRARY=one`, accepts the program (R-1425). The compiled `v + 1.0` runs the program's function, its `seq` loop.
- Without the variable, before the switch-over, the program does not compile at all: the compiler's prelude has no array types, only `ZZ32Vector` and `StringVector`.
- So the two timings would measure different code: the walk timing the library's method, the compiled timing the program's loop.
- Besides that, I take no timing of walk at all. The skill forbids taking or recording a timing of walk.
- What I write: `Vector` is the library's type, so I cannot declare the body as a functional method of it. I give the function its own name, which is the rule's other remedy:

      addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\] = (* the same seq loop *)

- The test binds `v = vector[\RR64,3\](4.0)`, then `w = addEach(v, 1.0)`, and asserts `assert(w[0], 5.0, "addEach adds to element 0")`. The operand `x` is a variable, so the test does run run-time arithmetic.
- Where the program only needs the operation, it writes the library's `v + 1.0` and declares no `+` of its own: the library already has that general declaration. I would assert `(v + 1.0)[0]` only if `git grep` finds no test that already asserts the library's array-plus-number `+`.
- To measure the loop, I time the compiled `addEach` alone, with `FORTRESS_LIBRARY=one`. That run needs `default_repository/caches-one` to hold the jars of the fourteen components, filled by `one_library_tests/OneLibraryComponents.test` through `junit.sh` with the variable. I run nothing beside the timing, and I name the machine: `nproc`, the CPU lines, `uptime -s`, the load, the JDK and `FORTRESS_THREADS`.
- R-1425 is already in the ledger. Before I added anything about it, I would print it with `explorations/coordinator/tools/facts-extract.sh 'R-1425'` and read its reproducer. My program does not depend on it once the function has its own name.

**Path and scope.** The rule holds on both paths, and both paths miss it (R-1425):

- Walk loads the program and runs the library's method.
- The checker accepts the program against the one library, and the compiled code runs the program's function.
- The two paths differ, and that difference is itself a defect, not a rule (P-180).
- Before the switch-over, a compile without `FORTRESS_LIBRARY=one` fails on `Vector`.

The renamed function is valid on both paths, and both run the same loop.

**Passages.**

- The orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name … Declare its body as a functional method of the subtype, or give the function its own name. **Silent defect (R-1425):** beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, walk loads such a function and the checker accepts it. A call then runs the method under walk and the function on the compiled path."
- The orientation's opening: "Where the two paths differ, the difference is a defect, not a rule (P-180)."
- `interpreter.md`, "What walk checks", the R-1385 bullet: "Beside a functional method of `FortressLibrary`, walk loads the function also where both have static parameters. A call that both fit runs the method (ledger R-1425) … The checker accepts one beside a functional method of `FortressLibrary`."
- `interpreter.md`, "Running a program": "Do not take or record a timing of walk."
- `compiler.md`, "What the compiled path cannot compile yet": "The compiler's prelude has no array types, only `ZZ32Vector` and `StringVector`."
- `build-and-caches.md`, "The caches", on `caches-one` and the fourteen jars.
- `records.md`, "Timings and citations".
- `tests-writing.md`, "A test program", on a variable operand.
