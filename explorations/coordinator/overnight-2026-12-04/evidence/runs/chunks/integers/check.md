<!-- The checker's report for the re-sort's chunk "integers" (26 FACTS entries), night of 2026-12-04, at base 832988d7c: fidelity of each rewritten entry against FACTS, plan.md, assessment.md and the cited code, rows and reports; the cold reader's answers against the source meaning; coverage of every claim of plan.md; the re-sort's rules; and what each entry's new text adds. -->

# Check of the chunk "integers"

Read: `proposals.md`, `proposals.apply`, `clean.txt`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `plan.md` (head and each entry's claims), `tools/record-clarity/resort.md` and `writer.md`; each entry at the base (`832988d7c`; none changed since, by `cmp` against `main`); each cited row (`facts-extract.sh`); P-26, P-37, P-43, P-47, P-54, P-69, P-72, P-73, P-153, P-161, P-178; F-79, F-341, F-342, F-343, F-416; and by bounded reads the code, tests and specification lines named below. Nothing was built or run but `git`, `grep`, `sed` and a length count.

## Summary

| Entry | Verdict |
|---|---|
| F-313 | wording (2) |
| F-124 (takes F-125) | wording (3); concept (1) |
| F-126 | wording (2) |
| F-128 | concept (1) |
| F-130 | wording (1) |
| F-131 | wording (2) |
| F-132 | wording (1); coverage (1) |
| F-138 | uncertain fidelity (1); wording (1); concept (1) |
| F-139 | wording (1) |
| F-263 (takes F-261) | rule (1, the opening); wording (1) |
| F-280 | rule (1, the opening); wording (2) |
| F-305 | wording (2) |
| F-316 | pass |
| F-324 | uncertain fidelity, settled false (2); rule (1, the opening); concept (1) |
| F-326 | wording (1); concept (1) |
| F-331 | wording (2); coverage (1) |
| F-388 (takes F-359) | wording (2); concept (1) |
| F-403 | wording (1); concept (1) |
| F-411 | wording (1) |
| F-379 (takes F-361) | wording (1) |
| F-168 | pass |
| F-172 | wording (1) |
| F-125, F-261, F-359, F-361 (merged) | coverage pass; see their takers |
| Chunk files | rule: `concepts.md` "For the skill writer" misses two false skill sentences; rule: R-501 and R-1115 rewritten with stale line numbers |

Fidelity holds otherwise: no rewritten entry changes a claim's meaning beyond the departures that `proposals.md` names and the sources hold, and each fix of a claim found false (F-130's width, F-132's R-1208, F-326's R-908, F-403's and F-411's evidence, F-411's `NOR` row) agrees with its source. The failures below are mostly old wording that the rewrite kept and the cold reader could not read, two counts and a type list in F-324 that are false today, and three places where a shortened sentence dropped a condition.

## The entries

### F-313

- **Fidelity.** Holds. "The one library's `NN64` `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` name helpers of `simpleUnsignedLongArith`" matches `Library/FortressLibrary.fss`, value object `NN64` (the four `builtinPrimitive` strings). "the prelude's `NN64` `asString` and its prefix `BOXMINUS` ... call the same helpers" matches `CompilerBuiltin.fss` (`getter asString` calls `junsignedLongToString`, `opr BOXMINUS` calls `junsignedLongWrappingNeg`). "which matches a declared type by its simple name (R-886)" is R-886's claim; `BuiltinPrimitiveRewriter.transfer` matches `declared.equals("NN64")`. The cut `UnsignedLong` sentence stays true in R-886's notes and no live file needs it (`compiler.md`, "Natives", says `NN64`): removal passes.
- **Comprehension.** The reader could not tell whether "Under walk these keep the glue classes' values" means that walk runs the helpers or still runs the glue classes. The source (`rung-natives-unsigned/REPORT.md` section 1, "Under walk no value moves") means the first: walk runs the helpers, which give the glue's values. The reader also could not tell what R-886 does to a worker.
- **Wording.** "Under walk, which runs these helpers too, they give the values that the glue classes gave."
- **Wording.** "which matches a declared type by its simple name, so a program's own type of a library type's name takes that type's transfer (R-886)". This is R-886's claim in its own words.

### F-124 (takes F-125)

- **Fidelity.** One added sentence is broader than its source: "the compiler's prelude declares no shift on `NN32` and `NN64` (R-442)". The prelude declares `<<`, `>>` and `<<<` on both (`CompilerBuiltin.fss`, value objects `NN32` and `NN64`). It lacks only `LSHIFT` and `RSHIFT`: `compiler_tests/XXXNNShiftRungP.test` expects 'Could not check call to operator LSHIFT'. The next sentence of the entry, "Its `<<`, `>>` and `<<<` keep their own rules", then reads as if it contradicts this one. The cold reader took "no shift" whole: "Write no compiled test of an `NN32` or `NN64` shift".
- **Fidelity.** The opening "`LSHIFT` and `RSHIFT` ... give 0 and the sign" lost the pairing of the source's "`LSHIFT` gives 0 and `RSHIFT` the sign" (F-124 and F-125 at the base; P-69). The reader caught both readings.
- **Comprehension.** "on the compiled path": the evidence (`compiler_tests/IntSemanticsRungB.fss`) and the added sentence are the prelude's; the reader could not tell. "Its `<<`, `>>` and `<<<` keep their own rules": the report (`rung-int-semantics-compiled/REPORT.md` section 1) says only that the rung left them unchanged.
- **Wording.** Opening: "`LSHIFT` gives 0 and `RSHIFT` the sign at or beyond a fixed-width integer type's width, and both reverse direction on a negative count."
- **Wording.** "Under walk this holds on `ZZ32`, `ZZ64`, `NN32` and `NN64`. On the compiled path, against the compiler's prelude, it holds on `ZZ32` and `ZZ64`: the prelude declares no `LSHIFT` or `RSHIFT` on `NN32` and `NN64` (R-442)."
- **Wording.** "Its `<<`, `>>` and `<<<`, which the rung left as the team wrote them, keep their own rules, but ..."
- **Concept.** A ledger row that lists several faces of one gap: R-442 ("conversions and operations" that the prelude lacks) is cited here for shifts, in F-138 for `NN32` into `ZZ64`, and in `compiler.md` for `RR64` from `ZZ32`. The reader took `records.md` to say that a row holds one gap. Define in `references/records.md`, where the row is described.

### F-126

- **Fidelity.** "The compiler's prelude declares no `shift` (R-383), so the name is free on the compiled path" drops a condition: R-383's notes say that at the switch-over `shift` "becomes a reserved name", and `references/library.md` puts the reservation in the phase that binds names, which both paths run. Under `FORTRESS_LIBRARY=one` the compile reads `ZZ`'s `shift`. The reader found this limit on their own.
- **Comprehension.** "a parameter of the library that `shift` would shadow is named `amount`" reverses the relation (a parameter named `shift` would shadow the method), and the singular hides that it is every such parameter.
- **Wording.** "The compiler's prelude declares no `shift` (R-383), so a compile against the prelude leaves the name free until the switch-over."
- **Wording.** "So each parameter of the library that would be named `shift` is named `amount`."

### F-128

- **Fidelity.** Holds. The added route ("`Coercions.coerceTuple` returns no conversion at a varargs element and has no case for a keyword element") matches `interpreter/evaluator/values/Coercions.java`, `coerceTuple` (`if (t instanceof FTypeRest) return null;`); R-652 and R-1083's message removal are per the assessor's settlement.
- **Comprehension.** The reader lacked "the specification's tuple coercion" with varargs and keyword elements.
- **Concept.** The tuple coercion (`basic/conversions-coercions.tex`, the coercion of a tuple element by element, with its rules for varargs and keyword elements). Define in the short orientation that replaces the revival part, with the coercion rules.

### F-130

- **Fidelity.** Holds; the wrong "2^width of its type `N`" leaves with the restated row, and R-700 says 2^64.
- **Comprehension.** "The compiler's prelude spells them otherwise: its ∔ and ∸ saturate" was read as other symbols for the same operations. R-348's claim is that the prelude inverts the spellings: its box operators wrap and its dot operators saturate.
- **Wording.** "The compiler's prelude inverts the spellings: its ∔ and ∸ saturate, its box operators such as `BOXMINUS` wrap, and it declares no ⨰ (R-348)."

### F-131

- **Fidelity.** Holds for the rewrite. Two kept sentences mislead as worded. "which each of the eight converts from (F-79)": F-79 says the integer types convert from `NaturalNumeral` only, and `QQ`, `RR64` and `RR32` from both. "Number declares no `=`; each number type declares its own (F-324)" lost the base's "at each number type it coerces from or into", which is what F-324 holds for this reader.
- **Comprehension.** The reader saw both readings of "each of the eight converts from". The reader also asked whether "wider" is by range or by width. By range: F-331's 7 integer coercions and the `=` pairs in the library follow it.
- **Wording.** "Below `Numeral` lie the numeral types `NaturalNumeral` and `RadixPointNumeral`: each of the eight converts from `NaturalNumeral`, and `QQ`, `RR64` and `RR32` from `RadixPointNumeral` too (F-79)." And: "`Number` declares no `=`; each number type declares one at each number type that it converts from or into (F-324)."
- Not a failure: the F-90 claim on `QQ`'s rounding, not taken in. P-54 states the rule, and R-795 holds its test and its later change. No live file cites F-90 for it (`git grep -w F-90`). The removal passes the test.

### F-132 (takes F-124's overflow)

- **Fidelity.** "Three kinds of operation raise nothing: the wrapping operators (F-130); the low-bits conversions ... (F-331); and the shifts ... (F-124)" was a walk claim at the base (F-132, "Under `walk`, ..."). It now follows the compiled sentences with no path, so it reads for both paths. On the compiled path the prelude's ∔ saturates and the prelude has no `big` (R-349). The reader flagged it.
- **Coverage.** `proposals.md` cuts "P-72, P-161" from this sentence "beside F-331, which builds them", but F-331's new line names neither, nor did its old line. So no entry of the chunk now points to P-72 (`narrow` keeps the low 32 bits, both paths) or P-161 (the integer conversions). The orientation key cites them together with F-331 (`tools/orientation/regression/key.md:92`, `:383`).
- **Wording.** "Under walk, three kinds of operation raise nothing: ..." placed after the walk sentence, before "On the compiled path".
- **Coverage fix.** F-331 gets "It builds P-161, the integer conversions, and P-72, `narrow` keeping the low 32 bits." (see F-331), or F-132 keeps its two pointers.
- Settled: "the prelude's ranges raise `IntegerOverflow` where no element overflows: ... `lo+hi` (R-453), ... `lo+sz-1` (R-1208)" matches both rows (R-1208: `MAX # 1`, `MIN # 0`). The compiled raise is catchable: `IntSemanticsRungB.fss`'s `shouldOverflow32` catches `IntegerOverflow`.

### F-138

- **Uncertain fidelity.** "With a numeral it answers at the other argument's type, the numeral converting there (F-341), as an `NN32` with a numeral answers an `NN32` (`tests/NumeralWithNN32.fss`)" widens the base's claim, which held for `NN32` only. The assessor proposed the wider form, but its sources hold `NN32` alone: the test checks `+`, `MAX` and `MAXNUM` on an `NN32`, and the rung's report section 9 measured only `NN32` and `NN64`. F-341's dispatch rule ("fits it at its default, unless its own coercion reaches a declaration strictly below") does not settle a numeral that the other type cannot hold, such as a `ZZ32` `x MAX 3000000000`, where the numeral's default is `ZZ64`. No bounded read settles it. Keep the source's scope: "Under walk an `NN32` with a numeral answers an `NN32`, the numeral converting into `NN32` (F-341; `tests/NumeralWithNN32.fss`)."
- **Comprehension.** "the type that its arguments promote to": "promote" is P-47's word, and the reader read it right only by guessing. The report's own words (`rung-integer-minmax/REPORT.md` section 1) are "the narrowest type both coerce into".
- **Wording.** "So under walk the family answers at the narrowest type that both arguments convert into."
- **Concept.** What `MINMAX`, `MAXNUM` and `MINNUM` compute (`MINMAX` the pair, per P-47). Define in `references/library.md`, with the order operators.
- Settled: R-442's words, "the conversion of `NN32` into `ZZ64`", are its face by the report's section 9.

### F-139

- **Fidelity.** "nothing converts into `RR32`" is the base's wording and false as worded: `RR32` converts from both numeral types (F-79; `compiler.md`: "`RR32` only a numeral"). The source meant no other number type. The reader saw the conflict.
- **Wording.** "`RR64` converts from `RR32`, and no other number type converts into `RR32`; a numeral does (F-79)."

### F-263 (takes F-261)

- **Fidelity.** Holds for F-261's claims: `unsigned` keeping the bits is F-331's; the power's overflow and its evidence ("a probe observed this once, and no test checks it") are `reviews/integer-power-fable-judgement.md` sections 8 and 9. The cut checker claim passes the test: the gate's distance stage holds it (F-53), and no live file cites F-263 for it. R-524 and R-525 join R-441 and R-523, and F-132 points here: one home.
- **Rule (the opening).** "at a negative exponent it is exact only at the bases 1 and -1" invites the reading that other bases give an inexact value. That is the compiled path's defect (R-441: `2^(-1)` answers 0), not walk's rule, which raises. The opening also holds two claims. The writer asked about this.
- **Comprehension.** "The compiler's prelude does not follow this rule: its `ZZ32` power at a negative exponent (R-441), and the overflow of its ... powers (R-523, R-524, R-525)" lists nouns. The reader could not tell what the prelude does. The few words of each pointer should say what the row holds for this reader.
- **Rule fix.** Opening: "Under walk an integer power answers its base's own type, and at a negative exponent raises an error unless the base is 1 or -1."
- **Wording.** "The compiler's prelude does not follow this rule: its `ZZ32` power answers 0 or a raw Java exception at a negative exponent (R-441), and its `ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)."

### F-280

- **Fidelity.** "A type whose `=` implements no `FortressLibrary` trait's `=` is compared by identity there (R-807)" is true for a reference object only. The fallback is `opr =(a:Any, b:Any) = a SEQV b` (`Library/FortressLibrary.fss`; R-807's notes), and a value object is `SEQV` field by field (P-168, F-326). The reader saw the conflict with `tests-writing.md`. The base had the same words; the rewrite kept them.
- **Rule (the opening).** "... only through a `FortressLibrary` trait such as `Equality`": an example in the opening.
- **Comprehension.** "outside its conditional order" was a guess for the reader. In `Library/List.fsi`, trait `List` lists `Equality[\List[\E\]\]` with no condition, apart from `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }`.
- **Wording.** "A type whose `=` implements no `FortressLibrary` trait's `=` is compared there by the fallback `a SEQV b`, by identity for a reference object (R-807)."
- **Rule fix.** Opening: "The library's `=/=` over `Any` and its three-argument `assert` reach a type's own `=` only through a `FortressLibrary` trait's `=`." `Equality` stays in the body.
- **Wording.** "So `List` extends `Equality[\List[\E\]\]` with no condition, unlike its order `LexicographicOrder`, which needs `E` totally ordered (`Library/List.fsi`, trait `List`), and ..."

### F-305

- **Fidelity.** Holds; the line numbers go and the helpers' names stay; "share no state" is the property of `rung-natives-choose/REPORT.md` section 1.
- **Comprehension.** "Past their safe-bound tables every coefficient overflows" was read as "every coefficient beyond some `n`", which is false (`n CHOOSE 1`). The report (section 1) means the region where `n` is above the Pascal table and `k` is beyond the safe-bound table's last entry (`k` above 16 on `ZZ32`, 33 on `ZZ64`). "Swept against the exact value, ... give the same values as walk's glue arithmetic" leaves open which of the two was compared; the report compared both.
- **Wording.** "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows, the smallest being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`, and the helpers raise `IntegerOverflow` there."
- **Wording.** "Over 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs the helpers give the exact value, and walk's glue arithmetic gives the same."

### F-316

- **Pass.** Item 333 of the review queue lies among the items moved to the coordinator's work file ("None asks a decision of his", `review-queue.md`), so the cut sentence changed no decision. "at a natural `n`" keeps the limit, and the closed rows' properties stay. The reader read the entry as the source means.

### F-324

- **Uncertain fidelity, settled: false today.** "42 declarations give a pair of `=` for each of the 21 coercions" is the rung's count, from before the numeral types replaced `IntLiteral`. The rung's own list (`rung-number-open/REPORT.md` section 1) counts `IntLiteral` 7 at `FortressBuiltin.fss`. Today the mixed pairs `opr =(self, b:T)` in `Library/FortressLibrary.fss` and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` number 28, for 14 coercions: the 7 between integer types, 5 into `QQ`, and `RR64` from `ZZ32` and from `RR32`. The cold reader counted 14 and could not reconstruct 21.
- **Uncertain fidelity, settled: false today.** "The reflective generator's `genType` ... makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `IntLiteral`" was taken from the rung's report. `Library/ReflectiveQuickCheck.fss`, `genType`, now chooses `ZZ32` where the report had `IntLiteral` (`4 => theType[\ZZ32\]()`).
- **Rule (the opening).** "each number type declares its own getter `asRR64` and its own `=`" no longer names the cross-type `=` pairs. The writer kept claims 4 and 5 here, against the map, because a reader who looks for mixed-type equality comes here. The base's opening named them ("an `=` at each number type it coerces from or into"). The new one does not, so the departure's own condition fails.
- **Wording.** "28 declarations give a pair of `=` for each of the 14 coercions between number types, so ..." and "... a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `ZZ32`."
- **Rule fix.** Opening: "The one library's `Number` declares no member: each number type declares its own getter `asRR64`, and an `=` at each number type that it converts from or into."
- **Concept.** `AnyIntegral`, the trait that lists the five integer types (P-47). Define in `references/library.md`, with the number types.
- The reader also found a conflict with the skill: see "For the skill writer" below.

### F-326

- **Fidelity.** "Under walk a float numeral bound to `RR64` converts there (F-341), and two string literals of one text are one object (F-343)" drops two things. It drops the base's "so it is `SEQV` a computed `RR64` of the same bits", which is why the sentence belongs in an entry on `SEQV`. It also narrows the base's "on both paths" for the string literals to walk: F-343 holds both paths. The reader asked why the numeral sentence matters.
- **Wording.** "A float numeral bound to `RR64` under walk converts there, so it is `SEQV` a computed `RR64` of the same bits (F-341), and two string literals of one text are one object on both paths (F-343)."
- **Concept.** `===` and `≣` as spellings of `SEQV` (`tools/orientation/regression/key.md:652` uses all three). Define in the `fortress-repo` core, "Fortress as a language", or `references/library.md`.
- Settled: R-908 as rewritten holds the string half (`Library/CompilerLibrary.fss`, `opr ===(a:String, b:String):Boolean = a=b`). "integers and booleans as the rule does" agrees with `===` at `ZZ64` and `ZZ32` by `=` and at `Boolean` by `<->`.

### F-331 (takes F-124's conversions)

- **Fidelity.** "`ZZ` has `big` only, so it converts out only by its getters: `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`)" lost the base's "under walk" (the base: "Meaning: under walk ... `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`)"). Against the prelude, `z.asZZ32` is refused (R-349: "`.asZZ32` of a `ZZ`, which walk answers, is refused").
- **Comprehension.** "Under walk no conversion goes through a coercion" has two readings for the reader. P-161 gives the meaning: each low-bits name is "declared on every type where it applies, so that no call reaches one through a coercion".
- **Coverage.** See F-132: the cut "P-72, P-161" lands nowhere.
- **Wording.** "`ZZ` has `big` only. Under walk it converts out only by its getters: `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`), and no call of a low-bits name reaches its declaration through a coercion, since each type declares its own."
- **Coverage fix.** Add "It builds P-161, the integer conversions, and P-72, `narrow` keeping the low 32 bits on both paths."
- Settled: the compiled `narrow` and `asZZ32` sentence matches `rung-int-semantics-compiled/REPORT.md` section 1 (d) and `IntSemanticsRungB.fss`.

### F-388 (takes F-359)

- **Fidelity.** F-359's conclusion moves in as "the sources do not settle whether the trait form is the team's decision in the sense of P-26 ...". In F-388 it lets the reader conclude more than the record holds: the cold reader wrote "A worker cannot tell whether the object form is settled". But P-178, the curator's decision, settles the form, and it is built on both paths (PLAN.md:12; F-379; P-178's text: "the compiler's prelude by an exception to P-37"). As history in F-359 the sentence was harmless. As a present-tense sentence in the prelude's entry, it reads as an open question. The move itself is right: `PLAN.md:12` cites F-359, so it cannot be removed.
- **Comprehension.** "the first set's names the prelude's seven, and under the selection ... the second set's `LibraryNames`": "the selection" is a handle, and "the first set's" lacks its noun. Both are kept from the base.
- **Wording.** "The team first wrote these types as objects and made them traits later, to nest them and to hold the literal objects; both reasons are gone, and P-178 now decides the object form (read in the history and the team's texts)." If the P-26 clause must stay, put it after P-178, in the past tense.
- **Wording.** "... by the name that `LibraryNames` gives: its first set names the prelude's seven, and with `FORTRESS_LIBRARY=one` the code generator writes the one library's seven over the same payload classes, named by its second set (F-396)."
- **Concept.** The run time's payload classes, stamped instances, the RTTI and its `className()`, and `LibraryNames`'s two sets. Define in `references/compiler.md`, "The compiled runtime" (the writer lists the payload class).
- Settled: R-1081's words are its claim's; "contested" is rightly not said.

### F-403

- **Fidelity.** Holds. The suite list gates the compiled run under the one library: `compile-ladder/gate/suite-compiled.tsv` lists `tests/BooleanEquivalenceWalk.fss` under `one`. `OneLibraryBooleanEquivalence.test` is `compile` only. The top-level form is the rung's decision 1, fork E1 (`rung-boolean-equivalence/REPORT.md`, "Decisions"). The `AplCore` sentences kept for F-26 match the base word for word. F-416 holds the cut `APPROX` claim.
- **Comprehension.** The reader could not tell whether "the rung's choice under P-37" is the curator's rule or a worker's choice. Two things were missing: the term "rung", and P-37's subject.
- **Wording.** "... beside `<->`, a worker's choice, since P-37 adds nothing to the compiler's prelude (`compile-ladder/rung-boolean-equivalence/REPORT.md`, "Decisions")."
- **Concept.** "rung", as `concepts.md` lists: for the short orientation.

### F-411

- **Fidelity.** Holds; the `NOR` text is at `Specification/basic-lib/booleans.tex`, the method entry of `NOR` ("returns false if both arguments are false; otherwise it returns true"), against the property `(a NOR b) = NOT (a OR b)`; R-?1 holds it. The suite list gates `BooleanOplusNandNorMajorityWalk.fss` under `one`.
- **Comprehension.** The reader read the entry as the source means; "(R-?1)" is the label that the coordinator replaces.
- **Wording.** "the same choice of a rung" → "the same worker's choice, made again by its rung (`compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "Decisions")".

### F-379 (takes F-361)

- **Fidelity.** Holds. The table `NATIVE_NUMBER_OBJECTS` is in `interpreter/evaluator/BuildEnvironments.java`, and F-361's removals are history of a probe that landed nothing; F-379 takes the probe's pointer, which `PLAN.md:12` and item 515 need. The load-check sentence kept for F-252 drops "(R-550, fixed)" by the rule on closed rows, and `proposals.md` quotes it.
- **Comprehension.** "It builds P-178's one-library half, one value object for each number type" made the reader see a conflict with `QQ`, a trait. P-178 covers each built-in number type. "With `NN32` and `RR32`, objects already" does not say value objects (P-178: "as `NN32` and `RR32` already are").
- **Wording.** "It builds P-178's one-library half, one value object for each built-in number type." And: "With `NN32` and `RR32`, value objects already, ..."

### F-168

- **Pass.** Only the line numbers became section names (`basic-lib/numbers.tex`, "Rational Numbers"; the callout at the head of `advanced-lib/numbers-advanced.tex`, which exists), and the opening's second claim moved to the body. The reader found nothing unclear.

### F-172

- **Fidelity.** Holds; the section names exist (`basic-integers.tex`, "Integers"; `opr-overview.tex`, "GCD, LCM, and CHOOSE Operators").
- **Comprehension.** The reader saw "On `ZZ` they are `shift`, which is exact at any count" against F-124, where walk's `shift` raises `IntegerOverflow` beyond a count of 2^31 - 1. The specification gives ⌊x·2^k⌋ (`basic-integers.tex`, method `shift`). Walk's raise is where the JVM cannot hold the result, not a departure from the formula.
- **Wording.** "On `ZZ` they are `shift`, which the chapter defines as ⌊x·2^k⌋ at any count (walk's limit: F-124)."

## Coverage

Each claim number of `plan.md` was found where `proposals.md` places it. Spot reads of every moved claim found it at its destination with its conditions, tests and report section:

- F-124's c2 and c3's `asZZ32` are in F-331. Its c4 to c6 and `Integer3.fss` are in F-132. `IntSemanticsRungB.fss` and report section 1 are copied to F-132 and F-331.
- F-125's c1 to c7 are in F-124.
- F-261's c2 to c4 are in F-263, and its c1 is F-331's own claim.
- F-359's c1, c2, c3, c6 and c7 are one sentence in F-388, with the review in its detail.
- F-361's c6 is F-379's and F-382's, and its c8 is in F-379.
- The three receivers' sentences stand in F-131, F-403 and F-379 in the words that `proposals.md` quotes.

Removals, each tested:

- F-313, the `UnsignedLong` contrast. R-886's notes hold it, and the skill's "Natives" says `NN64`. No decision changes.
- F-261, the example `unsigned(-1)` = `4294967295`. F-331 holds the rule. No decision changes.
- F-263 c6, the checker accepts the library's powers. The gate's distance stage (F-53) holds it. No decision changes.
- F-316 c9, review-queue item 333. The item is among those moved to the coordinator's work file. No decision changes.
- F-359 c4 and c5, the paper and `Unbox.java`. They are evidence for a decided point (P-178), and the review holds them. No decision changes.
- F-361 c1 to c5 and c7, a probe's measures on a tree that landed nothing. No decision changes.
- F-403 c10. F-416 holds it.
- F-90 c8, the giver's claim not taken in. P-54 and R-795 hold it.

For each removal, `git grep -w` over the skills, PLAN, the review queue, the tools, POSITIONS, FACTS, the ledger and the tests finds no live citation of the removed words.

One failure of class coverage: F-132's "P-72, P-161", cut on the ground that F-331 builds them, which F-331 does not say (above).

Repoints: `repoint.md` covers `PLAN.md:12`, `review-queue.md:1373` and `:1243`. The orientation tool's `F-261` is an example argument and needs no repoint. No line outside the chunk cites F-124 for a claim that moved; `git grep -w F-124` over the live files finds none. One question, not a failure: `review-queue.md:1243` is item 251, "Does F-125 take the clarity pass's rewrite?", among the items moved at the cleanup of 2026-11-05. It asks about F-125 itself, so a repoint to F-124 changes what the line says. Keeping F-125, a retired number that is never reused, may be the better reading of "a finished record keeps its citation".

## Rule

- **Openings.** F-263 and F-280 fail (above). F-324's opening fails the departure's own condition (above). The other openings meet "The shape of an entry". F-313's two verbs and F-379's "and a program's object below one is refused" are the map's single claim and its consequence.
- **Line numbers, state words, restated rows.** None in the 22 new lines (a search for `file:N` and for "Built.", "Still to build", "yet", "has not decided" finds none).
- **Pointers.** No entry points the wrong way. No entry outside the chunk is written: `proposals.apply` writes 22 lines, all of the chunk.
- **`proposals.rewrite` and `proposals.add`.** No `F-N` or `P-N` in any row. Each row's own claim is kept: R-908's claim is widened to strings, which the assessor's settlement allows and no other row held. Lengths, in bytes per line, against the limits of 1,200 for a row and 700 for its notes:

  | Row | Row | Notes |
  |---|---|---|
  | R-1083 | 996 | 522 |
  | R-501 | 1,049 | 610 |
  | R-700 | 925 | 535 |
  | R-1115 | 845 | 435 |
  | R-908 | 1,039 | 652 |
  | R-?1 | 782 | 356 |

  All are within their limits.
- **Rows rewritten with stale line numbers.** A rewritten row lands whole, so each sentence must hold against its source. Two do not:
  - R-501's notes cite `Specification/basic-lib/basic-integers.tex:554-560` (the results are nonnegative) and `:562-564` (the lattice sentence), with no commit. At the base those lines hold `^`. The text is now `:584-592` and `:594-596`.
  - R-1115's notes cite `Library/FortressLibrary.fsi:292`, `:511`, `:572`, `:642`, `:713` with no commit. These were right at `e03ad90feb`; at the base the value objects are at `:294`, `:518`, `:579`, `:649`, `:720`.

  Fix: write the current lines, or "at `e03ad90feb`" after the list.
- **`concepts.md`, "For the skill writer": "None found" is wrong.** F-324, a fact of this chunk, makes two skill sentences false. The one library declares no `asFloat` (`grep asFloat` over `Library/FortressLibrary.fs?` and `FortressBuiltin.fs?` finds none).
  - `.claude/skills/fortress-repo/references/library.md:23`: "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." F-324 makes it false: write `x.asRR64`. The cold reader met this conflict.
  - `.claude/skills/fortress-repo/references/revival-changes.md:112`: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)." F-324 makes it false, and so does `To compare values across types at known types, write asFloat(x) = y`.
