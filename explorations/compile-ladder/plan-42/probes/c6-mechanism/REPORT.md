<!-- The C6 mechanism probe: why a compiled call whose chosen declaration is generic never runs a more specific plain declaration of another owner (R-1492, R-1306), where the checker and the code generator decide it and in how many places, what the call should run, every way to fix it, a prototype of the recommended design with its runs, and the tests that observe the goal first. -->

# C6's mechanism: a generic call that reaches a more specific plain declaration (R-1492, R-1306)

Brief: the coordinator's brief of 2026-12-20, a probe for climb batch 42's run 4 (`explorations/coordinator/CLIMB-BATCH-42.md`, section 5, "The later runs, planned": "The suite's C6 ... a reading of its mechanism, a probe before the amendment", 1 to 2), on the landed tree of run 3, `8d7128af67`. Base build `/home/user/fortress-base42d` (`8d7128af67`, clean, built). Scratch worktree `/home/user/fortress-c6probe`, seeded from it by `explorations/coordinator/tools/seed-worktree.sh` (detached at `8d7128af67`), removed at the end. Nothing of the original tree is changed by this commit: the prototype is `c6-prototype.patch` beside this report, the programs `C6*.fs?`, the runner `run-probes.sh`.

Machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family 6`, `model 207`, `cpu MHz 2100.000`, booted 2026-12-20 06:43:11, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1` for the probes (the suites set 4). No timing in this report is a measurement.

## 1. Summary

