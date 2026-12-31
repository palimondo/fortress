<!-- The judge's ruling on climb batch 44b's merged tree, sent by the gate after the review's repair: one red line, tests/XXXWhereVariableObjectWalk compiled, a regression of rung G's first step, since a dotted call on a value of a type variable is cast to a bound that names a where-clause variable, which no class has. Decision: repair, by six numbered instructions; a first launch had ruled stop because the gate came after a repair, and the workflow's change of 2026-12-24 took that reason away. -->

# Climb batch 44b: the judge's ruling for the gate

Decision: **repair**, on tree `aa4dd763c2` (HEAD `2117e98153` differs from it under `explorations/` alone: `git diff --stat aa4dd763c2 HEAD` lists eight files there and none of the tree that the gate tests). The one red line is a fault of the code, a regression of rung G's first step, and it cannot be cleared. The cause is found and the repair is small; it stands below, numbered.

**Why this file first said stop, and says repair now.** The first launch of this judge ruled `stop` on 2026-12-24 (`6febefdcb8`), because `batch-roles/judge-tree.md` then said of the gate after a repair: 'there is no second repair: `land` if every line is cleared, else `stop`'. The curator's word of the same day changed the workflow (`2117e98153`): 'Everything that is broken gets repaired, however many repairs went before', and a `stop` is for a question of what the language or the project should be, which a repair that the judge can write is not (`judge-tree.md:32-34`). The file's last sentence has the judge whose `stop` rested on that reason rule `repair` with the instructions that stand once checked. A second launch checked them (the section "Checked at the second launch", at the end) and found them standing, with two corrections to the wording of instructions 1 and 5, marked there. Nothing of the reading below changed.

I built nothing and ran no test. I read the gate's jar of the program (`tmp/gate-batch-44b/microgpt-compiled/run-MicroGptFlatQuick-vbdG/caches/analyzed_cache/XXXWhereVariableObjectWalk-35b38b03f8462ddbb3fe.jar`, the copy that the gate's microGPT step kept) with `javap`, and compiled the same program once on the base's code, `old-fortress.sh /home/user/fortress-base44b <a caches folder of my own> compile`, with `FORTRESS_LIBRARY=one`, to read its bytecode too.

## Red line 1: `tests/XXXWhereVariableObjectWalk.fss`, step 7, ClassCastException

**Not cleared.** The program ran compiled on the base: climb batch 44's gate, `explorations/compile-ladder/climb-batch-44/gate/suite-compiled/verdicts.tsv:385`, `PASS`; and R-869's note, written when the test was made, says that both its form and a trait's form 'run compiled, "w O" and "shelf O"'. On this tree it dies at `show()`, line 13, 'class XXXWhereVariableObjectWalk$O cannot be cast to class XXXWhereVariableObjectWalk$X?n?'. A valid program (`Specification/basic/trait-parameters.tex`, "Where Clauses"; the checker accepts it on both trees) that ran compiled dies compiled. That is what the gate is there to catch.

### What is the case

The program's `object W[\U\](u: U) where [\nat n\]{U extends {X[\n\]}}` calls `u.f()` on a value whose static type is the type variable `U`. `f` is declared in `T`; `X[\n\]` inherits it.

**On the base,** a dotted call without static arguments on a type variable took the team's path: `methodCall` wrote `invokeinterface` on the variable's own descriptor, `U`, under the team's note "BUG HERE ... forced to guess" (the base's `CodeGen.java:696-712`; only a call with static arguments went to the bound, `:8818-8822`; `rung-type-variable-receiver/REPORT.md:9`). The class loader then puts the type argument in `U`'s place and turns the opcode where the class is no interface (`runtimeSystem/MethodInstantiater.java:247-281`). The base's bytecode of `show`:

    6: getfield      "\\%u":LU;
    9: invokeinterface U.f:()Lfortress/FortressLibrary$String;

**On this tree,** rung G's first step (`211f87a304`, for R-1602) sends every dotted call on a type variable to the variable's bound that has the method, and casts the receiver to it (`CodeGen.java:8897-8903`, `typeVariableMethodOwner` at `:9198`, choosing as `intersectionMethodOwner` at `:9159`). The bounds come from the kind environment, a `where` clause's among them (`KindEnv.constraintBounds`, `KindEnv.scala:164-183`). Here the only bound is `X[\n\]`, and `n` is a where-clause variable. The bytecode of `show`:

    6: getfield      "\\%u":LU;
    9: checkcast     "XXXWhereVariableObjectWalk$X⟦n⟧"
   12: invokeinterface "XXXWhereVariableObjectWalk$X⟦n⟧".f:()Lfortress/FortressLibrary$String;

