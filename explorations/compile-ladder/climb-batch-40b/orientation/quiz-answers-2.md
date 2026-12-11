# Quiz answers: cases 23 and 24

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, the area parts under `references/` (except `revival-changes.md` and `sources.md`), and `explorations/compile-ladder/climb-batch-40b/orientation/orientation.md` (below, "the orientation"). Nothing was run. Where a run would decide, the answer says which run.

## 23

### (a) Top-level `blend(a: Circle, b: Circle)` beside `Shape`'s functional `blend(self, other: Shape)`

**Decision.**

- The program is invalid. `blend(a: Circle, b: Circle)` is a top-level function that is more specific than the functional method `blend(self, other: Shape)` of its own component's trait: (Circle, Circle) lies strictly inside (Shape, Shape). The specification forbids this (`Specification/basic/overloading.tex:80-84`, `Specification/basic/components/source-code.tex:264-265`).
- Compiled checker: it refuses the program, '... is more specific than the declaration of the functional method'. Both texts say this.
- Walk: my texts disagree here, so I would run the program before I say what walk does.
  - The orientation says that beside a trait of the same component, walk refuses at load: 'the top-level function is more specific than the functional method'. On that reading the test does not load, and no assertion runs.
  - `interpreter.md` says that walk loads such a function (R-1385). It refuses only where the function has static parameters and the program's own trait has them too. Neither has static parameters here, so on that reading walk loads the program. Neither text says which declaration a call that both fit runs for a program's own trait. (For a `FortressLibrary` method, walk runs the method, R-1425.) So whether `"circles"` comes back is open.
  - To settle it, run `$T 'R-1385'` (`T=explorations/coordinator/tools/facts-extract.sh`). Then run the program through `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/X.fss`.
- Whichever text holds, I would not keep the program. Following the orientation's remedy, I would move the body into the subtype as a functional method:

      object Circle(r: RR64) extends Shape
          blend(self, other: Circle): String = "circles"
      end

  I would write no `override`. An `override` overrides only where the inherited parameter types are strictly narrower, and here they are wider, so it would override nothing and both paths would refuse it. The pair (Circle, Circle) / (Shape, Shape) is nested, both return `String`, and it is a functional method, not a top-level function. So both paths accept it.
- The test is a plain walk test, `ProjectFortress/tests/<Topic>.fss`. Its `run()` asserts:
  - `blend(Circle(1.0), Circle(2.0)) = "circles"`;
  - `blend(Circle(1.0), Sq) = "shapes"`;
  - `blend(Sq, Circle(1.0)) = "shapes"`.

  I would write each as `assert(e = "...", msg)`, which uses `String`'s own `=` (text) and not `SEQV`. It loads and passes under walk, and the checker accepts it.
- How the refused form is recorded depends on the run above:
  - If walk refuses it, walk follows the rule, and no defect needs recording.
  - If walk loads it, that is R-1385, a known defect. I would read the row's reproducer cell. Only if no gated test holds the case would I add `tests/XXX<Topic>.fss` with `XXX<Topic>.test`, `load_exception_contains=the top-level function is more specific than the functional method`. That test is green while walk loads the program, and red once walk refuses it.
  - The checker's refusal is correct behaviour. Before adding a compile test that pins it, I would run `grep -l 'is more specific than the declaration of the functional method' ProjectFortress/*tests/*.test`, so as to assert the case in one test only.

**Path and scope.**

- The checker refuses the invalid form, on either library.
- Walk refuses it or loads it (R-1385); the run decides.
- The rewritten program is valid on both paths.

**Passages.**

- Orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component ... The checker says 'is more specific than the declaration of the functional method'. Beside a trait of the same component, walk refuses it at load ... Declare its body as a functional method of the subtype, or give the function its own name."
- `interpreter.md`, "What walk checks": "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function ... The checker refuses such a function beside the program's own trait."
- Orientation, "Traits and objects": "`override` widens."
- `tests-writing.md`: "Where a test goes, and how it passes", "How a defect is recorded" (items 1 and 2), and "Names, comments, citations" (assert each case in one test only).
- `SKILL.md`, "Rules for every task": reproduce a behaviour before you explain it.

### (b) Top-level `blend(a: Any, b: Any)` in place of (a)'s declaration

**Decision.**

- The program is valid. The forbidden direction is a top-level function more specific than a functional method. Here the method's domain (Shape, Shape) lies strictly inside the function's (Any, Any), so the method is the more specific one.
- The Return Type Rule holds: `String` is a subtype of `String`.
- No Meet Rule question arises, because the two domains nest.
- Walk loads it. Its team-style check finds no position where the parameter types neither nest nor exclude. The checker accepts it and it compiles, against the prelude and against the one library.
- The test passes:
  - `blend(Circle(1.0), 3)`: only the `Any` declaration applies, since `3` is no `Shape` and, at an `Any` parameter, takes its default `ZZ32`. It gives `"anything"`.
  - `blend(Circle(1.0), Sq)`: both apply. The most specific declaration runs, `Shape`'s method, giving `"shapes"`. Walk compares the declared domains, because neither needs a coercion and one lies strictly inside the other.
