# Rung Q (`rung-refused-names-and-kinds`): a getter's naked name, a name twice, a size as a type, a modifier without a meaning

Climb batch 45, run 1. The base is `4b11603bae`. The commits, one for each step: `6eb4914886` (2, a name twice), `24376ef956` (1, a getter's name), `888e42a53c` (3, a size as a type), `41b2fbf738` (4, the variance modifiers); the last one splits a neighbour test, adds step 7's lines and holds this report. The skeptic's: `da74802046` (the words in an object expression), `abf3f5864b` (the variance test), `ca80e79304` (a member and a size parameter of its type). Source paths are under `ProjectFortress/src/com/sun/fortress/`: `scala_src/disambiguator/ExprDisambiguator.scala`, `compiler/disambiguator/TypeDisambiguator.java`, `scala_src/typechecker/VarianceChecker.scala`. `harness-one.sh` is `explorations/compile-ladder/rung-inference-walk/harness-one.sh`, `junit.sh` is `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`.

## 1. A getter's or a setter's name without a receiver

**Wrong.** Beside a top-level `v: ZZ32 = 7`, `own(): ZZ32 = v` in an object with `getter v(): ZZ32 = 1` was accepted, died under walk and read 7 compiled (R-1703).

**The text.** `Specification/basic/declarations.tex`, "Reach and Scope of Declarations", the first condition of shadowing: "The first declaration is a field or dotted method declaration in a trait declaration, object declaration or object expression contained strictly within the reach of the second declaration". The team's note in `Specification/basic/traits.tex:438-440`, "Method Declarations": "Getters must always be called with the special syntax: receiver.getterName". The team's `compiler_tests/Compiled6.x.fss:29` marks `println y` for an object's own `getter y()` with "No".

**The change.** `ExprDisambiguator.extendWithAccessors` (`:812`) puts the names of the getters and setters that a trait, an object or an object expression declares or inherits, an inherited field's among them, into the environment of its body, all but a field of the type's own. A naked reference that finds one is the error, 'Variable v is not defined here: a getter or a setter is named only through a receiver, as self.v.' Inside an object expression that the type's body holds, whose `self` has no `v`, the words are 'as o.v with o = self bound outside the object expression' (the skeptic's repair, also for a trait's field). With written static arguments it is 'Function k is not defined here: a getter or a setter has its name, and it takes no static arguments.' The way is that of a trait's own fields since climb batch 44 (`traitFields`): in scope to shadow, told from another binding by the identity of the declaration. A parameter, a local variable, a generator's variable, a local function (`HidingFnEnv`, `:778`), and an object expression's own field or dotted method of the name are found first, and stay right. The question whether a declaration repeats a name (`declaredVariable`, `:847`) looks past the getter to what it hides, so what was 'already declared' beside a getter stays so, and what was not stays accepted.

**What it covers beyond the section's example.** The name is refused also where the enclosing name is

- a size parameter of the type: `object Sized[\nat n\] getter n(): ZZ32 = n end`. On the base it dies on both paths, walk 'ClassCastException: FInt cannot be cast to Fcn', compiled 'NoSuchMethodError ... Sized?4?.4?()'. The declaration of the getter is now refused itself (section 2, "A member and a size parameter of its type");
- a local variable around an object expression that has the getter;
- nothing at all. This was refused before, 'Variable v is not defined.', and has the better words now.

**The team's tests.** `XXX6x.test` and `XXX6z.test` compare the whole message, so eight lines are respelled. The places, the count and the refusal are the same:

| file, lines | before | after |
|---|---|---|
| `compiler_tests/XXX6x.test:15, 17`, `XXX6z.test:15, 17` | `\ Variable z is not defined.\n\` | `\ Variable z is not defined here: a getter or a setter is named only through a receiver, as self.z.\n\` |
| `compiler_tests/XXX6x.test:19, 21`, `XXX6z.test:19, 21` | `\ Variable y is not defined.\n\` | the same with `y` |

**The tests.** `tests/XXXGetterNamedNakedRefusedWalk` is promoted to `tests/GetterNamedNakedRefusedWalk`, with eight references in place of three. The neighbours that stay accepted: `tests/GetterNameBesideLocalWalk` (a parameter, a local variable, a local function, a generator's variable, a function expression's parameter, a field of the type's own named as its getter) and `tests/GetterNameInObjectExpressionWalk` (an object expression's own field and method; a getter of an object expression with the name of a size parameter of the function around it, and a field with the name of its object's type parameter; walk only, since the code generator has no object expressions).

## 2. Two parameters of one name

**Wrong.** `second(x: ZZ32, x: ZZ32): ZZ32 = x` ran (R-852).

**The text.** The same section: "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other". No condition of shadowing lets a parameter shadow another.

`Specification/basic/functions.tex`, "Function Declarations", says it outright of a function's parameters: "No two bindings may have the same identifier."

**The change.** `extractParamNames` answers a list. `checkForDoubles` (`:969`) refuses each name of a list that an earlier one of it has, at the second, with the place of the first: 'Variable x is already declared at F.fss:5:8.' It takes the place of the pair loops of `checkForShadowingVars`, which read a set, so could never find two, and never reached the last name. It is asked for the parameters of a function, a method and a function expression, for the value parameters of an object or a trait ('Field p is already declared at ...'), and for the names of one generator clause. `_` may repeat.

**Two cases beside value parameters.** A size, bool or unit parameter and a value parameter of one name, as `size[\nat n\](n: ZZ32)`, are refused too, since "`nat` parameters ... are also declared in the value namespace" (`declarations.tex`, "Namespaces"). A type parameter is not, so `f[\X\](X: ZZ32)` stays valid. The names of a generator, `(g, g) <- pairs()`, went into a set in the same way (`bindInListGenClauses`).

**A member and a size parameter of its type (the skeptic's repair).** `object S[\nat n\](n: ZZ32)`, and a field, a getter, a setter or a dotted method `n` of a trait or an object with a size, bool or unit parameter `n`, are refused at the member: 'Member n is already declared at F.fss:5:12, as a static parameter of its type.' (`checkMembersBesideStatics`, `:1026`). The reach of both is that one declaration, and a member shadows only what the declaration of its type stands strictly within the reach of. Before, an instance of such an object died under walk with a ClassCastException. An object expression's member may have the name of a size parameter of the function around it. Test: `tests/MemberNamedAsSizeParameterRefused`. `SKEPTIC.md` has both readings of the text.

**The tests.** `tests/TwoParametersOfOneNameRefused`, promoted from its expected failure, with eight declarations. Accepted: `tests/UnderscoreParametersWalk`.

## 3. A size or bool parameter where a type stands

**Wrong.** `object Held[\nat q\](x: q) end` loaded, and a method's parameter so typed stopped both paths with a ClassCastException (R-1730).

**The text.** `Specification/basic/trait-parameters.tex:89-97`: "A `nat` parameter may be used to instantiate other `nat` parameters, or to appear in any context that a variable of type NN32 can appear". "Bool Parameters" (`:143-155`) says the same of a bool, "Dimension and Unit Parameters" of a dimension and a unit.

**The change.** `TypeDisambiguator.handleTypeName` asks the parameter's kind (`refuseOtherKind`, `:543`): 'q is undefined here: it is a nat parameter, and only a type or a type parameter can stand here.' A static argument that is a bare name is parsed as a type whatever it names, so `forTypeArg` (`:587`) makes a size's name the size argument that it is without reading it as a type, as `forTypeArgOnly` did after the reading. Where the generic type's own parameter is a type parameter, `Box[\s\]` for `Box[\T\]`, the size is refused (`updateStaticArg`, `:639`).

**An `opr` parameter** cannot stand there: its name is an operator, and the parser refuses it where a type stands, 'Syntax Error' (`m(x: OP)` in `trait A[\opr OP\]`, run on the base). So no step was needed. A `dim` and a `unit` parameter are refused alike. Units in a type, `RR64 D`, are another node and are untouched.

**The tests.** `tests/SizeParameterAsTypeRefused`, promoted, with ten places: an object's and a method's parameter, a result, a tuple type, an arrow type, a static argument, a bound, a bool's, a local variable's type and a typecase clause's. A `where` clause's variables stay accepted: `tests/NatOpenWalk` (a size's), `tests/OpenTypeWalk` (a type's), `tests/whereTest`.

## 4. The variance modifiers

**Wrong.** `idy[\covariant T\](x: T): T = x` compiled, and nothing read the modifier (R-1712).

**The text.** `Documentation/Specification/Prose/Language/types.tick:322-323`: "A static parameter of a trait declaration may be declared with the `covariant` modifier." `Papers/Variance/lang.tex:122-123`: "A method may have type parameters as well, but they have both lower and upper bounds."

**The change, and why not the section's place.** The section names `VarianceChecker` for functions, methods and aliases. It cannot see a component's alias: `TypeAliasExpander.expand` drops the alias declarations before the checker runs. So the rule moved, for every declaration, to `TypeDisambiguator.refuseVariance` (`:177`), which `forObjectDecl`, `forFnDecl` and `forTypeAlias` ask, each with its static parameters at hand. `VarianceChecker.verifyObject`, climb batch 44's copy for objects, is deleted, and its message is the same, letter for letter. One place decides (P-204), and no new pass goes over the tree (P-148). It also covers an api's functions, a local function and an object expression's methods.

**What differs from the copy that it replaces:** walk refuses the modifier too, on an object as well, since both paths run the name binding. `bin/fortress` on `compiler_tests/VarianceOfFunctionParameter.fss` prints the same errors as `fortress compile`. The section says "compiled". No program of the tree is hit, and the text knows no path on which the modifier is right.

**The setter of a mutable field.** `verifyVarDecl` now asks `NodeUtil.declaresGetter` and `declaresSetter`. No program can show a difference: the parser refuses `var` on a trait's field, 'var cannot modify fields in a trait in a component.' and 'var cannot modify fields in an API.', and `a: A := 3` in a trait is a syntax error. So a trait's only mutable field is a `settable` one, which the old reading knew. The test that the section asks for, `compiler_tests/XXXVarianceMutableField.test`, holds the refusal of a covariant parameter there and the acceptance of a contravariant one in a hidden field. It passes on the base too. No test held the refusal before.

**The tests.** `compiler_tests/XXXVarianceOfFunctionParameter.test`: a function, a second parameter of one, an abstract method, a functional method, an object's method, a type alias, a local function, a method of an object expression. Accepted, on a trait: the team's `VarianceTest.test` (nine programs) and `VarianceSizeParameter.test`.

## The failing runs, on the base's build

`harness-one.sh <scratch> GetterNamedNakedRefusedWalk.fss .test TwoParametersOfOneNameRefused.fss .test SizeParameterAsTypeRefused.fss .test GetterNameBesideLocalWalk.fss UnderscoreParametersWalk.fss`:

    Expected failure: GetterNamedNakedRefusedWalk, TwoParametersOfOneNameRefused and SizeParameterAsTypeRefused are red, 'did not satisfy load_exception_matches' or 'Missing expected refusal at load'; GetterNameBesideLocalWalk and UnderscoreParametersWalk pass on the old code too
    . interpret .../SizeParameterAsTypeRefused
    a size parameter as a type accepted
     Missing expected refusal at load
    F. interpret .../TwoParametersOfOneNameRefused
     Refused at load, but did not satisfy load_exception_matches
    F. interpret .../GetterNamedNakedRefusedWalk
     Refused at load, but did not satisfy load_exception_matches
        Variable alone is not defined.
    Tests run: 5,  Failures: 3,  Errors: 0

`TwoParametersOfOneNameRefused` was refused there for its object alone, by walk's overloading check ('Overloading of p()...'); its functions were accepted. `ONE_JVM=1 junit.sh v1base ProjectFortress/compiler_tests XXXVarianceOfFunctionParameter.test XXXVarianceMutableField.test`:

    Expected failure: XXXVarianceOfFunctionParameter.test and XXXVarianceMutableField.test are red, 'Saw wrong failure' for the compile: ...
    . compile ProjectFortress/compiler_tests/VarianceOfFunctionParameter
     Saw failure, but did not satisfy compile_err_WImatches
    F. compile ProjectFortress/compiler_tests/VarianceMutableField ...
        var cannot modify fields in a trait in a component.
    Tests run: 2,  Failures: 2,  Errors: 0

The second failed in another way than the call said: its first form had `var` fields, which the parser refuses (section 4). It was rewritten with `settable`.

## The passing runs, on the final code

- `harness-one.sh` on the seven tests above and on `NakedTraitFieldRefusedWalk`, `TraitFieldThroughReceiverWalk`, `NatOpenWalk`, `whereTest`, `OpenTypeWalk`, the three `DottedMethod...` tests, `LocalFunctionNamedLikeTopLevelRefused`, `TypeAliasDeclaredTwiceRefused`, `HiddenFieldBesideFunctionalMethod` and `setterTest`: "OK (17 tests)". After the split of the neighbour test: "OK (2 tests)".
- `ONE_JVM=1 junit.sh last ProjectFortress/compiler_tests` on the variance tests, `XXX6x`, `XXX6z`, `ExplicitGetterOfField`, `XXXAccessorTypeNotFieldType`, `AccessorTypeWhereBound`, `AbstractFieldDefined`, `DottedMethodShadowsVariable`, `XXXFieldInitializerShadowedNameRefused`, `BoolStaticArgMethodWrittenLink`, `NatOpenRun` and `ComprisesWhereMemberCompiled`: "OK (34 tests)".
- `explorations/coordinator/tools/suite-compiled/run.sh` on a list of five: "LISTED 5 PASS 5 FAIL 0". The five join `explorations/compile-ladder/gate/suite-compiled.tsv`: `GetterNamedNakedRefusedWalk`, `GetterNameBesideLocalWalk`, `TwoParametersOfOneNameRefused`, `UnderscoreParametersWalk`, `SizeParameterAsTypeRefused`.
- Both libraries compile (`library-build.sh`, `EXIT=0`).
- `ant testOnly -DtestPattern=MethodSizeJUTest`, since the walk of `ExprDisambiguator` grew: "BUILD SUCCESSFUL".

## Whom the steps refuse

Nobody, but the tests of the rules. `fortress disambiguate`, in one JVM, went over every `.fss` file of these folders and reported each line that holds one of the new messages: `Library/`, `LibraryBuiltin/`, `tests/`, `test_library/`, `one_library_tests/`, `not_passing_yet/`, `SpecData/` (1,882 files, the one library), `demos/` (62), `compiler_tests/`, `library_tests/`, `parser_tests/`, `other_compiler_tests/` (1,471, the prelude), microGPT's three programs with their vocabularies, and the APL folder. The hits outside the tests of the four rules:

- `Library/Avl.fss`, 25 places, and `not_passing_yet/getterUsedNotApplied.fss`, one: the base refuses both at the same places, 'Variable key is not defined.'; only the words change. No program and no test imports `Avl`. Left alone.
- `compiler_tests/Compiled6.x.fss` and `Compiled6.z.fss`: section 1.

`MicroGptApl.fss` was checked with `fortress typecheck`, which accepts it, since `disambiguate` stops on it (NEW-Q-1 below). The sweep covers inherited getters from other files, which the planner's text search did not. Its limit: a file that an earlier phase refuses is not read to its end.

## The checker's time

The count stage, one run each, one after the other, on 4 processors (Intel Xeon 2.10GHz, family 6, model 207), booted 2026-12-23 14:38:23, JDK 25, `FORTRESS_THREADS=1`, beside the batch at a load of 13.6: the base 153 s and 155 s of processor time, the change 225 s and 171 s. The processor time differs by a tenth, which is noise, so there is nothing to mend. The two tables are the same, total 0, no crash, and so are the two `run.txt`.

## Decisions

1. **A getter's name stays in scope, and a naked reference to it is the error.** Not taken: hiding the outer name, as a dotted method's is hidden. The name would then stand for nothing, and the place would have to be found again for the words. Decided by the way of a trait's fields (`traitFields`) and by the section's words.
2. **The same words where nothing else has the name.** Not taken: 'Variable v is not defined.' there, which would leave the eight lines of the team's two tests. Decided by "with words that say what to write": the fault and its repair are the same. `NakedTraitFieldRefusedWalk` does so too.
3. **A setter counts as a getter does.** Decided by the text: both are dotted method declarations.
4. **A getter's name does not hide a size parameter of its type: the skeptic's repair refuses the two together,** at the getter, as a size parameter and a value parameter of one function are refused (5). The worker had the getter hide it, with the reference refused alone.
5. **A size parameter beside a value parameter of its name is refused, a type parameter is not.** Decided by `declarations.tex`, "Namespaces".
6. **The names of one generator are checked with the parameters.** The same set hid the second name.
7. **The variance rule stands in the name binding, for objects too.** Not taken: a pass of `VarianceChecker` over every declaration, with the alias's part elsewhere. Decided by P-204 and P-148 and by the phase order (section 4).
8. **`scan` in `VarianceChecker` still stops at the first wrong trait.** Out of the section.

## Sentences of the specification that the change makes false

None. `Specification/basic/trait-parameters.tex:528-534` and `advanced-lib/numbers-advanced.tex:27` speak of a trait's parameter. `grep -rn "covariant\|naked" Specification --include=*.tex` was read.

## Defects

- **NEW-Q-1**, new: `fortress disambiguate` stops on a component that imports a DSL grammar, with a `MacroError`; `fortress grammar` reads the same component. The same on the base's code, for `syntax_abstraction_tests/ForUse.fss`. `one_library_tests/XXXGrammarImportDisambiguate`, seen green as an expected failure, "OK Saw expected exception", and red for one run with the command `grammar` in its place, "Saw wrong failure. grammar"; beside `GrammarParenGapUse.test` in one JVM, "OK (4 tests)".

- **NEW-Q-2**, new, found by the skeptic: neither path takes an object with two value parameters named `_`, `object Pair(_: ZZ32, _: ZZ32)`. Walk: 'Overloading of _() ... fails because their parameter lists have the same types'; compiled: 'Likely bug in static analysis, apparently malformed overload set not rejected for ...'. The same on the base's code.

## Points to report

- **Each declaration of the library, the tests, the demos or microGPT that a step refuses:** none that was accepted before, but the three expected failures and the test programs of the rules. The team's two tests `XXX6x.test` and `XXX6z.test` keep their refusals and have eight lines of expected words respelled (section 1).
