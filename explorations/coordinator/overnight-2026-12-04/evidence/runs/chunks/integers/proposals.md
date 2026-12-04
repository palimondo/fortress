<!-- The writer's proposals for the re-sort's chunk "integers" (26 entries of FACTS), night of 2026-12-04, at base 832988d7c: for each entry its clean line, where each claim of plan.md stands now, the departures from the map, the sentences added and the questions for the curator. -->

# Proposals for the chunk "integers"

The clean lines are in `proposals.apply` and `clean.txt`; this file does not repeat them. The chunk goes from 26 entries and 29,458 characters to 22 entries and 27,607 characters (26,683 after the first round). Four entries merge: F-125 into F-124, F-261 into F-263, F-359 into F-388 and F-361 into F-379. No entry is split, and no entry is removed whole. Rows: five rewritten (`proposals.rewrite`: R-1083, R-501, R-700, R-1115, R-908) and one added (`proposals.add`: R-?1). Meaning is unchanged in every entry, except where a section below says otherwise. Nothing was run: Python and awk needed an approval that this session cannot get, so the row limits were measured with `wc -L` and `cut` (longest row 1,049, longest claim cell 287, longest notes cell 654).

## Rows

- R-1083, R-501, R-700: each named a FACTS entry (F-128, F-316, F-130); the `F-N` is cut and nothing else changes.
- R-1115: named P-178, F-379 and F-388; the pointers are cut, and "(P-178)" is said in words, "as the curator decided".
- R-908: widened to strings. The prelude's `opr ===(a:String, b:String) = a=b` (`Library/CompilerLibrary.fss:68`) answers two equal strings built apart `true`, where strings are reference objects. No row held it (the assessor's `ledger-find` searches). The string half is by reading: the rung's run (`rung-seqv-meaning/REPORT.md`, "Programs run old against new") compared two literals, which are one object anyway. P-38 and P-167 are cut from the notes and said in words. Status and class kept.
- R-?1 (new, section 4): the specification's method entry for `⊽` describes `OR`. Class `design limit (specification)`, as R-501's text defect is; status `NEGATIVE-VERIFIED` with reproducer `none`, as R-501. Found by climb batch 35b rung E's skeptic (PLAN.md's E.skeptic.3). The assessor named R-394 as precedent; R-394 is fixed, so R-501 is the closer one.
- R-1081 is `CONTESTED`: F-388 keeps its behaviour as a limit, with words on what the row holds.
- No row is `POSITIVE-VERIFIED` to close.

## The entries

### F-313 (rewritten)

- c1: the opening. c2: the body's second sentence, without `NN32`'s `CHOOSE` (removed here: F-305 states the binding, so a reader who works on `CHOOSE` finds it there). c3: the body, "the new" cut as history. c4: the body, the line number replaced by the method `transfer`. c5: cut to a bare verdict, "which matches a declared type by its simple name (R-886)". The `UnsignedLong` example is removed: since the number-object merge no library type has that name, so it shows no contrast that a worker would act on; R-886's notes and `XXXNativeHelperOwnUnsignedLongCompiled.test` keep it. c6: the body; `BOXMINUS` tied to `DOTMINUS` by R-348. c7, c8: kept.
- Departs from the map ("stays as it is"): the line number, the stale `UnsignedLong` contrast and the `CHOOSE` binding that F-305 owns.
- Question for the curator: R-886's mechanism (the simple name) now reaches a program's own type named `NN64`, which is not measured. Should R-886's notes say so? This chunk leaves R-886 as it is.

### F-124 (rewritten; takes F-125)

