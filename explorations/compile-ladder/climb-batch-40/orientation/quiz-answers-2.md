# Quiz answers, reader 2: cases 12, 23, 24

What I read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; the area parts under its `references/`: `build-and-caches.md`, `session.md`, `worktrees.md`, `toolchain.md`, `interpreter.md`, `compiler.md`, `library.md`, `specification.md`, `exploring.md`, `tests-writing.md`, `tests-running.md`, `gate.md`, `committing.md` and `records.md`; and the orientation, `explorations/compile-ladder/climb-batch-40/orientation/orientation.md`. I did not read `revival-changes.md`, `sources.md`, `key.md` or any other file, and I ran nothing. "Orientation" below means that file. `$T` is `explorations/coordinator/tools/facts-extract.sh`.

---

## 12. `trait Wide excludes { String }` with its own `opr +`

**Decision.**

- As written, the program is invalid, so I would not keep the test. `Wide`'s functional `opr +(self, other: Wide)` overlaps the library's generic `+` between an array and a number. One type can extend both `Wide` and `Number`, as a program's own number type does, and another type can extend both `Wide` and an array (`HasRank`). Neither declaration lies inside the other, and nothing covers their meet. So the pair fails the Meet Rule (P-160). `excludes { String }` does not help, because `String` is not the type that overlaps.
- **Walk.** It depends on the cache:
  - With an empty cache, walk refuses the program at load with "fails the Meet Rule". The library's `+` is generic and `Wide`'s is not, so walk checks the overloading rules on their declared domains.
  - With a filled cache, walk loads the program (silent defect R-342), and the assertion passes: `1 + 2` is 3.
  - So the test is red in a cold harness run and in the suites, whose JVMs each start from an emptied `test-caches`. It can be green in a warm direct run or a warm `harness-one.sh` run. A green run proves nothing here.
- **Compiled checker against the interpreter's library** (`FORTRESS_LIBRARY=one`, or after the switch-over): it accepts the program. This is silent defect R-918: the checker refuses such a pair inside one component, but accepts it against an operator of `FortressLibrary`. Accepting it does not make the program valid.
- **What I change:** `trait Wide excludes { String, Number }`. That removes the overlap with both orders of the library's array/number `+`.
  - The other two ways in the orientation: declare the `+` in `object WideOf` instead of the trait; or, only for a trait that extends `Number`, `excludes { HasRank }`, which does not apply here.
  - The getter, the object and the check stay as they are: `assert((WideOf(1) + WideOf(2)).big, 3, "Wide + adds big")`.
- **Before I act**, I would look up P-160 (`$T 'P-160'`) and the two rows (`$T 'R-342'`, `$T 'R-918'`). Both defects are already in the ledger, so I would add no row and no `XXX` test, unless a row has no reproducer and my own run shows the defect.
- **How I check the fix:** run the test with an empty cache, so that walk's check against the library really runs. Expect green:
  `COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/WidePlus.fss`
  You can also run the checker against walk's library: `FORTRESS_LIBRARY=one ../bin/fortress typecheck tests/WidePlus.fss`, from `ProjectFortress/`.
- **On the name `big`:** it is also the library's low-bits function. `tests-writing.md` forbids naming a *variable or parameter* `big`. A getter is a dotted member, and `library.md` says that "a dotted method shadows a top-level function of the same name". So I keep the getter. If the cold run instead reports "... is already declared", I would rename it.

**Path and scope.**

- The Meet Rule holds on both paths.
- Walk refuses the program only with an empty cache (R-342).
- The checker accepts it when it reads the one library: with `FORTRESS_LIBRARY=one` now, by default after the switch-over (R-918).
- Before the switch-over, without the variable, the checker reads the compiler's prelude. The prelude has no array types, so the library's array/number `+` is not there to overlap.
- The fixed program is valid on both paths, before and after the switch-over.

**Passages.**

- Orientation, "Dispatch and overloading": "The Meet Rule reaches the library's operators (P-160)", its three ways out, and its "Silent defects" (R-342, R-918).
- `interpreter.md`, "What walk checks":
  - its pairs where at least one declaration is generic, with the message "fails the Meet Rule";
  - the R-342 paragraph: "a program that walk refuses with an empty cache runs with a filled one ... run with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh`".
- `tests-running.md`:
  - "The two suites": each suite deletes `ProjectFortress/test-caches`;
  - "Interpreter tests": `COLD_CACHE=1`.
- `compiler.md`, "What the compiled path cannot compile yet": "The compiler's prelude has no array types".
- `tests-writing.md`, "A test program": the list of reserved names.
- `library.md`, "Designing a change": shadowing by a dotted method.

---

## 23. `blend` in `trait Shape`, and top-level `blend` declarations

**(a) Top-level `blend(a: Circle, b: Circle): String = "circles"`**

- **Under walk** the test loads and passes:
  - Neither the function nor `Shape` has static parameters, so walk loads a top-level function that is more specific than a functional method of its name (silent defect R-1385).
  - At dispatch, `(Circle, Circle)` lies strictly inside `(Shape, Shape)`, so `blend(Circle(1.0), Circle(2.0))` gives `"circles"`.
  - `blend(Circle(1.0), Sq)` fits only the method, and gives `"shapes"`.
