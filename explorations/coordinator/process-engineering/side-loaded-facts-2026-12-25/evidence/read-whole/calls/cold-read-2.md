<!-- Cold read of clean.txt: what each of its five facts means to a reader who has only CLAUDE.md, the fortress-repo skill's core and its references, without revival-changes.md and sources.md; and what that reader could not resolve. -->

# Cold read of `clean.txt`

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and parts of its `references/` (`compiler.md`, `interpreter.md`, `library.md`, `records.md`), not `revival-changes.md` or `sources.md`. No record, no history, no report.

The file holds five entries. All are facts. The fifth has no F-number.

"Blocking" below means that I cannot act on the sentence. "Minor" means that I settled on one reading, and say which.

## F-443: a program that walk runs can fail on the compiled path against the one library

**Established:** A program that runs under walk is no proof that it runs when compiled with the one library. It can give another value silently, die at run time, be refused by the checker, or be refused by the code generator. The entry lists open ledger rows by these kinds of failure, and says that the list is not complete.

- Another value, silently, since a less specific or replaced declaration runs: a generic dotted method that a subtrait redeclares at a narrower parameter type, called at the trait's type (R-1464); two varargs functions (R-1726, which can also die); an `override` with one parameter of type `Any`, taken in place of the object's narrower method (R-1729); a conditional parent's method (R-1740); a trait's own method, in place of the one in a type that its `comprises` clause lists with a `where`-clause variable (R-1741).
- A generic dotted method runs outside its bound, where walk stops (R-1688).
- Dies: `||` of two lists of different element types (R-1430); one test whose cause is not traced (R-1442).
- Refused by the checker: open-range and range subscripts of a `List`, and the open-range one of a `PureList`, where a `List` is needed (R-1273, R-1159, R-1283); a program that imports `QuickCheck` (R-1233); a numeral at an `AnyIntegral` parameter beside a declaration reached by coercion (R-1277); a call that leaves open a type parameter bounded by itself (R-1432).
- Refused by the code generator: an array literal (R-1245).

**Conditions:** Compiled path against the one library. Each case holds only under its row's own conditions. Three rows (R-1464, R-1688, R-1729) were run only against the compiler's prelude, so the headline is not shown for them. For R-1432 the right behaviour is still the curator's to decide.

**Consequence:** Run the program on both paths. If the compiled run differs, look first for one of these rows before opening a new one. A silent wrong value is possible, so a clean exit proves nothing. When one wall is repaired, expect another behind it, so do not promise that one repair makes a program work.

**Evidence:** Runs, each cited at its row. The walls were seen in a scratch tree switched to the one library by hand. Detail in the switch rehearsal of `plan-31`.

**Could not resolve:**

- "a conditional parent's method that a later supertrait of the object has replaced" (R-1740). Unclear wording, two phrases. "Conditional parent" I take as a parent in an `extends` entry with a `where` clause (`compiler.md`, "Conditional extension"); the entry does not say so. "A later supertrait ... has replaced": "later" can mean later in the `extends` list, or lower in the hierarchy, and "replaced" can mean overridden with `override`, or redeclared at the same types. I could not write the failing program from this.
- "an `override` of one parameter of type `Any`, in place of the object's own narrower method" (R-1729). Unclear wording. It does not say where the `override` stands: in the object beside the narrower method, or in a trait above it. "An `override` of one parameter" can also be read as overriding a parameter. Reading taken: a one-parameter `override m(x: Any)`.
- "The walls". Unclear wording, two readings. The entry defines them as the failures that only a switched tree shows. The skill defines "code-generator wall" as a construct that the code generator cannot compile. And I cannot tell whether the rows listed above are walls: the list is about programs compiled against the one library today, the walls about a tree that was switched. So "the repair of one can expose the next" may or may not speak of the listed rows.
- "A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size)". A language concept that I lack. The skill says that a `comprises` clause with a `where`-clause variable gets "a fresh size" at a call, and that `reflect` binds `n` at a call. I guess that this is "opening", but no part uses the word.
- "a trait's generic dotted method" (R-1464). Minor. A method with static parameters of its own, or any method of a generic trait. The skill's text on R-1464 gives the first, and that is the reading taken.
- "a call that leaves open a type parameter whose bound names itself, where the curator is to decide which reading holds". Minor. The readings are not named, so I know only that the matter is open.
- "The rows below". Minor. No rows follow: ledger numbers in running text do.
- `AnyIntegral`. Minor. Not in the parts that I could read. I take it as the trait above the integer types.

