<!-- Verification of the checker hand-off report of the adversarial review of colliding JVM names (step 2 of README.md): each finding rerun, read in the code, checked against the record, with a verdict and a rank. -->
# The checker's hand-off: verdicts (2026-12-17)

Brief: step 2 of `README.md` beside this file, for `checker-handoff.md`. Worktree `/home/user/fortress-vchk`, detached at `f7a2751a93`, seeded from the base build `/home/user/fortress-base42` (`eb1d89df0c`). Its code is `main`'s, with R-1488's fix of task-class names; the reviewer's base `8b74a844c4` lacked it. JDK 25, `FORTRESS_THREADS=1`, the compiler's prelude. Each probe ran by `probes/chk-modes.sh` (three identity-hash modes, a fresh caches copy each) and under walk. Nothing in the original tree was changed.

## Verdicts

### Finding 1 (site 1): an overloaded function value fixes a static argument by the order of a set. Confirmed.

- `ChkOrInferA`: compiled `ZZ32` in all three modes, jars equal; walk `String`. `ChkOrInferB`: compiled `String`, walk `ZZ32`. `ChkOrInferFour`: compiled `ZZ32` in all modes; walk `String`. All as reported.
- `ChkOrInferFive`: here the default mode gives `ZZ32` (three more default compiles, each with fresh caches: `ZZ32` each time), `hashCode=0` gives `String`, `hashCode=3` gives `RR64`. The reviewer's tree gave `ZZ64` under the default and `String` under `hashCode=3`. So the answer follows the compile JVM's hashes, and also differs between two trees under one mode. This is stronger than the report says.
- The instance picks which declaration is passed. Under `hashCode=3`, `javap` shows the call passing the closure field `hh⟦Arrow⟦FRR64,FZZ32⟧⟧`, the `RR64` declaration (R-1420 names the mechanism, `CodeGen.declarationReceivedAt`).
- The code is as cited: `Formula.scala:567-572` returns the first solvable branch of `Or(cs)`; `TypeAnalyzer.scala:145-156` makes one branch per arrow of the intersection; inference variables carry `new Object()` ids (`NodeFactory.java:1166-1176`).
- The record: no ledger row holds it. R-559's route 3 (an overloaded function passed to `idy[\X\]`, X at the whole intersection) and R-1487 (the arrows' printed order, fixed) are neighbours, not this.
- Reach, narrowed: the report says the representation work makes five or more declarations of one name likely. The library already has them today: P-165 asks for one declaration per number type, and `FortressLibrary.fsi` declares `opr |self|` in at least seven types. What keeps microGPT out is that its higher-order calls have their domain fixed elsewhere (`each` takes `RR64 → RR64`; `v.map[\RR64\](exp)` fixes the element by its receiver, R-300). A generic higher-order function whose arrow domain no other argument fixes reaches it with any such library name.

What the language says. The specification fixes a type parameter mentioned inside a parameter's type "by the argument at that position, whose type must be a subtype of the parameter type of the instance" (`Specification/basic/inference.tex`, "The Static Arguments of a Call"). The type of `hh` is the intersection of its arrows (`Specification/basic/types-vals-vars.tex:414-416`), and an intersection is a subtype of each of its members (`:627-628`). So several instances satisfy that sentence, and the specification does not say which one the call takes. P-48 does not settle it: its unfixed cases are a parameter in the result type only, two arguments with no narrowest type, and dispatch at run time; and its instance, the bound `Object`, would not accept `hh`, since `hh` is not an `Object -> U`. P-181 does settle part: the order of declarations never decides which declaration a call names; "a rule of the language decides it, or the call is a static error". Here the instance decides which of `hh`'s declarations is passed, so both paths break P-181 today, and they also disagree (P-180). Settled: the order must not decide, and without a stated rule the call is a static error. Open, and the curator's to decide: whether to state a rule that picks one instance (none is in the specification, the papers or the record), or to keep the static error. Ordering the branches alone would still break P-181.

### Finding 2 (site 2): a getter read on a type variable of two bounds follows the bounds' written order. Confirmed, narrowed: it is R-1113.

- `ChkGetterBoundsAB` compiles and runs; `ChkGetterBoundsBA` is refused, 'Right-hand side has type Animal, but declared type is Dog.', in all modes. `ChkGetterBoundsRunAB`: compiled and walk `Dog`. `ChkGetterBoundsRunBA`: compiled `Animal`, walk `Dog`; jars equal across modes. All as reported.
- The code is as cited (`Common.scala:59-70`, `getters.min(Ordering.fromLessThan(smaller))`; `:102`, `Set(ts:_*)`).
- The report says no ledger row holds it. That is wrong. R-1113 holds this defect, with `compiler_tests/XXXGetterBoundOrderChecker.test` (`fld: ZZ32` and `fld: String`, refused in one order). What the probes add: the run's consequence, an instance reified at `Animal` where walk gives `Dog`, and a pair of comparable getter types, where the order-free answer is clear.
- The language: the specification types a field access by "the return type of its getter" (`Specification/basic/expressions/field-access.tex`), and says nothing of two getters. A bound `{ A, B }` is one intersection in either order, as R-1113 says. So the order dependence is a defect whichever answer is chosen.
- Reach: none in microGPT, as reported. No link to P-191 or P-192.

