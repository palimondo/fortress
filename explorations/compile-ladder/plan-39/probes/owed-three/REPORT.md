<!-- Plan 39's three owed probes, run at 690f0eaa69: Constants' `infinity` under the numerals' fold is the RR64 infinity on both paths, no new row; a top-level binding of wildcards alone never runs its right side compiled (R-1345), nor does an unread top-level variable's initialiser (R-1344); R-834's method half reproduces, and a row of its own should hold it, its split lines handed over in r834-split/. -->

# Plan 39: the three owed probes

Worker: an Opus agent of the coordinating session, 2026-12-08, about 20:10 to 20:30 UTC. The Write tool refused this file ("Subagents should return findings as text, not write report files"); it was written with Bash, as the brief says.

**Tree.** `/home/user/fortress-owed`, seeded with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39 /home/user/fortress-owed - 690f0eaa69` ("seeded from /home/user/fortress-base39 (690f0eaa69) in 11 s"; no library source differs, no warning). `main`'s code is the base's: `git diff --stat 690f0eaa69 HEAD -- ProjectFortress Library build.xml bin Specification` prints nothing at `d322cf1de3`. Its `caches-one` held `fortress.FortressLibrary.jar`, so no library order or one-library fill was run. Nothing was built, and nothing timed.

**Runs.** Each Bash call set up as `build-and-caches.md` gives (`FORTRESS_THREADS=1`), from this folder's copy in the worktree, `explorations/compile-ladder/plan-39/probes/owed-three/`, with `B=../../../../../bin/fortress`:

- walk: `$B P.fss`;
- compiled against the one library: `FORTRESS_LIBRARY=one $B compile P.fss`, then `FORTRESS_LIBRARY=one $B run P`;
- compiled against the prelude: the same without the variable.

The `Picked up _JAVA_OPTIONS` line of each run is left out below. The programs are beside this report.

## 1. `infinity` under the numerals' fold

`Library/Constants.fss:17` defines `infinity : RR64 = 1.0 / 0.0` (`git grep -n 'infinity' Library/`).

**Programs.** `InfinityConstants.fss` imports `Constants.{ infinity }` and prints `infinity` and `-infinity`. `InfinityCopy.fss` copies the definition into its own component: at the top level typed (`typedInf: RR64`), untyped (`untypedInf`), and as a typed local. `InfinityWhichDivide.fss` binds `u = 1.0 / 0.0` untyped, passes it through `ua: Any = u` to a `typecase` over `RR64` and `QQ`, and prints `q: QQ = 1 / 0` beside it.

**Walk.**

    $B InfinityConstants.fss
    infinity = Infinity
    -infinity = -Infinity
    rc=0
    $B InfinityCopy.fss
    typedInf = Infinity
    untypedInf = Infinity
    localInf = Infinity
    rc=0
    $B InfinityWhichDivide.fss
    u is an RR64
    u = Infinity
    q = 1/0
    rc=0

**Compiled against the one library.** `Constants` is not one of the one library's fourteen components (`ProjectFortress/one_library_tests/OneLibraryComponents.test`), so it was compiled first, from `ProjectFortress/`: `FORTRESS_LIBRARY=one ../bin/fortress compile ../Library/Constants.fss`, exit 0, `Constants.jar` (1,637 bytes) in the worktree's `caches-one/bytecode_cache/`.

    FORTRESS_LIBRARY=one $B compile InfinityConstants.fss     rc=0
    FORTRESS_LIBRARY=one $B run InfinityConstants
    infinity = Infinity
    -infinity = -Infinity
    rc=0
    FORTRESS_LIBRARY=one $B compile InfinityCopy.fss          rc=0
    FORTRESS_LIBRARY=one $B run InfinityCopy
    typedInf = Infinity
    untypedInf = Infinity
    localInf = Infinity
    rc=0
    FORTRESS_LIBRARY=one $B compile InfinityWhichDivide.fss   rc=0
    FORTRESS_LIBRARY=one $B run InfinityWhichDivide
    u is an RR64
    u = Infinity
    q = 1/0
    rc=0

A first version of `InfinityWhichDivide` ran the `typecase` on `u` itself. Walk printed `u is an RR64` and `q = 1/0`; the compile refused it: `InfinityWhichDivide.fss:11:17-.../Library/FortressLibrary.fsi:345:27: The typecase clause, QQ, is unreachable.` So the checker types `u` as `RR64` statically. That refusal is R-1081's (a clause at a type that the selector's static type excludes), not a new gap. The version beside this report passes `u` through `Any`.

**Why.** The fold leaves the expression alone: `IntegerLiteralFoldingVisitor` returns no constant for `/` by a zero numeral (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:308`; its header comment, `:49-51`, lists "a division by zero" among the forms left as written). Both numerals then take `RR64`, and `RR64`'s `/` runs (`Library/FortressLibrary.fss:468-469`), bound to `simpleDoubleArith.doubleDiv`, Java's `a / b` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleDoubleArith.java:36-38`). Walk binds it at run time. The compiled path binds it through the generated `import java`. `u` is an `RR64` at run time on both paths, and the checker gives it `RR64` statically. A rational division by zero is not raised either: `ZZ`'s `/` makes `Ratio(1, 0)` (`Library/FortressLibrary.fss:1246-1250`), printed `1/0`.

**What the specification and P-173 ask.**

- `Specification/basic/operators/opr-overview.tex:164-168`: "For integer results, division by zero throws a DivisionByZero. For rational results, division by zero produces 1/0. For floating-point results, division by zero produces a NaN value according to the rules of IEEE 754." The `QQ` answer, `1/0`, is the text's. For the floating-point answer, the text's "NaN" and IEEE 754's rule, which gives +infinity for a nonzero dividend, disagree. That is R-863's open question (`CONTESTED`), which already names `Constants`.
- P-173: an expression of numerals alone folds "exactly before the checker into a signed constant". `1.0 / 0.0` has no exact value, so the fold has no constant to give, and F-339 records that it leaves a division by zero. The operands are then numerals at the parameters of the call's declaration. P-173 sends a numeral to the most specific declaration that takes it, and "a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`". So P-173 asks for `RR64`'s `/`, which is what both paths run. Its refusal covers a numeral out of its type's range, or one that rounds to an infinity (R-980). Here the infinity is the result of `RR64`'s `/` at run time, not a numeral, so no refusal applies. `DivisionByZero` is the text's answer for integer results only.