## F-592: a value of a covariant trait enters a wider instance with no conversion

**Established:** With `covariant` on a trait's static parameter, `C[\Dog\]` counts as a subtype of `C[\Animal\]`. But at run time each instance has a JVM class of its own, and the compiled path makes no conversion between them. So the value passes unnoticed wherever only an interface is named (binding, passing, returning, a field), and fails where the class is looked at: a dotted call dies, and a `typecase` clause or a branch of a dispatch at the wider instance is skipped in silence, so that the next one runs. A generic declaration that the dispatch chooses takes its static argument from the value (`Dog`, not `Animal`). So it can return an invariant type at the wrong instance, and a well-typed program then dies with `ClassCastException`.

**Conditions:** Compiled path, traits with a `covariant` parameter; an object's parameter cannot have the modifier (F-594). Observed at one commit, against the compiler's prelude only, not against the one library. Variance at run time is future work by the curator's decision (P-62).

**Consequence:** Do not rely on covariant traits in a compiled program. A passed value or a green assignment does not show that the conversion is there. Look for a missing conversion where the value is used (call, `typecase`, dispatch), not where it entered. Do not repair it as a side task, since P-62 puts it off. Whoever builds it has to supply the conversion, or make the class tests see the subtype.

**Evidence:** Runs of the programs of `perf-probes/variance/run.sh` at `e95e207f4e`. Detail in `representation-design/05-variance.md`, section 2.

**Could not resolve:**

- "does not show as an error at the place where it is missing, as a later worker would expect". Unclear wording, two opposite readings: the worker expects an error there and gets none, or the worker expects that there is none. The first fits the sense, and I took it.
- "The modifier `covariant` ... makes `C[\Dog\]` a subtype of `C[\Animal\]`". Minor. It does not say who holds this true: the specification, the checker or both. The skill says that the modifier "does not work yet on either path". I take it that the checker accepts the subtyping and the run time does not follow.
- "Each use that asks for the class of the wider instance then misses the value". Minor. "Misses the value" is explained only by the examples after the colon.
- "a generic declaration that only dispatch reaches". Minor. I take it as one that the checker did not choose for the call.
- "the subtype test of the run-time descriptors". Minor. "Descriptor" stands for two things in two sentences: a JVM descriptor, and the run-time value that describes a type. I could tell them apart.

## F-599: a numeral beside a value in a call has the value's type

**Established:** In a call such as `x + 1`, the numeral takes the type of the value beside it, provided that the declaration that runs takes the two at one type: two parameters of one type, or `self` and a parameter of the declaring type or below. Where the declaration takes both at a wider type, such as `Any`, the numeral still gets the value's type. Where it takes the value at another type, the value has no influence, and the numeral keeps its default. So:

- `10^n` for a `ZZ64` `n` is a `ZZ32`, and `2^m` with `m = 40` overflows.
- `1 LSHIFT m` is a `ZZ64` for a `ZZ64` `m`, and a `ZZ32` for a count of any other integer type.

Five details were chosen by a worker, not by the curator: which of several values on one side decides (the nearest whose type takes the numeral); one conversion, from the exact value, where both are taken at a number type into which the value converts; a type without a numeral coercion uses the narrowest type above it that has one; the receiver of a dotted call does not count as beside its arguments; the arguments of a varargs parameter of a wider type stand each by itself.

**Conditions:** Both paths. Departures: under walk, a value typed `Any`, `Number` or by a type parameter counts by its run-time type (R-1016), and a numeral passed to a function value is read by the parameter types of the function held (R-1736). Compiled, a whole-valued quotient of integer numerals stays a `QQ` (R-1737), and an `NN64` shifted by a numeral is refused (R-1277).

