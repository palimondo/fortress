<!-- Design of the probe members, 31 December 2026, on d1bbbfa4ca: the one place that says which methods a type has, who reads it, what becomes of each place that decides today, how an object expression becomes a declared object, and the choices left open. trial-members.patch is the trial, named as such, and programs/ holds small programs beside the ledger's. -->

# Which methods a type has: the design

## The one place

`Members`, a table in the checker, made once for each declared trait or object, kept with the trait table (`TraitTable.sharedAnswer`), and readable from Java. A line of it says:

- **the declaration**, whose parameters are read through `takes`' `Signature`;
- **where it comes from**: the declaring type with its component or api, at the static arguments at which this type has it, and its name there (an `opr` parameter's name is the operator passed);
- **its standing**: own, inherited, or replaced, by which declaration, and whether by equal parameters or by `override`;
- **the condition** of the `extends` entries through which alone it comes.

It answers three questions: `all(type)`, `provided(type, name)`, and `namedTypes(t)`: through which declared types a value of any type `t` has members. An intersection has those of all its parts. A type variable has those of its bounds, and of their bounds. `self` has its trait's and those of the union of the listed types. A union has those of the nearest types above all its arms.

"Provided" is the specification's word (`basic/traits.tex`, "Method Declarations"), read along each `extends` line. It is `providedAndOverridden`, which the checks use today and which becomes the maker of the table.

**A second question stays apart.** Along two lines a type can provide two declarations with equal parameters. The one from the lower type then wins, by its receiver. That is an order, not membership, and the code generator mixes the two today.

## What the trial shows

- **Checker reads the table, `decideByOverride` off:** both libraries compile, and all their class files equal the base's. No call there needs it.
- **Code generator finds the owner of a call through `namedTypes`:** one class of 4132 differs. `QQ.isNaN` is called at `Ratio`, the type that `QQ` lists. That is right but needless, so the listed type is taken only where the trait has no such method.
- **The plan of the classes compared with the table**, 430 types and 19,218 methods: they disagree on 1295. The plan calls each of these replaced; the table says that it is still provided along another line. In every case the method that the plan runs is one that the table provides. So the plan can read the table, and then order by receiver.
- **The 186 nearest tests** (293 steps): five `XXX` programs are no longer refused, no other verdict changes. `OverrideReturnTypeTieNoValueCall` is still refused, with its one real error, no longer with a second one at the call. Its expected text changes.

Not measured: the checker's time. The table is one walk for each type and name, where today each call walks. The build measures it (P-148).

## What becomes of each place

| today | then |
|---|---|
| `Common.findMethodsInTraitHierarchy`, `traitTypesCallable` | `provided` over `namedTypes` |
| `commonInheritedMethods` and its copies in `Decls`, `Misc`, `Thunker` | `provided`; the scope of a body has no replaced method |
| `DeclarationChoice.decideByOverride`, `overrides`, `inherits` | deleted. A functional method is a candidate only where the argument at `self` has it |
| `inheritedMethods` (4), `removeIdenticallyCoveredMethods` with its two callers, `overriddenNotProvided`, `checkProvider`'s own `reach` | deleted for the table |
| the two `implemented` in `OverloadingChecker` | ask "replaced by which" |
| `ClassPlan.reach`, `replaces`, `providedFor` | table, then the order. `dispatch` leaves them to me and takes `takesMore` and `moreSpecific` |
| `CodeGen.traitConjuncts` and the two owner searches | `namedTypes`; the choice among several is `dispatch`'s order |
| `oldInheritedMethods` (dead) | goes; its idea is the table |
| name binding: `exprInheritedMethods`, `exprProvidedMembers`, `keepsOut` | **stays.** It runs before types are known, so it can share the walk over `extends` lines, but not the comparison of parameters |

## Object expressions, a rung of its own

Walk already lifts them to generated top-level objects. So did the team's converter for the compiled path (`ObjectExpressionVisitor`, 2008, removed 2010). It has to be split, because the types of captured variables are known only after the check:

1. **Before the check** the expression gets a generated name and a header in the component's table: its `extends` clause, and all static parameters around it, as the team did. Inside, `self` has that named type. The ordinary checks then see a declared object, and the special copies go. Outside, the type stays the meet of the listed types, since new methods are not part of it (`expressions/object.tex`).
2. **After the check**, in the desugarer, the body becomes an `ObjectDecl`. Captured variables become value parameters, mutable ones a box, the outer `self` a parameter, an exit a function. The index is rebuilt after the desugarer, so the code generator should need little. The team's ten tests `objectCC*.fss` are the measure.

Built as the second rung, with a function that reads and one that writes in place of the box (`REPORT.md`, its second part). `Lifted.fss`, lifted by hand with a type variable and a captured string, compiles and runs.

## The rows

| | rows |
|---|---|
| the program goes right with the trial | R-367, R-694, R-1071, R-1072, R-1093, R-1407, R-1655, R-1817; R-1760 compiles, its run not tried |
| no program shows it; its cause goes with `decideByOverride` | R-1583 |
| now refused, as it should be | R-1513. By a search of the text, no library reads a field so |
| need R-773's choice, below | R-773, and with it `List`'s `=` on pairs |
| stay | R-77, R-78: P-60 keeps coverage out of the general subtype test. R-597: walk's own check |
| not a matter of membership | R-1852: the same call of a top-level function passes (`SizeA`, `SizeB`). `takes` tries it |
| object rung | R-375, R-1303, R-1312, R-1846 |
| lie in the same files and come along | R-1569 (the operator's name), R-1799 (debug output). R-1716 and R-1776 are in `takes`' plan |

R-1695, R-1809, R-1820: the component is in the line.

## The other steps

- **Specification.** Union types serve inference alone; `S ∪ U` lies below `T` where both do. So two unrelated objects with a method of one name give a union without it (`UnionOwn`): walk runs it, the checker refuses it, now with an error and not a crash.
- **Library.** Conditional members are only in `List` and `PureList`.
- **Mathematics.** `Visible` in `Papers/Variance/resolve.tex` and `allVisible` in the Welterweight figure are the same walk.
- **Java** replaces by equal signature along one class chain. Fortress has many lines, and `override` with wider parameters.
- **Peers**, from memory, not looked up: Scala gives a union the members of its join; Swift, Rust and Haskell tie a conditional extension's members to its condition.
- **Commits.** The team removed its converter on 26 July 2010 (`9e6082f875`), and its ten tests stayed.

## Decisions not taken

1. **Which members does a condition scope (R-773)?** P-151 says that the members are scoped, not which. `List` has `isEmpty` and a conditional `extends`, so it can't be all. **Since then tried, with a fourth way, (d), which I would take now: `REPORT.md`, "R-773".**
   (a) A member that redeclares one which comes only through the conditional entry is there, and is checked, under the condition. Every other member is always there, and is checked without it. I would build this. `List`'s `=` redeclares one of the unconditional `Equality`, so it loses the condition, and lists of pairs should then compare (not tried). It departs from P-151's words "its members are checked with the condition holding", so it is the curator's.
   (b) Scope each member whose body needs the condition. Then a body decides about a signature.
2. **R-77, R-78:** a use of coverage outside the overloading rules needs its own review, by P-60.

## The rungs

1. **Methods:** the table and the checker's readers; then the code generator's; then R-773, a commit of its own, after the curator's word.
2. **Object expressions:** can land without the first, on the listing that declared objects have today.

`takes` replaces the parameter readings inside `providedAndOverridden`. Until its `Signature` is there, the table uses `paramsWithoutSelfApart`, behind one function.
