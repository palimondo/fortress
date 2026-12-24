<!-- The judge's ruling on climb batch 44b's merged tree, sent by the gate after the review's repair: one red line, tests/XXXWhereVariableObjectWalk compiled, a regression of rung G's first step, since a dotted call on a value of a type variable is cast to a bound that names a where-clause variable, which no class has. Decision: stop, since this is the gate after a repair; the repair that would mend it is written out as a settled fix. -->

# Climb batch 44b: the judge's ruling for the gate

Decision: **stop**, on tree `aa4dd763c2`. The one red line is a fault of the code, a regression of rung G's first step, and it cannot be cleared. This is the gate after the review's repair (`JUDGE-review.md`, `REPAIR-review.md`), and `batch-roles/judge-tree.md:36` leaves such a gate two decisions: `land` if every line is cleared, else `stop`. So the batch waits on the curator. The cause is found and the repair is small; it stands below as a settled fix, numbered, so that one word starts it.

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

### The repair, as a settled fix

For the curator's go. It edits the compiler's Java and Scala, so the whole gate runs after it (`judge-tree.md:41`). Line numbers are those of `aa4dd763c2`.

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

   with `assert(W[\O\](O).show() = "wO", ...)` and `assert(S[\O\](O).show(O) = "shelf O", ...)`, then `println("PASS")`. See it fail on this tree at the run with `ClassCastException`, as the gate's line (`tmp/gate-batch-44b/suite-compiled/one/raw/tests/XXXWhereVariableObjectWalk.fss.run`). If the trait's form as written here is refused by the checker, write it as R-869's note has it, a trait whose method reads a field of the object; the form must have run on the base.

2. **The kind environment says which bindings a `where` clause made.** `KindBinding` (`KindEnv.scala:283`) is made only in `KindEnv.scala`. Give it a third field, false by default, true for the bindings that `extractNodeBindings` makes from `WhereBinding`s (`:197-211`), kept where `constraintBounds` rebinds a declared variable with more bounds (`:179`, from the binding that `scope.lookup(n)` found). Add `def isWhereVariable(x: Name): Boolean` beside `staticParam` (`:88`): whether the binding found for `x` has the flag. Rests on: `extractNodeBindings` is where a where-clause variable becomes a static parameter, and nothing else marks it; the precedent `KindEnv.markExact`/`isExact` (`:118-125`) marks a static parameter's property the other way, by an identity set, which the rule of one unit (the batch's message, "One JVM compiles many programs") speaks against for new state.

3. **A bound that names a where-clause variable gives way to its nearest supertypes that name none.** In `typeVariableMethodOwner` (`CodeGen.java:9198`), after the bounds are gathered and before `intersectionMethodOwner` chooses: for each bound that names a where-clause variable, put in its place its nearest supertypes that name none, found as `supertypeNamingNoOpenedSize` (`:10418`) finds them, breadth-first along the extends clauses with the static arguments put in, without going above one that names none. Factor that search over the predicate, so that the two have one body; `namesOpenedSize` (`:10341`) stays its predicate. "Names a where-clause variable" is a visitor over the type like `namesStaticParameterOfContext` (`:10401`), on `VarType`, `IntRef` and `BoolRef`, answering true where `typeAnalyzer.env().isWhereVariable(name)` is. Where the replacement leaves no bound that has the method, the existing refusals stand ('Can't find a trait among the bounds', 'Can't find the owner of'): a compile that stops is right where the method lives only in a class that cannot be named; no guess comes back (the review judge's instruction 5). Rests on: the bytecode above; R-867's note on what a template substitutes; `supertypeNamingNoOpenedSize`'s comment, the same device for the same reason.

4. **`ant compileAll`**, then `explorations/coordinator/tools/library-build.sh`, then compare the libraries with what this gate made from nothing out of the same code, before a new gate writes over it:

       python3 -I explorations/coordinator/tools/library-same.py prelude=tmp/gate-batch-44b/from-nothing/prelude,default_repository/caches one=tmp/gate-batch-44b/from-nothing/one,default_repository/caches-one

   I expect no difference: the library's calls on type variables that the probe lists (`matrix(v)`, `assign(v: T)`, `RangeInternals`) have bounds that name no where-clause variable. If a class differs, name the method and show why the new one is right; if you cannot, commit nothing of step 3 and report it.

5. **Run:** the new test; `compiler_tests/TypeVariableReceiverGenericMethod`, `XXXMethodThroughTypeVariableBound`, `XXXWhereVariableCallCompiled` (R-867; I expect it unchanged, 'wrong name' at `g`), `TypeClauseBoundMemberCall`, `CondParentOverload`, and the tests of `compiler_tests/` whose names hold `Where`; `one_library_tests/CondExtendInheritedMember`; `tests/XXXWhereVariableObjectWalk.fss` and `tests/ZZOneGetterWalk.fss` compiled against the one library, as step 7 runs them. Then `explorations/coordinator/tools/after-repair/stages-fit.sh`, and refresh what it names in the same commit.

6. **The record.** `REPAIR-gate.md` in this folder, and the commits in `RECORD.md`. The FACTS lines that cite `CodeGen.java` or `KindEnv.scala` lines that move, through `record.py set`, as `REPAIR-review.md` did. No row closes: R-867 and R-869 stay as they are; the new test guards this call's form.

### Found beside it, older than the batch

- **A method declared in the sized trait itself** (`f` in `X[\nat n\]`, not in `T`) has no class to be called through from a where-clause bound: after the repair the compile stops with the existing message; before it, the program dies as this line does. It is of R-867's and R-869's family, where-clause variables that no template carries, and is the next batch's, with a row if nobody writes it then. No test asks for it today.
- `namesStaticParameterOfContext` (`CodeGen.java:10399-10400`) says that a type variable or a size in a type can only be "a static parameter of the code that holds it"; a where-clause variable is another, so `rttiOfStaticArg` (`:10361`) would ask the class loader for a where-clause variable's descriptor. No program of the suites reaches it; read, not run.