- **The program is invalid.** A top-level function must not be more specific than a functional method of its name, also within one component (`Specification/basic/overloading.tex:80-84`, `Specification/basic/components/source-code.tex:264-265`).
- **The compiled checker** refuses it: "… is more specific than the declaration of the functional method". Both declarations are in one component, so the exception for an operator of `FortressLibrary` does not apply.
- **What I write.** I declare the narrower case as a functional method of the subtype, in the object:
  `object Circle(r: RR64) extends Shape  blend(self, other: Circle): String = "circles"  end`
  - I write no `override`. Its parameter types are narrower than the inherited ones, so it overloads them, and an `override` that overrides nothing is refused on both paths.
  - The two methods do not break the Meet Rule, because one is strictly more specific than the other.
  - The other way in the orientation is to give the function its own name, such as `blendCircles`.
- **What the test asserts:** `assert(blend(Circle(1.0), Circle(2.0)), "circles", "two circles")` and `assert(blend(Circle(1.0), Sq), "shapes", "circle and square")`. It is valid on both paths.
- **Before I act**, I would read `$T 'R-1385'`. If the row has no reproducer and my run shows walk loading the original, I would record the defect: the rule settles it, so it is case 2 of "How a defect is recorded". That means a walk `XXX` test, `tests/XXX<Topic>.fss`, with a `.test` file that holds `load_exception_contains=more specific than the functional method`. It is green while walk loads the program and runs it clean.

**(b) Top-level `blend(a: Any, b: Any): String = "anything"` in its place**

- **Valid.** The rule forbids only a top-level function that is *more* specific than the method. This one is less specific.
  - `(Shape, Shape)` lies strictly inside `(Any, Any)`, so neither the Meet Rule nor the No Duplicates Rule is broken.
  - Both return `String`, so the Return Type Rule holds.
- **Walk** loads the program, and the test passes:
  - `blend(Circle(1.0), 3)`: `3` takes its default `ZZ32`, since `Any` fixes no type, and only `(Any, Any)` fits. It gives `"anything"`.
  - `blend(Circle(1.0), Sq)`: the most specific declaration is `Shape`'s method, which gives `"shapes"`.
- **The compiled checker** accepts the program, and the code generator's dispatch method tries the declarations from the most specific down, so it gives the same answers. This holds both before and after the switch-over: the program uses only `RR64`, `String` and objects.
- In a compiled test, I would end `run()` with `println("PASS")`. Before the switch-over, the prelude's two-value `assert` takes `String`, so the checks compile.

**(c) `Group`, `Special` and `Ring`, with top-level `blend[\T extends Group[\T\]\](x: Special[\T\], y: T)`**

- **Walk's refusal is right.**
  - `Group` is self-typed: it has no `comprises` clause, and `T extends Group[\T\]`.
  - At every instance, `Special[\T\]` is a strict subtype of `Group[\T\]`. So the function's declared domain, `(Special[\T\], T)`, lies strictly inside that of the functional method `blend(self, other: T)`, `(Group[\T\], T)`.
  - So the function is more specific than a functional method of its name, which the rule forbids.
  - Both the function and the trait have static parameters, which is exactly the case where `interpreter.md` says that walk refuses: "the top-level function is more specific than the functional method".
  - This is not R-999 or R-1221, walk's wrong refusals of a valid generic/functional pair: those are refusals for exclusion, with other messages.
- **The compiled checker** refuses the program too: "… is more specific than the declaration of the functional method". It "refuses every such function".
- **What I do.** I change neither walk nor the checker. I change the program by giving the top-level function its own name:
  `blendSpecial[\T extends Group[\T\]\](x: Special[\T\], y: T): String = "special"`
  - Under walk, `T` stays open, since its bound names itself, and every value passes it. The checker infers `T = Ring`.
  - Moving the case into `Special` as a functional method would put a third `blend` beside `Ring`'s own, at the same parameter types once `self` is read as `Special[\T\]` met with `T`. I avoid that.
- **The test asserts** `blend(Ring(1), Ring(2))` is `"ring"`, and `blendSpecial(Ring(1), Ring(2))` is `"special"`.
- A walk test can also pin the correct refusal: the original program as `tests/<Topic>.fss`, with a `.test` file that holds `load_exception_contains=the top-level function is more specific than the functional method`. I would first `git grep` the `.test` files of `ProjectFortress/tests/` for that message, and add it only if no test asserts that case yet ("Assert each case in one test only").

**Path and scope.**

- (a): walk loads and passes, and the checker refuses. The difference between the paths is R-1385.
- (b): valid, and loads and runs on both paths, before and after the switch-over.
- (c): both paths refuse, and both are right.

**Passages.**

- Orientation, "Dispatch and overloading":
  - "A top-level function must not be more specific than a functional method of its name, also within one component", with its spec citations, the checker's message, the fix ("Declare the narrower case as a functional method of the subtype, or give the function its own name") and "Silent defect (R-1385, R-1425)";
  - "Overloads may differ in their static parameters (P-45)": declared domains, and "The most specific declaration runs".