- I keep it as a plain walk test, asserting with `assert(e = "...", msg)`. The gate's step 7 tries a changed program of `ProjectFortress/tests/` on the compiled path under both libraries, so it also checks the compiled answer. Nothing in the texts predicts a different compiled answer.

**Path and scope.** Both paths, before and after the switch-over. The program uses nothing that the prelude lacks: `String`, `RR64` and `ZZ32` only.

**Passages.**

- Orientation, "Dispatch and overloading": "The most specific declaration runs, whatever the order of the declarations." The rule there forbids only a top-level function *more* specific than the method.
- `interpreter.md`, "How walk evaluates a program": "If they apply without coercion, and one declared domain lies strictly inside the other, it compares the declared domains."
- Orientation, "Numbers": a numeral takes its default where the place is `Any`.
- `gate.md`, "The suite on the compiled path".

### (c) Generic top-level `blend[\T extends Group[\T\]\](x: Special[\T\], y: T)` beside `Group`'s abstract `blend(self, other: T)`

**Decision.**

- The refusal is right, and it is not a defect.
  - `Group` is self-typed: no `comprises` clause, and `T` is bounded by `Group[\T\]`.
  - For the more-specific test, `self` has the type `Group[\T\]`, so the method's declared domain is the union over `T` of (Group[\T\], T).
  - The function's declared domain is the union over `T` of (Special[\T\], T). `Special[\T\]` extends `Group[\T\]`, so at each instantiation the function's domain lies inside the method's, and strictly, since `Group[\T\]` itself is not below `Special[\T\]`.
  - Even under the exclusion test's reading of `self` (Group[\T\] ∩ T), the function's domain still lies inside. The checker refuses any type that extends `Group[\A\]` without being an `A`, so a `Special[\T\]` value is a `T`.
  - So the function is more specific than a functional method of its own component: invalid.
- Walk refuses it at load as `interpreter.md` says it does where both the function and the program's own trait have static parameters. That is the rule's answer.
- The cases in which walk wrongly refuses a valid generic function beside a self-typed trait's functional method (R-999, R-1221) do not apply. Those are exclusion misreadings of valid pairs, and here `Group` is directly self-typed and the pair is invalid anyway.
- Compiled checker: it refuses the program, '... is more specific than the declaration of the functional method'. I would confirm with `bin/fortress compile P.fss`. The program needs nothing beyond the prelude's `String` and `ZZ32`.
- What I do: I fix the program, not walk.
  - If "special" is meant as the answer for every `Special` that has no body of its own, I declare it in the trait, as a body for `Group`'s abstract method at the same parameter types, without `override`:

        trait Special[\T extends Group[\T\]\] extends Group[\T\]
            blend(self, other: T): String = "special"
        end

    `Ring`'s own `blend(self, other: Ring)` stays at its own parameter types and keeps `"ring"`. `compiler.md`, "Inheritance", says that both paths run such a redeclaring trait's body (`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.fss`).
  - If "special" is a separate operation, I rename the top-level function instead, as `blendSpecial`.
  - The plain walk test asserts `blend(Ring(1), Ring(2)) = "ring"`. With the trait body, I would add a second object below `Special` without its own `blend`, and assert that its `blend` is `"special"`.
- The refusal itself is correct behaviour on both paths. I would pin it only if no test pins it already. I would grep for 'the top-level function is more specific than the functional method' in `ProjectFortress/tests/*.test`, and for 'is more specific than the declaration of the functional method' in `ProjectFortress/*tests/*.test`. If none does, I would add `tests/<Topic>.fss` with `<Topic>.test`, `load_exception_contains=the top-level function is more specific than the functional method`.

**Path and scope.** Both paths refuse the program, and both are right. The rewrite is valid on both, before and after the switch-over.

**Passages.**

- Orientation, "Dispatch and overloading": the more-specific rule and its remedies. Also P-45: "A declaration's declared domain is the set of argument types that its parameter types accept at some instantiation within their bounds."
- Orientation, "Traits and objects": the self-typed trait (P-146), and "To replace one at its own parameter types, declare it again without `override`."
- `interpreter.md`, "What walk checks": "Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function", and the R-999 and R-1221 cases.
- `compiler.md`, "The checker's gaps": "Overloads:", for `self`'s type in and outside the exclusion test, and "Inheritance:".

## 24

### A program's own top-level `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`

**Decision.**

- Walk: the test loads and passes, but it tests nothing of mine. Walk loads a top-level function that is more specific than a `FortressLibrary` functional method, also where both have static parameters. A call that both fit then runs the library's method, `Vector`'s `+` (R-1425).
  - So under walk, `v + 1.0` runs the library's `+`, and `(v + 1.0)[0]` is 5.0 from the library's code, not from my loop.
  - The assertion holds whichever declaration runs, so it cannot tell them apart.
