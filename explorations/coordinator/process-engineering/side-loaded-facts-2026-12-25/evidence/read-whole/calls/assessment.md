<!-- The assessment of the chunk "calls" of the clarity workflow's re-sort mode, by resort.md, "The assessor's part": each settlement with its source, each check that fails with its passage, each place where the plan and the rules differ. At `6f6a87fc66`, 2026-12-25. Read only: nothing was run. -->

# The assessment of the chunk "calls"

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`; other paths from the repository's root, reports from `explorations/`.

## In short

| entry | disposition | fails | the main settlement |
|---|---|---|---|
| F-443 | reword | scope, ownership, present meaning, comprehension | its list is no whole list, and nothing says so; two "refused" subscripts are not refused themselves; three of its wrong answers were seen on the prelude alone |
| F-444 | reorganize (split) | scope, consistency, ownership, comprehension, evidence, present meaning | C16 is false today (F-621); of C18's "four kinds of call" that keep the checker's set, two do not; the opening holds two claims, and the cover is a subject of its own |
| F-592 | reword | ownership, scope (narrow), evidence (narrow) | the opening holds the defects; the entry does not say whose the repair is; "dies" is wider than the one program that shows it |
| F-599 | reword | scope, evidence, ownership, consistency | "on both paths" holds against the one library, and F-366 names two departures on the prelude; three choices of a worker stand as properties |

All four go to rewrite. None is `keep`, and none stays at `investigate`: each doubtful point was settled by a bounded read. Two sentences of F-444 rest on code alone; they stand under "For a worker to run" below.

`remains.md`, the map's section 8 and the checks of 2026-11-24 name none of the four: searched, none found, as the plan says.

**What the landing's pass let through,** since the run is a test of it: line numbers in F-444 alone (C3, C8, C11: `STypesUtil.scala:1518-1587`, `OverloadingOracle.scala:55-66`, `OverloadSet.java:2309-2318`; all three are right today); the JDK in F-592's C8; batches, a gate's step and a rung in F-443's C11; a count, "24 calls", in F-444's C20; and two sentences of F-444 that later commits made false (C16, a part of C18), which is more than form.

**Who cites them in a live file** (finished reports and landing evidence left out):

- F-443: F-34 (twice), F-396, P-33, `PLAN.md:74`, `fortress-repo/references/sources.md` :1675, :1681, :2016, :2040.
- F-444: F-282, F-408 (twice), F-603, F-621, P-182, `fortress-repo/references/compiler.md:71`, `sources.md` :2040, :2651.
- F-592: F-47, F-593, P-62, `sources.md:2694`.
- F-599: F-139, F-173, F-341, F-342, F-349, F-366, F-571, P-173, `sources.md` :2498, :2638 to :2641, :2650, :2667, and `coordinator/tools/orientation/regression/key.md` (nine lines).

No ledger row names one of them, so `proposals.rewrite` has no work from here.

---

## F-443 · what fails compiled against the one library where walk runs · reword

**Settlements**

- *Are the rows open?* Yes, all sixteen, by the ledger: `NEGATIVE-VERIFIED`, but R-1442, R-995 (`NEGATIVE-BOUNDED`) and R-1432 (`CONTESTED`). So no failure goes because its row is closed.
- *Is the list whole?* No. Other open rows fit the opening as well. Dies: R-1472 and R-1562 (`CMP` of ranges), R-1507, R-1669, R-1482, R-1689, R-1764, R-1792. Refused by the checker: R-1331, R-1655, R-1670, R-1671, R-661, R-1161, R-579, R-1448, R-1737. Stopped by the code generator: R-1690. Another value without an error: R-1257, R-1308, R-1310, R-1510, R-1796. Most of them hold the words "against the one library" or "under the one library"; they stand in the ledger's sections 2, 3, 5, 7, 8, 9 and 12.
- *C7, the subscripts.* The checker does not refuse `l[#]` or `l[1#2]`. It types them at `Indexed` and at `ZeroIndexed`, not as a `List`, so a call that asks for a `List` is refused: `chkPop(li[#],i)`, `size(li[1#2])` (R-1273, R-1159, R-1283).
- *C4, R-1726.* The row says "runs the less specific one or dies". The entry has the first half alone.
- *C4 and C5, on which library.* R-1464, R-1688 and R-1729 were seen on the prelude alone, R-1726 on the one library, R-1740 and R-1741 on either (the rows' notes).
- *C5.* Walk stops there with an error (R-1688), so it is no failure "where walk does not" fail. It is a compiled call that gives an answer where walk refuses one.
- *C8.* The checker's half is F-448's: "A numerals' literal as a call's argument at a parameter of a wider element type is placed at its element type, as `sumA([1 2 3])`". F-448 also has the pointer to R-1245. What this entry needs is that the code generator compiles no array literal (R-1245).
- *C10.* Supported: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met", W1 to W16, each met after a hack past the one before. P-33 rests on it. It stays.
- *C12.* Each section that it names exists. One pointer has lost its claim: `rung-one-library-run-walls/REPORT.md` "and its `SKEPTIC.md`, its table, for the lists". The table's line on lists is `emptyList[\ZZ32\]() = emptyList[\ZZ32\]()`, whose row, R-1137, is closed. It says nothing on R-1430 or on the subscripts.

**Checks that fail**

- **Scope, the opening.** "a program on the compiled path can die at run time, give another value, or be refused by the checker" leaves out the fourth thing that the body has: a program that the checker accepts and "the code generator stops at" (C8). "Refused when it is compiled" would cover both.
- **Scope, the list.** "A run dies at: ...", "It runs: ...", "The checker refuses: ..." read as whole lists. Who meets a failure that is not here takes it for a new one. One sentence is needed: these are some of the open rows, and the ledger holds the others.
- **Scope, the library.** "Against the one library" stands over R-1464, R-1688 and R-1729; only C11, near the end, says "against the prelude". The condition belongs beside the claim.
- **Scope, C7.** "The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`": see the settlement.
- **Present meaning.** "R-1430 and R-1432 at step 7 of climb batch 40's gate, and R-1442 in the compiled suite's run of climb batch 40b's rung N": where a row was found is the row's.
- **Comprehension.** C4 is one sentence of five cases, each with its own condition: "a method that a later supertrait of the object has replaced, where that supertrait's conditional parent declares it". A reader cannot tell the case from its cause without the row.
- **Ownership.** The rows are restated: "typed at `Indexed`'s declaration of that subscript", "whose `Random` api it finds ill-formed", "whatever the order of the object's `extends` clause" (F-490 holds that one too), `java.lang.IndexOutOfBoundsException`, "not traced". And C8's first half is F-448's.

**Plan and rules**

- The plan's fate, "each stays as its symptom in a few words with its number, sorted by what a program sees", agrees with the rules as long as each is a pointer. The four groups that the sources give: dies when it runs (R-1442, R-1430); another value, without an error (R-1464, R-1726, R-1729, R-1740, R-1741, and R-1688, where walk refuses); refused by the checker (R-1273, R-1159, R-1283, R-1233, R-1277, R-1432); stopped by the code generator (R-1245). The second group counts most, since no message shows it.
- **C9 (R-995): a fate against a rule.** The plan keeps every open row. But "no program shows it", so nothing fails here where walk runs, and the claim is a second telling of the row. No decision needs it in this entry: who plans the switch-over finds R-995 in `PLAN.md:74` by its own number. Remove it, or cut it to a bare pointer.
- *The list goes out of date by its nature.* The entry's history has 22 blocks since 2026-12-08, most of them a row that came or went. Few words for each row, and the sentence that the list is not whole, make it stand longer.
- R-1432: "which reading holds is the curator's to decide" stays. R-1277 is told again in F-366 and in F-599; here a few words do.
- "where a string's `s[2:]` runs" is F-396's (`OneLibraryRunOpenRangeSubscript`) and goes.

**Repoint**

- `PLAN.md:74`: "The other walls of a compiled run under the one library that F-443 names: R-1161, ...; and R-995". F-443 does not name R-1161, and if C9 goes it does not name R-995 either. Cut "that F-443 names"; the line has both rows.
- For the applier: F-34, "such a class can stand between the library's jars and a run (F-443)". F-443 names no class that fails when it loads or at the verifier. R-1562 and R-1792 are such cases. F-34's other pointer, to the rehearsal, holds while C12 names `switch-rehearsal.md`.

---

## F-444 · the set over which a compiled call dispatches · reorganize: split

**Settlements**

- *C16, false today.* "The choice a later worker would get wrong: comparing plain declarations by `OverloadingOracle.lteq` on arrow types in this function, which every call reaches (F-621, what the oracle costs)." `TypeSchemaAnalyzer.subtypeEDInner` answers two domains without static parameters by `ta.lteq`, in the comparison's own analyzer, since `b82bca83f0` of 2026-12-23. F-621 says so: "a pair of plain declarations costs a memo's lookup or one subtype question", and its own choice that a worker would get wrong is the pair with a **generic** declaration, about this very function. The choice is F-621's. Remove C16, or keep a pointer: what a comparison costs in this function, F-621.
- *C18, two of the four kinds do not keep the checker's set.*
  - "one that writes static arguments": false since `5de6ed842d` of 2026-12-22, which took the static arguments out of the guard in `STypesUtil.rewriteApplicand` (`rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why", way A). Today such a call goes through `reachedOverloadings` like any other. Its reference holds only the declarations that take the written arguments (`reachedOverloadings`' comment; `Functionals.scala`, `rewriteOverloading`). R-1257 stands, but its cause is another: the call names the component's template, which holds the plain declaration too.
  - "one of another number of parameters (R-1310)": the set can hold such a declaration. The dispatch method is written for each number of parameters apart (`CodeGen.rewrittenSet`), and the call reaches only its own group. C9 says the same: "for a number of parameters that one member alone has, a method at that member's signature". So C18 contradicts C9.
  - The two that do keep it, in the code: a call where an applicable declaration has a varargs parameter (R-1308), and one with a type assumption among its arguments (`STypesUtil.assumesType`). A call of a dotted method keeps it too; C17 says only that it is a limit.
  - A declaration with a varargs parameter is never added to a set either (`reachedOverloadings`' comment, "Not added"). The entry does not say it.
- *C18, the assumed call.* "which runs the declaration at the assumed type" is F-325's subject, and F-325 is more exact: a call with every argument assumed runs the declaration that the checker resolves; one with only some assumed dispatches on the others. A pointer to F-325.
- *C3, what is visible.* "visible is what the calling component imports" leaves out the component's own declarations. `rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why", step 4: "the unit's own and every import's". `compiler.md:71` has it right: "declares or imports".
- *C4, the exclusion.* "does not exclude the call's argument types": the code asks that the declaration not exclude the parameter types of the **chosen declaration**, at the call's instance (`mayMeet(bestArrow)`; the comment, "does not exclude the chosen arrow's"). So at a plain chosen declaration the arguments' static types leave nothing out.
- *C5, C6, C7:* right against `reachedOverloadings` and `perf-probes/dispatch-functional-methods/REPORT.md`, "1. The design", points 2 and 3.
- *C8, C9, C10, C11:* right against `OverloadingOracle.lteq`, `OverloadSet.AmongApis.invokeParticularMethod`, `CodeGen.forwardToMember` and `OverloadSet.staticParametersOf`.
- *C13.* "from the one helper that the export check reads (`ExportChecker.uncoveredAbove`)": the code generator alone calls `uncoveredAbove`. What the two share is `uncoveredIn`, inside it.
- *C14:* right. `GenericCover`, `genericCoverAbove`; a covering declaration with a varargs parameter is left out there too.
- *C15:* both halves follow from C1 and C12. Nothing new.
- *C20:* every test exists. The gate compiles `tests/CrossComponentDispatchWalk.fss` under the one library alone (`compile-ladder/gate/suite-compiled.tsv`); both libraries were run once, by the rung's skeptic.

**Checks that fail**

- **Ownership, the opening.** It holds two claims: "dispatches over every visible declaration of its name below the declaration that the checker names, ..., **and names an api's uncovered declaration in place of one that the api's cover drops**."
- **Consistency.** C16 against F-621, C18 against C9, C18 against F-325: above.
- **Scope.** C3's "visible", C4's exclusion, C18's two kinds: above.
- **Evidence.** No sentence says of which kind it is. By the sources: which declaration runs is observed, in the tests; how the set is decided, and what is left out for a varargs declaration, is read in the code.
- **Ownership, the decision.** "it builds P-182" is there, but not P-181, whose sentence is this entry's main claim: "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it". `reachedOverloadings`' comment cites P-181 as its ground.
- **Comprehension.** "The set leaves out what another member's own method, its owner's dispatch method at the member's header, already runs, unless that also lies below a member that does not run it and that the first is not below." Neither "that" nor "the first" can be resolved on one reading. "The checker's set" (C18) and "the set" (C3) are two things, and nothing says so. C17 is a sentence and two noun phrases under one "Limits:".
- **Present meaning.** "keeps its direct call and its class file" (C7) and "which still runs" (C18) compare with the tree before the rung. Today: such a call is compiled as a direct call.
- Line numbers in C3, C8 and C11; "whose 24 calls" in C20.

**Plan and rules: the split**

The plan asks whether the set and the cover change apart. They do. The set follows the checker's choice of a declaration (`STypesUtil.reachedOverloadings`); the cover follows the export check (`ExportChecker.uncoveredIn`, F-282) and is carried by the code generator (`CodeGen.apiDeclarationAbove`, `genericCoverAbove`). One rung built the first form of both (climb batch 38c's D), and later rungs changed each apart: the generic cover in climb batch 39b, the set in 42d and 43. Other lines cite F-444 for one or the other, never for both. F-282's opening, on what the export check matches, would not lead a reader to what a **call** runs. So the cover needs an entry of its own.

| claims | goes to |
|---|---|
| C1's first half, C2 to C11, C18 (corrected), C19, C17's first two limits | F-444, the set |
| C1's second half, C13, C14, C17's last limit (a varargs or tuple-parameter declaration at the cover), the second half of C15 where it is needed | the new entry: what a compiled call of an api's declaration runs, where a wider one of the api covers it |
| C12 | the new entry, as a pointer to F-282 |
| C16 | removed; F-621 owns it |
| C15's first half | removed; it is C1 |

- *What a later worker would get wrong,* for F-444, by the sources: that an owner's dispatch followed by a receiver's composes, but not the other way round (`dispatch-functional-methods/REPORT.md`, "1. The design", point 2: "The order matters"). Add it only if the writer finds the decision that it changes.
- *Tests, by what they hold.* The set: `CrossComponentDispatch`, `CrossComponentDispatchMethod`, `CrossComponentDispatchGenericBelow`, `CrossComponentDispatchGenericReach`, `tests/CrossComponentDispatchWalk.fss`. `self` at two places: `FunctionalMethodOverloadSelfPlaces`. One number of parameters: `CrossComponentDispatchArity`. The calls that keep the checker's set: `CrossComponentDispatchAssumption`, `one_library_tests/OneLibraryCrossComponentVarargs`. The cover: `CoverWiderCall`, `CoverWiderArm`, `GenericCoverCall`, `CrossComponentDispatchGenericCover`. The others are F-603's (`CrossComponentDispatchOwnGenericBelow`), F-408's (the two `CrossComponentCoveredTie`), or hold no more than one of these.
- *C21.* "the set kept at a generic, a varargs or an assumed call": the generic one goes, since `5de6ed842d` ended it. Fix 1 in that `SKEPTIC.md` is no longer the tree.
- C17's dotted method: a pointer to F-490, the dispatch in the receiver's class.

**Repoint, after the split**

- To the new entry: P-182, "names the api's wider declaration (F-444)"; F-282, "(F-444, a compiled call of an api's uncovered declaration)"; `sources.md:2040` (`println` of a number, R-1098). P-182 and F-282 are outside the chunk, so they are for the applier.
- F-444 stays: F-408 (twice), F-603, F-621, `compiler.md:71`, `sources.md:2651`. F-408 says "only where the dispatch keeps the checker's set (F-444's limits)", so the limits must keep those words or their sense.

---

## F-592 · a covariant trait's value in a wider instance, compiled · reword

**Settlements**

- *C1, C3 against the source:* `representation-design/05-variance.md`, "2.1 The upcast at run time": bound, passed, returned and held in a field runs (`CovBind`); a dotted call dies (`CovRead`, `CovNumber`); a `typecase` clause and an arm at `C[\Animal\]` are missed in silence (`CovTypecase`, `CovDispatch`). "Only four things look at the interface: a call through it, `instanceof`, `checkcast`, and the descriptors' subtype test."
- *Does it hold at this commit?* By reading, yes. `RTTI.runtimeSupertypeOf` still asks `isAssignableFrom` alone, and R-404 is open. The runs are those of `e95e207f4e`, and the entry says so.
- *C4.* The first half was observed at `e95e207f4e` (`CovObject`, a `VerifyError`). Since then name binding refuses the modifier on an object's parameter (`TypeDisambiguator.refuseVariance`; F-594), so that program compiles no more. The second half is F-594's.
- *C6.* One program shows it (`CovInstance`): a plain declaration at `C[\Animal\]` beside a generic one that dispatch reaches, whose result is used at an invariant type. Row R-538 does not hold this effect, so the observation stays here.
- *C7.* "no library trait uses the modifier" is right (searched in `Library/` and `LibraryBuiltin/`), and P-62 holds it, with microGPT beside it.

**Checks that fail**

- **Ownership, the opening.** After the colon it holds the defects: "a dotted call dies, while a `typecase` clause and a dispatch arm take the next case with no error". These are what P-62 cites, so they go to the head of the body. The claim before the colon is the opening.
- **Scope, C6.** "so a well-typed program with a covariant trait dies with `ClassCastException`" is wider than one program. "can die", with the shape of the program.
- **Comprehension.** C2 uses `Dog` and `Animal` without "with `Dog` below `Animal`", which F-593 has.
- **Ownership, whose the repair is.** The entry has open defects and does not say that variance at run time is future work by the curator's decision (P-62; R-404). A worker who meets the silent miss would set out to repair it. F-593 has these words.
- **Evidence.** "on JDK 25" is the report's. The commit stays, since the runs are its. The limit "against the compiler's prelude" stays; "at one thread" belongs to the run, since the claim is about classes and not about threads.

**Plan and rules.** The plan's fates hold: the call that dies, the match that misses in silence, and C5, the choice that a later worker would get wrong. `IncompatibleClassChangeError` is R-404's message and leaves the entry; "dies (R-404)" is enough. `runtimeSupertypeOf` is F-593's subject: a few words and its number. C4: a pointer to F-594 does, as an object's parameter takes no variance.

---

## F-599 · a numeral beside a value in a call · reword

**Settlements**

- *C1, C2, C4, C6 against the code:* right. `DeclarationChoice.choose`, `besideValues`, `atOneType`; walk's `Numerals.besideValues`, `Numerals.taking`, `NonPrimitive.atValuesBeside`. `NumeralMostSpecificWalk.fss` asserts the nearest of two values, the next one where the first cannot hold the numeral, a function over `Any`, a varargs parameter and two type parameters.
- *C5 against the source:* `rung-numeral-beside-value-generic-equals/REPORT.md`, "5. The answers": `10^n` is the `ZZ32` 100; `2^m` overflows; `1 LSHIFT m` is a `ZZ64` for a `ZZ64` count and a `ZZ32` for each of the other eight integer types. The entry's "a `ZZ32` for an `NN64` or a `ZZ` count" is two of the eight.
- *On which library?* The report's compiled runs, and the gate's of the four tests (`suite-compiled.tsv`), are against the one library. `compiler_tests/NumeralMostSpecificCompiled` alone runs on the prelude. There, by F-366, `u =/= 0` at `RR32` and `RR64` is refused (R-1059) and `u = 0` at `RR32` overflows the stack (R-528).
- *C2, C8, C9: whose are they?* A worker's. `perf-probes/generic-equals/REPORT.md`, "7. Decisions", opens "None is the curator's except where said". Its item 1 is the nearest value (section 4, Q4: "This is the review's reading, taken on the coordinator's word, not the curator's"). Its item 6 is the narrowest type above that declares a numeral coercion. Its item 5 is the receiver: "P-173 speaks of a call's arguments. No decision covers it; the reading is mine." P-173 has left before right. The revised specification states the nearest value and the narrowest type above, but not the receiver (`Specification/basic/conversions-coercions.tex`, "Principles of Coercion").
- *C6, the varargs parameter:* marked as a worker's choice, rightly, but the words can be read over the whole sentence. The other two parts of C6 are P-173's.
- *C12:* the four rows are open.

**Checks that fail**

- **Scope and consistency.** "On both paths" has no library beside it, while F-366 says of the same comparisons "under walk and against the one library". A limit is needed: compiled, as seen against the one library; on the prelude, F-366's two departures.
- **Evidence, a worker's choice stated as a property.** "The nearest value on the numeral's left whose type takes it decides, then the next", "A type that declares no numeral coercion takes a numeral at the narrowest type above it that does", "The receiver of a dotted call is not beside its arguments." Each needs its mark, a worker's choice which the curator has not decided, with the report's section 7.
- **Evidence, its kind.** The entry names tests and does not say what was observed and what was read. The receiver was observed by a probe (`Box(n).same(7)`), and I found no test of the tree that holds it.
- **Ownership.** P-173 holds the same examples: `f = 0.1`, `n = 7`, `f(n, 7)` (C3, whole); `n SEQV 7`; the more specific declaration beside one over `Any` (C6, there as `g(n, 5)`); and that a value whose type cannot hold the numeral does not count (C7). They go.
- **Ownership, the rows.** C12 has R-1277's message, 'Ambiguous coercion', and R-1737's example. "refused (R-1277)" and "a whole quotient of integer numerals stays a `QQ` (R-1737)" are enough.

**Plan and rules**

- *What must stay, since other lines cite it here:* the power and its exponent, with the overflow (P-173, `key.md:92`, `sources.md:2640`); the varargs parameter as a worker's choice (`sources.md:2641`); what a function over `Any` receives, a 7.0 beside an `RR64`, which P-173 does not say.
- *C7* is already in C2's "whose type takes it". What P-173 lacks is that the next value then decides, and C2 has that.
- *C13* is no rule of work: it is what the power's rule means for a program. It is clearest beside C5, not as a sentence of its own after the departures.
- *C10* stays without a change: the places are right, and it has no line number.
- The opening meets the rules and can stay.

---

## For a worker to run

Read in the code, shown by no run. No row is filed for them.

1. F-444, C18: a call with written static arguments goes through `STypesUtil.reachedOverloadings`. Does `f[\ZZ32\](x)`, with a generic `f` in one api and a more specific generic `f` in another, run the second by the value's type, as walk does? The entry can say what the code does, and that no run shows it.
2. F-444: a declaration with a varargs parameter that lies below a chosen declaration without one is never added to the set. No row was found for that direction; R-1308 is the other one, a chosen declaration with a varargs parameter.
