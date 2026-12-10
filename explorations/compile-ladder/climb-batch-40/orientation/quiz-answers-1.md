# Quiz answers, reader 1 (cases 12, 23, 24)

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every part under `references/` except `revival-changes.md` and `sources.md`, and the orientation `explorations/compile-ladder/climb-batch-40/orientation/orientation.md` (cited below as "orientation"). I opened no other file.

---

## 12. `trait Wide excludes { String }` with its own `opr +(self, other: Wide)`

**Decision.**

- The program breaks the Meet Rule against the library. The library declares `+` between an array and a number. `Wide` excludes only `String`, so one type could extend both `Wide` and `Number`, and another both `Wide` and `HasRank`. Then `Wide`'s `opr +(self, other: Wide)` and the library's array-number `+` overlap, neither lies inside the other, and no declaration covers their meet.
- **Walk:** the result depends on the cache. With an empty cache (`COLD_CACHE=1` for `harness-one.sh`, or the first library analysis in a suite JVM), walk refuses the program at load with "fails the Meet Rule". With a filled cache it loads, and the assertion `(WideOf(1) + WideOf(2)).big = 3` passes (R-342). So a warm-cache pass proves nothing.
- **Compiled checker against the interpreter's library** (`FORTRESS_LIBRARY=one`, or after the switch-over): it accepts the program. This is the known silent defect R-918: the checker refuses such a pair inside one component but accepts it against the library's operator. It accepts an invalid program.
- **Change:** declare `trait Wide excludes { String, Number }`. The orientation's other two remedies do not fit here: `Wide` does not extend `Number`, and moving the operator into an object would take `+` off the trait. With the change the program is valid on both paths. Walk loads it with an empty cache, the checker accepts it correctly, and the test passes.
- **Steps, test first:**
  1. Print R-342 and R-918 (`$T 'R-342'`, `$T 'R-918'`).
  2. Run the test as given through `harness-one.sh` with `COLD_CACHE=1`, after echoing `Expected failure: refused at load, "fails the Meet Rule"`. See the refusal.
  3. Add `Number` to the `excludes` clause.
  4. Run it again cold and see it pass.
  
  Both defects already have ledger rows, so I record nothing new.
- **Getter name `big`:** `big` is a library functional method (the `ZZ` low-bits function), and the skill lists it among the names a program must not give to a variable or parameter. A getter is neither, and `library.md` says a dotted method shadows a top-level function of the same name, so I can cite no refusal. To keep the test off that unsettled point, I would still rename the getter (for example `width`). The cold-cache run in step 2 would also show a disambiguator refusal ("Variable big is already declared") if there is one.

**Path and scope.** Walk refuses with an empty cache and runs with a filled one. The compiled checker under the one library (with the variable before the switch-over, by default after it) accepts both the invalid and the fixed program. The `excludes { String, Number }` fix makes the program valid on both paths.

**Passages.**
- Orientation, "Dispatch and overloading", "The Meet Rule reaches the library's operators (P-160)": the library declares `+`, `-`, `MIN` and `MAX` between an array and a number; the three remedies; "walk refuses the program at load with an empty cache (R-342), 'fails the Meet Rule'"; "Silent defect (R-918): the checker refuses such a pair in one component, but accepts it against the library's operator."
- `interpreter.md`, "What walk checks": "Walk checks a program's declarations against the library's only when it analyses the library ... (ledger R-342) ... To see such a refusal, run with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh`."
- `tests-writing.md`, "A test program": do not name a variable or parameter after a library functional method such as `big`. `library.md`, "Designing a change": "A dotted method shadows a top-level function of the same name." `SKILL.md`, "Fortress as a language", "Functional methods".
- `tests-writing.md`, "The order: the test, its failure, the fix, the pass".

---

## 23. `blend` in `trait Shape`, with extra top-level declarations

### (a) Top-level `blend(a: Circle, b: Circle): String = "circles"`