- Validity: the program is invalid. The function is more specific than a functional method of its name, `Vector`'s `+`, and the specification forbids this in every component, not only beside the program's own trait.
- Compiled checker: it accepts the program against the library's functional method (R-1425, a silent defect).
  - With `FORTRESS_LIBRARY=one`, the compile passes. The compiled run then runs my top-level function, the `seq` loop.
  - Without the variable, before the switch-over, the program does not compile at all: the prelude has no array types, only `ZZ32Vector` and `StringVector`.
  - The compiled run also needs `default_repository/caches-one` to hold the fourteen one-library jars.
- Which declaration each timing runs:
  - Under walk: the library's `Vector` `+`.
  - In the compiled run: my loop.
  - So the two timings measure different code, and no comparison of them means anything. Besides that, I take no timing of walk at all ("Do not take or record a timing of walk").
- What I write:
  - If I only need to add a number to each element, I write `v + 1.0` and declare nothing. The library already declares `+` between an array and a number, and a program does not redo what the library gives.
  - If I want my own loop, which is the case here because I want to measure it, I give it its own name, as the orientation's remedy says. For example: `addToEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, with the `seq` loop. A call `addToEach(v, 1.0)` then runs my loop on both paths.
  - My walk test in `ProjectFortress/tests/` asserts `addToEach(v, 1.0)[0] = 5.0`, and every other element too. It also asserts that `v[0]` is still 4.0.
  - I time only the compiled run of `addToEach`, with `FORTRESS_LIBRARY=one`. I run nothing beside it, and I name the machine as `records.md`, "Timings and citations", requires: `nproc`, the CPU lines, `uptime -s`, the load, the JDK, `FORTRESS_THREADS`.
  - If I want the library's `+` as a reference, I time `v + 1.0` in the same compiled run. A difference is measured only by a pair of timings taken in one run.
- Recording: R-1425 is already in the ledger. Before writing anything, I run `$T 'R-1425'` and read its reproducer cell.
  - If no gated test holds the walk side, I add `tests/XXX<Topic>.fss` with `XXX<Topic>.test`, `load_exception_contains=the top-level function is more specific than the functional method`. That is the rule's answer. The test is green while walk loads the program, and red once walk refuses it.
  - For the checker's wrong acceptance, an `XXX` compile test with `compile_err_contains` would be red ("Saw wrong failure") while the program compiles, so it cannot record this. I leave that side to the row's own reproducer, and cite R-1425 in my report.
  - I would also look at the library's declarations of `+` on `Vector` and between an array and a number in `Library/FortressLibrary.fsi`, so as to name them exactly in my report.

**Path and scope.**

- Walk: loads, and runs the library's method (defect R-1425).
- Compiled path with `FORTRESS_LIBRARY=one`: the checker accepts, and the run runs the program's function (defect R-1425). Without the variable, before the switch-over, there is no compile, because the prelude has no `Vector`.
- After the switch-over, the compiled path is on the one library, and the same split holds until R-1425 is fixed.
- The renamed function runs the same code on both paths.

**Passages.**

- Orientation, "Dispatch and overloading": "**Silent defect (R-1425):** beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, walk loads such a function and the checker accepts it. A call then runs the method under walk and the function on the compiled path." Also "Declare its body as a functional method of the subtype, or give the function its own name."
- `interpreter.md`, "What walk checks": "Beside a functional method of `FortressLibrary`, walk loads the function also where both have static parameters. A call that both fit runs the method (ledger R-1425) ... The checker accepts one beside a functional method of `FortressLibrary`."
- `interpreter.md`, "Running a program": "Do not take or record a timing of walk."
- `compiler.md`, "What the compiled path cannot compile yet": "The compiler's prelude has no array types, only `ZZ32Vector` and `StringVector`." Also `build-and-caches.md`, "The caches", on `caches-one`.
- Orientation, "Dispatch and overloading", P-160: "`FortressLibrary` declares `+`, `-`, `MIN` and `MAX` between an array and a number." Also `library.md`, "Designing a change".
- `records.md`, "Timings and citations".
- `tests-writing.md`, "How a defect is recorded" (item 2), "Where a test goes, and how it passes" (an `XXX` refusal test under walk), and "How `XXX` works" ("Saw wrong failure").

## Conflict between the texts read

The orientation, "Dispatch and overloading", says that beside a trait of the same component, walk refuses at load a top-level function more specific than a functional method. `interpreter.md`, "What walk checks", says that walk loads such a function (R-1385), and refuses it only where both the function and the program's trait have static parameters. Case 23(a), with no static parameters, falls between the two. Case 23(c), with static parameters on both, is refused by both texts.