No class has that name. A template is instantiated at the declaration's own static parameters alone, `U` for `W`; a where-clause variable is in no template's list and gets no value (R-867's note, `FnNameInfo.java:99`). So the loader makes a class `X` at a static argument that is the letter `n`, and `O`, which extends `X[\1\]`, is not one. The right class to cast to and call through here is `T`, the bound's supertype that names no where-clause variable, as the checker's reading has `U <: X[\n\] <: T` and `f` lives in `T`'s interface. The code generator already has this device for a size that the checker opened: `supertypeNamingNoOpenedSize` (`CodeGen.java:10418`), "its nearest supertype that names none", used at a call and at a result (`:10212`, `:10276`); and `heldAboveDeclared` (`:9603`) gives no cast where a type names a where-clause variable, "which no class has".

**The fault is in the code, not the test.** The test asserts what the specification gives, and the program is on step 7's list since `0308671be8`, in the base.

### What each side had right

- **Rung G, its skeptic and the probe** (`perf-probes/dying-programs/REPORT.md`, section 2): the rule that a call on a type variable goes to the bound that has the method, and that no guess stays (P-204; the review judge's instruction 5). The rule stands; it is incomplete at one kind of bound. The probe's claim that "no program reaches" a fallback, since the checker reads the same bounds, was right about the bounds and wrong about the classes: a bound can be a trait type that no class has. The skeptic's `ReceiverPlaces` tried "a `where` clause's bound", at a type that names no where-clause variable.
- **The gate:** the line is a regression. It also saw what the record knew: R-869's note says the program ran compiled.
- **The review's repair** (`REPAIR-review.md:66`) said truly that its ruling does not touch this line and that it did not mend it.
- **The rung's documents claim nothing false:** `REPORT.md` of rung G says that the change keeps every listed program, which the run on its own tree showed; the program fell on the merged tree. Nothing was hidden.
  - Note of the record's landing, 2026-12-24: the run on the rung's own tree did not show this. The rung ran 4 programs of the list and its skeptic 99, each with a `typecase` or a `try`. The red line's program has neither, and by reading it needs no other rung's change to fail (`reviews/batch-44b-review.md`, section 2).

### The repair: the instructions

For the repair on the merged tree (`batch-roles/repair.md`). It edits the compiler's Java and Scala, so the whole gate runs after it (`judge-tree.md:41`). Line numbers are those of `aa4dd763c2`, which are HEAD's: nothing under `ProjectFortress/` changed since.

1. **Test first.** `ProjectFortress/compiler_tests/WhereVariableBoundReceiverCompiled.fss` with a `.test` of `link`, `run` and `run_out_contains=PASS`, as `TypeVariableReceiverGenericMethod.test` has it. The two forms that R-869's note says ran compiled on the base, each asserted:

       trait T
         f(): String
       end
       trait X[\nat n\] extends {T} end
       object O extends {X[\1\]}
         f() = "O"
       end
       object W[\U\](u: U) where [\nat n\]{U extends {X[\n\]}}
         show(): String = "w" || u.f()
       end
       trait Shelf[\U\] where [\nat n\]{U extends {X[\n\]}}
         show(u: U): String = "shelf " || u.f()
       end
       object S[\U\](u: U) extends Shelf[\U\] end

   with `assert(W[\O\](O).show() = "wO", ...)` and `assert(S[\O\](O).show(O) = "shelf O", ...)`, then `println("PASS")`. See it fail on this tree at the run with `ClassCastException`, as the gate's line (`tmp/gate-batch-44b/suite-compiled/one/raw/tests/XXXWhereVariableObjectWalk.fss.run`). The record gives the trait's header and that 'shelf O' ran compiled, not its method's body (R-869's note; `coordinator/ledger-pass/evidence/c-run2/c26/cold-read.md:71`), so the body above is the object's form moved into the trait. If the checker refuses it, try the method as `show(): String = "shelf " || item().f()` over an abstract `item(): U` that `S` defines; keep the trait's case only in a form that runs on the base's code (`old-fortress.sh $BASE_BUILD <a caches folder of your own> compile`, with `FORTRESS_LIBRARY=one`, then `run`), and say in `REPAIR-gate.md` which form it is. The object's case alone is the red line, and stands whatever the trait's form does.

2. **The kind environment says which bindings a `where` clause made.** `KindBinding` (`KindEnv.scala:283`) is made only in `KindEnv.scala`. Give it a third field, false by default, true for the bindings that `extractNodeBindings` makes from `WhereBinding`s (`:197-211`), kept where `constraintBounds` rebinds a declared variable with more bounds (`:179`, from the binding that `scope.lookup(n)` found). Add `def isWhereVariable(x: Name): Boolean` beside `staticParam` (`:88`): whether the binding found for `x` has the flag. Rests on: `extractNodeBindings` is where a where-clause variable becomes a static parameter, and nothing else marks it; the precedent `KindEnv.markExact`/`isExact` (`:118-125`) marks a static parameter's property the other way, by an identity set, which the rule of one unit (the batch's message, "One JVM compiles many programs") speaks against for new state.

