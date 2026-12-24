# Walk: an import that hangs, an imported type of a library's name, and three calls

Rung L of climb batch 45, on 4b11603bae. All five steps are done, and each now gives the compiled path's answer (P-209). Rows R-1692, R-1731, R-1721, R-1728 and R-1738 close, and so does R-1665, which had the cause of the first. Every change lies under `interpreter/`, so the compiled path, the checker count and the distance do not move, and neither stage was run.

Line numbers are those of 6ba636bfd9.

## 1. What was wrong, what changed, and where

### Imports (R-1692, R-1731, R-1665)

After name binding walk's desugarer holds a table from each top-level name to what it is bound to, `rewrites`. `Driver.evalComponent` fills it from the imports, again and again until nothing changes. Its keys are names without their api, though name binding has by then put the api into every reference to an imported name. So:

- `import A.{ Foo, opr + }` gave `+` as a function and the library as a functional method. The two bindings were unequal, the name was dropped, and the import and the library put it back in the next round: no end (R-1692).
- `extends OwnBooleanApi.Boolean` was looked up as `Boolean`, and found the library's (R-1731).
- An operator that two on-demand imports bring, as a method and as a function, was dropped for good, and a call of it died, 'Expect all oprefs to be top level' (R-1665).

What changed:

- `DesugarerVisitor.injectAtTopLevel` (`interpreter/rewrite/DesugarerVisitor.java:469`): a name that is bound keeps its binding, since all bindings rewrite a reference alike, to the top level. So functions of one name join. Only a trait's binding says more, which trait it is, so it takes another kind's place; two different traits leave the name to neither. What is excluded so stays out, and a name that the source does not hold adds nothing. A name can now only go from unbound to bound to a trait's to excluded, so the loop ends. The two copies of the exclusion test in `Driver` are gone.
- `declaredBinding` (`:1498`): a name of an extends clause that name binding qualified is looked up in its own api, or in the component where the component exports that api. `Driver.java:195-202` hands each component the declarations of every api of the program. This is the team's own `TODO` at the place: "The map is not consistent; the stored names lack API qualifiers", "we've got to generalize this to qualified names".
- `newName` (`:333`): a variable or function reference that carries an api is one of that api's top level, as `forVarType` already read a type.

By the same lookup three more things work that did not: a method inherited through a trait of an api that the component does not import ('undefined variable'), a method inherited from a trait that an import's alias names, and a function or an object with parameters called by its alias ('Non-top-level reference to imported').

### A function that a field holds (R-1721)

The desugarer turns `g(3)` for a member `g` into the method call `self.g(3)`, unless `g` is in its set `arrows`. A value parameter of a written arrow type was in the set, a field of the body never. Now every field and every value parameter is in it, whatever its type (`DesugarerVisitor.java:1349`, `:1380`): a field is no method. The call then takes the value parameter's road, `Evaluator.juxtMemberSelection`. A field that holds no function is juxtaposed (`Evaluator.java:1558`, `holdsNoFunction`): `n(3)` for `n: ZZ32 = 4` is 12, as compiled, where walk died in the same way.

`h.f(3)`, a dotted call of a field from outside, stays refused on both paths, as R-91 has it: it is a method call. So the repair could not go into `DottedMethodApplication`, which the section names: there the two are one.

### A pair beside `self` (R-1728)

`MethodClosure.getNormalizedDomain` (`interpreter/evaluator/values/MethodClosure.java:70`) reads a functional method's parameters beside `self` as they are declared, and only a dotted method's one tuple parameter as its elements. The arguments beside `self` likewise stand as the call passes them (`conditionallyUnwrapTupledArgs`, `fixupArgCount`, there and in `OverloadedMethod`, `DottedMethodApplication`): without that, `m(O, p)` would take the pair apart and run the method of two parameters. `Constructor.parameterTypes`, a copy of the rule for one reader, is deleted; it did nothing otherwise than the new place, whose test is `Overload.MethodOverload.dotted`, the one that F-435 names. `Coercions.CoercedCall` passes the question to its target.

### Two generic functions of one domain at the written static arguments (R-1738)

`OverloadedFunction.Factory` already lets the declaration run whose declared domain lies strictly inside the other's. `declaredStrictlyInside` (`interpreter/evaluator/values/OverloadedFunction.java:4342`) answered no for lists of different lengths. The condition is gone: each domain is one type, the tuple of the parameter types, and `declaredInside` compares them so. `()` lies inside `Any`, and `(ZZ32, ZZ32)` too: `pr[\(ZZ32, ZZ32)\](z, z)` for `pr[\T\](x: T)` beside `pr[\T\](a: ZZ32, b: ZZ32)` had the same fault.

## 2. What governs it