### Finding 3: a dotted method named as a value inside its trait dies compiled. Confirmed, narrowed: overloading and hashes play no part.

- `ChkTraitBodyName` compiles and dies in all three modes, `NoSuchMethodError` on a component-level `\=m{…:6…, …:7…}(Any)`; walk prints `O.k() = 1`. As reported.
- My probe with one declaration, `trait T  m(x: ZZ32): ZZ32 = 1  k(): ZZ32 = do f = m; f(3) end  end`, dies the same way: `NoSuchMethodError: 'FZZ32 VTraitBodyOne.\=…VTraitBodyOne,fss!5!3-22(FZZ32)'`. Walk prints `O.k() = 1`. So any dotted method, overloaded or not, named as a value inside its trait dies compiled. The code generator calls it as a top-level function of the component.
- A direct call `m(3)` inside the trait, with the two overloads, runs on both paths (`O.k() = 1`).
- The specification puts a dotted method's name in scope in its trait and the traits that extend it (`Specification/basic/declarations.tex:436-449`), so the program is valid.
- No ledger row holds it. R-1013 is the sibling: a functional method of a generic trait named as a value inside the trait.

### Finding 4 (site 6): an inferred meet of two upper bounds dies loading its instance. Confirmed, narrowed: a fifth route of R-559, not a new defect.

- `ChkMeetOrder` compiles and dies in all three modes, 'Unable to read serialized data for Intersection??'; jars equal. Walk stops the call at run time, 'Unification error: … Cannot unify B->ZZ32 … with S->FortressLibrary.ZZ32'. As reported.
- R-559 names four routes; this one, a parameter bounded from above by two arrow arguments, is not among them. The row should name it. Walk's refusal of a call that the checker accepts is a difference between the paths (P-180), not reviewed here.
- The claim that the intersection's order will then decide its class name cannot be run while the crash stands. It stays a suspicion.

### Site 3: the trait body's binding by name. Not confirmed: the code is as cited, and no effect is shown.

- `STypeEnv.scala:72-77` binds each method under its own name, and `NestedSTypeEnv` keeps the last (`:138-139`). The list comes from `dottedMethods.secondSet` (`Decls.scala:111`, `:157`).
- The one reader the report names, the getter test on `getMods`, is closed: a getter and a method of one name are refused first, on both paths (`ChkTraitBodyMods`, 'Getter/setter declarations should not be overloaded with method declarations.', rerun here). No run shows a different output.

### Site 4: candidates ordered by the full path, `declaredBefore` by the bare file name. Not confirmed: the code is as cited, and no effect is shown.

- `Functionals.scala:1022-1027` sorts by `s.getFileName`; `declaredBefore` (`:2108-2117`) compares `new File(...).getName`. The two orders can disagree across folders.
- The marking phase sorts the overloadings again (`OverloadRewriteVisitor.java:109`). No run was made, by the reviewer or here.

### Site 5: a typecase's union type in hash order. Not confirmed: the code is as cited (`Misc.scala:734-739`, a set then `toJavaSet`), and no run was made.

### The disambiguator's overloadings. Not confirmed: no run shows bytes that depend on them, as the report says.

## Ranked, confirmed findings

Wrong result:

1. Finding 1, an overloaded function value fixes a static argument, and so the declaration passed, by declaration order up to four arrows and by the compile JVM's hashes from five. Nearest to microGPT and the representation work: the library's names already have five or more declarations. It breaks P-181. The curator decides the rule, or the static error.
2. Finding 2, R-1113: a getter read on a type variable of two bounds follows the bounds' written order. A wrong instance, and a wrong refusal. No link to microGPT.

Crash:

3. Finding 4, R-559's fifth route: an inferred meet dies loading its instance. It dies in the class loader's loading of a generic instance, which P-192's work changes.
4. Finding 3: any dotted method named as a value inside its trait dies with `NoSuchMethodError`. No row holds it. It is broader than the report says, but not on microGPT's path.

Bytes only: none confirmed. Sites 3, 4 and 5 and the disambiguator's overloadings stay suspicions.

## For the ledger (README step 3)

- Finding 1: a new row.
- Finding 2: no new row. R-1113 gains the run probes `ChkGetterBoundsRunAB` and `ChkGetterBoundsRunBA`.
- Finding 3: a new row, with the one-declaration form as its reproducer.
- Finding 4: R-559 names a fifth route.

## Commands

- `probes/chk-modes.sh /home/user/fortress-vchk <probe> run` for each of the eleven probes, then `bin/fortress <probe>.fss` from the probes folder.
- `javap -c -p` of `ChkOrInferFive.class` from the `hashCode=3` compile.
- The two narrowing probes and three repeat compiles of `ChkOrInferFive` ran from `/home/user/fortress-vchk/tmp/v/` (scratch, not committed). Their sources are quoted above.