**Decision.**
- **Validity:** the program is invalid. The top-level function is more specific than the functional method `blend(self, other: Shape)` of the same name, and that is forbidden also within one component.
- **Walk:** loads it, because neither declaration has static parameters (silent defect R-1385). Walk dispatches on the run-time types of all arguments. `blend(Circle(1.0), Circle(2.0))` runs the top-level function and gives `"circles"`. `blend(Circle(1.0), Sq)` fits only the method and gives `"shapes"`. So the test loads and passes under walk, which does not make the program valid.
- **Compiled checker:** refuses it with "… is more specific than the declaration of the functional method". `Shape` is the program's own trait, not a library trait, so the R-1425 exception does not apply.
- **What I write:** I drop the top-level function and give `Circle` its own functional method, with no `override`:

      object Circle(r: RR64) extends Shape
        blend(self, other: Circle): String = "circles"
      end

  Its domain `(Circle, Circle)` lies strictly inside `(Shape, Shape)`, and both return `String`, so the pair is a valid overload and the most specific one runs. `override` would be refused here: `override` only widens, and the inherited parameter types are wider, so it would override nothing.
- **What my test asserts:**
  - `blend(Circle(1.0), Circle(2.0))` is `"circles"`;
  - `blend(Circle(1.0), Sq)` is `"shapes"`;
  - `blend(Sq, Circle(1.0))` is `"shapes"`.
- **Recording R-1385:** first I `git grep` for an existing test of the same case. Then I print R-1385 (`$T 'R-1385'`). If its reproducer names no gated `XXX` test, I add one: a `tests/XXX…fss` holding the top-level form of (a), with a `.test` file whose `load_exception_contains` is "more specific than the functional method". It stays green while walk misses the refusal and turns red once walk refuses (`tests-writing.md`, "How a defect is recorded", item 2).

**Path and scope.** The rule holds on both paths, before and after the switch-over. Walk misses it, and the checker refuses it under either library, since the trait is the program's own. The rewrite with `Circle`'s method is valid on both paths.

**Passages.**
- Orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component (`Specification/basic/overloading.tex:80-84`, `.../source-code.tex:264-265`) ... The checker says 'is more specific than the declaration of the functional method'. Silent defect (R-1385, R-1425): walk can load such a function, and beside a library trait's method the checker accepts it too." Also: "The most specific declaration runs, whatever the order".
- `interpreter.md`, "What walk checks": "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where both ... have static parameters, it refuses the function ... The checker refuses every such function."
- Orientation, "Traits and objects", "`override` widens". `SKILL.md`, "Fortress as a language": dispatch is on every argument; functional methods overload with top-level functions.

### (b) Top-level `blend(a: Any, b: Any): String = "anything"` in its place

**Decision.**
- **Validity:** the program is valid. The rule forbids a top-level function that is *more* specific than a functional method, and this one is less specific: `(Shape, Shape)` lies strictly inside `(Any, Any)`. One declaration is strictly more specific, so the Meet Rule needs nothing more. The Return Type Rule holds (`String` within `String`).
- **Walk:** loads it. Both declarations are plain, so walk applies the team's parameter-by-parameter check, and the types nest at every position. In `blend(Circle(1.0), 3)`, the `3` at `Any` takes its default `ZZ32`, which is not a `Shape`, so only the top-level function applies: `"anything"`. In `blend(Circle(1.0), Sq)`, the method is the most specific: `"shapes"`. The test passes.
- **Compiled path:** the checker accepts it. The construct uses nothing that the code generator cannot compile yet, and the prelude has `RR64`, `String`, `Any` and the two-value `assert` on `String`. So I expect it to compile and pass under either library, with the dispatch method testing the method first. I would confirm this by compiling and running it once (`cd ProjectFortress && ../bin/fortress compile tests/X.fss && ../bin/fortress run X`), not by reading alone.

**Path and scope.** Valid on both paths, before and after the switch-over.

**Passages.**
- Orientation, "Dispatch and overloading": the rule's wording is "more specific" (above).
- `SKILL.md`, "Fortress as a language": "The checker accepts two overloads only if their parameter types exclude each other, one is strictly more specific, or a third covers their meet. The more specific one's return type must fit the other's."
- Orientation, "Numbers": "Elsewhere a numeral takes its default: `ZZ32` ... Elsewhere includes ... `Any`".
- `interpreter.md`, "What walk checks": the team's check on plain pairs.
- `compiler.md`, "What the compiled path cannot compile yet" and "Traps of the compiled path": none applies.