**Conclusion.** `infinity` is the `RR64` infinity (`Infinity`, and `-Infinity` negated) under walk and compiled against the one library, not a refusal and not a `DivisionByZero`. The fold did not change it. This is P-173's answer and IEEE 754's. The specification's sentence says NaN, which is R-863's open question. No new gap: no row added. The prelude path was not run.

## 2. F-369's binding of wildcards alone

F-369 (read with `facts-extract.sh 'F-369+'`) says that a binding of wildcards alone "emits nothing, so its right side never runs" compiled, "a defect with no row of its own". It also says that a compiled top-level variable is initialised at its first read (R-1011). `ledger-find:wildcard*` finds only R-143, an assignment target.

**Programs.** `WildcardBinding.fss` has three top-level tuple bindings, each over a function that prints: `(_, _) = f()`, `(a, _) = g()` with `a` read in `run`, and `(b, _) = h()` with `b` never read. `run` prints `run starts`, then `a`. `SingleWildcardBinding.fss` has `_ = w()`. `UnreadTopLevel.fss` has `x: ZZ32 = k()`, never read.

**Runs.**

    $B WildcardBinding.fss                                   (walk)
    f ran
    g ran
    h ran
    run starts
    a = 3
    rc=0
    FORTRESS_LIBRARY=one $B compile WildcardBinding.fss      rc=0
    FORTRESS_LIBRARY=one $B run WildcardBinding
    run starts
    g ran
    a = 3
    rc=0
    $B compile WildcardBinding.fss ; $B run WildcardBinding  (the prelude: the same three lines, rc=0)

    $B SingleWildcardBinding.fss                             (walk)
    w ran
    run ends
    FORTRESS_LIBRARY=one $B run SingleWildcardBinding        (after its compile, rc=0)
    run ends

    $B UnreadTopLevel.fss                                    (walk)
    k ran
    run ends
    FORTRESS_LIBRARY=one $B run UnreadTopLevel               (after its compile, rc=0)
    run ends
    $B run UnreadTopLevel                                    (the prelude, after its compile)
    run ends

