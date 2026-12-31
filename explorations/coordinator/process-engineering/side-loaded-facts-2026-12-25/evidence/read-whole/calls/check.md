<!-- The checker's report on the chunk "calls" of the clarity workflow's re-sort mode, by check.md and resort.md, "The checker's part": fidelity, comprehension, coverage, rule and what the text adds, for F-443, F-444 with its split, F-592 and F-599. At `b4129dfb62`, 2026-12-25. Read only: nothing was run. -->

# The check of the chunk "calls"

| entry | verdict | failures |
|---|---|---|
| F-443 | fails | fidelity 2, wording 4, concept 2 |
| F-444, the set | fails | fidelity 2, coverage 1, wording 5, concept 1 |
| the new entry, the cover | fails | fidelity 3, wording 1 |
| F-592 | passes on fidelity, coverage and rule | wording 3 |
| F-599 | fails | fidelity 2, coverage 1, wording 4 |

FACTS, POSITIONS and the ledger have not changed since the assessment's commit `6f6a87fc66`. Code paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`.

**The mechanical checks.** Neither command prints a line: no opening holds a number, and there is no `proposals.rewrite` or `proposals.add`. The five lines of `clean.txt` are the lines of `proposals.apply` and `splits/F-444/`, character for character. None holds a line number, a date, a batch or a status word. The map's section 8, `remains.md` and `stale-claims.md` name none of the four.

---

## F-443

**Fidelity**

