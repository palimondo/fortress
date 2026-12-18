<!-- The probe into how the compiled checker resolves and checks a getter or setter apart from a dotted method: the places, their history, the ledger rows, a draft consolidation rung, and the verdict on climb batch 42's rung Q, at main 1d31b8481a. -->
# Probe: getters, setters and dotted methods in the compiled checker

## Short answer

Yes. The checker finds a getter, a setter and a dotted method by one lookup (`findMethodsInTraitHierarchy`, `scala_src/typechecker/impls/Common.scala:46-53`). After the lookup, the three part ways. A dotted call goes through the call machinery: it tests applicability, keeps the most specific candidate, refuses a tie, filters by `where` clause, checks a type assumption, and writes the chosen arrow into the tree. A getter read and a setter assignment go through `getGetterType` and `getSetterType` (`Common.scala:56-84`). These test nothing for applicability and take the least candidate by `min` over the subtyping of their self types. Among candidates that no subtyping relates, they take the first in their list. They record no choice. The overloading check of a type's members does not judge getters and setters at all (`OverloadingChecker.scala:209-211`). The code generator then picks the owner of a getter or setter call again, because the call carries no arrow (`compiler/codegen/CodeGen.java:8788-8815`, `:9027-9050`, `:9119-9156`).

No rule of the language needs the separate path. The specification makes a field access a call of a getter and an assignment to a field a call of its setter, both dotted methods (`Specification/basic/expressions/field-access.tex:24-27`; `Specification/basic/traits.tex:547-575`; `Specification/basic/overloading.tex:232-234`). The rules that do apply to getters alone are about syntax and declarations, and they stay:

- a getter is called by the field syntax only, a setter by assignment only;
- getters and setters are not overloaded;
- their names do not overlap method names;
- a setter's parameter type is its getter's type.

The separate path is a leftover. It began in 2009 as a placeholder that took the first getter found. In 2011 it was patched for an overriding getter. It never went through the call machinery.