- `Specification/basic/components/source-code.tex:186-196`: "It is a static error if a name specified by an import-unqualified statement is also declared by a top-level or functional method declaration in the importing component or API, ... unless all top-level or functional declarations for that name in the importing component or any of APIs ... form a valid set of overloaded declarations."
- The same, `:219`: "In this case, the alias (unqualified) must be used instead of the name declared by the actual imported declaration"; `:235`: the except clause "lists names that are *not* permitted to be used unqualified by that import-unqualified statement".
- `Specification/basic/declarations.tex:437-449`: a dotted method's "reach is the declaration of T and any trait or object declarations or object expressions that extend T".
- `Specification/basic/operators/juxtameaning.tex:21-26`: "if the left-hand-side expression is a function, juxtaposition performs function application; otherwise, juxtaposition performs the juxtaposition operator application."
- `Specification/basic/overloading.tex:185-190`: a functional method is "with the parameter self in the i-th position of the parameter type P"; `:199`: a declaration "is applicable to a call f(C) if ... C is a subtype of P". `:25`: "the most specific applicable declaration is chosen, if any".

## 3. The tests, failing and passing

The harness is `explorations/compile-ladder/rung-inference-walk/harness-one.sh`; the old code is the base build's, through `old-fortress.sh`.

The promoted four, before any edit:

    Expected failure: the four promoted tests fail, each with its row's message; ImportedTypeOfTwoApisWalk passes, a refusal that stays
    Overloading of mk[\T\](x:T) ... and mk[\T\]() ... fails because their parameter lists have the same types
    Attempt to extend object type Boolean, saw Local@0/0
    Unexpected method value FnExpr at ...BodyFieldOfArrowTypeAppliedWalk.fss:6.21 ZZ32->ZZ32 ... when invoking method $g given receiver Holder
    FAIL: J6/0:O pair =/= J5/0:T two; two arguments beside self
    Tests run: 5,  Failures: 4,  Errors: 0

The hang, `timeout -k 5 60 harness-one.sh ... ImportedOperatorNamedAsLibrarysWalk.fss`:

    Expected failure: ImportedOperatorNamedAsLibrarysWalk hangs in the loader: no verdict within a minute, rc 124
      at com.sun.fortress.interpreter.rewrite.DesugarerVisitor.injectAtTopLevel(DesugarerVisitor.java:450)
      at com.sun.fortress.interpreter.Driver.injectLibraryTraits(Driver.java:346)
      at com.sun.fortress.interpreter.Driver.evalComponent(Driver.java:205)
    Exit 124

The new cases on the old code:

    Expected failure: ImportExceptLibrarysWalk, ImportAliasTypeWalk and ImportAliasFunctionWalk hang too, rc 124
    ImportExceptLibrarysWalk rc=124 / ImportAliasTypeWalk rc=124 / ImportAliasFunctionWalk rc=124
    Expected failure: OnDemandOperatorMethodBesideFunctionWalk stops, '** bug! Expect all oprefs to be top level', rc 1; InheritedMethodUnimportedApiWalk stops, 'undefined variable [ring]', rc 1
    ** bug! Expect all oprefs to be top level        rc=1
    undefined variable [ring]                        rc=1
    Expected failure: ObjectExpressionFieldAppliedWalk under walk stops, 'Unexpected method value ... when invoking method', rc 1
    Unexpected method value FnExpr ... when invoking method   rc=1
    Expected failure on the old code: walk loads AbstractFunctionalTwoByPairWalk and prints loaded, where it should refuse it
    loaded   rc=0

One of them came from a second run: `ImportAliasFunctionWalk` first held an operator's alias too, which failed also after the change ('Failed to find any matching overload'). Name binding does not bind it, on either path (R-1181), so that case is now `XXXImportAliasOperatorWalk`. `BodyFieldOfArrowTypeAppliedWalk` lost its object expressions to `ObjectExpressionFieldAppliedWalk`, since the compiled path compiles none (R-375).

After the last edit of code, in one harness run of 287 tests, all of the above among them:

    OK (287 tests)

The 287 are the 181 tests of `tests/` that import anything, those that use `IN`, `||` with a tuple, `Relation` or `PrefixMap`, and those whose name speaks of functional, abstract, overriding, dotted or assumed-type methods. Left to the gate: the rest of the functional-method tests, whose methods take no tuple beside `self`. A second harness call read the trees from its cache: `OK (13 tests)`.