**Consequence:** For a wide power, bind the base at the wide type first: `b: ZZ64 = 10`. Do not expect the exponent or a shift count of another type to widen the numeral. A change of the rule is made in two places: `DeclarationChoice.choose`, with `besideValues` and `atOneType`, for the compiled path, and `OverloadedFunction.bestMatchForNumerals`, with `Numerals.besideValues` and `NonPrimitive.atValuesBeside`, for walk. The five choices can be put to the curator; they are not settled as P-173 is.

**Evidence:** The named tests under walk and compiled against the one library, two compiled tests against the prelude, and programs of the reports. The rule on the receiver was seen only in a probe's program. The code places were read.

**Could not resolve:**

- "but for `SEQV`, which a later change turned". Unclear wording. I cannot tell what was turned, in which direction, or how a numeral beside a value at `SEQV` behaves now. The entry only warns that the cited report is wrong about it. Blocking for anybody who asks about `SEQV`.
- "the nearest whose type takes the numeral decides, then the next". Unclear wording. "The nearest whose type takes the numeral" already skips the values that do not take it, so "then the next" adds nothing, or it means another case that I do not see.
- "Where the declaration takes both at another number type, into which the value converts". Minor. "Another type" stands in two rules with different outcomes: a value taken at another type gives the numeral nothing, and here, where both are taken at another type, the numeral gets that type. I read the first as "at another type than the numeral's parameter has".
- "its default". Minor. The entry shows that the default of an integer numeral is `ZZ32`, but never says it, and says nothing of a numeral with a radix point. This is a language concept of `revival-changes.md`, "Numbers", which I could not read.
- "a type parameter of the declaration's own counts only as itself". Minor. I take it that `T` and `T` are one type, and `T` and `ZZ32` are not, even where the call sets `T` to `ZZ32`.
- "It builds P-173". Minor. "Builds" for "implements", and "It" is the behaviour of the headline.
- `AnyIntegral`, as at F-443.

## F-444: which declarations a compiled call dispatches over

**Established:** The checker chooses one declaration for a call. At run time, the call does not run only that one: it chooses by the run-time types among a set of declarations of the name that the calling component declares or imports and that lie at or below the chosen one. Functions and functional methods, plain or generic, from any component, are in it. `STypesUtil.reachedOverloadings` decides the set: the chosen declaration, the applicable ones that the checker found at or below it, and every other visible one whose declared domain lies at or below the chosen declaration's and can still meet its parameter types at the call. Declarations that another member's dispatch method already reaches are left out, if leaving them out cannot let a wider member take their arguments first. Then the code generator writes an overload method for the set in the caller's class, one arm for each member, or a direct call, where the chosen declaration's own method reaches every other.

**Conditions:** Compiled path, either library. These calls keep the checker's own set: one with an applicable varargs declaration (R-1308), one with a type assumption among its arguments (F-325), and one of a dotted method (F-490). A declaration with varargs is never added. Only declarations with the same number of parameters are reached, a tuple parameter counted as one (R-1310). Defects: with static arguments written, a plain function of the same component runs in place of the generic one (R-1257); `m(self, x: T)` of a generic trait below another component's `m(self, x: Object)` does not run (R-1675); an arm does not test a size condition (R-1587). A function used as a value has its own rule (F-473).

**Consequence:** Expect a more specific declaration of another imported component to run, also where the checker chose a wider one. To change which declarations are reached, edit `reachedOverloadings`, and mind its cost, because it runs in the checker for every call of a name. Do not rely on it for the cases listed as limits.

**Evidence:** Which declaration runs is observed in the named tests. How the set is made is read in the code. Two limits (varargs never added; written static arguments reaching another component) are read in the code only.

**Could not resolve:**

- The paragraph from "Left out is a declaration that a call of another member's own method already reaches" to "else that other member's arm would take its arguments first". Unclear wording, not a language concept. I got the purpose but could not restate the exact condition with certainty:
  - "method" means the JVM dispatch method in "another member's own method" and "whose method reaches it", and a Fortress method in "functional method", inside the same sentences.
  - In "the member's owner has a functional method, at or above the declaration and at or below the member, whose receiver's class dispatches to the declaration by the second case", a third declaration comes in with no name, and there is no example.
  - In "every other member that it lies below and whose method does not reach it", the first "it" can be the declaration or the member at hand. Reading taken: the declaration, both times.
