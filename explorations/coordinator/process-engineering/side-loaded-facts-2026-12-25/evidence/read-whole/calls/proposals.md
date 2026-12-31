<!-- The writer's proposals for the clarity workflow's chunk "calls", 2026-12-25: for each of the four entries, its meaning, where each claim of its old text stands by the numbers of plan.md, the source of what changed, and what was added. -->

# Proposals for the chunk "calls"

F-443, F-592 and F-599 are rewritten in place. F-444 is split: the set stays, and the call at an api's cover becomes a new entry. No ledger row names one of the four, so there is no `proposals.rewrite` and no `proposals.add`. The new texts stand whole in `clean.txt`, one a line, and in `proposals.apply` or `splits/F-444/`; they are not copied here. Nothing was run. Where I give no source for a sentence, it is the old claim in other words.

## F-443 (clean.txt line 1)

- **Meaning:** changed in four places.
  - The opening covers a stop of the code generator too, by "fail to compile" (R-1245).
  - The list says that it is not whole. The assessment names more open rows that fit it.
  - The checker does not refuse `l[#]` and `l[1#2]`. It types them as something other than a `List`, and refuses a call that needs one (R-1273, R-1159, R-1283).
  - R-1726 can also die (its row).
- **Fix round:** R-1464, R-1726, R-1729 and R-1740 have their conditions back, in a few words from the rows, and the list says that each holds only under its row's. R-1277 is the row's general case, with the shift as the example. "Not traced" is back for R-1442 (its row). The subscripts are typed "at a wider trait": `Indexed` or `ZeroIndexed`, by the three rows. The prelude's sentence says what the three rows show.
- **Claims:** C1 is the opening. C2 to C5, C7 and C8 are the four groups, each row in a few words; C3 is the head of the first. C6 and C10 kept. C11 as the prelude's sentence and the evidence. C12: the rehearsal kept.
- **Removed:**
  - C9, R-995. The task looked for: planning the switch-over. `PLAN.md:74` has the row by its number, and no program fails by it.
  - Each row's message, example and cause; `s[2:]` (F-396 has it); that the checker accepts the array literal at a call (F-448 has it). The task looked for: finding whether a failure is known, or repairing it. The few words lead to the row, and the row has the rest.
  - The pointers to F-490 and F-366. Whoever takes up R-1464 or R-1277 finds both entries by a search for who cites the row.
  - The six reports on where a row was found. The rows name their sources.
- **Added:** "some of the open ones; the ledger holds more". Without it, whoever meets a failure that is not listed takes it for a new one.
- **Against the plan:** the plan keeps every open row; R-995 goes by the test, as said.

## F-444 (clean.txt line 4) and the new entry (line 5)

- **The split.** The set follows the checker's choice of a declaration, the cover follows the export check, and later rungs changed each apart. F-282's opening, on what the export check matches, would not lead a reader to what a call runs, so the cover gets an entry of its own. P-182 means the new entry.
- **Meaning:** corrected in five places, each read in the code.
  - Visible is what the component declares or imports (`rung-compiled-dispatch-components/REPORT.md`, step 4: "the unit's own and every import's").
  - The exclusion is asked of the chosen declaration's parameter types, not of the argument types (`mayMeet(bestArrow)`).
  - A call with written static arguments does not keep the checker's set. `rewriteApplicand` keeps it for a type assumption alone, and `reachedOverloadings`' comment says what a written argument does.
  - A call of another number of parameters does not keep it either. It reaches only its own group (R-1310). A call of a dotted method does keep it (`selfPlace(bestArrow) == Some(-1)`).
  - The export check and the code generator share `uncoveredIn`, inside `uncoveredAbove`, which the code generator alone calls.
- **Fix round, F-444:**
  - The checker's set holds only what lies at or below the chosen declaration (`STypesUtil.isDynamicallyApplicable`: "If this is not a subtype of the best arrow, then it cannot be picked at runtime"). A second member by a coercion: `compiler_tests/CallerOverloadArm`, its header comment.
  - What the method of `forwardToMember` is for, and that a generic member gets none: the function's comment.
  - The third case and the rule for leaving out, in other words: `runs` and `leftOut` in `reachedOverloadings`.
  - `CallerOverloadArm` is back. Its api's component has a `q(x: Narrow)` that it does not export, so it shows whether an arm calls the dispatch method or the body.
  - The cover has a pointer to F-282. R-1257 stands as a departure, and the tuple parameter as R-1310 counts it.
- **Fix round, the new entry:**
  - It speaks of functions. `uncoveredIn` keeps a `DeclaredFunction` alone, and the comment of `apiDeclarationAbove` leaves a functional method out.
  - A component need not declare the narrower function, but it may (F-282: "needs no declaration in the component"). The old C12 said that it has no method.
  - The limits say what the call then names. That such a call dies is not said, since no run shows one.
- **Claims:**

| claim | stands |
|---|---|
| C1 | first half: F-444's opening; second half: the new entry's |
| C2 | both |
| C3 to C7 | F-444, the set, corrected as above |
| C8 to C11 | F-444, "How it works"; C9's cover also in the new entry |
| C12, C13, C14 | the new entry; the cover itself is a pointer to F-282 |
| C15 | first half is C1; second half in the new entry, as the reason for the call |
| C16 | removed |
| C17 | R-1675 and the dotted method in F-444; the cover's limit in the new entry |
| C18, C19 | F-444, "Limits" |
| C20 | the tests that hold a rule, in the entry whose rule it is |
| C21 | copied to the side that each source serves |