- Orientation, "Traits and objects":
  - "`override` widens";
  - "In a self-typed trait, `self` is the trait met with its parameter (P-146)".
- `interpreter.md`, "What walk checks":
  - the bullet "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where both the function and the trait that declares the method have static parameters, it refuses the function ... The checker refuses every such function";
  - the R-999 and R-1221 cases.
- `interpreter.md`, "How walk evaluates a program": walk chooses among overloads by comparing declared domains.
- `SKILL.md`, "Fortress as a language": dispatch and static parameters, OPEN bounds.
- `tests-writing.md`: "Where a test goes, and how it passes" (`load_exception_contains`, and walk `XXX` refusals), "How a defect is recorded" and "Names, comments, citations".

---

## 24. Top-level `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64)` beside the library's `Vector` `+`

**Decision.**

- **Under walk** the test loads and passes, but it does not test my code:
  - Beside a method of `FortressLibrary`, such as `Vector`'s `+`, walk loads the top-level function.
  - A call `v + 1.0` then runs the library's method, not my `seq` loop.
  - `(v + 1.0)[0]` is 5.0 either way, so the test passes without ever running my body.
  - `interpreter.md` adds that walk refuses such a function where both it and the method's trait have static parameters. If a cold run does refuse it with "the top-level function is more specific than the functional method", that refusal is right. The fix below is the same either way.
- **The program is invalid.** My `+` is more specific than the library's functional `+` of `Vector`, and a top-level function must not be more specific than a functional method of its name (`overloading.tex:80-84`, `source-code.tex:264-265`).
- **The compiled checker** with `FORTRESS_LIBRARY=one` accepts it: this is silent defect R-1425/R-1385, which covers a method of `FortressLibrary`. Without the variable, before the switch-over, the program does not compile at all, because the prelude has no array types.
- **Which declaration each timing runs:**
  - the walk timing runs the library's `Vector` `+`;
  - the compiled timing with `FORTRESS_LIBRARY=one` runs my top-level function.
  - So the two timings measure different code, and neither pair of numbers compares my loop across the paths.
  - Also, `interpreter.md` says: "Do not take or record a timing of walk." So I would take no walk timing at all.
- **What I write.**
  - I give the function its own name, so that no path can choose the library's `+` in its place: `addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]`, with the same `seq` body.
  - The walk test, `ProjectFortress/tests/<Topic>.fss`, binds `v = vector[\RR64,3\](4.0)` and `w = addEach(v, 1.0)`. It asserts `assert(w[0], 5.0, "addEach adds 1.0 to element 0")`, and the same for `w[1]` and `w[2]`.
  - If I need no loop of my own, I simply use the library's `v + 1.0`, and declare nothing: "Put into this library a general declaration that a program had to write for itself", and it is already there. If the library's `+` is slow on the compiled path, that is a library fix, not a workaround in the program.
- **Timing my loop.** I time only the compiled run of `addEach`:
  - set `FORTRESS_LIBRARY=one` as an environment variable, not only `-Dfortress.library=one`;
  - first make sure that the caches folder holds the one library's fourteen jars. To fill `caches-one`, run `OneLibraryComponents.test` through `junit.sh` with `FORTRESS_LIBRARY=one ONE_JVM=1`;
  - run nothing else beside the timing;
  - name the machine: `nproc`, the CPU model and MHz, the load, the JDK and `FORTRESS_THREADS`.
- **Before I act**, I would read `$T 'R-1385'` and `$T 'R-1425'`.
  - If either row has no reproducer and my runs show the defect, I would record it as case 2 of "How a defect is recorded", since the rule settles it.
  - The checker's acceptance shows only with the one library, so its test goes in `one_library_tests/`, as an `XXX` compile test with `compile_err_contains=is more specific than the declaration of the functional method`.
  - Otherwise I add nothing.

**Path and scope.**

- Walk loads the program and runs the library's method.
- The compiled path with the one library (`FORTRESS_LIBRARY=one` now, by default after the switch-over) accepts it and runs the program's function.
- Before the switch-over, without the variable, the program does not compile, because the prelude has no arrays.
- The renamed `addEach` is valid, and runs the same code on both paths.

**Passages.**

- Orientation, "Dispatch and overloading": the top-level-function rule and "**Silent defect (R-1385, R-1425):** walk can load such a function. Beside a method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too. A call then runs the method under walk and the function on the compiled path."
- `interpreter.md`:
  - "What walk checks": the R-1385 bullet;
  - "Running a program": "Do not take or record a timing of walk."
- `compiler.md`, "What the compiled path cannot compile yet": the prelude has no array types.
- `library.md`, "Designing a change": put general declarations in the library; fix a gap in the library, not by a workaround in the program.
- `build-and-caches.md`, "The caches": set the environment variable; the jars of the fourteen components in `caches-one`.
- `tests-running.md`, "Compiled tests".
- `records.md`, "Timings and citations".
- `tests-writing.md`, "How a defect is recorded".