The jars, listed with `unzip -l default_repository/caches-one/bytecode_cache/<P>.jar`:

- `WildcardBinding.jar` holds `WildcardBinding$tuple$a`, `$a`, `$tuple$b`, `$b` and the component's class. It holds no class for `(_, _) = f()`.
- `SingleWildcardBinding.jar` holds `SingleWildcardBinding$_`.
- `UnreadTopLevel.jar` holds `UnreadTopLevel$x`.

**Why.** Each top-level variable is a class whose `<clinit>` evaluates its initialiser and stores it in the class's static field (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7164-7197`, `generateVarDeclInnerClass`). The JVM runs `<clinit>` at the class's first use, a read of the variable. Nothing runs it at load, so the initialiser of a variable that nothing reads never runs: `x`, `_` and `(b, _)` above. A tuple binding of wildcards alone gets no class at all: `forTupleVarDeclPrePass` returns where `tupleVarDeclHolderClass` finds no name that is not a wildcard (`CodeGen.java:7229-7261`). So an eager initialisation of every top-level variable would still leave `(_, _) = f()` unevaluated.

**What the specification asks.**

- `basic/components/initialization.tex`, "Initialization Order for Components" (`:29-30`): "Finally, for a simple component without imports, initialize all top-level variables and singleton object fields."
- The grammar's `BindId ::= Id | _` (`Specification/appendices/grammars/concrete-syntax.tex:1254-1255`) makes `(_, _) = e` a top-level variable declaration (`basic/variables.tex`, "Top-Level Variable Declarations", `BindIdOrBindIdTuple = Expr`).
- `basic/expressions/blocks.tex:51-53` gives `_ = e` as one of two ways to evaluate `e` for its effect in a block.
- F-369's other citation, `variables.tex:165`, is inside a `\note{}` of the team.

So the text initialises every top-level variable, also one bound to a wildcard, and walk does.

**Conclusion.** Yes: the compiled path skips the right side of a top-level binding whose names are all wildcards, where walk runs it at load. This holds against the one library and the prelude. It is a gap of its own, filed as **R-1345**. The probe also measured a second gap: the initialiser of a top-level variable that nothing reads never runs compiled. That includes `_ = w()` and a tuple binding whose names go unread. It is filed as **R-1344**, beside R-1011, whose claim covers only an assignment seen late and whose notes have no room left for it (`ledger.py note 1011 ... --check`: "now the notes have 50 left"). F-369's title, "runs its right side once on both paths", holds compiled only where a name of the binding is read: otherwise the right side runs zero times.

Both rows are recorded by the third way of `tests-writing.md`, "How a defect is recorded", for now: a row with a probe program as its reproducer, since this brief edits no file of the original tree. Each needs the second way: the specification settles it, so a gated `XXX` run pair in `compiler_tests/`, whose run checks for the right side's output (as `run_out_contains=f ran`).

## 3. R-834's method half

R-834 (`CONTESTED`) claims that "the compiled export check asks a component's top-level function or method at its api declaration's own header". Its reproducer, `XXXExportOperatorHeader`, is a top-level operator. Its notes end "for a method, a probe and the team's 2012 code come first". F-294 cites "R-834's method half", read in the source. Climb batch 22c's judge ran a scratch probe of it on 2026-10-30 against the prelude (`explorations/compile-ladder/climb-batch-22c/RECORD.md:350`), which committed nothing.