- **Removed:**
  - C16. It is false since `b82bca83f0`: two plain declarations cost one question on types (F-621, `TypeSchemaAnalyzer.subtypeEDInner`). The task looked for: changing `reachedOverloadings`. F-621 has the right choice, and F-444 points there.
  - Seven tests: `note.txt` lists them. The task looked for: which test to trust after a change. Each is in F-603 or F-408, or holds no more than one that stays.
  - "24 calls", and that the walk test ran under both libraries. The gate compiles it under the one library.
  - Line numbers.
- **Added:**
  - What the checker's set and a member's own method are. The old text used both without a word on them, and the rule cannot be read without.
  - "A declaration with a varargs parameter is never added" (`reachedOverloadings`' comment). It is the other direction of R-1308. A worker on varargs would take the row for the whole limit.
  - The new entry's limit names a covered declaration that is generic (`plainForCover(d)` in both functions). The old limits did not have it. It bounds the opening.
  - "It builds P-181" (P-181's sentence; the function's comment cites it).
- **Not added:** that an owner's dispatch followed by a receiver's composes, and the other order does not. It bears only on whoever changes the three cases, and the design's section, which the entry names, says it.
- **For the applier:** F-444 has no pointer to the new entry, since `record.py split` puts no number into the kept line. If wanted, add "(F-N, a call at an api's cover)" after `genericCoverAbove` once the number is known.

## F-592 (clean.txt line 2)

- **Meaning:** unchanged but for one bound: "dies with `ClassCastException`" is what one program did (`CovInstance`; report, section 2.5), so the claim is "can die".
- **Fix round:** wording alone. The belief that a later worker would hold is now denied outright. The instance is the one taken from the value (`CovInstance`: a `Cell[\Dog\]` where the call was typed `Cell[\Animal\]`). The JVM descriptor is told apart from the run-time one.
- **Claims:** C1's first half is the opening, its second opens the body. C2 with `Dog` below `Animal`. C3 without the message. C5 and C6 kept. C7: the prelude stands with the evidence. C8 and C9 kept.
- **Removed:**
  - C4, an object's class. The task looked for: carrying variance to run time. Name binding refuses the modifier on an object's parameter, which the pointer to F-594 says.
  - C7, no library trait uses the modifier: P-62 has it. "At one thread": the claim is about classes. The JDK and the programs' names: the report and `run.sh`.
- **Added:** whose the repair is (P-62). Without it, a worker who meets the silent miss would set out to repair it.

## F-599 (clean.txt line 3)

- **Meaning:** changed in two places.
  - Four properties are now marked as a worker's choices, by `perf-probes/generic-equals/REPORT.md`, "7. Decisions" ("None is the curator's except where said"), items 1, 2, 5 and 6. The fifth, on varargs, was marked already; its section 15.6 says that "the words that the curator read do not hold it". P-173 has the left before the right, so what is a choice in the first is the nearest of several.
  - "A `ZZ32` for an `NN64` or a `ZZ` count" is now "for a count of any other integer type" (the rung's report, section 5: "a `ZZ32` for each of the other eight").
- **Fix round:**
  - The left before the right is said as P-173's. The worker's choice is the nearest of several on one side.
  - The single conversion has its case, a value that is itself converted (`generic-equals/REPORT.md`, section 7, item 2: `r(f, 0.1)` for `r(a: RR64, b: RR64)` and an `RR32` `f`).
  - The failures against the prelude are out again. They are gaps of the prelude's library, not departures from the rule, and F-366 has them (R-528: "The numeral of `c = 0` has the type of `c`, so the call reaches that `=`").
  - The report for both at a wider type is back (`rung-library-integers-order-of-operands/REPORT.md`, section 1, item 3). The older report's "5. The answers" has `n SEQV 7` as `false`, so the pointer to it now excepts `SEQV`.
  - The varargs parameter points to the section that says whose the choice is, 15.6, item 2.
  - The shift is told as the shifted number's type, and the quotient as one whose value is whole.
- **Claims:** C1 is the opening. C2, C8 and C9 among the choices. C4, C5, C10 and C12 kept. C6: what a function over `Any` receives, and the varargs parameter. C11 opens the body. C13 stands beside C5's power. C14 with one test more. C15 with the sections that hold the choices.
- **Removed:** C3, C7, and of C6 `n SEQV 7` and the more specific declaration. The task looked for: writing or judging a call with a numeral. P-173 has each of them, with its example, and is the first pointer.
- **Added:**
  - `compiler_tests/NumeralEqualsNumberCompiled`, which holds the rule on the prelude at `NN32` and `NN64`.
  - That the receiver was seen in a probe alone. Whoever changes `besideValues` has no test that turns red for it. The assessment looked for one and found none.

## For a worker to run

Read in the code, shown by no run. No row is filed for them.

1. F-444: a call with written static arguments, `f[\ZZ32\](x)`, with a generic `f` in one api and a more specific generic `f` in another. Does it run the second by the value's type, as walk does? `STypesUtil.rewriteApplicand` sends it through `reachedOverloadings`.
2. F-444: a declaration with a varargs parameter that lies below a chosen one without. `reachedOverloadings` never adds it (`!varargs(ty)`).
3. The new entry: a call of an api's covered declaration that is generic, or that differs from the covering one at a varargs or a tuple parameter. `apiDeclarationAbove` and `genericCoverAbove` answer null, so the call names the covered declaration.

## Questions for the curator

None.