Compiled on the one library, each of the plain tests that a compile can take runs clean: `ImportedOperatorNamedAsLibrarysWalk`, `ImportExceptLibrarysWalk`, `ImportAliasTypeWalk`, `ImportedTypeNamedAsLibrarysWalk`, `InheritedMethodUnimportedApiWalk`, `OnDemandOperatorMethodBesideFunctionWalk`, `BodyFieldOfArrowTypeAppliedWalk`, `FunctionalPairBesideTwoParamsWalk`, `GenericNullaryBesideOneAtVoid` ('link rc=0', 'run rc=0' each), and `ImportedTypeOfTwoApisWalk` is refused with walk's message.

The two compiled expected failures, `fortress junit` on the base's compiler: `XXXImportAliasFunction` reports 'Saw expected failure', and red ('Did not see expected failure') with the alias left out of the program for one run; `XXXAbstractFunctionalTwoByPair` reports 'Saw expected failure'.

Four demos reach their end: `trips`, `BirdCount1n`, `mg`, `buffons`. `syntax_abstraction_tests/ForUse.fss`, which no walk suite runs, prints 'Ok, im done!'.

## 4. Points to report

**A program of the tests, the demos or the library whose load or answer changes: none found.** What was looked at:

- Walk's rewritten trees of the 42 library components that the related tests load, old code against new: the same text, but for `"NE"` twice, once in `Set` and once in `PrefixSet`, a name more in the list of functional methods that nothing reads (`ComponentWrapper.getFunctionals` has no caller for a component).
- The 287 tests and four demos above.

Programs of one kind are newly refused under walk: an object that defines an inherited abstract functional method of two parameters by one that takes a pair, or the other way round (`tests/AbstractFunctionalTwoByPairWalk.fss`). They leave the method undefined, so the specification refuses them (traits.tex, "Method Declarations"). No program of the tree is of this kind: only the library and `FunctionalPairBesideTwoParamsWalk` declare a functional method with a tuple parameter.

## 5. Defects found

- NEW-L-1: compiled, a function called by its import's alias dies (`compiler_tests/XXXImportAliasFunction.test`).
- NEW-L-2: the checker accepts the object that walk now refuses, and a call dies, `AbstractMethodError` (`compiler_tests/XXXAbstractFunctionalTwoByPair.test`).
- NEW-L-3: both paths refuse a type by its alias where the library has the type's own name (`tests/XXXImportAliasBesideLibrarysTypeWalk.fss`).
- NEW-L-4: both paths refuse a type imported by name beside another api, imported on demand, that has one of its name (`tests/XXXImportedTypeByNameHidesOnDemandWalk.fss`).
- R-1181 is narrower than it says: aliases of types and objects bind, those of variables and operators do not (`tests/XXXImportAliasOperatorWalk.fss`).
- `tests/XXXImportLocalCollision.fss` and `tests/XXXImportImportCollision2.fss`, two of the team's, tested nothing: each named its component without the `XXX`, so it failed with 'Component/API names must match their enclosing file names'. The first has its file's name now (`component ImportLocalCollision` became `component XXXImportLocalCollision`) and fails as R-1659 says, a component's own `U` beside an imported one. The second is as it was: its `import TestImports2.T` is no import of a name.

NEW-L-1 to NEW-L-4 lie in name binding, the checker and the code generator, outside this rung.

## 6. Decisions

1. **An extends clause's name is looked up by its api.** Not taken: the section's rules for the table keyed by bare names, by which a name that the import lists is that import's, and one that an except clause leaves out is not injected from that library. They repair R-1692 and R-1731, but the table still cannot hold an alias, whose declared name the tree carries, nor a trait of an api that the component does not import; both failed. What decided it: name binding has already resolved every reference, and the team's `TODO` at the place asks for this. What is excluded stays out, as the section says.
2. **The field's repair stands in the desugarer, not in `DottedMethodApplication`.** There `g(3)` in the object and `h.g(3)` from outside are one call, and the second must stay refused (R-91; compiled 'No such method Holder.g').
3. **Every field, whatever its type, is read as a value.** Not taken: only a field of a written arrow type, as value parameters were read. `u = fn (x: ZZ32): ZZ32 => x + 2` writes none, and `n(3)` multiplies on the compiled path.
4. **The arguments beside `self` are passed on as they stand.** With the signature alone changed, `m(O, p)` would have run the method of two parameters.
5. **The five rows' tests grew by the neighbouring cases that the compiled path answers**; each case was run compiled first.

## 7. The team's code

`IsAnArrowName.forParam` has no caller any more, and `IsAnArrowName.forLValue` had none before. Their idea, that a field's written type tells whether its name is applied or invoked, lives on in `arrows`, which now holds every field. They stay (P-210).

## 8. Sentences of the specification made false

None. No passage of `source-code.tex`, `overloading.tex`, `function-calls.tex`, `juxtameaning.tex` or `appendices/changes.tex` says how walk reads an import, a field or a functional method's tuple.
