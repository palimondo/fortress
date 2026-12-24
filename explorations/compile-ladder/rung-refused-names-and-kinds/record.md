# Rung Q (`rung-refused-names-and-kinds`): record lines for the gather

Written by the rung worker of climb batch 45 for the gather's fold. `<Q>` stands for the landed commit.

## FACTS

**New entry, under "The checker and the one library":**

- **In the body of a trait, an object or an object expression, a getter or a setter of the type is named through a receiver only, as `self.v`; name binding refuses its naked name on both paths, 'Variable v is not defined here: a getter or a setter is named only through a receiver'.** It holds for one that the type declares or inherits, an inherited field's among them, and wherever the outer name is declared: a top-level variable or function, a size parameter of the type, a local variable around an object expression, or nowhere. With written static arguments, `k[\ZZ32\](3)`, the message is 'Function k is not defined here: a getter or a setter has its name'. The type's own field of the name is named without a receiver in an object (F-638 for a trait's), and so are a parameter, a local variable, a local function and a generator's variable of the name. The names are in the environment (`ExprDisambiguator.extendWithAccessors`), told by the identity of the declaration. The choice a later worker would get wrong: to ask `env.explicitVariableNames` whether a name is declared already. It answers the getter too; `declaredVariable` looks past it. Tests: `tests/GetterNamedNakedRefusedWalk`, `tests/GetterNameBesideLocalWalk`, both compiled too by the gate's step 7, `tests/GetterNameInObjectExpressionWalk`; the team's `compiler_tests/XXX6x`, `XXX6z`. Detail: `compile-ladder/rung-refused-names-and-kinds/REPORT.md`, "1. A getter's or a setter's name without a receiver".

**New entry, under "The checker and the one library":**

- **A static parameter that is no type parameter is refused where a type stands, on both paths, 'q is undefined here: it is a nat parameter, and only a type or a type parameter can stand here.'** `TypeDisambiguator.handleTypeName` asks the parameter's kind. A static argument that is a bare name is parsed as a type whatever it names, so `TypeDisambiguator.forTypeArg` makes a size's name a size argument before any reading as a type; where the generic type's own parameter is a type parameter, `updateStaticArg` refuses it. A function call's written static argument, `id[\q\](3)` for a type parameter, is judged later: by the checker, 'Wrong number or kind of static arguments', and by walk at the call. An `opr` parameter's name does not parse there. Test: `tests/SizeParameterAsTypeRefused`, compiled too by step 7. Detail: the same report, "3. A size or bool parameter where a type stands".

**F-638,** its sentence "Limit: a naked name of a getter, or of a field that the trait inherits, is not refused beside a top-level variable or function of the name (R-1703)." is false after `<Q>`: strike it, and point to the first new entry.

**F-582,** its words "and not for getters, setters and inherited fields (R-1703)" are false after `<Q>`: those are in scope as names that no naked reference may use (the first new entry).

**F-611,** its limit "two value parameters of one name are accepted (R-852)" is false after `<Q>`. In its place: two names of one list of value parameters, of a size, bool or unit parameter and a value parameter of one function, or of one generator clause are refused by the expression pass, 'Variable x is already declared at F.fss:5:8.', for an object's parameters 'Field p is ...' (`ExprDisambiguator.checkForDoubles`); `_` may repeat, and a type parameter and a value parameter may have one name (`Specification/basic/declarations.tex`, "Namespaces"). Tests: `tests/TwoParametersOfOneNameRefused`, `tests/UnderscoreParametersWalk`. Its words "a size variable into the type environment, where a name stands for a type (R-1730)" lose the row's number: the environment's reader now asks the kind of a static parameter, not of a `where` clause's size.

**F-606,** its sentence on two places that read a field's modifiers: the second, "`VarianceChecker.verifyVarDecl`, which takes a setter from `settable` alone and so misses a `var` field's", is false after `<Q>`: it asks the predicate. No program shows a difference, since the parser refuses `var` on a trait's field ('var cannot modify fields in a trait in a component.').

**F-594,** three changes after `<Q>`: the modifier on an object's parameter is refused by `TypeDisambiguator.refuseVariance`, not `VarianceChecker.verifyObject`, which is gone, and so under walk too; the same place refuses it on a parameter of a function, a method, a local function or a type alias, in a component and in an api, so "it departs from the team's rules in three places" becomes two, without R-1712. Its tests: add `compiler_tests/XXXVarianceOfFunctionParameter`, and `XXXVarianceMutableField` for a trait's settable field.

## Ledger

- **R-1703**, closed: `close 1703 --commit <Q> --test GetterNamedNakedRefusedWalk`.
- **R-852**, closed: `close 852 --commit <Q> --test TwoParametersOfOneNameRefused`.
- **R-1730**, closed: `close 1730 --commit <Q> --test SizeParameterAsTypeRefused`.
- **R-1712**, closed: `close 1712 --commit <Q> --test XXXVarianceOfFunctionParameter`.
- **New row NEW-Q-1**, in section 14, "Contracts, tests and tools", where R-1614 stands:

| NEW-Q-1 | `fortress disambiguate` stops with an exception on a component that imports a DSL grammar, a `MacroError` out of the grammar's templates, where `fortress grammar`, which runs the same phases and one more, reads it | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `ProjectFortress/one_library_tests/XXXGrammarImportDisambiguate.test` | climb batch 45 rung Q | siblings: R-1614. The words follow the grammar: 'Don't know what to do with PreTransformerDef' for `syntax_abstraction_tests/ForUse.fss` and `explorations/apl/mg/MicroGptApl.fss` (`syntax_abstractions/phases/ComposingSyntaxDefTranslator.java:99` at 4b11603bae), 'Malformed variable binding, bound to nonsensible symbol: x Id' for `one_library_tests/GrammarParenGapUse.fss`. The command's phases end before GRAMMAR (`compiler/phases/PhaseOrder.java:101-104`), which rewrites the templates that the component's parse needs, by reading. Workaround: `fortress grammar` or `typecheck`. |

## Revival change

### The change

- The team's 2012 compiled checker accepts the `covariant` and `contravariant` modifiers on the static parameters of a function, a method, a type alias and an object, and checks their use on a trait alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/VarianceChecker.scala` at `a874948ac`: "as these cannot have variance clauses"). Both paths now refuse the modifier on every static parameter but a trait's: `compiler_tests/XXXVarianceOfFunctionParameter`, `XXXObjectParameterVariance`. The reason: the team's later Types chapter gives the modifier to "a static parameter of a trait declaration" (`Documentation/Specification/Prose/Language/types.tick:322-323`), and nothing read it elsewhere.
- The team's name binding resolved a getter's naked name in the body of its type to a top-level variable or function of the name, though its shadowing rule and its note on getters exclude it (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"; `basic/traits.tex`, "Method Declarations"). Both paths now refuse the reference and name the receiver form: `tests/GetterNamedNakedRefusedWalk`.
- The team's name binding accepted two parameters of one name, and a size parameter where a type stands, against `basic/declarations.tex`, "Reach and Scope of Declarations", and `basic/trait-parameters.tex`, "Nat and Int Parameters". Both paths now refuse them: `tests/TwoParametersOfOneNameRefused`, `tests/SizeParameterAsTypeRefused`.

### Provenance

Climb batch 45, run 1, rung Q; R-1703, R-852, R-1730, R-1712; the batch record's section "What is refused from now on".