- "a call that chose it names a method at its signature, which calls it as a direct call does (`CodeGen.forwardToMember`)". Unclear wording. "It" and "its" change between the call, the member and the method. I take it that the caller's class gets a further method with that member's signature, which forwards to the member. The entry does not say where the method stands or why it is needed.
- "A call reaches only the members of its own number of parameters". Unclear wording, two readings: the number of the call's arguments, or that of the chosen declaration's parameters. They differ at `f(1, 2)` for a chosen `f(x: Any)`, the very case that the rest of the sentence is about.
- "whichever component declares it" and "every visible declaration" in the bold sentence. Minor. The limits below take back a good part of "every". A reader of the bold sentence alone would believe that varargs and dotted calls are included.
- "It builds P-181". Minor. The sentence before it is about function values, so "It" seems to be that rule. I take it as the whole entry.
- "where one component declares a plain function beside a generic one, such a call runs the plain one, which takes no static arguments". Minor. This contradicts the sentence before it ("dispatches over the declarations that take them") until one sees that R-1257 is a defect. The entry does not call it one.

## Entry without a number: a compiled call of an api's function that a wider function covers calls the wider one

**Established:** An api may declare two functions of one name, one wider than the other, and the component may implement only the wider one, because the export check accepts it for both (the "cover", F-282). A compiled call for which the checker chose the narrower one cannot call it safely, since the component may have no such JVM method. So the code generator calls the most specific function of the api that covers it and is itself not covered, and casts the result back. It does the same in an arm of a dispatch. The checker's choice and the type of the call stay those of the narrower one. A generic wider function is called at the static arguments that the narrower one's parameter types give.

**Conditions:** Compiled path, functions only: functional and dotted methods have no such cover. Not done, so that the call still names the narrower function: where the narrower one is generic, where either has a varargs parameter, and where two plain ones differ in their number of JVM parameters, as at a tuple parameter.

**Consequence:** A component need not declare the narrower function, and a call of it still works, except in the three limits: there, declare it in the component. If you change the cover, change it in `ExportChecker` (`uncoveredIn`, `uncoveredAbove`), and both the export check and the calls follow. A narrower function that is in the api but has a body of its own in the component: see below.

**Evidence:** Observed in four compiled tests. The route in the code generator is read in the code, and so are the three limits, which no run shows.

**Could not resolve:**

- What happens where the component does declare the narrower function with a body of its own. Unclear wording. The bold sentence says that the call calls the wider function in every case. "The component need not declare the narrower one" leaves the other case open. If the bold sentence holds there too, the narrower body never runs from another component by this route, which a worker has to know.
- What the three limits lead to. Minor. "The call still names the covered function, so a method that the component need not have": I conclude that the program dies at run time with a missing method, but the entry does not say it.
- "It builds P-182, the export check's cover of 2012". Minor. I cannot tell whether 2012 names the team's last version of the check, which the curator kept, or a rule of that year in the specification.
- The skill's table of the export check (`library.md`, "The api and its component") wants for "any other member" of the api "a member of the same name and header". Beside that, a cover by a wider function looks like a contradiction. I take the table to speak of the members of traits and objects, and this entry of top-level functions.
- "where the covered function alone has its number of parameters" (the test `CrossComponentDispatchGenericCover`). Minor. "Alone" among what is not said. I take it as among the members of the call's set (F-444).
- The entry has no number, so nothing can cite it yet.

## All five

- The paths in "Detail" (`compile-ladder/...`, `perf-probes/...`, `representation-design/...`) are given without their root. I take it as `explorations/`, and for the tests `ProjectFortress/`. No entry says so.
- Each `R-`, `F-` and `P-` number was followed as a label only, as the brief asks. Where the entry gives a gloss beside the number, the gloss was enough, except F-456's "an opened size" and P-182's "of 2012".