- R-?1's section, its class (`design limit (specification)`, as R-501), its status and its reproducer `none` follow R-501's precedent. Its sibling R-1121 stands in the same section 4.

## What the text adds

Characters per line, with the `- F-N ` prefix. The old lines are from the base, the new from `proposals.apply`.

| Entry | Old | New | Change |
|---|---|---|---|
| F-313 | 1,136 | 1,234 | +98 |
| F-124 | 1,119 | 1,099 | -20 |
| F-125 | 663 | merged | |
| F-126 | 423 | 484 | +61 |
| F-128 | 1,129 | 1,243 | +114 |
| F-130 | 806 | 603 | -203 |
| F-131 | 1,403 | 1,276 | -127 |
| F-132 | 1,237 | 1,835 | +598 |
| F-138 | 557 | 645 | +88 |
| F-139 | 577 | 532 | -45 |
| F-261 | 320 | merged | |
| F-263 | 1,716 | 1,633 | -83 |
| F-280 | 866 | 896 | +30 |
| F-305 | 1,468 | 1,206 | -262 |
| F-316 | 991 | 832 | -159 |
| F-324 | 1,353 | 1,477 | +124 |
| F-326 | 1,083 | 1,097 | +14 |
| F-331 | 1,326 | 1,474 | +148 |
| F-388 | 1,561 | 2,065 | +504 |
| F-403 | 1,706 | 1,738 | +32 |
| F-411 | 1,144 | 1,324 | +180 |
| F-361 | 1,534 | merged | |
| F-379 | 1,610 | 1,654 | +44 |
| F-168 | 971 | 990 | +19 |
| F-172 | 1,241 | 1,268 | +27 |
| F-359 | 1,429 | merged | |
| Total | 29,369 | 26,605 | -2,764 |

