# Quiz answers, reader 2

Cases: 8.

Sources read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, its area parts under `references/` (not `revival-changes.md`, not `sources.md`), and the orientation `explorations/compile-ladder/climb-batch-39b/orientation/orientation.md` (cited below as "orientation").

## 8. Two sums written with generators

### (a) `total(n: ZZ32): RR64` in the interpreter's library

**Decision.** The body writes the reduction's static argument:

    total(n: ZZ32): RR64 = SUM[\RR64\][j <- 0#n] g(j)

- `0#n` is the `ZZ32` range of `n` elements from 0, so `j` runs over 0 to `n - 1`. This is the form of `SKILL.md`'s `SUM[j <- 0#n] f(j)`, and `interpreter.md` gives `SUM[i <- 1#100] i = 5050`. Scalar ranges are over `ZZ32` only, and `n` is a `ZZ32`.
- **`total(0)` gives `0.0`, the `RR64` zero.** It is an `RR64`, because the static argument is written. `0#0` is empty, so the reduction answers the identity of `RR64`'s `+`. It is not the integer 0 that an empty `SUM` gives when it has no static argument and no declared type (R-716). It is not a `CastError` either, because `RR64` is a number type (R-436 covers only a static argument that is not a number type).
- If `FortressLibrary.fsi` exports it, declare it there at the same header: `total(n: ZZ32): RR64`. The count stage runs the export check on the `FortressLibrary` component.

**Steps around the edit.**

1. Look-ups before the edit:
   - `$T 'R-716'`, `$T 'R-1008'`, `$T 'R-436'` and `$T 'ledger-find:SUM empty'`, with `T=explorations/coordinator/tools/facts-extract.sh`.
   - `python3 explorations/coordinator/tools/ledger.py find --cites Library/FortressLibrary.fss`.
   - The library's own `SUM[\...\]` sites, for the form.
   - Whether anything named `total` exists, in the library, the suites or the model program. A new overload can make walk refuse every program at load. The checker refuses a component's own function that has the name and the parameter types of a declaration in the library that every component imports. If a `total(x: ZZ32)` exists, choose another name.
2. Write the test first: `ProjectFortress/tests/<TopicName>.fss`, whose component has the same name. It asserts these:
   - `z = total(0)`, then `assert(z, 0.0, "total(0) is zero")`.
   - Its type: `assert(typecase z of RR64 => true else => false end, "total(0) is an RR64")`. This check is needed because a `ZZ32` 0 is `=` to `0.0` across the coercion. Walk also does not convert a body to its declared return type (R-387), so a `ZZ32` 0 would get through.
   - One non-empty case, at an `n` where the sum of `g` is exact.

   Run it through `harness-one.sh` on the base, with an `Expected failure:` echo: the program is refused because `total` is undefined. Then make the edit. Walk's library needs no build step: walk reads it again. Then see the test pass through `harness-one.sh`.
3. Run the count stage in the background with `nohup`: `explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/total.txt $W/tmp/count/total`. The table must still read `#total 0` and `#locations 0`.
4. `FortressLibrary` is one of the fourteen components of `OneLibraryComponents.test`, so also run `ant testOneLibrary`.
5. Run the demo driver once after the last edit, because the change edits the interpreter's library. Run no whole suite: after an edit of either library, run only your own tests.

**Path and scope.**

- Walk runs it now, because this is walk's library.
- On the compiled path, the count stage checks it statically now. A compiled program reaches it only with `FORTRESS_LIBRARY=one`, until the switch-over, and on both paths after it.
- With the static argument written, both paths sum in `RR64` and give `0.0` for `total(0)`.
- Do not add it to the compiler's prelude. The prelude's reductions give only a `ZZ32` or a `String` anyway.

**Passages relied on.**

- `references/library.md`, "The curator's decisions on the library", the `SUM` and `PROD` bullet. It says to write the element type before the generators in the library, "as its own sites do", and it gives the empty-`SUM` rules (R-716, R-436). The same section's first bullet says that scalar ranges are over `ZZ32` only.
- The orientation, "Reductions and comprehensions", Silent defect (R-1008): without a written static argument, the two paths can take different instances.
- `references/compiler.md`, "The checker's gaps": the reduction bullet, where an error in the body is reported as the big operator's refusal unless the static argument is written (R-1015). The "Imports:" bullet: a component's own function that clashes with a library declaration.
- `references/compiler.md`, "What the compiled path cannot compile yet": the prelude's reductions give a `ZZ32` or a `String`. "The compiler's prelude, until the switch-over": add no declaration to the prelude.
- `references/interpreter.md`, "How walk evaluates a program": R-387, a body is not converted to its declared return type. "What walk checks": a new overload can stop every program at load.
- The orientation, "Numbers", "`Number` declares nothing": numbers of two types are `=` where a coercion carries one into the other.
- `references/library.md`, "Designing a change": the api header, the export check in the count stage, and `ant testOneLibrary` for the fourteen components. `references/build-and-caches.md`, "After an edit of the library". `references/tests-running.md`, "When to run a whole suite" and "Outside the gate". `references/tests-writing.md`, "The order".

### (b) `Tally.weight()` in a program for both paths

**Decision.** Write the static argument here too:

    object Tally(n: ZZ32)
      weight(): RR64 = SUM[\RR64\][j <- 0#n] count(j)
    end

**Why.** The written static argument is needed in a method body because of R-1008. Without it, walk takes a reduction's instance only from these declared types:

- a local variable's declared type;
- a top-level or local function's return type.

A method's return type is not on that list. So `weight(): RR64 = SUM[j <- 0#n] count(j)` runs under walk at the join of the elements' run-time types, `ZZ32`. It raises `IntegerOverflow` as soon as a partial sum passes 2^31 - 1, and two elements of 2^30 suffice. The checker takes the place's expected type, `RR64`, and sums in `RR64`. So the two paths would differ, silently on the compiled side.

With `SUM[\RR64\]`, both paths sum in `RR64`. Each `ZZ32` element converts into `RR64` implicitly, and exactly, under the one library.

**Variants.**

- The other fix of R-1008 also works on both paths: bind a local typed variable first, `do s: RR64 = SUM[j <- 0#n] count(j); s end`. Walk reads a local variable's declared type. The written static argument is the plainer fix.
- If `n` can exceed about 2^23, an `RR64` partial sum can pass 2^53 and round. The result could then depend on how the parallel reduction groups its terms. Sum exactly in `ZZ64` and convert once, with the explicit getter that `ZZ64` needs: `weight(): RR64 = (SUM[\ZZ64\][j <- 0#n] count(j)).asRR64`. The largest sum, 2^31 · 2^30 = 2^61, fits in a `ZZ64`.

**Path and scope.**

- Walk runs the method today.
- On the compiled path, it compiles only against the one library (`FORTRESS_LIBRARY=one`, with `caches-one` holding the fourteen jars) until the switch-over. The prelude's reductions give only a `ZZ32` or a `String`. Its `RR64` does not convert a `ZZ32` value (R-442). It has no getter `asRR64`, only a method `asRR64()`.
- So a compiled test of it goes in `one_library_tests/`, and a test under walk goes in `ProjectFortress/tests/`. After the switch-over, both paths run it as written.

**Passages relied on.**

- The orientation, "Reductions and comprehensions", Silent defect (R-1008). It gives the case almost word for word: "`meth(): RR64 = SUM[j <- 0#4] huge(j)`, over `ZZ32` elements of 2^30, raises `IntegerOverflow` under walk, and the checker sums in `RR64`."
- `SKILL.md`, "Fortress as a language", "Static parameters": walk instantiates a reduction at "a local variable's type, or a top-level or local function's return type", and otherwise at the join.
- `references/library.md`, "The curator's decisions on the library":
  - the `SUM` bullet: walk runs a call at its value's declared type, or else at the join. An element that does not convert to the instance stops in `__bigOperator`.
  - the `ZZ32` and numerals bullet: they convert into `RR64` implicitly, and `ZZ64` converts only by `x.asRR64`.
  - scalar ranges are over `ZZ32` only.
- `references/compiler.md`, "What the compiled path cannot compile yet": the prelude's reductions give a `ZZ32` or a `String`. "The compiler's prelude, until the switch-over": the prelude has no getter `asRR64`. "Traps of the compiled path": R-442.
- `references/tests-writing.md`, "Where a test goes, and how it passes": `one_library_tests/`.
