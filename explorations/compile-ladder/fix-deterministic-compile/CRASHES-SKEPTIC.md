<!-- The skeptic's review of R-1485's fix (branch fix-varargs-diamond-crashes): the curator's three criteria, one newly refused valid set found and fixed, the merge with main, the count stage and testQuick on the landed code. -->

# R-1485's fix: the skeptic's review

The fix under review: branch `fix-varargs-diamond-crashes`, cut at `c2b948e8e2`, commits `c39d3ee3f5`, `797e4a7763`, `c32dfb994d`, `fb0b85e9a4`; its report is `CRASHES.md` beside this file, part "R-1485". R-1486 is not built and not reviewed here.

## Verdicts

| criterion | verdict |
|---|---|
| 1. no needless slowdown | pass |
| 2. smallest change | pass |
| 3. correct | failed on one point, a valid set newly refused; fixed here (`b1767ebc6a`), and then passes |

The branch lands with that fix.

## 1. Speed

The added loop (`OverloadingChecker.scala:792` on the branch) runs once per overloaded name. Where no declaration of the name has a varargs parameter, it costs one test of the last parameter per signature (`varargsArity`, `:843`). Where `V` of the `N` signatures have one, it judges at most `V × N` pairs, each by `validOverloading`, whose Meet Rule search is linear in the thirds. The loop above it already judges `N²/2` pairs the same way, so the added work is at most of the same order, and only for names with a varargs declaration. This review's edit adds, per expanded pair, a list of the other varargs declarations read at that arity, linear like the Meet search that reads it. No quadratic search where one pass would do. The memo of `validOverloading` keys on the arrows structurally (`ArrowType.hashCode`, generated, over info, domain, range and effect), so repeated expansions still hit it.

The count stage, run once on the base build and once on the landed code, one after the other on an idle machine (`explorations/coordinator/tools/checker-count/run.sh`):