### (c) Generic `Group`/`Special`/`Ring` with top-level `blend[\T extends Group[\T\]\](x: Special[\T\], y: T)`

**Decision.**
- **Walk's refusal is right.**
  - `Group` is self-typed: it has no `comprises` clause, and its `T` is bounded by `Group[\T\]`.
  - For the overloading rules, `self` in `Group`'s `blend` has the type `Group[\T\]`, so the method's declared domain is `(Group[\T\], T)`. (The intersection `Group[\T\] & T` is used only in the exclusion test. Even under that reading, every `Group[\A\]` must be an `A`, so the inclusion below still holds.)
  - `Special[\T\]` extends `Group[\T\]`, so the function's domain `(Special[\T\], T)` lies strictly inside the method's. The two do not exclude: `Ring(1)` and `Ring(2)` at `T = Ring` fit both.
  - So the top-level function is more specific than a functional method of its name, which the rule forbids.
  - This is the one case where walk applies the rule (both the function and `Group` have static parameters). It is not one of walk's wrong refusals, R-999 and R-1221: `Group` is self-typed directly, its `blend` has no static parameters of its own, and the message is the more-specific rule's, not a Meet Rule message.
- **Compiled checker:** refuses it too: "… is more specific than the declaration of the functional method". Both paths agree with the rule, so there is no defect and nothing to record.
- **What I do:** I rewrite the program. I drop the top-level function and give `Special` the body as a functional method:

      trait Special[\T extends Group[\T\]\] extends Group[\T\]
        blend(self, other: T): String = "special"
      end

  - This redeclares the generic self-typed trait's method at the same parameter types, which both paths support.
  - `Ring` keeps its own `blend(self, other: Ring): String = "ring"`. That replaces `Special`'s at `Ring`'s own parameter types, declared again without `override`.
  - A test then asserts `"ring"` for two `Ring`s. It runs under walk through `harness-one.sh`, and once on the compiled path, since this relies on the inheritance support named below.

**Path and scope.** Both paths refuse the original program, correctly, before and after the switch-over. The rewrite is valid on both.

**Passages.**
- Orientation, "Dispatch and overloading" (the rule).
- Orientation, "Traits and objects": "In a self-typed trait, `self` is the trait met with its parameter (P-146)" and its two conditions; "The checker refuses a type that extends `T[\A\]` and is not an `A`."
- `compiler.md`, "The checker's gaps", "Overloads:": in the overloading rules `self` has the type `T[\X\]`, except in the exclusion test (P-157).
- `interpreter.md`, "What walk checks": R-1385 bullet ("Where both the function and the trait that declares the method have static parameters, it refuses the function. Its message is 'the top-level function is more specific than the functional method'") and the R-999/R-1221 cases.
- `compiler.md`, "The checker's gaps", "Inheritance:": a trait can declare a generic self-typed trait's method again at the same parameter types, and both paths run that trait's declaration (`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.fss`).
- Orientation, "`override` widens": "To replace one at its own parameter types, declare it again without `override`."

---

## 24. A program's own `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64)`, timed on both paths

**Decision.**
- **Do not take the walk timing.** No timing of walk is taken or recorded, and nothing is edited to make walk faster. I time only the compiled run.
- **Walk test:** it loads and passes under walk. Walk compares declared domains when overloads apply without coercion. The program's `+` is more specific than the library's generic `+` between an array and a number, so walk runs the program's own loop, and `(v + 1.0)[0]` is `5.0`. `4.0 + 1.0` is exact, and `v` is a variable, so the arithmetic runs at run time.
- **Validity and the checker depend on the form of the library's declaration.** Before acting, I would grep the library's declarations of `+` over arrays (`opr +` in `Library/FortressLibrary.fsi` and the array apis) and read their form. The skill describes them as the library's *generic* `+` between an array and a number, beside `AdditiveGroup`'s.
  - **If it is a generic top-level function** at other parameter types: mine is a more specific overload of it. Against `AdditiveGroup`'s `+`, the whole-tuple reading of the self-typed `self` makes them exclude, since `RR64` is an object and cannot also be a `Vector`. So the program is valid if my return type `Vector[\RR64,s\]` fits the library's at that instance. The checker under `FORTRESS_LIBRARY=one` accepts it.
  - **If it is at exactly these parameter types:** the checker refuses "There are multiple declarations of +".
  - **If it is a functional method of an array trait:** my top-level `+` is more specific than a functional method of its name, so the program is invalid. Walk loads it (R-1385), and the checker accepts it beside a library trait's method (R-1425). The defect is then silent on both paths.
  - Without the variable, before the switch-over, the compile fails, because the prelude has no array types.