**Programs.** `NarrowMethodExport.fsi` declares `trait A end`, `object B extends A end`, `trait T m(): A end` and `object K extends T end`. `NarrowMethodExport.fss` declares the same, with `m(): B = B` in `T`. `SameMethodExport.fsi` and `.fss` are the control, with `m(): A = B`. `NarrowMethodClient.fss` and `SameMethodClient.fss` import their apis, call `K.m()` and print, through a `typecase`, whether it answered `B`.

**Compiled against the one library.**

    FORTRESS_LIBRARY=one $B compile SameMethodExport.fss      rc=0
    FORTRESS_LIBRARY=one $B compile NarrowMethodExport.fss
    .../NarrowMethodExport.fss:2:11-28:
        The following declarations in API NarrowMethodExport are not matched
        by the declarations in component NarrowMethodExport.
        Unmatched declarations: {
            (TraitDecl T at .../NarrowMethodExport.fsi:7.1,
             due to different method m @ .../NarrowMethodExport.fsi:8:5-9:1)
        }
    File NarrowMethodExport.fss has 1 error.
    rc=255
    FORTRESS_LIBRARY=one $B compile SameMethodClient.fss      rc=0
    FORTRESS_LIBRARY=one $B run SameMethodClient
    K.m() answered B
    rc=0

**Walk.** `$B NarrowMethodClient.fss` and `$B SameMethodClient.fss` each print `K.m() answered B`, rc=0. Walk compares no component with its apis (R-841).

**What a compiled call would do if the check took the narrower method.** This is a simulation, in the worktree's `tmp/sim/`, not a run of a changed checker. The pair was renamed `SimNarrowMethod` and `SimNarrowClient`, all with `FORTRESS_LIBRARY=one`:

1. With the api's `m(): B`, `compile SimNarrowMethod.fss` exits 0, so the component's jar holds `T` at `m(): B`. `javap -cp SimNarrowMethod.jar 'SimNarrowMethod$T'` prints `public abstract SimNarrowMethod$B m();`.
2. With the api changed back to `m(): A`, `compile SimNarrowClient.fss` exits 0.
3. `run SimNarrowClient` exits 1: `Caused by: java.lang.NoSuchMethodError: 'SimNarrowMethod$A SimNarrowMethod$K.m()'`, `at SimNarrowClient.run(.../SimNarrowClient.fss:7)`.

So a compiled call through the api names the api's descriptor for a method, as R-827's probe showed for a top-level operator. A check that took the narrower method would need a bridge at the api's descriptor too.

**The team's 2012 code.** At `a874948ac`, `equalMember` compares a member's header by `equalFnHeaders(headerL, headerR, false)`, whose last test is `equalOptTypes(retTyL, retTyR)` (`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`, `:790-803` and `:598-609`). The team's check also asked the same return type of a method. Today's code is the same: `equalListMembers` (`ExportChecker.scala:895-927` at 690f0eaa69) calls `equalMember` (`:1009-1021`), which calls `equalFnHeaders` (`:683-697`). The top-level half is `existsMatching` (`:431-437`).

**What the specification asks.** `basic/components/source-code.tex`, "Export Statements": a trait or object declaration is satisfied by one that holds, "for each field declaration and non-abstract method declaration in the exported declaration, a satisfying declaration (or a set of declarations)" (`:392-407`), and "A method declaration is satisfied by a set of method declarations the union of whose parameter types is the parameter type of the exported declaration, and each of whose return types is a subtype of the return type of the exported declaration" (`:432-437`). The top-level half answers to `:356-361`. Appendix I's Effect already names the method half, citing row 834 (`Specification/appendices/changes.tex:4853-4860`).

**Conclusion: a row of its own should hold it.** The method half reproduces at 690f0eaa69 against the one library, as the judge's probe showed against the prelude. It is a second gap inside R-834:

- **Its own sentence.** It departs from `source-code.tex:432-437`, not `:356-361`.
- **Its own code.** It is `equalListMembers` and `equalMember`, not `existsMatching`. A repair of either leaves the other.
- **Its own message.** It gives 'different method m', not 'does not define all declarations'.
- **No reproducer in R-834.** R-834's reproducer is the operator only.
- **No room in R-834.** R-834 stands at 1,186 of its 1,200 characters, its notes at 697 of 700, so it cannot take the method half's evidence without losing its own.
- **The ledger's rule.** A new gap gets a new row "even when it is in the same code as another row's gap" (`records.md`). The export check's other departures are each a row of their own (R-769, R-835, R-836).

What the two halves share is the open question, review-queue item 291's ("May a component's function or method answer a narrower return type ...", landed as the check is built), and the shape of a repair, a bridge at the api's descriptor. The new row cites R-834, and both stay `CONTESTED` under that question.

**The split, handed over, not applied.** `r834-split/kept.row` is R-834 narrowed to a top-level function or operator: "methods `:413-418`" and "for a method, a probe and the team's 2012 code come first" come out, and "A method's narrower return type is its own row." goes in. `r834-split/new.row` is the method half: `CONTESTED`, `design limit (checker)`, with `NarrowMethodExport.fss` as its reproducer. `python3 explorations/coordinator/tools/ledger.py split 834 r834-split/kept.row r834-split/new.row --dry-run`, run on `main` at `7783d34f4e`, numbered the new row R-1346, in "3. Traits, objects and components". It listed 276 citing lines and printed no template error. Of these citations, four describe the tree as it is and mean the method half, so they move to the new row:

- `Specification/appendices/changes.tex:4859`, the Effect's method sentence;
- `docs/specification/revival/spec-changes.html:2616`, its rendering;
- `explorations/coordinator/FACTS.md:66`, F-63, `Condition.map`, a method;
- `explorations/coordinator/FACTS.md:126`, F-294, "R-834's method half".

Every other citation keeps R-834. These include `changes.tex:4938` and F-287 (top-level), the ledger's R-769, R-835 and R-836 (top-level siblings), PLAN, the briefs, BOOT, the review queue's item 291, and the reports. The split is not applied because it writes FACTS and `Specification/appendices/changes.tex`, which this brief leaves to the coordinator. Its line numbers move with `main` and with this report's own citations, so run the dry-run again before `--repoint`.

## Defects

- **R-1345**: compiled, a top-level tuple binding of wildcards alone never runs its right side (section 2). Added to the ledger, `NEGATIVE-VERIFIED`, its reproducer `WildcardBinding.fss` here. It needs a gated `XXX` run pair, the second way of "How a defect is recorded".
- **R-1344**: compiled, a top-level variable that nothing reads never runs its initialiser, `_ = w()` and an unread tuple binding included (section 2). Added, `NEGATIVE-VERIFIED`, its reproducer `UnreadTopLevel.fss`. It needs the same.
- **R-834's method half**: reproduced (section 3). It is to be its own row by the split handed over, numbered R-1346 at the dry-run, `CONTESTED`. It is the third way: a test that asserts today's refusal, in the form of `XXXExportOperatorHeader` with `compile_err_contains=different method m`, and the row.
- No gap for `infinity` (section 1). R-863 holds the NaN question.

## Decisions

1. **R-834: a row of its own, not R-834 as it stands.** The alternative is to keep R-834 for both halves, as its claim, review item 291 and Appendix I's Effect read it. The evidence for the choice is section 3's conclusion. No decision of the curator settles a row's shape; I acted on `records.md`'s rule, one gap a row.
2. **The split is handed over, not applied.** The alternative is to run `ledger.py split` now. Applied, it rewrites F-63's and F-294's citations in FACTS and the Effect's sentence in `Specification/appendices/changes.tex`. The brief has me hand facts over and commit only the report, its programs and ledger rows, and the batch planner works in the same checkout.
3. **The unread variable is a new row, R-1344, not a note on R-1011.** The cause is the same, the observable is different (a side effect lost, not seen late), and R-1011's notes have 50 characters left. The rule is "a new gap gets a new row, even when it is in the same code".
4. **R-1345 is apart from R-1344.** Its code is different (no class is emitted), and a repair of R-1344 by eager initialisation would not reach it.
5. **No ledger note for `infinity`.** R-863's claim already states both paths' `Infinity` and names `Constants`. The probe shows that the claim holds after the fold, and R-863 has 102 characters left. The fact goes to FACTS below instead.

