# Cold read of `calls/clean.txt`

Read: `CLAUDE.md`, the `fortress-repo` skill's core, and terms looked up in its `references/` (not `revival-changes.md`, not `sources.md`). Nothing of the record, its history, git or any report was read. No program was run and no code was read, so nothing here says whether an entry is true.

In "Could not resolve", each item is marked **concept** (a language or project term that I lack and did not find in the permitted parts of the skill) or **wording** (the entry's own text is unclear or reads two ways).

## F-443, "A program that walk runs can die, give another value without an error, or fail to compile on the compiled path against the one library"

**Established:** A program that runs under walk is not sure to work compiled against the one library. There are open defects of four kinds, and the entry lists some of each by ledger row.
- Another value, silently, because the compiled call runs a less specific or a replaced declaration: a trait's generic dotted method redeclared in a subtrait at a narrower type (R-1464), two varargs functions (R-1726, which can also die), an `override` whose parameter is `Any` (R-1729), a method that a later supertrait replaced (R-1740), an overload in a type that `comprises` lists with a `where`-clause variable (R-1741). Beside these, a compiled call can run a generic dotted method outside its bound, where walk stops (R-1688).
- Death at run time: `||` of two lists of different element types (R-1430), and one test program (R-1442).
- Refusal by the checker: some range subscripts of lists where a `List` is needed (R-1273, R-1159, R-1283), an import of `QuickCheck` (R-1233), an `NN64` shifted by a numeral (R-1277), a type parameter left open whose bound names itself (R-1432).
- Refusal by the code generator: an array literal (R-1245).

**Conditions:** The list is a selection; the ledger holds more. R-1464, R-1688 and R-1729 were seen only against the compiler's prelude. R-1432 waits for a decision of the curator. The "walls" show only on a tree switched onto the one library, and one can hide the next.

**Consequence:** "It runs under walk" says nothing certain about the compiled path, and a compiled run that ends without an error can still have given a wrong value: compare it with walk's. When a program fails compiled, look for its row before opening a new one; absence from this list does not make a failure new. Whoever repairs one wall must expect another behind it.

**Evidence:** Runs, each at its ledger row; for the walls, a scratch tree that was switched by hand, with the report section named.

**Could not resolve:**
- "A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size)": **concept**, and the entry does not explain it. My guess is a call that binds a size known only at run time, as `reflect` does in `compiler.md`; the skill never says "open" for it. The sentence says that there are limits and names none.
- "The walls, the failures that only a tree switched onto the one library shows": **wording**. The skill defines a "code-generator wall" as a construct that the code generator cannot compile. Here "wall" means something else, and the entry does define it. But it does not say what a switched tree shows that a run with `FORTRESS_LIBRARY=one` does not, so I cannot tell whether the walls are among the rows above or apart from them.
- "against the one library" in the title, beside "R-1464, R-1688 and R-1729 were seen against the compiler's prelude alone": **wording**. It reads as "not yet tried against the one library" or as "tried there and not seen". Under either, these three do not support the title.
- "`tests/ExportAlignedMembersWalk.fss` (R-1442)": **wording**. The other items name a construct; this one names a file, so a worker cannot tell from the entry what to avoid.
- "a call that needs a `List` and gets a list's open-range subscript `l[#]` (R-1273; a `PureList`'s, R-1159) or a `List`'s range subscript `l[1#2]`": **wording**, slight. I read it as: the result of the subscript has a wider type than `List`. "a list's" beside "a `List`'s" seems to mean two different things, and the difference is not stated. `PureList` is not in the skill (**concept**).

## F-592, "On the compiled path a value of a covariant trait enters a wider instance of the trait with no conversion"

**Established:** With `covariant` on a trait's static parameter, the checker takes `C[\Dog\]` as a subtype of `C[\Animal\]`. The compiled code does nothing to the value to make that true at run time: the class loader makes a separate class for each instance, and the value's class is not below the wider instance's. So the value can be bound, passed, returned and stored at the wider type, but whatever looks at its class misses it. A dotted call dies. A `typecase` clause or a dispatch arm at the wider instance is passed over silently, and the next one runs.

**Conditions:** Compiled path, covariant traits only (an object's parameter never has a variance). Observed at one commit, against the compiler's prelude alone. Variance at run time is future work by the curator's decision P-62; the defect is R-404.

**Consequence:** Do not rely on `covariant` in a compiled program, even where the checker accepts it. Do not take the absence of an error at an assignment or a parameter as a sign that the conversion is there: the failure comes later, elsewhere, or as a wrong branch with no message. A well-typed program can end in `ClassCastException`.

**Evidence:** Observed at `e95e207f4e` by the programs of `perf-probes/variance/run.sh`; the detail is in the named report section.

**Could not resolve:**
- "The choice a later worker would get wrong: that a missing conversion between two instances shows as an error at the place where it is missing.": **wording**. It names no choice but a belief, and does not say outright that the belief is false. Read alone, the second half can be taken as the fact. The sentences around it show that the opposite is meant.
- "its result has an invariant type at that instance": **wording**. "That instance" can be `C[\Animal\]`, just named, or the instance that the generic declaration takes from the value (`Dog`). I take the second, since the clash of the two would explain the `ClassCastException`, but the text allows both.
- "A generic declaration that only dispatch reaches": **wording**, slight. I read: one that the checker did not choose, and that the run-time dispatch picks.
- "descriptor" is used for a JVM method descriptor ("a descriptor names an interface") and for the run-time type descriptor ("the run-time descriptors"). The context separates them.

## F-599, "On both paths a numeral beside a value in a call has the value's type, where the declaration that the call runs takes the two at one type"

**Established:** When a numeral and a value are arguments of one call, and the declaration that runs takes both at one type, the numeral becomes a number of the value's type. This implements P-173. "One type" is two parameters of one type, or `self` and a parameter of the declaring type or below it. A type parameter counts as the same type only as itself. A value that the declaration takes at another type has no influence, so the numeral keeps its default type: `10^n` is a `ZZ32` for a `ZZ64` `n`, and `2^m` for `m = 40` overflows. Where both parameters have a wider type such as `Any`, the numeral still arrives at the value's type.

**Conditions:** Both paths. Five details are a worker's choices and not the curator's: which of several values decides; that the numeral converts once, from its exact value, into the parameter's type; that a type without a numeral coercion takes the numeral at the narrowest type above it that has one; that a dotted call's receiver is not "beside" its arguments; that arguments of a wider varargs parameter stand each by itself. Walk departs for values typed `Any`, `Number` or by a type parameter (R-1016) and at calls of function values (R-1736). The compiled path departs for a whole quotient (R-1737) and an `NN64` shifted by a numeral (R-1277), and, against the prelude, for some `=` and `=/=` at `RR32` and `RR64`.

**Consequence:** For a wide power, bind the base to a variable of the wide type first. Do not expect the exponent to widen the base. A change of the rule goes into the one deciding place of each path, `DeclarationChoice.choose` and `OverloadedFunction.bestMatchForNumerals`, both. The five choices can be changed without contradicting the curator, but they are what the tree does now.

**Evidence:** The named tests, under walk and compiled against the one library, two of them against the prelude, and the reports' programs. The receiver's case rests on one probe's program. The places were read in the code.

**Could not resolve:**
- "The numeral converts once, from its exact value, into the parameter's type, and not first into the value's", beside the title's "has the value's type" and "it receives the numeral at the value's type, a 7.0 beside an `RR64`": **wording**, and the one that matters most here. If the parameter is `Any`, the numeral arrives at the value's type; by the quoted sentence it converts into the parameter's type and not into the value's. I can reconcile them only by guessing a case that the entry does not give: the value itself is converted, as an `RR32` passed where both are taken at `RR64`, and then the numeral goes straight to `RR64`. In that case the title is not true as it stands.
- "A shift's count works alike: `1 LSHIFT m` is a `ZZ64` for a `ZZ64` `m`, ... and a `ZZ32` for a count of any other integer type": **wording**. In the example the count is the value and the shifted number is the numeral, so it is the base's type that is being explained. The `ZZ64` case is also the opposite of the power's, where a `ZZ64` exponent gives nothing, so "alike" misleads. For an `NN64` count, I cannot tell why it does not work as `ZZ64` does.
- "a whole quotient of integer numerals stays a `QQ` (R-1737)": **wording**. Either a quotient whose value is a whole number, as `6/3`, or the entire quotient. I take the first. What it should become is not said.
- "keeps its default": **concept**. The permitted parts of the skill do not say what a numeral's default type is. The examples show `ZZ32` for an integer numeral.
- "or `self` and a parameter of the declaring type or below it": **wording**, slight. "Below it" can attach to the parameter's type (a subtype of the declaring type), which is how I read it, or to the declaration.
- "fail beside a numeral" (`=/=` at `RR32` and `RR64`): **wording**. Refused, dying or a wrong answer is not said.
- "the varargs parameter, its '15.1 `n SEQV 7` (item 713)'": **wording**. The heading is about `SEQV` and not about varargs, so the pointer looks wrong, and "item 713" says nothing to a reader of the entry.
- "It builds P-173": **wording**, slight. "It" has no noun before it; I read: the tree's behaviour implements P-173. The same phrase stands in F-444 and in the entry without a number.

## F-444, "A compiled call dispatches over every visible declaration of its name below the declaration that the checker chose, a function or a functional method, plain or generic, whichever component declares it"

**Established:** At compile time the code generator fixes, for a call, the set of declarations among which the running program chooses. It starts from the declarations that the checker found applicable, and adds each visible declaration of the name that is at least as specific as the chosen one and can apply at the call's instance. Visible is what the calling component declares or imports. `STypesUtil.reachedOverloadings` alone decides the set. It leaves out a declaration that a member's own dispatch method already reaches, with three cases of "reaches" and one exception for the order of the arms. If the chosen declaration's method reaches all others, the call is a direct call of it. Otherwise an overload method in the caller's class has one arm for each member.

**Conditions:** Compiled path, both libraries. Not extended beyond the checker's set: calls where an applicable declaration has a varargs parameter (R-1308), calls with a type assumption (F-325), dotted calls (F-490). A varargs declaration is never added. Only members with the call's number of parameters are reached (R-1310). An arm tests type bounds and no size condition (R-1587). A generic trait's functional method at the trait's own parameter, below another component's method, does not run (R-1675). With static arguments written, a plain function can run beside a generic one (R-1257). A reference to a function as a value follows F-473.

**Consequence:** A more specific overload in another component runs if the calling component declares or imports it, and does not otherwise. Whoever changes the set changes `reachedOverloadings`, and keeps it cheap. In the listed limits, a compiled call can run a less specific declaration than expected.

**Evidence:** Which declaration runs: the named tests. How the set is decided: read in the code. Two points are marked as read in the code and shown by no run.

**Could not resolve:**
- "The function runs for every call of a name, so what a comparison of two declarations costs there matters": **wording**. "The function" follows a sentence about `OverloadingOracle.lteq` and can mean it, or `reachedOverloadings`, named far above. "Runs for every call" can also be read as at run time; I take it to be at compile time.
- "A call that writes static arguments dispatches over the declarations that take them; ... where one component declares a plain function beside a generic one, such a call runs the plain one (R-1257)": **wording**. A plain function takes no static arguments, so the second half contradicts the first. I take it to be a defect, since it has a row, but the sentence joins it with "and" like a part of the rule.
- "where a wider declaration of the member's api covers it": **wording**. "Covers" is not explained in this entry and has no pointer. The next entry of the file explains it, but nothing here leads there: the text names only `CodeGen.apiDeclarationAbove` and `genericCoverAbove`. In the skill, "cover" is the Meet Rule's word for something else.
- "or the member's owner has a functional method between the two, from which the receiver's class dispatches so": **wording**. "Between the two" in the order of specificity, I assume. "So" points back to the condition of the second case, and I cannot tell whether both of its parts (`self` at one place, no static parameters) are meant.
- "But the declaration stays in the set where it also lies below a second member whose method does not reach it, and the first member does not lie below the second, since the second member's arm would take its arguments first": **wording**. I could follow it only on a third reading. "The first member" is introduced nowhere; it is the member whose method reaches the declaration.
- "Where one member alone has its number of parameters, a method at that member's signature calls it (`CodeGen.forwardToMember`)": **wording**. What this extra method is for, and what calls it, is not said.
- "a lone tuple parameter counted as one (R-1310)": **wording**. The skill's `compiler.md` says that a lone tuple parameter is taken apart into its elements. Whether R-1310 is this counting or the restriction to one number of parameters is unclear.
- "those of its `where` clause too": not unclear, but the skill's `compiler.md` says of a `where` clause that the code generator "emits nothing for the clause", except a type's size conditions. With only these two texts, a worker does not know which holds for an arm's test.
- "header", "signature" and "declared domain" are used side by side for a declaration's parameter list: **wording**, slight. I took "header" and "signature" as the same.

## No number, "A compiled call of an api's declaration that a wider declaration of the same api covers calls the wider declaration"

**Established:** An api can declare a name twice, once narrowly and once widely, and a component may meet both with the wide declaration alone. Then the component has no method for the narrow one. The compiled call that the checker resolved to the narrow declaration therefore calls the most specific declaration above it that is not itself covered, and casts the result to the narrow declaration's type. The checker's choice and the call's type do not change. An arm of a dispatch does the same. A generic wide declaration is called at the instance that the narrow one's parameter types give.

**Conditions:** Compiled path. It does not work where the covered declaration is generic, where either has a varargs parameter, or where two plain ones differ in their number of JVM parameters.

**Consequence:** A component need not repeat an api's narrow declaration for a compiled call's sake. Whoever changes the cover changes the export check and the calls at once, because both read `ExportChecker.uncoveredIn`.

**Evidence:** Four named tests; the route was read in the code.

**Could not resolve:**
- The entry has no number, so it cannot be cited, and F-444 does not point to it.
- "Limits: the call still names the covered declaration where ...": **wording**. What then happens is left out. From the text before it, the component has no method there, so I expect a missing-method failure at run time, but no message and no ledger row is given. A worker who meets it cannot recognise it.
- "(read in the code, shown by no run)": **wording**. It can apply to all three limits or only to the last one, the number of JVM parameters.
- "so the component has no method at the narrower one's header": **wording**. Always, or only where the component leaves it out? A component could declare both. Whether the call then still goes to the wider one, whose dispatch would find the narrower one, is not said.
- "The cover is the export check's (F-282 ...): a component's wider declaration satisfies the api's narrower one": not unclear, but the skill's `library.md` says that the export check wants "a member of the same name and header" for an api's member. That table is about members of a trait or object, and this entry does not say whether it speaks of functions only or of functional methods and dotted methods too.
- "the export check's cover of 2012" (P-182): **wording**, slight. I take it as the original team's design of that year.
- "above it": **wording**, slight. Above the covered declaration, I assume, and so "wider".