Four runs show differences in results: the read through two bounds (R-1113), the setter through two bounds (R-1113's setter half, run here for the first time), the Meet Rule over inherited getters and setters (R-1073, with a setter half that no row holds), and the code generator's second choice (R-1073's run). One probe shows the two paths agreeing where the bounds are related.

One path can serve all three: one candidate function filtered by kind, one judgement, one recorded arrow, and the overloading check over all dotted members, each kind as its own set. The draft rung is below.

Rung Q's getter half should go. The consolidation rung closes R-1113 and also closes what Q leaves open. Built as Q words it, the getter half would refuse a valid setter assignment. Q's other half, R-1491, stands.

## The programs and their runs

All programs are in this folder. Each ran on main `1d31b8481a` after `ant compileAll` and the library order, in a call set up by the `fortress-repo` skill, from this folder: `../../../../../bin/fortress compile P.fss`, then `../../../../../bin/fortress run P` where it compiled. They compile against the compiler's prelude. Walk ran one program, `../../../../../bin/fortress P.fss`.

**`GmCallTwoBounds.fss`**: the same calls through `T extends { A, B }` and `{ B, A }`. `A` declares `v` at `Dog` and `m`, `s` over `Dog`; `B` declares them at `Animal`. Each pair of lines is once a getter read or a setter assignment and once a dotted call.

    GmCallTwoBounds.fss:23:54-56:   Right-hand side has type Animal, but declared type is Dog.
    GmCallTwoBounds.fss:24:54-57:   Ambiguous method invocation T.m: ... none is more specific than every other: ()->Dog; ()->Animal.
    GmCallTwoBounds.fss:25:54-57:   (the same, for { B, A })
    GmCallTwoBounds.fss:28:66:      Could not assign an expression of type Animal to field T.v of type Dog.
    File GmCallTwoBounds.fss has 4 errors.

The verdict for each pair:

| Lines | Getter or setter | Dotted method | Rule |
|---|---|---|---|
| 22-25, read `x.v` / `x.m()` | `{A,B}` accepted at `Dog`, `{B,A}` typed `Animal` | refused, ambiguous, in both orders | static error (P-181; `SETTLED.md`, R-1113) |
| 28-31, write an `Animal`: `x.v := an` / `x.s(an)` | `{A,B}` refused, `{B,A}` accepted | accepted in both orders | only `B`'s declaration applies: valid |
| 34-37, write a `Dog`: `x.v := Dog` / `x.s(Dog)` | accepted in both orders | accepted in both orders | neither is more specific (`overloading.tex:364-367`): a static error by P-181. Both paths agree, and both are wrong (draft row DR-2) |

**`GmCallSubBound.fss`**: the same reads through `T extends { A, Sub }` and `{ Sub, A }`, where `Sub extends A` declares `v` and `m` again at `Dog`. This is the control: the two paths agree where the receivers are related.

    exit 0   (all four reads compile, at Dog)

**`GmMeetInherited.fss`**: the Meet Rule over what a trait inherits. `BothG extends { A, B }` inherits getters `v` at `Dog` and `Animal` and setters over `Dog` and `Animal`, and declares none at their meet. `BothM extends { Ma, Mb }` inherits the same shapes as methods `m` and `s`.

    GmMeetInherited.fss:19:3-10: / :23:3-13:
        Invalid overloading of m in trait BothM:
         Ma->Dog @ GmMeetInherited.fss:19:3-10
     and Mb->Animal @ GmMeetInherited.fss:23:3-13
        Invalid overloading of s in trait BothM:
         (Ma, Dog)->() @ ... and (Mb, Animal)->() @ ...
    File GmMeetInherited.fss has 2 errors.

`BothG` is accepted. The getter half is R-1073. No row holds the setter half (DR-1).

**`GmComprisesSelf.fss`**: a member of the one listed type, read on `self` in `trait Q comprises { R }`, once as a getter and once as a method. This is the control of the shared lookup.

    GmComprisesSelf.fss:6:17-22:  (Q & {R}) has no getter called d
    GmComprisesSelf.fss:7:16-23:  No such method (Q & {R}).mm.

Both are refused. The two kinds share the lookup, so R-1071 covers the method too (see "Ledger rows").

**`GmBinderGetterRun.fss`**: a getter read on a `typecase` binder of type `Shape & Marked`, for an object that inherits both `side` bodies. The program is invalid by the Meet Rule, and the checker accepts it (R-1073). The method form is refused by the checker, as `GmMeetInherited` shows, so only the getter form reaches a run.

    compiled:  binder 7             (Marked's body)
    walk:      binder shape side    (Shape's body)

**The review's `ChkGetterBoundsRunAB.fss` and `ChkGetterBoundsRunBA.fss`** (`explorations/reviews/jvm-name-collisions-2026-12-17/probes/`), run again from their folder:

    ChkGetterBoundsRunAB: compile exit 0; run: tag(x.v) instantiates S at Dog
    ChkGetterBoundsRunBA: compile exit 0; run: tag(x.v) instantiates S at Animal

The two files differ only in the bound's order, at line 27.

## Where getters and setters take a path of their own

Cited at `1d31b8481a`. "Differs" means a run above gives a different result for the same call written as a dotted method.

1. **Lookup.** Shared: `findMethodsInTraitHierarchy` and `traitTypesCallable` (`Common.scala:46-53`, `:90`). Each path then filters by class: the getter path keeps `FieldGetterMethod`s (`Common.scala:62-66`), the setter path `FieldSetterMethod`s (`:76-80`), and the method path drops both (`noGetterSetter`, `impls/Functionals.scala:1986-1991`). **Same result** (`GmComprisesSelf`).
2. **Judging what applies.** The method path checks each candidate against the argument (`typedApplicationOfArg`, `Functionals.scala:856`, called at `:2189`). It also drops a candidate whose `where` clause the receiver breaks (`unmetWhere`, `:2012-2061`) and instantiates written static arguments (`:2063-2068`). The getter path has no argument and no `where` filter. The setter path picks its setter before it looks at the right-hand side, then checks the right-hand side against that setter's domain (`impls/Operators.scala:497-511`). **Differs** (`GmCallTwoBounds` 28-31).
3. **Choosing the most specific, and refusing a tie.** The method path uses `moreSpecificCandidate` over the receiver and the domain (`useful/STypesUtil.scala:1295-1333`) and refuses a tie with `signalAmbiguity` (`Functionals.scala:1477-1500`). The getter and setter path uses `min(Ordering.fromLessThan(smaller))`, with `smaller` the subtyping of self types (`Common.scala:56-57`, `:69`, `:82`). That is a fold, so of incomparable candidates the first wins, and no tie is ever refused. **Differs** (`GmCallTwoBounds` 22-25; `ChkGetterBoundsRun*`). **Same** where the receivers are related (`GmCallSubBound`).
4. **A type assumption at the receiver.** The method path checks `isAbstractMethod(bestFnl)` (`Functionals.scala:2196-2200`); the getter path has its own `abstractGetter` (`impls/Misc.scala:382-385`, `:1087`). These are one rule written twice. Same result by reading; no run shows a difference. The setter path has no such check (by reading, not run).
5. **Recording the choice.** A dotted call keeps `Some(bestArrow)` and its schema (`Functionals.scala:2211-2218`). A read keeps only its type in `SFieldRef` (`Misc.scala:386`), and an assignment only its domain (`Operators.scala:503`). The node has no place for an arrow (`ProjectFortress/astgen/Fortress.ast:799`, against `MethodInvocation` at `:977-981`). The desugarer turns both into a `MethodInvocation` without an arrow (`compiler/desugarer/DesugaringVisitor.java:395-415`, `:494-496`).
6. **The code generator decides again.** For a call without an arrow it does three things:
   - it takes the domain from the argument (`CodeGen.java:8788-8792`);
   - it picks the owner among an intersection's conjuncts by `takesArgumentOf`, keeping "the first" of unrelated owners (`intersectionMethodOwner`, `:9119-9156`; its comment names the getter);
   - for a setter, it derives the parameter type again from the receiver's bounds, and gives up where they differ (`setterParamType`, `:9027-9050`).

   For a dotted call, the arrow's `MethodInfo` names the declaring trait. **Differs** (`GmBinderGetterRun`). Only a program that the Meet Rule refuses (item 7) shows it.
7. **The overloading check of a type's members (overloading, exclusion, the Meet Rule).** `checkProvider` collects the dotted members (`OverloadingChecker.scala:646-648`), but `toMethodArrows` keeps declared methods only (`:209-211`). So getters and setters never reach `checkMethodOverloading`. **Differs** (`GmMeetInherited`).
8. **The Return Type Rule for a redeclared member.** This check is shared (`checkOverridingReturnType`, `:1046-1077`), but getters have their own arrow builder, `getterArrow` (`:252-262`), beside the methods' `declaredReceiverArrow` (`:268-275`). The two read the receiver alike. **Same result:** the checker refuses both forms (R-1305). Not run again.
9. **The override check.** Shared (`checkOverridesSomething`, `:1087-1110`). `getterArrow` serves only its message. Same, by reading.
10. **Setter against getter.** `checkSetters` (`:561-576`) is a rule for getters and setters alone. No method has an analogue. It stays.
11. **Declarations in one body.** The disambiguator refuses overloaded getters or setters, and a getter or setter beside a method (`scala_src/disambiguator/ExprDisambiguator.scala:959-993`). Both are rules (`traits.tex:555`, `:573`). The check misses a type's supertraits (R-1494, R-1513; batch 42's rung G).
12. **The index.** `TraitIndex` holds getters and setters in maps keyed by name, keeping the first (`scala_src/typechecker/IndexBuilder.scala:479-490`). Dotted methods are a relation beside them. Every consumer merges the three again (`STypesUtil.scala:1728-1729`, `:2131-2132`, `:2204-2205`; `CodeGen.java:1946-1951`). The one-per-name map is right under item 11's rule. The split collections are what invite each consumer to treat the kinds apart.
13. **The export check.** An api's field is met by a getter, and by a setter where the field is settable (`scala_src/typechecker/ExportChecker.scala:954-1025`). That is a rule about fields (`source-code.tex`, "Export Statements"). Getter and method headers are compared alike (`equalFnHeaders`). Same.
14. **The abstract-method check.** Getters have their own arm (`scala_src/typechecker/AbstractMethodChecker.scala:264-268`), with the same rule. Same.
15. **Syntax.** A getter called as a function is refused (`Functionals.scala:2264-2269`). `x.g()` on a getter finds no method (`noGetterSetter`). Both are rules (`traits.tex:556-561`, `:574-578`). Walk's departure from the second is R-1360.

## Why each separate path exists

The history is read with `git log a874948ac --follow` on each file, and `git show` of the named commits.

- **Getter and setter resolution (items 2, 3, 5).** In `20300de377` (2009-07-13, "[Type Checker] Implemented the cases for MethodInvocation and FieldRefs"), the read was a placeholder: `isGetter` answered `None`, and the read took `getters.toList.firstOption`, under the comment "We can just assume there is a getter for every field". A later version took `headOption`, with "TODO: Figure out what the type should be if there are overridden getters". `b201ee359d` (2011-11-09, "Converted getter type mismatch error (bug #32) into unimplemented getter error") replaced the TODO with `min` over self types. That fixed the override case and left the order deciding among incomparable getters. **A leftover.** No rule needs it, and the method path's machinery came later and never took the reads over.
- **The overloading check skips getters (item 7).** `dca1023506` (2009-10-27, "Implemented overloading checking of inherited dotted methods and functional methods") built the dotted arrows from declared methods. The filter is in the team's last commit (`git show a874948ac:.../OverloadingChecker.scala`, line 146). By its message, getters were outside what the commit set out to check. **A leftover:** the Meet Rule binds every dotted method declaration (`overloading.tex:411-429`).
- **`getterArrow` (item 8).** This is the revival's own (`51d6c49eb8`, 2026-11-20, the redeclared getter's return type). It added a getter arm to a shared check rather than letting the shared arrow builder read getters. **A leftover of the split**, kept by the revival.
- **The code generator's second choice (item 6).** The desugarer's own comment says calls "introduced during getter desugaring" have no arrow: "Fix? Or live with it?" (`CodeGen.java:8788-8790`). The owner rules came later, the revival's among them. **A leftover:** item 5 lost the choice.
- **Items 10, 11, 13 and 15** are rules of the language.

## Ledger rows

| Difference | Row |
|---|---|
| Read through two bounds, order decides (items 2, 3) | R-1113 (getter). Its notes say "The setter half is not run"; `GmCallTwoBounds` lines 28-29 now run it: `x.v := an` is refused for `{ A, B }` and accepted for `{ B, A }`. A note for R-1113. |
| Meet Rule skips inherited getters (item 7) | R-1073. Its reproducer cell says `none`; `GmMeetInherited.fss` reproduces it. |
| Meet Rule skips inherited setters (item 7) | no row: DR-1 |
| Code generator picks the first owner (item 6) | R-1073's notes (the `typecase` run), and `GmBinderGetterRun.fss` |
| Getter beside a method across supertraits | R-1494, R-1513 (rung G) |
| Shared lookup, `self` in a `comprises` trait | R-1071 names the getter. `GmComprisesSelf` shows that the method is refused too, 'No such method (Q & {R}).mm.' A note for R-1071, since the fix is in the shared lookup. |
| The dotted path's own tie through two bounds, the setter's with it | no row: DR-2 |

**DR-1**, section 5, "Overloading on the compiled path: checker and dispatch":

`| ? | the compiled checker accepts a trait that inherits two setters of one name from sibling traits, `setter v(d: Dog)` in `A` and `setter v(a: Animal)` in `B`, with none at their meet, where it refuses two dotted methods `s` so inherited, 'Invalid overloading of s in trait BothM' | NEGATIVE-VERIFIED | implementation gap (checker) | `advanced/overloading.tex`, "Meet Rule" | explorations/compile-ladder/plan-42/probes/getter-method-checking/GmMeetInherited.fss | the probe of getter and method checking | siblings: R-1073. `trait BothG extends { A, B } end` compiles; `BothM extends { Ma, Mb }` over `s(d: Dog)` and `s(a: Animal)` is refused. A setter is a dotted method (`basic/traits.tex`, "Method Declarations"). Cause, at 1d31b8481a: `toMethodArrows` keeps declared methods only (`scala_src/typechecker/OverloadingChecker.scala:209-211`). |`

**DR-2**, section 5:

`| ? | the compiled checker accepts a dotted call through a type parameter of two bounds whose declarations differ in parameter type and have unrelated receivers: `x.s(Dog)` for `s(d: Dog)` in `A`, `s(a: Animal)` in `B`, `T extends { A, B }` or `{ B, A }`; neither is more specific, so the call has no statically most applicable declaration | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Overloading Resolution" | explorations/compile-ladder/plan-42/probes/getter-method-checking/GmCallTwoBounds.fss | the probe of getter and method checking | siblings: R-1113. A dotted declaration is more specific only where its receiver and its parameter types both lie strictly below (`basic/overloading.tex:364-367`); the call is then a static error, as the same pair at equal parameter types, `x.m()`, already is. The setter assignment `x.v := Dog` is accepted too. Lines 36-37 and 34-35. The cause is not traced. |`

The heading of `overloading.tex:364-367` is "Overloading Resolution" (`:291`).

## One path for getters, setters and dotted methods: the draft rung

**C. One dotted-member path in the checker: a getter read and a setter assignment checked as the dotted calls that they are, the Meet Rule over every dotted member, and the choice recorded for the code generator (R-1113, R-1073, DR-1).**

**What it changes:**

1. **Resolution, one function** (`impls/Functionals.scala`, `impls/Common.scala`, `impls/Misc.scala`, `impls/Operators.scala`).
   - `getCandidatesForMethod` takes the kind of member it gathers: dotted methods for `x.m(a)`, getters for a read `x.v`, setters for an assignment `x.v := e`. Its `noGetterSetter` filter (`:1986-1991`) becomes that kind filter.
   - The `SFieldRef` read (`Misc.scala:374-390`) checks as `checkMethodInvocation` does (`:2172-2219`), with the argument `()`. The assignment to a field (`Operators.scala:497-511`) does the same, with the right-hand side as the argument.
   - So both gain the call's applicability, `where` filter, tie refusal and assumption check. `signalAmbiguity`'s kind names the read or the assignment ("Ambiguous getter read T.v"). Where no candidate exists, the words 'has no getter called' and 'has no setter called' stay, because six `.test` files pin them.
   - `getGetterType`, `getSetterType`, `smaller` and `abstractGetter` go.
2. **The overloading check of a type's members** (`OverloadingChecker.scala`).
   - `toMethodArrows` also takes a `FieldGetterOrSetterMethod`, read as a dotted method: its receiver, and the setter's one parameter.
   - `checkProvider` checks getters, setters and methods of a name each as its own set. Item 11's rule keeps the kinds apart by name, and rung G extends that rule across supertraits.
   - `getterArrow` folds into `declaredReceiverArrow`, which already reads the receiver as a getter's is read (`:264-275`).
3. **The choice recorded.**
   - `FieldRef` gains `Option<Type> overloadingType = Option.<Type>none()` (`Fortress.ast:799`), as `MethodInvocation` has one. The checker fills it.
   - `DesugaringVisitor` copies it into the `MethodInvocation` that it makes (`:395-415`, `:494-496`).
   - The code generator then reads a getter or setter call's arrow as it reads a method's. The no-arrow branches stay only for other calls without an arrow; the rung lists any that still reach them.
   - Eight Scala patterns `SFieldRef(_, _, _)` take the new field.

   Part 3 can be split off. Once parts 1 and 2 hold, the code generator's owner pick agrees with the checker's choice on every program that checks. The checker refuses ties, and of related owners `intersectionMethodOwner` keeps the one below the others. That is by reading, not run. Part 3 removes the second decision, which P-198 asks of a structure. It does not change behaviour.

**Rows it closes:** R-1113 (both halves) and R-1073, as the gather's tests prove. DR-1 too, if added. It does not close DR-2: after the rung, `x.v := Dog` follows the dotted path's verdict, the same as `x.s(Dog)`, and DR-2 fixes both at once.

**What it risks:**

- **The checker's speed.** Every getter read moves from one lookup and a `min` onto the call machinery, and the library reads getters everywhere. The rung times the count stage before and after (`compiler.md`, "The checker's time", steps 1-6). Its second pass looks first at a read with a single candidate and no static parameters.
- **New refusals in the one library.** The Meet Rule now sees inherited getters and setters. R-1095 and R-1229 name library getters inherited along two lines in components that no stage checks. A new refusal in `FortressLibrary` shows in the count and is a reserved point.
- **Numerals and expected types at a setter.** Today the right-hand side is checked against the chosen setter's domain. On the call path it is checked against each candidate's domain. With one setter the two agree, and the tracks' `var` field tests cover it.
- **Overlaps.** Rung Q (`Common.scala`, `Misc.scala`, `Operators.scala`; `Functionals.scala` for R-1491's inference). Rung D (`OverloadingChecker.scala`). Rung G (the kinds by name). Part 3 also touches `Fortress.ast`, so `MethodSizeJUTest` and the generated `Walker` are in play.

**How its behaviour is proved:**

- **Where the two paths agree today:**
  - the whole tracks (`ant testQuick`, `ant testOneLibrary`) and step 7's list;
  - `GmCallSubBound` as a passing compiled test;
  - the count and distance stages, unchanged apart from the new Meet Rule refusals, each by place;
  - an audit in an instrumented copy, never in the tree, over one count-stage run: for each getter read and setter assignment, compute the old `min` choice beside the new one, and report the count of reads and of differences. Every difference must be a refused tie.
- **Where they differ:** `XXX` tests first, failing on the base, made from `GmCallTwoBounds` and `GmMeetInherited`:
  - the reads refused in both orders;
  - `x.v := an` accepted in both orders;
  - `BothG` refused as `BothM` is;
  - `GmBinderGetterRun` refused by the checker.
- **The checker's time:** the base and change seconds, the diff of their tables, the comparison of their `run.txt` files, and the second pass (P-148).

## Rung Q's getter half: go

- **Q would keep two paths.** Its getter half turns the getter path's `min` into a tie refusal (Q, "Files": `getGetterType`, `getSetterType`, `smaller`). P-198 calls a shortcut of that kind technical debt, and the curator's own words ask for one phase that does the checking once.
- **Q's way would refuse a valid assignment.** Fork X20 words the setter rule as "two that apply". The setter path judges no applicability, so a tie check inside it refuses `x.v := an` in both orders. Only `B`'s setter applies there, and the dotted form `x.s(an)` compiles (`GmCallTwoBounds` 28-31). Doing it right needs the call machinery, which is the consolidation.
- **Q would leave R-1073 open.** It does not touch the Meet Rule or the code generator's second choice. The consolidation closes all three, and R-1113 with them.
- **Q's other half stands:** R-1491, the inference of an overloaded function value. It shares no getter code. Q's test rename, `XXXTwoBoundsMemberAmbiguousChecker`, moves to the consolidation rung, which owns R-1113's test.

## The ways, weighed

| Way | P-181 | P-148 | P-193 | P-198 |
|---|---|---|---|---|
| W0, today | **ruled out**: the order decides a read and a setter | n/a | n/a | — |
| W1, Q's tie check inside the getter path | holds for reads; for setters, refuses valid calls unless it also judges applicability | small cost | untouched | against: two paths kept |
| W2, type the tie by the meet of the getters' types | **ruled out**: P-60's exception is for `comprises` alone (`SETTLED.md`) | — | untouched | — |
| W3, the consolidation, parts 1 and 2 | holds | to be timed; the risk named above | untouched: no store or layout changes | holds |
| W4, W3 with part 3 | holds | the AST grows by a field | untouched: the arrow chooses an interface, not a layout | holds: one decision |
| W5, desugar getters to methods before the checker | holds | unknown | untouched | holds in aim, but larger: the field-syntax rules (item 15) lose their marker, the field-renaming desugaring moves ahead of the checker, and P-12's walk runs the phase list too |

W3 with part 3 (W4) is the draft rung. W5 is the curator's "phase that unifies". It is larger than W4 and buys nothing that W4 does not, because the separate path lives inside the checker, not in the phase order.

## Findings that would change a decision of the curator's

1. **Batch 42's rung Q.** Its getter half is replaced by rung C above, and Q keeps R-1491 alone. This changes the batch's composition (CLIMB-BATCH-42.md: the manifest at `:431-455` and the section at `:1159`). Rung C overlaps D and G by file. It runs after them in the batch's order, or in the next batch.
2. **Q as worded would refuse a valid program** (`GmCallTwoBounds` 28-31). This bears on fork X20's default, "a getter or setter read through a type whose bounds give two that apply": the setter half is only right on the call path.
3. **DR-2.** The dotted path has its own tie through two bounds where parameter types differ, and P-181 makes it a static error. No rung of batch 42 holds it.

## Defects

- R-1113: its setter half is now run (`GmCallTwoBounds` 28-29). The row is unchanged.
- R-1073: reproduced at `1d31b8481a` (`GmMeetInherited`, `GmBinderGetterRun`). Its reproducer cell can name `GmMeetInherited.fss`.
- DR-1 and DR-2, as drafted above, each run here.
- R-1071 reaches the method too (`GmComprisesSelf`).
- The setter path has no type-assumption check (item 4). No run shows it.

## Decisions

- **DR-1 as its own row, not folded into R-1073.** The ledger takes a new gap as a new row, even in the same code (`fortress-repo`, `records.md`). R-1113 holds a getter and a setter together, but it was written so. The other choice is a rewrite of R-1073's claim to "two getters, or two setters".
- **No patch prototyped.** The brief allowed one in a scratch worktree. The quota did not, and the design rests on reading the two paths. Its timing and its audit are the rung's.
- **R-1113's own run probes run in place** (the review's folder), not copied here.

## For FACTS

- **The compiled checker resolves a getter read and a setter assignment apart from a dotted call, after one shared lookup.**
  - It does so by `min` over self types with no applicability, no tie refusal and no recorded arrow (`Common.scala:56-84`).
  - The overloading check of a type's members skips getters and setters (`OverloadingChecker.scala:209-211`).
  - The code generator chooses a getter's owner again (`CodeGen.java:9119-9156`).
  - Limits: compiled path, the compiler's prelude. Walk was run only on `GmBinderGetterRun`. The type-assumption arm (item 4) is by reading.
  - What a later worker would get wrong: fixing a getter defect inside `getGetterType` keeps the second path. The call path already holds every rule.
  - Defects: R-1113, R-1073, DR-1, DR-2.
  - Evidence: `GmCallTwoBounds.fss`, `GmMeetInherited.fss`, `GmBinderGetterRun.fss`, `GmCallSubBound.fss`, `GmComprisesSelf.fss` at `1d31b8481a`; this report, "Where getters and setters take a path of their own".

## Commands

- The probes compile from this folder with `../../../../../bin/fortress compile P.fss`.
- At the start, main's build was older than its sources. `ant compileAll` recompiled 1651 Java files, and the caches started empty: 'Caches .../default_repository/caches started again, empty'. The library order then ran (five exits 0, five jars).

## Rules for the skills

None.

## Questions for the curator

None of the language. The rules settle every verdict here. The batch's composition (finding 1) is the coordinator's to put to him.

## The patch, finished

`PROTOTYPE.md` beside this file holds the prototype of the draft rung, built in four rounds. Its last section, "The finish", says what now passes: the rung's six compiled tests and three walk tests, seen failing on the base where they test a fix, and the whole tracks on the patch, `ant testFast` and `ant testSystem`, with no failure. Left for the rung: the demo driver, the gather's rows and the skill's sentences. To resume: apply `prototype.patch` to a worktree seeded at `059a990bb5`, then build and run the library order.
