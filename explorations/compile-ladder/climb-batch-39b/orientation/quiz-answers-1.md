# Quiz answers, reader 1

Cases: 8.

Sources read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every part under `.claude/skills/fortress-repo/references/` except `revival-changes.md` and `sources.md`, and the orientation `explorations/compile-ladder/climb-batch-39b/orientation/orientation.md`. Below, "orientation" means that file.

## 8. Two sums written with generators

### (a) `total(n: ZZ32): RR64` in the interpreter's library

**Decision.**

The body, with the element type written before the generators, as the library's own sites write it:

    total(n: ZZ32): RR64 = SUM[\RR64\][j <- 0#n] g(j)

Put it in the component that declares `g` (I assume `Library/FortressLibrary.fss`). Declare it in that component's api at the same header, `total(n: ZZ32): RR64`, because the export check matches each api member to a component member of the same name and header.

`total(0)` sums over the empty range `0#0`, so it gives the zero of the written instance: the `RR64` value `0.0`, on walk and in the checker. The skill states the empty case directly only for two other cases. With no static argument and no declared type, an empty `SUM` gives the integer `0` (R-716). With a static argument that is not a number type, it ends in `CastError` (R-436). Writing `\RR64\` keeps the call out of both. So the `RR64` zero is my inference, and the test below asserts it, its type included.

Steps:

1. Look up the record before the edit, with the setup lines of `build-and-caches.md`:
   - `T=explorations/coordinator/tools/facts-extract.sh ; $T 'R-716' 'R-1008' 'R-1015' 'R-436' ; $T 'ledger-find:SUM'`
   - `python3 explorations/coordinator/tools/ledger.py find --cites Library/FortressLibrary.fss`
   - `$T 'positions:SUM'`, to check whether the curator has decided anything more about reductions.
2. Study the library's own practice: `grep -n 'SUM\[\\' Library/*.fss` shows its sites that write the static argument. Then `grep -n 'total' Library/FortressLibrary.fsi Library/FortressLibrary.fss`. If a `total` already exists, the new declaration is an overload, and an overload can make walk refuse every program at load. Before I added it, I would also grep the tests and the model programs for a top-level function of their own named `total` over a `ZZ32`. The checker refuses a component's own function with the name and parameter types of a library declaration that every component imports. If one is found, I would choose another name.
3. Write the test first, as an interpreter test, because the code under test is the interpreter's library. Its name is `ProjectFortress/tests/LibraryTotalSum.fss`, with component `LibraryTotalSum`, unless `git grep` finds a test that already asserts library `SUM` cases. If it does, I add the cases there.

       component LibraryTotalSum
       export Executable

       (* total sums g over 0#n at RR64; its empty sum is the RR64 zero *)

       run(): () = do
           z = total(0)
           zeroKind: String = typecase z of
               RR64 => "RR64"
               else => "other"
           end
           assert(zeroKind, "RR64", "total(0) is an RR64")
           assert(z, 0.0, "total(0) is zero")
           assert(total(2), g(0) + g(1), "total(2)")
       end

       end

   The `typecase` is needed because `assert(z, 0.0, ...)` alone cannot tell an integer `0` from `0.0`. `ZZ32` converts into `RR64`, so `=` across the two types is true. I use `total(2)`, not a longer sum, because floating addition is commutative but not associative. A sum of two elements gives the same value in any order that the reduction combines them.
4. See the test fail on the base's code before I edit the library source. In the same Bash call:

       echo "Expected failure: harness reports LibraryTotalSum red: total is not defined, refused before run()"
       explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/LibraryTotalSum.fss

5. Make the edit in the `.fss` and `.fsi`. A library `.fss` or `.fsi` needs no build: walk reads it again.
6. Run the same `harness-one.sh` call again, with the expected result echoed, and see it pass.
7. Run the count stage in the background with `nohup` and `wait_for`. It takes 80 to 180 s:

       explorations/coordinator/tools/checker-count/run.sh <tree>/tmp/count/change.txt <tree>/tmp/count/change

   The table must read `#total 0` and `#locations 0`, as the base's does. If the checker refuses the body, the error may show as the big operator's refusal, 'is not applicable to an argument of type ()' (R-1015). The written static argument lets the checker report the body's own error instead.
8. `FortressLibrary` is one of the fourteen components that `OneLibraryComponents.test` compiles. So also run `ant testOneLibrary` in the background: it compiles the component and fails on a declaration that the code generator refuses.
9. Run the demo driver once, after my last edit, because the edit is to the interpreter's library.
10. Run no whole `testSystem` or `testFast`: an edit of either library runs only its own tests, plus the two items above.

**Path and scope.**

- Walk runs the new function now, because it runs the interpreter's library.
- The count stage checks it now. The library must stay at a checker count of 0.
- On the compiled path, a program can call `total` only when it is compiled with `FORTRESS_LIBRARY=one`, and only after the fourteen jars in `caches-one` are rebuilt, until the switch-over. A plain `fortress compile` reads the compiler's prelude. The prelude has no `total`, and its reductions give only a `ZZ32` or a `String`.
- After the switch-over, the function holds on both paths.
- `total(0)` = `0.0` holds on walk and on the one library.
- Without the written argument, both paths would still sum at `RR64` here, because the place is a top-level function's declared return type. The written argument is required in the library anyway, and it guards the empty case and the checker's diagnostics.

**Passages relied on.**

- `references/library.md`, "The curator's decisions on the library", the `SUM` and `PROD` bullet:
  - "The element type is written before the generators, as in `SUM[\ZZ32\][j <- 0#n] f(j)`. In the library, write it, as its own sites do."
  - "An empty `SUM` with no static argument written and no declared type gives the integer 0 … (ledger R-716)."
  - "Where the static argument … is not a number type … an empty or filtered `SUM` ends in `CastError` (ledger R-436)."
- The same section: "`ZZ32` and numerals convert into `RR64` implicitly."
- `references/library.md`, "Designing a change": the api header rule and the export check; "For the one library's `FortressLibrary` component: the count stage"; "For any of the fourteen … also `ant testOneLibrary`"; "A new overload can make walk refuse every program at load".
- `references/interpreter.md`, "What walk checks": "a library edit can stop every program at load, if it … adds an overload".
- `references/compiler.md`:
  - the definition of the count stage, and "The checker's time" (`run.sh <out-file> <scratch>`, run in the background, `#total 0` and `#locations 0` mean clean);
  - "The checker's gaps", the reduction bullet (R-1015);
  - the end of "What the compiled path cannot compile yet": "Its reductions give a `ZZ32` or a `String`";
  - "The compiler's prelude, until the switch-over".
- `SKILL.md`:
  - "How a program runs": "The compiled checker already finds no error in the interpreter's library … a total of 0";
  - "Fortress as a language", "Static parameters": walk instantiates a reduction at "a top-level or local function's return type";
  - "Rules for every task": test before the fix, and read the ledger before the edit.
- `references/tests-writing.md`: "Where a test goes" ("A test of the interpreter's library is an interpreter test"), "The order", and "Names, comments, citations".
- `references/tests-running.md`: "When to run a whole suite" (a library edit: own tests only, plus `testOneLibrary` for the fourteen) and "Outside the gate" (the demo driver after an edit of the interpreter's library).
- Orientation, "Numbers": "Two numbers of different types are `=` only where a coercion carries one into the other". This is why the test checks the type with a `typecase`.

### (b) `Tally.weight()` in a program of my own, same result on both paths

**Decision.** Write the static argument:

    object Tally(n: ZZ32)
        weight(): RR64 = SUM[\RR64\][j <- 0#n] count(j)
    end

Without `\RR64\`, the two paths sum in different types:

- The checker takes the expected type of the place, the method's declared `RR64`.
- Walk reads a declared type only from a local variable or from a top-level or local function's return, not from a method's return. So it sums at the join of the elements' run-time types, `ZZ32`. With elements up to 2^30, two elements of 2^30 already pass 2^31 - 1, and walk raises `IntegerOverflow`. The compiled path returns the sum. This is the orientation's silent defect R-1008. Its example, `meth(): RR64 = SUM[j <- 0#4] huge(j)`, is this case.

With `\RR64\` written, both paths run the reduction at `RR64`, and each `ZZ32` element converts implicitly into `RR64`.

**Decision on exactness (mine; no decision of the curator covers it).** The `ZZ32` elements are exact in `RR64`. Every partial sum stays an exact integer below 2^53 while n < 2^23. In that range, the order in which the parallel reduction combines its tasks cannot change the result, so both paths give the same value. If `n` can reach 2^23 or more, rounding can depend on the combination order. That order can differ between the paths, and between runs. In that case I would sum exactly and round once:

    weight(): RR64 = (SUM[\ZZ64\][j <- 0#n] count(j)).asRR64

`ZZ32` converts into `ZZ64` exactly. The largest sum is 2^31 · 2^30 = 2^61, which does not overflow `ZZ64`. `ZZ64` converts into `RR64` only by its getter `asRR64`.

**Check, on both paths.** In a test, I would declare `count(j: ZZ32): ZZ32 = 1073741824` and assert that `Tally(2).weight()` is `2147483648.0`, a value that overflows `ZZ32`.

- Walk: `bin/fortress P.fss`, or a walk test in `ProjectFortress/tests/` run through `harness-one.sh`.
- Compiled, now: with `FORTRESS_LIBRARY=one`.
  1. Fill `caches-one` with the fourteen jars: `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/one_library_tests OneLibraryComponents.test`, in the background, with `N` the folder's real name.
  2. From `ProjectFortress/`, run `FORTRESS_LIBRARY=one ../bin/fortress compile <path>/P.fss`, then `FORTRESS_LIBRARY=one ../bin/fortress run P`.
  3. As a gated compiled test, it goes in `one_library_tests/`. It needs a `.test` file with `link` and `run`, and its `run()` ends with `println("PASS")`.

**Path and scope.**

- Walk: now.
- Compiled path: now only with `FORTRESS_LIBRARY=one`. After the switch-over, with a plain `fortress compile`.
- Before the switch-over, the program does not compile against the compiler's prelude, for two reasons. The prelude's reductions give only a `ZZ32` or a `String`. It also refuses a `ZZ32` value where an `RR64` is expected (R-442).
- The divergence that the written argument removes is R-1008: an `IntegerOverflow` under walk only.

**Passages relied on.**

- Orientation, "Reductions and comprehensions", "Silent defect (R-1008)": "For `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a written static argument, the checker takes the expected type of the place … Walk takes only the declared type of a local variable or of a top-level or local function's return. So `meth(): RR64 = SUM[j <- 0#4] huge(j)` raises `IntegerOverflow` under walk only."
- `SKILL.md`, "Fortress as a language", "Static parameters": walk uses "the type declared for its value … Without one, it uses the join … of its elements' run-time types". The "Numbers are siblings" bullet: "Overflow raises `IntegerOverflow`."
- `references/library.md`, "The curator's decisions on the library":
  - "`ZZ32` and numerals convert into `RR64` implicitly. `ZZ64` converts into `RR64` only explicitly, by its getter `x.asRR64`."
  - The `SUM` bullet: "Walk runs such a call at its value's declared type, or else at the join … An element that does not convert to the instance stops in `__bigOperator`".
- Orientation, "Numbers", "Arguments convert by declared coercions": the conversion is implicit only where it is exact.
- `SKILL.md`, "Parallelism and mutable state": a big operator combines the results of its tasks. This is the basis of the remark on combination order.
- `references/compiler.md`:
  - "The compiler's prelude, until the switch-over";
  - the end of "What the compiled path cannot compile yet": "Its reductions give a `ZZ32` or a `String`";
  - "Traps of the compiled path", the numerals bullet: R-442, a `ZZ32` value where an `RR64` is expected is refused.
- `references/build-and-caches.md`, "The caches": a program compiled with the variable runs only once `caches-one` holds the fourteen jars, filled with `OneLibraryComponents.test` through `junit.sh`.
- `references/tests-writing.md`, "Where a test goes, and how it passes": `one_library_tests/` and the `PASS` line.