- c1: the opening, now for both paths, with the types of each path in the body. c2 (`narrow` keeps the low 32 bits, compiled): moved to F-331, sentence "Its `narrow` of a `ZZ64` or an `NN64` keeps the low 32 bits ...". c3: "`<<`, `>>` and `<<<` keep their own rules" stays; "`asZZ32` throws out of range" moves to F-331 with c2. c4, c5, c6: moved to F-132 ("On the compiled path it holds on `ZZ32` and `ZZ64` ..." and the two sentences after it). c7: the body, R-386 cut (fixed), the property kept. c8: `IntSemanticsRungB.fss` copied to F-331 and F-132 and kept here; `Integer3.fss` goes with c5 to F-132 (against the map's "stays": it serves only addition and subtraction). c9: kept here, copied to F-132 and F-331.
- From F-125: c1 to the opening and the walk types; c2 "It builds P-69"; c3, c4 the `ZZ` `shift` sentence; c5 "the compiled path declares no `shift`" as a bare verdict with R-383; c6 the walk test; c7 the walk report.
- Added: "the compiler's prelude declares no shift on `NN32` and `NN64` (R-442)". It is the condition that the merged opening needs: a worker would otherwise expect the compiled `NN32` shift to work (assessor, "What the merge with F-125 needs").
- Opening: the subject's own names, `LSHIFT`, `RSHIFT`, fixed-width.

### F-125 (merged into F-124)

Every claim is placed under F-124 above. Live citation: `review-queue.md:1243`, which keeps F-125, since item 251 asks about F-125 itself (`repoint.md`).

### F-126 (rewritten)

- c1: the opening. c2: the body, with its row R-383 (the opening's limit moved out). c3: kept, with a few words. c4: kept as the requirement "a parameter of the library that `shift` would shadow is named `amount`": a worker who names a library parameter `shift` breaks every program under walk. c5: kept.
- Departs from the map ("stays"): the defect needed its row.

### F-128 (rewritten)

- c1: the opening and the body's first sentence. c2: kept. c3, c4, c5: kept as bare verdicts. c6: the message cut (R-1083 holds it). c7: kept as the condition that bounds c6. c8: kept; the assessor's reading settles it: the keyword half cites R-652; the varargs half is a limit, since a varargs type is not a first-class type and no program is known to reach it. No new row. c9, c10: kept.
- Added: "`Coercions.coerceTuple` returns no conversion at a varargs element and has no case for a keyword element". It is the route for a worker who fixes the case (the rule on mechanism). The code says `null`; the entry says "no conversion".
- Question for the curator: should the varargs element get a `CONTESTED` row, "not measured", though no program is known to reach it? This chunk files none.

### F-130 (rewritten)

- c1: the opening, and its second half in the body. c2: kept, with its few words. c3: kept. c4, c5, c6: one sentence with the bare verdict R-700. The formula, the condition and the modulus 2^48 are R-700's. The old "2^width of its type `N`" was wrong for `N` = `ZZ32` (R-700 and `wrap-dependent-code.md` section 11 say 2^64); it leaves with the restatement, and the row's text is right. c7, c8: kept.
- Departs from the map ("stays"): the restated row and the wrong width.

### F-131 (rewritten)

- c1: the opening and the first two sentences. c2: kept. c3, c4: cut to one sentence of pointers (F-342, F-341 hold them). c5, c6: kept. c7: kept, without "yet", with its row R-575 (the map's section 8; R-575 holds the conflict, P-75 the decision). c8: kept as a pointer with words. c9, c10: kept for F-228's chunk, in these words: "Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32` (F-344), and an empty `SUM` over an additive group that is not a number dies (R-436)." Place: kept in F-131 until the chunk inference lands, then F-228 (for claim 10, the home that the judge of chunk inference names). c11, c12: kept; "It builds P-43" gets its few words.
- From F-90 (chunk arrays), claim 8, "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0": not taken in, against the map. F-131's opening does not lead a reader who looks for `QQ`'s rounding to it, and P-54 states the rule, R-795 holds its later change and its test `tests/NumberOrderListDeclarations.fss`. A worker who changes `QQ`'s rounding reads P-54 and R-795 and decides the same. So the claim is removed when chunk arrays cuts it from F-90. The other way, a new entry with the test, is the judge's to choose.

### F-132 (rewritten; takes F-124's overflow)

- c1: the opening (both paths) and the walk sentence. c2: kept, with words. c3: kept; P-72 and P-161 cut beside F-331, which builds them; the shift pointer moves from F-125 to F-124. c4: kept. c5: kept, with R-453 and R-1208 each described as its row says (the old words fitted R-453 only). c6: cut to "Its powers break the rule (F-263)": F-263 owns the compiled power and now names R-441, R-523, R-524, R-525. c7, c8: kept. "The compiled path is outside this fact" is cut: it is false once F-124's claims arrive.
- From F-124: c4, c5, c6, `Integer3.fss`, `IntSemanticsRungB.fss` and report section 1. The opening, "Fixed-width integer arithmetic raises a catchable `IntegerOverflow` when its result does not fit", leads a reader who looks for the compiled overflow here.

### F-138 (rewritten)

- c1: the opening (with `MAXNUM` and `MINNUM`). c2: the body's first sentence. c3: kept. c4: kept as the family's condition with a numeral, with F-341 and its test. c5: kept, with the few words of R-442: the check of 2026-11-24 was a false alarm (the assessor's settlement). c6, c7: kept.

### F-139 (rewritten)

- c1: the opening and the body's first sentence. c2, c3: kept. c4: cut to a bare verdict, "fails (R-528)". c5, c6, c7: kept.

### F-261 (merged into F-263)

- Departs from the map, which merges it into F-331. Every claim that stays goes to F-263, so F-263 takes its main claim. c1: "unsigned keeps the bits" is F-331's claim; the example `unsigned(-1)` = `4294967295` is removed: a worker who converts a negative value with `unsigned` reads F-331 and decides the same. c2: F-263, "`unsigned` keeps the bits (F-331), so `2^unsigned(-1)` raises `IntegerOverflow`, not a sign error". It stays because a worker who writes a test of a negative exponent's conversion would otherwise expect a sign error. c3: a limit, not a row, as the assessor settled: "a probe observed this once, and no test checks it". c4: F-263's detail, "for `unsigned`, ...".
- Citations: only the orientation tool's example argument (`repoint.md`).

### F-263 (rewritten; takes F-261)

- c1, c2: the opening and the next two sentences. c3: kept with words. c4: kept. c5: kept. c6, the checker's acceptance of the library's powers: removed. A worker who changes a power's declaration runs the gate, whose distance stage of 0 (F-53) covers every library site; report section 4 goes with it. c7: kept: it tells a worker that the compiled power's defects do not block microGPT. c8, c9: bare verdicts; "P-153 lists this" is cut. c10, c11: kept, without section 4.
- Added: R-524 and R-525, from F-132, so that the compiled power's three overflow rows have one home.
- The opening now says "raises an error unless the base is 1 or -1" (the check's rule fix): "exact only at" invited the reading that other bases give an inexact value, which is the compiled defect R-441, not walk's rule.

### F-280 (rewritten)

- c1: the opening and the body's first sentence, the line numbers replaced by the declarations. c2: kept as a bare verdict. c3: kept; F-366's claim 7 says the same, so its pointer is cut (plan.md). c4: kept; "there whatever the condition" now says "at element types totally ordered or not", from `ListEqualityElementwise.fss`'s header. c5, c6: kept.
- From F-324, claims 4 and 5: not taken in, against the map. F-280's opening is about `=/=` and `assert`; it could hold mixed-number equality only as a second claim. A reader who looks for it goes to F-324, which F-131 and `tools/orientation/regression/key.md:329` cite for it.

### F-305 (rewritten)

- c1: the opening and the body's first sentence, line numbers cut. c2: kept with words. c3: kept; the pointer to F-313 is cut (F-305 owns the binding now). c4: kept. c5: kept as the property, "share no state"; "no longer corrupt" was repair history. c6: kept, the line numbers cut. c7, c8: kept.
- Departs from the map ("stays"): line numbers and the opening's four claims.

### F-316 (rewritten)

- c1, c2: the opening and the body. c3: gone at the base (the map). c4, c5, c6: kept. c7: kept, the fixed rows' numbers cut. c8: kept. c9: cut, as the map says; review-queue item 333 holds the question, and "at a natural `n`" keeps the limit.

### F-324 (rewritten)

- c1: the opening and the body's first sentence, the line numbers replaced by the trait's name. c2: kept with words. c3: gone at the base. c4, c5: kept here, against the map (see F-280). c6: kept; "the five former listed types" is named from `rung-number-open/REPORT.md`: `genType` makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `IntLiteral`. A worker who adds a number type or edits the generator needs that list. c7, c8, c9: kept; c7 is not copied to F-280.
- Opening: one claim, `Number` declares no member, with what each type declares in its place.

### F-326 (rewritten)

- c1: the opening and the body's first sentence. c2, c3: kept. c4: kept, worded by what R-908 now holds (integers and booleans agree with the rule; floats and strings do not); P-38 cut. c5, c6: pointers with words. c7: now "the library's `=` on a tuple of four or more elements falls back to `SEQV`", as R-923 says. c8, c9: kept.

### F-331 (rewritten; takes F-124's conversion)

- c1: the opening names the three kinds; the getters in the body. c2, c3, c4: kept. c5: kept, with "converts out only by its getters" from the old opening. c6: kept, "Meaning:" cut. c7: kept. c8: kept with words. c9, c10: kept.
- From F-124: c2 and c3's `asZZ32`, with `IntSemanticsRungB.fss` and report section 1. The opening names `narrow` and the getters, so a reader who looks for the compiled `narrow` finds it.
- From F-261: c1 is this entry's own claim; nothing is added.

### F-388 (rewritten; takes F-359)

- c1 to c11: kept as they stand, with R-1081's few words: "a static error that the specification's `typecase` section does not name" (the map's section 8; the assessor's settlement). The word "contested" is not used: a pointer carries its subject, not its status.
- From F-359: one sentence of evidence, "The team first wrote these types as objects and made them traits later ...", with the review in the detail. `PLAN.md:12` cites F-359 among its probe records, so the claim moves and is not removed.

### F-359 (merged into F-388)

- c1, c2: their conclusion is F-388's new sentence; the dates and commits go to the history. c3: in that sentence ("both reasons are gone"). c4, c5: the evidence for c6; they go to the history with the review that holds them (the review's section is in F-388's detail). c6: in that sentence. c7: "read in the history and the team's texts" stays; the `git log -S` command goes to the history. c8: F-388's detail.
- A decision for the removed part: a worker who changes the number types' form now reads P-178, which is built on both paths (F-379, F-388); the dates and commits change nothing for that worker.

### F-361 (merged into F-379)

- c1 to c5, c7: removed, as the map says (history of a probe on `832f7d0d91` that landed nothing). A worker on the number objects reads F-379's landed state; the probe's measures change no decision now. The test name in c3 is gone (now `tests/GenericBesidePlainReturnParam.fss`). c6: already F-379's claims (F-379, F-382). c8: F-379's detail, "the probe of the merge in a scratch tree".
- Live citations: `PLAN.md:12`, `review-queue.md:1373` (`repoint.md`).

### F-379 (rewritten; takes F-361)

- c1: the opening. c2, c3: kept, the line numbers replaced by the table `NATIVE_NUMBER_OBJECTS`. c4: kept, R-959 cut (fixed), F-382 kept. c5, c6: kept. c7, c8: kept for F-252's chunk, in these words: "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." This drops "(R-550, fixed)" from the base's words, by the rule on closed rows; the applier cuts these words. Place: kept in F-379 until the chunk overloading lands, then F-252. c9: kept. c10: "It builds P-178's one-library half", with words. c11, c12: kept; c12 is also F-252's copy.

### F-403 (rewritten)

- c1, c2: the opening and the body's first sentence. c3, c4: kept; c4's form is marked as the rung's choice with its report section, "Decisions". c5: the status words cut ("a default ... which the curator has not decided"); the choice is marked. c6: kept. c7, c8, c9: kept for F-26's chunk, in the base's words ("Under walk, a program that imports the APL experiments' `AplCore` ... every visible declaration of the name."). Place: kept in F-403 until the chunk overloading lands, then F-26. c10: cut, as the map says; F-416 holds it. c11: gone at the base. c12: kept and copied to F-26, with the evidence corrected: the compiled run under the one library is gated by the gate's suite list, and `OneLibraryBooleanEquivalence.test` only compiles. c13: kept and copied.
- Question for the curator: the top-level form of the one library's boolean operators is a choice of two rungs. Is it a rule now, to state in POSITIONS? Until then the entries mark it as a choice.

### F-411 (rewritten)

- c1, c2: the opening and the body's first sentence. c3: kept. c4: kept; the status words cut, the choice marked with its report section. c5: kept, with the new row R-?1. c6: kept. c7: kept, with the evidence corrected as in F-403. c8: kept.
- Departs from the map ("stays"): the status words, the new row and the evidence.

### F-168 (rewritten)

- c1: the opening. c2: the body's first sentence. c3 to c8: kept. c9: kept, with section names in place of line numbers.

### F-172 (rewritten)

- c1: the opening, which now names the overview of operators, where the `GCD` and `LCM` rule stands. c2 to c8: kept. c9: kept, with section names in place of line numbers.

## Second round, from `check.md` and `cold-read.md`

Each point of `check.md` is fixed as it proposes, except where this list says otherwise.

- F-313: walk runs the helpers, which give the glue's values; R-886's pointer says what it does to a worker.
- F-124: the opening pairs `LSHIFT` with 0 and `RSHIFT` with the sign. "No shift on `NN32` and `NN64`" is narrowed to "no `LSHIFT` or `RSHIFT`": the prelude declares `<<`, `>>` and `<<<` on both (`compiler_tests/XXXNNShiftRungP.test`). "On the compiled path" now says "against the compiler's prelude". Meaning: narrowed back to the source.
- F-126: the name is free on the compiled path only against the prelude, until the switch-over (R-383's notes). The `amount` sentence no longer reverses the relation.
- F-130: the prelude "inverts the spellings" (R-348's claim), not "spells them otherwise".
- F-131: the numeral sentence says which numeral type each converts from (F-79). The `=` pointer keeps "at each number type that it converts from or into".
- F-132: "three kinds of operation raise nothing" is walk's again, placed beside the walk sentence. P-72 and P-161 now stand in F-331 (coverage).
- F-138: the numeral sentence is back to its source's scope, `NN32` only. The wider form is not settled by a bounded read: a numeral that the other type cannot hold is not measured. "promote to" is now "the narrowest type that both arguments convert into" (the report's section 1).
- F-139: "no other number type converts into `RR32`; a numeral does (F-79)". The base's "nothing converts into" was false for numerals.
- F-263: the opening (see above); each prelude row now says what it holds.
- F-280: the opening drops its example; the fallback is `a SEQV b`, identity only for a reference object; "outside its conditional order" is spelled out.
- F-305: the overflow region is "`k` past the end of the safe-bound table"; the sweep compared both the helpers and walk's glue with the exact value.
- F-324: the counts are corrected to 28 declarations for 14 coercions, and `genType`'s list has `ZZ32` in place of `IntLiteral`. Both were false today: I re-read both by grep (`Library/FortressLibrary.fss`, `FortressBuiltin.fss`, the `=` bodies that convert; `Library/ReflectiveQuickCheck.fss`, `genType`). The opening names the cross-type `=` again, so that the departure from the map keeps its condition.
- F-326: the numeral sentence keeps "so it is `SEQV` a computed `RR64` of the same bits", and the string literals are one object "on both paths" (F-343).
- F-331: "under walk" restored to the `ZZ` sentence; "no conversion goes through a coercion" given P-161's meaning; "It builds P-161 ... and P-72 ..." added.
- F-388: F-359's sentence now says that P-178 decides the object form, in place of "the sources do not settle whether the trait form is the team's decision in the sense of P-26". Meaning: the history sentence, moved into a present entry, read as an open question; P-178 settles it and is built (F-379). "the selection" and "the first set's" are spelled out.
- F-403, F-411: the form is "a worker's choice", with its report's "Decisions".
- F-379: "value objects already"; "each built-in number type".
- F-172: `ZZ`'s `shift` is the chapter's ⌊x·2^k⌋ at any count, with a pointer to walk's limit in F-124.
- Rows: R-501's and R-1115's line numbers are now the base's, with the commit.
- `concepts.md`: six terms added; "For the skill writer" now lists the two false sentences on `asFloat` (`library.md:23`, `revival-changes.md:112`).
- Not changed: F-316 and F-168 passed.

## Notes for the coordinator

- `tools/orientation/regression/key.md:661` is stale (`concepts.md`, "For the skill writer").
- No entry outside the chunk is written. The parts for other chunks: F-131's `SUM` sentence (to F-228, chunk inference), F-403's `AplCore` sentences (to F-26, chunk overloading), F-379's load-check sentence (to F-252, chunk overloading). F-90's claim 8 (chunk arrays) is not taken in: it is removed when chunk arrays cuts it.