- **Which declaration `v + 1.0` runs, as written:** the program's own on both paths. Walk picks the most specific declaration at run time. The compiled dispatch method tests from the most specific declaration down, whatever the order of declarations. So neither timing measures the library's `+`.
- **What I write:**
  - **Drop the program's own `opr +`.** The library already does this: a program does not redeclare a general operation the library has, and a slow or missing library operation is fixed in the library, not by a program's workaround. The walk test then asserts the library's `(v + 1.0)[0]` is `5.0`, after a `git grep` shows no existing test of that case. I would also check in the library api that the factory `vector[\RR64,3\](4.0)` exists, and if not, build the vector the library's way.
  - **If my own loop is to be measured,** I give it its own name, e.g. `addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, so that each timing runs a known declaration.
- **Timing it, compiled path only:**
  1. Fill `default_repository/caches-one` with the fourteen jars of the one library. Run `ONE_JVM=1 FORTRESS_LIBRARY=one junit.sh … OneLibraryComponents.test …` in the background.
  2. Set the environment variable, not only the `-Dfortress.library` property. Then run `FORTRESS_LIBRARY=one ../bin/fortress compile P.fss` and `FORTRESS_LIBRARY=one ../bin/fortress run P`.
  3. Time `addEach(v, 1.0)` and the library's `v + 1.0` as a pair in one run, with nothing else running beside it.
  4. Name the machine: `nproc`, CPU model and MHz, load at start, JDK, `FORTRESS_THREADS`.
  
  When reading the result, remember that numbers are boxed, arrays are read and written through `get`/`put`, and the unboxed `double[]` for `RR64` arrays is not built yet.

**Path and scope.**
- Walk: the test runs, and no timing is taken.
- Compiled path: only with `FORTRESS_LIBRARY=one` before the switch-over, and by default after it.
- The validity verdict holds on both paths, once the library's declaration is read.

**Passages.**
- `interpreter.md`, "Running a program": "Do not take or record a timing of walk. Do not edit anything to make walk faster."
- `interpreter.md`, "How walk evaluates a program": "If they apply without coercion, and one declared domain lies strictly inside the other, it compares the declared domains."
- `SKILL.md`, "The compiled runtime": the dispatch method "tests the run-time types of all the arguments, from the most specific declaration to the least specific"; numbers are boxed; arrays go through `get` and `put`.
- Orientation, "Dispatch and overloading": "The most specific declaration runs, whatever the order"; "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number"; the top-level vs functional method rule with R-1385, R-1425.
- `interpreter.md`, "What walk checks", and `compiler.md`, "The checker's gaps", "Overloads:": "the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own".
- `compiler.md`, "The checker's gaps", "Imports:": a component's own `opr` with the name and parameter types of a library declaration gives 'There are multiple declarations of …'.
- `library.md`, "Designing a change": "Put into this library a general declaration that a program had to write for itself"; "Fix a gap in the library, not by a workaround in the program that meets it."
- `compiler.md`, "What the compiled path cannot compile yet": the prelude has no array types. `compiler.md`, "What the code generator does": `RR64` arrays not unboxed yet.
- `build-and-caches.md`, "The caches": `FORTRESS_LIBRARY=one`, `caches-one`, set the variable, the fourteen jars. `tests-running.md`, "Compiled tests".
- `records.md`, "Timings and citations": run nothing beside a kept timing, name the machine, and only a pair taken in one run measures a difference.
- `tests-writing.md`, "A test program": a variable operand for run-time arithmetic. "Names, comments, citations": assert each case in one test only.