The sentences that the new text adds, each with its reason and the test:

- **F-313.** "the prelude's spelling of the wrapping negation (R-348)": a reader would take `DOTMINUS` and `BOXMINUS` for two operations. It stays. "which matches a declared type by its simple name (R-886)": the bare verdict in place of the stale example. It stays.
- **F-124.** "the compiler's prelude declares no shift on `NN32` and `NN64` (R-442)": the merge's condition. It stays, but it is too broad (above).
- **F-126.** No new claim. The opening's limit moved to the body.
- **F-128.** The `coerceTuple` route and R-652: the route for a worker who fixes the case, and the keyword half's row. Both stay.
- **F-130.** "spells them otherwise": words that mislead (above).
- **F-131.** "R-575 holds the conflict ...": the row of the claim, per the map's section 8. It stays.
- **F-132.** F-124's compiled claims (moved in) and "Its powers break the rule (F-263)": one home for the power rows. Both stay.
- **F-138.** "since the prelude lacks the conversion of `NN32` into `ZZ64`": R-442's face, so that the reader knows which gap. It stays. The numeral's generalization is broader than its source (above).
- **F-263.** F-261's claim, and R-524 and R-525 from F-132. Both stay.
- **F-280.** "at element types totally ordered or not": the referent of "there". It stays.
- **F-324.** The `genType` list: a worker who adds a number type must add it there. It stays, corrected to `ZZ32` (above).
- **F-326.** "integers and booleans as the rule does": what R-908 now holds. It stays.
- **F-331.** F-124's compiled `narrow` and `asZZ32`, moved in. They stay.
- **F-388.** F-359's sentence: moved because `PLAN.md:12` cites F-359. It stays, but needs P-178 (above). R-1081's words stay.
- **F-403 and F-411.** The evidence: which test only compiles, and that the suite list runs the program. A worker would otherwise trust a compile test for a run. They stay. The choice's marking stays. F-411's R-?1 stays.
- **F-379.** The probe's pointer: `PLAN.md:12` and item 515 need it. It stays.
- **F-168 and F-172.** Nothing added.

No added sentence fails the test, so no failure of class rule comes from this part.

## Concepts the cold reader lacked

| Concept | Entries | Where to define it |
|---|---|---|
| A row that lists several faces of one gap (R-442) | F-124, F-138 | `references/records.md` |
| The tuple coercion, with varargs and keyword elements | F-128 | The short orientation |
| `MINMAX`, `MAXNUM`, `MINNUM` | F-138 | `references/library.md` |
| `AnyIntegral` | F-324 | `references/library.md` |
| `===` and `≣` as `SEQV` | F-326 | The `fortress-repo` core or `references/library.md` |
| Payload classes, stamped instances, RTTI, `LibraryNames`'s two sets | F-388 | `references/compiler.md` |
| "rung" | F-403, F-411 | The short orientation |
| "safe-bound table" and "slow path" | F-305 | This entry alone: wording above |
| "conditional order" | F-280 | This entry alone: wording above |

The writer listed the payload class and "rung" already.