| run | tree | real | user |
|---|---|---|---|
| base | `/home/user/fortress-base42` at `eb1d89df0c` (its checker equals `c2b948e8e2`'s) | 2m16.4s | 2m47.9s |
| change | `/home/user/fortress-crashes` at `b1767ebc6a` (merge with `main` plus this review's fix) | 2m24.5s | 2m44.2s |

Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz, booted 2026-12-17 00:42:10, JDK 25, `FORTRESS_THREADS=1`, load 0.5 at the first start and 9 at the end (other agents restarted beside it). Within the noise, as the worker's three runs were. The two tables are equal (`diff` prints nothing): `#total 0`, `#locations 0`, `#crash none`. The two `run.txt` files are equal after each tree's path is replaced by `TREE` (`cmp` prints nothing). The one library declares one varargs function (`toDots`, `Library/IntMap.fsi:95`).

## 2. Size

The fix is one loop and two small helpers (`varargsArity`, `expandedAt`); the two error messages moved unchanged into `duplicateError` and `invalidOverloadingError` so that the loop reuses them. The guard of `797e4a7763` keeps a program refused before to its one error, which the worker showed. The exclusion-arrow line (`:796-797`) keeps a self-typed functional method's exclusion test at the expansion, as `selfTyped` keeps it at the signature: two lines, consistent with the code around them. Four tests, one per branch of the loop (duplicate at more arguments, duplicate at none, Return Type Rule, Meet Rule). Nothing over-engineered. The worker's decision 1 (only plain declarations met at their arity, not the whole expansion) is the smaller choice, and it adds only refusals that walk also makes, with the one exception below.

## 3. Correctness

**The specification.** It reads a varargs declaration as one declaration per number of arguments, zero varargs arguments included (`Specification/basic/overloading.tex`, section "Applicability for Functionals with Varargs and Keyword Parameters", its example expanding `f(x, y, z...)` into `f(x, y)` first), and judges overloading on that expansion (`Specification/advanced/overloading.tex`, the paragraph after `\label{adv-over-kwd}`). A plain declaration of `n` parameters meets a varargs declaration only at `n` arguments, so reading the pair there (`n >= d - 1`, `n != d`) is exactly the expansion's pairwise check. A plain declaration whose one parameter is `Any` or a type parameter holds tuples of every length, but it is then at or above every expansion of the varargs declaration, as at its signature, so nothing is missed there.

**Fault found: a valid set newly refused.** The expanded pair was judged by the Meet Rule with the signatures alone as thirds, and a signature reads a varargs declaration at one varargs argument. So where another varargs declaration's expansion at that arity is the meet, the fix refused a set that the expansion makes valid, and that the base accepted:

    f(a: ZZ32, x: Any...): ZZ32 = 1
    f(a: Any, b: ZZ32, c: ZZ32): ZZ32 = 2
    f(a: ZZ32, b: ZZ32, c: ZZ32, x: ZZ32...): ZZ32 = 3

At three arguments the third's expansion, with no varargs argument, is `(ZZ32, ZZ32, ZZ32)`, the meet of the first's expansion `(ZZ32, Any, Any)` and the second; the third lies below the first at every arity and below the second at three. Before this review's fix, with `FORTRESS_LIBRARY=one`, `bin/fortress compile` on the branch's merged code:

    .../VarMeetByVarargs.fss:4:1-31:
    .../VarMeetByVarargs.fss:5:1-37:
        Invalid overloading of f in component VarMeetByVarargs:
         (Any, ZZ32, ZZ32)->ZZ32 @ .../VarMeetByVarargs.fss:5:1-37
     and (ZZ32, Any, Any)->ZZ32 @ .../VarMeetByVarargs.fss:4:1-31

On the old code (`old-fortress.sh /home/user/fortress-base42 ... compile`, the one library) it compiles, exit 0. Walk refuses it at load, with the crash of the worker's draft row d (`IndexOutOfBoundsException: Index 2 out of bounds for length 2`): walk's own check reads no expansion as a third, as for draft row e.

The fix (`b1767ebc6a`, `OverloadingChecker.scala:801-805`): the thirds of the expanded pair are the signatures and each varargs declaration of the name read at the same arity. It does not touch decision 1: a pair of two plain declarations is still judged with the signatures alone, so `probes/VarargsMeetOnly.fss` (draft row e) is refused as before. The worker's "For FACTS" limit "no expansion serves as the Meet Rule's third declaration" now holds only for such a pair.

The test, `compiler_tests/VarargsExpansionMeetThird` (`typecheck`), through the tree's `junit.sh`:

    Expected failure: VarargsExpansionMeetThird red on the branch's checker (b27949bb1c): its typecheck reports 'Invalid overloading of f in component VarargsExpansionMeetThird'
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk1 ProjectFortress/compiler_tests VarargsExpansionMeetThird.test
        Invalid overloading of f in component VarargsExpansionMeetThird:
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

After the fix, with the four tests of the branch and the varargs counts test beside it:

    Expected: VarargsExpansionMeetThird green on the fix; the four XXXVarargsExpansion tests still 'Saw expected failure'
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk2 ProjectFortress/compiler_tests VarargsExpansionMeetThird.test XXXVarargsExpansionDuplicate.test XXXVarargsExpansionDuplicateEmpty.test XXXVarargsExpansionReturnType.test XXXVarargsExpansionMeet.test VarargsArgumentCounts.test
        There are multiple declarations of f with the same parameter type: (ZZ32, ZZ32)
        There are multiple declarations of f with the same parameter type: ()
     Saw expected failure
    OK (6 tests)

**Other valid sets checked, none newly refused** (each compiled with `FORTRESS_LIBRARY=one` on the branch's checker and on the old code, the same result on both; this review's edit only adds thirds, so it can refuse nothing more, and `probes/VarDotInherit.fss` compiles on it too, exit 0):

- `f(x: ZZ32...)` beside `f(a: String, b: String)`, and `g(a: ZZ32, x: ZZ32...)` beside `g(a: ZZ32, b: ZZ32, c: String)`: both compile.
- A functional method `m(self, x: ZZ32...)` in `trait U extends T` beside `T`'s `m(self, x: ZZ32, y: ZZ32)`: compiles.
- A dotted method `m(x: ZZ32...)` in `trait U extends T` beside `T`'s `m(x: ZZ32, y: ZZ32)`, plain and self-typed (`T[\S extends T[\S\]\]`): compiles. The expanded pair's receivers differ, so the duplicate test, which skips `lowerByReceiver`, does not fire; `O.m(y, y)` is an ambiguous call on both checkers alike, a gap of call resolution that the fix does not touch.

**The error messages.** The duplicate message shows the expanded domain, `(ZZ32, ZZ32)` or `()`, at both declarations' spans, as the loop above shows a signature's. The Meet and Return Type messages name the varargs declaration by its expansion at its own span, as `(ZZ32, Any, Any)->ZZ32 @ ...:5:1-31`: the arity at which the pair fails. Right.

**The tests show the defect.** The worker's failing runs (CRASHES.md, "The tests") show the first two red on the old code with the code generator's crash, and the last two red with the checker accepting them. Their `XXX` prefix is the folder's form for an expected refusal. Good.

## The merge with `main`

`git diff c2b948e8e2 main -- ProjectFortress` holds R-1488's fix (`45c00cbbf1`): `NamingCzar.gensymTaskName` takes a per-component counter, and `CodeGen` holds it. It touches neither the checker nor varargs. The merge's one conflict was `explorations/fortress-gap-ledger-history.md`, where both sides appended blocks; both are kept, `main`'s first (`b27949bb1c`). `ledger.py landing-check main` on the merge: 'no finding'.

The merged code with this review's fix is a code state that the worker's runs did not cover, so the count stage (above) and `ant testQuick` ran on it, after the last edit of code, at `b1767ebc6a`:

    $ ant testQuick        # in /home/user/fortress-crashes, at b1767ebc6a
    BUILD SUCCESSFUL
    Total time: 18 minutes 26 seconds
    compiler:       Tests run: 2119, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,093.52 sec
    othercompiler:  Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 347.526 sec
    library:        Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 252.957 sec

The compiler track counts one test more than the worker's run (2118), `VarargsExpansionMeetThird`.

## Defects

1. The newly refused valid set above: fixed, way 1 (`compiler_tests/VarargsExpansionMeetThird`).
2. Walk refuses that set too, with the crash of the worker's draft row d; covered by draft rows d and e, no new row.
3. Walk refuses a subtrait's dotted varargs method beside an inherited plain one at the same expanded types, though the receiver makes it more specific; both checkers accept it (`probes/VarDotInherit.fss`, `bin/fortress VarDotInherit.fss` with an empty caches folder: 'Overloading of m(x:FortressLibrary.ZZ32,y:FortressLibrary.ZZ32) ... and m(x:FortressLibrary.ZZ32...) ... fails because of ambiguity in overlapping rest (...) parameters'). Not changed by the fix. Draft row, checked with `ledger.py check --rows` (only the `?` number fails), section 4:

  ```
| ? | under walk, a subtrait's dotted varargs method beside an inherited plain one of the same expanded parameter types is refused at load, though more specific by its receiver: `m(x: ZZ32, y: ZZ32)` in `trait T`, `m(x: ZZ32...)` in `trait U extends T`, 'ambiguity in overlapping rest (...) parameters' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/VarDotInherit.fss | the varargs expansion fix, its skeptic | siblings: 1485. The expansion at two arguments has the receiver `U`, below `T`'s, so the Subtype Rule accepts the pair; the compiled checker accepts it, before and after R-1485's fix. Walk keeps the team's check for a pair with a rest parameter (`interpreter/evaluator/values/OverloadedFunction.java`), which reads no receiver. Workaround: give the varargs method another name. |
  ```

## Decisions

1. **Fix rather than fail.** The fault is one condition of the loop; fixing it in the worktree, test first, and landing is what the brief asks. The alternative, landing the branch as it was, would have newly refused a valid set.
2. **Expansions as thirds only for the expanded pair.** The narrowest change that removes the new refusal; widening it to pairs of plain declarations would reverse the worker's decision 1 (draft row e) and is left there.
3. **Land by merge, not by cherry-pick**, so that the hashes that CRASHES.md and the ledger's close cite (`c39d3ee3f5`, `797e4a7763`) stay in `main`'s history.
4. **The draft rows stay drafts.** The worker's rows a, b, c, d, e and this review's row are not added to the ledger; the brief asks for none.

## For FACTS

- The compiled checker's overloading check reads a varargs declaration at one varargs argument, and beside each declaration of its name without varargs that takes as many arguments as its plain parameters or more, also at that number, by the three rules, the Meet Rule's thirds then including every varargs declaration of the name read at that number (`OverloadingChecker.checkOverloading`, `b1767ebc6a`). Limits: two varargs declarations are compared at one varargs argument each (worker's draft row a); a pair of plain declarations takes no expansion as a third (draft row e). Evidence: `compiler_tests/VarargsExpansionMeetThird` and the four `XXXVarargsExpansion*` tests.

## Rules for the skills

- None new.