3. **A bound that names a where-clause variable gives way to its nearest supertypes that name none.** In `typeVariableMethodOwner` (`CodeGen.java:9198`), after the bounds are gathered and before `intersectionMethodOwner` chooses: for each bound that names a where-clause variable, put in its place its nearest supertypes that name none, found as `supertypeNamingNoOpenedSize` (`:10418`) finds them, breadth-first along the extends clauses with the static arguments put in, without going above one that names none. Factor that search over the predicate, so that the two have one body; `namesOpenedSize` (`:10341`) stays its predicate. "Names a where-clause variable" is a visitor over the type like `namesStaticParameterOfContext` (`:10401`), on `VarType`, `IntRef` and `BoolRef`, answering true where `typeAnalyzer.env().isWhereVariable(name)` is. Where the replacement leaves no bound that has the method, the existing refusals stand ('Can't find a trait among the bounds', 'Can't find the owner of'): a compile that stops is right where the method lives only in a class that cannot be named; no guess comes back (the review judge's instruction 5). Rests on: the bytecode above; R-867's note on what a template substitutes; `supertypeNamingNoOpenedSize`'s comment, the same device for the same reason.

4. **`ant compileAll`**, then `explorations/coordinator/tools/library-build.sh`, then compare the libraries with what this gate made from nothing out of the same code, before a new gate writes over it:

       python3 -I explorations/coordinator/tools/library-same.py prelude=tmp/gate-batch-44b/from-nothing/prelude,default_repository/caches one=tmp/gate-batch-44b/from-nothing/one,default_repository/caches-one

   I expect no difference: the library's calls on type variables that the probe lists (`matrix(v)`, `assign(v: T)`, `RangeInternals`) have bounds that name no where-clause variable. If a class differs, name the method and show why the new one is right; if you cannot, commit nothing of step 3 and report it.

5. **Run:** the new test; `compiler_tests/TypeVariableReceiverGenericMethod`, `XXXMethodThroughTypeVariableBound`, `XXXWhereVariableCallCompiled` (R-867; I expect it unchanged, 'wrong name' at `g`), `TypeClauseBoundMemberCall`, `CondParentOverload`, and the tests of `compiler_tests/` whose names hold `Where`; `one_library_tests/CondExtendInheritedMember`; `tests/XXXWhereVariableObjectWalk.fss` and `tests/ZZOneGetterWalk.fss` compiled against the one library, as step 7 runs them: `explorations/coordinator/tools/after-repair/step7-again.py tmp/gate-batch-44b/suite-compiled tmp/gate-batch-44b/out/suite-compiled tmp/repair-gate/step7 tests/XXXWhereVariableObjectWalk.fss tests/ZZOneGetterWalk.fss`, detached (`repair.md`, "Test files"). Then `explorations/coordinator/tools/after-repair/stages-fit.sh`, and refresh what it names in the same commit.

6. **The record.** `REPAIR-gate.md` in this folder, and the commits in `RECORD.md`. The FACTS lines that cite `CodeGen.java` or `KindEnv.scala` lines that move, through `record.py set`, as `REPAIR-review.md` did. No row closes: R-867 and R-869 stay as they are; the new test guards this call's form.

### Found beside it, older than the batch

- **A method declared in the sized trait itself** (`f` in `X[\nat n\]`, not in `T`) has no class to be called through from a where-clause bound: after the repair the compile stops with the existing message; before it, the program dies as this line does. It is of R-867's and R-869's family, where-clause variables that no template carries, and is the next batch's, with a row if nobody writes it then. No test asks for it today.
- `namesStaticParameterOfContext` (`CodeGen.java:10399-10400`) says that a type variable or a size in a type can only be "a static parameter of the code that holds it"; a where-clause variable is another, so `rttiOfStaticArg` (`:10361`) would ask the class loader for a where-clause variable's descriptor. No program of the suites reaches it; read, not run.

### Checked at the second launch

The second launch of this judge, after `2117e98153`, read the instructions against the tree and the record before it changed the decision. It built nothing and ran no test.

- **The line is still the one red line, and still a fault.** The gate's `tmp/gate-batch-44b/out/suite-compiled/verdicts.tsv:414` has `FAIL run exit 1: java.lang.ClassCastException` for the program, and its raw run names `show?(XXXWhereVariableObjectWalk.fss:13)` with the cast to `X?n?`. Climb batch 44's gate ran it `PASS` (`explorations/compile-ladder/climb-batch-44/gate/suite-compiled/verdicts.tsv:385`). The review's repair said that it did not mend it (`REPAIR-review.md:66`), so this is the first ruling on the line, not a second repair of the same kind: the review's repair touched the bounds with which a type's members are read (`f54c946765`), not the class that a call on a type variable is cast to.
- **Every cited line stands at HEAD.** `CodeGen.java`: the call of `typeVariableMethodOwner` at `:8897-8903`, `intersectionMethodOwner` at `:9159`, `typeVariableMethodOwner` at `:9198-9209` (it reads the bounds from `typeAnalyzer.env().staticParam`, and throws 'Can't find a trait among the bounds' where none is), `heldAboveDeclared` and its comment at `:9600-9606`, the two uses of `supertypeNamingNoOpenedSize` at `:10212` and `:10276`, `namesOpenedSize` at `:10341`, `rttiOfStaticArg` at `:10361`, `namesStaticParameterOfContext` at `:10399-10408` (a visitor on `VarType`, `IntRef` and `BoolRef`, as instruction 3 has it), `supertypeNamingNoOpenedSize` at `:10418-10448` (breadth-first along `extendsTypes` with a `StaticTypeReplacer`, stopping at a type that names none, then the minimal one with the most static arguments). `KindEnv.scala`: `staticParam` at `:88`, `markExact`/`isExact` at `:118-125`, `constraintBounds` at `:164-183` with the rebinding at `:179` from `scope.lookup(n)`, `extractNodeBindings` at `:186-217` with the `WhereBinding` cases at `:197-211`, `case class KindBinding(name: Name, sparam: StaticParam)` at `:283-284`. `grep -rn "KindBinding(" ProjectFortress/src` finds no construction outside `KindEnv.scala`, as instruction 2 says. `FnNameInfo.java:95-99`: a function's template carries `x.getHeader().getStaticParams()` and the trait's, and no where-clause variable (R-867's note). `MethodInstantiater.java:247-252`: the loader turns an `invokeinterface` whose owner it renamed.
- **The tests and tools that the instructions name exist:** `compiler_tests/TypeVariableReceiverGenericMethod` (its `.test` is `link`, `run`, `run_out_contains=PASS`), `XXXMethodThroughTypeVariableBound`, `XXXWhereVariableCallCompiled`, `TypeClauseBoundMemberCall`, `CondParentOverload`; `one_library_tests/CondExtendInheritedMember`; `tests/ZZOneGetterWalk.fss` (step 7 ran it `PASS`, `verdicts.tsv:417`); `after-repair/stages-fit.sh`, `after-repair/step7-again.py`, `tools/library-same.py`; `tmp/gate-batch-44b/from-nothing/prelude` and `one`. No `WhereVariableBoundReceiverCompiled` exists yet.
- **The probe's claim is as quoted:** `perf-probes/dying-programs/REPORT.md:23`, 'No program reaches that: the checker finds a method on a type variable only through its bounds that are trait types ... the same bounds that the code generator reads.' True of the bounds; the class that a bound names is another matter, as the bytecode shows. The earlier rung's skeptic tried a `where` clause's bound too, `held(): ZZ32 where { F extends Gen }` in `WhereShelf` (`compiler_tests/TypeVariableReceiverGenericMethod.fss:30-36`, `rung-type-variable-receiver/SKEPTIC.md:53`): a bound that names no where-clause variable, so it did not meet this case either.
- **Two corrections of wording,** marked in place: instruction 1's fallback for the trait's form, since the record gives the trait's header and not its method's body; and instruction 5 names `step7-again.py`, the command that `repair.md` gives for a step 7 program. Instruction 4's comparison runs before a new gate writes over `tmp/gate-batch-44b/from-nothing/`; those folders are there now.
- **No item for the curator.** The fix rests on P-204 and the review judge's instruction 5 (no guess at a call on a type variable), on R-867's note (what a template carries) and on the code generator's own device for a type that names what no class has (`supertypeNamingNoOpenedSize`). One answer remains, so it is work. The two findings under "Found beside it" are older than the batch and are the next batch's, as written.