1. **Conditions dropped, so the entry reads as more general than its rows.** The list opens "Another value, without an error, since a less specific or a replaced declaration runs:" and then names whole kinds of program.
   - "a method that a later supertrait of the object has replaced (R-1740)". The row holds only the method of that supertrait's *conditional parent*, and the old text said so. Read alone, the new words say that an object runs any method that a later supertrait replaced, which F-490 and F-455 deny.
   - "the less specific of two varargs functions (R-1726, ...)". The row: "at a number of arguments that no declaration of the name has as its own number of parameters".
   - R-1464 lost "where a call reaches an object of the subtrait at the trait's type" (the row: a call on the object's own type runs the narrower one). R-1729 lost "a call through the trait".
   - Proposed: "Another value, without an error, since a less specific or a replaced declaration runs, each only under the conditions of its row: a trait's generic dotted method, where a subtrait declares it again at a narrower parameter type and the call is at the trait's type (R-1464); the less specific of two varargs functions, at some numbers of arguments (R-1726, which can also die); in a call through a trait, an `override` of one parameter of type `Any`, in place of the object's own narrower method (R-1729); a conditional parent's method that a later supertrait of the object has replaced (R-1740); ...". R-1741 can stay.
2. **"an `NN64` shifted by a numeral (R-1277)"** is one case of the row. The row: "no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so a call that another reaches by coercion is 'Ambiguous coercion'"; it names a program's own `k(W, 40)` too. Who meets it in a function of his own does not find it here. Proposed: "a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches, as an `NN64` shifted by a numeral (R-1277)". In F-599 the short form is right.

**Comprehension.** The reader has the four groups, that the list is no whole list, and what it means. Where he stopped:

- *Wording.* "R-1464, R-1688 and R-1729 were seen against the compiler's prelude alone": he reads "not yet tried" or "tried and not seen". Proposed: "The rows of R-1464, R-1688 and R-1729 show runs against the compiler's prelude, and none against the one library."
- *Wording.* "`tests/ExportAlignedMembersWalk.fss` (R-1442)" names a file where the others name a construct. The old "not traced" was cut, and it is the answer. Proposed: "`tests/ExportAlignedMembersWalk.fss`, whose failing construct is not traced (R-1442)" (the row).
- *Wording.* "a list's open-range subscript" beside "a `List`'s range subscript". Proposed: "a call that needs a `List` and gets the open-range subscript `l[#]` of a `List` (R-1273) or of a `PureList` (R-1159), or the range subscript `l[1#2]` of a `List` (R-1283), which the checker types at a wider trait". The three rows say so.
- *Concept: wall.* `compiler.md` defines "code-generator wall" as a construct, and this entry uses "wall" for a failure of the switched tree. Home: beside that term in `compiler.md`, or with the two libraries in the core. `concepts.md` lists it, but not that the two uses collide.
- *Concept: a value opened to its size.* Home: `compiler.md`, as `concepts.md` says. The pointer to F-456 is enough here.

**Coverage**

| claim | where | result |
|---|---|---|
| C1 to C5, C7 | in place | found, but for the conditions above |
| C6, C10, C12 | in place | found; P-33's claim, the walls one behind another, stands |
| C8 | second half in place; first half in F-448 | found |
| C9, R-995 | removed | passes. The decisions looked for: planning the switch-over (`PLAN.md:74` has it by its own number), and diagnosing a compiled run (the row says that no program shows it). `repoint.md` holds the `PLAN` line |
| C11 | in place, shorter | found |

The two repoints for F-34 are right: R-1562 and R-1792 each die as a class loads, with a `VerifyError`. One reason in `proposals.md` is wrong and changes nothing: "The rows R-1464 and R-1277 lead there" (to F-490 and F-366). No row names an entry; the way is the search of who cites the row.

## F-444, the set

**Fidelity**

1. **The checker's set is defined too wide.** "The set starts from the checker's set, the declarations that the checker found applicable to the call." In the code it holds, of those, only the ones at or below the chosen declaration at the call's instance: `STypesUtil.isDynamicallyApplicable`, "If this is not a subtype of the best arrow, then it cannot be picked at runtime". By the new words `f(x: Object)` is in the set of a call that chose `f(x: ZZ32)`, which the opening denies. The writer added the sentence. Proposed: "The set starts from the checker's set: the chosen declaration, and each other that the checker found applicable, by a coercion too, and that lies at or below the chosen one at the call's instance." `compiler_tests/CallerOverloadArm` shows such a second member, reached by a coercion.
2. **`forwardToMember`.** "Where one member alone has its number of parameters, a method at that member's signature calls it" leaves out the exception in the function's comment: "A generic member needs none: the call names its own template". The old text lacked it too. Proposed, which also answers the reader's question what the method is for: "Where one member alone has its number of parameters, a call that chose it names a method at its signature, which calls it as a direct call does (`CodeGen.forwardToMember`); for a generic member the call names that member's own template."

The five corrections of the writer hold in the code: what is visible (`rung-compiled-dispatch-components/REPORT.md`, section 1, step 4: "the unit's own and every import's"); the exclusion (`mayMeet(bestArrow)`); written static arguments (`rewriteApplicand` keeps the set for `skipOverloads || assumed` alone); the number of parameters (`CodeGen.rewrittenSet`; R-1310); the dotted method (`selfPlace(bestArrow) == Some(-1)`).

**Coverage**

| claim | where | result |
|---|---|---|
| C1 to C11, C17 to C19 | in place, C1's second half in the new entry | found |
| C12 to C15 | the new entry | found |
| C16 | removed | passes: false since `b82bca83f0` (`TypeSchemaAnalyzer.subtypeEDInner`), and F-621 has the right choice for this function |
| C20 | eight tests cut | **fails for one**, below |
| C21 | shared between the two | found |

- **Coverage: `compiler_tests/CallerOverloadArm` is cut, and F-444 keeps its rule without a test.** The rule: an arm calls "the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`)". In that test the imported component holds a `q(x: Narrow)` of its own that it does not export, so an arm that called the member's body would run the wrong one (R-1265, fixed). None of the nine tests that stay in F-444 has such a declaration in an imported component. `CoverWiderArm` has one, but stands in the new entry, for an arm at a covered declaration. The decision: which test to trust after a change of `invokeParticularMethod`. No other entry of FACTS names the test. Restore: "`CallerOverloadArm` (an arm calls the exporting component's dispatch method)". The other seven cuts pass: F-603, F-408, F-381 and F-390 name five of them, `CallerOverloadArmCovered` is held by `CoverWiderArm`, and `CrossComponentDispatchGeneric` by `CrossComponentDispatchGenericReach`.
- `repoint.md` is complete: P-182, F-282 and `sources.md:2040` mean the cover. F-408, F-603, F-621, `compiler.md:71` and `sources.md:2651` mean the set, and F-408's "keeps the checker's set (F-444's limits)" still finds its words.

**Comprehension.** The reader has the set, its limits and what it means. Where he stopped:

- *Wording.* "The function runs for every call of a name": which function? Proposed: "`reachedOverloadings` runs in the checker for every call of a name, so ...".
- *Wording.* "and where one component declares a plain function beside a generic one, such a call runs the plain one (R-1257)" reads as the rule. Proposed: "but where one component declares a plain function beside a generic one, such a call runs the plain one, which takes no static arguments (R-1257)".
- *Wording.* "from which the receiver's class dispatches so". Proposed: "or the member's owner has a functional method, at or above the declaration and at or below the member, whose receiver's class dispatches to the declaration by the second case" (`runs` in `reachedOverloadings`).
- *Wording.* "But the declaration stays in the set where it also lies below a second member ..." took him three readings. Proposed: "It is left out only where a member whose method reaches it lies at or below every other member that it lies below and whose method does not reach it; else that other member's arm would take its arguments first." (`leftOut`, the same place.)
- *Wording.* "a lone tuple parameter counted as one (R-1310)" reads against `compiler.md`, by which a tuple parameter is taken apart. Proposed: "a parameter of tuple type counted as one, whatever its elements (R-1310)".
- *Concept: the export check's cover.* "where a wider declaration of the member's api covers it" has no pointer, and the skill uses "cover" for the Meet Rule. The number of the new entry is not needed for it: write "covers it (F-282, the export check's cover)" now. `concepts.md` lacks the term.
- *No failure.* The `where` clause: `compiler.md` says that the compiled code does not check the constraints of a *trait or object*; the arm's bound here is of a function's own static parameters. "Header", "signature" and "declared domain": the orientation's, as `concepts.md` says.

## The new entry, the cover

**Fidelity**

1. **Wider than its source: functions only.** The opening says "an api's declaration". The cover is of top-level functions: F-282, "except a function that a wider one of the same api covers"; `ExportChecker.uncoveredIn` keeps a `DeclaredFunction` alone; the cited section lists "a functional method" first among what is not reached (`rung-compiled-dispatch-components/REPORT.md`, section 1, step 2), and so does the comment of `CodeGen.apiDeclarationAbove`. The entry's limits leave it out, and the reader asked. Proposed opening: "A compiled call of an api's function that a wider function of the same api covers calls the wider function." In the body: "Functional and dotted methods have no such cover."
2. **Stronger than its source.** "so the component has no method at the narrower one's header". F-282: it "needs no declaration in the component". A component may declare both, and the export check then still asks for the wider one alone. Proposed: "so the component need not declare the narrower one, and may have no method at its header". The old text (C12) had the same fault.
3. **The limits stop before their consequence.** "Limits: the call still names the covered declaration where ...". Proposed: "Limits: in these cases the call still names the covered declaration, so a method that the component need not have: where that one is itself generic, where either of the two has a varargs parameter, and where two plain ones differ in their number of JVM parameters, as at a tuple parameter. All three are read in the code, and no run shows one." This also answers what the bracket covers. That such a call dies with `NoSuchMethodError` was seen for the plain and the generic cover before their repair (R-1098, R-1333, both fixed); for these three it is an inference, so the entry should not state it as seen.

**Comprehension.** The reader has the rule, the arm, the generic case and the shared helper.
- *Wording.* "the most specific uncovered declaration of the api above it". Proposed: "among the api's uncovered functions that cover it, the most specific".
- "The entry has no number": `record.py split` gives it. "The export check's cover of 2012" is P-182's subject and stays.

**Rule.** The split is right. The two subjects are decided in two places (`reachedOverloadings`; `uncoveredIn`) and are cited apart. The new opening leads a reader to the claim where F-282's would not.

## F-592

**Fidelity: passes.** Each sentence was held against `representation-design/05-variance.md`, sections 2.1 and 2.5, `CovInstance.fss`, R-404 and R-538. "can die: one did" is the right bound for one program. "future work, P-62, the curator's decision" is P-62's title and R-404's note.

**Coverage: passes.** C1 to C3, C5, C6, C8 and C9 stand. C4: name binding refuses the modifier on an object's parameter, and F-594 has it. C7's second half is P-62's: "No library declaration and no line of microGPT uses it". F-47, F-593, P-62 and `sources.md:2694` still find what they cite.

**Comprehension.** The reader has the whole meaning. Three wordings:
- "The choice a later worker would get wrong: that a missing conversion ... shows as an error at the place where it is missing" can be read as the fact. Proposed: "A missing conversion between two instances does not show as an error at the place where it is missing, as a later worker would expect."
- "its result has an invariant type at that instance": which instance? In `CovInstance` the value is a `Sub[\Dog\]`, and the result a `Cell[\Dog\]` where the call was typed `Cell[\Animal\]`. Proposed: "where the generic declaration stands beside a plain one at `C[\Animal\]` and returns an invariant type at the instance that it took from the value".
- "where a descriptor names an interface", beside "the run-time descriptors". Proposed: "where a method's or a field's JVM descriptor names an interface".

## F-599

**Fidelity**

1. **A decision of the curator's stands as a worker's undecided choice.** "Five choices are a worker's, which the curator has not decided. Of several values, the nearest on the numeral's left whose type takes it decides, then the next, then those on its right, the nearest first." The left before the right is P-173's: "The value on the numeral's left decides, and only where none stands there the one on its right, so `7 = n` works too; of two typed values of different types, the one on the left decides." The worker's choice is only which of several values on one side (`perf-probes/generic-equals/REPORT.md`, section 7, item 1, and section 5, Q4). `proposals.md` says this, the entry does not. Whoever reads it takes the order of the sides for open. Proposed: "That a value on the numeral's left comes before one on its right is P-173's. Five choices are a worker's, which the curator has not decided. Of several values on one side, the nearest whose type takes the numeral decides, then the next. ..."
2. **An added departure that is none.** "Compiled: ...; against the compiler's prelude, `=/=` at `RR32` and `RR64` and `=` at `RR32` fail beside a numeral". The rule holds there. R-528: "The numeral of `c = 0` has the type of `c`, so the call reaches that `=`", which overflows the stack for two `RR32` values too. R-1059: the prelude's `RR32` and `RR64` declare no `=/=`. Both rows are gaps of the prelude's library, and F-366 has them. The sentence says more than its source; "fail" also hides that one is refused and one dies, which the reader asked. No decision here needs it: the entry's prelude tests show the rule at `NN32` and `NN64`. Proposed: cut it.

**Coverage**

| claim | where | result |
|---|---|---|
| C1, C2, C4, C5, C8 to C14 | in place | found, but for the mark on C2 |
| C3, C7, C6's `n SEQV 7` and the more specific declaration | P-173 | pass: it has each, with an example. `key.md`, `sources.md:2638` to `:2641` and `checker-explained.html:185` cite P-173 beside F-599, or the rule alone |
| C6, the declaration at a wider type | in place | **its report section is gone**, below |
| C15 | in part | the same |

- **Coverage: the sentence on `Any` lost its report, and the report that is left contradicts it.** "Where the declaration takes both at a wider type, as `Any`, it receives the numeral at the value's type" landed with `compile-ladder/rung-library-integers-order-of-operands/REPORT.md` (section 1, item 3; section 5, item 2), whose pointer the writer cut. The entry's first detail pointer, "5. The answers", says "`n SEQV 7` is `false` on both paths", and item 4 of the section "7. Decisions" to which it now points says that at `Any` the numeral keeps "the default if nothing more specific takes it". A reader who follows the entry finds the opposite of it twice. Restore: "a wider type, `compile-ladder/rung-library-integers-order-of-operands/REPORT.md`, "1. What was wrong, and what changed" and "5. Decisions""; and name the items: "the first four choices, `perf-probes/generic-equals/REPORT.md`, "7. Decisions", items 1, 2, 6 and 5".

**Comprehension.** The reader has the rule, the power, the choices, the departures and the places. Where he stopped:

- *Wording, the one that matters.* "The numeral converts once, from its exact value, into the parameter's type, and not first into the value's", beside "has the value's type". The case that the entry does not give is a value that is itself converted: `r(f, 0.1)` for `r(a: RR64, b: RR64)` and an `RR32` `f` (section 7, item 2). Proposed: "Where the declaration takes both at another number type, into which the value converts, as at two `RR64` parameters for an `RR32` value, the numeral converts once, from its exact value, into that type, and not first into the value's."
- *Wording.* "A shift's count works alike" explains the shifted number, not the count, and the `ZZ64` case is the opposite of the power's. Proposed: "The number that a shift shifts follows the same rule: `1 LSHIFT m` is a `ZZ64` for a `ZZ64` `m`, since `ZZ64` takes a count at its own type; beside a count of any other integer type the 1 keeps its default, a `ZZ32`." (Section 5: "a `ZZ32` for each of the other eight".)
- *Wording.* "a whole quotient of integer numerals". Proposed: "a quotient of integer numerals whose value is a whole number stays a `QQ` where an integer type is wanted (R-1737)".
- *Wording.* "its "15.1 `n SEQV 7` (item 713)"" looks like a wrong pointer. Proposed: "the varargs parameter, its "15.6 Left for the curator"", which says in so many words that the curator's words do not hold it.
- *No failure.* "keeps its default": `revival-changes.md`, "Numbers", has it, and the reader was not given that file. "It builds P-173" is the form of `resort.md`. "below it": the reader reads it rightly.

---

## What the text adds

| entry | characters, old and new | opening, old and new |
|---|---|---|
| F-443 | 4,038 to 2,001 | 147 to 135 |
| F-444 | 6,252 to 5,157, and the new entry's 1,959 (together 7,116) | 286 to 201, and 116 |
| F-592 | 1,707 to 1,679 | 257 to 106 |
| F-599 | 3,109 to 3,142 | 138 to 138 |

F-444 and its split hold more than before: five corrections and the terms without which the set could not be read. I found no added sentence there to cut.

| entry | added sentence | from | the test |
|---|---|---|---|
| F-443 | "The rows below are some of the open ones; the ledger holds more." | the assessment's list; R-1472, R-1331, R-1690 and R-1796 read: open and of these kinds | passes |
| F-443 | "which can also die" | R-1726 | passes |
| F-444 | what the checker's set is | the code | passes the test, **fails at its source** (fidelity 1) |
| F-444 | what a member's own method is | `runs`' comment; `dispatch-functional-methods/REPORT.md`, section 1, point 2 | passes |
| F-444 | "A declaration with a varargs parameter is never added to a set" | `reachedOverloadings`' comment | passes |
| F-444 | "A call that writes static arguments dispatches over the declarations that take them; ... shown by no run" | `Functionals.scala`, `rewriteOverloading`; the same comment | passes |
| F-444 | "It builds P-181"; the kind of evidence | the comment; the assessment | passes |
| new | "The checker's choice and the call's type stay those of the covered declaration." | `rung-compiled-dispatch-components/REPORT.md`, section 1, step 2 | passes |
| new | "so a change of the cover changes both" | `ExportChecker.coveredBy`'s comment | passes |
| new | the limit where the covered declaration is generic | `plainForCover(d)` in both functions | passes |
| F-592 | "variance at run time is future work, P-62, the curator's decision" | P-62, R-404 | passes |
| F-599 | the mark on four more choices | section 7 of the probe's report | passes, but for the left and the right (fidelity 1) |
| F-599 | the prelude's failures | F-366 | **fails** (fidelity 2) |
| F-599 | `NumeralEqualsNumberCompiled`; "the receiver in a probe's program alone" | the test; `numeral-pairs/NumeralOwn.fss`, and no test of the tree found by search | passes |

## Rule

No failure beyond those named. Each opening holds one claim, and no limit, example, defect or number. Each pointer runs the right way. No entry outside the chunk is written, no rule of work stands in an entry, and no row is added: the three cases of `proposals.md`, "For a worker to run", are known by reading alone, as the rule asks.

For the fix round, a note and no failure: the specification of the revival states three of F-599's five choices as its rule (`Specification/basic/conversions-coercions.tex`, "Principles of Coercion": the nearest value, the narrowest type above, the one conversion). Whoever changes one changes that text too.