## For FACTS

1. **`Constants`' `infinity`, `1.0 / 0.0`, is the `RR64` infinity under walk and compiled against the one library.**
   - Why: the numerals' fold leaves a division by zero (`IntegerLiteralFoldingVisitor.java:308`), and both numerals take `RR64`, whose `/` divides by Java's `/`. An untyped `1.0 / 0.0` is an `RR64` at run time on both paths and statically to the checker. `q: QQ = 1 / 0` is `1/0`.
   - Limits: the prelude path was not run. Whether a floating-point division by zero is NaN, as the specification's sentence says, or IEEE 754's infinity is R-863's open question.
   - The choice a later worker would get wrong: expecting the fold, P-173 or the checker to refuse `1.0 / 0.0`, or `/` to raise `DivisionByZero` on it. Only integer results raise.
   - Evidence: the runs of section 1 at 690f0eaa69, its programs beside this report. No test gates it beyond R-863's `tests/realArith.fss`.
   - Detail: section 1.
2. **Compiled, a top-level variable's initialiser runs at its first read, and only then: a variable that nothing reads never runs it, and a tuple binding of wildcards alone has no class and never runs its right side.**
   - This corrects F-369's title, "runs its right side once on both paths", which holds compiled only where a name is read. It also corrects F-369's "a defect with no row of its own", now R-1345. F-369's "its open defect: R-1011" gains R-1344.
   - Limits: seen at the top level only, against the one library and the prelude. `_ = w()` was run against the one library only.
   - The choice a later worker would get wrong: relying on a compiled top-level `_ = e` or `(_, _) = e`, or on an unread variable, for an effect.
   - Defects: R-1344, R-1345. Evidence: section 2's runs and jar listings at 690f0eaa69.
   - Detail: section 2.
3. **The compiled export check refuses a non-abstract method of an api's trait whose component declaration answers a strict subtype, 'different method m', and the team's 2012 check asked the same.** A client compiled at the api's header dies with `NoSuchMethodError` on a component compiled at the narrower one, so relaxing the check alone is no repair.
   - This updates F-294's "R-834's method half ... Read in the source": it is now run. Its citation moves to the split's new row, R-1346 at the dry-run.
   - Limits: the client's death is a simulation (section 3), not a run of a changed checker. Only a trait's method was run, not an object's own.
   - Defect: R-834, to be split.
   - Evidence: section 3's runs at 690f0eaa69 and `git show a874948ac:...ExportChecker.scala`.
   - Detail: section 3.

## Commands

- `unzip -l default_repository/caches-one/bytecode_cache/<P>.jar` lists the classes that a compiled component emitted. A top-level variable is a class `<P>$<name>`, and a tuple binding's right side `<P>$tuple$<first name>`.
- To see what a compiled client does where a component answers another return type than the api's: compile the component against the api at the component's header, change the api back, compile the client, run it (section 3, steps 1 to 3). Use other component names, so that the probe's own jars stay apart.
- `python3 explorations/coordinator/tools/ledger.py note N TEXT --check` before planning a note: it showed R-1011, R-834 and R-863 full.

## Rules for the skills

- `typed` is a keyword (`ProjectFortress/src/com/sun/fortress/parser/Keyword.rats:46`). A top-level `typed: RR64 = ...` is refused, 'Syntax Error' at the name's end (the first `InfinityCopy`).
- A compiled top-level variable whose initialiser has an effect must be read for the effect to happen (R-1344). A binding of wildcards alone never runs (R-1345). Put such an effect in `run`.

## Questions for the curator

None new. R-834's question, whether the text or the check changes, is review-queue item 291's, open as before. The split changes only where the method half is recorded.