- **The cause, on both libraries, is one mechanism for both rows.** At a call whose chosen declaration takes inferred static arguments, the checker keeps the call's applicable set (`STypesUtil.scala:1484-1487`), which is the generic declaration alone, since a plain declaration below it does not apply to the argument's static type. The call then names the generic's owner's template: the owner's own dispatch over its own declarations of the name. So the call reaches the owner's plain declarations (`GenTab`'s `ident(x: ZZ32)`) and no other owner's: not the caller's own (R-1492), not a third component's (R-1306). With every declaration in one component, the owner's template holds them all, which is why `GenTabOne` runs `sq101`.
- **Why the checker keeps the set.** Lifting that guard alone (the skeptic's fix of `984b73ce80` put it there) makes the call's set a caller's overload set with a generic member, and the set does not load. Four obstacles stand between it and a run, each shown by a probe one change at a time (section 3.3): the call names the set's template at its members' intersection schema while the writer names it at its generic member's; the set's name holds `,`, the class loader's separator of static arguments; the call types the template's closure field at the intersection type; the template's `apply` names its owner with each `.` of the set's name made `/`. Past those, a loose juxtaposition checks its operands twice, and the second check reads the inferred static arguments as written and drops the plain declarations again.
- **Where it is decided.** Which declarations a compiled call dispatches over is decided in four places in two layers: three in the checker (`rewriteApplicand`'s guard, `reachedOverloadings`, the reference's filter by static arguments, which runs again at each second check) and one in the code generator (a set of one owner names the owner's own dispatch). How a set with a generic member is named and typed is decided in five places, two of them pairs of copies (section 4).
- **What should run.** The more specific plain declaration: `sq101` and `ZZ32`, as walk prints. The specification's overloading resolution chooses among the declarations applicable at run time, "so the declaration to which a call dispatches may be one that the static call did not select" (`Specification/basic/overloading.tex:312-315`); P-181 makes a compiled call dispatch over every visible declaration that its arguments reach, whichever component declares it; P-46 chooses on declared parameter types, a generic one applying where some instance takes the arguments; the type group's POPL 2019 dispatcher sorts the visible declarations most to least specific and takes the first that applies (section 5).
- **The recommended design (way A, section 6):** the caller's set with its generic member as a generic template, as a component's own generic set already is, by three changes: the checker drops the static-arguments guard; a reference that the checker has typed, with static arguments, stands as it is when checked again; the overload rewrite gives a set with one generic member a name that the class loader can read and, at a call with static arguments, that member's type and schema, in one helper for references and operators in place of two copies. The prototype (65 lines added, 29 deleted, three files) runs every probe as walk does, on the prelude and the one library, changes no suite verdict but the expected failure of R-1306, which it fixes, and changes no class file of either library or of microGPT's quick checks (the byte oracle; section 7).
- **Size: 1 rung.** It touches none of the files that section 5 gives run 4's other pieces (C1, C7, K3, N4, NC, R-1489), so it can share run 4 with them; it depends on `OverloadSet.generateCall`'s generic arm, which C1 edits beside it, and adds a kind of class name that NC's encoder must read (section 9).

## 2. The rows' programs, on the base

Each program ran under walk and compiled on both libraries, on the code of `8d7128af67`: the seeded worktree's own build before any edit, and for `C6Ctx` on the prelude the base build through `old-fortress.sh`. The command for each is `run-probes.sh <tree> <work-dir> [one]` beside this report, which copies the review's `GenTab` programs (R-1492's reproducer and its control), R-1306's compiler test and its two components, and this probe's programs. Their lines, joined by `|`:

```
walk, 8d7128af67:
GenTabMix2: sq101|                                      R-1492: the caller's own ident(x: Sq) below GenTab's generic
GenTabOne: sq101|                                       its control: all three declarations in one component
XXXCrossComponentDispatchGenericReach: REACHED|PASS|    R-1306
CrossComponentDispatchGeneric: REACHED|PASS|
C6Own: pick(o) ZZ32 pick(r) generic|two(a, b) own two two(a, r) generic two|a CIRCLEDAST b own opr a CIRCLEDAST r generic opr|
C6Three: Object: sq101 n4 t! ci|Shape: sq102 ci|
C6Ctx: bound ZZ32|ZZ32|ZZ32|juxt ZZ32|

compiled, the compiler's prelude, 8d7128af67:
GenTabMix2: sq1|
GenTabOne: sq101|
XXXCrossComponentDispatchGenericReach: REACHED|FAIL:  generic =/= ZZ32; q(o: Object = 3)|...
CrossComponentDispatchGeneric: REACHED|PASS|
C6Own: pick(o)  generic  pick(r)  generic|two(a, b)  generic two  two(a, r)  generic two|a CIRCLEDAST b  generic opr  a CIRCLEDAST r  generic opr|
C6Three: Object:  sq 1   n 4   t   ci|Shape:  sq 2   ci|
C6Ctx: bound  generic|generic|generic|juxt  generic|

compiled, the one library (FORTRESS_LIBRARY=one), 8d7128af67:
GenTabMix2: sq1|
GenTabOne: sq101|
XXXCrossComponentDispatchGenericReach: REACHED|FAIL: J7/0:generic =/= J4/0:ZZ32; q(o: Object = 3)|...
CrossComponentDispatchGeneric: REACHED|PASS|
C6Own: pick(o) generic pick(r) generic|two(a, b) generic two two(a, r) generic two|a CIRCLEDAST b generic opr a CIRCLEDAST r generic opr|
C6Three: Object: sq1 n4 t ci|Shape: sq2 ci|
C6Ctx: bound generic|generic|generic|juxt generic|
```

The programs of this probe (`C6Plain.fsi`, `C6Str.fsi` and their components; `C6Own`, `C6Three`, `C6Ctx`):

- `C6Own`: the mirror of R-1492, the caller's own `pick[\T extends Object\](x: T)` above another component's `pick(x: ZZ32)`; a two-parameter form, another component's `two[\T extends Object\](x: T, y: T)` above the caller's own `two(x: ZZ32, y: ZZ32)`; and the operator form, `CIRCLEDAST`, which no library declares.
- `C6Three`: three owners, `GenTab`'s generic `ident` and `ident(x: ZZ32)`, `C6Str`'s `ident(x: Tk)` for an object `Tk`, and the caller's own `ident(x: Sq)`, called at two instances, `Object` and the caller's trait `Shape`. On the base the call reaches the generic's owner's `ident(x: ZZ32)` (`n 4`) and neither other owner's (`sq 1`, `t`). (A first form declared `ident(x: String): String`; the checker refused it beside the generic by the Return Type Rule, rightly: `String` is a trait, so `T` can be instantiated below it.)
- `C6Ctx`: one call in four places, bound, printed, passed, and as a loose juxtaposition's operand. It tells the second check of section 3.3 apart.

`GenTabMix2` printed `sq1` on the base, as R-1492 says, and the R-1306 test failed as its `XXX` key expects; R-1492's row is reproduced on both libraries.

## 3. The mechanism

### 3.1 The checker keeps the set

`STypesUtil.rewriteApplicand` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1458-1504` at `8d7128af67`) computes the call's applicable overloadings from its candidates, each instantiated at the chosen candidate's static arguments by `isDynamicallyApplicable` (`:1380-1407`). At `ident(s)` for `s: Object`, the only candidate is the generic `ident[\T extends Object\]`, at `T = Object`; `ident(x: Sq)` and `ident(x: ZZ32)` are no candidates, since they do not apply to `Object`. Then:

```
        val overloadings =
          if (skipOverloads || !bestSargs.isEmpty || sma.args.exists(assumesType)) applicable
          else reachedOverloadings(fn, applicable, bestArrow)
```
(`:1484-1487`). `bestSargs` holds the inferred `Object`, so `reachedOverloadings` (`:1421-1444`), which would add each visible declaration of another owner below the chosen arrow, is never called, and the set is the generic alone. The comment above the guard gives its reason: "a caller's overload method with a generic member does not load yet."

### 3.2 The owner's template

A set of one member is not a caller's overload set: the overload rewrite names the member itself and gives the reference the member's schema (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:135-141`). The code generator's call of a reference with static arguments names a template class by the reference's schema and static arguments (`compiler/codegen/CodeGen.java:5435-5460`, `forFnRef`'s generic branch, and the same naming in `forFunctionalRef`, `:5602-5631`): here `GenTab⚙$ident⟦Object⟧✉$✚Arrow⟦T,T⟧`. That name belongs to `GenTab`'s own dispatch of `ident`: a component writes one overload set for each name of its own declarations (`CodeGen.java:623`, `sizePartitionedOverloads` over the component's functions; `generateTopLevelOverloads`, `:10532-10598`), and where a member is generic the set is a template that takes the plain name, the generic's body taking the pawn (`CodeGen.java:4841`). On the base, `unzip -Z1` of `GenTab.jar` lists both, `GenTab⚙$ident⟦⟧✉$✚Arrow⟦T,T⟧.xlation` with its class and `GenTab⚙$ident♙⟦⟧✉$✚Arrow⟦T,T⟧.class`, and of `CrossDispGenA.jar` one template, `CrossDispGenA⚙$q⟦⟧✉$\=✚Arrow⟦T,fortress\|CompilerBuiltin\%String⟧.xlation` with its class. So the call dispatches over `GenTab`'s declarations of `ident` below the generic, and over no other owner's. In R-1306, `CrossDispGenA` has one `q`, so its template is the body, and `CrossDispGenB`'s `q(x: ZZ32)` is no member of anything the call names.

R-1492's row asked whether it runs through R-1306's mechanism. It does: one guard, one naming, two shapes of the same set.

### 3.3 What the guard keeps out: the obstacles, one change at a time

Each step below adds one change to the one before, compiled into a scratch class folder ahead of the build on the class path (`compiler.md`, "Testing an edit here"), with a fresh copy of the caches for each run, on `GenTabMix2` against the prelude.

1. **The guard dropped** (`!bestSargs.isEmpty` left out of `:1486`). The set now holds `GenTab`'s generic, `GenTab`'s `ident(x: ZZ32)` and the caller's `ident(x: Sq)`, of two owners, and the overload rewrite makes it a caller's set, `ident{...}`. The code generator writes it as a template, since its principal member is generic (`OverloadSet.generateAnOverloadDefinition`, `compiler/OverloadSet.java:2316-2436`): the jar holds `GenTabMix2⚙$\=ident{GenTab\,GenTab\,fsi\!2\!1-35,GenTab\,GenTab\,fsi\!3\!1-4\!1,GenTabMix2\,fss\!8\!1-33}⟦⟧✉$✚Arrow⟦T,T⟧`, named at the principal's schema (`:2383`, `:2407-2412`). The call names it at the reference's overloading schema, the intersection of its members' schemas (`SExprUtil.addOverloadings`, `scala_src/useful/SExprUtil.scala:124-152`), and the run dies:
   ```
   java.lang.Error: java.lang.Error: Unable to read serialized data for GenTabMix2?$\=ident{GenTab\,GenTab\,fsi\!2\!1-35,GenTab\,GenTab\,fsi\!3\!1-4\!1,GenTabMix2\,fss\!8\!1-33}???$\=?Intersection?Arrow?T,T?,Arrow?GenTabMix2\%Sq,GenTabMix2\%Sq?,Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32??, recommend you delete the Fortress bytecode cache and relink
   ```
   This is the skeptic's finding of rung D (`compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes", 1), now with its cause.
2. **The call names the set at its generic member's schema.** The template is found and instantiated, and its class is refused:
   ```
   Caused by: java.lang.NoClassDefFoundError: GenTabMix2?$\=ident{GenTab\,GenTab\,fsi\!2\!1-35,...}?fortress\|CompilerBuiltin\%Object??$?Arrow?T,T? (wrong name: GenTabMix2?$\=ident{GenTab\,GenTab\,fsi\!2\!1-35)
   ```
   The set's name parts its members with `,`, which the class loader reads as the separator of a template's static arguments (`runtimeSystem/Naming.java:1262`), so the instance's name is cut at the first comma.
3. **The members parted by a middle dot.** The call reads the template's closure field at the reference's overloading type, again the intersection:
   ```
   Caused by: java.lang.NoSuchFieldError: Class GenTabMix2?$\=ident{...}?fortress\|CompilerBuiltin\%Object??$?Arrow?T,T? does not have member field '\=Intersection?Arrow?fortress\|CompilerBuiltin\%Object,fortress\|CompilerBuiltin\%Object?,Arrow?GenTabMix2\%Sq,...??'
   ```
4. **The call types the field at its generic member's instance type.** The instance loads and its `apply` runs, and asks for a template that does not exist:
   ```
   Unable to read serialized data for GenTabMix2?$ident{GenTab/GenTab/\=fsi\!2\!1-35?GenTab/GenTab/\=fsi\!3\!1-4\!1?GenTabMix2/\=fss\!8\!1-33}???$?Arrow?T,T?
   ```
   `javap -c` of the template shows why: its `apply` calls `the_function` on the class's name with each `.` made `/`, `"GenTabMix2?$ident{GenTab/GenTab/\\=fsi...}..."`, while the class itself is named with each `.` mangled `\,`. `InstantiatingClassloader.closureClassPrefix` turns the static owner's `.` into `/` (`runtimeSystem/InstantiatingClassloader.java:744`), which is right for a package and wrong inside a function's name. The same `javap` shows the template's body is already the dispatch that the rows ask for, written by the machinery that a component's own generic set uses: `instanceof FZZ32` calls `GenTab.ident(FZZ32)`, `GenTab`'s dispatch method; `instanceof GenTabMix2$Sq` calls `GenTabMix2.ident(Sq)`; else `GenTab⚙$ident⟦T⟧✉$✚Arrow⟦T,T⟧.the_function`, the generic's owner's template at the template's `T` (`OverloadSet.invokeArmAtTemplateParams`, `OverloadSet.java:1512-1521`).
5. **A dot of a member's name made a low line.** `GenTabMix2` prints `sq101`, as walk does; so does R-1306's test, `REACHED|PASS|`.
6. **The second check.** With 1 to 5, `C6Own`, `C6Three` and one of `C6Ctx`'s four calls still ran the generic: `C6Ctx` printed `bound  ZZ32|ZZ32|ZZ32|juxt  generic|`. An instrumented copy of the checker (a print in `rewriteApplicand`, not committed) shows each of `C6Ctx`'s four calls checked with `sargs=List(Object)` and the set of two members, and the juxtaposed one checked a second time, with `sargs=List()` and the generic alone:
   ```
   C6DEBUG pick sargs=List(Object) best=Object->String applicable=List(_|tmp|c6|C6Ctx.fss:5:1-50) set=List(_|tmp|c6|C6Ctx.fss:5:1-50, C6Plain._|tmp|c6|C6Plain.fsi:3:1-22)
   ...
   C6DEBUG pick sargs=List() best=Object->String applicable=List(_|tmp|c6|C6Ctx.fss:5:1-50) set=List(_|tmp|c6|C6Ctx.fss:5:1-50)
   ```
   A loose juxtaposition checks its operands (`scala_src/typechecker/impls/Operators.scala:105`), then checks the juxtaposition's operator application over the checked operands again (`:182`). At that second check the reference already carries the static arguments that the first check inferred and added (`SExprUtil.addStaticArgs`), and the reference's check reads them as written: it keeps only the overloadings that they instantiate (`Functionals.scala:2464-2476`), so the plain declarations go, and the candidates have no static arguments left to infer. On the base the second check changes nothing that a run shows, since the set is the generic alone either way.
7. **A reference that the checker has typed, with static arguments, stands as it is at a second check.** Every probe prints what walk prints (section 7).

## 4. Where the decision is made, and in how many places (P-204)

Line numbers at `8d7128af67`, under `ProjectFortress/src/com/sun/fortress/`.

**Which declarations a compiled call dispatches over: four places, in two layers.**

| site | what it decides | what C6 needs of it |
|---|---|---|
| D1 `scala_src/useful/STypesUtil.scala:1484-1487`, `rewriteApplicand` | which calls keep their applicable set: a coercion's call, a call with static arguments written or inferred, a call with a type assumption | the static-arguments clause goes |
| D2 `STypesUtil.scala:1421-1444`, `reachedOverloadings` | which other visible declarations join (not a method, not a varargs declaration, not a generic one that the call does not fix), and the rule that a set of one owner keeps the direct call | nothing |
| D3 `scala_src/typechecker/impls/Functionals.scala:2464-2476`, the reference's `rewriteOverloading` | which visible declarations a reference with static arguments keeps; it runs again at each second check of a checked reference (`Operators.scala:105`, `:182`) | a typed reference with static arguments stands |
| D4 `compiler/codegen/CodeGen.java:623` with `generateTopLevelOverloads` (`:10532-10598`) and the pawn (`:4841`) | for a set of one owner, the declarations that the owner's own dispatch holds | nothing |

**How a set with a generic member is named, typed and written: five places, two pairs of copies.**

| site | what it decides |
|---|---|
| N1, N2 `compiler/OverloadRewriteVisitor.java:101-149` (`forFnRefOnly`) and `:152-213` (`forOpRefOnly`) | the set's name and the reference's type and schema; one copy for references, one for operators |
| N3, N4 `CodeGen.java:5435-5460` (`forFnRef`'s generic branch) and `:5602-5631` (`forFunctionalRef`) | the template class and closure field that a reference with static arguments names, from its overloading schema and type; the first says "TODO refactor against else-arm and against forFunctionalRef" |
| N5 `compiler/OverloadSet.java:2316-2436` (`generateAnOverloadDefinition`), with `runtimeSystem/InstantiatingClassloader.java:744` | the template class that the set is written as, from its principal member's schema, and its `apply`'s owner |

The set's name must agree with N5 and with the class loader's reading of a name, and the reference's type and schema (N1, N2, read by N3, N4) must agree with N5's principal. Today nothing makes them agree for a set of several members with a generic one, and two of the five places are copies of the other two.

## 5. What the call should run

- **The specification.** "To evaluate a given functional call, ... we consider the declarations that are applicable to that call at run time. ... A declaration with static parameters is applicable to a call at run time, as to a static call, when some instance of it whose static arguments satisfy their bounds is applicable to the call, so the declaration to which a call dispatches may be one that the static call did not select" (`Specification/basic/overloading.tex:298-315`); among the applicable declarations, "one is more specific than all the others" (`:378-381`), and declarations with static parameters "are compared on the parameter types they declare, each taken over all its instances" (`:382-387`). An imported function "may be overloaded with a functional f declared by the component" (`Specification/basic/components/source-code.tex:505-509`). At `ident(s)`, `s` holding an `Sq`, `ident(x: Sq)` and the generic both apply, and `ident(x: Sq)` is the more specific: `sq101`. At `q(o)`, `o` holding 3: `q(x: ZZ32)`, `ZZ32`.
- **The curator.** P-181: "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does", with the designers' word that the static stage only optimises a fully dynamic dispatch (`Papers/Dispatch/body.tick:246-250`: "this two-stage process is designed to have the same behavior as a single-stage, fully dynamic dispatch, so the use of static information serves purely as a performance optimization"). P-46: "The declaration that runs is chosen on the parameter types that each overload declares: first those that apply, then the most specific of them (P-45). A generic declaration applies if some type within its bounds takes the arguments. Only then is the chosen declaration instantiated". Neither leaves room for the static choice of a generic to narrow the run-time set.
- **The team's later word.** The POPL 2019 paper, one of the type group's late positions: its dispatcher "sorts the visible declarations most-to-least specific ... It then runs the dispatch semipredicate on each declaration in turn and takes the first that succeeds", and dynamic resolution "must select an instance of the most specific method declaration that is applicable to the dynamic types of the arguments and whose return type is a subtype of the static type of the expression" (`research/extracts/ParkPOPL2019-extract.md:177-189`). `ident(x: Sq): Sq` returns an `Sq`, below the call's static type `Object`; `C6Three`'s call at `Shape` gets an `Sq` too.
- **The instance at which the generic runs, where it does.** Not C6's question: the compiled path runs the selected declaration at the instance inferred for the call (`overloading.tex:335-357`, the revision note; R-538). The recommended design keeps that: the caller's template is instantiated at the call's static arguments, and its generic arm calls the owner's template at them.

So walk is right, on every probe, and the compiled path is wrong; the answer is settled, and no question goes to the curator.

## 6. Every way to fix it

**Way A, recommended: the caller's set with a generic member as a generic template.** It reuses what a component's own generic set already has: OverloadSet's template with a generic principal, whose arms test the plain members first and call the generic member at the template's static arguments (section 3.3, step 4). Three changes:

1. The checker, D1: the static-arguments clause leaves the guard, so a call whose chosen declaration takes static arguments reaches the plain declarations below its instance through `reachedOverloadings`, as any other call does. A written static argument has already left out of the reference each declaration that it does not instantiate (D3), so a call that writes them reaches no plain declaration: R-1257's reproducer runs on the prototype as on the base (section 7).
2. The checker, D3: a reference that the checker has typed, with static arguments, stands as it is when it is checked again. The invariant it states is that the checker's output is a fixed point for a reference: its second check gives the set of its first.
3. The overload rewrite, N1 and N2 made one: one helper names a call's set and, where exactly one member's schema has static parameters, gives a call with static arguments that member's type and schema, as a set of one member already gets its member's schema. The name of a set with such a member parts its members with a middle dot and turns each `.` of a member's name into `_`, after `Naming.withoutFolders`. The name is a function of the members alone (below).

Files: `scala_src/useful/STypesUtil.scala`, `scala_src/typechecker/impls/Functionals.scala`, `compiler/OverloadRewriteVisitor.java`. What else it changes: every compiled call whose chosen declaration takes inferred static arguments, and whose name has a plain declaration of another owner below the call's instance, dispatches through a template in the caller's jar, one for each list of members; walk binds each set by a name that its members alone decide, as before, and runs as before (testSystem, section 7); a set with two or more generic members (R-537, R-1489) keeps today's name and failure. Cost: one rung.

The name must be a function of the members alone. One declaration is made for each list of members (`OverloadRewriter.java:74-93`), and walk binds the set by its name (`interpreter/evaluator/BuildTopLevelEnvironments.java:128-134`). A first form of the prototype made the name depend on the reference's static arguments; `ant testSystem` then failed one test, `tests/SumSignAccumulator.fss`, under walk: `Missing value: BIG +{BIG +·FortressLibrary_BIG +} in environment`, its `∑[\ZZ32\]` and its `∑ xs` naming one list of members by two names. The final form, keyed by the members, passes.

**Way A′: way A with the template's identity decided in one place.** In place of the rewrite's reading of "the one generic member", the code generator asks the caller's set, built once from its members as `CodeGen.for_RewriteFnOverloadDecl` builds it (`CodeGen.java:10368-10448`), for the template class and closure type that a call names, and N3 and N4 become one function that asks it. Then N5's principal is the only reading, and the rewrite gives no type or schema. It reaches R-537's first failure too: a side probe gave R-537's set of two generic members way A's name and its principal's schema, and `name(Circle)` passed; at the checker's chosen member's schema instead it still failed; and with the principal's, `name(Square)` then ran `round`, a second defect of its own (section 10, "Defects"). Files: way A's, with `CodeGen.java` (`forFnRef`, `forFunctionalRef`, `for_RewriteFnOverloadDecl`) and `OverloadSet.java`. Cost: 1.5 rungs; it shares `CodeGen.forFnRef` with run 4's C7 and R-1489.

**Way B: a plain caller's set at each instance.** The set is written as a static method at the call's instance arrow, its generic arm calling the generic at the call's static arguments, as the direct call does today, so no template and no class name meets the class loader. The set's declaration must carry the call's static arguments (`_RewriteFnOverloadDecl`, `ProjectFortress/astgen/Fortress.ast:323`, which has none) or one set per instance by name. It adds a second way to dispatch a generic member beside OverloadSet's template arms, against P-204, and an AST change that regenerates the checker's walker. Cost: 1.5 to 2 rungs.

**Way C: dispatch at the call site.** The code generator emits `instanceof` tests for the reached plain declarations before today's generic call. A third copy of the dispatch's order, beside OverloadSet's two kinds of set: against P-204. Cost: 1 rung, and rejected.

**Way D: a rewrite into a `typecase`.** The checker or the overload rewrite turns the call into a `typecase` over the plain declarations, then the generic. The dispatch's order written again in the checker; in the shared rewrite, walk would run it too. Against P-204, rejected.

**Way E: one run-time method table per name**, built at link time from every visible declaration, as Julia's is; P-181's reading admits it, but it replaces OverloadSet's compile-time dispatch for every call. Many rungs; not for C6.

**Not a way: dispatch through the generic's owner.** The owner's template cannot hold the caller's or a third component's declarations, since what a call reaches depends on what the caller sees (`source-code.tex:505-509`).

**The name, three ways.** (n1) The form of way A for a set with one generic member. (n2) One form for every set: every caller set's JVM method name changes, a rename across the compiled corpus with no change of behaviour, and walk's names change with it. (n3) The name as it is, and the class loader's encoding taught to keep `,` and `.` inside a function's name: `closureClassPrefix`'s `.` to `/` (`InstantiatingClassloader.java:744`) and the static arguments' parse; that is the work of NC's "one encoder and one decoder" (P-194). If NC lands first and its encoder covers a function's name, (n1)'s two characters go.

**The second check, three ways.** (r1) The prototype's guard in the reference's case. (r2) Inferred static arguments marked, as `lifted` already marks some (`Fortress.ast:1270`, `ignoreForEquals boolean lifted`), so that `rewriteOverloading` keeps the declarations at inferred ones: an AST change. (r3) The loose juxtaposition checks the unchecked operands again: it leaves the other second checks of `Operators.scala` (`:390`, `:420`) as they are. (r1) is one guard at one site.

None of the ways keys the compiled path to a named library class or function (P-190): each reads only the shape of a set and its members' schemas.

## 7. The prototype and what it changes

`c6-prototype.patch` beside this report, applied to `8d7128af67`: way A with (n1) and (r1), 3 files, 65 insertions, 29 deletions. Built in the scratch worktree (`ant compileAll`, `BUILD SUCCESSFUL`), with the library order and the one library's fourteen components (`OneLibraryComponents.test`, `OK (14 tests)`).

The probes, `run-probes.sh` on the prototype: every compiled line equals walk's, on both libraries.

```
compiled, the compiler's prelude, the prototype:
GenTabMix2: sq101|
GenTabOne: sq101|
XXXCrossComponentDispatchGenericReach: REACHED|PASS|
CrossComponentDispatchGeneric: REACHED|PASS|
C6Own: pick(o)  ZZ32  pick(r)  generic|two(a, b)  own two  two(a, r)  generic two|a CIRCLEDAST b  own opr  a CIRCLEDAST r  generic opr|
C6Three: Object:  sq 101   n 4   t!   ci|Shape:  sq 102   ci|
C6Ctx: bound  ZZ32|ZZ32|ZZ32|juxt  ZZ32|

compiled, the one library, the prototype:
GenTabMix2: sq101|
GenTabOne: sq101|
XXXCrossComponentDispatchGenericReach: REACHED|PASS|
CrossComponentDispatchGeneric: REACHED|PASS|
C6Own: pick(o) ZZ32 pick(r) generic|two(a, b) own two two(a, r) generic two|a CIRCLEDAST b own opr a CIRCLEDAST r generic opr|
C6Three: Object: sq101 n4 t! ci|Shape: sq102 ci|
C6Ctx: bound ZZ32|ZZ32|ZZ32|juxt ZZ32|
```

R-537's and R-1257's reproducers, compiled on the prelude, fail on the prototype as on the base, as way A intends: `XXXOverloadTwoGenericBare` 'Unable to read serialized data for XXXOverloadTwoGenericBare?$\=name{...}???$\=?Intersection?Arrow?U,...?,Arrow?T,...??', and `XXXStaticArgsPlainBesideGenericCompiled` 'FAIL:  plain =/= generic; f[\ZZ32\](n)'.

The suites, each once on the prototype's final form, in the scratch worktree:

- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 6 minutes 5 seconds'; its four shards 'Tests run: 270', '284', '280' and '271', each 'Failures: 0', the 1105 of the last gate (`explorations/compile-ladder/climb-batch-42c/gate/summary.txt`).
- `ant testQuick`: 'BUILD FAILED', 'Total time: 10 minutes 10 seconds'. The compiler track 'Tests run: 1697, Failures: 1', its one failure 'run .../compiler_tests/XXXCrossComponentDispatchGenericReach (605ms) Did not see expected failure': R-1306's expected failure, which the change makes pass. The othercompiler track 'Tests run: 105, Failures: 0', the library track 'Tests run: 69, Failures: 0'. The gate's counts are the same, 1697, 105 and 69.
- `ant testOneLibrary`: 'Tests run: 892, Failures: 0', 'BUILD SUCCESSFUL', the gate's 892.
- The prototype's first form, whose set's name hung on the reference's static arguments, gave the same verdicts in `testQuick` and `testOneLibrary`, and failed one test of `testSystem` (section 6).

The byte oracle, `explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42d <the prototype's tree> <work-dir>`, the base build against the prototype: every step 'exit=0', each of the five programs 'PASS' on both sides, and 'TOTAL jars 267, entries 33275, classes 25904, jars differing 0'. So no class of the compiler's prelude, of the one library's fourteen components, of the two CC64 programs or of microGPT's three quick checks changes, nor any class that the loader stamps while those five programs run: none of them holds a call that way A reaches further, and the model program is untouched by it.

## 8. The tests that observe the goal first

Each fails compiled on the base and passes under walk, so each is written first and seen failing compiled, as the skill's order asks; by the suite's rule each goes into its family's home (`reviews/dispatch-edge-suite-2026-12-17.md`, section 5).

1. **The suite's C2, R-1492's case**, into its home `tests/CrossComponentDispatchWalk.fss` (form W7), with an api and component in `test_library/` that declare `ident[\T extends Object\](x: T): T` and `ident(x: ZZ32): ZZ32` (the review's `GenTab`), and the home's own `ident(x: Sq)`: `ident(s)` at `s: Object = Sq(1)` gives the home's own body's result. The home is on step 7's list under the one library (`explorations/compile-ladder/gate/suite-compiled.tsv:66`), so the case can go in only with the fix: alone it turns step 7 red, and walk passes it today.
2. **R-1306's case**, `compiler_tests/XXXCrossComponentDispatchGenericReach.test` (the suite's C3, its home): green today as an expected failure; on the prototype the compiler track reports 'Did not see expected failure' for it, so the rung promotes it by `git mv`, its `.fss`, its `.test` and its `...Link.test`'s `tests=` line.
3. **The second check**: the same call as a loose juxtaposition's operand, as `C6Ctx`'s `println("juxt " pick(o))`. Without (r1) it runs the generic (section 3.3, step 6), so it is the test that holds (r1). In the same home as 1, as a case of the family.
4. **The other shapes**, in the same home: the caller's own generic above another component's plain declaration (`C6Own`'s `pick`), two parameters (`two`), an operator (`CIRCLEDAST`), three owners at two instances (`C6Three`).
5. **What must stay**: the generic runs where no plain declaration applies (`pick(r)` at `"s"`: `generic`), held by each case's second call; `compiler_tests/CrossComponentDispatchGeneric` holds the rest.

## 9. The recommendation

**Way A, as the prototype builds it, in one rung**, its tests first (section 8), its skeptic reading each other compiled call that now gets a caller's template. Its consolidation is the one P-204 asks of the decision that it adds to: the two copies of the set's name and type (N1, N2) become one helper in the same rung, and the two places that it does not touch (N3, N4) read what that helper writes. Way A′'s further consolidation, one reading of the template's identity, is the place to land R-537's fix, which needs it and more (section 6); it is not needed for C6's case of one generic member.

**Sharing run 4.** Section 5 places beside C6 the suite's C1 (`OverloadSet.java`, `generateCall`'s arms), C7 (`CodeGen.java`, `forFnRef`), K3 (`CodeGen.java`, `delegate`), N4 (`CodeGen.methodCall`, `MethodInstantiater.java`), NC (`Naming.java`, `NamingCzar.java`, `Instantiater.java`, `InstantiationMap.java`) and R-1489 (the code generator). Way A edits none of their files. Two meet it by meaning, not by file:

- C1 edits the arms of `OverloadSet.generateCall`, among which is the generic arm that way A's template calls (`invokeArmAtTemplateParams`, `OverloadSet.java:1512-1521`). C6's tests hold that arm, so C6 lands before C1 or with its tests in C1's run.
- NC re-encodes class names; way A adds a kind of name, a caller's template with `·` and `_`, which NC's encoder must decode uniquely. Either order works: C6 first, and NC's tests take the new form; NC first, and C6 builds its name with NC's encoder (way (n3)).

R-1489's set has several generic members, which way A leaves alone. Way A′ would share `CodeGen.forFnRef` with C7 and R-1489, and so would take an order among them.

## 10. For the record

**Defects.**

- R-1492 and R-1306: one mechanism, read and reproduced on both libraries at `8d7128af67` (sections 2, 3). R-1492's row asked whether it runs through R-1306's mechanism; a rewritten line for it, checked by `ledger.py check --rows` ('1 rows, 0 fail the template'), replaces the last sentence of its notes:
  ```
  It runs through R-1306's mechanism: at inferred static arguments the checker keeps the applicable set, the generic alone (`STypesUtil.scala:1484-1487` at 8d7128af67), so the call names the generic's owner's template (`compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, section 3).
  ```
  A note for R-1306, which fits (`ledger.py note 1306 ... --check`: 5 characters of the notes left): "The guard's cause (c6-mechanism probe, section 3.3): a caller's set with a generic member is named by the call at its members' intersection schema and written at its generic member's; its name's comma and dot break the class loader; a loose juxtaposition's second check reads inferred static arguments as written."
- R-537: its first failure, on the base too, is the same naming: `old-fortress.sh` on `/home/user/fortress-base42d`, `compile` and `run` of `compiler_tests/XXXOverloadTwoGenericBare.fss` print 'Unable to read serialized data for XXXOverloadTwoGenericBare?$\=name{XXXOverloadTwoGenericBare\,fss\!10\!1-47,XXXOverloadTwoGenericBare\,fss\!11\!1-48}???$\=?Intersection?Arrow?U,fortress\|CompilerBuiltin\%String?,Arrow?T,fortress\|CompilerBuiltin\%String??'. A side probe on the prototype's first form, which gave that set way A's name, named it at its principal's schema, `Arrow⟦T,String⟧`: the run passed `name(Circle)` and failed 'FAIL:  round =/= shape; a Square gets the declaration bounded by Shape', the arm of `name[\U extends Round\]` taken for a `Square`; the template's generic arms are instantiated at the template's parameters (`OverloadSet.atTemplateParams`, `:1498-1510`), and why that arm's test passes a `Square` is not read. Named at the checker's chosen member's schema, `Arrow⟦U,String⟧`, it still found no template. R-537's row has 64 characters left; its notes want rewriting with this, by the record's writer.
- New, a draft row (`ledger.py check --rows`: only its `?` number fails), for section "12. The compiled path: constructs, crashes and the switch-over":
  ```
  | ? | `fortress compile` of a source whose analyzed entry is up to date writes no jar where the program's jar is missing, and exits 0; the next `fortress run` prints 'Could not load P' | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | none | the C6 mechanism probe of plan 42 | At 8d7128af67, through `old-fortress.sh` with a private caches folder: compile `C6Plain.fss` and `C6Ctx.fss` (`compile-ladder/plan-42/probes/c6-mechanism/`), delete `bytecode_cache/C6Ctx.jar` alone, compile `C6Ctx.fss` again: exit 0, no jar; `run C6Ctx` prints 'Could not load C6Ctx', 'Resource not found : C6Ctx.class'. The reuse is not read in the code. Workaround: delete the program's entries in every cache of the folder, or compile from a fresh copy of the caches. |
  ```
  The run: `old-fortress.sh /home/user/fortress-base42d <private> compile C6Ctx.fss` after deleting the jar printed nothing, 'second compile exit=0', `ls` 'No such file or directory', and `run C6Ctx` 'Could not load C6Ctx'.
- The second check of a loose juxtaposition's operands reads inferred static arguments as written (`Operators.scala:105`, `:182`; `Functionals.scala:2464-2476`): shown only with the guard dropped (section 3.3, step 6); no run on the base shows it as a wrong result. No row: it is the site that way A's (r1) covers.

**Sentences of the specification made false.** None: nothing of the original tree changed.

**Decisions.**

- *Way A over A′ as the recommendation.* A′ reads the template's identity once, and reaches R-537's first failure; A is one rung, touches no run-4 file, and its one reading of "the one generic member" agrees with OverloadSet's principal wherever a set has one generic member, which is every C6 case. Evidence: section 6 and the side probe on R-537. No decision of the curator covers the choice; I read P-204 as asking the consolidation of the copies that the change edits (N1, N2), which A does.
- *(n1) over (n2) and (n3).* (n1) changes the names of the sets that never loaded, and no other; (n2) renames every caller set across the corpus for nothing that C6 needs; (n3) is NC's. If NC lands first, (n3) is better.
- *(r1) over (r2) and (r3).* One guard at one site, no AST change, and every second check covered; the suites show no other effect (section 7).
- *The name a function of the members.* Forced by walk's binding of a set by its name (section 6).
- *The probe's programs.* An object, not `String`, as `C6Str`'s parameter type: the checker refused the first form by the Return Type Rule, rightly (section 2).

**Points to report.** None named by the brief.

**For FACTS.**

- F-444's limit is wider than it says, and is to be rewritten: a compiled call whose chosen declaration takes inferred static arguments dispatches over the declarations of the generic's owner below the chosen one, through the owner's own template, and over no other owner's, the caller's own included. Limits: top-level functions and operators; both libraries; not read for a functional or dotted method. The choice a later worker gets wrong without it: reading F-444's "another component's more specific declaration ... not reached" as leaving the caller's own reached (R-1492). Defects: R-1492, R-1306. Evidence: run, `run-probes.sh` on `8d7128af67` (section 2): `GenTabMix2` 'sq1'; `C6Three` 'sq 1', 'n 4', 't'. Detail: section 3.
- A caller's overload set with a generic member does not load on the compiled path, on either library: the call names its template at the intersection of its members' schemas, the writer at its principal's; its name's `,` and `.` break the class loader's naming of the instance; the call types the closure field at the intersection type. Limits: shown for sets of one generic member and, on the base, of two (R-537). The choice a later worker gets wrong: lifting the checker's guard alone. Defects: R-537, and R-1306's guard. Evidence: R-537's run on the base (above); the steps of section 3.3, each a run of the probe's scratch build. The probe's builds change the compiled path only by the shape of a set, never by a library name (P-190). Detail: section 3.3.
- The checker checks a loose juxtaposition's operands twice, and at the second check a reference reads the static arguments that the first check inferred as written, keeping only the declarations that they instantiate. Limits: shown for a juxtaposition (`Operators.scala:105`, `:182`); the other second checks of `Operators.scala` (`:390`, `:420`) read, not run. The choice a later worker gets wrong: lifting the guard and testing calls outside a juxtaposition only. Evidence: the instrumented run of section 3.3, step 6, on a probe's build; no base run shows a wrong result. Detail: section 3.3.
- `fortress compile` of an unchanged source whose analyzed entry is up to date writes no jar where its jar is missing, and exits 0. Limits: one program, the prelude. The choice a later worker gets wrong: deleting a probe's jar alone to force a compile. Defect: the draft row above. Evidence: the run above, at `8d7128af67`.

**Commands.**

- `run-probes.sh <tree> <work-dir> [one]` beside this report: copies the probes, R-1492's and R-1306's programs into `<work-dir>/src`, runs each under walk, compiles the helper components, compiles and runs each program against a fresh copy of `<tree>`'s caches (or `caches-one`), one line a program.
- A Scala file of the checker compiled alone into a scratch folder and run ahead of the build, for a quick loop: `java -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$CP" -d <classes> -encoding UTF-8 STypesUtil.scala`, then `java $JAVA_FLAGS -Dfortress.caches=<copy> -cp "<classes>:$CP" com.sun.fortress.Shell compile P.fss` with `FORTRESS_CACHES=<copy>` for the `run`, and a fresh copy of the caches for each compile (next item).

**Rules for the skills.**

- `build-and-caches.md`, "Two more facts": "A `fortress compile` of a source that did not change, and whose jar exists, writes nothing and exits 0" holds without its "whose jar exists": with the analyzed entry up to date, a compile writes nothing also where the jar was deleted. To force a compile, delete the program's entries in every cache of the folder, or start from a fresh copy. Evidence: the draft row's run.
- A change to the overload rewrite's set name runs under walk too: walk binds one set for each list of members, by its name (`OverloadRewriter.java:74-93`, `BuildTopLevelEnvironments.java:128-134`), so a name that depends on anything but the members loses a set. Evidence: `tests/SumSignAccumulator.fss` under the prototype's first form, 'Missing value: BIG +{BIG +·FortressLibrary_BIG +} in environment' (section 6).

**Questions for the curator.** None. The specification, P-181 and P-46 settle what the call runs (section 5); the choices among the ways are the rung's design, stated as decisions above with their alternatives.
